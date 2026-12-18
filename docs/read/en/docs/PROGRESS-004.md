<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-004.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-004.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-004.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-004.md)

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

[All entries](PROGRESS.md) · 301–400

<a id="2026-11-28--試作ostfpの素材の完全性と参照先を照合"></a>
## 2026-11-28 — Testing the integrity and reference of the OSTFP asset.

Fixed 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` The asset binding rules. The same ZIP was passed to both SDKs and confirmed the acceptance of the correct declaration and the refusal of the bonding to the non-declared resources, the difference in the big and small letters of the passport, the difference in the declaration head, the same length of SHA-256 different real jobs. There are four rejections. `SDK.INVALID_MANIFEST`and Node 24.19.0, Python 3.13.9 and Ajv 8.17.1 tested the trial scheme. There is no change in the SDK and no reconstruction of the distribution.

The following is to resolve the effective Core resource bonding and the failure in the media-type and hash length of the document side.

<a id="2026-11-28--zip階層の通常ファイルとディレクトリを照合"></a>
## 2026-11-28 — Combined with the ordinary ZIP layer files and directories.

A clear and secret parent directory and a case arranged with a normal file that corresponds to the parents when scratching the small letters. Node 24.19.0 and Python 3.13.9 both SDKs read the first two and the last two. `SDK.INVALID_PACKAGE_HEADER` I confirmed it. I added examples to the test. There is no change in the SDK and no reconstruction of the distribution.

Next, we move from the ZIP entry test of the Manifest to the asset binding test and diagnose the disconnection between the declaration pass and the real job of the asset by common input.

<a id="2026-11-28--unicodeのzip名と衝突を両sdkで検証"></a>
## 2026-11-28 — Unicode’s ZIP name and collision are verified with both SDKs

Fixed Manifest 1.4 `#/$defs/path` And along with SDK's Unicode 15 processing, we added the test to create two common ZIPs that collide in the NFC's real name, the real name of the disintegrated form, and the Unicode case folder. Both SDKs in Node 24.19.0 and Python 3.13.9 accept NFC names, disintegrating and colliding. `SDK.INVALID_PACKAGE_HEADER` and refused it. The existing AJV 8.17.1 test was also successful. There is no change in SDK.

The following is the collision of layer names files and directories, and the handling of explicit directories and secret directories.

<a id="2026-11-28--manifestの実メンバー参照を照合"></a>
## 2026-11-28 — Representation of the Manifesto.

Fixed 5.4.0 Manifest `#/$defs/path` And I refer to the name processing of both SDKs and described the complete consistency with the real name in the test specifications. The real name. `score.json` Only a declaration. `Score.json` We added a common ZIP. Accept the form of the declaration in Ajv 8.17.1, and both SDKs in Node 24.19.0 and Python 3.13.9 `SDK.INVALID_MANIFEST` and refused it. SDK is not changed.

The following is to verify the standardization of Unicode 15 and case-forward collisions using the same ZIP.

<a id="2026-11-28--任意補足文書の保持と移行診断"></a>
## 2026-11-28 — Conservation and transitional diagnosis of any additional documents.

