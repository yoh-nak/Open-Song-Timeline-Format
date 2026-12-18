<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-012.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-012.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-012.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-012.md)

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

[All entries](PROGRESS.md) · 1101–1200

<a id="midiテイクの参照切れを移行前に報告"></a>
## Report the MIDI take reference failing before moving

In the candidate score that retains the choice of no-sound Comp, even when it specifies a non-existing Comp, Converter allowed the transfer. Fixed Core 5.4.0 and OSTFP 1.4.0 were modified to test the Take Group and Clip Choice that both SDK inherited. in solitary. `/takeGroups/0/activeCompId`In the package, it returns its location and the Manifest's Score Pass. The normal candidate score was able to restore by job consistency through a fixed version and draft. Windows has a TypeScript 5.9.3 building.`bytes.test.mjs` 38 of Python. `test_bytes.py` 34 cases passed. The following is to match the transition results of both distribution CLI and the preservation of existing output.

Using the same fixed version of ZIP, I run both CLI from built-in TypeScript and source Python. The normal choice was read back from the transfer score. Reference termination was planned and executed as well as end code 1, entries were byte consistent, no new output, existing output and byte consistent. The following work is confirmed in clean distribution, including this amendment, and the corresponding table of the successory series for the official version.

<a id="候補validatorの隔離配布を3環境で確認"></a>
## Verify the isolation distribution of the candidate Validator in 3 environments

is clean. `4a9790f` We have built and insulated the npm and wheel in Windows. Single Score and OSTFP normally-reference check passed, with a separate verification script matched the hash of distribution and commitments at the start and end. The local record. `artifacts/sdk-distribution-JkOM1e/verification.json`and Ubuntu 24.04 and macOS 15 also have four successful jobs in isolated distribution and native candidates.[I performed the record.](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46276850873)

<a id="候補scoreのmidi-take-group検査を両sdkvalidatorに接続"></a>
## Connect the MIDI Take Group test to both SDK and Validator.

Fixed 5.4.0 `midiTakeGroup51` The test of the Clip Choice was linked to the public API of the candidate. Returns the same diagnostic code and JSON Pointer to a single and OSTFP score. Documents and samples. `examples/sdk/midi-take-selection.candidate.ostf` to share it. TypeScript build in Windows.`bytes.test.mjs` 37 of Python. `test_bytes.py` 33 cases passed. Selected audio comp, reference failed, original retention, test volume maximum, input version rejection confirmed. Next, rebuild the npm and wheel from a clean commitment and verify the CLI of the single and package.

<a id="固定版と候補版の配布cliで分数フレームの診断を照合"></a>
## Distribution of fixed and candidate versions with CLI to diagnose the score frame

Take/Comp § 8 `fit` Using the ceremony, I added 100 frame to 3 Tick assigned input. When the central 1 Tick was saved in a total number range [33, 67) both CLI ⁇  the original ideal range as [100/3, 200/3) and indicated the output Region. The gene feed is consistent, the end code is 1, and the ZIP after the test is byte consistent. In Windows 19bf89b, the NPM and Wheel were introduced.`tools/check_installed_sdk_clis.mjs` It was finished. The validation subject is fixed OSTFP 1.4.0 and candidate 2.0.0. Next, the MIDI Take Group diagnosis of the candidate Core will be combined with single Score and package.

<a id="audio-take-group-cliを隔離配布で検証"></a>
## Audio Take Group CLI Isolated Distribution

Windows built off-line npm and wheel from 19bf89b to introduced isolation. TypeScript 14 and Python 12 tests, including fixed and candidate diagnosis and candidate success, end code and input maintenance, passed. Local results are in artifacts/audio-take-cli-ad89dd05. Added the verified version and diagnosis to the SDK response range. The following is to verify the two languages consistency of the crop diagnosis, including a score frame with Validator's JSON output.

<a id="候補ostfpのaudio-take-group-cli自動判別を検証"></a>
## Candidate OSTFP Audio Take Group CLI Automatic Identification Verification

In both fixed and candidate versions, the CLI detected the automation of the controlled Region and matched the diagnosis with SDK. The normal candidate was end code 0, the uncompatible candidate was one, and the input ZIP was retained. Windows has passed the TypeScript 14 test and Python 12 test. The following is the isolation distribution audit, including this case.

<a id="audio-take-group診断をvalidator-cliから取得"></a>
## Audio Take Group diagnosis from Validator CLI

Add --audio-take-groups --auto to both languages. In the fixed 5.4 test input, the diagnosis of the storage choice and the target position matched the SDK output and became the end code 1. I was successful in the TypeScript 14 and Python 12 testing on Windows. The following is to verify the automatic judgment in the candidate OSTFP and the isolated distribution of the new CLI.

<a id="comp選択render退役を隔離配布で検証"></a>
## Comp Selection Render Retirement Isolated Distribution

With clean ed3e261, we rebuilt and introduced the offline npm packages and wheel, and conducted the TypeScript 14 and Python 12 tests, including pre-testing, storage, and Render removal of comp choices. The existing CLI, Audio Model, Transition and Session audits were also successful. The record is located in the local artifacts/sdk-distribution-ByLh8l/verification.json. Normally running did not get the metadata of existing setuptools and tested again with approved running.

<a id="固定54向けのcomp選択事前検査"></a>
## Fixed 5.4 Comp Selection Pre-Test

From both SDK’s public API, it was made possible to obtain the stored Render and input ZIP identifiers affecting before writing a fixed version. The reference position at the time of writing and the pre-test results matched and refused to change the ID to another ZIP. In Windows, the TypeScript Build and 14 tests and Python 12 tests passed. The next is to introduce the distribution package in a isolated environment and verify the new API line.

