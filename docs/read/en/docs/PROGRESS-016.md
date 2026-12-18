<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-016.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-016.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-016.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-016.md)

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

[All entries](PROGRESS.md) · 1501–1600

<a id="ゲイン処理でクリップした件数を出力wavの端点件数と比較する"></a>
## Compare gain clipping counts with WAV endpoint counts

From `d373ee51`, the four guides chain MCP inspection, gain and reinspection. The input has one endpoint sample, the output three, and two samples clipped during processing. The sample 16,384 reaches exactly 32,767 under this gain. The Windows independent MCP test and guide examples checked PCM, counts and source preservation. [Inspect before and after gain](../sdk/portable-dsp/README.md#inspect-before-and-after-applying-gain)

Ubuntu CI for `ff87d287` passed the chain. The next inspection in `sdk/portable-dsp/examples/standalone/wav_gain.cpp` compares coincident left and right samples. Normalized dot-product references for identical, opposite polarity, orthogonal, one silent side and empty ranges are in `artifacts/wav-stereo-similarity-reference-03yu1ryl/reference.json`. One silent side and empty ranges return `null` because the ratio is undefined. External AI was unverified. Formal release was on hold. [Ubuntu results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47291002192/job/144899122343)

<a id="wavでpcm16の端点に達したサンプルを数える"></a>
## Count WAV samples at the PCM16 endpoints

From `61f24589`, `--include-pcm16-limits` adds endpoint counts to inspection. Local JSON and MCP use `includePcm16Limits` to return per-channel `pcm16Limits` for −32,768 and 32,767. Counts cover the selected range independently of peak windows. [Four-language guide](../sdk/portable-dsp/README.md#count-pcm16-limit-samples-in-a-wav)

Windows matched the reference for 4,103 frames, nine frames from 4,094, and an empty range, and preserved the input. Two CTests, MCP, four-language JSON examples and generation checks passed. Ubuntu CI and a before-and-after gain test in `test_wav_gain_mcp.py` were next to show endpoint counts and actual clips separately. External AI remained unverified. Formal release was on hold.

<a id="極性反転からモノラル化へつなぐ"></a>
## Chain polarity inversion into mono downmix

From `8c5f0d2c`, an MCP test inverts only the right side of three matching stereo frames and then downmixes. Windows produced PCM `[0, -1, 0]` and peak `1/32768`, preserving input. In the saturated frame the average −0.5 rounds to −1. The four guides add this order and example. Generation checks passed. [Check cancellation after inversion](../sdk/portable-dsp/README.md#check-cancellation-after-a-polarity-inversion)

Ubuntu CI for `33c14294` passed the chain. Next was per-channel PCM16 endpoint counting in `sdk/portable-dsp/examples/standalone/wav_gain.cpp`. An endpoint may occur without clipping in a previous operation. Reference counts for all 4,103 frames, nine frames from 4,094, and the empty range are in `artifacts/wav-pcm16-limits-reference-m39z52eb/reference.json`. External AI was unverified. Formal release was on hold. [Ubuntu results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47286721622/job/144885049691)

<a id="ローカルjsonとmcpでwavの極性を反転する"></a>
## Invert WAV polarity through local JSON and MCP

From `d8692fe2`, JSON adds `describe_polarity` and `invertPolarity`, and MCP adds `portable_dsp_wav_invert_polarity`. It exposes channel choice and returns a different output file and saturation count. Two Windows CTests and MCP passed. Replaying JSON from the four guides inverted only the right channel and gave a saturation count of one. The native Ubuntu CI passed. [Four-language guide](../sdk/portable-dsp/README.md#invert-the-polarity-of-a-wav) · [Native Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47285682626/job/144881692759)

Next was checking Ubuntu CI for the adapter and chaining one-sided inversion into downmix in `test_wav_gain_mcp.py` to verify cancellation and PCM16 limits. External AI remained unverified. Formal release was on hold.

<a id="独立cliでwavの極性を反転する"></a>
## Invert WAV polarity in the standalone CLI

From `7ced3a55`, `--invert-polarity` and `--describe-polarity` create a WAV with negated PCM16 in all mono or stereo channels, or one stereo side. Negating −32,768 saturates to 32,767 and is counted. [Four-language guide](../sdk/portable-dsp/README.md#invert-the-polarity-of-a-wav)

Windows matched the independent 4,103-frame left, right and all-channel outputs and counts of 821, 821 and 1,642. Two CTests covered mono, empty input and overwrite refusal; MCP regression and four-language generation passed. Ubuntu and JSON/MCP integration of `--describe-polarity` were next. Formal release was on hold.

<a id="mcpで無音追加後に元の音声を取り出す"></a>
## Recover the original audio after padding with MCP

From `2c46aa2c`, the guides pass the padded file name and frame information into extraction. Windows reproduced all four examples and matched original PCM and format. The independent MCP test recovered four source frames starting at frame 2 from a seven-frame padded WAV. [Chain padding and extraction](../sdk/portable-dsp/README.md#recover-the-original-frames-after-adding-silence)

Ubuntu CI for `187165a1` passed the independent MCP chain. Repeat with `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`. A real AI client remained unverified. Formal release was on hold. [Ubuntu results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47284807292/job/144878797329)

The next step was PCM16 polarity inversion in `sdk/portable-dsp/examples/standalone/wav_gain.cpp`. The 4,103-frame left-only, right-only and all-channel reference PCM and saturation counts for negating −32,768 are in `artifacts/wav-polarity-reference-f21fd9yh/reference.json`.

<a id="ローカルjsonとmcpでwavに無音を追加する"></a>
## Pad WAVs with silence through local JSON and MCP

From `5f9eb8ea`, JSON exposes `describe_padding` and `padSilence`, and MCP exposes `portable_dsp_wav_pad_silence`. Windows verified both padding lengths, empty inputs, RIFF limits and overwrite refusal. Extracting by the returned start position and original frame count recovered exact PCM. The four guides add calls and retain the placement diagram. [Add silence to a WAV](../sdk/portable-dsp/README.md#add-silence-to-the-ends-of-a-wav)

Ubuntu CI for `2c46aa2c` passed CTest and MCP stdio. The four Windows guide examples matched the 12,308-frame PCM reference. [Ubuntu results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47284416370/job/144877538426)

<a id="独立cliでwavの先頭と末尾に無音を追加する"></a>
## Pad WAV edges with silence in the standalone CLI

From `0f612f51`, `--pad-silence` and `--describe-padding` add specified silent frames before and after mono or stereo PCM16 and copy source PCM unchanged. The new file is written after checking header limits. Results include padding on both sides and the original frame count. [Four-language guide](../sdk/portable-dsp/README.md#add-silence-to-the-ends-of-a-wav)

Windows added seven frames before and 4,100 after an 8,201-frame source. The 12,308-frame PCM matched `903a4761000afbf72b544e8047d7416ca49d2c53b189e4119a7ccec823c167ec`. Reference: `artifacts/wav-padding-reference-swmsc4pf/reference.json`. Two CTests, MCP regression and the four commands passed, as did Ubuntu standalone for `3c64d514`. [Ubuntu results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47283029222/job/144872977689)

<a id="ローカルjsonとmcpでpcm16-wavを逆再生用に書き出す"></a>
## Reverse PCM16 WAV through local JSON and MCP

From `b51f034a`, JSON exposes `describe_reverse` and `reverse`, and MCP exposes `portable_dsp_wav_reverse`. Reversing twice recovered the exact bytes of mono, stereo and empty WAVs on Windows. Outside-folder input and output and overwrite were refused. The four guides add JSON calls and retain the frame diagram. [Reverse a WAV](../sdk/portable-dsp/README.md#reverse-a-wav-in-time)

Ubuntu CI for `0f612f51` passed CTest and MCP stdio. The four Windows examples matched the 8,201-frame reference. A real AI client remained unverified. [Ubuntu results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47282603822/job/144871574900)

<a id="独立cliでpcm16-wavを逆再生用に書き出す"></a>
## Reverse PCM16 WAV in the standalone CLI

From `30a598d9`, `--reverse` and `--describe-reverse` read blocks starting from the end and reverse frames within each block. The new WAV preserves sample values, channel order, rate and frame count. [Four-language guide](../sdk/portable-dsp/README.md#reverse-a-wav-in-time)

Windows reversed 8,201 stereo frames and matched PCM SHA-256 `effc17f239e4e95c8a17753480303e0a59566de21f1bc2b6fffae01044ac49b8`. Reference: `artifacts/wav-reverse-reference-k8hwg55f/reference.json`. Two CTests, MCP regression and all guide commands passed. Ubuntu standalone passed for `8c8047e3`. [Ubuntu results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47281968339/job/144869478126)

<a id="ローカルjsonとmcpでpcm16-wavを再生順につなぐ"></a>
## Append PCM16 WAVs through local JSON and MCP

From `9a6ed3f7`, JSON exposes `describe_concatenation` and `concatenate`, and MCP exposes `portable_dsp_wav_concatenate`. Windows CTest and stdio checked passing extraction results, both input orders, join frame counts and empty inputs. The four guides add JSON examples and retain the CLI frame diagram. [Append WAVs](../sdk/portable-dsp/README.md#append-one-wav-after-another)

Ubuntu CI for `30a598d9` passed CTest and MCP stdio. The four Windows JSON examples matched 4,103 reference frames. A real AI client remained unverified. [Ubuntu results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47281558455/job/144868152828)

<a id="独立cliでpcm16-wavを再生順につなぐ"></a>
## Append one PCM16 WAV after another in the standalone CLI

From `c039d600`, `--concatenate` and `--describe-concatenation` append WAVs with the same sample rate and channels in the given order. PCM from both inputs is copied verbatim. The first input's frame count marks the join. [Four-language guide](../sdk/portable-dsp/README.md#append-one-wav-after-another)

Windows joined 4,097 and 6 frames and matched the 4,103-frame PCM identity `b769647e02fa4116cda37034df15472fea11d3feb4769a7f80ccc82361672cbb`. Two CTests, MCP regression and guide commands passed. Reference: `artifacts/wav-concat-reference-j8w_94tu/reference.json`. Ubuntu standalone passed for `8e437fc3`. [Ubuntu results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47280566756/job/144864865893)

<a id="mcpでステレオwavを左右に分けて再結合する"></a>
## Split and rejoin a stereo WAV through MCP

From `7e06c87b`, the four guides split stereo and construct the join request from output channel labels and file names. Windows ran each guide and checked PCM and format equality. The independent MCP client also confirmed that swapping the input order swaps the channels. [Reproduce the split and join](../sdk/portable-dsp/README.md#split-and-rejoin-a-stereo-wav-with-mcp)

Ubuntu CI for `c039d600` passed MCP. Repeat with `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`. A real AI client remained unverified. [Ubuntu results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47280167336/job/144863541310)

<a id="ローカルjsonとmcpでモノラルwav-2本をステレオに組み立てる"></a>
## Join two mono WAVs as stereo through local JSON and MCP

From `d33374d0`, JSON adds `describe_stereo_join` and `joinStereo`, and MCP adds `portable_dsp_wav_join_stereo`. Windows CTest and MCP stdio checked both inputs stay under the audio folder and mismatches and overwrites are refused. Splitting and rejoining restored the source PCM. Calls were added to the four guides and the channel diagram retained. [Join two mono WAVs](../sdk/portable-dsp/README.md#join-two-mono-wav-files-as-stereo)

Ubuntu CI for `f946352b` passed CTest and MCP stdio. Windows ran the four JSON examples. A separate local JSON test split and rejoined 4,103 frames and matched the reference. Report: `artifacts/wav-stereo-join-reference-oc47vdrm/round-trip-qbbqdmqx/report.json`. [Ubuntu results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47279567967/job/144861562380)

<a id="独立cliでモノラルwav-2本をステレオに組み立てる"></a>
## Join two mono WAVs as stereo in the standalone CLI

From `245a1b80`, `--join-stereo` and `--describe-stereo-join` accept two mono PCM16 WAVs with the same rate and frame count. In a new file, the first supplies the left channel and the second the right. [Four-language guide](../sdk/portable-dsp/README.md#join-two-mono-wav-files-as-stereo)

Windows matched 4,103 reference frames with PCM identity `b769647e02fa4116cda37034df15472fea11d3feb4769a7f80ccc82361672cbb`. Rate and length mismatches, RIFF limits and overwrite refusal were tested. Two CTests, MCP regression and guide generation passed, as did Ubuntu `portable-dsp-standalone` for `d33374d0`. [Ubuntu results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47279204269/job/144860367378)

<a id="ローカルjsonとmcpでステレオwavの片側を取り出す"></a>
## Export one stereo channel through local JSON and MCP

From `9ce5bdb1`, JSON adds `describe_channel_selection` and `selectChannel` and MCP adds `portable_dsp_wav_select_channel`. Windows CTest and stdio checked left and right PCM, channel and peak, and refusal of invalid selection. The four guides retain the stereo diagrams and add JSON calls. [Export a single channel](../sdk/portable-dsp/README.md#export-one-channel-of-a-stereo-wav)

Ubuntu CI for `e2940919` passed CTest and stdio. Windows ran JSON from all four guides and matched independent PCM. A real AI client was unverified. Formal release was on hold. [Ubuntu results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47278283334/job/144857301509)

An interleaved reference of 4,103 frames matched the original stereo PCM. Rate and length mismatch inputs were prepared in `artifacts/wav-stereo-join-reference-oc47vdrm/`. The next step was adding stereo join in `sdk/portable-dsp/examples/standalone/wav_gain.cpp` and checking `reference.json` for the PCM SHA-256.

<a id="独立cliでステレオwavの片側を取り出す"></a>
## Export one stereo WAV channel from the CLI

From `39c26a52`, `--select-channel` and `--describe-channel-selection` copy left or right PCM16 into a mono WAV. The result identifies the selected channel and output peak. [Four-language guide](../sdk/portable-dsp/README.md#export-one-channel-of-a-stereo-wav)

Windows compared 4,103 frames for each side byte for byte with independent references. Two CTests, MCP regression and four-language guide generation passed. Ubuntu `portable-dsp-standalone` passed for `9ce5bdb1`. [Ubuntu results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47277957826/job/144856239489)

<a id="mcpでトリム後にフェードをかけて元の位置を記録する"></a>
## Fade a trimmed clip with MCP and keep its source position

From `20358b32`, the four guides pass trim output to fade and store the original start in the client. Windows ran all snippets and matched five PCM frames corresponding to source frames 2–6. Independent MCP also refused a fade too long for the trimmed clip. [Reproduce the chained processing](../sdk/portable-dsp/README.md#fade-a-trimmed-clip-and-keep-its-source-position)

Ubuntu CI for `594079b4` passed the MCP chain. A separate local JSON replay is in `artifacts/trim-fade-reference-z_jw0ngg/report.json`. Repeat with `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`. Real AI clients were unverified. Formal release was on hold. [Ubuntu results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47277316857/job/144854116456)

Independent left and right PCM were extracted from a 4,103-frame stereo fixture. Both SHA-256 values and block-boundary samples are in `artifacts/wav-channel-reference-2dk1_0mj/reference.json`. Adding mono channel selection in `sdk/portable-dsp/examples/standalone/wav_gain.cpp` was next.

<a id="ローカルjsonとmcpでwavの先頭と末尾を切り詰める"></a>
## Trim WAV edges through local JSON and MCP

From `89659873`, JSON adds `describe_trim` and `trim` and MCP adds `portable_dsp_wav_trim`. Results include output name, the start frame in the source, and both frame counts. Windows matched reference PCM and refused overwrites. The independent MCP client inspected an empty trimmed WAV and found both peaks and RMS values equal to zero. Existing diagrams still describe the same threshold and selection rule in all four guides. [Trim quiet WAV edges](../sdk/portable-dsp/README.md#trim-quiet-audio-from-the-ends-of-a-wav)

Ubuntu CI for `20358b32` passed standalone CTest and MCP stdio. Windows ran JSON directly from all four guides and matched the reference PCM. [Ubuntu results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47276885711/job/144852689992)

<a id="独立cliでwavの先頭と末尾を切り詰める"></a>
## Trim quiet WAV edges using the standalone CLI

From `9aaabb51`, `--trim` and `--describe-trim` find the first and last frames where any channel exceeds the threshold and copy the PCM between them into a new WAV. If all frames are at or below the threshold, the WAV has zero frames. The result reports the original frame count and retained start frame. [Four-language guide](../sdk/portable-dsp/README.md#trim-quiet-audio-from-the-ends-of-a-wav)

Windows trimmed an 8,195-frame stereo source and matched three frames from index 4,095 byte for byte. The reference is in `artifacts/wav-trim-reference-vithhg9i/reference.json`. Two CTests, MCP regression and guide commands passed. Ubuntu `portable-dsp-standalone` passed for `27670061`. [Ubuntu results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47276168674/job/144850331300)

<a id="ローカルjsonとmcpでwavのdcオフセットを補正する"></a>
## Correct WAV DC offset through local JSON and MCP

From `08a3ba74`, JSON exposes `describe_dc_removal` and `removeDcOffset`, and MCP exposes `portable_dsp_wav_remove_dc_offset`. It reports offsets in channel order and total clips. Windows checked mono correction, stereo PCM and residual offset, clip count and overwrite refusal. Independent MCP remeasured the corrected WAV and matched the reported values. [Four-language guide](../sdk/portable-dsp/README.md#center-a-wav-around-zero)

Ubuntu CI for `9aaabb51` passed CTest and MCP stdio. Windows ran the guide JSON and matched stereo reference PCM. Repeat with `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`. A real AI client remained unverified. [Ubuntu results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47275765289/job/144849008712)

<a id="独立cliでwavのdcオフセットを補正する"></a>
## Correct WAV DC offset in the standalone CLI

From `469ef105`, `--remove-dc-offset` and `--describe-dc-removal` subtract each channel's mean, round to integer PCM16 and write a new WAV. They report measured offsets before and after and the clip count. [Four-language guide](../sdk/portable-dsp/README.md#center-a-wav-around-zero)

Windows matched the reference PCM byte for byte. A four-frame mono input reached zero mean. In a 4,100-frame stereo input, 2,050 samples clipped and residual offsets were about −0.125008 and 0.125. Reference: `artifacts/dc-removal-reference-ia21389v/reference.json`. Two CTests, MCP regression and four-language commands passed. Ubuntu `portable-dsp-standalone` passed for `31e8ecfa`. [Ubuntu results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47274918951/job/144846234130)

<a id="ローカルjsonとmcpでwavのdcオフセットを測る"></a>
## Measure WAV DC offset through local JSON and MCP

From `0c081462`, local JSON and MCP accept `includeDcOffset` when the executable supports it. True adds `dcOffsetLinear` per channel. Windows checked signed values, zero for an empty range, rejection of a wrong type, and compatibility with default inspection and peak comparison. Running the guides' JSON yielded 0.175 and −0.175 for five frames from 4,094. [Four-language guide](../sdk/portable-dsp/README.md#measure-dc-offset-in-a-wav)

Ubuntu CI for `469ef105` passed standalone CTest and MCP stdio. Repeat with `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`. A real AI client remained unverified. [Ubuntu results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47274473088/job/144844762140)

<a id="独立cliでwavのdcオフセットを測る"></a>
## Measure WAV DC offset with the standalone CLI

From `d630b290`, `--inspect --include-dc-offset` reports each PCM16 channel's signed mean amplitude as `dcOffsetLinear`. Range selection and peak windows can be used with it. [Four-language guide](../sdk/portable-dsp/README.md#measure-dc-offset-in-a-wav)

Windows compared 4,101 frames against full-range offsets `5129/32808` and `-769/4101`, and offsets `7/40` and `-7/40` for five frames from 4,094. Empty range, signed PCM16 limits and default JSON were verified. Reference: `artifacts/dc-offset-reference-0c8z097e/reference.json`. Two CTests, MCP regression and the four guides passed. Ubuntu `portable-dsp-standalone` passed for `d64c1385`. [Ubuntu results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47273815411/job/144842598420)

<a id="mcpでモノラル変換したwavのレベルを測る"></a>
## Measure a downmixed WAV with MCP

From `efdbc178`, the four guides feed the mono output file name into MCP WAV analysis. Windows ran each example. Peak 0.25 in the first two frames, silence in the last two and whole-file RMS about 0.1768 matched. Independent MCP verified that analysis changed neither file bytes nor the audio folder listing. [Reproduce the test](../sdk/portable-dsp/README.md#measure-the-mono-wav-after-conversion)

Ubuntu CI for `d630b290` passed independent MCP chaining. Repeat with `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`. A real AI client remained unverified. [Ubuntu results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47273340438/job/144841022205)

<a id="ローカルjsonとmcpからステレオwavをモノラルへ変換"></a>
## Convert stereo WAV to mono via local JSON and MCP

From `c97b2fc6`, JSON exposes `describe_downmix` and `downmix`, and MCP exposes `portable_dsp_wav_downmix`. A new mono WAV is written to the audio folder. The result reports input and output channel counts, file name and peak. Windows CTest and MCP stdio verified PCM, schema, refusal of mono input and refusal to overwrite. [Four-language guide](../sdk/portable-dsp/README.md#convert-a-stereo-wav-to-mono)

Ubuntu CI for `2b68fdb8` passed standalone and stdio. Windows replayed JSON from all four guides and matched the reference PCM. Repeat with `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`. [Ubuntu results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47272753160/job/144839067683)

Local JSON analyzed a 4,101-frame mono downmix, matching the independent peak of 1.0 and RMS about 0.505. The report is in `artifacts/downmix-reference-xs1if33m/downmix-inspect-iajnpboz/report.json`.

<a id="独立cliでステレオwavをモノラルへ変換"></a>
## Convert stereo WAV to mono in the standalone CLI

From `add0f74e`, `--downmix` and `--describe-downmix` average each left/right PCM16 sample pair, rounding ties away from zero. The new mono WAV keeps sample rate and frame count. The result includes the measured peak. [Four-language guide](../sdk/portable-dsp/README.md#convert-a-stereo-wav-to-mono)

Windows matched all 4,101 output frames against PCM SHA-256 `e67eba3f7e22981ad2bef2686eec7bf2f0e02ce211a475699fa97325942434f7`. The check covered cancellation, signed limits, rounding, a 4,096-frame boundary, empty input and overwrite refusal. Two CTests, MCP regression and the guides passed. Ubuntu `portable-dsp-standalone` also passed for `c97b2fc6`. [CI results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47272414558/job/144837971231)

<a id="mcpでwavを切り出して両端にフェードをかける"></a>
## Extract a WAV clip and fade its edges over MCP

From `a60b281f`, the four guides pass the extracted file name to the fade call. All four snippets ran on Windows and produced the expected six PCM frames from an eight-frame source. Independent MCP checked Japanese names, preservation of the source and extracted file, and refusal of fades longer than the clip. [Reproduce the MCP chain](../sdk/portable-dsp/README.md#extract-a-clip-and-fade-its-edges)

Ubuntu CI for `516b92c9` passed independent MCP. Repeat with `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`. A real AI client remained unverified. Formal release was on hold. [Ubuntu results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47271694297/job/144835574115)

For stereo downmix, a 4,101-frame reference covered ties rounding away from zero, cancellation and signed limits. `artifacts/downmix-reference-xs1if33m/reference.json` records PCM SHA-256 `e67eba3f7e22981ad2bef2686eec7bf2f0e02ce211a475699fa97325942434f7`. Adding the CLI in `sdk/portable-dsp/examples/standalone/wav_gain.cpp` and checking this reference were next.

<a id="ローカルjsonとmcpからwavにフェードをかける"></a>
## Fade WAV through local JSON and MCP

From `df1e299b`, JSON has `describe_fade` and `fade`, and MCP has `portable_dsp_wav_fade`. The operation adds a WAV within the audio folder and reports its name and observed peak. Windows CTest and stdio verified PCM, invalid lengths, overlap and existing-file preservation. The four guides gained calls. [Fade a WAV](../sdk/portable-dsp/README.md#fade-the-beginning-and-end-of-a-wav)

Ubuntu CI for `06053926` passed CTest and MCP. A Windows JSON check extracted ten frames from 4,090 in a 4,100-frame source, faded the first two and last three, and matched all ten PCM frames. The report is in `artifacts/fade-reference-n47jb99r/extract-fade-ji057ryn/report.json`. [Ubuntu results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47270993698/job/144833266296)

<a id="独立cliでwavの先頭末尾にフェードをかける"></a>
## Fade the start and end of a WAV in the standalone CLI

From `b2d96bf4`, `--fade` and `--describe-fade` apply one linear envelope to all channels, counting both gain 0 and 1 endpoints. Zero skips a fade. One-frame and overlapping requests are rejected before output. GainTimeline and GainSmoother preserve state across blocks. [Four-language guide](../sdk/portable-dsp/README.md#fade-the-beginning-and-end-of-a-wav)

Windows checked leading five and trailing nine frames of 4,100-frame stereo PCM against SHA-256 `c0134d25f284a0cb9c2d8f2647fd574f1da55113fe3cdf69d8bd02f940c31fc6`. Two CTests, MCP regression and guide generation passed, as did Ubuntu `portable-dsp-standalone` for `df1e299b`. [CI results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47270610271/job/144832032975)

<a id="mcpでwavを正規化して前後を比較"></a>
## Normalize WAV over MCP and compare before and after

From `ccd5cec9`, the four guides provide a stereo generator and two MCP calls. A Windows client compared using the output name returned by normalization. The first two frames changed peaks 0.5 to 0.25 on the left and 1 to 0.5 on the right. The last two frames stayed silent. Both RMS values halved, and comparison preserved file bytes. [Reproduce the comparison](../sdk/portable-dsp/README.md#compare-levels-after-normalization)

Ubuntu CI for `bbe044fe` passed MCP. Windows reproduced snippets and JSON from all four guides. Repeat with `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`. A real AI client remained unverified. Formal release was on hold. [Ubuntu results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47269892291/job/144829641221)

An independent 4,100-frame stereo fixture calculated linear fades of five leading and nine trailing frames. See PCM SHA-256 in `artifacts/fade-reference-n47jb99r/reference.json`. Implementing in `sdk/portable-dsp/examples/standalone/wav_gain.cpp` and testing silent edges and the 4,096-frame boundary were next.

<a id="ローカルjsonとmcpからwavのピークを正規化"></a>
## Normalize WAV peaks using local JSON and MCP

From `2138361b`, JSON exposes `describe_normalization` and `normalize`, and MCP exposes `portable_dsp_wav_normalize`. It creates a new WAV in the configured folder and returns target, observed peak and gain. Windows verified exact mono and stereo PCM, Japanese names, invalid targets, outside-folder rejection and existing-file preservation in two CTests and an independent stdio replay. [Normalize a WAV peak](../sdk/portable-dsp/README.md#normalize-a-wav-to-a-target-peak)

Ubuntu CI for `42c08a2d` passed `portable-dsp-standalone`. Separately, local Windows JSON changed peak 0.5 to 0.75 in 4,100 stereo frames measured over 33 windows. See `artifacts/portable-dsp-wav-inspection-reference/normalization-comparison-ymtt5d79/comparison.json`. [CI results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47269360855/job/144827882047)
<a id="wavのピークを指定値に正規化"></a>
## Normalize WAV to a target peak

From `f50ab092`, CLI `--normalize` uses common gain from the largest absolute sample and reports the measured peak and clipped sample count. The Windows 0.5-to-0.75 case matched independent PCM SHA-256. Positive and negative limits, target zero, silence or empty input, bad targets and overwrite refusal were checked. Two CTests, existing MCP regression and the guides passed. [Normalize a WAV peak](../sdk/portable-dsp/README.md#normalize-a-wav-to-a-target-peak)

Ubuntu CI for `2138361b` passed `portable-dsp-standalone`, including normalization. Repeat with `ctest --test-dir <standalone example build> -R portable_dsp_wav_gain`. [CI results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47268750407)

<a id="ローカルjsonとmcpからwavを切り出す"></a>
## Extract WAV ranges using local JSON and MCP

From `724b506d`, PCM16 extraction works in the configured audio folder. Windows MCP verified schema, exact PCM, Japanese names, source preservation and refusal to overwrite. JSON rejected out-of-range and outside-folder inputs. Two CTests, MCP and four guides passed. [Extract a WAV range](../sdk/portable-dsp/README.md#extract-a-pcm-frame-range-to-a-new-wav)

Peak normalization was next. Repeat with `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`. Formal release was on hold.

Ubuntu CI for `0235f76d` passed the JSON and MCP extraction paths. Independent gain 1.5 and PCM SHA-256 for peak 0.5 to target 0.75 are stored in `artifacts/portable-dsp-wav-inspection-reference/peak-normalization-reference.json`. [CI results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47268083147)

<a id="pcm16-wavの指定範囲を別のファイルに切り出す"></a>
## Extract PCM16 frames to a new WAV

From `835ef34f`, CLI `--extract` writes selected frames into a new WAV. Windows frames 4095–4097 and their sample SHA-256 matched an independent WAV byte for byte. Whole-file and empty-end ranges, Japanese file names, invalid ranges and overwrite refusal were checked. Two CTests, MCP regression and guide generation passed. [Extract a WAV range](../sdk/portable-dsp/README.md#extract-a-pcm-frame-range-to-a-new-wav)

Ubuntu CI for `724b506d` passed CLI extraction and MCP regression. [CI results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47267725240)

<a id="wavの解析範囲全体でrmsの変化を比較"></a>
## Compare RMS changes across a WAV frame range

From `f4fe54df`, CLI, JSON and MCP can add channel RMS to the comparison. Five Windows frames processed with gain 0.5 matched independent PCM deltas about −0.158113883 left and −0.223606798 right. Peak windows, the default format, zeros for empty ranges, missing RMS rejection and the output schema were checked. Two CTests, MCP and guides passed. [Include RMS changes](../sdk/portable-dsp/README.md#include-the-change-in-rms-for-the-selected-range)

Next was exact PCM16 range extraction. Repeat MCP with `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`. Formal release was on hold.

Ubuntu CI for `c5a40ee4` passed standalone and MCP RMS tests. The independent reference WAV and SHA-256 for frames 4095–4097 are in `artifacts/portable-dsp-wav-inspection-reference`. [CI results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47267074269)

<a id="ローカルjsonとmcpから2つのwavを直接比較"></a>
## Compare two WAVs directly using local JSON and MCP

From `b7394bca`, a read-only operation compares window peaks for files in the configured folder. Windows local JSON and MCP checked signed differences, the output schema, unchanged files, and rejection of outside-folder references and unequal sample rates. Two CTests, MCP and guide generation passed. [Compare files directly](../sdk/portable-dsp/README.md#export-the-peak-differences-as-json)

Ubuntu CI for `d8ea1c50` passed direct comparison with JSON and MCP. A five-frame RMS reference was saved to `artifacts/portable-dsp-wav-inspection-reference/gain-comparison-1796356967783688200/rms-reference.json`. [CI results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47266421503)

<a id="wav加工前後の区間ピーク差をjsonで取得"></a>
## Export WAV window peak differences as JSON

From `6b85e77d`, the standalone example returns original peak, processed peak and their difference for each window. Independent Windows PCM confirmed −0.25 and −0.5 in the first window, zero in silence and reversed signs when swapping inputs. Input preservation, overwrite refusal, mismatches, existing SVG output, two CTests, MCP and the guides passed. [Export peak differences](../sdk/portable-dsp/README.md#export-the-peak-differences-as-json)

Ubuntu CI for `b7394bca` passed standalone and MCP tests. [CI results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47265999624)

<a id="wav加工前後のピークを同じ時間軸で比較"></a>
## Compare WAV peaks before and after processing

From `5e909c15`, the preview accepts two analysis JSON files. Windows verified half-amplitude PCM and half-height SVG on the same frame coordinates after gain 0.5. Different rates, channels, analysis ranges or window sizes were rejected. Single-input SVG, Chrome rendering, two CTests, MCP regression and the guides passed. [Compare waveforms](../sdk/portable-dsp/README.md#compare-original-and-processed-waveforms)

Returning the window differences as JSON was next. Repeat with `ctest --test-dir <standalone example build> -R portable_dsp_wav_gain`. External AI and remote use were unverified. Formal release was on hold.

Ubuntu CI for `824885fc` passed regeneration and MCP. Independent PCM-derived deltas were saved to `artifacts/portable-dsp-wav-inspection-reference/gain-comparison-1796356967783688200/delta-reference.json`. [CI results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47264606338)

<a id="wavの区間ピークをsvgで表示"></a>
## Draw WAV window peaks as SVG

From `cba34c23`, the standalone Python sample draws per-channel bars from analysis JSON. On Windows, windows of 2, 2 and 1 frames gave widths 200, 200 and 100 and heights matching peak levels. Chrome rendering, deterministic regeneration, empty and invalid input and overwrite refusal were verified. Two CTests, MCP and the guides passed. [Draw the waveform preview](../sdk/portable-dsp/README.md#draw-the-waveform-preview)

A before-and-after view on one time axis was next. Repeat with `ctest --test-dir <standalone example build> -R portable_dsp_wav_gain`. External AI and remote connections were unverified. Formal release was on hold.

Ubuntu CI for `014be7be` passed standalone regeneration and MCP. A reference comparison in `artifacts/portable-dsp-wav-inspection-reference/gain-comparison-1796356967783688200` includes analysis and SVG. An independent PCM reader confirmed that gain 0.5 halves all five frames. [CI results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47263603136)

<a id="wavの波形プレビュー向けに区間ピークを取得"></a>
## Get window peaks for a waveform preview

From `bc90e027`, analysis reports each window's start, actual frame count and channel peaks. The Windows reference spans frames 4095–4099 with windows of 2, 2 and 1 frames. It covers a read-block crossing, empty range, invalid window size and 4096-window limit. Two CTests, MCP values and errors, and four guides passed. [Use waveform peaks](../sdk/portable-dsp/README.md#get-peaks-for-a-waveform-preview)

Drawing a standalone waveform was next. Repeat MCP using `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`. External AI and remote connections were unverified. Formal release was on hold.

Ubuntu CI for `acdfd449` passed standalone and MCP. `artifacts/portable-dsp-wav-inspection-reference/preview-layout-reference.json` records widths 200, 200 and 100 for the 2, 2 and 1-frame windows in a 500-wide preview. [CI results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47261930615)

<a id="wavの指定フレームだけを解析"></a>
## Inspect only a selected WAV frame range

From `a2e67643`, CLI, JSON and MCP accept a start frame and length. Windows measured three of 4,100 frames starting at 4095. Peaks 0.5/1.0 and RMS 0.408248290463863/0.577350269189626 matched the reference. End-of-file zero frames, invalid ranges, whole-file analysis and gain were checked. Two standalone tests, MCP and four-language generation passed. [Select an analysis range](../sdk/portable-dsp/README.md#measure-peak-and-rms-in-a-wav-file)

Window peaks for waveform previews were next. Repeat with `ctest --test-dir <standalone example build> -R portable_dsp_wav_gain` and `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`. External AI and remote use were unverified. Formal release was on hold.

Ubuntu CI for `cb7749a6` passed standalone and MCP. The peak reference groups five frames from 4095 into two-frame windows in `artifacts/portable-dsp-wav-inspection-reference/envelope-reference.json`. [CI results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47259809478)

<a id="wavの解析ゲイン結果にmcpの出力スキーマを追加"></a>
## Add MCP output schemas for WAV analysis and gain

From `a3a4695f`, the MCP tool list publishes success schemas for inspection and gain. A Windows client verified live responses and rejection of out-of-range measurements and malformed gain results. Frame-range selection was next.

Ubuntu CI for `3d72429d` passed standalone and schema tests. Local references in `artifacts/portable-dsp-wav-inspection-reference` give RMS about 0.408248290463863 left and 0.577350269189626 right for three frames from 4095. [CI results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47258844690)

<a id="pcm16-wavのピークとrmsをclimcpで取得"></a>
## Measure PCM16 WAV peaks and RMS through CLI and MCP

From `d40854dd`, CLI `--inspect`, local JSON `inspect` and MCP `portable_dsp_wav_inspect` share a read-only PCM16 RIFF reader and result format. Four stereo frames at 48 kHz gave peaks 0.5/1.0 and RMS 0.3535533905932738/0.5. Windows passed two standalone tests and an independent MCP test covering the 4,100-frame block crossing, mono, empty or damaged input, preservation of input bytes and gain regression. Four-language guides were updated. [Measure peak and RMS](../sdk/portable-dsp/README.md#measure-peak-and-rms-in-a-wav-file)

Ubuntu CI passed standalone and MCP. Repeat with `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`. External AI and remote connectivity were unverified. Formal release was on hold. [CI results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47258511632)

<a id="ローカルmcpからportable-dspのwav処理を呼ぶ"></a>
## Call Portable DSP WAV processing over local MCP

From `6cae72d7`, a separate adapter exposes WAV gain over MCP. MCP Python SDK 1.30.0 (MIT) is pinned in its own environment. It reuses the local tool's inputs, processing and errors. A Windows Python 3.12 JSON-RPC client checked initialization for 2025-11-25, discovery, Japanese file names, PCM, structured results and refusal of overwrite, out-of-folder paths and invalid gains. Two standalone tests and four-language guides were checked. [Connection instructions](../sdk/portable-dsp/README.md#connect-a-local-mcp-client) · [Official MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v1.30.0)

Ubuntu CI for `12f82099` passed independent MCP testing and standalone C++ and WAV tests. Ubuntu CLAP and Windows validator tests passed. [CI results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47257646696)

Read-only PCM16 analysis with per-channel peak and RMS was next. To repeat MCP, use `python -B examples/standalone/test_wav_gain_mcp.py <WAV executable>`. Connection to an external AI application, remote communication and CLAP reopen in a real DAW were still open. Formal release was on hold.

A local 48 kHz stereo fixture with four frames was created under `artifacts/portable-dsp-wav-inspection-reference`. With PCM16 divided by 32768, the expected peaks are left 0.5 and right 1.0. RMS is left 0.3535533905932738 and right 0.5.

<a id="ローカルの外部ツールにwav処理を公開"></a>
## Expose WAV processing to local external tools

From `25a9169c`, a local adapter supports discovery and WAV processing over UTF-8 JSON. Discovery reflects the native executable's supported formats and gain range. Processing takes file names under the configured audio folder and returns the new WAV name and result or an error code. Two Windows Python 3.12 consumer tests covered Japanese names, PCM, absolute and parent paths, device names, missing input and denied overwrite. Guide generation passed in four languages. [Local JSON tool](../sdk/portable-dsp/README.md#use-the-local-json-tool)

Ubuntu CI for `45bb6b4a` passed four core and two consumer tests, including refusal of symlinks targeting WAVs outside the folder. Ubuntu CLAP and Windows independent CLAP validation passed. [CI results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47256689281)

The next step was to connect this interface to optional MCP stdio and check discovery, processing and errors from a separate client. The regression command is `ctest --test-dir <standalone example build> -R portable_dsp_wav_gain`. REST and CLAP reopening in a real DAW were unverified. Formal release was on hold.

<a id="外部pythonプロセスからportable-dspのwav処理を呼ぶ"></a>
## Call Portable DSP WAV processing from an external Python process

From `4e58a6ee`, a standard-library Python example launches the WAV tool as a separate process. `--json-errors` reports versioned error codes. Two installed-library Windows CTests passed. The replay verified discovery, PCM, result JSON and failures for invalid gain, missing input, broken WAV, unsupported format, existing output and missing executable. The four-language guide generation passed. [External Python client](../sdk/portable-dsp/README.md#call-the-wav-tool-from-python)

Ubuntu CI for `e6c30acd` passed four core and two independent tests, including the external Python client. [CI results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47255804945/job/144782678416)

The next step was exposing discovery and execution to local external tools through `sdk/portable-dsp/examples/standalone/wav_gain_client.py`. Rerun with `ctest --test-dir <standalone example build> -R portable_dsp_wav_gain`. CLAP project reopen still needed an isolated DAW. Formal release was on hold.

<a id="portable-dspのwav処理とパラメーターを取得"></a>
## Discover WAV processing capabilities and parameters

From `f9f2f4f2`, `portable_dsp_wav_gain --describe` reports the operation name, contract and result revisions, supported audio and channel counts, and gain units, numeric representation and range. Four core and two standalone tests passed on Windows, and boundary values produced the expected samples. Discovery, execution and structured errors from an external caller were next. [Usage instructions](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)

Ubuntu CI for `6baf5a7e` passed four core and two standalone tests. A GCC warning about the file-close function's attributes was addressed by wrapping the close in a lambda. [CI results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47254961970)

<a id="portable-dspでwavを加工する独立cli"></a>
## Process WAV files with a standalone Portable DSP CLI

From `e64b6392`, `portable_dsp_wav_gain` uses installed Portable DSP to read mono or stereo PCM16, apply linear gain and write a separate WAV and a JSON result. Windows Clang 23.1.6 passed four core tests and two consumer tests. Python's standard library checked 4,100 stereo frames, JSON, mono clipping, odd ancillary chunks, Japanese names, truncated input and overwrite refusal. Guide generation passed in four languages. [Apply gain to a WAV file](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)

CI for `f9f2f4f2` passed standalone and CLAP on Ubuntu and CLAP validation on Windows. MCP, REST, other formats and real DAW CLAP reopening remained open. Formal release was on hold. [CI results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47254671339)

<a id="clapの状態復元と処理中のオートメーションを検証"></a>
## Check CLAP state restore during audio automation

From `643cc847`, the test host pauses the audio thread during event retrieval and restores the same gain, 0.5, on the main thread. After resuming, automation applies gain 0 to the current block and the restored 0.5 to the next. The Windows host, independent `clap-validator` 0.4.1 and four-language guide generation passed. [Save and restore CLAP gain](../sdk/portable-dsp/README.md#save-and-restore-the-clap-gain)

CI 47252970247 for `244f418e` passed the Ubuntu CLAP and standalone jobs and Windows host and validator. A local control without the revision update was rejected. [CI results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47252970247)

The isolated REAPER 7.86 timed out scanning existing VST3 plug-ins at startup, before the project test. The next step was to verify CLAP gain save, reopen and exact PCM in a clean environment. Preparation files were stored locally in `artifacts/reaper-786-test`. Formal release was on hold.

<a id="独立clap検証をwindows-ciに追加"></a>
## Add independent CLAP validation to Windows CI

From `4b06c25b`, an optional CTest uses official `clap-validator` 0.4.1. Windows verified the release ZIP SHA-256 and ran all 44 items for the gain effect. Thirty-two passed, twelve were inapplicable, and no failures or warnings occurred. This included exact state bytes, short stream I/O and automation sample positions. Four-language instructions and the Windows CI run use the same distribution. Real DAW reopening was unverified. Formal release was on hold. [Run independent CLAP validation](../sdk/portable-dsp/README.md#run-independent-clap-validation)

Run 47247740907 for `3642f390` passed Windows independent CLAP validation, Ubuntu CLAP checks and Ubuntu standalone tests without CLAP. [CI results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47247740907)

<a id="clapゲインの状態を保存して別インスタンスで復元"></a>
## Save CLAP gain state and restore it in another instance

From `5cc6de7f`, `clap.state` saves and restores gain using a 12-byte record with an identity and version and supports repeated short stream transfers. A Windows host verified the stored gain 0.5, a new instance's state and audio, and value-update notification. It checked read/write errors, wrong versions, non-finite values and trailing bytes. Invalid reads preserved the gain. The four-language guide was updated. Real DAW project reopening was unverified. Formal release was on hold. [Save and restore CLAP gain](../sdk/portable-dsp/README.md#save-and-restore-the-clap-gain)

Ubuntu CI 47246977958 for `b5ae1246` passed the CLAP save/restore and independent standalone tests. [CI results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47246977958)

<a id="portable-dspの任意clapゲインエフェクトを試作"></a>
## Prototype an optional CLAP gain effect with Portable DSP

From `8b9a40ae`, a separate CMake project uses only installed Portable DSP and official CLAP 1.2.7. A stereo Float32 Gain change applies at its frame, with the last value winning when the frame is shared. A Windows fixture loaded the actual `.clap` and checked separate and in-place output, invalid events and parameter propagation. Headers were pinned to `29ffcc273be7c7c651f6c9953b99e69700e2387a`. Ubuntu CI and a four-language guide were added. Real DAW behavior, state saving and a custom UI were still future work. Formal release was on hold. [CLAP example](../sdk/portable-dsp/README.md#build-the-optional-clap-gain-effect)

Run 47246172335 for `d46dd54d` passed module loading and audio processing in the Ubuntu CLAP job and the standalone job without CLAP. [CI results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47246172335)

<a id="portable-dspで別々の入力出力バッファーを扱う"></a>
## Use separate input and output buffers

From `ceb25228`, planar gain smoothing and delay gained overloads for distinct outputs. Independent inputs are preserved. A same-channel exact alias can be processed in-place. Partial overlap, cross-channel input/output overlap and overlapping outputs are refused before processing. Windows verified sample parity, mixed in-place and separate channels, retry after rejection and delay history. Four library tests, an installed-library app and four-language documentation passed. Host and real-time tests remained open. Formal release was on hold. [Separate-output contract](../sdk/portable-dsp/README.md#write-to-separate-output-buffers)

Run 47245174093 for `12eb78da` passed the Ubuntu standalone build, tests, install and independent app. [CI results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47245174093)

<a id="portable-dspでチャンネル別の音声バッファーを処理"></a>
## Process separate channel buffers in Portable DSP

From `2b5abe32`, `GainSmoother` and `Delay` process each channel's Float32 array using `process_planar`. Gain and delay matched interleaved processing sample for sample, and switching layouts preserved state. Null channels, out-of-range events and delay channel mismatches were rejected without changing state or samples. Four Windows library tests, an installed-library app and the earlier Ubuntu standalone job 47243500937 passed. Real plug-in hosts and real-time performance were unverified. Formal release was on hold. [Process separate channel buffers](../sdk/portable-dsp/README.md#process-separate-channel-buffers)

Run 47244326725 for `a63e504a` passed the Ubuntu standalone build, tests, install and independent app. [CI results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47244326725)

<a id="portable-dspでシーク直後のゲインを復元"></a>
## Restore Portable DSP gain immediately after seeking

From `8bef4aa9`, `GainTimeline::restore_before` restores the smoother state immediately before the restart frame, using earlier scheduled points without processing audio again. An event exactly at the seek frame remains for ordinary block processing. On Windows, restarting at each of 14 frames matched continuous playback. The checks included a ramp in progress, retargeting, the 64-bit limit and invalid initial gain. Three library tests, an installed-library consumer and four-language guide generation passed. Plug-in hosts and real-time performance were unverified. Formal release was on hold. [Restore gain after a seek](../sdk/portable-dsp/README.md#restore-gain-after-a-seek)

<a id="portable-dspでゲインの予定を音声ブロックに割り当てる"></a>
## Map scheduled gain changes to Portable DSP blocks

`e58d0fff`. `GainTimeline` maps points on the host's absolute frame clock to block-relative `GainRampEvent` values. A boundary point moves to offset zero of the next block. Insufficient output capacity returns the required count without consuming events, and the same block can be retried. Windows verified frame positions above 2 to the 53rd power, 64-bit limits and whole-range parity with split output. Three library tests, an independent installed-library app and the four-language guide check passed. Restoring smoother state after seek and connecting a native host were later work. Formal release was on hold. [Map scheduled gain to audio blocks](../sdk/portable-dsp/README.md#map-scheduled-gain-to-audio-blocks)

<a id="portable-dspでブロックをまたぐゲインのランプを処理"></a>
## Ramp gain across block boundaries in Portable DSP

`c87343ed`. `GainSmoother` moves linear amplitude gain from an event frame to the target over a specified duration in frames. It retains its state across blocks and starts a replacement ramp from the latest applied gain. Reset accepts a fixed value. Windows tests compared single-pass and split processing, interruption, empty blocks, reset and state retention on invalid events. Two library tests and the independent installed-library app passed. Examples and diagrams were updated in four languages. Host integration and real-time performance were unverified. Formal release was on hold. [Ramp gain across blocks](../sdk/portable-dsp/README.md#ramp-gain-across-block-boundaries)

<a id="portable-dspでフレーム単位のゲイン変更を処理"></a>
## Apply gain changes at individual frames in Portable DSP

`3bf6e7b2`. `process_gain_events` switches gain for every channel from a specified frame. Events exactly on a boundary go at offset zero in the next block. Single-pass and split stereo processing matched in output and carried gain. Out-of-range, duplicate, unsorted or non-finite events are rejected before changing samples or state. Two Windows library tests and an independent installed-library consumer passed. Instructions and diagrams were updated in four languages. Host handoff at block boundaries and the smoothing contract were next. Formal release was on hold. [Gain event API](../sdk/portable-dsp/README.md#change-gain-at-a-frame-within-a-block)

<a id="portable-dspの単体cに固定長ディレイを追加"></a>
## Add a fixed-length delay to standalone Portable DSP C++

`cf4b999a`. `ProcessSpec` sets sample rate, maximum block length and channel count. `Delay` delays by an integer number of frames. Preparation allocates the history, and processing uses no allocations. One-pass stereo processing and three blocks produced the same output and delay tail. Invalid calls preserved history and reset starts in silence. Two Windows library tests and an installed-library consumer passed. The four-language guide gained an API example and diagram. Host operation and real-time performance were unverified. Formal release was on hold. [Delay a stream across blocks](../sdk/portable-dsp/README.md#delay-a-stream-across-blocks)

<a id="portable-dspの単体c実行を開始"></a>
## Run Portable DSP in a standalone C++ application

`90b1b967`. The development plan added Portable DSP as an independent OSTF SDK component. On Windows, copying only `sdk/portable-dsp` was enough to build, test and install it with Clang 23.1.6 and CMake. A separate C++ app used the installed target and produced two stereo frames `0.25, -0.25, 0.5, -0.5`. The four-language guide and MIT notice were added. Ubuntu standalone CI awaited the develop push. Adapters, real-time performance and Studio migration were unverified. The processing contract for sample rate, maximum block length, prepare and reset was next. Formal release was on hold. [Standalone C++ preview](../sdk/portable-dsp/README.md)

<a id="拡張wavヘッダーの整数pcmを照合できるようにした"></a>
## Verify integer PCM with an extensible WAV header

`305510f1`. Shared PCM checks in TypeScript and Python now support integer `WAVE_FORMAT_EXTENSIBLE` with one or two channels and matching valid and stored bit depths. The checks verify extension size, subtype and channel mask. The DAW check read a 16-bit mono WAV and verified its samples and original SHA-256. Eighty-four MusicXML tests, the TypeScript 24-bit stereo regression and 64 cross-SDK freeze cases passed locally. The four-language guide and API contract were updated. Independent DAW output remained unverified. Formal release was on hold. [DAW diagnostic guide](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md#capture-json-diagnostics) · [Extensible WAV header specification](https://learn.microsoft.com/en-us/windows/win32/api/mmreg/ns-mmreg-waveformatextensible)

<a id="dawの出音検証でriffwaveの構造も確認"></a>
## Check RIFF/WAVE structure when verifying DAW audio

`17748e3f`. The verifier now uses the SDK's PCM RIFF/WAVE structure checks. A wrong byte rate, duplicate data chunk or bytes past the RIFF boundary yields `wav-invalid` even when samples match. WAVs with correctly padded ancillary chunks pass. Eighty-three MusicXML tests and twelve diagnostics at 12 and 48 kHz passed locally. The four-language guide documents format tag 1. Independent DAW output remained unverified. Formal release was on hold. [Audio diagnostics](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md#capture-json-diagnostics)

<a id="daw診断を48-khzでも照合"></a>
## Check DAW diagnostics at 48 kHz as well

`844a58c6`. The fixture generates six cases at 12 and 48 kHz, and the `--check` JSON reports the rate checked. The mismatched 48 kHz case declares 12 kHz in its header while keeping the frame count. All twelve local cases passed, and 12 kHz `expectations.json` remained byte-identical. The develop Ubuntu job runs the rates separately and retains both reports. The four-language guide gained the 48 kHz command. Formal release was on hold. [Reproduce the diagnostic checks](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md#diagnostic-fixture)

GitHub Actions run 47236406998 for `576311bb` passed both rates and saved both reports. Independent DAW capture had not been performed. The next step was to use the 48 kHz request to compare audio and save traces when an adapter became available. [CI results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47236406998)

<a id="dawアダプターの保存タイミング証跡を必須にできるようにした"></a>
## Require saved and timing evidence from DAW adapters when needed

`3e33d1b3`. `run-adapter --require-evidence` requires the save trace, timing acceptance before and after the conflict, and original MusicXML. The verifier compares the records with saved OSTFPs and lists missing files together in JSON. Evidence remains optional for the audio-only route. Eighty-two MusicXML tests passed locally across both routes, and commands and links were checked in four languages. The preceding run 47235036012 passed six DAW diagnostics. Ubuntu distribution stopped at untranslated reader material. Independent DAW output remained unverified. Formal release was on hold. [Require adapter evidence](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md#require-adapter-evidence)

<a id="dawの書き出し診断を4言語で案内"></a>
## Explain DAW export diagnostics in four languages

Run 47233073116 for `28e45e31` passed DAW diagnostics, Windows and macOS distribution, and Ubuntu and macOS native tests. Ubuntu distribution stopped at the reader check. A four-language guide maps six test procedures to error codes. All six passed locally, including exit 2 and revisions 3 and 2 for the stale Undo case. Using the per-file report from `tools/render_reader_editions.py collect` to review MusicXML terminology, numbers and sample positions was next. Independent DAW output remained unverified. Formal release was on hold. [Four-language diagnostic guide](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md) · [CI results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47233073116)

<a id="daw診断のci成功を確認しオフライン配布資料のリンクを修正"></a>
## Verify DAW diagnostics and repair offline distribution links

Run 47232017411 for `276ab9cf` passed the separate diagnostics job and saved all six JSON reports. Ubuntu distribution passed the API index, then stopped at an external link to the draft freeze specification in the offline spec. The draft section was removed from the specification entry page and the four reader editions regenerated. Candidate schemas and distribution layout passed locally. The Overview retains the freeze link. A per-file and per-language report confirmed that 4,999 translations across 21 files were missing, the same as before the change. Independent DAW output remained unverified. Formal release was on hold. [Diagnostic and distribution results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47232017411)

<a id="ciを止めていたapi用例へのリンクを修正"></a>
## Repair API example links that stopped CI

GitHub Actions run 47231389051 for `42edd05e` failed TypeScript API freshness on all three OSes. The example call sites had moved, so both the TypeScript and JavaScript pages were regenerated. The API index and six DAW diagnostics passed locally. DAW diagnostics moved to their own Ubuntu job so their result is visible apart from distribution. The local catalogue before the progress entry still lacked 4,990 translations. Checking the separate job and filling translation gaps were next. Independent DAW output remained unverified. Formal release was on hold. [CI before the fix](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47231389051)

<a id="developのciで診断再現データを照合"></a>
## Check the DAW diagnostic fixtures in develop CI

`35abf899`. The Ubuntu SDK verification job gained a step that creates and runs all six DAW diagnostic fixtures and retains the JSON. The same command passed locally. Checking the GitHub Actions report and using a 48 kHz request for real exports when available were next. Independent DAW output remained unverified. Formal release was on hold. [Use the diagnostic fixture](../examples/sdk/musicxml-playback/README.md#diagnostic-fixture)

<a id="6つの診断例を実際の検証コマンドで一括照合"></a>
## Run six diagnostic fixtures through the verification CLI

`d2087c8f`. The `--check` option runs all six cases and checks their exit codes and required JSON fields in stdout or stderr. It returns CI-readable JSON for every case even on mismatch. Restoring only the missing WAV made just that case fail to produce its expected error. Automating the command and retaining its JSON in develop CI was next. Independent DAW output remained unverified. Formal release was on hold. [Use the diagnostic fixture](../examples/sdk/musicxml-playback/README.md#diagnostic-fixture)

<a id="アダプター向けの診断再現データを追加"></a>
## Add reproducible diagnostics for adapter developers

`17119917`. A 12 kHz fixture reproduces six cases without launching a DAW. Missing WAV, wrong sample rate, wrong save stage, stale Undo revision, stale acceptance and malformed save-trace JSON produced the expected CLI exit codes and JSON fields. Eighty-one MusicXML tests passed. Running the cases together in CI was next. Independent DAW output remained unverified. Formal release was on hold. [Use the diagnostic fixture](../examples/sdk/musicxml-playback/README.md#diagnostic-fixture)

<a id="証跡ファイルの読み取りエラーを切り分け"></a>
## Distinguish evidence-file read errors

`8458c94e`. JSON syntax, encoding and size failures are distinct from a save trace or acceptance mismatch. Syntax errors report line and column, encoding errors give a byte offset, and oversized inputs report the limit. Optional evidence is read before the audio comparison. Eighty-one MusicXML tests and synthetic checks at 12 and 48 kHz passed in both SDKs. Reproducible diagnostic codes and fields for adapter developers were next. Independent DAW output remained unverified. Formal release was on hold. [Use JSON diagnostics](../examples/sdk/musicxml-playback/README.md#capture-json-diagnostics)

<a id="保存履歴と受け入れ記録の失敗箇所をjsonで返す"></a>
## Return precise save-trace and acceptance failures as JSON

From `fb90fac4`, save-trace errors identify the operation and field and carry expected and actual values. Acceptance errors identify which side of the conflict, the checked stage and the OSTFP and MusicXML digests. The CLI detected Undo referencing an old revision and reuse of the pre-conflict acceptance. Both SDKs' 48 kHz synthetic check passed. Distinguishing invalid evidence JSON or encoding from a failed content check was next. Independent DAW output remained unverified. Formal release was on hold. [Use JSON diagnostics](../examples/sdk/musicxml-playback/README.md#capture-json-diagnostics)

<a id="wav書き出しの設定違いとアダプターの失敗を区別"></a>
## Distinguish WAV export settings and adapter failures

From `fffd70df`, WAV sample rate, channel count, bit depth and frame-count mismatches report expected and actual values. Invalid headers, truncated PCM, missing files, an unsuccessful exit and a timeout have distinct codes. The 12 and 48 kHz synthetic checks passed in both SDKs. Distinguishing the failed step and expected and actual values for save traces and acceptances was next. Independent DAW output remained unverified. Formal release was on hold. [Use JSON diagnostics](../examples/sdk/musicxml-playback/README.md#capture-json-diagnostics)

<a id="取り違え診断をアダプター向けのjsonでも返す"></a>
## Return wrong-file diagnostics as adapter-readable JSON

From `af3fda7f`, the verifier adds `--diagnostics-json`. Codes identify wrong OSTFP state, changed source WAV, recording resource binding and audio mismatch. The result can also carry the first mismatching frame and matching candidates. The verifier emits one JSON result even when the adapter writes to stderr. Seventy-two MusicXML tests and both SDKs' 48 kHz synthetic checks passed. Structured settings, missing-files and timeout errors were next. Independent DAW output remained unverified. Formal release was on hold. [Use JSON diagnostics](../examples/sdk/musicxml-playback/README.md#capture-json-diagnostics)

<a id="ostfpの保存段階と録音の参照先を診断"></a>
## Diagnose wrong OSTFP stages and recording asset bindings

From `afdc9a63`, an OSTFP from another stage now reports the matching content stage even if it is recompressed. If both WAVs remain intact and only a region binding changed, the diagnostic names the region, channel, actual asset ID and expected asset ID. Seventy MusicXML tests and both SDKs' 48 kHz synthetic self-check passed. Returning these diagnostics as adapter-readable JSON was next. Independent DAW output remained unverified. Formal release was on hold. [Diagnose mixed-up files](../examples/sdk/musicxml-playback/README.md#capture-mismatch-diagnostics)

<a id="書き出したwavのチャンネルと保存段階の取り違えを診断"></a>
## Diagnose exported WAVs with the wrong channel or stage

From `afafadc9`, a changed source WAV inside OSTFP now reports the file name, channel, actual SHA-256 and expected SHA-256. A mismatching per-channel render is compared against every frame of the other reference WAVs. In the fixture, a Save-stage WAV contained the competing save's audio. The verifier reported both the competing save and Undo because they match. The synthetic 48 kHz self-check passed in both SDKs. Wrong OSTFP stages and changed resource bindings were next. Independent DAW output remained unverified. Formal release was on hold. [Diagnose mixed-up files](../examples/sdk/musicxml-playback/README.md#capture-mismatch-diagnostics)

<a id="アダプターの部分出力と時間切れを検出"></a>
## Detect partial adapter output and timeouts

From `df53ee5b`, the verifier names every missing OSTFP, WAV and MusicXML file. It rejected a synthetic adapter that exited successfully with three files missing and checked the diagnostics for a timeout and exit code 7. Partial output is kept for investigation. Sixty-six MusicXML tests and both SDKs' 48 kHz self-check passed. Detecting exchanged stages or channels in exported files was next. Independent DAW output remained unverified. Formal release was on hold. [Run and verify an adapter](../examples/sdk/musicxml-playback/README.md#run-a-local-capture-adapter)

<a id="指定したdawアダプターを実行しその出力を照合"></a>
## Run a chosen DAW adapter and check its output

From `14cde333`, the command checks prepared inputs and SHA-256, invokes a local adapter and verifies its OSTFPs, WAVs and optional save trace and acceptance records. A 48 kHz synthetic adapter passed in both SDKs. The command rejected changed inputs, an existing destination and a stale acceptance returned by an adapter that exited successfully. Sixty-four MusicXML tests passed. Partial output and timeouts were next. Independent DAW output remained unverified. Formal release was on hold. [Run and verify an adapter](../examples/sdk/musicxml-playback/README.md#run-a-local-capture-adapter)

<a id="外部daw向けに操作と出力を定義した依頼を生成"></a>
## Generate a request with steps and outputs for an external DAW

From `beb009dc`, at 12 and 48 kHz, `prepare` records source OSTFP and MusicXML hashes, six actions including a save conflict, and the names of five OSTFPs and ten WAVs. The request expects no output for the rejected save. It defines Undo as restoring the other editor's state and Redo as restoring the tempo-imported state. Input digests matched at both rates and 61 MusicXML tests passed. Running a local adapter and verifying its output was next. Independent DAW output remained unverified. Formal release was on hold. [External adapter request](../examples/sdk/musicxml-playback/README.md#capture-adapter-request)

<a id="daw向けの再現データ一式を出力"></a>
## Export a full reproduction set for DAW verification

From `502d5bfc`, the reference host exports five SQLite-saved OSTFPs, ten synthetic WAVs, the save trace, acceptance records, MusicXML and capture source information. The standard verifier reopens the 19-file 48 kHz set and both SDKs agree. The exporter leaves existing destinations intact and retains the reference-data label. Sixty MusicXML tests passed. File names and steps in a machine-readable adapter request were next. No independent DAW output had been captured. Formal release was on hold. [Export the reference capture](../examples/sdk/musicxml-playback/README.md#export-the-reference-capture)

<a id="競合前後のテンポ受け入れ記録を照合"></a>
## Verify tempo acceptances before and after a conflict

From `c7bcef5c`, the verifier checks both acceptances against the submitted OSTFP and original MusicXML. It detects a stale record after a recording was moved, reformatted MusicXML, and reviewed positions absent from Save or Redo. The 48 kHz synthetic run checked both the save trace and the acceptance records. Sixty MusicXML tests passed. Exporting the reference host's actual saves together with both records was next. Independent DAW output remained unverified. Formal release was on hold. [Check the evidence used for the new review](../examples/sdk/musicxml-playback/README.md#submitted-review-proof)

<a id="提出された保存履歴を5時点のostfpと照合"></a>
## Compare a submitted save trace with five OSTFP snapshots

From `9244e69d`, optional save-trace verification checks that a rejected save leaves the storage revision unchanged and that the retry, Undo and Redo reference the correct revisions and ZIPs. A recompressed Undo can be checked if the trace records its own SHA-256. Both SDKs verified the 48 kHz synthetic example, and 58 MusicXML tests passed. Checking tempo acceptances before and after the conflict was next. Independent DAW output remained unverified. Formal release was on hold. [Submitted save-trace format](../examples/sdk/musicxml-playback/README.md#submitted-save-trace)

<a id="sqliteに保存したostfpを出音の検証に接続"></a>
## Verify audio against OSTFPs saved in SQLite

From `c00f62ee`, the 12 and 48 kHz self-checks use the reference host's SQLite saves. When another editor first saves a recording move, the host rejects the stale candidate and acceptance before reviewing again. Five OSTFPs spanning Save, Undo and Redo are read from SQLite. Both SDKs match ZIP identities and recording placements. Fifty-five MusicXML tests passed. The per-channel WAVs were synthetic. Checking externally submitted save traces against the ZIPs was next. No independent DAW output had been captured. Formal release was on hold. [Verify DAW saves and audio](../examples/sdk/musicxml-playback/README.md#daw-tempo-capture)

<a id="提出されたostfpを両sdkで照合"></a>
## Check submitted OSTFPs in both SDKs

From `5a918798`, the offline command checks native Visit in Python and can check the same bytes in JavaScript. The synthetic 48 kHz run recorded distinct SHA-256 values for the recompressed Save ZIP and the SDK-generated Redo ZIP, with matching recording placements in both SDKs. Fifty-five MusicXML tests and the existing move-conflict case passed. Adding SQLite-backed Save and Undo/Redo to the 48 kHz fixture was next. Independent DAW output remained unverified. Formal release was on hold. [Verify DAW saves and audio](../examples/sdk/musicxml-playback/README.md#daw-tempo-capture)

<a id="48-khzのsdk候補と再圧縮したostfpを照合"></a>
## Compare SDK candidates and recompressed OSTFP at 48 kHz

From `827237a2`, the self-check opens SDK-generated Save and Redo candidates at 12 and 48 kHz. Recompressing the 48 kHz candidate with DEFLATE keeps the required first two ZIP members in order. The SHA-256 changes while recording state, source WAVs and per-channel audio match. A project with the second source WAV modified and its hash updated is rejected. Fifty-five MusicXML tests passed. Cross-SDK playback comparison of submitted OSTFPs was next. Independent DAW output remained unverified. Formal release was on hold. [Run the 48 kHz check](../examples/sdk/musicxml-playback/README.md#capture-at-48-khz)

<a id="48-khzのdaw書き出しを照合できるようにする"></a>
## Verify DAW exports at 48 kHz

From `94e5770b`, the fixture adds 48 kHz sources and mono PCM16 export while retaining the 12 kHz version. Python and JavaScript matched playback positions at five stages on two channels at both rates. After the 48 kHz save, recording two starts at frame 43200 and reaches its source end at frame 59200. Fifty-three MusicXML tests passed. SDK candidates and recompressed ZIPs were next. No independent DAW output had been captured. Formal release was on hold. [Verify DAW audio](../examples/sdk/musicxml-playback/README.md#daw-tempo-capture)

<a id="daw検証のフレーム位置を両sdkで照合"></a>
## Compare DAW verification frame positions in both SDKs

From `39d39e9c`, native Visit in Python and JavaScript matched frame positions at five stages on two channels. The verifier reports the first mismatching frame, actual and expected values, and maximum error. Synthetic input exposed a one-frame playback delay at frame 10800 and unexpected audio at frame 15000. Fifty-two MusicXML tests passed. A 48 kHz option for DAWs unable to export at 12 kHz was next. Independent DAW output remained unverified. Formal release was on hold. [Verify DAW audio](../examples/sdk/musicxml-playback/README.md#daw-tempo-capture)

<a id="dawの保存ファイルとチャンネル別wavを照合する手順を追加"></a>
## Add a procedure to compare DAW saves with per-channel WAVs

From `966bb830`, an offline check follows a tempo edit, Undo and Redo on two channels. It inspects five OSTFP snapshots and ten mono WAVs to compare source WAVs, playback starts, source frames and silence intervals. Fifty-two MusicXML tests and the CLI passed. The verifier detected a one-frame delay, audio in a silent interval and an Undo that also reverted another editor's move. Real DAW output had yet to be captured, and release was on hold. Comparing the expected values with native Visit in both SDKs was next. [Verify DAW saves and rendered audio](../examples/sdk/musicxml-playback/README.md#daw-tempo-capture)

<a id="録音の配置を変更した相手の編集をundo後も保持"></a>
## Keep a recording moved by another editor after Undo

From `ed3dfb9a`, a save conflict moves a second recording from tick 1440 to 720. The new position crosses the change to 144 BPM, so a fresh review recalculates timing and silence. The recording starts at `144/173` seconds after the tempo edit and at `3/4` seconds after Undo. Saving, Undo and Redo retain the other writer's tick and both WAVs. Both SDKs matched ZIP and SQLite records, and 48 MusicXML tests passed. A procedure to verify a real DAW's saves and per-channel renders was next. Formal release was on hold. [Reproduce a conflicting recording move](../examples/sdk/musicxml-playback/README.md#multiple-recordings-move)

<a id="別の編集者が差し替えたwavを再確認とundoで保持"></a>
## Preserve a WAV replaced by another editor through review and Undo

From `d03dae2c`, a second editor changes one sample inside the second WAV's read range, updates the Production and Manifest hashes and saves first. Core, the first WAV and both positions remain fixed. Both hosts reject the old candidate and record the new WAV hash during a fresh review. Reapplying, Undo and Redo all preserve the replacement. ZIP and SQLite save records match, and 48 MusicXML tests passed. A placement conflict for the second recording was next. Real DAW use was unverified, and formal release was on hold. [Reproduce a conflicting WAV replacement](../examples/sdk/musicxml-playback/README.md#multiple-recordings-replacement)

<a id="複数録音のテンポ変更で保存競合とundoredoを照合"></a>
## Compare tempo save conflicts and Undo/Redo with several recordings

From `3166c6cf`, both implementations replayed another editor saving the Manifest first in an OSTFP with two WAVs. An unchanged Core still invalidated the old acceptance. Only a new review could authorize the candidate. Undo and Redo restored exact ZIP bytes and preserved both recording positions, WAVs, later tempo changes and tempo notation. Python and JavaScript checked each other's SQLite records. Forty-eight MusicXML tests passed. A conflict that replaces only the second WAV was next. Real DAW use was unverified, and formal release was on hold. [Save and restore several recordings](../examples/sdk/musicxml-playback/README.md#multiple-recordings-save)

<a id="複数の録音を確認した記録からostfp候補を生成"></a>
## Build an OSTFP candidate after reviewing several recordings

From `14fced30`, the multi-recording acceptance produces an OSTFP candidate. Reopening it verifies every region's channel, placement, source frames and WAV. The byte comparison showed changes only to the opening BPM and affected reference hashes. JavaScript reopened the actual candidate and matched both channels against a separate OSTFP fixture. Forty-eight MusicXML tests and the CLI passed. Saving conflicts, Undo and Redo were next. Real DAW output was unverified, and formal release was on hold. [Build the multi-recording candidate](../examples/sdk/musicxml-playback/README.md#multiple-recordings-stage)

<a id="複数の録音をまとめて確認済みとして記録"></a>
## Record acceptance for several recordings together

From `1b306d54`, a Python reference command records acceptance against the complete comparison and the SHA-256 of the original OSTFP, Core, MusicXML and every WAV. It rejected a one-sample edit to the second WAV, a Manifest-only save and a reordered WAV list in the record. Forty-seven MusicXML tests, CLI issuance and revalidation and SDK preview comparison passed. Generating a candidate while rechecking all accepted recordings was next. Real DAW output was unverified, and formal release was on hold. [Accept and revalidate several recordings](../examples/sdk/musicxml-playback/README.md#multiple-recordings-acceptance)

<a id="チャンネルごとに異なるwavを使う録音の位置を両sdkで照合"></a>
## Compare recordings backed by different WAVs in both SDKs

From `7aa7ef84`, an OSTFP binds separate WAVs at 8,000 and 11,025 Hz. Python previews before and after the tempo edit matched JavaScript native Visit. The second recording moved but preserved source range `[1000,5000)` and `95/1764` seconds of silence. Forty-five MusicXML tests, earlier frame and comp checks, and two one-region save/restore examples passed. Recording one acceptance for all regions and WAVs was next. Real DAW output was unverified, and formal release was on hold. [Compare multiple recordings](../examples/sdk/musicxml-playback/README.md#multiple-recordings)

<a id="同じテンポ変更が複数の録音に与える影響を比較"></a>
## Compare the effects of one tempo edit on multiple recordings

From `ae8cee26`, the Python example gained `--all-recordings`. Two recordings on separate audio channels were checked. The second stays inside the 144 BPM segment, so its timeline time moves while its playback duration and final source frame stay fixed. Forty-five MusicXML tests and two existing save/restore examples passed with both implementations. Multi-region review was read-only. Checking two different WAV bindings with JavaScript native Visit was next. Real DAW use was unverified, and formal release was on hold. [Reproduce the multi-recording comparison](../examples/sdk/musicxml-playback/README.md#multiple-recordings)

<a id="録音区間の途中でテンポが切り替わる場合の保存と復元"></a>
## Save and restore a recording that crosses a tempo change

From `22f89c41`, a fixture places a change to 144 BPM at tick 960 inside the recording. JavaScript reads the Core BPM token as a rational and compares playback duration across the tempo boundary with the source frames computed by the SDK. Python and JavaScript matched on save conflict, reapplication, Undo/Redo, recording times, WAV and ZIP identities and SQLite save records. The previous fixture was retested. Reviewing the effect on multiple recordings was next. Real DAW output was unverified, and formal release was on hold. [Reproduce the recording tempo checks](../examples/sdk/musicxml-playback/README.md#native-region-tempo-save)

<a id="確認済み録音テンポの保存と復元を両sdkで照合"></a>
## Compare save and restore for an accepted recording tempo in both SDKs

From `4ac3af4c`, the JavaScript reference host checked the acceptance against the original ZIP, Core, MusicXML and WAV, then replayed a save conflict, reapplication, Undo and Redo. ZIP identities, recording positions and silence intervals agreed with Python at every stage. Each implementation reopened the other's SQLite database and found four successful save records and no record for the refusal. A later tempo change inside the region was next. Real DAW playback was unverified, and formal release was on hold. [Reproduce in both hosts](../examples/sdk/musicxml-playback/README.md#native-region-tempo-save)

<a id="確認済みの録音テンポを条件付き保存とundoに接続"></a>
## Connect accepted recording tempo to conditional save and Undo

From `4c5c5b1a`, the Python reference host reproduced a conflict where another writer saved only the Manifest. The acceptance expired even though the embedded Core matched. Saving required a fresh review and a rebuilt candidate. Undo and Redo restored the ZIP, recording positions and silence intervals for each stage. WAV and the notated tempo marks matched. The next step was to check save records and native playback positions in JavaScript. Formal release was on hold. [Save and restore recording tempo](../examples/sdk/musicxml-playback/README.md#native-region-tempo-save)

<a id="確認済みの録音テンポからostfp候補を生成"></a>
## Build an OSTFP candidate from the accepted recording tempo

From `b7dd2877`, the reference command rechecks the acceptance record and updates the opening playback BPM and affected reference hashes. It preserves the recording ticks, source frame range, later tempos, notation marks and WAV. Six tests passed, along with CLI candidate creation, stale acceptance rejection, 6.0 schema validation and JavaScript readback of the WAV and native playback position. Conditional saving and Undo/Redo were next. Formal release was on hold. [Create the candidate from an accepted tempo](../examples/sdk/musicxml-playback/README.md#native-region-tempo-candidate)
