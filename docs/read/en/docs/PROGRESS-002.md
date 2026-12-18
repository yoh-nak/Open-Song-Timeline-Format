<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-002.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-002.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-002.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-002.md)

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

[All entries](PROGRESS.md) · 101–200

<a id="2026-11-27--m5のdistributed-session開始停止検証"></a>
## 2026-11-27 — M5 Distributed Session starts and stops

- See the starting location, instant stop and state modification of Distributed Session 0.7 and check the all Visit sources range and accumulated Tick within the limited plan with both SDKs. Start and stop from ready-made snapshot will match the authorized representative of the host side, the full work ID of the original document, gradual modifications, the clock and location at the start.
- Node 24.19.0 has passed 27 sources. The second Visit has confirmed the starting location, the unusual Visit, the order of start and stop, and the permission failure. Python running, typescrypt formal testing, clock synchronization and playback testing have not been carried out.
- The following is the Visit switch and the continuity of the clock.

<a id="2026-11-27--m5のdistributed-session試作スナップショット"></a>
## 2026-11-27 — M5 Distributed Session Test Snapshot

- Refer to the original Distributed Session 0.7 Score pin and the initial state and added external snapshots to both SDKs. Exact Score ID, Score Document and Modified ID, Limited Plan specified Visit and Source Range check. There is no re-binding or re-initiation of the old event.
- Node 24.19.0 has passed 27 sources. Examples confirmed the refusal to retain external JSON byte, score identification consistency, non-existent Visit and modified values. Python is running, typescrypt formal testing is not performed.
- The following is the full examination of the limited plan and the trial contract for the status transfer that requires authority.

<a id="2026-11-27--m5の採用サンプルとdistributed検討"></a>
## 2026-11-27 — M5 adoption samples and distributed considerations

- `examples/sdk/draft-adoption.mjs` and `draft_adoption_replay.py`Added the implementation procedure. Reuse the same SQLite and full byte input created with TypeScript from Python.
- With the source running of Node 24.19.0, the production of the case package, candidate adoption, re-selling by the same ID, confirmed the current ZIP and candidate ZIP consistency. It is not possible to verify the Python runtime locally, and it is not possible to verify between Python and SQLite languages. TypeScript is not tested.
- Distributed Session 0.7 has examined the Score ID and status modifications for Snapshot Event. The history of the previous event and the explicit creation of the new session were listed in the test standard proposal. The new Snapshot verification agreement will be implemented.

<a id="2026-11-27--m5の試作候補採用"></a>
## 2026-11-27 — The M5 test candidate.

- We added API that clearly adopts differentiated candidates in both SDKs. Save the full ZIP and recruitment records at the same time in the existing conditioned checkpoint store. The original ZIP identifier and the store modification are combined, and the same recruitment ID re-send is combined with the original, candidate and result identifier.
- Node 24.19.0 has passed 27 sources. In SQLite confirmed the response loss after reading link, re-connection after re-transmission, the rejection of different results of the old ZIP and the same ID, the candidate ZIP's full byte was confirmed. Python running and typescrypt formal testing have not been carried out.
- The next is to set up the sample of the employment workflow and checkpoint compatibility verification and move to the remaining native profile transfer.

<a id="2026-11-27--m5の生成候補パッケージ差分検証"></a>
## 2026-11-27 — M5 Production Candidate Package Difference Verification

- Both SDKs have added APIs to check the members' identity, including Notes Difference, Manifest Admissible Changes, Score/Production Pin and other bytes, assets and history. At the time of adoption, the current ZIP identification and atomic switching conditions were listed in the test specifications.
- Node 24.19.0 has passed 27 sources. Admissible Note changes and Production pin updates, unrelated Manifest title changes and Production text changes have been checked. Python running and typescrypt formal testing have not been carried out. Recruitment operations are not implemented.
- Next, we compare the former ZIP identifier and implement the behavior of a permanent store contract that switch to a candidate and when re-sending.

<a id="2026-11-27--m5の生成候補note差分検証"></a>
## 2026-11-27 — M5 Candidate Generation Notes Difference Verification

- See the Note structure in Core 5.4.0 and check the Note difference in Score bound to the test results in TypeScript and Python. Combine the structure of the Track and Clip ahead and check the front-back of simple Notes changes in the request range and Clip range. Repeat the ZIP before opening during verification.
- Node 24.19.0 has passed 27 sources. Changes in the same note. `[0,480)` They are rejected and the end is consistent. `[0,560)` It was confirmed that it was revealed as an update. Python running and typescrypt formal testing have not been carried out.
- The following is to check the package differences and re-binding of dependent documents other than the Score, and define the prescribed conditions for the adoption.

<a id="2026-11-27--m5の試作生成結果束縛"></a>
## 2026-11-27 — The M5 test results are linked.

- 5.4 Generative Music 1.1.0 has added test results documents and schemes based on the original and output contexts of the candidates. In both SDKs, the requirements, the original and output contexts, the target ZIP match and the result document is created and verified. For the Notes Difference Test prior to adoption, the Score Tick area and the range after change were determined.
- Node 24.19.0 has passed 27 sources. The result of the document travel and the request re-series, the mixture of origin and output, the refusal of the same ZIP was confirmed. Python running and typescrypt formal testing have not been carried out. Score Difference Test and Recruitment are not implemented.
- Next, add the Note Difference Range Verification to both SDKs.

<a id="2026-11-27--m5の試作生成要求と書き込み範囲"></a>
## 2026-11-27 — M5 test generation requirements and scripture range.

- 5.4 Generative Music 1.1.0 requirements `baseContextId` And I refer to the semi-open Tick range and added a Schema for local trial generating requirements. In both SDKs, the full bits of the context, real Score PPQ, 1 existing Track, and the specified Tick range are bound to create and verify requests.
- Node 24.19.0 has passed 27 sources. Requirements have been confirmed, context JSON re-series, PPQ replacement, non-existing Track, Tick refusal to exceed the upper limit. Python running and typescrypt formal testing have not been carried out.
- The following is to implement the result document that bind the full bit of the verified demand and another output context, and to establish a contract to verify the Score difference before adoption.

<a id="2026-11-27--m5の外部証拠束縛検証"></a>
## 2026-11-27 — External evidence binding verification of M5

- With TypeScript and Python, we received top-limited external trial documents and added APIs that re-calculate and match the target ZIP, Score and any history identifiers. Keep the JSON job at the time of receipt. 5.4 Generative Music 1.1.0 `baseContextId`Based on the scope of writing, candidate output context, the requirements and results of the test standard draft was added.
- Node 24.19.0 has passed 27 sources. Test ZIP with fixed case 10 in history to maintain normal receiving bits, confirm the wrong identifier of ZIP, score and history, the claim of unauthorized values, and the refusal to exceed the document maximum. Python running and typescrypt formal testing have not been carried out.
- The following is to create and verify the test generation requirements using verified context in both SDKs, and to specificate the scope of writing and the contract of the result identifier.

<a id="2026-11-27--m5の新状態に対する生成再現性束縛"></a>
## 2026-11-27 — Production and reproductive bonds to the new state of M5.

- External testing documents. `OSTF-Draft-Evidence` `0.1.0-draft.1` Added part contract and JSON Schema. Calculate the full byte ID of the package and Score in both SDKs and create a generating context or claim of reproductivity. Any history reference is left with an independent ID and the initial value of reproductivity is `unknown` to do it.
- Node 24.19.0 has passed 27 sources. Test ZIP, which includes fixed case 10 in history, confirmed the refusal of current and history IDs, score IDs, initial values of claims, and non-existing history IDs. Python running and typescrypt formal testing have not been carried out.
- The following is to implement the verifier that corresponds to the real job of the bonds received from the outside on both SDKs and specificate the active requirements and result contracts.

<a id="2026-11-27--m5の生成再現性の履歴証拠"></a>
## 2026-11-27 — Proof of M5 production and reproductivity.

- 5.4.0’s Generative Music 1.1.0, Reproducibility 1.0.0 and fixed examples 09/10/12 were verified. The former context and the original claims remained in history, and the claims and evidence for the new state were required to be re-published. Both SDKs have added a clear reading API for dedicated blockage diagnosis and history projects.
- Node 24.19.0 has passed 27 sources. Fixed example 10 was opened from history and joined the original Score’s pin and archive ID. Independent ZIP upper limit and no existing history ID refusal, fixed case 09/10/12 re-release diagnosis confirmed. Python running and typescrypt formal testing have not been carried out.
- The following is to set the structure and entry agreement of the trial profile to create the context and claims for the new state.

<a id="2026-11-27--m5のexpression作例レポート移行"></a>
## 2026-11-27 — M5 Expression Example Report Transition

