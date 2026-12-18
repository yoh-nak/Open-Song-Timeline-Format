<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-023.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-023.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-023.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-023.md)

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

[All entries](PROGRESS.md) · 2201–2300

<a id="portable-dspのc音源をチャンネル別バッファに直接レンダーする"></a>
## Render Portable DSP C instruments directly into separate channel buffers

The single and polyphonic sine instruments gained C APIs for separate channel buffers. The external C example switches layouts with two notes sounding and checks both channels against interleaved rendering. It also verifies that rejecting overlapping buffers or an unknown event preserves note state and output.

<a id="apple向けc-abiの公開シンボルを公開ヘッダーから生成する"></a>
## Generate Apple C ABI exports from the public header

The Portable DSP Apple linker configuration now uses the public declarations in `c_api.h`. A Darwin CMake configuration on Windows matched the previous 49 functions, read a multiline declaration and detected duplicate or unrecognized declarations at configuration time.

<a id="wavとmcpの音源機能をネイティブ一覧から取得する"></a>
## Discover WAV and MCP instrument features from the native library

The sine voice, delay send and voice-pool WAV and MCP examples determine whether to offer note choke, gain and frequency changes from C ABI capability IDs. Older libraries without the list use brief isolated audio tests to select supported events.

The Apple shared library export list now includes the capability function that was missing in the previous macOS CI run.

<a id="portable-dspの共有ライブラリから処理機能を調べる"></a>
## Discover processing capabilities in the Portable DSP shared library

The C ABI enumerates capability IDs. An external application can offer a lookahead limiter or per-note pitch changes according to the loaded library. The previous pkg-config check built and ran the C example on Ubuntu after relocation to an installation path without spaces.

<a id="ostf-toolsのアダプター適用範囲を明確にする"></a>
## Clarify the OSTF Tools adapter scope

The parameter catalog and development plan place AAX outside adapter specification, implementation and conformance and explain the existing format identifier in Production Session. Ubuntu failed the Portable DSP pkg-config flag check for a path with spaces. The relocation check now uses a path without spaces, and the guide directs users with such paths to CMake.

<a id="pkg-configでインストール済みportable-dspのc-abiを見つける"></a>
## Find the installed Portable DSP C ABI with pkg-config

The optional Portable DSP C ABI now installs pkg-config metadata. Windows verified a custom nested library and header layout in an install path with spaces and matched the metadata version to the shared library's runtime ABI. Ubuntu CI checks discovery and compilation after relocating the installation.

<a id="cmakeでportable-dspの必要なコンポーネントを指定する"></a>
## Select installed Portable DSP components in CMake

The installed CMake package can require the optional C ABI during configuration. Windows verified Core-only and C ABI builds in separate install paths, built both external consumers, and confirmed that missing required components are rejected.

<a id="試聴で測ったピークをスコア上の位置に対応付ける"></a>
## Relate measured audition peaks to their exact score positions

The Phrase audit reports the exact fractional Source Tick for each measured peak. Windows checked both tempo maps against independent frame-to-tick calculations, and a fractional-boundary fixture confirmed that positioning uses the exact boundary rather than its rounded display frame.

<a id="フレーズ比較図にスコアのテンポ変更位置を示す"></a>
## Mark score tempo changes on Phrase comparison plots

The Phrase comparison SVG draws each score's Source Tick markers at their rendered sample frames. Windows verified different tempo-change positions on a shared 90000-frame scale and checked rejection of invalid standalone markers.

<a id="フレーズ試聴のフレーム位置をスコアのsource-tickに対応付ける"></a>
## Relate Phrase audition frames to the Score's Source Ticks

The Phrase example can expose a tempo-boundary table with exact rational frames and rounded sample positions. Windows checked a cropped 6/8 excerpt with a tempo change, fractional frame boundaries, and separate clock summaries for both scores in an MCP comparison.

<a id="フレーズの2つの版でピークとrmsを比較する"></a>
## Compare the measured levels of two Phrase auditions

Phrase audition now compares the same selection in two scores. On Windows the PCM24 bass comparison matched the two separately saved WAVs and detected higher RMS after a velocity edit. A second score with a different duration was refused.

<a id="フレーズ試聴のピークとrmsを図にする"></a>
## Plot peak and RMS for a Phrase audition

The Phrase client can write an SVG from measured audition windows while leaving the WAV temporary. A Windows PCM24 test checked that the peak bars and RMS lines match the measured values, including the final partial window, and checked refusal to overwrite the SVG.

