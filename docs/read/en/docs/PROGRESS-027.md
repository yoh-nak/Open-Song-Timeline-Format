<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-027.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-027.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-027.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-027.md)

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

[All entries](PROGRESS.md) · 2601–2700

<a id="coreとtool参照をホスト内で同じ改訂として保存"></a>
## Save Core and its Tool reference in the same host revision

The prototype stores Core bytes and their companion JSON together in the existing SQLite checkpoint. The test covers competing saves, Undo from an outdated revision, retrying the same request and reopening both members of the saved pair.

<a id="coreとtool参照の保存が途中で止まった場合を検証"></a>
## Compare the current files with the previous and intended pairs. If only one file was changed and the other still matches the previous pair, report the pending replacement. Bytes outside both versions produce a conflict. This check classifies the candidates and preserves the input files.

Check an interrupted save of Core and its Tool reference

<a id="隣接するtool参照と単体coreの結び付けを検証"></a>
## The experimental companion records the SHA-256 of the standalone Core bytes. Moving or renaming the pair preserves the match. Replacing the Core under the same name reports a mismatch before any reference is used. The official OSTFP companion role and save update contract remain draft decisions.

Test the link between an adjacent Tool reference and standalone Core

<a id="toolが未導入の状態で別の編集を保存"></a>
## Save a separate project edit while the Tool is unavailable

Both SDKs edited the title in standalone Core and OSTFP, reopened the result in another directory and verified that the adjacent test JSON retained the Tool reference and settings byte for byte. When the test placed the reference inside an OSTFP, both SDKs could read it, but their existing write paths refused the save and preserved the original.

<a id="同じtoolの標準入出力を2つの参考ホストで照合"></a>
## Compare a Tool over standard input and output in two reference hosts

The Python and JavaScript reference hosts each connect to the Tool installed in the same temporary package. For standalone Core and OSTFP the tests compare request and proposal contents, preview, save and Undo, refusal and response ID mismatch.

<a id="標準入出力で編集案を受け取りプレビューとundoを確認"></a>
## Receive an edit proposal over stdio and verify preview and Undo

The host receives a velocity proposal over the initialized connection and applies it through the existing Editing Profile reference host. Standalone Core and OSTFP tests cover preview cancellation, Apply, reopen, Undo, a declined proposal and an unmatched response ID.

<a id="独立したtoolと標準入出力で初期化"></a>
## Initialize an independent Tool over standard input and output

The reference host checks the chosen descriptor against the Tool ID, package version, runtime capabilities and settings schemas in its reply. The tests covered a split response, mismatches, invalid frames and an initialization timeout.

<a id="保存済みtool参照から互換候補を選ぶ"></a>
## Select a compatible package from a saved Tool reference

The prototype filters inventory candidates by Tool ID, version, settings schema and required edit operations. It selects a version from the highest-priority root with an eligible package and reports a conflict if the identity of equal-precedence packages is unverified.

<a id="記述子から環境に合う起動候補を確認"></a>
## Find the entry point for a target environment in the descriptor

The discovery prototype uses the existing SDK to read Editing Profile capabilities and filters entry points by OS, CPU and transport. It verifies that the entry names a regular file inside the package.

<a id="一時フォルダからostf-toolsの記述子を探索"></a>
## Discover OSTF Tools descriptors in temporary folders

The example scans the specified roots in priority order and checks the descriptor at the expected depth and the ID and version against its placement. It reports bad descriptors individually and continues to the other candidates. Executables are left unopened.

<a id="ostf-toolsの検索先案を3つのosの入力で確認"></a>
## Check proposed OSTF Tools search roots with inputs for three platforms

The discovery draft example builds its search order from the user root, the registered additional roots and the system roots. The test uses synthetic Windows known folders, macOS Application Support and Linux XDG inputs.

<a id="起動後に変わった能力で編集を要求しない場合を検証"></a>
## Verify when a change to live capabilities prevents an edit request

Hosts reject a Tool that drops an advertised host requirement or adds an unadvertised revision. A Tool may add a requirement, but the host withholds the edit when that requirement is unavailable. The test preserves both capability descriptions and checks the project and Undo history.

<a id="選択した編集に対応するtoolだけを起動"></a>
## Launch only a Tool that supports the selected edit