- Expression 1.0.0 `Report` with schema. `docs/MUSICAL_EXPRESSION.md` Referring to Section 9 and establishing the transitional conditions for the case report not referring to the proof asset. In both SDKs, you will test the interpretation, maping and line response and maintain the report byte and score music data. Expansion, implementation reports, and evidence asset reports are separate.
- Node 24.19.0 has passed 27 sources. Fixed case 03 case report and scores were matched before after the transition and confirmed the blocking diagnosis of cases referring to non-existent Mapping. Python has been added, but it has not been executed. TypeScript official testing and Expression execution were not performed.
- The following is to investigate the fixed examples of Reproducibility and Generative Music, and to determine the transitional conditions for the bond to the new state and the preservation of evidence of the original state.

<a id="2026-11-27--m5のdsp固定例と保存済み音声"></a>
## 2026-11-27 — M5's DSP fixed example and stored sound

- Portable DSP 1.0.0 `RenderAlternative` And I refer to fixed case 04.05 and added a pathway to keep any workcase document full-bit in both SDKs. In the DSP test transition, the bond and related ID have been checked. `unassessed`／`authored-fixture` Keep the sound connections.
- Node 24.19.0 has passed 26 sources. Converted fixed example 04.05 and re-readed and matched additional documents, original ZIPs, saved options and binding audio byts. Python is running, TypeScript is officially tested, and no sound assessment is carried out.
- The following defines the expression report and extension transitional conditions in fixed example 03 and expands the target range.

<a id="2026-11-27--m5のexpressionとportable-dsp移行"></a>
## 2026-11-27 — M5 Expression and Portable DSP Transition

- Expression and Portable DSP 1.0.0 `score` and `productionSha256` He inherited and implemented the reading and conversion of the 1.1.0-draft.1 trial to both SDKs. In the Manifest, the dependency document is first in line, and after confirming the actual work of the Production, the dependency document is replaced.
- Node 24.19.0 has passed 25 sources. In the example, we combined the score and production pins from both partners after the transition. The standard example 03 found that the Expression's confirmation items, the 04 additional documents, and the 05 DSP's confirmation items and the Additional documents prevent the transition. Python running, typescrypt formal testing, and real sound comparison were not performed.
- The following is to determine the transition conditions of recognized additional documents and saved render and eliminate the blocking factor of fixed cases.

<a id="2026-11-27--m5のproduction移行"></a>
## 2026-11-27 — M5 production transition.

- See the original scheme for Production 0.7.0 and test version. `0.8.0-draft.1` I have defined it. Update the Score version and SHA-256 version, Production version, Manifest's Production description and review output. Production with audioModel, host extension, and portable DSP reference continues to be transferred.
- Node 24.19.0 has passed 25 sources. Production only joined the new Score pin, Manifest's digest and former ZIP in the exhibition of the host extension. Python running and typescrypt formal testing have not been carried out.
- Then implement the version and references to Expression and Portable DSP and Production, and check it in a fixed case.

<a id="2026-11-27--m5の単体core移行とコンパニオン設計"></a>
## 2026-11-27 — M5 single core transition and partner design

- Both SDKs added read and convert the single Core test version 1. The Core 5.4.0 Song reference can be solved and update the version token if there is no asset declaration. The original line will also be kept.
- in 5.4.0 `schema/ostf-production-session-0.7.schema.json`、`schema/ostf-musical-expression-1.0.schema.json`、`schema/ostf-portable-dsp-1.0.schema.json` Pine confirmed and the score, Production, Dependent Companions, and Manifest's digest upgrades were listed in the transition contract proposal.
- The Node 24.19.0 `--experimental-transform-types` And the source solution hock passed 25 of both TypeScript test files. It confirmed the complete byte of the single score, re-loading after conversion, the rejection of the old and unresolved asset. Python running and typescrypt formal testing have not been carried out.
- The following is to define the Production test profile and implement Score pin transition in both SDKs based on a fixed case.

<a id="2026-11-27--m5の試作ostfp移行書き出し"></a>
## 2026-11-27 — M5 test OSTFP transition

- 5.4.0 Core/Manifest 1.4.0 was added to the both SDK conversion modules with API to convert to the original package of the first test version. If there is no partner, check the score reference and update only the version and the required bonds. The original ZIP is stored in a full-bit history and then re-check the written ZIP.
- The Node 24.19.0 `--experimental-transform-types` And the source solution hock passed 25 of both TypeScript test files. Other than the scaped version tokens, Score byts, former ZIPs, output identifiers were consistent and the output maximum exceeding and the obligatory asset lack was confirmed. We have added an example of Python. Python running and typescrypt formal testing have not been carried out.
- Next, add single core trial downloads and transitions to both SDKs and go to the active partner version and the PIN transition rules.

<a id="2026-11-27--m5のネイティブ試作ostfp読み込み"></a>
## 2026-11-27 — M5 Native Test OSTFP

- Manifest `2.0.0-draft.1` and core `6.0.0-draft.1` On the combination of both SDK dedicated download APIs, the inherited ZIP upper limit testing, score and asset bonding, history testing and full bit retention connected. The existing download API for 5.4.0 requires a traditional version. The Draft 1st Edition. `documents` Limit them to the air line.
- The Node 24.19.0 `--experimental-transform-types` And the source solution hock passed 25 of both TypeScript test files. Fixed case 10 opened the test ZIP, including history, and confirmed the refusal when the external ZIP, score, history matched the original job and history not declared. Python running and typescrypt formal testing have not been carried out.
- Next, only change the necessary points of the score and implement pre-processed written output that stores the original ZIP as a history in both SDKs. The official release is not completed.

<a id="2026-11-27--m5の履歴manifest検証"></a>
## 2026-11-27 — History of M5 Manifest verification

- Based on the 5.4.0 Manifest 1.4 and existing ZIP Pass Rules, test 6.0 version 1 history verification `sdk/typescript/src/native-history.ts` and `sdk/python/src/ostf_sdk/_native_history.py` Added to it. History ID, reservation name and active pass conflict, digest length,`migration.sourceHistoryId` Test the species they indicate. ZIP and active members' pre-examination was the responsibility of the calling party.
- The Node 24.19.0 `--experimental-transform-types` And with the source solution hack, both TypeScript test files were run and 25 passed. Fixed case 10 used the original ZIP to verify the correct history, pass collision, duplicate ID, reference faults and variations, lack of members, SHA-256 incoherences. Python running and typescrypt formal testing have not been carried out.
- Next, connect history verification to the download of the native test package with both SDKs and match the active members’ testing and full maintenance of the bits. The official release is not completed.

<a id="2026-11-27--m5の試作移行判定と履歴バイト照合"></a>
## 2026-11-27 — The M5 test transition and history of work.

- `spec/6.0/NATIVE_MIGRATION_DRAFT.md` Follow the first version of TypeScript. `sdk/typescript/src/conversion.ts`by Python. `sdk/python/src/ostf_sdk/_conversion.py` It added the Manifest 1.4.0/Core 5.4.0 test transition determination and the SHA-256 length of a single history member. If the test of the old version, the original package is not completed, the unresolved dependence, all additional document declarations will be ⁇  as a blocking factor.
- The Node 24.19.0 `--experimental-transform-types` and the source solution. `sdk/typescript/tests/bytes.test.mjs` It was done and 16 passed. Fixed case 10 history identifiers and the subject-out judgment of the company were also matched on source. Python running and typescrypt formal testing have not been carried out.
- Next is history ID consistency, active members and history pass conflict,`migration.sourceHistoryId` The reference point and type are tested by both SDKs. The original recording and official release is not completed.

<a id="2026-11-27--m5のネイティブ移行契約案"></a>
## 2026-11-27 — The M5 Native Transition Agreement

- The test effect Score and Manifest versions, the structure of history areas, the active pathway of profiles, the updating of the pins and the rules for the preservation of the original byte were drawn up. Added a machine-readable version list and part scheme for history fields.
- The full ZIP ID of fixed example 10 was used as a reference example. Official native scheme, converter, both SDK history verification, Python run and TypeScript formal testing have not been carried out.
- The following is to implement both the SDK test transfer judgment and history members verification. The official release is not completed.

<a id="2026-11-27--m5の単体core移行前検査"></a>
## 2026-11-27 — M5 single core transition pre-test

- In both SDKs, one OSTF obtains the original JSON, SHA-256 version and asset declaration. 5.4.0 reuse the existing metadata testing and Song reference testing. The old version keeps the declaration and clarifies the failure of asset uncertified and reference.
- Node 24.19.0 has passed 24 sources running. The return case confirmed the old edition of Core and OSTFP's original job, non-existing Song references, and the lack of mandatory external assets. Python has also added a response example, but it has not been run. TypeScript test is not performed.
- The following is the preparation of a transition agreement to deal with the native version of Core and OSTFP and the binding of history and profiles. The official release is not completed.