Fixed 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` And referring to Manifest 1.4 and recorded the conditions of acceptance of the supplementary documents of the Manifest test and SDK corresponding table. In both SDKs, if the known supplementary declaration is unlawful JSON text, the transition plan has been modified to keep the original ZIP and return the diagnosis to the target pass.

The same entries were combined with Ajv 8.17.1, Node 24.19.0 and Python 3.13.9. Known arbitrary supplementary documents retained full work with the transition and 5.4 projections, and the compulsory, unknown and false supplementary documents of this text were rejected by the transition plan. TypeScript 5.9.3 formally built, TypeScript 45 and Python 36 were successful. The rebuilding of the distribution is not carried out.

The following is about Manifest's pass limitation, the test scheme's structural testing and both SDK's real members' names and collision judgments.

<a id="2026-11-28--manifest履歴参照を両sdkで照合"></a>
## 2026-11-28 — Manifest history reference in both SDKs.

It added the same OSTFP to send to TypeScript and Python development time testing. Ajv 8.17.1 does not include history fields. `migration` Rejected and accepted the reference structure with an empty history series. The reference ID does not exist, ZIP is both SDKs in Node 24.19.0 and Python 3.13.9. `SDK.INVALID_MANIFEST` and refused it. The existing AJV test has also passed.

The following is to compare the arbitrary supplementary documents, the acceptance of a familiar family, the refusal of mandatory appointment, and the maintenance and diagnosis of an unknown family during the transfer.

<a id="2026-11-28--coreとmanifestのスキーマ継承を照合"></a>
## 2026-11-28 — Core and Manifest's Schema Heritage.

For fixed 5.4.0 core scheme and OSTFP Manifest 1.4 scheme, the trial differences of D6-101 and D6-103 were recorded in the transition log. The production scheme test adds a fixed byte match and differential position double-direction match, and the test specifications describe the change range and meaning test objects.

It generated 18 schemes in Node 24.19.0 and confirmed two hereditary links in Ajv 8.17.1 and existing transition, copy and refusal cases. Another test directory in Core. `song` They also confirmed that they were rejected as a difference in the book. I have checked the correspondence book 19 category references. There is no change in the SDK source, and language-specific testing and distribution rebuilding are not carried out in this project.

The following is to compare the treatment of any add-on documents of the Manifest and the mutual references of the history declaration, using the same input in both schemes and SDKs.

<a id="2026-11-28--配布検査の再実行と正式リリース条件の整理"></a>
## 2026-11-28 — Repeat the distribution test and formal release conditions.

`tools/check_sdk_distribution.mjs` I added it. Fixed TypeScript and setuptools check and build npm archives and Python wheel in new directories outside Git management, locally install off-line, and perform a common distribution CLI test. The time of success. `verification.json` In the running environment version, both distributors SHA-256 and record the length.

Node 24.19.0, TypeScript 5.9.3, Python 3.13.9, and setuptools 77.0.3 executed the script and the formal building, reinstalling both distribution, both CLI audit and Validator Converter tested successfully. The development plan recorded the 6.0 standard text, identification, transition and conformity, the range of response of each SDK, the target environment and the work left in the use.

We then generated fixed 5.4.0 to 18 schemes and conducted all existing tests for AJV 8.17.1 Draft 2020-12. Transmitted examples 03.04.05 confirmed the expected results of the trial session, proof and output and rejection examples, re-edited fixed 0.7 events. The following is to match the changes to the test Core Manifest in D6-101 and D6-103 with fixed 5.4.0 and identify the additional verification required for formalization.

<a id="2026-11-28--インストール済みcliでのpcm監査検証"></a>
## 2026-11-28 — Installed CLI PCM Audit Verification

`tools/check_installed_sdk_clis.mjs` Expanded and installed npm SDK from fixed 5.4.0 case 09 derivative OSTFP and synthetic PCM to be combined. For local audit records made from channel disconnections, 6 cases of normal revision and common diagnostics tables are tested by distributed CLI. If you have passed the Python runway, check the same input at the installed wheel entry point.

TypeScript 5.9.3 tested the type and corrected the SDK’s resource ID, document range, and sequence access type errors. Python 3.13.9 has written on the variables of the audit test found in running, corrected the unimported transition test, the argument that was lacking in the projections to the old standards, and the JSON emptiness difference during transition. The expectations of the existing common vector remained.

The production TypeScript build and 45 tests against its output passed, together with 45 TypeScript source tests and 36 Python source tests. The local npm artifact and Python wheel were installed in isolation. Both CLIs passed distribution checks covering a successful audit and six diagnostic cases. The references for 19 conformance categories were checked. Build dependencies were TypeScript 5.9.3 and setuptools 77.0.3. Next, document reproducible isolated setup and check the remaining release conditions.

<a id="2026-11-28--pcm監査cliの共通診断表"></a>
## 2026-11-28 — Common Diagnostic Table of PCM Audit CLI

Added a diagnostic table to read from both SDK mixed PCM tests. External assets are missing or modified, input files are missing, asset IDs are duplicated, a single asset of more than 16 MiB per byte, and an external asset total of more than 64 MiB is verified with the end code, phase, and diagnostic code. The maximum test generates temporary files during the test and saves the numbers and the expectations for diagnosis in the record.

We checked the expected results for six cases with TypeScript's source CLI and checked the reference points for the 19 classification of the Compliance Book. Python running and official TypeScript building are not executed. The following is to set up a verification pathway that can run the same case in both languages with installed CLI.

<a id="2026-11-28--旧pcm監査レコードのcli範囲指定"></a>
## 2026-11-28 — Set the CLI range of the previous PCM audit records.

of both SDK. `--pcm-audit` to `--scope` I added it. Even in version 1 records without the test range, you can select only direct asset or a combination of dependent, process and observation environments. Audits with a preserved range refuse contradictory explicit designation. The behavior of the designated dismissal and the top limit of external local asset remained.

In the mixed PCM TypeScript subject test, CLI matching that specified the old review and explanation range, the margin ignorance and contradiction, and the rejection of duplicate tokens were confirmed. We also checked the relevant list of 19 categories. Python running and official TypeScript building are not executed. The following is to summarize the CLI's evidence input maximum and failure diagnosis into a common execution verification table in both languages.

<a id="2026-11-28--pcm監査のcli照合"></a>
## 2026-11-28 — PCM Audit CLI

Validator CLI for both SDKs. `--pcm-audit` I added it. In the audit and profile, enter JSON, Claim ID, evidence index, OSTFP, and report member names, and external asset only reads the specified resource ID and local file groups. Apply the individual 16 MiB total 64 MiB maximum limit and call the existing package audit API. Use the preserved test range.

In the TypeScript subject test, CLI and SDK results were consistent, asset failure end code 1 and duplicated external ID end code 2 were verified. Python running and official TypeScript building are not executed. The following is to set a clear range indication in CLI for the audit records of version 1 with no testing range.

<a id="2026-11-28--パッケージpcm監査の一括照合"></a>
## 2026-11-28 — Package of PCM Audit.

In accordance with the fixed 5.4.0 resource bond and full-bit compliance rules, both SDKs have added a package audit single-scale testing API. Report and any OSTFP ID, supply differentiation by the Manifest, asset ID collection of selected observations, and full bits of internal and external assets. Using the same asset solution process as re-calculating API, you do not obtain URIs or compare PCMs.

In a mixed PCM TypeScript subject test, we confirmed the rejection of one-calling, lack and modification of external assets, total byte maximum, and the right distinction of supply requires dependent assets if they are missing from the audit list. We also checked the relevant list of 19 categories. Python running and official TypeScript building are not executed. The following is the scope of the test and the results available from the CLI form.

<a id="2026-11-28--pcm監査レコードのostfp全体の識別子"></a>
## 2026-11-28 — PCM audit records of the OSTFP entire ID

In accordance with the principle of fixed 5.4.0 full-bit fusion, both SDKs generated from packaging PCM auditing records were secured to conserve the total SHA-256 and length of OSTFP. It can be preserved and clearly ignored. The supply distinction check of the audit shall match the full job if there is an identificator. The existing version 1 with no identificator combines the report and Manifest bonds in the traditional range.

TypeScript's subject test confirmed that the original package acceptance, refusal to repackage that changed only the modification of Manifest, and the same repackage binding can be matched with an audit missing the ID. We also checked the relevant list of 19 categories. Python running and official TypeScript building are not executed. Next, set up the range of supply distinction and coverage that can be tested by one operation.

<a id="2026-11-28--監査記録の供給区分とmanifestの照合"></a>
## 2026-11-28 — Distinguish the supply of the audit record and the Manifest.

Using a fixed 5.4.0 Reproducibility resource binding, both SDKs have added an API that connects the external supply ID of PCM audit records with the package. Complete byte of the report and description of observations, match the asset identification and verify the integration of the Manifest bonds and external supply IDs for each asset included in the audit list. This test does not include the recovery of external bits or the proof of identity of the entire ZIP.

In the TypeScript subject test, it confirmed the acceptance of the correct supply differentiation and the refusal by addition, lack or different reports of external IDs. I have checked the correspondence book 19 category references. Python running and official TypeScript building are not executed. The following is how to put the original package in an arbitrary pin in the audit record.

<a id="2026-11-28--processと観測環境を含む監査範囲の共通検証"></a>
## 2026-11-28 — Common verification of the audit range, including process and observation environment.

Following fixed 5.4.0 Reproducibility Sections 3 to 5 and 8, the mixed PCM test of both SDKs added three assets, the process parameters, its flow dependency, and the composition of a different observation environment. Read the audit record as JSON and re-read all assets without any additional range. If any of the three assets is missing from the list, we refuse.

TypeScript’s 45 source tests were successful and the reference points for the Compatibility Book 19 classification were verified. Python running and official TypeScript building are not executed. Next, the external supply ID of the audit record shall be set up to a range that can be matched with the original OSTFP Manifest bond.

<a id="2026-11-28--pcm監査レコードに検査範囲を保存"></a>
## 2026-11-28 — Save the test range in the PCM audit record

Fixed 5.4.0 Reproducibility Observation and Distinguish and Manage Local Audit Format Version 1, Any `evidenceScope` I added it. The output of both SDKs is recorded by three true values that include the asset of the dependence, process and observation environment. The coverage test uses the recorded conditions and refuses if the explicit indication of the calling party is contrary. In the traditional version 1 record, the calling side can specify the range.

In the TypeScript subject test, we confirmed the recovery of the storage range, the acceptance of old version 1 records, contradictions and false-type refusal. I have checked the correspondence book 19 category references. Python running and official TypeScript building are not executed. The following is to establish a common case of storage and re-consignment that actually added the asset of the Process and the observation environment.

<a id="2026-11-28--選択した観測に対する監査素材の網羅性"></a>
## 2026-11-28 — The coverage of the audit asset for the selected observation.

Fixed 5.4.0 Reproducibility reused the existing processing following the asset references in Sections 3, 5 and 8 and added a selection range check for audit records to both SDKs. Implementation Profile solves the necessary assets for PCM observation that is left in and combines an audit record list with an ID collection. Dependency, Process, and Environment will be selected by the calling party. APIs that re-link only assets in the existing list can also be used.

In the mixed PCM TypeScript subject test, we confirmed the acceptance of the correct list, the lack of selected asset, and the refusal of asset outside the range that the full byte match. We also checked the relevant list of 19 categories. Python running and official TypeScript building are not executed. The following is to develop a backward compatible method to keep the declaration of the scope of the audit record.

<a id="2026-11-28--ローカル監査レコードの証拠再照合"></a>
## 2026-11-28 — Recover the local audit records.

Following Fixed 5.4.0 Reproducibility Sections 3 and 8, both SDKs added API that re-covered the full byte of the asset with the report listed in the PCM audit record of version 1. Verify the report’s observation ID, Claim ID, report status and basis and match each listed asset with both the audit record and the report’s resource statement. The re-execution of the comparison or coverage of assets listed in the audit records is not included in the scope of the audit.

The common mixed PCM test added JSON storage after revision, reporting status changes and external asset failure refusal. Python running and official TypeScript building are not executed. Next, the audit record asset lists to meet the range of choices.

<a id="2026-11-28--pcm比較不能のローカル監査記録"></a>
## 2026-11-28 — Uncomparable PCM Local Audit Records

Fixed 5.4.0 Reproducibility Sections 3 and 8, according to the evidence identity and observation differentiation, both SDKs `PcmComparisonUnavailableError` Added an API to convert JSON to local audit records. Version 1 has the SHA-256 length of the report and associated asset, Claim and Observation ID, original report status and basis, incompatibility value, external supply ID. The original byte line and calculation values are not included.

The mixed PCM objective test added JSON travel of the audit record, asset identity and original reporting status maintenance. Python running and official TypeScript building are not executed. The following is to define the scope of re-connecting the audit record and the original report/asset.

<a id="2026-11-28--比較条件が不一致の場合の照合済みpcm証拠"></a>
## 2026-11-28 — Comparative conditions in the event of incompatibility.

Fixed 5.4.0 Reproducibility according to Sections 3, 6.3 and 6.4, both SDKs disconnect PCM comparison conditions `PcmComparisonUnavailableError` extended to. When the full job, decoding declaration, or selection window is completed, proof and disconformity items/both values are kept. If you combined an asset inside and outside of the package, the external asset ID will also be kept. The existing SDK diagnostic code is inherited and does not generate comparative values.

In the TypeScript objective test, it confirmed the differences between the rate-channel frame number, the original byte of external input and the maintenance of reporting status, and the out-of-range diagnosis. Python running and official TypeScript building are not executed. The following is to consider a form of explanation for audits that can be permanent without the issue of incomparable reasons and verification results.

<a id="2026-11-28--混合pcmのレートチャンネル診断"></a>
## 2026-11-28 — Mixed PCM Rate Channel Diagnosis

Fixed 5.4.0 Reproducibility, in accordance with the comparative conditions of Sections 6.3 and 6.4, diagnoses individual disconnection in sample rates, number of channels and number of selective frame in both SDKs. The common vector added conditions for comparing 48 kHz stereo packaging asset with 44.1 kHz stereo or 48 kHz monoral external WAVE. The hash and decoding declarations of external assets are matched with each WAVE, testing the incompatibility of comparative conditions.

TypeScript test for both cases. `SDK.UNSUPPORTED_FORMAT` I confirmed the diagnosis, including the test conditions. We also checked the relevant list of 19 categories. Python running and official TypeScript building are not executed. The following is to consider the result form that keeps the fact of the verified asset even uncomparable.

<a id="2026-11-28--混合pcmの無効な比較窓と診断位置"></a>
## 2026-11-28 — Invalid comparison window and diagnostic position of mixed PCMs

Following 5.4.0 Reproducibility §§6.3–6.4, shared PCM vectors now cover unequal explicit windows for packaged and external assets and an external reference window beyond end of file. Both SDKs attach JSON Pointers for the relevant report Claim and comparison window to out-of-range diagnostics.

TypeScript test, the length of incompatibility. `SDK.UNSUPPORTED_FORMAT` and beyond the scope. `SDK.UNRESOLVED_RESOURCE` and `/claims/0/reference/selector/window` I confirmed it. We also checked the relevant list of 19 categories. Python running and official TypeScript building are not executed. The following is to check the sample rate channel in mixed PCM unconformity and each diagnosis range.

<a id="2026-11-28--パッケージ内外のpcmと異なる開始位置のrms比較"></a>
## 2026-11-28 — RMS comparison of different starting locations with PCMs inside and outside of the package

In accordance with fixed 5.4.0 Reproducibility Sections 6.4 and 8, it added conditions to compare the frame 1 of the common PCM vector with the external reference frame 0. In both SDK tests, the RMS is expected to be 0.375 and comparative frame number 1 and the reported measurement value. The comparative window is one frame, which combines a total of 104 bytes of full WAVE.

TypeScript was successfully tested and a 103 byte rejection was confirmed. Python running and official TypeScript building are not executed. The following is to verify the length of the display window and the range beyond, by a path that combines asset inside and outside of the package.

<a id="2026-11-28--パッケージ内外のpcm素材を併用する共通検証"></a>
## 2026-11-28 — Common verification of combined PCM assets inside and outside the package

In accordance with fixed 5.4.0 Reproducibility Sections 3, 6.3 and 8, the existing common PCM vector has been added to a condition that combines the comparison of objects within the package and external supply references. Both SDK tests assemble WAVE from the same stereo PCM line and re-calculate the maximum absolute error in derivative OSTFP without any Manifest bond of external assets. 2 frame, a total of 104 byte boundaries, lack of external assets and the same size changes are also checked.

TypeScript’s 45 source tests were successful. Python running and official TypeScript building are not executed. The following is to verify the clear window of different starting locations with the same asset configuration and to record the SDK’s run-of-the-execute verification range.

<a id="2026-11-28--明示的に供給したパッケージ外証拠の照合"></a>
## 2026-11-28 — Obviously supplied out of the package proof.

Fixed 5.4.0 Reproducibility Sections 3 and 8 Resource Identity and URI Treatment, the package re-calculation API of both SDKs added external asset maps. Accept only unlimited IDs in the range of options and match the full bits with the Manifest's binding asset and the common bits maximum. The re-calculation result returns the ID used in external supply. We do not make any changes to the URI or Manifest.

TypeScript’s subject test confirmed the completion of external dependence, the boundaries of shared maximum limit, the modification of the same length, the above-written binding ID and the refusal of external ID. We also checked the relevant list of 19 categories. Python running and official TypeScript building are not executed. The following is the common verification data of PCM re-calculation combined with packages and external assets.

<a id="2026-11-28--パッケージ内証拠による観測値の再計算"></a>
## 2026-11-28 — Re-calculation of observation values by proof within the package

Following Fixed 5.4.0 Reproducibility Sections 3, 6 and 8, the API was added to re-calculate observation values from assets bound to Manifest in both SDKs. Reuse for the existing comparison processing and unbinded asset is erroneous. Before copying the asset, the individual and total byte upgrades were applied, and in PCM, the frame upgrades were required. Dependency tracking is default and valid and does not obtain assets from URI.

In the subject test of TypeScript, we verified the byte comparison in the package and re-calculation of the maximum PCM errors, unbinded dependence, byte top limit, and the frame top limit for PCM. Python’s run and official TypeScript build are not implemented. Next, we will consider the agreement of the contract if the party calls out of the package asset to be explicitly supplied.

<a id="2026-11-28--選択した観測のパッケージ内素材可用性"></a>
## 2026-11-28 — Asset Availability within the selection of observation package

Fixed 5.4.0 `docs/REPRODUCIBILITY.md` Following the 3, 5 and 8, both SDKs have selected the observations that the Implementation Profile has left in pine and added an API to verify the absence of the Manifest binding of the necessary asset. Sharing the existing full byte match and asset selection processing. Following the dependence in the initial settings, the asset of the Process and the Observation Environment is included in the option. URI does not get.

TypeScript’s 45 source tests were successful. I have confirmed that two binding assets and one unbinding dependent asset are returned, excluding the declaration of non-related assets, and select only the direct asset. Python’s running verification and the official TypeScript building are not implemented. The next is to create an API that can be re-calculated using the asset supplied within the package from this result.

<a id="2026-11-28--manifestで束縛されていない証拠素材"></a>
## 2026-11-28 — Proof asset not bound by Manifest

Fixed 5.4.0 `docs/REPRODUCIBILITY.md` 3 and 10. `docs/PACKAGE_AND_MIGRATION.md` Confirmed the resource bond. Both SDK's OSTFP Validator returns up to 32 Reproducibility resources without a Manifest binding at the time of successful packaging testing. The CLI also extract the same availability information and the end code remains successful. URIs are ⁇ ined and do not make the acquisition or identity estimates.

In TypeScript's objective test and CLI, 32 of the 33 added returned the missing flag and the normal diagnosis confirmed that the end code was zero. We also checked the relevant list of 19 categories. Python’s running verification and the official TypeScript building are not implemented. The following is to set up the asset needed for the selected observation and the limited availability matching to its dependence.

<a id="2026-11-28--大規模依存グラフとostfpの所見上限"></a>
## 2026-11-28 — Large dependency graph and OSTFP's visible top limits

Fixed 5.4.0 `docs/SPECIFICATION.md` and `docs/PACKAGE_AND_MIGRATION.md` I confirmed it. In Manifest 1.4 there were up to one active document of the same role, so the top limit was verified using a single Reproducibility report. In both SDK’s OSTFP Validator, the resource dependency test was converted into a dedicated stage and corrected the problem that the membership test had previously ended in the cycle. The normal reading rejects the cycle as usual.

TypeScript’s 45 source tests were successful. It confirmed self-circulation at the end of 12,000 dependence chains, 32 on independent 33 cycles within OSTFP and upper limit diagnosis, and a rejection of normal downloading. Python running and official TypeScript building are not executed. The following is to follow the tests in the report, to verify the scope of evidence that Manifest’s resource bonds are unavailable.

<a id="2026-11-28--独立した循環の集約"></a>
## 2026-11-28 — The Independent Circle.

Fixed 5.4.0 Reproducibility extended the non-circular test in Section 5 to ensure that each of the strong connective components that circulate with both SDKs returns the sight. The differences in the path within the same component are not repeated and the identification of the component is up to 16. Without recovery, the maximum number of collections is shared with reference diagnosis.

The common vector. `sdk/fixtures/reproducibility-cycles.json` With the use of two TypeScript objective tests, two components of both resources and process, with the exception of the lines that depend only on cycles, 1 maximum limit and 2 limits. Python’s running verification and the official TypeScript building are not implemented. The following is to check the diagnosis limit in a package with a large dependency chart and multiple reports.

<a id="2026-11-28--依存配列の位置と循環の診断"></a>
## 2026-11-28 — Location of dependent sequence and cycle diagnosis.

Following fixed 5.4.0 Reproducibility Section 5, both SDKs returned the JSON Pointer with the attachment to the unresolved and repeated elements of the dependent sequence. The same sequence of solved areas are used for cycle testing. Circular diagnosis includes up to 16 IDs from the actual cycle pathway, and the lines that only refer to the cycle are excluded from the pathway.

TypeScript’s objective test identified the unresolved elements, duplicates and cycles from the same dependent sequence at the same time. We also checked the relevant list of 19 categories. Python’s running verification and the official TypeScript building are not implemented. The next is to set up the range and verification vector to report multiple cycles independently.

<a id="2026-11-28--資源依存とprocess単位の診断"></a>
## 2026-11-28 — Resource dependency and process units diagnosis

Following fixed 5.4.0 Reproducibility section 5, both SDKs and Resource Dependency and Process Dependency were tested in units. The process's related reference test was independent from the dependency, so that the diagnosis of one line and the other line had not disappeared. The cycle is tested in a list of dependence that can be solved by reference. The problem line is solved except from the list.

In the TypeScript subject test, four unresolved references of resources, software, process and claim returned at the same time. We also checked the relevant list of 19 categories. Python running and official TypeScript building are not executed. The following adds the adhesive and cycle-related ID in the dependence list to the diagnosis.

<a id="2026-11-28--reproducibilityの複数所見と上限"></a>
## 2026-11-28 — Multiple views and top limits of reproductivity.

It made it possible to aggregate independent reference tests within the fixed 5.4.0 report in both SDKs. The stand-alone API top limit is specified by the calling side. The OSTFP Validator returns up to 32 cases, and if additional observations are detected, the maximum diagnosis will be made. The traditional first mistakes are also kept. Corrected the position variable error in Claim Observation in the previous Python implementation.

In the TypeScript subject test and CLI, both unresolved Claim environmental references in the same Observation were verified. The above limit 1 and 2 limits and compliance book 19 classification reference points were also confirmed. Python running and official TypeScript building are not executed. The following is to return the process and resource chart diagnosis that is aggregated in a single group to each separate point.

<a id="2026-11-28--reproducibility参照エラーの位置とcli照合"></a>
## 2026-11-28 — Reproducibility reference error location and CLI match

Following the fixed 5.4.0 reporting structure, JSON Pointer was added to both SDKs as a starting point for reporting members to the Claim, Observation, Process and Environmental Asset reference diagnosis. Diagnosis that does not belong to a single field, like a cycle, indicates the entire member. Then start the CLI of TypeScript and then start the same as SDK on the derivative package of fixed example 09. `/observations/0/claimId` I confirmed to return it. Python running and official TypeScript building are not executed. The following is to aggregate several separate reference errors with the upper limit.

<a id="2026-11-28--ostfp-validatorへのreproducibility参照検査の統合"></a>
## 2026-11-28 — Integration of Reproducibility Reference Test to OSTFP Validator

Fixed 5.4.0 `docs/REPRODUCIBILITY.md` The reference examination of the report that meets paragraphs 3 to 5, 7 to 8 was integrated into both SDK’s OSTFP Validator. ZIP, Manifest, Members, and Resource Structure After Testing `reproducibility-graph` to execute. Returns the members' names, rootpointers, diagnostic codes and details of the failure report and keep the archive and downloaded project.

TypeScript confirmed the derivative package that re-calculated Manifest by fixed example09 and only changed the Claim reference in Observation. Python running and official TypeScript building are not executed. Next, add JSON Pointer to identify the reference error in the report and return the same position with CLI and SDK.

<a id="2026-11-28--reproducibility報告書全体の局所参照検査"></a>
## 2026-11-28 — Reproducibility Report Full Local Reference Test

Fixed 5.4.0 `docs/REPRODUCIBILITY.md` Following the 3–5, 7–8 paragraphs and the corresponding scheme, we added a test API that does not require the choice of observation to both SDKs. Check the resource and process circulation, environmental asset, and local references to the process. The following project included Claim’s asset, method, process and Observation’s Claim, environment, process and evidence. Keep the original report.

TypeScript test confirmed the acceptance of fixed instance 09, original byte, unselected process cycle and unresolved claim refusal. Python’s running verification and the official TypeScript building are not implemented. The following is to call this test from the OSTFP Validator and link the viewed members.

<a id="2026-11-28--公式developへの保存と再計算時の証拠範囲"></a>
## 2026-11-28 — Proof scope of storage and re-calculation to the official develop

Connect local to the official GitHub and commit to developing standards, SDKs, documents, and tests `dbc0e26` as `develop` I pushed it. The future operations were recorded on AGENTS.md. The original ZIP of fixed 5.4.0 is in line with the pined SHA-256 and the implemented reference directory is excluded.

The equity comparison and the re-calculation of PCM errors have been added with both SDK arguments that can choose the indirect dependence, process asset and observation environment asset. Compare the bits of your selected asset before sharing the existing top limits. TypeScript test confirmed the re-calculation with environmental asset and the diagnosis of asset deficiency. Python running and official TypeScript building are not executed. The following is fixed 5.4.0 Reproducibility declaration chart to be tested by Validator without any observation choice.

<a id="2026-11-28--observationが指定する環境素材の完全バイト照合"></a>
## 2026-11-28 — The full bit of the environment asset specified by Observation.

Fixed 5.4.0 `docs/REPRODUCIBILITY.md` We checked the Environment, Software and RandomStream of Sections 3, 4, 8 and the corresponding schemes. In both SDKs, the Observation environment declared composition, software outcomes, scarcity sides, and initial status were enabled to be fully bits in individual options. It can be used without process. Each asset ID is counted only once within the common top limit, and when adding dependency tracking, environmental asset is added to the starting point. Human ratings that do not specify the environment returns an empty ID list.

TypeScript’s 44 source tests were successful. Shared asset, dependency tracking, asset byte and declare lack, the total maximum confirmed. Python’s running verification and the official TypeScript building are not implemented. The following is directly, process, observation environment’s each test range at once and the application range to report re-calculation API.

<a id="2026-11-28--process由来の素材の完全バイト照合"></a>
## 2026-11-28 — The full asset of the process.

Fixed 5.4.0 `docs/REPRODUCIBILITY.md` See Sections 3 to 5 and 8 and the corresponding scheme, implementing the option to add Process-based assets to both SDK's evidence. Except for repeated asset IDs, the length and SHA-256 are verified at the existing individual and total byte maximum. If you combine the dependent tracking option, the added asset will also be a starting point. We then tested the starting point and dependence results.

Node 24.19.0 TypeScript source tested 44 successfully. We confirmed the lack of byte, modification, total maximum and addiction tracking combinations in the target test. Python running and official TypeScript building are not executed. The following is to consider the independent scope of assets that are referred directly from the Observation environment that has no Process.

<a id="2026-11-28--processと実行環境の局所参照"></a>
## 2026-11-28 — Process and environment.

Fixed 5.4.0 `docs/REPRODUCIBILITY.md` 4th, 5th and 8th. `schema/ostf-reproducibility-1.0.schema.json` Following, both SDKs check the accessible processes referred to by Claim and Observation. Make sure that the process dependency chart does not have any cycles and solve software and fluid streams within the specified environment. The process was then added to the configuration, running files, disruptive sides and initial status asset ID in the resource book. The results of the test reference. `provenance` I return it.

In 44 TypeScript source tests, we verified unresolved references to arrival order, cycle, software and sides. Python’s running verification and the official TypeScript building are not implemented. The next project is to call out the resources derived from the Process and to design and verify the API and upper boundaries that are clearly included in the full byte match.

<a id="2026-11-28--観測証拠の間接依存素材"></a>
## 2026-11-28 — The indirect asset of observation evidence.

Fixed 5.4.0 `docs/REPRODUCIBILITY.md` 3 and 5 and 8. `schema/ostf-reproducibility-1.0.schema.json` The `Resource.dependencies` Along with that, the option was added to match the full byte of the dependent asset that reaches directly from both SDKs. Shared dependency is counted only once per ID and applies the existing individual and total byte maximum. The cycle judgment reused the resource graph testing of the package. Then, we returned the starting point ID and the dependent ID of each asset for audit. The existing calls make a direct connection to the traditional.

44 TypeScript objective and source tests were successful. Common dependency, total maximum boundaries, supply jobs and lack of declarations, cycle and audit results were confirmed. We have checked the relevant list of 19 categories. Python running and official TypeScript building are not executed. The following is the 5th standard. `Process` and the local observation of the environment.

<a id="2026-11-28--外部手法評価プロトコルの証拠照合"></a>
## 2026-11-28 — External methods and assessment protocols.

Fixed 5.4.0 `docs/REPRODUCIBILITY.md` Chapter 3, 7 and 8 `schema/ostf-reproducibility-1.0.schema.json` In the same way, both of the SDK’s evidence. `methodResourceId` and `protocolResourceId` I added it. The asset combines the full byte within the existing byte maximum and keeps the original report and asset. The judgment of man. `human-decision` Ask and return the original question. As a subsequent project, we added processing to verify the integrity within the report from measurement values, units and sharp values of the methods ⁇ . Execution of the method and repeatability verification of the measurement values remain externally.

In TypeScript’s source test, we found a lack of external asset, modification of the same size, discrepancy of judgment basis, lack of reporting values, consistency, discrepancy, and units difference. Python running and official TypeScript building are not executed. The following is to use the resource dependency chart in Section 5 to treat the full bit of dependency that comes directly from the asset as a different scope of testing.

<a id="2026-11-28--pcm誤差の再計算と測定記録の照合"></a>
## 2026-11-28 — Re-calculation of PCM errors and measurement records.

Fixed 5.4.0 `reference/ostf-5.4.0/docs/REPRODUCIBILITY.md` 6.3 and 6.4 and 8 of the same edition. `schema/ostf-reproducibility-1.0.schema.json` I saw it. Both SDKs implemented an API that re-calculates the maximum absolute error and RMS error from 16-bit PCM WAVE using the specified decoder. Verify the full bit and decoding declaration of the asset supplied and handle the entire, common window and individual frame window. As a subsequent project, Measurement’s values, units, frame numbers and channel numbers were also implemented. The comparative unit is a normalized stretch and returns the re-calculated state and the matching results of the measurement record separately.

Node 24.19.0 has successfully tested 44 TypeScript sources. The common vector. `sdk/fixtures/pcm-observation-comparison.json` Maximum error 0.5, RMS about 0.3535533905932738, range selection, upper limit, metadata disconnection were confirmed and measurement range consistency, disconnection and irregularities were also confirmed in the target test. Python Runtime and the official TypeScript Build are not implemented. Next is a fixed standard. `identified-method` and `human-protocol` The external results and the reporting content are combined, and the information belongs to the implementation and human assessment.

<a id="2026-11-28--等価比較の測定記録との照合"></a>
## 2026-11-28 — Comparison of the comparison record.

Fixed 5.4.0 `REPRODUCIBILITY.md` The 8th and `ostf-reproducibility-1.0.schema.json` The `Measurement` Reference and independent re-calculation of both SDKs, to verify the comparative species, units and false values of the corresponding measurement records. Lack, type and units failure, multiple candidates, consistency, and disagreement include in the result. Repeat the contradiction with the report state and the original report does not change.

Node 24.19.0 has been tested for 44 successful sources. Using the test-specific derivative report made from fixed case 09 the measurement value is consistent with re-calculation but the report state is contradictory case, number 0, unit difference, comparative species difference, and repeated measurement. Python and the official TypeScript build are not implemented. In the subsequent research, it was confirmed that existing PCM processing mainly dealt with asset and frame information testing. The following defines the input and decoding conditions that can re-calculate the PCM errors in paragraphs 6.3 and 6.4 of the fixed standard.

<a id="2026-11-28--reproducibilityのバイトjson値比較"></a>
## 2026-11-28 — Reproducibility byte JSON comparison

Fixed 5.4.0 `REPRODUCIBILITY.md` Section 6.1 and Section 6.2 `ostf-reproducibility-1.0.schema.json` Based on the proof asset, both of the SDK `bytes-equal` and `json-value-equal` Added the API to re-calculate. Handles byte range, JSON Pointer, local ID and replace the report status and re-calculation results. There is no comparison reference. `preserved-result` The job comparison will identify the entire object.

Node 24.19.0 has been tested for 44 successful sources. It was confirmed that the JSON in the fixed case 09 separate label is incompatible with the byte and is compatible with the JSON value. Range and local ID selection, duplicate ID, number losing accuracy, false Unicode also tested. Python and the official TypeScript build are not implemented. The following is to match the comparative types, units and values included in the Measurement report with the re-calculation result.

<a id="2026-11-28--observationの対象証拠素材の直接照合"></a>
## 2026-11-28 — Observation objects and proof assets.

Fixed 5.4.0 `REPRODUCIBILITY.md` 3 and 8 and `ostf-reproducibility-1.0.schema.json` The `Subject`、`Observation`、`Resource` On both SDKs. `met`／`unmet` The reported Observation objects, comparative references, mandatory assets, and attached evidence matched the length of supplied full-bite SHA-256 . The same asset ID is counted only once, and the observer and the date and reference to the environment are also checked. The results of the report are not re-calculated and the scope of testing is limited to direct asset bonds.

Node 24.19.0 has been tested for 44 successful sources. Fixed case 09 is a test-specific derivative data, with the repeated elimination of assets, asset deficiency, change of the same length, total byte maximum,`not-run` confirmed the rejection. Python and the official TypeScript build are not implemented. Next, re-calculate the standard byte comparison and JSON value comparison criteria using a complete target asset.

<a id="2026-11-28--implementation-profileの証拠参照照合"></a>
## 2026-11-28 — The Implementation Profile.

Fixed 5.4.0 `IMPLEMENTATION_PROFILES.md` The 9th and `REPRODUCIBILITY.md` See Section 8 and link the SHA-256 byte head of the evidence document supplied with both SDKs, adding an API to solve Reproducibility 1.0 Claim or Observation with record ID. Observation verifies references to Claim in the same report. The external report returns the result of full job-conformity and does not interpret the content.

44 source tests in Node 24.19.0 were successful, and the subject test that added the same length modifications was successful. The fixed number 07.09 `authored-fixture` and `not-run` It confirmed the refusal to keep, reference pre-type other disconformities and executed fixture. Python and the official TypeScript build are not implemented. The following is to specificate the evidence and objects of the report of execution, independent assessment and human judgment.

<a id="2026-11-28--implementation-profileの単一offer要求照合"></a>
## 2026-11-28 — Implementation Profile Requirements

Fixed 5.4.0 `IMPLEMENTATION_PROFILES.md` Following the 7-10 sections, we added API that corresponds to one offer that specified the requirements module, family version, action and number conditions to both SDKs. Find the claims that meet each line of requests and match the upper limit and corresponding values. If the limit limit is not determined, if the required maximum limit is not declared, the specific production offer is not resolved. The use of dependency and the consistency on the declaration shall be treated separately.

Node 24.19.0 has been tested for 43 sources. Fixed case 07 consistency, error of version, unannunciated operations, upper limit violations, operations only on other Offers, unavailable dependence and generated Offers unresolved. Python and the official TypeScript build are not implemented. Next, the processing will continue to match the full bit of the report provided by the calling party with evidence reference.

<a id="2026-11-28--implementation-profileのoffer条件"></a>
## 2026-11-28 — Implementation Profile Offer Conditions

Fixed 5.4.0 `ostf-implementation-profile-1.0.schema.json` The `Limits` and `IMPLEMENTATION_PROFILES.md` In line with paragraphs 7 and 8, both SDKs make sure that the Offer itself and reference Claim correspond to the upper limits and correspondence values. Returns the minimum and corresponding aggregate of the number top limit and clarifies the empty items. Dependency will repeat the part of that Offer and reference Claim only with ID and keep its availability at the time of declaration.

43 source tests in Node 24.19.0 succeeded, confirming a more strict upper limit, an accumulation of only 48 kHz, the disconnection of channels, the separation with different Offers, the repeated elimination of dependence and the refusal of unlawful restrictions. Python and the official TypeScript build are not implemented. The following is when you specify the family, operations and numerical conditions required, go to the project that meets or matchs the requirements of a single offer.

<a id="2026-11-28--implementation-profile-10の宣言検査"></a>
## 2026-11-28 — Implementation Profile 1.0

Fixed 5.4.0 `ostf-implementation-profile-1.0.schema.json` and `IMPLEMENTATION_PROFILES.md` Based on Sections 2, 6 and 9, I added API to both SDKs. Maintain the full bite of the input, declared operations and scope, Claim-Offer dependence. Repeat local IDs, refuse reported observations based on reference, family version range, unlimited bounded, claim reference only. Obtaining or confirming external evidence is not included in this test.

43 source tests in Node 24.19.0 were successful. The fixed number of jobs. `authored-fixture` The maintenance, reference, version scope, scope and basis failures were confirmed and the subjects test included in the results was also successful. Python and the official TypeScript build are not implemented. The following is to match the Claim and limitations within the same Offer, and to detect the conditions that do not match.

<a id="2026-11-28--固定07チェックポイントの共通バイト検査"></a>
## 2026-11-28 — Fixed 0.7 checkpoint common job test.

Both SDKs use the same input. `sdk/fixtures/baseline-session-checkpoint.json` I added it. Score, prepared snapshots, and reception events, including Japanese, were kept in the UTF-8 original byte and created SHA-256 with product code and independent assembly, short after preparation and long after the event reception. Cut, excessive length, version gap, empty records, replications of receipt records, and score modifications have been added to both the bonding download and update tests.

42 source tests in Node 24.19.0 were successful, and the subject test after the addition of the Score Modification Case was successful. The total bidding agreement with the common expectations and the refusal of each damage case were confirmed without additional writing. Python and the official TypeScript builds are not implemented, and the results of running between languages are not confirmed.

I have verified the standard documents for the next project. Fixed 5.4.0 `IMPLEMENTATION_PROFILES.md` Sections 6 to 9 address family, version, operation, scope, dependence and evidence individually. On the other hand,`sdk/SCOPE.json` It is an independent development record and has no official Profile ID. Next is fixed. `ostf-implementation-profile-1.0.schema.json` Start with a check to read the statement safely.

<a id="2026-11-28--固定07履歴の条件付き保存"></a>
## 2026-11-28 — Fixed 0.7 with the condition of history.

Fixed 5.4.0 status revision and re-send rules and trial transfer draft based on both existing SDK `EfficientCheckpointStorage` Added the API used. Score, prepared snapshots, and receiving events are saved in the original bit and checked again when reading. The competition keeps the stored history and returns it, and the equivalent return is not written. If the answer is lost, verify the confirmation with the existing full-bit ratio.

Node 24.19.0 41 source tests were successful. Confirmed competition against SQLite, accepted re-send, match from response loss, and retaining bits after re-start. Python and the official TypeScript build are not implemented. The following is to combine the storage format of both languages with common test data and verify the false frame and rejection of the booklet.

<a id="2026-11-28--固定07の状態履歴検証"></a>
## 2026-11-28 — Fixed 0.7 status history verification

Fixed 5.4.0 `ostf-distributed-session-0.7.schema.json` and the inherited “Event and authority” rules are the basis for an API in both SDKs that validates state history from a prepared snapshot with no position. It shares existing authentication, Score pin, event and retry checks. It computes revisions, Visits, clock domains and participant Track assignments in acceptance order. It bounds the input count, total bytes and Visit traversal and retains the original bytes of each event on first acceptance.

Node 24.19.0 41 source tests were successful. Start, discount, Visit shift, stop after re-sending and different clock domains, new state events after stop were confirmed. Python and the official TypeScript build are not implemented. Toward sustainability, the conservation proposals using the existing storage version comparison and one-stop update were listed in the transition draft.

<a id="2026-11-28--固定07の受理済みイベント再送"></a>
## 2026-11-28 — Fixed 0.7 accepted event re-send

In accordance with the regulations of fixed 5.4.0 inheritance "Event and authority" and accepted event re-selling, both SDK receipt checks have added a argument that gives the original host book. The publisher, session, and score are matched and accepted modifications and the same ID's JSON values are verified and then returned. Return keeps the current modification and returns the full bit of both entries. The same identity is different. `SDK.IDEMPOTENCY_CONFLICT`An old repair without the book. `SDK.STALE_ARTIFACT` to be.

41 source tests in Node 24.19.0 were successful, confirming an old event that did not pass the same value, verification failure, content collision, and recordings with emptiness and order changes. Python and the official TypeScript build are not implemented. Next, add a fixed 0.7 receipt transfer calculation and verify the status of permissions, visits, clocks, and percentages by multiple events.

<a id="2026-11-28--固定07の状態イベント内容検査"></a>
## 2026-11-28 — Fixed 0.7 status event content test.

Fixed 5.4.0 `ostf-distributed-session-0.7.schema.json` The `sessionStateChangedPayload` and `position`The event and authority. In both SDK receipt checks, the participants with the partition track, limited Visit position, clock uncertainty, effective pace and returned the type of start, visit change, partition and stop. It has also been corrected the conditional text error in Python that was included in the previous work.

Node 24.19.0 has 41 source tests. Unknown Track, Visit's sourceTick disintegrated, Score and different pace, not existing calendar dates refused. Python and the official TypeScript build are not implemented. The following is to implement a history matching the accepted event ID and complete JSON value after accreditation and score pin verification.

<a id="2026-11-28--固定07の状態イベント受信照合"></a>
## 2026-11-28 — The 0.7 state event receipt.

Fixed 5.4.0 `ostf-distributed-session-0.7.schema.json` Based on the "Event and Authority" we added an API to both SDKs that match the external framework of the 0.7 state event. Trusted permission snapshots, certified publishers, participants bookbooks, score full job, limited plan, hosts current modifications match and keep the original 3 entries. Added an example of the re-edited state event to be seen on the receiver side.

Node 24.19.0 41 source tests were successful. In case of permission disconformities, old modifications, and only the score end changed, the false publisher refused. Python and the official TypeScript build are not implemented. The following is the status event’s payload check and the recipient’s history contract to deal with the re-sending of the accepted ID.

<a id="2026-11-28--distributed-07再発行のスキーマ検査経路"></a>
## 2026-11-28 — Distributed 0.7 re-publishing schema testing pathways

`tools/check_native_draft_schemas.mjs` It added a fixed 0.7 scheme SHA-256 to be downloaded in line with the bookbook and the SDK output preparatory snapshots and the start-up, visit change, assignment change and stop checking cases. The scheme only uses a fixed version on another AJV instance. Both SDK tests added evidence of repeated and unused, unlimited clock uncertainty, and unnecessary tick refusal to the location event.

The target source test in Node 24.19.0 successfully verified the scripts of the scheme testing. AJV 2020 modules, Python, and TypeScript compilers are not available in this environment, and the fixed 0.7 output verification by AJV, Python run and official buildings are not implemented. The following is to arrange the rules for receiving and re-testing of output fixed 0.7 events, score pin, and repeated events.

<a id="2026-11-28--distributed-sessionライフサイクルの07再発行"></a>
## 2026-11-28 — Distributed Session Life Cycle 0.7

Fixed 5.4.0 `ostf-distributed-session-0.7.schema.json` The `event`、`position`、`sessionStateChangedPayload` In combination, both SDKs have added an API to exit the trial life cycle as a new 0.7 session. Combined with certified publishers, bookbooks, test history and 5.4 projection scores. Start/Visit changes involve the user’s clock uncertainty, and the user’s Performance Tick is required for allocation/stop. Stop Tick comes out as an observation context and re-send is aggregated into one accepted event. Returns the input record and the re-publishing results.

41 source tests in Node 24.19.0 were successful and the target test, which added a dedicated assertion to stop, was successful. UTC conversion, decommission and Visit exchange, stop, and lack of evidence confirmed refusal. Python is running, fixed 0.7 output testing by AJV, and the official TypeScript building is not performed. The following is to check the re-published snapshots and all event types with a fixed 0.7 scheme.

<a id="2026-11-28--再生中の割当解除とイベントスキーマ"></a>
## 2026-11-28 — Repair and event schema.

Fixed 5.4.0 `ostf-distributed-session-0.7.schema.json` The `sessionStateChangedPayload` Based on the 4 types of experimental events. `native-session-event.draft-1.schema.json` It is clearly added to the subject of schema production and structural testing. In both SDK tests, Visit created a history of moving forward after the discount and the same byte re-sending during play.

Node 24.19.0 has successfully tested the target source. The reboot did not consume any modification and the pre-distribution clock anchor was ⁇ ined. The tool generated 18 schemes out and joined the reference point. Structural testing in AJV, Python running, and official TypeScript building are not performed. The following is to compare the fixed 0.7 Event acceptance rules and the method of matching the trial event, and to determine the scope of records that can be clearly converted.

<a id="2026-11-28--distributed-sessionのtrack割当変更"></a>
## 2026-11-28 — Distributed Session Track Rate Changes

Fixed 5.4.0 `ostf-distributed-session-0.7.schema.json` The `sessionStateChangedPayload` Based on the "Event and Authority" he added any participant book to both SDK and trial snapshot schemes. Authority authorities issued. `assignmentChanged` Replace the Track list of participants on a fixed register during preparation or play. Keep the Visit and watch and refuse the operation to replace the initial booklet with a 5.4 projection of the prepared snapshot.

41 source tests in Node 24.19.0 were successful, and the subject test confirmed the consistency of the record during the projecting was successful. Provision updates, unknown participants, track, positioned assignments, and publishers have confirmed the refusal to disconnect. Python and the official TypeScript build are not implemented. The following is the discharge of the distribution during play and the anchor-reform of the subsequent event, in a continued trial life cycle.

<a id="2026-11-28--distributed-sessionの前方visit切替"></a>
## 2026-11-28 — Distributed Session to Visit

Fixed 5.4.0 `ostf-distributed-session-0.7.schema.json` The `sessionStateChangedPayload` and inheritance. `COMPLETE_MANUAL.md` Based on the "Event and authority", both SDKs extended the trial shift that was limited to neighboring Visit to any front Visit. Fixed limit plan order and the beginning anchor of arrival. Reverse, switch to the same Visit, refuse the unannowned subject. Update the description of SDK and draft.

In the Node 24.19.0 target test, the source Tick returned to the 1st → 3rd Visit's skies, accumulated Tick and modified updates, reverse and unreclamated Visit's refusal. Python running and official TypeScript building are not executed. Next is a fixed version. `assignmentChanged` The participants of the trial check the differences in the register, and specificate the authority and share agreement.

<a id="2026-11-28--distributed-sessionのイベント再送"></a>
## 2026-11-28 — Distributed Session Event

Fixed 5.4.0 `SPECIFICATION.md` The 2nd and 10th,`schema/ostf-distributed-session-0.7.schema.json`、`COMPLETE_MANUAL.md` It is a “event and authority” in the world. In both SDK’s trial life cycles, the accepted event’s full bit re-sending was stopped and it was adjusted to be treated as accepted. Repair does not update the state version or even before the event and if the bits are different with the same ID. `SDK.IDEMPOTENCY_CONFLICT`If you use the new ID in the old state. `SDK.STALE_ARTIFACT` I return it. The number and size limit is also applicable to re-send.

In Node 24.19.0, one target test was successful. After the restart, the order of the previous event and the bits, the empty only changed the same ID, the new old event confirmed. Python and the official TypeScript build are not implemented. The next is to combine the trial's neighboring Visit migration with the fixed version's front skies.

<a id="2026-11-27--special-tracksの移行事前診断"></a>
## 2026-11-27 — Pre-transitional diagnosis of Special Tracks

Fixed 5.4.0 `COMPLETE_MANUAL.md`The test based on Sections 2 to 5 of Special Tracks Profile 1.0.0 was linked to the transition pre-resolution of both SDKs. The single core returns a special diagnosis, OSTFP. `plan-migration` and `migrate-draft` The same input ID, the same score pass.`/specialTracks`Report the diagnosis, including the collision point, in JSON. Keep the input ZIP and if it is not transmitted, no output ZIP will be created.

Node 24.19.0 successfully tested 41 source tests, confirming CLI’s end code 1, diagnosis, input retention and output absence. Python running and official TypeScript building are not executed. Next, check the boundaries of the transfer and trial life cycle of the Distributed Session 0.7 in light of the booklet and fixed standards.

<a id="2026-11-27--special-tracksの試作移行と54逆投影"></a>
## 2026-11-27 — Special Tracks test transition and 5.4 reverse projection

On both SDK's single core and OSTFP test transition and reverse projections, Special Tracks reference and ID collision testing were applied. Fixed 5.4.0 `COMPLETE_MANUAL.md`“Special Tracks Profile 1.0.0” Sections 2 to 5 and the preservation conditions of the trial transition draft are based. In TypeScript’s derivative example, 5.4→Test→5.4 Score matched in full byte and the original OSTFP from history is also confirmed to be restored in full byte. The conflict with the other title ID was rejected both at the time of transition and at the time of reverse projection.

Node 24.19.0 41 source tests were successful. Python equivalent tests are described, running and official TypeScript builds are not executed. Next, this rejection reason is displayed in the Converter’s predecession so that the user can identify the solution before it comes into force.

<a id="2026-11-27--任意core機能のid宣言と局所id"></a>
## 2026-11-27 — An arbitrary core function ID declaration and local ID

fixed `schema/ostf-5.4.0.schema.json` and `COMPLETE_MANUAL.md` In line with the 11th, 73-78th paragraphs of the Core, he added the phrase Library, Presentation, Clip Choices, Generation Process and Scale of the song to both SDK’s Special Tracks Collision Test. The conflict message includes the JSON Pointer in the declaration section. Notes, opactic document IDs and reference IDs in the Phrase Template are not treated as a collision.

In Node 24.19.0, one target test was successful. Conflict with Template, Role Definition, Candidate, Local Notes, Document ID and Reference confirmed the same name permission. Python and the official TypeScript build are not implemented. Following is the 5.4→6.0 trial→5.4 path to investigate whether you can keep Special Tracks and Voice and check the read back Core references.

<a id="2026-11-27--段階別validatorのspecial-tracks検査"></a>
## 2026-11-27 — Special tracks of Validator

Both SDK phase OSTFP Validator and single Core CLI `special-tracks` I added it. Take Group is checked after and passes to Interchange. fixed `schema/ostf-5.4.0.schema.json` The declaration was dismantled and added to the subject of the song's separate topics, credit, harmonization changes, sound curves, phoneme, history records, etc. The fixed version. `COMPLETE_MANUAL.md`“Special Tracks Profile 1.0.0” Section 2 and inherited Core’s “11. Based on Global Core ID Uniqueness.

In TypeScript's objective test, it confirmed the normal OSTFP passing and stage diagnosis due to collision with the song's subtitles and the complete ZIP byte retention. Python and the official TypeScript build are not implemented. The following is to establish the rules for distinguishing declarations in the phrase Library, Presentation, and Clip Choices from local ID and reference.

<a id="2026-11-27--special-tracksの所有関係とostfp往復"></a>
## 2026-11-27 — Special Tracks' Property Relationships and OSTFP Travel

Fixed 5.4.0 `COMPLETE_MANUAL.md`“Special Tracks Profile 1.0.0” Sections 2 and 4 and inherited Core’s “11. Based on the Global Core ID uniqueness, we shared the reference processing of Voice, Alignment and VocalPerformance with the existing test Core in both SDKs. The ID of Special Tracks is in line with the core declarations such as Notes, Clip, Direction, Voice and Visit. Extensions or IDs, reference objects in other profiles themselves are not added to this link.

Node 24.19.0 successfully tested 41 sources and the target test after adding the OSTFP travel case was successful. Note ID collision, unknown VocalPerformance's Notes, OSTFP travel confirmed the full score byte. Python and the official TypeScript build are not implemented. Next, connect to the step-by-step Validator and remove the Core ID declaration point from a fixed scheme to supplement the unsatisfactory declaration.

<a id="2026-11-27--special-tracks参照検査"></a>
## 2026-11-27 — Special tracks review.

From 19 family records, we started with Special Tracks, which had a unique test that was unregistered. Fixed 5.4.0 `COMPLETE_MANUAL.md`“Special Tracks Profile 1.0.0” Sections 3 to 5 `schema/ostf-special-tracks-1.0.schema.json` Based on both SDKs, the lyrics documents and Voice Filter, Vocal Declaration, and the Corus to Vocal references are tested by APIs were added. Keep the original core job.

In Node 24.19.0, one target test was successful. The previous reference confirmed the refusal of Voice, which belongs to different lyrics documents, and the Lyrics declaration could not be a member of the Choras. Python is running and the official building is not implemented. Next, we will check the identity conflict with the whole Core and the ownership relationship of VocalPerformance and go to the package’s return confirmation.

<a id="2026-11-27--生成候補の採用前依存検査"></a>
## 2026-11-27 — Dependency Testing Before Applying a Candidate

It was confirmed that both the standard generating candidate and Render replacement candidate’s adoption API reached a common result verification before storage. If any external asset remains to the candidate, send the correct Contexte ID. `SDK.UNRESOLVED_RESOURCE` Back and added to the test of both SDK that SQLite checkpoint version, full byte of the project, and recruitment reset are the same. The specification is based on a fixed 5.4.0. `COMPLETE_MANUAL.md`“3.2 History-free context snapshot” and the test transfer draft dependence conditions.

In Node 24.19.0, one target test was successful. Python running and official TypeScript building are not executed. The following is to review the verification, documentation and implementation that are not available for public preparation on the 19 family's standard inheritance and trial response from the register.

<a id="2026-11-27--試作context証拠と生成利用時の依存検査"></a>
## 2026-11-27 — Testing Context evidence and dependence testing during production use

Fixed 5.4.0 `COMPLETE_MANUAL.md`Checked “3.2 History-free context snapshot” against the 6.0 migration draft. Both SDKs preserve the complete byte identity of prototype Context evidence. When using it as the basis for a request or as a result, they reject external assets, unbound declarations, unresolved asset uses and opaque required documents. For a derived ZIP with an optional external asset, evidence verification succeeded. Creating a request or result produced `SDK.UNRESOLVED_RESOURCE` The test was added to both languages.

Node 24.19.0 has been tested for 40 sources. After the return case added, one target test was successful. Python and the official TypeScript build are not implemented. The following is to verify the scope of dependency testing applied at the test candidate’s recruitment entrance and to be reflected in the correspondence book for the candidate.

<a id="2026-11-27--generation-exchangeと試作移行の閉包確認"></a>
## 2026-11-27 — Generation Exchange and Test Transfer.

From Fixed Examples 10 and 11, the derivative examples were created in both languages, adding a declaration of the unbinded factor that is not used in graph to the DSP of the entrance. They added tests to re-calculate the digest and length of the submit and to ensure that all existing graph references can be resolved. Fixed 5.4.0 `COMPLETE_MANUAL.md`3.2 History-free context snapshot is a common test, which includes TypeScript Submit and 6.0 Trial Contexts. `SDK.UNRESOLVED_RESOURCE` I returned it.

Node 24.19.0 has been tested for 40 sources. After the transition of the assassination, one target test was successful. Python and the official TypeScript build are not implemented. Next, the scope that is proven by external Context evidence of the 6.0 trial that is created directly complies with the conditions applicable to the closed 5.4 snapshots of the transitor.

<a id="2026-11-27--組み込み生成スナップショットの閉包"></a>
## 2026-11-27 — Integrable production snapshot package.

A derivative example that added any external asset description to the fixed case 10 injector Manifest was created in both languages. Updated the external Manifest and Generation ZIP hash length and ⁇ ined the traditional music asset, TypeScript’s step-by-step Validator `SDK.UNRESOLVED_RESOURCE` I checked it back and kept the entrance. Fixed 5.4.0 `COMPLETE_MANUAL.md`Following the "3.2 History-free context snapshot", both SDK's Generation Exchange and Validator shared reading routes, which also required internal binding for declared assets without reference.

Node 24.19.0’s 39 source tests were successful. Python and the official TypeScript build are not implemented. The following is to verify the rejection of the Exchange path directly in the derivative case that has an declared asset without reference and to verify the response with the closing test of the 6.0 trial transition.

<a id="2026-11-27--生成コンテキスト照合と親の任意外部素材"></a>
## 2026-11-27 — Generate context and parents' unfortunate asset

Fixed Manifest 1.4's external asset description does not contain any information about the property documents. The SDK is unresolved by the parents. `onMissing: "warn"` It was left in the test results and modified to verify the assets required from the music owners' internal bonding. The rejection of snapshots with external asset remained. The basis is fixed. `schema/ostf-package-manifest-1.4.schema.json` The `#/$defs/externalAsset`、`GENERATION_INTEGRATION.md` The fifth and `COMPLETE_MANUAL.md` 3.2 History-free context snapshot.