<a id="固定54の保存render付きcomp選択を検証"></a>
## Fixed 5.4 Save Render with Comp Choice Check

In the fixed OSTFP, if the output of the Save Render changes due to optional discharge, we refused referring to the relevant reference. In contrast that the same Render referred to independent mutated output, the option was disabled and the original byte of the Audio Model and Render sound after re-download was confirmed. Windows has passed the TypeScript 14 test and Python 12 test. The following is to publish the preservation pre-examination of a fixed version and complete the written diagnosis.

<a id="固定54のaudio-modelを検証してcomp選択を保存"></a>
## Check the fixed 5.4 Audio Model and save the Comp option.

Run the fixed version of Validator before and after saving. Both SDKs have confirmed that they have kept the only Asset Audio Model and refused the incompatible asset SHA-256 with a accurate JSON Pointer. Windows builds TypeScript with 14 tests and Python 12 tests. Next, you will be preparing a counter input including a fixed version of the Save Render.

<a id="固定54のcomp選択を同じ版で保存"></a>
## Save the fixed 5.4 Comp option in the same version

It made it possible to save the existing Comp options of OSTFP 1.4.0/Core 5.4.0 from the public API of TypeScript and Python. Share the list of candidates and pre-examination. After the opt-out, the score, voice asset, visit indications were kept and when the original comp was re-selected, the ZIP for the test was fully consistent. In Windows, the TypeScript Build and 14 tests and Python 12 tests passed. Next, we will consider the storage conditions with a fixed version of the Audio Model.

<a id="固定54の管理対象region診断を検証"></a>
## Fixed 5.4 control subject region diagnosis verification

In the test input of OSTFP 1.4.0/Core 5.4.0, Take and Comp output set separate automated trains and confirmed to report both positions. The original ZIP and Production jobs were retained, and there was no diagnosis of non-ren contrast. Windows has passed the TypeScript 14 test and Python 12 test. Following is to check the range to share with the candidate so that you can save the existing Comp option of fixed 5.4.

<a id="管理対象regionの自動化を保存前に検出"></a>
## Detect the automatization of the controlled region before saved

Audio Take Group’s Validator added the automated diagnosis of the controlled Region and also made it possible to return the target train JSON Pointer in the Pre-Test of Comp Storage. The entrance can be read and kept. In Windows, the TypeScript build and byte tools test 50 and Python tools test 12 passed. The same diagnosis is also confirmed in the case of fixed 5.4.

<a id="複数render退役後のvisitと素材束縛を検証"></a>
## Multi-Render withdrawal after checking Visit and asset bonds

If the two Render cover the full output of one Comp, both will be clearly dismissed at the same time and the other Comp will be clearly selected by Visit, the full bit of the former asset and Render asset, and the former ZIP history. The request for a lack of ID was rejected. The automation of the controlled region used in the existing trials was rejected to Visit Repeat Test, so it was modified to effective channel automation. Windows has passed the TypeScript 14 test and Python 12 test. The following is the pre-write examination and the diagnosis of automated irregularities in the subject region.

<a id="複数出力の退役条件と自動化の保持を検証"></a>
## Verify multiple output deployment conditions and automatization maintenance.

Multi-output Comp, which was subject to only a part of the service, confirmed in both SDKs that the target ZIP would refuse to save it reasonably. At the time of retirement success, the mutation automation of independent channels agreed after re-read. Windows passed the TypeScript 14 test, Python 12 test, and included 19 classifications of the corresponding bookbook and 89 references of fixed documents. The following is the confirmation of the independent Visit and asset bonds in case all multiple output has been dismissed.

<a id="comp管理下の保存renderを退役"></a>
## Save Render under Comp Control.

If there is no choice path after switching and you can target the entire output of the same Comp, the comp and output Region will be removed from the current document. Both SDKs confirmed re-election refusal after retirement and the full preservation of the former ZIP. In Windows, the TypeScript Build and 14 tests and Python 12 tests passed. Next, if only a part of the multiple output is subject to retirement, it will verify the maintenance of independent automation.

<a id="保存renderを素材と元zipを保持して退役"></a>
## Save Render to keep the asset and the previous ZIP and withdraw.

Remove only the Render specified at the time of Comp change from the current collection and save the original candidate ZIP in the existing history format. It is already mutated and only targeted output outside comp management. In both SDKs, the original ZIP and audio asset were completely byte and controlled output rejection. Windows TypeScript Build and 14 tests, Python 12 tests passed. The following is to design the alternative output or optional disconnection if the current Comp is referring to output.

<a id="comp選択の影響を保存前に取得"></a>
## Get the impact of the Comp choice before saved

We added a reading-specific test API to both SDKs. Returns the target ZIP ID and the Render/Region reference location related to changes. Conservation processing uses the same judgment. In Windows, the TypeScript Build and 14 tests and Python 12 tests passed. The following is to clearly disable the affected Render and create an editing contract to keep the asset.

<a id="comp選択の変更が影響するrender参照を特定"></a>
## Identify Render references that affect the changes in the Comp choice

Save Render output fixed and only the mute of the entrance region added a contrast that changes. It refuses to save both TypeScript and Python and returns the object covered AudioRegionIds elements with JSON Pointer. The output only changes the output AudioRegionIds. In Windows, the TypeScript Build and 14 tests and Python 12 tests passed. The following is to consider the termination of the saved Render and the editing agreement with the asset.

<a id="pythonでcomp選択と保存renderの依存を検証"></a>
## Select Comp and Save Render in Python.

With the changes to activate the existing Comp, we refused to write if the mute of the Render Output Region changes. In contrast to the independent output region, the audio model and Render sound were matched after re-download. Windows has passed 12 Python tools tests. Then check if changes occur only on the input side of the Save Render.