<a id="2026-11-27--m5のostfp移行前検査"></a>
## 2026-11-27 — M5 OSTFP Pre-Transition Test

- Both SDKs have been added to the original archive, SHA-256 length, declared profile asset and pre-transition testing that keeps blocking factors. Current Manifest 1.4.0 and Score 5.4.0 share ZIP displays to conduct existing asset binding tests, and other versions return to the declaration list.
- Node 24.19.0's source running confirmed the fixed example 12 and the original byte retention and testing range of the Manifest 1.3.0 and Score 5.3.0 declaration examples created. There are 23 tests. Python running and TypScript official build-type testing have not been carried out.
- Next, we add a single Core pre-transition test and a return example of the old version and dependency missing. The 6.0 native conversion is undefined and the formal release preparation is not completed.

<a id="2026-11-27--m4操作監査とm5互換性の根拠"></a>
## 2026-11-27 — Based on M4 operating audit and M5 compatibility.

- All 10 operations of Generation Exchange were combined with SDK’s public API, and the corresponding document described the scope of verification and the remaining work. It recorded the differences between the Manifest 1.3 description of fixed materials and the 5.4 standard and fixed example Manifest 1.4 to transitional design.
- If both SDKs do not have Job State's response ID, you will join Job, Digest, and Carson, and refuse if the explicit ID is incompatible. Node 24.19.0 has passed 23 sources running. TypeScript 5.9.3 has been denied access to the registry, and Python running has not been verified due to a lack of environment.
- The next is to implement the M5 pre-transition test that records the accurate combination of the original byte and profile, unresolved and unresolved dependence. The official release is not completed.

<a id="2026-11-27--m4の提供側ワーカー状態更新"></a>
## 2026-11-27 — Update of the M4 supplier side worker status

- Both SDKs combine trusted workers’ Job State to a permanent version and determine the start, progress and end in a row. The candidate list and the cancellation flag are updated only for dedicated operations, and the same re-sending does not continue the storage version.
- 23 source executions, including Node 24.19.0 and memory SQLite return examples, have passed. We added the same standard for Python, but there was no Python in the running environment. TypeScript official test command. `tsc` They stopped without finding.
- The M4 will have Python and the official building confirmation, transport certification implementation side confirmation, and interoperability of all routes. The following is to review each operation of M4 and the formal judgment of M5 in light of evidence. The official release is not completed.

<a id="2026-11-27--m4の提供側状態照会とキャンセル"></a>
## 2026-11-27 — M4 Offer status and cancellation.

- In both SDKs the host certified customer, job ID and request digest match to respond to permanent status. The future carcassols, cancellation refusal, receipt waiting, re-send, end differentiate and atomenically establish the flag of the initial receipt and the new order.
- Node 24.19.0 has passed 22 sources running. The owners have confirmed disagreements, future carcasses, refusal, permanent receipt, reproduction and edition competition. Python running and typescrypt formal testing have not been carried out.
- The following is the operations that the supplier's workers clearly advance the state, both SDK execution confirmation and M4 remaining work audit. The official release is not completed.

<a id="2026-11-27--m4の提供側候補公開コミット"></a>
## 2026-11-27 — M4 Offer Party Candidate Public Committee

- In both SDKs, place the candidate notification and result OSTFP in the following sequence of running jobs, adding the ID to Job State and atomically save it. Only after confirmation will return public and state job. The same candidate is re-sended and refuses to change the other client, the old version, and public order.
- Node 24.19.0 has passed 21 sources running. Used fixed examples to confirm joint storage, repair of the original notification, re-send, client separation, old version and order changes. Python running and typescrypt formal testing have not been carried out.
- Next, the status check and cancellation of the supplier are linked to a permanent state. The official release is not completed.

<a id="2026-11-27--m4の提供側submit応答と確定保存"></a>
## 2026-11-27 — M4 Supplier Submit Reply and Confirmed Save

- The acceptance and return of submit approved by both SDKs were linked to the preservation of joint check points. Confirmed stored or read-only stored only returns the response bit, competition and result missing do not return the response.
- Node 24.19.0 has passed 20 sources running. Not known results of writing, confirmed storage after response loss, competition for the old version, and the re-selling of the same job. Python running and typescrypt formal testing have not been carried out.
- The M4 remains with candidate publication of supplier transactions, polling cancellation of supplier processing, real transport and interoperability verification. The following is to implement the confirmed preservation of candidates and Job State. The official release is not completed.

<a id="2026-11-27--m4の提供側保存版間の遷移照合"></a>
## 2026-11-27 — M4's supplier side stored version

- In both SDKs, the joint checkpoint is combined with the current permanent version and then replaced by a version comparison. Maintain the previous key, Request ID, disabled, loss of status, storage history, and candidate ID. He also refuses to remove unfinished jobs.
- Node 24.19.0's source running passed 19 cases and progressed with additional return cases, version competition, turnback, non-final disadvantage, and cancellation of disadvantage were confirmed. Python running and typescrypt formal testing have not been carried out.
- Submit re-transmission and candidate publication response to permanent transactions and review the release requirements for M4. The official release is not completed.

<a id="2026-11-27--m4の提供側共同チェックポイント"></a>
## 2026-11-27 — M4 Offer side check points.

- In both SDKs, the equality log, the former Submit and request OSTFP, Job Snapshot, candidate notification and result OSTFP make one stored data. Re-examine the bonds before and during storage and identify the current candidate list and the defects of the entity. The existing version is replaced by a comparative storage.
- Node 24.19.0 and SQLite confirmed the rejection of candidate deficiency, version competition, reopen, Submit re-transmission and the result of ZIP's original byte retention. Python running and typescrypt formal testing have not been carried out.
- The following is to verify the migration consistency with the previous permanent version, the irreversibility of invalidity and the unchanging of candidates. The official release is not completed.

<a id="2026-11-27--m4の提供側台帳チェックポイント"></a>
## 2026-11-27 — M4 Offer Side Book Check Point.

- In both SDKs, the supplier's equality bookbook can be saved in a JSON byte with editing and restored in the specified name space. Keep the terminated job key and Request ID and stop receiving the name space that has set status loss.
- Node 24.19.0 has passed 18 sources running. Repair after restoration, name space disconnect, failure, status loss confirmed. Python running and typescrypt formal testing have not been carried out.
- The following is to gather Job Snapshot and the evidence of candidate publication into a bookbook and one atomic storage. The official release is not completed.

<a id="2026-11-27--m4の提供側submit冪等性"></a>
## 2026-11-27 — M4 Supplier Side Submit Equality

- In accordance with fixed 5.4.0 provider rules, both SDKs have added a local submit that corresponds to certified customers, keys, Request IDs, requests and ZIP’s full-bit IDs within the service name space. If the same Request ID and content are other keys, we have adopted a policy to link it to the same job.
- In Node 24.19.0, 18 sources were executed, which confirmed the competition of separate locators, client separations, keys and Request ID during re-sending. Python running and typescrypt formal testing have not been carried out.
- The following is the joint permanentization of the register, status, candidate publication and failure and loss of status. The official release is not completed.

<a id="2026-11-27--m4のgeneration-exchange共通回帰検証"></a>
## 2026-11-27 — M4 Generation Exchange Common Return Verification

- Added the public API return test using fixed 5.4.0 exam 10–13 to both SDKs, entering the corresponding document, diagnosis and implementation scope. It is targeted by current candidates and unknown history, waiting cancellations, old answers, and competition in past order.
- Node 24.19.0's source running passed 17 cases, including 2 additional. Python is running, typescrypt formally build-type testing is not performed.
- Next is the continuation of the provider equality and public status of the Generation Exchange, and then re-examination of the release suitability range. The official release is not completed.

<a id="2026-11-27--m4の有限visitpcmフレーム時間上限"></a>
## 2026-11-27 — M4 Limited Visit and PCM Frame Time Limit

- In both SDKs, the Offer upper limit is matched with the limited Visit area and the bounded full number PCM WAV frame range. In Visit, the range is projected into the source area and the original pace between each area is used. In PCM, we compare the exact sample rate.
- In Node 24.19.0, the multi-zone of the created examples was verified by Visit, the out-of-Visit range, the limit of PCM and metadata disconnect. Python running and typescrypt formal testing have not been carried out.
- The following is the connection to the corresponding table of the Generation Exchange diagnosis and the verification of both SDKs that are re-executable. The official release is not completed.

<a id="2026-11-27--m4の可変テンポとoffer上限"></a>
## 2026-11-27 — M4 variable pace and offer limit.

