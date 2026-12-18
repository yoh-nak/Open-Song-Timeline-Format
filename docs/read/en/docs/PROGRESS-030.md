<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-030.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-030.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-030.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-030.md)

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

[All entries](PROGRESS.md) · 2901–3000

<a id="wavと処理設定をプレビューと照合して書き出す"></a>
## Check the WAV and processing settings against the preview

The preview supplies SHA-256 identities for the WAV and processing settings. Windows tests allowed a different block size and rejected changes to the WAV or settings. A source update during processing also stopped the export without publishing a file.

[Portable DSP example](../sdk/portable-dsp/README.md#run-the-planar-chain-on-a-wav-file)

<a id="wavを書き出す前に処理後の最大値を確認"></a>
## Check output peaks before exporting a WAV

The read-only operation runs the chain with lookahead compensation and uses the same PCM rounding and ceiling as export to report each channel peak. On Windows, PCM16 and PCM24 preview reports matched the exports. MCP checks used three libraries with different shelf support.

[Portable DSP example](../sdk/portable-dsp/README.md#run-the-planar-chain-on-a-wav-file)

<a id="wav処理チェーンで低域と高域を調整"></a>
## Low and high shelves in the WAV processing chain

The shelves run between the low-pass and limiter. On Windows, PCM24 output matched the interleaved WAV reference byte for byte across block sizes. MCP shows both settings, the low shelf alone, or neither, according to the loaded library.

[Portable DSP example](../sdk/portable-dsp/README.md#run-the-planar-chain-on-a-wav-file)

<a id="sdk-0140を正式公開"></a>
## SDK 0.14.0 published

The same commit passed distribution checks on Windows, Ubuntu and macOS. The release contains the npm archive, Python wheel, source ZIP, verification report and SHA-256 list. All five downloads matched the bytes verified before publication. The specification edition is OSTF 6.0.0.

[Public recording.](../../../releases/receipts/SDK-0.14.0.json) · [GitHub Releases](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.14.0) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48730977824)

<a id="sdk-0140の公開判定"></a>
## SDK 0.14.0 release assessment

SDK 0.14.0 covers low- and high-shelf filters and distribution compatibility checks. It targets OSTF 6.0.0. Before publication, the candidate commit needs distribution tests on Windows, Ubuntu and macOS and artifact hash checks. The SDK 1.0 stable API declaration and independent DAW interoperability are future work.

<a id="高域シェルフを追加"></a>
## High shelf added

The existing biquad can now boost or cut the high end. The design is available in C++, C ABI 1, Python, WAV export and local MCP. The existing serial renderer can replay its saved OSTFP coefficients.

<a id="低域シェルフをwavとostfpで利用"></a>
## Low shelf for WAV and OSTFP

Portable DSP now exports low-shelf-filtered PCM WAV and measures the effect through MCP. Export can check the source and settings against its preview. A saved OSTFP with the same coefficients was rendered through the native runtime and both SDKs.

<a id="低域シェルフの係数設計を追加"></a>
## Low-shelf coefficient design added

Portable DSP now designs low-shelf coefficients for its existing biquad through C++, C ABI 1 and the Python example. Distribution CI tracks published C symbols and capability IDs on three platforms alongside the historical client replacement test.

<a id="安定化候補のapiを操作単位で照合"></a>
## Compatibility evidence for each proposed stable operation

The compatibility report records the TypeScript declarations and Python call forms from the released and candidate packages for each operation. It checks the root and functional entry points and ties changes to the affected operation. The aggregate check compares the report with the scope and rejects missing operations or API names.

<a id="3環境の最低バージョン検証を配布ciへ追加"></a>
## Three-platform minimum-version replay added to distribution CI

Distribution CI now runs the npm archive and wheel on Windows, Ubuntu and macOS using Node.js 22.0.0 and Python 3.11.0. The aggregation verifies logs for nine proposed stability operations, MusicXML results, runtime platforms and distribution SHA-256 hashes.

<a id="windowsの最低対応バージョン候補で9項目を照合"></a>
## Nine operations verified at the proposed Windows minimum versions

The published SDK 0.13.2 npm archive and wheel matched the release receipt. Nine proposed operations passed on Windows x64 with Node.js 22.0.0 and Python 3.11.0. The opening-tempo and repeats results for MusicXML matched the published Ubuntu artifacts byte for byte. macOS, Linux and the 1.0 candidate need their own runs.

<a id="typescriptの公開関数が参照する型も照合"></a>
## Compatibility checks follow types referenced by TypeScript exports

The published SDK 0.13.2 npm archive and wheel are now the compatibility baseline. The TypeScript check follows the types referenced by exported parameters and return values and identifies the affected public name and entry point when a referenced type changes.

<a id="sdk-0132を正式公開"></a>
## SDK 0.13.2 published

The same commit passed Windows, Ubuntu and macOS CI and received the release tag. The published files are the npm archive, Python wheel, source ZIP, verification report and SHA-256 list. All five public downloads matched the verified byte lengths and SHA-256 hashes. The specification remains OSTF 6.0.0.

[Public recording.](../../../releases/receipts/SDK-0.13.2.json) · [GitHub Releases](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.13.2) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48720276989)

<a id="sdk-0132の公開範囲"></a>
## SDK 0.13.2 release scope

SDK 0.13.2 is a maintenance candidate for OSTF 6.0.0. It strengthens SDK 0.13.1 compatibility checks and adds a way to compare OSTF Tools transaction journals with traces and saved OSTFP files. Distribution tests on Windows, Ubuntu and macOS and verification of artifacts from the exact release commit precede publication.

<a id="実vst3の参照ホストが取引ログを採取"></a>
## Native VST3 reference host records transactions

The Windows reference host captured its transaction log while applying a native VST3 proposal using the published SDK 0.13.1. Editing and saving ran in a separate process from reopening. The replay checked eight transaction events, eleven Project Sync stages and seven OSTFP files. Import refused a log with an altered storage revision for a rejected proposal.

<a id="独立dawのproject-sync取引ログを照合"></a>
## Checking independent DAW Project Sync transactions

The Project Sync checker can compare a host transaction log with the adapter trace and OSTFP exports. It checks eight events covering save, Undo, Redo and reopen, rejection revisions, proposal results and saved hashes. Fifteen regression tests passed, including import, replay and refusal of mismatches with fixture logs. Capture from an independent DAW remains open.

<a id="公開ソースでportable-dspのwindows-c-abiを照合"></a>
## Windows Portable DSP C ABI replay from published source

Built Windows x64 DLLs from the published SDK 0.13.1 source with MSVC and LLVM-MinGW. The C executable linked against 0.13.0 produced identical output with both replacements. All 64 declared ABI 1 functions and 35 capability IDs were available. External C and C++ consumer tests and the Debug CRT heap probe also passed under MSVC.

<a id="windowsの下限に近いランタイムで安定化候補を実行"></a>
## Windows replay near the proposed runtime floors

Verified the released SDK 0.13.1 npm archive and wheel and ran tests for the nine proposed stable operations on Windows with Node.js 22.0.0 and Python 3.11.9. The MusicXML opening tempo and repeat evidence matched the published CI artifacts byte for byte.

<a id="sdk-10の安定化候補を操作単位で記録"></a>
## SDK 1.0 stability proposal by operation

The scope records the public names, input formats and verification references for nine operations based on the SDK 0.13.1 release. The installed npm and wheel passed the eight functional entry-point checks with the proposed public names. The proposal includes Core and OSTFP reading, conversion and validation, bounded DSP and PCM operations, and offline phrase generation.

<a id="typescriptの型差分を公開名と入口で特定"></a>
## Finding TypeScript declaration changes by entry point and export

The audit now maps the public names of each entry point to their direct declarations in addition to comparing the full declaration files. It records the before and after SHA-256 values for changed exports. Narrowing the generatePhrase argument in a test-only declaration copy identified the same change through the root and the Generation entry point.

<a id="pythonの引数省略時の互換性を確認"></a>
## Python compatibility for omitted arguments

Verified the identity of the live audio Comp omission marker within each module of the released wheel and candidate installation. The replay covered 138 method signatures and 14 default values. It refused replacements with a different object or None. The published wheel also passed the weighted-selection checks for an omitted draw and an explicit None.

<a id="python公開クラスのメソッド互換性を検証"></a>
## Compatibility of public Python class methods

Compared the published SDK 0.13.1 wheel with the same edition in an isolated installation and checked 138 method signatures through the root and functional entry points. Eight comparable constant defaults matched. The report lists six defaults that require review.

<a id="sdk-0131を互換性検証の基準に更新"></a>
## SDK 0.13.1 as the compatibility baseline

Rechecked the public APIs using the released npm archive and wheel in isolated directories and matched the packages to the published SHA-256 values. The replay covered 30 export surfaces, 66 declaration files, Python signatures for all eight groups, and SQLite handoff and recovery. The aggregator rejected seven reports with missing or inconsistent evidence. The updated hosted workflow has yet to run.

<a id="sdk-0131を正式公開"></a>
## SDK 0.13.1 published

The same commit passed Windows, Ubuntu and macOS CI and received the release tag. The published files are the npm archive, Python wheel, source ZIP, verification report and SHA-256 list. All five public downloads matched the verified byte lengths and SHA-256 hashes. The specification remains OSTF 6.0.0.

[Public recording.](../../../releases/receipts/SDK-0.13.1.json) · [GitHub Releases](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.13.1) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48710068136)