<a id="フレーズ試聴の音量変化を短い区間ごとに測る"></a>
## Measure how the level changes during a Phrase audition

Phrase audition can now measure peak, peak position and RMS in consecutive windows using the native inspector. On Windows, a 90000-frame PCM24 bass audition produced three 24000-frame windows and one 18000-frame window matching the saved WAV inspection. Oversized and zero-window requests were rejected.

<a id="フレーズ試聴を保存せずに長さと音量を測る"></a>
## Measure a Phrase audition without saving its WAV

The Phrase audition can now report duration and per-channel peak and RMS through the standalone Portable DSP inspector. Windows matched temporary PCM16 and PCM24 measurements to independently inspected saved WAVs and preserved the Score and saved audio.

<a id="フレーズ試聴のwav形式をレンダー前に確認する"></a>
## Check the WAV output before rendering a Phrase excerpt

The Phrase audition gained an output description that reads the MCP voice pool's advertised WAV format. On Windows, the reported PCM16 and PCM24 settings matched actual rendering while the query preserved both the Score and any existing WAV.

<a id="ノートから音を合成する前にwav出力形式を確認する"></a>
## Discover the output WAV format for synthesized notes

The three sine WAV tools expose the output encoding by requested bit depth and the classic PCM format tag. Windows CLI defaults and MCP requests for packed PCM24 matched the generated WAV headers.

<a id="c-abiを使う音声処理のwav形式を事前に確認する"></a>
## Discover WAV profiles for the C ABI file effects

The C ABI WAV file effects expose the accepted widths and output encoding through CLI and MCP. On Windows with Python 3.12, the MCP band-pass test processed all three extensible widths and matched the advertised output format to the written WAV headers.

<a id="wavを組み合わせる前に2つの入力の互換性を確認する"></a>
## Check WAV input compatibility before combining files

The standalone WAV tool reports the fields that must match for stereo join and concatenation. The Windows MCP check inspected both inputs and predicted that stereo join would reject different frame counts while concatenation would accept them.

<a id="portable-dspのwav処理を呼ぶ前に出力形式を確認する"></a>
## Check Portable DSP WAV output formats before invoking a tool

WAV-writing operations expose their format tag, channel counts and encoding map in the CLI, local JSON tool and MCP. Input with 24 valid bits in a 32-bit container yields classic packed PCM24. Windows CLI and MCP checks compared the advertised mapping with generated WAV headers.

<a id="portable-dspのwavツールで有効ビット数と格納幅を照会する"></a>
## Discover Portable DSP WAV valid bits by container width

The standalone WAV CLI and MCP expose the accepted valid-bit counts by container width for extensible integer PCM. The supported pairs are 16 in 16, 24 in 24 and 24 in 32. The metadata drove tests of mono and stereo inputs, which also confirmed that an input with 32 valid bits does not create an output file.

<a id="portable-dspのwavツールで入力のチャンネルマスクを照会する"></a>
## Discover the Portable DSP WAV input channel masks

The standalone WAV CLI and MCP now advertise accepted WAVE_FORMAT_EXTENSIBLE input masks. Mono reports 4 and stereo reports 3, and stereo-only tools and mono-input stereo join advertise the applicable layouts. Windows CLI and MCP checks confirmed an unsupported mask does not create an output file.

<a id="外部daw向けにmcp再オープンの検証手順を追加"></a>
## Add external DAW evidence for MCP reopening

An offline checker verifies external MCP replies and two OSTFP exports. It checks proposals that were valid before the gate, the reopened session identity, the saved state bindings for both devices and the exact winning OSTFP bytes. The Windows reference ran in both SQLite journal modes. Measured evidence from an independent DAW is still needed.

The external checker now also covers an MCP session that closed after failed native rollback. It verifies that the old connection cannot discover, read or edit and that a new connection retains the latest OSTFP. The Windows reference verified both reopening cases with SQLite rollback journal and WAL.

The checker also covers a closed MCP session whose attempted write never committed. It compares the OSTFP before the edit, after closure and after reopen and verifies that the reopened value matches the original. The Windows reference tested both SQLite rollback journal and WAL.

External host evidence can now verify a fresh Apply and its Undo after reopening. Receipts and catalogs show values and revisions. The verifier checks that only the target device's saved state changes and that Undo restores the exact reopened OSTFP. The Windows reference verified both SQLite journal modes.

The external checker also compares untouched OSTFP members, including the Score and recorded audio, byte for byte across Apply. Windows reference evidence rejected a valid OSTFP with a changed Score or WAV even after updating the digests.

