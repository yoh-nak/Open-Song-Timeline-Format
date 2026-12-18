<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-011.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-011.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-011.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-011.md)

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

[All entries](PROGRESS.md) · 1001–1100

<a id="保存renderの再発行と未知拡張のレビューを区別"></a>
## Distinguish Render re-publishing and unknown extensions reviews

The re-editing transition plan is written only if successful, and if the unknown extension remains, the specification and the SDK README adds that the target pass and original will be kept. Document changes based on the existing both Windows Converter testing. CI 46258978642 was not completed at the time of recording.

<a id="保存renderと未知のproduction拡張が併存する移行を検証"></a>
## Save Render and Unknown Production Extension Combined Transition Verification

Created a counterfeit with an unknown host extension to the re-editing 5.4 input, and even after the re-editing announcement, both Converter demanded a review of production.json and confirmed that they will keep the original. The Windows test is passed. Additional case isolation distribution CI is not confirmed.

<a id="保存renderのレビュー抽出を隔離配布で確認"></a>
## Save Render Review Extract by Isolated Distribution

All 4 jobs in CI 46258573400 were successful. The full byte extract of the subject Production and the above-writing refusal were verified in isolated npm wheel, and the subsequent review was distinguished from the out-of-Score refusal Windows experimentation. Public policy and response table. The following is the transition reservation if the unknown extension of Production that can be read by the candidate is saved with Render.

<a id="保存renderレビュー抽出の対象境界を確認"></a>
## Save Render Review Check the Objective Limits of Extract

Following the extract of the Production document subject to reservation, the same ZIP review subject-out score is specified and both converters return SDK.UNRESOLVED_RESOURCE and make sure that they do not create output. The Windows test was successful. Added refusal distribution is not confirmed.

<a id="保存renderの抽出条件を適合資料へ反映"></a>
## Save Render's extraction conditions to corresponding materials.

The diagnosis of the preserved Render's re-release in the unidentified cases, the production original extraction, the output written refusal confirmation range reflected in the transition draft and SDK response table. CI 46258573400 is running at the record time. SDK execution is not added only for changes to the document.

<a id="保存renderのconverter移行手順を整備"></a>
## Save the Render Converter Transfer Procedure.

Following the existing CLI tests and specifications, it was listed in SDK README from transition reservations to Production extract, explicit re-publishing, and candidate history verification. It also added how to identify the identity of the verification history from the target Render. No new implementation of the CLI was made due to the document change.

<a id="converterで保存renderの移行レビューを照合"></a>
## Save Render with Converter.

When fixed 5.4 storage Render is transferred, both converters remove the original Production and confirm that they return the same diagnosis, path, original ZIP and output ID. He refused to re-execute the above and retained the former ZIP. Windows test is passed. Additional cases of distribution are not confirmed.

<a id="保存renderの移行レビューでproduction原本を抽出"></a>
## Save Render Transition Review to Extract Production Original

In the case of fixed 5.4 storage Render that is normally retained by transition, both SDKs confirmed to return the full byte of the target pass, diagnosis, former Production and former ZIP. If the extraction maximum is less than one byte than the original document, refuse with SDK.RESOURCE_LIMIT. The Windows test has passed and the distribution is not confirmed.

<a id="stft窓係数の隔離配布結果を反映"></a>
## It reflects the isolation distribution of the STFT window factor.

CI 46258004416's all four jobs of Ubuntu and macOS passed, and both SDK's candidate readings confirmed the window bond and factor length contrast. Save Render's input failure and hash disconnect was distinguished as a subsequent Windows test. The following is the route to return the original document if the transition plan from 5.4 needs a Render review.

<a id="保存renderのstft窓ハッシュ不一致を検証"></a>
## Save Render’s STFT window hash uncompatibility verification

Keeping the same window asset and Manifest bonds and save the Render input hash only different candidates both SDK rejected in SDK.INVALID_MANIFEST. The Windows Audio Model test passed. The distribution of this contrast is not confirmed.

<a id="保存renderのstft窓入力欠落を検証"></a>
## Save Render STFT window input failure verification

The candidate OSTFP ⁇ ined the right length window asset and Production bonds, and confirmed that both SDK will refuse the only window-out input from Render dataInputs with SDK.INVALID_MANIFEST. The Windows Audio Model test passed. The distribution and audio processing are not confirmed.

<a id="stft素材窓のバイト形式と診断を仕様に追記"></a>
## STFT asset adds the window’s work form and diagnosis to specifications

Factor format and length, explicit bond to own Production, and the hash required for data input in the Save Render. Document changes based on normal examples verified in Windows and two types of diagnoses. The isolated distribution CI 46258004416 is running at the record time. The following is the save Render with the mask and window asset to independently verify data input failures.

<a id="候補stft窓係数の束縛と長さを両sdkで検証"></a>
## Candidate STFT window factor bond and length verified by both SDKs

FFT size 2 received two float64le factors and Render input binding candidates, and window asset rejected unresolved candidates and one factor candidates in separate diagnoses. Windows's Audio Model test was successful with both SDKs. Isolation distribution and sound processing are not confirmed.

<a id="stftマスクの束縛条件を仕様に反映"></a>
## The condition of the STFT mask is reflected.

The candidate OSTFP’s STFT mask readings recorded that even if the asset exists within ZIP, it is necessary to be clearly bound by the Property Production document. The document changes based on the contrast of both SDKs of the previous project. The previous normal case CI 46257672564 both OS native successfully, and isolated distribution is running at record time. The following is to match the clear bond and byte number if you have the asset of the STFT window factor.

<a id="候補stftマスクの明示束縛を検証"></a>
## Check the candidate STFT mask's clarification bond.

The candidate who kept the asset and hash within ZIP and only removed the Production's mask bond, both SDK refused in SDK.UNRESOLVED_RESOURCE. The Windows Audio Model exam passed. The distribution of the new case is not confirmed.

