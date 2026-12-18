<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-028.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-028.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-028.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-028.md)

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

[All entries](PROGRESS.md) · 2701–2800

<a id="clap削除後のostfpをvst3だけで再読込"></a>
## Reopen the OSTFP with only VST3 after removing CLAP

A separate Windows process received only the VST3 fixture paths and opened the OSTFP after CLAP removal. It restored the VST3 gain of 50% and mono output, and left the saved revision unchanged. The CLAP state asset retained its original bytes. Undo on the original MCP connection restored the exact OSTFP. These changes are local.

<a id="エフェクト削除とundoを保存前後でキャンセル"></a>
## Cancel effect removal and Undo around the save

The Windows MCP test cancelled CLAP removal and Undo just before and just after the save. In both SQLite DELETE and WAL modes, cancelling before save preserved the file and chain, and cancelling after save allowed the original result to be recovered without another edit. Undo restored the original OSTFP and native state. Next, reopen the saved project in a fresh host without the removed plug-in. These changes are local.

<a id="パイプとmcpから削除undoを再送"></a>
## Replay effect removal and Undo over pipe and MCP

The Windows reference host tested removal and Undo of an existing CLAP over the pipe and from a separate MCP process. Replaying a request returned the original result, and a changed proposal with the same request ID was rejected. Another connection and a revoked connection could not read the receipt. Undo restored an exact OSTFP. Next is MCP cancellation before and after saving. These changes are local.

<a id="承認したエフェクト削除を参考ホストに反映"></a>
## Apply an approved effect removal in the reference host

The Windows Python reference host removed an approved CLAP from the saved chain and active catalogue. Revoking access before commit prevented the removal. Undo on the originating connection restored the same CLAP ID and state. Apply and Undo each advanced Project Sync by one revision, and Undo restored the exact OSTFP. The pipe and MCP removal previews passed. Next, connect the write operations and receipt replay. These changes are local.

<a id="既存エフェクトをostfpから外しundoで復元"></a>
## Remove an existing effect from OSTFP and restore it with Undo

The Windows reference save adapter removed the dependency-free CLAP from its channel slot and device list. The native state files and Manifest asset registrations were retained. Save rechecked references and preserved the VST3 automation and sidechain. Tests verified a lost save response, a competing save and byte-exact OSTFP restoration on Undo. Next, connect host confirmation and live instance management. Formal release remains on hold.

<a id="既存エフェクトの削除前に参照を検査"></a>
## Check references before removing an existing effect

The Windows reference host reported automation and a disabled sidechain targeting VST3 as blockers for removal. It previewed the remaining order for a CLAP without those references. It rejected a chain with hidden devices, a stale order and a revision superseded by another connection. The preview preserved OSTFP and native device state. Next, implement conditional save and Undo for a dependency-free effect. Formal release remains on hold.

<a id="エフェクト挿入の前後とundo後のpcmを比較"></a>
## Compare PCM around effect insertion and Undo

The Windows reference host processed the same four samples through VST3 at 50% gain. After saving the CLAP insertion, it duplicated the VST3 output to both inputs of CLAP at 75% gain and verified that every output sample was 0.375 times the input. Reopening in a fresh MCP host produced the same values. Undo restored the original mono output. Next, inspect dependent data before removing an existing effect. Formal release remains on hold.

<a id="エフェクト挿入とundoを保存前後でキャンセル"></a>
## Cancel effect insertion and Undo around the save

An independent MCP client on Windows cancelled CLAP insertion and Undo immediately before and after saving. Before the save, the revision, chain and OSTFP stayed the same and no receipt was recorded. After the save, the originating connection recovered the receipt and replay did not repeat the edit. The test passed in SQLite DELETE and WAL modes. Next, compare native audio before insertion, after insertion and after Undo. Formal release remains on hold.

<a id="保存した挿入エフェクトを新しいmcpホストで復元"></a>
## Restore a saved inserted effect in a fresh MCP host

A separate Windows MCP host restored the effect order and instance ID from the saved OSTFP. The CLAP gain returned from its startup value of 100 to the stored value of 75. The reference host checks the format and plug-in ID against locally approved pairs. The earlier proposal, receipt and Undo were unavailable to the new connection. Next is MCP cancellation before and after the save. Formal release remains on hold.