The reference hosts check the shared revision, operation, target and required host features before launch. They use the same conditions to check live capabilities before requesting an edit.

<a id="不正な事前の能力宣言をtool起動前に拒否"></a>
## Reject invalid capability declarations before starting the Tool

Both reference hosts reject offers with missing fields, declarations larger than 64 KiB and duplicate operation-target pairs before starting the Tool. Both standalone Core and OSTFP retain the project and Undo history.

<a id="apiリファレンスの生成差分を一度に報告"></a>
## Report generated API reference differences together

One check reports changed, missing and obsolete generated API reference files. It displays the affected filenames and the regeneration command.

<a id="sdk配布検証の実例リンクとwav引数試験を修正"></a>
## Fix example links and the WAV argument check in SDK distribution verification

Regenerated API reference links point to the same reference-host calls in all four reading editions. The Portable DSP WAV audition test checks that the CLI rejects a zero-frame measurement window during argument validation.

<a id="未宣言の実行時操作が加わった場合は提案を要求しない"></a>
## Stop before requesting an edit when runtime adds an unadvertised operation

The reference hosts compare the prelaunch and live capability descriptions. A Tool adding an operation cannot receive an edit request. A control verifies that a narrower offer can still apply an edit and undo it.

<a id="事前の能力宣言を実行時に広げていないか照合する"></a>
## Check that runtime capabilities stay within the prelaunch offer

The Editing Profile preflight example can now check whether the runtime description only narrows the prelaunch offer. It reports added revisions, new operation-target pairs and relaxed host requirements.

<a id="事前に対応していた操作を実行時に拒否するケースを検証する"></a>
## Verify when the live Tool withdraws a prelaunch offer

The test starts with an eligible prelaunch capability declaration and a live Tool without a common revision. It retains both descriptions and checks that the host sends no edit request and preserves the project.

<a id="toolを起動する前に既存のediting-profile能力を照合する"></a>
## Check existing Editing Profile capabilities before launching a Tool

An offline example reads host and Tool capability JSON and reports whether the selected operation and target agree at revision 1. A saved describe reply can be compared with the prelaunch result.

<a id="toolが実際に返した能力記述子を保存する"></a>
## Retain the capability descriptors actually returned by Tools

The standard-I/O check can retain the descriptor bytes both reference hosts received. Offline replay checks editing eligibility from the revision, operation, target and host features.

<a id="不正なtool記述子は編集を始める前に拒否する"></a>
## Reject an invalid Tool descriptor before editing

The JavaScript and Python reference hosts now exercise rejection of a Tool descriptor with an invalid revisions field. They return a diagnostic without sending a proposal request or changing storage or Undo.

<a id="異なるtoolの編集結果を保存済み記録で比較する"></a>
## Compare retained editing results from different Tools

The comparison validates two standard-I/O captures before comparing editing requests, proposals, preview, saving, reopening and Undo outcomes.

<a id="外部toolを同じediting-profileの試験に接続する"></a>
## Connect an external Tool to the same Editing Profile test

The standard-I/O checker now accepts a caller-provided Tool interpreter and script. It records both hashes and supports offline verification of the same editing contract.

<a id="python製の参照toolを2つのホストで動かす"></a>
## Run the Python Tool against both reference hosts

A Python reference Tool now runs over standard I/O. JavaScript and Python hosts use the same editing contract for note velocity, note splits and scale additions.

<a id="接続先の対応リビジョンや対象が合わないときに編集を止める"></a>
## Refuse a Tool without a shared revision or matching target

Standard-I/O Editing Profile verification now includes Tools with no shared revision or no matching operation target. Both hosts must withhold the edit request and preserve the project and Undo state.

<a id="標準入出力の証跡にホストの起動スクリプトを結び付ける"></a>
## Bind standard-I/O evidence to the host entry script

The checker can record the SHA-256 of the entry script passed to the external host executable. Offline verification can check the supplied script against that record.

<a id="windowsをediting-profileの標準入出力検証に加える"></a>
## Add Windows to standard-I/O Editing Profile checks

Distribution checks for preview, Apply, Undo and SQLite persistence now include Windows. Evidence verification can also check the Git commit and the checker and Tool digests.