<a id="audio-comp選択と保存renderの依存を照合"></a>
## Select and Save Audio Comp Render Dependency.

Both SDKs refuse to write if the region that changes the mute is used for input or output of the Save Render. TypeScript confirmed the rejection of related Render and the preservation of independent Render. In Windows, the TypeScript Build and 14 tests and Python 12 tests passed. In Python, the counter-test and related Render reproduction with non-free Render continues.

<a id="素材のみを記述するaudio-modelでcomp選択を保存"></a>
## Save the comp option in the Audio Model to describe only asset.

The candidate tested and retained the asset declaration of the Audio Model in the OSTFP and switched between two Comps and re-readed them. Only the Visit that inherits the default changed and the output ZIP was fully in line with the expectations. In Windows, the TypeScript Build and 14 tests and Python 12 tests passed. The change in the Audio Model with Render continues to be reviewed. The following is to test the scope of the Save Render and the judgment of the old Render by choice changes.

<a id="複数audio-comp間の切替と有限visitを検証"></a>
## Change between multiple Audio Comp and check the limited Visit.

The same candidate changed the choice between two saved Comps that refer to the OSTFP asset. After re-download, only the Visit that inherits the default was switched to a new option, and the no-sound designation and the original Comp's clear designation were retained. The output mouth and re-calculated Manifest included expectations were fully consistent with ZIP. Windows has 14 TypeScript and 12 Python passed. The following is to check Render dependency and brightness when you change the storage options in packages including Audio Model.

<a id="候補ostfpの保存済みaudio-comp選択を更新"></a>
## Updated Audio Comp Selection for the Save OSTFP

TypeScript and Python have been saved to select and disable the Comp API. Check the original ZIP ID and update the Production selection and output mouth at the same time to re-calculate the Manifest hash. Windows's TypeScript Build and Focus Test, and 12 Python Tools Test were successful. The following is to check the switch between multiple Comps and the combination of independent limited Visit designations. Recovery Render production and re-calculation of dependent documents have not been implemented.

<a id="製品非依存の公開契約と対応台帳"></a>
## Non-dependent public contracts and accounting.

We searched for current SDKs, specifications, tests, and samples and verified that the product-specific API definitions were not in the current code. Remove the test description of product units from STATUS.json and unite SDK corresponding tables and samples into operating names. Past progress, history of changes and fixed 5.4 documents are kept as history. SDK’s run test was not done and the JSON’s download and differences were confirmed. Next is the common API to save the candidate OSTFP's Audio Comp choice.

<a id="audio-compの保存選択とミュートの不一致を特定"></a>
## Identify the storage choice of Audio Comp and the disconformity of the mute

The candidate who dismissed the choice of Audio Comp, made it possible to indicate the region's mute if only the output Region's mute is incompatible. In Windows, TypeScript and Python detected disintegration and accepted the counteract that set activeCompId and mute simultaneously. The frame-border exam in the shared test was also passed. The SDK API that enters the AudioComp choice is later.

<a id="候補audio-comp出力の1フレーム超過を検出"></a>
## Discover over 1 frame of the Audio Comp output.

After the candidate's Note split, he added only one sourceFrameCount in the saved Audio Comp output Region and updated the Manifest Hash for Production. Both Windows SDKs ⁇  the region-frame-window-outside-asset referring to the sourceFrameCount, and were able to obtain the original asset and Render asset in full byte. 12 TypeScript Focus and Python Tools Tests have passed. The audio editing and rendering are out of this subject.

<a id="候補ostfpのaudio-takescomps検査api"></a>
## Audio Takes/Comps Test API for OSTFP

Fixed 5.4 is also available to candidate Reader with the same selection and crop diagnosis. Windows TypeScript Focus Test and 12 Python Tools Test have succeeded. After the note division, the full bit of the Audio Takes/Comps diagnosis and the original asset/Save Render was ⁇ ined. The audio-Take editing and frame accuracy editing proof is followed.

<a id="audio-modelの適合性台帳から配布試験とサンプルを参照"></a>
## View the distribution exam and sample from the Audio Model Compatibility Book.

Audio Model's bookbook added references to source tests, isolated distribution audits, independent verification of evidence, and use cases. Windows book checking was successful. CI 46268141732's native jobs succeeded in both OSs and the distribution jobs are running at the time of confirmation. The following sound verification includes the frame limit after Takes/Comps editing, the freshness of Render stored, and the original asset stored.

<a id="候補audio-modelの診断サンプルを追加"></a>
## Add a diagnostic sample of the candidate Audio Model

I added examples of reading the diagnostic location and reserve Render of the Production document in CLI and TypeScript and Python API. In Windows, both languages have been recorded with normal candidates. The diagnosis order of the missing mask and window was confirmed by an existing abnormal system test.

<a id="audio-modelの配布cli検証を成果物に保存"></a>
## Audio Model Distribution CLI verification is stored in results.

The logs that confirmed the reserve and original preservation of both CLI's STFT diagnosis and dependent Render in isolated distribution include the report and CI outcomes with the byte manager and SHA-256. I checked the log output in the Windows source test. Independent verification accepted the correct test report and refused to change success records and log content. The new isolation distribution is not confirmed.

<a id="stftのマスク窓素材を独立に診断"></a>
## STFT’s mask and window asset is independently diagnosed

If the structure of the expression is active, the diagnostic API will test each and every one of the same expression masks and windows. With an asset byte existing and no binding, Windows's TypeScript and Python CLI returned two diagnoses in order and retained the dependent Render for the first diagnosis. The end code 1 and the full retention of the input were also matched.

