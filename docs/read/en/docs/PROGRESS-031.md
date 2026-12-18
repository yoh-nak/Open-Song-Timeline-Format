<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-031.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-031.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-031.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-031.md)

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

[All entries](PROGRESS.md) · 3001–3100

<a id="clapサイドチェインのコールバックを3つのレートで計測"></a>
## Measure the CLAP sidechain callback at three rates

The WASAPI reference host routed the stereo program and mono detector separately. Across Release builds at 44.1, 48 and 96 kHz and a Debug build at 48 kHz, all 3,900 blocks matched the C ABI reference PCM and the detector input was preserved. The maximum processing time was 2.389 ms in the continuous 3,000-block run at 48 kHz. No block-duration overrun or process I/O was observed. The Debug CRT recorded zero allocations and frees during processing and detected six of each in the control. The Windows distribution workflow now includes a device-free check.

<a id="独立dawでサイドチェインの保存再生undoを検証"></a>
## Verify sidechain save, playback and Undo in an independent DAW

An independent Windows x64 DAW loaded the existing stereo program and mono detector. The detector fed the CLAP compressor with its main output disconnected. All 3,000 frames at 48 kHz matched the reference before saving, after reopening and after undoing a route removal. With the route disconnected, the export matched the dry program. The saved plug-in state hash matched the reference. The new WASAPI process playback check also matched both channels exactly. Windows Performance Recorder rejected the system trace start, leaving thread waits unmeasured.

<a id="clapコールバックの時間メモリー確保ioを実測"></a>
## Measure timing, allocation and I/O in the CLAP callback

A 48 kHz Windows endpoint hosted the fixed CLAP graph. Three 300-block client runs at 44.1, 48 and 96 kHz and a continuous 3,000-block run at 48 kHz matched the reference PCM. No callback exceeded its observed block duration. The longest callback was 3.7654 ms in the 3,000-block run, with one separate host queue-budget overrun. The shared Debug CRT observed no allocations or frees in 300 callbacks at 48 kHz, and counted 15 of each in the activation and deactivation control. Windows process I/O counters observed no activity during the callback windows. Individual thread waits and other allocators remain unmeasured.

<a id="独立dawでゲイン平均化フィルターディレイを照合"></a>
## Verify gain, averaging filter and delay in an independent DAW

The fixed Portable DSP graph is now a CLAP reference example. Block splitting and reset passed at 44.1 and 48 kHz. The independent CLAP validator passed 18 cases and skipped 26. In an independent Windows x64 DAW, all 96,000 frames of the 48 kHz stereo impulse export matched the expected waveform. Native save and reopen produced identical output. The aligned WASAPI process capture matched the same waveform. Callback duration, memory allocation and blocking I/O remain unmeasured.

<a id="独立dawでportable-dspのclapゲインを保存再読込"></a>
## Save and reopen Portable DSP CLAP gain in an independent DAW

An isolated Transit profile discovered the CLAP gain and saved a gain setting of 0.5. Playback advanced on its silent backend. Both 48 kHz stereo Float32 exports, before saving and after reopening, matched half the control amplitude across all 96,000 frames. With a hardware device open through WASAPI, the aligned process capture also matched exactly across 96,000 frames on both channels. Analog output and callback timing, memory and I/O remain unmeasured.

<a id="同一のdawprojectを2つの独立dawで保存再読込書き出し"></a>
## Save, reopen and export the same DAWproject in two independent DAWs

Two independent Windows x64 DAWs placed the same DAWproject clip at frames 12,000–42,000 and verified moving it, Undo, native save and reopening. With the session and export both set to 48 kHz, the Float32 output matched the expected −3 dB waveform within 1.12×10⁻⁸ maximum absolute error, with silence outside the clip. Export from 44.1 kHz to 48 kHz exceeded the tolerance. The distribution workflow now tests track references and WAV preservation. All 15 local tests passed.

<a id="同じdawprojectを別のdawで取り込めるトラック構造に変更"></a>
## Export a track layout readable by another DAW

Transit v0.7.6 reported an omitted audio clip when opening the earlier layout. A new export with the track reference on the parent Lanes node imported the same WAV at frames 12,000 to 42,000. The native session was saved, the clip moved to the beginning, Undo restored it, and the native project reopened. Its saved Float32 source matched the original PCM values exactly after conversion. Both channels of the stereo render matched the expected waveform at −3 dB with a maximum absolute error of 1.12×10⁻⁸ and zero outside the clip. Both layouts passed the upstream schema and browser checks.

<a id="独立dawのfloat32書き出しを配線ゲイン込みで照合"></a>
## Check an independent DAW's Float32 render with its route gain

With the session and export both at 48 kHz, the master and separate track PCM16 exports differed from the source WAV. The Float32 master matched the original waveform at the declared −3 dB with no shift and a maximum absolute error of 1.12×10⁻⁸. The intervals before and after the clip were exactly silent. The checker accepted −3 dB and reported a mismatch at frame 12,005 when given 0 dB. The existing exact PCM16 check and all eight unit tests passed.

<a id="dawprojectの直接取込で配置とundoを照合する試験を追加"></a>
## Add a placement and Undo check for direct DAWproject import

On Windows x64, Fender Studio Pro 8.0.0.110141 opened the DAWproject archive directly and extracted the WAV with the same hash. Saved events confirmed the imported placement, the move to the beginning and the Undo restoration. The saved session reopened. Its mono 48 kHz PCM16 mixdown differed from the source waveform, with the first difference at frame 1 in the leading silence. The checker accepted the placement receipt and reported the PCM mismatch. Six unit tests and the existing WAV-only path passed.

<a id="保持済みwavを独立dawのネイティブバンドルに保存"></a>
## Save the retained WAV in an independent DAW's native bundle

The verified retained WAV was placed on an LMMS sample track. The host bundle embedded the WAV and referenced it by a relative path. Reopening in a new process and moving the bundle folder both reproduced the same stereo PCM at 48 kHz exactly. The output was silent outside frames 12,000 to 42,000. Compared with the original WAV at the target position, the maximum difference was 355 PCM16 units. In the interior comparison window, a one-frame shift reduced the maximum difference to one unit. Sample-exact placement, direct DAWproject import and host Undo remain unverified.

