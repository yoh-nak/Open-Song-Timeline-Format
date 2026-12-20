<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-001.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-001.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-001.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-001.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../PROGRESS.md)



Multi-measure rest suggestions preserve saved boundaries. On Windows both SDKs passed 39 notation tests each and reproduced the six-bar example.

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

[All entries](PROGRESS.md) · 1–100

<a id="2026-11-27--m3のlite変換の数値検査とutf-8出力の統一"></a>
## 2026-11-27 — M3's Lite Conversion Numerical Testing and Unification of UTF-8 Output

- Following the fixed 5.4.0 docs/OSTF_LITE.md §§1, 3, 5 and 9, Lite's byte deployment also applied a common decimal value match with reverse conversion. The accuracy of the BPM is rejected by entries that are lost roundly. Python’s output keeps Japanese and other in UTF-8 and determines the bits upper limit by the actual symbolization amount.
- The building type testing and exam exam are not performed. The following is to set the compatibility verification data for both languages on numerical letters, Unicode and output maximum. The official release is not completed.

<a id="2026-11-27--m3のsong言語一覧の損失許容変換"></a>
## 2026-11-27 — M3's Song Language List Loss Admissible Conversion

- Based on a fixed 5.4.0 Core Song scheme and docs/OSTF_LITE.md §10, the SONG languages were added to both SDK's explicit margin. Lyrics document language leaves the object of the re-deploying link and reports the lost sequence in the original position.
- The SDK has been updated in accordance with implementation. Genre mood with a stable ID, general music information, and loss-acceptable OSTFP conversions are not implemented. The building type testing and exam exam are not performed. The next is to check the entrance boundaries and the line-up differences of both SDKs. The official release is not completed.

<a id="2026-11-27--m3のsongメタデータの損失許容lite変換"></a>
## 2026-11-27 — M3 Song metadata loss permissible Lite conversion

- Following the fixed 5.4.0 docs/OSTF_LITE.md §10, it added independent core conversions that ignore only the specified subtitles and descriptions in both SDKs. Record the loss of each item and the I/O ID, and the rest make a rigorous re-implementation comparison.
- The building type testing and exam exam are not performed. Next, check the release range and remaining limitations of the Lite Conversion and expand the loss-acceptable conversion to the extent that all losses can be listed. The official release is not completed.

<a id="2026-11-27--m3のlite逆変換候補の原本位置診断"></a>
## 2026-11-27 — M3's Lite reverse conversion candidate's original location diagnosis

- Following the fixed 5.4.0 docs/OSTF_LITE.md §§9–10, both SDKs set the original position to the rejection of the candidate at the time signature, section, code, and note generation and responded to the corresponding loss code.
- The building type testing and exam exam are not performed. The following will begin the corresponding conversion and the loss-acceptable conversion to the extent that all losses can be revealed. The official release is not completed.

<a id="2026-11-27--m3のostfp文書別拒否理由の集約"></a>
## 2026-11-27 — M3's OSTFP document with a rejection of reasons

- Following the fixed 5.4.0 docs/OSTF_LITE.md §§9–10, both SDKs have the independent reason for refusal of Manifest and Score in the same report. Even if the structural test of the created Lite candidate fails, it will be returned as a reason for refusal to indicate the Score route.
- The building type testing and exam exam are not performed. The following is to identify more in detail the original position at the time of candidate production, and to arrange the remaining work of strict conversion and clear loss-permissible conversion. The official release is not completed.

<a id="2026-11-27--m3の厳密なlite逆変換拒否レポート"></a>
## 2026-11-27 — M3's Strict Little Reverse Refusal Report

- Follow the fixed 5.4.0 docs/OSTF_LITE.md §10 and schema/ostf-lite-1.0.schema.json, both SDK record the structural rejection of Core and OSTFP in the report. Keep the original identificator and the reason observed, and the output outcome lists are ignored.
- The report is limited to the structural reasons that can be detected. The building type testing and exam exam are not performed. The following is to deal with Manifest and Score's independence reasons and refusal before re-implementation. The official release is not completed.

<a id="2026-11-27--m3のlite逆変換の複数拒否診断"></a>
## 2026-11-27 — Multiple refusal diagnosis of M3's Lite reversion

- Based on fixed 5.4.0 docs/OSTF_LITE.md §§9–10, both SDKs collect multiple rejection reasons from the Core re-planning comparison and the OSTFP Manifest's independent conditions. Keep the traditional first reason and position and return up to 64 flags and over.
- If you cannot create a conversion candidate, you will refuse early. The building type testing and exam exam are not performed. The following reason is to address the default loss code and to deal with a refusal report including the original ID. The official release is not completed.

<a id="2026-11-27--m3のlite変換成功レポート"></a>
## 2026-11-27 — M3's Lite Conversion Success Report

- Following fixed 5.4.0 docs/OSTF_LITE.md §10 and schema/ostf-lite-1.0.schema.json's ConversionReport, both SDKs implemented a rigorous byte conversion success report. Record the specified URI and the actual I/O ID.
- The building type testing and exam exam are not performed. The following is to collect the reasons for the refusal of independence and to reflect in the refusal report. The official release is not completed.

<a id="2026-11-27--m3の最小ostfpからliteへの厳密な逆変換"></a>
## 2026-11-27 — M3's minimum OSTFP to Lite rigorous reverse conversion

- Following the fixed 5.4.0 docs/OSTF_LITE.md §9 and schema/ostf-package-manifest-1.4.schema.json, a strict reversion of minimum OSTFP was implemented in both SDKs. Because the required projectId does not have a default value, the calling side complies with the value specified by the rapper. If there are meaningful co-packing data or different Manifest song names from the Score, we will refuse.
- The building type testing and exam exam are not performed. The following is to implement a formal report using the actual converter and output identifier. The official release is not completed.

<a id="2026-11-27--m3の厳密なlite逆変換の拒否診断"></a>
## 2026-11-27 — Diagnosis of rigorous refusal of M3 Lite reversion

- See fixed 5.4.0 docs/OSTF_LITE.md §§9–10 and if both SDK's rigorous reversal conversion detects structural disconnection, make sure that the reason and the original JSON Pointer errors are returned. The existing SDK error code is kept.
- In the first implementation reporting disagreements, the official report covering all losses was not implemented. The building type testing and exam exam are not performed. The following is to deal with the strict reverse conversion of OSTFP in the scope of no meaningful co-packed documents, assets and metadata. The official release is not completed.

<a id="2026-11-27--m3の厳密なcoreからliteへのバイト逆変換"></a>
## 2026-11-27 — M3's rigorous bite conversion from core to lit

- Following the fixed 5.4.0 docs/OSTF_LITE.md §§9–10, both SDKs made it possible to obtain independent Core's original byte line, Lite output, both SHA-256 and byte lead. It accepts equal ten-degree lists and refuses entries where the numbers are rounded during reading.
- The building type testing and exam exam are not performed. The next is to structurate the reason for the refusal of strict conversion and then handle the OSTFP rapper. The official release is not completed.

<a id="2026-11-27--m3の厳密なcoreからliteへの論理値逆変換"></a>
## 2026-11-27 — M3's strict logical value reversion from core to lit

- Following the fixed 5.4.0 docs/OSTF_LITE.md §9, set up standard Lite labels in both SDKs and compare entries with re-deployed Core. Generated IDs are limited to if consistent, including the abuse of any fields and sequence order.
- The building type testing and exam exam are not performed. Next, it will add core-bit entries and result identifier, structuring the rejection reasons and advancing the treatment of OSTFP. The official release is not completed.

<a id="2026-11-27--m3のliteからのcoreバイト出力"></a>
## 2026-11-27 — Core byte output from M3

- Following the fixed 5.4.0 docs/OSTF_LITE.md §§1·8·10, both SDKs have added a bit line of Lite original and Core output and a converter API that returns the actual SHA-256 bit length. Set a maximum limit on the number of entrance and output bits and the number of events.
- The official conversion report and reverse conversion is not implemented. The building type testing and exam exam are not performed. The following is to deal with the logical values of rigorous conversion from Core to Lite and re-implementation. The official release is not completed.

<a id="2026-11-27--m3のliteバイト入力と時刻字句の検査"></a>
## 2026-11-27 — M3 Lite byte input and time letter testing.

- Following the fixed 5.4.0 docs/OSTF_LITE.md §§3–5, schema/ostf-lite-1.0.schema.json, both SDKs deployed the UTF-8 input and added API to keep the original byte line. Repeat keys and reject the number that the time appears at an effective point by rounding to the floating minor points.
- The building type testing and exam exam are not performed. The following is to deal with the core byte output and the identificator of the conversion source and conversion result. The official release is not completed.

<a id="2026-11-27--m3のlite論理値展開"></a>
## 2026-11-27 — M3's Lite Logical Value

- Following fixed 5.4.0 docs/OSTF_LITE.md §§3–8 and schema/ostf-lite-1.0.schema.json, test the logical values of Lite 1.0.0 in TypeScript and Python and generate Core 5.4.0 timeline, code, melody, and unsynchronous lyrics. The maximum number of events are generated.
- The building type testing and exam exam are not performed. The following is the duplicate key and numerical phrase test from the original byte line, the identificator of the conversion results, and strict cuts. The official release is not completed.

<a id="2026-11-27--m2のostfp副題追加削除プレビュー"></a>
## 2026-11-27 — M2 OSTFP Subtitle Add and Remove Preview

- Following the fixed 5.4.0 Core Song scheme and docs/PACKAGE_AND_MIGRATION.md §2, both SDKs implemented the OSTFP subtitles added and deletion preview. Share the calculations of existing reference lists, confirmed objects, SHA-256 and ZIP32 capacity after update.
- The building type testing and exam exam are not performed. To the following M3, fixed 5.4.0 docs/OSTF_LITE.md §§1–5 and implementation profile oriented support was confirmed. Next, we begin with the input test of Lite 1.0.0 and the accurate implementation of the default value, bar code and note time. The official release is not completed.

<a id="2026-11-27--m2の独立core副題プレビューとostfpでの追加削除"></a>
## 2026-11-27 — M2 Independent Core Subtitle Preview and Add and Remove in OSTFP