<a id="sdk-0131の公開範囲"></a>
## SDK 0.13.1 release scope

SDK 0.13.1 is the maintenance candidate for distribution and compatibility verification with OSTF 6.0.0. Tagging requires the exact candidate commit to pass the Windows, Ubuntu and macOS distribution checks and verification of its packages. Independent DAW interoperability and the SDK 1.0 stable API scope remain open.

<a id="累積変更を分離したソースツリーで検証"></a>
## Checked the accumulated changes in a separate source tree

Verified four-language documentation in a temporary source tree made from the source archive and 54 local changed files. The untracked draft stayed in its original location. Checks passed for 636 pages, 89,683 local links, 195 illustrations, the public API index and the distribution workflow's static validation.

<a id="ostf-tools検証スクリプトの改行を環境間で統一"></a>
## Use consistent line endings in OSTF Tools verification scripts

Restored the Windows checkpoint checker to the published LF line endings and pinned both reference host scripts to LF. With automatic Windows line-ending conversion enabled, all three extracted files still matched the commit byte for byte. The macOS AUv3 and mixed AUv3/CLAP evidence also passed with the worktree checker.

<a id="公開時のmacos-auv3clap保存記録をwindowsで再照合"></a>
## Rechecked the published macOS AUv3 and CLAP saves on Windows