- Reuse the existing tempo map analysis in both SDKs and divide the entire project or single source-tick area of the original score by each tempo point. Sum the number of seconds in reasonable numbers and match the limited positive top.
- In Node 24.19.0, we verified the entire example of created, the pace shift in the range, the small number top limit, and the pace undefined in the starting position. Python running and typescrypt formal testing have not been carried out.
- Next is the time limit of Limited Visit and PCM frame, connection to the corresponding table. The official release is not completed.

<a id="2026-11-27--m4のoffer言語時間上限個別機能"></a>
## 2026-11-27 — M4's Offer language, time limit, individual function

- Both SDKs match the clear language, the source time range of a certain pace that can determine the basis, and the custom limit function ID. It distinguishes information deficiency and explicit incompatibility, and if there are unconfirmed conditions, it also reflects the state of the offer.
- Node 24.19.0 confirmed the lack of evidence of non-proclamation of fixed 13 languages and the language tag of the created example, the time limit limit, the non-confirmation of multiple rhythms, and the custom limit. Python running and typescrypt formal testing have not been carried out.
- The following is multiple tempo, limited visit and frame time-based connection to the corresponding table. The official release is not completed.

<a id="2026-11-27--m4のcapabilityリソース照合"></a>
## 2026-11-27 — M4 Capability Resource

- Following fixed 5.4.0 Generation Exchange 1.1, both SDKs match the Ad Capability settings and environment ID with the asset declaration of response. The choice is compared to the frozen Submit declaration/OSTFP bonding, and if the locator changes, the job identifier and type match.
- Node 24.19.0 confirmed fixed case ads and failure to create case ad declarations, lack of local binding, locator changes, and length collision. Python running and typescrypt formal testing have not been carried out.
- The following is to check the language, length, and functional offer restrictions and uncertified treatment. The official release is not completed.

<a id="2026-11-27--m4の単一offerと要求機能の照合"></a>
## 2026-11-27 — M4's Single Offer and Required Functions

- In accordance with the Offer Declaration of Fixed 5.4.0 Generative Music 1.1, both SDKs match one Offer selected for condition input, output type, particulate, accurate audio format, editing conditions and functional version, and restricted type. Difference between necessity and hope.
- Node 24.19.0 confirmed the normal system of fixed case 13 and the unconformity of the condition input, audio format and editing function version of the created case, and the unconformity of the desired limitation. Python running and typescrypt formal testing have not been carried out.
- The following is the Asset Declaration of Capability response and the Submit's conformity, language, length and individual functional limitations. The official release is not completed.

<a id="2026-11-27--m4の診断通知とクライアント履歴"></a>
## 2026-11-27 — M4 diagnosis notifications and customer history.

- Fixed 5.4.0 Generation Exchange 1.1 diagnostic notifications are read in both SDKs and match the request digest, job, response point and diagnostic code. Collect history and diagnosis with the local client API, keeping the original notification byte and current status.
- Node 24.19.0 confirmed the independent diagnosis of fixed cases 13, preserving current status, rejection of original jobs, incompatibility jobs and unknown codes. Python running and typescrypt formal testing have not been carried out.
- The following is the required output, condition input, editing requirements, and limitation verification for one offer. The official release is not completed.

<a id="2026-11-27--m4のcapability問い合わせとoffer照合"></a>
## 2026-11-27 — M4 Capability Questions and Offers

- Fixed 5.4.0 Generation Exchange 1.1 Capability messages are combined with both SDKs to compare the frozen Capability and advertising values of the Submit, and the selection of the Operations and Output Mode and the number of candidates. A lack of filter response is treated as unconfirmed.
- In Node 24.19.0, fixed case 13 ads and options Offers, complete and filtered response lack, Capability modification, and response failure were confirmed. Python running and typescrypt formal testing have not been carried out.
- Next is the diagnosis message and keep history of client integration, the required functional testing of the offer. The official release is not completed.

<a id="2026-11-27--m4のgeneration-exchange保持履歴"></a>
## 2026-11-27 — M4 Generation Exchange History

- In both SDKs, the saved Job Snapshot is combined with a number of order and the same re-sending is collected. The defect remains, the competition in the same order, the progress in the same phase is backward, the candidate's public order is checked and the candidate ID is returned that does not match the asset byte.
- In Node 24.19.0, fixed case 13 has confirmed the history of sequence differences and deficiencies and candidates, the aggregation of re-transmission, the competition of past order, and the progress backward between other phases. Python running and typescrypt formal testing have not been carried out.
- The following is the application of Capability Request Response and Offer. The official release is not completed.

<a id="2026-11-27--m4のキャンセル応答と終端競合"></a>
## 2026-11-27 — M4 cancellation response and final competition

- Following fixed 5.4.0 Generation Exchange 1.1, both SDKs match the cancellation response to the original request and job. Combined with processing waiting, terminated, rejected snapshots and share the comparison of Job State's current order.
- Node 24.19.0 confirmed early and late cancellation of fixed case 13 and rejection of end after waiting, return, old response, and diagnosis missing. Python running and typescrypt formal testing have not been carried out.
- The following is to check the history of order competition, progress and candidate publication with ⁇ ined past conditions. The official release is not completed.

<a id="2026-11-27--m4のポーリングと進捗"></a>
## 2026-11-27 — M4 Poling and Progress.

- Following the fixed 5.4.0 Generation Exchange 1.1, both SDKs match the Status Request and Job State Request ID and Job Digest Carsole. Keep the units and total quantity within the same progress phase and refuse the retreat of the completed quantity.
- Node 24.19.0 confirmed the polling of fixed case 13, disconnect in response and progress backward in creating case, phase shift, and total excess. Python running and typescrypt formal testing have not been carried out.
- Next is to deal with cancellation response and final competition, retained past snapshots competition. The official release is not completed.

<a id="2026-11-27--m4の候補公開とjob-state照合"></a>
## 2026-11-27 — M4 candidates and Job State.

- In accordance with the Standing 5.4.0 Generation Exchange's candidate publicity rules, both SDKs match candidates with job and demands, public order, and candidate list. If the candidate arrives in advance, the status will be returned. When re-send, the candidate compares the JSON and the result byte identifier, allowing different locators to the same byte.
- In Node 24.19.0, fixed case 13 confirmed prior candidates, post-state, locator changes, refusal to change public order, and lack from the candidate list. Python running and typescrypt formal testing have not been carried out.
- Next is the polling, cancellation, progress and past order competition testing. The official release is not completed.

<a id="2026-11-27--m4のsubmissionとjob-state"></a>
## 2026-11-27 — M4 Submission and Job State

- Fixed 5.4.0 Generation Exchange 1.1 `Submission` and `JobSnapshot` Following, both SDKs match the answers to Submit, Request Digest, Selection Capability and Offer. Job State ⁇ ins the highest reach order and distinguishes old delivery, same re-send, competition, and after-final updates.
- Node 24.19.0 confirmed the initial receipt of fixed case 13, state progress, old delivery, re-selling of the same content, and end change refusal. Python running and typescrypt formal testing have not been carried out.
- The following is to match the ID of the candidate notification and public order with Job State, and to deal with polling, cancellation, progress, and competition for past order. The official release is not completed.

<a id="2026-11-27--m4の生成候補validator診断"></a>
## 2026-11-27 — Diagnosis of the M4 generating candidate Validator

- In both SDKs, you can get the diagnosis of the required output, context, resource, selection, coverage, and audio-score dependency from the candidate. Submit the unresponsible or unconfirmed range as a warning and keep the candidate's former job and creator's evidence.
- Node 24.19.0 confirmed 13 candidates with fixed cases and 7 types of diagnosis, the preservation of the original byte by created data. Python running and typescrypt formal testing have not been carried out.
- Submit and candidate license are linked to the verification of the Submission Job State and order number. The official release is not completed.

<a id="2026-11-27--m4のscoreaudio双方向依存"></a>
## 2026-11-27 — M4 score and audio double-direction dependence

- In both SDKs, the audio that has been obtained from the scoring side type reference also applies dependence testing. Keep the register of the tested ID and Audio for each candidate output, and only process new references if both sides continue to interact.
- In the Node 24.19.0 creation example, the Circle of Interaction between the Model and Audio and the downstream reference failure were confirmed. Python running and typescrypt formal testing have not been carried out.
- Next, the test results of dependence and required output are linked to the verification diagnosis of Generation Exchange, keeping evidence of candidates and creators. The official release is not completed.

<a id="2026-11-27--m4のaudio-model識別子証拠"></a>
## 2026-11-27 — M4 Audio Model Identification Proof

- Fixed 5.4.0 Audio Model 1.0 according to Source, Render, and Engine, both SDK asset input, setting and score declaration SHA-256 complies with the same context certified Manifest ID. Render audio input is also in line with the Source declaration.
- In the Node 24.19.0 creation examples, normal pin, old score and data input, source and input incompatibility, and separate document-binding settings were confirmed. Python running and typescrypt formal testing have not been carried out.
- Next, we test the dependence back from Score to Audio in response to the cycle. The official release is not completed.