The external MCP checker also compares unrelated settings within Manifest and Production Session. Changes are limited to the target state digest and byte length plus the resulting Production Session digest. Reformatting JSON passed, while changing an unrelated channel gain or the Manifest title was rejected.

<a id="応答前に別の保存が入っても二つの成功記録を保つ"></a>
## Keep both save receipts when a newer save precedes the reply

The test committed an Apply, committed another save through a separate connection, then lost the first response. The old MCP session required reopening when native rollback failed. The new session loaded the latest OSTFP and value. Storage retained both success receipts, and Undo of the earlier Apply could not overwrite the newer OSTFP. Windows VST3 and CLAP passed with both SQLite rollback journal and WAL.

The reference fix prevents an edit preview on another plug-in after successful native rollback still leaves the project needing reopen. All instances give the same reopen result for new previews and Apply, and the last published catalog remains readable. Windows VST3 and CLAP passed in both SQLite rollback journal and WAL.

<a id="mcpの再接続で失敗した編集の応答記録を照合する"></a>
## Check an interrupted edit receipt after MCP reconnect

After both the Apply save and native rollback failed, the MCP host process exited and a new host reopened the same OSTFP. The failed Apply had no success receipt, and proposals addressed to the old session were rejected. A fresh proposal could save, and Undo restored the previous OSTFP byte for byte. Windows VST3 and CLAP passed with both SQLite rollback journal and WAL.

When the Undo save and native rollback failed, reconnecting MCP retained the previously committed Apply and its OSTFP. Storage held the successful Apply receipt and no successful Undo receipt. A new MCP connection inherited neither the earlier session’s replies nor its Undo history. Both SQLite rollback journal and WAL passed.

<a id="適用undoの保存に失敗し復元できないセッションを閉じる"></a>
## Close the session if a failed Apply or Undo cannot roll back

When a saved Apply or Undo failed and its native plug-in could not roll back, the reference host raised an exception and kept catalog and Project Sync access open. It now returns a reopen-required status and closes existing clients and subscriptions. Eight native Windows VST3 and CLAP Apply and Undo cases passed, with values recovered from the last committed OSTFP.

Eight Windows VST3 and CLAP Apply and Undo cases verified the same reopen response and session closure if the rollback fails after write access is revoked between native staging and saving. The existing MCP tests for successful rollback passed with both SQLite rollback journal and WAL.

<a id="閉じたセッションから外部クライアントが編集できないことを確認"></a>
## Verify that an external client cannot edit a closed session

A previously connected JSON-pipe client checked six replies. After shutdown it received an empty instance list and a null catalog, and preview, Apply, receipt lookup and Undo were denied. The four native Windows VST3 and CLAP cases also matched the published JSON Schema.

<a id="プラグイン状態を復元できないときはセッションを閉じる"></a>
## Close a session when plug-in state rollback fails

The test injected an adapter failure after a native Boolean or choice restore, followed by a rollback failure. The reference host closed catalog, edit, and existing Project Sync access. A fresh session reopened the saved OSTFP and restored both instances’ values and audio. Four Windows native VST3 and CLAP cases passed.

<a id="再同期中に新しい保存があれば最新のostfpを開き直す"></a>
## Reopen the newest OSTFP after a save overtakes reload

A second host saved a newer revision while a live plug-in was loading Boolean or choice state. The host restored its previous native state and audio without publishing the overtaken revision. A fresh session reopened the OSTFP and matched both instances’ typed values and audio to the latest save. Four Windows VST3 and CLAP cases passed.

<a id="プラグイン状態の取り込みに失敗しても再試行できる"></a>
## Retry a failed plug-in state reload

The test simulated an adapter reporting failure after loading native state. The host recovered the prior state and audio. It preserved the saved OSTFP and Project Sync revision and published a new revision only when retry succeeded. Four native Windows VST3 and CLAP Boolean and choice cases passed.

<a id="保存直前に競合したプラグイン編集を取り消す"></a>
## Roll back a plug-in edit that loses at save time

A second host saved an Undo after the first host wrote a Boolean or choice to its plug-in. The first edit was rejected, native state and audio were restored, and the saved OSTFP was preserved. The rejected edit left no Apply receipt or active Undo. Reconciliation loaded the second host’s Undo. Four native Windows VST3 and CLAP cases passed. The earlier confirmation-stage conflict passed both native AUv3 cases in macOS CI.