<a id="独立dawのプロジェクトで保存した音色を再現"></a>
## Recall a saved preset in an independent DAW project

On Windows x64, LMMS 1.3.0-alpha.2 saved a native project with bank 3 and preset 42 resolved from the Visit and an authored A4 test note. Reopening in a new process reproduced all 192,000 frames of stereo 48 kHz PCM16 exactly. The control with source bank 5 and program 17 was silent. An explicit relink to the copied asset reproduced the same PCM. The native save retained an absolute path and the host refused the relative-reference trial. Direct OSTFP import, host Undo and real-time behavior remain unverified. [Acceptance procedure](SDK_ADOPTION.md#map-the-same-program-to-an-external-instrument-preset)

<a id="保存した音色の対応表を別プロセスで再読込"></a>
## Reopen the saved patch map in a separate process

A separate reference process reopened the map, OSTFP and external SoundFont, selected the same preset at the Visit and reproduced the exact Float32 PCM. It rejected changed maps, materials and archives, a missing asset and an invalid Bank number. Refusals left the requested output directory uncreated. [Reproduction steps](SDK_ADOPTION.md#map-the-same-program-to-an-external-instrument-preset)

<a id="保存されたbankprogramを外部音源の別の音色に対応付ける"></a>
## Map a saved Bank and Program to another preset in the receiving instrument

Two receivers used the same Visit with bank 0:5 and program 17. One recalled its CLAP state and the other selected bank 3 and preset 42 in an authorized external SoundFont. After the asset ID and hash were verified, FluidSynth played and released the note. It refused the source numbers when passed directly. The map, asset, score and PCM identities were saved and rechecked from JavaScript. [Test procedure](SDK_ADOPTION.md#map-the-same-program-to-an-external-instrument-preset)

<a id="project-syncの読み直し中に不正な応答を診断"></a>
## Diagnose malformed replies during a Project Sync refresh

The JavaScript and Python Project Sync clients now diagnose malformed replies during a pending read and keep the request intact. They still ignore replies for other subscriptions, older revisions, and completed reads or disconnected clients. The previous npm package and wheel reproduced runtime exceptions. The rebuilt packages accepted the revision 2 refresh and revision 3 Undo in the same reference examples. [The API Reference](../sdk/API_REFERENCE.md#read-after-a-project-sync-notice)

<a id="受け側のプロジェクト試験用に照合済みのwavと配置を用意"></a>
## Stage checked WAVs and placement for receiver project testing

After checking the embedded DAWproject WAV, the staging command emits the original 48 kHz WAV, a separate silent WAV for the export extent and placement information. The existing fixture reproduced the 30,000-frame clip and target range, and the browser control still passed. Portable Audacity showed prompts for file association and plugin scanning. After restarting, the command pipe stayed unavailable within the timeout. No Audacity save or reopen was observed. [Reproduction steps](SDK_ADOPTION.md#check-the-receiving-applications-placement-and-undo)

<a id="独立プレーヤーのwasapi出力を別プロセスで照合"></a>
## Check standalone WASAPI playback from a separate process

On Windows, we captured FluidSynth 2.6.3 WASAPI output by process as 48 kHz Float32 PCM. We verified the external SoundFont hash and performance data, then checked note timing and release. With pressure, the left peak was about 50.4% of the control and the right peak matched. Neither capture recorded a packet discontinuity or timestamp error. [Reproduction steps](SDK_ADOPTION.md#open-a-project-with-authorized-external-bytes)

<a id="独立プレーヤーで外部soundfontとmpeを再生"></a>
## Play an external SoundFont and MPE in an independent player

The OSTFP performance was passed to a separate FluidSynth process as a Standard MIDI File. The required external SoundFont was verified first. The PCM confirmed onset, release and pressure on one channel. The test ran in fast rendering and through the file driver with 128- and 512-frame periods. Device output and DAW callbacks remain unverified. [Reproduction steps](SDK_ADOPTION.md#open-a-project-with-authorized-external-bytes)

<a id="配布sdkから外部プリセットの引き継ぎを確認"></a>
## Check external preset handoff from installed SDKs

The reference host rechecks the selected OSTFP identity before reading an authorized preset. A separate process exercised both a matching selection and a replaced archive. Cross-OS comparison now includes missing, mismatched and matching required preset reports. [Procedure and acceptance criteria](SDK_ADOPTION.md#open-a-project-with-authorized-external-bytes)

On Windows, FluidSynth 2.6.3 rendered the verified external SoundFont. All 10,240 frames at 48 kHz had the same Float32 PCM hash as the direct-load control. Missing and mismatched assets were refused, and the score and archive bytes were preserved.

<a id="必須外部素材をホストから渡してostfpを開く"></a>
## Open OSTFP with required external assets from the host

The development TypeScript and Python SDKs open OSTFP with required host-supplied assets after verifying the manifest SHA-256. Both suites checked missing data, matching and mismatched hashes, absent hashes, undeclared IDs and budget overruns, and confirmed preservation of archive identity and original members. Access and audio processing in a real product remain unverified. Next, capture verification results during a third-party OSTFP import. [API and use.](SDK_ADOPTION.md#open-a-project-with-authorized-external-bytes)

<a id="受け側の配置undo再読込をwav照合に追加"></a>
## Added receiving placement, Undo and reopen checks to WAV comparison

The receiving record binds placement, Undo, Redo and reopen ranges to the original DAWproject, saved project and exported WAV hashes. The browser control and an authored host record passed; a receipt where Undo failed to restore the position was refused. Saving and exporting in an independent application remain unverified. [Reproduction steps](SDK_ADOPTION.md#check-the-receiving-applications-placement-and-undo)

<a id="wasapiの遅延対照で波形と音声イベントを同時確認"></a>
## Compared WASAPI waveform and audio events during an intentional stall

The deliberate stall at block 80 emptied the queue, and both channels became silent at marker-relative frame 33,123. ETW linked two objects to the probe process and contained no selected glitch or drop event. A run with an earlier PCM difference was refused as a control. [Reproduction steps](SDK_ADOPTION.md#compare-an-intentional-buffer-stall-with-captured-samples)

<a id="wasapiのプロセスループバックで波形を照合"></a>
## Compared the WASAPI process loopback waveform

Windows x64 process loopback matched all samples of 96,000 stereo frames at 48 kHz through gain, filter and delay, plus 64 silent frames on each side. The controls rejected a one-frame drop, a changed channel and missing silence. Physical output remains unverified. [Reproduction steps](SDK_ADOPTION.md#compare-the-process-loopback-waveform)

<a id="wasapiのキュー警告を音声エンジンのイベントと照合"></a>
## Matched WASAPI queue warnings to audio engine events

The Windows endpoint processed 1,800 silent blocks. The trace matched 1,805 notifications for the same client. Block 851 had one notification during its queue warning and no selected glitch or drop record. Audible continuity remains unverified. [Reproduction steps](SDK_ADOPTION.md#match-render-warnings-to-windows-audio-engine-events)

<a id="wasapiのdsp処理時間とバッファー提出時間を分けて確認"></a>
## Measured WASAPI DSP and buffer submission times separately

The Windows x64 output ran gain, filter and delay for 6,000 blocks at 48 kHz, then sidechain processing for 3,000 blocks at 44.1 kHz. All pre-submission PCM matched. The first run observed one estimated nonempty queue overrun and three empty readings; the second observed neither. These measurements cannot establish device underruns. [Reproduction steps](SDK_ADOPTION.md#measure-render-submission-separately-from-dsp)

<a id="winmmのmpe送受信時刻を照合する試験を追加"></a>
## Added a WinMM MPE send and receive timing check

The probe built on Windows x64. Port enumeration, invalid port and incomplete note sequence refusals, and eight receive trace verification cases passed. Windows MIDI Services and a dedicated loopback were unavailable on this PC, so no messages were sent. [Reproduction steps](SDK_ADOPTION.md#capture-mpe-timing-on-a-dedicated-winmm-loopback)

<a id="独立音源でmpeのプレッシャーとチャンネル再利用を検証"></a>
## Verified MPE pressure and member reuse in an independent synthesizer

On Windows x64, FluidSynth 2.6.3 received MIDI bytes verified against the reopened OSTFP. Pressure left the other channel byte-identical. With initialization, the reused channel matched a fresh note. Omitting initialization attenuated the reused note. All Sound Off silenced both active voices at frame 5,120. MIDI-CI and live device delivery remain unverified. [Reproduction steps](SDK_ADOPTION.md#compare-mpe-playback-in-an-independent-synthesizer)

<a id="mpeのメンバーチャンネルを参照音源で検証"></a>
## Verified MPE member channels with a reference instrument

The Windows x64 C++ instrument received frame positions and MIDI bytes. PCM at 48 kHz verified pressure and release on individual overlapping A4 notes, channel reuse and silence after reset. Missing initialization on reuse, a wrong note number and an extra byte were refused. MIDI-CI negotiation and live device delivery remain unverified. [Reproduction steps](SDK_ADOPTION.md#render-mpe-member-messages-with-a-standalone-receiver)

<a id="受け側dawのwav書き出しを絶対フレームで照合"></a>
## Compared DAW return WAVs in absolute timeline frames

The checker aligns exports to a declared origin and checks the retained PCM and surrounding silence. Chrome offline controls passed at export origins 0 and 250, and a one-frame shift and missing trailing silence were refused. REAPER remained in VST scanning with isolated settings and an existing plugin index, so its save and reopen remain unverified.

<a id="dawprojectの保存位置でweb-audioの出力を照合"></a>
## Verified Web Audio output at the saved DAWproject placement

Offline Chromium placed the saved DAWproject retained clip, confirmed silence on both sides and matched all 30,000 frames after PCM16 quantization. It recorded the maximum Float32 difference and refused a moved clip because its boundaries differed.

<a id="代替音声をdawprojectに配置して再読込を検証"></a>
## Placed retained audio in DAWproject and verified reopening

The ZIP embeds the 30,000-frame retained WAV at the score-derived interval of frames 12,000 to 42,000. Reopening the archive against the official Project and MetaData schemas verified the seconds placement, master route and embedded WAV. Changed positions, destinations and comparison WAVs were refused.

<a id="曲の途中に置いた代替音声をwavの部分範囲から書き出す"></a>
## Exported a retained WAV window placed later in the score

The alternative at Source Tick 240 independently checks score frames 12,000 through 42,000, dry asset frames 11 through 30,011, retained asset frames 19 through 30,019 and compensated DSP frames 3 through 30,003. Python, JavaScript and the Windows media reader agreed on the 30,000-frame result, which excluded the sentinel samples outside the selected range.

<a id="windowsのメディア読み取り結果をostfpの代替音声と照合"></a>
## Verified Windows media reader PCM against the OSTFP alternative

Media Foundation read the exported WAV. All 36,000 frames of the variable-tempo case and 48,000 frames of the fixed-tempo case matched the bound alternative byte for byte. The report records the written Ticks, the retained WAV interval and the graph range after three frames of compensation. The published Python SDK reproduced the same PCM.

<a id="代替wavの書き出し結果をjavascriptの受け側で照合"></a>
## Verified the retained WAV export with the JavaScript receiver

JavaScript matched the Python export and its report to the source OSTFP, handoff report, WAV and PCM, and supplied preset. It rejected substitutions for each of the five identities, and the published npm SDK verified the same handoff.

<a id="外部素材のハッシュ不一致と引き継ぎレポートの変更を検出"></a>
## Detected external asset digest mismatches and changed handoff reports

If host-supplied bytes do not match the declared SHA-256, the checker reports the exact Manifest field location. The retained WAV export can compare the exact handoff report bytes with a separately supplied digest. A whitespace-only change is refused and the existing WAV is preserved.

<a id="不足している外部素材をostfpの事前診断で特定"></a>
## Located missing external assets in OSTFP preflight

Python and TypeScript now report the external asset ID, Manifest member path and array entry JSON Pointer. A missing required asset blocks reading and preserves the captured source hash and byte count. Missing optional assets remain visible as warnings.

<a id="反復境界を照合するostfpとwav受入素材を生成"></a>
## Generated an OSTFP and WAV acceptance fixture for the repeat boundary

The fixture bundles the OSTFP checked by Python and JavaScript, the detector and program inputs, and the continuous and reset reference WAVs. It records the output difference from converting the detector to Float32 and finds the first mismatch at frame 55 when the continuous output is supplied as the reset result. A receiving host's export remains unverified.

<a id="反復境界でコンプレッサーの状態維持とリセットを比較"></a>
## Compared carried compressor state and reset at the repeat boundary

The saved eight-frame release was tested with a silent detector during the repeat. Python, JavaScript and C ABI 1 confirmed attenuation at the start of the repeat with carried state and unity gain from the first repeated frame after an explicit reset. Clearing the override and Undo retain the same settings.

<a id="反復するvisitのモノ検出をネイティブabiで照合"></a>
## Verified the repeated Visit mono detector through the native ABI

Compared 110 stereo frames at 48 kHz with a saved Comp selection, an explicitly silent repeat and a cleared override. The mono detector and its explicitly duplicated stereo counterpart produced identical Float32 bytes through C ABI 1. Block splits at and across the repeat boundary matched, and the maximum absolute difference from SDK Float64 output was about 1.59×10⁻⁸.

<a id="独立ホスト向けのサイドチェインwav受入素材を追加"></a>
## Added sidechain WAV fixtures for independent host acceptance

The checker binds the saved graph, exports WAVs for the program and mono detector, and compares three captures separately: active, reopened and silent detector. On Windows x64 it accepted the reference WAVs at 44.1 and 48 kHz and rejected an incorrect silent-detector capture and a changed input file. A save, reopen and export from an independent DAW remain unverified.

The checker reports incompatible exports and PCM mismatches as machine-readable diagnostics. A wrong sample rate in the silent detector capture leaves the other comparison results available.

<a id="visitのモノ検出配線を明示マトリクスで保持"></a>
## Preserve a Visit's mono detector route with an explicit matrix

An explicit matrix in the saved DSP graph duplicates the mono detector to both channels of the stereo compressor. Python and JavaScript preserve the route through Visit selection, clearing and reopening, and compare detector and rendered PCM after repeats. A stereo source connected directly to the mono input is refused.

<a id="モノ検出のfloat64レンダーとネイティブfloat32出力を比較"></a>
## Compare mono detector Float64 rendering with native Float32

Serial Portable DSP rendering now accepts a mono detector with a stereo program. Across 257 frames per path at 44.1 kHz, maximum absolute error was zero for gain/filter/delay and about 1.49×10⁻⁸ for detector compression. Whole-buffer native PCM and uneven blocks after reset were byte-identical on both paths.

<a id="選択dspグラフと実測したネイティブ経路を照合"></a>
## Match selected DSP graphs with observed native paths

The 44.1 kHz gain/filter/delay and mono detector configurations matched their prepared host paths before the WASAPI receipts were checked. A different graph, wrong rate and missing ID were refused for each path. The graph comparison also agreed using the public SDK 1.0.0 reader.

<a id="ostfpの事前診断に実行時abiの照会を接続"></a>
## Add a live ABI inquiry to OSTFP preflight

The Python example now reports the saved document revisions, loaded ABI version, capability IDs and required native exports. Two 44.1 kHz WASAPI receipts matched, and four receipts with a different rate or processor path were refused. With a missing library, preservation remains available and the prepared native path is reported unavailable.

<a id="テンポが変わるostfpの代替wavを照合"></a>
## Verify retained WAV coverage across a Score tempo change

The SDK maps 960 ticks across a change from 120 to 240 BPM to 36,000 frames. Python and JavaScript in both the development and published SDK 1.0.0 agree on the stored interval and the PCM16 after three frames of compensation. Updating the tempo and the document hashes while keeping the original WAV crops caused a frame coverage refusal.

<a id="代替wavの再レンダーで遅延補償とテールを検証"></a>
## Verify compensation and tail when replaying the retained WAV

The graph rendered 48,007 frames with a seven-frame delay and tail and a three-frame offset. After removing the first three raw frames, the 48,000 frames inside the saved Tick range matched the reference WAV. JavaScript compared the same PCM range. A two-frame tail was refused and the existing WAV was preserved.

<a id="ostfpの代替wavをportable-dspの再レンダーと照合"></a>
## Compare the retained OSTFP WAV with a Portable DSP replay

The saved Portable DSP graph rendered 48000 mono frames at 48 kHz for a fixed-tempo range of 960 source ticks. Python PCM16 exactly matched the authored WAV. JavaScript reran the graph and matched the Float64 output hash and the exported WAV bytes. The unrelated earlier waveform was refused by the render comparison.

<a id="ostfpの代替音声を書き出すときに外部プリセットを照合"></a>
## Check the external preset when exporting retained OSTFP audio

The preview checks the host-supplied preset against the declared digest and preserves the OSTFP and retained WAV. It refuses incorrect or oversized bytes, an absent digest and unresolved required material. JavaScript compares the WAV exported by Python with the original package member byte for byte.

<a id="別環境のサイドチェイン検証で保存プロジェクトと配線記録を照合"></a>
## Bind the saved host project and routing record to sidechain verification

The WAV check now records the saved project and routing hashes and can recompute an earlier comparison. At 44.1 and 48 kHz, historical and new reference-host reports verified, and substituting the routing record was refused. Two independent DAW launches with an isolated profile stopped during plugin scanning, before export.

<a id="wasapiのクライアントレートと実際のブロック長を比較"></a>
## Compare WASAPI client rates and observed block lengths

On Windows x64 with a shared 48 kHz mix, the gain/filter/delay and mono detector sidechain processed 150 blocks each at 44.1, 48 and 96 kHz. Pre-submit PCM matched and no observed call exceeded its block duration. At 44.1 kHz the gain path processed 441–889 frames per block and sidechain 441–448. At 48 kHz both processed 480, and at 96 kHz both processed 960–972.

<a id="wasapiトレース照合の適合試験を配布工程に追加"></a>
## Add WASAPI trace acceptance tests to the distribution check

Five standalone tests exercise external trace matching with authored fixtures. The Windows distribution workflow runs them from the extracted Portable DSP source ZIP. The result includes the number of processing windows below the QPC resolution. The checker refuses an observation when none of its windows are measurable.

<a id="wasapiの処理窓を外部トレースと照合できるようにした"></a>
## Prepare WASAPI processing windows for external trace matching

Windows x64 recorded the processing thread ID and QPC intervals for two stereo paths at 48 kHz, 150 blocks each. Three CTests, four receipt verifications and eight synthetic trace checks per path passed. Windows Performance Recorder could not enable system profiling, so waits and synchronous I/O remain unobserved through ETW.

<a id="dsp処理区間のwindowsプロセスioを測定"></a>
## Measure Windows process I/O during DSP processing

On Windows x64, the Release build observed 300 blocks for both paths at 48 kHz. It detected one synchronous control read per run and no read, write or other I/O operations in the processing windows. Both self-tests and receipt verification passed.

<a id="wasapiのdsp処理中にデバッグcrtのヒープ操作を測定"></a>
## Measure debug CRT heap activity during WASAPI DSP processing

On Windows x64, the Debug build detected four allocation operations and four frees during DLL preparation and destruction. At 48 kHz, 300 blocks per fixture produced zero allocation operations and frees through this CRT while processing gain/filter/delay and sidechain. Three device-free tests and the retained measurement verification passed.

<a id="wasapi観測を実際にロードしたdllに紐付け"></a>
## Bind WASAPI observations to the loaded DLL

The Windows x64 shared output measured 300 stereo blocks at 48 kHz for both gain/filter/delay and the mono-detector sidechain. PCM matched and no processing exceeded its block duration. The sidechain reported one zero-padding observation. The checks refused a different DLL path, altered observations and altered qualification.

<a id="オフラインdspの拒否理由を要求内の位置に紐付け"></a>
## Locate offline DSP refusals within the request

The public Python and TypeScript render APIs now locate rate, channel width, graph ID, missing detector and detector-port refusals within the request. The acceptance example records the location and cause returned by the SDK.

<a id="midi-20レシーバーをsdk配布時の適合試験に追加"></a>
## Add the MIDI 2.0 receiver to SDK distribution acceptance

The Windows x64 acceptance run used the published SDK 1.0.0 and included the native receiver. The inventory verified 53 files. Five comparison tests passed, including refusal of a mismatched binary, excessive error and failed reset. The hosted run on all three environments is pending.

<a id="midi-20のumpをcレシーバーで鳴らす"></a>
## Render MIDI 2.0 UMP with a C++ receiver

The Windows x64 C++ receiver rendered 2,112 frames at 48 kHz in one block and in split blocks. The PCM matched and the maximum error against independent calculations was about 5.34×10⁻⁸. Reset during an active note produced silence. A wrong channel and missing initialization were rejected.

<a id="midi-20で重なる同音を別々に消音する参照例を追加"></a>
## Add a MIDI 2.0 example that releases overlapping notes independently

A later A4 was released before the first. Its Note Index was reused while pressure on the first note continued. The checkout and published SDK 1.0.0 both verified ten packets and four refusals. Hardware output remains unverified.

<a id="両サンプルレートで検出ルートだけを無効にしたostfpを照合"></a>
## Verify detector-only OSTFP changes at both rates

The Windows x64 CLAP distribution run reopened OSTFP projects at 44.1 kHz and 48 kHz in separate processes after changing only the detector route flag. The 3,000 frames for each active, reopened and disabled case matched exactly. Controls with no route change or altered program WAV were refused. The independent DAW's startup screen showed that scanning an installed VST3 stopped responding.

<a id="サイドチェインの配布試験に441-khzと無効ルートの対照を追加"></a>
## Add 44.1 kHz and detector-off controls to sidechain distribution tests

The Windows x64 CLAP distribution check compared 3,000 frames each for the 48 kHz original, reopened and detector-off outputs and the 44.1 kHz reopened output. All maximum absolute errors were zero. A retry with a separate REAPER configuration stalled during VST scanning, so independent DAW export remains unverified.

<a id="サイドチェインの再読込と検出ルート無効時のwavを個別に照合"></a>
## Compare reopened and detector-off WAVs separately

The Windows x64 check compared 3,000 frames of CLAP reference output at 48 kHz. The active, reopened and zero-detector runs matched their expectations exactly, and the processed WAV was rejected as the control. Four WAV tests passed. The independent DAW startup stalled during VST scanning, so its export remains unverified.

<a id="同じostfpのサイドチェインをvst3とclapで照合"></a>
## Verify one OSTFP sidechain with VST3 and CLAP

On Windows x64, separate VST3 and CLAP processes read the same mono detector asset in an OSTFP. The 512-frame renders at 48 kHz matched their own expectations. A gain edit affected only VST3 and both original PCM streams were recovered exactly. Python and JavaScript passed with both the development SDK and published SDK 1.0.0. The existing VST3 routing check also passed.

[Reproduce the shared VST3 and CLAP detector test](SDK_ADOPTION.md#share-a-saved-detector-between-vst3-and-clap)

## 他社DAW向けのサイドチェインWAV素材と照合を追加

検証済みOSTFPからステレオ主入力とモノ検出入力をWAVにし、書き出しを照合できるようにした。44.1 kHzと48 kHzの両方で、別プロセスの参照ホストが再読込した3000フレームが完全一致した。1フレームのずれを検出し、PCM24への量子化後の出力も許容差内だった。第三者DAWによる書き出しは未検証。

[サイドチェインWAVの再現手順](SDK_ADOPTION.md#check-sidechain-wav-exports-from-another-host)

配布手順の再検証では、独立CLAP検証で非正規化数の処理が遅くなる警告を再現した。x86-64のサイドチェイン処理中だけ非正規化数をゼロとして扱い、正常終了と入力拒否の両方でホストの浮動小数点設定が復元されることを確認した。

## 同じCLAPバイナリーの独立検証とOSTFP再現を照合

Windowsでclap-validator 0.4.1によるサイドチェインエフェクトのライフサイクル検証を採取し、32項目が合格した。未実施の12項目は理由を保存した。同じモジュールでOSTFPを保存・再読込し、別プロセスで4500フレームのPCMと検出経路を照合した。

[独立CLAP検証とOSTFP再現の手順](SDK_ADOPTION.md#retain-independent-clap-validation-with-sidechain-replay)

## 独立ホストの編集ログを成果物と照合

Tools起動チェッカーに、DAWの操作ログをCoreとOSTFPのプレビュー、保存、再読込、Undoの成果物と照合する任意モードを追加した。Windowsの参照ホストで4ケース・16イベントをライブ採取とオフライン再照合の両方で確認した。再読込の記録を書き換えてログのハッシュを再計算した場合も拒否した。第三者DAWによる採取は未実施。

[独立ホストの操作ログ照合手順](SDK_ADOPTION.md#match-an-independent-host-transaction-log)

## Windowsの音声出力でモノのサイドチェインを照合

Windowsの共有出力で48 kHz・ステレオを3000ブロック検証した。独立したモノ検出信号に応じて左右を同じ比率で減衰し、出力と検出信号は全サンプルで期待値と一致した。処理がブロックの音声時間を超えた観測は1回、キューのパディングが0だった観測は2回。音声デバイスなしの基本処理とサイドチェインの試験も通過した。

[WASAPIサイドチェイン試験の再現手順](SDK_ADOPTION.md#observe-a-windows-audio-endpoint)

## Windowsの共有音声出力で連続処理を観測

WASAPIの既定出力で48 kHz・ステレオを3000ブロック処理し、ゲイン、フィルター、遅延のサンプルがすべて期待値と一致した。音声クロックは約30秒進んだ。無音を送信し、処理時間が各ブロックの音声時間を超えた回数と、キューが空だった観測回数はいずれも0だった。イベント間隔の最大値は約29.05 msだった。

[WASAPI試験の再現手順](SDK_ADOPTION.md#observe-a-windows-audio-endpoint)

## 3つのOSで受入試験を比較するCI経路を追加

配布CIで各OSのインストール済みSDKとC ABIを使用し、6項目の結果を保存して照合する構成にした。Windowsでは公開済みSDK 1.0.0で6項目が合格し、44ファイルの整合性を確認した。OSとソースの不一致、試験の未実施、PCMの変化、ライブラリの取り違えを比較時に拒否することを単体試験で確認した。LinuxとmacOSのCIは未実行。

[OS間での比較手順](SDK_ADOPTION.md#compare-portable-captures-across-operating-systems)

## 参照受入試験の結果と成果物をまとめて保存

既存の能力照会、Portable DSP、Tools、MIDI、OSTFPの試験を一つの入口にまとめた。各試験の合格・失敗・未実施と、実行環境・ログ・成果物のハッシュを記録する。保存ファイルの改変、欠落、追加を再照合で検出できることを確認した。

[Reference acceptance matrix](SDK_ADOPTION.md#run-and-share-the-reference-acceptance-matrix)

## Bank／Programを受信側の音色に割り当て

同じOSTFPで受信側の割り当て表を変え、Bus・チャンネル・Bank・Programが一致する場合だけ別プロセスで音色を復元した。割り当て不足・重複、音源や状態の不足、状態の変更、スコア側の指定不足など9件は診断付きで拒否し、スコアと状態のOSTFPを保持した。開発版と公開済みSDK 1.0.0のPython・JavaScriptで確認した。

[音色割り当ての再現手順](SDK_ADOPTION.md#resolve-a-midi-patch-in-the-receiving-host)

## OSTFPから音源の保存状態を復元

Windows x64のCLAP参照ホストで音源の状態を保存し、OSTFPから別プロセスに読み戻した。48 kHzで試験音の左右64サンプルを照合し、再保存した状態が元と一致した。未導入・ID不一致・状態版非対応は元のOSTFPを保持し、改変された素材は読込時に拒否した。開発版と公開済みSDK 1.0.0のPython・JavaScriptで確認した。

[音源状態の引き継ぎ手順](SDK_ADOPTION.md#transfer-instrument-state-between-hosts)

<a id="反復とテンポ変更をまたぐdspシークを照合"></a>
## Verified DSP seek across a repeat and tempo change

On Windows x64 at 48 and 96 kHz the continuous output and the output after replaying the prefix matched byte for byte. Resetting at the same position cleared the delay and gain state. The test also verified latency-matched bypass and the tail. Both the published SDK 1.0.0 and an earlier ABI 1 library reproduced the results in separate runs. Callback performance in a live host remains unverified.

[Reproduce DSP seek checks](SDK_ADOPTION.md#seek-latency-matched-bypass-and-tail)

ゲインと固定遅延を組み合わせたC++ヒープ試験も通過した。バイパス切替、末尾の処理、コールバック外でリセットした直後の処理で、C++のメモリー確保と解放は観測されなかった。

別途、CLAPサイドチェーン参照ホストを48 kHzで計測した。64フレームではCLAPが20,000回中4回ブロック周期を超え、1024フレームでは超過がなかった。両サイズで直接DSPとPCMが一致した。

<a id="clap参照音源で同音ノートの途中停止を検証"></a>
## Verify cancellation of stacked notes in the CLAP reference instrument

OSTF notes were assigned CLAP note IDs. Cancelling one note left another note of the same pitch playing. The Windows x64 reference host compared output with independently rendered PCM and verified that changing block partitions preserved the output.

[Reproduce the CLAP note checks](SDK_ADOPTION.md#clap-note-identity-and-scoped-cancellation)

<a id="mpeの独立した発音とチャンネル再利用を照合"></a>
## Verify MPE note isolation and channel reuse

The fixture overlaps two A4 notes and checks targeted pressure, isolated release and initialization before channel reuse. Six conditions, including unavailable channels and a legacy Upper Zone, were refused. The development and published SDK 1.0.0 reproduced the result in Python and JavaScript.

[Reproduce the MPE checks](SDK_ADOPTION.md#mpe-note-identity-and-channel-reuse)

<a id="visit入口の音色選択をmidi-10とmidi-20で照合"></a>
## Compare Visit-entry instrument selection in MIDI 1.0 and MIDI 2.0

Six cases checked Bank Select and Program Change at a Visit entry. The development and published SDK 1.0.0 agreed in Python and JavaScript. A configured host route produced MIDI 1.0 messages or a MIDI 2.0 UMP. Missing data, tied ordering and unresolved routes withheld output.

[Reproduce the Visit-entry checks](SDK_ADOPTION.md#bank-and-program-at-a-visit-entry)

<a id="ostfp事前判定から代替wavの書き出しまで検証"></a>
## Verify OSTFP preflight through retained WAV export

The reference host used a trusted handoff report and requested range to export the original retained WAV bytes. It refused changed dependencies, a digest mismatch and an incomplete report. Concurrent attempts at one destination published one complete file and preserved the OSTFP and existing outputs.

[Retained WAV export instructions](SDK_ADOPTION.md#export-the-checked-retained-wav)

<a id="ostfpの読み取りと原本保持を個別に判定"></a>
## Assess OSTFP reading and original retention separately

The development Python and TypeScript SDKs gained the preflight API. Both returned matching decisions for a valid OSTFP and one with a mismatched WAV digest. Preview, offline render and real-time execution require separate checks.

[Preflight contract and examples](SDK_ADOPTION.md#ostfp-opening-preflight)

<a id="ostfp引き継ぎで保存済み設定と代替音声を照合"></a>
## Verify saved settings and retained audio in an OSTFP handoff

On Windows x64, Python and JavaScript from the development tree and published SDK 1.0.0 agreed. The checks covered settings preservation for an unavailable example plug-in, unresolved and hash-checked external presets, and 48,000 frames of retained audio. Changes to the input, graph, settings or requested range were rejected before decoding the audio.

If a member fails its SHA-256 check, the edition validator reports the member path alongside the error code. A byte-level integrity failure has no JSON Pointer.

[Reproduce the OSTFP handoff](SDK_ADOPTION.md#ostfp-handoff-with-retained-audio)

<a id="同じ音高のノートを個別に制御する受入試験を追加"></a>
## Add instrument acceptance for separate control of stacked notes

Published SDK 1.0.0 packages and the development tree agreed on note IDs, the pressure target and audio frames after reopening OSTFP in Python and JavaScript. Windows x64 C ABI 1 verified isolated control, release, reset and partitioning. Fixed-channel MIDI 1.0 losses are reported with IDs and Ticks.

[Reproduce the stacked-note checks](SDK_ADOPTION.md#stacked-note-instrument-acceptance)

<a id="portable-dspの受入試験をc-abiに拡張"></a>
## Portable DSP acceptance expands to the C ABI

A fresh Windows x64 build and an existing C ABI 1 DLL matched gain, delay, biquad and sidechain output at 44.1 and 48 kHz. The checks covered block partitions, reset and invalid input refusals. The prepared-processor heap test passed separately. Continuous playback, callback timing and I/O in an independent host remain unverified.

In the CLAP reference host, a separate reopen process verified 4,500 frames, saved settings and routing. The callback benchmarks recorded calls that exceeded the block period.

[Reproduce the C ABI checks](SDK_ADOPTION.md#native-processor-acceptance)

<a id="第三者向けのsdk受入試験を整備"></a>
## Prepare third-party SDK acceptance checks

JavaScript and Python agreed on capability findings and DSP output. The checks cover bounded offers, refusal on mismatch, and gain, delay and filter output. On Windows, 62 paired Tool cases and 18 discovery/startup cases were captured and replayed from evidence.

[Third-party adoption and acceptance](SDK_ADOPTION.md)

<a id="空のクリップにノートを保存する公開core-apiを追加"></a>
## Add a public Core API for staging Notes in an empty Clip

The TypeScript, JavaScript and Python development SDKs can stage Notes in a reviewed score. The API checks the destination Clip and the original SHA-256, changes only its Note array and is used by the WAV examples. Eighteen tests passed on Windows.

[Stage a Core candidate from WAV](../sdk/portable-dsp/README.md#stage-wav-note-candidates-in-an-empty-clip)

<a id="音声フレームをsource-tickに変換するcore-apiを追加"></a>
## Add a Core API for converting audio frames to Source Ticks

TypeScript, JavaScript and Python now convert audio frames to reduced exact Source Tick fractions from an explicit origin and sample rate. The WAV note examples call this public API.

[Align the audio frames with the score](../sdk/portable-dsp/README.md#align-wav-note-candidates-to-the-score)

<a id="wavからcoreへの保存候補をjavascriptとpythonで照合"></a>
## Compare JavaScript and Python WAV-to-Core candidates

Fourteen Windows tests covered alignment and staging with isolated installations of the published SDK 1.0.0 packages. Fractional boundaries matched, including decimal tempo. Each implementation produced the same Core bytes from the other’s review.

[Stage a candidate in JavaScript](../sdk/portable-dsp/README.md#stage-wav-note-candidates-in-javascript)

<a id="単音wavからcoreスコアの保存候補を作成"></a>
## Stage a Core score from monophonic WAV

The example writes the reviewed grid positions to an empty melodic Clip and changes only its Note array. Eleven alignment and staging tests passed with the published Python SDK 1.0.0. The Core validator reported no diagnostics for the candidate made from the bundled WAV.

[Stage a Core candidate](../sdk/portable-dsp/README.md#stage-wav-note-candidates-in-an-empty-clip)

<a id="wavのノート候補をテンポマップに合わせる"></a>
## Align WAV note candidates to the tempo map

The published Python SDK 1.0.0 maps candidate limits to fractional Source Ticks from a chosen WAV origin. Seven Windows tests passed, including tempo changes, candidates that collapse on the grid, and preservation of the input files.

[Align note candidates to ticks](../sdk/portable-dsp/README.md#align-wav-note-candidates-to-the-score)

<a id="単音wavのピッチ推定を追加"></a>
## Add monophonic WAV pitch estimation

The Python example estimates pitch over one or more PCM WAV windows on a selected channel. The JSON keeps the source frame positions of windows without an estimate. Six Windows tests passed, including grouping adjacent windows and splitting candidates at silence. Eight windows from the bundled sustain WAV returned about 440.02–440.48 Hz.

[WAV pitch analysis example](../sdk/portable-dsp/README.md#estimate-a-pitch-contour-from-a-pcm-wav)

<a id="sdk-100を正式公開"></a>
## SDK 1.0.0 published

The same commit passed distribution and nine minimum-runtime operation checks on Windows, Ubuntu and macOS. Portable DSP C ABI compatibility was verified. The five public downloads matched the npm archive, Python wheel, source ZIP, verification report and SHA-256 list. The OSTF specification remains 6.0.0.

[Public recording.](../../../releases/receipts/SDK-1.0.0.json) · [GitHub Releases](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.0.0) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48756368171)

<a id="sdk-100の正式公開候補を作成"></a>
## Prepare the SDK 1.0.0 release candidate

Isolated Windows distribution tests passed for npm and the wheel. The stable APIs already in published SDK 0.15.0 were unchanged and two TypeScript OSTFP repeat APIs were added. Publication requires a three-platform verification of the candidate commit itself.

[Release qualification and distribution](RELEASE_POLICY.ja.md#sdk-1-0-release-qualification)

<a id="ostfpの反復apiをsdk-10の安定化候補に追加"></a>
## Propose the OSTFP repeat APIs for SDK 1.0

The two TypeScript OSTFP repeat APIs were verified as additions against published SDK 0.15.0. On Windows, all nine operations ran at the runtime floors. Candidate ZIPs for static routing and recording review matched Python.

[Proposed stable operations](SDK_COVERAGE_PLAN.md#sdk-1-0-stability-scope)

<a id="sdk-0150を互換性検証の基準に採用"></a>
## SDK 0.15.0 becomes the compatibility baseline

The published npm and wheel matched the hashes in the receipt. Standalone Core repeat import joined the proposed stability scope. All 16 TypeScript and 18 Python entries across nine operations retained their declarations and call forms. On Windows, MusicXML conversions passed at the runtime floors and the Portable DSP C client ran with the candidate DLL.

[SDK 0.15.0 publication receipt](../../../releases/receipts/SDK-0.15.0.json)

<a id="ostfpの反復プレビューで録音のフレームを確認"></a>
## Review recording frames in an OSTFP repeat preview

TypeScript and JavaScript can review native PCM WAVE windows. The shared example matches Python for each Visit's source frames, asset SHA-256 and candidate ZIP. It rejects altered reviews and returns the original ZIP when reusing the saved plan.

[Import example with a recording review](../examples/sdk/musicxml-playback/README.md#repeat-order-ostfp-stage)

<a id="typescriptとjavascriptでostfpにmusicxmlの反復を取り込む"></a>
## Import MusicXML repeats into OSTFP from TypeScript and JavaScript

The isolated npm and Python wheel installations matched the repeat preview and staged bytes for an OSTFP with static Production routing. The fixture verified asset preservation and refusal of stale archives, stale measure maps and altered previews. Recording review remains available in Python. Hosted CI was not run.

[OSTFP repeat import example](../examples/sdk/musicxml-playback/README.md#repeat-order-ostfp-stage)

<a id="sdk-0150を正式公開"></a>
## SDK 0.15.0 published

The same commit passed distribution checks on Windows, Ubuntu and macOS. The release contains the npm archive, Python wheel, source ZIP, verification report and SHA-256 list. All five downloads matched the bytes verified before publication. The specification edition is OSTF 6.0.0.

[Public recording.](../../../releases/receipts/SDK-0.15.0.json) · [GitHub Releases](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.15.0) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48741472230)

<a id="sdk-0150の公開判定"></a>
## SDK 0.15.0 release assessment

SDK 0.15.0 covers finite MusicXML repeats in standalone Core and Portable DSP WAV-processing examples. It uses OSTF 6.0.0. Compare the candidate commit and its packages on Windows, Ubuntu and macOS against SDK 0.14.0.

<a id="typescriptとjavascriptで単体coreにmusicxmlの反復を取り込む"></a>
## Import MusicXML repeats into standalone Core from TypeScript and JavaScript

The finite-repeat operation maps written MusicXML measures onto the playback order of an existing Core 6.0.0 score. TypeScript and JavaScript Conversion now provide preview and staging APIs. The preview and candidate bytes matched the established Python example. The nine-operation stability proposal remains unchanged.

[Measure map and worked example](../examples/sdk/musicxml-playback/README.md#repeat-order-core-stage)

<a id="sdk-10に向けて配布物と最低ランタイムを照合"></a>
## SDK 1.0 distribution and minimum runtime preparation

The locally built SDK 0.14.0 npm archive and wheel passed nine checks on Windows with Node.js 22.0.0 and Python 3.11.0. Source ZIP verification now compares the SDK scope, npm lockfile and package versions. The formal candidate still requires checks of its exact commit on three platforms.

[Qualifying the SDK 1.0 candidate](RELEASE_POLICY.ja.md#sdk-1-0-release-qualification)

<a id="sdk-10の安定化候補を言語別の対応表に掲載"></a>
## SDK 1.0 candidate operations in the language coverage table

The coverage table lists the input conditions and public APIs for nine proposed stable operations in TypeScript/JavaScript and Python. The checker compares the operations and 32 API links in each of the four reader editions with the machine-readable scope. The table records the published SDK 0.14.0 results and the checks required on packages of the 1.0 candidate.

[SDK 1.0 proposed stable operations](SDK_COVERAGE_PLAN.md#sdk-1-0-stability-scope)

<a id="安定api候補の差分を配布検証で確認"></a>
## Distribution checks review changes to proposed stable APIs

The verifier checks the operation, exported name, before and after hashes, and compatibility rationale when a TypeScript declaration or Python call form changes. The published 0.14.0 evidence and the local comparison passed without changes. Tests rejected unreviewed changes and duplicate or stale records.

<a id="sdk-0140を互換性検証の基準に採用"></a>
## SDK 0.14.0 becomes the compatibility baseline

The published SDK 0.14.0 npm archive and wheel matched the receipt and were compared with packages rebuilt on Windows. TypeScript declarations and Python call forms matched for all nine stability candidates. A C consumer built from the published source also produced the same result with the working ABI 1 library.

[SDK 0.14.0 published verification report](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v0.14.0/SDK-0.14.0-verification.json)