TypeScript confirmed the rejection in case of adding any external descriptions to parents in fixed case 10 and except for internal binding of the DSP factor. Node 24.19.0’s 39 source tests were successful. Python tests are described, running and official TypeScript builds are not executed. The following is the derivative case that puts the external description on the side of the snapshot, and returns the requirements of closed dependence.

<a id="2026-11-27--生成コンテキストのdsp素材差分"></a>
## 2026-11-27 — Difference in DSP asset in the generating context

From fixed 5.4.0 example 10, one changed the FIR factor of parents and added the derivative case to both SDK tests that co-actualized DSP resources, Manifest assets, and SHA-256 of DSP documents. Score, Production, Expression and the original snapshots. Both parents and snapshots have the same resource ID to be resolved in different byte lines, and the Validator is `SDK.STALE_ARTIFACT` I returned it. Based on `docs/GENERATION_INTEGRATION.md` The fifth verse.

Node 24.19.0 has successfully tested 39 TypeScript sources. Python and the official TypeScript build are not implemented. The following is to compare the unresolved unresolved asset only to the parent's history and the music-dependent case according to the fixed Manifest scheme.

<a id="2026-11-27--固定版ostfpの生成コンテキスト照合"></a>
## 2026-11-27 — Fixed version of OSTFP.