<a id="不正なstft素材idにも参照位置を付ける"></a>
## You can also use the false STFT asset ID.

Check the asset ID of the mask and window with existing sub-identification rules, and when failing, link the location to the field. In Windows, both SDKs returned the same diagnosis to a false window ID. Just earlier CLI format identification and short-window asset isolated distribution tests were successfully tested with CI 46267371324, as well as Ubuntu macOS.

<a id="stft窓idの宣言欠落と素材未束縛の診断を区別"></a>
## STFT window ID declaration deficiency and asset unbinded diagnosis

If the window is asset, the windowAssetId must be, and if the window is integrated, the existing contract to be missed. In Windows, both the candidate scheme and SDK rejected ID failure and SDK returned SDK.INVALID_MANIFEST to stft/windowAssetId. There was an ID and there was no asset binding, and the counter to return SDK.UNRESOLVED_RESOURCE was also ⁇ ined. The isolation distribution is not confirmed.

<a id="配布audio-model-validatorの形式判別を検査"></a>
## Distribution Audio Model Validator

The isolation npm wheel CLI test is fixed 5.4 and the candidate returns their scope, and the Manifest draft is tested to refuse in format-detection. In Windows's source CLI, both languages JSON and end code matched three cases. The distribution is not confirmed.

<a id="validator-cliでaudio-modelの診断と保留renderを取得"></a>
## Get Audio Model Diagnosis and Render with Validator CLI

TypeScript and Python CLI have added --audio-model --auto. In Windows, fixed 5.4 and the normal case of the candidate, and the length of the window asset were tested for the wrong candidate. In unusual cases, the diagnosis, retention and end code 1 coincided and the input ZIP was kept. Added to the focus test used in isolation distribution CI.

<a id="候補audio-modelの診断apiとstft素材の位置"></a>
## Diagnostic Audio Model API and STFT asset location

TypeScript and Python have added a candidate OSTFP Audio Model Test API. STFT asset’s length, limitation and bandage failure was linked to the reference field position. In Windows, both SDKs distinguished the assetId of the mask and the stft/windowAssetId of the window and returned the same position in the Production document in contrast to the lack, length and unlimited values. The outcome of the distribution is not confirmed.

<a id="候補stftの窓係数とマスク係数の範囲を区別"></a>
## Difference between the window factor and the mask factor range.

Added a counterfeit with the properly packed asset, clarified bonding and Render pin. Windows's TypeScript and Python accepted the negative, one or more limited window factor, and rejected the unlimited size of NaN and negative in SDK.INVALID_MANIFEST. TypeScript complies with the full byte of the window asset. The candidate standard clarified the limitation of window factors and the difference in the range of masks. The isolation distribution is not confirmed.

<a id="audio-modelの同梱先production版を生成スキーマで明示"></a>
## Audio Model's Production version is generated in the scheme.

Updated the Production 0.5.0 reference in the generated Audio Model description to the inventory’s target version, 0.8.0-draft.1 for the draft and 0.8.0 for the candidate. Audio Model itself remains 1.0.0 with the same structural constraints. The inheritance inventory records the wording change. The public layout check verifies the candidate version. On Windows the draft inventory, TypeScript candidate conformance and compilation of 15 candidate schemas passed.

<a id="候補の共通識別定義をソースと照合"></a>
## Identify the candidate’s common definition of source.

Even if the list of public scheduled layouts is correctly updated, schemes that have changed the definition of SHA-256 to 32 digits will refuse in accordance with check-out. I have verified this contrast in Windows and the TypeScript candidate matching test. In addition, with the isolated distribution of Ubuntu and macOS of CI 46266033302, the proof record and matching of both SDKs of the prepared route CLI passed.

<a id="候補の識別情報スキーマから草案証拠のルートを除外"></a>
## Identification of the candidate information scheme except for the proof routes.

Candidateevidence.schema.json retains a common definition of identification and job identification information and does not accept the draft evidence documents on the route. The reason is that the current candidate reference is limited to pieces, and the candidate's evidence documents must follow package-evidence.schema.json. The draft creation and reference pieces and the documentary version of SDK will be ⁇ ined. Windows has 15 schemes in public schedule and both SDK candidate exam formats passed. The old distribution report also passed independent verification.

<a id="候補の公開スキーマ対応表を配布目録と照合"></a>
## The candidate's public schema corresponds to the distribution catalogue.

The publication of the 10 candidate schemes listed the audio model, transition history, and additional definitions of identification information that were leaked from the table. Explain the differences between the add-on definition and the document role of the Manifest, and verify that the corresponding tables published files are fully consistent with the directory in the compliance scan. The compilation of 15 schemes included in the book check and public planning in Windows was successful.

<a id="配布報告で準備済み経路cliの個別証拠を照合"></a>
## The distribution report is prepared for the individual evidence of the CLI route.

The isolation npm wheel added success markers to each CLI test. Two reports are verified both in production and independent verification. Windows confirmed the revision of the old reports and the acceptance of both test reports, and the refusal of the test reports without Python side. The new isolation distribution is being implemented.

<a id="配布validatorの不正な準備済みセッション拒否を試験"></a>
## Distribution Validator's Illicit Prepared Session Refusal Test

He only changed the score head in the snapshot and added candidates that updated the Manifest document SHA-256 to the CLI test. Windows source CLI confirmed the full preservation of the same SDK.STALE_ARTIFACT, end code 1, input ZIP. The outcome of the isolation distribution is waiting.

<a id="validator-cliから準備済み経路を取得"></a>
## Get a prepared route from Validator CLI

