<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-035.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-035.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-035.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-035.md)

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

[All entries](PROGRESS.md) · 3401–3500

<a id="受け渡し資料を開く前に審査済みostfpを照合"></a>
## Use the reviewed OSTFP identity before reading retained delivery files

The JavaScript receiving host now rejects a changed OSTFP at the same location as the Python receiver, before opening a missing payload or preset. Three Windows tests covered rejection with an existing output, successful reviewed delivery from the installed npm package, state delivery with the previous command, and a host checkpoint with Undo.

<a id="ostfpの読込拒否時にサイドチェーン収録の検証を中止"></a>
## Stop sidechain capture replay when the edition cannot open

Corrected the Python and JavaScript receiving examples to stop before opening playback evidence for a blocked edition. A required replay identifies the selected graph. The focused Windows suite passed 11 tests using the installed candidate npm package. The original archive and independently checked Score remained available in a CLI run. This work is staged apart from SDK 1.1.18 until its publication verification completes.

Both receiving examples replayed the same 96,000-frame capture from two independent hosts. The replay policy accepted the recorded PCM and timing. The zero-activity policy still blocked real-time readiness because one host recorded callback activity. The original archive and verified Score were unchanged.

<a id="sdk-1118の公開候補を準備"></a>
## Prepare the SDK 1.1.18 release candidate

SDK 1.1.18 was published. The eight public downloads match the verified release candidate. [Official release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.18) · [Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49874943241) · [Publication receipt](../../../releases/receipts/SDK-1.1.18.json) · [External asset acceptance evidence](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.18/OSTFP-external-asset-acceptance.json)

Prepared SDK 1.1.18 with external asset authorization, ID and SHA-256 diagnostics and mixed recovery. The scope retains OSTF 6.0.0. The distribution workflow compares it with both SDK 1.0.0 and the published SDK 1.1.17. Publication waits for evidence from the exact candidate commit.

<a id="開封時に外部素材のsha-256欄の誤りを特定"></a>
## Locate malformed external asset SHA-256 declarations during opening

On Windows, the C ABI 1, Python and JavaScript readers agreed on the asset ID and Manifest pointer for short, uppercase and numeric SHA-256 values. They preserved the original archive and verified Score overview. The unchanged C client rejected all three invalid inputs through the earlier entry point. The same run passed the four optional preset states and mixed recovery. Next, compare the hosted results on Windows, Ubuntu and macOS.

## OSTF Source Separation

Offline HPSS preview on codex/stem-hpss from 35ebe86f6. Clang 23.1.6 Release CTest and Python WAV round trip passed on Windows x64. Run ctest --test-dir build -V in sdk/source-separation after building. Next measure leakage on independent musical stems.

<a id="インストラメントの実機再生とpressure未伝達の対照を保存"></a>
## Retaining device playback and the missing-pressure control

The Python and JavaScript Project Sync examples switched the editor to read-only at the same revision. Both refused writes through the retired and replacement subscriptions and preserved the working artifact, notice state and Redo.

The Windows x64 REAPER validation adapter revoked edit permission while Redo was available. The native notes and saved revision matched before and after both refusals, and the OSTFP matched byte-for-byte after Redo and reopening. Live capture and offline verification covered 11 stages and seven files. Apply and Undo in a second DAW remain unverified.

Transit used the same proposal as the second host. Its OSTFP matched the REAPER capture byte-for-byte after Apply, Undo, Redo and reopening. The two refusals at revision 3 preserved notes, saved data and Undo history. Transit processed the stored proposal serially. Negotiation with a live Tool and atomic commit during concurrent editing require separate verification.

The acceptance ZIP can now include the two DAW Project Sync captures and their comparator. Replay uses the bundled SDK to compare refusals, history and saved checkpoints without launching a DAW. Packaging rejected a control that substituted the Undo archive for the reopened OSTFP.

The external Transit adapter negotiated with a separate Tool process and obtained proposals for revisions 1 and 3. When the Tool withdrew the operation at startup, the adapter refused it before requesting a proposal and preserved the native notes and Undo history. Both grant refusals and the OSTFP after Apply, Undo, Redo and reopen matched the REAPER capture.

After the preview check in Transit, a separate process edited the velocity from 90 to 103. The unchecked control overwrote it with 80, and Undo restored 103. A fresh check refused the changed selection and detected the intervening history when the velocity returned to 90. Both refusals preserved notes, history and saved data. Operations requiring an atomic host revision check remain unavailable.

The acceptance ZIP can replay the Transit interleaving controls and the REAPER host-owned revision guard. It checks the stale overwrite, the adapter recheck refusals, and native stale refusal, Undo and Redo. Packaging refused controls with an altered proposal or native observation log.

The Windows x64 REAPER validation adapter revoked edit permission while Redo was available. The native notes and saved revision matched before and after both refusals, and the OSTFP matched byte-for-byte after Redo and reopening. Live capture and offline verification covered 11 stages and seven files. Apply and Undo in a second DAW remain unverified.

The SQLite reference now checks the reopened OSTFP working copy before starting the Tool. It checks the revision through initialization and preview and rejects an obsolete revision even if a competing save wrote identical bytes.

The MIDI 2.0 pressure control retargets the Note Index only when both notes are sounding on the same Group and channel. The verifier reports the file export's stable losses, the seven delivered callback packets and the separate absence control.

The acceptance ZIP includes same-instance VST3 note IDs and digital output after reopening. Host and saved-project independence is checked by SHA-256. The control that changes only the reported size of an identical hash is refused.

The acceptance ZIP now includes measured instrument evidence for overlapping notes of the same pitch. Replay checks the authorized preset, note gates, pressure on the first note and the untreated second voice. Native pressure and isolated-instance gain match within tolerance. The missing-pressure control reproduces its distinct audio.

The Package C ABI and Python receiving example checked external media from the same OSTFP. Leaving out an optional WAV kept the retained render usable and left the separate region unresolved. The reviewed WAV resolved the region, and the altered WAV was refused at the Manifest digest field. Repacking preserved asset validity and invalidated the earlier archive review.

The acceptance ZIP now includes the independent host's native project, relative media, three renders and the placement refusal. Replay compares the media with the reference derived from the OSTFP and recomputes the PCM equality after reopening and relocation and the mismatch at the specified position.

On Windows x64, LMMS bundled two audio assets from the OSTFP in a native project. With relative media paths, comparison covered 96,000 stereo PCM frames and the silent intervals from the unbundled project, the reopened bundle and the relocated bundle. The interiors of both clips were one frame late, so the exact position check refused the renders.

The preflight now checks the local DAW executable against the review. The Windows x64 Transit and REAPER binaries matched their respective records. Selecting Transit for the REAPER record was refused before launch. The REAPER command-line export produced no WAV within 35 seconds.

The acceptance ZIP now rechecks the native launch assessment and retained renders. It accepts the approved OSTFP and rejects a repacked OSTFP with equivalent audio using `SDK.STALE_ARTIFACT` . Replay checks the saved and reopened projects, their media, all 54,128 waveform frames and the silent intervals. The extracted bundle can run the check without a DAW or an audio device.

Added a preflight before starting a native host. On Windows x64, separate Transit processes opened the saved and reopened projects and matched all 54,128 stereo Float32 frames against the reference. A different OSTFP producing the same audio was refused before a third launch, and the existing WAV hash was preserved.