<a id="2026-11-27--m4のaudio-model横断参照"></a>
## 2026-11-27 — M4 Audio Model Transition

- 5.4.0 Audio Model 1.0 `Object.relatedEntities` and `musicalObjectId` Connect both SDKs to the existing EntityRef solution. Record the reference prior domain within the output context, follow the re-reference of the audio and the arrival Model Notation dependency.
- In the Node 24.19.0 creation examples, the solution from Audio through Model to Core, Notation deficiency, and the audio-type reference cycle were confirmed. Python running and typescrypt formal testing have not been carried out.
- The following is to deal with the digest evidence of the Audio asset render settings and the path from the Score side to the Audio again. The official release is not completed.

<a id="2026-11-27--m4のnotation入れ子依存"></a>
## 2026-11-27 — M4 Notation dependency.

- Following the Scope internal reference of fixed 5.4.0 Notation 1.0.0, both SDKs match the decorative sound, non-pitch instruments, span navigation, harmony, attribute instruments, and documents from the Reference to Performance Plan. The reference position of the entrance is recorded on the result depending.
- Node 24.19.0 confirmed the solution of anker, decorative sound, missing instruments, core harmony and Performance Plan. Python running and typescrypt formal testing have not been carried out.
- The following is to deal with the remaining evidence of Audio and profile cross-reference. The official release is not completed.

<a id="2026-11-27--m4のmodelnotation推移依存"></a>
## 2026-11-27 — The M4 Model and Notation Drive Dependence.

- Follow the main references of the Models and Notations entities selected in both SDKs according to the definition of fixed 5.4.0 Musical Model and Notation 1.0.0. Returns the solution results of the typed reference along with the field position and does not re-examine the tested entity in the cycle.
- In the Node 24.19.0 creation examples, we verified multiple references from Notation to Model and Core, lack of reference, and the profile cycle. Python running and typescrypt formal testing have not been carried out.
- The following is the rest of the entrance Notation reference and the audio evidence reference. The official release is not completed.

<a id="2026-11-27--m4のaudio-model操作と入れ子依存"></a>
## 2026-11-27 — M4 Audio Model Operation and Input Dependency

- In line with the definition of fixed 5.4.0 Audio Model 1.0, both SDKs follow the input references for operations, wave shapes, analysis and render within the Edit Plan. Operating IDs are limited to ownership plans, leaving the owner and the actual field position in the test results.
- In the Node 24.19.0 creation example, we verified the separation of the same name operations, the solution from wave shape to Source and asset, and the unbinded operating parameters. Python running and typescrypt formal testing have not been carried out.
- The following addresses the dependence on the Model Notation and the remaining audio evidence and type references. The official release is not completed.

<a id="2026-11-27--m4のaudio-model推移依存"></a>
## 2026-11-27 — The M4 Audio Model

- Follow the Audio Model 1.0 of fixed 5.4.0, go to the known direct field from both SDK audio entities selected and check the bond of the Production asset. Dividing unsolved and unbinded, the cycling reference point is tested only once.
- In Node 24.19.0, the reference from the created example Render to Edit Plan, Source asset, the missing Region, unbinded asset, and the prevention of repeat during cycle were confirmed. Python running and typescrypt formal testing have not been carried out.
- The following is to deal with the Audio Model's input field and selection operations, and the Model Notation's flow dependency. The official release is not completed.

<a id="2026-11-27--m4の制約継続状態選択エンジン参照"></a>
## 2026-11-27 — M4 limitations, continuity and choice of engines.

- Fixed 5.4.0 Generative Music 1.1 `Constraint`、`Continuity`、`ContinuityResult`、`EngineIdentity` Following, both SDKs match limit parameters, continuity, selection engine settings and environmental resource. Sign the point of start as a candidate/company.
- In the Node 24.19.0 creation examples, we confirmed the binding, unbinding, unproclamated, unselected engines excluded, the continuity of the candidate, and the point of start of the indicator. Python running and typescrypt formal testing have not been carried out.
- The following is to verify the flow dependency from the Model, Notation and Audio entity. The official release is not completed.

<a id="2026-11-27--m4の生成リソース参照照合"></a>
## 2026-11-27 — The M4 Resource Generation.

- In line with fixed 5.4.0 Generative Music 1.1, both SDKs match the conditional input and reproductivity indications of the requirements and the candidate's output, evaluation and editing possibility clear resource references. Keep the reference points, distinguish non-declarated and non-binded, and return asset bits when bound.
- Node 24.19.0 confirmed that the fixed case 13’s 2 output asset had the same byte identification as the output context, and that the creation case was not declared or unbinded. Python running and typescrypt formal testing have not been carried out.
- The following is to deal with the remaining resource items, such as continuity conditions, the model, notation and audio's continuity dependency. The official release is not completed.

<a id="2026-11-27--m4のsubmit-pcmフレーム点アンカー"></a>
## 2026-11-27 — M4 Submit PCM Frame Point Anker

- Fixed 5.4.0 Generative Music time and editing limits `SourceFrameRange` Following, both SDKs match the full number of PCM WAV frame points specified for the insert/continue entity. Resolve the production asset and PCM metadata within the standard and test the boundaries including the asset end.
- In the Node 24.19.0 creation case ended, output selection point refusal, out of range, asset metadata disconnected, cutting, and disconnected operations confirmed. Python running and typescrypt formal testing have not been carried out.
- The following is to verify the specified production resources and the flow dependency from the selection entity. The official release is not completed.

<a id="2026-11-27--m4のmodelnotationaudioエンティティ参照"></a>
## 2026-11-27 — M4 Model Notation and Audio Entity

- Following the fixed 5.4.0 Music Model, Notation, and Audio Model reference tab, both SDK solves EntityRef from the 1.0.0 profile of Score and Production in the output context. It distinguishes the ID duplication in the entire Notation document and the ID duplication in the Edit Plan of the Audio operation.
- In Node 24.19.0, the model routes and objects created, the proprietors of Notation and the species ID duplicated, the proprietors of Audio operations duplicated, the unconnected version verified. All types of screws run, Python run and TypeScript formal testing have not been carried out.
- The following is to deal with the flow dependency from reference and point indication of the PCM frame. The official release is not completed.

<a id="2026-11-27--m4のcore所有者とproductionエンティティ参照"></a>
## 2026-11-27 — M4 Core owners and Production entities

- Fixed 5.4.0 Musical Model reference tables and each scheme, and extended the corresponding tables for both SDK candidate choice Core and Production. Clip, Note, MIDI Event, Vocal Performance and Visit are not the owners who pay for duplicate IDs. Production uses a partner within the output context.
- Node 24.19.0 confirmed the created examples of Clip Notes, Lyric Voice, Production asset, incompatible owners, Repeated Notes, and Production deficiencies. All types of running, Python running and TypeScript testing have not been performed.
- The following addresses the reference type and flow dependency of the Model, Notation and Audio. The official release is not completed.

<a id="2026-11-27--m4のsubmit点アンカー"></a>
## 2026-11-27 — Submit point anchor of M4.

- Following the fixed 5.4.0 Scope of Generative Music and time and editing limits, list the candidate point of length 0 in both SDKs. In the insert/continue entrance subject, the sourcetick/performance tick points belong to the standard context. The reading, protection and other operations are not resolved.
- In Node 24.19.0 fixed case 11 and, in the creation case, the source end, exceeding the boundaries, visits, operations, range roles and context IDs were verified. Python running and typescrypt formal testing have not been carried out.
- The next is to deal with frame points, additional EntityRef, and rotating dependence. The official release is not completed.

<a id="2026-11-27--m4の生成候補のpcmフレーム範囲"></a>
## 2026-11-27 — M4 Candidate Production PCM Frame Range

- Fixed 5.4.0 Generative Music 1.1 `SourceFrameRange` Following the Asset Declaration of Production Session 0.7, both SDKs solve the logical audioSource and match the frame number, channel number, sample rate and range calculated from RIFF/WAVE's full number PCM data.
- In the Node 24.19.0 creation examples confirmed the number of frame, target bonding, declaration disconnection, cross-border, and cut RIFF inadequate judgment. Python running and typescrypt formal testing have not been carried out.
- The following is to deal with insert/continue point indications, additional entity types, flow dependency, and other than PCM WAV. The official release is not completed.

<a id="2026-11-27--m4の生成候補の時間範囲"></a>
## 2026-11-27 — The time range of M4 candidates.