<a id="保存の競合後に型付きのプロジェクト状態を再同期"></a>
## Resynchronize typed project state after a competing save

The other host’s earlier save was preserved. The proposal awaiting confirmation was refused without a native write, save or receipt. Project Sync and audio after reconciliation were checked in four native VST3 and CLAP cases and simulated AUv3.

<a id="真偽値選択肢の編集をostfpに保存して照合"></a>
## Save and verify Boolean and choice edits in OSTFP

Four native VST3 and CLAP tests on Windows verified reopening the edited OSTFP, preserving types in Project Sync, keeping the peer device state and audio, and restoring the exact original ZIP on Undo. Both native AUv3 cases passed the same save, reopen and Undo checks in macOS CI.

<a id="auv3の真偽値選択肢の参照試験を追加"></a>
## Add AUv3 Boolean and choice reference replays

The adapter maps existing gain values to Boolean and choice values. The replay checks common-host edit and Undo, fresh-instance restore and unchanged peer PCM. The simulated AUv3 sequence and all four native VST3 and CLAP tests passed on Windows. Both live AUv3 cases passed on macOS CI.

<a id="配布ciで検出したapi例の行リンクを再生成"></a>
## Regenerate API example line links flagged by distribution CI

The external pipe check moved the Python API reference example lines. The links were regenerated with Python 3.13.9, the CI version, and applied to the four reading editions.

<a id="共通ホストで真偽値と選択肢の編集undoを検証"></a>
## Verify Boolean and choice edits and Undo in the shared host

Connected Boolean and choice edits for VST3 and CLAP to the shared JSON pipe host. Four native tests confirmed value and audio restoration, no duplicate applies on retry, and state restore on a fresh instance.

<a id="編集の前にプラグイン一覧とカタログの一致を確認"></a>
## Check plug-in discovery against the catalog before editing

Reference clients match the instance ID, format and product ID, and compare the project revision across both devices. Five mismatches were rejected before editing. The Windows VST3 and CLAP pipe and MCP tests verified edit and Undo.

<a id="プラグイン一覧の応答スキーマを共通化"></a>
## Share the reply schema for the plug-in instance list

Published the instance-list reply shape over the JSON pipe and MCP. The JavaScript reference pipe test and the Windows native VST3 and CLAP MCP replay passed.

<a id="ostf-toolsのプラグイン形式の対象を更新"></a>
## Update the OSTF Tools plug-in format scope

The development scope is VST3, CLAP and AU. AAX was removed from the proposal and roadmap.

<a id="直接組み立てたostf-tools提案の改訂を検証"></a>
## Validate the revision of a directly constructed OSTF Tools proposal

Fixed Python accepting a boolean revision. TypeScript and Python agreed on seven revision cases for directly constructed proposals and on the existing proposal decisions.

<a id="overviewに音楽生成とプラグイン設定の図を追加"></a>
## Illustrate music generation and plug-in settings in the Overview

The four reading editions show how Music Generation creates and adopts candidates, and how a host loads VST3, CLAP or AUv3 and lets clients query, apply, save and undo parameter changes.

<a id="sdk-0120の正式公開"></a>
## OSTF SDK 0.12.0 published

Distribution tests passed on Windows, Ubuntu and macOS. All five GitHub Releases assets were downloaded and matched the byte counts and SHA-256 digests verified before publication. [SDK 0.12.0 publication record](../../../releases/receipts/SDK-0.12.0.json)

<a id="sdk-0120の公開準備"></a>
## Preparing SDK 0.12.0 for release

Updated the four reading paths and the Overview and regenerated the API reference from the public declarations. The TypeScript build and type check, 145 JavaScript tests and 116 Python tests passed locally. Next, verify distribution from the release commit and the assets on GitHub.

<a id="同じチャンネルのvst3-2台を実際に保存して照合する"></a>
## Verify two VST3 instances saved on one channel

The Windows trial used two instances of one VST3 product and verified eight OSTFP exports with both devices on the same channel, during the run and offline. The checker detected a report with consistently swapped device IDs. The formal release remains on hold.

<a id="同一製品のauv3を2台挿した場合の保存状態を検査する"></a>
## Check saved state for two instances of the same AUv3 product

The macOS trial with two instances of one AUv3 product now requests eight OSTFP exports. A synthetic trial with both devices on the same channel detected state misrouting when their bindings were swapped. The formal release remains on hold.

<a id="auv3とclapの保存状態をmacosとubuntuで照合する"></a>
## Check saved AUv3 and CLAP state on macOS and Ubuntu