<a id="正常な候補audio-modelの原本保持を両sdkで照合"></a>
## Normal candidate audio model original retention in both SDKs.

The same candidate opened the OSTFP in TypeScript and Python, confirming the byte consistency of the former ZIP and clearly bound STFT mask asset. The Windows test was successful. The CI 46257331232, including the previous rejection counter, successfully performed all four jobs in both OSs. The new normal contrast distribution is not confirmed.

<a id="audio-model読込の検証範囲を対応表に反映"></a>
## Audio Models are displayed in the corresponding table.

The rejection case confirmed in both the SDK of the draft and candidates and the typescrypt's candidate normal readings were recorded in the SDK corresponding table. CI 46257331232 was successful in both OS's native candidate testing, and isolated distribution, including additional Audio Model tests, is running at record time. The following is to verify the distribution results, and the candidate's normal Python readings will be matched with the same input.

<a id="audio-modelの旧入力を移行レビューで扱う条件を明記"></a>
## Explain the conditions to deal with the old input of the Audio Model in a transition review.

The integrated window and asset ID, ready and unresolved ID contradictions were reflected in the compatibility document of the policy to treat the former ZIP and Production documents with a preserved status. The isolated distribution audit confirmed that the two SDK tests were selected. CI 46257331232 is running at the record time. This change is only documented.

<a id="候補ostfpのaudio-model読込を草案の診断と照合"></a>
## The candidate OSTFP's Audio Model readings are based on the diagnosis of the draft.

We created a contrast that integrated the score and production version hash. The combination of the integrated windows and asset ID, ready and unresolved objects, both SDK refused in the same diagnosis as the draft. The Windows Audio Model test passed. The distribution and audio processing are not confirmed.

<a id="audio-modelのスキーマ対照を両sdkの読込で確認"></a>
## Check the audio model’s scheme contrast with both SDK downloads.

The integrated STFT window and asset ID combinations, and the ready editing plan and unresolved ID combinations were added to the same OSTFP entrance with both SDK refusing a return test. The Windows Audio Model test was successful. The same input, isolation distribution and processing engine for the candidate version of Reader is not confirmed this time.

<a id="audio-modelのeditplan状態の構造差分を対照"></a>
## Comprove the structural difference in the EditPlan status in the Audio Model

Fixed 5.4 scheme allowed ready and unresolved ID combinations were added to the candidate's local and public intended ID refusing return exam. Checked the normal form of ready and unresolved storage form with unresolved ID. Windows TypeScript candidate matching test was successful. Python, isolated distribution and Audio Model are not running this time.

<a id="stft窓参照の54と候補の構造差分を実測"></a>
## STFT window reference 5.4 and candidate structural differences

It confirmed that the combination of the integrated window and asset ID in a fixed 5.4 scheme will be rejected by the 6.0 candidate’s local and publicly scheduled ID. The candidate’s integrated window (without asset ID) and the asset window regular contrast were also passed. The typescrypt application test in Windows was successful. Python, isolation distribution and actual processing are not implemented this time.

<a id="固定54と60候補の構造差分を整理"></a>
## Fixed 5.4 and 6.0 candidate structural differences

JSON Pointer and the candidate scheme of the transition book combined the scheme material with six system structural differences and the impact on transition. The local candidate inheritance review and the candidate matching exam on the TypeScript side were successful. Python and isolation distribution are not running again this time. The following is to verify the audio model input that requires review due to the candidate’s limitation in contrast with the fixed version.

<a id="公開予定スキーマと現行規範資料の一致を再確認"></a>
## Re-confirm the public scheme and current standard documents.

Generated candidate layout in 7616c36 and confirmed the bits consistency with 16 bandle files, 15 schemes offline compilations, and the work tree of the standard package materials. The public policy has been re-established. There is no public URL. The following is to match the variation of specifications and the heritage relationship of the public scheme.

<a id="履歴退避と原本復元の隔離配布結果を記録"></a>
## Recalling the outcome of historical removal and original restoration isolation distribution.

All four jobs in Ubuntu macOS with CI 46256197194 were successful. The original restoration from the candidate for any supplement and the 5.4 projections of the current state verified in Windows were distinguished in the corresponding table. The verification of the standard text and identification to be officially issued and the remaining SDK contracts will continue.

<a id="退避済み補足文書が現在状態の54投影に出ないことを確認"></a>
## Confirm that the removed supplementary document does not appear in the 5.4 projection of the current state.

The candidate projected the current status to 5.4 and both the evasion documents and the original ZIP were not included in the output, and the exclured history ID returned to the result. The Windows Design Scheme Compliance Test is completed with end code 0. Added projection contrast distribution is not confirmed.

<a id="候補の履歴復元と現在状態の投影の扱いを明記"></a>
## The candidate's history recovery and the processing of the current state of projection.

The explicit evasion of the arbitrary supplementary documents was made possible to track the conversion to the candidate, the former ZIP recovery, and the current state of 5.4 projections. In addition to both Windows SDK tests, Ubuntu’s isolated distribution CI 46256197194 passed. The macOS isolation distribution is running at the time of recording. The following is to verify directly with both SDK that the members who have been evacuated from the current state projections are not mixed.

<a id="任意補足文書の退避でパスの大文字小文字を検証"></a>
## Checking the big letters of the pass by avoiding arbitrary supplementary documents

After passing a different big and small letter pass, both SDKs added a return case that they refused in SDK.INVALID_ARGUMENT. The Windows Design Scheme Compliance Test, including candidate transfer and original restoration in fully consistent designs, was completed with end code 0. The isolation distribution of this case is not confirmed.

<a id="任意補足文書の候補移行復元を手順化"></a>
## Recover and recover the candidate document.

Combined with the Converter's existing conformity test, the transition plan to 6.0 candidates and the 5.4 original complete recovery were added to SDK README. Identification of the passport, unused output, and the identification of the time of restoration. No new exams were conducted by the document change. The CI 46256197194 with additional API returns is running at the record time.