Added the Validator in TypeScript and Python --prepared-session-route --auto. In Windows, normal candidates, no sessions, and unlawful snapshots JSON and end code matched both CLI. Added the acceptance case to the CLI test of isolation npm wheel.

<a id="3環境の準備済み経路の配布証拠をsdk対応表へ反映"></a>
## 3 Environmental prepared route distribution evidence to the SDK response table

At 8981e2c's CI 46264950631 both the isolated distribution and native candidate jobs passed by Ubuntu and macOS. Prepared routes consistent, fixed 0.7 projections, C++ starts including Visit and the output of all routes. The ID of the public proof results for both OSs is 15311483340 and 15311334403. It reflected the Windows isolation distribution report and both OS jobs to SCOPE.json.

<a id="windowsの隔離npmwheelで準備済み経路を確認"></a>
## Windows Isolation NPM Wheel Check the Route Ready

Clean 8981e2c made in Windows npm wheel isolated installed and distributed audit sdk-distribution-hJZsOw passed. The prepared route consistent, fixed 0.7 projected after no candidate route, CLI, confirmed the re-generation of the candidate journey and public layout. Independent verification also agreed with current reports and source committees, and the identifier of results. The CI 46264950631 Ubuntu and macOS native jobs are also passed.

<a id="準備済み経路apiを配布適合試験に追加"></a>
## Prepared route API to distribute the appropriate exam.

The candidate scheme verification used by the distribution audit was added to the test that typescrypt and Python's prepared routes were consistent and that there was no candidate routes after the fixed 0.7 clearly projected. The candidate verification formula using both SDK sources and Ajv 8.17.1 in Windows passed and compiled 15 schemes. The new test on the isolation npm wheel is waiting for CI.

<a id="typescriptpythonの準備済み経路全体をsdk間で照合"></a>
## TypeScript and Python all-prepared routes between SDKs.

In addition to visits and attachments, all Visit zones and part settings were also compared in JSON and verified consistency in Windows. Although Python's return value was edited on the call and side, the following achievements remained the original path. I added the same comparison to the same.

<a id="typescriptpythonの準備済み経路api"></a>
## TypeScript and Python API.

Keep the plan ID, Visit ID, Start attachment from the snapshots verified at the time of downloading and return the existing Score path at the time of calling. Build TypeScript in Windows and checked the start attachment 1 with both SDKs, path consistency, session-free return value. I was not confirmed.

<a id="分散セッションがない候補でもscore経路を保持"></a>
## No distribution session candidates even keep the score path.

We added candidates without session with the same score to the shared exam. Windows's C++ returned no prepared pathway, and the Score Summary was completely consistent with the case of a session. TypeScript and Python also confirmed the consistency of limited routes from Score. Rust and OS are not confirmed.

<a id="cの準備済みセッション経路で全visit区間とパート設定を照合"></a>
## C++ prepared session path to match all Visit areas and part settings.

The CLI route output includes the entire area and part settings of the limited Performance Plan. In Windows, all candidates without compressed, deflate re-save and listed matched with the Score Summary, and the JSON path before re-save was also fully matched. We do the same comparison with the same.

<a id="cで検証済み分散セッションのvisit経路を取得"></a>
## Get the Visit route for C++ verified disseminated session

From the candidate OSTFP’s verified session, we added an API that returns the attachment of the limitedPerformance Plan and StartVisit. The area is common with the existing Score Summary. In Windows, without the list, it was confirmed that the Visit listed in reverse sequence was ordered and started add-on 1. The OS separate CI will also check the CLI of the ready-made route in re-save version.

<a id="準備済みセッションの空の名簿と権限担当者の欠落を拒否"></a>
## Rejection of the vacant list of prepared sessions and the lack of authorized representatives.

Recognizing the abuse of the list, and if clearly stated, the existing candidate agreement, including the authorized representative, was listed in the transition draft. Windows TypeScript, Python and C++ confirmed the rejection of both contradictions. Rust and OS are not confirmed.

<a id="参加者名簿を省略した準備済みセッションも受理"></a>
## The list of participants was missed and the session was also accepted.

Added candidates except any participants to the shared exam. In Windows, TypeScript, Python and C++ are accepted, and in Rust it is tested by CI that it will be the same Visit path as a candidate with a clear list. Added closed form refusal counterfeit, CI 46263894337 succeeded in the Ubuntu macOS native job.

<a id="pythonで共有の準備済み分散セッションを検証"></a>
## Check a shared ready-distributed session in Python

I confirmed the normal candidate downloads and 5 cases refusal in Windows. The objects include the additional fields to the Score Manager, Visit, Responsible Track, Snapshot and Score ID. The same test of Ubuntu and macOS has been added to CI. Immediately prior changes, the CI 46263894337 is running at the time of confirmation.

<a id="crustの準備済みセッション検証を候補スキーマの閉じた形に合わせた"></a>
## C++/Rust prepared session verification matched with the closed form of the candidate scheme.

The candidate’s session-snapshot and Score identity added a test that does not allow additional fields. In Windows, C++ and TypeScript accepted normal candidates and refused to add unknown fields to each of the layers. Rust and OS are not confirmed.

<a id="cで分散セッションの参加者と担当trackを検査"></a>
## C++ to track the participants and responsibilities of the disseminated session.

Check the prepared candidate’s participant ID, type, authority representative’s membership, the presence and reproduction of the responsible Track. In Windows, C++ and TypeScript accepted normal candidates and rejected allocations to non-existing Track. Additional tests for Rust and OS are not confirmed. The event is out of this subject.

<a id="cで準備済みセッションのvisit参照を照合"></a>
## In C++, you will be able to see the visitor’s session.