Fixed 5.4.0 `docs/GENERATION_INTEGRATION.md` The fifth and `schema/ostf-generative-music-1.1.schema.json` Based on both SDKs, the step-by-step Validator added generation-context. Share existing dedicated APIs with fusion processing and use the same parent project after structure and reference testing. In case of failure, return the document pass, JSON Pointer, and SDK diagnostic code and keep the full byte of the input ZIP. There are no changes to the norms that are inherited.

In the source CLI of Node 24.19.0, fixed case 03.04.05.09/10/12 passed without diagnosis. 10 and 12 reached the generation-context. It added derivative examples that changed only the Parent's Expression from fixed example 10 to both language tests. TypeScript source tested 39 successfully, with a derivative example. `SDK.STALE_ARTIFACT` I checked the entry work. We also checked the 19th family book. Python’s run and official TypeScript build are not implemented. The following is to use the varied derivative case only of DSP’s dependent asset to verify if each bonding is valid.

<a id="2026-11-27--試作履歴スナップショットの復元"></a>
## 2026-11-27 — Recovery of Snapshot.

Choose the test OSTFP with history ID to both SDKs, adding an API that combines the individual ZIP top limits and identifiers to return the original full byte. The restore-snapshot of the Converter writes the result in the existing exclusive output procedure. It is an operation that specifies the history of the trial version and the transition source of the fixed version is treated with restore-source.