<a id="未対応の任意補足文書を候補の履歴から復元"></a>
## Recover unreported additional documents from the candidate's history.

The two SDK confirmed that the non-responsible and any additional documents were dismissed with explicit designation and converted to candidate, the document was not active in the candidate and the original 5.4 ZIP was fully consistent with history recovery. The Windows Design Scheme Compliance Test is completed with end code 0. Additional cases of isolation distribution CI are not confirmed.

<a id="dsp補足文書のハッシュ検証が両osの隔離配布で通過"></a>
## DSP add-on documents have been hacked through the isolated distribution of both OSs.

In CI 46255726775 the Ubuntu macOS successfully completed all four jobs in the native candidate and isolated distribution exam. Hash refusal was confirmed by the candidate of isolation distribution. Update the SDK response table and status. The following is to comply with the candidate's return and the conditions required for the explicit selection of any non-responsible documents.

<a id="dsp補足文書の隔離配布と製品非依存の検証範囲"></a>
## DSP Additional Document Isolated Distribution and Product Non-Dependent Verification Range

In CI 46255458309, the isolated distribution and native testing of Ubuntu macOS passed, confirming the return of the additional documents in the distribution version. Added hash refusal, CI 46255726775 passed the native testing of both OSs and isolated distribution is running at record time. The SDK corresponding table was compiled in a composition that contains evidence obtained in the independent exam.

<a id="補足文書の対応範囲を適合台帳から参照可能にした"></a>
## The extent of the corresponding document was made available from the corresponding book.

From the Manifest classification linked to the standard draft of arbitrary supplementary documents, and reflected both the SDK's tests on the preservation of the DSP supplementary documents and hash disconformities in the corresponding table. In the matching book check, we verified 19 categories and fixed 89 files. There is no additional SDK. CI 46255726775 was successful by the Ubuntu native, and the remaining 3 jobs were running at record time.

<a id="dsp補足文書の適合条件を規範草案へ反映"></a>
## DSP add-on document compliance conditions in the draft standard

The candidate Reader added that before interpreting this article as JSON, the full bits deployed would be matched with the SHA-256 of Manifest. In the reverse screenshots identified the family and version of any additional documents that are currently corresponding. With the document changes based on the previous Windows test, a new running test has not been carried out.

<a id="dsp補足文書の完全バイト照合に拒否ケースを追加"></a>
## Add a rejection case to the full bit of the DSP supplementary document

Added only modifications to the JSON of the supplementary document and added entries that retained the old SHA-256 of Manifest. The structural declaration also confirmed that both SDKs will return the SDK.INVALID_MANIFEST in the Windows candidate conformity test. The previous travel tests were successful with the Ubuntu, macOS Native Jobs and Ubuntu Distribution Jobs of CI 46255458309, and the macOS Distribution Jobs are running at a record time. Added refusal case distribution results are not confirmed.

<a id="任意のdsp補足文書の逆投影を両sdkで照合"></a>
## Re-projection of any DSP supplementary document with both SDKs.

Fixed 5.4 case 04, after candidate editing, and after 5.4 projections, the Additional Document Manifest Declaration and full byte were confirmed by Python. SHA-256 in ZIP is compatible with TypeScript. The entire Windows candidate matching test was completed with end code 0. Additional cases in isolation distribution CI are not confirmed.

<a id="候補ostfpから54への投影条件を役割別に記録"></a>
## Candidate OSTFP to 5.4 projecting conditions in role-specific record

It combined the reverse projection implementation of TypeScript and Python, the candidate matching test, and the transition agreement, adding output versions and exceptions of each document to the back-end chapter. Save Render, Prepared Session, separate returns of evidence, and historical differences not included in the old output. Only by modification of the document, the examination was not carried out. The following will be the complete occupation retention of the arbitrary supplementary document as a verification item for the candidate return.

<a id="候補スキーマの識別子と文書版を対応付け"></a>
## Identify the candidate scheme and documentary version.

In this article on Compatibility and Edition Management, we added a response table for how to set up the candidate URIs and the six co-packed document roles. They generated the public layout of the candidate version locally, verified the identification of 16 record files and the offline compilation of 15 schemes. There is no difference in SDK implementation. The following is to refer to the possibility of projection to 5.4 to the role of the document.

<a id="配布監査の記録を再照合"></a>
## Repeat the record of distribution.

I linked Windows’s isolated distribution results to Commit ecbe0fe and re-confirmed the hash in the npm, wheel, CLI log session logs. Ubuntu and macOS successfully verified and uploaded results with CI 46254744555, and confirmed results ID and ZIP SHA-256 with public API. Because the download URL was not able to obtain ZIP, the byte connection outside of CI was not confirmed. The following is to verify the identification of the candidate scheme and the response to the standard text.

<a id="有限visit時間比較の仕様判断を記録"></a>
## Limit Visit Time Comparison Specifications

The entire plan reflected the limit by no time axis, Visit order, Section order, and Score duration in a 6.0 decision record. The changes described the behavior confirmed in Windows's isolated npm wheel, no changes in SDK's runtime. At the GitHub Actions 46254744555 of the Amendment Committee 80073b9, the native candidate test and isolated distribution jobs for Ubuntu macOS successfully each. The independent re-upload of the results is not implemented. To the official release, we will continue to verify the response of the candidate schema identificator and the correspondence book.

<a id="配布ciの候補score時間比較を修正"></a>
## Distribution CI's candidate score time comparison modified

The failure of the isolated distribution CI of Ubuntu and macOS has been repeated in a schema-based Windows review. The draft scheme revised to accept the rejection expectations of 6.0.0 that remained in the review and added the rejection of 6.1.0 that was not responded. The entire project scheme review using TypeScript and Python in Windows is completed with end code 0. The following is to check up the Ubuntu macOS distribution CI and results of the amendment committee.