- Following the range definition of Generative Music 1.1 in fixed 5.4.0 and the Performance Plan’s Visit connectivity, both SDKs combine the half-open interval of the sourcetick with the global performance tick area within a specific Visit. In the coverage, you keep the time domain and Plan Visit.
- Using the range examples created in Node 24.19.0, the source boundaries, sequence and ordinal order were different to Visit, boundaries, points and frame not matched. Python running and typescrypt formal testing have not been carried out.
- The following addresses asset’s decoding frame, insert/continue points, additional entity types and flow dependency. The official release is not completed.

<a id="2026-11-27--m4の生成候補のcoreエンティティ参照"></a>
## 2026-11-27 — See the M4 Core entity of the producing candidate.

- Fixed 5.4.0 common scheme `EntityRef` Along, both SDKs match Core Track and Section with a stable ID without the candidate owner. It distinguishes the missing, repeated and unsatisfied references, and in the collective comparison of the coverage it is treated as a point and another identifier.
- In Node 24.19.0 re-confirmed the existing pointing path of fixed case 13 and matched the Track Section references, missing IDs, and unaccompanied owners created for fixed case 12 output snapshots. Python running and typescrypt formal testing have not been carried out.
- The following addresses the specified time domain, additional entity type, and the flow dependency. The official release is not completed.

<a id="2026-11-27--m4の生成候補カバレッジ照合"></a>
## 2026-11-27 — The M4 Candidate Covers.

- Fixed 5.4.0 Generative Music 1.1 `Coverage` Following, in both SDKs complete coverage declaration particulate and gap check and compare real output choices, target assembly, and cover assembly. Current comparison is the JSON Pointer collection that is fully compatible with the entire project.
- In Node 24.19.0, fixed case 13 matched the declaration of Expression and Portable DSP and confirmed the consistency of the candidate and Submit's standard context. The subsequent particle type check, Python running and TypScript formal test were not performed.
- The following is entityRef, the specified time domain, the indicator's inclusion and flow dependency. The official release is not completed.

<a id="2026-11-27--m4のsubmit基準コンテキスト"></a>
## 2026-11-27 — The M4 Submit Standard Context

- Fixed 5.4.0 `GENERATION_INTEGRATION.md` In accordance with §5 and §9, both SDKs solve Submit storage requirements, selection Capability and Offer, standard contexts and match active music status with parents. The criteria of the candidate are also compared to the submit criteria.
- In the fixed case of Node 24.19.0 10–13, Submit and candidates verified their active status and output choices. Added criteria are compared, Python run, and TypeScript type testing is not verified.
- The following is to check output coverage, entities, time domain, and flow dependency. The official release is not completed.

<a id="2026-11-27--m4のアクティブコンテキスト照合"></a>
## 2026-11-27 — Active context of M4.

- Fixed 5.4.0 `GENERATION_INTEGRATION.md` In accordance with § 5, both SDKs compare the result project and the active context of the Score, Production, Expression, Portable DSP document and the logical asset bonding of each document. It does not depend on the storage ID of the ZIP internal pass or asset and combines declaration hash and asset metadata.
- Node 24.19.0 confirmed the fixed candidate case 12 and notification case 13. Unreasonable assessments for subsequent external assets, failures, Python running and TypeScript testing are not verified.
- Next, the output coverage, entity and the specified time domain are combined, and submit and extend the test of the path dependency. The official release is not completed.

<a id="2026-11-27--m4の生成候補出力選択"></a>
## 2026-11-27 — The M4 Candidate Choice.

- Fixed 5.4.0 Generative Music 1.1 `CandidateOutput` and `PointerSelection` Following, both SDKs respond to the output request ID and solve the output context document and JSON Pointer. You can obtain the mandatory ID that does not appear and the form of choice that is not corresponding.
- In Node 24.19.0, fixed 13 Expression and Portable DSP routes were solved and both required IDs were confirmed. 15 existing tests have passed. Official TypeScript testing and Python running are not carried out.
- The next is to combine the active context and the musical state of the parents, and to advance the coverage, entity, and time range verification. The official release is not completed.

<a id="2026-11-27--m4のgeneration-exchange内包コンテキスト"></a>
## 2026-11-27 — M4 Generation Exchange Internal Package Context

- Fixed 5.4.0 `GENERATION_INTEGRATION.md` §5 and Generative Music 1.1 `Context` Following, both SDKs open the candidate standards and output OSTFPs and match the internal score and production declaration hash. Detect known unresolved references, external assets, mandatory unknown documents and native production and reproduction history.
- In the source run of Node 24.19.0, I read both contexts of fixed case 12 and verified the original byte consistency and the solution of the resource reference that was detected. Python is running, TypeScript formally build and type testing is not performed.
- The following is the output selection and demand output combination, and the music status comparison with parent projects including Expression, Portable DSP and related assets. The full verification and formal release preparations are not completed.

<a id="2026-11-27--m4のgeneration-exchange候補通知"></a>
## 2026-11-27 — M4 Generation Exchange Candidate Notice

- The SDK 5.4.0 Generation Exchange 1.1 `CandidatePublication` I have been linked to the appointed Job and submit. The result is to match the candidates and demands from ZIP’s Generative Music 1.1 partner and to solve the asset bits in the standard and output context.
- In Node 24.19.0, the fixed case 10–13 was used to confirm the candidate's agreement, the two contexts solved, different jobs and the rejection of change candidates. Type testing and Python running are not performed.
- Next, read the OSTFP in the context and match the score and production identification, output selection, and flow dependency. The official release is not completed.

<a id="2026-11-27--m4のgeneration-exchange-submit要求照合"></a>
## 2026-11-27 — M4 Generation Exchange Submit Requests

- Fixed 5.4.0 `schema/ostf-generation-exchange-1.1.schema.json` The `Submit` Based on both SDK decoding upgrades, the request byte identificator, JSON value consistency with the inline requirement, the request ZIP's selection members have added processing to verify full byte consistency.
- Node 24.19.0 confirmed fixed cases 11 and 10, exceeding the upper limit, modifying the line requests, and rejecting the false letters of Base64. 15 existing tests have passed. TypeScript’s official build-type test and Python’s run are not carried out.
- The following will be submitted to the candidate notification and submit related, resolving the dependence relationship between the candidate document and output and context. The official release is not completed.

<a id="2026-11-27--m4のgeneration-exchange成果物識別子"></a>
## 2026-11-27 — M4 Generation Exchange Results Identifier

- Fixed 5.4.0 Generation Exchange 1.1 `ProjectArtifact` Following, both SDKs were added to the request and candidate ZIP full-bit matching and OSTFP test. The SHA-256 and the length of the request members are matched by a different API.
- Node 24.19.0 source execution confirmed the failure of the request and candidate ZIP consistency recorded in fixed case 13, the preservation of the previous byte, the request member consistency, the modified ZIP and ID failure. 15 existing cases have passed. Official TypeScript Build Type Test and Python Running are not performed.
- The next `Submit` The Basic 64 decoding upper limit, requiring byte conformity and rigorous JSON analysis, implementing value comparison with inline requirements. The candidate documentation and the integrity of the dependence relationship will be discussed. The official release is not completed.

<a id="2026-11-27--m4の共同チェックポイントsqlite保存と不明結果の照合"></a>
## 2026-11-27 — M4's Common Check Point SQLite Storage and Unknown Results

- In accordance with the recovery requirements of fixed 5.4.0 Efficient Exchange §11, both SDKs have added SQLite adapter that replaces the joint checkpoint and the ability to re-read and re-read unknown storage responses.
- Node 24.19.0 has passed 15 source running tests. Recovery after re-opening the file, competition in the old version, response loss and result unknown. Official TypeScript Build Type Test and Python Running are not performed.
- Following, follow the fixed 5.4.0 Generation Exchange 1.1 and check the demand and candidate result identifier. The official release is not completed.

<a id="2026-11-27--m4の保持取引と受領記録の共同復元"></a>
## 2026-11-27 — M4 retaining transactions and receipt records joint recovery

- Based on Fixed 5.4.0 Efficient Exchange §11, both SDKs collect current stock IDs, transactions and receipt records and enter storage data. The transactions applied at the time of recovery and records are interconnected, and the recovery results of the key without record are treated as unknown.
- Node 24.19.0 has passed 14 source running tests. Repair after restoration, the lack of current stock incompatibility and applicable receipt record confirmed. Official TypeScript Build Type Test and Python Running are not performed.
- The following is the atomic storage adapter, mediation if the writing results are unknown, and subsequent generation exchange results testing. The official release is not completed.

<a id="2026-11-27--m4のcommit要求とcommitresultの通信処理"></a>
## 2026-11-27 — M4 Commit Requirements and CommitResult Communication Processing