After the offline introduction of the npm package using the Node 24.19.0's experimental transpillar, history recovery, non-existing IDs, existing output rejection, and broken Render history tracking were confirmed. Python and the official build are not verified. The following is to lay down the release preparations of each standard family and address the lack of high-priority compatibility.

<a id="2026-11-27--render来歴の段階追跡cli"></a>
## 2026-11-27 — Render Tracking Stage

The converter of both SDKs added trace-render DRAFT.ostfp RENDER_ID [--max-hops N]. With the existing history test, score editing and transition, limiting the number of ZIP scores, accumulated archive lengths, and accumulated extension lengths. It reaches the fixed version, unconnected history, divides the match to the middle of the way in state and returns the matched section and diagnosis with JSON.

38 TypeScript source tests were successful. In fixed case 05's derivative case, three stages of history, one stages of upper limit result in the way, unconnected, negative argument rejection, and the maintenance of input byte were confirmed. There is no Python run time. Python and the official build are not verified. The following is to verify the complete job recovery of the installed route and test history.

<a id="2026-11-27--不正render来歴の配布cli検証"></a>
## 2026-11-27 — Fake Render Distribution History CLI Verification

From the existing test replacement examples, the Production digest is active but Render does not exist, created a derived ZIP that indicates history ID and added to the installed CLI smoke verification. The CLI of both SDKs will return the invalid and SDK diagnosis with JSON, even if they can not start the history of the package and otherwise. In this case, the document pass and pointing will be null.