- Following the fixed 5.4.0 Core Song scheme and docs/PACKAGE_AND_MIGRATION.md §2, both SDKs implemented independent Core subtitles added and removed preview. Difference between the empty line and the absence of items. Add and delete storage in OSTFP is also implemented, using the same digest update processing as existing limited editing.
- The building type testing and exam exam are not performed. Next, implement a subtitle added and deleted preview in OSTFP. The official release is not completed.

<a id="2026-11-27--m2の独立core副題追加と削除"></a>
## 2026-11-27 — Add and Remove M2 Independent Core Subtitle

- See the fixed 5.4.0 schema/ostf-5.4.0.schema.json Song definition and implemented both subtitles added and explicit removal in SDKs. Combined the original, adds it immediately after the song name token, and remove the subtitle members and one canma.
- Add and remove preview and application to OSTFP is not implemented. The building type testing and exam exam are not performed. Next is to deal with the add-on and deletion preview of Independent Core. The official release is not completed.

<a id="2026-11-27--m2のostfp副題編集プレビュー"></a>
## 2026-11-27 — M2 OSTFP Subtitle Editing Preview

- Following the fixed 5.4.0 Core Song scheme and docs/PACKAGE_AND_MIGRATION.md §2, I added both SDK's OSTFP subtitles preview. The name and common processing requires reference, confirmation, and after update SHA-256 and ZIP32 output capacity.
- If the same value is changed, the list of objects and confirmed objects is empty. If there is confirmation in the same package documents, etc., we will miss the reference digest and ZIP32 capacity after update. The building type testing and exam exam are not performed. The following addresses the insert and explicit removal specifications if the subtitles do not exist. The official release is not completed.

<a id="2026-11-27--m2のostfp副題置換"></a>
## 2026-11-27 — M2 OSTFP Subtitle Replacement

- See fixed 5.4.0 Core Song scheme and docs/PACKAGE_AND_MIGRATION.md §2 and add API to replace the existing subtitles within OSTFP with both SDKs. With the same processing as song name editing, reference to the corresponding Production Expression DSP and update the Manifest digest and keep local asset and bonding.
- The subtitle preview package version and the subtitle add or delete are not implemented. The building type testing and exam exam are not performed. Next, implement the preview of the package version. The official release is not completed.

<a id="2026-11-27--m2の独立core副題編集プレビュー"></a>
## 2026-11-27 — M2 Independent Core Subtitle Editing Preview

- Following the Song definition of fixed 5.4.0 schema/ostf-5.4.0.schema.json, both SDK returns the pre-changing value, SHA-256, byte length, and change point in existing subtitles. Preview and storage use the same replacement process. The change point is empty.
- The building type testing and exam exam are not performed. The following is to verify the OSTFP's same-packed document dependency and determine the scope of application of re-connection processing for subtitles replacement. The official release is not completed.

<a id="2026-11-27--m2の独立core副題置換"></a>
## 2026-11-27 — M2 independent core subtitle replacement

- Fixed 5.4.0 schema/ostf-5.4.0.schema.json Song Definition and COMPLETE_MANUAL.md Subtitle Description. It added to the public API the operation to combine the original ID with TypeScript and Python and to replace only existing /song/subtitle string tokens. If the value is the same, the original will be returned.
- Add, delete, and apply to OSTFP for entries that do not exist by subtitles are not implemented. The building type testing and exam exam are not performed. Next, add the subtitles editing preview. The official release is not completed.

<a id="2026-11-27--m2のostfp曲名編集でのzip32出力容量"></a>
## 2026-11-27 — ZIP32 output capacity in M2 OSTFP song name editing

- Based on the fixed 5.4.0 docs/PACKAGE_AND_MIGRATION.md package structure, both SDKs have stored and shared uncompressed ZIP32 size calculations. When changes are not confirmed, the preview returns the predictive bite length and the upper flag exceeding. The local asset’s job manager is also included in the calculation.
- The building type testing and exam exam are not performed. Following, check the related document dependency with the fixed 5.4.0 scheme and start the limited editing of Core metadata other than the song name. The official release is not completed.

<a id="2026-11-27--m2のostfp曲名編集プレビューと出力の共通化"></a>
## 2026-11-27 — M2's OSTFP song name editing preview and output sharing

- Share the document update processing according to the fixed 5.4.0 docs/PACKAGE_AND_MIGRATION.md §2 in both SDKs and return SHA-256 after changes to each reference. If there is an external asset declaration, include the Manifest in the subject of confirmation.
- If there is confirmation, the change after value will be ignored. The building type testing and exam exam are not performed. The size and output limits of ZIP32 are addressed in a preview. The official release is not completed.

<a id="2026-11-27--m2のexpressionとportable-dspを含むostfp曲名再結合"></a>
## 2026-11-27 — M2 Expression and Portable DSP OSTFP Song Names Re-Connect

- Fixed 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` §2、`docs/MUSICAL_EXPRESSION.md` §9、`docs/PORTABLE_DSP.md` I also saw both 1.0 schemes. Updates the Score reference first with both SDK’s limited output and update the Expression DSP and Manifest Document Digest that refer to Production.
- History, Expression reports, DSP alternate render, Production's Audio Model, and extension are confirmed. The building type testing and exam exam are not performed. Next, you can share output processing and post the digest after each change in the preview. The official release is not completed.

<a id="2026-11-27--m2のproductionのみを持つostfp曲名再結合"></a>
## 2026-11-27 — OSTFP with only M2 Production re-connect

- Fixed 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` I refer to §2 and added the song name editing output that integrated the score, production and Manifest digest in both SDKs. Maintain local asset and binding.
- The Audio Model `scoreSha256` The host extension was excluded because of the need for separate confirmation and added to the confirmation subject of the preview. D6-111, the range of responsibility, API, and confirmation examples have been updated.
- Building Type Test and Examination Examples are not performed. The following addresses the scope of the re-connection of Expression and Portable DSP. The official standard and SDK release is not completed.

<a id="2026-11-27--m2のローカル素材付きostfp曲名限定出力"></a>
## 2026-11-27 — M2 Local Asset with OSTFP Song Name Limited Output

- Fixed 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` In accordance with §1 and §3, both SDKs have a local asset to update the OSTFP song name and the Score Digest. Maintain the asset’s pass byte line and bonding, and maintain the range of three-member dedicated API response.
- D6-111, the range of responsibility, API, and confirmation examples have been updated. Building Type Test and Examination Examples are not performed. The following is to deal with the limited re-connection of packages with only Production. The official standard and SDK release is not completed.

<a id="2026-11-27--m2の最小ostfp曲名限定出力"></a>
## 2026-11-27 — Minimum OSTFP of M2 limit output.

- Fixed 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` Following §1, the original ID is combined with both SDKs and returns the ZIP32 that has updated the score and Manifest digest of three members of OSTFP. The original, original passport, and non-modified document bits are retained.
- D6-111, the range of responsibility, API, and confirmation examples have been updated. Building Type Test and Examination Examples are not performed. The following is to deal with the output of the package with unchanged local asset and binding. The official standard and SDK release is not completed.

<a id="2026-11-27--m2のostfp曲名編集影響プレビュー"></a>
## 2026-11-27 — M2's OSTFP Song Name Editing Impact Preview