Configured the macOS AUv3 and CLAP reference trial to export eight OSTFPs, including intermediate saves, and Ubuntu to recheck state per device. The formal release remains on hold.

<a id="編集対象以外のプラグイン状態が変わらないことを照合する"></a>
## Verify that saved plug-in state changes only on the edited device

Windows VST3 and CLAP saved OSTFP exports before the first Apply and right after the second. The live and offline checks confirmed that each edit changes only the targeted device's native state, and regressions rejected unintended changes. The formal release remains on hold.

<a id="sqliteから書き出したostfpをオフラインで検証する"></a>
## Verify OSTFP exports from SQLite offline

The Windows VST3 and CLAP reference host exported six saved OSTFPs from SQLite. Device bindings were verified during the run and offline. The checker also rejected a missing export and an OSTFP from another stage. The formal release remains on hold.

<a id="直接保存したostfpからデバイスの紐付けを確認する"></a>
## Verify device bindings from directly saved OSTFP files

The checker compares the device IDs reported by the external host with Production in the directly saved OSTFP. The Windows VST3 and CLAP reference trial verified product identity and bound native state. The formal release remains on hold.

<a id="外部ホストのカタログ応答を操作前に検証する"></a>
## Validate external host catalog replies before further operations

The external host conformance checker applies the same validation to live catalog replies and recorded evidence. Duplicate JSON members, unsupported catalogs and replies for the wrong instance prevent the next request. The Windows VST3 and CLAP reference trial passed. The formal release remains on hold.

<a id="同じostfpを開き直す試験で再試行前にカタログを照合する"></a>
## Validate same-OSTFP reopen catalogs before retry

The same-OSTFP reopen trial now validates both device catalogs before previewing and retrying an old proposal across sessions. The Windows VST3 and CLAP reference hosts passed the live and offline replay. The formal release remains on hold.

<a id="ostf-toolsの再読込後にカタログを照合する"></a>
## Validate OSTF Tools catalogs immediately after reopening

When reopening the saved OSTFP and the checkpoint after Undo, the checker validates both catalogs before requesting a receipt or another edit. The Windows VST3 and CLAP reference hosts passed the replay. The formal release remains on hold.

<a id="portable-dspのclapサンプルとゲイン制御を4言語化"></a>
## Review the Portable DSP CLAP examples and gain control in four languages

Added four-language coverage of CLAP state, planar buffers and frame-level gain control. Eleven Windows host and independent validator tests passed on freshly built CLAP examples. The formal release remains on hold.

<a id="portable-dspのwav編集とチャンネル操作を4言語化"></a>
## Review Portable DSP WAV editing and channel operations in four languages

Added four-language coverage of fades, trimming, DC correction, channel operations, concatenation, reversal, silence padding and polarity inversion. Nineteen relevant PCM16 and PCM24 checks passed against the current Windows WAV CLI. The formal release remains on hold.

<a id="portable-dspの波形比較切り出し正規化を4言語化"></a>
## Review Portable DSP waveform comparison, extraction and normalization in four languages

Added four-language coverage of peak-based extraction, SVG waveforms, before-and-after comparisons, and PCM16 extraction and normalization. The formal release remains on hold.

<a id="portable-dspの区間別wav測定を4言語化"></a>
## Review Portable DSP windowed WAV measurements in four languages

Added four-language coverage for Mid/Side, stereo similarity, DC offset, RMS, PCM16 limits, peak positions and extraction. The formal release remains on hold.

<a id="インストール済みc-abiからwav処理と解析を照合する"></a>
## Verify WAV processing and analysis with the installed C ABI

Added four-language entries for Python fixed gain and delay and analysis of the output through MCP. Tests against the current Windows DLL compared PCM24 filtering and WAV analysis in a separate process. The formal release remains on hold.

<a id="portable-dspのc-abiとフィルターの対応範囲を4言語化"></a>
## Review Portable DSP C ABI and filter coverage in four languages

Added four-language catalog entries for fixed gain and delay, one-pole low-pass, biquad and FIR, and support through C, Python and MCP. The formal release remains on hold.

<a id="portable-dspのwav入出力と外部接続を4言語化"></a>
## Review Portable DSP WAV and external client documentation in four languages

Added four-language catalog entries for standalone WAV gain, CLI capability discovery, Python, local JSON and MCP clients, and WAV analysis. The formal release remains on hold.

<a id="トラックフリーズの保存と解除の検証記録を4言語化"></a>
## Review Track Freeze save and unfreeze evidence in four languages

