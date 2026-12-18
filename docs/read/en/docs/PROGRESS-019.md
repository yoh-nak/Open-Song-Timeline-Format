<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-019.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-019.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-019.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-019.md)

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

[All entries](PROGRESS.md) · 1801–1900

<a id="24ビットwavのdcオフセットを除去する"></a>
## Remove DC offset from a 24-bit WAV

From develop 275e9e49. The standalone WAV tool keeps each PCM24 channel mean as a fraction and subtracts it. Windows CLI checked positive and negative midpoints, clipping at both endpoints, odd-byte mono, stereo across multiple blocks, empty input and existing output protection. An MCP input whose corrected mean was 0 gave the same output and measurements as CLI. Next was investigating WAVE_FORMAT_EXTENSIBLE PCM input and defining read conditions that distinguish container width from valid bits. Formal release remained on hold. [DC offset correction](../sdk/portable-dsp/README.md#center-a-wav-around-zero)

<a id="24ビットwavの極性を反転して飽和数を報告する"></a>
## Invert 24-bit WAV polarity and report saturation

From develop 3ccae5b1. The standalone WAV tool inverts polarity in all PCM24 channels or in one selected channel. Windows CLI checked negative endpoint saturation and its count, preservation of unselected channels, multiple blocks, two inversions without saturation and empty input. MCP inverted just the right channel. Mono conversion then showed a one-step residual due to saturation and cancellation of ordinary samples. Next was testing the rational mean, rounding and saturation when removing PCM24 DC offset. Formal release remained on hold. [Polarity inversion procedure](../sdk/portable-dsp/README.md#invert-the-polarity-of-a-wav)

<a id="24ビットの左右を平均してモノラルにする"></a>
## Average 24-bit stereo to mono

From develop 4ddbb716. The standalone WAV tool preserves PCM24 bit depth when converting to mono. Windows CLI checked left-right cancellation, positive and negative midpoints, full scale, empty input, processing block boundaries and rejection of mono input. MCP checked a 3-frame output and measured peak. Existing tests passed. Next was adding PCM24 polarity inversion and checking a single-channel inversion and saturation at the negative endpoint. Formal release remained on hold. [Mono conversion procedure](../sdk/portable-dsp/README.md#convert-a-stereo-wav-to-mono)

<a id="24ビットwavの前後をトリムして元の位置を記録する"></a>
## Trim the ends of a 24-bit WAV and record the source position

From develop c161949a. The standalone WAV tool trims PCM24 ends and returns the original start position and total frame count. Windows CLI checks covered dropping frames exactly at the ±1 threshold, odd-length mono, stereo block boundaries, silence within the range, and silent or empty input. MCP recorded source start frame 1 and passed the result into a later fade with the original bit depth. Next was averaging stereo PCM24 to mono, checking rounding at midpoints and cancellation. Formal release remained on hold. [Trim procedure](../sdk/portable-dsp/README.md#trim-quiet-audio-from-the-ends-of-a-wav)

<a id="24ビットwavにフェードをかける"></a>
## Apply fades to a 24-bit WAV

From develop 8e012b8c. Linear fading in the standalone WAV tool preserves PCM24 bit depth. Windows CLI checks covered odd-length mono, empty input, byte identity without fades and 8,194 frames of stereo. Both stereo fades crossed processing blocks, and all samples matched an independent calculation. MCP checked the measured peak and output schema, and the WAV matched CLI byte for byte. Next was trimming PCM24 ends and confirming that later fades can use the original source positions. Formal release remained on hold. [Fade procedure](../sdk/portable-dsp/README.md#fade-the-beginning-and-end-of-a-wav)

<a id="24ビットwavのピークを指定値にそろえる"></a>
## Normalize a 24-bit WAV to a specified peak

From develop de68e80f. The standalone WAV tool can normalize to a target peak while preserving PCM24 bit depth. Windows CLI tests checked the positive limit, negative full scale, silent or empty input and stereo with peaks across processing blocks. MCP verified the measured peak and clip count and matched CLI WAV output byte for byte. Next was using the same PCM24 output path for fades and checking range endpoints and block boundaries. Formal release remained on hold. [Normalization procedure](../sdk/portable-dsp/README.md#normalize-a-wav-to-a-target-peak)

<a id="24ビットwavのゲインを調整する"></a>
## Adjust gain in a 24-bit WAV

From develop c207b509. The standalone WAV tool applies fixed gain while preserving PCM24 bit depth. Windows CLI checks covered unity gain with byte identity, positive and negative rounding at half gain, clipping of 3 samples at double gain, muting, maximum float32 gain and stereo across multiple blocks. MCP results and WAV bytes matched CLI. Existing tests including PCM16 passed. Next was connecting target-peak normalization for PCM24 to the same gain operation. Formal release remained on hold. [Gain procedure](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)

<a id="24ビットステレオwavを左右に分けて再結合する"></a>
## Split and rejoin a 24-bit stereo WAV

From develop 0eb0bac0. Channel selection and stereo joining in the standalone WAV tool support 3-byte PCM24. Splitting and rejoining matched the original WAV byte for byte with 4,103 frames and empty input in Windows CLI, and with an odd-length 3-frame example in MCP. CLI checks covered the output byte-rate limit and mixed bit depths. PCM16 analysis and processing regressions passed in CLI and MCP. Next was checking rounding, saturation and result reporting when applying gain while preserving PCM24 width. Formal release remained on hold. [Split and rejoin channels](../sdk/portable-dsp/README.md#split-and-rejoin-a-stereo-wav-with-mcp)

<a id="24ビットwavをサンプル値を保って連結する"></a>
## Join 24-bit WAVs while preserving sample values

From develop b8c58313. The standalone WAV tool appends matching PCM24 files in playback order. Windows CLI checks covered odd and even mono byte counts, stereo across multiple blocks and empty input. The two ranges extracted from the joined file matched both inputs byte for byte. Mixed bit depths were rejected before output in either order. MCP output schema and bytes were checked. Next was verifying PCM24 channel splitting and joining. Formal release remained on hold. [WAV joining procedure](../sdk/portable-dsp/README.md#append-one-wav-after-another)

<a id="24ビットwavの前後に無音を追加する"></a>
## Add silence to both ends of a 24-bit WAV

From develop ea1a79e0. The standalone WAV tool can add silence of a chosen length before and after PCM24 audio. Windows CLI checks covered odd-length mono, stereo with silence spanning multiple blocks, empty input and adding zero frames. Extracting the original range recovered the source WAV. Requests whose audio data fit but whose RIFF size exceeded the limit after padding were rejected. MCP output and re-extraction bytes matched expectations, and CLI and MCP regressions passed. Next was joining matching PCM24 files and checking each range against its source. Formal release remained on hold. [Add silence procedure](../sdk/portable-dsp/README.md#add-silence-to-the-ends-of-a-wav)

<a id="24ビットwavを逆再生用に書き出す"></a>
## Write a 24-bit WAV for reverse playback

From develop e866b1d8. The standalone WAV tool can reverse PCM24 frame order. The Windows CLI output for 3 mono frames, 8,201 stereo frames and empty input matched independent WAVs, and reversing twice restored the original bytes. MCP checks covered a 3-frame round trip and the output schema. Existing CLI and MCP tests passed. Next was adding silence to both ends of PCM24 and accounting for padding in the RIFF size limit and frame-width calculations. Formal release remained on hold. [Reverse playback export procedure](../sdk/portable-dsp/README.md#reverse-a-wav-in-time)

<a id="24ビットwavの指定区間を切り出す"></a>
## Extract a range from a 24-bit WAV

From develop 547da118. Standalone WAV extraction supports 3-byte PCM24. CLI, local JSON and MCP preserve sample values, bit depth, sample rate and channel order. Windows CLI tests covered odd-length mono data, empty ranges, stereo across multiple blocks, out-of-range requests and protection of existing files. MCP output passed schema checks and matched CLI WAV bytes. Existing PCM16 tests passed. Next was reversing PCM24 frames with the same output header and checking boundaries and padding. Formal release remained on hold. [Extraction procedure](../sdk/portable-dsp/README.md#extract-a-pcm-frame-range-to-a-new-wav)

<a id="独立wavツールで24ビットpcmを解析する"></a>
## Analyze 24-bit PCM with the standalone WAV tool

From develop 914d31db. CLI, local JSON and MCP can analyze 3-byte integer PCM in mono and stereo. Peak, RMS, DC offset, crest factor and stereo and Mid/Side measurements use 8,388,608 as full scale. Windows checks covered odd-sized mono data, reads crossing 4,096 frames, a one-step stereo difference, DC offset comparison with PCM16 and rejection of PCM24 output operations. Existing PCM16 tests passed. The next step for preserving PCM24 bytes in range extraction was reviewing output headers and odd-byte padding. Formal release remained on hold. [Analysis procedure](../sdk/portable-dsp/README.md#measure-peak-and-rms-in-a-wav-file)

<a id="通知待ちでも適用済みの結果を再取得する"></a>
## Retrieve an applied result while notification is pending

From develop 9fc65854. An authorized client can retrieve the committed result for the same request with `sync: pending` while the Project Sync notification is pending. Windows VST3 and CLAP reference tests checked no duplicate writes, rejection of changed payloads under the same ID and of retrieval from an old connection, deferral of new edits and Undo, and results after notification recovered. OSTFP, SQLite and Project Sync regressions passed. Next was verifying PCM24 reads and normalization in standalone WAV analysis. External transports were unverified. Formal release remained on hold. [Reproduce the check](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="プラグインの読み取り中に切断された操作を止める"></a>
## Stop an operation if the client disconnects during a plug-in read

From develop 668784a3. The shared reference host rechecks connection and authorization after reading plug-in state. A disconnect immediately after a Windows VST3 or CLAP read blocked catalog access, preview, commit, result retrieval and Undo. Native state, project revision and host Undo were checked on rejection. Existing OSTFP, SQLite and Project Sync tests passed. Next was checking how the common operation endpoint distinguishes a pending sync notification from an applied result. Independent DAWs and remote connections were unverified. Formal release remained on hold. [Reproduce the check](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="処理前後のクレストファクターを比較する"></a>
## Compare crest factor before and after processing

From develop df4faf1a. Crest factor can be compared for the same range and windows. In a real file, half gain preserved the ratio. Double gain clipped one sample and lowered it from about 1.8974 to 1.7888. The difference is null when either side is silent. CLI and local JSON results matched, and existing checks including MCP schema validation passed. Next was reviewing PCM24 support in the standalone WAV reader. Formal release remained on hold. [Comparison procedure](../sdk/portable-dsp/README.md#compare-crest-factor-before-and-after-processing)

<a id="独立portable-dspでwavのクレストファクターを測る"></a>
## Measure WAV crest factor with standalone Portable DSP

From develop d921f7f7. The peak-to-RMS ratio for each PCM16 WAV channel can be reported over a selection and per window. A five-frame stereo example gave √5 on the left and √(5/2) on the right. Checks covered silence, an empty selection and a short final window. CLI and MCP JSON matched, and existing CLI, local JSON and MCP tests passed. Next was comparing the ratio over identical windows before and after processing. Formal release remained on hold. [Portable DSP analysis guide](../sdk/portable-dsp/README.md#measure-per-channel-crest-factor)

<a id="カタログ差分の読込失敗から再取得する"></a>
## Retry a failed catalog delta read

From develop 5088a122. One native VST3 or CLAP catalog change was read before the other device’s read failed. The unavailable outcome yielded no partial results. A retry returned each missed update once. Changing the subscription during the second read yielded closed regardless of whether that read succeeded. OSTFP, SQLite, Undo and Project Sync regressions passed for both formats. Measuring WAV crest factor from peak and RMS in standalone Portable DSP was next. Formal release remained on hold. [Reproduce the retry](../examples/sdk/tools-editing/README.md#multi-metadata-rescan)

<a id="閲覧権限のあるカタログだけ差分を取得する"></a>
## Fetch catalog changes within read permissions

From develop 918873a2. Subscribed clients in the reference host can query catalog deltas. VST3 and CLAP renames were detected without advancing the Project Sync revision. The response excluded unauthorized entries. Tests covered refetch, subscription replacement, reconnect, removal of a readable target and disconnect in both directions. OSTFP, SQLite and Project Sync regressions passed for both formats. Next was testing read failures, subscription invalidation and retry during a delta query. Formal release remained on hold. [Reproduce the delta query](../examples/sdk/tools-editing/README.md#multi-metadata-rescan)

<a id="1つのプロジェクトで各デバイスのカタログ改訂を独立に扱う"></a>
## Keep device catalog revisions independent in one project

From develop ce5457ca. With dedicated VST3 and CLAP devices open together, a notification refreshed only its sender’s catalog. The host rejected that device’s stale proposal and accepted the other device’s previewed proposal. Apply advanced the shared project revision and blocked stale proposals. Undo restored both devices’ state bytes and preserved their separate catalog revisions. OSTFP, SQLite and Project Sync regression tests passed. Next was client detection of authorized catalog changes independently of project revisions. Formal release remained on hold. [Reproduce with test plug-ins](../examples/sdk/tools-editing/README.md#multi-metadata-rescan)

<a id="vst3のパラメーター名変更を共通カタログへ反映する"></a>
## Reflect VST3 parameter name changes in the common catalog

From develop 2cf5de8e, a dedicated VST3 test module notifies kParamTitlesChanged when restoring state. The host reads Recalled gain and advances the catalog revision by one, preserving the value and project revision. It refuses the old proposal and Undo of a fresh edit restores state bytes. The equivalent CLAP test, normal VST3 audio and OSTFP, SQLite and Project Sync for both formats passed. Next was checking that a notification from one device in a shared project cannot advance the other's catalog revision. Formal release stayed on hold. [VST3 reproduction steps](../examples/sdk/tools-editing/README.md#vst3-metadata-rescan)

<a id="clapのメタデータ通知でカタログ改訂を進める"></a>
## Advance catalog revision on CLAP metadata notifications

From develop e37949f5, a dedicated CLAP test plug-in changes the display name from Gain to Recalled gain on state restore and emits metadata and value notices together. The reference host advanced the catalog revision by one and both SDKs checked the changed name. Gain and project revision were preserved, and the old proposal was refused. A subsequent value notice left the catalog revision unchanged. A fresh edit and Undo verified the original state bytes. Eleven CLAP tests and VST3/CLAP save and sync regressions passed. Next was connecting VST3 title changes to the same catalog path. Formal release stayed on hold. [Reproduction on real plug-ins](../examples/sdk/tools-editing/README.md#clap-metadata-rescan)

<a id="clapの状態復元で実機の値更新通知を受け取る"></a>
## Receive native value refresh notices when restoring CLAP state

From develop 560c7e79, the CLAP test host reports the count of native value rescans to the reference client. Each valid restore triggered one CLAP_PARAM_RESCAN_VALUES; corrupt state caused no notification or write. Restore to 25% retained catalog and project revisions, then the host rejected an old proposal and applied a fresh edit to 50%. Undo restored the 25% state bytes. Ten CLAP tests and VST3/CLAP save, SQLite and Project Sync checks passed. Next was verifying metadata notification and catalog revision through the same path. Formal release stayed on hold. [Reproduction on real plug-ins](../examples/sdk/tools-editing/README.md#clap-value-rescan)

<a id="ローカルharmonyワーカーへ固定拍子を渡す"></a>
## Send fixed meter to a local Harmony worker

From develop f933dbf3, both SDKs' local worker examples can explicitly select protocol 2. A separate worker distinguished 3/4 and 6/8 bars of the same 2880 ticks and selected the progression accordingly. The old response version and mismatched meter and bar length were rejected. With the bundled worker, 6/8 Core hashes matched between protocol versions. Seven tests passed, including existing protocol 1. Next was checking catalog refresh notifications from real CLAP in the reference host. Formal release stayed on hold. [Local worker example](../../../MUSIC_GENERATION_ENGINE.md#local-harmony-provider)

<a id="harmony-providerへ固定拍子を渡す"></a>
## Pass fixed meter to a Harmony Provider

From develop aec96133, both SDKs pass fixed meter in HarmonyGenerationContext.meter, distinguishing equal-length 3/4 and 6/8. Older candidates without meter can be applied after checking against the original score; candidates specifying the wrong meter are rejected. There were 145 passing JavaScript tests, 116 Python tests and five existing local-worker tests. Regenerating four fixed 6/8 bars produced identical 5622-byte Core in both SDKs, matching the preceding result. Next was adding an explicit meter path for local workers. Formal release stayed on hold. [API reference](../sdk/API_REFERENCE.md)

<a id="固定68の4小節をコード生成から試聴までつなぐ"></a>
## Connect chord generation to audition in four fixed 6/8 bars

From develop 4a5ecddc, the existing composition examples in both SDKs use a fixed 6/8 template. With seed 4, each chord in C, Dm, F, C lasts 1440 Source Ticks. Both SDKs produced matching 5622-byte Core with eight lead notes, eight bass notes and 32 drum hits. Validator gave zero diagnostics. Standalone Portable DSP rendered 96 events to 288000 stereo frames at 48 kHz, with identical WAV bytes at 257 and 4096 frames per block. Seven generation and composition tests and six audition tests passed. Next was supplying meter so Harmony Providers can distinguish equal-length 3/4 and 6/8. Formal release stayed on hold. [Diagram and audition steps](../../../MUSIC_GENERATION_ENGINE.md)

<a id="固定68の2小節を独立portable-dspで試聴する"></a>
## Audition two fixed 6/8 bars with standalone Portable DSP

From develop e6b1798f, both SDKs' two-bar examples and the audition support fixed 6/8. The 3397-byte Core with four lead notes, four bass notes and 16 drum hits matched, with zero diagnostics from both Validators. The standalone C ABI rendered a 144000-frame stereo WAV at 48 kHz, identical byte for byte at 257 and 4096 frames per block. Six generation and five audition example tests passed. Next was connecting chord generation to fixed 6/8 audition in four-bar compose-offline. Formal release stayed on hold. [Generation and audition guide](../../../MUSIC_GENERATION_ENGINE.md)

<a id="カタログ更新後に旧undoの実機書き込みを止める"></a>
## Stop stale Undo from writing after a catalog update

From develop 9884d42e, Windows VST3 and CLAP committed 62.5% gain before the test mapping changed. The old Undo returned catalog-changed and preserved native state and project revision. A fresh 12.5% edit used the current catalog, and its Undo restored the exact state bytes from 62.5%. Existing OSTFP, SQLite and Project Sync checks passed. Next was generating a fixed 6/8 two-bar Phrase in both SDKs for audition with standalone Portable DSP. Formal release stayed on hold. [Reference test](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="カタログ更新後の古いゲイン編集案を止める"></a>
## Block stale gain proposals after a catalog update

From develop ec01949e, VST3 and CLAP adapters reproduced catalog changes after preview and after host validation. Stale revisions returned catalog-changed, and IDs absent from the authorized catalog returned denied. Both retained native state, project revision and Undo. A fresh proposal with the same request ID could be applied and undone. Real audio, OSTFP, SQLite and eight-step Project Sync tests passed. Next was checking old Undo and fresh edits when the catalog changes after Apply. Formal release stayed on hold. [Reference test](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="意味idが同じ複数デバイスから操作先を選ぶ"></a>
## Choose a target when multiple devices share a semantic ID

From develop 670dafc6, when VST3 and CLAP both expose gain under the same semantic ID, the reference client waits for a target selection before proposing an edit. Both state byte sequences and project revision 1 remained intact. Read-only connections and connections without access to the target also made no proposal. Native editing after selection, Undo and existing OSTFP, SQLite and Project Sync tests passed. Next was verifying re-query and refusal when the catalog revision changes after target selection. Formal release stayed on hold. [Reference test](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="vst3とclapのゲインを意味idで見つける"></a>
## Find VST3 and CLAP gain by semantic ID

From develop 9eb0cbe8, both reference hosts publish their test linear gain with a description, semantic ID and provenance. The client checks meaning and unit in its authorized catalog and proposes using the parameter's own ID. Windows VST3 ID 17 and CLAP ID 0 verified the same request, 25% audio, readback and Undo. Existing JavaScript and Python catalog, OSTFP save and restore, SQLite and Project Sync tests passed. Shared vocabulary, external connections, independent DAWs, AU and AAX remained unverified. Next was verifying no writes take place until the client selects a target when multiple candidates have the same semantic ID. Formal release stayed on hold. [Reference test](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="固定68のbassとphraseを生成する"></a>
## Generate Bass and Phrase in fixed 6/8

From develop 733912f9, Bass generates root and fifth as one dotted quarter note each. In the 480 PPQ example, the notes begin at Source Tick 1440 and 2160 and last 720 ticks each. Checks covered the custom Provider's 6/8 beat data, preservation of other tracks and reopening a Phrase with two melody notes, two bass notes and eight drum hits. Both SDKs produced byte-identical Core and zero Validator diagnostics. JavaScript passed 145 tests and Python 116. Formal release stayed on hold. Next was checking the format-independent operation boundary in the reference host against the multi-plug-in design. [Generation guide](../../../MUSIC_GENERATION_ENGINE.md) · [OSTF Tools design](OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md)

<a id="固定68のメロディーを付点四分音符2つで生成する"></a>
## Generate a fixed 6/8 melody with two dotted quarter notes

From develop 6cb56992, an empty fixed 6/8 clip can take the root and fifth for one beat each. The 960 PPQ example starts at Source Tick 2880 and 4320, with 1440 ticks each. Both SDKs sent 6/8 and the two beat intervals to a custom Provider and produced the same 980-byte Core. Reopening a score-only OSTFP gave the same Core and both Validators gave zero diagnostics. Odd PPQ, protected areas, wrong note counts and invalid beat intervals were refused. Next was checking fixed 6/8 Bass against the same clock. Formal release stayed on hold. [Melody API](../sdk/API_REFERENCE.md#generate-a-melody-in-an-existing-clip)

<a id="clap音源で1ブロックに128件の音量変更を処理する"></a>
## Process 128 volume changes in one block on a CLAP instrument

From develop 45804d58, identical volume events sent to standalone DSP and the eight-voice CLAP instrument produced matching output across 128 consecutive 256-frame blocks at 48 kHz. The Windows reference host ran three trials with 20,000 callbacks per path in each. CLAP medians were 30.4–31.8 µs, P99 was 108.7–157.2 µs and the three runs exceeded 5.33 ms 4, 4 and 1 times. The existing Pitch Bend measurement and all ten CLAP tests passed. Next was adding fixed 6/8 to offline Melody Generator. Formal release stayed on hold. [Measurement setup and reproduction](../sdk/portable-dsp/README.md#measure-polyphonic-clap-note-volume)

<a id="独立clap音源で発音中のノートの音量を変える"></a>
## Change a sounding note's volume in the standalone CLAP instrument

From develop ea4a1c59, the one- and eight-voice CLAP reference instruments route note volume events with explicit MIDI channel and key to existing `note_gain`. Multipliers 0.5, 2 and 0.5 applied in sequence to velocity-derived gain while the same key on a different channel kept its volume. Whole 128-frame and split 64-frame output matched standalone DSP sample for sample. An invalid value left output and note state intact. Ten Windows CLAP tests passed. Next was measuring processing time and output under many note volume events. Formal release stayed on hold. [Real-device test](../sdk/portable-dsp/README.md#clap-sine-note-volume)

<a id="実機を元に戻せないときは旧セッションを終了する"></a>
## Close the old session when native state cannot be restored

From develop e2985587, tests forced the second restore to fail and prevented rollback of the first in both VST3/CLAP and a pair of identical VST3 instances. The host published no sync notice and revoked old subscriptions, local inspection, edits and receipt retrieval. It retained saved revision 14 exactly and reopened both states from it. The new session saved an edit at revision 15 and restored the original ZIP with Undo at revision 16. Next was checking per-note gain in standalone Portable DSP CLAP instruments. Formal release stayed on hold. [Reproduction on real plug-ins](../examples/sdk/tools-editing/README.md#reload-an-external-multi-device-save)

<a id="再読込中に確定した新しい保存を保持する"></a>
## Preserve a newer save committed during reload

From develop a32da9d8, real-device tests restored saved revision 10 while another Node process committed revision 11. Both VST3 with CLAP and the two-VST3 configuration restored live state to its pre-reload values while preserving the revision 11 ZIP and earlier sync view. Reopened sessions started from revision 11, and edit 12 followed by Undo 13 exactly restored the winning ZIP. Next was testing that subscriptions and grants expire when native rollback itself fails. Formal release stayed on hold. [Reproduction steps](../examples/sdk/tools-editing/README.md#reload-an-external-multi-device-save)

<a id="別プロセスが保存したostfpを複数デバイスに反映する"></a>
## Apply an OSTFP saved by another process to multiple devices

From develop 2433eb44, multiple devices can reload the next OSTFP saved by another Node process. With real VST3 and CLAP, and with two matching VST3 instances, forcing the second restore to fail rolled back the first as well and preserved the saved ZIP and sync revision. A successful retry restored both devices before a single revision publication. Undo after a fresh edit restored the other process's ZIP. Next was testing contention when a newer save commits during restore. Formal release stayed on hold. [Reproduction on real plug-ins](../examples/sdk/tools-editing/README.md#reload-an-external-multi-device-save)

<a id="同じvst3製品を2つ挿したときの状態を区別する"></a>
## Distinguish the states of two instances of the same VST3 product

From develop d01ba45d, a saved destination can be selected by channel ID and device ID. Two copies of the same product on one Production channel verified independent saves, Undo for the second and reopen on real modules. Both SDKs resolved the same individual references. Undo preserved the first value and restored the ZIP that preceded the second save. Assigning the same destination to two instances was refused before restoring state. Existing VST3 and CLAP save and automation tests passed. Next was applying a shared checkpoint saved by another process to all open native instances. Formal release stayed on hold. [Reproduction steps](../examples/sdk/tools-editing/README.md#save-both-devices-in-one-ostfp)

<a id="vst3とclapを同じostfpに保存する"></a>
## Save VST3 and CLAP in the same OSTFP

From develop 203a1f10, real VST3 and CLAP share an OSTFP checkpoint in SQLite. The test saved VST3 at 50% and then CLAP at 37.5%. Undoing CLAP restored the exact preceding ZIP with VST3 still at 50%. Score, WAV and the other device state were preserved and both SDKs resolved the same saved references. An unsaved value on the other device blocked view publication while retaining the committed ZIP and the unsaved value. Edit and Undo also worked after reopening. Next was identifying saved instances of the same product by device ID. Formal release stayed on hold. [Real-device procedure for two devices](../examples/sdk/tools-editing/README.md#save-both-devices-in-one-ostfp)

<a id="複数デバイスの編集確定と同期ビュー発行をまとめる"></a>
## Unify multi-device edit commit and sync view publication

From develop 7a329955, Apply, Undo and sync view publication share one path in the real VST3 and CLAP reference host. Preview, stale proposals, calls after disconnect and retries emitted no new revision. When view capture failed, the host kept the real device value and last published view, then retried only synchronization to deliver a new revision. Existing OSTFP checks passed in 17 stages per format. The shared path currently handles immediate numeric edits in memory. Next was binding both formats into one OSTFP checkpoint and verifying save and Undo preserve the other device. Formal release stayed on hold. [Reproduction on real plug-ins](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="複数デバイスの操作権限をproject-sync購読に結ぶ"></a>
## Bind multi-device permissions to a Project Sync subscription

From develop 393da969, the VST3 and CLAP reference host ties client operation rights to its subscription. Replacing a VST3 subscription with title-only access revoked listing, read, edit, receipt recovery and Undo on the old connection. Reconnecting could not retrieve old receipts. The connected client read the committed result and could edit and undo CLAP. Existing OSTFP save and Undo were checked over 17 stages per format. This example explicitly publishes a view after commit. Next was unifying commit and publication and verifying that failure or retry emits no extra revision. Formal release stayed on hold. [Reproduction on real plug-ins](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="接続ごとにデバイスの表示と編集結果を制限する"></a>
## Restrict device visibility and edit results per connection

From develop b7e8ad77, two editors and a read-only client connected to the same VST3 and CLAP project. Visibility was restricted by client. Two commits on the same VST3 using the same request ID yielded independently retrievable receipts. Another client's Undo, stale revisions and read-only edits were refused. Listing, reading, retries and Undo were rejected for the disconnected client. A remaining client undid its VST3 change and kept editing and restoring CLAP. Existing direct, OSTFP, SQLite and Project Sync tests passed. Formal release stayed on hold. Next was binding multi-device clients to Project Sync subscriptions and testing scope changes and revocation. [Reproduction on real plug-ins](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="1つのプロジェクトからvst3とclapのゲインを操作する"></a>
## Control VST3 and CLAP gain from one project

From develop 1974b343, one reference host opened real VST3 and CLAP together and a JavaScript client used the same list, preview, commit, read and Undo sequence. Both formats rendered at 25% and Undo restored original state bytes. The other device stayed intact. It rejected hidden targets, mismatched target IDs, stale revisions and Undo after write permission was revoked. Existing OSTFP, SQLite and Project Sync tests passed. Public SDK APIs and release handling were the same as the previous milestone. Next was isolating permissions and results per user in the same project. [Reproduction steps](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="保存済みの点の削除とundoを別toolに同期する"></a>
## Sync saved-point removal and Undo to another Tool

From develop 7ab2392a, Python, JavaScript and two real VST3 Tools compared 12 stages covering removal, Undo, a competing value update and removal after reconfirming. Preview, revoked permission, losing proposals, stale values and requests to remove the last point triggered no additional reads. CLAP selection stayed intact; VST3 and CLAP audio and existing insertion and replacement sync were verified. Independent DAWs, AU and AAX remained unverified, and formal release stayed on hold. Next was using one entry point in the VST3/CLAP reference host to list, query, edit and undo targets. [Sync reproduction steps](../examples/sdk/tools-editing/README.md#sync-removal-of-a-saved-device-point)

<a id="実vst3-toolから保存済みの点を削除する"></a>
## Remove a saved point from a real VST3 Tool

From develop 71aead03, the real VST3 proposal uses the observed value as `before` and `after: null` to remove a point. Saved bytes matched both SDKs. When another connection first saved 0.75 at that point, the stale removal was rejected. Undo of a proposal based on the latest value restored the winning ZIP exactly. Revoked permissions, removal of the final point, audio and existing insertion and replacement sync regressions were checked. Formal release stayed on hold. Next was verifying that another Tool receives committed removal, Undo and contention outcomes. [Reproduction on real plug-ins](../examples/sdk/tools-editing/README.md#request-removal-of-a-saved-device-point)

<a id="保存済みオートメーションの点を削除する"></a>
## Remove a saved automation point

From develop 3ad7636b, both SDKs can remove one existing point from a numeric device step lane. Removing Source Tick 1 produced identical ZIPs, and real VST3 and CLAP retained the preceding value at frames 1 and 2. Removing the first point left the baseline unresolved until the new first point. Removing the final remaining point was rejected. Separate-process Undo restored the original ZIP and VST3 audio, and existing insertion, replacement and sync tests passed. Next was proposing removal from a Tool and checking the observed value and original ZIP. Formal release stayed on hold. [API contract](../sdk/API_REFERENCE.md#remove-a-saved-device-automation-point)

<a id="挿入undo競合で確定した点を別toolに同期する"></a>
## Sync insertion, Undo and winning competing points to another Tool

From develop f42987ac, Python, JavaScript and two real VST3 Tools checked 13 stages covering the initial empty position, insertion, Undo, a save on another lane and a conflict at the same position. The VST3 watcher read `null → 0.125 → null` and then `0.375` from the save that won. Preview, refusal and stale retries caused no extra reads. Existing replacement and proposal-refresh sync checks passed. Formal release stayed on hold. Next was deleting an existing point and checking the retained value and Undo in both SDKs. [Real-device sync example](../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)

<a id="実vst3-toolの挿入案で保存とundoを検証する"></a>
## Verify save and Undo for an insertion from a real VST3 Tool

From develop 02d50f5b, a real Windows VST3 Tool declares insertion at a free Source Tick and returns its proposal through the shared interface. The returned bytes matched both SDKs. The Tool rejected requests targeting another lane or specifying numeric `before`. The host verified the reply, saved it in SQLite, rejected a conflict at the same Tick and restored the exact prior ZIP through Undo. Formal release stayed on hold. Next was checking committed insertion, winning competing saves and Undo in another Tool's Project Sync view. [Reproduction with the real Tool](../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)

<a id="空き位置への挿入をtoolから提案する"></a>
## Propose an insertion at an empty position from a Tool

From develop 423a5845, a Tool can propose adding a point at an empty position using `insert-saved-device-automation-point` with `before: null`. Proposal bytes matched across SDKs, and replace-only permission could not negotiate insertion. The existing SQLite reference host verified preview, revocation, commit and Undo. A competing connection saving the same Tick first caused the stale proposal to be refused. Retargeting the latest ZIP still returned `occupied-point`. Real VST3 and CLAP audio and existing replacement and sync checks passed. Next was connecting a real VST3 Tool that returns insertion proposals. Formal release stayed on hold. [Proposal reproduction steps](../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)

<a id="保存済みの空いているsource-tickに点を挿入する"></a>
## Insert a point at an unused Source Tick in saved automation

From develop dd8bd82d, both SDKs can insert one point at a free position in a numeric device step lane. Inserting at Source Tick 2 produced identical ZIPs, and only sample frame 2 of the real Windows VST3 output changed from 0.5 to 0.125. CLAP audio, prior points and other members stayed intact, and Undo restored ZIP and audio. Undo after reinsertion following a competing save preserved the CLAP edit saved first. Existing replacement and sync and music-generation array insertion regressions also passed. Next was connecting this to a Tool proposal checking the free position and original ZIP. Formal release stayed on hold. [API](../sdk/API_REFERENCE.md#insert-a-saved-device-automation-point)

<a id="型付きパラメーター提案の検証を両sdkで公開する"></a>
## Expose typed parameter proposal validation in both SDKs

From develop a9f9e054, validation previously in reference examples is available directly in the TypeScript/JavaScript and Python development SDKs. Across 23 immediate-edit and 26 automation cases, they agreed on rejection precedence, values and units, and block and frame bounds. Real VST3 Boolean and automation, real CLAP choice, and all 17 save, Undo and reopen stages for both formats passed. The API index and four-language documentation were updated. Formal release stayed on hold. Next was inserting a point at an unused Source Tick in saved automation and checking timing and Undo. [API contract](../sdk/API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal)

<a id="保存履歴17段階を実vst3-toolで読み直す"></a>
## Replay the 17-stage save history on real VST3 Tools

From develop 070ab42c, each real VST3 and CLAP save history supplies view data from Python and JavaScript to two real VST3 Tools for a byte-level comparison across 17 stages. Reopen replaced both subscriptions and rejected notices from the old connection and replies below the requested revision. Duplicate notices and rejected edits caused no additional reads. A rebuilt probe passed existing parameter sync and saved automation regressions. Next was making typed proposal validation a public API in both SDKs. Formal release stayed on hold. [Reproduction on real plug-ins](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

<a id="型付き編集の保存と再オープンをjavascriptでも照合する"></a>
## Verify typed-edit storage and reopen in JavaScript as well

From develop fb73cc7c, JavaScript reads the 17 OSTFP stages recorded per format by the Python reference host with real VST3 and CLAP. ZIP identity, displayed gain, sync revision and notices matched for edits, Undo, concurrent saves and edits after reopening. Snapshots from the old instance were rejected. The existing eight-step real VST3 ABI test also passed. Next was replaying the new history through the real VST3 sync ABI and checking subscription replacement on reopen. Formal release stayed on hold. [Reproduction on real plug-ins](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

<a id="最新の保存から新しい実プラグインを開き直す"></a>
## Reopen the latest save in fresh real plug-in instances

From develop b48cfdd3, a saved OSTFP can be loaded into fresh processing instances and start a separate Project Sync session while retaining its save revision. New Windows VST3 and CLAP processes restored SQLite revision 8 and rejected proposals from the old session. A fresh edit and Undo saved SQLite revisions 9 and 10, and sync notified revisions 2 and 3 of the new instance. Undo exactly restored the reopened ZIP and native state. Next was replaying this save-and-reopen history in JavaScript too. Formal release stayed on hold. [Reproduction on real plug-ins](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

<a id="応答の回収より後続の保存が先だった場合に最新のzipを保つ"></a>
## Keep the latest ZIP when a newer save wins before reply recovery

From develop 7ab4bc7a, a real VST3 or CLAP Apply saved revision 7, then another Node process saved revision 8 before the original reply. SQLite still verified revision 7's record, but the host did not publish the stale notice and retained the latest ZIP and preceding audio. Preview and Apply requested reopening, while prior committed results remained retrievable. Next was opening a new session from the latest save, refusing old requests and verifying fresh edits and Undo. Formal release stayed on hold. [Reproduction on real plug-ins](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

<a id="undoの保存応答が途切れたときに復元結果を回収する"></a>
## Recover an Undo result after its save reply is interrupted

From develop 2b928789, Undo checks the same SQLite save records. On real VST3 and CLAP, interruption before commit preserved the preceding edit and the ability to retry Undo. Losing a reply after commit announced revision 3, with the original ZIP restored, exactly once. A separate process could recover the same Undo receipt and the first Apply result stayed available. Next was testing a later save by another process before reply recovery, requiring reopen without publishing stale state. Formal release stayed on hold. [Reproduction on real plug-ins](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

<a id="型付き編集の保存応答が途切れたときに結果を回収する"></a>
## Recover a typed edit's save result after an interrupted reply

From develop 73f4c0bd, an interrupted save response triggers a SQLite receipt check against the original revision, save-candidate bytes and operation ID. On real VST3 and CLAP, interruption before commit rolled back state. When another proposal committed and its reply was lost, recovery returned saved revision 2 and notified once. Recovery and retry did not rewrite the plug-in or SQLite. Undo, contention and reload tests passed too. Next was losing an Undo response after commit and announcing the restored ZIP and revision once. Formal release stayed on hold. [Reproduction on real plug-ins](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

<a id="競合に勝った保存を再読込して編集を再開する"></a>
## Reload the winning save and resume editing

From develop bef6c84b, the reference host can reload the next committed revision after a save race. On real VST3 and CLAP, revision 4 changed the target to 37.5% and its peer to 50%, notified once and rejected the stale losing proposal. A fresh 62.5% proposal committed revision 5. Undo restored the winning ZIP and native state exactly and notified revision 6. Missing several revisions required reopening and did not update display or audio. Next was losing an Apply response after commit and recovering the revision exactly once from SQLite results. Formal release stayed on hold. [Reload steps](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

<a id="型付き編集が保存競合に負けたときの音声を復元する"></a>
## Restore audio when a typed edit loses a save race

From develop a6584c7f, after the typed edit changed the real plug-in to 50%, a separate Node process saved the other device to SQLite just before OSTFP save. On both real VST3 and CLAP, the losing edit returned `stale` and restored 25% audio and native state bytes. The winning revision 4 ZIP was retained and the losing edit emitted no notice and left no valid Undo. Next was reloading the winning save in the reference host, rejecting the old proposal and verifying editing from the new revision. Formal release stayed on hold. [Reproducing save contention](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

<a id="型付きパラメーターの適用とundoを保存同期する"></a>
## Save and synchronize typed parameter Apply and Undo

From develop c4b31e7b, the reference path saves a committed native value as OSTFP device state before notifying Project Sync. In Windows VST3 and CLAP, changing the target from 25% to 50% saved revision 2 and let a separate client retrieve 50%. The peer stayed at 25%; Undo restored the original ZIP and 25% and announced revision 3. Preview, unit mismatch, stale requests and committed retries sent no new notice. Next was creating actual SQLite save contention and checking that the losing edit restores audio and creates neither a notice nor an Undo entry. Formal release stayed on hold. [Reproduction on real plug-ins](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

<a id="接続解除と同時にパラメーター操作の権限を閉じる"></a>
## Revoke parameter access when a client disconnects

From develop b36ded60, reference-host parameter access is bound to Project Sync subscriptions. With real Windows VST3 and CLAP, disconnecting one client blocked only that client from the catalog, results, edits and subscription. Replacing a subscription with score-only access, or closing the project, revoked the old path. Reconnecting uses a new scope. Existing save, reopen, SQLite and eight-step real VST3 sync checks passed. Formal release stayed on hold. Next was connecting typed Apply and Undo to saved device-state checkpoints and checking that separate connections receive only committed values. [Reference host reproduction steps](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

<a id="クライアントごとに適用結果を分ける"></a>
## Isolate Apply results by client

From develop e3d4b91a, the reference host issues per-client scopes and accepts only operations permitted by both host and client. On real Windows VST3 and CLAP, two clients used the same request ID independently and could not retrieve each other's results. Read-only, revoked and reissued scopes were checked, and Undo restored the original state bytes. Existing simultaneous retries, storage, SQLite and real VST3 sync passed. Formal release stayed on hold. Next was revoking that client's query and result retrieval when it disconnects from the host. [Reproduction steps](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

<a id="適用中の同時再送を一つの変更にまとめる"></a>
## Coalesce simultaneous retries during Apply into one change

From develop 0c03ba9c, the reference host serializes queries, Apply and Undo. Tests on Windows VST3 and CLAP paused after the first write but before recording the Apply result, then sent both a retry with the same ID and a different proposal. Both waited for the first commit. The same request recovered the original result and the changed proposal was rejected as a conflict. One native write and one Undo restored audio and state bytes. SQLite and eight-step real VST3 sync passed. Formal release stayed on hold. Next was binding request IDs to host-issued caller scope and checking that one client cannot recover another client's receipt. [Reproduction steps](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

<a id="適用応答を失ったときに同じ結果を回収する"></a>
## Recover the same Apply result after losing the response

From develop b582505c, the typed immediate-edit reference host includes request IDs. On real Windows VST3 and CLAP, retrying the same ID and proposal bytes returned only the original Apply result even after Undo. Changed proposals conflicted and revoked access was denied, without additional plug-in writes. Save, reopen, SQLite and eight-step live VST3 sync passed. The current reference covers sequential calls and in-memory session retention. Formal release stayed on hold. Next was serializing concurrent calls in `plugin_parameter_host.py` and checking a simultaneous retry applies only once. [Reproduction steps](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

<a id="ネイティブ値の精度エラーでも直前のundoを保つ"></a>
## Keep the previous Undo after a native value precision error

From develop dd1aea41, a real typed CLAP edit attempted 25% to 25.5%. Preview passed because it was in range, but Apply returned `invalid-value` because Float32 readback could not represent it exactly. Audio stayed at 25%, revision and state bytes stayed as last committed and existing Undo restored 37.5%. Save, reopen, SQLite and Project Sync regressions for real VST3 and CLAP passed. Formal release stayed on hold. Next was retrying the same request through the shared entry point after losing a reply and checking Undo was retained. [Reproduction on real plug-ins](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

<a id="同じ型付き提案でvst3とclapのゲインを編集する"></a>
## Edit VST3 and CLAP gain with the same typed proposal

From develop 6e8e4000, the Python reference host takes typed proposals directly and checks the authorized catalog shared by both formats before Apply and Undo. Windows verified matching request bytes from both SDKs, real plug-in audio at 37.5%, 25% and 37.5%, and refusal for unexposed IDs, unit mismatch, permissions and stale proposals. State reopen, SQLite and eight-step live VST3 sync also passed. Coverage is immediate numeric edits. AU, AAX and independent DAWs were unverified, and formal release stayed on hold. Next was reproducing CLAP exact-representation refusal from the host entry point in `check_native_parameter.py` and checking revision and existing Undo. [Reproduction on real plug-ins](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

<a id="プラグイン形式を横断するostf-tools操作を設計する"></a>
## Design OSTF Tools operations across plug-in formats

Using develop 18614e30 as the baseline, the review covered the Parameter Catalog, live VST3 and CLAP tests and vendor documentation. The proposal starts with a shared entry point for host-managed query, Apply, native readback and Undo. Real AU checks and conditions for integrating AAX into an independent host remained unverified. This milestone updated documentation. Next was checking the common boundary for immediate numeric writes in `examples/sdk/tools-editing/typed_parameter_gate.py` and live examples. [Research and design report](OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md)

<a id="保存競合と提案の再取得を実vst3-toolへ同期する"></a>
## Sync save contention and proposal refresh to a real VST3 Tool

From develop 3221eae9, seven steps covering save contention, renewed proposals and Undo were sent from both SDK histories to two real Windows VST3 Tools. View bytes and retrieval counts matched. Committed revisions 2–5 reloaded, while losing proposals and stale retries after Undo caused zero reads. The existing real sync runs of seven steps narrowing access and eight steps for parameter state also passed. Formal release stayed on hold. Next was inserting a numeric step point at an unused Source Tick and checking timing and Undo to the original ZIP. [Sync steps for real Tools](../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

<a id="競合保存とundoの後に実vst3-toolから提案を取得し直す"></a>
## Refresh a real VST3 Tool proposal after a competing save and Undo

From develop 93d69869, when a CLAP save had already committed revision 2, the stale VST3 proposal was rejected. A fresh proposal from the real Tool saved as revision 3. Undo at revision 4 yielded the same ZIP as revision 2 and kept the prior CLAP lane and its 12.5% output. The revision 2 proposal was rejected even with the same hash. A refreshed proposal saved at revision 5. Checks covered the seven-step contention and refresh sync in both SDKs, matching native-state assets and existing live VST3 ABI sync. Formal release stayed on hold. Next was delivering those seven steps to the real Tool in `sdk/cpp/tests/tools_project_sync_vst3.cpp`. [Comparison by revision](../examples/sdk/tools-editing/README.md#request-a-saved-point-edit-from-vst3)

<a id="実vst3-toolから保存ポイントの編集提案を受け取る"></a>
## Receive a saved-point edit proposal from a real VST3 Tool

From develop 5afc7680, the real Windows VST3 fixture declares saved-point editing, accepts six selection fields over the shared proposal ABI, and returns the proposed value. Returned bytes matched both SDK proposals. The Tool rejected an unrelated CLAP lane and the host rejected a reply with a substituted revision. The real Tool proposal passed permission, contention, save, audio, Undo and Project Sync checks. The existing two-host comparison also passed all 30 pairs and 60 results. Formal release stayed on hold. Next was rejecting stale proposals after an external save or Undo and saving only proposals obtained at the current revision. [Reproduction of a proposal from a real Tool](../examples/sdk/tools-editing/README.md#request-a-saved-point-edit-from-vst3)

<a id="保存済みポイントの同期を実vst3-toolに届ける"></a>
## Deliver saved-point sync to a real VST3 Tool

From develop 39fd196f, Windows VST3 Project Sync ABI replayed the seven-step saved-point history from both SDKs. Two real Tool instances per history checked exact view bytes on save and Undo, refusal of old replies and removed subscriptions, and counts of reloads. Existing eight-step native sync, SQLite and real audio regressions passed. Contention was verified in SDK reference hosts. Formal release stayed on hold. Next was connecting the edit proposal itself to the VST3 Tool request ABI from `sdk/cpp/tests/tools_vst3_profile_fixture.hpp`. [Reproduction in real Tools](../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

<a id="保存とundoを購読中のtoolへ同期する"></a>
## Synchronize save and Undo with subscribed Tools

From develop c33613a3, committed checkpoints for saved automation points feed Project Sync in both SDKs. Viewed data and notifications agreed at seven replay steps and three contention steps. The VST3 value became 0.125 on save revision 2 and returned to 0.25 after Undo revision 3. Narrowing access to the title rejected previous subscription replies and notifications. Preview, refused, stale and losing competing proposals sent no extra notices; only the winning CLAP commit notified. The existing eight-step VST3 ABI sync passed. Saved-point sync was verified in SDK reference hosts. Formal release stayed on hold. Next was delivering the seven steps to real VST3 Tools in `sdk/cpp/tests/tools_project_sync_vst3.cpp`. [Reproducing notifications and view scope](../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

<a id="toolの保存編集提案を権限改訂保存競合で照合する"></a>
## Check Tool save proposals for permissions, revisions and storage contention

From develop 86e35638, Tool proposals can edit saved automation points. TypeScript and Python generated matching proposal bytes and did not negotiate the edit with playback permission alone. The Python reference host checked target, scope, revision, ZIP hash and current value, then rechecked permission just before commit. When another SQLite writer committed first, the target ZIP was not overwritten and the rejected proposal had no Undo entry. Only an approved edit changed real audio to 12.5%, and separate-process Undo restored the original ZIP and 25% output. Formal release stayed on hold. Next was using `examples/sdk/tools-editing/native_parameter_sync.py` to deliver save and Undo to authorized Tools and verify that refusals publish no update. [Proposal contract and reproduction steps](../examples/sdk/tools-editing/README.md#edit-and-undo-a-saved-device-automation-point)

<a id="保存済みのデバイスオートメーションを編集してundoする"></a>
## Edit saved device automation and undo it

From develop df07b393, TypeScript and Python provide a save-candidate API for updating an existing numeric step point by Source Tick. Candidate ZIPs matched across SDKs; Score, WAV and native state stayed byte-identical while the intended Production value and Manifest hash changed. VST3 went from 25% to 12.5% and CLAP stayed at 25%. After reopening SQLite revision 2, an Undo in a separate process restored the original ZIP and 25% output at revision 3. Stale ZIPs, absent points, invalid values and linear lanes were rejected. Formal release stayed on hold. Next was using `examples/sdk/tools-editing/typed_parameter_gate.py` to check Tool proposals against live permissions and revisions before saving. [API and reproduction steps](../examples/sdk/tools-editing/README.md#edit-and-undo-a-saved-device-automation-point)

<a id="シーク先の保持ゲインを復元してから再生する"></a>
## Restore the gain at the seek position before playback

From develop 3f4d14d4, VST3 and CLAP test modules checked a seek to sample 2. Restoring a dedicated native state for the saved lane's 50% gain before render gave 0.5, 0.25, 0, 0 in mono or left. An unprepared instance, original 100% state or different-format state did not start rendering. Adjacent-block checks and ten CLAP CTests passed. Processing that needs audio history remained ongoing. Formal release stayed on hold. Next was editing one saved step lane by Source Tick through the existing save and Undo path while preserving original Score and native-state bytes. [Seek reproduction steps](../examples/sdk/tools-editing/README.md#render-a-saved-device-automation-lane)

<a id="同じ実プラグインで隣接ブロックの値を引き継ぐ"></a>
## Carry adjacent block values in the same real plug-in

From develop cf97c90a, the same VST3 and CLAP instances replayed blocks starting at absolute samples 0, 4 and 8. First output was 1, 0.5, 0.5, 0.25. The second block inherited 25% and muted at offset 0, and the event-free third block stayed silent. Both formats rejected an incorrect 100% start for the second block after completing the first. Six plans in both SDKs, existing VST3 gain and Tool discovery, and ten CLAP CTests passed. Formal release stayed on hold. Next was comparing explicit carried-value restore at seek with refusal of unprepared playback. [Audio table for adjacent blocks](../examples/sdk/tools-editing/README.md#render-a-saved-device-automation-lane)

<a id="保存レーンを途中から始まるブロックに割り当てる"></a>
## Map a saved lane to blocks starting partway through

From develop f3db23d1, both SDKs agreed on four-frame plans starting at samples 0, 1, 2, 4 and 5. A prior value carries over and a change on the left boundary stays at offset 0. A change on the right goes to the next block; a region with no changes holds only its start value. Rounding collision refusal and native audio for the first block were checked again. Later blocks were verified at plan level. Formal release stayed on hold. Next was playing adjacent blocks starting at samples 0 and 4 in the same real CLAP and VST3 instances using the existing probes. [Comparison of five blocks](../examples/sdk/tools-editing/README.md#render-a-saved-device-automation-lane)

<a id="保存したデバイスレーンを実プラグインで再生する"></a>
## Play saved device lanes on real plug-ins

From develop 643dedb8, VST3 and CLAP device lanes were saved in OSTFP and reopened by both SDKs. At 48 kHz, Source Ticks 0, 1, 4 and 6 across a tempo change gave exact sample positions 0, 1, 3 and 4. Both adapters converted normalized values to shared gain and produced matching audio. Frame 4 remained for the next block, and rounding collisions were rejected before application. Original native-state bytes were checked and shared proposal regression passed. Formal release stayed on hold. Next was testing mid-lane starting values and block boundaries in `examples/sdk/tools-editing/check_saved_automation.py` and `read-saved-automation.mjs`. [Saved lane reproduction steps](../examples/sdk/tools-editing/README.md#render-a-saved-device-automation-lane)

<a id="vst3とclapのオートメーション出力を照合する"></a>
## Compare automation output in VST3 and CLAP

From develop 692890e8, VST3 has a multipoint verification mode. On Windows the same proposal reached the VST3 parameter queue and the CLAP event list. Mono and left channel matched at four samples (1, 0.5, 0.5, 0.25), with 25% carried over. VST3 rejected a queue with a later invalid offset before applying it and preserved output and gain. Existing VST3 immediate gain, choice and Tool discovery checks and ten CLAP CTests also passed. Formal release stayed on hold. Next was converting a saved Source Tick lane to a block proposal using Production device automation evaluation and `readCoreSourceFramePositions`. [Reproduction in both formats](../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

<a id="clapで指定フレームにオートメーションを適用する"></a>
## Apply CLAP automation at specified frames

From develop 81aa6b63, approved proposals reach the real CLAP Gain module. Four Windows frames had gains of 100%, 50%, 50% and 25% on both channels, and the final 25% was read back. Both SDKs agreed. Preview, revoked permission and retrying the same block ID caused no extra render. A native current value differing from the proposal's expectation was also refused. Ten CLAP CTests passed. Formal release stayed on hold. Next was adding a multipoint test mode to `sdk/cpp/tests/tools_vst3_parameter_fixture.hpp` to verify mono output from the same proposal. [Audio samples and reproduction steps](../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

<a id="オートメーション提案をブロック単位で検証する"></a>
## Validate automation proposals by block

From develop 3a250357, an automation proposal carries a host-issued block ID and sample-frame positions. Both SDKs agreed on 24 decisions and passed 20 existing immediate-edit cases. Validation checks read and automation permissions, rejecting ordinary write permission alone, expired blocks, and duplicate, out-of-range or reversed frames. This test covers pre-application decisions. Formal release stayed on hold. Next was passing validated proposals to `sdk/portable-dsp/examples/clap/host_test.cpp` and checking stereo output. [Automation proposal reproduction](../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

<a id="vst3とclapで3択の提案を照合する"></a>
## Verify three-choice proposals in VST3 and CLAP

From develop ef478285, the VST3 three-choice module has a distinct class ID. VST3 normalized values 0, 0.5 and 1 and CLAP integers 0, 1 and 2 map to the same proposal IDs. Windows checked mute, unity and double gain with VST3 mono and CLAP stereo. Both SDKs agreed on decisions, Undo restoration of audio and state bytes, and double gain after opening a fresh instance. VST3 Boolean, numeric gain and Tool discovery checks passed. Formal release stayed on hold. Next was testing sample-frame automation proposals and explicit permissions starting at `sdk/portable-dsp/examples/clap/host_test.cpp`. [Reproduction for both formats](../examples/sdk/tools-editing/README.md#apply-and-undo-a-clap-choice)

<a id="clapの3択をidで適用する"></a>
## Apply one of three CLAP choices by ID

From develop 1325873b, CLAP has a separate three-choice test module with a dedicated ID. Display order differs from native value order, and both SDKs verified stable choice IDs. On Windows, unity, double gain and mute produced the expected stereo output. Undo restored samples and state bytes, and another instance reproduced saved double gain. Display labels, numbers, unknown IDs, revoked permissions and stale revisions were rejected. Ten CLAP CTests and the CLAP and VST3 Boolean rechecks passed. Formal release stayed on hold. Next was adding a three-choice VST3 test mode in `sdk/cpp/tests/tools_vst3_parameter_fixture.hpp`. [Choice reproduction steps](../examples/sdk/tools-editing/README.md#apply-and-undo-a-clap-choice)

<a id="vst3とclapで同じ真偽値の提案を照合する"></a>
## Verify the same Boolean proposal in VST3 and CLAP

From develop 4c40265f, a VST3 switch test mode has its own class ID. On Windows VST3 received the same Boolean proposal as CLAP and rejected wrong types, revoked permissions and stale revisions. Four VST3 mono samples and four samples per CLAP channel confirmed mute, Undo restoring state and output, and mute in fresh instances. Existing VST3 gain and Tool discovery checks passed. Formal release stayed on hold. Next was mapping choice IDs to three native values starting with `sdk/portable-dsp/examples/clap/gain_plugin.cpp`. [Reproduction in VST3 and CLAP](../examples/sdk/tools-editing/README.md#apply-and-undo-a-boolean-clap-switch)

<a id="clapの真偽値で無音化undo再読込を照合する"></a>
## Verify CLAP Boolean mute, Undo and reopen

From develop b627ebb0, the Portable DSP CLAP example includes a separate test switch. Native 0 and 1 map to JSON Booleans and both SDKs agree on the same proposal. On Windows, four samples per stereo channel confirmed mute after approval, restoration of original audio and state bytes after Undo, and reproduction of mute in a fresh instance. Numeric 0, revoked rights and old revisions were rejected. Nine CLAP CTests and existing numeric, storage and sync tests passed. Formal release stayed on hold. Next was adding a separately identified VST3 switch in `sdk/cpp/tests/tools_vst3_parameter_fixture.hpp` to verify the same proposal in both real formats. [Boolean diagram and reproduction](../examples/sdk/tools-editing/README.md#apply-and-undo-a-boolean-clap-switch)

<a id="型付き提案を実プラグインのゲインに適用する"></a>
## Apply typed proposals to real plug-in gain

From develop af304fe3, Python reference-host validation connects to Windows VST3 and CLAP gain. Unit mismatches and revoked permissions were refused, with audio and state bytes preserved and no native write. Approved Apply and Undo yielded 37.5%, 25%, 37.5% on both modules. OSTFP reopen, SQLite contention and VST3 Project Sync tests passed. Formal release stayed on hold. Next was checking a Boolean against native values and audio starting with `sdk/portable-dsp/examples/clap/gain_plugin.cpp` and `sdk/cpp/tests/tools_vst3_parameter_fixture.hpp`. [Reproduction with real plug-ins](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

<a id="型付きの編集提案を適用前に照合する"></a>
## Check typed edit proposals before applying them

From develop bdec4d78, the JavaScript and Python examples precheck typed proposals. Both check target ID, both revisions, current read and write grants, previous value, and the new value's type and range. Decisions matched on 20 shared cases and both passed the existing numeric-edit tests. This example runs the checks before application. Formal release stayed on hold. Next was attaching `examples/sdk/tools-editing/check_native_parameter.py` to the real gain path and verifying refusals preserve state and audio. [Validation reproduction steps](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

<a id="プラグインのパラメーターを共通の型で照会する"></a>
## Query typed plug-in parameters through a common catalog

From develop 79f7abae, TypeScript and Python can read parameter catalogs. Both SDKs verified numeric, Boolean and choice types, ranges, units, current values and read, write, automation and modulation permissions. All 17 shared refusal cases passed. Windows checks read VST3 and CLAP gain in both SDKs, applied 25% from 37.5% and undid to 37.5%. Existing save-contention and VST3 Project Sync tests passed. Native Boolean and choice writes, automation, modulation, AU, AAX and independent DAWs were unverified. Formal release stayed on hold. [Catalog diagram](../examples/sdk/tools-editing/README.md#read-a-typed-parameter-catalog)

Next was starting with `sdk/fixtures/tool-parameter-catalog.json` and `examples/sdk/tools-editing/plugin-parameter-host.mjs` to check proposal target ID, revisions, current write access and value type in the host.

<a id="プラグイン状態ビューをvst3の同期インターフェースで届ける"></a>
## Deliver a plug-in state view through the VST3 sync interface

From develop 27360ade, two real Windows VST3 Tool instances independently replayed eight-step views recorded by JavaScript and Python. Checks covered retrieved bytes, rejection of stale revision responses and notifications queued before access narrowed, and no extra reads on duplicates or save conflicts. The regular VST3 sync checks passed too. Independent DAW operation was unverified. Formal release stayed on hold. [VST3 reproduction steps](../examples/sdk/tools-editing/README.md#replay-the-parameter-views-through-vst3)

Next was defining a format-independent catalog for exposed parameter types, ranges, units, conversions and supported operations, and verifying it in both SDKs.

<a id="別のtoolへ許可範囲内でプラグイン状態を同期する"></a>
## Sync plug-in state to another Tool within its permissions

From develop b040f67f, the eight-step SQLite replay saving real plug-in state is connected to Project Sync in both SDKs. The Tool with CLAP selected retained its selection and refreshed the VST3 change from 25% to 62.5% and Undo in the background. The other Tool received only VST3. Notifications contain only subscription ID and revision. Checks covered reading an old subscription and a delayed reply after narrowing access to the song title, duplicate notices and rejected competing saves. Coverage was limited to the in-process reference implementation. Formal release stayed on hold. [Synchronization diagram](../examples/sdk/tools-editing/README.md#refresh-authorized-plug-in-views-in-another-tool)

Next was delivering the view to a native Tool using existing VST3 Project Sync transport and checking that a revoked view cannot reappear.

<a id="状態の保存とundoをsqliteで競合させる"></a>
## Test competing state saves and Undo with SQLite

From develop 3f4972ba, native state replacement uses conditional SQLite saves. Separate checkpoints retain the original ZIP and edited identity. Another process queries the commit receipt and runs Undo. With rollback journal and WAL on Windows, revision 3 Undo matched the original OSTFP exactly. A CLAP save that won in another process caused the stale VST3 save to fail without issuing Undo for an uncommitted edit. Stale Undo after revision 6 was also rejected. Reopened ZIPs matched across modes and real modules confirmed 25% and 25% in revision 3, and 62.5% and 25% in revision 6. Independent DAW integration was unverified. Formal release stayed on hold. [Save and Undo diagram](../examples/sdk/tools-editing/README.md#save-and-undo-with-a-competing-writer)

Next was publishing committed plug-in state into authorized Project Sync views and checking stale revisions and revoked access.

<a id="既存ostfpのvst3状態だけを差し替える"></a>
## Replace only the VST3 state in an existing OSTFP

From develop 1f30a9b2, TypeScript and Python have an API for conditional native state replacement in OSTFP 2.0.0. On Windows, both updated ZIPs were identical and fresh instances restored VST3 to 62.5% and CLAP to 25%. Core, unrelated WAV and CLAP state were preserved byte for byte. Stale ZIP identities and different plug-in IDs were rejected. Identical state returned the original ZIP and length changes updated both declarations. Formal release stayed on hold. [API contract](../sdk/API_REFERENCE.md#replace-saved-vst3-or-clap-state) · [Reproduction with real modules](../examples/sdk/tools-editing/README.md#replace-one-saved-device-state)

Next was making a state replacement compete with other edits in a persisted project and checking commit, Undo and reopen results.

<a id="ostfpからプラグイン状態と音声を復元する"></a>
## Restore plug-in state and audio from OSTFP

From develop ed10fb12, real VST3 and CLAP state can be saved in the same OSTFP and resolved from each Production device through the Manifest. JavaScript and Python agreed on plug-in IDs, byte counts and SHA-256. New instances both returned 25% and matched audio and recaptured bytes. Swapped bindings, missing data and modified ZIP member bytes were rejected before restore. Current 6.0 schemas reported zero Manifest, Production and Core errors. All eight Windows CLAP host and validator checks passed. Restoration between independent DAWs remained unverified. Formal release stayed on hold. [Saving and reopening diagram](../examples/sdk/tools-editing/README.md#restore-state-in-fresh-instances)

Next was conditionally replacing one device's native state in an existing OSTFP and checking other slots and assets were preserved.

<a id="保存したプラグイン状態を新規インスタンスで復元する"></a>
## Restore saved plug-in state in a fresh instance

From develop 348a4b47, committed native state was written to separate temporary files per format and loaded into newly opened Windows VST3 and CLAP instances. Both restored 25% and the expected audio, and their recaptured state matched the originals. Truncation, modified headers, trailing data and the other format were rejected while retaining restored values, audio and state. The VST3-only 25.5% case and eight existing CLAP tests passed. OSTFP storage and independent DAW operation were unverified. Formal release stayed on hold. [State restoration diagram](../examples/sdk/tools-editing/README.md#restore-state-in-fresh-instances)

Next was binding native state to OSTFP pluginState assets and restoring fresh instances from the original bytes extracted on reopen.

<a id="同じ操作でvst3とclapの音声を照合する"></a>
## Compare VST3 and CLAP audio using the same operation

From develop 996930ec, standalone Portable DSP CLAP gain joins the common reference host. On Windows, VST3 ID 17 and CLAP ID 0 mapped to shared Gain and showed 37.5%, 25%, 37.5% with the same request and result. Stale Undo left a separate 50% change intact. CLAP rejected 25.5% beforehand because it cannot read it back exactly in Float32. An initial LLVM-MinGW build could not resolve the runtime library; a static-link rebuild passed eight CLAP host and validator checks and the bridge checks for both formats. Independent DAW use and OSTFP state storage remained unverified. Formal release stayed on hold. [Comparison reproduction instructions](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

Next was capturing the edited native state and restoring both value and audio in a new instance of the same module.

<a id="共通の編集要求とundoを実vst3に接続する"></a>
## Connect shared edit requests and Undo to a live VST3

From develop 4e2c1aa2, the Python reference host checked byte-identical requests from both SDKs and applied them to a running Windows VST3 instance. Apply and Undo read back 35%, 25.5% and 35%, with four mono samples checked at each stage. Revoked access and a different instance were rejected. After a separate change to 50%, stale Undo and stale native-value writes were rejected, retaining 50%. Save and reopen, timeline automation and independent DAW verification remained. Formal release stayed on hold. [Diagram and reproduction instructions](../examples/sdk/tools-editing/README.md#apply-the-same-request-to-a-live-vst3)

Next was using the same request for standalone Portable DSP CLAP gain and comparing CLAP parameter and audio readback with VST3.

<a id="vst3の設定変更が音声に届くことを確認する"></a>
## Verify that VST3 parameter changes reach the audio

From develop 88eff80f, the regular effect in the VST3 test module exposes Gain. On Windows, setting only the controller value left processing unchanged. Queuing values at the start of the block changed four samples from 35% to 25.5% and back to 35%. Offset 1 was rejected without changing output or processor value. Tool discovery and velocity proposals also passed. Connecting SDK proposals, saving and reopening, and validation in an independent DAW remained. Formal release stayed on hold. [Windows reproduction instructions](../sdk/cpp/README.md#windows-native-module-smoke-test)

Next was sending the common parameter request to the native host and checking an authorized change and Undo on the same instance.

<a id="2つの参照ホストでプラグインの操作結果を照合する"></a>
## Compare plug-in operation results in two reference hosts

From develop 62b298f5, the Python reference host is available. JavaScript and Python replayed the same 19 steps and agreed on query, commit, refusal and Undo results and request-byte SHA-256. The committed mix was 25.5%, restored to 35% after Undo. On Windows JavaScript passed 18 tests and Python passed 12 existing tests plus the shared 19-step test. These checks used a simulated backend. Formal release stayed on hold. [Shared test](../examples/sdk/tools-editing/README.md#try-one-plug-in-parameter-edit)

Next was adding an exposed parameter to a VST3 test module and checking the host operation against real processing blocks.

<a id="模擬プラグインの公開パラメーターを操作する"></a>
## Edit an exposed parameter of a simulated plug-in

From develop 78a30599, the Node.js reference host used an existing OSTF Tools proposal to change reverb mix from 35% to 25%, then undo it back to 35%. Windows passed three reference tests and 14 existing negotiation and editing tests. Native integration, saving and reopening had not been verified. Formal release stayed on hold. [Reproduction instructions](../examples/sdk/tools-editing/README.md#try-one-plug-in-parameter-edit)

Next was connecting the same operation to the Python reference host and comparing requests and results.