<a id="有限visit時間比較の隔離配布監査"></a>
## Limited Visit time comparison isolated distribution audit

In Windows x64, ecbe0fe was built into the npm package and Python wheel and installed on a new isolation. sdk-distribution-kj8I4w completed with end code 0 and confirmed duration neglect, reverse sequence section, previous Visit offset, both ends out of range refusal, rigorous decimal comparison from the real distribution entrance. The latest changes in the OS are not confirmed. The following is to match the verification items required for the release of the candidate specification and the current CI evidence.

<a id="有限visit時間比較の先行visitオフセット"></a>
## Limit Visit time comparison prior Visit offset

480 Tick's advance Visit was placed behind the sequence and verified to solve the latter Visit range in accordance with the order of play fixed in ordinal. Windows built-in TypeScript and Python sources confirmed the comparison of 720 to 1440 and the rejection of pre-start and end over. It has been updated the isolation distribution case. The outcome of the distribution is not confirmed.

<a id="並べ替えた有限visitの区間をまたぐ時間比較"></a>
## Time comparison of the limited visit area.

Create a Visit to move from the next Section to the next Section and verify strict time in a part range that crosses the limits of different pace. We confirmed that the TypeScript built output and Python source in Windows accepted 0.60 seconds and rejected 0.599999999999 seconds. The same contrast was added to the isolation distribution audit. The results of the isolation environment are not confirmed. The following is the case where the length of the other Visit is added to the previous offset.

<a id="有限visitの厳密時間比較でscoreのduration省略に対応"></a>
## Limit Visit's strict time comparison responds to Score's duration missing

Explain comparison API uses the limited Visit source range when missing. Build TypeScript in Windows and verified the declaration of 0.96 seconds in both SDKs, slightly short upper limit, clear null, Visit end below. Added a discharge case to the distribution audit. The outcome of the distribution CI is not confirmed. The following is the comparison of the multi-source areas that are sorted.

<a id="sdkの製品非依存方針を現行資料に反映"></a>
## SDK's non-dependence policy reflects the current document

The development plan and the status book were removed from the product-indicated integrated targets and test items, aimed at the interoperation of independent hosts and tools. Adding the sound layer, note division, and velocity changes left as common operations, and the description and test names were combined with operations. We searched for existing implementation and public contracts and confirmed that the deleted product dedicated API adapter has not remained on the current path. Past progress records and fixed 5.4 documents are treated as history. No changes in the implementation time. The following is the time limit comparison for Limited Visit to check the treatment of any fields of the candidate Score.

<a id="候補60の有限visitに厳密十進時間比較を適用"></a>
## Apply a strict decimal time comparison to candidate 6.0's limited Visit

A clear time limit comparison API accepts a candidate score of 6.0.0 in addition to the conventional 5.4 and draft. It rebuilded TypeScript in Windows and confirmed that the candidate 960 Tick and 62.5 BPM received 0.96 seconds and refused 0.9599999999999999 seconds. Add the same contrast to the isolation distribution audit. The default of the specification, the storage format, and the existing Wire Rules of the Offer will not change. The judgment of the formal release was united as proof of conformity of non-dependence of the product.

<a id="visit再生前提の照会に有効な演奏ロールを追加"></a>
## Add effective play roles to the Visit Playing Principles.

In TypeScript and Python, it solves Visit Part, the playingRole of the Source Tick, and Track in order for default values and returns the values and derivatives. Using the same Part replacement verification as the road list, the fixed Note gate remains the usual. 5.4 Role replacement in OSTFP, candidate and reverse projection, the same source time role of the other Visit, and the semi-open end track standard. The candidate-friendly script, TypeScript Build, and Audio Model returns successfully in Windows. The isolation distribution results are not confirmed.

<a id="ostfp移行前後でvisitの再生前提を照合"></a>
## The OSTFP transition after the visitor's re-establishment prescribes.

5.4 original, 6.0 candidates, and 5.4 reverse projections all confirmed the presumption that the fixed part's Note would be pronounced in 320 Tick and the Visit end would be cut in 480 Tick. The next open part requires external realization and does not return the fixed Note gate. In the Windows candidate matching script, both TypeScript and Python passed. The output is pre-view and no sound rendering is done.

<a id="ostfp往復で有限visit共有素材productionのscore-pinを照合"></a>
## OSTFP travel with limited Visit, Shared Asset, Production’s Score Pin

Scores with limited Visit and explicit role replacement were verified by OSTFP with assets shared by Production, Expression, Core and Express. 5.4 Projects and candidates from OSTFP to 5.4 were projected and the Score Hash of the Road, Part Asset Binding and Production. The original 5.4 ZIP was restored from history with full byte and the SHA-256 of the projected package in both SDKs matched. Windows candidate matching script has succeeded. Additional cases of isolation distribution CI are not confirmed.

<a id="候補core移行で有限visitのpartを完全バイト保持"></a>
## Keep the full job of the limited Visit part in Core transition

The 5.4 counter score was drafted, the candidate passed to the 6.0 and 5.4 projections. Visit is listed in the ordinary reverse order, including the same Track's explicit Direction replacement and a free sequence. Acceptance of the candidate scheme in Windows, TypeScript and Python candidate byte consistency, both SDK routes consistency and 5.4 projections and original byte full consistency. Running is the source SDK pathway of the candidate corresponding script. Additional cases will also be executed in the distribution CI. The candidate OSTFP with asset and Production complies with the same conditions.

<a id="有限performance-planの隔離validatorを3環境で確認"></a>
## Identify the limit Performance Plan isolation Validator in 3 environments

Clean 7bb5583 Windows audit sdk-distribution-L2cwBh and CI 46252021493 Ubuntu macOS distribution, registered npm wheel entries returned the 5.4 single score and candidate OSTFP plans at the same value and denied the missing plans. We downloaded two CI results and re-confirmed the SHA-256 of the distributed ZIP, the execution committees, the internal package files and the CLI success logs. This audit for Windows has no schema input. The next is to examine the scope of implementation and reference of the plan in the transition between generations.