Added four-language catalog entries for Track Freeze rerender, replacement and all-track unfreeze. The Node.js and Python references agreed across 16 saved stages and three competing saves. The formal release remains on hold.

<a id="sdk対応範囲計画の同時保存とトラックフリーズを4言語化"></a>
## Review concurrent saves and Track Freeze in four languages

Added offline Project Sync evidence, concurrent operation-ID conflicts, Editing Profile, and Track Freeze verification to the four-language catalog. Formal release remains on hold.

<a id="編集送信前に2台の開始時カタログを照合する"></a>
## Verify both opening catalogs before sending an edit

The OSTF Tools checkpoint checker verifies that both devices in a new host process refer to the same project and report the expected opening revision and gains before the first edit. Windows VST3 and CLAP references passed save, reopen, Undo and evidence replay. The formal release remains on hold.

<a id="sdk対応範囲計画の音高専用購読とwal保存競合を4言語化"></a>
## Review pitch-only subscriptions and WAL save conflicts in four languages

Added pitch-only subscription replacement, title and velocity saves, WAL conflict and retry, and reopened-session authorization coverage to the four-language catalog. Formal release remains on hold.

<a id="sdk対応範囲計画のローカル通信とwalのundoredoを4言語化"></a>
## Review local transport and WAL Undo and Redo in four languages

Added local pipe and MCP editing, AU opening-value restoration, and WAL save, Undo, Redo, and notice scope evidence to the four-language catalog. Formal release remains on hold.

<a id="sdk対応範囲計画の保存引き継ぎとsqlite分離を4言語化"></a>
## Review cross-process saves and SQLite isolation in four languages

Added evidence for cross-language handoffs of saved edits, receipt recovery, SQLite reader isolation and WAL rollback to the four-language catalog. Formal release remains on hold.

<a id="sdk対応範囲計画の遅延通知とビュー生成の復旧を4言語化"></a>
## Review delayed notices and view recovery in four languages

Added evidence for delayed Project Sync notices, stale reply rejection, retries after view projection failures, and saved state during Undo and Redo to the four-language catalog. Formal release remains on hold.

<a id="sdk対応範囲計画のproject-sync再接続と競合を4言語化"></a>
## Review Project Sync reconnection and conflicts in four languages

Added reload and subscription replacement, delayed notices and replies, proposals after reconnect, and save-conflict-after-Redo evidence to the four-language catalog. Formal release remains on hold.

<a id="sdk対応範囲計画の共有セッションとproject-syncを4言語化"></a>
## Review shared sessions and Project Sync in four languages

Added audio-bearing OSTFP retry and recovery, subscription grant replacement, Project Sync snapshot refresh and storage revision carry-forward coverage to the four-language catalog. Formal release remains on hold.

<a id="sdk対応範囲計画のclap音源とdaw拡張接続を4言語化"></a>
## Review CLAP instruments and DAW extension connections in four languages

Added CLAP host tests, AI connection and cancellation recovery, and DAW extension shared-session and SQLite save evidence to the four-language catalog. Formal release remains on hold.

<a id="sdk対応範囲計画の独立音源とボイスプールを4言語化"></a>
## Review standalone instruments and voice pools in four languages

Added standalone sine instruments, voice pools, delay routing and C ABI, Python, and MCP evidence to the four-language catalog. Formal release remains on hold.

<a id="sdk対応範囲計画のコンプレッサーと先読みリミッターを4言語化"></a>
## Review compression and lookahead limiting in four languages

Added standalone compression, Source Tick frame mapping, clipping, and WAV, MCP, and CLAP lookahead and latency evidence to the four-language catalog. Formal release remains on hold.

<a id="sdk対応範囲計画のフレーズ試聴とostfp保存を4言語化"></a>
## Review phrase audition and OSTFP saves in four languages

Added multi-bar generation, audition range, part and velocity selection, PCM24 and OSTFP audition, and saves that preserve production settings to the four-language catalog. Formal release remains on hold.

<a id="sdk対応範囲計画のオフライン生成とprovider連携を4言語化"></a>
## Review offline generation and Provider integration in four languages

Added minor harmony, meter-specific melody, bass, rhythm and phrases, local Provider exchange, and generated harmony audition coverage to the four-language catalog. Formal release remains on hold.

<a id="sdk対応範囲計画のwavフィルターとオフライン生成を4言語化"></a>
## Review WAV filters and offline generation in four languages