<a id="試聴wavを書き出さずにエフェクトの測定値を取得する"></a>
## Measure audition effects without saving a WAV

The audition client now has a measurement-only mode. Gain and low-pass plans return peak and RMS over the same MCP path, with optional frame windows.

<a id="保存済みゲインレーンの試聴でも入力を照合する"></a>
## Check the preview inputs for saved gain-lane auditions

The saved gain-lane audition measures peak and RMS over local MCP, then checks the same WAV, gain plan and frame range at export. The measurements are included in the audition report.

<a id="生成フレーズのローパス書き出しに測定結果を引き継ぐ"></a>
## Bind a generated Phrase audition export to its low-pass preview

The audition client previews the low-pass effect over local MCP and checks the WAV, cutoff plan and frame range when exporting. The audition report adds peak and RMS before and after filtering.

<a id="ローパスの測定を配布ジョブで保存再現する"></a>
## Capture and replay low-pass measurements in distribution jobs

Distribution jobs save the cutoff plan, input WAV and comparison report on three platforms, then verify them with an independent Linux build. Windows replay with a separate build matched four measurement windows and both render hashes and rejected a modified RMS value.

<a id="ローパス区間と全体レンダーを独立して照合する"></a>
## Verify a low-pass excerpt against a separate full render

A new example renders a low-pass excerpt and compares it with the same PCM from a separate full render. It recomputes the preview peak and RMS from WAV samples and returns measurements and hashes as JSON. Windows tests detected altered PCM and an altered window RMS.

<a id="24ビットwavのローパス測定と書き出しを照合する"></a>
## Compare low-pass measurements and exports for two 24-bit WAV encodings

The same cutoff plan processed both packed PCM24 and 24 valid bits in a 32-bit WAV container. Windows measured matching peak and RMS and produced matching PCM. Invalid padding after the measured range was rejected. The preview identifies the 32-bit input container.

<a id="ローパスの書き出しをプレビューの入力に結び付ける"></a>
## Bind low-pass exports to the preview inputs

CLI and MCP can verify the WAV, cutoff plan and source-frame range against the preview. Windows confirmed identical exports and no output when the plan or selection changed, or when the WAV changed before publication.

<a id="書き出す前にローパスのピークとrmsを測る"></a>
## Measure low-pass peak and RMS before exporting

The CLI and MCP now offer a read-only cutoff plan preview. On Windows they returned the same results, and their peaks and RMS matched the source and rendered PCM16. A bad change after the selected frames was rejected.

<a id="カットオフ変更を保ってローパスの区間を書き出す"></a>
## Export a low-pass excerpt with its scheduled cutoff changes

A low-pass cutoff plan now accepts a source-frame range. Windows confirmed that the excerpt used the preceding audio and cutoff changes and matched the same PCM slice from the full render.

<a id="保存したゲイン抜粋を配布ジョブで再現検証する"></a>
## Verify the saved gain excerpts in the distribution workflow

A single command can check archive files, compare the excerpt PCM with the full render and recompute window peaks and RMS. Windows replay passed with an independent library. Altered WAV or RMS data were rejected even with updated hashes. The distribution workflow replays all three platforms' captures with an independent Linux build.

<a id="ostfpゲイン抜粋の再現用ファイルを配布試験に残す"></a>
## Retain the saved gain excerpt as distribution replay evidence

The distribution tests now retain the WAVs, plan, preview, render result and checked input identities from the external MCP gain excerpt. The archive records the SHA-256 of each file.

<a id="確認済みのゲインプレビューから書き出す"></a>
## Render from a checked gain preview

Gain preview can return SHA-256 for the WAV and plan together with the selected frame range. Rendering can require the same inputs. Windows rejected changed files, plans and ranges and discarded a staged output when the WAV changed just before publication.

<a id="保存したostfpのゲイン計画を外部ツールで区間再現する"></a>
## Replay an excerpt from saved OSTFP gain automation in an external tool

The OSTFP gain plan spanning a tempo change was exported and sent to a standalone MCP adapter alongside PCM24 audio. On Windows the 12-frame export and its three measurement windows matched the corresponding audio in the full render.

<a id="選択したゲインプレビュー区間をwavに書き出す"></a>
## Save a selected gain-preview range as a WAV

