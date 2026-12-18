<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-014.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-014.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-014.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-014.md)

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

[All entries](PROGRESS.md) · 1301–1400

<a id="和声の読み取り元が遅れても曲名側を更新"></a>
## Update the title while the harmony reader is behind

From develop 3397509d, the VST3 replay leaves only the harmony reader at reload revision 10. After notice 11, the title fetched once. Harmony returned no stale view and kept requesting 11 after a late notice 10. Once caught up it fetched once with no additional notice. Both JavaScript and Python records were replayed. Windows VST3 probe rebuild, standalone Core and Python-assisted audio OSTFP tests passed. Third-party DAWs were unverified. Next was revoking the waiting harmony subscription. Formal release remained on hold. [Diagrams and reference test](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="再読込と直後の編集の通知を逆順で再生"></a>
## Replay reload and immediate edit notices in reverse order

From develop f8cb5abb, `sdk/cpp/tests/tools_project_sync_vst3.cpp` replays JavaScript and Python notices out of order. Scale commit revision 11 arrives before reload revision 10, followed by a duplicate revision 11. Title and harmony Tools fetched revision 11 once; revision 10 arriving after that fetch caused no extra read. The Windows probe rebuild and Python-assisted audio OSTFP passed. Third-party DAWs were unverified. Next was one reader staying at revision 10. Formal release remained on hold. [Diagrams and reference test](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="javascriptとpythonの通知を同じwindows-vst3で照合"></a>
## Compare JavaScript and Python notices on the same Windows VST3

From develop c5d2c852, the Python host records ten stages of notices and title and harmony views on separate SQLite. Revision, notice presence and decoded JSON matched JavaScript throughout. Replaying each record through two Windows VST3 instances showed no extra fetches for a save conflict or a successful save, and one each for Redo, reload, scale Apply and Undo. Audio OSTFP tests passed in JavaScript-only and Python-assisted runs. Third-party DAWs were unverified. Next was replaying late reload and Apply notices. Formal release remained on hold. [Diagrams and reference test](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="redo後の競合と復旧をwindows-vst3の取得回数で照合"></a>
## Measure Windows VST3 reads during post-Redo conflict and recovery

From develop 34604bd0, `examples/sdk/tools-editing/project-sync-saved.mjs` records JavaScript host notices and subscribed views. Replaying them through two Windows VST3 instances gave one fetch each at connect, Redo, confirmed reload, Apply and Undo. Failed save, retry, rejected reload and successful save caused none. The C++ probe rebuilt and Windows audio OSTFP with Python passed. Third-party DAWs and native replay of Python notices were unverified. Next was replaying independent Python records in the same probe. Formal release remained on hold. [Diagrams and reference test](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="redo後の保存競合から外部の保存版を読み込み直す"></a>
## Reload the external save after a post-Redo conflict

From develop ff4bf29e, both SDK reference tests rejected ordinary reload and stale discard confirmation. Confirming discard of revision 9 reloaded the earlier OSTFP as revision 10, kept subscriptions and closed the old Undo and Redo history. A new VST3 proposal saved at revision 11 preserved the other process’s title and WAV. All ZIP members matched across JavaScript and Python, and saving Undo restored the external ZIP byte for byte. Windows VST3 Core and audio OSTFP with Python passed. Third-party DAWs were unverified. Next was comparing actual native fetch counts. Formal release remained on hold. [Diagrams and reference test](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="redo直後の保存競合を独立プロセスで検証"></a>
## Verify an external save immediately after Redo in a separate process

From develop 62bbecfa, `examples/sdk/tools-editing/project-sync-saved.mjs` and `project_sync_reload.py` let a separate process save OSTFP first. Both SDKs rejected Save and retry, preserving saved revision 8, working Redo revision 9 and title and harmony views. No additional notice followed. All members including WAV in the first saved OSTFP matched. The Windows VST3 audio OSTFP test passed. Third-party DAWs were unverified. Next was saving a new VST3 proposal after explicit discard and reload. Formal release remained on hold. [Diagrams and reference test](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="undoで同じファイルに戻っても旧提案が失効したままであることを確認"></a>
## Keep old proposals stale even if Undo restores identical bytes

From develop 9934a88f, the Windows VST3 audio OSTFP example saves two Undo steps and matches the original ZIP exactly. Both SDKs still reject a never-accepted proposal at the old revision without writes or notices. Two Redos restore first the title, then title and scale. Revision 6 and 7 views and saved ZIPs match their respective checkpoints. Both SQLite-assisted tests passed. Third-party DAWs were unverified. Next was a competing external save immediately after Redo. Formal release remained on hold. [Diagrams and reference test](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

<a id="提案の取得後に入ったホスト編集を保護する"></a>
## Protect a host edit made after a proposal was fetched

From develop d9dbaf5a, `examples/sdk/tools-editing/project-sync-saved.mjs` and `project_sync_reload.py` cover a host title edit and save while approval is pending. Both SDKs reject the old revision despite an unchanged harmony view and subscription ID, with storage and notices unchanged. Requesting again at the new revision returns identical proposal bytes and saves the scale without losing the title. All ZIP members including WAV match. Saving two successive Undo steps exactly restores the title-only and original ZIPs. Windows reference VST3 and separate SQLite stores were used. Third-party DAWs were unverified. Next were stale unaccepted proposals after Undo to identical content and Redo. Formal SDK release remained on hold. [Diagrams and reference test](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

<a id="読み取り専用で再接続したvst3-toolの提案を拒否する"></a>
## Reject proposals from a VST3 Tool reconnected read-only

From develop 51c11187, the same Windows VST3 Tool produced identical scale proposals from old, read-only and editable links. Both hosts rejected read-only and superseded subscriptions. Only the editable subscription applied and saved; both SDKs matched all saved members and restored ZIPs after Undo. The probe was rebuilt and C++ units, standalone Core and Windows VST3 audio OSTFP tests passed. Third-party DAWs were unverified. Next was an intervening host edit after proposal retrieval and before approval. Formal SDK release remained on hold. [Diagrams and reference test](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

<a id="再接続後のvst3提案をjavascriptとpythonで照合"></a>
## Compare VST3 proposals after reconnect across JavaScript and Python

From develop aecd3eec, `examples/sdk/tools-editing/project_sync_reload.py` handles the same VST3 proposal in Python. On separate SQLite stores, old subscriptions and previously accepted proposals were rejected without extra writes or notices. All resulting OSTFP members including WAV matched JavaScript and both ZIPs matched their input after saving Undo. The Windows VST3 audio OSTFP test with Python passed. Third-party DAWs were unverified. Next was rejecting read-only proposals and applying the first proposal after restoring edit permission. Formal SDK release remained on hold. [Diagrams and reference test](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

<a id="再接続後に採用したvst3提案の再送とundoを検証"></a>
## Verify retry and Undo of a VST3 proposal accepted after reconnect

From develop f3ad3206, `examples/sdk/tools-editing/project-sync-saved.mjs` retries an accepted native proposal ID at the current revision. Both before and after Undo the SDK rejected reapplication without another write or notice. Undo published a new revision and conditional save restored the exact pre-edit OSTFP, while the separate checkpoint was unchanged. C++ units, Windows VST3 and Python-assisted Core and audio OSTFP passed. Reconnected proposals were tested in JavaScript, with Python and third-party DAWs unverified. Next was comparison with the Python reference host. Formal SDK release remained on hold. [Diagrams and reference test](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

<a id="同じ改訂番号の旧接続と新しい接続の提案を区別する"></a>
## Distinguish proposals at the same revision on old and new connections

From develop be285dd1, `examples/sdk/tools-editing/project-sync-saved.mjs` and `sdk/cpp/tests/tools_project_sync_vst3.cpp` reconnect a VST3 Tool and request a scale proposal. Both links had revision 1 and identical proposal bytes. The revoked subscription was rejected without writes or notices. The new proposal applied and saved; the saved OSTFP scale and WAV were checked and the original checkpoint preserved. C++ units, Windows VST3 and Python-assisted Core and audio OSTFP tests passed. Third-party DAWs were unverified. Next was rejecting duplicate application and verifying Undo restores original bytes. Formal SDK release remained on hold. [Diagrams and reference procedure](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

<a id="再接続後の最初の編集をvst3-toolで読む"></a>
## Read the first edit after reconnecting in a VST3 Tool

From develop 6b356443, the Windows VST3 probe received the newly edited title. Despite an old-link revision 4 notice, the new Tool fetched revision 2 once. Duplicate notices caused no reads, and the original-session and other-project Tools did not update. After LLVM-MinGW rebuild, C++ units and Python-assisted Core and audio OSTFP tests passed. Third-party DAWs were unverified. Next was forwarding an edit proposal from the reconnected Tool and distinguishing it from a proposal on the old link. Formal SDK release remained on hold. [Diagrams and reference procedure](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

<a id="vst3の読み取り待機中に接続を失効させる"></a>
## Revoke a VST3 connection while it waits for a read

From develop f3b86388, `examples/sdk/tools-editing/project-sync-saved.mjs` and `sdk/cpp/tests/tools_project_sync_vst3.cpp` disconnect a Tool waiting for revision 4 and reconnect it to a newly opened saved OSTFP. Old notices were discarded on either side of reconnect, and the old link was denied even after its reader caught up. The new subscription fetched the title at revision 1, and JavaScript rejected the late old view. Other Tools’ fetch counts stayed unchanged. After LLVM-MinGW rebuild, C++ units and Python-assisted Core and audio OSTFP passed. Third-party DAWs were unverified. Next was checking the native fetch of revision 2 after a new-session edit. Formal SDK release remained on hold. [Diagrams and reference procedure](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

<a id="vst3の読み取り元が遅れても要求改訂を保持する"></a>
## Keep the requested revision while a VST3 reader is behind

From develop e936e23b, the Windows VST3 section reader remains at revision 2 while its Tool receives a revision 3 notice. The initial read returned no view and the other project still loaded normally. A later revision 2 notice did not lower the request. Once the reader caught up, the Tool fetched once without another revision 3 notice. After LLVM-MinGW rebuild, C++ units and Python-assisted Core and audio OSTFP tests passed. Third-party DAWs were unverified. Next was replacing the connection during the wait to confirm the old request does not carry over. Formal SDK release remained on hold. [Diagrams and reference procedure](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

<a id="順不同のvst3通知でも各ostfpの最新改訂を取得する"></a>
## Fetch each OSTFP’s latest revision despite out-of-order VST3 notices

From develop a5f3bd5f, `examples/sdk/tools-editing/project-sync-saved.mjs` and `sdk/cpp/tests/tools_project_sync_vst3.cpp` create revisions 2 and 3 in separate OSTFP sessions and mix reversed, duplicate, cross-project and revoked-link notices. Each Tool fetched revision 3 once and ignored late revision 2. JavaScript rejected intermediate views and equal-numbered views from another project. After rebuilding the probe, C++ units and Python-assisted Core and audio OSTFP tests passed. Third-party DAWs were unverified. Next was retrying when a reader is behind the requested revision. Formal SDK release remained on hold. [Diagrams and reference procedure](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

<a id="別プロジェクトのvst3-toolに通知が混ざらないことを確認"></a>
## Verify VST3 notice isolation across projects

From develop 5f415dd0, the Windows audio OSTFP test adds a third VST3 Tool on a separate project. Misrouted notices from either project were rejected and JavaScript rejected views from another subscription. The third Tool refreshed only for edits in its project; the original two did not fetch again. After an LLVM-MinGW rebuild, C++ units, Windows VST3 and Python-assisted Core and audio OSTFP tests passed. Third-party DAWs were unverified. Next was ensuring out-of-order notices cannot roll back requested revisions. Formal SDK release remained on hold. [Diagrams and reference procedure](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

<a id="c参照ホストでtoolごとの通知振り分けを共通化"></a>
## Share per-Tool notice routing in the C++ reference host

From develop 13d575e4, `sdk/cpp/tests/tools_project_sync_reference_host.hpp` binds queued notices to each Tool’s connection. It discards notices for another Tool, an old connection or a disconnected Tool, and keeps the original connection if replacement fails. On Windows VST3, replacing one Tool’s read scope preserved delivery of the other Tool’s valid notices. After LLVM-MinGW rebuild, C++ units, Windows VST3 and Python-assisted Core and audio OSTFP tests passed. Third-party DAWs were unverified. Next was adding a third native Tool on another project to check notice isolation. Formal SDK release remained on hold. [Diagrams and reference procedure](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

<a id="保存済みostfpへの再接続で旧セッションの通知を破棄する"></a>
## Discard old session notices on reconnecting to a saved OSTFP

From develop 83f3453d, the section-view VST3 Tool disconnects after save and joins a new session opening the same OSTFP from SQLite. The old queued revision 9 notice was discarded and the new subscription fetched revision 1 sections. The revoked reader refused access, and the title Tool fetched nothing extra on its original connection. The executable was rebuilt with LLVM-MinGW. C++ units, Windows VST3 and Python-assisted Core and audio OSTFP tests passed. Third-party DAWs were unverified. Next was factoring notice routing in `sdk/cpp/tests/tools_project_sync_vst3.cpp` into reusable reference-host logic and confirming independent connections. Formal SDK release remained on hold. [Diagrams and reference procedure](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

<a id="ostfp再読込後にvst3-toolの閲覧範囲を差し替える"></a>
## Replace a VST3 Tool read scope after reloading OSTFP

From develop fddcf961, `examples/sdk/tools-editing/project-sync-saved.mjs` and `sdk/cpp/tests/tools_project_sync_vst3.cpp` switch one Tool from selected notes to section data immediately after reload. The Windows host discarded queued old-link notices at the same revision; the revoked reader rejected further fetches and JavaScript rejected old-subscription replies. The section subscription could not edit the title, and the title Tool kept its original subscription. The next edit refreshed each Tool once, and save triggered no extra fetch. After an LLVM-MinGW rebuild, C++ units, Windows VST3 and Python-assisted Core and audio OSTFP tests passed. Third-party DAWs were unverified. Next was connecting to another project and testing queued notices from the old one. Formal SDK release remained on hold. [Diagrams and reference procedure](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

<a id="再読込後の編集と保存でvst3-toolの取得回数を照合"></a>
## Count VST3 Tool reads on edit and save after reload

From develop 671005b0, the Windows VST3 test edits the title after reloading an audio OSTFP and saves conditionally. Each Tool fetched the edit revision once; saving caused no extra notice or fetch. Title and selected notes reloaded through another SQLite connection matched the edit views. The native test executable was rebuilt. C++ unit tests and Python-assisted standalone Core and audio OSTFP tests passed. Third-party DAWs were unverified. Next was changing one read scope after reload and rejecting old replies for the replacement subscription. Formal SDK release remained on hold. [Diagrams and reference procedure](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

<a id="破棄再読込後の音声付きostfpを2つのvst3-toolで確認"></a>
## Check audio OSTFP after discard and reload in two VST3 Tools

From develop c2b3444e, `examples/sdk/tools-editing/project-sync-saved.mjs` and `sdk/cpp/tests/tools_project_sync_vst3.cpp` pass JavaScript session views before and after reload to two Windows VST3 test instances under their respective scopes. The title changed, note selection was preserved and both Tools rejected stale replies. Reading the same revision again did not query the reader again. The executable, loader and module were rebuilt with LLVM-MinGW. C++ unit tests and standalone Core and audio OSTFP tests with Python passed. Third-party DAWs were unverified. Next was distinguishing edit and save notices after reload. Formal SDK release remained on hold. [Diagrams and example](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

<a id="同じostfpへの複数の保存操作の記録を分ける"></a>
## Keep records for multiple saves of the same OSTFP separate

From develop f673bb48, two operations record intents to save identical ZIP bytes against the same SQLite revision. In either retry order only the committed operation gets a receipt and the other conflicts. Retrying the committed operation leaves revision and WAV unchanged. Node.js-only and Python-assisted process tests passed; Python covered both committing first and losing the race. Third-party DAWs and ordinary-file recovery were unverified. Next was checking views in multiple Windows VST3 Tools after explicit discard and reload. Formal SDK release remained on hold. [Diagrams and example](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#retry-with-the-retained-ostfp)

<a id="保持したostfpの保存再試行を両sdkで照合する"></a>
## Compare retry with a retained OSTFP across both SDKs

From develop 7c456b15, Python reads the JavaScript pre-save record and retained ZIP and retries the original operation. Both SDKs matched outcomes and current ZIP and WAV identities for commit, receipt lookup, conflict, a different valid ZIP and no candidate ZIP. Missing and mismatched ZIPs caused no write and preserved the record. Node.js-only and Python-assisted procedures passed. Next was verifying independent records and receipts for multiple unconfirmed saves of the same OSTFP. Third-party DAWs and ordinary-file recovery were unverified. Formal SDK release remained on hold. [Diagrams and example](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#retry-with-the-retained-ostfp)

<a id="保持したostfpで停止した保存を再試行する"></a>
## Retry an interrupted save with a retained OSTFP

From develop de264403, `examples/sdk/daw-extensions/shared-session-processes.mjs` keeps the candidate ZIP separately from the pre-save record for explicit retry. A different JavaScript process verifies candidate identity and supplies the original operation ID and storage revision. If the store is unchanged, the operation commits once. A committed save returns the original receipt. A competing save yields a conflict. Repetition did not advance revisions and all WAVs matched the original. Both reference procedures passed. Python retry, third-party DAWs and ordinary-file recovery were unverified. Next was retrying in Python and rejecting writes when candidate identity differs. Formal SDK release remained on hold. [Diagrams and example](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#retry-with-the-retained-ostfp)

<a id="pythonが停止した音声付きostfpの保存をjavascriptで判定する"></a>
## Determine from JavaScript whether an interrupted Python OSTFP save committed

From develop 904e84c6, `examples/sdk/daw-extensions/reopen_shared_ostfp.py` lets Python write a pre-save record and exit just before or after SQLite commit. Eight cases varied the original coordinator and presence of a later save. Both SDKs agreed on recovery status, the original revision and current ZIP and WAV. Node.js-only and Python-assisted process tests passed. Third-party DAWs and ordinary-file recovery were unverified. Next was verifying that an explicit retry using a retained candidate causes neither duplication nor overwrite. Formal SDK release remained on hold. [Diagrams and example](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-after-the-ostfp-manager-stops)

<a id="停止後のostfp復旧結果をjavascriptとpythonで照合"></a>
## Compare OSTFP recovery after a stop in JavaScript and Python

From develop 2575951e, `examples/sdk/daw-extensions/reopen_shared_ostfp.py` queries records written by JavaScript. Four cases covered stopping before or after commit and before or after another coordinator saved. Both SDKs matched the original commit status and save revision, current title and SQLite revision, and ZIP and WAV SHA-256 and lengths. Lookup left the record and current save unchanged. Node.js-only and Python-assisted process tests passed. Third-party DAWs and ordinary-file recovery were unverified. Next was reversing the handoff, with Python writing and stopping and JavaScript recovering. Formal SDK release remained on hold. [Diagrams and example](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-after-the-ostfp-manager-stops)

<a id="管理プロセスが停止した後に音声付きostfpを復旧する"></a>
## Recover audio OSTFP after the coordinator stops

From develop dd428a29, `examples/sdk/daw-extensions/shared-session-processes.mjs` stops the coordinator immediately before and after committing an audio OSTFP save. Another process reads the SQLite pre-save record to determine whether the original committed. Saving identical content later does not confirm an uncommitted operation, and a later changed save does not remove an earlier committed receipt. Reload and lookup left the store unchanged, and WAV matched the original bytes. Core and OSTFP process tests ran and existing Python-assisted conflict recovery passed. Third-party DAWs and ordinary-file recovery were unverified. Next was reading the same record in Python. Formal SDK release remained on hold. [Diagrams and example](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-after-the-ostfp-manager-stops)

<a id="別言語の管理役が先に保存した場合の競合復旧"></a>
## Recover when a coordinator in the other language saves first

From develop caf87a51, a JavaScript coordinator saves a title while Python is editing an audio OSTFP. Python’s stale save was rejected, preserving its edit and the first saved OSTFP. After explicit discard and reload, Python saved at the new revision. A separate JavaScript process verified three committed receipts, no receipt for the rejected operation, the title and section positions, and ZIP and WAV identities. Both cross-process procedures passed. Third-party DAWs and ordinary-file recovery were unverified. Next was stopping the coordinator before its save reply and checking receipts and WAV after restart. Formal SDK release remained on hold. [Diagrams and example](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

<a id="pythonで編集保存したostfpをjavascriptに戻す"></a>
## Return an OSTFP edited and saved in Python to JavaScript

From develop 8286fe58, `examples/sdk/daw-extensions/reopen_shared_ostfp.py` changes and saves the title conditional on the inherited SQLite revision. A new JavaScript coordinator verified ZIP identity, title, original section positions, WAV SHA-256 and length and both receipts. The old subscription ID was rejected in the new session. Node.js-only and Python-assisted process tests passed. Third-party DAWs and ordinary-file recovery were unverified. Next was a competing JavaScript save after Python takes over the same checkpoint. Formal SDK release remained on hold. [Diagrams and example](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

<a id="javascriptからpythonへ保存済みostfpを引き継ぐ"></a>
## Hand a saved OSTFP from JavaScript to Python

From develop b4498772, `examples/sdk/daw-extensions/reopen_shared_ostfp.py` opens the SQLite store after JavaScript conflict recovery in a separate Python coordinator. It checks ZIP and WAV SHA-256 and lengths, storage revision and the receipt for the operation ID. A new subscription read the title and section positions, while the old ID was rejected. The SQLite revision was unchanged. Node.js-only and Python-assisted procedures passed. Next was saving an edit using the inherited revision and reopening it from JavaScript. Third-party DAWs and ordinary-file recovery were unverified. Formal SDK release remained on hold. [Diagrams and example](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

<a id="独立プロセスで音声付きostfpの競合復旧と再起動を検証"></a>
## Verify audio OSTFP conflict recovery and restart across processes

From develop 84cc65e3, `examples/sdk/daw-extensions/shared-session-processes.mjs` adds audio OSTFP conflict recovery. Editor and effect run in separate Node.js processes. After the coordinator confirms the local revision and discards and reloads, both subscriptions remain active and old replies are rejected. Client-initiated discard is rejected. The next conditional save preserves WAV, and a new coordinator reopens the same ZIP and issues fresh subscriptions. The process test and Windows VST3 cross-SDK audio OSTFP check passed. Third-party DAWs, general-file recovery and handing the same database to a Python coordinator were untested. Next was checking ZIP, revision, views and WAV from Python. Formal SDK release remained on hold. [Diagrams and instructions](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

<a id="競合後に手元の編集を明示的に破棄して再読込する"></a>
## Explicitly discard local edits and reload after a conflict

The TypeScript build, 83 JavaScript and 72 Python tests, and API index regeneration and checks passed.

From develop f0bef2ea, TypeScript/JavaScript and Python external sessions gained explicit discard and reload. Stale confirmation and view generation failure preserved local edits and history. Success notified existing subscriptions and made the next save use the reloaded SQLite revision. Windows VST3 Core and cross-SDK audio OSTFP tests passed, with every bundled file matching across five OSTFPs. Third-party DAWs and general-file recovery were unverified. Next was testing the same operation with separate client processes in `examples/sdk/daw-extensions/shared-session-processes.mjs`. Formal SDK release remained on hold. [Diagrams and instructions](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

<a id="同じostfpを保存した別の操作と元の保存を区別する"></a>
## Distinguish the original save from another operation saving the same OSTFP

From develop 6f20122f, JavaScript and Python cover an original save that never reached SQLite followed by another operation saving identical ZIP bytes. The other receipt was found, while lookup and retry with the original ID left the original unconfirmed. Retry kept saved data and local edits and issued no sync notice. Undo recovered the original bytes and issued a new revision, so explicit reload was still rejected. Windows VST3 standalone Core and cross-SDK audio OSTFP tests passed. Third-party DAWs and general-file recovery were unverified. Next was defining and implementing explicit discard and reload for both external-session SDKs. Formal SDK release remained on hold. [Diagrams and instructions](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-a-save-response-after-reload)

<a id="音声付きostfpの再読込に失敗した場合の再試行"></a>
## Retry a failed reload of OSTFP with audio

From develop 285ceb77, both SDK examples simulate a view generation failure. Local revision, existing views and save conditions were preserved and the external file was untouched. The new save condition took effect only after a successful retry. Windows VST3 standalone Core and cross-SDK audio OSTFP tests passed. Third-party DAWs and general-file recovery were unverified. Next was using `examples/sdk/tools-editing/project-sync-saved.mjs` to verify that another operation saving identical bytes does not confirm an uncommitted save. Formal SDK release remained on hold. [Diagrams and instructions](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#reload-an-ostfp-and-carry-its-storage-revision-forward)

<a id="新しい保存のあとでも元の保存結果を確認する"></a>
## Confirm the original save even after a newer one

From develop 5508eff6, JavaScript and Python examples drop a save reply and immediately save a different title through another connection. Lookup returns the original operation’s revision while SQLite keeps the newer file. The newer title appears after explicit reload. All members in four OSTFP snapshots matched byte for byte across languages. Windows VST3 Core and audio OSTFP passed. Third-party DAWs and general-file recovery were unverified. Next was forcing view generation failure during reload in `examples/sdk/tools-editing/project-sync-saved.mjs` and checking retry with the original SQLite revision. Formal SDK release remained on hold. [Diagrams and instructions](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-a-save-response-after-reload)

<a id="再読込後に失われた保存応答をsqliteで確認する"></a>
## Confirm a lost save reply after reload using SQLite

From develop 441674cd, the JavaScript audio OSTFP example drops the first save reply after reload. A separate SQLite connection queries by operation ID, prior revision and written bytes and confirms the stored revision and content without rewriting or publishing another sync notice. Windows VST3 Core and OSTFP with Python comparison passed. Python reply loss, lookup after a subsequent competing commit, third-party DAWs and general-file recovery were unverified. Next was adding reply loss to `examples/sdk/tools-editing/project_sync_reload.py`. Formal SDK release remained on hold. [Diagrams and instructions](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-a-save-response-after-reload)

<a id="音声付きostfpの再読込と保存競合を両sdkで照合"></a>
## Compare audio OSTFP reload and save contention across both SDKs

From develop a55eefa2, `examples/sdk/tools-editing/project_sync_reload.py` was added. JavaScript and Python independently reloaded and saved an external title change in separate SQLite stores, carried forward a revision-only change with identical bytes and preserved both local edits and the first saved file on later contention. Every ZIP member name and content, including WAV, matched in saved, unsaved and competing OSTFPs. Windows VST3 Core and audio OSTFP tests passed. Third-party DAWs and general-file recovery were unverified. Next was dropping a reply after reload in `examples/sdk/tools-editing/project-sync-saved.mjs` and looking up the save in SQLite. Formal SDK release remained on hold. [Diagrams and instructions](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#reload-an-ostfp-and-carry-its-storage-revision-forward)

<a id="ostfpの再読込でsqliteの改訂を保存条件に引き継ぐ"></a>
## Carry the SQLite revision forward when reloading OSTFP

From develop ccdd9bc2, the audio OSTFP example reloads a title saved by another connection and uses that SQLite revision for the next save. Identical bytes at a newer storage revision update the save condition without a sync notice. If another connection saves first again, both the local edit and external save with audio are preserved. Standalone Core and OSTFP reference tests with Python comparison passed. Next was checking the same reload and conflict in Python. Third-party DAWs were unverified. Formal SDK release remained on hold. [Diagrams and instructions](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#reload-an-ostfp-and-carry-its-storage-revision-forward)

<a id="未保存編集を保護し外部の保存内容を明示的に再読込"></a>
## Protect unsaved edits during explicit external reload

From develop b268f869, JavaScript and Python shared sessions gained reload APIs. They reject unsaved edits and stale revisions and leave notices and history intact for identical bytes. A new save notifies existing subscriptions of a new revision and closes the previous Undo history. The SQLite example preserved state when view generation failed and saved successfully using the reloaded state. The TypeScript build, 83 JavaScript and 72 Python tests, independent-process example, Windows audio OSTFP save-conflict test and four-language API check passed. Next was forwarding the storage revision token on audio OSTFP reload. Real DAWs and general files were unverified. Formal SDK release remained on hold. [Diagrams and instructions](../../../../examples/sdk/daw-extensions/README.md#reload-an-externally-saved-score)

<a id="ostfpの保存競合を検出し同期の余分な通知を防ぐ"></a>
## Detect OSTFP save conflicts and suppress extra sync notices

From develop 020b36eb, a second SQLite connection saves first in the audio OSTFP reference example. The stale coordinator’s save, retry and post-Undo save were all rejected, preserving the first package byte for byte. Only actual Redo and Undo produced sync notices; failed saves advanced neither revision nor notifications. Standalone Core and OSTFP examples with Python comparison passed. Next was verifying an explicit external reload that protects unsaved edits. Third-party DAWs were unverified. Formal SDK release remained on hold. [Diagrams and instructions](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-views-from-a-saved-edit-and-undo)

<a id="音声素材付きostfpの保存とundoを両sdkで照合"></a>
## Compare OSTFP save and Undo with audio assets across both SDKs

From develop 8baa818d, the JavaScript and Python reference hosts independently requested a scale edit from the same Windows VST3 and saved to separate SQLite stores. Request and proposal bytes and every member of the saved ZIP matched, and both restored the original ZIP after Undo. Native VST3 sync used the JavaScript reload. Standalone Core and audio OSTFP examples passed, as did 60 results from 30 native Editing Profile cases. Next were save contention and sync notices with audio OSTFP. Third-party DAWs were unverified. Formal SDK release remained on hold. [Diagrams and instructions](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-views-from-a-saved-edit-and-undo)

<a id="音声素材付きostfpでvst3の編集同期undoを検証"></a>
## Verify VST3 edits, sync and Undo in OSTFP with audio assets

From develop c2d79b19, the Windows test used `examples/sdk/mixer-sends/two-sends.ostfp`. It saved the proposed scale, reloaded through a separate connection and verified reference hashes in the Manifest and Production Session. It preserved bundled WAV bytes, asset ID bindings, audio regions and mixer settings. Undo restored the original ZIP exactly. Native sync tests passed for standalone Core and OSTFP. Next was saving the same project with the Python reference host and comparing both languages. Real DAWs were unverified. Formal SDK release remained on hold. [Diagrams and instructions](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-views-from-a-saved-edit-and-undo)

<a id="実vst3の提案をcore保存undo同期につなぐ"></a>
## Connect native VST3 proposals to Core save, Undo and sync

From develop 2f631639, the common proposal interface requests a scale addition from the test VST3 and uses its reply in save, Undo and Project Sync tests. Reapplying at a stale revision was rejected. The saved scale was checked and Core matched the original after Undo. Two sync instances ran separately from the proposal request. The rebuilt loader and VST3 passed 60 results across 30 Editing Profile cases in two reference hosts. Next was applying the same sync test to OSTFP with media and checking the Manifest and untouched members. Third-party DAWs were unverified. Formal SDK release remained on hold. [Diagrams and instructions](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-views-from-a-saved-edit-and-undo)

<a id="保存したcoreの編集とundoを実vst3のビューで照合"></a>
## Check saved Core edits and Undo in native VST3 views

From develop 3c7765aa, a scale was added to Core, saved to SQLite and reloaded through another connection. Two test VST3 instances received views from the saved score. The restricted subscriber received only selected notes and the other received harmony changes. After Undo, save and reload, Core matched its original bytes. The executable and test VST3 were rebuilt with LLVM-MinGW and the existing sync and saved-score tests ran. Next was accepting a scale edit via the same VST3 common proposal interface. Real DAWs were unverified. Formal SDK release remained on hold. [Diagrams and instructions](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-views-from-a-saved-edit-and-undo)

<a id="別プロセスの参加者を接続したまま購読を差し替え"></a>
## Replace a subscription while another process remains connected

From develop 2388fb69, the JavaScript SQLite reference changed an active editor to section-only reads without disconnecting it. The same transport rejected old-subscription reads, notices and edits, and another participant could not use the new ID. After Undo, it discarded the late title and fetched only authorized sections. SQLite’s save revision did not advance. The JavaScript separate-process test passed. Next was connecting the Windows VST3 test to views from a saved score. Third-party DAWs were unverified. Formal SDK release remained on hold. [Diagrams and instructions](../../../../examples/sdk/daw-extensions/README.md#connect-independent-participants)

<a id="sdkで読み取り範囲と編集権限を同時に切り替え"></a>
## Replace read scope and editing permission together in the SDK

From develop e56fcf78, JavaScript and Python Project Sync hosts and session coordinators gained a subscription replacement API. After reloading a title from SQLite, the test changed edit access to section-only reads. The old subscription could no longer read, receive notices or edit. After Undo, the delayed title reply was discarded and sections alone were fetched. An invalid scope kept the prior subscription. The TypeScript build, 83 JavaScript and 72 Python tests, both examples and four-language API checks passed. Third-party DAWs were unverified. Next was replacement while another process stays connected. Formal SDK release remained on hold. [Diagrams and instructions](../../../../examples/sdk/daw-extensions/README.md#replace-the-read-and-edit-grant)

<a id="実vst3の購読を切り替えたときに旧通知を破棄"></a>
## Discard an old notice when changing a native VST3 subscription

From develop 3f421ebf, a Windows VST3 reference test switches to read permission for a new project while revision 4 of the old project is queued. The host discarded the notice and the revoked reader refused access. The Tool read new section data at revision 1 and refreshed after a revision 2 notice. Native VST3 rebuilt with LLVM-MinGW and C++ unit tests passed. Third-party DAWs were unverified. Interoperability through a real host’s control path, save and Undo remained open. Formal SDK release remained on hold. [Diagrams and instructions](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#verify-a-queued-notice-across-a-subscription-change)

<a id="管理役が停止しても保存前の記録から結果を照会"></a>
## Look up save results from pre-save records after a coordinator stops

From develop 51072729, JavaScript and Python gained save lookup using SHA-256 and byte length. Operation metadata was written to SQLite before saving, then the JavaScript coordinator was stopped immediately before or after commit and recovery verified from another process. A committed operation returned its original save revision. An operation without a record stayed unconfirmed even when another coordinator later saved identical bytes. The TypeScript build, focused tests and cross-language lookup examples, and JavaScript process example ran. Real DAWs and general-file recovery were unverified. Next was changing grant scope in the native test in `sdk/cpp/tests/tools_project_sync_vst3.cpp`. Formal SDK release remained on hold. [Diagrams and instructions](../../../../examples/sdk/daw-extensions/README.md#recover-a-save-after-the-manager-stops)

<a id="javascriptとpythonで同じsqliteの保存記録を照合"></a>
## Verify the same SQLite save receipts in JavaScript and Python

From develop cc5d0a7d, separate JavaScript and Python processes open the same SQLite file in turn. They save the same score with different operation IDs and verify one another’s stored revision. Repeating the same operation keeps store revision 2. Real DAWs and general-file save recovery were unverified. Next was persisting operation identity before saving in `examples/sdk/daw-extensions/shared-session-processes.mjs` and checking whether the receipt can be queried if the coordinator stops before delivering a reply. Formal SDK release remained on hold. [Diagrams and instructions](../../../../examples/sdk/daw-extensions/README.md#read-receipts-across-javascript-and-python)

<a id="保存応答を失ってもsqliteの操作記録から確定を確認"></a>
## Confirm a save from SQLite receipts after losing the reply

From develop 1dc96a70, JavaScript and Python SQLite adapters commit checkpoints and save receipts together. The JavaScript example dropped the reply and confirmed the original write in one lookup without resending. It recovered that operation’s revision even after another coordinator saved later. Both languages verified mismatched operation IDs and atomic rollback when receipt creation fails. The TypeScript build, 83 JavaScript and 72 Python tests and four-language reference checks passed. Real DAWs and general files were unverified. Next was reading the same SQLite save receipts across JavaScript and Python. Formal SDK release remained on hold. [Diagrams and instructions](../../../../examples/sdk/daw-extensions/README.md#confirm-a-save-when-the-reply-is-lost)

<a id="管理役が同じ保存先を使うときの上書き競合を検証"></a>
## Verify overwrite contention when coordinators share a save destination

From develop 5f856bc8, a test rejects an older coordinator’s overwrite after another saves first to SQLite. It detected conflict even after the other process restored the original bytes because the storage revision had advanced. The edited revision 3 and the newer stored content and revision were preserved. The JavaScript process example and both languages’ shared-session examples ran. Real DAWs and conditional saves to general files were unverified. Next was losing the reply immediately after commit and checking the save before retry. Formal SDK release remained on hold. [Diagrams and instructions](../../../../examples/sdk/daw-extensions/README.md#detect-a-save-conflict-between-managers)

<a id="管理役の再起動後に保存済みスコアから復帰"></a>
## Recover a saved score after restarting the coordinator

From develop 452f9f8e, the JavaScript example ran in separate coordinator processes. It restored the SQLite revision-2 score byte for byte, and the unsaved revision-3 edit did not appear. The old subscription ID was rejected; a new subscription began at revision 1. SQLite’s revision was unchanged across recovery. The JavaScript process example and both languages’ shared-session examples passed. Real DAWs were unverified. Next was contention when another coordinator saves first to the same SQLite store. Formal SDK release remained on hold. [Diagrams and instructions](../../../../examples/sdk/daw-extensions/README.md#reopen-a-saved-score-after-restarting-the-manager)

<a id="daw拡張機能の共有セッションを独立プロセスで検証"></a>
## Verify a DAW extension shared session in separate processes

From develop 0a728950, the JavaScript reference example separates editor and effect processes. After a title edit, the effect reread only section times at the latest revision. It rejected another process’s subscription ID, unauthorized edits and an old delayed view. Reopening the in-memory session required a new subscription. The JavaScript process test and existing examples in both languages ran. Next was restarting the coordinator in a separate process and recovering from the saved SQLite score. Real DAWs and formal release remained pending. [Diagrams and instructions](../../../../examples/sdk/daw-extensions/README.md#connect-independent-participants)

<a id="取消応答を失っても状態照会で受付を復元"></a>
## Recover cancellation acceptance by status lookup after a lost reply

From develop eb613209, the TypeScript/JavaScript and Python SDK return the cancellation acceptance recorded by the provider. Authenticated local HTTP in JavaScript and a local Python adapter reproduced a lost reply immediately after SQLite persistence. A lookup after reconnect showed acceptance without resending generation or cancellation or changing the store revision. The TypeScript build, 9 JavaScript and 5 Python Generation Exchange tests and three connection examples per language ran. Live services, real DAWs and distributed storage were unverified. Next was separating the participants in `examples/sdk/daw-extensions/shared-session.mjs` into independent processes. Formal SDK release remained on hold. [Diagrams and instructions](../../../../examples/sdk/daw-extensions/README.md#recover-after-losing-the-cancellation-reply)

<a id="復帰した生成ジョブの状態照会と取消を認証付きhttpで検証"></a>
## Verify status and cancellation of a recovered job over authenticated HTTP

From develop 6a906c54, the JavaScript reference provider handles status and cancellation. It rejected calls without cancellation permission, outside scope or by a different user. Revocation just before the SQLite write preserved the revision. Valid cancellation recorded acceptance and lookup returned `cancelled` only after processing confirmed it. Restart examples and Generation Exchange tests ran in both languages. Live services, real DAWs and distributed storage were unverified. Next was recovering the acceptance from a status lookup after losing the reply following SQLite persistence and reauthorizing. Formal SDK release remained on hold. [Diagrams and instructions](../../../../examples/sdk/daw-extensions/README.md#check-and-cancel-the-recovered-job)

<a id="認証付きhttpで再起動後の生成ジョブに復帰"></a>
## Recover a generation job after restart over authenticated HTTP

From develop 31a2f7cf, the provider SDKs for TypeScript/JavaScript and Python gained a callback to verify recovery authorization. The TypeScript build, 9 JavaScript and 5 Python Generation Exchange tests, and both restart examples passed. Local JavaScript HTTP recovered the same job with fresh authorization and rejected expiry, revocation during lookup, a different provider, song scope or user, and changed request bytes. Recovery neither resent the request nor changed the SQLite revision. Live authentication and real DAWs were unverified. Next was adding authenticated status lookup and cancellation to `examples/sdk/daw-extensions/generation-ai-restart.mjs` and verifying that cancellation is not saved after revocation. Formal SDK release remained on hold. [Diagrams and instructions](../../../../examples/sdk/daw-extensions/README.md#authenticated-recovery-over-http)

<a id="クライアント再起動後も生成依頼を再送せずに復帰"></a>
## Recover generation requests after a client restart without resending

From develop 55969c55, the SDK saves request identity before submission and queries an existing job using fresh authorization and the original bytes. TypeScript/JavaScript and Python examples launch separate client processes and recover the same job after a lost acceptance reply, with no second send or save update. Recovery with a different authenticated principal or bytes and duplicate transmission of a saved request were rejected. Next was checking revocation and reauthorization on an authenticated transport. Formal SDK release remained on hold. [Diagram and instructions](../../../../examples/sdk/daw-extensions/README.md#resume-after-a-client-process-restart)

<a id="apiリファレンスの一覧を表に統一"></a>
## Use tables throughout the API reference indexes

From develop 32f69639, the category, A–Z and subject API pages for TypeScript, JavaScript, Python, C++ and Rust use tables listing API name, when to use it and what it provides. Public members and declaration indexes also use tables. Four-language editions were regenerated and GFM descriptions in category and A–Z pages matched. The Japanese Lite category was rendered at desktop and mobile widths. This milestone updated documentation and generation. SDK work continued with AI connection recovery after restart. [API reference](../../../../sdk/reference/README.md)

<a id="受理応答を失った生成依頼を再送せずに復帰"></a>
## Recover a generation request after losing its acceptance reply without resending

From develop 7dd51505, TypeScript/JavaScript and Python can query a saved Submission read-only. The SQLite reference provider dropped the reply after accepting the request and the client reconnected to the same job. Changed Submit contents, another requester or a reply for another message were rejected. Recovery issued no second Submit and did not update the save destination. Next was restoring the link between authorization and request after a client restart. Live services and DAWs were unverified. Formal SDK release remained on hold. [Recovery diagram and procedure](../../../../examples/sdk/daw-extensions/README.md#exercise-generation-exchange-with-a-local-provider)

<a id="sdkのai接続管理をgeneration-exchange-11へ接続"></a>
## Connect SDK AI management to Generation Exchange 1.1

From develop c30c1448, TypeScript/JavaScript and Python gained a fixed-Submit adapter. A SQLite reference provider used actual messages to check mismatches with approved bytes, rejection of different reply IDs or requesters, prevention of resubmission after reconnect and separate rejected, accepted and confirmed cancellation states. Live authentication, network transport, real DAWs and coordinator restarts were unverified. Next was recovering the same job when its acceptance reply was lost. Formal SDK release remained on hold. [Message flow and reproduction](../../../../examples/sdk/daw-extensions/README.md#exercise-generation-exchange-with-a-local-provider)

<a id="overviewのai接続図とsdkの共通接続管理"></a>
## Link AI connection diagrams from the Overview and share SDK connection management

From develop 6788d9a5, the Overview links to four-language connection diagrams, and TypeScript/JavaScript and Python gained an in-process connection manager. A mock provider exercised out-of-scope sends, other callers, replies after disconnect, duplicate sends, lookups of the same job after reconnect and pending versus confirmed cancellation. Next was wiring the reference adapter to existing Generation Exchange messages. Provider authentication, real DAW connections and recovery after restart were unverified. Formal SDK release remained on hold. [Diagram](../../../OVERVIEW.md#generation) · [Reference example](../../../../examples/sdk/daw-extensions/README.md#connect-to-a-mock-ai-provider)

<a id="ai接続切断を共通仕様として草案化"></a>
## Draft a common AI connection and disconnection contract

From develop 3d466939, an illustrated draft covers AI connections for DAWs and extensions, send permissions, candidate adoption, disconnection, cancellation and reconnecting to an existing job. Diagrams and navigation were checked in four languages. SDK changes and live service connections were outside this milestone. Next was reproducing revocation, discarding delayed replies, checking cancellation and reconnecting to the same job with a mock provider. [AI connection and disconnection draft](../spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md)

<a id="overviewの全体図にostf非対応dawでの利用経路を追加"></a>
## Add the path for DAWs without OSTF support to the Overview

From develop 95535fa3, the Overview and diagrams in four languages show external Core or OSTFP flowing through a compatible plug-in to audio output in the DAW. They describe the coordinator for multiple participants and the compatible host that commits OSTF Tools changes. Five overview diagrams were rendered in a browser to check text fit and navigation. This milestone updated documentation. The cross-product reference test remained in progress. [OSTF Overview](../../../OVERVIEW.md#daw-extensions)

<a id="ostf非対応dawで使うプラグインの動作を図解"></a>
## Illustrate plug-in use in DAWs without OSTF support

From develop 145ac026, diagrams show singing from external OSTF, revision notices and Undo in shared sessions, and save destination conflicts. Twelve diagrams in Japanese, English, Spanish and Simplified Chinese were rendered in a browser and checked for text overflow and overlap. The draft, Overview and Tools guide link to the illustrations. This milestone updated documentation. Cross-product communication and conditional overwrite of general files remained open. [Illustrated guide](../../../guides/en/external-ostf.md)

<a id="ostf非対応daw向けの共有セッションをsdkに実装"></a>
## Implement shared sessions in the SDK for DAWs without OSTF support

From develop b6f74bd2, TypeScript/JavaScript and Python gained a shared-session coordinator. With a Core score, both languages verified permission-scoped reads, rejection of stale and duplicate proposals, commit, Undo and Redo, SQLite contention across connections and standalone .ostf Save As. Sequence diagrams, public API index, reference and example were updated. Real DAWs, cross-product communication and conditional overwrite of general files were unverified. Next was separating the reference session into processes and binding subscriptions to connections to verify revocation and reconnect. Formal SDK release remained on hold. [Diagrams and reproduction](../../../../examples/sdk/daw-extensions/README.md#manage-an-external-session)

The TypeScript build, 14 existing Tools tests, 12 Python Tools tests, read and sync reference example, public API index regeneration and comparison, and spec and example link checks passed.

<a id="ostf非対応dawでのファイル保存とプラグイン間共有を策定"></a>
## Define file saving and plug-in sharing for DAWs without OSTF support

From develop 7009b07f, the draft describes independent import, file exchange and shared sessions, explicit participation with a coordinator, editing and Undo, save contention and preservation of referenced assets. Four-language navigation and progress JSON were checked. SDK, transport and external-save implementations were unverified. Next was reproducing a save conflict with two reference clients and the coordinator using the draft’s conformance tests. [Shared-session draft](../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md#external-session)

<a id="daw拡張機能の読み取り同期プロファイルを具体化"></a>
## Define the DAW extension read and sync profile

From `develop` at `02997877`, the draft defined revision 1 request, grant, read and end operations, Source Tick time ranges, partial views and revocation. TypeScript SDK 0.12.0-dev.0 built successfully. Running `node examples/sdk/daw-extensions/read-sync.mjs` verified separate file import, independent retrieval of lyrics and sections, commit and Undo, stale-reply discard, revocation, reconnect and a valid empty view. The existing Tools sync example also passed.

Actual singing and audio processing, VST3 and M4L transports and writes back to a host were unverified. Next was inspecting the read contract in `sdk/cpp/include/ostf/tools_project_sync_vst3_draft.hpp` and reproducing scope, stale-reply and revocation cases in a separate native reference client. [Diagrams and instructions](../../../../examples/sdk/daw-extensions/README.md)

<a id="daw拡張機能のostf相互運用を草案化"></a>
## Draft OSTF interoperability for DAW extensions

From `develop` at `a5d84237`, the draft defined file import, host reads, synchronization and edit proposals. It covers singing instruments, effects and M4L, including read permission, playback state changes and host commit and Undo. Four-language navigation, relative links between draft and guide, and STATUS.json syntax were checked. SDK changes and runtime checks of new connections were outside this milestone. Next was checking the instrument and effect read and sync behavior in the same project using the conformance matrix.

[DAW extension interoperability draft](../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md)

<a id="ostf-toolsの仕組みを5枚の図で解説"></a>
## Explain OSTF Tools in five diagrams

Illustrated discovery and negotiation, commit, synchronization, VST3 transport, and persistence in four languages.

[How OSTF Tools works](../../../OVERVIEW.md#tools)

<a id="ostf-toolsの同期クライアントをsdkに実装"></a>
## OSTF Tools Sync Client to SDK

TypeScript and Python’s Tool side have added re-acquisition based on the latest modifications, old responses destroyed, and cut-out view disabled. We performed the same harmony editing and Undo in both languages and verified that the old responses or other subscription responses were not included in the display view. The actual VST3 also confirmed re-connection with the rejection of the old response, repeated notifications, and read permits. Official release is reserved.

[Synchronization of the tool side.](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#using-the-sdk-in-the-tool)

<a id="ostf-toolsの同期ホストをsdkに実装"></a>
## OSTF Tools Sync Hosts to SDK

Added subscription, modification notifications and snapshots with reading range to TypeScript and Python. Even when we edited the harmony, the internal harmony was updated while keeping the note side choice, and Undo confirmed that it would come as a new modification in both languages. Official release is reserved. We opened the same VST3 in Windows for two instances, and verified that both the views are updated in Editing and Undo. Confirmation in independent DAW remains.

[The project is synchronized.](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md)

<a id="開いているostf-toolsのプロジェクト同期を策定"></a>
## Open OSTF Tools Project Sync.

We added the specification to notify all the Tools that are subscribed, regardless of the screen display range, of the same project changes. Each tool automatically updates the permitted background data, and the old suggestions are not confirmed. SDK subscription processing and connection to VST3 is not implemented.

[The project is synchronized.](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md)

<a id="第三者daw向けの受け入れ手順を公開"></a>
## Publication of third-party acceptance procedures for DAW.

Connecting external hosts to the common test of the real VST3 so that they can match the DAW storage, re-read and Undo. I connected the reference host to the external entrance and checked the test device. Third party DAW's conformity results are obtained by conducting the same test on the DAW adapter.

[Third party DAW exam procedure.](../examples/sdk/tools-editing/README.md#run-a-third-party-host-adapter)

<a id="実vst3の共通提案とsqliteのundoを検証"></a>
## Real VST3 common suggestions and SQLite's Undo check

Anonymous Windows VST3 received three operations proposals in common IID and compared them with single Core and OSTFP. The Python reference host re-connected SQLite and confirmed the rejection of old modifications, original consistency after Undo and the maintenance of separate projects. Third-party DAW remains a work to verify the same test input for real editing and connecting to the Undo.

[The real VST3 exam procedure.](../examples/sdk/tools-editing/README.md#run-the-windows-vst3-comparison)

<a id="共通のostf-toolで2つの参照ホストを照合"></a>
## Combining two reference hosts with a common OSTF Tool

The same test tool was connected to the JavaScript and Python reference host and compared editing, re-read and Undo with single scores and OSTFP. The following is to verify the real plugin transfer of the common proposal and the independent DAW’s storage and connection to the Undo.

[2 Hosts recovery procedure.](../examples/sdk/tools-editing/README.md)

<a id="ostf-tools編集プロファイルを策定"></a>
## Create the OSTF Tools editing profile.

Two DAWs defined a common contract for the note operation of the same Tool and the audio level addition to confirm, save and re-download. Next, connect the common path to the reference host and compare the results of 2 hosts using the same tool and input.

[Edit the profile.](../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)

<a id="フリーズと解除の保存仕様"></a>
## Freeze and discharge.

Production Session defines the freezing state, render reference, exchange, deactivation and failure treatment to maintain the original track. Structural testing is done in JSON scheme pieces. The SDK implementation and real sound travel test is the next project.

[Freeze is specific.](../spec/6.0/TRACK_FREEZE_DRAFT.md)

<a id="json構造図を4言語化し形式一覧と照合"></a>
## Localize JSON diagrams in four languages and audit format coverage

Generated full parameter diagrams in English, Japanese, Spanish and Simplified Chinese. The index covers 19 specification families and seven fixed JSON entry points. The previous 57 schemas are joined by 13 development drafts and a diagram of OSTF Tools runtime messages.

Confirmed the same row numbers and reference targets in all four languages. SDK execution tests were outside this documentation change. Update the translated descriptions and diagrams alongside future schema changes.

[Open the full JSON diagrams](../../../OVERVIEW.md#schema-trees)

<a id="全jsonパラメーターを仕様書の画像として図示"></a>
## Draw all JSON parameters as static specification images

The diagrams put the full hierarchy, schema descriptions and numbered references in static images. The illustrated index links each format and the cross-file map.

[Static JSON diagrams](../../../images/schema-diagrams/README.md)

<a id="全jsonパラメーターの参照ツリーを生成"></a>
## Generate linked JSON trees from the schemas

The generator builds navigable field trees for the current edition. The optional offline bundle adds every schema pinned in the 5.4 baseline.

[JSON parameter trees](../../../OVERVIEW.md#schema-trees)

<a id="midi楽譜の変換とプラグイン状態を図解"></a>
## Diagram MIDI, notation exchange and plug-in state

Six illustrations cover MIDI 2.0, expression, DAWproject, MusicXML, notation marks and plug-in state. The proposed notation adapter preserves printed marks and reports derived playback decisions.

[Conversion and playback design](../../../guides/en/score.md#format-exchange)

<a id="歌唱データと歌唱ソフトへの受け渡しを図解"></a>
## Illustrate vocal data and singing editor exchange

Three figures describe the vocal timeline, expression controls and proposed exchange with Synthesizer V and VOCALOID. Native project conversion and editor round trips remain unverified.

[DAW](../../../guides/en/score.md#vocal-arrangement)

<a id="曲とdawの保存項目を図示"></a>
## Show the JSON behind the song and project

The diagram uses a real demo to distinguish score ticks, clip-relative notes, source audio frames and the ZIP asset binding. It also shows runtime transport and the saved fields for repeated sections, takes and automation.

[DAW](../../../OVERVIEW.md#song-storage)

<a id="トラックからミキサーへの接続を図示"></a>
## Follow track data into the mixer

Four languages now show the links between track, MIDI messages, vocal data, instrument devices, recording inputs, channel controls and bus routes. The example project shows a direct output and a send from the same channel.

[DAW](../../../OVERVIEW.md#track-connections)

<a id="2つのチャンネルから同じバスへ送る"></a>
## Send two channels to one bus

The melody and recording each have a send to the parallel bus. Use a unique send ID throughout the mixer, even for disabled sends. If a later send repeats an ID, the routing report points to that entry with duplicate-send-id.

[two-sends.ostfp](../../../../examples/sdk/mixer-sends/two-sends.ostfp)

<a id="歌唱レーンとサーバーでの呼び出しを図示"></a>
## Show vocal lanes and native server requests

The overview shows melody, backing vocals, displayed words and pronunciation beside the stored fields. A C++ request opens an OSTFP package and a Rust request opens a Core score. Both illustrate returning the title and track names to the browser.

[DAW tracks](../../../OVERVIEW.md#daw-tracks) · [Server request path](../../../OVERVIEW.md#choose-sdk)

<a id="dawのトラックとマスターの保存先"></a>
## Where DAW tracks and the master are saved

The illustrated overview now follows five DAW lanes into Lite, Core and Production Session. The production example routes both the melody and recording to its master. The score-only package has no production document. On Windows the headless C++ and Rust examples both read the same title and lead track. The application supplies the web interface.

The two diagrams were rendered in all four languages. The original Core clock implementation passed all five CI jobs on Windows, Linux and macOS.

[DAW](../../../OVERVIEW.md#daw-tracks) · [SDK](../../../OVERVIEW.md#choose-sdk) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46472468393)

<a id="スコアに保存したテンポでオーディオの境界を求める"></a>
## Match an audio boundary to the tempo saved in the score

On Windows the C++ and Rust examples each passed 65 checks against fractions calculated from the original decimals, including invalid inputs. All 54 checks for identifying a supplied recording also passed after the C++ examples began sharing their file reader.

`develop` · `e4a6a75c3bdd380332c337fc57b7b6444ac57fe6` · [selection_frames.cpp](../../../../examples/sdk/selection_frames.cpp) · [check_native_sample_frames.py](../../../../tools/check_native_sample_frames.py)

<a id="オーディオの選択境界で端数フレームを保持する"></a>
## Keep fractional frames at an audio selection boundary

Rust read the original decimal tempos and measured 441/10 frames for one source tick and 63504/1 for two beats at 44100 Hz. The Windows library suite passed 22 tests and skipped ten external-fixture tests. The executable matched 112 C++ reference vectors and 72 independently calculated rational durations.

The five CI jobs for the Lite filename amendment passed on Windows, Linux and macOS. [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46464967447)

`sdk/rust/src/score_frames.rs` · [selection_time.rs](../../../../sdk/rust/examples/selection_time.rs)

The C++ overview stores BPM as a double. Its frame fraction is exact for that stored value. At 480 PPQ and 44100 Hz, one tick at 120.1 BPM gives 64651283713228800/1408547695956241 through the C++ overview and 55125/1201 through the Rust source-byte query. At 120 BPM both give 735/16.

<a id="liteの曲を-ostfl-で保存する"></a>
## Save a Lite song as .ostfl

The 6.0 develop branch uses `.ostfl` for new Lite songs. Files from the 5.4 examples (`.ostfl.json`) still open. The extension changes the filename only.

Both SDKs expanded five renamed examples and the original 5.4 example to the same song content. A Python CLI round trip preserved that content for all six. All five renamed files retained their original SHA-256.

[D6-112](../spec/6.0/SPECIFICATION.md#lite-filename) · [practice.ostfl](../../../../examples/sdk/practice.ostfl)

<a id="rustで選択区間の秒数を読む"></a>
## Time a selection in the Rust preview

The Rust preview measured 1.44 seconds across two beats at 62.5 and 125 BPM. The Windows library suite passed 20 tests and skipped ten that require external fixtures.

`sdk/rust/examples/selection_time.rs` · `examples/sdk/decimal-clocks.candidate.ostf`

<a id="3拍子の2小節を試す"></a>
## Try a two-bar song in 3/4

Both installed SDKs expanded the illustrated 3/4 practice chart and recovered the same musical values. The Python CLI report matched the actual input and output bytes. Nine additional checks in each binding covered duplicate input keys, rounded numbers, edited IDs, timing beyond a section, and the distinction between song and lyric language.

`develop` · `cd759baa2ef54e38246f9b3a2e241b51262030c1` · [practice.ostfl.json](../../../../examples/sdk/practice.ostfl) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46456710895)

<a id="曲を切り替えても変換元を特定する"></a>
## Keep the source URI when the musician switches songs

A JavaScript regression covers five public conversion operations and a rejected package export. A mutable host selection and inherited getters supplied both locations. After switching to a second file, every report kept the original selection and the unchanged score member path.

`develop` · `a7fa0b1357a765890fa2a7adc82e9144454a4bf3` · [Core → Lite](../../../guides/en/score.md#lite-projection)

<a id="開いたファイルから書き出し操作を選ぶ"></a>
## Choose an export by its input file

Each binding now declares separate bounded conversion offers for a standalone score and a score-only project. Both affected profile tests passed in each language. The previously timed-out CLI suite passed when repeated with the same installed packages. A separate JavaScript check found that changing the selected file while an export was pending could put the new URI beside the old score fingerprint. The next change will capture the locations at invocation.

`develop` · `b536d10f874b7bba55a964ae67b3ff1cef4998c7` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46454156801)

<a id="スコアだけのプロジェクトから4つのコードを渡す"></a>
## Export four chords from a score-only project

The JavaScript and Python bindings exported the four chords from a score stored under music/rehearsal.ostf, with a loss entry for each authorized omission. Tests rejected an unapproved language list, a different project ID and an extra companion. Each binding uses its own emitted bytes for the output fingerprint. The TypeScript declaration now exposes the completed report to consumers using strict type checking.

`develop` · `2729f05d02fe1c08832d94bfa01b1fd300c4d8b7` · [rehearsal.ostfp](../../../../examples/sdk/lite-projection/rehearsal.ostfp) · [TypeScript](../../../../examples/sdk/lite-projection/list-omissions.mts)

<a id="liteに書き出せないときに元の曲を残す"></a>
## Keep the original song when a Lite export is refused

With only subtitle authorized, the earlier SDKs returned the languages pointer without a rejection report. The development SDKs now preserve the input artifact identity, requested policy and remaining loss in a rejected report. JavaScript passed three focused conversion regressions and Python passed the corresponding three. The four manuals use the existing diagram of this same chord progression. Next extend the same explicit projection to an otherwise dispensable score-only package, retaining the package identity and the exact score member path.

On Windows the installed npm package and wheel returned the same rejection report. The example score and report passed their respective schemas. In a score-only project both strict readers identified the archive and located subtitle and languages in its nested score member.

`develop` · `50329c68d0b4109ec9e783446480d2a85db77d4f` · [Core → Lite](../../../guides/en/score.md#lite-projection) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46446500277)

<a id="候補版の回帰試験でインストール先のvalidatorを使う"></a>
## Use the installed Validator throughout candidate verification

The mixed-depth example and the exchange of audit records passed all five CI jobs at d15fae7c. The new candidate test at 9b6edad0 attempted to launch the source-tree Validator during the isolated package check. The Linux runner had no source build. The corrected test launches the Validator from the same npm installation for both graph and audit checks.

The complete local Windows package check passed with the corrected test. The owner selected develop-only for this execution. Work proceeds on the branch; publication is deferred.

For the next Lite milestone, a standalone score containing both subtitle and languages reproduced a missing rejection report. The requested omission covered only the subtitle. The SDK returned the languages pointer but no report identifying the source. The next check will assert the exact input identity, requested policy, refusal reason and absence of a Lite output.

`develop` · `9b6edad0e4ed9ebae31e96e31db6348b0e4b2523` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46442330128) · [SDK 0.11.0](releases/SDK-0.11.0.md)

<a id="rmsで小さな差を保持し候補版の配布範囲を確定"></a>
## Preserve quiet errors in RMS and freeze the SDK candidate

At d15fae7c the RMS of 33 full-scale differences followed by 34 one-step differences rounded down to 1.4036199695327995. Reversing the sample pairs gave a different verdict at a tolerance of 1.4036199695328. Both corrected SDKs returned 1.4036199695328022 in both orders, matching the independent integer and Decimal calculation. The installed test selection now includes the complete observation regression.

Verify SDK 0.11.0 as a candidate against the clean source commit. Compare installed package identities, capability declarations, both PCM examples and both audit directions on the three CI systems. Inspect the release source ZIP and its checksums. The next development milestone will use a remaining documented operation after the candidate contents are pinned.

`develop` · `d15fae7cbd2784ecee85140c40f5e756a5c8617b` · [SDK 0.11.0](releases/SDK-0.11.0.md) · [JSON](../../../../sdk/fixtures/pcm-depth-comparison.json)

<a id="チャンネル数が違う録音の監査記録をsdk間で交換"></a>
## Exchange a channel-mismatch audit between SDKs

The installed Windows JavaScript and Python SDKs each produced an audit for a synthetic project with a 24-bit stereo take and a 16-bit mono reference. Each Validator checked the other SDK’s saved record, including the project pin and both recordings, and rejected six invalid input cases. No peak or RMS value was produced. The four illustrated guides now show the two frames and why a channel comparison stops.

CI for dedc7a76 caught three generated API pages pointing to the older test instead of the new runnable example. Regenerated the pages and their language editions. Next verify the clean distribution jobs and freeze the candidate with the existing recording-comparison scope.

`develop` · `dedc7a76b634dabfc701859163acb0b722b08ff0` · [PCM](../../../guides/en/audio.md#pcm-depth) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46440432406)