- Fixed 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` In accordance with §1 and §2, both SDKs report the digest references to Manifest native documents affecting the time of score change with document pass and JSON Pointer. History and untransparent data may be placed on the verification subject.
- D6-111, the range of responsibility, API, and confirmation examples have been updated. Building Type Test and Examination Examples are not performed. The next time we will deal with the limited output of Score Manifest integrated with the minimum OSTFP. The official standard and SDK release is not completed.

<a id="2026-11-27--m2の独立core曲名編集プレビュー"></a>
## 2026-11-27 — M2's Independent Core Song Name Editing Preview

- Fixed 5.4.0 `song.title` And on the basis of M2 policy, both SDKs added a preview reporting pre-editing identificators and song names and changes. Sharing the same byte generation as replacing, and re-connecting the original identificator in actual editing.
- D6-111, the range of responsibility, API, and confirmation examples have been updated. Building Type Test and Examination Examples are not performed. The following is to address the reference preliminary survey of digest affected by the OSTFP Score change. The official standard and SDK release is not completed.

<a id="2026-11-27--m2の独立core曲名限定編集"></a>
## 2026-11-27 — M2 Independent Core Song Name Limited Editing

- Fixed 5.4.0 scheme. `song.title` And in line with M2's limited editing policy, both SDKs added a song name editing that matched the original SHA-256 byte head. Replace only the relevant JSON string and keep the other byts and original.
- D6-111, the range of responsibility, API, and confirmation examples have been updated. Building Type Test and Examination Examples are not performed. The following is the editing preview and the result identifier. The official standard and SDK release is not completed.

<a id="2026-11-27--m1の固定visit-clip-choice依存診断"></a>
## 2026-11-27 — M1 Fixed Visit Clip Choice Dependency Diagnosis

- Fixed 5.4.0 `dependencies` and `ref` The Core Validator test was shared with both SDK’s fixed Visit lists. If there is a contradiction with the shared dependency of Clip Choice, return the input position and report the fixed Track with the candidate as unresponder.
- D6-111, the range of responsibility, API, and confirmation examples have been updated. Building Type Test and Examination Examples are not performed. The following is to deal with M2's independent Core title editing's original matching and range of changes. The official standard and SDK release is not completed.

<a id="2026-11-27--m1のclip-choice素材音源識別情報依存"></a>
## 2026-11-27 — M1's Clip Choice Asset, Audio Source and Identification Information Dependency

- Fixed 5.4.0 Core `ref` I looked at the lists and the storage locations. The independent Core Validator of both SDKs enables you to view the remaining types of storage IDs, such as asset, audio source settings, contributor and credit, phrase library, generation and history.
- D6-111, the range of responsibility, API, and confirmation examples have been updated. Building-type testing, testing, exam execution, acquisition and publication of external assets have not been carried out. The following is to share the dependence solution in a fixed Visit list. The official standard and SDK release is not completed.

<a id="2026-11-27--m1のclip-choiceハーモニー歌詞依存"></a>
## 2026-11-27 — M1's Clip Choice Harmony Lyrics Depending on

- Fixed 5.4.0 `ref`、`harmony`、`timeline`、`lyrics` I saw it. In both SDKs, the current code, scale, shape changes, and lyrics documents, phrases, units and alignment voice dependency can be solved by a Save ID.
- D6-111, the range of responsibility, API, and confirmation examples have been updated. Building Type Test and Examination Examples are not performed. The following is to deal with asset, sound source settings, and identification information dependence. The official standard and SDK release is not completed.

<a id="2026-11-27--m1のclip-choice依存参照validator診断"></a>
## 2026-11-27 — M1 Clip Choice Dependency Reference Validator Diagnosis

- Fixed 5.4.0 `dependencies`、`ref`、`clipChoices` I read the article 67 of Cor. In both SDKs, you will test the dependency scope and reference duplication and report the lack and ambiguity of the current corresponding type in JSON Pointer. Non-current references keep and distinguish non-response types.
- D6-111, the range of responsibility, API, and confirmation examples have been updated. Building Type Test and Examination Examples are not performed. The following is the solution of harmony and lyrics dependency. The official standard and SDK release is not completed.

<a id="2026-11-27--m1のcore-clip-choice-validator診断"></a>
## 2026-11-27 — M1 Core Clip Choice Validator

- Fixed 5.4.0 Core `clipChoices`、`clipChoiceGroup`、`clipCandidate` And inherited Core §67 §77 and Take/Comp §4. In both SDKs, the selection and candidates are referred to, repeated, ownership competition with Take Group, and unresolved sharing between different groups in JSON Pointer.
- D6-111, the range of responsibility, API, and confirmation examples have been updated. Building Type Test and Examination Examples are not performed. The following is to check the dependency references and treatment of the condition of the Clip Choice. The official standard and SDK release is not completed.

<a id="2026-11-27--m1のcore保存済みvisit上書きvalidator診断"></a>
## 2026-11-27 — M1 Core Saved Visit Up Validator Diagnosis

- Fixed 5.4.0 `takeVisitSelection51` See the following section: Take/Comp §9.1. In both SDK's independent Core Validator, limited Plan Visit, real source range, the replications of the above-written group and comp references are checked. Using the same processing as Production to show Plan and Visit reference errors in each input field.
- D6-111, the range of responsibility, API, and confirmation examples have been updated. Building Type Test and Examination Examples are not performed. The following is to deal with the core clip choice candidate and selection reference diagnosis. The official standard and SDK release is not completed.

<a id="2026-11-27--m1のaudio-compクロップ対応validator診断"></a>
## 2026-11-27 — M1 Audio Comp Crop Validator Diagnosis

- Fixed 5.4.0 inheritance Take/Comp §8 based on the existing crop fusion connected to both SDK packages Validator. Differences in position, genes, feeds and part feeds are expressed in the position of the output Region and add the matching result.
- D6-111, the range of responsibility, API, and confirmation examples have been updated. Building Type Testing, Testing and Execution, Audio Decoding and Publication are not performed. The following is to deal with the independent Validator diagnosis written on the Core Saved Visit. The official standard and SDK release is not completed.

<a id="2026-11-27--m1のaudio-comp構成regionメタデータvalidator診断"></a>
## 2026-11-27 — M1's Audio Comp Composition Region Metadata Validator Diagnosis

- Fixed 5.4.0 Production 0.7 Region/audioSource and inherited Take/Comp §8. In both SDKs, the candidate and output feed general, asset reference, and declaration frame range disorders report with JSON Pointer in the Region or Asset field. Audio Visit and Testing.
- D6-111, the range of responsibility, API, and confirmation examples have been updated. Building Type Testing, Execution, Decoding and Publication of Examples are not performed. Next, connect the crop diagnosis of the Gyne-Feed package to Validator. The official standard and SDK release is not completed.

<a id="2026-11-27--m1のaudio-compトランジションvalidator診断"></a>
## 2026-11-27 — M1 Audio Comp Transition Validator Diagnosis

- Fixed 5.4.0 Production 0.7 `takeTransition51` Based on Heritage Take/Comp §8, both SDK packages Validator made it possible to obtain the diagnosis of declaration window, candidate range, output duplication, and storage feed. Share the Audio Visit test and report the first disintegration per comp.
- D6-111, the range of responsibility, API, and confirmation examples have been updated. Building Type Test and Examination Examples are not performed. The following is to deal with the General Feed of the Region and the detailed diagnosis of the asset frame range. The official standard and SDK release is not completed.

<a id="2026-11-27--m1のcore-midi-comp-noteリンクと無音のvalidator診断"></a>
## 2026-11-27 — M1 Core MIDI Comp Note Link and No-Sound Validator Diagnosis

- Fixed 5.4.0 `takeNoteLink51` Based on Heritage Take/Comp §6 and §7, both SDK Core Validator reports with JSON Pointer of both ends of the link, group duplication, output Note ID collision and output gate's explicit intrusion into noise.
- D6-111, the range of responsibility, API, and confirmation examples have been updated. Building Type Test and Examination Examples are not performed. The following is to deal with Audio Comp’s transition window, output duplication, and Fed Manager Validator diagnosis. The official standard and SDK release is not completed.

<a id="2026-11-27--m1のcomp実体化済み出力validator診断"></a>
## 2026-11-27 — M1 Comp Realised Output Validator Diagnosis

- Fixed 5.4.0's inheritance Take/Comp §4 §6 . In both SDKs, the output is no, belonging, area, storage flag, reuse of control objects and MIDI output clips are reported with JSON Pointer.
- D6-111, the range of responsibility, API, and confirmation examples have been updated. Building Type Test and Examination Examples are not performed. Next is to deal with the note link of Core MIDI Comp and explicit noise. The official standard and SDK release is not completed.

<a id="2026-11-27--m1のcomp編集マップvalidator診断"></a>
## 2026-11-27 — M1 Comp Editing Map Validator Diagnosis

- Fixed 5.4.0 `midiCompRegion51`Production of 0.7 `audioCompRegion51` See Take/Comp § 5 and inheritance. In both SDK’s Core and Production Validator, the editing map gap, duplication and range, candidate and Take response, and no-sound zone references report with JSON Pointer.
- D6-111, the range of responsibility, API, and confirmation examples have been updated. Building Type Test and Examination Examples are not performed. The following is to treat the diagnosis of the flag in the absence of realised output, belonging and storage. The official standard and SDK release is not completed.

<a id="2026-11-27--m1のtake-group区間validator診断"></a>
## 2026-11-27 — M1 Take Group Area Validator Diagnosis

- Based on fixed 5.4.0 inheritance Take/Comp §3 and §4, both SDK's Core and Production Validator report the group replications of the same owner, the candidate replications of the same Take, the reference and the range of membership, and the replications of the unherited assets with JSON Pointer.
- D6-111, the range of responsibility, API, and confirmation examples have been updated. Building Type Test and Examination Examples are not performed. The following is to deal with the distribution of the comp editing maps and the diagnosis of candidate references. The official standard and SDK release is not completed.

<a id="2026-11-27--m1のsectionアンカーと親takeのvalidator診断"></a>
## 2026-11-27 — M1 section anchor and parent take validator diagnosis

- Based on fixed 5.4.0 inheritance Take/Comp §3 and §4, both Core and Production SDK Validator report the disintegration of Section anchor, repeat of Take ID, lack of parent reference and cycle with JSON Pointer. Reproduction and testing.
- D6-111, the range of responsibility, API, and confirmation examples have been updated. Building Type Test and Examination Examples are not performed. The following is the diagnosis of the group and candidate’s area and scope. The official standard and SDK release is not completed.

<a id="2026-11-27--m1のlive選択と履歴のvalidator診断"></a>
## 2026-11-27 — M1 live selection and history Validator diagnosis

- Fixed 5.4.0 `takeLiveSelection51`、`takeLiveCandidate51`、`takeSelectionHistory51` And inherited Take/Comp §9.2 and §12. In both SDK's Core and Production Validator, the live candidate and weight and history order diagnoses are ⁇  with JSON Pointer. Reproduction and testing.
- D6-111, the range of responsibility, API, and confirmation examples have been updated. Building Type Test and Examination Examples are not performed. Next is the section anchor and parent take reference diagnosis. The official standard and SDK release is not completed.

<a id="2026-11-27--m1のproduction-audio保存済みvisit上書きvalidator"></a>
## 2026-11-27 — M1 Production Audio Saved Visit Up Validator

- Fixed 5.4.0 `takeVisitSelection51` And in accordance with Take/Comp §9.1, both SDK packages Validator are saved to diagnose reproduction, reference errors, invalid source selection and non-cross. Production returned the document pass and reference position and set a default 100,000 work limit.
- D6-111, the range of responsibility, API, and confirmation examples have been updated. Building Type Test and Examination Examples are not performed. The following is the live policy and history of occurrence diagnosis. The official standard and SDK release is not completed.

<a id="2026-11-27--m1のproduction-audio保存時選択validator"></a>
## 2026-11-27 — Select M1 Production Audio Saving Validator

- Fixed 5.4.0 Production 0.7 and inherited Take/Comp §4–6 storage time choice diagnosis made available from both SDK packages Validator. The document pass, JSON Pointer, the target ID returned and ⁇ ined the diagnostic code of the traditional check-in.
- D6-111, the range of responsibility, API, and confirmation examples have been updated. Building Type Test and Examination Examples are not performed. The following is the reference diagnosis written on Audio Visit. The official standard and SDK release is not completed.

<a id="2026-11-27--m1のcore-take-group-validator"></a>
## 2026-11-27 — M1 Core Take Group Validator

- Fixed 5.4.0 inheritance Take/Comp §4 and §5 matching limited Validator added to both SDKs. Returns the Group Comp ID, own Track, and time selection problems with the diagnostic code and JSON Pointer, and share the limited Visit check and check.
- STATUS, D6-111, compatibility range, API, and confirmation examples have been updated. Building Type Test and Examination Examples are not performed. Next, connect the selection diagnosis of the Production Audio storage to the Validator package. The official standard and SDK release is not completed.

<a id="2026-11-27--m1のtake-group識別子と保存時選択"></a>
## 2026-11-27 — M1 Take Group ID and Save Time Choice

- Fixed 5.4.0's inheritance Take/Comp §4 and §5 was viewed. In both SDK's Core Visit lists, regardless of the track implementation policy, group ID, own track and comp reference are checked. In addition to the existing diagnosis of audio, we check the lack of group owned channels and the breach of species.
- D6-111, the range of responsibility, API, and confirmation examples have been updated. Building Type Test and Examination Examples are not performed. Following is Validator for Take Group diagnosis and occurrences. The official standard and SDK release is not completed.

<a id="2026-11-27--m1のtake-group-live選択と選択履歴"></a>
## 2026-11-27 — Take Group M1 live selection and selection history

- Fixed 5.4.0 `takeLiveSelection51`、`takeLiveCandidate51`、`takeSelectionHistory51` And inherited Take/Comp §9.2 and §12. In both SDKs, check the current live candidate and weight, history order, and keep history deleted ID. Audio live screening and testing.
- If the total number of limited candidate weights exceeds the number range, the audio live choice normalizes the ratio with the maximum weight. D6-111, the range of responsibility, API, and confirmation examples have been updated.
- Building Type Test and Examination Examples are not performed. The following addresses the consistency of Take Group’s ID and storage time choices. The official standard and SDK release is not completed.

<a id="2026-11-27--m1のproduction-audio-take区間所有"></a>
## 2026-11-27 — M1 Production Audio Take Area

- Fixed 5.4.0 Production 0.7 `audioTake51`、`audioTakeGroup51` We have seen Take/Comp §3 and §4. In both SDKs, you will check the repeat of the same Take internal candidates, the same channel group, the unrelated Region and the group half-open interval.
- D6-111, the range of responsibility, API, and confirmation examples have been updated. Building Type Test and Examination Examples are not performed. The following addresses the current and past references of live choices and history. The official standard and SDK release is not completed.

<a id="2026-11-27--m1のaudio-compクロップのフェード包絡"></a>
## 2026-11-27 — M1 Audio Comp Crop Feed Package

- Fixed 5.4.0 of Production 0.7 Region Feed Rules and Heritage Take/Comp §8. In both SDKs, the original feed will be kept in power or not expressed in the existing Region feed because of the cutting part of the lamp.
- D6-111, the range of responsibility, API, and confirmation examples have been updated. Building Type Testing, Testing and Execution, Audio Decoding and Publication are not performed. The following is to deal with the duplication between the candidate zones within Audio Take and the group range within the channel. The official standard and SDK release is not completed.

<a id="2026-11-27--m1のaudio-compクロップのゲインと端数フレーム"></a>
## 2026-11-27 — M1 Audio Comp Crop Genes and End Number Frame

- Fixed 5.4.0 Production 0.7 Region `gainDb` I have seen Take/Comp §8. Both SDKs return consistency and calculable ideal frame range in separate items. The score is returned in a set of accurate string lines, and the round or stored data is not updated.
- D6-111, the range of responsibility, API, and confirmation examples have been updated. Building Type Testing, Testing and Execution, Audio Decoding and Publication are not performed. The following addresses the maintenance and possibility of the original feed package. The official standard and SDK release is not completed.

<a id="2026-11-27--m1のproduction-audio-compクロップ照合"></a>
## 2026-11-27 — M1 Production Audio Comp

- Based on fixed 5.4.0 Production 0.7 and inherited Take/Comp §8, both SDKs match the transition-free region output. Fit is the starting position and the rate, and Native is the starting position and the end position after the time count.
- D6-111, the range of responsibility, API, and confirmation examples have been updated. Building Type Testing, Execution, Decoding and Publication of Examples are not performed. Next is to deal with the gen and end-number frame similar revelation. The official standard and SDK release is not completed.

<a id="2026-11-27--m1のproduction-audio-comp構成regionの素材範囲"></a>
## 2026-11-27 — M1 Production Audio Comp Configuration Region Asset Range

- Fixed 5.4.0 Production 0.7 Region AudioSource and Heritage Take/Comp §8 based on both SDKs to check the candidate and full output group range, total feed manager, and declaration frame range. We shared the existing asset frame limit testing.
- D6-111, the range of responsibility, API, and confirmation examples have been updated. Building Type Testing, Execution, Decoding and Publication of Examples are not performed. The following is the Native/Fit Crop Position and Rate Test. The formal standards and the release of SDK are not prepared.

<a id="2026-11-27--m1のproduction-audio-comp線形出力フェード"></a>
## 2026-11-27 — M1 Production Audio Comp Linear Output Feed

- Fixed 5.4.0 Production 0.7 Region Feed and Heritage Take/Comp §8 based on both SDK `regions` Repeat the output and declaration window and check the consistency of the head of Fed. The sound and storage values do not change.
- D6-111, the range of responsibility, API, and confirmation examples have been updated. Building Type Test and Examination Examples are not performed. The following is to deal with the Fed General in the Region and the scope of decoded assets. The formal standards and the release of SDK are not prepared.

<a id="2026-11-27--m1のproduction-audio-compトランジション窓"></a>
## 2026-11-27 — M1 Production Audio Comp Transition Window

- Fixed 5.4.0 Production 0.7 `takeTransition51` I have seen Take/Comp §8. In both SDKs, the transition window connectivity point, the source Tick range of both candidates, the duplication of each other windows, and the integration with the output mode are checked.
- D6-111, the range of responsibility, API, and confirmation examples have been updated. Building Type Test and Examination Examples are not performed. The following is to deal with the integration of the replicated Region and the preservation feed. The official standard and SDK release is not completed.

<a id="2026-11-27--m1のproduction-audio-comp編集マップ"></a>
## 2026-11-27 — M1 Production Audio Comp Edition Map

- Fixed 5.4.0 Production 0.7 `audioComp51`、`audioCompRegion51` And inheritance Take/Comp §5 and §6. Save in both SDK's Audio Visit lists Comp's entire area covered, check the candidate Region reference and area internal package, source and output uninterrupted integration.
- D6-111, the range of responsibility, API, and confirmation examples have been updated. Building Type Test and Examination Examples are not performed. Next, check the transition window connection point, candidate range and output mode. The official standard and SDK release is not completed.

<a id="2026-11-27--m1のproduction-audio-take-groupアンカーと親参照"></a>
## 2026-11-27 — M1 Production Audio Take Group Anker and Parents

- Fixed 5.4.0 Production 0.7 `audioTakeGroup51.sectionId`、`audioTake51.parentTakeId` We have seen Take/Comp §3 and §4. Section anchor crossings, parent-reference group solution and circular testing were shared with Core MIDI in both SDKs.
- D6-111, the range of responsibility, API, and confirmation examples have been updated. Building Type Test and Examination Examples are not performed. The following addresses the area, candidate references and transition boundaries of the Audio Comp editing map. The official standard and SDK release is not completed.

<a id="2026-11-27--m1の保存済みproduction-audio-visit上書き"></a>
## 2026-11-27 — M1 is stored on Production Audio Visit.

- Fixed 5.4.0 Production 0.7 `audioTakeGroup51`、`takeVisitSelection51` See the following section: Take/Comp §9.1. In both SDKs, the audio comp recordings stored in another limited plan/Visit are also checked. In Core and Audio, we shared the test of group unity and source area.
- We modified the reference of the outdated audio-zone helper in the commoning of the source areas and made Visit's General Manager and Tick to a different variable. D6-111, the range of responsibility, API, and confirmation examples have been updated.
- Building Type Test and Examination Examples are not performed. The following is to deal with the Audio Take Group’s Section anchor, parent references and Audio Comp maps. The official standard and SDK release is not completed.

<a id="2026-11-27--m1の保存済みcore-midi-visit上書き"></a>
## 2026-11-27 — M1 is saved on Core MIDI Visit

- Fixed 5.4.0 `takeVisitSelection51` And the Integrated Manual in Heritage Take/Comp §9.1 was viewed. In both SDKs, fixed Track preserves the limit Plane/Visit, group duplication, Comp reference, and the crossover between the source area. The source area solution was shared with the existing Audio Visit view.
- D6-111, the range of responsibility, API, and confirmation examples have been updated. Building Type Test and Examination Examples are not performed. The following applies the equivalent testing to the stored text of the Production Audio Take Group. The official standard and SDK release is not completed.

<a id="2026-11-27--m1のcore-midi-take-groupアンカーと親参照"></a>
## 2026-11-27 — M1 Core MIDI Take Group Anker and Parents

- Fixed 5.4.0 `midiTakeGroup51.sectionId`、`midiTake51.parentTakeId` And the Integrable Manual of Heritage Take/Comp §3 §4 referred to. In both SDKs, the anchor’s reference solution and the crossover between the source area, the parent’s reference and the cycle within the group are checked.
- D6-111, the range of responsibility, API, and confirmation examples have been updated. Building Type Test and Examination Examples are not performed. The following is to deal with the checking of the visitor references during storage, including other limited plans. The official standard and SDK release is not completed.

<a id="2026-11-27--m1のcore-midi-takecomp-clip重複"></a>
## 2026-11-27 — M1 Core MIDI Take/Comp Clip Repeat

- Fixed 5.4.0 `clip`、`midiTake51`、`midiComp51`、`midiTakeGroup51` And the Integrable Manual in Heritage Take/Comp §3 §4 §6 .
- In both SDK’s fixed Visit lists, you will check the replications of the candidates within the same Take, output within the same Comp, between the same Track groups, and the half-open interval of the group and the unrelated Clip. Keep the preservation order.
- D6-111, the range of responsibility, API, and confirmation examples have been updated. Building Type Test and Examination Examples are not performed. The following section anchor, parent take reference and cycle, and the remaining comp output will deal with the meaning verification. The official standard and SDK release is not completed.

<a id="2026-11-27--m1の固定visit入口bank-select"></a>
## 2026-11-27 — M1 fixed Visit entrance Bank Select

- Fixed 5.4.0 `controlChangeEvent`、`programChangeEvent` And the Integrable Manual of Heritage Core §86 §92 was seen. In both SDKs, each Program Change entrance connects the CC 0 and 32 that are ahead of the same logical path to differentiate the collision between the defects and the order.
- D6-111, the range of responsibility, API, and confirmation examples have been updated. Building Type Test and Examination Examples are not performed. The following is to deal with the duplication of the Take and Comp's Clip area and the meaning verification of the remaining Comp output. The official standard and SDK release is not completed.

<a id="2026-11-27--m1の固定visit入口midi値"></a>
## 2026-11-27 — M1 fixed Visit entrance MIDI value

- Fixed 5.4.0 `controlChangeEvent`、`programChangeEvent`、`pitchBendEvent` And the Integrable Manual of Heritage Core §86 §92 was seen. In both SDK entrance lists report the final input value for each logical path and parameter and treat the collision of the maximum order key as unresolved.
- D6-111, the range of responsibility, API, and confirmation examples have been updated. Building Type Test and Examination Examples are not performed. The following is to deal with Bank Select and Program Change responsibilities, and the remaining Comp output meaning verification. The official standard and SDK release is not completed.

<a id="2026-11-27--m1の固定visit入口midi順序キー"></a>
## 2026-11-27 — M1 fixed Visit entrance MIDI order key

- Fixed 5.4.0 subject MIDI event definitions and integrated manual in heritage Core §86 §92. Report the order keys of the CC, Program Change and Pitch Bend recorded on the entry between the series in both SDKs and differentiate conflicts and unresolved routes on the same logical path.
- D6-111, the range of responsibility, API, and confirmation examples have been updated. Building Type Test and Examination Examples are not performed. The following is to deal with the status indicated in the entrance and the meaning verification of the remaining Comp output. The official standard and SDK release is not completed.

<a id="2026-11-27--m1の固定visit-midi論理経路"></a>
## 2026-11-27 — M1 Fixed Visit MIDI Logical Pathways

- Fixed 5.4.0 `midi`、`midiBus`、`trackMidi` And the Integrable Manual of Heritage Core §82-84, §92, §96 referred.
- In both SDK's initial state warnings, logical bus reference status and effect channel report. Maintain the storage value of the event and supplement the missing one channel Track. Physical ports and equipment are treated unresolved.
- D6-111, the range of responsibility, API, and confirmation examples have been updated. The SDK build-type testing, testing and publication of examples have not been carried out. The following is to deal with the order of events specified in the input Tick and the remaining meaning verification of the Comp output. The official standard and SDK release is not completed.

<a id="2026-11-27--m1のcore-midi-comp-noteリンクと明示的無音"></a>
## 2026-11-27 — M1 Core MIDI Comp Note Link and Clear Noise

- Fixed 5.4.0 `takeNoteLink51` Based on Take/Comp §6 and §7 of the Integrated Manual, both SDKs check the intersection between both ends of the Note Link and the replica of the group, output gate and no-sound zone.
- D6-111, the range of responsibility, API, and confirmation examples have been updated. Building Type Test and Examination Examples are not performed. The following is to deal with MIDI Bus and Channel Solution, explicit initial status, and the remaining meaning verification of Comp output. The official standard and SDK release is not completed.

<a id="2026-11-27--m1のcore-midi-compマップ検査"></a>
## 2026-11-27 — M1 Core MIDI Comp Map Test

- Fixed 5.4.0 `midiCompRegion51` And the Integrated Manual in Heritage Take/Comp §5.
- In both SDK’s fixed Visit lists, comp maps are covered between the entire area, stored in order, source’s Take/Clip membership and area-interpacked, silence reference prohibition check.
- D6-111, the range of responsibility, API and verification for developers have been updated. Building Type Test and Examination Examples are not performed. The following addresses the Notelink and explicit noise testing, MIDI pathways and initial diagnosis according to §6 and §7. The official standard and SDK release is not completed.

<a id="2026-11-27--m1の外部midi初期状態の警告"></a>
## 2026-11-27 — M1 external MIDI early state warning

- Fixed 5.4.0 Core `controlChangeEvent`、`programChangeEvent`、`pitchBendEvent` And see the rules of pronunciation and cutting in the fixed Visit of the Integrated Manual.
- In both SDK’s fixed Visit check-in, the target event before the start of the serial zone is separated as an alert for the external MIDI initial state. The Tick's list of events and original are currently ⁇ ined.
- D6-111, API, range of response, and verification for developers are updated. Building Type Test and Examination Examples are not performed. The following addresses the comp map’s reference and interval verification and the indicated MIDI route and initial status. The official standard and SDK release is not completed.

<a id="2026-11-27--m1の固定visit-clip-choice選択"></a>
## 2026-11-27 — M1 Fixed Visit Clip Choice Choice

- Fixed 5.4.0 Core `clipChoices`、`clipChoiceGroup`、`clipCandidate` And the Integrable Manual of Heritage Cor § 67, § 77.
- In both SDKs, it deals with the current explanation candidate and null to keep the clip active when stored. If multiple groups refer to noncurrent or the same clip, the relevant fixed Track will be ⁇  as unresponsible.
- D6-111, the range of responsibility, API and verification for developers have been updated. Building Type Test and Examination Examples are not performed. The following is to deal with the initial state of the external MIDI and the meaning verification of the comp output. The formal standards and the release of SDK are not prepared.

<a id="2026-11-27--m1の固定visit-core-midi-comp選択"></a>
## 2026-11-27 — M1 Fixed Visit Core MIDI Comp

- Fixed 5.4.0 Core `midiTakeGroup51`、`midiComp51`、`takeVisitSelection51` And the Integrable Manual of Heritage Take/Comp §6, §9.1 was viewed.
- When stored in both SDK's fixed Visit lists, Comp, Plan/Visit other Comp, solves explicit noise and deals with the realised Clip's Note Gate and MIDI references. Keep the original and preserved flag.
- D6-111, SDK compatibility range, API, and developers confirmation examples have been updated. Building, type testing, testing, confirmation examples, audio processing, publication are not performed.
- The following addresses the Clip Choice selection solution by Cor §77 inheritance, external MIDI initial state, and Comp output meaning verification. The official standard and SDK release is not completed.

<a id="2026-11-27--m1のfixed-visitノートゲートとmidi参照"></a>
## 2026-11-27 — M1 Fixed Visit Note Gate and MIDI

- Fixed 5.4.0 Core Track, Clip, Note, MidiEvent definitions and the Integrated Manual for Fixed Visit pronunciation, sequence connection and cutting.
- In both SDKs, you will investigate the Tick Gate and MIDI references and distinguish continuity, cutting, conditioned probability, and non-active objective Notes across the sequence range. Core Take/Comp and Clip Choice’s objective Track are listed in this report’s non-responsible list.
- D6-111, API, manual and examples update. Build-type testing, test, audio, MIDI output and examples are not performed.
- The next time we will deal with the limited Visit’s Take/Comp output, Clip Choice and MIDI initial status. The official standard and SDK release is not completed.

<a id="2026-11-27--m1の有限visit-core-track入力条件"></a>
## 2026-11-27 — M1 Limited Visit Core Track Input Conditions

- Fixed 5.4.0 Core 5.4.0 performancePlan VisitPart Track.enabled definitions and integrated manual limit Visit, Production Channels and sound sources independence.
- In both SDK’s limited Visit list, Track’s validity status, Part/default implementation policies, corresponding channels and Solo-master route flags are returned. Score deals with entries and Production Region independently.
- D6-111, API, manual and confirmation examples updated. SDK buildings, type testing, tests, examples execution, audio processing, and publication are not carried out.
- The next time will deal with the effectiveness of the clips in Fixed Visit and the pronunciation and cut limits of the Notes/MIDI events. The formal standard and SDK release is not completed.

<a id="2026-11-27--m1の有限visit内tickとproduction再生前提の合成"></a>
## 2026-11-27 — M1 Limited Visit Tick and Production Reproduction Principles Synthesis

- Fixed 5.4.0 inheritance Take/Comp §9.1 and Production reintroduction §24.1–3.
- In both SDKs, Visit relative Tick was drawn into the original source Tick and the selection of one Tick point and the production status at that time were summarized in the same view. Management Regions only write up when you read and save the mute and maintain the automatization and storage data of the ordinary Regions.
- D6-111, API, Developer Manual and Examples Updated. Building, type testing, testing, exam execution, audio processing, and publication are not carried out.
- The next time, we will track the entry conditions of the Limited Visit’s Score derived Track independently from the Production Region. The formal standard and SDK release is not completed.

<a id="2026-11-27--m1のsolosolosafeソース選択"></a>
## 2026-11-27 — Choose the M1 Solo/SoloSafe source

- Fixed 5.4.0 Integrated Manual Heritage Production §22.1–3 referred to and recorded his position as a former portable choice candidate in the 6.0 draft.
- In both SDKs, it requires the output and validity of the Tick to the solo bus, reflecting the track/audioTrack’s solo and soloSafe. Report the master path candidate and key signal candidate after selection, not determining the real sign or hearing output.
- D6-111, API, Developer Manual, Confirmation Examples Update. Building, type testing, testing, exam execution, audio processing, and publication are not carried out.
- The next time, we will combine the selection, source position and designated Tick's Production status in one limited list. The formal standard and SDK release is not completed.

<a id="2026-11-27--m1の指定tickの出力センドサイドチェーン"></a>
## 2026-11-27 — M1 designated Tick output and sand side chain

- Fixed 5.4.0 Integrated Manual Heritage Production's Mute Sidechain Automation Rules and §22.3 Candidate Description.
- Add both SDK’s specified Tick report output/sand/side chain local conditions. Connect the sendenabled, mute, followMute, and device enabled to check the master reach of the audio output path. Depending on the conditions, the keys are available but not usually added to the output route.
- Update D6-111, API, Developer Manual and Examples. Building, type testing, testing, confirmation examples and audio processing are not performed, publication is not performed.
- The next time we will deal with the difference between the source selection of Solo/SoloSafe and the availability of side-chain and host signals. The formal standards and the release of SDK are not prepared.

<a id="2026-11-27--m1の指定ソースtick再生前提"></a>
## 2026-11-27 — The M1 designated source Tick reproduction condition.

- Fixed 5.4.0 Heritage Production Automation Take/Comp Save Time Choice and view the valid/Bipass Rules in docs/PORTABLE_DSP.md §2.
- Both SDKs have added a single source Tick storage choice, Region/Channel Mut and device control reading-specific synthesis. Examining the MUT dismantling of the ordinary Region and the direct asset presumption of the dynamically activated device. The Channel Mut reports independently from the asset requirement.
- Update D6-111, API, manual and confirmation examples. Dependency introduction, building, type testing, testing, audio processing, and publication are not carried out.
- Next time we will track the conditions of effective routing, including the sand validity and the side chain followMute. The official standard and SDK release is not completed.

<a id="2026-11-27--m1のソースtick-productionオートメーション"></a>
## 2026-11-27 — M1 Source Tick Production Automation

- Inheritance of the Fixed 5.4.0 Integrated Manual Production Automation and §24.3, Take/Comp Management Region Rules, Production 0.7.0 Automation and Automation Target.
- In both SDKs, it returns the point, retention, linear support and static values from the source Tick. Explain the opque device values before the first point or outside the region area, refusing the objects' ambiguity, repeated rail point, type and value area disconnection.
- Update D6-111, API, manual and use examples. Building, type testing, testing, exam execution, audio processing, and external publication are not carried out.
- The next time, the valued value will be combined with the channel/Region mute and the device selection, in accordance with the replay for the specified time. The formal standard and SDK release is not completed.

<a id="2026-11-27--m1のnative位相とフレーム窓枯渇"></a>
## 2026-11-27 — M1 native position and frame window is tired.

- Fixed 5.4.0 Take/Comp §9.1, the integrated manual of the old Production §24.2, Core 5.4.0 tempo, and Production 0.7.0 audioSource. The status of the former candidate was recorded in D6-111.
- Both SDKs accumulate the original tempo from the beginning of the Region and report the ideal frame position in native mode and the depletion of the declaration window. Analyzed binary64 BPM is a reasonable number processing that shows the unknown pace, metadata deficiency and accuracy top limit.
- D6-111, API, Developer Manual and Expectations Updated. SDK buildings, type testing, testing, confirmation examples, audio processing and publication are not carried out.
- The next time we deal with the SourceTick ratings for Production Automation and the unresolved device value before the first point. The formal standards and the release of SDK are not prepared.

<a id="2026-11-27--m1のvisit境界とfitモードの理想フレーム位相"></a>
## 2026-11-27 — M1 Visit boundaries and fit mode ideal frame position

- Consulted Take/Comp §9.1 and inherited Production “Performance Plan re-entry” §§24.1–2 in 5.4.0 docs/COMPLETE_MANUAL.md, and audioRegion in Production 0.7.0.
- In both SDKs the original source area, Visit relative Tick, sequence, cutting and Visit start report. Use the region's original location to calculate the exact score of the ideal frame position for the Tick Offset and fit mode for feed rating. Native mode returns the original frame window.
- Update D6-111, API, Developer Manual and Expectations. SDK buildings, type tests, tests, examples execution, audio processing, and external publication are not carried out.
- The next time, we accumulate the original source tempo for native mode and determine the frame window exhaust. Following the SourceTick Production Automation process. The formal standard and SDK release is not completed.

<a id="2026-11-27--m1の自由ライブcomp選択"></a>
## 2026-11-27 — M1 Free Live Comp Choice

- Fixed 5.4.0 docs/COMPLETE_MANUAL.md in heritage Take/Comp §9.2 and product 0.7.0 takeLiveSelection51 and takeLiveCandidate51.
- Add fixed, manual, cycle, random and weighted options to both SDKs. The candidate ID, weight and host input are checked. If there is no required start number or extract value, or if the specified Comp is not found, we will return the option when saved for reasons. Start, save Flag Update, and limit Visit changes are not made.
- Update D6-111, API, Developer Manual and Code Examples. SDK buildings, type tests, tests, examples execution, audio processing, and external publication are not carried out.
- The next time, the limited Visit will continue to treat the bonding, cutting boundaries and source time and position and clarify the prerequisite of reproduction processing. The formal standard and SDK release is not completed.

<a id="2026-11-27--m1の有限visitと音声compのソース区間"></a>
## 2026-11-27 — M1 Limited Visit and Audio Comp Source Area

- In fixed 5.4.0 docs/COMPLETE_MANUAL.md in heritage Take/Comp §9.1–2, Core 5.4.0 performanceVisit PerformancePlan, Production 0.7.0 takeVisitSelection51 and audioTakeGroup51 have been viewed.
- Added an API to both SDKs that specifies a limited Plan/Visit. Distinguish the clear-script and save-options and no-sounds, and typically project the realisation output of the Region and the Option Comp between non-serial source areas. Set a maximum limit on the cross-section number and the data during storage does not change.
- D6-111, API and Developer Manual updated. SDK buildings, type testing, testing, verification examples, audio processing, and external publication are not carried out.
- The next time we will review the policy of free live choice and deal with source status, position and automation at Visit borders. The formal standard and SDK release is not completed.

<a id="2026-11-27--m1のネイティブ装置状態と保持レンダー"></a>
## 2026-11-27 — M1's Native Device Status and Maintenance Render

- Fixed 5.4.0 docs/PORTABLE_DSP.md §2·§13, docs/COMPLETE_MANUAL.md's Hereditary Device Status Rules, Production 0.7.0's stateAssetId and Portable DSP 1.0.0's RenderAlternative.
- In both SDKs, the device’s status pluginState use and binding, report the need to save native choices. The retention render combines the Production Pin, Device Graph Asset, Region Source Channel and Tick range, and combines the retention time Region choice.
- D6-111, update the API, use examples and manual. Building, type testing, testing, use cases, audio processing, and publication are not performed.
- The next time we will deal with the rules of limited visit selection and live choice. Real playback, alternative render layout and original signal detection complete testing, official standards and SDK release are not completed.

<a id="2026-11-27--m1の保存時audio-region選択と素材前提"></a>
## 2026-11-27 — M1 storage time Audio Region choice and asset prediction

- In fixed 5.4.0 docs/COMPLETE_MANUAL.md in heritage Take/Comp "Materialized output, saved flags and atomicity" § 6, Production 0.7.0 in audioRegion, audioTakeGroup51 and audioComp51 was seen.
- To both SDK's storage time playback condition, the regular non-mute Region and the selection Comp's realised output direct asset testing was added. Differentiate the candidate/non-selective Comp output/muted ordinary region and report the contradictions of the reference or preservation flag. During the selection, the DSP combines the results of the existing device.
- D6-111, API, manual and example updates. Build, type testing, testing, example execution, audio processing, and publication to GitHub are not carried out.
- The next time we match the state of the Native Brender device and the history of the alternative brender, then we deal with Visit/Live choice and time conditions. The formal standards and the release of SDK are not prepared.

<a id="2026-11-27--m1のproduction宣言ルーティング"></a>
## 2026-11-27 — M1 Production Declaration Routing

- Fixed 5.4.0 docs/COMPLETE_MANUAL.md's inheritance Production Output and Sand Side Chain Rules and Schema/ostf-production-session-0.7.schema.json's Channel Send and SidechainConnection.
- Report the declaration graph that connects output, sand and side chain in both SDKs. Record the non-conformity of reference and device ownership and subject type, and check the 5.4 declaration cycle, including the side of the invalid setting. Routing is not assessed.
- D6-111, API references, developer manual and use examples updated. Construction, type testing, testing, use cases and publication are not carried out.
- The next time you will identify the chosen rendering method and the real Audio Region for the play-up conditions and distinguish it from the only alternative asset to be retained. The formal standards and the release of SDK are not prepared.

<a id="2026-11-27--m1のproductionスロットと必須サイドチェーン"></a>
## 2026-11-27 — M1 Production Slots and Required Side Chain

- Fixed 5.4.0 docs/PORTABLE_DSP.md §2–3, Docs/COMPLETE_MANUAL.md in Heritage Production Device and Side Chain Rules, Production 0.7.0 channel/SidechainConnection.
- In both SDKs, use DeviceIds to identify the slots of the portable device and match the graph width of effect/utility. Check the accurate response, sound source, width, repeat and disable settings of targetPortId and report the required ports that lack effective connection.
- D6-111, API, added to the Developer Manual. SDK buildings, type testing, tests, examples execution, audio processing, and publication are not carried out.
- The next time, we will integrate the output routes of Production, the dependence of the sand and side chain to verify the cycle and selection reproduction requirements. The formal standards and the release of SDK are not prepared.

<a id="2026-11-27--m1のdsp型付き接続と瞬時循環"></a>
## 2026-11-27 — M1 DSP-type connection and instant cycle

- Fixed 5.4.0 docs/PORTABLE_DSP.md §3–4 and schema/ostf-portable-dsp-1.0.schema.json Channels, InputPort, Connection nod definitions.
- In both SDKs check the signal type and width of the chosen graph, endpoint and named port, mandatory input, and output connection. Except from instant dependency, the positive frame delay enters the circle on all nodes. The output ancestors use the original line.
- Added expectations to the D6-111 and API manual. Building, type testing, testing, example execution, audio processing, and external publication are not performed.
- Next time, connect the Production channel with the slot width of the selected device and check the side chain port ID width and required input. The formal standard and SDK release is not completed.

<a id="2026-11-27--m1のportable-dspデバイス選択と出力依存"></a>
## 2026-11-27 — M1 Portable DSP Device Selection and Output Dependency

- Fixed 5.4.0 docs/PORTABLE_DSP.md §2–4·§11.2, Production 0.7.0 devices and Portable DSP 1.0.0 connection sample player definitions.
- Both SDKs have been added static portable selection and graph ID, role and production pin combination, connection endpoint and graph output testing, and output ancestors list. Following the entire nod rating of 5.4, the asset reference in the selective chart is not cut by output ancestors. It is also active in the bipas. The sample player's declaration rope area is also checked.
- D6-111, API, manual and use examples updated. Only source confirmation. Building, type testing, testing, exam execution, audio decoding, and external publication are not carried out.
- The next time, we will check the signal type and width of the end point, except for the necessary port and delay. Then extend the range to the Production Channel and Side Chain. The formal standard and SDK release is not completed.

<a id="2026-11-27--m1のdsp素材メタデータとグラフ範囲"></a>
## 2026-11-27 — M1 DSP asset metadata and graph range

- Fixed 5.4.0 docs/PORTABLE_DSP.md §9.3 §11.2, Portable DSP 1.0.0 kernel, samplePlayerNode Graph definition, and production 0.7.0 audioSource definition.
- In both SDKs, the external FIR factor declaration byte manager, sample player and audio IR's rate channel source frame area will be checked, and the condition of binding will report as a result of independence. Direct asset reference included a DSP graph ID and added a graph ID list to the use case.
- Update the D6-111 and API and Developer Manual. Only source confirmation, dependent installation, SDK build, type testing, testing, examples run, audio decoding, and publication are not performed.
- The next time, follow the render selection and graph line for the Production device and check the asset closure for each operation. The sample player's loop area is also added to the test subject. The formal standards and the release of SDK are not prepared.

<a id="2026-11-27--m1のexpressionportable-dsp素材参照"></a>
## 2026-11-27 — M1 Expression and Portable DSP asset

- Fixed 5.4.0 docs/MUSICAL_EXPRESSION.md, docs/PORTABLE_DSP.md, docs/PACKAGE_AND_MIGRATION.md §3–5, and each 1.0.0 scheme’s vocabulary, correction, proof, FIR sample player and alternative sound.
- In both SDK’s OSTFP test results, reference JSON Pointer, target documents, asset type ID, and binding status were added. No declared, sort unconformity, non-binded, production without, production without. The contradiction between the clear pin and the real body is rejected as usual.
- D6-111 records the difference between the check-in and operating dependency package reference points. We displayed reference results in the use case and added the expectations for using a fixed DSP case. Building Type Test and Examination Examples are not performed.
- The next time, the factor length and the sample metadata of Production will be combined with reference points and the range will be limited to the chart and assets required for processing. The formal standard and SDK release preparations are ongoing.

<a id="2026-11-27--m1の素材台帳とreproducibility依存関係"></a>
## 2026-11-27 — M1 asset book and Reproducibility dependence

- Fixed 5.4.0 docs/PACKAGE_AND_MIGRATION.md §3–5, Docs/REPRODUCIBILITY.md Resource and Process Dependency Rules, Asset Binding Rules for Heritage Packages, and Fixed Scheme for Core Production, Generation, Expression, DSP and Reproducibility.
- In both SDKs, even if not bound to Manifest, each document will verify ID duplication, locator, type and use, and required byte metadata. Returns the unbinded statement. Reproducibility’s resource dependency tests the existence, reproduction and cycle within the same booklet.
- D6-111 records the way to think about the use-dependent closing and the image challenges for Production renderedAudio/Manifest use. Added confirmation examples with unbinded Core asset. Building, type testing, tests, examples and publication are not carried out.
- The next time we track the assets that are actually referred in Express and Portable DSP and identify the dependence required for operation. All dependent packages, formal standards and SDK release preparations are ongoing.

<a id="2026-11-27--m1のunicode-zipパス比較"></a>
## 2026-11-27 — M1 Unicode ZIP Pass Comparison

- Fixed 5.4.0's Heritage Manual "OSTF Project Package 1.1" §2, Manifest 1.4.0's #/$defs/path, Unicode 15.0.0 CaseFolding and UAX #15 was seen.
- The two SDKs add UTP-8 with bit 11, assigned Unicode 15.0.0 scale values and NFC testing, fixed case folder name collision and ancestral file testing. The name of the central and local are live jobs, and the Manifest is completely consistent.
- I checked the Unicode data version with the band's CPython and generated comparative data for both languages with tools/build_unicode_paths.py. Unicode licenses are recorded in SDKs. SDK’s building, type testing, unit testing, use case and conformity testing are not carried out, publication is not carried out.
- The next time we will deal with the company’s resource declaration and unresolved dependence, and clarify the asset dependence closure. ZIP's other letter code, added field and variable length ZIP64, companion full checking, formal standards and SDK release preparations are ongoing.

<a id="2026-11-27--m1のmanifest構造と補助文書の照合"></a>
## 2026-11-27 — M1's Manifest Structure and Assistant Documents

- Fixed 5.4.0 schema/ostf-package-manifest-1.4.schema.json routes, each description, allOf, docs/PACKAGE_AND_MIGRATION.md §1–2, the location of the support document in the Heritage Manual, and the root identificator for each support format.
- Add any SHA-256 test for both SDKs with the Manifest 1.4.0 closed root description, mandatory key, arbitrary and external asset. Generation Exchange 1.0/1.1, Efficient Exchange 1.0, Implementation Profile 1.0, and Lite 1.0 subsidiary documents shall be kept untransparent in relation to the role, declaration and entity identification.
- Updated the D6-111 and SDK documents, and added examples of formatial identificators that fail to match even if the hash is consistent as a confirmation case for the author's creation. Dependency introduction, building, type testing, testing, examples and external publication are not carried out. The 6.0 format and SDK are not ready for release.
- The following is to select the definition and data version of the case folder used for the UNICODE’s ZIP Pass comparison and to compile both SDKs. Additional fields and the company's meaning testing, asset dependent closure continues.

<a id="2026-11-27--m1のデータディスクリプタとzip64"></a>
## 2026-11-27 — M1 data dischargers and ZIP64

- Fixed 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` § 1 and `docs/COMPLETE_MANUAL.md` Based on the succession of "OSTF Project Package 1.1" §2, PKWARE APPNOTE §4.3.9, §4.3.14–16 §4.5.3, both SDKs implemented processing that match data discriptors regardless of the absence of signature. The Central Directorate, CRC, Storage Manager and Distribution Manager will only go on if they agree.
- Add fixed-length ZIP64 terminal recording, locator, 0x0001 additional fields of members, 64-bit diskreta. Maintain the number limit and range testing prior to development. Unicode passes, other additional fields, variable length ZIP64 terminals, multiple disks are excluded. Updated the D6-111.
- `examples/sdk/author_ostfp_descriptor.py` Small ZIP32 and member units ZIP64 input generating examples have been added. Only code, specification and document creation and source confirmation. The SDK and the generated case execution, building, type testing, testing, conformity verification, and publication are not carried out.
- The next time we will check the closed object field type and well-known support documents in Manifest 1.4.0 in both languages. The following is the Unicode Pass Comparison and Asset-Company Dependency Closing. The formal standard and SDK release is not completed.