Added WAV filter formats and measurements, the bell EQ OSTFP comparison, and offline harmony and rhythm meter, ending and seed coverage to the four-language catalog. Formal release remains on hold.

<a id="sdk対応範囲計画のfirと単体フィルター処理を4言語化"></a>
## Review FIR and standalone filters in four languages

Added FIR resources and WAV coverage, 5.4 projection comparisons, limiting and compression, and standalone filter evidence to the four-language catalog. Formal release remains on hold.

<a id="sdk対応範囲計画の保存点同期と演奏順の対応を4言語化"></a>
## Review saved-point synchronization and playback scope in four languages

Added four-language records for saved-point refresh and conflicts, playback and note queries by SDK version, C++ and Rust resource identification, and Portable DSP coverage. Formal release remains on hold.

<a id="sdk対応範囲計画のオートメーションと保存レーンを4言語化"></a>
## Review automation and saved lanes in four languages

Added evidence for step proposals, saved point insertion and removal, synchronization during conflicts, and native tempo and seek tests to the four-language catalog. Formal release remains on hold.

<a id="sdk対応範囲計画の初回保存復旧と型付き編集を4言語化"></a>
## Review first-save recovery and typed edits in four languages

Added evidence for interrupted first-save recovery, synchronization after conflicts, replay of saved edits and Undo, and CLAP and VST3 Boolean and choice cases to the four-language catalog. Formal release remains on hold.

<a id="sdk対応範囲計画のmcp保存undoと中断復旧を4言語化"></a>
## Review MCP checkpoint, Undo and interruption recovery in four languages

Added four-language evidence for save denial after grant revocation, Undo retries, direct OSTFP save and interruption recovery, and offline evidence verification. Formal release remains on hold.

<a id="sdk対応範囲計画の操作権限と混在形式の検証記録を4言語化"></a>
## Review permissions and mixed-format coverage in four languages

Added evidence for catalog refresh, proposal and Undo grants, request retries, and mixed VST3, CLAP, and AUv3 trials to the four-language catalog. Formal release remains on hold.

<a id="sdk対応範囲計画のportable-dspとカタログ更新を4言語化"></a>
## Review Portable DSP and catalog refresh coverage in four languages

Added evidence for the Portable DSP C ABI and MCP audition, VST3 and CLAP catalog refresh, and permission- and revision-scoped proposals and Undo to the four-language translation catalog. Formal release remains on hold.

<a id="sdk対応範囲計画のmcpとオフライン音声処理を4言語化"></a>
## Review MCP and offline audio coverage in four languages

Added evidence for saved AUv3 edits over MCP, timed steps and ramps, chunked PCM retrieval, and standalone Portable DSP audition to the four-language translation catalog. Formal release remains on hold.

<a id="sdk対応範囲計画の状態復元とauv3の検証記録を4言語化"></a>
## Review state restoration and AUv3 coverage in four languages

Added reference results for plug-in state save and reload, typed parameters, AUv3 immediate edits and SQLite Undo to the four-language catalog. Formal release remains on hold.

<a id="sdk対応範囲計画のプラグイン編集と保存の検証記録を4言語化"></a>
## Review plug-in edit and save evidence in four languages

Added reference results for single- and multi-plug-in edits, Project Sync subscriptions, OSTFP save and reload, and rollback on conflicts to the four-language translation catalog. Formal release remains on hold.

<a id="独立dawでostf-toolsの保存とundoを照合する手順を追加"></a>
## Document how to verify Tools save and Undo in an independent DAW

The four reader guides now describe the reference input and the independent DAW adapter duties. The revision 6 Windows and macOS mixed-host checks passed save, restart and Undo in CI. Independent DAW execution remains unverified. Formal release remains on hold.

<a id="ostf-toolsの初回適用前に保存先のデバイスを照合"></a>
## Verify saved device bindings before the first Tools Apply

The first Apply and save-failure trials now check the instance listing and saved device IDs before sending proposals. Windows VST3 and CLAP passed revision 6 save and evidence replay, which rejected traces with the two saved bindings swapped. Revision 5 evidence also verified. Formal release remains on hold.

<a id="ostf-toolsの再起動試験で提案前の公開範囲を照合"></a>
## Check instance visibility before proposals after a Tools restart

Both sessions in the same-checkpoint reopen trial now check the instance listing before sending proposals. Windows VST3 and CLAP passed revision 5 save and evidence replay. Both sessions rejected an extra instance. Revision 4 request order also verified. Formal release remains on hold.

<a id="ostf-toolsのauv3clap混在試験で公開範囲を検査"></a>
## Check instance visibility in the mixed AUv3 and CLAP Tools test

