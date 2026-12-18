<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-022.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-022.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-022.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-022.md)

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

[All entries](PROGRESS.md) · 2101–2200

<a id="進捗アーカイブ014の全100件を4言語の索引に掲載"></a>
## List all 100 archive 014 entries in the four language indexes

Records 1390–1400 on VST3 proposals, save contention after Undo and Redo, and Windows VST3 notice replay were translated. All 100 archive 014 entries were added to the four indexes. Next was archive 021 from record 2025. Formal release remained on hold.

<a id="進捗アーカイブ014のvst3通知と再接続を4言語化"></a>
## Review archive 014 VST3 notices and reconnect

Records 1380–1389 on VST3 notice routing, out-of-order revisions, read scope changes and edit proposals before and after reconnect entered the four-language translation catalog. Formal release remained on hold.

<a id="進捗アーカイブ014の保存引き継ぎと再試行を4言語化"></a>
## Review archive 014 save handoff and retry

Records 1370–1379 on OSTFP handoff between JavaScript and Python, confirming saves after a coordinator stops, retrying retained ZIPs and checking VST3 Tool views entered the four-language translation catalog. Formal release remained on hold.

<a id="進捗アーカイブ014の外部再読込と保存競合の復旧を4言語化"></a>
## Review archive 014 external reload and save conflict recovery

Records 1361–1369 on OSTFP reload, lost save reply lookup, protecting unsaved edits and explicit discard and reload after conflicts entered the four-language translation catalog. Formal release remained on hold.

<a id="進捗アーカイブ014のvst3同期とostfp保存undoを4言語化"></a>
## Review archive 014 VST3 sync and OSTFP save and Undo

Records 1352–1360 on save lookup, VST3 subscription replacement, and save, Undo and sync with Core and audio OSTFP entered the four-language translation catalog. Formal release remained on hold.

<a id="進捗アーカイブ014の認証付き復帰とsqliteの保存確認を4言語化"></a>
## Review archive 014 authenticated recovery and SQLite save verification

Records 1344–1351 on generation job recovery and cancellation over authenticated HTTP, cross-process shared sessions and SQLite save contention and receipts entered the four-language translation catalog. Formal release remained on hold.

<a id="進捗アーカイブ014のdaw図解と生成依頼の復帰を4言語化"></a>
## Review archive 014 DAW diagrams and generation request recovery

Records 1336–1343 on DAW extension diagrams, AI connections, Generation Exchange recovery and API indexes entered the four-language translation catalog. Formal release remained on hold.

<a id="閲覧版検査で不足するアーカイブの範囲を表示"></a>
## Report incomplete archive ranges in reader verification

Reader verification now compares each archive’s entry count and index range. Records 1332–1335 on DAW extensions, read and sync, and shared sessions entered the four-language translation catalog. Formal release remained on hold.

<a id="進捗アーカイブ022を完成させ4言語の索引に掲載"></a>
## Complete archive 022 and list it in four language indexes

The final records after 2180 were translated and the four archive pages and indexes were generated. Formal release remained on hold.

<a id="進捗アーカイブ022の生成保存済みオートメーションを4言語化"></a>
## Review archive 022 generation and saved automation

At `develop` `12a77e3c`. Records 2171–2180 cover first-order high-pass, 3/4 and 6/8 generation, saved automation, recovery from save contention and multi-device reload. The first 80 entries rendered in four languages. Checks covered 320 headings, 188 local links, 112 anchors, 252 matching external URLs, code and numbers. External URL availability was unverified. Missing segments fell from 117 to 60. Record 2181 was next. Formal release remained on hold.

<a id="進捗アーカイブ022のauv3clap保存証跡とdspの記録を4言語化"></a>
## Review archive 022 AUv3 and CLAP save evidence and DSP

At `develop` `f03e2bad`. Records 2181–2170 cover evidence for saving AUv3 and CLAP in one OSTFP, restarting and undoing, Portable DSP FIR, limiter and instruments and offline generation. The first 70 entries rendered in four languages. Checks covered 280 headings, 184 local links, 112 anchors, 252 matching external URLs, code and numbers. External URL availability was unverified. Missing segments fell from 186 to 117. Record 2171 was next. Formal release remained on hold.

<a id="進捗アーカイブ022のpcm24試聴と混在プラグイン検証を4言語化"></a>
## Review archive 022 PCM24 audition and mixed plug-ins

At `develop` `ff0269f2`. Records 2151–2192 cover PCM24 reversal, polarity and DC correction, CLI and MCP chaining, audition of OSTFP with production routing, and reference edits, Undo and saves across VST3, CLAP and AUv3. The first 60 entries rendered in four languages. Checks covered 240 headings, 176 local links, 108 anchors, 244 matching external URLs, code and numbers. External URL availability was unverified. Missing segments fell from 315 to 186. Record 2181 was next. Formal release remained on hold.

<a id="進捗アーカイブ022の共通応答とwavコンテナの検証を4言語化"></a>
## Review archive 022 shared replies and WAV containers

At `develop` `f14d8d58`. Records 2141–2150 cover Python and JavaScript shared reply definitions and gain, fade, normalization, trim, channel processing, append and silence for 24 valid bits in 32-bit WAV containers. The first 50 entries rendered in four languages. Checks covered 200 headings, 144 local links, 84 anchors, 204 matching external URLs, code and numbers. External URL availability was unverified. Missing segments fell from 459 to 315. Record 2151 was next. Formal release remained on hold.

<a id="進捗アーカイブ022のpcm24処理とostf-tools応答検証を4言語化"></a>
## Review archive 022 PCM24 processing and OSTF Tools reply validation

At `develop` `b525afd8`. Records 2131–2140 cover PCM24 FIR, saturation, compressor and peak limiter, instrument rendering and measurement, and OSTF Tools catalog, immediate-edit and Undo validation. The first 40 entries rendered in four languages. Checks covered 160 headings, 104 local links, 52 anchors, 168 matching external URLs, code and numbers. External URL availability was unverified. Missing segments fell from 585 to 459. Record 2141 was next. Formal release remained on hold.

<a id="進捗アーカイブ022の旧c-abi互換性とpcm24ディレイを4言語化"></a>
## Review archive 022 older C ABI compatibility and PCM24 delay

At `develop` `a1b5d26a`. Records 2121–2130 cover older C ABI capabilities, source ZIP builds, installed C, C++ and Python consumers, public exports and PCM24 fixed delay. Four-language rendering of the first 30 checked 120 headings, 64 local links, 24 anchors, 132 matching external URLs, code and main version numbers. External URL availability was unverified. Missing segments fell from 687 to 585. Record 2131 was next. Formal release remained on hold.

<a id="進捗アーカイブ022の権限取り消しとwav処理を4言語化"></a>
## Review archive 022 permission revocation and WAV processing

At `develop` `0fdc95da`. Records 2111–2120 cover MCP permission revocation during approval and after SQLite Undo preparation, OSTFP save, MusicXML evidence and standalone Portable DSP WAV processing. Four-language rendering of the first 20 checked 80 headings, 48 local links, 16 anchors, 72 matching external URLs, code and main numbers. External URL availability was unverified. Missing segments fell from 786 to 687. Record 2121 was next. Formal release remained on hold.

<a id="進捗アーカイブ022の試聴とプラグイン権限を4言語化"></a>
## Review archive 022 audition and plug-in permissions

At `develop` `5c5eca08`. Records 2101–2110 cover composition track and drum slot selection, CLI and MCP audition, VST3 sync evidence and VST3, CLAP and AUv3 read-only permissions. Links between archives now keep the reader’s language. Checks covered 40 headings, 20 local links, 12 anchors and 16 cross-archive targets. The 32 external URLs matched the source; availability was unverified. Missing archive 022 segments fell from 882 to 786. Bulk regeneration of 001–021 reported 1371 missing catalog segments. Record 2111 was next. Formal release remained on hold.

<a id="進捗アーカイブ019の全100件を4言語の索引に掲載"></a>
## List all 100 archive 019 entries in four language indexes

At `develop` `be5f7305`. Records 1891–1900 on PCM24 silence, joining, channel split and recombination, gain, normalization, fades, trimming, downmix, polarity and DC removal were translated. All 100 entries and four indexes were generated with zero missing translations. Checks covered 400 headings, 448 local links, 384 anchors, code and selected numbers. The full reader check covered 588 pages and reported eight failures from missing archive 022 and its index rows. Next was 022 from record 2101, with 882 missing segments. Formal release remained on hold.

<a id="進捗アーカイブ019のカタログ同期とpcm24対応を4言語化"></a>
## Review archive 019 catalog synchronization and PCM24