Downloaded two macOS CI artifacts from the SDK 0.13.0 release commit and verified the GitHub SHA-256 values. The checker from the published source ZIP verified eight OSTFP exports each from the AUv3 pair and the mixed AUv3 and CLAP session, plus one AUv3 direct-save report. Windows offline replay verified the macOS observations for PCM, Undo and retained device state.

<a id="公開sdkでvst3とclapの混在保存を照合"></a>
## Verified mixed VST3 and CLAP saves with the published SDK

Using the published SDK 0.13.0 npm and wheel, the Windows reference host stored a VST3 and a CLAP device in one OSTFP. Eight OSTFP exports verified that only the edited device state changed, both PCM streams matched after restart, stale edits were refused and Undo worked. The exports and both plug-in identities were also checked offline.

<a id="nodejs-22131とpython-3119で実vst3の同期を照合"></a>
## Verified native VST3 sync with Node.js 22.13.1 and Python 3.11.9

The Windows reference host passed 11 SQLite-backed Project Sync stages with published SDK 0.13.0 on Node.js 22.13.1 and Python 3.11.9. All seven OSTFP files, three VST3 wire files and the sync trace matched the Node.js 24.19.0 and Python 3.12.14 capture byte for byte.

<a id="更新したproject-sync検査を実vst3で再実行"></a>
## Replayed the updated Project Sync checker with a native VST3

Using isolated installations of the published SDK 0.13.0, Windows reference hosting repeated all 11 Project Sync stages with the same native VST3 fixture. Seven OSTFP exports covering save, reopen, Undo, Redo and refusals, plus the VST3 descriptor, request and proposal, matched the earlier run byte for byte. Offline replay passed with the updated checker.

<a id="project-syncの実ホスト検査で取引ログの更新を確認"></a>
## Check for a fresh transaction log in live Project Sync verification

When a DAW executable and transaction log are supplied for live Project Sync, the checker refuses empty logs or logs unchanged from before the run. Import and offline verification check the retained nonempty log and its identity. Fourteen mock regression tests passed on Windows. A measurement in an independent DAW remains pending.

<a id="検証済み配布物で草案候補スキーマの工程を実行"></a>
## Ran draft and candidate schema checks on the verified packages

Checked the npm and wheel hashes against the Windows distribution report and ran the additional draft and candidate schema tests on the same installations. All 18 public-layout schemas compiled, and the regenerated catalog matched the prior Windows result. Standalone Core and OSTFP passed title and subtitle edit and reopen checks and rejected changes outside the edit.

<a id="windowsの配布検査を再実行しレポートを照合"></a>
## Completed the Windows package replay and checked its report

With the same 600-second child timeout as CI, the npm and wheel builds and distribution checks completed, including the CLI stage that previously timed out. The report, archives, profiles, notices and MusicXML, Lite and SQLite evidence were verified. This run did not enable optional draft and candidate schema checks, and the worktree had uncommitted changes, so the report is local evidence.

<a id="python-wheelの生成時刻をソースコミットに揃える"></a>
## Use the source commit timestamp when building Python wheels

Windows wheel rebuilds had identical contents in all 82 files and differed only in ZIP timestamps. Two builds using the source commit timestamp matched byte for byte, and distribution CI now uses that setting.

<a id="conversion-apiの配布検査をsdk対応表と連動"></a>
## Check installed Conversion APIs against the SDK scope

The SDK scope now supplies the Core and OSTFP to Lite report API names for checks of the functional entry point in both languages. The same scope supplies the MusicXML opening tempo feature ID checked against the installed implementation profiles. In the published 0.13.0 packages, seven Lite conversion cases met the expected outcome, candidate and diagnostic contract in both languages.

<a id="展開したソースzipから資料と曲サンプルを検証"></a>
## Verified manuals and song samples from the extracted source ZIP

Restored the 5.4 reference from the extracted source ZIP and checked 636 pages in four languages and 89,615 local links. All 13 pinned 5.4 song samples and the paired 6.0 Core and OSTFP files passed. The archive verifier now checks generated index links against every member and refused missing links and incorrect destinations.

<a id="規格とsdkのソースzipを全ファイル照合"></a>
## Verified every file in the specification and SDK source ZIP

Distribution CI now verifies the source ZIP SHA-256 and receipt, the checksums for all archive members, the specification and SDK versions, and the source commit. On Windows, two archives from the same develop commit matched byte for byte and verification covered all 2,913 files in each. Test archives with missing checksums, changed member data, or a mismatched version or commit were refused.

<a id="配布互換性とc-abiの比較基準を統一"></a>
## Use the same published baseline for package and C ABI compatibility

The npm and wheel checks, Portable DSP C ABI replay and distribution aggregation now use the same SDK 0.13.0 release receipt. The tag and receipt identify the same commit. Of the 179 Portable DSP files compared between Git and the published ZIP, 95 matched byte for byte and 84 differed only in line endings. Static workflow checks passed.