Use the Score Summary’s limited Performance Plan to check the visit membership that the session has specified. They accepted normal candidates on Windows and rejected the candidates that were replaced by an unknown Visit while keeping the Score Manifest integrated. TypeScript also rejected the same candidate. Additional tests for Rust and OS are not confirmed. The following is the participant and tracker.

<a id="cで準備済み分散セッションのscore参照を照合"></a>
## In C++, you will be able to see the scores of the dispersed session.

The candidate matchs the length of Prepared Distributed Session 0.1.0 version, state and document and modified ID and Score SHA-256 . Although they accepted normal candidates in Windows and re-calculated Manifest's document hash, the Score chief rejected different candidates. TypeScript also refused the same contrast. Rust and OS are not confirmed. The C++ Visit route and the participant’s contact is a subsequent work.

<a id="sdkの素材解決契約をapiリファレンスに反映"></a>
## SDK’s asset solution agreement reflects API reference

The DSP factor, for example, added to the API reference a document reference by ZIP membership and Manifest's three elements. The clearly unlinked shared counterfeit passed through the Ubuntu-macOS native job of CI 46263123489. Fault-binded CI 46263297835 is running at the time of confirmation.

<a id="dsp素材が別素材に誤って束縛された候補を拒否"></a>
## DSP asset rejects the candidate that was wrongly bound to another asset

Added an asset with another SHA-256 in the same length and media type and replaced only the bonds. Windows's TypeScript and Python were candidate readings, while C++ returned SDK.INVALID_MANIFEST with asset receipt after passing the Score reference link. Rust and OS are not confirmed.

<a id="素材の直接取得と文書参照の違いを規格草案に反映"></a>
## The difference between the direct acquisition of asset and the document reference reflects in the standard draft.

The asset bonds of the candidate transition draft listed the portative DSP factor case and the reference settlement agreement if no bonds were made. There is no change in schemes and SDK behaviors. CI 46263010073, the Ubuntu-macOS native job was successful, confirmed by Python’s factor gain, length disconnection, and C++’s default version. Explainless OS separate tests are confirmed at CI 46263123489.

<a id="zip内に存在する素材の暗黙解決を検査"></a>
## Check the secret solution of assets within ZIP.

He kept the asset, declaration and hash of the DSP factor and added a shared counterfeit except for Manifest’s explicit binding. In Windows, TypeScript and Python opened the package and read the asset directly, but refused to resolve the document reference. The asset declaration in C++ returned the SDK.ASSET_NOT_FOUND. Rust and OS another additional exam awaits CI.

<a id="pythonでも共有候補のdsp素材を照合"></a>
## In Python, the DSP asset is shared.

In Windows, Python SDK obtained all 8 bytes of the factor from the clear bond of the shared candidate and rejected the candidate with different lengths on the document side in SDK.INVALID_MANIFEST. The same test was added to the CI of Ubuntu and macOS. In the C++ download case for Windows, Deflate re-save version also matched the SHA-256 factor.

<a id="portable-dsp素材のos別検証とdeflate版の照合"></a>
## Portable DSP asset OS verification and default version.

At CI 46262537957, all the candidates and distribution jobs for Ubuntu macOS were successful. In both OSs of CI 46262741994, the original job coincided with the asset digest of C++ and the asset full byte of Rust. Additionally, the same C++ test was applied to the existing Deflate re-save version. The results of the Deflate Asset Edition are not confirmed.

<a id="dsp素材宣言の長さ不一致を照合"></a>
## DSP asset declaration length disconnect

The DSP document only changed the length of the factor asset and re-calculated the Manifest document SHA-256 . The candidate for TypeScript in Windows Reader refused. The C++ document reference link was rejected by SDK.INVALID_MANIFEST when the declaration asset was obtained. Rust and other operations are checked by CI.

<a id="候補portable-dspの宣言素材をsdk間で照合"></a>
## Candidate Portable DSP declaration asset between SDKs

The share candidate added an asset factor of 8 bytes and a clear bond. The asset byte before transition in Windows's TypeScript matched, and the SHA-256 received by verifying the asset declaration and binding on the side of the document in the C++ example matched the expectations. Rust's exam added a full bit score. The previous CI 46262537957 is running at the time of confirmation. The interpretation and implementation of the DSP graph is outside of this verification.

<a id="候補ostfpのportable-dsp本文版を照合"></a>
## Posts in Portable DSP of OSTFP

Added a Portable DSP document with a Production reference to the shared candidate. In contrast, only the version of this article was returned to the old version, and the Manifest document SHA-256 was re-calculated. In Windows, TypeScript and C++ accepted normal candidates, and this version rejected the disconnected candidates with SDK.INVALID_MANIFEST. Rust and OS are not confirmed. The following is to check the download response range, including the candidate’s DSP graph and asset.

<a id="候補ostfpのproduction依存の対照試験"></a>
## Candidate OSTFP's Production Dependency Controversy Exam

Expression only changed the Production SHA-256 and added a counter that re-calculated Manifest’s Expression Hash. Except for the Package Evidence documents, the Evidence is divided into incompatibility. In Windows, TypeScript candidate Reader and C++ co-packed documents have rejected both the old Score modification and Production dependency disconnection in SDK.INVALID_MANIFEST. Rust and other operations are checked by CI. Next, add a Portable DSP unique counter.

<a id="候補ostfpのc同梱文書照合"></a>
## C++ of the OSTFP candidate document.

The C++ clear verification API combines the candidate OSTFP’s Production Session, Musical Expression, Portable DSP version and Score references, and also tests the declared Production dependency. While accepted the normal example of typecrypt generating in Windows and updated the Manifest hash, the Expression reference modification rejected the old example. Ubuntu MacOS’s CI and Portable DSP are unconfirmed. The following is to add Production dependency disconnections and Portable DSP contrast to the shared test.