<a id="2026-11-27--m1のostfp読込m2の参照検査score投影"></a>
## 2026-11-27 — M1 OSTFP readings, M2 reference tests, Score projections

- It is fixed 5.4.0. `docs/PACKAGE_AND_MIGRATION.md` §1–3、`docs/COMPLETE_MANUAL.md` Inherited “OSTF Project Package 1.1” §2–6 and Core’s Song Reference Rules,`docs/SDK_CONTRACT.md` § 2–4 § 6 § 8`schema/ostf-package-manifest-1.4.schema.json`、`schema/ostf-5.4.0.schema.json`、`schema/ostf-production-session-0.7.schema.json` and the current company schemes.
- Both SDKs add ZIP32 Central Directory Local Header Membership Range, Stored/Deflate, CRC-32, Explained Archive Membership and Expansion Limit, Manifest 1.4.0 and Core 5.4.0. Confirm SHA-256 and asset manager, and solve the explicit binding with document pass, type, ID. Maintain the full byte line of the original ZIP and each member, indicating untransparent documents and unresolved external assets.
- Start with M2 and check the references to the melodic track lyrics document from the song metadata. As the first route for the Converter, I added a score projection to Core 5.4.0 that leaves the former OSTFP and missed members list. Editing, Lite conversion, and the old version transition are not implemented.
- D6-111 records the Unicode Pass comparison rules and the range of ZIP functions. The actual implementation is limited to single ZIP32 disc without ASCII pass, additional fields and data dischriters. The SDK version and the format ID of native documents were ⁇ ined.
- The work is only to read fixed documents, schemes and local sources, code, documentation and use examples. SDK installation, building, type testing, testing, example execution, scheme verification, interoperation, DSP and AI execution are not implemented. GitHub and packaging are not available.
- The next time we match the specifications of the signed/free data discriptor and the small fixed specimen of ZIP64, expanding the topological testing of both SDKs. Following the complete Manifest structure, Unicode pass, the company’s meaning and required processing requirements, and resource closure. M2 increases the reference and time testing on Core and then implementes a limited editing that does not take over the old hash. C++/Rust is the first to verify the real code of the Studio and the host limit. The official 6.0 SDK release is not ready.