Native DAW capture replay can now pin a verified report by hash. A different OSTFP or handoff receipt is refused before DAW files are read. The retained Transit and REAPER captures were replayed, verifying 188 files in the adoption matrix.

The receiving example can now compare a previously exported DAWproject against the current OSTFP. Chromium on Windows x64 opened the verified file twice and matched 54,128 PCM frames in each run. An altered external WAV was refused before the browser launched, and the original ZIP was preserved.

Added an independent C consumer check against a relocated Package C ABI installation to CI on Windows, Linux and macOS. The local Windows run matched five cases and two controls. Linux and macOS CI results are pending.

The Windows x64 C ABI preview can be included in the acceptance ZIP with the C example, header, import library, fixtures and licenses. The full ZIP was checked from a different extraction directory. A control with altered expected diagnostics was rejected even after its hash was updated.

Added a C entry point for OSTFP external asset preflight. An independent C sample loaded the installed library on Windows x64 and matched the five cases and original archive identity. Short output buffers and input errors preserved caller output.

Added OSTFP external asset preflight to the Rust preview. On Windows x64 the same fixtures as C++, Python and JavaScript verified five sets of findings, the source archive identity, missing optional assets and duplicate input IDs.

Added external asset preflight to the C++ preview. The Windows x64 reference implementation matched the diagnostics and source archive hash in five Python and JavaScript reference cases. It also checked optional missing assets and duplicate input IDs. The updated and previous readers returned identical results for two scores.

OSTFP preflight now reports the external asset blockers it can check in one call. The Python and TypeScript runs agreed on two missing required inputs, two hash mismatches and an undeclared ID. Existing reading and validation return the first refusal. Supplying the correct assets preserved the original archive bytes and fallback audio. The preview reported the location of a separate audio region overlapping the requested range.

The acceptance matrix and ZIP can now replay both 44.1 kHz CLAP processor recordings. They retain the stereo program, mono key, OSTFP graph, both recordings and their output modes. Replay runs the saved graph through the bundled Python and TypeScript SDKs.

WASAPI packet device positions now provide an independent way to check frame continuity over the active signal. The 48 kHz endpoint signal covered 8,982 consecutive frames in the effect run and both controls. Process positions did not advance, so process continuity by device position remains unverified. The timestamp overlap still prevents strict alignment.

A second independent Windows DAW was wired from a new project. Its 44.1 kHz software-output callbacks matched all 8,191 frames of the same project window as the first host running on an audio device. The two host engines processed blocks of 441 and 1,024 frames, respectively.

The expected 44.1 kHz sidechain waveform was played twice through the same DAW and device with effects removed. The 48 kHz paired process/endpoint comparison reproduced the packet timestamp overlap in both controls. Aligning the signal onsets within each capture path yielded maximum differences over 8,982 frames of 1.79 × 10⁻⁷ for the process and 2.24 × 10⁻⁸ for the endpoint. The 44.1 kHz CLAP processor output was again byte exact.

The same Windows playback produced a 44.1 kHz CLAP output capture and 48 kHz process and endpoint recordings. All 8,191 callback frames matched the expected PCM byte for byte. Both digital recordings shared the process and capture start clock, but overlapping packet timestamps prevented strict alignment. PCM differences also remained when only the signal onsets were aligned.

Added a 44.1 kHz acceptance fixture with different left and right program signals and a mono detector with silent intervals. Both SDKs, the C ABI and the CLAP reference host matched the Float32 bytes for all 8,191 frames. Block partition changes preserved the output. The checker rejected swapped channels, mono folding, channel duplication, missing detection and a one-frame shift.

Audio-device playback in one Windows DAW also matched the expected PCM byte for byte at 44.1 kHz, across 8,191 frames and 19 callbacks. The longest measured processor call took 124.3 µs. The second DAW used 48 kHz in WASAPI shared mode, and its 44.1 kHz software output did not provide a playback position.

The saved CLAP sidechain output from two independent Windows DAWs was compared with a saved Portable DSP graph using the same input and settings. All 131,069 frames at 48 kHz matched byte for byte in the Python and TypeScript output rounded to Float32, the C ABI run with the measured block boundaries for each host, and the CLAP callbacks. The test used retained device observations.

On Windows x64, the same stereo program and mono detector went through saved Python and TypeScript graphs, the C ABI and the CLAP reference host. At 44.1 and 48 kHz, the Float32 paths were within 1.416 × 10⁻⁸ of the independent calculation. The test restored CLAP settings in a fresh process, verified the same PCM in a four-frame block and in blocks of 1, 2 and 1, and checked that a silent detector reproduced the dry signal. The distribution workflow now includes the replay on Windows, Linux and macOS. The local acceptance ZIP replay verified 810 file hashes and reproduced the PCM at both rates after an isolated installation of the bundled SDKs 1.0.0.

Static DSP sidechain and connection diagnostics now identify the saved inputs and connections. Nineteen shared cases cover the direct and unity-matrix outputs, silence for an omitted optional input, and rejection of missing required inputs or wrong routing. The two SDKs agree on thirteen new locations and retain the previous codes, messages and successful PCM. The native C ABI produced the same output with one block and with three blocks for the same mono detector signal.

The Python and TypeScript static DSP renderers now locate gain, delay and biquad errors. A shared test selects the second graph in the saved document and checks ten identical JSON Pointers into its fields or nodes. All sixteen cases retained the previous SDK diagnostic codes, messages and successful PCM.

The machine-readable catalog records saved fields, units, ranges and normalized control mappings for static Portable DSP gain, delay and biquad nodes. Python and TypeScript agreed on 16 shared cases, including six outputs, nine invalid or missing field refusals and one storage limit refusal. Four biquad cases also agreed with C ABI results, including Float32 output for the accepted case and rejection at the stability boundary.

The acceptance ZIP replay is bound to the candidate npm and Python archives and the edition source verification. The command rejects different package bytes under the same version and an extracted bundle that differs from its original ZIP. Linux edition verification checks that the source ZIP contains the replay scripts and their inputs.

The transport-seek and standby cancellation evidence can now be included in the SDK acceptance ZIP. After extraction elsewhere, the bundled SDKs can be installed temporarily and the included scripts can check the saved notes, instrument waveform, DAW master output and WASAPI captures again.

When a transport move supersedes a previous one, the worker can interrupt the preparation in progress. In the 256-frame device test it stopped the first preparation at 12,288 frames and reset the standby for the new position. It adopted the latest destination at the specified boundary within the 12-block, 64 ms window. Note logs were compared against the actual prepared ranges, and the instrument output matched the DAW master.

The DAW master and WASAPI were captured alongside the instrument output at 256, 512 and 1024 frames. The master matched the instrument in all runs. Process and digital endpoint differences occupied the same ranges, with totals of 4826, 734 and 1245 frames. At 256 frames the original preparation window was insufficient, so playback continued without adopting the last move. The reference now accepts a minimum preparation duration in milliseconds. A repeat at 240 ms adopted the latest destination.

During playback in two Windows DAWs, the hosts sent consecutive transport moves. The first preparation was discarded and the instrument switched only at the block boundary for the latest move. At 48 kHz, each instrument output matched the independently calculated waveform within 1.115e-8. The WASAPI process and digital endpoint captures matched for one host and differed for the other. The next step is to align the differences with packet timestamps to determine where they enter the DAW output path.