- Fixed 5.4.0 Efficient Exchange §11 and according to the scheme, both SDKs tested commits and made it possible to generate and receive comitResult in accordance with requirements. Identification of the results and diagnosis when the result is unknown.
- Node 24.19.0 has passed 14 source running tests. Application results, other results confirmed the rejection of digest, the result unknown and the conditions of diagnosis. Official TypeScript Build Type Test and Python Running are not performed.
- The following is the joint preservation of the current state, transaction and receipt records and the mediation of unknown results after disability. The official release is not completed.

<a id="2026-11-27--m4のメモリ内参照ホストとコミット"></a>
## 2026-11-27 — M4 in memory reference hosts and committees

- Following fixed 5.4.0 Efficient Exchange §11, both SDKs have added reference hosts in memory. Compare current and standard music snapshots and update the full results and receipt records after host confirmation. The applied condition will end.
- Node 24.19.0 has passed 14 source running tests. Application, the same key re-send, key competition, the prevention of reversal by destruction, the rejection of the old standards was confirmed. Official TypeScript Build Type Test and Python Running are not performed.
- The following is to deal with communication processing of commit and commitResult, the permanent atomicity of state and receipt records, the mediation of unknown results. The official release is not completed.

<a id="2026-11-27--m4の取引チェックポイントと検証付き復元"></a>
## 2026-11-27 — M4 trading checkpoint and verified recovery.

- Fixed 5.4.0 Efficient Exchange §10 to keep the transaction, so that both SDKs can exit and restore checkpoints with name space. Keep the equal key, accurate proposal identifier, state number and end status and request re-examination when accepted transaction is recovered.
- Node 24.19.0 has passed 14 source running tests. Confirmed the name space disconnection, repeated recording, destroyed re-sending, and re-receiving after restoration. Official TypeScript Build Type Test and Python Running are not performed.
- The following addresses the host's current status, nuclear application and application results's consistent maintenance. The official release is not completed.

<a id="2026-11-27--m4の状態応答受信と単調性検査"></a>
## 2026-11-27 — M4 state response receipt and unilateral test.

- Follow the Fixed 5.4.0 Efficient Exchange §10, check the receipt of ProposalStatus in both SDKs and compare the status updates for the same transaction and proposal. The old response does not change the status of retention and refuses the contradiction of the same number and the transfer from the end state.
- Node 24.19.0 has passed 14 source running tests. The old response, the re-sending of the same content, the contradiction of the same number and the refusal to move after the end were confirmed. Official TypeScript Build Type Test and Python Running are not performed.
- The following is to deal with the permanent storage output and verified recovery of trade snapshots. The official release is not completed.

<a id="2026-11-27--m4の取引照会破棄要求と状態応答"></a>
## 2026-11-27 — M4 trading listing, destruction requests and state response

- Following fixed 5.4.0 Efficient Exchange §10, both SDKs have added statusRequest and discard input checks, accurate suggestion digest screening, and ProposalStatus output. The internal awaiting-host does not convert to communication status.
- Node 24.19.0 has passed 14 source running tests. The correct screening, digest disconnection, output refusal during waiting, destruction response and diagnosis were confirmed. Official TypeScript Build Type Test and Python Running are not performed.
- The following addresses the recipient side testing and uniformity of state response and the host limit for permanent maintenance and nuclear application. The official release is not completed.

<a id="2026-11-27--m4の取引保持とホスト受理境界"></a>
## 2026-11-27 — The M4 transaction retention and host reception limits

- Fixed 5.4.0 Efficient Exchange §10 keeps both SDKs in a single call source and service range of memory transactions. Re-send and collision, unified state number, host's explicit reception, terminated identification retention, deal with the maximum number.
- Node 24.19.0 has passed 14 source running tests. Repair, refusal to reuse the key, the difference between waiting and receipt, repair after destruction, and the retention maximum. Official TypeScript Build Type Test and Python Running are not performed.
- The following addresses the statusRequest Discard communication envelope, ProposalStatus output, permanent maintenance and nuclear application host connections. The official release is not completed.

<a id="2026-11-27--m4の事前検査での結果blob復元"></a>
## 2026-11-27 — M4 Pre-Test Results Blob Recovery

- Fixed 5.4.0 Efficient Exchange §§8–10 to restore the resulting members in both SDKs from a copy-literal recipe. Reports the not provided entries required for copy with the identificator, and after restoration do native testing and document range match.
- Node 24.19.0 has passed 14 source running tests. Copy source deficiency, recovery of Score and Manifest, the original local entries have been confirmed. Official TypeScript Build Type Test and Python Running are not performed.
- The following will deal with the retention of the transaction, equality, single state number and host reception boundaries. The official release is not completed.

<a id="2026-11-27--m4の提案リソース事前検査"></a>
## 2026-11-27 — M4 Resource Proposal Pre-test

- Fixed 5.4.0 Efficient Exchange, in accordance with §§9–10, reports the standard and result stock and the lack of local members in both SDKs with accurate identificators. If all exists, the original bonding consistency and document range are checked by existing OSTFP readings.
- Node 24.19.0 has passed 14 source running tests. Asset not provided, local testing successfully, asset byte lines failure confirmed. Official TypeScript Build Type Test and Python Running are not performed.
- The next is to supply the recoverable result blob with a recipe and implement the boundaries of ⁇ ining the status of transaction and host reception. The official release is not completed.

<a id="2026-11-27--m4の提案文書の実値範囲検査"></a>
## 2026-11-27 — M4 Proposal Document Real Value Range Testing

- In accordance with fixed 5.4.0 Efficient Exchange §9, verify the byte IDs of the standard and result documents supplied in both SDKs and match the permission and protection range with real values. Manifest bonding differences respond to the change declaration. If the document is not provided, it returns the unconformity status.
- Node 24.19.0 has passed 14 source running tests. Replacement within the permission scope, documents not provided, protective values and changes outside the permission scope were confirmed. Official TypeScript Build Type Test and Python Running are not performed.
- The following is to determine the waiting and preparation of the stage and the actual data of the changed native bonding. The official release is not completed.

<a id="2026-11-27--m4の提案変更宣言と在庫差分の照合"></a>
## 2026-11-27 — M4 proposal change declaration and stock differences.

- Fixed 5.4.0 Efficient Exchange §9, both SDKs check the changes in the document and asset declaration, root range, JSON Pointer text, standard and result SHA-256 and non-referred membership differences.
- Node 24.19.0 has passed 14 source running tests. Asset changes have confirmed no declaration and the unlawful rejection of Pointer. Official TypeScript Build Type Test and Python Running are not performed.
- The following is to deal with the real values of the permission and protection range using the original document and the Manifest bonding changes. The official release is not completed.

<a id="2026-11-27--m4のboundproposal入力と在庫の照合"></a>
## 2026-11-27 — M4’s BoundProposal input and stock matching

- Fixed 5.4.0 Efficient Exchange §§3·8–9 and in accordance with the scheme, both SDKs test the propose embellope, original digest, read value, supplied standards, result stock, and recipes output. It also indicates the status of unprovided stock.
- Node 24.19.0 has passed 14 source running tests. We confirmed the absence of stock and refusal of output of the prescription. Official TypeScript Build Type Test and Python Running are not performed.
- The following is to check the document and asset change description, coverage of changes, permission and protection JSON Pointer. The official release is not completed.

<a id="2026-11-27--m4のblobrecipe復元"></a>
## 2026-11-27 — M4 BlobRecipe Recovery

- Fixed 5.4.0 Efficient Exchange §8 and follow the scheme, read the independent BlobRecipe in both SDKs and match the complete local copy and literal. The total output length SHA-256 is only returned if it is consistent.
- Node 24.19.0 has passed 14 source running tests. Recovery success, lack of input, modification, exceeding the upper limit and confirmed final digest discontinuity. Official TypeScript Build Type Test and Python Running are not performed.
- The following is to deal with the original and embellish test of BoundProposal and the results of the prescription matching with the stock. The official release is not completed.

<a id="2026-11-27--m4のfragment値検証と直接素材依存"></a>
## 2026-11-27 — M4 Fragment Value Verification and Direct Asset Dependency

- Based on Fixed 5.4.0 Efficient Exchange §7, both SDKs compared the response values with the local documents matched and distinguished non-presented, disconnected and consistent. List the direct asset that has been confirmed by the core resource selection. Continuous closing is not implemented.
- Node 24.19.0 has passed 13 source running tests. We have verified the case of value change detection, which describes unacquired assets as directly dependent. Official TypeScript Build Type Test and Python Running are not performed.
- Next, the M4’s Input Testing and Recovery will continue, and Fragment’s Addiction List will gradually expand. The official release is not completed.

<a id="2026-11-27--m4のfragment応答とcoreエンティティ照合"></a>
## 2026-11-27 — M4 Fragment Response and Core Entity Compatibility