<a id="2026-11-26--m0完了m1の入力検査と原本保存"></a>
## 2026-11-26 — M0 completed, M1 input test and original storage.

- `python` and `py` Because it was not available to PowerShell. `Get-FileHash` and `Expand-Archive` I used it. Fixed ZIP SHA-256; length and all SHA-256 files deployed; length and total number of files `baseline.lock.json` I agree with. The ZIP has not changed.
- The basis in 5.4.0 is `reference/ostf-5.4.0/` The `docs/SPECIFICATION.md` §1–3、`docs/SDK_CONTRACT.md` § 2–4 and § 8–9,`docs/IMPLEMENTATION_PROFILES.md` § 3 and § 6–9,`docs/PACKAGE_AND_MIGRATION.md` §1–3、`docs/COMPLETE_MANUAL.md` The successor of OSTFP §1–2,`schema/ostf-5.4.0.schema.json` and the route. `song/timeline/harmony/lyrics` The definition. The next Manifesto. `schema/ostf-package-manifest-1.4.schema.json` to see it.
- TypeScript and Python added Core 5.4.0 song names, PPQ acquisition, input limit, duplicate keys, numbers and required collections testing, original storage examples, and OSTFP first header testing. It is a common basis for input testing for Validator and byte retention used by Converter, and interform conversions are not implemented.
- In D6-110, it proposed the meaning of the results of testing, conformity assessment, original preservation and conversion. SDK API, Developer Manual, and 5.4 All Reference Manual Samples have been set up a reference pathway. The 6.0 native format and scheme identification are not confirmed.
- Following the starting instructions, SDK Install Building Type Testing, Test Sampling Running, Schema Verification, DSP and AI Running are not implemented. The Git command is not available, and this folder is directly below. `.git` I couldn’t confirm it. External publication is not implemented.
- Next, the ZIP central directory and local header are combined and the number of members, passes, compression methods and sizes are limited before deployment. Read Manifest 1.4.0, verify the consistency of the declaration and real data and then publish the Score and Asset. Following the complete structure and reference testing of Core, the clear transformation of Lite is ongoing. C++/Rust starts after verifying the real code and connection conditions for Studio.