<a id="隔離npmwheelの有限計画validator試験を追加"></a>
## Isolation NPM Wheel Limited Planning Validator Test Added

Distributed CLI audits match the fixed expectations of a limited plan for 5.4 single score and 6.0 candidate OSTFP, and test the JSON diagnosis and end code of no existing plans. Fix the plan and input and use the registered run entrance of the npm wheel. The JS system and differentiation tests are conducted. The results of the isolation distribution audit will be recorded the next time.

<a id="有限performance-planのvalidator-cliを追加"></a>
## Add Validator CLI to the Limit Performance Plan

Add --performance-plan PLAN_ID to both TypeScript and Python CLI. Repeat the existing version identification and Score-OSTFP plan verification, and return the JSON diagnosis when successful. In Windows, the candidate single and candidate OSTFP were tested in both CLI and all output was consistent, the missing plan was completed in all combinations and confirmed 1 SDK.INVALID_STRUCTURE. The same candidate added the success case of the OSTFP to the candidate CI. The normal Validator pathway remains existing.

<a id="準備済みセッションの再束縛でvisit-part変更を拒否"></a>
## Refuse to change Visit Part by re-binding the ready session.

In TypeScript and Python, add to the areas, compare the default way of implementation with the Visit’s Part Declaration. The candidate who has changed the open to silent in a state of keeping the play time is rejected and the candidate who has only changed the plan name can be accepted. Check the case of refusal for common input with TypeScript Build in Windows, and the case of refusal and acceptance for Python. The candidate also added a contrast to the part change. The existing format of storage does not change.

<a id="typescriptpythonの有限経路でtrack-partを検証"></a>
## Check the Track Part with a limited path in TypeScript and Python.

The single Score and verified OSTFP path API test and project the way Visit Part is realized, the role of the same Track, and the intersection of the resource area. Remove and keep the air series and refuse to repeat the related Track playingRole. I compiled TypeScript in Windows and confirmed that the same candidate's Part output coincides with Python, and both refused to replace outside the area. We have added a common CI connection with C++. Reproduction is another project.

<a id="typescriptpythonの検証済みostfpから有限計画を取得"></a>
## TypeScript and Python certified OSTFP.

The existing OSTFP test results have been added with a limited plan reading method. Use the same processing of single routes and obtain the range without editing or session creation from certified Scores. In Windows, the typeScript build and the single and candidate OSTFP sessions of both languages have been successful. Add the same comparison to the candidate. The meaning of the test is the next project.

<a id="typescriptpythonで単体scoreの有限経路を取得"></a>
## TypeScript and Python have a limited score path.

Obtained the single core plan with ID and added a public API that returns the default way of implementation, the starting location of Visit and the entire area. Communised session verification and inter-zone processing, ⁇ ining existing session entries and anchors. Compile TypeScript in Windows and verify the consistency of both language single projection and session projection for the same candidate score. Python’s final life cycle test was successful. Part verification and direct entrance from OSTFP is the next project.

<a id="rustのostfp読み取りから有限計画を直接参照"></a>
## Rust’s OSTFP read from the limited plan.

Not copying the score byte of the verified OSTFP and adding the entrance to obtain the plan, area and part. Compatible with the Manifest’s Score version and projected in the same processing as the single Score API. Add a contrast that can replace the same playingRole only once between the two areas of reverse sequence. Windows Rust 1.85.1 has a total of 19 candidates. The previous CI 46250741858 and Ubuntu macOS candidate jobs were also successful.

<a id="rustのvisitロール照合で重複と重複区間を拒否"></a>
## Rust's Visit Role Refuses Repeating and Repeating Area

Fixed 5.4 COMPLETE_MANUAL's same Track's playingRole non-replication rules, start the role of the related Track to check in Tick order and refuse ID replication. Instead of checking all Directions for each Visit, reuse the index in Track units and search for the range that crosses the source area. If the same Direction crosses several source areas, the replacement is treated as one. Windows Rust 1.85.1 has been successful with 19 ordinary and 1 candidate interoperations.

<a id="共通候補ostfpでrustのvisit-part投影を照合"></a>
## Joint candidates in OSTFP view Rust's Visit Part project

The common candidate OSTFP generated by TypeScript added Visit to replace the playingRole of the same Track and Visit with an empty replacement without intersection in the direction end/start limit. Rust returns the way and role replacement to the ordinal order, and the interregional routes continue to match the prepared session. Windows Rust 1.85.1 has a total of 19 operations and 1 interoperation successfully. The new case of common input on the C++ side is waiting for CI.

<a id="rustの単体score経路でvisit-partとロール置換を検査"></a>
## Test the Visit Part and Roll Replacement on Rust's Single Score Path

Track realization method, arbitrary roles, replacement missing and returns the air sequence. Verify the intersection between the valid playingRole of the same Track and the semi-open source area, and refuse the replacement of unresolved Track/concurrent leaks and exchange outside the area. As the current case of fixed 5.4 distribution did not find a limited plan, we created a 5.4 format counter input. Windows Rust 1.85.1 usually has 19 and one candidate interoperations successfully. Reproduction and audio processing are not subject to objective.

<a id="rustで単体scoreの有限performance-planを取得"></a>
## Get a limited performance plan with a single score in Rust

We specified the plan ID and added a reading-specific API to obtain the default method of implementation, Visit order and starting location and length between all areas. Use the same area verification as the prepared session to maintain the existing API. Windows Rust 1.85.1 has a success with 18 common and one additional, which fully match the Score plan and session routes from the candidate OSTFP produced by TypeScript. Reproduction and restructuring are outside of the objective. The following is to match the corresponding range of single 5.4 entries.

