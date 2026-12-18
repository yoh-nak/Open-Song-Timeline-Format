<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-018.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-018.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-018.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-018.md)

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

[All entries](PROGRESS.md) · 1701–1800

<a id="68の八分音符にキックとスネアを置く"></a>
## Place kick and snare on eighth-note positions in 6/8

From develop 1c2fde2a, Rhythm in both SDKs generates eight drum hits in 6/8. Windows passed 27 generation checks each for JavaScript and Python. The 480 PPQ example reopened the kick at Source Tick 1440, snare at 2160 and hi-hat at all six eighth-note positions. An external Provider received 6/8 and out-of-range position 6 was rejected. Both SDKs produced the same 1388-byte Core, with zero Validator diagnostics. Formal release stayed on hold. [Rhythm API](../sdk/API_REFERENCE.md#generate-a-drum-pattern-in-an-existing-clip)

Next was generating two dotted quarter notes in 6/8 Melody and checking each beat's Tick and Provider context.

<a id="34と68の拍を同じ進行で聞き比べる"></a>
## Compare 3/4 and 6/8 beats over the same progression

From develop 1d53efb5, an example applies 3/4 or 6/8 clicks to the same C, F, G, C. Five Windows audition tests passed. At 120 BPM and 48 kHz, each bar has 72000 frames. Clicks occur at 0, 24000, 48000 in 3/4 and at 0, 36000 in 6/8. Each six-second stereo WAV matched byte for byte with 257- and 4096-frame blocks. Formal release stayed on hold. [Audition and beat comparison](../../../MUSIC_GENERATION_ENGINE.md)

Next was putting kick and snare at eighth-note positions 0 and 3 in the 6/8 Rhythm Generator and verifying Provider context and saved notes in both SDKs.

<a id="固定68に1小節ずつコードを生成する"></a>
## Generate one chord per bar in fixed 6/8

From develop ddfcee59, both SDKs generate chords for four fixed 6/8 bars. On Windows, 26 generation tests passed per language. At 481 PPQ the Provider received 1443 Ticks per bar and 6/8 survived serialization. At 960 PPQ, C, F, G, C start at 0, 2880, 5760 and 8640. The 807-byte outputs matched, with no Validator diagnostics. Formal release stayed on hold. [6/8 Harmony API](../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

Next was comparing how 6/8 and 3/4 group beats at the same quarter-note tempo using standalone DSP audition.

<a id="8音に対する128件のpitch-bendを測定する"></a>
## Measure 128 Pitch Bend events across eight notes

From develop 49d14ee4, the CLAP reference host measures dense bends. Eight CLAP tests passed on Windows x64 Release. Sending a total of 128 bends to eight notes in 256 frames at 48 kHz produced identical stereo Float32 from standalone DSP and CLAP. Across 20,000 runs, median and P99 were 26.2 and 130.7 µs for standalone DSP and 43.9 and 308.1 µs for CLAP. Nine and 11 runs respectively exceeded the roughly 5333 µs period. Formal release stayed on hold. [Measurement steps and values](../sdk/portable-dsp/README.md#measure-polyphonic-clap-bends)

Next was adding fixed 6/8 to offline Harmony and checking positions and lengths across four bars while preserving meter.

<a id="独立clap音源でmidi-pitch-bendを再生する"></a>
## Play MIDI Pitch Bend on the standalone CLAP instrument

From develop 50e4d314, the monophonic and polyphonic CLAP instruments support channel-specific Pitch Bend. Four Windows reference-host tests and four clap-validator 0.4.1 checks passed. Channel one changed to about 493.88, 440 and 392.00 Hz while channel two stayed at 440 Hz, matching standalone DSP audio. The first conformance run hit a polyphonic event expansion limit. Preallocating expansion space let the full checks and three repeated polyphonic checks pass. Real DAWs and dense-bend timing remained unverified. Formal release stayed on hold. [Standalone CLAP documentation](../sdk/portable-dsp/README.md#clap-sine-pitch-bend)

Next was measuring response time and matching output with dense bends in a CLAP test host.

<a id="coreの小数bpmからサンプル位置を正確に求める"></a>
## Map Core fractional BPM to exact sample positions

From develop 8ceb273d, both SDKs convert Core Source Ticks into fractional frame positions and integer sample locations. They reuse Audio Model integration and calculate from BPM saved in JSON. Windows passed 121 JavaScript, 108 Python and five audition tests. The 120.5 BPM example gave frames 11950, 23900, 35851, 51851 and 67851 in both languages; WAV matched across languages and block sizes. Core Validator returned zero diagnostics. Formal release stayed on hold. [Sample position API](../sdk/API_REFERENCE.md#map-core-source-ticks-to-sample-frames)

Next was wiring standalone Portable DSP frequency changes to an optional CLAP adapter and checking received MIDI Pitch Bend and rendered audio in the reference host.

<a id="両sdkで同じpitch-bend試聴用データを作る"></a>
## Build identical Pitch Bend audition data in both SDKs

From develop 60124564, a JavaScript example reads the same Core and produces standalone DSP JSON. Five Windows tests passed. Event values matched Python for the example changing from 120 to 90 BPM and for rounding 18112.5 frames to 18112 at 160 BPM. JavaScript 1024-frame blocks and Python 257 and 4096 matched WAV bytes. The JavaScript example supports integer BPM. Formal release stayed on hold. [Audition examples in both languages](../sdk/portable-dsp/README.md#score-pitch-bend-audition)

Next was reusing the audio phase calculation that integrates original BPM tokens so both SDKs can find exact sample positions for fractional BPM.

<a id="coreのpitch-bendを独立dspで試聴する"></a>
## Audition Core Pitch Bend with standalone DSP

From develop d476bf2c, an example reads one note and its Pitch Bend and builds standalone DSP JSON with a receiver range of ±2 semitones. Three Windows tests passed with no diagnostics from Core Validator. Frequency changes occurred at frames 24000, 36000 and 52000. At 48 kHz measured frequencies were about 440.024, 493.870, 392.012 and 440 Hz. WAV bytes matched with 257- and 4096-frame blocks. Formal release stayed on hold. [From Core to WAV](../sdk/portable-dsp/README.md#score-pitch-bend-audition)

Next was reading the same Core in the JavaScript SDK and checking that the event program and WAV matched Python.

<a id="ローカルmcpからノートの周波数を変える"></a>
## Change note frequency over local MCP

From develop d42d3a94, local MCP exposes `note-frequency` in the monophonic, delay-send and polyphonic pool tools. Windows tests with old and new DLLs passed through independent WAV inspection. For each of the three tools, changing frequency at frame 3 yielded PCM16 −11585 at frame 4. The old DLL omitted the event, returned `invalid_request` and created no WAV. Formal release stayed on hold. [Local MCP documentation](../sdk/portable-dsp/README.md)

Next was reading OSTF Pitch Bend and verifying an audition that maps score ticks to standalone DSP frames.

<a id="wavのjsonプログラムで発音中の周波数を指定する"></a>
## Specify sounding-note frequency in a WAV JSON program

From develop ac3e2ae9, `note-frequency` appears in all three WAV program descriptions. Fourteen Windows tests with old and new libraries passed. Output matched with one- and eight-frame blocks, and PCM16 at frame 2 was 17378 in both channels. The older DLL omitted the operation from discovery and refused it without creating a WAV. Formal release stayed on hold. [Standalone WAV program guide](../sdk/portable-dsp/README.md)

Next was reusing the capability check in local MCP and verifying tool output and old-DLL rejection.

<a id="独立pythonから発音中のノートを調律する"></a>
## Retune a sounding note from standalone Python

From develop 7300ffa4, monophonic and polyphonic Python instruments support `note-frequency`. Windows passed ten monophonic, six pool and 12 existing WAV tests. Splitting at the frequency change preserved identical Float32 output. Older DLLs reject the event without changing audio buffers or note state. Formal release stayed on hold. [Standalone Python guide](../sdk/portable-dsp/README.md)

Next was adding the event to WAV JSON and feature discovery and checking old and new libraries.

<a id="cから発音中のノートを調律する"></a>
## Retune a sounding note from C

From develop e1aa94e7, the existing C event adds `PORTABLE_DSP_C_SINE_NOTE_FREQUENCY`. Windows passed 14 runtime tests and one installed C example. Samples after the frequency change were checked for single and pooled voices. All 40 exports matched between DLL versions. The old DLL rejected kind 4 and preserved the buffer and note state. Formal release stayed on hold. [C event declaration](../../../../sdk/portable-dsp/include/portable_dsp/c_api.h)

Next was changing frequency from standalone Python and checking split processing and old-DLL rejection behavior.

<a id="独立c音源で発音中のノートの周波数を変える"></a>
## Change a sounding note's frequency in the standalone C++ instrument

From develop b5167bf6, a sounding note accepts `note_frequency`. Windows passed 14 runtime and four installed C++ instrument examples. At 48 kHz, the change from 12000 Hz to 6000 Hz at frame 1 preserved phase and attack. Both channels gave 0.500, 0.530 and −0.500 at frames 1, 2 and 5. Block sizes made no difference and in the polyphonic test only the selected voice changed. Formal release stayed on hold. [Standalone C++ frequency change example](../sdk/portable-dsp/README.md#standalone-sine-note-frequency)

Next was adding the operation to the existing C ABI and checking old DLL compatibility and standalone C output.

<a id="別プロセスのproviderで和声的短音階を生成する"></a>
## Generate harmonic minor with a Provider in another process

From develop de211496, both local Provider examples accept `--harmonic-minor`. Five Windows interprocess tests passed. Given 3/4 and seed 9, the engine version 3 reply included degree seven, producing Am, Bdim, G♯dim and E and matching Core SHA-256 values. Existing default, correlation ID, size-limit and timeout tests also passed. Formal release stayed on hold. [Local Provider documentation](../../../MUSIC_GENERATION_ENGINE.md#local-harmony-provider)

Next was returning to standalone DSP to verify changing a sounding note's frequency at a sample position.

<a id="4小節の編曲でgとgを聞き比べる"></a>
## Listen to G and G♯ in a four-bar arrangement

From develop c19dc140, both composition examples support harmonic minor. Six cross-language checks passed on Windows. In each mode, both SDK Core outputs matched byte for byte with zero Validator diagnostics. Bar three changed from Em to E and the second lead note from MIDI 67 to 68, with bass and drums unchanged. The standalone DSP produced identical 48 kHz WAV at 257- and 4096-frame blocks. Differences between modes were confined to frames 180002–205712. Formal release stayed on hold. [Four-bar composition example](../../../MUSIC_GENERATION_ENGINE.md#compose-four-bars-offline)

Next was passing the mode to a local Harmony Provider in a separate process and checking its seventh-degree response in both hosts.

<a id="和声的短音階のコードを生成する"></a>
## Generate chords in harmonic minor

From develop 1e76a11d, both Harmony SDK requests accept `harmonic-minor`. Windows passed the TypeScript build, 120 JavaScript and 107 Python tests. The reopened A example gave Am, F, Bdim and E. Degrees from an external Provider go through the same checks, including Caug and G♯dim intervals. Existing minor Key and explicit Scale remain, and conflicting scales are rejected. Both SDKs wrote identical 1000-byte Core output with zero Validator diagnostics. Formal release stayed on hold. [Harmony operation contract](../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

Next was choosing the mode in the four-bar composition example and comparing written notes and drum positions against the chords.

<a id="ローカルmcpから発音中のノートのゲインを変える"></a>
## Change a sounding note's gain over local MCP

From develop 6035bfe2, monophonic, delay-send and voice-pool tools expose `note-gain` for compatible DLLs. Windows ran local MCP and a separate WAV inspector with old and new DLLs. All new-DLL tools produced −8192 at frame 3 and 8192 at frame 5. The old DLL supports `note-choke` and rejects gain changes with `invalid_request` without writing WAV. Formal release stayed on hold. [Local MCP documentation](../sdk/portable-dsp/README.md)

Next was adding harmonic minor to Music Generation Harmony and checking compatibility with existing keys and scales.

<a id="ゲインの変更をwavのjsonプログラムで指定する"></a>
## Specify gain changes in a WAV JSON program

From develop bdd982ac, `note-gain` is available in the WAV renderer's three description modes. Windows passed 12 tests with three library versions. Supported PCM16 output was 8192 at frame 1 and 4096 during release at frame 5. Blocks of one and eight frames produced identical WAV bytes. Older libraries and invalid events did not publish a WAV. Formal release stayed on hold. [WAV program documentation](../sdk/portable-dsp/README.md)

Next was using the same capability probe in local MCP and comparing discovery and output on old and new libraries.

<a id="独立pythonから発音中のノートのゲインを変える"></a>
## Change a sounding note's gain from standalone Python

From develop 1d9e5949, single and pooled voices support `SineEvent(..., "note-gain", ..., linear_gain=.25)`. Windows passed eight single-voice, five pool and nine existing WAV tests. An optional old-library WAV comparison was skipped. Pool Float32 output stayed identical when splitting at the change frame. DLLs predating the event preserved audio and note state after refusal. Formal release stayed on hold. [Standalone Python guide](../sdk/portable-dsp/README.md)

Next was probing the library operation before exposing the event in WAV JSON input.

<a id="cから発音中のノートのゲインを変える"></a>
## Change the gain of a sounding note from C

From develop 16c37610, the existing C event `kind` includes `PORTABLE_DSP_C_SINE_NOTE_GAIN`. Windows passed 14 runtime tests and one independent C project using the installed library. All 40 exports matched between the two DLLs. The older ABI 1 DLL rejected the new event while preserving the buffer and instrument state. Formal release stayed on hold. [C event declaration](../../../../sdk/portable-dsp/include/portable_dsp/c_api.h)

Next was using the operation in the standalone Python single voice and voice pool, checking different block sizes and the old DLL.

<a id="発音中のノートのゲインをサンプル位置で変える"></a>
## Change a sounding note's gain at a sample position

From develop 3950f536, the standalone C++ Sine Voice and Voice Pool support `note_gain`. The designated note changes amplitude while sounding, with other voices and oscillator phase preserved. Windows passed 14 runtime tests and three installed C++ examples. Values measured at frames 1, 3 and 5 were 0.250, −0.250 and 0.125. The existing four-bar audition WAV also matched byte for byte. Formal release stayed on hold. [Standalone C++ measurement example](../sdk/portable-dsp/README.md#standalone-sine-note-gain)

Next was sending the same event over the C ABI and checking the installed C example and DLL exports.

<a id="主音とモードを指定して4小節を作る"></a>
## Compose four bars from a selected tonic and mode

From develop 4accfa17, the composition example accepts `--key` and `--mode`. Five tests passed each on Windows from source and from isolated npm and wheel installs. D♭ major yielded D♭, B♭m, G♭, D♭, and E natural minor yielded Em, C, Am, Em. MIDI pitches confirmed the changes in roots. Both SDKs produced byte-identical Core for each key, with zero Validator diagnostics. A conflict with an existing key left no output and preserved input. Formal release stayed on hold. [Composition example with key selection](../../../MUSIC_GENERATION_ENGINE.md#compose-four-bars-offline)

Next was making gain changes apply only to a sounding note in standalone C++ and checking other voices and oscillator phase.

<a id="生成した2つのスコアを図で比較する"></a>
## Compare two generated scores in a diagram

From develop e942586b, an example reads saved Core and draws the chords and events for three tracks. On Windows, two runs produced byte-identical SVGs. Checks covered eight chord names, 40 melody and bass note names and 72 drum hits across both scores, with chord differences in bars two and three. The figure was rendered and included in the four language editions. Formal release stayed on hold. [Comparison and regeneration instructions](../../../MUSIC_GENERATION_ENGINE.md#compose-four-bars-offline)

Next was selecting tonic and mode in the four-bar composition example and verifying flat keys and natural minor.

<a id="既定とシード付きの4小節を試聴する"></a>
## Audition the default and seeded four bars

From develop 206ed578, the audition example supports `--bars 4`. Four Windows audition tests passed. Both the default and seeded versions rendered 112 events across three parts to 308571 stereo frames at 48 kHz. For each version, WAV matched byte for byte at block sizes 257 and 4096. The final frame in each bar was silent in PCM16. Formal release stayed on hold. [Render four bars to WAV](../../../MUSIC_GENERATION_ENGINE.md#audition-four-composed-bars)

Next was reading chord, melody, bass and drum positions from the two generated Core scores and charting which bars changed.

<a id="コード進行から4小節をオフラインで編曲する"></a>
## Arrange four bars offline from a chord progression

From develop 7204ddfd, an example saves chords from Harmony and passes their positions and roots to Melody, Bass and Rhythm. Four Windows tests passed from source and in the isolated npm and wheel installs. The default yields C, F, G, C. `--seed 4 --ending plagal` yields C, Dm, F, C. Both SDKs saved byte-identical Core for each setting and Validator reported zero diagnostics. An invalid final drum clip left no intermediate output and preserved the input. Formal release stayed on hold. [Four-bar composition example and flow](../../../MUSIC_GENERATION_ENGINE.md#compose-four-bars-offline)

Next was making the same four bars playable through standalone Portable DSP.

<a id="独立dspで設計した係数をostfでも使う"></a>
## Reuse standalone DSP coefficients in OSTF

From develop 6e83bd5d, an example places a 20 Hz first-order high-pass designed by the standalone library into an existing `biquad` node. On Windows, both SDKs produced byte-identical Float64 output for 4800 stereo frames at 48 kHz. Rounded Float32 output matched the standalone C ABI Biquad byte for byte. The OSTFP and before-and-after PCM matched across two runs and Validator reported zero diagnostics. Formal release stayed on hold. [Integration example and processing diagram](../sdk/portable-dsp/README.md#high-pass-biquad-project)

Next was generating four Harmony bars and using their chords to create Melody, Bass and Rhythm together.

<a id="制作セッション付きostfpに34のphraseを保存する"></a>
## Save a 3/4 Phrase to OSTFP with a production session

From develop 0567f4b9, the routed 3/4 input example is available. Windows passed 24 generation tests per language in JavaScript and Python. Reopening showed three melody notes, two bass notes and nine drum hits starting at Source Tick 1440. Checks covered all three routes to master, attached `settings.txt` and ZIP paths. Both SDKs wrote the same 6219-byte OSTFP and Validator returned zero diagnostics for input and output. Formal release stayed on hold. [3/4 OSTFP sample](../../../../examples/sdk/phrase-routing-waltz.ostfp)

Next was passing coefficients from the standalone first-order high-pass to the existing Portable DSP Biquad node and comparing native and both SDK outputs.

<a id="ドラムの確認音を加えて3パートを試聴する"></a>
## Audition three parts with drum cues

From develop 9ced72a1, `--drum-cues` adds cue sounds mapped by Sound Slot ID. Three Windows audition tests passed, matching sample positions for 18 drum hits across two 3/4 bars. The 48 kHz stereo WAV with six melody notes, four bass notes and 18 drum hits matched byte for byte at 257 and 4096 frames per block. Unmapped Sound Slots are rejected before creating output. The preceding isolated npm and wheel checks also passed locally. Formal release stayed on hold. [Drum audition example](../../../MUSIC_GENERATION_ENGINE.md#audition-three-parts-with-drums)

Next was applying the 3/4 Phrase to OSTFP with a production session and checking saved mixer routes and assets.

<a id="固定34の2小節を生成して試聴する"></a>
## Generate and audition two bars in fixed 3/4

From develop c02091d1, the example includes a 3/4 score with display bar number 1. Windows covered the existing 4/4 and new 3/4 in generation and audition tests. Both SDKs saved identical 3/4 Core with zero Validator diagnostics. Rendering the two pitched parts at 48 kHz gave bar two at frame 77143 and 154286 frames overall. The stereo PCM16 WAV matched byte for byte with blocks of 257 or 4096 frames. Formal release stayed on hold. [3/4 input score](../../../../examples/sdk/phrase-two-bars-waltz.ostf)

Two generation tests also passed with separately installed npm packages and Python wheels, with the working-tree SDK excluded.

Next was explicitly assigning demo sounds to the three generated drum slots for auditioning all three parts together.

<a id="固定34のドラムを生成し3パートを一度に保存する"></a>
## Generate drums in fixed 3/4 and save all three parts together

From develop 2c89650a, Rhythm supports six eighth-note slots in fixed 3/4, and Phrase combines Melody, Bass and Rhythm. Windows passed 118 JavaScript and 105 Python tests. Reopening the 480 PPQ example showed three melody notes, two bass notes and nine drum hits beginning at Source Tick 1440. Out-of-range eighth-note position 6 was rejected. Both SDKs produced matching 2134-byte Core and 2759-byte score-only OSTFP outputs, with zero diagnostics in both Validators. A routed 3/4 project was not checked in this milestone. Formal release stayed on hold. [Rhythm API](../sdk/API_REFERENCE.md#generate-a-drum-pattern-in-an-existing-clip) · [Phrase API](../sdk/API_REFERENCE.md#generate-and-apply-one-three-part-phrase)

Next was generating two consecutive fixed 3/4 bars and connecting them to Portable DSP audition.

<a id="固定34のbassに2つのノートを置く"></a>
## Place two Bass notes in fixed 3/4

From develop e933b2e8, the example at 480 PPQ places the root from 1440 to 2400 and the fifth from 2400 to 2880. Windows passed the TypeScript build, 117 JavaScript and 104 Python tests. Checks confirmed an external Provider assigns pitches to two slots and a three-slot reply is rejected. Both languages wrote the same 970-byte Core with zero Validator diagnostics. Formal release stayed on hold. [Bass API and example](../sdk/API_REFERENCE.md#generate-a-bass-phrase-in-an-existing-clip)

Next was enabling Rhythm generation in the same fixed 3/4 with an existing drum kit.

<a id="固定34のメロディーを既存クリップに生成する"></a>
## Generate fixed 3/4 melody in an existing clip

From develop 464734a5, Melody proposes one note per beat in fixed 3/4. Windows passed 116 JavaScript and 103 Python tests. At 960 PPQ the example put C, E and G at Source Ticks 2880, 3840 and 4800, with clip-relative starts 480, 1440 and 2400. Three pitches from a Provider were accepted and four were rejected. Both languages wrote the same 1039-byte Core and Validator reported zero diagnostics. Formal release stayed on hold. [Melody API and example](../sdk/API_REFERENCE.md#generate-a-melody-in-an-existing-clip)

Next was verifying a fixed 3/4 Bass recipe with the root for two beats and the fifth for one.

<a id="固定34をローカルharmony-providerに渡す"></a>
## Pass fixed 3/4 to a local Harmony Provider

From develop d228c51c, JavaScript and Python host examples accept `--waltz`. Four Windows Provider checks passed. The test worker verified 960 PPQ, 2880 Ticks per bar and seed 9. With the bundled worker, both hosts saved C, Dm, F, G at 0, 2880, 5760 and 8640, and Core SHA-256 matched. Formal release stayed on hold. [Provider example](../../../MUSIC_GENERATION_ENGINE.md#local-harmony-provider)

Next was examining Melody's bar boundaries and note assembly and adding one-bar generation in fixed 3/4.

<a id="pcm16-wavのフィルター処理前後を独立に測る"></a>
## Measure PCM16 WAV independently before and after filtering

From develop 9c835915, WAV generated by a first-order high-pass can be compared with a separate inspector. Windows passed integrated stdio and inspector tests with old and new DLLs. With constant left input 0.25 at 48 kHz and a 20 Hz filter, windows starting at 25 and 75 ms had peaks of approximately 0.010803 and 0.000031. Four 1200-frame windows and the final frame matched the actual PCM. Original WAV bytes remained identical. Formal release stayed on hold. [Measurement and results](../sdk/portable-dsp/README.md#standalone-high-pass-measurement)

Next was checking that the JavaScript and Python Harmony Provider hosts pass the same fixed 3/4 bar length to one worker and save identical Core files.

<a id="ローカルmcpから一次ハイパスを呼び出す"></a>
## Call a first-order high-pass filter over local MCP

From develop ba903685, MCP exposes `portable_dsp_wav_high_pass` when the necessary native function exists. Windows stdio tests passed with old and new DLLs. The new DLL's WAV matched the direct CLI byte for byte. A request at Nyquist and invalid filenames were rejected. The old DLL listed its existing tools and answered high-pass calls with `unknown_tool`. Formal release stayed on hold. [Local MCP invocation example](../sdk/portable-dsp/README.md#standalone-high-pass-over-mcp)

Next was using the WAV inspector to measure DC attenuation with a constant input.

<a id="一次ハイパスをpcm16-wavに適用する"></a>
## Apply a first-order high-pass filter to PCM16 WAV

From develop 3f9dc69d, the standalone WAV command supports first-order high-pass. Windows passed three new WAV tests and five low-pass regression tests. With 48 kHz input and a 12 kHz cutoff, the three output frames were ±4096, 0 and ∓4096 across left and right. Block sizes 1, 2 and 3 matched byte for byte. An invalid cutoff or a DLL predating coefficient design produced no new WAV. Formal release stayed on hold. [WAV command](../sdk/portable-dsp/README.md#standalone-high-pass-wav)

Next was making the same WAV operation available via local MCP only when a supporting DLL is loaded.

<a id="独立pythonアプリから一次ハイパスの係数を取得する"></a>
## Obtain first-order high-pass coefficients from a standalone Python application

From develop 8f99b9e1, Python can query the standalone C library for coefficients and pass them to Biquad. Six tests passed with the new Windows DLL. The 4800-frame Float32 output matched with blocks of 257 and 1024 frames. The old DLL reported that the new function was unavailable and still passed the existing direct-coefficient path. Its results were five passes and one out-of-scope case. Formal release stayed on hold. [Python binding](../../../../sdk/portable-dsp/examples/c-api/portable_dsp_biquad.py)

Next was setting a cutoff in the standalone PCM16 WAV command and verifying file I/O and continuity across blocks.

<a id="独立c-apiから一次ハイパスを設定する"></a>
## Configure a first-order high-pass filter through the standalone C API

From develop 492ff6be, C can obtain first-order high-pass coefficients and pass them to existing Biquad processing. Windows passed 14 native tests and the installed C example. Invalid settings preserved the output coefficients. The DLL retained 39 existing exports and added one within ABI 1. Other environments were unverified. Formal release stayed on hold. [C API usage](../sdk/portable-dsp/README.md#streaming-dc-block)

Next was getting the coefficients from the standalone Python example and checking both current and earlier DLLs.

<a id="ストリーミング音声のdc成分を抑える"></a>
## Reduce DC in streaming audio

From develop 73939c58, the standalone C++ API designs first-order high-pass coefficients for existing Biquad processing. On Windows, Clang 23.1.6 passed 14 native tests and the installed-library example. A constant stereo input at 48 kHz with a 20 Hz cutoff reached approximately 8.73×10⁻⁷ and −4.36×10⁻⁷ after 100 ms. Blocks of 257 and 1024 frames matched at every sample. The normative DSP graph did not change. Other toolchains remained for future verification. Formal release stayed on hold. [C++ example](../sdk/portable-dsp/README.md#streaming-dc-block)

Next was exporting the coefficient design as an additional C ABI function and checking its use with existing Biquad processing.

<a id="34のharmonyを独立portable-dspで試聴する"></a>
## Audition Harmony in 3/4 with standalone Portable DSP

From develop 0b27a57e, an audition example changes from 120 BPM to 90 BPM midway through bar two in 3/4. Four audition tests passed on Windows. At 48 kHz, verified starts were frames 0, 72000, 156000 and 252000. The installed C ABI generated a 348000-frame stereo PCM16 WAV, with identical bytes for blocks of 257 and 4096 frames. Audition on other systems was unverified. Formal release stayed on hold. [Reproduce the WAV](../../../MUSIC_GENERATION_ENGINE.md#audition-generated-harmony)

Next was investigating streaming DC removal in the standalone runtime and clarifying where to use it versus the existing whole-WAV mean subtraction.

<a id="固定34のharmonyを4小節生成する"></a>
## Generate four bars of Harmony in fixed 3/4

From develop 7bb0c278, Harmony reads the meter at Source Tick 0 and uses four fixed 3/4 or 4/4 bars. Windows passed the TypeScript build, 115 JavaScript and 102 Python tests. Checks covered chord lengths and saved positions at 480 and 960 PPQ. Meter changes and requests off the bar boundary were rejected. Both `--waltz` examples read back C, F, G and C at 0, 2880, 5760 and 8640 with 960 PPQ. Melody, Bass, Rhythm and Phrase still cover fixed 4/4. Formal release stayed on hold. [Harmony API](../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

Next was auditioning a 3/4 progression on standalone Portable DSP and checking byte-identical WAV output across block sizes.

<a id="生成位置と表示用の小節番号を分ける"></a>
## Separate generation positions from displayed bar numbers

From develop 7e334414, Harmony and part placement use Source Tick 0 per section 26 of the inherited Complete Manual. Windows passed the TypeScript build, 114 JavaScript and 101 Python tests. With displayed bar numbering set to 1, Harmony began at 0 and the three Phrase parts at 1920, while a request offset by one Tick was rejected. Reopening the generated Core preserved the bar number. The API index and relevant four-language pages were verified. Other environments were unverified. Formal release stayed on hold. [Generation positions and bar numbers](../../../MUSIC_GENERATION_ENGINE.md#generation-bar-numbering)

Next was extending four-bar Harmony generation to fixed 3/4 and checking it alongside existing 4/4.

<a id="両言語のホストからローカルproviderへシードを渡す"></a>
## Pass the seed to a local Provider from both host languages

From develop 91b85cc9, JavaScript and Python examples pass `--seed 9` to the same local worker. Three Windows Provider tests passed. Both returned C, Dm, F, G and the Core SHA-256 matched. Checks covered the existing seedless example and rejection of mismatched correlation IDs. Formal release stayed on hold. [Local Provider example](../../../MUSIC_GENERATION_ENGINE.md#local-harmony-provider)

Before expanding supported meters, the next step was correcting `barOrigin`. Section 26 of the inherited Complete Manual defines it as a displayed bar number, but both Windows SDKs reproduced incorrect rejection of Source Tick 0 and acceptance of 1 as the start when `barOrigin: 1`.

<a id="harmonyのコード進行をシードで選ぶ"></a>
## Choose a Harmony chord progression by seed

From develop 726c1ccf, Harmony requests and Provider inputs accept an optional 32-bit seed. In C major, `--plagal-ending --seed 4` gives C, Dm, F, C. Windows passed 113 JavaScript and 100 Python tests, with an extra TypeScript check normalizing negative zero to 0. Both SDKs produced identical 879-byte Core output with zero Validator diagnostics, and the existing OSTFP example read the same progression back. Both SDKs rejected invalid seeds and seed mismatches on adoption. Core serialization stayed the same. Formal release stayed on hold. [Using seeds](../../../MUSIC_GENERATION_ENGINE.md)

Next was passing the seed to a local separate-process Provider and checking equal results in both host languages.

<a id="tanh処理前後を独立wav検査で照合する"></a>
## Compare before and after tanh with independent WAV inspection

From develop 26ae1c00, local MCP tanh processing connects to a separate WAV inspector. Windows passed checks with the new DLL and an older hard-clip-only DLL. The new result covered three frames in windows of two and one. The first window's left peak was about 0.74985 and RMS about 0.63378, matching PCM read from WAV. The original WAV stayed byte-identical. GitHub Actions 47486504937 verified the DSP and CLAP jobs from the preceding milestone. Formal release stayed on hold. [Independent inspection example](../sdk/portable-dsp/README.md#compare-standalone-tanh-saturation)

Next was making a Harmony seed reproduce the same candidate in Music Generation Engine and verifying the seed on adoption.

<a id="ローカルmcpにtanhサチュレーションを追加する"></a>
## Add tanh saturation to local MCP

From develop 2a6b768d, MCP exposes `portable_dsp_wav_tanh_saturation` when the installed library provides it. Windows checks used three DLLs: with tanh, with only hard clipping, and from before both. The new tanh path matched direct CLI bytes with differing block sizes. Tests also checked hiding the tool for old libraries, rejecting an invalid ceiling and preserving existing WAVs. Formal release stayed on hold. [MCP invocation example](../sdk/portable-dsp/README.md#standalone-tanh-saturation-over-mcp)

Next was passing tanh output to a separate WAV inspector and checking peak and RMS against measured PCM.

<a id="tanhサチュレーションをpcm16-wavに適用する"></a>
## Apply tanh saturation to PCM16 WAV

From develop 9beb5812, a CLI applies standalone tanh to PCM16 WAV and provides a machine-readable description. Windows passed two tanh WAV tests, three existing hard-clip WAV tests and local MCP regressions. Drive 2, ceiling 0.5 and mix 0.5 measured ±20,439, ±10,335 and ±5,834, with byte-identical output for one- and two-frame blocks. A DLL predating tanh or an invalid mix produced no WAV. Formal release stayed on hold. [Tanh WAV CLI instructions](../sdk/portable-dsp/README.md#standalone-tanh-saturation-wav)

Next was making tanh WAV processing available over local MCP only with a supporting library.

<a id="ハードクリップとtanhの入出力を図で比較する"></a>
## Plot and compare the hard-clip and tanh transfer curves

From develop 686ed2a8, the procedure measures 257 points from −1 to +1 with the same installed Float32 library and draws an SVG with dry, hard-clipped and tanh curves. Input 0.25 produced 0.375 for hard clipping and about 0.315398544 for tanh, whose maximum absolute error against an independent exponential formula was about 2.97×10⁻⁸. Two Windows SVG generations matched byte for byte, with 257 points in each curve. Links from five READMEs and the figure's rendering were checked. Formal release stayed on hold. [Measured curves and reproduction command](../sdk/portable-dsp/README.md#measured-saturation-curves)

Next was reusing PCM16 processing for a tanh WAV CLI with machine-readable input and output.

<a id="独立pythonからtanhサチュレーションを使う"></a>
## Use tanh saturation from standalone Python

From develop 6baa8c43, Python exposes `TanhSaturator`. On Windows, the old and new installed DLLs passed three tanh, three hard-clip and three WAV tests. The example turned input ±0.25 into about ±0.315398544. With the old DLL, tanh was reported unavailable and hard clipping still worked. Standalone DSP and CLAP jobs in GitHub Actions 47485400039 also passed. The full documentation check still lacked translations. Formal release stayed on hold. [Python usage](../sdk/portable-dsp/README.md#standalone-tanh-saturation)

Next was measuring both operations with the same installed library and comparing the curves in an SVG.

<a id="独立c-apiからtanhサチュレーションを呼ぶ"></a>
## Call tanh saturation through the standalone C API

From develop 0ba6b21e, ABI 1 exports `portable_dsp_c_process_tanh_saturation`. Windows passed 14 native CTests and one installed-library C CTest. Checks covered symmetry at ±0.25, empty buffers and input preservation on nonfinite values. It retained all 38 existing exports and added only the new function. Formal release stayed on hold. [Using the C API](../sdk/portable-dsp/README.md#standalone-tanh-saturation)

Next was running from Python and measuring input-output curves for installed hard clipping and tanh.

<a id="独立cライブラリにtanhサチュレーションを追加する"></a>
## Add tanh saturation to the standalone C++ library

From develop 158df102, the wet signal can use a tanh curve with adjustable dry mix. Windows Clang 23.1.6 passed 14 native CTests and two installed-library CTests for hard clipping and tanh. The stereo tanh audition samples were ±0.7498323, ±0.3153985 and ±0.1780293. Checks covered splitting within a single build, planar buffers and stopping processing on nonfinite input. Formal release stayed on hold. [C++ settings and example](../sdk/portable-dsp/README.md#standalone-tanh-saturation)

Next was adding standalone tanh to the C ABI and checking compatibility with existing consumers.

<a id="ハードクリップ前後のピークとrmsを別のツールで比較する"></a>
## Compare peak and RMS before and after hard clipping with another tool

From develop 116936e7, an example passes the clipped WAV to a separate inspection process and returns peak and RMS over the same frame range. Windows local MCP tests passed on old and new DLLs. In the new-DLL stereo test the first two left frames went from peak 1.0 to 0.75 and RMS 0.790569 to 0.637377. The final frame was compared in its own window. The original WAV matched byte for byte. GitHub Actions 47484790251 passed standalone DSP jobs on three OSes including the preceding Python binding. Formal release stayed on hold. [Processing and measurement example](../sdk/portable-dsp/README.md#compare-standalone-hard-clip)

Next was reusing Float32 I/O validation and dry mixing to add standalone C++ tanh saturation.

<a id="ローカルmcpからハードクリップを呼ぶ"></a>
## Call hard clipping over local MCP

From develop e75a9e06, local MCP provides `portable_dsp_wav_hard_clip` when the standalone C library supports it. Windows checks used three DLL versions. The new DLL returned the same WAV and metadata as the direct CLI with different block sizes. Checks covered invalid ceilings, overwrite refusal and no tool exposure for old DLLs. Formal release stayed on hold. [Local MCP invocation](../sdk/portable-dsp/README.md#standalone-hard-clip-over-mcp)

Next was passing both WAVs to a separate inspector to compare peak and RMS changes.

<a id="pcm16-wavにハードクリップをかける"></a>
## Hard-clip a PCM16 WAV

From develop fb5bc8af, a CLI hard-clips PCM16 WAV with standalone Portable DSP and reports settings and results in JSON. Windows passed three WAV and three base-wrapper tests. With drive 2, ceiling 0.5 and mix 0.5, samples ±24,576, ±12,288 and ±6,144 matched across 1-, 2- and 4,096-frame blocks. Rejecting a truncated WAV left no output, and checks confirmed original preservation and no overwrite of existing output. Formal release stayed on hold. [WAV CLI usage](../sdk/portable-dsp/README.md#standalone-hard-clip-wav)

Next was exposing the operation in local MCP discovery only when the installed library provides the function.

<a id="独立pythonからハードクリップを使う"></a>
## Use hard clipping from standalone Python

From develop 675b2d3f, a Python standard-library example calls hard clipping in installed Portable DSP. Windows passed three hard-clip and four gain tests. Only the selected portion of the Float32 buffer changed, and invalid input left it intact. An earlier DLL reported the missing function while its existing gain still worked. Formal release stayed on hold. [Python example](../sdk/portable-dsp/README.md#standalone-hard-clip)

Next was adding a PCM16 WAV CLI so external tools could use the description and output of the same processing.

<a id="独立c-apiにハードクリップを追加する"></a>
## Add hard clipping to the standalone C API

From develop 4e14884c, C exposes `portable_dsp_c_process_hard_clip`. Windows passed 13 native CTests and one installed-library C consumer CTest. Checks covered stereo output, invalid ceilings and input preservation when a nonfinite value is present. All 37 existing exports stayed available and only the new function was added. ABI remains 1. Python bindings and hosted CI were separate checks. Formal release stayed on hold. [C API and settings](../sdk/portable-dsp/README.md#standalone-hard-clip)

Next was calling it from the standalone Python wrapper and checking old-library behavior and buffer bounds.

<a id="独立portable-dspでウェット信号をハードクリップする"></a>
## Hard-clip the wet signal with standalone Portable DSP

From develop a5cc9622, C++ processing supports drive, a wet ceiling and blending with the dry signal. Windows Clang 23.1.6 passed 13 native CTests and the installed-library standalone C++ test. Checks covered threshold, block splitting, per-channel I/O and input preservation with nonfinite values. In the example, input ±1 became ±0.75. With regenerated reference links, GitHub Actions 47483668296 passed isolated SDK package checks on three OSes. The Ubuntu full documentation check still had untranslated entries. Formal release stayed on hold. [Hard-clipping instructions](../sdk/portable-dsp/README.md#standalone-hard-clip)

Next was exposing the same processing through the C ABI and checking compatibility with existing exports.

<a id="生成した2小節のメロディーとベースを試聴する"></a>
## Audition two bars of generated melody and bass

From develop 5542fba9, an example converts eight lead and six bass notes from generated Core to sample positions and renders WAV with standalone Portable DSP. At 112 BPM bar two starts at frame 102,857 and the 48 kHz stereo PCM16 output has 205,714 frames. WAV bytes matched at 257- and 4,096-frame blocks, with silence at each bar end. Five Harmony and Phrase audition tests passed on Windows, including no output for empty Core. Real DAWs and other OSes were unverified. Formal release stayed on hold. [Audition instructions for two parts](../../../MUSIC_GENERATION_ENGINE.md#audition-generated-phrase)

Next was implementing standalone Portable DSP hard clipping and verifying Float32 thresholds and block splitting.

<a id="mcpがライブラリごとに即時停止を公開する"></a>
## Expose immediate stopping per library in MCP

From develop feb5940c, the local monophonic, delay-send and polyphonic MCP tools probe the shared library's stop behavior before exposing `note-choke`. Windows checks covered a new DLL, a polyphonic DLL predating the event, and a monophonic-only DLL. On the new DLL all three tools produced PCM16 silent from frame 3. Older DLLs omit the event from their schemas and reject it with `invalid_request` without creating a WAV. Remote connections, real DAWs and other OSes were unverified. Formal release stayed on hold. [Local MCP instructions](../sdk/portable-dsp/README.md#sine-voice-program-over-mcp)

Next was checking distribution CI after regeneration and preparing an example to audition generated Phrase melody and bass with standalone Portable DSP.

<a id="phrase-apiリファレンスから2小節の実行例を開く"></a>
## Open the two-bar example from the Phrase API reference

From develop 8e306e67, the Phrase API references for JavaScript, TypeScript and Python and their four reader editions were regenerated. After adding the example, CI had detected links in the index that still pointed to the old example. Local checks passed for the API index, 168 pages, 195 figures and 2,538 translation entries. Hosted CI for this commit was pending. Formal release stayed on hold. [Two-bar example](../../../MUSIC_GENERATION_ENGINE.md#sequence-two-phrase-bars)

Next was exposing immediate-stop events in MCP discovery according to what the shared library actually processes.

<a id="wavの発音プログラムで即時停止を使う"></a>
## Use immediate note stopping in a WAV note program

From develop 715593a5, note JSON `note-choke` affects WAV output, and `--describe LIBRARY` reports events supported by the actual shared library. Ten Windows WAV tests and existing MCP regressions passed. The new DLL stopped at frame 3. With an older DLL the description listed only existing events, and a rejected render did not create WAV output. Dynamic MCP exposure remained for later. CI after adding the two-bar example found that the reference index needed regeneration. Formal release stayed on hold. [WAV instructions](../sdk/portable-dsp/README.md#sine-voice-program-wav)

Next was regenerating the API reference with the new example, then reflecting each library's event support in MCP discovery.

<a id="独立python音源からノートを即時停止する"></a>
## Stop notes immediately from the standalone Python instrument

From develop 5154f817, Python `SineEvent` supports `note-choke`. Windows passed six monophonic, four polyphonic and eight existing WAV tests. A releasing note stopped at the selected frame, and a one-voice pool could start the next note at the same frame. An older ABI 1 DLL rejected the event with output unchanged and still processed ordinary notes afterward. WAV JSON and MCP exposure and CLAP integration were deferred. Formal release stayed on hold. [Standalone Python instructions](../sdk/portable-dsp/README.md#python-sine-voice)

Next was detecting whether a separately installed shared library supports the event without touching an active instrument.

<a id="インストール済みsdkで2小節の作例を検証する"></a>
## Verify the two-bar example with installed SDKs

From develop d2fd1bad, distribution verification runs the two-bar example with separately installed npm packages and Python wheels. Local Windows distribution verification finished successfully, checking matching bytes and no output when bar two fails. Earlier GitHub Actions run 47481816902 passed Windows CLAP and isolated SDK package checks on three OSes. Hosted CI for the new example was pending. Ubuntu's full documentation check still had missing translations. Formal release stayed on hold. [CI results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47481816902)

Next was testing immediate note stopping in the standalone Portable DSP Python wrapper.

<a id="c-abiからもノートを即時停止する"></a>
## Stop a note immediately through the C ABI

From develop c5acbae0, the monophonic and polyphonic C instruments accept `PORTABLE_DSP_C_SINE_NOTE_CHOKE`. Windows passed 12 native CTests and eight existing Python WAV tests. The C example confirmed silence from the selected frame, voice reuse in that frame and rejection of a nonzero gain. The 37 DLL exports matched across versions. The older DLL rejected the event without overwriting output, and the updated DLL stopped at frame 3. Python wrapper and CLAP integration and other OS checks were deferred. Formal release stayed on hold. [Using the instrument from C](../sdk/portable-dsp/README.md#c-abi-sine-voice-pool)

Next was adding the same event to the standalone Python wrapper.

<a id="独立c音源にノートの即時停止を追加する"></a>
## Add immediate note stopping to the standalone C++ instrument

From develop f3e9f611, `note_choke` immediately stops a playing or releasing note at its sample frame. A pool can reuse the freed voice for a later event on the same frame. Windows Clang 23.1.6 passed 12 CTests including existing C ABI examples. Checks covered the stop position, other IDs, preservation on invalid input and one-voice reuse. C ABI and CLAP exposure and other OS results remained separate work. Formal release stayed on hold. [Standalone C++ API usage](../sdk/portable-dsp/README.md#sine-voice-pool)

Next was adding this event while preserving compatibility with the existing C ABI.

<a id="1小節のphraseを2小節のアレンジにつなぐ"></a>
## Chain one-bar Phrases into a two-bar arrangement

From develop 14891bd2, a Core example generates C and F bars in order. Lead, bass and drums go into separate empty clips for each bar, and bar two builds from validated Core after bar one. On Windows both SDKs wrote identical 4,311-byte output and Core Validator returned zero diagnostics. Two tests using both languages checked the positions of all 38 events and that an invalid second-bar clip produced no intermediate Core. Multi-bar OSTFP transactions and live external Providers remained separate work. Formal release stayed on hold. [Two-bar example](../../../MUSIC_GENERATION_ENGINE.md#sequence-two-phrase-bars)

Next was checking Windows CLAP and SDK distribution CI and verifying the two-bar example against independently installed SDKs.

<a id="windowsのclapビルドとharmonyの改行別照合を修正する"></a>
## Fix the Windows CLAP build and verify Harmony with both newline styles

At develop cebae3ae, the standalone WAV jobs passed on Ubuntu, Windows and macOS. Disabling Windows header macro expansion fixed the CLAP reference-host compilation error seen in CI. On local Windows Clang, eight CLAP CTests and 33 independent eight-voice validator checks passed, with 11 skips and no warnings. The Harmony byte checks now verify 879 LF bytes and 895 CRLF bytes to match SDK newline preservation. Seventeen targeted tests per language passed in JavaScript and Python. Updated hosted results were pending. A separate all-language documentation check had untranslated entries. Formal release stayed on hold. [Standalone WAV CI results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47481581072)

Next was checking the updated Windows results and using the existing API to determine when one-bar Phrase candidates can be chained safely.

<a id="windowsとmacosのciで単体zipからwav合成を検証する"></a>
## Verify WAV synthesis from the standalone ZIP in Windows and macOS CI

From develop 0b07f9d5, Windows and macOS jobs extract the standalone source ZIP and test WAV synthesis against an installed C ABI. On local Windows, Clang 23.1.6 and MinGW DLL naming passed eight checks using the workflow's steps. GitHub Actions run 47479999418 confirmed the existing Ubuntu standalone ZIP, WAV and MCP jobs passed. Hosted MSVC and macOS results were pending. Separate Windows CLAP verification failed to compile at three `std::min` sites in a reference host including `windows.h`. Formal release stayed on hold. [Ubuntu verification results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47479999418/job/145548411275)

Next was fixing the Windows build in `sdk/portable-dsp/examples/clap/host_test.cpp` and checking the WAV and CLAP GitHub Actions results.

<a id="wav合成のイベント領域をブロック単位で確保する"></a>
## Allocate WAV synthesis event storage by block

From develop dd5d55d7, the standalone Portable DSP WAV renderer sizes native storage to the busiest block. On Windows the old version rejected 1,024 spread-out events with 4,096 bytes. After the fix, 16- and 64-frame blocks produced the same expected PCM. Packing those events into one block was rejected without creating output. Eight WAV tests and local MCP regressions passed. Both audition WAVs again matched their previous SHA-256 with 4,096 bytes. Other OSes and real DAWs remained unverified. Formal release stayed on hold. [Standalone DSP WAV synthesis](../sdk/portable-dsp/README.md#render-sine-voice-pool-wav)

Next was checking which OS CI jobs ran the same WAV tests against installed Portable DSP and filling the gaps.

<a id="終止形と調を選んでportable-dspで試聴する"></a>
## Choose a cadence and key to audition with Portable DSP

From develop 9438eced, the audition example accepts `--ending` and `--mode`. Three Windows tests passed. The standalone Portable DSP C ABI rendered C, Am, F, C and Am, F, Dm, Am as separate eight-second stereo PCM16 WAVs at 48 kHz. Each WAV matched byte for byte with 257- and 4,096-frame blocks, with silence at every bar ending. The default C, F, G, C kept its previous SHA-256. The old 4,096-byte limit failed to initialize the pool on this machine, so the instructions were updated to the verified 65,536 bytes. Other OSes and real DAWs remained unverified. Formal release stayed on hold. [Reproducing the audition](../../../MUSIC_GENERATION_ENGINE.md#audition-generated-harmony)

Next was measuring the maximum event count in a single block in `sdk/portable-dsp/examples/c-api/portable_dsp_sine_voice_wav.py` so long, sparse programs could run under the same memory limit.

<a id="和声候補で下属和音から主和音に着地する"></a>
## End a Harmony candidate from subdominant to tonic

From develop 4225d969, Harmony `ending` supports `plagal`. Built-in progressions use C, Am, F, C in C major and Am, F, Dm, Am in A natural minor. For built-in and custom Providers, generation and application check the subdominant in bar three and tonic in bar four. Windows passed the TypeScript build, 112 JavaScript and 99 Python tests. Both SDKs produced matching 879-byte Core files without Validator diagnostics and read the same chords and positions back from the existing OSTFP example. Live AI and real DAWs were unverified. Formal release stayed on hold. [Harmony generation instructions](../../../MUSIC_GENERATION_ENGINE.md)

Next was choosing cadence and mode in `examples/sdk/preview-generated-harmony.py` and comparing them by listening to standalone Portable DSP WAV output.

<a id="単体ソースzipからclapのビルドまで検証する"></a>
## Verify the CLAP build from the standalone source ZIP

The standalone ZIP from develop 7b9e8d47 contains 107 files. Checksums and 31 distinct README local links were checked after extraction. From outside the checkout, Windows built the library and optional CLAP module and passed 11 library and eight CLAP CTests. Ubuntu standalone CI now builds the ZIP, extracts it and checks checksums instead of copying the working tree. Ubuntu CI after this change was unconfirmed. Formal release stayed on hold. [Standalone ZIP and build instructions](../sdk/portable-dsp/README.md)

Next was adding a subdominant-to-tonic ending to Harmony candidates while retaining compatibility with existing ending choices.

<a id="portable-dspの単体ソースzipを作る"></a>
## Build a standalone Portable DSP source ZIP

From develop 9ee7d19f, `python tools/package_source.py --portable-dsp` packages committed source, the MIT license and examples into a standalone ZIP. Two builds from one commit gave matching hashes. Windows extraction outside the checkout passed 12 library, eight standalone C++ and one standalone C CTests. The existing `--edition` ZIP for the same commit matched the previous packager byte for byte. All 38 README local links were checked. The ZIP was only built locally. Formal release stayed on hold. [Standalone build instructions](../sdk/portable-dsp/README.md)

Next was rebuilding from a commit containing the change and checking that the README FIR diagram opens from the archive alone.

<a id="テンポが途中で変わるコード進行を試聴する"></a>
## Audition a chord progression with a tempo change

From develop 3eab2eb4, tempo segment lengths accumulate as fractions. Changing from 120 to 90 BPM midway through the second bar gave exact chord starts at 0, 96,000, 208,000 and 336,000 frames. Two Windows clock tests passed and checked rejection when a boundary fell between samples. The 464,000-frame stereo WAV matched byte for byte at 257- and 4,096-frame blocks. Formal release stayed on hold. [Audition example and tempo change](../../../MUSIC_GENERATION_ENGINE.md#audition-generated-harmony)

Next was building a local standalone Portable DSP source ZIP and verifying build and use outside the OSTF repository.

<a id="8ボイス音源の処理時間を参照ホストで測る"></a>
## Measure eight-voice instrument timing in the reference host

From develop e09fcfe1, the same audio can be timed for 20,000 blocks per path through standalone API and CLAP at 48 kHz with 256-frame blocks. Three Windows Core i5-6600 runs with eight active CLAP notes had medians of 23.8–24.0 µs and 99th percentiles of 62.2–148.3 µs. Each run had 29–34 blocks exceed the 5.333 ms buffer period, and the active-note CLAP maximum was 17.456 ms. Direct and CLAP outputs matched. Eight CLAP CTests passed. Measurements used an ordinary reference-host thread and real DAWs were unverified. Formal release stayed on hold. [Reproduction steps and measurements in four languages](../sdk/portable-dsp/README.md#measure-polyphonic-clap)

Next was checking the Harmony audition clock with tempo changes to verify mapping from OSTF Source Tick to standalone DSP sample frames.

<a id="独立した8ボイスのclap音源を追加する"></a>
## Add a standalone eight-voice CLAP instrument

From develop c2235cf1, a separate CLAP ID identifies a module using eight voices from installed Portable DSP. The first Windows build failed to load because it lacked a static-link setting. After correcting that, all eight CLAP CTests passed. The host checked A4 and E5 together, releasing only one, retaining the waveform when adding a ninth note, and gain restoration. The independent polyphonic validator gave 33 passes, 11 skips and zero failures or warnings. Real DAW operation and load were unmeasured. Formal release stayed on hold. [Eight-voice instrument specification](../sdk/portable-dsp/README.md#clap-polyphonic-sine-instrument)

Next was timing direct instrument and CLAP adapter processing on repeated 256-frame blocks in the reference host.

<a id="同時発音数を超えたときの処理を選べるようにする"></a>
## Choose a policy for voice overflow

From develop 1f41902e, C++ voice allocation can retain playing notes and skip only new note-ons at capacity. It reports the skipped count. Windows passed 12 CTests. In the one-voice test, skipping two requests exactly matched rendering only accepted events. Invalid events rejected their block without changing count or output. The default and C ABI still reject the whole block. Formal release stayed on hold. [API for voice capacity policies](../sdk/portable-dsp/README.md#sine-voice-pool)

Next was connecting this policy to polyphonic CLAP and checking load and playback as a module separate from the monophonic preview.

<a id="生成したコード進行を独立dspで試聴する"></a>
## Audition a generated chord progression with standalone DSP

From develop 4dab0eec, the app converts adopted Core chords C, F, G and C into 24 note-on and note-off audition events. At 120 BPM, PPQ 960 and 48 kHz, it mapped chord starts to exact sample frames and checked silence after each chord. Three-voice standalone DSP on Windows produced a 384,000-frame stereo WAV of 1,536,044 bytes, identical at 257- and 4,096-frame blocks. Tempo changes and real DAW playback were outside this test. Formal release stayed on hold. [Playback path and audition in four languages](../../../MUSIC_GENERATION_ENGINE.md#audition-generated-harmony)

Next was scoping a module for these multiple voices separate from the existing monophonic CLAP preview.

<a id="ローカルmcpから複数ボイスで和音を鳴らす"></a>
## Play a polyphonic chord over local MCP

From develop 97e8bc12, the tools include `portable_dsp_wav_sine_voice_pool`. The current Windows DLL rendered a one-second chord matching the CLI byte for byte. Checks covered input and output schemas, voice and memory errors, and overwrite refusal. Monophonic DLLs and DLLs without instrument support keep the tool hidden. Formal release stayed on hold. [MCP fields and example](../sdk/portable-dsp/README.md#render-sine-voice-pool-over-mcp)

Next was converting a Music Generation Engine progression to note events in the app and checking audition through standalone DSP.

<a id="jsonの複数ノートを一つのpcm16-wavにする"></a>
## Render multiple JSON notes to one PCM16 WAV

From develop ab8aca1f, `--voice-pool` processes absolute-frame note lists with multiple voices. The one-second 48 kHz stereo example includes three note-ons for C, E and G and three separate note-offs. Windows produced identical WAV bytes with blocks of 257 and 4,096 frames. Seven direct WAV tests and current MCP regressions passed. Failed allocation of the third note left no output file. Formal release stayed on hold. [JSON and command example](../sdk/portable-dsp/README.md#render-sine-voice-pool-wav)

Next was letting local MCP detect polyphonic DLLs and expose a tool separate from the monophonic command.

<a id="pythonの独立アプリから複数ボイスを呼び出す"></a>
## Call a polyphonic instrument from an independent Python application

From develop eff80eb7, Python can call `SineVoicePool` through standard-library ctypes. Windows passed three pool tests, four monophonic tests, six WAV tests and local MCP regressions with the current DLL. With two notes sounding, one voice can be released and reused. A block rejected for lack of free voices preserves state and output. With an older monophonic-only ABI 1 DLL, the single voice stays usable and the missing pool is reported explicitly. Formal release stayed on hold. [Python example in four languages](../sdk/portable-dsp/README.md#python-sine-voice-pool)

Next was a command and test example that renders overlapping notes at absolute JSON frame positions to polyphonic PCM16 WAV.

<a id="複数ボイスの音源をc-abiから使う"></a>
## Use a polyphonic instrument through the C ABI

From develop d4076e03, C ABI 1 adds creation, rendering, reset and destruction for multiple voices. Windows passed 12 library CTests and one independent C installation test. The C example checked two simultaneous notes and reuse after release. Exceeding capacity or memory bounds left output unchanged. The Windows DLL retained 33 existing exports and added four. Formal release stayed on hold. [C ABI and example](../sdk/portable-dsp/README.md#c-abi-sine-voice-pool)

Next was calling the same voice pool from Python and detecting older monophonic-only DLLs.

<a id="cの音源に同時発音数とノートidによるボイス割当を追加する"></a>
## Add polyphony and note-ID voice allocation to the C++ instrument

From develop 4bfd664f, `SineVoicePool` assigns free voices by note ID and reuses them after release. Voice count, event capacity and memory are configured during preparation. Exhausted capacity or invalid events reject a block with playback state and output unchanged. Windows passed 12 library and eight independent installed-consumer CTests. All samples matched the fixed three-voice example. Checks covered planar output, release across blocks and retriggering the same ID. Worst-case processing time was unmeasured. Formal release stayed on hold. [C++ API and usage](../sdk/portable-dsp/README.md#sine-voice-pool)

Next was exposing the same allocation through the standalone C ABI while retaining existing ABI 1 symbols.

<a id="独立したcアプリで3音の和音を鳴らす"></a>
## Play a three-note chord from an independent C++ application

From develop a96cbd0b, a runnable example plays C4, E4 and G4 on three `SineVoice` instances and releases them by note ID. Over 128 frames at 48 kHz, whole-buffer processing and 17-frame blocks matched at every sample and matched the amplitudes and envelope formulas for each note. Windows passed eight standalone application CTests. WAV regression was skipped for this run. Automatic allocation and voice reuse remained for later. Formal release stayed on hold. [Chord note and release diagram and example](../sdk/portable-dsp/README.md#mix-three-instrument-voices)

Next was designing allocation and release for multiple voices as a replacement for fixed assignment per note.

<a id="2言語のホストから同じharmony-providerを使う"></a>
## Use the same Harmony Provider from hosts in two languages

From develop f9e9cef3, the Python host can use the same out-of-process Harmony Provider. Both Windows cross-host tests passed. Core with adopted C, F, Dm and G candidates had the same SHA-256 in both languages. Each host rejected mismatched reply IDs, incorrect endings, oversized output and timeouts. Python reads stdout up to a limit and terminates an over-limit process. Live AI connectivity and other systems were unverified. Formal release stayed on hold. [Runnable examples in four languages](../../../MUSIC_GENERATION_ENGINE.md#local-harmony-provider)

Next was combining multiple standalone Portable DSP voices in C++ to verify chord playback and individual note-offs.

<a id="clap音源の出力ゲインを保存復元する"></a>
## Save and restore CLAP instrument output gain

From develop 954ab220, the standalone CLAP instrument saves output gain in a 12-byte state stream and can restore it in another instance. Checks covered short reads and writes, truncated input, module identity, invalid values and extra trailing bytes. In-process automation did not overwrite the restored value, and it took effect on the next A4 note. The gain effect kept its existing state bytes. Windows passed six CLAP CTests. The independent validator reported 33 passes, 11 skips and zero failures or warnings. Real DAW persistence was unverified. Formal release stayed on hold. [State format in four languages](../sdk/portable-dsp/README.md#clap-sine-instrument)

Next was returning to Music Generation Engine to verify how a Python host can use the same external Harmony Provider JSON.

<a id="clap音源にホストから操作できる出力ゲインを追加する"></a>
## Add host-controlled output gain to the CLAP instrument

From develop c5c8297a, the standalone CLAP instrument exposes `Output Gain` from 0 to 1. The dynamic host sent MIDI and gain events in one block. It checked simultaneous changes on both channels, last value winning at the same position, updates outside processing, rejection of out-of-range events and phase after unmuting. Windows passed six CLAP CTests. clap-validator 0.4.1 reported 28 passes, 16 skips and zero failures or warnings. Real DAWs and preset saving were unverified. Formal release stayed on hold. [Instrument and output gain](../sdk/portable-dsp/README.md#clap-sine-instrument)

Next was saving output gain to CLAP state and restoring it to a new instrument instance using the dynamic host.

<a id="別プロセスのharmony候補を既存のsdkで検証する"></a>
## Validate Harmony candidates from another process with the existing SDK

From develop 9a758baa, a JavaScript host example sends limited key and meter context to an independent Python process and validates the four returned degrees as an existing Harmony Provider. The host retains the original score bytes, identifiers and protected ranges. Windows passed the example and two regressions, yielding C, F, Dm and G. The host rejected mismatched correlation IDs, incorrect endings, output larger than 4 KiB and a three-second timeout. Public APIs and normative schemas required no change. Live service connections and other systems were unverified. Formal release stayed on hold. [Design diagram and reproducible steps in four languages](../../../MUSIC_GENERATION_ENGINE.md#local-harmony-provider)

Next was reviewing parameter exposure for the standalone Portable DSP CLAP instrument and verifying its first host-controlled operation.

<a id="ローカルmcpで音源とディレイを一度に処理する"></a>
## Process an instrument and delay together over local MCP

From develop 3107789b, local MCP offers `portable_dsp_wav_sine_delay_send` with a note list and delay settings. Windows passed stdio regressions on the current DLL, separate WAV inspection and tests with two older DLLs. The eight-frame example gave identical WAV bytes with one-frame MCP blocks and three-frame direct CLI blocks. Checks covered out-of-range delay or gain, overwrites, paths outside the audio folder and hiding the tool with older libraries. Formal release stayed on hold. [Arguments and instructions in four languages](../sdk/portable-dsp/README.md#mix-sine-delay-send-over-mcp)

Next was scoping a local process connection for external Music Generation Engine Providers that can reuse candidate generation and validation.

<a id="pythonから音源とディレイを一つのwavへ書き出す"></a>
## Export an instrument and delay to one WAV from Python

From develop ff5b2ca3, the C ABI instrument and fixed delay can sum direct sound and return before writing PCM16. Six Windows direct-render tests and existing MCP regressions passed. The eight-frame output matched the C++ example. Checks covered clipping after mixing and refusal of invalid gain and overwrites. A one-second stereo example with 1,920 frames of delay produced the same WAV with blocks of 257 and 4,096 frames. CI on other systems was unconfirmed. Formal release stayed on hold. [Machine-readable input, output and instructions](../sdk/portable-dsp/README.md#render-sine-delay-send-wav)

Next was exposing the mix as a separate local MCP tool so callers could choose either instrument-only rendering or a mix with delay.

<a id="独立アプリで音源とディレイをミックスする"></a>
## Mix an instrument and delay in a standalone application

From develop 89400a3a, a C++ example using installed Portable DSP mixes direct sound and delay return. All samples matched when processing eight stereo frames at 48 kHz together or in blocks of 3, 3 and 2. Both channels were −0.375 at frame 3 and only the 0.125 delay return remained at frame 7. Eight standalone application CTests passed with Windows Clang 23.1.6, including WAV regression. CI on other systems was unconfirmed. Formal release stayed on hold. [Signal flow and runnable example](../sdk/portable-dsp/README.md#mix-a-voice-with-delay)

Next was to reproduce the same processing with the installed C ABI and existing Python WAV tools before extending the MCP command.

<a id="clapリミッターで非正規化数を処理しホスト設定を復元する"></a>
## Handle subnormals and restore host settings in the CLAP limiter

From develop ff33986d, Float32 subnormals are treated as zero only inside the x86-64 audio callback. Windows clap-validator 0.4.1 reproduced a 3.22× slowdown warning once in five pre-fix runs, and in none of five post-fix runs. The new host test failed before the fix and afterward confirmed silence after latency and restoration of floating-point settings on success and failure. Six CLAP and 11 standalone library CTests passed. Other CPU architectures and actual DAW load were unmeasured. Formal release stayed on hold. [CLAP limiter specification](../sdk/portable-dsp/README.md#clap-lookahead-limiter)

Next for standalone Portable DSP was an example routing the voice to existing effects and a mixer, with processing boundary checks.

<a id="ostfpにリードベースドラムをまとめて反映する"></a>
## Apply lead, bass and drums together to OSTFP

From develop 41fe89be, TypeScript/JavaScript and Python can apply Phrase candidates together to an existing OSTFP. The API preserves three mixer routes and attachments while updating Manifest hash references for Score and Production. It rejects mismatched ZIP or embedded Core, changes to the third candidate, and projects with Audio Model. On Windows the TypeScript build and 111 JavaScript and 98 Python tests passed. Both 5,975-byte outputs matched and Validator returned zero diagnostics. Formal release stayed on hold. [Example and API guide in four languages](../sdk/API_REFERENCE.md#generate-and-apply-one-three-part-phrase)

Next was retesting subnormal-signal processing in the standalone CLAP limiter with clap-validator to reproduce the earlier warning. Networked Providers and multi-bar Phrase work remained for later.

<a id="別のローカルmcp接続で発音と無音の区間を測る"></a>
## Measure notes and silence over a separate local MCP connection

From develop 2b0078ab, a runnable example passes the WAV name from the renderer to an independent inspection server. Windows passed all MCP regressions and four direct-render tests. The eight-frame test checked per-channel peak, peak position and RMS. The one-second example matched the direct CLI WAV. Of 20 windows of 50 ms, 450–500 ms and 950–1,000 ms had zero peak and RMS. Both sounding intervals peaked at 0.25. Linux CI results were unconfirmed. Formal release stayed on hold. [Instructions and measurement chart in four languages](../sdk/portable-dsp/README.md#inspect-sine-voice-over-mcp)

Next was reviewing Melody adoption in `sdk/typescript/src/package.ts` and `sdk/python/src/ostf_sdk/_package.py` and scoping adoption of all three Phrase parts into OSTFP while preserving routing.

<a id="ローカルmcpから発音リストをwavにする"></a>
## Render a note list to WAV over local MCP

From develop 60ef12a6, the existing stdio adapter offers `portable_dsp_wav_sine_voice` with the note list as a JSON argument. Windows MCP tests passed with the current DLL and two older ABI 1 DLLs. Eight stereo frames matched the direct CLI WAV byte for byte. The tool rejected overwrites and paths outside the audio directory and stayed undiscoverable with old DLLs. Formal release stayed on hold. [Local MCP guide](../sdk/portable-dsp/README.md#sine-voice-program-over-mcp)

Next was connecting the existing separate WAV inspector so the caller could measure generated samples over another connection.

<a id="jsonの発音リストを単独でwavに書き出す"></a>
## Export a JSON note list to WAV with a standalone tool

From develop 6d2b2353, a standalone CLI takes note events at absolute sample frames and returns PCM16 WAV and a machine-readable result. Windows passed four targeted tests, 27 existing PCM16 tests and MCP regression checks. The one-second stereo example at 48 kHz had 48,000 frames, four events and 192,044 bytes, with matching WAV output at block sizes 257 and 4,096. Checks covered event order, empty WAV, invalid plans, duplicate JSON keys and preserving existing files. [Command and JSON example in four languages](../sdk/portable-dsp/README.md#sine-voice-program-wav)

Next was accepting the same JSON through local MCP arguments and checking that byte output matches the CLI. Formal release stayed on hold.

<a id="独立したpythonアプリで単音音源を使う"></a>
## Use a monophonic instrument in an independent Python application

From develop f8658da6, a runnable example calls the Portable DSP monophonic instrument via Python's ctypes. Four Windows instrument tests passed, including reporting missing instrument symbols on older ABI 1. The installed DLL generated eight frames at the expected amplitudes. The 31 existing effect tests using the shared wrapper and the MCP regressions passed. Two optional tests for another older DLL were skipped. [Python API and instructions](../sdk/portable-dsp/README.md#python-sine-voice)

Next was writing standalone PCM16 WAV from a machine-readable note list with absolute frame positions. Formal release stayed on hold.

<a id="独立したcアプリから単音音源を呼ぶ"></a>
## Call a monophonic instrument from an independent C application

From develop 3c60d6c4, C ABI 1 gained instrument creation, rendering, reset and destruction. Windows Clang 23.1.6 passed 11 library CTests and one C consumer CTest using installed files only. The DLL retained 29 symbols and exported four more. The C example verified stereo note onset and release, rejection at Nyquist, event capacity limits and unchanged output on invalid events. [C API and example in four languages](../sdk/portable-dsp/README.md#c-abi-sine-voice)

Next was using the same instrument from Python and checking detection of instrument support on older ABI 1 libraries. Formal release stayed on hold.

<a id="独立clapインストラメントでmidiから発音する"></a>
## Play notes from MIDI in a standalone CLAP instrument

From develop d5562c4a, a standalone stereo CLAP instrument uses installed Portable DSP. Windows Clang 23.1.6 with CLAP 1.2.7 passed six CTests covering A4 at 48 kHz, ignoring note-off on a different channel, velocity-zero release and reset. The initial validator run found the instrument could not activate at low rates. After the fix it worked at 8 kHz and skipped only notes at or above Nyquist. clap-validator 0.4.1 reported 19 passes, 25 skips and zero failures or warnings for the instrument. [MIDI input and instrument source in four languages](../sdk/portable-dsp/README.md#clap-sine-instrument)

Production DAWs and real-time performance were unverified. The existing CLAP limiter passed CTest again and the independent validator issued one slowdown warning on subnormal inputs. Next was the instrument C ABI, with the slowdown to be checked separately. Formal release stayed on hold.

<a id="単音音源をチャンネル別バッファーに出力する"></a>
## Render a monophonic instrument to separate channel buffers

From develop 81811b6e, `SineVoice` supports planar Float32 output. Windows Clang 23.1.6 passed 11 library CTests and six independent consumer CTests using the installed library. Both layouts matched, with phase, note onset and release preserved when switching between blocks. Aliased buffers, mismatched channel counts and null channels were rejected with output unchanged. [Planar output example](../sdk/portable-dsp/README.md#standalone-sine-planar)

Next was a standalone CLAP instrument with this output path, tested using MIDI events from a host. Formal release stayed on hold.