The CLI and MCP can render the same source-frame range selected in the gain preview. On Windows a PCM24 excerpt starting during a ramp matched a slice of the full render. An out-of-range excerpt and an input truncated after the selection both prevented publication.

<a id="ゲインプレビューでwavの任意区間を測る"></a>
## Measure a selected WAV range in gain preview

Gain preview can now measure a range defined by a starting input frame and frame count. It follows the original timeline, including ramps that started before the range. Windows verified a PCM24 preview starting inside a ramp against the rendered WAV and rejected a range extending beyond the input.

<a id="linuxmacoswindowsのサイドチェイン記録を再現する"></a>
## Replay retained sidechain captures from Linux, macOS and Windows

The GitHub Actions distribution tests that require curve checksums passed on Linux, macOS and Windows. All 87 renders were reproduced from the downloaded archives using an independent Windows build. The platform observations and audio identities matched the hosted cross-platform comparison. [GitHub Actions](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48075718493/job/147527494471)

<a id="ゲインレンダーでクリッピングを拒否する"></a>
## Reject clipping during gain-plan rendering

Gain-plan rendering can stop before publishing when a sample must be clamped to the PCM bounds. Windows PCM16 and PCM24 checks removed the staged file after late clipping and successfully saved full-scale samples already within range.

<a id="ゲインプレビューでクリップしたサンプルを数える"></a>
## Count clipped samples in the gain preview

Gain preview can return counts of out-of-range PCM samples per channel for the whole file and for each window. Windows PCM16 and PCM24 tests returned zero for samples already within the limits and counted the samples clamped after amplification.

<a id="ゲインプランの測定を時間区間ごとに表示する"></a>
## Report gain-plan measurements in time windows

Gain-plan preview now offers fixed source-frame windows alongside whole-file peak and RMS values. The Windows PCM16 and PCM24 tests also checked a shorter final window against measurements made independently from the rendered WAV. Each response allows up to 256 windows.

<a id="ゲインプランの適用結果を保存前に測る"></a>
## Measure gain-plan results before saving

The CLI and MCP can apply a gain plan and return per-channel before and after peak and RMS values without writing a WAV. On Windows both agreed, and the results matched the rendered PCM16 and PCM24 samples including rounding and clipping.

<a id="mcpでゲインプランを事前検査する"></a>
## Preflight WAV gain plans through MCP

The CLI and MCP gain-plan preflight read the source PCM and check the schedule. They return the stream dimensions and the end boundary of the final event. Windows verified matching summaries and rejection of a ramp past the end without creating an output.

<a id="フレーム単位のゲインプランをmcpからレンダーする"></a>
## Render frame-addressed gain plans through MCP

Portable DSP gain plans can now be supplied through MCP. On Windows, a two-frame ramp starting at frame 1 produced the same WAV in one-frame MCP blocks and three-frame CLI blocks. A mismatched file length, a ramp beyond the end and a fractional frame position were rejected without an output.

<a id="配布用の再現試験で曲線チェックサムを必須にする"></a>
## Require curve checksums in distribution replay tests

The sidechain comparison can now require SHA-256 in every automated report. The workflow enables it both on individual platforms and in the cross-platform comparison. The default comparison can still verify older captures.

<a id="保存した測定レポートで曲線も照合する"></a>
## Verify the curve in the saved measurement report

Automated sidechain reports now record the curve SHA-256. Changing the saved events alone is rejected before replay. All 58 retained Linux and Windows renders were reproduced from older reports that lack the curve checksum.

<a id="測定レポートの入力wavをレンダーにも引き継ぐ"></a>
## Pass measurement input WAV identities to the renderer

The sidechain measurement client now passes both the program and detector WAV checksums to the renderer. A Windows MCP test replaced the detector before rendering. Both fixed and curve measurements rejected the changed file without publishing a WAV.

<a id="固定サイドチェインの入力をレンダー前に検査する"></a>
## Check fixed sidechain inputs before rendering

The fixed sidechain CLI and MCP now offer a read-only preflight. It validates PCM and checks that the sample rate and frame count match, then returns both WAV checksums. On Windows the CLI and MCP agreed, a mismatched detector sample rate was rejected, and the returned identities were accepted by the renderer.