<a id="githubの候補配布成果物を取得して再検証"></a>
## Get GitHub candidate distribution results and re-test

It has achieved the result of the CI 46249954906 Ubuntu and macOS. Compatible with the GitHub API’s ZIP SHA-256 and after the implementation, the npm wheel, candidate scheme, standard material, audit log, and travel test entries passed the verification. Both audits start and end match the clean work tree of 20c7de8. Added the use examples of Visit all areas to the API reference and verified the same area output after rebuilding TypeScript in Windows. The first local verification failed using the old dist. Officially issued and unreported areas remain.

<a id="ci成果物を期待するソースコミットに照合"></a>
## I look forward to the results of the source committee.

Added the --source-commit to the result verifier. In CI, the audit starts and ends clearly and passes verification if both committees agree with the executive committees. With the local Windows audit results, we accepted the recorded commits, rejected the separate commits and confirmed that the existing --scope clash was passed. The previous CI 46249954906 is ongoing at the time of confirmation, and the remote result download control has not been carried out.

<a id="配布ciの候補証拠を再検証可能な形で保存"></a>
## Distributing CI candidate evidence in a re-verify form.

We added 14 days of execution results to each successful OS distribution job. The objects include npm wheel for the isolation test, catalogue, draft and candidate scheme, audit log, fixed travel test entries. Installation and cash are outside of the target. We only extracted the same collection from Windows's clean audit results and confirmed that the verifier with SDK compatibility range was successful. Repeat links after upload and download on GitHub are checked in the following CI.

<a id="クリーンなwindows候補配布の全監査を完了"></a>
## Clean Windows Candidate Distribution Full Audit

Windows x64's Node 24.19.0, Python 3.13.9, TypeScript 5.9.3 and setuptools 77.0.3 recorded e225cdf's clean start and end. sdk-distribution-wlL0vm isolated npm wheel, candidate matching log, public candidate 15 schemes, reproduction catalogues, redelivery and storage travel verified. The result material verifier was re-functioned with SDK response range. The previous CI 46249293989 was successful with four jobs in the Ubuntu and macOS candidate and distribution. Officially issued and uncertified areas remain.

<a id="候補配布の生成元照合を仕様資料に反映"></a>
## Representation of the candidate's product in the specific material.

The original text of the candidate at the time of production, the re-check of history results, and the response bit text of the issue were listed in the document of the distribution catalogue. The corresponding book contains 19 series and fixed documents with 89 references. CI 46249293989 is running at the time of confirmation. The following is to run Windows isolated distribution audits, including the candidate scheme, in the clean work tree after document update.

<a id="配布候補の規範資料を生成元のチェックアウトと照合"></a>
## Distributing the standard data of the candidate and check-out of the generator.

Compare the standard material collected in the candidate distribution audit with the full byte of the generator source file after the modification of the standardization. Traditional history results verification keeps compliance with the same packaging directory. If the local accepted normal candidate layout and modified the standard material and updated the directory hash, it was confirmed that the generator's source match would refuse. This contrast was added to the candidate distribution exam. The actual publication and official identification is a different project.

<a id="公開候補の再生成と目録外ファイル拒否をciに組み込み"></a>
## Re-generation of public candidates and rejection of files out of the catalogue in CI

Created a candidate public layout in two independent output directories, registered and recorded 22 byte consistency of files, and 15 schemes of offline compilation. We confirmed the rejection of additional files in four locations of candidates, inheritances, standard documents and routes, and incorporated the same counterfeit into the distribution audit. The catalog v2 uses the entire collective testing, and the old catalog retains the traditional testing. The results of the implementation of additional cases in the distribution CI are not confirmed.

<a id="公開候補スキーマ配置の未収録ファイルを拒否"></a>
## Rejected the unrecorded file of the public candidate scheme layout

Locally reproduced the public candidates of the catalog v2, compiled 15 schemes offline, fixed 5.4 documents 89 and 19 series references checked in the register. The verifier, in addition to the standard material, complies with the real file collection of layout routes, candidate schemes, and hereditary schemes. We confirmed that we would accept the normal layout and refuse to add unregistered files to each place of route, candidate, and inheritance. The official identification and the issue will remain.

<a id="隔離配布sdkで分散セッションの再配送と監査ログを確認"></a>
## Isolated distribution SDK to verify the re-session and audit logs.

CI 46248605108 passed all the distribution audits and candidate jobs for Ubuntu and macOS. Distribution audit procedures, including the re-delivery test and the matching of independent logs, were listed in public policy. The local audit of Windows sdk-distribution-IlcXsk also successfully compiled the TypeScript 5.9.3 build, isolated npm wheel running, re-send logs and distribution identifiers. This execution does not use scheme entries and does not allow you to be affiliated with a single clean committee because there is document updates during auditing. It does not include real networks or timetown exam. The following is to meet the resting conditions of the public scheme and reproductivity in the distribution targeted environment.

<a id="分散セッションの再配送結果を配布監査ログに束縛"></a>
## Distributed session re-distribution results are bound to the distribution audit log.

The isolated SDK audits re-distribution results out into an independent JSON log, and the result material verifier confirms the content consistency with the length, SHA-256 and audit report. The old reports are treated by the traditional testing pathways. Local synthetic results confirmed the acceptance of old form and normal logs, report disconformities, log modifications, and lack of identification information. Complete isolation distribution audit is traced by CI.

<a id="分散セッションの順序逆転と再配送を照合"></a>
## Distributed session order and re-delivery.

Give the stop before the start with an independent test host and make sure that Python refuses to save the status. After receiving the start and stop in order, TypeScript re-opened the same SQLite and agreed that no more modifications were made with the clock anchor, the original event, and the delayed start re-sending. Windows's Node 24.19.0, the existing TypeScript Build and Python Source audit scripts succeeded. Real network and clock synchronization are outside the exam. The same test in the isolated distribution is waiting for CI.