We introduced the npm package using the Node 24.19.0’s experimental transpillar locally and confirmed false history ID, no transition record, package version difference and input maintenance. Python and official TypeScript buildings are not verified. Next, add a CLI to read the Render history with multiple history.

<a id="2026-11-27--移行済みrenderのcli照合"></a>
## 2026-11-27 — The CLI of the Render.

Added verify-render-migrations DRAFT.ostfp to both SDKs Converter. The transition derived Render records are combined with the existing one-set Validator and returns the original ID, ZIP history of the verified Render and the stored output identification and diagnosis with JSON. If there is no identifiable record, the absent will be returned. No output files or re-rendering occur.

38 TypeScript source tests were successful. Fixed case 05 derivative re-publishing Render in SDK results and CLI results consistent, the full bit of the input ZIP ⁇ ined, the absence of transition records were confirmed. There is no Python run time. Python, official build, and unusual history CLI tests are not verified. The following extends the diagnosis of ill-history and the verification of distribution.

<a id="2026-11-27--converterのaudio-render再発行オプション"></a>
## 2026-11-27 — Audio Render re-publishment option for Converter

I added --reissue-audio-renders to both SDK’s plan-migration and migrate-draft. Include the plan and output JSON choices. --archive-reproducibility is writtenly accepted and refuses to repeat the same option. Using the negative assessment of the existing trial transition and retain the backed output byte and former ZIP during re-publishing.