<a id="固定設定のサイドチェインでも入力wavを照合する"></a>
## Check input WAVs for fixed sidechain compression

Fixed sidechain compression now accepts checked WAV identities through CLI and MCP. On Windows the two outputs matched, and a request with a mismatched detector identity was rejected. Fixed and automated replay both preserved saved output and reproduced all 58 Linux and Windows captures.

<a id="保存済みの検出wavを再レンダー時にも照合する"></a>
## Recheck the saved detector WAV during replay

Sidechain curve replay now passes the saved input WAV checksums to the renderer. On Windows, replacing the detector WAV after verification prevented replay and preserved the retained output. The independent Windows library reproduced all 58 outputs from the retained Linux and Windows captures.

<a id="事前検査のチェックサムをレンダー時に照合する"></a>
## Verify preflight checksums at render time

CLI and MCP sidechain rendering can now accept the input identities returned by preflight. On Windows, checked inputs rendered successfully, and changing the PCM or curve was rejected without publishing an output. A test that modified the detector during rendering also left no published WAV.

<a id="事前検査で入力wavと曲線のsha-256を取得する"></a>
## Report input WAV and curve SHA-256 during preflight

CLI and MCP curve checks can return WAV names, byte counts and SHA-256 digests, plus a digest of the original events. On Windows the digests matched independent calculation in CLI and MCP. JSON formatting kept the digest unchanged and event or WAV changes affected the corresponding digest. Inspection rejects a WAV changed during the check.

<a id="レンダー前に統合後のサイドチェイン曲線を取得する"></a>
## Read the merged sidechain curve before rendering

The read-only sidechain checker now optionally returns the merged changes. It retains declared dB values and omitted controls and produces one entry per changed frame. On Windows, the CLI and MCP checks passed and the plan returned by MCP rendered a WAV identical to the source plan.

<a id="レンダー前にwavとサイドチェイン曲線を検査する"></a>
## Check the WAV inputs and sidechain curve before rendering

The CLI and MCP can validate PCM, matching sample rates and frame counts, and event bounds and conflicts without creating a WAV. The result contains both input event count and the merged change-frame count. On Windows two events at one frame counted as one change, and out-of-range events and mismatched sample rates were rejected.

<a id="同じフレームの分割イベントをそのまま配布試験に残す"></a>
## Retain same-frame input entries in distribution tests

The capture retains all five input events, including the separate entries that share a frame, alongside the measurement report and WAV. The output matched the combined curve on Windows and a separate build reproduced it at block lengths of one and five frames. The earlier Linux and Windows sparse-curve artifacts also matched in all 54 fresh renders.

<a id="同じフレームの異なるサイドチェイン変更をまとめて適用する"></a>
## Apply separate sidechain changes together at the same frame

Threshold, ratio and detector gain changes can be specified as separate events at the same frame when each changes a different control. On Windows, events from separate lanes produced the same WAV as a combined event. Duplicate changes to the same control in a frame were rejected. The measurement report retains the input event count.

<a id="省略形式と全項目を明示した曲線のwavを配布試験で照合する"></a>
## Compare sparse and explicit automation WAVs in distribution tests

The capture keeps the sparse curve and its measurement report alongside the explicit example. Both WAVs matched on Windows, and a separately built library reproduced the sparse form in blocks of one and five frames. The earlier Linux and Windows detector gain curve artifacts also matched in all 50 fresh renders.

<a id="サイドチェイン自動化で変更する項目だけを指定する"></a>
## Specify only the changed controls in sidechain automation

WAV sidechain automation can now specify just the changed threshold, ratio or detector gain. Omitted controls retain their previous values. On Windows, a five-frame sequence that changes the controls individually matched the explicit form at block lengths of one, two and five frames. CLI, MCP and saved-measurement replay also matched.

<a id="検出ゲイン曲線の5フレームを配布成果物に残す"></a>
## Retain the five-frame detector gain curve in distribution artifacts

The capture retains the five-frame WAV, curve and report for gain changes, hold and return to unity on a packed PCM24 stereo detector. A separate Windows library matched the output in blocks of one, two and five frames. The earlier fixed-gain Linux and Windows distribution artifacts also matched in all 44 fresh renders.