<a id="挿入したエフェクトをostfpに保存しundo"></a>
## Save an inserted effect and undo it in OSTFP

The Windows reference host saved a CLAP inserted after a VST3, including its order in Production Session, native state and Manifest binding. The Score, WAV, existing device state and routing were preserved. Undo restored the original OSTFP byte for byte. The test also covered a lost save reply and a competing save. Next, reopen the package in a fresh MCP host and restore the inserted device with an approved factory. Formal release remains on hold. [Reproduction steps](../examples/sdk/tools-editing/README.md#save-an-inserted-effect-and-undo-in-ostfp)

<a id="パイプとmcpからエフェクトを挿入しundo"></a>
## Insert and Undo an effect over the pipe and MCP

Approval created one CLAP instance and Undo removed it. Resending the same request returned the original instance ID and revision without creating it again. Other connections and those with revoked grants could not read the receipt.

<a id="挿入のundoで追加したエフェクトを取り外す"></a>
## Remove the added effect with insertion Undo

The reference host released only the inserted CLAP after reading back the original order. Its catalog disappeared for connected clients and the VST3 state bytes were unchanged. A readback failure restored the inserted chain so Undo could be retried.

<a id="参考ホストでネイティブclapを挿入"></a>
## Insert a native CLAP effect in the reference host

The host issued an instance ID for an approved proposal and published the revision after reading back the chain. The Windows reference host inserted CLAP after VST3. A readback mismatch restored the original chain and disposed of the staged CLAP.

<a id="挿入候補の取得とエフェクト挿入プレビューを追加"></a>
## Add effect insertion catalog discovery and preview

The host offers effects by format and plug-in ID. The preview checks the current chain, project revision and catalog revision. Tests covered inserting first or after an existing effect. Creating a new effect instance is the next milestone.

<a id="新しいmcpホストでエフェクト順と状態を再読込"></a>
## Reload the effect order and state in a fresh MCP host

The saved OSTFP restored the effect order and VST3 and CLAP states. A new connection could reorder and Undo without prior proposals or receipts. If a device failed to restore, the host restored the devices already touched and aborted startup.

<a id="エフェクト順の保存前後でmcpキャンセルを検証"></a>
## Verify MCP cancellation around an effect-order save

An external MCP client cancelled a reorder and its Undo. Before commit, OSTFP and the live order were preserved. After commit, the original connection recovered the receipt. The replay passed in SQLite DELETE and WAL modes.

<a id="エフェクトの並べ替えをostfpへ保存"></a>
## Save effect reorders in OSTFP

The VST3 and CLAP reorder was stored in Production Session. Reopening and Undo passed with SQLite DELETE and WAL. The Score, WAV and plug-in state members were preserved, and Undo restored the original OSTFP. A save from another connection took precedence when it committed first.

<a id="パイプとmcpから並べ替えundo確定結果を扱う"></a>
## Reorder, undo and read receipts over the pipe and MCP

When writes are enabled, external clients can request a confirmed reorder or Undo. Resending the same request returns the committed result to the originating connection without applying it again. Other connections and connections that lost access receive no receipt. The test uses an in-memory layout.

<a id="参考ホストでエフェクトの並べ替えとundoを検証"></a>
## Verify effect reorder and Undo in the reference host

After host approval, the reference host swapped the existing effects among their slots and restored the original chain with Undo. A readback mismatch triggered restoration. If restoration failed, the connection closed. The check ran in the in-process reference host.

<a id="エフェクトの並べ替え案を適用前に検証"></a>
## Validate an effect-chain reorder before applying it

The host checks the proposal's instance IDs and previous order against the complete chain at the requested revision. It rejects the proposal when any effect is hidden by the connection's grants. The read-only preview was verified over the pipe and MCP.

<a id="外部接続からエフェクトチェーンを照会"></a>
## Read the effect chain from an external connection

The pipe and MCP return authorized effects in order at the requested revision. A request for a different revision is rejected as stale. The reference host offers no chain editing operations.

<a id="再読込の途中で新しいostfpが保存された場合を検証"></a>
## Verify a newer OSTFP save during reload

During VST3 and CLAP restoration, another connection saved a newer revision. The reference host rolled back the restore on both devices, skipped the intermediate Project Sync notice and preserved the newer saved OSTFP.

<a id="再起動したmcpホストで保存済みの一括変更を復元"></a>
## Restore saved batch changes in a restarted MCP host

A separate MCP host process restored VST3 and CLAP from OSTFP before starting new Project Sync subscriptions. It rejected the previous session's proposal and retained no prior receipt or Undo. A fresh batch and its Undo were reflected in the saved archive.

<a id="保存前後のmcpキャンセルを一括applyとundoで検証"></a>
## Verify MCP cancellation before and after saving batch Apply and Undo

Cancellation before commit restored VST3 and CLAP to their prior states and preserved the OSTFP and revision. After commit, the originating connection could look up the receipt. Neither Apply nor Undo repeated a write on retry.

<a id="保存済みの次の改訂を両機器へ再読込"></a>
## Reload both devices from the next saved revision

The Windows reference host reloaded the OSTFP saved by a separate connection into VST3 and CLAP. Two scoped Project Sync readers received the same revision. A device restoration failure rolled back the live mix. A publication failure could be retried while retaining the reloaded state.

<a id="保存付きのパイプとmcpで一括操作と競合を検証"></a>
## Verify saved batch operations and conflicts over the pipe and MCP

Separate processes ran batch Apply and Undo and checked saved native VST3 and CLAP states on Windows. When another connection saved first, the later batch restored both live devices and preserved the winning OSTFP. The next step reloads the newer saved state into both devices.

<a id="global-mixの一括applyとundoをostfp保存に接続"></a>
## Connect Global Mix batch Apply and Undo to OSTFP saving

The reference host saves both device states before publishing the live revision. On Windows, VST3 and CLAP recovered their original state after a pre-commit interruption. SQLite receipts recovered lost responses after a save. The host closes the session when it cannot verify the save outcome. The next check covers the saved host over the pipe and MCP.

<a id="global-mixの一括変更を1つのostfp改訂に保存"></a>
## Save a Global Mix batch to one OSTFP revision

Both native VST3 and CLAP states from one batch Apply were saved together and loaded into fresh instances. In both SQLite DELETE and WAL modes, Undo from a separate process restored the original OSTFP byte for byte and a retry did not advance its revision. The reference test runs the save after Apply. The next step connects persistence to the host's batch Apply.

<a id="パラメーターパイプとmcpでglobal-mixを一括操作"></a>
## Apply a Global Mix batch over the parameter pipe and MCP

A separate process changed VST3 and CLAP together on a reference host with writes enabled. Retries and receipt lookups caused no extra writes. One Undo restored the original state bytes of both devices. The next check covers saving and reopening OSTFP. [Reference host replay instructions](../examples/sdk/tools-editing/README.md#apply-and-undo-a-global-mix-batch-in-the-reference-host)

<a id="global-mixの一括applyとundoの再送で確定結果を返す"></a>
## Return committed Global Mix results on Apply and Undo retries

The same connection can resend an identical request and recover its committed result. Different content under an existing request ID reports a conflict. The host withholds results from other connections or connections that lost access.

<a id="参考ホストでglobal-mixの一括applyとundoを検証"></a>
## Verify Global Mix Apply and Undo in the reference host

After confirmation the reference host rechecks grants and revision and commits the changes together. If the operation fails, it restores the original state bytes and reports devices that could not be restored. Windows VST3 and CLAP fixtures passed a batch Apply and a single Undo.

<a id="typescriptでもglobal-mixの一括編集案をプレビュー"></a>
## Preview Global Mix batches with TypeScript

TypeScript and Python use shared fixtures to compare each target decision and the batch result. The cases include mismatched targets, units, revisions and grants.

<a id="global-mixの一括編集案をプレビュー"></a>
## Preview a Global Mix batch edit

A single proposal can name multiple targets and check before and after values, units, grants and revisions per target. Pipe and MCP previews leave values, project revision and Undo history intact.

<a id="global-mix-controlでパラメーターの対象を絞り込む"></a>
## Filter Global Mix Control parameter targets

TypeScript and Python can filter by track type, declared role, direct destination, product, parameter semantic ID and unit. The selection carries target IDs and project and catalog revisions.

<a id="python-sdkでglobal-mix-controlの一覧を検証"></a>
## Validate Global Mix Control inventory with the Python SDK

Python and TypeScript read the same inventory fixtures and return the same JSON Pointers for inconsistent IDs, routes and catalogs. Embedded catalogs are covered by the overall inventory size limit.

<a id="typescript-sdkでglobal-mix-controlの一覧を検証"></a>
## Validate Global Mix Control inventory with the TypeScript SDK

Clients can validate pipe or MCP snapshots for duplicate IDs, project and catalog revision binding, and track and external routing references.

<a id="global-mix-controlの経路一覧に外部入出力を追加"></a>
## Add external I/O to Global Mix Control routing

Microphone inputs and monitor outputs can be represented as endpoints independent of tracks. A route is visible when both its endpoint and its track are visible. External endpoints distinguish audio and MIDI.

<a id="global-mix-controlにプラグインの製品情報と状態操作の対応状況を追加"></a>
## Add plug-in product information and state capabilities to Global Mix Control

Available manufacturer, product name and version are returned with their source. State capture and restore are reported independently. State bytes are omitted. Windows VST3 and CLAP fixtures captured, restored and checked their state.

<a id="global-mix-controlにトラックの役割とポートを追加"></a>
## Add declared track roles and ports to Global Mix Control

The inventory includes declared roles and their sources, track input and output ports and the ports used by each connection. Roles are supplied by the host. Port references are checked against the track and direction.

<a id="global-mix-controlの一覧をmcpから読み取る"></a>
## Read Global Mix Control inventory through MCP

The optional MCP tool returns the same schema and authorized inventory as the parameter pipe. Windows VST3 and CLAP tests verified results before and after Apply and Undo and omitted tracks and routes outside the grant.

<a id="global-mix-controlの応答スキーマを実機器で検証"></a>
## Verify the Global Mix Control reply schema with live devices

The inventory reply schema incorporates the existing Parameter Catalog. On Windows, the inventory was compared with the direct VST3 and CLAP catalogs before and after Apply and Undo, including values, grants and revisions. Track placement and routing came from the reference host fixture.

<a id="global-mix-controlの一覧を動作中の参考ホストから取得"></a>
## Read Global Mix Control inventory from a running reference host

The reference host provides an optional read method. A subprocess client checked consistent revisions and parameter values before and after an existing parameter edit and Undo. The host applies both plug-in and track grants.

<a id="global-mix-controlのトラック横断一覧を試作"></a>
## Prototype the project-wide Global Mix Control inventory

The Python reference joins tracks, plug-in chain order, connections and existing Parameter Catalogs at one project revision. The fixture checks multiple formats, return, bus and master tracks, parallel paths, a routing cycle and per-connection visibility.

<a id="インストーラー終了時にostf-toolの配置ロックを解放"></a>
## Release the OSTF Tool installation lock when the installer exits

The reference installer uses an operating-system file lock. An independent process cannot operate while the lock is held. When the owning process exits, the next installer can check staged and installed copies. A legacy marker still blocks the operation.

<a id="ostf-toolの配置直前と直後のプロセス終了を検証"></a>
## Verify installer process exit immediately before and after an OSTF Tool is installed

A separate process exited immediately before and immediately after moving the package to its version directory. On Windows both cases retained discovery of the older version, and only the second exposed the new version. The lock remained in both cases. The test removed the lock in its isolated root after the writer had exited, then checked the package contents.

<a id="ostf-toolのインストール中断後に配置状態を照合"></a>
## Inspect OSTF Tool installation after an interruption

The example checks the reviewed package identity and distinguishes a ready stage, an installed copy, a conflict, absent copies and an existing lock. It moves no package files and keeps existing locks in place. All nine installer example tests passed on Windows.

<a id="検出対象から外したostf-toolの版を復元"></a>
## A retained package can be restored to the same discovery root when it matches the original review. Exact project references and local approvals work again. Restoration refuses packages from another root, changes to the reviewed content and attempts to overwrite an installed version.

Restore a Tool version retired from discovery

<a id="確認済みのostf-toolを検出対象から外す参考実装"></a>
## Reference installer removes a reviewed OSTF Tool from discovery

Check the selected version's content and remove it from discovery while retaining its files. A project pinned to the exact version treats it as unavailable, while a version range can resolve another compatible version. Existing project references and settings are preserved.

<a id="project-syncの記録をアダプターとvst3の実ファイルに照合"></a>
## Match Project Sync records to the adapter and VST3 files

The sync test compares SHA-256 fingerprints before and after running the DAW adapter executable, script, VST3 loader and Tool. When verifying the retained report and OSTFP files, the same files can be supplied to check their hashes again.

<a id="ostf-toolsの起動編集記録をアダプターの実体と照合"></a>
## Match OSTF Tools startup and editing evidence to the actual adapter files

Discovery, connection, editing and Undo reports record SHA-256 fingerprints of the adapter executable and script after checking that they match before and after the run. When reviewing the report and retained files later, a verifier can check a local adapter without starting it.

<a id="ノッチバンドパスピーキングeqの設定を出力前に照合"></a>
## Match notch, band-pass and peaking EQ settings before export

Previews can record the WAV and filter settings for comparison at export. The renderer checks the center frequency, Q, peaking EQ gain, frame range and WAV SHA-256. It also checks whether the source changed before publishing the output.

<a id="ノッチバンドパスピーキングeqで書き出し前に測定"></a>
## Preview notch, band-pass and peaking EQ before export

Measure peak and RMS for the three filters without creating a WAV. The CLI, Python and local MCP accept a frame range, measurement windows and optional clipping counts.

<a id="ノッチバンドパスピーキングeqでwavの範囲出力に対応"></a>
## Add WAV range exports to notch, band-pass and peaking EQ

Three filters now accept output ranges through the CLI, Python and local MCP. They process the preceding source frames to retain filter history. They can also report or refuse clipping in the selected output.

<a id="フィルターのwav書き出しでクリップ数を報告"></a>
## Report clipping counts in filtered WAV exports

A low-pass or high-pass export can report how many samples were clamped to the PCM range on each channel. For PCM16 and PCM24, the count includes only samples that cross the signed range after rounding. The same samples trigger refusal when that option is enabled.

<a id="クリップするwavの書き出しを停止するオプションを追加"></a>
## Add an option to stop WAV exports that would clip

Low-pass and high-pass WAV exports can stop if a sample in the output range would exceed the PCM range. The default still clamps samples to the PCM range. The preview can report how many samples would clip.

<a id="3-osの固定フィルター出力を配布検証で照合"></a>
## Compare fixed-filter WAV outputs from three operating systems

The distribution workflow records the same stereo source, fixed-filter previews and output WAVs on Linux, Windows and macOS. A separately built Linux library replays each output and compares the complete WAV bytes. On the local Windows machine, both installed libraries reproduced each other's output.

<a id="保存した固定フィルターのプレビューを別プロセスで検証"></a>
## Verify a saved fixed-filter preview in another process

A saved preview JSON file and the input and output WAVs can be used to recalculate peak and RMS for the selected range and each window. An installed Portable DSP library can replay the same settings and verify every byte of the output WAV.

<a id="固定フィルターのプレビューとwav書き出しを照合"></a>
## Match a fixed-filter preview to the WAV export

A preview can return the input WAV SHA-256, filter, cutoff and frame range for comparison at export. The destination is left unpublished if the source or settings differ, and the writer checks again for source changes immediately before publishing.

<a id="portable-dspの固定フィルターで処理前後の音量を測定"></a>
## Measure levels before and after a fixed Portable DSP filter

Fixed low-pass and high-pass previews report the input and processed peak and RMS, plus clipping counts, before writing audio. The CLI and local MCP take a frame range and measurement windows, and the filter also processes the audio before the selected range.

<a id="portable-dspの固定ローパスで範囲出力を追加し2種類のpcm24を照合"></a>
## Add fixed low-pass range output and compare both PCM24 encodings

Fixed-cutoff low-pass can now export selected frames through Python, the CLI and local MCP. Windows tests ran low-pass and high-pass on packed PCM24 and PCM24 in a 32-bit container. The CLI and MCP outputs matched the same three frames of a full render.

<a id="portable-dspのハイパスでwavの指定範囲を書き出し"></a>
## Export a WAV frame range with Portable DSP high-pass

The standalone CLI, Python and local MCP can export selected frames from a high-pass filtered WAV. Processing the preceding frames makes the output match the same selection taken from a full render.

<a id="project-syncのostfp出力を上限内で読み取って照合"></a>
## Read and compare Project Sync OSTFP exports within the limits

The checker limits how much it reads from external adapters' OSTFP exports. The SDK enforces the expanded size limit before the checker compares the inspected members. Windows tests verified rejection of oversized archives, excessive expansion and changes to audio bytes even after updating the digests. The VST3 reference run and offline replay both passed.

<a id="project-syncの保存結果をostfpリーダーでも検証"></a>
## Validate Project Sync exports with the OSTFP reader

The current SDK OSTFP reader also verifies the saved and reopened exports after their member contents have been compared. An export fails if it violates the ZIP layout even when its member contents match. The Windows VST3 reference host passed all nine stages and both exports, and the retained evidence passed offline verification.

<a id="曲名編集の照合対象をtool付随文書だけのostfpに限定"></a>
## Limit the OSTFP title witness to packages with only a Tool companion

Packages containing Production Session or another document alongside the Tool companion are outside the witness that checks changes to the title and Score digest alone. The published production example verifies this exclusion. The current TypeScript and Python writers also reject input containing the draft Tool companion.

<a id="tool参照を保持したostfpの曲名編集を照合"></a>
## Verify an OSTFP title edit that preserves the Tool reference

The read-only check compares the original OSTFP, the requested title and the edited OSTFP. The Score must match the title-only edit produced by the existing standalone Core SDK writer, and the Manifest must differ only in the Score SHA-256. The check also verifies that the Tool companion and all other members retain their contents.

<a id="ostfpへのtool付随文書の追加を読み取り専用で照合"></a>
## Verify an OSTFP Tool companion addition without modifying it

The new check compares the source package, prepared companion proposal and composed package. It verifies that the Manifest only appends the proposed declaration, the companion bytes match the proposal and existing members are preserved.

<a id="ostfpの草案tool付随文書とmanifest宣言を生成"></a>
## Prepare a draft OSTFP Tool companion and Manifest declaration

An existing package and a list of saved references can now produce a companion with the project ID and an optional metadata declaration. The declaration digest matches the generated UTF-8 JSON bytes, and the preview records the source package SHA-256.

<a id="ostfpのtool参照を保持した曲名編集の条件を比較"></a>
## Compare title-edit conditions for preserving an OSTFP Tool reference

The table compares readers and writers. A read-only check tests the proposed preservation conditions for a title edit. An unsupported companion, duplicate references, a different project ID or a bad digest fail the check.

<a id="保存済みtool参照を単体coreとostfpで同じ規則で検査"></a>
## Validate saved Tool references consistently in standalone Core and OSTFP

Candidate selection and companion readers now share validation. Standalone Core and OSTFP reject reversed version ranges, absent required operations and missing settings values for the same reasons, while retaining valid unknown settings.

<a id="単体coreとostfpのtool付随文書を同じ草案で比較"></a>
## Compare standalone Core and OSTFP Tool companions in one draft

Two companion examples match the published demo. Standalone Core uses the Score SHA-256, while OSTFP uses the document bytes verified by the Manifest and the package project ID. Tests confirmed that neither binding associates the reference with a different Score or project.

<a id="保存済みtool参照の草案スキーマと記入例を追加"></a>
## Add a draft schema and example for saved Tool references

The JSON structure covers portable Tool IDs, version constraints, operations and targets, and settings. The example selects a compatible version. Save and reopen tests for standalone Core and OSTFP preserve unknown settings and the reference when the Tool is missing.

<a id="起動前記述子の草案スキーマと記入例を追加"></a>
## Add a draft schema and example for the prelaunch descriptor

A JSON Schema and sample Tool descriptor help third-party installers and DAWs create and inspect the same descriptor. The scan checks its structure, the ID and version against the directory, duplicate operations and entry points, and the executable location.

<a id="外部dawアダプター試験で同一コピーと変更コピーを比較"></a>
## Compare identical and changed Tool copies in the DAW adapter test

When two locations have the same package, the test launches from the preferred search root and checks edit, reopen and Undo. If only the package in the lower-ranked root changes, the test checks that discovery reports a conflict and withholds launch.

<a id="内容が同じtoolの複製を自動選択で一つとして扱う"></a>
## Treat identical Tool copies as one for automatic selection

When multiple search roots contain the same Tool ID and complete version string, the selector uses the preferred root if package fingerprints match. It reports a conflict when contents differ, when the inventory exceeds its bounds, or when the descriptor changed after scanning.

<a id="第三者daw向けにtool連携の検証手順をまとめる"></a>
## Gather Tool integration verification steps for independent DAW developers

Added a diagram connecting discovery, local approval and editing through the Editing Profile. The guide includes commands to generate and replay reference evidence and lists the records needed to verify actual Save and Undo in an independent DAW.

<a id="選択したtoolが変わったら再許可を求める"></a>
## Changing the executable after an explicit choice blocks launch under the original approval. After reviewing and approving the changed package, the host resumes edit, Save, reopen and Undo with the same saved reference.

Changing a selected Tool requires renewed approval

<a id="tool候補の競合をホストで明示的に解消"></a>
## Resolve conflicting Tool candidates with an explicit host choice

The host can now choose a compatible candidate when packages with the same Tool ID and version conflict. The saved version constraint and reference are preserved, and the host checks the chosen package against local approval before editing.

<a id="toolが未導入または候補が競合する場合は起動を見送る"></a>
## Withhold launch when the Tool is missing or its candidates conflict

The external adapter discovery test now covers a missing Tool and conflicting compatible builds with equal precedence. For standalone Core and OSTFP, it distinguishes the diagnostics and checks that the project and saved reference are preserved without a launch or new Undo entry.

<a id="dawアダプター側でtoolを発見して編集を確定"></a>
## Discover a Tool in the DAW adapter and apply an edit

The external adapter test now supplies search roots and a saved reference so the adapter selects the candidate. For standalone Core and OSTFP, it selects a compatible version in the preferred root, then checks launch, edit, reopen and Undo.

<a id="dawアダプターの検証記録をソースの版に結び付ける"></a>
## Link DAW adapter evidence to its source revision

The external adapter report can now record the source commit and fingerprints of the reference implementation and checker. Verification rejects a different commit or changed reference sources. The guide also records which steps must be performed and recorded by the DAW.

<a id="再起動後に同じsqliteプロジェクトを開いて編集"></a>
## After a conflict, the SQLite reference adapter reopens the same database in a new process. The test verifies that it continues from the revision left by the conflict, advances through a fresh Apply and Undo, and preserves the unrelated project.

Reopen the same SQLite project after a host restart

<a id="競合後にホストを再起動し保存済みtool参照で編集を再開"></a>
## Restart the host and resume editing with the saved Tool reference

A new test opens the newer revision left by a conflict in a separate host process. For standalone Core and OSTFP, it uses the same Tool reference and local approval for a fresh edit and checks that Undo restores the revision that survived the conflict.

<a id="toolの編集確定とundoが別の保存と競合する場合を照合"></a>
## Compare competing saves before Tool Apply and Undo

The external adapter test now covers saves made before applying a Tool edit and before Undo. For standalone Core and OSTFP, both the file-based reference host and the SQLite reference adapter must preserve the newer revision.

<a id="sqliteで管理するプロジェクトの保存とundoを照合"></a>
## The Python reference adapter saves OSTF Tool edits to a host-local SQLite database and uses the same database for reopen and Undo. For standalone Core and OSTFP, the test verifies the restored project, final revision and an unrelated project in the same database.

Check Save and Undo for projects stored in SQLite

<a id="dawアダプター試験を保存済みファイルから再検証"></a>
## Recheck the DAW adapter test from retained artifacts

The report can now be retained with the inputs, host observations, edit requests and proposals, and the files after Save, reopen and Undo. Offline verification checks the report against the files and expected edits without launching the host or Tool.

<a id="pythonとjavascriptの参考ホストを外部コマンドで比較"></a>
## Compare the Python and JavaScript reference hosts through an external command

The Python reference host now uses the external adapter command contract. Both implementations were compared on standalone Core and OSTFP for five startup refusals and for preview, Apply, reopen and Undo after a successful launch.

<a id="dawアダプター試験でtool起動からundoまでを照合"></a>
## Compare Tool startup through Undo in the DAW adapter test

The new case launches an approved Tool and changes the selected note velocity using saved settings. For standalone Core and OSTFP, it checks the original project during preview, the Score after Apply and reopen, and the original bytes after Undo. It records hashes of the requests, proposals and project outputs.

<a id="dawアダプター試験でtool起動時の診断を記録"></a>
## Record Tool startup diagnostics in the DAW adapter test

The new test compares the diagnostics and Undo counts of an external host command with the reference host. It runs five startup refusals on standalone Core and OSTFP and checks the working file bytes, the Tool launch marker and the presence of output.

<a id="toolの起動見送り理由を診断コードで返す"></a>
## Report why Tool startup was withheld with diagnostic codes

Before launch, the reference hosts distinguish an incompatible version, a changed descriptor, a package needing renewed approval and a package that could not be verified. A DAW can use these codes to offer separate actions for rescanning and renewing approval.

<a id="toolの版条件と配布物を起動直前に再確認"></a>
## Recheck the Tool version constraint and package before launch

The Python and JavaScript reference hosts share a resolver that checks the saved version constraint and local approval before launching a Tool. Tests confirmed that launch is withheld when the version is incompatible, the descriptor has changed, or the executable differs from what was approved.

<a id="javascript参考ホストがtool起動前に編集機能を照合"></a>
## The JavaScript reference host checks editing capabilities before launching a Tool

The JavaScript reference host checks its ability to commit edits even when another host selected the candidate. With that capability missing, tests on standalone Core and OSTFP confirmed no process launch, edit request, project change or new Undo entry.

<a id="編集を確定できないホストでtoolの起動候補を返さない"></a>
## Withhold the Tool launch candidate when the host cannot commit edits

The reference host detects the package and reports when the only missing capability is the ability to commit edits. It returns no launch candidate and sends no initialization request. Tests confirmed that the saved reference remains intact and that a host with the required capability can select the same package.

<a id="toolを別の検索先へ入れ直して編集を再開"></a>
## Resume editing after reinstalling the Tool in another discovery root

Removing the original installation left the saved reference unresolved. Reinstalling the same package in a different root restored editing with the saved settings and original local approval. Both reference hosts compared Apply, reopen and Undo for standalone Core and OSTFP.

<a id="インストールしたtoolで編集保存undoを照合"></a>
## Compare edit, save and Undo with an installed Tool

The test publishes a package reviewed in a staging directory and selects it using a saved Tool reference. The Python and JavaScript reference hosts each start the same package and compare preview, Apply, reopen and Undo for standalone Core and OSTFP.

<a id="同じ検索先でtoolの新版を準備して公開"></a>
## Stage and publish a new Tool version in the same discovery root

The reference installer validates the package in a temporary folder within the selected search root and moves it to the version directory in a single step. Tests confirmed that scans skip staged versions, publication rejects packages changed after review, and an existing version is preserved.

<a id="toolの起動許可を配布物の内容と照合"></a>
## Check launch approval against the Tool package contents

The prototype checks host-local approval using the selected entry point and the relative paths and SHA-256 digests of regular package files. A changed descriptor requires a rescan. Changing the executable, a bundled library or default settings requires approval again. Both reference-host launch fixtures now perform this check.

<a id="tool参照の文書宣言を60のmanifestスキーマに照合"></a>
## Check the Tool reference declaration against the 6.0 Manifest schema

The same test document was declared as existing metadata and with a new role. Both the candidate schema and the public schema layout were checked. The comparison records validation and byte preservation conditions for title edits using the optional metadata approach.

<a id="ostfpのtool参照を格納する文書種別の互換性を比較"></a>
## Compare OSTFP companion descriptors for Tool references

Both current SDKs can open a test package carrying Tool references as an unknown metadata family. They reject a test package with a new role. The draft records an optional metadata document with a dedicated family as the compatibility proposal.

<a id="ostfpのtool参照をプロジェクトidと文書ハッシュで照合"></a>
## Match OSTFP Tool references with the project ID and document digest

The OSTFP fixture stores the project ID in its test metadata. A package with an edited Score title and the same project ID still resolves the reference. The test detects both a reference carried to another project and a document digest mismatch. The dedicated role and write contract remain in draft.

<a id="新規フォルダへのcoreとtool参照の書き出しを再開"></a>
## Resume exporting Core and its Tool reference into a new folder

Export both files from one checkpoint and mark completion only when both match the intended bytes. The example resumes after one file has been written and reports a conflict while retaining any unexpected file.