Two Windows DAWs kept playback running while the test adapter switched between prepared VST3 instances in both directions. The test recorded waiting and switch positions, then compared instrument output, process capture and digital endpoint with a separately calculated waveform. After the backward switch, instrument output for the same source interval matched across the two DAWs byte for byte.

A reference test now prepares VST3 seek targets on a separate thread while the original instrument continues to play. The control side reuses slots after receiving the audio side's disposition. At both 44.1 and 48 kHz, forward and backward switches matched the continuous reference byte for byte.

The two-instance VST3 reference now continues the current playback when the seek target is unavailable or does not match the request. At 44.1 and 48 kHz, 512 frames continued before the prepared instrument took over. Stereo output after the seek matched continuous playback byte for byte, and a release from the old generation was refused.

The instrument state was prepared before playback began at a position where two notes overlapped and one already had Volume applied. The two DAWs produced byte-identical output against continuous playback for 5,513 frames at 44.1 kHz and 6,000 frames at 48 kHz.

VST3 stop and restart also passed at 44.1 kHz. Two DAWs used 256- and 441-frame processing blocks, and the 9,188 frames after restart matched byte for byte. The 44.1 kHz capture came from the instrument output. The retained WASAPI digital output evidence is at 48 kHz.

Two Windows DAWs stopped playback with notes sounding, then restarted the same loaded VST3 instrument from the beginning. One stopped with two notes active and the other with one. The restarted pass delivered the same note IDs and Volume change. Across the DAWs, the 10,000 restarted process frames were byte-identical, as were the digital output frames.

The instrument's 82 VST3 process calls were measured and aligned with digital captures from initial playback and fresh reopen in two Windows DAWs. The longest call took 107.9 microseconds. The measured CRT allocation and free counts and process I/O counters did not increase. The control detected the creation and release of an instrument component and a synchronous module read before playback.

One acceptance test now replays initial and reopened VST3 instrument captures from two DAWs. It verifies same-pitch note gates and note-specific Volume. The four 10,000-frame process captures are byte-identical to each other, as are the four digital output captures. The result was reproduced after moving the evidence.

The Windows adapter test verified two overlapping notes of the same pitch in one VST3 instrument through the digital output. A silent lead-in of 12,000 frames avoided the transport-start ramp. Volume targeted note ID 17, both notes stopped independently, and a new process reopened the saved project and reproduced the result.