<a id="サイドチェインの検出ゲインをフレーム単位で切り替える"></a>
## Switch sidechain detector gain at an exact frame

Portable DSP WAV sidechain automation events can now set detector gain. The value changes before the specified frame is processed. Events that omit it hold the previous gain. Windows checks matched attenuation, hold, boost and return to unity with a packed stereo PCM24 detector in one-, two-, three- and five-frame blocks. CLI and MCP outputs matched.

<a id="検出ゲインの減衰と増幅を配布成果物に残す"></a>
## Retain detector attenuation and boost in distribution artifacts

The distribution test saves attenuated PCM16 detection with automation and boosted packed PCM24 detection with a full-scale right channel. On Windows, the same PCM16 program frame produced left samples of 3444 and 5793 respectively. A separately built library matched both WAVs at block lengths of one and three frames.

<a id="wavを保ったままサイドチェイン検出ゲインを指定する"></a>
## Set sidechain detector gain while preserving the WAVs

The standalone Portable DSP CLI and MCP now accept gain for the external detector. Halving the detector amplitude on Windows changed the selected fixed-setting output sample from 8192 to 11585, with matching CLI and MCP WAVs. Packed PCM24 detector boost did not clip, and replay matched a measurement that also used threshold and ratio automation. Both input WAVs were preserved.

<a id="保存済みサイドチェイン試験を全種類再レンダーする"></a>
## Re-render every retained sidechain case

A separately built Portable DSP library now re-renders the detector handoff, fixed and automated PCM16, and 8,201-frame PCM24. All 36 renders matched the saved Linux and Windows GitHub WAVs. Six renders also matched an earlier Linux capture. Changing only the report’s makeup gain while retaining the WAV was detected in both PCM16 and PCM24.

<a id="githubのlinuxとwindowsの成果物を別ライブラリで再レンダーする"></a>
## Re-render the Linux and Windows GitHub artifacts with a separate library

The Linux and Windows artifacts from GitHub Actions run 48052845790 were downloaded and checked against their ZIP SHA-256 digests and producing commit. Four outputs and five saved replay receipts were verified per OS. A separately built Windows library re-rendered 24 cases in total, matching the saved WAV bytes at block lengths of one, two and three frames. The macOS result and three-platform CI comparison are pending.

<a id="別にビルドしたライブラリで検出チャンネル切り替えを再レンダーする"></a>
## Re-render detector handoffs with a separately built library

All four saved detector cases can now be re-rendered with a Portable DSP library distinct from the producer. A separate Windows build matched all 12 saved-WAV comparisons using block lengths of one, two and three frames. Replay rejected a threshold change in the report even though the WAV was unchanged. The GitHub replay of artifacts from all three platforms is pending.

<a id="検出チャンネル切り替えのwavを成果物から照合する"></a>
## Verify the detector handoff WAVs from distribution artifacts

Distribution tests now retain stereo and mono detector WAVs, fixed and automated output and measurements, and library replay receipts. On Windows, the checker matched four saved outputs and five replay receipts and detected a change to the mono-detector output WAV. The existing handoff test also passed in Linux CI. The three-platform comparison of the new artifacts and formal release are pending.

<a id="検出チャンネルの切り替えと同じフレームで設定を変える"></a>
## Change compressor settings on the detector channel handoff frame

Added a WAV test that changes the threshold and ratio on the frame where the detector peak moves from right to left. On Windows, equivalent stereo and mono detectors produced identical output, and the left peak fell from 0.25 to 0.0625 at the event. Processing blocks of one, two and three frames matched. Formal release held.

<a id="linuxとwindowsの再レンダー記録6件を照合する"></a>
## Verify six Linux and Windows replay receipts

Downloaded Linux and Windows artifacts from GitHub Actions and checked each of their three replay receipts against the saved files. Both used the same Git commit and matched their own library identities. Fixed PCM16, automated PCM16 and automated PCM24 WAVs were byte-identical across the two platforms. macOS results are pending. Formal release held.

<a id="ステレオ検出信号の左右を切り替えて同じゲインを確認する"></a>
## Verify linked stereo detector peaks when pulses switch channels