<a id="製品非依存の方針を開始手順と適合試験に反映"></a>
## Product non-dependence policy reflects the initiative procedure and conformity test.

The current SDK, standard and sample CI confirmed that there is no Studio-indicated public gateway or integration pathway. The start-up and development plans were combined with the common API policy, widespread the test name of untransparent expansion data. The following is the candidate’s OSTFP C++ package document reference verification.

<a id="cとrustの候補読込の検査境界を明確化"></a>
## Explain the test limit for C++ and Rust candidate readings

The C++ read implementation was verified and distinguished between the Manifest and Score members and the Expression’s own Score modified reference and the Production dependence. Rust README added the procedure to generate and place the counterpart of shared ZIP and old modified references. Only changes in documents, no additional exams were conducted.

<a id="sdk間の候補ostfp試験に古いexpression改訂参照を追加"></a>
## Add an old Expression modified reference to the candidate OSTFP exam between SDKs

With the counter-ZIP of TypeScript generated, I changed only the Score modified reference for Expression and updated the SHA-256 document for Manifest. TypeScript was rejected in SDK.INVALID_MANIFEST. In Rust, after passing the same ZIP membership agreement, it added a rejected test with the partner agreement API. Windows creation, TypeScript running and Rust type testing are successful. Rust is waiting.

<a id="別sdk生成の候補にproductionとexpressionの依存を追加"></a>
## Add Production and Expression Dependency to the SDK Generation Candidate

Added Production and Expression to the common candidate OSTFP created with TypeScript, and linked Score's document ID, modified ID, and Expression's Production SHA-256 to real files. Creating designs and candidates in Windows and typescrypt re-read successfully. Rust added both roles and candidate pin tests to the interoperating test. Rust is verified by CI.

<a id="rust候補expressionのscore識別子を対照"></a>
## The Rust candidate confronts the Score ID for Expression.

ScoreHash and Production dependency matched candidates, to explain the documentId and revisionId consistent examples, each changed the refusal examples. Windows Rust 1.85.1 has passed the test type and warning test. Additional controls will be verified by OS separately CI.

<a id="rust候補expressionの版照合がubuntuで通過"></a>
## Rust candidate expression version passes through Ubuntu

In CI 46261271965, the Ubuntu native job passed the Rust single test and the TypeScript generating candidate read. Candidate Expression includes the text version, the score pin version, and the full byte matching case of Production dependency. MacOS Native Jobs is waiting at the record time.

<a id="rust候補文書の版とハッシュ検査を台帳に接続"></a>
## Connect the version of the Rust candidate document and the hash test to the bookbook

The candidate Expression's text version, Score pin, and Production full-bit verification were explained to Rust README, adding references to the subject single exam from the corresponding book. The 19 classifications and fixed 89 files of the bookbook have been checked. C12829b's CI 46261271965 is in waiting at the time of confirmation.

<a id="rustの候補expressionに対するscore版の対照を追加"></a>
## Rust's Candidate's Score Version to Expression

In addition to any version of this post, the Score Hash is right but only the Score Pin version added 5.4.0 input. The test and warning tests of the whole type with Rustc 1.85.1 on Windows were successful. The link and execution are checked by CI.

<a id="rust候補readerの文書版不一致の対照を追加"></a>
## Rust Candidate Reader's Documentary Version Disconformity Controversy

The candidate Expression 1.1.0 Manifest declaration added a case of internal testing with only version 1.0.0 of this article, keeping the score and production hash. Windows's Rust single test was not conducted in this session. Check out the Ubuntu and MacOS off-line Cargo test.

<a id="crustの候補読込を現行ci証拠へ更新"></a>
## Update C++ and Rust candidate readings to current CI evidence

The native CI of Ubuntu and macOS confirmed that the C++17 candidate ZIP, SHA-256 and Rust 1.85.1 single test and separate SDK generation candidate readings were carried out. The reference to both languages of SDK/SCOPE.json was updated to the same b30cd83 and OS separate jobs. The scope of the recording and distribution is not added.

<a id="sdkの機械可読対応表を新しい隔離配布へ更新"></a>
## Updates the machine-readable SDK response table to a new isolated distribution

SDK/SCOPE.json Windows distribution proof updated to clean b30cd83 report format 1. In addition to existing operations, it reflects the scope of verification of STFT, EditPlan, Render transfer reserves and DSP supplement documents. The current form required and -scope combined to match real distribution, source, runtime, and candidate layout. The official version of the statement is not implemented.

<a id="現行の配布ciで報告形式版を必須化"></a>
## The current distribution of the ICI report form is mandatory.

We have added the independent verification of the current CI --require-current-report. We have confirmed that we accepted the conserve results of Form 1 in Windows with commitment and that the old reports without the version fields are accepted in normal verification, and that the current format will be refused if required. The result of the change is not confirmed.

<a id="形式版1の配布報告の拒否条件を照合"></a>
## Rejection of the form 1 distribution report

With a copy of Windows's isolated distribution results, it was confirmed that the contradictions of unreserved report formats, failure to match logs, not-execution declarations and candidate evidence were rejected by each different diagnosis. The null contract of the report not conducting the candidate exam also added to public policy. Real packaging and original results have not changed.

<a id="報告形式1のubuntumacos配布ciを確認"></a>
## Report Form 1 Confirm Ubuntu MacOS Distribution CI

B30cd83's CI 46260206599 passed both OS's isolated distribution and native candidate exam. Checked the results and uploaded, and recorded the results ID in the status book. Downloads outside of CI are not performed. Updated the distribution verification link for public policy.