<a id="portable-dspのabi再試験結果をci成果物に追加"></a>
## Retain Portable DSP ABI replay results as CI artifacts

The shared-library replacement test with the SDK 0.13.0 C executable saves the executable and library SHA-256 values and the observed output as JSON. Each Linux, Windows and macOS job can retain its report. The Windows report capture succeeded with byte-identical DLLs, and static workflow checks passed. The updated GitHub Actions jobs have yet to run.

<a id="portable-dspのdebugrelease導入を検証"></a>
## Verified Debug and Release installations of Portable DSP

Built Portable DSP from the published SDK 0.13.0 source ZIP with MSVC on Windows. Installed file hashes confirmed that both CMake configurations pointed to the last installed libraries when using a shared prefix. With a separate prefix per configuration, all 23 C++ sample tests and the C ABI sample test passed for each configuration. Installation guidance was updated in four languages.

<a id="npm配布物のtypescript型宣言66件を照合"></a>
## Compared 66 TypeScript declaration files in the npm packages

All 66 declaration files in published SDK 0.13.0 and the local Windows package matched after line-ending normalization. In a test copy that changed a phrase-generation argument from number to string, public export and existing consumer checks passed, and the compatibility report identified the changed file.

<a id="配布ciの集約で互換性試験の結果を確認"></a>
## Check compatibility test results during distribution CI aggregation

When distribution CI imports the compatibility report, it checks retention of public APIs, TypeScript consumer results, and bidirectional SQLite handoff and interruption recovery. It rejects reports missing required test results even when the candidate commit and package hashes match.

<a id="jsonの全項目図を4言語で再生成して照合"></a>
## Regenerated and checked the JSON parameter diagrams in four languages

Regenerated the parameter diagrams from current 6.0, the pinned 5.4 reference and the drafts. All 584 files, including 70 diagrams in each of four languages, matched the repository copies after line-ending normalization. The index lists 19 families and seven registered entry points. [JSON parameter diagrams](../../../images/schema-diagrams/ja/README.md)

<a id="公開版とローカル配布物でフレーズ生成を照合"></a>
## Compared phrase generation across released and local packages

Using SDK 0.13.0 from the release and locally built Windows packages, JavaScript and Python adopted offline candidates into 4/4 and 3/4 OSTFP projects and reopened them. All four outputs for each meter matched byte for byte. The checks covered note counts for lead, bass and drums, preservation of routing and assets, and updated Manifest and Production Session hashes.

<a id="ローカルの配布検査を一通り実行"></a>
## Run the full local distribution checks

Rebuilt the npm package and wheel from the current Windows worktree and checked the isolated CLI, grouped APIs, schema conformance and Core and OSTFP round trips. Artifact verification, including the notice files, and compatibility against the published SDK 0.13.0 also passed. The clean-candidate checker rejected this report because the worktree contained uncommitted changes. [Distribution verification instructions](RELEASE_POLICY.ja.md)

Verified the same packages with Node.js 22.0.0 and Python 3.11.9. The grouped APIs loaded, and the MusicXML opening-tempo and repeat results matched the distribution evidence byte for byte.

<a id="配布物のライセンスと第三者通知を照合"></a>
## Verify distribution licenses and third-party notices

The five license and notice files in the published SDK 0.13.0 npm package and wheel matched their sources. The Portable DSP license was also verified in the published source ZIP and the local installation. The checks rejected an npm archive missing its third-party notice, a wheel with a changed Unicode notice, and evidence with a modified notice hash. [License scopes](../LICENSE-POLICY.md)

<a id="変換apiの初回収録版と機能宣言を照合"></a>
## Verify the first release and capability declarations for Conversion APIs

The published packages confirmed that the MusicXML import APIs and Lite conversion reports first shipped in SDK 0.13.0. Both SDK profiles declare opening-tempo import. Repeat import is available through public Python APIs and covered by execution evidence. The scope table records these distinctions, and the packaged functional group check passed. [The SDK range.](../../../../sdk/SCOPE.json)

<a id="公開sdkとの互換性比較を配布ciに追加"></a>
## Compare the candidate SDK with a published SDK in distribution CI