Added a distribution test that moves a full-scale pulse from right to left in a packed PCM24 stereo detector. On Windows the complete output WAV matched a mono detector with the same peaks and replays at different block lengths. Formal release held.

<a id="ライブラリ照合を含む再レンダー結果をci成果物に残す"></a>
## Retain producer-matched replay results in CI artifacts

CI sidechain artifacts retain three replay results so the library identity, block lengths and output WAV can be checked later. Three actual Windows receipts passed verification, and altered or missing receipts were rejected. Formal release held.

<a id="再レンダーに使うライブラリを測定時の記録と照合する"></a>
## Check the replay library against its recorded fingerprint

Added an option to verify the library's byte length and SHA-256 before re-rendering a saved report. A renamed copy of the same DLL reproduced three Windows measurements. The verifier rejected an equal-size DLL with one changed byte before loading it. Formal release held.

<a id="サイドチェイン検証に使用したコミットとバイナリを記録する"></a>
## Record the Git commit and binaries used for sidechain verification

CI sidechain artifacts now record the Git commit, platform, CPU architecture and SHA-256 of both native binaries. The hashes matched the Windows files independently. Comparison rejected a different commit, duplicate platform and invalid identity. Formal release held.

<a id="長いpcm24サイドチェイン測定も環境間で照合する"></a>
## Compare long PCM24 sidechain measurements across platforms

CI now retains the input, detector and output WAVs for the 8,201-frame PCM24 measurement, the six-event curve and the replays with 257- and 4,096-frame blocks for platform comparison. Two independent Windows runs matched. Verification rejected a changed replay summary and a missing capture. Formal release held.

<a id="ブロック長を変えてサイドチェインの再レンダーを照合する"></a>
## Compare sidechain replays at different processing block lengths

Added an option to replay a saved report at different processing block lengths. On Windows, the 8,201-frame PCM24 run matched exactly at 257 and 4,096 frames per block with changes at both block boundaries and the final frame. Formal release held.

<a id="保存した設定からサイドチェインwavを再生成して照合する"></a>
## Recreate and verify sidechain WAVs from saved settings

Added an option to replay the saved settings and curve in a temporary directory and compare the audio byte for byte with the saved output. A Windows run recreated four outputs from Linux and Windows CI reports exactly, and rejected a report whose automation event moved by one frame. Formal release held.

<a id="検出用wavと書き出し情報もオフラインで照合する"></a>
## Verify the detector WAV and render metadata offline

Offline sidechain comparison now verifies the detector WAV's sample rate, frame count and PCM format and checks the render stream metadata. A Windows run verified a 24-in-32 PCM detector and rejected an incorrect rate, length or padding even when the detector hash matched the report. Formal release held.

<a id="2種類のpcm24で複数区間の測定を配布試験に加える"></a>
## Test multiple measurement windows in both PCM24 layouts

Added a distribution test that renders the same 8,201 frames from packed PCM24 and 24-in-32 PCM and rechecks two 4,100-frame windows and a final frame offline. On Windows both WAV outputs matched byte for byte, and the verifier rejected a modified RMS and a missing final frame. Formal release held.

<a id="保存済みレポートのピークとrmsをオフラインで照合する"></a>
## Verify peaks and RMS offline in a saved report

The sidechain verification example can now recompute each WAV window's peak, RMS and the before-and-after differences. A Windows native run verified PCM16, packed PCM24 and 24-in-32 PCM, and rejected a changed RMS delta in a report. Formal release held.

<a id="linuxとwindowsのサイドチェイン測定結果を照合する"></a>
## Compare the Linux and Windows sidechain measurements

Downloaded the Linux and Windows measurement files from GitHub Actions and recomputed the saved peak and RMS values from PCM16. Every sample and the complete output WAV bytes matched for fixed and automated processing. macOS results are pending. Formal release held.

<a id="環境別のサイドチェイン測定をpcmから再計算する"></a>
## Recompute sidechain measurements directly from PCM across platforms

Added a CI job that gathers saved reports and WAVs from Linux, Windows and macOS and recomputes each frame's peak and RMS from PCM16. Two independent Windows captures matched every sample. The check detected a modified RMS value and a one-sample difference in the output. Hosted three-platform results are pending. Formal release held.