At `develop` `4bedede1`. Records 1881–1890 cover device catalog revisions, authorized deltas and retry, rejection after disconnect and pending-notification retrieval, WAV crest factor and PCM24 analysis, extraction and reversal. The first 90 entries rendered in four languages with 360 headings, 368 local links, 344 anchors, code and measured values checked. Missing archive 019 segments fell from 177 to 90. Record 1891 was next. Archive 022 and the full reader check remained open. Formal release remained on hold.

<a id="進捗アーカイブ019のパラメーター再照会と68拍子を4言語化"></a>
## Review archive 019 parameter rescans and 6/8 meter

At `develop` `17b1d83e`. Records 1871–1880 cover identifying gain targets, Apply and Undo on catalog changes, 6/8 and Provider meter, CLAP rescans and VST3 parameter renames. The first 80 entries rendered in four languages with 320 headings, 328 local links, 304 anchors, code and version strings checked. Missing archive 019 segments fell from 249 to 177. Record 1881 was next. Archive 022 and the full reader check remained open. Formal release remained on hold.

<a id="進捗アーカイブ019の複数デバイス保存と再読込を4言語化"></a>
## Review archive 019 multi-device save and reload

At `develop` `5f48245a`. Ten records (1861–1870) entered the catalog. They cover shared OSTFP destinations for VST3 and CLAP, identification of instances of the same product, reloading and rolling back external saves, CLAP note-volume measurements, 6/8 generation and gain discovery by semantic ID. Four-language rendering of 70 entries checked 280 headings, 288 local links, 276 document anchors, identifiers, numbers and code. Missing archive 019 segments fell from 330 to 249. Record 1871 was next. Formal release remained on hold.

<a id="進捗アーカイブ019の点の挿入削除と複数デバイス同期を4言語化"></a>
## Review archive 019 point insertion and removal and multi-device sync

At `develop` `9e3d5824`. Ten records (1851–1860) entered the catalog. They cover inserting and removing saved automation points and Undo, a reference host with both VST3 and CLAP, connection-scoped permissions and results, and publishing views after commit. Four-language rendering of 60 entries checked 240 headings, 244 local links, 240 document anchors, identifiers, numbers and code. Missing archive 019 segments fell from 423 to 330. Record 1861 was next. Formal release remained on hold.

<a id="進捗アーカイブ019の保存競合と応答消失からの復元を4言語化"></a>
## Review archive 019 recovery from save conflicts and lost replies

At `develop` `11fb2959`. Ten records (1841–1850) entered the catalog. They cover audio restoration after save conflicts, recovering Apply and Undo save replies, reopening and synchronizing native plug-ins, the typed proposal validation API and inserting saved automation points. Four-language rendering of 50 entries checked 200 headings, 204 local links, 200 document anchors, identifiers, numbers and code. Missing archive 019 segments fell from 492 to 423. Record 1851 was next. Formal release remained on hold.

<a id="進捗アーカイブ019の保存競合再送権限失効を4言語化"></a>
## Review archive 019 save conflicts, retries and permission revocation

At `develop` `5590623b`. Ten records (1831–1840) entered the catalog. They cover refreshing VST3 proposals after save conflicts or Undo, common numeric edits and precision-based rejection, applying concurrent retries once, per-connection permissions and saving and syncing committed state in OSTFP. Four-language rendering of 40 entries checked 160 headings, 164 local links, 160 document anchors, identifiers, numbers and code. Missing archive 019 segments fell from 579 to 492. Record 1841 was next. Formal release remained on hold.

<a id="進捗アーカイブ019の保存済みオートメーションとvst3-toolを4言語化"></a>
## Review archive 019 saved automation and the VST3 Tool

At `develop` `9880dc4d`. Ten records (1821–1830) entered the catalog. They cover playback of saved VST3 and CLAP lanes, block boundaries and seeking, edits and Undo during save contention and native VST3 Tool sync and proposals. Four-language rendering of 30 reviewed entries checked 120 headings, 124 local links and anchors, identifiers, numbers and code. Missing archive 019 segments fell from 687 to 579. Record 1831 was next. Formal release remained on hold.

<a id="進捗アーカイブ019のパラメーター型とブロック自動化を4言語化"></a>
## Review archive 019 parameter types and block automation

At `develop` `fce1b5c9`. Ten records (1811–1820) entered the catalog. They cover VST3 Project Sync transport, typed catalog and proposals, VST3 and CLAP Boolean and choice values, and CLAP block automation. Four-language rendering of 20 reviewed entries checked 80 headings, 84 local links and anchors, plus identifiers, numbers and code. Missing archive 019 segments fell from 804 to 687. Record 1821 was next. Formal release remained on hold.

<a id="進捗アーカイブ019のプラグイン状態とproject-syncを4言語化"></a>
## Review archive 019 plug-in state and Project Sync in four languages

At `develop` `3276bf29`. Ten records (1801–1810) entered the catalog. They cover OSTF Tools simulated parameters, VST3 and CLAP audio comparison, saving and restoring state in OSTFP, SQLite save contention and permission-scoped Project Sync views. Four-language rendering checked 40 headings and 44 local links and their anchors. Missing archive 019 segments fell from 912 to 804. Record 1811 was next. Formal release remained on hold.

<a id="進捗アーカイブ018の全100件を4言語で公開"></a>
## Publish all 100 archive 018 entries in four languages

At `develop` `11be9c1b`. Records 1781–1800 on per-note gain and frequency, harmonic minor, exact sample positions, CLAP Pitch Bend and 6/8 Harmony and Rhythm were translated. The 100 entries and four indexes were generated. Regeneration checks for 017 and 018 found zero missing translations. For 018, checks covered 400 headings, 432 local links, 328 anchors, 12 external links, language switching and identifiers. The full reader check reported 12 failures from missing archives 019 and 022 and their indexes. Next was archive 019 from record 1801. Formal release remained on hold. [Archive 018](PROGRESS-018.md)

<a id="進捗アーカイブ018の3パート編曲とノート別ゲインを4言語化"></a>
## Review archive 018 three-part arranging and per-note gain in four languages

At `develop` `6f69a834`. Ten records (1771–1780) entered the catalog. They cover 3/4 Phrase generation, saving to OSTFP and audition with drums, cross-SDK Biquad checks, a four-bar arrangement with audition and comparison figures, and per-note gain. The drum audition section gained a common link target in four languages. Checks on the 80 rendered entries covered 320 headings, 312 local links, 284 document anchors, 12 external links, commit IDs and versions. Missing archive 018 segments fell from 426 to 279. Record 1781 was next. Formal release remained on hold.

<a id="進捗アーカイブ018の一次ハイパスと34生成を4言語化"></a>
## Review archive 018 first-order high-pass and 3/4 generation in four languages

At `develop` `941c757e`. Ten records (1761–1770) entered the catalog. They cover Harmony audition in 3/4, first-order high-pass use and measurements in C++, C, Python, WAV and MCP, and fixed-3/4 Harmony Provider, Melody and Bass. The first 70 reviewed entries rendered in four languages. Checks covered 280 headings, 268 local links, 248 document anchors, 12 external links, commit IDs and versions. Missing archive 018 segments fell from 555 to 426. Record 1771 was next. Formal release remained on hold.

<a id="進捗アーカイブ018のtanh実測とharmonyの種子拍子を4言語化"></a>
## Review archive 018 tanh measurements and Harmony seed and meter