Added an Ubuntu distribution step that checks the published SDK 0.13.0 packages and compares them against the candidate installations. The CI-pinned Node.js and Python runtimes verified 30 language and entry-point surfaces and the grouped TypeScript consumer on Windows. The updated Ubuntu job has yet to run. [Public API compatibility checks](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

The compatibility report records the candidate commit and the SHA-256 hashes of the npm archive and wheel. The distribution summary checks them again. A test with one modified installed Python file was rejected before the public API comparison.

Replayed the updated aggregate checker locally with evidence from all three environments used for SDK 0.13.0. The original command reproduced the published report byte for byte. The updated check included the compatibility report and rejected a copy with a modified wheel SHA-256.

<a id="portable-dspの配布ciにsdk-0130のc-abi比較を追加"></a>
## Add the SDK 0.13.0 C ABI comparison to distribution CI

On Windows x64, a C executable linked against the published SDK 0.13.0 produced identical output with a locally rebuilt replacement DLL. The check also records the outcome and byte identity when both libraries are identical. The updated GitHub Actions jobs have yet to run. [Portable DSP verification](../sdk/portable-dsp/README.md)

<a id="python公開apiの既定値を照合"></a>
## Compare Python public API defaults

The comparison between the published SDK 0.12.0 wheel and the 0.13.0 installation retained 240 root API defaults. The 0.13.0 self-check compared 261 and recorded nine defaults, including functions, outside automatic comparison. The checker rejected a disposable copy with a changed numeric default even though its name and optionality were unchanged. [Public API compatibility checks](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

<a id="typescriptの機能別入口を使う利用側コードを検証"></a>
## Verify a TypeScript consumer of the grouped entry points

A strict TypeScript consumer used the published SDK 0.13.0 to apply the MusicXML opening tempo of 108.125 to Core, receive the update through Project Sync and validate the OSTFP. Type checking rejected a disposable copy whose conversion function still had its public name but required an additional argument. [Public API compatibility checks](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

<a id="portable-dspの公開版どうしでc-abiを照合"></a>
## Compare the C ABI across Portable DSP releases

Built Windows x64 DLLs from the SDK 0.12.0 and 0.13.0 release tags. All 48 earlier exported C functions and five public structure declarations were retained. A C executable linked against 0.12.0 produced the same result with the 0.13.0 DLL. Both libraries reported ABI 1, and the capability ID enumeration function is available in 0.13.0. [C ABI library replacement check](../sdk/portable-dsp/README.md)

<a id="sdk-0130の公開配布物でproject-syncを検証"></a>
## Verify Project Sync with the published SDK 0.13.0 packages

Installed the published npm package and wheel in isolation on Windows. The reference host and native VST3 fixture verified 11 stages and seven OSTFP files, covering save, reopen, Undo, Redo and rejection of a request from a connection established before reopening. An independent DAW run requires an adapter that records the DAW's own edits and saves. [Project Sync verification procedure](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

<a id="sdk-0130の機能別apiを互換性検証に追加"></a>
## Check compatibility for SDK 0.13.0's grouped APIs

Verified 10 entry points in the published npm package and eight grouped modules in the published wheel. The checker rejected a copy missing a Core export that remained available at the Python root, and a modified copy of the installed npm package. The existing comparison against 0.12.0 also passed. [Public API compatibility checks](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

<a id="sdk-0130の正式公開"></a>
## OSTF SDK 0.13.0 published

Built and isolated the npm package and wheel on Windows, Ubuntu and macOS. Downloaded all five published files and verified their sizes and SHA-256 hashes. The specification edition remains OSTF 6.0.0. [The public result.](../../../releases/receipts/SDK-0.13.0.json) · [GitHub Actions](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48688019471)

<a id="sdk-0130の正式公開に向けた候補を整理"></a>
## Prepare the SDK 0.13.0 release scope

SDK 0.13.0 targets the published OSTF 6.0 specification and covers the current functional APIs, scoped MusicXML conversion, Project Sync and Portable DSP. Publication follows compatibility and distribution checks for the selected commit. [SDK 0.13.0 release notes](releases/SDK-0.13.0.md)

<a id="musicxmlの下限試験を配布アーカイブと照合"></a>
## Verify MusicXML runtime-floor tests against the distribution archives

Before running MusicXML tests, verify the installed SDK files against the original npm and wheel contents. The check also rejects a substituted file that has no effect on the conversion results. [SDK distribution verification](RELEASE_POLICY.ja.md)

<a id="不正な通知を拒否してproject-syncの更新を続ける"></a>
## Reject malformed notices and continue refreshing Project Sync

Both SDKs return the same diagnostic for a malformed notice during a pending read. The pending request keeps its subscription ID and revision, and a valid reply can still refresh the view. [Runnable Project Sync example](../examples/sdk/tools-editing/README.md#refresh-background-harmony-after-a-commit)

<a id="不正な読み取り範囲をostf-toolsの共通診断で拒否"></a>
## Reject invalid read scopes with a consistent OSTF Tools diagnostic

Python and JavaScript now report the same diagnostic for an object or array used as a subscription's read scope. The check used the existing subscription and edit permission to add a scale and restore the original with Undo. [Runnable Project Sync example](../examples/sdk/tools-editing/README.md#refresh-background-harmony-after-a-commit)

<a id="ostf-toolsの初期接続を記録して再検証"></a>
## Record and replay OSTF Tools initialization

The standalone Core and OSTFP editing checks retain the host's offer and the Tool's identity, operations and settings schema. Replay verifies the trace digest and the contents of the exchange. [DAW interoperability verification](../examples/sdk/tools-editing/README.md#verify-a-daw-integration-against-a-recorded-source-revision)

<a id="javascriptの機能別apiを実行時に照合"></a>
## Check JavaScript API groups at runtime

The check loads the installed npm package through the same entry points an application uses and confirms that it contains the runtime APIs declared by the source. All 66 names across eight groups matched. The check rejected a copy with a Core runtime export removed while its type declaration remained. [Installed functional API check](../sdk/API_ARCHITECTURE.ja.md#installed-functional-api-groups)

<a id="pythonの機能別apiをソースとwheelで照合"></a>
## Compare Python API groups in the source and wheel

The check compares every public name in the wheel's Python API groups with the source. All 138 names across eight groups matched. A copy whose Core public names omitted `package_score` was rejected. [Installed functional API check](../sdk/API_ARCHITECTURE.ja.md#installed-functional-api-groups)

TypeScript now runs the same comparison. All 130 declarations matched in the unmodified npm package. A copy missing a Rendering type-only export was rejected.

<a id="機能別apiの型宣言を配布検査で照合"></a>
## Check functional API type declarations in installed packages

The check verifies that the installed npm entry points share the package root declarations, including type-only exports. It matched 130 declarations across eight groups in the unmodified package and rejected a copy with an unrelated Rendering type. [Installed functional API check](../sdk/API_ARCHITECTURE.ja.md#installed-functional-api-groups)

<a id="portable-dspのc-abiで先読みより短い入力を検証"></a>
## Verify input shorter than the lookahead through the Portable DSP C ABI

With three frames of lookahead and one input frame, discard the first three frames across the process and drain outputs to recover one limited frame. The installed Windows library passed this check while switching between planar and interleaved buffers. [C ABI limiter](../sdk/portable-dsp/README.md)

<a id="reproducibilityの依存先idの診断を統一"></a>
## Align Reproducibility dependency ID diagnostics

For a fixed 5.4 OSTFP, the resource checks report the array location for duplicate dependency strings and the individual item locations for non-string values. JavaScript and Python now return the same diagnostics. [Validator contract](../sdk/API_REFERENCE.md)

<a id="60-ostfpのスコア検証にメンバーパスを追加"></a>
## Include the member path when validating the score in a 6.0 OSTFP

When a 6.0 OSTFP score has a problem such as a missing Voice reference, validation returns the actual Manifest member path along with the JSON Pointer. [Validator contract](../sdk/API_REFERENCE.md)

<a id="musicxmlの反復記号と括弧の省略を報告"></a>
## Report omitted MusicXML repeat and ending details

Repeat import reports the original part, measure and barline position when it cannot carry over details such as repeat decorations and first or second ending labels. Standalone Core and OSTFP return a partial candidate with the playback order when omissions are explicitly allowed. [Repeat import example](../examples/sdk/musicxml-playback/README.md#repeat-order-core-stage)

<a id="musicxmlのテンポ記号で省略される書式を報告"></a>
## Report omitted formatting in MusicXML tempo marks

Opening-tempo import reports the source location when it cannot carry over parentheses, fonts or similar details. The default returns no candidate. Explicit permission allows a partial conversion with the tempo value and basic mark. [MusicXML import examples](../examples/sdk/musicxml-playback/README.md)

<a id="sqliteの確定直後にプロセスが終了した場合を検証"></a>
## Verify recovery when a process exits immediately after a SQLite commit

Using the installed npm and wheel packages, the SDK in the other language reopened the checkpoint after the writer committed an event to SQLite and exited before replying. Resending the same event kept the revision and stored bytes intact. [Distribution audit procedure](RELEASE_POLICY.ja.md)

<a id="crustプレビューの試験記録を3環境で照合"></a>
## Compare C++ and Rust preview test records across three platforms

The native reader aggregation rechecks the platform, commit, SHA-256 of the logs and binaries, and test counts for Linux, macOS and Windows. [Native reader verification](RELEASE_POLICY.ja.md#native-reader-matrix)

<a id="windowsのmusicxml下限試験を配布報告と照合"></a>
## Check the Windows MusicXML runtime-floor tests against the distribution report

The distribution CI aggregation checks the Node.js and Python versions recorded by the Windows runtime-floor tests, both MusicXML results and the SHA-256 of the original distribution report. [Distribution audit procedure](RELEASE_POLICY.ja.md)

<a id="配布用cとrustで単体スコアの読み取りを検証"></a>
## Verify standalone score reading with the distributed C++ and Rust SDKs

On Windows, separate C++ and Rust consumer projects verified fractional sample positions in a standalone score and the recording’s SHA-256. C++ used an installed CMake package and Rust used a freshly built crate. The distribution workflow now runs the same checks. [Using C++](../sdk/cpp/README.md#use-the-installed-c-reader) · [Using Rust](../sdk/rust/README.md)

<a id="sdkの対応下限でmusicxmlとsqliteを検証"></a>
## Verify MusicXML and SQLite at their minimum runtime versions

The installed SDKs produced MusicXML evidence on Node.js 22.0.0 and Python 3.11.9 that matched the distribution test. The same comparison was added to the Windows workflow. SQLite save conflicts and reopen were verified on Node.js 22.13.1. [Distribution verification procedure](../sdk/README.md#隔離した配布物の検証)

<a id="musicxmlの公開範囲と配布apiを照合"></a>
## Verify the MusicXML scope against the distributed API

The scope lists MusicXML import operations by language. The installed Conversion group exposes the required functions, and compatibility with the published SDK 0.12.0 packages was checked again. [Functional API architecture](../sdk/API_ARCHITECTURE.ja.md)

<a id="保存したclapサイドチェーンを配布sdkで再現"></a>
## Replay saved CLAP sidechain settings with the distributed SDK

The Windows MSVC and LLVM-MinGW builds reopened each other’s saved sidechain curves. The LLVM-MinGW build also verified examples saved on Linux and macOS. Rendering begins only after the probe confirms native state restoration. A damaged state blocks rendering. [Save and reopen procedure](../sdk/portable-dsp/README.md#clap-sidechain-compressor)

<a id="インストール済みportable-dspでclapを検証"></a>
## Verify CLAP using an installed Portable DSP package

The Windows LLVM-MinGW build linked CLAP modules against the installed Portable DSP package. The reference host and independent validator ran with PATH limited to Windows system directories. The CLAP instrument and C ABI produced matching stereo output in PCM16 and PCM24. [CLAP build instructions](../sdk/portable-dsp/README.md#build-the-optional-clap-gain-effect)

<a id="windowsの異なるコンパイラ間でportable-dspのc-abiを照合"></a>
## Verify the Portable DSP C ABI across Windows compilers

An existing MSVC-linked C application and an LLVM-MinGW-linked C application produced the same output after replacing their DLL with one built by the other compiler. The verification uses the original import name only in its test directory and records both filenames. [C ABI verification procedure](../sdk/portable-dsp/README.md#call-fixed-gain-through-the-c-abi-preview)

<a id="vst3とclapの状態を配布sdkで照合"></a>
## Verify VST3 and CLAP state with the distributed SDK

The distributed wheel edited VST3 and CLAP gains in turn and checked PCM after saving, restarting and Undo. The distributed npm package also opened eight OSTFP archives and checked that the other plug-in kept its state and that Undo restored the previous state. [Checkpoint verification procedure](../examples/sdk/tools-editing/README.md#verify-vst3-clap-checkpoints)

<a id="配布sdkでvst3の保存と再読込を検証"></a>
## Verify VST3 save and reopen with the distributed SDK

The VST3 save and reopen comparison uses the same installed SDK in the parent process and in its writer and reopen workers. The reference host captured 11 Project Sync stages and seven OSTFP exports, which were verified offline. [VST3 verification procedure](../examples/sdk/tools-editing/README.md#verify-the-native-project-sync-binding)

<a id="sdk配布報告でmusicxmlの反復試験を確認"></a>
## Check MusicXML repeat tests in SDK distribution reports

Current distribution reports require evidence for both opening-tempo and repeat import from MusicXML. Standard verification can still examine historical reports against the evidence recorded at the time.

<a id="ostfpの反復取り込みをpython-conversion-apiで公開"></a>
## Expose OSTFP repeat import through the Python Conversion API

Review the measure map and affected members before creating an OSTFP save candidate. For an OSTFP with a recording, each Visit lists its WAVE source range. [OSTFP repeat import API](../sdk/API_REFERENCE.md#import-one-finite-repeat-into-ostfp)

<a id="ostfpの反復取り込みをpython-sdkの内部に移設"></a>
## Move OSTFP repeat import into the Python SDK

The Python package now contains package validation, recording range review and repeat candidate staging. The repeat and tempo reference commands share this code.

<a id="ostfpの反復候補を承認済みの入力から作る"></a>
## Stage an OSTFP repeat from approved inputs

The reference OSTFP workflow rejects an archive changed after preview before opening it and reports values that cannot be represented in JSON. Reapplying an existing plan returns the original archive bytes.

<a id="musicxmlの反復をpythonのconversion-apiから取り込む"></a>
## Import MusicXML repeats through the Python Conversion API

The wheel now includes preview and staging for importing a MusicXML repeat into an existing standalone Core using an explicit measure map. The existing APIs and reference commands remain available, and a separate application can call the Python entry points. [Repeat import API](../sdk/API_REFERENCE.md#import-one-finite-repeat-from-musicxml)

<a id="musicxmlの反復を録音付きostfpでプレビュー"></a>
## Preview a MusicXML repeat in an OSTFP with recordings

A project with PCM WAVE recordings can preview the source frames and window exhaustion for each Visit. Staging requires the same reviewed preview and preserves the WAV bytes. [Importing repeats with recordings](../examples/sdk/musicxml-playback/README.md#repeat-order-ostfp-stage)

<a id="musicxmlの反復候補をnpmとwheelで照合"></a>
## Verify MusicXML repeat candidates with npm and wheel

The npm SDK opens the Core and OSTFP candidates produced with the Python wheel. It verifies note order across eight Visits and preservation of the WAV. A change to the measure mapping after preview gives the same diagnostic for standalone Core and OSTFP. [Import a MusicXML repeat](../examples/sdk/musicxml-playback/README.md#repeat-order-ostfp-stage)

<a id="musicxmlの冒頭テンポと同じ位置にある強弱ペダルの省略を報告"></a>
## Report dynamics and pedal omissions at the MusicXML opening tempo

Playback dynamics and pedal commands on the same sound element as the opening tempo are recorded as omissions. Strict conversion produces no candidate. Allowing omissions returns a tempo candidate and the original location. [MusicXML conversion procedure](../examples/sdk/musicxml-playback/README.md#inspect-the-initial-tempo-before-importing)

<a id="rustのcargoアーカイブを外部アプリから利用"></a>
## Using the Rust Cargo archive in an external application

The API group tests now ship with a small score so they can run from the local Cargo archive. Distribution verification also reads the title and track name through a separate Cargo project. [Using the Rust SDK from another application](../sdk/rust/README.md#use-the-crate-from-a-separate-application)

<a id="インストールしたc-sdkを外部プロジェクトから利用"></a>
## Using the installed C++ SDK from an external project

On Windows, an external CMake project used the relocated C++ SDK to read stored and Deflate OSTFP files. The ZIP-only configuration also passed. Distribution verification retains the external sample's executable and log. [C++ SDK installation](../sdk/cpp/README.md#use-the-installed-c-reader)

<a id="ostf-toolsの起動編集記録を配布検証の集約ジョブで照合"></a>
## OSTF Tools startup and editing evidence checked by the distribution aggregation job

The records from the three runners now include their capture operating system. The aggregation job rechecks shutdown acknowledgements, Save, Undo and restart after a conflict. [Distribution verification instructions](RELEASE_POLICY.ja.md)

<a id="外部ホスト検証にostf-toolsの終了応答を追加"></a>
## OSTF Tools shutdown added to external host verification

For standalone Core and OSTFP, the checker verifies editing and Undo after a valid acknowledgement and checks that project state is preserved after a mismatched ID or a rejection. The tool's received request and prepared reply can be retained and checked again without launching the host. [Startup and editing verification](../examples/sdk/tools-editing/README.md#check-a-local-approval-before-starting-the-tool)

<a id="ostf-toolsの接続終了を2つの参考ホストで確認"></a>
## OSTF Tools shutdown verified in two reference hosts

When a Tool opts in, the JavaScript and Python reference hosts confirm its acknowledgement and clean exit before previewing or applying the proposal. All 14 Windows tests passed, including closure on EOF for older Tools. A wrong or rejected acknowledgement or a timeout left the score, SQLite checkpoint and Undo unchanged. Independent DAWs and other operating systems remain unverified. [Reference host behavior](../examples/sdk/tools-editing/README.md#check-a-local-approval-before-starting-the-tool)

<a id="portable-dspのrelease-dllでブロック処理時間を測定"></a>
## Measure Portable DSP block processing with the Release DLL

A standalone Windows C program called FIR, automated sidechain compression and lookahead limiting in sequence. In three runs at 48 kHz with 256-frame blocks, the median over 20,000 blocks ranged from 43.5 to 44.9 µs and p99 ranged from 138.0 to 148.2 µs. The counts above the 5.333 ms block period were 1, 0 and 0. [C ABI heap measurement procedure](../sdk/portable-dsp/README.md#call-fixed-gain-through-the-c-abi-preview)

<a id="portable-dspのdllをまたぐメモリー確保を検証"></a>
## Verify heap use across the Portable DSP DLL

A Windows Debug build was used to measure delay, gain ramps, FIR, sidechain compression, and lookahead limiter processing and drain through the C API. The probe observed CRT allocation and release during delay setup and teardown, and zero calls of either kind during prepared processing. [C ABI heap measurement procedure](../sdk/portable-dsp/README.md#call-fixed-gain-through-the-c-abi-preview)

<a id="portable-dspのcハンドルを並行処理で検証"></a>
## Verify separate Portable DSP C handles in parallel

Three threads processed different delay lengths with the C ABI installed on Windows. Each handle preserved its own history as processing alternated between interleaved and planar buffers. Two earlier C programs linked against ABI 1 produced identical output with the replacement DLL. [Using Portable DSP](../sdk/portable-dsp/README.md)

<a id="musicxml変換結果を配布監査に保存"></a>
## Retain MusicXML conversion results in the distribution audit

The distribution evidence now retains the opening-tempo conversion results so the matrix can check their identity across Windows, Ubuntu and macOS. With three simulated environments, the verifier detected missing and modified results. [Distribution verification procedure](RELEASE_POLICY.ja.md)

<a id="冒頭テンポ変更後の録音クリップの出力を検証"></a>
## Verify recording playback after changing the opening tempo

The five OSTFP checkpoints saved by the SDK reference host each supplied two WAV sources. An offline clip engine from a separate DAW rendered ten isolated stems at 48 kHz, which were compared with the original samples. At 100 BPM the recording start moved from frame 24,000 to 28,800, and the overdub from frame 36,000 to 43,200. Source offsets and the silent tail also matched. [Recording playback verification](../examples/sdk/musicxml-playback/README.md#daw-tempo-capture)

<a id="保存済みの再生テンポを使うmusicxml取り込みを検証"></a>
## Verify MusicXML import with a saved playback tempo

The case reuses 108.125 BPM from a valid Core 6.0 score and adds a dotted-quarter mark at 90. npm and wheel produced identical bytes. The input and four outputs passed the public Core schema. [Opening tempo verification](../examples/sdk/musicxml-playback/README.md#initial-tempo-reader)

A Windows DAW from a separate repository opened standalone Core and OSTFP files, changed six note velocities and saved copies. Both scores matched on reopen and preserved the playback timeline and printed tempo mark.

The same DAW's offline playback engine ran a test instrument that emits a short pulse for each Note On. At 48 kHz, one quarter note at 108.125 BPM produced a pulse at frame 26,636. Keeping the printed mark and changing the playback tempo to 120 BPM moved it to frame 24,000. PCM matched before and after adding the mark, and before and after the DAW resave. Hardware audio output and playback with ordinary instruments remain unverified.

<a id="conversionからostfpのスコアを取り出す"></a>
## Extract an OSTFP score from Conversion

The TypeScript and Python functional entry points now expose score extraction. A project with audio assets verified the original OSTFP bytes, extracted score bytes and list of omitted members. [Functional API architecture](../sdk/API_ARCHITECTURE.ja.md#conversion-entry-points)