<a id="サイドチェイン測定のレポートとwavをciに保存する"></a>
## Retain sidechain measurement reports and WAVs in CI

The SDK distribution workflow now retains fixed and automated measurement reports, two input WAVs, two output WAVs and the curve plan. A real run on Windows produced the seven files and reverified both reports from their retained location. Hosted GitHub Actions artifacts from this change are pending. Formal release held.

<a id="同じ3フレームでサイドチェイン測定を再現する"></a>
## Reproduce a sidechain measurement with the same three frames

Added an example that creates a three-frame stereo WAV, a mono detector WAV and a JSON plan that changes the settings at frame 1. On Windows, separate MCP connections measured the fixed and automated renders. Offline verification checked the three saved WAVs. Regenerated inputs and plan matched byte for byte. Formal release held.

<a id="windowsのファイル変更試験を再現可能にする"></a>
## Make the WAV mutation test repeatable on Windows

A rapid same-size overwrite kept the file timestamps on the GitHub Actions Windows runner, so the test expecting immediate detection failed. The render-stage case now changes the size. The measurement-stage cases still check detection of same-size edits by hash. All three cases passed ten repetitions on Windows. [Windows CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48035589095/job/147371405548)

<a id="サイドチェイン測定のwavを保存後に照合する"></a>
## Verify the WAVs from a saved sidechain measurement

Added a Python standard-library example that checks a saved measurement JSON against three WAVs. On Windows the check passed for files copied to another directory and rejected a same-size detector change, an invalid path, a mismatched output name and a duplicate JSON key. Next, check the SDK distribution CI for the same verification. Formal release held.

<a id="サイドチェイン測定で使ったwavを後から確認する"></a>
## Identify the WAV files used in a sidechain measurement

Record the SHA-256 and byte count of the program, detector and output WAVs. On Windows all three files matched an independent check. Three tests withheld the report when a file changed during measurement. The broader local run timed out. Next, check CI and add an offline example that verifies a saved report. Formal release held.

<a id="サイドチェイン処理の前後を別のmcp接続で測る"></a>
## Measure sidechain processing over a second MCP connection

Render with a detector WAV and curve plan, then compare the program's peak and RMS over matching frame windows.

<a id="ローカルmcpでwavのサイドチェインを使う"></a>
## Use WAV sidechain compression over local MCP

Expose fixed settings and automation with compatible libraries. Validate the program and detector WAV names and render the same audio as the CLI.

<a id="サイドチェインの設定変更をwavに適用する"></a>
## Apply a sidechain curve to a WAV file

The renderer applies changes at the specified input WAV frames and produces identical audio with different block sizes. It leaves the destination unpublished if an event lies outside the input.

<a id="pythonでサイドチェインの設定を変更する"></a>
## Change a sidechain curve from Python

Change the threshold and ratio using sample-aligned events. The example also covers sidechain processing without events on an older DLL.

<a id="c-apiからサイドチェインの設定を変更する"></a>
## Change a sidechain curve through the C API

Reserve event storage at creation and change the threshold and ratio at a specified sample. A processing error preserves the previous settings and output.

<a id="単体cでサイドチェインの設定を変更する"></a>
## Change a sidechain curve in standalone C++

The new example changes threshold and ratio at the second sample of the first block and shows that the next block keeps those values.

<a id="macosで他のosのサイドチェインを再生する"></a>
## Replay sidechain projects from other operating systems on macOS

Reopen the OSTFP files saved by Linux and Windows in the distribution check's macOS CLAP host. Verify both sample rates with each of the three operating systems as a playback destination.

One GitHub Actions run checked all six directions between the three operating systems at 44.1 and 48 kHz. All 12 replays matched the eight saved changes and stereo PCM. [Replay results on three operating systems](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48022516862)

<a id="windowsで他のosのサイドチェインを再生する"></a>
## Replay sidechain projects from other operating systems on Windows

Reopen the OSTFP files saved by Linux and macOS in the distribution check’s Windows CLAP host. Retain the verification log for both sample rates.

<a id="サイドチェインの再生証跡で変更位置を厳密に確認する"></a>
## Validate event positions in sidechain replay evidence

Check the type, order and bounds of event frames and reject evidence that uses a Boolean in a numeric field.