The prior Windows CI passed the VST3 and CLAP save and evidence checks. The mixed AUv3 and CLAP test now checks instance visibility, and Linux rechecks the evidence produced on macOS. CI results for this change are pending. Formal release remains on hold.

<a id="ostf-toolsの保存試験で公開インスタンスを照合"></a>
## Verify visible instances in the OSTF Tools save test

The shared checker adds an option to require exactly two visible instances. JavaScript reference and evidence verification detected extra instances at initial discovery and on restart after Undo. Independent DAW verification is pending. Formal release remains on hold.

<a id="sdk対応範囲計画のpcm24処理とclapノート音量を4言語化"></a>
## Review PCM24 processing and CLAP note volume in the coverage plan

Added standalone WAV polarity inversion, DC correction, PCM24 container compatibility, extraction, joining, crest factor and CLAP note volume to the four-language translation catalog. Formal release remained on hold.

<a id="sdk対応範囲計画の冒頭の検証記録を4言語化"></a>
## Review opening SDK coverage evidence in four languages

Added the opening SDK coverage evidence on standalone WAV processing, OSTF Tools reply validation and Distributed Session receipt lookup to the four-language translation catalog. Formal release remained on hold.

<a id="ライセンス方針とサンプル一覧の翻訳を補完"></a>
## Complete license policy and example index translations

Four reader editions now include the Portable DSP and CLAP example license notices and links to the external OSTF session examples. Formal release remained on hold.

<a id="ostf-toolsの応答検証と複数形式の試験手順を4言語化"></a>
## Review OSTF Tools reply validation and mixed-format tests in four languages

Regenerated the Parameter Catalog reply schemas and the mixed VST3, CLAP and AUv3 reference procedures in four languages. Formal release remained on hold.

<a id="進捗アーカイブ021の全100件を4言語の索引に掲載"></a>
## List all 100 archive 021 entries in the four language indexes

Records 2093–2100 on distributed SDK revalidation, Portable DSP WAV input checks and four-bar generation after an intro were translated. All 100 archive 021 entries were added to the four indexes. Formal release remained on hold.

<a id="進捗アーカイブ021の配布sdk54互換出力即時編集を4言語化"></a>
## Review archive 021 distribution, 5.4 export and immediate edit

Records 2083–2092 on distribution CI evidence and offline revalidation, 5.4-compatible FIR playback, external host operation discovery and immediate-edit profile entered the four-language translation catalog. Formal release remained on hold.

<a id="進捗アーカイブ021のマルチフォーマット設計とportable-dsp配布を4言語化"></a>
## Review archive 021 multiformat design and Portable DSP distribution

Records 2073–2082 on OSTF Tools multiformat design, standalone Portable DSP distribution and CLAP and VST3 save, restart and Undo verification entered the four-language translation catalog. Formal release remained on hold.

<a id="進捗アーカイブ021のtrack-freeze音楽生成musicxmlを4言語化"></a>
## Review archive 021 Track Freeze, music generation and MusicXML

Records 2063–2072 on Track Freeze, the music generation API and checking MusicXML tempo and recording timings entered the four-language translation catalog. Formal release remained on hold.

<a id="進捗アーカイブ021のwalとproject-sync証跡を4言語化"></a>
## Review archive 021 WAL and Project Sync evidence

Records 2053–2062 on WAL saves and sync, native VST3 Project Sync evidence, separate-process reload and Linux revalidation entered the four-language translation catalog. Formal release remained on hold.

<a id="進捗アーカイブ021の直接保存と中断復旧を4言語化"></a>
## Review archive 021 direct save and interruption recovery

Records 2043–2052 on direct OSTFP save, initial-save and Undo interruption recovery, Project Sync retries and receipt verification entered the four-language translation catalog. Formal release remained on hold.

<a id="進捗アーカイブ021のparameter-catalogとproject-syncを4言語化"></a>
## Review archive 021 Parameter Catalog and Project Sync

Records 2033–2042 on persisted automation, the Parameter Catalog, Project Sync subscription and recovery and the shared multiformat contract entered the four-language translation catalog. Formal release remained on hold.

<a id="進捗アーカイブ021の承認中の競合と再起動検証を4言語化"></a>
## Review archive 021 approval conflicts and restart checks

Records 2025–2032 on rejecting stale proposals, edit conflicts during approval, reopening the same saved version and timed rendering entered the four-language translation catalog. Formal release remained on hold.