<a id="2026-11-26--starter-010の作成"></a>
## 2026-11-26 — Creating Starter 0.1.0

<a id="実際に作成したもの"></a>
### What they actually created.

- The original 5.4.0 ZIP and the ZIP/89 recorded file byte identification information.
- 6.0 development draft, 19 schemes' inheritance and judgment plan.
- TypeScript/Python’s small SDK shapes and future use examples and tests.
- Codex’s development rules, initial and re-start prompt, and gradual development plan.
- Supporting tools to deploy standard materials, ZIP packaging tools for source distribution.

<a id="実行の記録"></a>
### The record of execution.

We read documents, created documents and sources, calculated standard data byte identification information, made a file list for distribution and ZIP creation. The standard ZIP identity is based on the retained job identification information.

SDK’s installation, building testing, type testing, scheme verification, DSP rendering, AI production and exchange services are not performed. There is still no result in running the standard material deployment tool in the Codex environment of the user.

<a id="現在の未完了範囲"></a>
### Unfinished current range.

Native 6.0 format confirmation, 17 types of music SDK contracts API, 5.4 Core/OSTFP SDK download and storage, mutual conversion, music meaning verification, DSP-generation real processing, integration into Studio, remote publication are not completed. The byte-track processing included in the SDK shape does not mean that these functions have been completed.