<a id="分散セッションの候補適合証拠を台帳に登録"></a>
## Registration of the candidate for the dissemination session proof.

The existing fixed 0.7 history and SQLite records have been added to the four-language fusion of the reverse Section route, the rejection of re-binding that changed the rear range, and the Rust's end, repeat and total player verification points. Node tools/check_conformance_inventory.mjs has been run and checked 89 references to 19 series and fixed materials. This test does not perform SDK. The public name space and the edition connection are still candidate, and evidence of execution of the return along the hour and delivery limits in the independent host remains.

<a id="後続区間の変更を拒否する再束縛契約を記録"></a>
## Refusing to change the subsequent zone.

With CI 46247998990's Ubuntu and macOS candidate job, TypeScript and Python refused to move only 1 Tick between the background. Verify the code and reflect in the standard draft and response table that the transition from the draft to the candidate and the preservation and conformity of the producing candidate pass the same comparison. This time no code changes. The following is to check the candidate public requirements other than the limited route of the session.

<a id="逆順section経路を固定期待値で照合"></a>
## The reverse section route is fixed with the expectations.

CI 46247897903 confirmed the success of Ubuntu and macOS candidate jobs. For the same input, all TypeScript, Python and C++ areas matched, and Rust also met the fixed expectations for StartTick and length. Three language comparisons also added the same fixed expectations, so that we could detect the same errors in all implementations. The CI 46247998990 of the re-binding test that moves only the latter zone is ongoing at the time of confirmation. Differences and status tested JSON.

<a id="visitの後続区間だけを移動した候補の再束縛を拒否"></a>
## Rejected the re-binding of the candidate who moved only the post-season area of Visit

The CI 46247748415 Ubuntu and macOS candidate jobs confirmed the inter-zone consistency of TypeScript, Python and C++. Additional tests are to keep the source Tick, each Visit Start Tick, and play length, and move only 1 Tick to the source position between the background areas. TypeScript and Python will return the SDK.UNSUPPORTED_FORMAT when re-linked. Differences and differences have been tested. The final CI result between the additional case and the entire Rust area is not confirmed.

<a id="rustで準備済みvisitの全区間を取得"></a>
## Rust is ready to get the entire area of Visit.

Additional API has been established to get the entire area in the prepared route of the candidate OSTFP. Maintain the existing routes and APIs, and verification was shared. In the common test input of the reverse section, the Source Performance start Tick and the length are matched between three areas. Differences are checked, and Rust running is waiting for CI.

<a id="有限visitの全区間をセッション検証から取得"></a>
## Get the entire area of Limited Visit from session checking.

TypeScript and Python’s verification results have been added to the full range of Source and Performance Start Tick and length. The candidate requires not only the first position, but also the same entire area. Keep anchor and wire formats. Add the entire interconnection with C++ to CI with the common input of reverse Section. The test is done and the execution is waiting. Next is the entire project of Rust.

<a id="有限visitのtimeline終端対照がubuntumacosで通過"></a>
## Limited Visit Timeline Terminal Conversion passes through Ubuntu and MacOS

In 16971e1's CI 46247527801, both OS confirmed the end consistency of the TypeScript and Python Public API exam and the success of the steps, including the end counter-Rust candidate exam and the zero-totally play length over. At the time of confirmation, all C++ candidates and distribution audits are underway. The next project combines the area projections of multiple Sections between languages.

<a id="有限visitの候補ciに固定54資料の展開を追加"></a>
## Add a fixed 5.4 file displays to the limited Visit candidate CI

The end test procedure failed in the Ubuntu macOS candidate job of CI 46247346906. In the Ubuntu log, the fixed 5.4 10-generative-portable-project.ostfp used for public session testing was unplanned and did not reach the test base. The candidate was modified to the existing bootstrap_baseline.py in CI and then tested. Differences are tested. After the modification, check out the results of running TypeScript, Python and Rust in CI.

<a id="有限visitの境界規則を移行草案に明記"></a>
## The limitation of the limitation of the limitation of the limitation.

The candidate SDK addressed half-open intervals, end consistency, the negligence of declaration ends, and Section reference order described in the transition draft. Rust's counter case added a clear null of duration, and the total player's exceeding declared the timeline end exceeding and uncoverable input. Differences are tested. CI 46247346906 is ongoing at the time of confirmation, and this Rust case’s execution is waiting for the next CI.

<a id="timeline終端の公開api試験を候補ciで実行する設定を追加"></a>
## Add the settings to run the Open API exam at Timeline End with the candidate CI

In the CI 46247008673 Ubuntu macOS candidate job, the reverse Visit Section joint entry was successful. TypeScript and Python tests, which added end-conversion, were not included in the test name selected by the usual distribution audit, so the candidate added the running procedure to the CI. The procedure selects the appropriate test for the public session API of each language. Check the difference and status of JSON. The results of the new procedure are waiting.

<a id="有限visitのtimeline終端対照を追加"></a>
## Add a limited Visit timeline end contrast.

TypeScript and Python open-session creation API test SDK.INVALID_STRUCTURE if it matches end 3840 and 1 Tick exceeds. Rust's candidate session match also match the existing Section path that coincides with the end 30 and the direct range of 1 Tick over. C++ has an equivalent existing candidate CI case. Confirm the JS structure and differences. Execution is waiting.

<a id="有限visitのソース終端を4言語で統一"></a>
## Unite the source end of Limited Visit in 4 languages

At CI 46246922749, the candidate job for Ubuntu and macOS was successful, confirming a three-language Visit starting position. This time, in line with the existing C++ testing, we will declare that TypeScript, Python, and Rust will refuse the solution of the source range beyond the Timeline terminal. The half-open interval that corresponds to the end is acceptable, and when the duration is missed, no additional end is estimated. Differences are checked and the execution check is waiting. Next is the final match and 1 Tick over common counter test.