<a id="形式版1の隔離配布監査と独立再照合が通過"></a>
## Form 1 is a separate distribution audit and independent re-connection passed.

We created npm and wheel from clean b30cd83 in Windows, and performed the isolation distribution, draft and matching test, travel test and candidate layout reproduction. Sdk-distribution-DeQL93 format 1 report was verified with a commitment assignment in a separate command and re-connected the IDs of directories, logs, and distributed files. Ubuntu and macOS committee CI results are not confirmed.

<a id="配布監査の候補証拠の必須項目を機械検査"></a>
## Providing the necessary items of the candidate proof of the distribution audit.

The new distribution report was formally added to version 1 and requires a scheme list, log, public directory and reproduction directory, and return exam when the candidate triumphed. The controversy to add a format version to the copy of existing Ubuntu CI results passed and refused to cut the record of the reproduction directory. The distribution of the new generator is not confirmed.

<a id="公開候補配置の再生成と版付き識別子の運用"></a>
## Reproduction of public candidate layout and the operation of the edited ID.

The directory generated two times from the source of f145522 to separate output points was completely consistent. 15 schemes and standard materials of both sides were combined with the same directory and work tree. The linking of the catalogue to the official publishing committee and the preservation of the identified person reflected in public policy. Official publication to the outside is not carried out.

<a id="候補audio-modelのcommon参照を固定54に照合"></a>
## Common reference for the candidate Audio Model is fixed 5.4.

The public layout verification included STFT window asset ID, STFT extension, and EditPlan unresolved object ID. The window asset ID reference was converted to the same Common Extensions, and the directory hash also refused to update the counterfeit. Windows candidate matching exam passed. No changes in implementation of the SDK and isolation distribution is not confirmed.

<a id="候補coreの継承参照先を公開配置で照合"></a>
## The Core's heritage reference is placed in public position.

The candidate Core’s Music Model, Notation, Interchange and Special Tracks references were added to a test that matched the fixed 5.4 corresponding ID. Notation turned to the existing Interchange, and the directory hash also confirmed that it would refuse the counterfeit updated in Windows's candidate matching test. The distribution is not confirmed.

<a id="継承スキーマの完全バイト固定を検証"></a>
## Verify the full fixation of the inherited scheme.

Fixed 5.4 Common scheme replaced the modification with a vacuum and added a contrast that integrated JSON value, file length and post-updated directory hash. The public candidate placement verification was refused due to hash disagreement with 5.4 fixed bills. Windows candidate matching exam passed. This isolation is not confirmed.

<a id="候補スキーマ識別子と配置の対照を追加"></a>
## Add a candidate scheme identifier and layout contrast.

The Manifest Scheme only changed the catalog ID and added the contrast to change the layout and different IDs as it integrated the scheme’s ID, catalog and bythash. Repeat the candidate public layout in Windows and pass the candidate scheme conformity test. The isolation distribution is not confirmed.

<a id="候補スキーマ識別子の割当根拠を決定記録に追記"></a>
## Add the basis for the assignment of the candidate schema identification to the record.

The version-based candidate URI and the 5.4 hereditary scheme that does not change the content have explained the treatment of the original ID and full byte retention. Play the candidate layout in Windows and checked 16 files and 15 schemes off-line compilations. Official ID adoption and publication is not implemented.

<a id="移行書き出し拒否の隔離配布証拠を公開方針に反映"></a>
## Refusal to dissolve distribution evidence in public policy.

CI 46259222972 was successful in all four jobs of both OS isolated distribution and native candidates. Unknown Production extension recorded as verified the writing refusal and uncreated output retention. The latter contrast of the existing output protection was distinguished as a Windows test. In the formal version of the condition table, we refer to each other the response of the candidate public scheme and documentary version.

<a id="移行保留時の出力保護を対応表へ反映"></a>
## Response to the transfer reservation output protection.

Both Windows Converter tests were reflected in the corresponding table and status book. They distinguished the I/O protection during transition and the evidence of audio model downloads and recorded the sound re-configuration as uncertain. CI 46259222972, including the previous rejection of writing, is being separated distribution at the time of recording.

<a id="移行保留時に既存の出力先も保持することを確認"></a>
## Make sure that the existing output is kept during the transfer reservation.

In the unknown extension remaining save Render transition, in addition to the output point not created, if you specified the existing file, both Converter confirmed that the byte column and input ZIP will be retained. The Windows test was successful. The previous CI 46259222972 both OS native successfully, and distribution is running at record time.

<a id="状態台帳の残作業を製品非依存の条件に整理"></a>
## Setting the stock of the product under conditions of non-dependence.

The present status book has been removed from the description as a condition for incorporation into specific products. Keeping past test records, independent hosts interoperation, score meaning verification, and reproduction verification were listed as remaining work. Difference with JSON. CI 46259222972, including written refusal at the time of transfer reservation, is running at the time of recording.

<a id="移行保留時のconverter出力契約を記録"></a>
## Record the Converter Output Contract at the time of transfer reservation.

The plan, which will be reserved with unknown extension even after the re-publishment designation, passed four jobs on the CI 46258978642 of Ubuntu and macOS. The final value and standard output of the migrate-draft confirmed in the subsequent Windows test, JSON, was reflected in the manual and corresponding table. Additional distribution of cases of rejection is not confirmed.

<a id="未知拡張が残るconverter書き出しの拒否を照合"></a>
## Unknown extension remains with the rejection of conversion.

If the unknown extension remains even when the Save Render is specified to be re-edited, the migrate draft of both converters returns the same blocking reason in JSON and confirms that the original ZIP is not created without creating output. The Windows Audio Model test was successful. Additional distribution of contrast is not confirmed.