There were 38 source tests for TypeScript. Based on fixed case 05, the Audio Model derivative case confirmed default refusal, explicit re-editing, full output consistency of SDK and CLI, and repeated criterion refusal. There is no Python run time. Python and the official build are not verified. Next, add a path to read and verify the history of the transferred Render with CLI.

<a id="2026-11-27--converter-cliでの計画確認と試作移行"></a>
## 2026-11-27 — Converter CLI Planning Verification and Test Transition

In both SDKs, the Converter added plan-migration and migrate-draft. Includes JSON transitional identifier, target version, transitionability, and diagnosis. If the evidence is required to be re-published on the default route, it can not be outputed and only the explicit Reproducibility documents can be registered with --archive-reproducibility. When creating, use the existing exclusive output process.

Fixed case 09's default rejection, plan and transition with explicit historization, the full byte recovery of the former ZIP was carried out in Node's source CLI. After the offline introduction of the npm package using experimental transpills, the transfer, rejection and restoration were confirmed. TypeScript Build and Python are not verified. The following is to check the CLI and fixed examples that can clarify the re-release of Audio Render.

<a id="2026-11-27--converter-cliでの移行元復元"></a>
## 2026-11-27 — Converter with CLI.

Added the restore-source DRAFT.ostfp OUTPUT to both SDK's ostf-convert. Apply the independent default ZIP upper limit to history and issue the tested original ZIP. Using the same exclusive output processing as the existing Converter to include history ID and the original ZIP ID in the successful report.

We introduced the local npm package using Node 24.19.0's experimental transpillar offline and confirmed the installed Validator, original extract, full byte recovery of the transitor ZIP, and existing output rejection. Official TypeScript Build, Python Runtime and wheel confirmation is not performed. Next, add the CLI pathway to create a test ZIP from the verification of the transition plan.

<a id="2026-11-27--共有素材の保持と移行元zipの復元"></a>
## 2026-11-27 — Keeping the shared asset and recovering the ZIP.

Both SDKs identified the 1.4.0 OSTFP originally from the Migration.sourceHistoryId of the test OSTFP and added an API that returns full byte on another ZIP upper limit and identification subconnection. In the fixed case 09 derivative case, Reproducibility and Score resources were bound to the same asset, confirming that only Score assets could be solved in the current collection even after history. The dedicated asset remains in the ZIP history.

38 TypeScript source tests were successful. Fixed and derived cases have confirmed the restore byte consistency and the internal ZIP top limit exceeding. There is no Python run time. Python and the official build are not verified. Next, connect the Converter CLI and the ZIP backup to the verification of the distribution.

<a id="2026-11-27--reproducibility履歴と新規対象の分離"></a>
## 2026-11-27 — Reproducibility history and separation of new objects

Following the fixed 5.4.0 REPRODUCIBILITY.md and the test history rules, the two SDKs have added a transition option to keep the expressly specified Reproducibility document to the former ZIP. Remove from the current collection of the test version the old documents, bonds, and other bond assets that are not shared with documents. External evidence of new objects has new IDs and unknown, and does not re-recognize the old observations. The default rejection will continue.

38 TypeScript source tests were successful. Fixed case 09 confirmed the new evidence, the identification of the former document, the complete byte of the former ZIP, and the historization of the dedicated asset. There is no Python run time. Python and the official build are not verified. Next, add to the retention of the shared asset and set a pathway to clearly remove the original ZIP.

<a id="2026-11-27--expression履歴不一致と後続候補の検証"></a>
## 2026-11-27 — Expression history failure and subsequent candidate verification

Added a derivative test of both SDK's fixed examples 12. Expression reports in the history ZIP are missing or modified, and even if the Manifest and history digest are combined each, the candidate will refuse to remove the current report. The candidate who clearly retained history from a fixed example, created the following note change candidate from the adopted results and confirmed that the full job of the original history ZIP matched.

38 TypeScript source tests were successful. There is no Python run time. Python and the official build are not verified. The following is the preparation for the observation history of Reproducibility in fixed example 09 and the re-publishment that connects a new object identifier.

<a id="2026-11-27--履歴保持を伴うexpression報告の整理と候補採用"></a>
## 2026-11-27 — Reporting and recruitment of the Expression report with history.

In both SDK testing candidates creation, the calling source revealed the pass of the document and added the option to remove the authored-fixture report of the old Score from the current collection of candidates. It requires the fixed 1.4.0 history ZIP of the transitor, its Expression document pass and the entire report consistency. The candidate’s verification re-confirms the same conditions and does not allow ZIP history or other real job changes. No new assessment results are produced.