<a id="逆順のvisitとsectionを共通適合入力に追加"></a>
## Add reverse Visit and Section to common matching entries.

CI 46246788664 confirmed the success of Ubuntu and macOS candidate jobs. Includes C++'s empty sequence, dismissal and structural diagnosis amendments. In the following common entry, the list of Visit was reversed to the ordinary and the previous Visit was divided into two Sections in the reversed time series. Keep the previous Visit's first source Tick 480 and the next game start Tick 480 and detect implementations that break the sequence and source time series. Examination and differentiation tests. Updated entry is waiting.

<a id="有限visitの開始位置を3言語でci照合"></a>
## Limit Visit starts in 3 languages.

From the same play route design and candidate OSTFP, using TypeScript and Python session verification and C++ Score summary to match Visit order and each Source Performance StartTick. The comparison is the starting location of Visit. The same project between the entire area, Part, and Rust is a different project. The difference is checked and the execution is waiting.

<a id="有限visitのci診断期待値を修正"></a>
## The limit Visit diagnosis expectations are modified.

The CI 46246612599 Ubuntu MacOS candidate job failed. In Ubuntu's log, we correctly rejected out-of-range roll replacement and confirmed that it returned the SDK.INVALID_STRUCTURE. Since the CI side had expected SDK.UNRESOLVED_RESOURCE, it classified three replacement, Section Repeat, and Timeline end transition as structural violations that violated time conditions. Unknown Track expects reference unresolved. The following is the Candidate of the Amendment Committee's CI and the same entry language.

<a id="有限visitの空の置換先をci照合対象に追加"></a>
## Add a limited Visit space replacement to the CI subject.

For the same Track, the first Visit specifies the valid replacement and the next Visit does not cross the existing role. In another fixture, the key is missed. C++ README adds public order and treatment when ignored. The 3651609 CI 46246612599 is running at the time of confirmation. This test is waiting. The following is the same entrance of the limited play path between languages.

<a id="cで有限visitのpart設定を公開"></a>
## In C++, you will be able to set up a limited Visit part.

Track, realization methods, any role and replacement points can be obtained in the original line. Keep the unidentified and empty line of replacement. The CLI project extended the CI. Differential testing is carried out. The C++ performance results are waiting for CI. Next is the language of the play route.

<a id="sdkの製品非依存方針を再確認"></a>
## Recognize SDK's non-dependence policy

The search confirmed that there were no previously deleted Studio dedicated APIs and product-indicated adapters to the implementation, samples and current CIs. The standard policy and development plan cleared the policy of removing the implementation order and internal specifications of the product from the criteria of judgment of public API. Past exam records and 5.4 fixed documents are kept. Because there is no implementation difference, the SDK execution exam is missed. Next is the Visit Part of the Common Limited Performance Plan.

<a id="有限performance-planの演奏区間をc-score概要へ出力"></a>
## Exit the play area of the Limit Performance Plan to C++ Score Summary

Order the Visit in order, connect the section-defined areas in order to return the source start Tick play start Tick length. CLI output and independently calculated areas from the candidate score. The public projection and reproduction of the part remains. Public structures need to be rebuilt. Differences are tested. I wait.

<a id="cで有限visitのソース区間と総演奏長を照合"></a>
## In C++, limit Visit’s source area and the overall player range are combined.

In accordance with the fixed version § 6, the Section in Visit refuses to repeat the area and declare the time line ends. Repeat the range for trial, but the original order does not change. The total player of the plan is also limited to the maximum security Tick. Reversal next section, repeat, Timeline end passes to the test. The difference is checked, I wait.

<a id="cでvisit内の演奏ロール置換を検査"></a>
## Test the role replacement in Visit in C++.

In accordance with the fixed version’s limited Visit rules, the replacement is limited to what crosses the source area with the same Track’s playingRole. If the role of Visit and the existing role collide, a clear replacement is required. Shift the source range to 1 Tick and add a counter test that will not apply for replacement. The difference is checked, I wait.

<a id="cで有限visitのpart参照と実現方式を検査"></a>
## In C++, limit Visit’s Part Reference and Examination Methods

In the Visit, the part indicates the existing Track, not repeat the same Track and make sure that you use Fixed Open Silent. The rejection case that specifies the Clip ID instead of Track was opposed to the normal case. The role replacement and time meaning tests remain. Differences are tested. The results are waiting.

<a id="cで有限performance-planのvisitを検査"></a>
## Check the Visit of the Limited Performance Plan in C++

Fixed Core orderedFinite Plan and Visit ID, default policy, consecutive ordinal, exclusive reference range or Section reference check. Add to the exam the acceptance of the indigenous ordinal described in reverse order and the refusal of the duplicate ordinal. Track Part’s meaning testing and performance path publicity remains. Differences are tested. I wait.

<a id="点区間のvendor-directionを混在させる出力試験"></a>
## Examination of Vendor Direction.

We put the point of version and the zone without version in the same Track, adding the declaration order, separate timetable expressions, and the output line of no version. The new results are waiting. In the previous CI 46245654255 and 46245732533 the small number density of phrasing and vocalFreedom's candidate line output passed both in OS. Differences are tested.

<a id="c-direction概要でvendor宣言の識別情報を取得"></a>
## C++ Direction summary to identify vendor declaration.

Check the name space, name and arbitrary version in both points and areas and return to the summary. Added a counter-examination to refuse the reservation of org.ostf. Untransparent data is kept in the original without interpreting the content. Public structures need to be rebuilt. The difference is checked and I'm waiting for the results.

<a id="c-direction概要の利用例と実測範囲を記録"></a>
## C++ Direction Summary Examples of Use and Proof Range

README describes the way of access from CLI and C++, point, range and modeling settings. The play-roll audio field and improvisation output passed through the Ubuntu macOS on CI 46245508808 and 46245577466 as well. The phrasing output is 46245654255 passed on Ubuntu. The macOS and vocalFreedom output is confirmed.
