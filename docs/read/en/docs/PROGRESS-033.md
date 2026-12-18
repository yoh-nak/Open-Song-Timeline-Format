<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-033.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-033.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-033.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-033.md)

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

[All entries](PROGRESS.md) · 3201–3300

<a id="保存済みゲインの変化点とフィルターディレイの処理順を検証"></a>
## Verify saved gain steps and filter/delay processing order

The test converts Production Session gain steps to sample positions and processes them through an averaging filter and delay using the C ABI. PCM matched at 48 and 96 kHz with four block partitions, including a tempo change and the last four tail frames. Reordering gain and filter changed frame 4, and the verifier rejected the changed saved order. [Numerical test and replay procedure](SDK_ADOPTION.md#render-saved-gain-steps-before-a-filter-and-delay)

<a id="代替レンダーのdaw検証を適合試験に追加"></a>
## Add the DAW retained-render check to the acceptance matrix

The acceptance matrix retains REAPER and Transit discovery results, saved projects and renders for replay without a DAW. It records the numerical render and the DAW reopen results separately. After relocating the records, the verifier refused changes to the source offset, mixer gain and copied media. [Replay the acceptance matrix](SDK_ADOPTION.md#compare-a-retained-wav-with-a-portable-dsp-render)

<a id="エフェクトが見つからないdawへ代替レンダーを引き継ぐ"></a>
## Carry the retained render into a DAW without the saved effect

The receiving example selects audio processed by gain, an averaging filter and a delay using the effect inventory. REAPER and Transit saved and reopened the placement and checked all 30,000 frames across a tempo change. The original effect settings remain in the OSTFP. [Replay the retained render](SDK_ADOPTION.md#compare-a-retained-wav-with-a-portable-dsp-render)

<a id="凍結済みostfpのプリポストフェーダーセンドを引き継ぐ"></a>
## Carry pre- and post-fader sends from a frozen OSTFP

The receiving plan now includes sends from frozen Score tracks. The verifier checked the taps in REAPER and Transit saves and compared exported PCM with a mix calculated from the native stem and retained WAV. It refused the saved projects with exchanged taps even after updating the project hashes in their observation reports. [Replay the send check](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="凍結済みostfpからバスとゲインを引き継ぐ"></a>
## Carry bus routing and gain from a frozen OSTFP

The receiving plan includes the bus and channel gains from Production Session. REAPER and Transit saved the CLAP instrument through the bus and the retained WAV directly to the master. Both DAWs reproduced their own PCM after reopening. Rewritten routing, a stale review and unsupported pan were refused while preserving the OSTFP and existing output ZIP. [Replay the bus and gain check](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="同じ複数トラックostfpを2つのdawで再現"></a>
## Reproduce the same multitrack OSTFP in two DAWs

Transit selected the native instrument state and the retained WAV from the same frozen OSTFP, then saved and reopened the project. Across REAPER and Transit, all 10,240 frames were within one PCM24 code. The verifier rejected six changes to saved notes, output routing, copied media or the final audio. [Replay steps for two DAWs](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="公開済みsdk-10と開発版のostfp試験を分ける"></a>
## Separate OSTFP tests for the published SDK 1.0 and the development build

The released Python and JavaScript SDK 1.0.0 verified legacy migration, exact preservation, retained audio, optional preset validation and refusal for a missing required preset. The development tests separately check preflight, authorized reopening and external audio placement. [Verification with the published SDK](SDK_ADOPTION.md#check-the-published-sdk-10-ostfp-reader)

<a id="複数トラックの引き継ぎを保存済み資料から再検証"></a>
## Replay the multitrack handoff from retained evidence

The conformance check now verifies route selection and saved DAW projects. It compared both PCM captures without starting the DAW and rejected six changes to the selected state or WAV, output routing, or captured audio. [Handoff replay procedure](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="複数トラックのネイティブ音源と代替音声を同時に引き継ぐ"></a>
## Handing off native and retained audio tracks together

The receiving example selects a route for each track from the frozen OSTFP. In REAPER, one track used its native instrument and the other used its retained WAV. Both the initial render and the reopened render matched the sum of the checked stems for all 10,240 PCM frames. The missing optional preset was reported with a location. A control with a required missing preset was refused and preserved the existing output. [Multitrack receiving procedure](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="保存済みostfpを受信アダプターで直接開く"></a>
## Opening a saved OSTFP directly in the receiving adapter

The receiver now extracts the retained WAV or saved instrument state from the frozen OSTFP, the reviewed receipt and the receiver inventory. In REAPER it built a new native test session from the note timing and state in the OSTFP. The initial fallback, reopened fallback and native route matched all 10,240 frames, and the original OSTFP was preserved. [Direct-open instructions](SDK_ADOPTION.md#open-the-frozen-audition-directly-from-ostfp)

<a id="別メーカーのdawでもostfpの代替経路を検証"></a>
## Verifying the OSTFP fallback in a second DAW

An isolated REAPER CLAP scan reproduced the same selection routes as Transit. With the instrument missing, the initial and fresh-process reopen renders matched all 10,240 frames of retained audio. With the instrument available, the saved state was restored and the native output exactly matched the previous audition in the same DAW. [Scope of the two-host verification](SDK_ADOPTION.md#replay-the-receiver-scan-with-the-adoption-matrix)

<a id="ostfpの代替経路の選択を適合試験で再検証"></a>
## Replaying OSTFP fallback selection in the adoption matrix

The adoption matrix retained the receiving host inventories, saved projects, extracted instrument state and three audio exports. From a relocated matrix it replayed the initial fallback, reopened fallback and restored native selection without running the DAW. The capability query reports the receiving adapter selection as verified and DAW-native OSTFP selection as unverified. [Replay procedure](SDK_ADOPTION.md#replay-the-receiver-scan-with-the-adoption-matrix)

<a id="受信ホストの検出結果でostfpの代替レンダーを選択"></a>
## Selecting an OSTFP fallback render from the receiving host scan

The reference adapter compared the DAW's CLAP scan with the format and stable ID checked in the OSTFP. With the instrument absent, it selected the fallback WAV and obtained identical PCM24 across 10,240 frames before and after reopening in a separate process. With the instrument present, it restored the saved state in an existing native test session and created no fallback WAV. A scan for another format was refused and both the source OSTFP and existing WAV were preserved. [Using discovery results](SDK_ADOPTION.md#select-the-retained-audition-from-a-receiver-scan)

<a id="収録pcmの差をデバイス位置と同じ時刻軸で照合"></a>
## Locating a captured PCM difference on the device clock

WASAPI process loopback recorded timestamps and copied frame counts for every packet. In the 48 kHz submission stall control, the estimated QPC timestamp of the first PCM difference fell inside the stall. The hardware positions measured on either side were frames 37,920 and 41,760. The normal playback comparison passed, and a control with missing packet evidence was refused. [Clock comparison instructions](SDK_ADOPTION.md#observe-hardware-position-and-loopback-pcm-in-one-run)

<a id="デバイス位置とプロセスループバックを同じ実行で測定"></a>
## Measuring device position and process loopback in the same run

The WASAPI reference host measured the device position 250 times each in normal playback and during a deliberate submission stall at 48 kHz. Normal capture matched the 96,000-frame test signal. In the control, the device position advanced across the stall and the captured PCM first differed at marker frame 33,123. Capture packets reported no discontinuity flags or timestamp errors. [Measurement and verification procedure](SDK_ADOPTION.md#observe-hardware-position-and-loopback-pcm-in-one-run)

<a id="ホストのマスター出力とプロセス収録の連続性を検証"></a>
## Checking continuity from the host master to process loopback

The WASAPI process loopback was checked against a 144,000-frame master window in eleven 48 kHz Windows captures. Seven matched PCM over the entire window. One missed the first 1,280 frames. Three controls deliberately interrupted the capture worker and reported separate diagnostics for the missing frames and PCM differences after acquisition resumed. Physical output and whole-host deadlines remain unverified. [Continuity check instructions](SDK_ADOPTION.md#check-master-window-continuity)

<a id="サイドチェインの処理時間をホストのコールバック周期と照合"></a>
## Comparing sidechain processing time with the host callback period

The 48 kHz host recordings were replayed with DSP times summed within each host callback. Five 480-frame Transit callbacks and two 1024-frame REAPER callbacks were within period. Partially observed callbacks were counted separately. A control with recorded DSP time one nanosecond beyond the parent period failed despite matching PCM. Whole-host and audio-device deadlines remain unverified. [Test procedure](SDK_ADOPTION.md#compare-actual-processor-spans-during-daw-playback)

<a id="float32の書き出しをpcm24の検査音声と照合"></a>
## Checking Float32 exports against PCM24 test audio

The common reopen checker compared 44.1 kHz WAVs before and after reopening from the Studio Pro direct-import VST3 path and the Transit CLAP path through the MIDI bridge. It compares onset positions and sample values when the Float32 values can be represented exactly as PCM24. All 196,000 stereo frames matched after conversion. The Studio Pro test session offered only 44.1 kHz, so a direct-import VST3 comparison at 48 kHz is still unverified. [Replay command](../examples/sdk/musicxml-playback/README.md#measure-onsets-with-a-vst3-test-instrument)

<a id="2つ目のdawでは最初のvst3発音がフレーム0"></a>
## The second DAW places the first VST3 onset at frame 0

On Windows x64, we assigned VST3 test instruments to the two imported tracks in Fender Studio Pro 8.0.0.110141. The initial 44.1 kHz export and the export after reopening in the same process matched byte for byte across 196,000 stereo Float32 frames. Both initial pulses landed at frame 0 and all 16 notes agreed with the onset positions computed from the notation MIDI. The note data remained byte-identical to the data before assigning the instruments. [VST3 measurement instructions](../examples/sdk/musicxml-playback/README.md#measure-onsets-with-a-vst3-test-instrument)

<a id="vst3の先頭発音差をホスト入力で確認"></a>
## Locate the initial VST3 onset difference at the host input

We captured the events that Transit 0.7.6 sent to the VST3 test instruments. On both channels, the first Note On arrived at offset 1 of the block at project frame 0. The positions of all 16 notes received by the instruments matched the PCM. The result held for both the first save and the reopened project, and tracing did not change the PCM. [VST3 input trace](../examples/sdk/musicxml-playback/README.md#measure-onsets-with-a-vst3-test-instrument)

<a id="vst3検査音源を追加し先頭の1フレーム差を測定"></a>
## Add VST3 test instruments and measure a one-frame difference at the start

We built separate left and right VST3 test instruments on Windows x64. The reference host verified onsets at the start and within a block at 44.1 and 48 kHz. In Transit 0.7.6, the VST3 renders of the same directly imported project delayed only the first onset on each track by one frame compared with CLAP. The other 14 onsets and the PCM from frame 2 matched. The difference persisted after reopening the project and failed exact onset verification. [Test instruments and results](../examples/sdk/musicxml-playback/README.md#measure-onsets-with-a-vst3-test-instrument)

<a id="dawprojectの直接取り込み後に音声を照合"></a>
## Verify audio after direct DAWproject import

In Transit 0.7.6 on Windows x64, we assigned test CLAP instruments to the two directly imported tracks. The 16 notes and all 213,333 stereo PCM24 frames at 48 kHz matched on initial native save and after reopening in a separate process. All onsets agreed with the notation app's MIDI. The verifier rejected a WAV delayed by one frame. [Direct import and audio verification scope](../examples/sdk/musicxml-playback/README.md#notation-dawproject-handoff)

<a id="dawprojectの再読込記録を再照合できるようにした"></a>
## Replay of DAWproject reopen observations

The comparison converted observations from the two DAWs exactly from 480 and 960 PPQ and checked them against the preview and independent MIDI. After moving the adoption matrix, verification passed for 78 files. It rejected a changed release position on the final cello note even after refreshing the file hashes in the inventory. Each DAW is required for new observations. Retained observations can be checked without starting the DAWs. [Replay instructions](../examples/sdk/musicxml-playback/README.md#replay-saved-observations)

<a id="同じdawprojectを2つのdawで保存再読込"></a>
## Save and reopen the same DAWproject in two DAWs

On Windows x64, Fender Studio Pro 8.0.0.110141 opened the exact DAWproject bytes used in Transit 0.7.6. It saved a native file, closed it, reopened it in the same process and saved a second copy. Both DAWs agreed on all 16 pitches, starts, ends and velocities on the two tracks, as well as 108 BPM and 1/4 meter, on initial save and after reopening. The notation application's MIDI agreed on pitches and onsets. The comparison detected a changed final cello pitch in a copy of the observation. Instruments were unassigned and audio rendering was unmeasured. [DAWproject handoff steps](../examples/sdk/musicxml-playback/README.md#notation-dawproject-handoff)

<a id="反復後の2トラックをdawprojectで引き継ぐ"></a>
## Hand off two expanded repeat tracks in DAWproject

The reference expanded a finite Visit plan into two beat-timed DAWproject MIDI clips. Transit 0.7.6 on Windows x64 imported the file and reopened a native save in a separate process. All 16 pitches and onset and release positions matched, with 108 BPM and 1/4 meter. The preview lists omissions before export. The exporter rejects an altered preview or attempts to overwrite an existing output. [DAWproject handoff steps](../examples/sdk/musicxml-playback/README.md#notation-dawproject-handoff)

<a id="441-khzの反復レンダーと2レートの証拠を検証"></a>
## Verify 44.1 kHz repeat renders and retain evidence for both rates

On Windows x64, REAPER 7.86 and Transit 0.7.6 saved the same 16 notes. All 196,000 PCM frames matched across four 44.1 kHz captures before and after reopen. The original 48 kHz report replayed byte for byte. A capture from the other rate submitted as 44.1 kHz was rejected. The adoption matrix retains the native projects, note data and WAVs for both rates and replays them without starting a DAW. [Capture verification steps](../examples/sdk/musicxml-playback/README.md#notation-daw-playback)

<a id="2つのdawで反復のノートとレンダーを照合"></a>
## Compare repeat notes and renders in two DAWs

Transit 0.7.6 on Windows x64 imported 16 notes resolved from the same OSTFP and reopened the saved session in a separate process. All 213,333 PCM frames matched across the four 48 kHz offline renders, including the two REAPER 7.86 captures. The comparison rejected the control with mixed left and right outputs. The verifier now accepts captures from both DAWs. [Capture verification steps](../examples/sdk/musicxml-playback/README.md#notation-daw-playback)

<a id="複数パートの反復をdawの保存再読込で照合"></a>
## Verify multipart repeats after a DAW save and reopen

REAPER 7.86 on Windows x64 received the resolved OSTFP repeat notes on two tracks. After reopening in a separate process, the pitches and onset and release ticks of all 16 notes still matched. The 48 kHz test audio matched across all 213,333 PCM frames. Changing the final cello note in the control case caused the saved note and audio render checks to fail independently. [Capture verification steps](../examples/sdk/musicxml-playback/README.md#notation-daw-playback)

<a id="2パートの反復を楽譜アプリのmidiと照合"></a>
## Compare two-part repeats with a notation application's MIDI

The MuseScore Studio 4.7.8 export matched both SDKs' repeat plan for the onset ticks and pitches of all 16 piano and cello notes. Removing the cello's repeat markers or moving its repeat start one measure earlier caused both SDKs to report a mismatch in P2. The tests retain the original export and the measured values. [Two-part test fixtures](../examples/sdk/musicxml-playback/README.md#notation-multipart-export)

<a id="楽譜アプリが書き出したmusicxmlで変換を検証"></a>
## Verify conversion with MusicXML from a notation application

On Windows x64, MuseScore Studio 4.7.8 exported the test score. Python and Node.js checked the original and confirmed 108 BPM and eight measure visits. Both report the metronome placement and the formatting of the two endings, and create no candidate until those omissions are approved. The original export is included in the test fixtures. [Original export and reproduction steps](../examples/sdk/musicxml-playback/README.md#notation-app-export)

<a id="標準のmusicxml宣言付きでテンポと反復を取り込む"></a>
## Import tempo and repeats with the standard MusicXML declaration

The development Python and Node.js builds skip the standard MusicXML 4.0 Partwise declaration when importing tempo and repeats. Both forms produce the same data, and previews hash the complete original. Applying after removing the declaration, substituting an external DTD, or defining custom entities is rejected. Comparison with files exported by a notation application remains to be tested. [Input requirements and reproduction steps](../examples/sdk/musicxml-playback/README.md)

<a id="実装プロファイルの申告と音源の測定結果を照合"></a>
## The query now returns the operation in an Implementation Profile offer and the observation from the adoption matrix in the same JSON. The example declares independent DAW UMP delivery, and its linked capture still records no UMP delivery. The fallback example links a verified observation. A sibling operation in the same report and a stale digest were both prevented from linking.

Compare Implementation Profile declarations with instrument observations

<a id="音源の対応状況を操作別の証跡から照会"></a>
## The query now reports SDK MIDI 1.0 message preparation, MPE delivery, MIDI 2.0 file reopening and callback delivery, and retained audio separately. After relocating the combined Windows x64 matrix, 148 files were verified. Changing the independent UMP non-delivery report to success was rejected even after rebuilding the inventory.

Query scoped instrument adoption evidence by operation

<a id="2つのdawでライブ代替音声の収録を照合"></a>
## Compare live fallback captures from two DAWs

The CLAP fixture used the same preset state and PCM in Transit 0.7.6's null audio live engine. It recorded 60 callbacks at 48 kHz. All three captures, including restoration, fresh-process reopen and withheld restoration, matched the corresponding REAPER Float32 capture byte for byte. The acceptance matrix retains all six captures and the checked OSTFP and replays the checks without either DAW.

<a id="独立dawのライブ再生で代替pcmから音源へ復帰"></a>
## REAPER 7.86 on Windows x64 ran the CLAP fixture that preloaded the verified state and PCM through WASAPI. The run captured 214 callbacks with a reported block size of 144 frames and split blocks at two boundaries. It emitted retained PCM, silence and then the restored native instrument. Float32 captures were identical after reopening. The withheld-restoration control remained silent in the final cycle, and the checker rejected a nonzero sample injected into the stale cycle.

Restore the native instrument from retained PCM during independent DAW playback

<a id="同じ代替pcmで参照ホストのコールバック切り替えを検証"></a>
## Check reference callback switching with the same retained PCM

The reference host preloaded checked instrument state and PCM from the OSTFP. On Windows x64, the CLAP callback reproduced the PCM exactly while preparation was delayed, emitted silence for stale preparation and PCM, and restored the native sound within one PCM24 code. Across 185 callbacks with 257- and 509-frame partitions, the shared Debug CRT and process I/O probes observed zero operations. Independent DAW live switching remains unverified.

<a id="代替音声の引き継ぎを2つのsdkで再検証"></a>
## Reverify the retained audio handoff with two SDK bindings

JavaScript SDK 1.0 verified the original preset map and the audition Score, then reproduced the Python-staged OSTFP freeze byte for byte. PCM captured before and after reopening the DAW without the instrument matched the asset bound in the OSTFP. The matrix retained the captures and verified 98 files after relocation. A one-byte change in the reopened PCM was rejected even after the inventory was rebuilt.

<a id="音源がないdawに検証済みの代替音声を引き継ぐ"></a>
## Staged the audition verified in two hosts as a draft OSTFP freeze bound to the source Visit and preset state. Missing or changed WAV bytes, changed state and an unreviewed receipt were refused. Transit 0.7.6 on Windows x64 imported the WAV with the instrument unavailable and reproduced all 10240 PCM24 frames before and after saving and reopening. Unfreeze preserved the original instrument state and the WAV.

The audition verified in two hosts was saved as a draft OSTFP freeze bound to the source Visit and preset state. The check rejected missing or changed WAV bytes, changed state and an unapproved receipt. Transit 0.7.6 on Windows x64 imported the WAV with the instrument unavailable. All 10240 frames of PCM24 matched the original before and after save and reopen. Unfreezing preserved the original preset state and the WAV.

<a id="2つのdawで同じ音色状態と書き出しを照合"></a>
## Compare the same preset state and audio in two DAWs

An external projection applied the same CLAP state in Transit 0.7.6 on Windows x64. The 12 state bytes matched after reopening and after resaving without the instrument. Transit rendered the same acceptance note as REAPER 7.86. Both DAWs reproduced their own PCM exactly after reopening. The renders differed between hosts by at most one PCM24 code, and both missing-instrument captures were silent. The acceptance matrix can replay both sets.

<a id="dawで音色マップの保存前と再読込後のpcmを照合"></a>
## Compare DAW PCM before and after reopening the mapped preset

On Windows x64, REAPER 7.86 rendered a single note with the externally projected gain-0.5 state. The 48 kHz stereo PCM was identical before and after reopening. Onset, release and gain ratio matched within one PCM24 code, and the unavailable-instrument control was silent throughout. The acceptance matrix can retain and replay all four WAVs without loading the instrument. Automatic DAW import and real-time delivery remain unverified.

<a id="音色マップを独立照合し参照音源で試聴"></a>
## Independently verify preset maps and audition them through reference instruments

The existing MIDI Entry test now regenerates the preset maps, OSTFP files, receipts and external SoundFont. On Windows x64 the Python and JavaScript SDK 1.0 bindings matched both maps. The CLAP reference host restored gain 0.5 and FluidSynth 2.6.3 reproduced the existing Float32 PCM hash. The stale receipt and missing asset were rejected before the receiver loaded. DAW application and delivery remain unverified.

The acceptance matrix now includes the audition results. Verification checked 83 files after relocation and rejected a one-byte change to the external instrument PCM even after the inventory was rebuilt. Saved evidence can be checked without the instruments.

A separate probe projected the checked 12 bytes of CLAP state into a REAPER 7.86 test project. Reopening reported gain 0.5 and saving again preserved the exact state bytes. The empty CLAP search path kept the instrument unavailable while its state remained in the saved project. Automatic map import and DAW audio output remain unverified.

<a id="音色の割り当てを共有する草案と事前検査"></a>
## Draft a shared instrument preset map and preflight

The JSON draft binds the same Program Change to OSTFP-bound native state or a Bank and Program in an authorized external sound bank. SDK 1.0 on Windows verified both bindings and rejected stale Score and state, missing assets and an unoffered renderer. The engine checks state application and playback separately.

<a id="独立dawのmidi-20保存試験を受入マトリクスに保持"></a>
## Retain the independent DAW's MIDI 2.0 save trial in the adoption matrix

The source clip, before-save and reopened exports, native files and retargeted pressure control can now be retained together. Replay compares performance before and after reopen and recomputes the conversion changes relative to the source. The control may differ only in the note address.

<a id="独立dawの保存再読込とmidi-20変換の損失を照合"></a>
## Compare independent DAW reopen and MIDI 2.0 conversion losses

MultitrackStudio Lite 11.4.2 imported the corrected 120 BPM clip. A new process reopened a relocated copy of the saved project and MIDI. The before-save and reopened exports had the same channel-voice sequence. The group, Note On pitch attributes, some event times and the clip end differed from the source. The checker rejected a control that changed only the reopened pressure address. CLAP delivery remains a separate test.

<a id="独立dawの読み込みでmidi-20クリップのテンポ誤りを検出"></a>
## Independent DAW import exposed a MIDI 2.0 clip tempo error

MultitrackStudio Lite 11.4.2 imported the old audition at 1,200 BPM and retained that tempo on export. After correcting Set Tempo in the writer, a JZZ save preserved 120 BPM and seven UMPs. Early captures can still be replayed as evidence of delivery at explicit frame positions. The independent DAW's CLAP check awaits write access to the common plug-in directory.

<a id="保存したプロジェクト内のmidi-20クリップを照合"></a>
## Verify a MIDI 2.0 clip inside a saved project

The checker reads UMPs and timing from a clip inside a ZIP project and tests those independently of byte equality. On Windows, UAPMD 0.7.0 displayed help and reported a missing project. Both the published sample and the no-plugin control timed out before logging that loading had started. The checker matched all seven UMPs stored in the control ZIP. Host delivery was not observed.

<a id="midi-20の配送成功と未配送を保存済みの収録から再判定"></a>
## Recheck successful and absent MIDI 2.0 delivery using saved captures

The same acceptance matrix can now retain two reference-host captures and captures from an independent DAW before save and after reopen. It matches seven UMPs, timing and PCM in the reference case and checks the lack of a MIDI 2.0 declaration and UMP delivery in the independent case. It also verifies hashes for the saved project and PCM. The candidate independent host UAPMD 0.7.0 timed out at startup and during offline rendering on Windows. UMP delivery was unobserved.

<a id="設定外midiとプレッシャー誤配送の証跡を再検証"></a>
## Replay the evidence for unassigned MIDI and misaddressed pressure

One evidence bundle now verifies the saved and reopened note positions, the unassigned channel's note and release, and the configured MPE signal. The rejection changes only the pressure address and shares the original PCM. Matrix verification recomputes the accepted result and the refusal from the retained data.

<a id="設定外のmidiがclapの音声処理を止めないことを確認"></a>
## Verify that out-of-route MIDI leaves CLAP audio processing intact

Unassigned MIDI channels no longer consume the note-processing allowance. In REAPER a sent note on channel 9 appeared in both the before and reopened traces, and the two MPE members matched the reference PCM with zero error. The reference host then interleaved 257 unassigned messages while the notes sounded and matched the PCM. The independent Windows CLAP validator reported 33 passes, zero failures and 11 skips.

<a id="同じclap音源でmidi-20とmpeの経路を照合"></a>
## Check MIDI 2.0 and MPE routes on the same CLAP instrument

A new reference instrument declares MIDI 2.0 and raw MIDI. REAPER 7.86 delivered seven messages through the configured MPE route. All 8,000 stereo frames matched the C ABI reference with zero error before native save and after reopening in a fresh process. The same module matched seven UMPs and the reference PCM in the MIDI 2.0 reference host. A callback containing both encodings was refused and preserved the existing output.

<a id="独立dawのmidi-20宣言と配送を分けて確認"></a>
## Check the independent DAW's MIDI 2.0 declaration and delivery separately

REAPER 7.86 on Windows x64 loaded the MIDI 2.0-only CLAP instrument; the project was reopened in another process. The MIDI file control preserved the two note positions. The host declared CLAP notes and MIDI 1.0, and no UMP arrived over 426 and 450 callbacks respectively. The checker diagnoses advertised support and actual delivery separately.

<a id="再読込したmidi-20クリップをclap音源に送る"></a>
## Send a reopened MIDI 2.0 clip to a CLAP instrument

The reference host delivered seven UMPs from an externally resaved clip to a CLAP MIDI 2.0 note port. One block and 509-frame partitions at 48 kHz produced identical PCM. The standalone receiver agreed byte for byte after applying the output gain. With the shared Windows Debug CRT, calibration detected allocation, freeing and synchronous reading. Across 17 processing callbacks, the observed heap operations and process I/O were zero.

<a id="midi-20クリップの外部保存と再読込を照合"></a>
## Verify MIDI 2.0 clip save and reopen in an external implementation

The same two notes were exported as a MIDI 2.0 Clip File, saved by another implementation, and reopened in a separate process. All seven packets and the entire file matched byte for byte. The offline receiver produced identical PCM. The external library could read a pressure packet deliberately addressed to the other sounding note. The checker refused it before playback at frame 3600.

<a id="同じ2音の演奏表現をmidi-20の独立受信機で照合"></a>
## Verify the same two notes and their expression with the standalone MIDI 2.0 receiver

The MIDI 2.0 audition used the same Core fixture, 48 kHz timeline, gates and pressure timing as the MPE check. The Windows x64 C++ receiver played seven UMP packets. The 8,000 PCM frames matched an independent reference within about 1.02e-7. Reopening the OSTFP preserved the exact Score bytes, packets and PCM. Missing Per-Note Management was refused before output. Sending pressure to the other active note caused a difference at frame 3601.

<a id="同音高の2音をmpeで送り保存前後の表現を照合"></a>
## Verify expression on two same-pitch MPE notes before and after reopening

The same two notes used separate MPE member channels. REAPER delivered seven messages, including pressure for the first note, at the expected positions before saving and after reopening in a fresh process. The 8,000 stereo PCM frames matched the reference with zero error and matched each other byte for byte. The checker refused a capture with pressure moved to the second channel and reports the native CLAP refusal in the same report.

The adoption matrix can now retain the capture and recompute the recorded decision from the original events and PCM. Replay runs without launching the DAW or plug-in.

<a id="保存ノートclapの宛先再読込後の音声を個別に照合"></a>
## Check saved notes, CLAP addresses and audio after reopen separately

With two overlapping notes at one pitch and channel in REAPER, the saved-note observation moved the second end from 7200 to 4800. The split-channel control matched both gates and the gate-only PCM. Both captures lacked distinct CLAP note IDs and addressed pressure, so the addressed-expression check refused them. The before and reopened observations matched.

<a id="2つの独立dawの単体ostfp書き出しを照合"></a>
## Compare standalone OSTFP exports from two independent DAWs

REAPER and Transit applied the same Tool proposal, saved and reopened, then verified one Undo. Both exported byte-identical OSTFPs. REAPER recorded the Undo and Redo heads while Transit recorded its Undo lists. The matrix replays each capture and compares the common edit and export.

<a id="独立dawの保存とostfp書き出しを受入マトリクスで再検証"></a>
## Replay independent DAW saves and OSTFP exports in the acceptance matrix

The evidence combines Transit save, reopen and Undo observations with a separate OSTFP export. Moving the files to another directory reproduced the byte-identical export and both refusals. Changing a refusal reason and rebuilding the file inventory still failed replay.

<a id="独立dawの保存状態を確認してからostfpを書き出す"></a>
## Check the independent DAW save before exporting a separate OSTFP

An edited Transit project was opened in a separate process. After checking the saved file and observed notes, the exported OSTFP matched the staged candidate byte for byte. A competing edit changed the notes and was refused. Saving after Undo restored the same notes but changed the native file identity, which also refused the export.

<a id="保存したclap収録をプロジェクトの事前検査に接続"></a>
## Use retained CLAP captures in project preflight

The preflight replayed four captures for the matching fixed stereo graph and sample rate. Missing required evidence calls for a check. A rate mismatch or a modified result is refused with a diagnostic. Replay and the target host's real-time assessment each have their own result.

<a id="実dawの収録を元のバイナリなしで再検証"></a>
## Replay DAW captures without their original binaries

Timeline, seek, loop and bypass recordings became separate SDK acceptance cases. All four Windows captures reproduced their original conclusions without launching the DAWs or plug-ins. A bypass conclusion altered in the inventory still failed when recomputed from the signal.

<a id="実dawのバイパス出力と解除後の履歴を照合"></a>
## Verify actual DAW bypass output and resumed DSP history

A unity CLAP tap after Basic Graph measured dry PCM during host bypass and wet PCM after re-enabling it. REAPER matched the reset reference and Transit matched the suspended-history reference exactly. The search bounds and observed switch frames were recorded separately.

<a id="ループ折り返しの短いブロックとdsp履歴を実dawで照合"></a>
## Verify short blocks and DSP history at loop boundaries in actual DAWs

At 48 kHz, REAPER and Transit split their blocks at each loop wrap and retained DSP history. The signal matched the reference across three wraps. The Basic Graph reference processes short blocks within its prepared maximum and reports how many are below the host's advertised minimum.

<a id="シーク境界のリセットとdsp履歴を実dawで照合"></a>
## Compare seek resets and DSP history in actual DAWs

The same CLAP plug-in ran in REAPER and Transit on Windows x64 and playback jumped to frame 64,800. REAPER reset at the boundary and Transit kept four frames of history. Both matched the corresponding reference exactly. Requiring a reset refused the Transit trace with the boundary frame in the diagnostic.

<a id="portable-dspの出力位置を実dawの再生時刻で照合"></a>
## Verify Portable DSP output placement against DAW playback time

REAPER and Transit supplied CLAP playback time to locate project frame zero. The fixed graph matched the 96,000 stereo reference frames exactly at that position. The placement check rejected captures with discontinuous clocks or incomplete fixture coverage.

The Windows reference host ran 512 consecutive 144-frame calls per rate at 44.1 and 48 kHz with tracing enabled. The 1,038 calls, including the staging calls, showed no shared-CRT heap operations or process I/O increase.

<a id="portable-dsp基本グラフを独立した2つのdawで検証"></a>
## Verify the Portable DSP basic graph in two independent DAWs

The same CLAP module ran at 48 kHz in REAPER 7.86 and Transit 0.7.6 on Windows x64. The gain, filter and delay output at the plug-in tap matched the reference across 96,000 stereo frames. All 1,487 calls completed within their block periods at three block sizes. In a separate reference host, 14 calls at 44.1 and 48 kHz showed no shared-CRT allocation or free and no process I/O increase. Allocation and I/O in actual DAWs and verification on other operating systems are pending.

<a id="ostfp受入試験の結果をos間で比較"></a>
## Compare OSTFP acceptance results across operating systems

Captures now record the environment and SDK versions. The comparator checks the Manifest contents and member bytes across operating systems. A test control with different ZIP headers passed, and a capture with a substituted OSTFP was rejected. Windows execution was verified, and the CI configuration now compares Linux and macOS as well.

<a id="windows全体試験でtoolsの実行時間を調整"></a>
## Adjust Tools execution time in the Windows adoption run

The new OSTFP acceptance item passed the first Windows matrix run. The existing Tools check exceeded the overall limit, so it can now run two isolated cases at a time and report progress. The timeout for individual host invocations is unchanged.

<a id="dawを使わずにostfpの編集と保存を受入試験"></a>
## Run OSTFP edit and save acceptance without a DAW

A new acceptance run builds the input OSTFP and test Tool and checks matching edits in Python and JavaScript. The embedded mode verifies reopen and Undo, and the standalone mode preserves the source file and any existing output. The run includes refusals for an incompatible mode, profile or revision.

<a id="ostfpの保存経路をimplementation-profileで照合"></a>
## Check OSTFP save modes using the Implementation Profile

The host-owned edit and standalone export have distinct bounded offers. The Python and JavaScript SDKs returned matching findings. A mismatched save mode or byte limit refused Tool startup. A profile changed after staging refused Apply.

<a id="ostfpのプレビューを適用直前のホスト状態と照合"></a>
## Check an OSTFP preview against the host state at Apply

The preview binds the host project ID, revision, selected notes, and the source and candidate OSTFP. Apply rechecks the capabilities for the same save mode. A change to the revision, notes, archive or capabilities can cause the old proposal to be refused.

<a id="ostfpの保存方法をtool起動前に判定"></a>
## Check the OSTFP save mode before starting a Tool

The adapter checked capabilities for joint Undo of the native notes and embedded OSTFP separately from standalone OSTFP export. It refused to start the Tool when any required capability was absent and kept the requested mode. Export could require the selected mode and candidate digest to match the preflight.

<a id="別のdawでostfpを引き継ぎ追加編集を書き出す"></a>
## Hand off OSTFP to a second DAW and export a further edit

The Transit-side adapter read the OSTFP exported from the REAPER test and recovered the saved Tool reference to obtain a proposal to change velocity from 90 to 80. The experiment checked native save, reopen and Undo and exported the edited OSTFP to a new file. Transit dropped an unrecognized project field on save, so this path kept the OSTFP as a standalone file.

<a id="dawプロジェクトに埋め込んだostfpをノートと一緒にundo"></a>
## Undo the embedded OSTFP alongside notes in a DAW project

A Windows x64 DAW restored the notes and embedded OSTFP in one Undo. Separate processes reopened the edited and undone projects and checked both the notes and the archive. A change to the embedded OSTFP alone caused the old proposal to be rejected, preserving the newer archive.

<a id="javascriptとpythonで同じostfp編集を照合"></a>
## Compare the same OSTFP edit in JavaScript and Python

Both SDKs processed the same velocity proposal. The Manifest contents and the bytes of the Score, Production, Tool reference, WAV and attachment matched. A Python reference host saved the JavaScript candidate and reopened it in a fresh process. Undo restored the original. Refusal of a stale Undo preserved the newer edit.

<a id="tool参照を保ったostfpを保存再読込undo"></a>
## Save, reopen and undo an OSTFP with its Tool reference

A velocity edit staged a new OSTFP, retaining the draft Tool reference and WAV. The reference host saved the change and a fresh process reopened it. Undo restored the original archive byte for byte. A newer saved edit was preserved when the older Undo was refused.

<a id="tool参照をostfpで別のdawへ引き継ぐ"></a>
## Hand off a Tool reference to another DAW in OSTFP

An optional OSTFP metadata member carried a Tool reference read from REAPER. The Transit adapter checked the project ID and instance, discovered a compatible Tool and verified native edit, save, reopen and one Undo. If no compatible version was present, it refused to start the Tool and preserved the reference, audio and original OSTFP.

<a id="移動したdawプロジェクトからtool参照を再読込"></a>
## Reload the Tool reference from a relocated DAW project

A REAPER 7.86 project saved the portable Tool reference. A fresh process opened a copy in another directory, discovered the Tool in the destination search roots and verified Apply, reopen and Undo. Opening without local approval preserved the reference, notes and Undo history and did not start the Tool.

<a id="発見したostf-toolの提案を独立dawに適用"></a>
## Apply an installed OSTF Tool proposal in an independent DAW

From a native selection in Transit 0.7.6, the adapter compared three descriptors and connected to the approved Tool over standard I/O. The proposal changed velocity from 100 to 90, persisted across reopen and was restored with one Undo. A change to the Tool package bytes required renewed approval before launch and preserved the notes and Undo history.

<a id="実vst3から提案を取得してグループ付きクリップを分割"></a>
## Split a grouped clip using a live VST3 proposal

The REAPER editing script recorded the selected notes, group references and project change counter, then obtained an Editing Profile split from a VST3 loader in a separate process. It rechecked the selection before writing the notes. Save and reopen and a single Undo preserved the group references.

<a id="グループに属するクリップを同じidのまま分割"></a>
## Split a grouped clip while retaining its ID

REAPER 7.86 on Windows x64 preserved the audio peer, both IDs and the group when splitting notes in the MIDI clip. The state was verified on reopen in another process. One Undo in the editing session restored the original notes. A change to the group alone after preview blocked Apply even when the notes matched.

<a id="依存するクリップの置き換えを適用前に拒否"></a>
## Refuse replacement of a dependent clip before Apply

Pasting over a grouped clip in Transit 0.7.6 left the new clip outside the group. The reference preflight refused three cases: a known group, unavailable dependency coverage and a group added after preview. The clips and Undo history immediately before Apply were preserved.

<a id="2つ目のdawでノート分割を1回のundoで復元"></a>
## Restore a note split in a second DAW with one Undo

Transit 0.7.6 on Windows x64 pasted a clip prepared from the same OSTF Tools split proposal onto the target track in a single action. The split notes survived a fresh-process reopen. One Undo in the editing session restored the original clip ID and notes. The position and decoded samples of a separate 48 kHz WAV were checked.

<a id="実vst3のノート分割提案で音声付きostfpを編集"></a>
## Edit an OSTFP with audio using a live VST3 split proposal

The Windows C++ reference loader obtained a split proposal from an Editing Profile VST3. The Python reference host committed to SQLite, read the split score after reconnecting and restored the original OSTFP with one Undo. A competing WAV save was preserved. The VST3 and standard I/O reference Tools produced the same split.

<a id="素材を含むostfpでノート分割を検証"></a>
## Verify note splitting in an OSTFP with media

Saving and reopening an OSTFP split preserved the bundled WAV, attachment and audio placement. Undo restored the original ZIP byte for byte. When only the WAV changed after preview, saving was refused. The same proposal was bridged into REAPER 7.86 on Windows x64. The audio clip stayed in place before and after Apply, on reopen in a fresh process and after Undo.

<a id="独立dawでノート分割を保存再読込undo"></a>
## Save, reopen and undo a split in an independent DAW

REAPER 7.86 on Windows x64 saved two strokes and a 480-tick gap from an OSTF Tools split proposal. Another process reopened the same notes and one Undo restored the original. Refusal preserved a competing edit. Separate commands in Transit 0.7.6 reached the same result but required two Undo steps. This exercise bridges Core to the native host.

<a id="ostf-toolsの保存undo発見を受入証拠から再検証"></a>
## Replay OSTF Tools Save, Undo and discovery evidence

The acceptance matrix can revalidate editing, reopen and Undo from two reference hosts, including companion document conflicts and Tool discovery and initialization. It reads the saved inputs and outputs and compares the verification result with the recorded summary. No host or Tool is started for the replay.

<a id="受入証拠からostfp引き継ぎとレンダーを再検証"></a>
## Replay OSTFP handoff and rendering from saved acceptance evidence

Matrix verification now reruns the checks with the saved OSTFP, audio and presets. When retained renders are present, it reruns the graph and checks delay compensation, tempo boundaries, media offsets and the one-tick refusal. Verification accepts an installed JavaScript SDK. Older matrices can replay the cases they recorded.

<a id="auv3で外部wavとプリセットを照合する試験を追加"></a>
## Add an AUv3 external WAV and preset verification

The macOS job now feeds the declared range of an external OSTFP WAV and reloads the authorized preset in another process. Windows test doubles checked valid data, a one-frame shift, a non-gain change and substitutions of media or probe. Building the AUv3 probe and measuring the new route await the macOS run.

<a id="vst3プリセットと外部wavを別のdawで再読込"></a>
## Reopen a VST3 preset and external WAV in a second DAW

Transit 0.7.6 on Windows x64 verified the VST3 preset class and component state and saved them with the external WAV. After reopen in a new process, both gain settings retained matching state and all 24500 left-channel samples. The right was silent. A mismatched class, different saved state and right-channel leakage were refused. The host imported DAWproject and a reference adapter supplied the preset state to the native project.

<a id="外部wavとclapプリセットを同じdawプロジェクトで再読込"></a>
## Reopen external WAV and CLAP preset in one DAW project

Windows x64 REAPER 7.86 saved and reopened the external WAV placement with reference CLAP gain states of 0.5 and 1.0. State bytes and PCM matched. Bypassing the half-gain effect kept its state and returned unity PCM. Host Undo restored the original PCM. A verified preset with bytes different from the bound state was refused. The DAW received a projected project.

<a id="照合済み外部wavの配置を独立dawで検証"></a>
## Verify placement of authorized external WAV in an independent DAW

At 48 kHz, external WAV frames 17 through 12016 were placed at song frames 12000 through 23999. Two renders after opening the saved project in Windows x64 REAPER 7.86 produced identical PCM including the adjacent silence. The one-frame shift control was refused at frame 12000. The preset digest also matched. Loading it in a plug-in and direct OSTFP import remain separate.

<a id="ostfpの複数の必須外部素材を一度に照合"></a>
## Verify several required OSTFP external assets in one operation

The reference example now accepts a required preset and a required WAV together. On Windows x64 it checked matching assets, a missing or substituted WAV, a local read failure, a duplicate ID and a stale archive selection. Python and JavaScript preflight agreed and preserved the OSTFP and supplied files. The cross-OS comparison can include this result. This capture ran on Windows.

<a id="実際にロードできる対照dllでabiと能力照会を検証"></a>
## Verify ABI and capability inquiry with loadable control DLLs

Windows x64 separately refused ABI 0, ABI 2, a missing capability declaration, a missing function export and a duplicate capability ID. OSTFP preflight blocked only the native real-time path and preserved reading and offline status as well as the original archive hash. A historical ABI 1 client produced identical output with the original and current DLLs. Two C example tests and eleven Python tests passed. The macOS and Linux distribution jobs remain unverified.

<a id="auv3のテンポ境界とゲイン変化を照合する収録手順を追加"></a>
## Add a capture workflow for AUv3 gain at a tempo boundary

The existing AUv3 test can now save an OSTFP and two PCM captures for offline replay. The fixture changes to distinct gains at frames 511 and 512. The verifier rejected an identical one-frame delay in both captures. Five Windows tests passed with SDK 1.0.0, including output isolation and mocked reopening. The new native capture has yet to run on macOS.

<a id="別の独立dawでvst3のノートid欠落を確認"></a>
## Observe missing VST3 note IDs in a second independent DAW

The same matrix independently checked native IDs from the reference adapter's fixed schedule and channel-and-pitch fallback. It verified 81 files including both inputs. A control modified both PCM captures identically and still failed the calculated waveform check.

A reference adapter on an independent DAW clock delivered two notes of the same channel and pitch to VST3 as IDs 17 and 23. Volume affected only ID 17 and each note released independently. A fresh process reopened the project and matched the event sequence and every frame of the 10000-frame PCM capture. The result is scoped to the adapter's fixed schedule.

The acceptance matrix now records native IDs, channel-and-pitch fallback, overlap refusal and reopen separately. A matrix using live VST3 captures verified 74 evidence files. Replaying the retained inputs rejected a changed capability claim even after the file inventory was refreshed.

The optional mode identifies events without IDs by a unique channel and pitch. In an independent DAW, two same-pitch notes on separate channels sounded and released independently, with Poly Pressure applied only to the first. Overlap on one channel was refused. Each 10000-frame PCM capture matched its fresh reopen byte for byte.

The VST3 reference instrument now exposes a controller with no parameters and empty saved state, allowing a second DAW to save and reopen it. Split-channel gates persisted, but all five boundary events had unspecified note IDs in both runs. The receiver refused playback. A trace window can now exclude events after stop while rejecting disagreement between clocks inside the window.

<a id="独立dawの待機インスタンス切り替えを収録から再検証"></a>
## Replay a prepared instance switch captured in an independent DAW

A host-side MIDI stage preceded the instrument in an independent DAW. Filtering the old Note Off produced no receipt. In the control it arrived 976 frames after block start 8192. Both channels first differed at frame 9168. Each project reopened in a fresh process and reproduced its prior Float32 output byte for byte.

Live playback in an independent DAW delivered an old-generation Note Off at the frame-9168 switch. The filtered capture matched authorized OSTFP audio and the unfiltered control first differed on both channels at frame 9168. The optional CLAP fixture and replay instructions are now included.

The acceptance example replayed three retained independent DAW captures against authorized OSTFP audio, worker readiness and observed routes. All three passes matched in the 144- and 1024-frame cases. Only pass three was silent in the late control. The verifier rejected early route selection, a reported deadline overrun and missing silence frames. No new captures were recorded.

<a id="再生切り替え後に届いた古いnote-offを除外"></a>
## Reject a delayed Note Off after switching playback

In VST3 realtime process mode, PCM still matched across the switch to the standby instance. The stale-event control still changed PCM. Across 131 processor calls on Windows x64 with the Debug CRT, no CRT allocation, free or increment of process I/O counters was observed. Calibration detected allocations, frees and a synchronous read. The reference host drove the calls. Device deadlines require a separate test.

The VST3 test prepared 4000 frames of state in a second instance and switched its output at the boundary. Rejecting an old Note Off preserved both channels exactly and kept the scheduled releases. Relabeling the event with the current generation changed the first block on both channels. The Windows x64 reference host ran this test offline.

VST3 reused the common inbox for four seeks. Filtering stale Note Off and note expression yielded exact PCM in both channels against continuous playback. Removing the generation changed the first block in each control. The direct and loaded VST3 tests passed on Windows x64.

Immediately after switching to the prepared CLAP instance, an older Note Off arrived for the same route, channel and pitch. Filtering by generation gave an exact stereo PCM match against continuous playback, and the current Note Off released the note as scheduled. Removing the generation changed the waveform at the boundary. Three CLAP tests and OSTFP reopen through installed Python SDK 1.0.0 passed on Windows x64. DAW callback execution remains to be verified.

<a id="収録準備と再生指示を同期し取得遅延で欠落を再現"></a>
## Synchronize capture readiness and reproduce the gap with a read delay

Capture readiness and the play request were measured on the same QPC clock. With no injected delay, polling and event-driven capture matched the master for all three cycles. One delay of about 148 ms in the event-driven capture left the instrument and master unchanged while WASAPI had 5760 unobserved frames and differences in the next 64 received frames. Delaying capture reproduced the pattern in the fixture. The trigger of the previous spontaneous gap remains unknown.

<a id="wasapiの取得時刻を記録しイベント通知とポーリングを比較"></a>
## Compare WASAPI event notifications and polling with acquisition timestamps

The same 48 kHz loop was captured three times per wait mode. No packet-clock jump occurred inside the three-cycle comparison window, and every received PCM frame matched the master. One polling capture did not observe the first 1280 frames of the window. The previous mid-loop gap did not recur, so these runs do not establish a cause. New receipts retain acquisition time and older receipts remain verifiable.