- Follow the fixed 5.4.0 docs/EFFICIENT_EXCHANGE.md §7 and the corresponding scheme, combine the stock, document and selections of Fragment response in both SDKs, and check the real paper load and duplication. In the local selection, it added a non-owned Core Track and Section ID match.
- Node 24.19.0 has passed 13 source running tests and confirmed the repeated rejection of Track selection and response. Official TypeScript Test Building and Python Running is not implemented.
- The following is to compare receipt values with fixed documents and address the dependent list of corresponding resource references. The official release is not completed.

<a id="2026-11-27--m4のfragment解決とtypescriptソース実行確認"></a>
## 2026-11-27 — M4 Fragment Solution and TypeScript Source Execution Confirmation

- Following the fixed 5.4.0 docs/EFFICIENT_EXCHANGE.md §7 and the corresponding scheme, both SDKs combine stock and document identificators and generate JSON Pointer’s selection values and dismissal reasons. Apply the UTF-8 byte maximum and does not claim the integrity of dependence.
- In Node 24.19.0, 13 TypeScript tests have passed with the type-conversion and modul solution hack. Corrected the test modified literal and SdkError cycle reference during verification. The compilation test is not performed. Python run files are not available and Python tests are not performed.
- The following is the Fragment response envelope test and the corresponding Core entity reference. The official release is not completed.

<a id="2026-11-27--m4のfragmentrequest入力検査とblob共通データ接続"></a>
## 2026-11-27 — M4 FragmentRequest Input Test and Blob Common Data Connection

- Following the fixed 5.4.0 docs/EFFICIENT_EXCHANGE.md §§6–7 and the corresponding scheme, both SDK tested the structure of fragmentRequest to fixed stock. The common data of the blob was connected to the existing test entrance and tested order, repeat, missing, airblob and total SHA-256 disconnect.
- The building type testing and exam exam are not performed. Next, using a fixed stock and a fixed local JSON to solve the choice and report the reasons for missing. The official release is not completed.

<a id="2026-11-27--m4のローカルblob範囲応答"></a>
## 2026-11-27 — M4 Local Blob Range Response

- Following the fixed 5.4.0 docs/EFFICIENT_EXCHANGE.md §6, combine a complete blob with both SDKs and generate local responses including only the request range. Common confirmation data of differences, repeat, missing, vacuum blob, total SHA-256 disconnection has been added.
- The building type testing and exam exam are not performed. Next, connect the common data to the existing test entrance and go to the input test for FragmentRequest. The official release is not completed.

<a id="2026-11-27--m4のblobチャンクのローカル組み立て"></a>
## 2026-11-27 — M4 Blob Chancks.

- In accordance with the fixed 5.4.0 docs/EFFICIENT_EXCHANGE.md §6, the two SDKs set up different chancks and added processing to verify the duplicate range, lack and total SHA-256 . You can set the maximum number of bits.
- The building type testing and exam exam are not performed. The following addresses both SDK transfer confirmation data and range response from the local blob. The official release is not completed.

<a id="2026-11-27--m4のblob要求とチャンク応答の検査"></a>
## 2026-11-27 — M4 Blob Requirements and Chank Response Testing

- Following the fixed 5.4.0 docs/EFFICIENT_EXCHANGE.md §6 and the corresponding scheme, both SDKs matched the demand range, response interrelationship, accurate decoding length and chank SHA-256 . If a single chank covers the whole, the total SHA-256 is also compared.
- The building type testing and exam exam are not performed. The following is to test the integrity of the duplicate zones, the fullness of the entire areas, and the total SHA-256 after the assembly. The official release is not completed.

<a id="2026-11-27--m4の在庫応答の検査と共通データ"></a>
## 2026-11-27 — M4 stock response testing and common data

- Follow the fixed 5.4.0 docs/EFFICIENT_EXCHANGE.md §§2–5 and stock response scheme, check the emblope with both SDKs and keep it separate from the de-coded stock. The common confirmation data deals with the discontinuity of original, conformity and reading values.
- The building type testing and exam exam are not performed. Then we check the range and digest of blobRequest and blobChunk. The official release is not completed.

<a id="2026-11-27--m4の在庫バインディングのリソース側照合"></a>
## 2026-11-27 — The M4 stock bonding resource side.

- Fixed 5.4.0 docs/EFFICIENT_EXCHANGE.md §4 and according to the original rules of docs/PACKAGE_AND_MIGRATION.md, compare the resource type, ID and properties of both SDK documents with the asset declaration. The asset byte line results are kept apart.
- The building type testing and exam exam are not performed. The following is to deal with the envelope of stock response and the common confirmation data of the original/binding diagnosis. The official release is not completed.

<a id="2026-11-27--m4のローカル在庫manifest原本照合"></a>
## 2026-11-27 — M4 local stock and Manifest original

- Following the fixed 5.4.0 docs/EFFICIENT_EXCHANGE.md §4 and the Manifest binding scheme, both SDKs added a real member absence and identification match. The Manifest also compares the reading values and examines the declarations of the bonding document and asset and key replications.
- The building type testing and exam exam are not performed. The following is to deal with the bonding agreement using the resource declaration of verified documents. The official release is not completed.

<a id="2026-11-27--m4のboundinventory原本と宣言の照合"></a>
## 2026-11-27 — M4’s BoundInventory original and declaration.

- Fixed 5.4.0 docs/EFFICIENT_EXCHANGE.md §§3–4 and matching schemes, both SDKs tested the consistency of the Basic 64 byte-long SHA-256 readings. Manifest and Declaration members are also reviewed.
- The possibility of real membership, the Manifest original association and native dependency relationships are not implemented. The building type testing and exam exam are not performed. The following is to deal with the Manifest original and local members offered. The official release is not completed.

<a id="2026-11-27--m4のefficient-exchange在庫要求の入力検査"></a>
## 2026-11-27 — M4 Efficient Exchange Stock Requirements

- Fixed 5.4.0 docs/EFFICIENT_EXCHANGE.md §§2·5, SDK_CONTRACT.md, Exchange and Common schemes, and both SDK tested the structure of inventoryRequest and added API to keep the original. The requested storage and publication of the storage are excluded.
- M3 has a separate checkpoint. The building type testing and exam exam are not performed. The following is to deal with BoundInventory’s work-related and Manifest’s asset closing. The official release is not completed.

<a id="2026-11-27--m3の最小ostfpと明示的な省略の共通確認用データ"></a>
## 2026-11-27 — Minimum OSTFP of M3 and explicit ignorance of common confirmation data

- Fixed 5.4.0 docs/OSTF_LITE.md §§9–10 and docs/PACKAGE_AND_MIGRATION.md Package Identification Rules, and both SDKs added common data to confirm the original identification of the archives, the separate rejection of Manifest and Score, the disclosed subtitles and language lists and the rejection of the specified non-indicated items.
- Building Type Test and CLI Execution was not performed. Next, arrange the M3 direction range and verification items and start testing the M4 Exchange input with a fixed 5.4.0. The official release is not completed.

<a id="2026-11-27--m3の厳密なlite逆変換とレポートの共通データ"></a>
## 2026-11-27 — M3's rigorous Little reversal and common data of the report

- Fixed 5.4.0 docs/OSTF_LITE.md §§9–10 and implementation profile direction definition. Independent Core’s Standard Lite Output, Converter and Output Identifier, Loss in Rejection and 64 Upper Limit have added data that can be verified by both SDK’s existing test entries.
- Building Type Test and CLI Execution was not performed. Next, add the common data of minimal OSTFP and explicit metadata neglect and check the different direction release range. The official release is not completed.

<a id="2026-11-27--m3のpython-lite変換cli"></a>
## 2026-11-27 — M3 by Python Lite Converter

- Python CLI, which calls for a fixed 5.4.0 Lite conversion, is implemented. Independent Lite deployment, independent Core rigorous reversal conversion, any conversion report. Limit the number of bytes and events, and output files and reports are created exclusively new.
- TypeScript is still used as a library. Building Type Test and CLI Execution was not performed. Next, we add the SDK common confirmation data to both reverse conversion and report and review the difference between the M3 regulations. The official release is not completed.

<a id="2026-11-27--m3のlite共通確認用データと残作業"></a>
## 2026-11-27 — M3's Lite Common Verification Data and Remains

- In accordance with the rules of fixed 5.4.0 docs/OSTF_LITE.md §§1 and 3–5, we added common data on the numeric phrases, Unicode, duplicate keys, and output byte top limits, so that both SDKs can be downloaded from the existing test entrance.
- The building type testing and exam exam are not performed. As the remaining work of M3, local CLI, both directions compatibility confirmation and refusal report range confirmation were recorded in the development plan. The following is to deal with CLI using the existing converter API. The official release is not completed.