At `develop` `e37690e2`. Ten records (1751–1760) entered the catalog. They cover the measured tanh curve, WAV and MCP processing, the Harmony seed, generation positions and displayed bar numbers, and fixed 3/4 harmony. Links using Japanese headings did not reach the corresponding sections in other languages, so shared anchors were added to all four guides. The 60 reviewed entries rendered in four languages with 240 headings, 228 local links, 212 document anchors and 12 external links checked. Missing archive 018 segments fell from 699 to 555. Record 1761 was next. Formal release remained on hold. [Generation position and bar numbers](../../../MUSIC_GENERATION_ENGINE.md#generation-bar-numbering)

<a id="進捗アーカイブ018のハードクリップとtanhサチュレーションを4言語化"></a>
## Review archive 018 hard clipping and tanh saturation

At `develop` `aed1eb10`. Ten records (1741–1750) entered the catalog. They cover audition of a two-bar Phrase, MCP immediate-stop support by shared-library edition, hard clipping in C++, C, Python, WAV and MCP, and standalone C++ tanh saturation. The 50 reviewed entries rendered in four languages and checks covered 200 headings, 188 local links, 176 document anchors, 12 external links, commit IDs and versions. Missing archive 018 segments fell from 831 to 699. Record 1751 was next. Formal release remained on hold.

<a id="進捗アーカイブ018のwav合成2小節生成ノート即時停止を4言語化"></a>
## Review archive 018 WAV synthesis, two-bar generation and immediate note stop

At `develop` `97174507`. Ten records (1731–1740) entered the catalog. They cover WAV synthesis allocation and three-OS verification, two-bar Phrase generation, and immediate note stop in C++, C, Python and WAV. The 40 reviewed entries rendered in four languages with 160 headings, 148 local links, 136 document anchors, 12 external links, commit IDs and versions checked. Missing archive 018 segments fell from 975 to 831. Record 1741 was next. Formal release remained on hold.

<a id="進捗アーカイブ018のclap音源と単体zipの記録を4言語化"></a>
## Review archive 018 CLAP instruments and standalone ZIP in four languages

At `develop` `30d1e8da`. Ten records (1721–1730) entered the catalog. They cover multi-voice WAV output, CLAP instruments and measured processing time, audition across tempo changes, a standalone source ZIP and a plagal cadence. The 30 reviewed entries rendered in four languages with 120 headings, 120 local links, 108 document anchors, commit IDs and versions checked. Missing archive 018 segments fell from 1110 to 975. Record 1731 was next. Formal release remained on hold.

<a id="進捗アーカイブ018のディレイclap状態複数ボイスを4言語化"></a>
## Review archive 018 delay, CLAP state and multiple voices in four languages

At `develop` `62f2efce`. Ten records (1711–1720) entered the catalog. They cover mixing the instrument with delay, harmony generation in another process, saving and restoring CLAP instrument gain and using multiple voices from C++, C ABI and Python. The first 20 reviewed entries rendered in four languages, with 80 headings and links, link anchors, commit IDs and versions checked. Missing archive 018 segments fell from 1245 to 1110. Record 1721 was next. Formal release remained on hold.

<a id="進捗アーカイブ018の単音音源とclapの記録を4言語化"></a>
## Review archive 018 single-note instrument and CLAP in four languages

At `develop` `d007c04f`. Ten records (1701–1710) entered the translation catalog. They cover per-channel output of a single-note instrument, MIDI input in CLAP, use from C ABI, Python and MCP, applying Phrase to OSTFP and CLAP limiter handling of subnormal numbers. Four-language rendering checked 40 headings and links, their anchors, commit IDs and versions. Missing archive 018 segments fell from 1371 to 1245. Record 1711 was next. Formal release remained on hold.

<a id="進捗アーカイブ017の全100件を4言語で公開"></a>
## Publish all 100 archive 017 entries in four languages

At `develop` `804843cd`. Records 1681–1700 on lookahead limiting, melody, bass, rhythm and Phrase generation, and a standalone sine instrument were translated. All 100 entries and indexes were generated for four languages with zero missing translations. Checks covered 400 headings, 472 local links, 396 document anchors, 244 external links, language switching and SHA-256 values. Next was archive 018 from record 1701, with 1371 missing segments. Formal release remained on hold. [Archive 017](PROGRESS-017.md)

<a id="進捗アーカイブ017の独立コンプレッサーと和声生成を4言語化"></a>
## Review archive 017 standalone compression and harmony generation in four languages

At `develop` `366053c5`. Ten records (1671–1680) entered the translation catalog. They cover standalone compression through C ABI, Python and MCP, offline four-bar harmony, application to existing OSTFP and a C++ peak limiter. The 80 reviewed entries rendered in four languages and checks covered 320 headings, 348 local links, 316 document anchors, 240 external links and preserved SHA-256 values. Missing archive 017 segments fell from 354 to 228. Record 1681 was next. Formal release remained on hold.

<a id="進捗アーカイブ017のfirリミッター生成設計の記録を4言語化"></a>
## Review archive 017 FIR, limiter and generation design in four languages

At `develop` `c7599f96`. Eleven records (1660–1670) were added to the translation catalog. They cover FIR coefficients in OSTFP and WAV, stereo limiting and lookahead, a standalone compressor and offline generation design. The 70 reviewed entries rendered in four languages with 280 headings, 308 local link destinations and 216 preserved external links checked. Missing archive 017 segments fell from 480 to 354. Next was record 1671, with pages and indexes to be written once all 100 entries were ready. Formal release remained on hold.

<a id="auv3とclapの保存再起動undoの証跡を確認"></a>
## Check evidence for AUv3 and CLAP save, restart and Undo

At `develop` `ae85b84d`. The mixed-format macOS tests passed. Immediate edits and reopening an OSTFP in a new process both checked AUv3 mono PCM, CLAP stereo PCM, the saved destination IDs for both devices and Undo results. CI revalidated the evidence and GitHub Actions had the `macos-au-clap-checkpoint` artifact. Independent DAWs and AAX were unverified. Archive 017 had 480 translation segments to register for distribution CI. Next was continuing translation and verification at record 1660. Formal release remained on hold. [macOS verification results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47651632199/job/146088777144) · [Verification evidence](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47651632199/artifacts/15988616486)

<a id="auv3とclapを同じostfpへ保存する参照試験"></a>
## Reference test for saving AUv3 and CLAP in the same OSTFP

At `develop` `646248b5`. The macOS cross-process variant passed. CI gained a test that binds AUv3 and CLAP to distinct device IDs, saves both to one OSTFP, restores after restarting a process and checks Undo. It compares AUv3 mono and CLAP stereo audio separately and records saved device IDs, native state and the distribution test modules’ identities. Next were macOS save results and evidence. Ubuntu distribution validated independent packages before reporting missing four-language archives 017, 018, 019 and 022. Formal release remained on hold. [macOS cross-process test](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47651319551/job/146087796685) · [Ubuntu distribution test](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47651053669/job/146086954556)

<a id="別プロセスから異なる形式のプラグインを編集する"></a>
## Edit different plug-in formats from a separate process

At `develop` `cf995af7`. macOS AUv3 and CLAP were verified in one reference session. The mixed-format test then gained `--pipe`. Windows VST3 and CLAP negotiated common requests from another process and returned per-plug-in Apply and Undo results. The host checked actual PCM at approval and untargeted internal state, and verified both devices were restored when the client exited. The macOS cross-process variant joined CI. Next were that job and distribution CI. Formal release remained on hold. [AUv3 and CLAP in one session](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47651053669/job/146086954271)

<a id="異なるプラグイン形式を1つのセッションで編集してundoする"></a>
## Edit and undo across plug-in formats in one session

At `develop` `c944684a`. A reference-host test edits and undoes two plug-in formats in sequence. On Windows, VST3 and CLAP each matched all expected PCM at 25% gain and restored it after Undo, with the other device’s audio and state bytes unchanged. A retry returned the same result, with one approval per device for Apply and one for Undo. The corresponding macOS AUv3 and CLAP test joined `tools-au-clap-reference`. The preceding OSTFP audition passed CI on three OSes. Distribution tests failed on a stale API example line number and the references were regenerated. Next were mixed-format and distribution CI. Independent DAW checking and AAX connection requirements remained open. Formal release remained on hold. [Mixed-format test](../../../../examples/sdk/tools-editing/check_mixed_native_parameter.py) · [Previous CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47650300811)

<a id="制作ルーティング付きの生成フレーズをostfpに保存して試聴する"></a>
## Save a generated phrase with production routing to OSTFP and audition it

At `0bdd7cbf`. OSTFP audition passed Windows, macOS and Ubuntu CI. The JavaScript and Python phrase examples gained `--output-project`. On Windows both saved a 3/4 example with identical output, verified the declared Core hash, three routes to master and attachments, and rejected overwriting existing output. Auditioning bar 2 of the generated OSTFP to PCM24 through MCP matched WAV from the extracted standalone Core byte for byte, and project bytes stayed identical. The installed SDK check gained the save example and four-language guides were updated. Next were host CI and interoperability with an independent host or common client. Formal release remained on hold. [Compose and audition with routing](../../../MUSIC_GENERATION_ENGINE.md) · [OSTFP audition CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47649854000)

<a id="ostfpのcoreスコアを開いて同じフレーズを試聴する"></a>
## Open the Core score in OSTFP and audition the same phrase

At `d6bcf81e`. PCM24 audition passed Windows, macOS and Ubuntu CI. Direct rendering and MCP audition now read the Core score declared by the Manifest in OSTFP 2.0. Windows obtained the same note program from a project declaring `scores/reviewed.ostf` and from the standalone score. A Core hash mismatch was rejected before output. MCP produced byte-identical WAV for the same PCM24 phrase and preserved project bytes. Four-language guides were updated. Next were CI and checking OSTFP with companion documents. Formal release remained on hold. [Audition the composed phrase](../../../MUSIC_GENERATION_ENGINE.md#audition-four-composed-bars) · [PCM24 audition CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47649356171)

<a id="生成したフレーズの試聴をmcpでpcm24にする"></a>
## Audition a generated phrase as PCM24 over MCP

The Music Generation Engine audition example gained `--sample-bits 24`. On Windows, rendering only bass from displayed bar 13 at stored velocities yielded exactly the same 90,000-frame stereo bytes via MCP at 257 frames per block and direct rendering at 4,096. Checks covered nonzero samples below one PCM16 step, the default PCM16, short notes, custom track IDs and output collisions. Four-language guides were updated. Audition tests joined Windows and macOS CI alongside Ubuntu. Next were host CI and opening the Score inside OSTFP through the same audition path. Formal release remained on hold. [Audition four composed bars](../../../MUSIC_GENERATION_ENGINE.md#audition-four-composed-bars)

<a id="cliとmcpをつないでpcm24を補正し出力を検査する"></a>
## Chain CLI and MCP to correct and inspect PCM24

A standalone Windows MCP test used CLI to trim a six-frame stereo file with 24 valid bits in a 32-bit container, then passed four frames starting at source frame 1 to MCP. DC correction and 0.5 gain produced peaks `1 / 2^23` and `3 / 2^23`, checked RMS and zero means. Output PCM24 matched an independent expectation byte for byte and the input file was checked. Four-language guides explain how to discover input formats and chain operations via `artifact.name`. Previous Ubuntu and Windows CI passed and macOS was still under review. Next were the chained CI test and another interoperability item from the Music Generation Engine and OSTF Tools plans. Formal release remained on hold. [Standalone WAV guide](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file) · [DC correction CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47648704001)

<a id="32ビットコンテナのpcm24-wavのdcオフセットを補正する"></a>
## Correct DC offset in PCM24 WAV stored in a 32-bit container

At `b8045d5e`. Polarity inversion passed Windows, macOS and Ubuntu CI. Standalone DC correction reads 24 valid bits from a 32-bit container, subtracts each channel mean and writes three-byte PCM24. Windows CLI checked saturation, signed fractional rounding, empty input, stereo across block boundaries and invalid padding. MCP corrected channel means of 59 and −6 PCM24 steps, and reinspection found both means zero. Standalone WAV operations now share input detection and four-language guides were updated. Next were three-OS CI and chaining operations without an OSTF document. Formal release remained on hold. [DC offset removal](../sdk/portable-dsp/README.md#center-a-wav-around-zero) · [Polarity CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47648197792)

<a id="32ビットコンテナのpcm24-wavの極性を直接反転する"></a>
## Invert PCM24 WAV polarity directly from a 32-bit container

At `65c73628`. Reversal passed Windows, macOS and Ubuntu CI. Standalone polarity inversion reads 24 valid bits in 32-bit containers and writes three-byte PCM24. Windows checked mono, selection of either channel, empty input and saturation across blocks. Invalid padding on the unselected side canceled output. MCP confirmed one saturated sample when inverting only the right channel and a residual of one PCM24 step after downmixing. Four-language guides were updated. Next were three-OS CI and DC correction input support. Formal release remained on hold. [WAV polarity inversion](../sdk/portable-dsp/README.md#invert-the-polarity-of-a-wav) · [Reversal CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47647843150)

<a id="32ビットコンテナのpcm24-wavをフレーム単位で逆順にする"></a>
## Reverse PCM24 WAV frames from a 32-bit container

At `0502a8f5`. Silence padding passed Windows, macOS and Ubuntu CI. Standalone reversal reads 24 valid bits in a 32-bit container and writes three-byte PCM24 while preserving samples and channel order within frames. Windows CLI checked odd-byte mono, empty input and 8,201-frame stereo. Invalid padding in the first frame left no output even when detected after later blocks were written. Reversing twice via MCP recovered the original PCM24 bytes. Four-language guides were updated. Next were reversal CI and polarity-inversion input support. Formal release remained on hold. [Reverse a WAV](../sdk/portable-dsp/README.md#reverse-a-wav-in-time) · [Silence-padding CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47647475134)

<a id="32ビットコンテナのpcm24-wavに前後の無音を加える"></a>
## Add silence to both ends of PCM24 WAV in a 32-bit container

At `6e3c77f9`. WAV append passed Windows, macOS and Ubuntu CI. Standalone silence padding reads 24 valid bits from a 32-bit container and writes three-byte PCM24 preserving samples and channel order. Windows checked odd-byte mono, stereo, empty input, zero padding frames and invalid padding bytes. MCP added 4,103 leading frames and one trailing frame and recovered the original three frames byte for byte from the reported position. Four-language guides were updated. Next were CI and frame reversal while preserving stereo channel order. Formal release remained on hold. [Add silence](../sdk/portable-dsp/README.md#add-silence-to-the-ends-of-a-wav) · [Append CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47647113329)

<a id="異なる格納形式のpcm24-wavを再生順に連結する"></a>
## Append PCM24 WAVs with different storage layouts in playback order

At `b1c4c890`. Stereo joining passed Windows, macOS and Ubuntu CI. Standalone WAV append accepts packed PCM24 and 32-bit containers together when sample rates, channel counts and valid bits match. Windows CLI checked containers on either or both inputs, odd and even mono byte counts, empty input and 4,097-frame stereo. Invalid padding in either input was rejected without output. MCP appended two frames to three and recovered the second input from its reported position. Four-language guides were updated. Next were append CI and silence-padding input support. Formal release remained on hold. [WAV append](../sdk/portable-dsp/README.md#append-one-wav-after-another) · [Stereo join CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47646699187)

<a id="異なるコンテナのpcm24モノラルwavをステレオに結合する"></a>
## Join PCM24 mono WAVs from different containers into stereo

At `d7707162`. Downmix and channel extraction passed Windows, macOS and Ubuntu CI. Standalone stereo joining accepts PCM24 mono WAVs with equal sample rates and frame counts, combining three-byte packing and 32-bit containers. Windows checked container input on either or both sides with 0 and 4,103 frames, including left and right samples and each input width. Identical byte counts with different frame counts were rejected; bad padding late on either side left no output. MCP also checked mixed inputs and output. Four-language guides were updated. Next were join CI and support for these inputs when appending files in time. Formal release remained on hold. [Stereo join](../sdk/portable-dsp/README.md#join-two-mono-wav-files-as-stereo) · [Channel operation CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47646343589)

<a id="32ビットコンテナの24有効ビットwavからモノラルを作る"></a>
## Create mono WAV from 24 valid bits in a 32-bit container

At `e855b4b9`. Trim passed Windows, macOS and Ubuntu CI. Downmix and channel extraction read 24 valid bits in 32-bit containers and write mono three-byte PCM24. Windows CLI and MCP matched packed-input output. CLI checked positive and negative fractional averages, extraction across 4,096 frames and no output when padding in an unselected channel was invalid. Four-language guides were updated. Next were three-OS CI and joining two compatible mono inputs into stereo. Formal release remained on hold. [Stereo downmix](../sdk/portable-dsp/README.md#convert-a-stereo-wav-to-mono) · [Trim CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47645878129)

<a id="32ビットコンテナの24有効ビットwavの前後をトリムする"></a>
## Trim WAV with 24 valid bits in a 32-bit container

At `4ac3544b`. Normalization passed Windows, macOS and Ubuntu CI. Standalone trim reads 24 valid bits in a 32-bit container and writes the retained range as three-byte PCM24. Windows CLI excluded ends exactly at the threshold, preserved internal silence and source start, and checked stereo across 4,096 frames, empty input and bad padding in discarded audio. MCP took three frames from source frame 1 of a five-frame input and verified sample values after a follow-on fade. Four-language guides were updated. Next were trim CI and stereo-to-mono input support. Formal release remained on hold. [WAV trim](../sdk/portable-dsp/README.md#trim-quiet-audio-from-the-ends-of-a-wav) · [Normalization CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47645532673)

<a id="32ビットコンテナの24有効ビットwavのピークをそろえる"></a>
## Normalize WAV with 24 valid bits in a 32-bit container

At `8f02bc1e`. Fades passed Windows, macOS and Ubuntu CI. Standalone normalization measures the peak of 24 valid bits in 32-bit containers and writes three-byte PCM24. Windows CLI and MCP turned a short input with peak `2^-22` into integers `2097152, -1048576` with measured peak `0.25`. Checks included asymmetric limits, silence, empty data, a stereo peak in a later block and bad padding. Four-language guides were updated. Next were normalization CI and trim input support with original frame positions. Formal release remained on hold. [WAV normalization](../sdk/portable-dsp/README.md#normalize-a-wav-to-a-target-peak) · [Fade CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47645173479)

<a id="32ビットコンテナの24有効ビットwavを直接フェードする"></a>
## Fade WAV with 24 valid bits in a 32-bit container directly

At `fac2002e`. Gain passed Ubuntu and macOS CI and Windows CI review was ongoing. Standalone WAV fades accept 24 valid bits in 32-bit containers and write three-byte PCM24. A Windows 8,194-frame stereo test checked every sample of fades across block boundaries at both ends. Bad padding late in the input failed without leaving output. MCP checked integers `0, 1, -1`, peak `2^-23` and both bit depths. Four-language guides were updated. Next were host CI and 24-valid-bit input for standalone normalization. Formal release remained on hold. [WAV fades](../sdk/portable-dsp/README.md#fade-the-beginning-and-end-of-a-wav) · [Gain CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47644855131)

<a id="32ビットコンテナの24有効ビットwavにゲインを適用する"></a>
## Apply gain to WAV with 24 valid bits in a 32-bit container

At `2c5b08eb`. OSTF Tools catalog reply tests passed Windows and macOS CI. Standalone Portable DSP WAV gain reads 24 valid bits in a 32-bit container and writes three-byte PCM24 at the same sample rate, channel count and length. Windows CLI results at gains 1, 0.5 and 2 matched packed input. Checks covered mono, stereo, empty data, a 4096-frame boundary and nonzero padding. MCP checked integer output `-4194304, 1, -1` and input and output bit depths. Four-language guides were updated. Next were three-OS CI and standalone fade input support. Formal release remained on hold. [WAV gain](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file) · [OSTF Tools CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47644311717)

<a id="未知の対象と形式不備のカタログ応答を外部クライアントで照合する"></a>
## Verify catalog replies to unknown targets and malformed requests from an external client

At `42aef0a6`. The external pipe test confirmed `catalog: null` for an unknown instance and `invalid-request` for a request missing its instance ID. On Windows, the Node mock host and the native VST3 and CLAP reference host matched the five published response definitions. The read-only peer rejected Preview and Apply without recording a result or changing revision. Existing four-language documentation applies to this test change. Next were Windows `portable-dsp-clap-validator` and macOS `tools-au-reference` CI. Formal release remained on hold. [Response specification](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md)

<a id="pythonとjavascriptの参照ホストで応答スキーマを共通化する"></a>
## Share reply schemas between the Python and JavaScript reference hosts

At `279f4c19`. The macOS AUv3 save test validated all five immediate-edit replies. Reference definitions moved to one JSON and matched the previous Python structure. On Windows a separate Python client checked JavaScript host definitions and actual replies, including a read-only device and a parameter with a hidden value. Undo restored both PCM outputs. Four-language specifications were updated. Next were `check_parameter_pipe.py --require-reply-schemas` in `tools-au-reference` and native AUv3 save tests. Formal release remained on hold. [Parameter catalog](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) · [AUv3 save test](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47643918550/job/146064363599)

<a id="auv3の保存試験で即時編集の応答を検証する"></a>
## Validate immediate-edit responses in the AUv3 save test

At `develop` `315012ee`. The existing macOS AUv3 save-test client gained validation for catalog, Preview, Apply, result retrieval and Undo responses. A mock host on Windows verified that Apply and retrieval returned revision 2 and value 25, and Undo restored 75 at revision 3. The change was confined to the test client, so the four-language response documentation still applies. Next was checking native AUv3 results from `check_saved_au_mcp.py` in macOS `tools-au-reference`. Formal release remained on hold. [AUv3 save reference procedure](../examples/sdk/tools-editing/README.md)

<a id="ostf-toolsの即時編集結果をクライアントから検証する"></a>
## Validate OSTF Tools immediate-edit results from clients

At `develop` `2a33ea5a`. Catalog response validation passed macOS AUv3 and Windows VST3 and CLAP CI. The reference pipe and MCP gained response schemas for Preview, Apply, result retrieval and Undo. Windows checked native VST3 and CLAP edits, stale proposals, revocation, result retrieval in SQLite DELETE and WAL modes, and exact OSTFP restoration. Validation failed for a committed result missing a revision and accepted a response indicating pending Project Sync notification. Next was validating the same responses in macOS save tests. Independent DAWs and AAX were unverified. Formal release remained on hold. [Response specification](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) · [Catalog response CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47643519928)

<a id="ostf-toolsのカタログ応答をmcpから検証できるようにする"></a>
## Validate OSTF Tools catalog responses from MCP

At `develop` `e533a929`. The reference pipe `read-catalog` and MCP `ostf_read_catalog` gained a shared response JSON Schema. Windows VST3 and CLAP checked authorized, read-only and hidden responses. A shared fixture checked numeric, Boolean and choice values and rejected responses containing values without read permission. Existing WAV comparisons passed Windows, macOS and Ubuntu CI. Next were `check_timed_audio_mcp.py` AUv3 results in macOS `tools-au-reference` and response definitions for immediate-edit Preview and Apply. Independent DAW and AAX host checks remained open. Formal release remained on hold. [Parameter catalog](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) · [WAV comparison CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47642756740)

<a id="24有効ビットのwavを容器の違いが分かる形で比較する"></a>
## Compare 24 valid bits across WAV container layouts

At develop `342209c5`. Windows, macOS and Ubuntu CI passed PCM24 rendering and measurement in a separate MCP server. WAV comparison now reports valid bits on both sides if either is PCM24 and reports container bits only for a side using a 32-bit container. Windows checked packed versus 32-bit-container inputs in either order, PCM16 versus PCM24, and peak and RMS against PCM after compression of 32-bit-container input to packed output. Four-language guides were updated. Archive 017 through record 1659 had 236 headings, 248 localized links and 184 external links checked. Next were comparison CI on three OSes and record 1660. Formal release remained on hold. [WAV comparison guide](../sdk/portable-dsp/README.md#export-the-peak-differences-as-json) · [Instrument measurement CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47642173543)

<a id="pcm24音源を別のmcpサーバーで計測する"></a>
## Measure the PCM24 instrument with a separate MCP server

At develop `0ff08be7`. Windows, macOS and Ubuntu CI passed PCM24 renders for single-note, delay-send and multi-voice instruments. An independent client using two local MCP servers gained `--sample-bits 24`. On Windows a separately built WAV inspector checked audio from the installed C library for exact bytes, integer peak 32, peak position and RMS. Two frames of delay moved the first peak from frame 1 to 3. Windows and macOS CI were wired to the inspection server. Four-language guides were updated. Archive 017 through record 1657 had 228 headings, 240 localized links and 180 external links checked. Next were the three-OS inspection results and record 1658. Formal release remained on hold. [Instrument measurement guide](../sdk/portable-dsp/README.md#inspect-sine-voice-over-mcp) · [Instrument render CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47641645479)

<a id="独立音源からpcm24-wavを書き出す"></a>
## Write PCM24 WAV from a standalone instrument

At develop `0548726c`. Windows, macOS and Ubuntu CI passed PCM24 limiter and lookahead checks. Single-note, delay-send and multi-voice sine instruments gained CLI `--sample-bits 24` and MCP `sampleBits`. Sixteen Windows WAV tests passed and CLI and MCP PCM24 matched with current and older C libraries. A quiet mono sound kept an integer peak of 32, and MCP passed the WAV to a PCM24 delay to verify the position change. Four-language guides were updated. Archive 017 through record 1655 had 220 headings, 232 localized links and 172 external links checked. Next were instrument CI on three OSes and record 1656. Formal release remained on hold. [Instrument guide](../sdk/portable-dsp/README.md#render-a-json-note-program-to-pcm16-wav) · [Limiter CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47641057833)

<a id="pcm24-wavのピークリミッターで整数の上限と長さを保つ"></a>
## Keep the integer ceiling and duration under PCM24 peak limiting

At develop `6bdcb3c9`. The PCM24 compressor passed Windows, macOS and Ubuntu CI. With or without lookahead, the peak-limiter CLI and MCP gained packed PCM24 and, from Python 3.12, 24 valid bits in a 32-bit container. Windows passed 9 limiter and 34 common WAV tests. At a ceiling of 102.75 PCM24 steps, output magnitude was at most 102. A one-frame input shorter than the five-frame lookahead kept its length after delay compensation. CLI and MCP matched for current and older editions. Four-language guides were updated. Archive 017 through record 1653 had 212 headings, 224 localized links and 172 external links checked. Next were limiter CI on three OSes and record 1654. Formal release remained on hold. [Peak limiter guide](../sdk/portable-dsp/README.md#limit-peaks-in-a-pcm16-wav) · [Compressor CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47640565446)

<a id="pcm24-wavのコンプレッサーでリリースを測る"></a>
## Measure compressor release in a PCM24 WAV

At develop `734412df`. PCM24 saturation passed CI on Windows, macOS and Ubuntu. The compressor CLI and MCP gained packed PCM24 and, from Python 3.12, 24 valid bits in a 32-bit container. Seven Windows WAV tests passed. During release on 48 kHz stereo, a small integer sample of 128 became 102, with identical output across block sizes. CLI and MCP matched with current and older C libraries, and the 32-bit container yielded the same packed samples. Four-language guides were updated. Archive 017 through record 1651 had 204 headings, 212 localized links and 164 external links checked. Next were compressor CI on three OSes and record 1652. Formal release remained on hold. [Compressor guide](../sdk/portable-dsp/README.md#compress-pcm16-wav) · [Saturation CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47640174211)

<a id="ハードクリップとtanhサチュレーションでpcm24を処理する"></a>
## Process PCM24 with hard clipping and tanh saturation

At develop `e044525c`. PCM24 FIR and existing WAV processing passed Windows, macOS and Ubuntu CI. The hard-clip and tanh CLI and MCP operations gained PCM24. Six Windows WAV tests passed, including tanh reading 24 valid bits in a 32-bit container under Python 3.12 or later and writing packed PCM24. Both operations matched across CLI and MCP and preserved amplitudes below one PCM16 quantization step. Libraries predating saturation advertised only supported operations. Four-language guides were updated. Archive 017 through record 1649 had 196 headings, 196 localized links and 156 external links checked. Next were saturation CI on three OSes and record 1650. Formal release remained on hold. [Saturation guide](../sdk/portable-dsp/README.md#standalone-hard-clip-wav) · [PCM24 FIR CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47639755580)

<a id="wavのfir処理でpcm24のインパルス応答を保持する"></a>
## Preserve the PCM24 impulse response in WAV FIR processing

At develop `78ca77ff`. Fixed PCM24 delay passed Windows, macOS and Ubuntu CI. FIR in the WAV CLI and MCP gained packed PCM24 and, from Python 3.12, 24 valid bits in a 32-bit container. Windows passed 7 FIR and 6 delay tests and MCP tests against current and older C libraries. CLI and MCP WAV and PCM matched through the final FIR tap at different block sizes. Mono checks covered samples below one PCM16 quantization step, rounding and odd-byte padding. Four-language guides were updated. Archive 017 through record 1647 had 188 headings, 188 localized links and 152 external links checked. Next were FIR CI on all three OSes and record 1648. Formal release remained on hold. [FIR guide](../sdk/portable-dsp/README.md#apply-a-fixed-impulse-response-to-a-pcm16-wav) · [Fixed-delay CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47639383958)

<a id="wavの固定ディレイでpcm24とテールを保持する"></a>
## Preserve PCM24 and the tail in fixed WAV delay processing

At develop `9670dcaa`. Windows, macOS and Ubuntu CI loaded all 48 public functions in the installed C header. The fixed-delay CLI and MCP accept packed PCM24 and, with Python 3.12 or later, 24 valid bits in a 32-bit container. For 24-bit input they write packed PCM24 including the requested tail. Windows passed 6 delay WAV and 28 common WAV tests. MCP with current and older libraries yielded the same PCM across block widths. Four-language guides were updated and archive 017 through record 1645 was checked for 180 headings, 180 localized links and 144 external links. Next were CI on all three OSes and record 1646. Formal release remained on hold. [Use fixed delay](../sdk/portable-dsp/README.md#delay-a-pcm16-wav-from-python) · [Public export checks on three OSes](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47638849797)

<a id="インストール済みのcヘッダーと共有ライブラリを照合する"></a>
## Compare the installed C header with the shared library

At develop `4783e94a`. After relocation, Windows and macOS CI passed 1 C and 15 C++ tests including WAV regression, external Python and current and older MCP tests. Ubuntu standalone distribution passed. CI on all three OSes now checks that the shared library exports every function in the installed C header. The relocated Windows MSVC and Clang builds exposed all 48 public functions. A current header paired with an old DLL reported 8 missing functions and stopped. Archive 017 review through record 1643 checked 172 headings, 172 localized links and 136 external links. Next were the three-OS export check and record 1644. Formal release remained on hold. [Windows relocation tests](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47638515452/job/146047235660) · [macOS relocation tests](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47638515452/job/146047235795)

<a id="msvcでwavサンプルを修正しportable-dspのインストール先を移す"></a>
## Fix the WAV example for MSVC and relocate the Portable DSP installation

At develop `7fd1e946`. Windows CI found that MSVC rejected a constant referenced from a WAV example lambda. Buffer width moved inside the use site, and RMS now uses a static constant inside the function template. macOS CI passed 1 C and 14 C++ tests. The WAV regression was absent, so registration was checked using the Python running in CI. Windows built with MSVC 19.44.35230.0, moved the install to a path containing spaces, then passed 1 C, 15 C++ including WAV, 5 Python delay and CLI and MCP audio tests. Archive 017 review through record 1639 checked 156 headings, 156 localized links and 120 external links. Next were relocation CI and record 1640. Formal release remained on hold. [Windows CI before the fix](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47637921032/job/146045307058) · [macOS CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47637921032/job/146045307202)

<a id="インストール済みのportable-dspを独立したcとcから使う"></a>
## Use installed Portable DSP from standalone C and C++ consumers

At develop `5209ccd3`. Windows and macOS CI passed 37 external Python tests against the current library and skipped 9 requiring an additional old edition. On Windows the C and C++ examples from the source ZIP were copied to a separate directory and built using the installed CMake package and Clang 23.1.6. One C and 15 C++ tests, including WAV regression, passed. The same integration was added to Windows and macOS CI using existing public APIs and instructions. Next were C and C++ CI on both platforms and archive 017 from record 1637. Formal release remained on hold. [Standalone build and installation](../sdk/portable-dsp/README.md) · [Windows and macOS Python tests](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47637637561)

<a id="別ディレクトリのpythonからインストール済みのdspを検証する"></a>
## Check installed DSP from Python in a separate directory

At develop `f040ad70`. Windows and macOS CI built the current edition from source ZIPs and passed MCP tests with it and three older editions. Both platforms added Python tests that load the installed C ABI from a separate directory and cover delay, biquad, FIR, compressor, peak limiter, and single-note and multi-note sine waves. Windows passed 37 current-library tests. Nine cases requiring separately supplied old libraries were skipped. Four-language review of archive 017 records 1635–1636 brought the totals to 36 entries, 144 headings, 144 localized links and 108 external links. Next were installed-library CI and record 1637. Formal release remained on hold. [Windows source ZIP CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47637369554/job/146043557351) · [macOS source ZIP CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47637369554/job/146043557373)

<a id="portable-dspの配布用zipから現行c-abiのmcp試験を実行する"></a>
## Run current C ABI MCP tests from the Portable DSP source ZIP

At develop `49b0812e`. Windows and macOS CI passed MCP tests for three older libraries and 19 WAV and gain compatibility tests. Windows built and installed the current library from the source ZIP using Clang 23.1.6. The bundled tests checked supported note operations, CLI and MCP PCM, filter frequency response and rejection of malformed WAV. CI on both platforms now uses the ZIP’s tests and dependency list to exercise the current and three older editions under the same procedure. Four-language review covered archive 017 records 1629–1634. The 34 checked entries span 136 headings, 136 localized links and 100 external links. Next were ZIP-based CI and record 1635. Formal release remained on hold. [Windows compatibility CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47636862567/job/146041963822) · [macOS compatibility CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47636862567/job/146041963782)

<a id="旧c-abiのノート操作をmcpの機能一覧から照合する"></a>
## Check older C ABI note capabilities in MCP listings

At develop `302560c3`. Windows and macOS CI installed libraries predating note gain and frequency changes and passed 14 sine-wave WAV and 5 gain-ramp cases. Windows also tested MCP processing with DLLs predating note-choke, note gain and frequency changes. Single-note, delayed and multi-note listings reflected the loaded DLL, and unsupported events were rejected without WAV output. Tests against all three editions were added to Windows and macOS CI, with command syntax checked. Four-language review through archive 017 record 1628 covered 28 entries, 112 headings, 112 localized links and 76 external links. Next were the MCP job results and record 1629. Formal release remained on hold. [Windows compatibility CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47636070539/job/146039442137) · [macOS compatibility CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47636070539/job/146039442192)

<a id="ノート操作を追加する前のc-abiを互換性試験に加える"></a>
## Add C ABI versions predating note events to compatibility checks

At develop `f64e63bd`. Windows and macOS CI passed 5 gain-ramp and 14 sine-wave WAV cases with old libraries and no skips. Windows also built two editions predating note gain and frequency changes. All 14 sine-wave WAV tests passed, including omission of unsupported commands from definitions and their rejection without creating a WAV. Both editions were added to Windows and macOS CI after checking shallow fetches of four commits and job syntax. Archive 017 records 1613–1620 were checked in four languages. The 20 reviewed entries covered 80 headings, 80 localized links and 44 external links. Next were expanded compatibility CI and record 1621. Formal release remained on hold. [Windows compatibility CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47635664073/job/146038110161) · [macOS compatibility CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47635664073/job/146038110136)

<a id="旧c-abiとの互換性試験をciに組み込み履歴017を開始する"></a>
## Add older C ABI compatibility to CI and start archive 017

At develop `36d14c93`. Windows and macOS Portable DSP WAV jobs now build two pinned editions predating the gain-state API and note-choke and pass them to compatibility tests. The pinned commits were fetchable from the public repository and job syntax was checked. Windows passed standalone WAV MCP retesting alongside the earlier 19 old-library cases. Archive 017 records 1601–1612 were checked in four languages, with 48 headings, 48 localized links and 28 external links. Ubuntu distribution CI no longer reported missing archive 016. Archives 017–019 and 022 remained. Next were Windows and macOS compatibility results and record 1613. Formal release remained on hold. [WAV stereo analysis](../sdk/portable-dsp/README.md#compare-the-left-and-right-channels-of-a-wav) · [Ubuntu distribution CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47635148151/job/146036455417)

<a id="開発履歴016を4言語で掲載し旧c-abiの互換性を再検証する"></a>
## Publish archive 016 in four languages and retest older C ABI compatibility

At develop `b5f6bc19`. Records 1587–1600 covered stereo joining, concatenation, reversal, silence padding, polarity and endpoint checks. Archive 016’s 100 entries reached all four indexes, with 0 missing translations, 400 headings, 388 localized links and 236 external links checked. The full documentation check cleared 016, with 017–019 and 022 still missing. Windows built C ABI 1 libraries at `10d798f4` and `c5acbae0` separately and passed 19 gain-ramp and sine-wave WAV tests. The two previously omitted cases verified fixed gain and that unsupported note-choke was neither advertised nor executed. Next were Ubuntu CI and archive 017 from record 1601. Formal release remained on hold. [Records 1501–1600](PROGRESS-016.md)

<a id="開発履歴016のチャンネル処理を4言語で照合する"></a>
## Check archive 016 channel processing in four languages

At develop `198a2b8a`. Records 1573–1586 cover extraction and fades, mono conversion, DC offset, trimming, single-channel output and stereo joining. Checks on 86 reviewed entries covered 344 headings, 332 language-specific links, 188 external links and PCM identifiers. Missing translations fell from 507 to 261. On Windows, Portable DSP C ABI was installed with statically linked MinGW runtimes and passed 22 tests for gain changes, sine WAV and compression. Two compatibility checks against an old library were not run. Windows and macOS C ABI WAV CI passed. Next was reviewing records 1587–1600 and publishing archive 016 in four languages. Formal release remained on hold. [Portable DSP guide](../sdk/portable-dsp/README.md) · [Windows C ABI CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47634097436/job/146033080768)

<a id="開発履歴016のwav解析加工を4言語で確認する"></a>
## Review WAV analysis and processing in archive 016

At develop `2506ffeb`. Records 1557–1572 cover peak and RMS, waveforms, range extraction, normalization and fades. Checks on the 72 rendered entries covered 288 headings, 276 language-specific links, 132 external links and SHA-256 identifiers. Missing translations fell from 759 to 507. Windows tests passed for a WAV CLI built against installed Portable DSP and an independent MCP client. SDK distribution on Windows and macOS and WAV processing through the C ABI passed in CI. Ubuntu SDK distribution stopped at reader checks. Record 1573 was next. Formal release remained on hold. [Portable DSP guide](../sdk/portable-dsp/README.md) · [Distribution and WAV CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47633206710)

<a id="開発履歴016のclap接続とwav処理を4言語で確認する"></a>
## Review archive 016 CLAP integration and WAV processing

At develop `aac98091`. Records 1545–1556 cover seeking, buffers, CLAP state saving and WAV CLI to MCP integration. The 56 reviewed entries had 224 headings, 216 language-specific links and 68 external links checked. Missing translations fell from 960 to 759. A separate Windows MCP client retested the WAV CLI using installed Portable DSP. Standalone and CLAP CI on Ubuntu, independent Windows CLAP checks and macOS SDK distribution passed. Ubuntu distribution stopped at unpublished archives. Existing DAW logs showed no save or audio result after startup VST scanning. Next was record 1557 on peak and RMS analysis. Formal release remained on hold. [Portable DSP guide](../sdk/portable-dsp/README.md) · [Windows CLAP CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47632774080/job/146028885062)

<a id="開発履歴016のdaw診断とportable-dsp単体試験を照合する"></a>
## Check archive 016 DAW diagnostics and standalone Portable DSP tests

At develop `3f659e5e`. Records 1529–1544 cover evidence errors, extensible WAV conditions and standalone Portable DSP C++ tests. The 44 reviewed entries had 176 headings, 168 language-specific links and 20 external links checked. Missing translations fell from 1152 to 960. All 12 DAW diagnostics at 12 kHz and 48 kHz passed. On Windows a Portable DSP-only copy built and passed 13 standalone tests and 14 tests in an independent app using the installed library. macOS SDK distribution and Ubuntu standalone Portable DSP CI passed. Ubuntu SDK distribution stopped at an unpublished archive page. Record 1545 was next. Formal release remained on hold. [Use Portable DSP independently](../sdk/portable-dsp/README.md) · [Standalone Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47632179303/job/146027007903)

<a id="開発履歴016のdaw出力検証と診断を4言語で確認する"></a>
## Review DAW output verification and diagnostics in archive 016

At develop `9c6437bf`. Records 1513–1528 cover frame comparisons, 48 kHz output, save history, external adapters and JSON diagnostics. Twenty-eight reviewed entries were rendered, checking 112 links, source headings and commit IDs. Missing translations fell from 1281 to 1152. Synthetic 12 kHz and 48 kHz captures passed both SDKs’ self-checks for native playback positions and reference-host save history. No real DAW capture was run. Next was record 1529 on distinguishing evidence JSON syntax errors from content errors. Formal release remained on hold. [DAW output verification](../examples/sdk/musicxml-playback/README.md#daw-tempo-capture)

<a id="開発履歴016の録音テンポ検証12件を4言語で確認する"></a>
## Review 12 recording tempo checks from archive 016 in four languages

At develop `3e81d222`. Records 1501–1512 covered candidate generation, conditional save, Undo and Redo, multiple recordings and DAW output verification. Source headings and 48 link destinations were checked for the 12 records in four languages. Missing archive translations fell from 1401 to 1281. All 84 MusicXML playback example tests and native Windows and macOS plug-in checks passed. Ubuntu distribution reached reader checks and stopped at unpublished history pages. Next was frame-position verification at record 1513. Full archive publication and formal release remained pending. [MusicXML playback verification](../examples/sdk/musicxml-playback/README.md) · [Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47631412149/job/146024577785)

<a id="永続化したundo準備と権限取り消しをwindows-ciで照合する"></a>
## Check persisted Undo preparation and access revocation in Windows CI

At develop `d1151142`. Windows CI verified revocation after SQLite persisted an Undo preparation record, in both rollback journal and WAL modes. The prepared record could not run Undo at that point. With permission restored, the same request could commit. Native macOS AUv3 MCP save tests passed in the same run. Archive 016 records 1501–1600 were confirmed as the next work. Independent DAWs, AAX and formal release remained pending. [Windows MCP CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47631180097/job/146023848553) · [macOS AUv3 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47631180097/job/146023848539)

<a id="sqliteがundoを準備した直後の権限取り消しを検証する"></a>
## Verify access revocation just after SQLite prepares Undo

At develop `98cc7df1`. Windows CI passed revocation just before saving, and macOS native AUv3 passed save and Undo regression tests. The Windows MCP test now revokes write access immediately after SQLite writes an Undo preparation record. With either rollback journal or WAL, a preparation record without a save receipt could not be executed, and OSTFP and revision stayed unchanged. After access was restored, retrying the same request saved under the same operation ID as the preparation record. Four-language guides were updated. Windows CI for the new case was next. Formal release remained on hold. [Prior Windows CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47630886835/job/146022910144) · [Prior macOS CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47630886835/job/146022910176)

<a id="ostfp保存の直前にも書き込み権限を確認する"></a>
## Recheck write access immediately before saving OSTFP

At develop `4693a7ac`. Windows CI confirmed revocation during approval. The reference host now rechecks access after preparing the save candidate. Windows MCP tests with native VST3 and CLAP covered SQLite rollback journal and WAL. Revocation while preparing the candidate rejected Apply and Undo, restored the prior plug-in state and preserved the saved OSTFP and revision. Rejected operations created no receipt. Undo succeeded after restoring permission. Four-language guides were updated. Next were the added Windows CI and macOS CI using the common host. Formal release remained on hold. [CI for revocation during approval](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47630549547/job/146021866540)

<a id="mcpの承認中に書き込み権限を取り消す"></a>
## Revoke write access during MCP approval

At develop `0b654cfa`. MCP tests with native VST3 and CLAP added permission changes during approval. Five Windows modes passed. Switching to read-only during VST3 Apply approval caused no write, receipt, Undo or revision change. Switching during CLAP Undo approval preserved the committed gain and internal state bytes. Both devices stayed readable and retry did not ask for approval again. Four-language guides were checked. Windows CI verification was next. Independent DAWs, AAX and formal release remained pending. [MCP verification guide](../examples/sdk/tools-editing/README.md)

<a id="実auv3のmcp保存と読み取り専用権限をciで照合する"></a>
## Check native AUv3 MCP save and read-only permissions in CI

At develop `c0251b7a`. In macOS CI, read-only copy remained visible, rejected edits and created no additional approval or receipt. For writable mix, after canceling delivery of the Apply and Undo responses, the client recovered the committed responses on the same connection. OSTFP matched exactly after Undo, PCM matched on both devices and the permission boundary held after reload. Next was comparing MCP write permission revocation during an edit with the existing native tests. Independent DAWs, AAX and formal release remained pending. [macOS AUv3 MCP CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47630174612/job/146020665501)

<a id="auv3のmcp保存試験に読み取り専用インスタンスを追加する"></a>
## Add a read-only instance to the AUv3 MCP save test

At develop `7d132d42`. Windows CI checked native VST3 edit and Undo and preservation of native read-only CLAP on the same MCP connection. The AUv3 SQLite save test now covers the same mixed permissions. It checks rejection of writes to read-only copy, recovery of mix save and Undo responses, the copy catalog and state, and both devices’ PCM. The local two-process test with mock gain passed, and four-language guides were checked. Next was macOS CI with native AUv3. Independent DAWs, AAX and formal release remained pending. [Windows MCP CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47629873400/job/146019710116)

<a id="同じmcp接続で読み取り専用と編集可能な機器を扱う"></a>
## Use read-only and editable devices on the same MCP connection

At develop `ec05dd65`. The independent MCP client reference test added mixed permissions for native VST3 and CLAP. Four Windows modes passed. Read-only CLAP remained visible and readable, and Preview and Apply were rejected. Rejection created no receipt or revision change. CLAP values and state bytes matched after VST3 edit and Undo. The macOS AUv3 and Windows VST3 sync CI checks for the previous pipe validation update passed. Next was reviewing Windows MCP CI for this change. Independent DAWs, AAX and formal release remained pending. [MCP reference test](../examples/sdk/tools-editing/README.md) · [Previous macOS AUv3 run](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47629480251/job/146018458773)

<a id="外部ホストの機能宣言と応答を検証する"></a>
## Validate external-host capability declarations and responses

At develop `ef7d7bff`. In macOS CI, native AUv3 rejected Preview and Apply against read-only copy. Editing and undoing mix and checking both PCM outputs passed. Native Windows CLAP CI passed the read-only bass case. The external checker now uses the SDK declaration parser to validate the structure of supported operations before negotiation. Local tests rejected string-valued `requiredHostFeatures`, nested duplicate keys, `NaN`, missing terminators, size overruns and responses other than objects. The JavaScript reference host passed both permission configurations. Native Windows VST3 and read-only CLAP retests passed. Four-language instructions and API indexes were checked. Next was checking native CI after the changes. Independent DAWs, AAX and formal release remained pending. [macOS AUv3 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47629092352/job/146017228033) · [Windows CLAP CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47629092352/job/146017228205)

<a id="auv3参照試験に読み取り専用ピアを追加する"></a>
## Add a read-only peer to the AUv3 reference test

At develop `c0e8c7c5`. The GitHub Actions checks passed for the JavaScript read-only peer and native Windows CLAP read-only peer. The AUv3 parameter-tree reference test now uses the same external checker to edit and undo mix while preserving read-only copy. It checks that only mix asks for host confirmation twice and that both devices’ PCM and catalogs are restored by Undo. Windows mock devices and the AU OSTFP tests passed. Native AUv3 was to be checked in the next macOS CI run. Four-language instructions were checked. Independent DAWs and formal release remained pending. [Native CLAP CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47628730660/job/146016072226)

<a id="同じ接続の書き込み可能な機器と読み取り専用機器を照合する"></a>
## Check writable and read-only devices on one connection

At develop `d919c42d`. The external-host checker can mark one device on a connection read-only. Both gains were readable on native Windows VST3 and CLAP. Preview and Apply against read-only CLAP were rejected without host confirmation, writing, receipts or revision changes. VST3 edit and Undo ran once each and CLAP state bytes were preserved. The JavaScript reference host and the existing case with both devices writable passed. CI coverage and four-language instructions were added. Independent DAWs, AAX and formal release remained pending. Next was checking the same test in GitHub Actions. [Check external-host permissions](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

<a id="開発履歴015を4言語の索引から読めるようにする"></a>
## Make archive 015 accessible from four language indexes

At develop `820a9d2a`. The remaining 23 entries covering VST3 reconnect, subscription changes, save contention and Undo/Redo were translated. Four archive pages and index rows for records 1401〜1500 were generated. All 100 headings and 400 body links were checked and archive 015 had zero missing translations. Recent Windows distribution and VST3 sync CI passed. Ubuntu passed isolated installation and schema validation and stopped at documentation checks that included missing archives. Next was archive 016, starting with VST3 playback when harmony retrieval was delayed. Formal release remained on hold. [Development records 1401–1500](PROGRESS-015.md)

<a id="ciの試聴とvst3同期の保存証跡を照合する"></a>
## Check CI audition and VST3 sync save evidence

At develop `75c21483`. The Linux Portable DSP job passed 13 audition tests and compared CLI and MCP WAVs using custom IDs. An independent run checked the prior Windows VST3 sync artifact’s nine stages and two saved and reloaded OSTFPs. Both ZIPs matched exactly. Changing the source commit or one byte in the reloaded ZIP caused rejection. Prior Windows and macOS distribution jobs passed. Ubuntu passed SDK and schema checks and stopped at documentation checks. Seven entries were added to archive 015. The first 77 headings and 308 links were checked in four languages, with 141 translation segments left. Next was the nine-stage Windows VST3 record of save contention and recovery. Independent DAWs and formal release remained pending. [Linux audition tests](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47627404987/job/146011891992) · [VST3 sync evidence](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47627017220/artifacts/15978450141)

<a id="独自のトラックとドラムスロットをcliとmcpで試聴する"></a>
## Audition custom tracks and drum slots through CLI and MCP

At develop `58885a18`. The audition CLI and local MCP host example accept the same IDs as the composition example. On Windows, custom IDs produced the same note program bytes as default IDs and the report named the actual tracks. Unassigned slots and duplicate tracks were rejected without producing output. Direct Portable DSP rendering and MCP both produced the same 90,000-frame stereo WAV as the original audition. Four-language instructions and API indexes were checked. Next was checking the GitHub Actions audition tests and finishing archive 015. Formal release remained on hold. [Generate and audition with custom IDs](../../../MUSIC_GENERATION_ENGINE.md#compose-after-an-intro)

<a id="作曲先のトラックとドラムスロットを選ぶ"></a>
## Choose composition tracks and drum slots

At develop `9bfbad0e`. The offline composition example accepts track IDs for lead, bass and drums, plus three drum slot IDs. It reads the kit ID from the drum track’s `drumKitId`. Ten Windows distribution tests passed. JavaScript and Python matched with custom track, kit and slot IDs. The example preserved the intro and kit definition and wrote no score for unknown slots or duplicate track assignments. The four-language instructions and API example links were updated. Next was reviewing distribution tests. Track and slot selection in the audition example and formal release remained pending. [Choose tracks and slots](../../../MUSIC_GENERATION_ENGINE.md#compose-after-an-intro)