<a id="次に行う具体的な作業"></a>
### The next specific work.

`prompts/START_CODEX.ja.txt` Prepare M0 to the starting point and implement M1 5.4 read, retain and write out. Do not start with a single name change or simultaneous dissemination to all languages.

<a id="次の作業記録の書式"></a>
## The following work record.

In each work, the following is added.`STATUS.json` Updates the API table together.

- Working Day and Target Millstone.
- Exact version of the standard referred.
- Changed file and implemented range.
- Commands and results (not executed)
- Non-implemented, untested, out of response and environmental dependency.
- Specific judgments and, if necessary, the least specific examples.
- The smallest set to be implemented.

Do not automatically make it possible to add only dates or successful results, but record the actual work content.

[Offline parametric EQ](../sdk/portable-dsp/README.md#parametric-eq-wav) · Windows x64 passed three tests. The 37- and 512-frame renders matched byte for byte.

The C++ EQ crossfade matched across 37- and 512-frame blocks for 192,000 stereo frames on Windows x64. Hardware playback remains untested.

Stereo and ping-pong delay passed impulse and PCM16 checks on Windows x64. Both six-second exports had a maximum residual of 0.75 PCM16 units.

Nine tempo and note combinations passed PCM checks on Windows x64. Thirteen invalid commands produced no WAV.

Two tape echo renders on Windows x64 matched an independent calculation to within one PCM16 code. Zero wet preserved the source samples.

Three stereo chorus renders on Windows x64 matched independent interpolation within one PCM16 code. Mono fold-down of the default chords measured −0.71 dB relative to stereo RMS.

The Windows x64 flanger check measured a 200 Hz null and unity peak at 400 Hz with modulation and feedback off. Both feedback signs matched independent PCM calculations within one code.

Windows x64 phaser tests checked the static 1 kHz response and four modulated renders. The RMS error against an independent calculation was below 0.37 PCM16 units.

Windows x64 tremolo and auto-pan passed default and dotted-eighth checks at 123.456 BPM. Zero depth preserved dry PCM.

Windows x64 impulse checks estimated 60 dB decay at 0.58 s for room and 1.75 s for hall. Pre-delay, damping, width and bypass passed.

Plate reverb reached −60 dBFS in all 50 early windows on Windows x64. The room and hall WAV exports remained byte-identical.

Seven Windows x64 drive and EQ tests passed. The drive demos matched dry RMS within 0.001 dB.

Windows x64 bit crusher tests matched all stereo PCM24 frames at 44.1 kHz with 8 kHz updates. The 37- and 512-frame exports matched byte for byte.

Windows x64 dynamic EQ reduced a loud 1 kHz probe by 8.33 dB while the 250 Hz tone fell by 0.02 dB. All 19 focused WAV tests passed.

Windows x64 three-band compression passed unity reconstruction, latency and stereo checks. All 25 focused WAV tests passed.

Portable DSP offline gate and expander passed 31 related Windows tests. Gap RMS fell by 44.24 and 6.27 dB respectively in gate_demo.py.

Portable DSP De-esser passed 36 related Windows tests. The two-tone probe measured −7.07 dB at 6500 Hz with less than 0.01 dB change at 250 Hz.

Portable DSP Transient Shaper passed 41 related Windows tests. Separate drum renders changed onset RMS by +4.69 dB and decay RMS by −6.47 dB.

The Portable DSP Ducker held a 12 dB cut between notes and recovered to unity. All 46 related Windows tests passed.

Portable DSP Stereo Imager passed 52 related Windows tests. Side gain measured −46.15 dB at 60 Hz and +3.52 dB at 2 kHz.

WAV Auto Pan passed 58 related Windows tests. The 120 BPM four-beat render matched the demo byte for byte.

Auto Wah passed 63 related Windows tests. Reversing the sweep swapped the 400 and 2400 Hz responses in the two-tone probe.

Ring Modulator passed 69 related Windows tests. The 1000 Hz × 250 Hz probe produced 750 and 1250 Hz sidebands at 0.25 peak each.

On Windows, 12 Python tests passed for PCM analysis, WAV pitch and transposition. A 440 Hz tone measured 440.108 Hz. Next, bind results to source audio before reuse.

Frequency Shifter passed 74 related Windows tests. The ±200 Hz probe preserved the 600 Hz spacing of two tones.

All 16 Python tests passed on Windows. After silencing the middle of three WAV windows, the cache reused both neighbors and recomputed the middle. Results matched uncached analysis.

The 18-band Vocoder passed 79 related Windows tests. Switching the modulator from 500 to 2000 Hz reversed the dominant carrier tone.

The C++17 spectrum test passed on Windows. All 513 bins matched a direct DFT within 4e-12. The installed two-band example reported five windows.

Granular Delay passed 85 related Windows tests. The fixed delay preserved every PCM sample and the reverse render matched the demo byte for byte.

Both Windows spectrum tests passed. Adding a 750 Hz tone to synthetic noise raised its three-bin band by 46.6515 dB. The 3000 Hz band remained unchanged to four decimal places.

Spectral Freeze passed 89 related Windows tests. The 440 and 1230 Hz amplitudes changed by less than 0.00003 at two seconds in the two-tone probe.

Six tests passed for the WAV speech example on Windows. The local Japanese recognizer located two synthetic phrases and returned no recognition for silence.

Spectral Delay passed 94 related Windows tests including Spectral Freeze. Three concurrent tones were separated by 150 ms.

Windows passed 28 Python tests and two spectrum tests. Repeated phrases retained distinct starts at 0.15 and 0.90 seconds. Continuous accompaniment failed the two-line check.

Shimmer Reverb passed 99 related Windows tests. A 400 Hz input produced a dominant 800 Hz tail with the octave send at 100%.

Reverse Reverb passed 104 related Windows tests. The impulse response ended 1200 frames before the dry hit at 48 kHz.

All eight synthetic drum hits matched the 5 ms attack grid. A brief click remained an attack while the lyric gate excluded it. All 23 targeted Python tests passed across two runs on Windows.

Three Windows C++ tests passed. The stereo example measured correlation 0.60. Averaging the channels retained 750 Hz and cancelled 3000 Hz.

Four Windows C++ tests passed. When the 3000 Hz Side tone stopped, the first silent window measured zero, with smoothed RMS 0.148304 and held RMS 0.176777.

Five C++ tests and four WAV tests passed on Windows. A 997 Hz full-scale mono tone measured −3.01026 LUFS. A 12 kHz sine at 45 degrees measured −3.0103 dBFS sample peak and +0.0447 dBTP after interpolation.

Windows passed five C++ and four WAV tests. All 312 absolute readings across 60 stereo files from EBU Loudness test set v05 © EBU met the selected Tech 3341 limits. Maximum absolute errors were 0.04645 LU and 0.29540 dB.

All six Tech 3342 checks using EBU Loudness test set v05 © EBU passed within ±1 LU. The two programmes measured 4.97822 and 15.01113 LU. Windows passed five C++ and four WAV tests.

At 44.1 and 48 kHz, short-term loudness differed by less than 0.004 LU across four tones. The 44.1 kHz peak probe measured +0.0453 dBTP for a 0 dBTP sine. Windows passed five C++ and six WAV tests. All 40 comparisons with the previous 48 kHz worker returned byte-identical JSON.

Windows passed five C++ and nine WAV/report tests plus 40 exact legacy comparisons at 48 kHz. Against independent 64× FFT interpolation at 44.1 kHz, absolute errors were 0.005879 dB on the CC0 recording and at most 0.137762 dB on five pulses.

Portable DSP 08254fd79 passed six installed C++ consumer checks on Windows. Both offline reverbs restored identical PCM in a second process. Legacy demo differences were at most one PCM24 step. No real-time host tests.

Portable DSP 2026.12.20-rc.1 was published from 641dae018 after approval. The public ZIP passed all 350 member checks, seven Windows tests and seven WAV comparisons. Both previous Hall plans and renders matched.

Published Portable DSP 2026.12.20-rc.2 from c225bfe59 after approval. All 353 archive entries checked. The Windows replay matched 13 independent reports and 24 additional window boundaries. Standalone timing exceeded the block interval 20 times in 81920 calls from the public ZIP.