38 TypeScript source tests were successful. In fixed case 12 confirmed the default refusal, clear history retain, 1 note change, and candidate recruitment. There is no Python run time. Python and the official build are not verified. The following is to add a negative case if past reports are missing and the content changes.

<a id="2026-11-27--移行済み要求の候補とexpression報告の再発行"></a>
## 2026-11-27 — Transferred requests and re-publishment of Expression reports

For fixed case 12, the transitioned output context was created a new requirement that targeted the whole first note to the standard, and the pitch only changed manually. The creation of candidates was confirmed to be refused because it required re-publishment of expression.json reports. Added the document pass and corresponding fields to both SDK errors and ⁇ ined the traditional SDK diagnostic code. When the creation of candidates failed, it was verified that the former ZIP and receipt history of the recruitment store were not changed.

There were 38 source tests for TypeScript. There is no Python run time. Fixed case 12 candidate output and recruitment is not achieved because the re-publishment of the Expression report has not been implemented. The following is to design a clear re-publishing and history that combines the brightness of the report and the preservation of the original evidence, and to link it to the creation of candidates.

<a id="2026-11-27--移行済みcontextを基準とする新規要求"></a>
## 2026-11-27 — New requirements for the Contexte standard.

Both SDKs have added API to create new requests after combining the experience with the test Context and the original candidate. Track, Tick range, and instructions enter explicitly from the call source and refuse to reuse the previous request ID. Test ZIP and external Context are fixed on the same obtaining byte, returning requests and history separately.

38 TypeScript source tests were successful. Re-check the test requests created from fixed example 12 and confirmed the refusal of new instructions, external Context IDs, and history requests IDs. There is no Python run time. Python and the official build are not verified. The following is to create the candidates and results of synthesis according to the criteria of this requirement, and to verify the editing scope and the boundaries of adoption.

<a id="2026-11-27--新規contextとgeneration候補の来歴照合"></a>
## 2026-11-27 — Context and Generation Candidates.

Both SDKs have added APIs that clearly specify and match new Context and past candidates. For the chosen candidate’s criteria/output Contexts, the identity of the former project and Generation documents, requests and candidates, the Contexts ID, the new Contexts and the test ZIP identity are returned. Confirm the ZIP consistency and re-execute the trial transfer from the former snapshot to match the output identifier. There is no copy or application of the request.

38 TypeScript source tests were successful. Examples 12 confirmed output consistency with the Context and the refusal of the same new document if it meets the Context standard. There is no Python run time. Python and the official build are not verified. The following is to verify the pathway used as a standard for the trial requirements that explicitly create the new context.

<a id="2026-11-27--移行スナップショットからの新規context作成"></a>
## 2026-11-27 — Create a new context from the transition snapshot.

In both SDKs, it specified a fixed 5.4.0 history context and added a pathway to create a new external Generation Context to the existing trial transition process. Request a new ID and keep the previous snapshot ZIP in history. The requests and candidates for the former project are treated as a history and not copied to the new Context.

38 TypeScript source tests were successful. The new context created from the output of fixed example 12 Contexts was combined with the existing evidence Validator, confirming the full byte of history ZIP and the refusal to reuse ID. There is no Python run time. Python and the official build are not verified. The following is to link the identification of the previous requests and candidates to the re-editing operation that will clearly enter the new context.

<a id="2026-11-27--過去のgeneration要求候補とcontextの対応"></a>
## 2026-11-27 — Previous Generation Requirements, Candidates and Context Response

Fixed 5.4.0 GENERATION_INTEGRATION.md and ostf-generative-music-1.1.schema.json Request and Candidate matched, adding a request and candidate reference book to both SDK re-publishing preparations. Requirements are based on the Context, the candidate's original requirements and the Context of standards and output. Reference deficiency, standard Context incoherence, and snapshot tests resulting from the diagnosis.

38 TypeScript source tests were successful. Fixed cases 10 and 12 confirmed the diagnosis transmission of the request and candidates, the former snapshot maximum. There is no Python run time. Python and the official build are not verified. The next step is to implement the creation of a new Generation Context from the transferred music snapshot.

<a id="2026-11-27--generation文脈の再発行準備"></a>
## 2026-11-27 — Prepared to re-publish the Generation Context

Based on fixed 5.4.0 GENERATION_INTEGRATION.md, the two SDKs have added a plan API that combines past Contexts and snapshots. Proof extract results respond to original project resources, full-bit IDs, past activeContextId, score/production hash and individual diagnoses. Apply the independent ZIP top limit to snapshots. Past active designations are not accepted as current claims, and the transition will follow the original plan.

38 TypeScript source tests were successful. Fixed case 10-12 snapshots and upper limit overcome. There is no Python run time. Python and the official build are not verified. The following is to verify the original requests, candidate records and the correspondence of the Context and connect to the creation of a new Context.

<a id="2026-11-27--移行前の証拠素材の台帳"></a>
## 2026-11-27 — Proof of the Asset Book Before Transfer

Following Section 3 of fixed 5.4.0 PACKAGE_AND_MIGRATION.md, both SDK's evidence extract combines the Manifest bond from the document pass and resource type ID. Resource Declaration, Reproducibility Dependent ID, Binding Resource Asset Pass and Full Bite Returns. Unbinding resources also keep the declaration and do not acquire URIs.

38 TypeScript source tests were successful. Fixed example 09/10/12 matched resource ID, asset’s hash and length, full byte. There is no Python run time. Python, official build, and evidence re-publishing are not verified or implemented. Next, the context of Generation will be integrated in the starting point and the identifiers extracted into a clear re-editing plan.

<a id="2026-11-27--固定例の移行判定と証拠抽出"></a>
## 2026-11-27 — Fixed case transition judgment and proof extraction.

Fixed 5.4.0 exam 02 was added to the single Core full-bit return case, and exam 09-10-12 was added to the case where evidence was required to be re-published. The new API of both SDKs, in addition to the transition plan, returns the original byte and IDs of Reproducibility and Generation documents that need re-publishment. The output is the test result, and the possibility of transition to the test version is determined by existing rules.

38 TypeScript source tests were successful. Full byte consistency by reverse projection of example 02, fixed ZIP ID of example 09, 10, 12, full byte of the subject document, not re-published transfer refusal confirmed. Python Runtime and Official TypeScript Compiler are not available, and Python and Official Build are not verified. Next, register the asset referred to from the evidence document and link it to the re-publishing procedure.

<a id="2026-11-27--インストール済みsdk-cliの検証手順"></a>
## 2026-11-27 — Installed SDK CLI verification procedure

Added tools/check_installed_sdk_clis.mjs Set up the OSTFP for verification from the installed npm package and match Validator, Converter's original byte and identificator, and non-express of existing output in a separate directory. If you have passed Python virtual environment, identify console_scripts from the installed metadata and run the same input and expectations.

The temporary JS provided with the Node 24.19.0 experimental transpillar was introduced offline with npm pack and npm install, and the installed npm path smoke verification was successful. The official TypeScript 5.9.3 compiler was unavailable, and the new off-line cache was not available. There is no Python run time. The official building, type testing, and Python wheel are not verified. They are not sent to any distribution registers.

<a id="2026-11-27--原本抽出converter-cli"></a>
## 2026-11-27 — The Converter CLI.

Added the ostf-convert extract-original FILE.ostfp SOURCE_ID OUTPUT to both SDKs. Re-use the existing original extraction API and Validator input limit, and after writing a temporary output in the same parent directory, it is established by the exclusive creation of the hard link. The existing output is retained and the ID returns in JSON when the new output is successful.

Node 24.19.0 source tests 38 were successful. Converter subprocesses confirmed the original byte and identificator, existing output refusal and byte retention. Validator's fixed case 04 and Converter's help were also confirmed. Python added implementation and testing but no running environment. The official building and installed CLI is not verified. The following is to set up the verification that will run both CLIs from the package to be reproductible.

<a id="2026-11-27--interchange保持原本の抽出と損失参照"></a>
## 2026-11-27 — Interchange retain the original extraction and loss.

The fixed version of Interchange is linked to Sections 2 and 5 of Source and Loss, as well as COMPLETE_MANUAL.md. Both SDKs specified the OSTFP Source ID and added an operation to return the original byte in combination with the originalPreserved declaration and the binding hash. Mapped/approximated conversion point of the loss record is linked to the reference resolve bar. The omitted reference is kept as a history.

There were 38 source tests for TypeScript. The original full byte and identificator, non-existent Source, unresolved mapped reference and omitted retention was confirmed. There is no Python run time. Python and the official build are not verified. Next, keep the original extract to connect to the Converter CLI that protects the existing output files.

<a id="2026-11-27--interchange変換記録と損失申告"></a>
## 2026-11-27 — Interchange conversion records and loss declaration

The fixed version of COMPLETE_MANUAL.md is combined with Interchange Section 5 and Schema/ostf-interchange-1.0.schema.json's Conversion Loss. In both SDKs, the obligatory string of loss lines, distinction, severity, original document reference, and the corresponding record of each characteristic declared in semanticSubset are checked. The OSTFP, which declared the storage output, bound its resources and the byteIdentical storage output is matched with the original hash. External output real-time testing and conversion execution is outside of this stage.

38 TypeScript source tests were successful. Unrecorded characteristics, unresolved original materials, lack of output bonds, and byteIdentical hash disconnections were confirmed. There is no Python run time. Python, official build, and all standards are not verified. The following is to check the output operations using the loss line with a type of conversion and the retention original.

<a id="2026-11-27--interchangeロケータの構文と元バイト範囲"></a>
## 2026-11-27 — Interchange rocket structure and former job range.

The fixed version of COMPLETE_MANUAL.md is compatible with Interchange Sections 3 to 4 and Schema/ostf-interchange-1.0.schema.json Locator. In both SDKs, check the shape of the locator, the decimal text of byteRange and midiEvent, the standardized coordinates of the pageRegion, and the string types of the name space. In line with the valid range of the byte length of the original material that can be obtained from OSTFP, the range of stale unresolved conflicted will not be reapplicated to the current byte. No selectors including XPath run.

38 TypeScript source tests were successful. Longness zero, the end just exceeded the range, confirmed the retention as a stale. There is no Python run time. Python and the official build are not verified. The following is to check the resource references in the fixed version of Interchange's conversion records and loss records.