The acceptance matrix retains two matching playback routes, one using note pressure and one changing the gain of an isolated instrument. One DAW kept the pressure event on disk but did not send it to the instrument. Its digital device output matched the clean reference. Replay checks the two matching routes and the missing-pressure control. [Reproduction steps](SDK_ADOPTION.md#verify-two-overlapping-instrument-voices-through-device-playback)

<a id="同音高の2声部と片方だけの表現を実機再生で照合"></a>
## Overlapping same-pitch voices and targeted expression verified on a device

Two instances played overlapping notes at the same pitch and changed only the earlier voice. Two DAWs delivered native note pressure and an isolated instrument gain change respectively. The untouched voice matched its solo reference. Each 12,000-frame process recording matched the offline reference byte for byte and the digital endpoint matched within tolerance at the observed level. [Reproduction steps](SDK_ADOPTION.md#verify-two-overlapping-instrument-voices-through-device-playback)

<a id="clapの処理計測を受入マトリクスに保存"></a>
## CLAP processor measurements retained in the adoption matrix

The matrix retains the CLAP processor PCM, callback timestamps and durations, Debug CRT and I/O calibration records, and digital output recordings from two DAWs. From another folder, replay can recheck the processor reference window, calibration and both outputs. [Reproduction steps](SDK_ADOPTION.md#measure-clap-sidechain-processing-on-a-device)

<a id="2つのdawでclapサイドチェインの処理時間と資源使用を測定"></a>
## CLAP sidechain processing and resource activity measured in two DAWs

At 48 kHz, both DAWs matched all 131,069 reference PCM frames byte for byte at the CLAP processor. The longest calls were 354.2 µs with 480-frame blocks and 184.9 µs with 512-frame blocks. The measured Debug CRT recorded no allocations or frees in either case. The host process recorded 17 other I/O operations and zero, respectively. The source of those operations and whether they blocked remain undetermined. [Reproduction steps](SDK_ADOPTION.md#measure-clap-sidechain-processing-on-a-device)

<a id="clapの実機収録を受入マトリクスで再検証"></a>
## Device-backed CLAP captures replayed in the adoption matrix

The matrix retains the fixture, module, original projects, process recordings and endpoint recordings from two DAWs. After relocation, replay checks exact process PCM and endpoint output within tolerance. [Reproduction steps](SDK_ADOPTION.md#compare-marked-clap-sidechain-playback)

<a id="2つのdawでclapサイドチェインの実機出力を照合"></a>
## Two DAWs matched device-backed CLAP sidechain output

Two Windows x64 DAWs played the marked CLAP sidechain fixture at 48 kHz. All 131,069 process-loopback frames matched byte for byte. The digital endpoint matched within tolerance at the observed level. All 274 markers in each capture held their positions. [Reproduction steps](SDK_ADOPTION.md#compare-marked-clap-sidechain-playback)

<a id="2つのdawの実機再生と開始フェードを受入マトリクスに保存"></a>
## Two DAW playback captures and start-fade evidence retained in the adoption matrix

The matrix stores the matching trials from two DAWs and the separate start-fade trial from one DAW in one verification entry. After relocation, it verifies the test media, projects, traces, loopback PCM and recorded host identities. [Reproduction steps](SDK_ADOPTION.md#compare-the-same-device-fixture-in-two-daws)

<a id="2つのdawのデバイス再生と開始フェードを照合"></a>
## Device playback and start fade compared in two DAWs

Two Windows x64 DAWs used the same traced VST3 module and source fixture. The second DAW applied a 512-frame linear fade to the output when the fixture began with transport playback. Adding 4,096 frames of silence before the fixture let both DAWs match all 131,069 processor and process-loopback frames byte for byte. Endpoint capture also matched within tolerance at the observed output level. [Reproduction steps](SDK_ADOPTION.md#compare-the-same-device-fixture-in-two-daws)

<a id="wasapiの位置ずれをパケット時刻と照合"></a>
## WASAPI position shifts compared with packet timestamps

In the shifted trial the process packet timestamp jumped by the equivalent of 960 frames without a discontinuity flag. The endpoint reported a discontinuity and a position jump of 864 frames. VST3 calls around the shift continued at approximately 10 ms intervals, and the processor PCM matched the reference. The adoption matrix can replay both the intact and shifted trials. [Reproduction steps](SDK_ADOPTION.md#distinguish-endpoint-level-from-missing-frames)

<a id="wasapi出力のレベル差とフレーム位置を分離"></a>
## WASAPI output level and frame position measured separately

Two Windows x64 playback trials used a position-marked sidechain fixture. In the passing trial, VST3 output and process loopback matched byte for byte. With the measured −21.6058 dB level applied, all 131,069 digital endpoint frames matched within tolerance. In the repeat trial, the processor matched, but the process and endpoint captures shifted by −960 and −864 frames. The cause remains undetermined. [Reproduction steps](SDK_ADOPTION.md#distinguish-endpoint-level-from-missing-frames)

<a id="vst3のデバイス再生をwasapiで照合"></a>
## Independent DAW device playback through WASAPI

At 48 kHz the VST3 processor and process-specific loopback matched all 131,069 reference PCM frames in an independent DAW. In the first trial the processor matched but the process recording missed the last 8,544 fixture frames. The device-side digital capture made during the second trial showed a packet discontinuity and PCM differences within the comparison window. [Reproduction steps](SDK_ADOPTION.md#compare-device-playback-with-wasapi-loopback)

<a id="vst3の再生記録を受入マトリクスに追加"></a>
## VST3 playback records in the adoption matrix

The adoption matrix now retains the projects, input WAVs, VST3 module, PCM, and processor call traces at 44.1 and 48 kHz. Replay checks the inputs and exact PCM against the reference and calculates each call's duration. The existing matrix entries continue to cover exports and Undo. [Reproduction steps](SDK_ADOPTION.md#trace-the-vst3-processor-during-daw-playback)

<a id="独立dawのソフトウェア再生でvst3処理時間を記録"></a>
## VST3 processor timing during software playback in an independent DAW

A Windows x64 DAW played the VST3 sidechain and matched the reference PCM byte for byte over 32,765 frames at 44.1 kHz and 131,069 at 48 kHz. The processor ran 70 and 256 times, with maximum durations of 25.0 and 27.6 µs. Project positions were continuous and all measured calls fit within their block durations. The measurement covers the processor body during software playback.

<a id="2つのdawのvst3書き出しとundoを受入マトリクスで再検証"></a>
## Replay VST3 exports and Undo from two DAWs in the acceptance matrix

The matrix retains both hosts' projects, route observations and WAVs together with the Undo evidence. Replay compares both exports and the restored audio with the reference without recording again. It rejects duplicated host identity, a reused peer process ID, and project or route evidence that differs from the recorded inputs.

<a id="2つの独立dawでvst3サイドチェインの再読込結果を照合"></a>
## Compare reopened VST3 sidechain results in two independent DAWs

Two Windows x64 DAWs used the same VST3 binary and detector signal. At 44.1 and 48 kHz, the exported PCM matched byte for byte within each DAW before and after reopening, and across the two DAWs. At 48 kHz the second host also saved the disconnected detector route and undid the edit. The restored bounce matched its reopened active route.

<a id="独立dawのオフライン出力をvst3参照pcmと照合"></a>
## Compare an independent DAW's offline output with reference VST3 PCM

Exported the reference test's left-channel program and mono detector as WAVs and fed them to an independent DAW's VST3 route. The left output matched the reference exactly across 32,765 frames at 44.1 kHz and 131,069 at 48 kHz, and the right output was silent. The exports from separately opened project files decoded to byte-identical PCM.

<a id="vst3サイドチェインの分割試験を保存済みpcmから再検証"></a>
## Replay the VST3 sidechain partition test from retained PCM

Distribution verification retains the paired waveforms and callback observations at 44.1 and 48 kHz. Replay compares each capture with the expected Float32 bytes. It rejects changes to both waveforms or to the callback count even when the hashes are recomputed.

<a id="同じレートでvst3サイドチェインのブロック分割を比較"></a>
## Compare VST3 sidechain partitions at the same sample rate

The Windows x64 Debug reference host prepared the same component again and changed only the block size, keeping the input and sample rate fixed. PCM matched byte for byte across 32,765 frames at 44.1 kHz and 131,069 at 48 kHz. No shared Debug CRT heap events or process I/O increments were observed. Distribution CI runs the same tests and saves the CTest log.

<a id="ソースzipの受入結果を配布記録に結び付ける"></a>
## Bind source ZIP acceptance results to the distribution records

Capture and replay compare the extracted source files against the ZIP first. Aggregate CI rechecks the source ZIP and the distribution record, then checks that acceptance results refer to that ZIP, npm archive and Python wheel. It refuses evidence for another ZIP or distribution at the same SDK version.

<a id="ソースzipにsdk受入試験の再現素材が揃うことを検証"></a>
## Verify that the source ZIP includes the SDK adoption fixtures

Before opening the source ZIP, distribution CI checks the capability and DSP fixtures, expected PCM and diagnostic, and independent Tool host files. The ZIP index links to the replay instructions. The index and checksum manifest are generated even when absent from the source tree.

<a id="ostf-toolsの発見インストール草案を4言語で読む"></a>
## Read the OSTF Tools discovery and installation draft in four languages

Added Japanese, English, Spanish and Simplified Chinese reader editions. The three diagrams explain search locations, runtime capability negotiation and invitations to a DAW selected by the user. Communication and persistence examples match the source. The draft and reference host instructions link to one another.

<a id="導入済みsdkで独立toolホストの編集を検証"></a>
## Verify independent Tool host edits with the installed SDK

Added the independent JavaScript and Python hosts' edit, save, Undo, reopen and startup negotiation checks to distribution CI on Linux, macOS and Windows. Each OS capture is bound to its npm archive and wheel, and aggregate CI requires all six Tools checks to pass. Replay from the extracted specification and SDK source ZIP uses the same distribution receipt.

<a id="sdk受入結果を配布アーカイブに結び付ける"></a>
## Bind SDK acceptance results to distribution archives

Before acceptance runs, verify installed JavaScript and Python SDK files against the npm archive and wheel. Replay requires the same distribution receipt. The aggregate CI job compares each OS capture with its own distribution evidence. The local Windows check passed capture and replay and refused both a changed receipt and a wrong npm digest. Hosted GitHub Actions runs are pending.

<a id="portable-dspのc-abi受入zipを配布ciで検証"></a>
## Verify the Portable DSP C ABI acceptance ZIP in distribution CI

The distribution workflow now compares acceptance ZIPs extracted and checked on all three operating systems from the same checkout. It compares fixture hashes, public C symbol names, capability IDs, ABI revisions, offline PCM and unsupported-input refusals. The Windows x64 runtime replay and four synthetic receipt tests passed. The Linux and macOS results from this checkout will come from the hosted distribution workflow.

Added creation and relocation of the installed C ABI ZIP, ABI and PCM comparisons, CMake consumer tests and verification records to SDK distribution CI for Linux, macOS and Windows. A local Windows x64 run verified ABI 1, 66 public symbols, 37 capability IDs, six PCM cases and two CMake consumer tests. Hosted GitHub Actions runs for the three platforms are pending. Next, bind CI package identities to evidence for the SDK acceptance set.

<a id="移動したportable-dspのc-abiを独立したプロジェクトから検証"></a>
## Verify the relocated Portable DSP C ABI from an independent project

The Windows x64 Release installation was bundled and used to build a separate C project after extraction. The tests confirmed 66 public ABI 1 symbols and 37 capability IDs, checked four basic graph and two sidechain cases at 44.1 and 48 kHz, and verified buffer preservation after refusal. The CMake consumer independently refused five incompatible libraries.

<a id="リポジトリから独立した受入試験セットを作成"></a>
## Build a repository-independent acceptance bundle

The ZIP brings together verified SDK archives and offline dependencies, capability and DSP fixtures, reference Tool implementations and retained host comparisons. The replay checks file hashes and installs the SDKs in a temporary directory. Running the two reference Tool hosts is optional.

<a id="現行sdkのインストール済みパッケージで受入記録を再検証"></a>
## Replay acceptance evidence using the current installed SDK packages

The TypeScript tarball and Python wheel were built offline from the working tree and used in a verification directory without SDK source. Both SDKs returned identical capability and offline DSP reports. Replay verified 231 retained files. For three missing assets, archive preservation, preview refusal and error codes agreed. Both current packages also reported matching paths, JSON Pointers and asset IDs.

<a id="独立プレーヤーでwindows共有端点の差を切り分け"></a>
## Isolate Windows shared-endpoint differences with an independent player

An independent player sent the same Float32 master. Its process mix matched the source PCM exactly. The active endpoint samples from the DAW and independent player were identical, and the level difference agreed with the measured endpoint volume. Both runs had continuous device positions, with overlaps in the QPC packet mapping.

<a id="連続再生中のwindowsプロセスミックスを照合"></a>
## Compare the Windows process mix during sustained playback

The saved Transit project was reopened and its WASAPI process output recorded separately in polling and event-driven modes. Both modes matched the expected PCM across 216,000 frames at 48 kHz. Packet timestamps covered both clips and all silence in the window. The insertion output was verified separately. Physical device output and blocking waits remain unverified.

<a id="2つのdawで復元したclapゲインの出力を照合"></a>
## Compare restored CLAP gain output in two DAWs

Transit recorded 137 callbacks after save and 124 after reopening in a fresh process, using 480-frame blocks at 48 kHz. Both insertion outputs matched REAPER's output using the same CLAP binary and state. A separate Transit offline export placed the gain-processed clip and external WAV at the correct positions. The reopened run recorded two other-I/O increments for the host process. Their source remains unknown.

<a id="復元したclapゲインの再生時刻をwindows共通クロックで記録"></a>
## Record restored CLAP gain playback on the Windows QPC clock

REAPER playback recorded QPC timestamps and thread IDs for 211 callbacks at 256 frames and 53 at 1024 frames. The reused sidechain correlator requires both the synchronous read and wait controls. Windows system profiling policy rejected WPR again, so no observed wait events were correlated.

<a id="復元したclapゲインのコールバックで資源使用を観測"></a>
## Measure resource activity in the restored CLAP gain callbacks

On Windows x64, REAPER 7.86 ran 211 playing callbacks at 256 frames and 53 at 1024 frames on a 48 kHz dummy device. Calibration detected one allocation, one free and one synchronous read. The measured callbacks recorded zero Debug CRT heap events on the callback thread and zero host process I/O counter increments. Blocking waits and sustained processing on a hardware device remain to be verified.

<a id="復元したclapゲインのコールバック記録を再検証"></a>
## Replay callback records after restoring the CLAP gain

The reopened project and CLAP state anchor the playback records for 256 and 1024 frames. Replay checks the position, effect output PCM and period of each callback, and records these separately from allocation and I/O observations.

<a id="インストール済みclapの復元結果を受入試験へ追加"></a>
## Add installed CLAP state restoration to the acceptance check

The verifier reads the effect ID, enabled state and state bytes from the saved and reopened REAPER projects. Both exports matched the native gain recomputed from the dry WAV, the external WAV and the gap. The native result is recorded separately from the retained render.

<a id="2クリップの受信プロジェクトをネイティブdawで再読込"></a>
## Reopen the two-clip receiving project in native DAWs

Transit imported the DAWproject directly and verified move and Undo for the external WAV. REAPER received the WAVs and placement from the same package. Both hosts saved and reopened native projects with the original placement and silence between clips.

<a id="代替レンダーと外部wavを一つの受信プロジェクトに配置"></a>
## Place a fallback render and an external WAV in one receiving project

The example places the fallback WAV and the cropped external WAV on separate DAWproject tracks. When a receiver's render differs within either clip or the silent gap, the checker reports the first differing frame. The original OSTFP retains the settings and editable data.

<a id="ostfp受信例で複数の許可済み外部素材を照合"></a>
## Check multiple authorized external assets in the OSTFP receiver

The receiver accepts external WAV and preset files by their Manifest IDs. The report lists hash-verified assets separately from unresolved Production resource bindings. It rejects supplied files that differ from their declared hashes before exporting the fallback WAV.

<a id="代替レンダーの対象範囲外にある外部wavを区別"></a>
## Distinguish external WAVs outside the fallback render interval

An optional WAV on another track outside the covered interval can be missing. The receiver reports its location and verifies the fallback WAV. A required external WAV or an additional audio region that starts within the interval blocks the reference assessment.

<a id="ostfpの代替レンダーをファイル出力前に検査"></a>
## Check the OSTFP fallback render before exporting a file

The receiving example checks the fallback WAV's frame range and digest while preserving the source OSTFP and plug-in settings. When an optional external preset is missing, the report shows its manifest location and keeps the verified WAV eligible. The receiver refuses a missing required preset or a supplied preset with the wrong digest.

<a id="javascriptのostfp受信例で連続サイドチェインの記録を照合"></a>
## Recheck sustained sidechain evidence in the JavaScript OSTFP receiver

The JavaScript receiving example opens the OSTFP and replays its sustained sidechain evidence using the shared Python verifier. Node.js applies the receiving policy and checks the source archive identity.

<a id="ostfpを開くときに連続サイドチェインの記録を照合"></a>
## Checked sustained sidechain evidence when opening OSTFP

The receiving example now checks the sustained sidechain captures against their original OSTFP. The receiver can require PCM and callback-period replay, or require zero recorded activity as well. The Transit recording satisfied the first policy and blocked real-time operation under the second. Read and offline assessments were preserved.

<a id="連続サイドチェイン試験をsdk受入マトリクスに追加"></a>
## Added sustained sidechain acceptance to the SDK adoption matrix

The 96,000-frame PCM and period comparison now has a separate zero-resource-increment check. The recorded Transit refusal caused by other I/O counter increments is retained and can be rechecked even when PCM and timing pass.

<a id="サイドチェインを96000フレーム連続で検証"></a>
## Verified a 96,000-frame continuous sidechain run

REAPER and Transit processed 32 consecutive copies of the same 48 kHz fixture while retaining compressor state. All 869 callbacks met their periods, and both PCM streams matched their references. Transit recorded four other I/O increments during the processing windows and failed the zero-increment requirement. These process counts do not identify the thread or determine whether the operation blocked.

<a id="サイドチェインのqpc区間を外部イベントと照合"></a>
## Correlated sidechain QPC windows with external events

The checker matches wait and file I/O events to callback windows on the same process and thread. It rejects incomplete coverage, lost events and missing positive controls. Synthetic test events over the measured windows from two DAWs verified correlation when the callback thread changes. Collecting an actual external trace still needs profiling permission.

<a id="サイドチェインのコールバックにqpc時刻とスレッドidを記録"></a>
## Recorded QPC intervals and thread IDs for sidechain callbacks

The Windows sidechain capture now records QPC start and end times, process ID and callback thread ID. Each interval is checked against its callback's project frame and block size. Windows Performance Recorder could not start under the current profiling permissions, so the external wait check remains pending.

<a id="サイドチェインのリソース観測をプラグイン処理全体に拡大"></a>
## Extended sidechain resource observation to the full plug-in processing window

REAPER and Transit ran the same Debug CLAP module again. Counters covered the sidechain gain calculation and sample taps. All 29 callbacks at 48 kHz met their periods. Both PCM captures matched their references. The windows showed zero Debug CRT allocations and frees and zero process I/O counter increments. Blocking waits still need separate measurement.

<a id="2つのdawでサイドチェインのコールバック全体を計測"></a>
## Measured the sidechain plug-in callback in two DAWs

REAPER and Transit ran the same CLAP module. The timed callback included sidechain gain, DSP and the in-memory taps. All 22 callbacks of 144 frames and seven of 480 frames met their periods, and each 3,000-frame PCM capture matched its host-specific reference. Calibrated counters detected no CRT allocations, frees or process I/O increments during the DSP spans.

<a id="dspのホスト間比較とレート間比較を受入マトリクスへ追加"></a>
## Added DSP host and sample-rate comparisons to the SDK adoption matrix

The matrix can now run separate checks for two hosts at the same rate and captures at different rates. It retains each pair's source WAVs, callback traces, PCM and receipts. After relocation, it can rerun the comparisons without launching either host or plug-in.

<a id="2つのdawで441-khzの挿入点pcmを照合"></a>
## Compared insertion-point PCM in two DAWs at 44.1 kHz

The basic graph ran at 44.1 kHz in REAPER Dummy Audio. Its 256- and 1,024-frame callbacks matched 96,000 stereo frames byte for byte against Transit's 441-frame run. All callbacks in the three captures met their periods. The new comparison command rejects a duplicate recorded host or mismatched rates. The evidence bundle includes the 44.1 and 48 kHz records.

<a id="共通dspグラフの441-khzと48-khzの実測を照合"></a>
## Compared basic DSP graph measurements at 44.1 and 48 kHz

Transit 0.7.6 ran the basic graph with the same input samples at 44.1 kHz, then we checked it against the retained 48 kHz capture. The 96,000 aligned stereo frames matched byte for byte. All 320 callbacks of 441 frames and 274 callbacks of 480 frames met their periods. A comparison command and refusal tests cover changed input and module bytes. The measurements cover the insertion point in one host.

<a id="改訂照合の参照試験をsdk受入マトリクスへ追加"></a>
## Added the guarded Apply reference test to the SDK adoption matrix

The SDK adoption matrix now includes the guarded Apply reference test. The published Python SDK 1.0.0 wheel, two-note OSTFP, reference host, Tool and test were bundled and run offline outside the repository. Three tests passed. The relocated matrix verified 47 files including the test log. The second DAW's native edit path needs separate verification.

<a id="参照ホストで競合する確定を検証"></a>
## Tested conflicting Apply requests in the reference host

The SQLite reference host races two connections after both read one revision and stage their candidates. Only one Apply succeeds and adds an Undo entry. The other is refused as stale. Capability negotiation with a separate standard-I/O Tool, wrong-candidate refusal, Undo, Redo and reopen all passed. The host used the published Python SDK 1.0.0. The second DAW's native edit path remains unverified.

<a id="改訂照合付きostfp編集の受入記録を再検証"></a>
## Replayed the guarded OSTFP editing acceptance capture

Python SDK 1.0.0 reproduced the guarded preview, the refusal after capability withdrawal and the refusal before Tool launch on a host without the guard. Hashes bind the original and candidate OSTFPs, selection, revision and Tool conversation. The offline ZIP replay passed in isolation. The relocated matrix verified 63 files, five altered inputs were rejected and 52 tests passed. This replay covers preview and Apply preflight. Guarded commit and Undo in a second native host remain unverified.

<a id="ネイティブ改訂を照合できるdawに確定を限定"></a>
## Require native revision comparison for guarded commits

The draft embedded OSTFP preview has an option to require revision comparison inside native Apply. If the host lacks the capability, the adapter identifies the Tool and missing feature before launch. Apply also checks the requirement retained in the preview. The REAPER guarded commit was exercised, and the Transit public-command path rejected the operation without changing the project. [Acceptance procedure](SDK_ADOPTION.md#require-a-revision-check-inside-native-apply)

<a id="2編集者の記録を受入マトリクスに追加"></a>
## Retain the two-editor capture in the adoption matrix

The adoption matrix now retains the capture of two Tools proposing changes from the same revision and the original DAW executable hash. Relocated evidence verified the refused operations, the Undo and Redo heads and the project read from a fresh DAW process. The matrix records the capture DAW and the replay environment separately. [Acceptance procedure](SDK_ADOPTION.md#verify-two-editors-working-from-the-same-revision)

<a id="2つのtoolの同一改訂からの編集と権限を検証"></a>
## Verify edits from two Tools on the same revision and their permissions

In REAPER, a VST3 Tool and a separate JavaScript Tool read the same revision and proposed different velocity values. The JavaScript proposal for 75 committed first, and the VST3 proposal for 90 was refused as stale. From the refreshed value of 75, the new proposal changed the value to 65. Undo restored 75, and Redo and reopen restored 65. The adapter refused attempts to edit through a read-only channel, to use another subscription ID and to modify an out-of-scope note. [Acceptance procedure](SDK_ADOPTION.md#verify-two-editors-working-from-the-same-revision)

<a id="実dawでプレビュー後の編集競合と監視通知を検証"></a>
## Verify native edit conflicts and observer notices after preview

After a Tool prepared a velocity change from 100 to 90, REAPER saved a separate edit to 75. The native transaction refused the older revision, preserving the saved OSTFP and the Undo and Redo heads. A fresh proposal changed 75 to 65. Undo returned to 75, and Redo and reopening in a fresh process restored 65. An independent JavaScript observer received only pitch and rejected the late reply and a notice for the subscription retired on reopen. [Acceptance procedure](SDK_ADOPTION.md#replay-a-native-edit-made-after-a-tool-preview)

<a id="実dawのundoと保存をostf-toolsの変更通知に接続"></a>
## Publish OSTF Tools notices from native DAW Undo and save

On Windows x64, REAPER 7.86 applied a VST3 Tool velocity proposal to a native MIDI note and the OSTFP embedded in the project. One Undo restored both and Redo restored the edit. The pitch-only observer received notices. The test rejected replies for the former scope and edits from a subscription retired by project reopen. SDK 1.0.0 verified 11 sync stages and seven OSTFP exports. [Acceptance procedure](SDK_ADOPTION.md#publish-project-sync-from-native-daw-transactions)

<a id="2つ目のdawでvst3音源切替と保存後の復元を検証"></a>
## Verify VST3 switching and saved state in a second DAW

On Windows x64, REAPER 7.86 detected the same VST3. At 48 kHz, it switched sources during playback and restored playback in a fresh process at measured callback sizes of 144 and 1,024 frames. The four master captures matched the reference sources within one PCM24 code. The acceptance ZIP replay rejects merged stereo inputs and damaged saved VST3 controller state. [Acceptance procedure](SDK_ADOPTION.md#check-the-same-source-selection-through-vst3)

<a id="実dawでvst3音源切替とプロジェクトの再読込を検証"></a>
## Verify VST3 source switching and project reopening in a DAW

On Windows x64, Transit 0.7.6 loaded the selector from VST3 scanner results. Playback on a silent 48 kHz device switched sources when the state matched and kept the retained WAV on mismatch. A fresh process reopened the saved project and played the instrument from the first audible block without issuing another switch. The four master captures matched the independent references within one PCM24 code. A MiniFuse 4 run also switched at a 480-frame callback boundary. All 55,232 frames of the WASAPI process loopback matched the master exactly. [Acceptance procedure](SDK_ADOPTION.md#check-the-same-source-selection-through-vst3)

<a id="vst3参照ホストでclapと同じ音源切替規則を検証"></a>
## Verify the CLAP source-selection rule in an independent VST3 host

We moved source selection into common code and exercised the VST3 stereo main and auxiliary inputs. The independent reference host verified deferred mid-block switches and selector state restoration at 44.1 and 48 kHz with 13- and 257-frame blocks. The physical REAPER VST3 test remains pending because plug-in scanning did not complete. [Acceptance procedure](SDK_ADOPTION.md#check-the-same-source-selection-through-vst3)

<a id="reaperの2つのブロックサイズの受入記録をzipで配布可能に"></a>
## Bundle both REAPER block sizes in the acceptance ZIP

The acceptance ZIP adds the REAPER switch records alongside the Transit captures. A fresh environment outside the checkout used the bundled SDK 1.0.0 to verify 140 files and both hosts' results. Opening the four extracted REAPER projects verified all 75 audio items in each save and the selector value before and after the switch. [Acceptance procedure](SDK_ADOPTION.md#replay-a-second-daw-at-two-callback-sizes)

<a id="reaperでも実測144と1024フレームで音源切替を確認"></a>
## Verify source switching in REAPER at 144 and 1,024 frames

We verified the same CLAP selector through WASAPI in REAPER 7.86 at two measured block sizes. The approved instrument state was read back after the seek before switching from the audible retained WAV. The master stayed within one PCM24 code of the reference in both runs. Windows profiling permissions prevented starting the kernel trace. [Acceptance procedure](SDK_ADOPTION.md#replay-a-second-daw-at-two-callback-sizes)

<a id="音源切替のコールバックでメモリー確保とioを計測"></a>
## Measure allocation and I/O during source selection

The CLAP source selector and reference host used the same MSVC Debug CRT. Across 1,152 callbacks at client rates of 44.1, 48 and 96 kHz, the measured allocation, release and process I/O counters remained at zero. The sample comparison also confirmed that a mid-block change takes effect on the next block. Six render wakes with zero padding were recorded as a separate timing observation. [Acceptance procedure](SDK_ADOPTION.md#audit-source-selection-inside-the-reference-callback)

<a id="実機の切替をパケット時刻と出力音量で検証"></a>
## Verify the device switch against packet clocks and output level

On the MiniFuse 4, event-driven WASAPI with a fixed observation window captured 55,232 frames including the switch. The process loopback matched the master in both runs. At the measured playback level, the shared endpoint PCM matched within a maximum absolute error of 2.4 × 10⁻¹⁰. The 384-frame device clock step preceded the comparison window. The hardware delivered 480-frame blocks. Continuous playback at a different hardware block size remains to be verified. [Acceptance procedure](SDK_ADOPTION.md#check-the-switch-on-a-windows-audio-device)

<a id="transitの切替記録を受入zipから再検証"></a>
## Replay Transit source changes from the acceptance ZIP

The bundle includes source changes during an active note, a switch after reopening and the state-mismatch case, along with project saves, audio and the replay scripts. A fresh virtual environment outside the checkout installed the bundled SDK 1.0.0 and verified 117 file hashes and the case results. Two ZIP builds were byte-identical. [Acceptance procedure](SDK_ADOPTION.md#switch-audible-sources-at-a-callback-boundary)

<a id="transitで発音中に音声ブロック単位で再生元を切替"></a>
## Switch between active sources at an audio block boundary in Transit

A single stereo selector switched between the retained WAV and the preloaded instrument. Exact readback after a seek switched at an audio block boundary while both input sources were active, both on first playback and after reopening. A mismatch kept the WAV. All three master captures matched their references within one PCM24 code. [Acceptance procedure](SDK_ADOPTION.md#switch-audible-sources-at-a-callback-boundary)

<a id="transitでシーク後に音源を照合して再生元を切替"></a>
## Verify source selection after a seek in Transit

We saved and read back the instrument state while playback continued after a seek. When it matched the approved state, we switched to the instrument before the next cue. When it differed, we kept the retained WAV. Both master signals matched their expected mixes within one PCM24 code. A separate test found that the preset-load response differed from the actual readback. The next checks are applying state during playback and switching at an audio block boundary. [Acceptance procedure](SDK_ADOPTION.md#select-a-preloaded-instrument-after-a-seek)

<a id="transitで保持音声を流したままシーク"></a>
## Seek while playing retained audio in Transit

We measured the master output through the bus and the pre- and post-fader sends in Transit 0.7.6 on Windows x64. On first playback and after reopening, it jumped from frame 20480 to 61440 and all playing stereo blocks stayed within one PCM24 code of the expected result. We also replayed from another folder and verified refusal of a saved session with a changed send tap. The next check is whether the host can revalidate the instrument and switch playback sources after the seek. [Acceptance procedure](SDK_ADOPTION.md#replay-a-retained-mix-across-a-seek-in-transit)

<a id="javascriptとpythonで同じ復元通知を照合"></a>
## JavaScript and Python agree on the same restore receipts

Added an independent JavaScript reference implementation. Both implementations agreed on the source and diagnostics for measured seek and rejected-ticket cases. The acceptance ZIP includes the JavaScript replay. [Acceptance procedure](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="シークの実測を持ち運べる受入試験に同梱"></a>
## Measured seeks are included in the portable acceptance bundle

The REAPER project copies use relative media paths and omit local render destinations. The package records both sets of project hashes and rechecks seek positions and master output using only the ZIP. [Acceptance procedure](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="実際のシークで復元通知を無効化"></a>
## An actual seek invalidates earlier restore readiness

A forward seek during REAPER playback produced the same discontinuity at the master and the lead gate. Readiness published before the seek kept the retained audio selected. A fresh state readback after the seek enabled the instrument at the next boundary. [Acceptance procedure](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="古い再生世代と別の再生経路の通知を拒否"></a>
## Reject readiness from an old transport generation or another route

Added a common binding for restore readiness that identifies the project, sources, and playback boundary. Both an old generation ticket and a ticket for another route left the retained audio playing in the REAPER measurement. [Acceptance procedure](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="再生中の音源復元を受けて切替を確定"></a>
## Confirm the source change after an instrument restores during playback

REAPER restored the instrument while playback continued. The source changed at the next boundary when state readback matched. In the late control, the retained audio and the other track kept playing. [Acceptance procedure](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="daw自身のミキサーでフリーズ音声の切替を実測"></a>
## Frozen audio switching measured at the DAW's own mixer

REAPER placed the retained audio and restored lead instrument on separate tracks. The scheduled playback was checked at the master after the original bus and sends, on the initial run, after reopening, and with the instrument withheld. [Acceptance procedure](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="フリーズ復元の受入試験を単独で再実行可能に"></a>
## Frozen restore acceptance can be replayed independently

The ZIP contains offline save and reopen captures, live switching captures, a failure case and the released SDK wheel. The saved results can be replayed in a Python environment detached from the repository. [Acceptance procedure](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="リード音源の切替中ももう一方のトラックを再生"></a>
## The other track keeps playing while the lead instrument changes

Two approved audio stems and the saved state were prepared from the same frozen OSTFP. The live callback rejected an old lead state and continued the other track. The test compared the CLAP fixture output in both DAWs, including the restored instrument. [Acceptance procedure](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="別のdawでも切替後のバスとセンドを再現"></a>
## A second DAW reproduces the bus and sends after fallback

Transit showed a state readback mismatch and selected the approved WAVs from the same OSTFP. Both DAWs' routes were checked after saving and reopening, and their renders were compared with the bus and sends included. [Acceptance procedure](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="保持音声への切替後もバスとセンドを再現"></a>
## Bus and sends survive the retained-audio switch

After the instrument refused to restore its state, two reviewed WAVs were assigned to their original channels. REAPER saved and reopened the pre-fader and post-fader sends. The check compared the saved routes and rendered audio. [Acceptance procedure](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="別のdawでネイティブ設定の復元拒否と切替を確認"></a>
## Verify native state refusal and fallback in a second DAW

Measured that REAPER refused the incompatible saved state and accepted the compatible control. The project using the reviewed WAVs was saved and reopened in a fresh process, and its audio was compared with the earlier Transit capture. [Acceptance procedure](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="凍結トラックの4つの切替経路を移動先で再検証"></a>
## Explicit selection, restore refusal, state readback mismatch and audition mismatch can now be replayed in the same format. The checker rebuilds the selection from the original OSTFP and matches the imported media and PCM before and after reopening.

Replay the four frozen-track routes from a relocated directory [Acceptance procedure](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="設定が一致しても音が異なる場合の切替を検証"></a>
## Verify fallback when matching state produces different audio

The saved state bytes matched, so the audition PCM was checked separately. The plan records the first frame and channel that exceed tolerance and selects the reviewed WAV while preserving the original state. [Acceptance procedure](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="dawの設定復元を応答と実際の出力で照合"></a>
## Compare DAW restore acknowledgements with actual output

Submitted the same state to instrument builds with different compatibility and captured the DAW response, saved state and audio separately. When actual readback differs, the receiver can preserve both hashes and select the reviewed WAV. [Acceptance procedure](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="音源が設定を復元できないときに保持レンダーへ切替"></a>
## Select the retained render when the instrument refuses state restoration

The receiver binds a reported restore refusal to the OSTFP, the review, the scan, the target channel and the original state hash. A matching refusal selects the approved WAV and keeps the original state in the OSTFP. [Acceptance procedure](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="検出済みの音源でも保持レンダーを選択可能に"></a>
## Select retained renders with a detected instrument

The frozen-track receiver can explicitly select the reviewed WAV for a particular channel. It records the discovery result and the asset ID and digest of the saved state, and preserves the original OSTFP. [Acceptance procedure](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="sdk配布物と反復tuningの受入試験をまとめる"></a>
## Bundle the SDK distribution with the repeated Tuning acceptance example

The two hosts' save and reopen captures, direct CLAP capture, replay scripts and published Python wheel can be collected in a single ZIP. The packager checks the wheel against the release hash and replays the captures offline before writing the ZIP. [Instructions](SDK_ADOPTION.md#verify-addressed-tuning-against-the-clap-transport)

<a id="反復のtuningを2つのdawで保存再読込"></a>
## Save and reopen repeated Tuning in two DAWs

Saved the repeated performance as reference adapter state in two DAWs. Rechecked the reopened state and VST3 events, the second Visit's Tuning target, and the PCM difference from direct CLAP delivery. [Reproduction steps](SDK_ADOPTION.md#verify-addressed-tuning-against-the-clap-transport)

<a id="反復位置に基づくclapのtuningを検証"></a>
## Verify CLAP Tuning at repeated performance positions

Played a two-note phrase with a tempo change twice and assigned a separate note ID to each Visit occurrence. The CLAP trace verified the playback positions and Tuning targets. A second-Visit change aimed at the first Visit's note ID was refused. [Reproduction steps](SDK_ADOPTION.md#verify-addressed-tuning-against-the-clap-transport)

<a id="インストラメントの照会で保存と音程配信を個別に確認"></a>
## Check saved bend data and instrument delivery independently

The instrument query now covers channel bend after reopen, saved event readback and addressed delivery. When saving succeeds but Note Off positions change and Tuning is missing, the result includes the frames used in the comparison. [Query instructions](SDK_ADOPTION.md#query-instrument-evidence-by-operation)

<a id="clapのtuningをホストの再生位置で照合"></a>
## Check CLAP Tuning at the host's playback positions

Added a verifier for raw CLAP traces and Score-derived notes and pitches. It binds host note IDs at Note On and checks positions, targets, semitone values, note ends and PCM. [Acceptance procedure](SDK_ADOPTION.md#verify-addressed-tuning-against-the-clap-transport)

<a id="保存と配信の差を受入マトリクスで再検証"></a>
## Replay the preservation and delivery contrast in the acceptance matrix

The original MIDI, saved projects, traces and audio can now be rechecked from a relocated directory. The record separates the data preserved at save time from the capabilities lost during playback. [Acceptance procedure](SDK_ADOPTION.md#check-for-pitch-expression-loss-between-saving-and-playback)

<a id="独立dawで保存とclap配信の差を確認"></a>
## Compare preservation and CLAP delivery in an independent DAW

Transit saved the MIDI data and reopened it in a fresh process. The two channels and three bends were preserved in the project. At the plug-in input, the channels collapsed and note-off timing changed. The native CLAP route delivered paired note IDs without Tuning. [Acceptance procedure](SDK_ADOPTION.md#check-for-pitch-expression-loss-between-saving-and-playback)

<a id="dawのpitch-bend採取記録を受入マトリクスに統合"></a>
## Add the DAW Pitch Bend capture to the acceptance matrix

The saved project, MIDI positions before and after reopen, CLAP traces and audio are retained for verification from another folder without starting the DAW. [Acceptance procedure](SDK_ADOPTION.md#reopen-a-host-authored-midi-clip-and-check-clap-channel-bend)

<a id="dawで編集したpitch-bendを保存しclapで再生"></a>
## Save DAW-authored Pitch Bend and play it through CLAP

Two notes with the same pitch were placed on separate MIDI channels in REAPER. Pitch Bend was applied to one note. After opening the project in a fresh process, the captured CLAP events matched the saved positions. All 10000 frames of audio were byte-identical across reopening. Host-authored native CLAP Tuning still needs separate measurement. [Acceptance procedure](SDK_ADOPTION.md#reopen-a-host-authored-midi-clip-and-check-clap-channel-bend)

<a id="同じostfからclapとvst3のノート表現を照合"></a>
## The same Score-derived schedule was processed as native CLAP note expression. Two block partitions produced byte-identical PCM and both notes returned independent NOTE_END notifications. The output matched both retained VST3 routes within tolerance, and one byte for byte. The adoption matrix can replay the comparison.

Compare CLAP and VST3 note expression from the same OSTF Score [Acceptance procedure](SDK_ADOPTION.md#compare-direct-clap-tuning-with-the-saved-vst3-captures)
