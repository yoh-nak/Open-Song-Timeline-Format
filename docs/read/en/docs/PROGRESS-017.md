<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-017.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-017.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-017.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-017.md)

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

[All entries](PROGRESS.md) · 1601–1700

<a id="独立cアプリでサイン波の単音音源を使う"></a>
## Use a monophonic sine voice in a standalone C++ application

From develop cf3010cb, Portable DSP includes a monophonic `SineVoice` triggered by note events. With Clang 23.1.6 on Windows, 11 library CTests and five independent installed-library application CTests passed. Both channels matched at eight samples: 0, 0.5, 0, −1, 0, 0.5, 0, 0. Tests covered split processing, changing frequency during playback, ignoring an old note-off, reset and state retention on invalid events. [Instrument API and example in four languages](../sdk/portable-dsp/README.md#standalone-sine-voice)

This step used C++ interleaved output. Next was rendering directly to channel-separated buffers and checking note events that feed a CLAP instrument. Formal release stayed on hold.

<a id="melodybassrhythmを一つのフレーズに反映する"></a>
## Apply Melody, Bass and Rhythm as one Phrase

From develop 37097efa, the Phrase API generates and checks three candidates linked to one Core and bar. The example added four lead notes, three bass notes and 12 drum hits to separate clips, producing identical 2,891-byte outputs and zero Core Validator diagnostics. If the caller modifies its input during external Provider execution, processing continues with the captured source. Stale input, altered parts, duplicate tracks and IDs, differing bars and capacity overruns reject the whole application. All 110 JavaScript and 97 Python SDK tests passed on Windows. [Phrase API and example in four languages](../sdk/API_REFERENCE.md#generate-and-apply-one-three-part-phrase)

Phrase targets three clips in standalone Core. Next was a monophonic standalone Portable DSP instrument primitive for note-on and note-off at specified frames. Formal release stayed on hold.

<a id="同じ小節に3パートを配置できることを確認する"></a>
## Verify three parts can share a bar

From develop 6d3a4271, the Phrase design was documented in four languages and binds Melody, Bass and Rhythm to one source Core and 4/4 bar. Both SDKs read four lead notes, three bass notes and 12 drum hits from Source Tick 1920 in the combined sample. Core Validator read the input and 2,891-byte output with zero diagnostics. First clip-relative Ticks were 240, 480 and 480 at the same song position. [Three-part positions and input](../../../MUSIC_GENERATION_ENGINE.md#first-phrase-generator)

Next was a Phrase API revalidating each part against the same source bytes and returning Core only when all parts are valid. Standalone Portable DSP would continue separately. Formal release stayed on hold.

<a id="選んだドラムキットでオフラインのビートを生成する"></a>
## Generate an offline beat with a selected drum kit

From develop f84687cb, both SDKs can generate and apply one bar using the selected kit's Sound Slots. The example has 12 kick, snare and hi-hat events. Both SDKs produced identical 1,919-byte outputs with zero Core Validator diagnostics. Checks covered Provider ordering, duplicate slot hits, sounds outside the kit, duplicate kit IDs, grids not expressible as integer Ticks, protected regions, tampered candidates and stale scores. Windows passed all 108 JavaScript and 95 Python SDK tests. [API and examples in four languages](../sdk/API_REFERENCE.md#generate-a-drum-pattern-in-an-existing-clip)

This operation covers fixed 4/4 in standalone Core and three explicit Sound Slots. Next was verifying how to check Melody, Bass and Rhythm in the same bar and apply them as one Phrase. Formal release stayed on hold.

<a id="rhythm-generator用のキットとノートの形を確認する"></a>
## Check the kit and note shapes for Rhythm Generator

From develop b5e3a2bc, the four-language 4/4 design uses an explicit kit and three Sound Slots. Both SDKs read the same positions and IDs in the manually authored PPQ 480 example of two kick hits, two snare hits and eight hi-hat hits. Simultaneous hits were retained. Core Validator read the empty input and example with zero diagnostics. [Note layout and input score](../../../MUSIC_GENERATION_ENGINE.md#first-rhythm-generator)

Next was implementing an offline Provider and application API in both SDKs to review out-of-kit slots, duplicate hits and selection boundaries. Formal release stayed on hold.

<a id="独立clapリミッターからホストへ先読み遅延を返す"></a>
## Report lookahead latency from the standalone CLAP limiter

From develop c41d789e, the optional CLAP build includes a stereo limiter that uses only installed Portable DSP. Windows Clang 23.1.6 with CLAP 1.2.7 passed four CTests. Notifications, latency queries and actual output agreed at 48 frames for 48 kHz and 45 for 44.1 kHz. Checks covered reactivation at the same latency, retrying a failed frame, reset and in-place processing. clap-validator 0.4.1 reported 18 passes, 26 skips and zero failures or warnings. [Latency reporting and implementation in four languages](../sdk/portable-dsp/README.md#clap-lookahead-limiter)

Production DAW latency compensation and real-time performance were unverified. Next was verifying a minimal Rhythm Generator using an explicit Core drum kit and an empty clip. Formal release stayed on hold.

<a id="選んだクリップにオフラインでベースを生成する"></a>
## Generate bass offline in a selected clip

From develop 5349dd4a, TypeScript/JavaScript and Python can propose and apply bass to a selected clip. The PPQ 480 example generates one half note and two quarter notes. Both 1,332-byte outputs matched with zero Core Validator diagnostics. Checks covered custom Providers, diminished fifths, overlap with existing performance or protected regions, stale scores and tampered candidates. Windows passed all 106 JavaScript and 93 Python SDK tests. [API and examples in four languages](../sdk/API_REFERENCE.md#generate-a-bass-phrase-in-an-existing-clip)

The generator covers one fixed 4/4 bar in standalone Core. Next was designing and testing reporting of lookahead frames to the host from a standalone CLAP adapter. Formal release stayed on hold.

<a id="オフラインベース生成の最初のスコア構造を確認する"></a>
## Check the initial score structure for offline bass

From develop aa771dd2, the four-language design places root, fifth and root in an existing bass clip. Both SDKs reread the manual PPQ 480 example and agreed on pitches 36, 43 and 36 and Source Tick ranges 1920–2880, 2880–3360 and 3360–3840. The stored clip positions are 240, 1200 and 1680. Existing lead data was retained. Core Validator read input and output with zero diagnostics. [Design and input score](../../../MUSIC_GENERATION_ENGINE.md#first-bass-generator)

Next was generating and applying that pattern via a Provider in both SDKs, reusing clip selection and validation. Separate Portable DSP verification would cover plugin latency reporting. Formal release stayed on hold.

<a id="ローカルmcpから先読みしたwavを出力する"></a>
## Export a lookahead-processed WAV from local MCP

From develop c9d7c7f8, the local PCM16 server offers lookahead. Windows checked discovery using the current DLL and two older ones. With two-frame lookahead, MCP and direct CLI produced identical JSON results and WAV bytes across block sizes. Insufficient capacity, invalid lookahead and overwrites were rejected. [MCP arguments and replies in four languages](../sdk/portable-dsp/README.md#limit-wav-lookahead-over-mcp)

Plugin-host latency reporting and real-time performance were unverified. Four language guides covered the feature, with catalog entries still missing for regeneration. Next was checking an independent bass track with one 4/4 bar in existing Core. Formal release stayed on hold.

<a id="pcm16-wavの先読み遅延を補正する"></a>
## Compensate lookahead latency in PCM16 WAV

From develop cb1903e8, the standalone WAV command accepts a lookahead setting. It removes initial silence and places drained audio at the end. Windows passed seven targeted and 20 existing shared-I/O tests. Stereo WAV matched with blocks of 1, 2, 3 or 5 frames. Empty and shorter-than-latency inputs kept their length, and truncated WAV, insufficient capacity and existing destinations were rejected. [WAV command and output examples in four languages](../sdk/portable-dsp/README.md#limit-wav-lookahead)

Next was an optional local MCP lookahead operation, with CLI parity and discovery checks on old libraries. Formal release stayed on hold.

<a id="既存ostfpにメロディーを反映する"></a>
## Apply a melody to an existing OSTFP

From develop 66a97869, TypeScript/JavaScript and Python can apply a selected clip's melody candidate to an OSTFP with mixer routing and attachments. Both SDKs produced identical 3,931-byte outputs and Validator's OSTFP 2.0 mode reported zero diagnostics. Unrelated score data was retained. Production and Manifest references were updated while preserving the text attachment and routing. Checks rejected stale OSTFP and source scores and projects with Audio Model. All 104 JavaScript and 91 Python SDK tests passed on Windows. [API, examples and OSTFP sample](../sdk/API_REFERENCE.md#generate-a-melody-in-an-existing-clip)

The implementation supports Production with mixer routing only. Reassessment of Expression, DSP, production audio and plugin state, and connections to external AI, remained unverified. Next was latency-compensated PCM16 WAV output in standalone Portable DSP. Formal release stayed on hold.

<a id="独立したpythonアプリから先読みリミッターを使う"></a>
## Use a lookahead limiter from an independent Python application

From develop 310b18e6, a lookahead example calls the installed C library via Python ctypes. All seven targeted Windows tests passed. The example matched C++ with two frames each of latency and drain. Older DLLs still support zero lookahead and report when lookahead symbols are missing. Four compressor tests passed. The optional test with a DLL predating the compressor was not run. [Python instructions and examples in four languages](../sdk/portable-dsp/README.md#python-limiter-lookahead)

PCM16 WAV lookahead needs leading latency removal and final drain. Next, Music Generation would review references and auxiliary documents for applying melody to an existing OSTFP. Formal release stayed on hold.

<a id="独立したcアプリから先読みリミッターを使う"></a>
## Use a lookahead limiter from an independent C application

From develop e1a5fd5e, C ABI 1 adds creation with lookahead, latency lookup and drain. Windows Clang 23.1.6 passed ten library CTests and one C consumer CTest using only installed files. Checks covered two-frame lookahead, draining in parts, buffer preservation on failure and processing after reset. The DLL retained 26 previous symbols and added three. [C API guide in four languages](../sdk/portable-dsp/README.md#c-abi-limiter-lookahead)

Python and WAV examples supported zero lookahead. Plugin-host latency reporting and real-time performance were unverified. Next was adding the same contract to standalone Python and reviewing reference updates when applying a melody to an existing OSTFP. Formal release stayed on hold.

<a id="独立portable-dspで先読みリミッターを使う"></a>
## Use a lookahead limiter in standalone Portable DSP

From develop 7a5bb6ce, the C++ limiter gained explicit latency, a history-memory limit at preparation, and an API to drain the remaining audio after input ends. Windows Clang 23.1.6 passed ten library and four installed-library consumer CTests. The stereo example matched at two frames of latency and two frames of drain. Tests covered split processing, short input, retries after invalid input and existing zero lookahead. [Instructions and examples in four languages](../sdk/portable-dsp/README.md#standalone-limiter-lookahead)

Plugin-host latency reporting and real-time performance were unverified. Next was adding creation with lookahead, latency lookup and drain to the C ABI and verifying a C consumer using only installed files. Formal release stayed on hold.

<a id="既存クリップに1小節のメロディーを作る"></a>
## Generate a bar of melody in an existing clip

From develop 171369ba, TypeScript/JavaScript and Python gained an API to generate and check a bar of melody. The example writes MIDI 60, 64, 67 and 64 from a chord to clip-relative positions. Both SDKs produced byte-identical 1,401-byte Core files and Validator returned zero diagnostics. Tests covered a different Provider, protected regions, stale input, altered pitches, overlapping notes in other clips, later tracks and clips and omitted unspecified velocity. Windows passed 103 JavaScript and 90 Python tests, and eight targeted tests per language after the final fix. [API and examples in four languages](../sdk/API_REFERENCE.md#generate-a-melody-in-an-existing-clip)

This step was verified with standalone Core. Next was verifying lookahead latency and end-of-input draining for plugin and other uses of standalone Portable DSP. Formal release stayed on hold.

<a id="既存クリップにメロディーを生成する設計を検証する"></a>
## Validate the design for a melody in an existing clip

From develop 300f434a, the design for adding one bar of notes to an existing melody clip was documented in four languages. Both SDKs read the manually authored output: offsets 480, 1440, 2400 and 3360 from clip start 3360 appeared as Source Ticks 3840, 4800, 5760 and 6720. Validator read source and output without diagnostics, and the accompaniment track was preserved. The generation API was planned for the next step. Formal release stayed on hold. [File layout and generation proposal](../../../MUSIC_GENERATION_ENGINE.md#first-melody-generator) · [Input Core](../../../../examples/sdk/melody-clip.ostf)

<a id="ローカルmcpでwavの上限を指定する"></a>
## Set a WAV ceiling over local MCP

From develop cae7ab00, the standalone WAV limiter can run through the optional MCP server. On Windows, MCP with one-frame blocks and the CLI with three-frame blocks wrote byte-identical WAV. Checks covered the −1 dBFS ceiling, invalid settings and overwrite refusal, and tool omission with two old libraries. Existing compression and measurement checks passed. Next was reviewing Core melody clip and note contracts and validating a minimal offline generation example. Formal release stayed on hold. [MCP arguments and results](../sdk/portable-dsp/README.md#limit-wav-over-mcp)

<a id="pcm16-wavに書き出してもピーク上限を守る"></a>
## Preserve the peak ceiling in exported PCM16 WAV

From develop 54c5d2fc, a PCM16 WAV command uses the standalone limiter. The integer amplitude at −1 dBFS tops out at 29,204, so rounding respects the ceiling. Windows passed four WAV limiter and 20 shared-I/O tests. Checks covered identical PCM at 1, 2, 3 and 5 frames per block, both 0 dBFS endpoints, silence at −120 dBFS, empty WAV, truncated input and overwrite refusal. Next was local MCP and WAV parity with the CLI. Formal release stayed on hold. [WAV command and settings](../sdk/portable-dsp/README.md#limit-peak-in-pcm16-wav)

<a id="pythonから独立リミッターを呼び出す"></a>
## Call the standalone limiter from Python

From develop 25f56fd8, a Python standard-library example calls the installed C ABI limiter. Four Windows tests passed: split blocks retained identical output, and later infinity in a block preserved the buffer and gain. Checks covered reset, closed handles and missing exports in old ABI 1. Five existing compressor tests and the Python code in the four-language guide passed. Next was PCM16 WAV and verifying that quantization respects the ceiling. Formal release stayed on hold. [Python code and error handling](../sdk/portable-dsp/README.md#python-sample-peak-limiter)

<a id="独立リミッターをc-abiから使う"></a>
## Use the standalone limiter through the C ABI

From develop ec5a2286, optional C ABI version 1 gained four standalone limiter functions. Windows passed ten native and C tests and one C project test against the installed DLL. The four functions joined 22 existing symbols. Invalid settings preserve the output pointer, and numeric failures preserve audio and attenuation state. The C example in the four-language guide returned 0.5 and −1. [C ABI example](../sdk/portable-dsp/README.md#c-abi-sample-peak-limiter)

Ubuntu standalone DSP and Windows and macOS distribution passed for 02620d66. Ubuntu distribution stopped at the existing translation check. Next was to exercise the installed C ABI through Python ctypes, checking old-library detection, block splits and buffer preservation on errors. Formal release stayed on hold. [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47459621676)

<a id="独立cでサンプルピークを制限する"></a>
## Limit sample peaks in standalone C++

From develop 02620d66, the standalone C++ library includes a zero-lookahead sample peak limiter. Its shared stereo gain carries into the next frame, with matching interleaved and planar output. Processing avoids allocation and leaves audio and gain unchanged for blocks rejected due to invalid numeric data or overlapping output buffers. Windows Clang passed ten native and C tests and three independent C++ tests against the installed library. Next was to make the limiter available to other languages through the C ABI. Formal release stayed on hold. [Settings and stereo example](../sdk/portable-dsp/README.md#sample-peak-limiter)

<a id="自然短音階でオフライン和声を生成する"></a>
## Generate offline harmony in natural minor

From develop c6e65aa1, four-bar harmony generation in TypeScript/JavaScript and Python can use natural minor. Ending on degree five in A minor yields Am, F, Bdim, Em. Existing Key and ranged Harmony Scale information were checked and preserved, and candidates conflicting with a harmonic minor Scale were rejected. The mode is passed to the Provider. The major default stayed the same. On Windows both examples opening an existing OSTFP, all 101 JavaScript tests, all 88 Python tests and the four-language API index were verified. [Mode selection and runnable example](../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

For c6e65aa1, Ubuntu standalone DSP and Windows and macOS distribution passed. Ubuntu distribution stopped at the existing translation check. Next was a zero-lookahead sample peak limiter for the standalone Portable DSP C++ runtime. Formal release stayed on hold. [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47458677510)

<a id="別のmcp接続で圧縮前後を測る"></a>
## Measure before and after compression over separate MCP connections

From develop 00d69f13, an external client uses one local MCP connection to compress a WAV and a second to measure the same range in the input and output. Windows recalculated each channel's range peak and RMS from PCM and checked a short final segment and an empty WAV. For the first two left-channel frames, the peak went from 1 to 0.5 and RMS went from about 0.790569 to 0.401764. Placing the two existing LLVM-MinGW runtime files beside the Windows test binary resolved the earlier inspector startup issue. Next was checking four-bar generation with an existing minor key in Core. Formal release stayed on hold. [Measurement example and chart](../sdk/portable-dsp/README.md#measure-wav-compression)

<a id="オフライン和声の最後のコードを指定する"></a>
## Choose the final chord of offline harmony

From develop 33e3e8f0, four-bar harmony generation in TypeScript/JavaScript and Python supports `ending`. In C major a tonic ending gives C, F, G, C, and a dominant ending that leads onward gives C, Am, Dm, G. An explicit choice reaches the Provider and the final degree of external candidates is checked. Applying a candidate again checks the choice too. The examples opening an existing OSTFP verified the dominant output in both languages. The user guide and API index were updated in four languages. [Harmony example and API](../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

The Windows and macOS distribution jobs for 33e3e8f0 checked the corrected existing-OSTFP tests in isolated distributions. Ubuntu standalone DSP passed, including two MCP connections, and Ubuntu distribution stopped at the existing translation check. Next was to connect local compression and WAV measurement and compare peak and RMS over the same range. Formal release stayed on hold. [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47457154798)

<a id="ローカルmcpからpcm16-wavを圧縮する"></a>
## Compress PCM16 WAV over local MCP

From develop 764124df, a local PCM16 MCP server offers the standalone compressor. Windows verified discovery with a compatible library, omission with an older ABI 1 library, input and output schemas, and preservation of existing files and the source. MCP processed blocks of one frame and the direct CLI used three, yielding byte-identical WAVs. The existing separate WAV inspection process timed out at exit on local Windows, so the combined inspection test was deferred. [Local MCP example](../sdk/portable-dsp/README.md#compress-wav-over-mcp)

On the 764124df Windows distribution job, the test compared the ZIP's source Core against a standalone checkout whose line endings differed. Both JavaScript and Python tests were corrected to use the actual ZIP member bytes. The a6285558 Windows and macOS distribution and Ubuntu standalone checks passed. Ubuntu distribution stopped at the existing translation checks for both commits. Next was to add cadence targets and Provider candidate validation to offline harmony. Formal release stayed on hold. [764124df CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47456105219) · [a6285558 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47454528539)

<a id="既存ostfpに和声候補を適用する"></a>
## Apply harmony candidates to an existing OSTFP

From develop a6285558, TypeScript/JavaScript and Python can apply harmony candidates to existing OSTFP 2.0 files. The ZIP and its Core are checked independently, and the matching Production Session reference and Manifest hash are updated. The example retained attached asset bytes, production settings and asset bindings. A different ZIP containing the same Core and a candidate generated from another Core were both rejected as stale. An otherwise readable project with an Audio Model requires separate review and was rejected for application. [Four-language diagrams and example](../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

Windows passed all 99 JavaScript tests, all 86 Python tests and both examples. Both output ZIPs were 3,138 bytes with SHA-256 `a54de399bc5eb1603ea936c4c527345e3a9dac0d5c73c28793e36d564f5dcf7f`. Validator autodetection read both inputs and the output with zero diagnostics. Host save and Undo and communication with a live AI service remained outside this run. Next was to compare a local-tool invocation of the standalone DSP WAV compressor against direct CLI PCM. Formal release stayed on hold.

<a id="独立コンプレッサーでpcm16-wavを書き出す"></a>
## Write PCM16 WAV with the standalone compressor

From develop f667f708, the standalone Python client can process mono or stereo PCM16 WAV and write a new WAV. It preserves sample rate and frame count and adds zero tail frames. The linked stereo gain and release yielded the same PCM at block sizes of 1, 2, 4 and 10 frames. Windows passed five WAV compressor, five Python compressor and five existing WAV FIR tests. Truncated input left no partial output and existing output files were protected. Four language guides and a machine-readable settings descriptor were added. [WAV diagrams and commands](../sdk/portable-dsp/README.md#compress-pcm16-wav)

Next was to test a scoped transaction applying a harmony candidate to an existing OSTFP. The plan covered Score and Production pin updates, exact preservation of unrelated members and rejection of companion documents requiring review. Standalone DSP would continue exposing the WAV compressor to external tools. Formal release stayed on hold.

<a id="4小節の和声をオフラインで生成する"></a>
## Generate four bars of harmony offline

From develop ecc97555, TypeScript/JavaScript and Python gained APIs that generate and check four-bar chord candidates for a selected range in OSTF Core 6.0.0. The built-in engine returned C, F, G, C in C major. A substitute Provider returned D♭, B♭m, Cdim, A♭ at a different PPQ. Both SDKs kept the original bytes, authored a Core changing only harmony.chords, and read it back from a new OSTFP. Checks covered protected ranges, overlap with existing chords, tampered candidates, stale source bytes, ID collisions and unsupported conditions. All 98 JavaScript and 85 Python tests and both examples passed on Windows. The API index and Overview were updated in four languages. [Illustrated guide and examples](../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

The generated Core matched byte for byte across both SDKs, with SHA-256 `3dfb958ce664c7832a447626b9031731dcd5ea5f24fa4c00164f366700786b68`. Validator opened it with zero diagnostics. Windows and macOS distribution and Ubuntu standalone passed for ecc97555. Ubuntu distribution stopped at the existing translation check. Next was to process PCM16 WAV in a standalone Portable DSP Python client and verify input, output and preservation on error, followed by checking harmony application using existing OSTFP companion references. Formal release stayed on hold. [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47451248208)

<a id="pythonから使う独立コンプレッサー"></a>
## Standalone compressor from Python

From develop aa68a121, a Python example calls the installed Portable DSP C library with standard-library ctypes. Five Windows cases checked shared stereo gain and release, invalid settings and buffers, unchanged state on numeric errors, cleanup after use and an older ABI 1 DLL without the compressor. The runnable example and four language editions were checked. [Python guide](../sdk/portable-dsp/README.md#python-compressor)

The approved Music Generation Engine direction began with checking four-bar harmony candidates and a scoped save into Core. The next Portable DSP task was to process PCM16 WAV in a Python client. Formal release stayed on hold.

<a id="c-abiから使う独立コンプレッサー"></a>
## Standalone compressor through the C ABI

From develop fd77dc54, ABI version 1 gained four Float32 compressor functions for external applications. Windows Clang passed nine native and C tests from standalone source, and one test in a separate C project using the installed DLL. Checks covered configuration copying, preserving the output pointer, buffers and internal state on failure, reset and empty blocks. The C code in the four-language guide built and returned 2 and −1. The DLL retained its 18 existing symbols and exposed four new ones. [C ABI guide](../sdk/portable-dsp/README.md#c-abi-compressor)

For the standalone C++ build at 59016cf1, Windows and macOS distribution and Ubuntu standalone passed. Ubuntu distribution stopped at the existing translation check. Next was to call the C ABI via the Python standard library and verify settings, buffers and handle release. The Music Generation Engine design was recorded and implementation awaited approval. Formal release stayed on hold. [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47449460316)

<a id="オフライン生成と外部aiを共通化する設計提案"></a>
## Unify offline generation and external AI in one design

From develop 59016cf1, the review examined Core harmony, Generative Music 1.2, Generation Exchange 1.1, AI connectivity, Analysis, Validator and Converter coverage. The design was added in four languages and linked from the Overview. A manually authored Core 6.0 chord proposal produced zero diagnostics in both validators. Work remained on the generator, harmony changes, OSTFP adoption and external exchange for 6.0. After approval, the plan was to validate candidate harmony ranges and start a minimal offline generator. The next Portable DSP task was the standalone compressor C ABI. Formal release stayed on hold. [Music Generation Engine design](../../../MUSIC_GENERATION_ENGINE.md)

<a id="独立c版のステレオコンプレッサー"></a>
## Stereo compressor in the standalone C++ library

From develop d7de317f, the standalone C++17 Portable DSP library includes a Float32 compressor. Windows Clang built an isolated copy, and nine native and existing C ABI tests passed, along with three tests from a separate installed-library consumer. Checks covered block splitting, interleaved and planar processing, soft knee, reinitialization, and preservation of buffers and envelopes on failure. The example returned (2, −1) and approximately (0.3535534, −1.414214). The standalone guides were generated in four languages and their diagram and example links were checked. [Standalone guide](../sdk/portable-dsp/README.md#stereo-compression)

The Windows and macOS distribution jobs and Ubuntu standalone job passed for d7de317f. The Ubuntu distribution job stopped at the existing translation check. Next, the compressor would get a public C ABI. A separate Music Generation Engine design would be prepared against the existing Generative Music and Generation Exchange contracts. Formal release stayed on hold. [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47448285523)

<a id="左右共通のコンプレッサー"></a>
## Stereo-linked compressor

From develop 921693aa, both serial graphs offer a compressor with an internal detector. The louder channel determines a shared left and right gain. Both examples applied a gain of 0.5 to input (4, −2). Hard knee, soft knee, separate attack and release, makeup gain and completed frames on numeric failure matched independent decimal references. The serial renderer reports external detectors as unsupported. Tests increased the declaration size limit from 16 KiB to 32 KiB for the new capability declaration. [Four-language diagrams and OSTFP](../../../guides/en/audio.md#linked-compressor)

Windows passed the TypeScript build, all 72 JavaScript tests and 65 Python tests, both examples and the API index check. The Windows and macOS distribution jobs and Ubuntu standalone job passed for 921693aa. The Ubuntu distribution job stopped at the existing translation check. Next, the standalone C++17 runtime would add the same detector and verify Float32 buffer layouts, block boundaries, reset and preservation of buffers and state on failure. Formal release stayed on hold. [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47447309608)

<a id="ステレオリミッターの先読みと出力位置"></a>
## Stereo limiter lookahead and output position

From develop 27fa8401, both SDKs implement limiter latency and linked stereo peak detection for lookahead. With two frames of lookahead, a later right-channel peak scales both channels of input frame 0 to one quarter before raw output at frame 2. Tests covered leading silence, zero input at the tail and remaining delayed output, declared compensation, peak window updates and memory limits. Windows passed the TypeScript build, all 71 JavaScript tests, all 64 Python tests and both examples. The targeted release checks also passed in both languages. [Illustrated guide and example](../../../guides/en/audio.md#sample-peak-limiter)

Next, both SDKs would implement a compressor with an internal detector and check hard knee and soft knee, attack and release, stereo-linked gain and makeup gain. Formal release stayed on hold.

The Windows and macOS distribution jobs and Ubuntu standalone job passed for 27fa8401. The Ubuntu distribution job stopped at the existing translation check. [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47446461668)

<a id="先読みゼロのステレオリミッター"></a>
## Zero-lookahead stereo limiter

From develop f4001d60, both serial graphs use a linked stereo sample peak limiter. Both examples agreed as the left channel crossed the ceiling first, the shared gain recovered, and the right peak triggered attenuation again. The tests for Portable DSP 1.0.0 and 1.1.0 covered combining the limiter with gain and delay, returning only completed frames on numeric failure, and rejecting positive lookahead. The Windows TypeScript build, all 71 JavaScript tests, all 64 Python tests and the API index check passed. The Windows and macOS distribution jobs and Ubuntu standalone job passed for f4001d60. The Ubuntu distribution job stopped at the existing translation check. [Four-language guide](../../../guides/en/audio.md#sample-peak-limiter)

Next, both DSP renderers would add positive lookahead and test the delay buffer, shared lookahead range, zero padding at the end, graph latency compensation and memory bounds. Formal release stayed on hold.

<a id="符号なしpcm8のwav区間をfir係数として読む"></a>
## Read unsigned PCM8 WAV ranges as FIR coefficients

From develop 55af494c, FIR in both SDKs reads unsigned PCM8 and converts 128 to zero amplitude. Windows passed the TypeScript build, 12 related JavaScript tests, 11 serial Python tests, both examples and API index generation. Checks covered conversion of 0, 128 and 255, shared mono coefficients across stereo channels, correct reading of odd-length RIFF data and rejection of missing padding. [Four-language guide](../../../guides/en/audio.md#pcm8-fir)

The Ubuntu standalone and Windows and macOS distribution jobs passed for 575cf0e1. The Ubuntu distribution job stopped at the existing translation check. The next step was a zero-lookahead sample peak limiter for both serial renderers, covering linked stereo attenuation and release and failures in the middle of an existing processing chain. Formal release stayed on hold. [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47443242481)

<a id="ieee-float32のwav区間をfir係数として読む"></a>
## Read IEEE Float32 WAV ranges as FIR coefficients

From develop 575cf0e1, FIR in both SDKs accepts standard IEEE Float32 and the extensible WAV floating-point subtype. Windows passed the TypeScript build, all 69 JavaScript tests and 62 Python tests, both examples and API index generation. The checks covered amplitudes above one and rejection of NaN and infinity within the selected range. The existing integer PCM validator continued to reject floating-point WAV. [Four-language guide](../../../guides/en/audio.md#float32-fir)

The Ubuntu standalone and Windows and macOS distribution jobs passed for 9448d3d4. The Ubuntu distribution job stopped at the existing translation check. The next step was to read FIR coefficients from unsigned PCM8 WAV and test amplitudes at 0, 128 and 255 and mono response sharing across stereo channels. Formal release stayed on hold. [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47442411649)

<a id="整数pcm32のwav区間をfir係数として読む"></a>
## Read integer PCM32 WAV ranges as FIR coefficients

From develop 9448d3d4, both SDKs can read a range of signed PCM32 WAV with all bits valid as FIR coefficients. Windows passed the TypeScript build, ten related JavaScript tests, all 61 Python tests, both examples and API index generation. PCM16, PCM24 and PCM32 produced the same FIR response at equal amplitudes. Checks also covered signed endpoints and one-step coefficients. [Comparison example in four languages](../../../guides/en/audio.md#wav32-fir) · [OSTFP test fixture](../../../../examples/sdk/serial-wav32-fir.ostfp)

The Ubuntu standalone and Windows and macOS distribution jobs passed for c7ce7bb2. The Ubuntu distribution job stopped at the existing translation check. The next step was to read IEEE Float32 WAV as a separate supported format and test finite magnitudes above one and nonfinite values inside the selection. Integer PCM comparison would still be tested within its existing scope. Formal release stayed on hold. [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47441451347)

<a id="pcm24のwav区間をfir係数として読む"></a>
## Read PCM24 WAV ranges as FIR coefficients

From develop c7ce7bb2, PCM comparison and FIR share signed PCM16 and PCM24 decoding, including extensible PCM24 with all bits valid. Windows passed the TypeScript build, 67 JavaScript tests, 60 Python tests, both examples and API index generation. Checks matched PCM16 and PCM24 FIR responses at equal amplitudes and covered positive and negative endpoints and one-step coefficients. [Comparison example in four languages](../../../guides/en/audio.md#wav24-fir) · [OSTFP test fixture](../../../../examples/sdk/serial-wav24-fir.ostfp)

The next step was to support signed PCM32 WAV ranges in both FIR implementations and verify signed endpoints and amplitude parity with 16-bit and 24-bit data. Formal release stayed on hold.

<a id="wavの指定区間をfir係数として使う"></a>
## Use a selected WAV range as FIR coefficients

From develop f107ffba, both SDKs can read a declared range of PCM16 WAV in Production Session as FIR coefficients. Windows passed the TypeScript build, seven relevant tests per language, both runnable examples and API index generation. Checks covered a mono response shared across channels and distinct left and right responses. The SDK rejects mismatched sample rates, ranges or channels and missing bindings or digest references, and reports PCM24 as unsupported at this stage. [Illustrated guide in four languages](../../../guides/en/audio.md#wav-fir) · [OSTFP test fixture](../../../../examples/sdk/serial-wav-fir.ostfp)

The Ubuntu standalone and Windows and macOS distribution jobs passed for f107ffba. The Ubuntu distribution job stopped at the existing translation check. The next step was to add PCM24 coefficients to both `dsp-render` implementations and check signed endpoints and amplitude parity with PCM16. Formal release stayed on hold. [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47440050698)

<a id="ostfpの係数リソースをfirの入力にする"></a>
## Use OSTFP coefficient resources as FIR input

From develop 9738631e, the serial Portable DSP 1.0.0 and 1.1.0 graphs in both SDKs can read Manifest-bound binary64 coefficients. Windows passed the TypeScript build, six relevant tests per language, both impulse examples and API index generation. The checks covered resource kind, coefficient count, byte length, nonfinite values, missing bindings and limits on processing work and history. [Illustrated guide in four languages](../../../guides/en/audio.md#resource-fir) · [OSTFP test fixture](../../../../examples/sdk/serial-resource-fir.ostfp)

The Ubuntu standalone and Windows and macOS distribution jobs passed for 7de4bfc6. The Ubuntu distribution job stopped at the existing translation check. The next step was to reuse the existing PCM parser in both `dsp-render` implementations for FIR ranges from WAV bound to a Production Session. Tests would cover shared mono and channel-specific responses, matching sample rates and ranges. Formal release stayed on hold. [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47437607015)

<a id="mcpでfirの出力を受け取りピークrmsとテールを測る"></a>
## Measure FIR output, peak, RMS and tail across MCP sessions

From develop d9fbfa43, an example passes the WAV filename returned by FIR to an inspector in a separate MCP session. On Windows with MCP 1.30.0, it verified peak and RMS over the range matching the input, a separate tail measurement, exact PCM and an empty WAV. Existing delay and low-pass handoffs passed as well. [Four-language measurement example](../sdk/portable-dsp/README.md#fir-mcp-analysis)

The next step in `sdk/typescript/src/dsp-render.ts` and `sdk/python/src/ostf_sdk/_dsp_render.py` was to load Manifest-bound binary64 coefficient assets into FIR. Shared data would verify coefficient count and byte length, nonfinite values, missing assets and processing limits in both languages. Formal release stayed on hold.

<a id="mcpクライアントからwav用firを発見して実行する"></a>
## Discover and run WAV FIR from an MCP client

From develop 7de4bfc6, the local PCM16 MCP adapter offers FIR. On Windows with MCP 1.30.0, checks covered discovery, stereo output and tail, Japanese filenames, invalid coefficients or paths, and no published output after numeric errors. The tool stayed absent with two older libraries lacking FIR. Existing delay and low-pass inspection links and four-language guide generation also passed. [Four-language guide](../sdk/portable-dsp/README.md#fir-wav)

The Ubuntu standalone and Windows/macOS distribution jobs passed for 0856d2c2. Ubuntu distribution stopped at the existing translation check. Next, `sdk/portable-dsp/examples/c-api/portable_dsp_delay_inspect_mcp.py` would run FIR and pass its output filename to the inspector to measure peak and RMS over the original range and the appended tail. Formal release stayed on hold. [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47437088149)

<a id="pcm16-wavにfirを適用し操作をjsonで発見できるようにする"></a>
## Apply FIR to PCM16 WAV and expose the operation as JSON

From develop 0856d2c2, a standalone Python CLI applies fixed-coefficient FIR to PCM16 WAV. The coefficient array, tail option and result fields can be discovered as JSON before opening any file or library. On Windows, five FIR tests, ten existing delay and low-pass tests, and generation checks for the four localized guides passed. Checks covered tails, block partitioning, empty WAV, invalid coefficients, and cleanup of staged output on failure. [Four-language guide](../sdk/portable-dsp/README.md#fir-wav)

Ubuntu standalone and Windows/macOS distribution passed for 9e2803e8. Ubuntu distribution stopped at the existing localization check. The next step was to add FIR to `sdk/portable-dsp/examples/c-api/portable_dsp_delay_wav_mcp.py` and use an independent client to verify discovery, processing and errors on a supported library, and advertised operations on an older library. Formal release stayed on hold. [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47436686019)

<a id="共有ライブラリのfirを独立したpythonコードから使う"></a>
## Use the shared-library FIR from independent Python code

From develop 9e2803e8, a Python example calls FIR from the installed Portable DSP. On Windows, 31 tests passed across current and previous libraries. FIR checks covered stereo history, reset, distinct invalid-size and numeric failures, and the diagnostic obtained by opening an ABI version 1 DLL lacking FIR functions. The published and runnable examples displayed the same three-tap response. [Four-language Python guide](../sdk/portable-dsp/README.md#python-fir)

For 560643bc, Ubuntu standalone and Windows/macOS distribution passed. Ubuntu distribution stopped at an existing localization check. The next step was to use `sdk/portable-dsp/examples/c-api/pcm16_wav.py` for PCM16 WAV FIR, with checks for machine-readable operation details, tails, block partitioning and failed output. Formal release stayed on hold. [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47436195960)

<a id="オプションのc-abiから固定係数firを使う"></a>
## Use fixed-coefficient FIR through the optional C ABI

From develop 560643bc, ABI version 1 adds FIR preparation, processing, reset and disposal. Windows passed eight core and C tests, the independent C test with the installed shared library, and the four localized C examples. They verified coefficient copying, distinct invalid-size and numeric errors, samples and history after a failure, and reset. [Four-language C ABI guide](../sdk/portable-dsp/README.md#c-abi-fir)

The next step was to add a Python example in `sdk/portable-dsp/examples/c-api` that calls the shared library. It would reuse the existing stream lifecycle and verify the diagnostic for an older library without FIR symbols. Formal release stayed on hold.

<a id="ostfファイルなしで固定係数firを使う"></a>
## Use fixed-coefficient FIR without an OSTF file

From develop aa0a930c, standalone C++ adds `portable_dsp::Fir`. It copies coefficients at preparation and processes interleaved and planar Float32. Windows passed eight core and C ABI tests, two independent consumer tests against the installed library, and the shared examples in all four languages. Checks covered tap order, stereo history, layout switching, and preservation of samples and history after numeric errors. [Four-language guide](../sdk/portable-dsp/README.md#standalone-fir)

The next step was to expose standalone FIR through `sdk/portable-dsp/include/portable_dsp/c_api.h` and `sdk/portable-dsp/src/c_api.cpp`, verifying coefficient copying, distinct errors for buffer size and numeric failure, and reset in an independent C build. Formal release stayed on hold.

<a id="直列グラフでインラインfirを処理する"></a>
## Process inline FIR in the serial graph

From develop 7168ea47, Portable DSP 1.0.0 and 1.1.0 serial graphs support FIR with inline coefficients. On Windows, the TypeScript build, 64 JavaScript tests, 57 Python tests, both examples and the API index check passed. Checks covered impulses, stereo history, tap order, subnormals, tails, numeric errors and limits on processing and history. An existing OSTFP with assets returned unsupported diagnostics for kernels specified as external resources or audio assets. Installed distribution tests were left to CI. [Four-language illustrated guide](../../../guides/en/audio.md#inline-fir) · [Shared fixture](../../../../sdk/fixtures/serial-inline-fir.json)

Windows and macOS distribution for 2cbbca00 passed the installed SDK biquad tests. Ubuntu distribution still had the existing translation check pending. The next step was to add fixed-coefficient FIR to `sdk/portable-dsp` for use outside OSTF projects and verify C++ Float32 output with the shared impulse and stereo inputs. Formal release stayed on hold. [Distribution CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47432957286)

<a id="独立版portable-dspでも安定限界付近の係数を扱う"></a>
## Handle near-limit coefficients in standalone Portable DSP

From develop 2cbbca00, standalone C++ and TypeScript/Python graph processing use the same denominator check to avoid rounding errors near the unit circle. On Windows, seven C++ and C ABI tests, one independent installed-library C test and four Python ctypes tests passed. They rejected boundary poles and produced the impulse response with coefficients just inside the boundary. [Four-language guide](../sdk/portable-dsp/README.md#apply-a-normalized-biquad-to-a-float32-stream)

Windows and macOS distribution and Ubuntu standalone jobs passed for 74e7b600. Ubuntu distribution stopped at the existing translation catalog check. The next step was to add inline-coefficient FIR to `sdk/typescript/src/dsp-render.ts` and `sdk/python/src/ostf_sdk/_dsp_render.py` and use shared inputs to check ascending accumulation order, per-channel history and limits on processing and history. Formal release stayed on hold. [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47432354551)

<a id="ゲイン2次フィルターディレイを同じグラフで検証する"></a>
## Verify gain, biquad and delay in one graph

From develop 74e7b600, shared cases cover a different order of nodes and connections, the delayed tail, processing limits and the frame at which a numeric error stops rendering. A case where rounding made stable coefficients near the unit circle fail prompted a fix in both SDKs. The TypeScript build and four relevant tests in each language passed on Windows. Distribution CI now runs the same tests after package installation. [Four-language illustrated guide](../../../guides/en/audio.md#biquad) · [Shared fixture](../../../../sdk/fixtures/serial-biquad.json)

The next step was to verify the stability check in `sdk/portable-dsp/src/biquad.cpp` at the same boundary and add C++ and C ABI tests before implementing inline FIR in the serial graph. Formal release stayed on hold.

<a id="ostf-sdkの直列グラフで2次フィルターを処理する"></a>
## Process a biquad in the OSTF SDK serial graph

From develop 03ad05c2, TypeScript/JavaScript and Python process fixed-coefficient biquads in Portable DSP documents. On Windows, the TypeScript build, 63 JavaScript tests and 56 Python tests passed. Examples in both languages opened the shared OSTFP and produced the same impulse response. Graph versions 1.0.0 and 1.1.0 verified channel histories, subnormals, tails and return of complete frames before a numeric failure. [Four-language illustrated guide](../../../guides/en/audio.md#biquad) · [Shared fixture](../../../../sdk/fixtures/serial-biquad.json)

On develop 03ad05c2, the independent Python example passed the Ubuntu standalone job. The Ubuntu distribution job in the same run stopped in overall localization verification with 7,534 unregistered translations in existing documentation. macOS and Windows distribution jobs passed. [Standalone job](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47430290536/job/145381467687) · [Localization verification](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47430290536/job/145381467571)

The next step was to extend `sdk/fixtures/serial-biquad.json` and both languages’ byte contract tests to verify processing order, tails, frame limits and repeat execution in one serial graph with gain, biquad and delay. Formal release stayed on hold.

<a id="pythonから2次フィルターを使い数値エラーを区別する"></a>
## Distinguish numeric errors when using a biquad from Python

From develop ff99e058, an independent Python example accepts five normalized coefficients. It shares handle ownership and buffer validation with the other examples, and distinguishes invalid block sizes and numeric failures using different exceptions. On Windows, 16 tests using the installed DLL and the four localized examples passed. Samples and history after nonfinite input or overflow were checked. [Four-language guide](../sdk/portable-dsp/README.md#process-normalized-biquad-coefficients-from-python)

The next step was to verify the independent Python example on Ubuntu and add the existing OSTF static biquad to `sdk/typescript/src/dsp-render.ts` and `sdk/python/src/ostf_sdk/_dsp_render.py`. Shared samples would verify handling of subnormal values after each `float64-ordered` operation and that only complete frames are returned on failure. Formal release stayed on hold.

<a id="c-abiで2次フィルターの数値エラーを区別する"></a>
## Distinguish numeric errors in the biquad C ABI

From develop 754edf60, the optional C ABI adds preparation, processing, reset and disposal of a normalized biquad. An invalid block size returns status 1. Nonfinite input or results outside Float32 return status 4. Seven Windows core and C tests, one independent C test using the installation and the four localized C examples passed. The samples and history of a failed block were preserved. [Four-language guide](../sdk/portable-dsp/README.md#process-a-normalized-biquad-through-the-c-abi)

On develop ff99e058, the independent C test against the installed library passed on Ubuntu. On Windows, ctypes loaded `artifacts/portable-low-pass-1796418227/install-c-biquad/bin/libportable_dsp_c.dll` and verified both status codes and the post-error impulse response against the reference. [Ubuntu result](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47429765603/job/145379655649)

<a id="独立cランタイムに正規化係数の2次フィルターを追加する"></a>
## Add a normalized biquad to the standalone C++ runtime

From develop b8eb1757, standalone Portable DSP adds `Biquad`. It updates binary64 history using the same coefficient order as Portable DSP §9.1 in 5.4, and returns validated blocks as Float32. Seven Windows core and C tests passed. They covered an independently calculated impulse, split blocks, planar buffers, rejection of unstable coefficients, and preservation of samples and history on nonfinite input or overflow. The four-language examples were built and run against the installed library. [Four-language guide](../sdk/portable-dsp/README.md#apply-a-normalized-biquad-to-a-float32-stream)

On develop 754edf60, the Ubuntu standalone tests passed with the biquad. [Ubuntu result](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47429143476/job/145377538546)

<a id="ローパスの出力をmcpの区間比較に渡す"></a>
## Send the low-pass output to an MCP window comparison

From develop de4da719, a new example links low-pass processing with peak and RMS comparison in the existing two-connection MCP client. The independent Windows test and four localized examples compared three frames in windows of two and verified that the left peaks changed from `[32767,32768]/32768` to `[23987,22266]/32768`, along with the RMS in each window. [Four-language guide](../sdk/portable-dsp/README.md#measure-peak-and-rms-changes-after-a-low-pass)

On develop b8eb1757, the Ubuntu low-pass comparison using two connections passed. [Ubuntu result](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47428590768/job/145375537461)

<a id="wavのローパス処理をローカルmcpで公開する"></a>
## Expose WAV low-pass filtering over local MCP

From develop 4c2222d8, the PCM16 low-pass descriptor makes the processor available over the existing local MCP server when the installed library exposes the matching C functions. Ten WAV tests, the independent MCP test and the four localized examples ran on Windows. They checked discovery, output PCM, rejection at Nyquist and startup and processing with an older DLL that only provides delay. [Four-language guide](../sdk/portable-dsp/README.md#discover-and-apply-the-wav-low-pass-over-mcp)

On develop de4da719, the local MCP test passed on Ubuntu. [Ubuntu MCP result](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47427886918/job/145373086330)

<a id="pcm16-wavを小さなブロックでローパス処理する"></a>
## Apply a low-pass filter to PCM16 WAV in small blocks

From develop d9ca1ebd, a Python example uses the installed C library to low-pass filter a PCM16 WAV and write a new WAV. It shares WAV I/O with delay. On Windows, four low-pass WAV tests, five delay WAV tests, MCP integration and the four localized examples passed. Output PCM matched across block sizes of one, two and three frames, and rounding at half values was verified. [Four-language guide](../sdk/portable-dsp/README.md#apply-a-low-pass-to-a-pcm16-wav)

On develop 4c2222d8, the PCM16 low-pass test using the installed library passed on Ubuntu. [Ubuntu WAV result](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47427110476/job/145370403418)

<a id="pythonから1次ローパスを呼び出す"></a>
## Call the one-pole low-pass from Python

From develop 6ef6c181, an independent Python example uses the C ABI for the one-pole low-pass. It shares handle ownership and Float32 buffer checks with delay, and supports block processing, history reset and release on exit. On Windows, 18 installed-DLL tests and the four localized examples passed. [Four-language guide](../sdk/portable-dsp/README.md#filter-consecutive-float32-blocks-from-python)

On develop d9ca1ebd, the Python low-pass test using the installed library passed on Ubuntu. Windows processing at 48 kHz with a 12 kHz cutoff split input `[32767,0,0,0,-32768,0]` into blocks of one, two and three frames and matched expected PCM16 `[23987,0,6427,0,-22266,0]`. [Ubuntu result](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47426384973/job/145367884503)

<a id="c-abiから1次ローパスを呼び出す"></a>
## Call the one-pole low-pass through the C ABI

From develop 9d9653c5, the optional C ABI can create, process interleaved audio, reset and destroy a one-pole low-pass, with argument checks shared with fixed delay. Six core and C tests, one independent installed-library C test, nine existing Python gain and delay tests, and the four-language C examples passed on Windows. Ten exported symbols and an impulse response spanning two blocks were verified. [Four-language guide](../sdk/portable-dsp/README.md#process-a-one-pole-low-pass-through-the-c-abi)

On develop 6ef6c181, the independent C test using the installed library passed on Ubuntu. On Windows, ctypes loaded `artifacts/portable-low-pass-1796418227/install-c-low-pass/bin/libportable_dsp_c.dll` and the split impulse response matched the C++ reference. [Ubuntu result](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47425797456/job/145365843668)

<a id="独立cランタイムに1次ローパスを追加する"></a>
## Add a one-pole low-pass to the standalone C++ runtime

From develop 58d2e56b, the standalone C++ library adds `OnePoleLowPass`. It processes interleaved and planar Float32 buffers and preserves per-channel history across blocks. Six Windows core and C tests covered an amplitude of about 0.7071 at a 6 kHz cutoff with 48 and 96 kHz sample rates, impulse response, and rejection of overlapping buffers or invalid settings. The C++ examples in all four languages were built and run against the installed library. [Four-language guide](../sdk/portable-dsp/README.md#filter-a-float32-stream-with-a-one-pole-low-pass)

On develop 9d9653c5, the Ubuntu standalone tests passed with the one-pole low-pass. [Ubuntu result](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47425244984/job/145363911573)

<a id="wavディレイの生成物を別のmcpツールで検査する"></a>
## Inspect the WAV delay output with a second MCP tool

From develop 680f9228, a client example chains WAV delay and peak inspection across two MCP sessions. It passes the delay output filename and frame count to the second tool. The Windows independent test and four-language commands verified that both channel peaks move from frame 0 to 2, the output PCM matches, and both peak positions and the difference are null for empty input. [Four-language guide](../sdk/portable-dsp/README.md#measure-the-peak-shift-after-a-delay)

On develop 58d2e56b, the Ubuntu MCP client test using two connections passed. [Ubuntu result](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47424575881/job/145361604223)

<a id="wavディレイをローカルmcpツールとして公開する"></a>
## Expose WAV delay as a local MCP tool

From develop b5c1ac84, an optional stdio MCP adapter uses the installed C delay and reuses the existing capability description and WAV renderer. An independent Windows client and the four localized examples verified tool discovery, PCM with the tail, Unicode output names, refusal of names outside the folder and preservation of existing outputs. [Four-language guide](../sdk/portable-dsp/README.md#run-the-wav-delay-as-a-local-mcp-tool)

On develop 680f9228, the independent MCP test passed on Ubuntu. External AI clients and network connections remained unverified. [Ubuntu MCP result](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47423916530/job/145359339304)

<a id="wavディレイの引数と結果を機械可読にする"></a>
## Describe WAV delay arguments and results in machine-readable form

From develop 823dbbfb, the standalone Python WAV delay exposes `--describe`. An external program can retrieve the required ABI, audio format, arguments and JSON Schema for frame counts before opening a C library or WAV. Five independent Windows WAV tests and the four localized commands passed, and the declared defaults and result fields matched the actual output. [Four-language guide](../sdk/portable-dsp/README.md#discover-the-wav-delay-parameters)

On develop b5c1ac84, the Ubuntu standalone WAV test passed with capability discovery. [Ubuntu capability discovery result](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47423354228/job/145357368766)

<a id="pythonからpcm16-wavに固定ディレイをかける"></a>
## Apply a fixed delay to PCM16 WAV from Python

From develop 1c005aed, a standalone Python example splits PCM16 WAV into small blocks and processes them with the installed C delay. The output can match the original length or include the tail. Four Windows tests and the four localized examples checked PCM16 extremes, short mono and empty inputs, input preservation and preservation of a destination created by another user during processing. [Four-language guide](../sdk/portable-dsp/README.md#delay-a-pcm16-wav-from-python)

On develop 823dbbfb, the Python WAV test using the installed library passed on Ubuntu. [Ubuntu result](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47422891036/job/145355770289)

<a id="インストール済みの固定ディレイをpythonから使う"></a>
## Use the installed fixed delay from Python

From develop 032a7108, a standalone example owns the C fixed delay in Python, processes blocks, resets history and releases the handle on context exit. Windows passed five delay and four gain tests against the installed DLL and the four-language reader examples. Tests covered history across blocks, preservation of input and history for invalid sizes, release on exceptions and rejection of a closed handle. [Four-language guide](../sdk/portable-dsp/README.md#keep-delay-state-across-python-blocks)

On develop 1c005aed, the Python delay test using the installed library passed on Ubuntu. On Windows, the two-frame delay on boundary-inclusive input `[(-32768,32767),(16384,-1200),(1,-1)]` produced two silent frames followed by the three original frames exactly in PCM16. [Ubuntu result](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47422478479/job/145354326271)

<a id="c-abiで音声ブロックをまたいで固定ディレイをかける"></a>
## Apply fixed delay across audio blocks through the C ABI

From develop 2c13bc39, an opaque C handle keeps a prepared fixed delay for in-place Float32 processing, history reset and disposal. Windows passed five core and C tests, one C test from a separate installation directory, and four existing Python gain tests. The C examples in all four languages also compiled and ran. On Windows, static linking removed the additional compiler DLL dependency introduced by the delay. [Four-language guide](../sdk/portable-dsp/README.md#process-a-fixed-delay-across-c-audio-blocks)

On develop 032a7108, the installed-library C and existing Python gain tests passed on Ubuntu. On Windows, ctypes used the installed DLL to create a delay, apply a two-frame delay across blocks, reset it and destroy it. Forced allocation failure and macOS builds were not tested. [Ubuntu result](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47421618087/job/145351335790)

<a id="インストール済みのc-abiをpythonから使う"></a>
## Use the installed C ABI from Python

From develop 8b1a1dc4, an independent example uses standard-library ctypes to load the Portable DSP shared library. It checks the ABI version and processes an aligned, writable, contiguous Float32 buffer in place. Four tests loading the installed DLL from another directory on Windows and the four reader examples passed. They covered an ABI mismatch, read-only, noncontiguous and unaligned buffers, invalid gain and empty input. [Four-language guide](../sdk/portable-dsp/README.md#call-the-installed-c-library-from-python)

On develop 2c13bc39, the Ubuntu Python test using the installed library passed. [Ubuntu result](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47420651102/job/145347969289)

<a id="独立アプリ向けのc-abiで固定ゲインを処理する"></a>
## Process fixed gain through the C ABI in an independent app

From develop 744588ef, the optional Portable DSP shared library exposes an ABI version query and Float32 fixed gain. The public header is `sdk/portable-dsp/include/portable_dsp/c_api.h`. Windows LLVM-MinGW passed five core and C example tests, one independent installed-library C test and the default C++-only build and install. The DLL exported the two declared symbols and the C output matched `[0.25,-0.25,0.5,-0.125]`. [Four-language guide](../sdk/portable-dsp/README.md#call-fixed-gain-through-the-c-abi-preview)

On develop 8b1a1dc4, the independent C test with the installed library passed on Ubuntu. Windows Python loaded `artifacts/portable-c-abi-1796416351/install/bin/libportable_dsp_c.dll` and verified ABI version 1, the same output and buffer preservation on infinite gain. macOS build, external AI client integration and long-term binary compatibility remained unverified. [Ubuntu result](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47420107985/job/145346084670)

<a id="対応する区間でmidsideのピークとrmsを同時に比較する"></a>
## Compare Mid/Side peaks and RMS together in aligned windows

From develop 1d322488, standalone comparison JSON, local JSON and stdio MCP also report the maximum absolute Mid/Side amplitude and its difference. A single request can select both peaks and RMS. Windows WAV and independent MCP tests and the four reader examples confirmed that both components in the second processed window have a peak of 0.25 and RMS of about 0.176777. [Four-language guide](../sdk/portable-dsp/README.md#compare-midside-peaks-and-rms-together)

On develop 744588ef, the Ubuntu standalone build and stdio MCP test passed with peak comparison. [Ubuntu result](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47419357902/job/145343491618)

<a id="対応する区間ごとにmidside-rmsを比較する"></a>
## Compare Mid/Side RMS in aligned windows

From develop d0c4ad99, standalone comparison JSON, local JSON and stdio MCP include windowed Mid/Side RMS before and after processing, with signed differences. Windows WAV and independent MCP tests and the four reader examples verified channel polarity, silent stereo, null for mono, a one-frame tail and half-sample values. [Four-language guide](../sdk/portable-dsp/README.md#compare-midside-rms-across-aligned-windows)

On develop 1d322488, the Ubuntu standalone build and stdio MCP test passed. Existing Windows checks matched the peaks for the same WAVs, `[(0.25,0),(0.125,0.125),(0,0)]` before processing and `[(0,0.25),(0.25,0.25),(1/65536,65535/65536)]` after. [Ubuntu result](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47418787059/job/145341487639)

<a id="極性補正から区間別の比較とモノラル化をつなぐ"></a>
## Connect polarity correction to window comparison and mono mixing

From develop d8c72584, the example passes the file name returned by MCP polarity inversion directly to window comparison and mono mixing. Windows independent MCP testing and examples in all four editions verified that similarity in the first two frames changed from −1 to 1 and the silent tail stayed null. They also verified mono output `[0,0,0]` before correction and `[8192,-4096,0]` after, with both stereo WAV files preserved. [Four-language guide](../sdk/portable-dsp/README.md#verify-a-polarity-correction-before-mixing-to-mono)

On develop d0c4ad99, the Ubuntu standalone build and stdio MCP test passed with polarity correction. [Ubuntu result](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47418100275/job/145339088265)

The Mid/Side WAVs start with two silent frames, followed by `[(8192,8192),(-8192,-8192),(8192,0),(0,8192),(0,0)]` before processing and `[(8192,-8192),(-8192,8192),(16384,0),(0,0),(32767,-32768)]` after. With start 2, length 5 and window width 2, RMS was `[(0.25,0),(0.125,0.125),(0,0)]` before and `[(0,0.25),(0.25/√2,0.25/√2),(1/65536,65535/65536)]` after.

<a id="対応する区間ごとに左右チャンネルの類似度を比較する"></a>
## Compare left and right channel similarity in aligned windows

From develop 66fec18d, the standalone comparison JSON, local JSON and stdio MCP report left/right channel similarity and signed differences before and after processing. Windows WAV tests, independent MCP tests and examples in all four editions covered the change from 1 to −1, zero dot product, one silent channel, mono and a one-frame tail. [Four-language guide](../sdk/portable-dsp/README.md#compare-stereo-similarity-across-aligned-windows)

On develop 647cd368, the Ubuntu standalone build and stdio MCP test passed with the comparison feature. [Ubuntu result](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47416994981/job/145335243640)

The next step was to connect the window comparison to the polarity correction and mono mix in `sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py` and all four editions. In the Windows local JSON path, inverting only the right channel of `opposed-pair.wav` changed the first two frames from −1 to 1 and left the silent tail at null in both versions. PCM matched `[0,0,0]` before and `[8192,-4096,0]` after correction. External AI client integration remained unverified. Formal release stayed on hold.

<a id="加工前後のピークを中心に音声を切り出す"></a>
## Extract excerpts centered on both peaks

From `628e22a2`, MCP compares before and after peaks and extracts three stereo frames centered on each left peak. Windows MCP and the four guides started at source frames 2 and 3. In each excerpt the second frame is the peak. All 12 PCM samples matched, and both inputs stayed intact. [Four-language guide](../sdk/portable-dsp/README.md#extract-excerpts-centered-on-both-peaks)

Ubuntu standalone and MCP stdio for `c99c680b` passed. [Ubuntu results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47414693134/job/145327171623)

Next was per-window stereo similarity comparison in `sdk/portable-dsp/examples/standalone/wav_preview.py`. After two silent frames, Windows used before `[(4096,4096),(4096,4096),(4096,0),(0,4096),(4096,0)]` and after `[(4096,-4096),(4096,-4096),(4096,4096),(4096,4096),(4096,4096)]`. Five frames from 2 at width two gave `[1,0,null]` and `[-1,1,1]`. External AI was unverified. Formal release was on hold.

<a id="対応する区間ごとに加工前後のピーク位置を比較する"></a>
## Compare peak-frame positions across aligned windows

From `a22d0623`, standalone comparison JSON, local JSON and MCP give per-channel peak positions before and after and a signed frame delta. All positions count from file start. Silent-side position and any delta using it are null. Windows WAV and MCP tests covered ties, both delta signs, a one-frame final window and preservation of both WAVs. All four examples were run. [Four-language guide](../sdk/portable-dsp/README.md#compare-peak-frame-positions-across-aligned-windows)

Ubuntu standalone and MCP stdio for `d2064829` passed. [Ubuntu results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47413360443/job/145322493499)

Next was checking three-frame excerpts around left peaks 3 and 4 in `sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py`. Windows JSON returned starts 2 and 3 and PCM `[(0,0),(500,-500),(-500,100)]` and `[(0,500),(500,-500),(0,700)]`. External AI was unverified. Formal release was on hold.

<a id="ゲイン処理のクリップ数と保存wavの上下限サンプルを照合する"></a>
## Compare gain-time clips with endpoint samples in saved WAVs

From `43a263d5`, the MCP example passes the gain output name directly to window comparison. Windows MCP and the four guides verified two clips, three endpoint samples and one additional upper endpoint in each window. The independent test matched six PCM output values and preserved both files across comparison. [Four-language guide](../sdk/portable-dsp/README.md#compare-pcm16-endpoints-by-window-after-applying-gain)

Ubuntu standalone and MCP stdio for `12e953db` passed. [Ubuntu results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47412330146/job/145318866480)

Next was comparing per-channel peak positions within aligned windows in `sdk/portable-dsp/examples/standalone/wav_preview.py`. Windows used start frame 3, window width 2 and range length 5. Stereo before: `[(500,-500),(-500,100),(0,0),(0,0),(100,100)]`; after: `[(0,500),(500,-500),(0,700),(0,0),(100,0)]`. Three leading frames were silent. Positions matched `[[3,3],[null,null],[7,7]]` before and `[[4,3],[null,5],[7,null]]` after. External AI was unverified. Formal release was on hold.

<a id="対応する区間ごとにpcm16の上下限の件数を比較する"></a>
## Compare counts at PCM16 limits across aligned windows

From `fb4c97e3`, WAV comparison returns per-channel counts at −32768 and 32767 and signed deltas for each window, over standalone JSON, local JSON or MCP. Windows WAV, independent MCP and four guide examples checked a shifted start, a one-frame final window, exclusion of near-limit values and preservation of both WAVs. [Four-language guide](../sdk/portable-dsp/README.md#compare-pcm16-limit-counts-across-aligned-windows)

Ubuntu standalone and MCP stdio for `5e5455cb` passed. [Ubuntu results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47410403617/job/145312063096)

In preparation for the gain chain, Windows local JSON processed six mono frames. Two samples clipped, three output samples were at limits, and each of two windows gained one upper endpoint. Six PCM values matched and the source was preserved. Next was extending `check_gain_window_limits` in `sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py`. External AI was unverified. Formal release was on hold.

<a id="全体のdcを除去した後に残る区間の偏りを確認する"></a>
## Check local bias after removing the whole-file DC offset

From `390e8896`, MCP chains whole-file DC removal with aligned-window comparison. On Windows, both channel means reached zero, the first two windows retained opposite biases, and the final frame was zero on both channels. Independent MCP checked the corrected PCM and kept both files intact. All four guide examples were run. [Four-language guide](../sdk/portable-dsp/README.md#check-local-bias-after-removing-the-whole-file-offset)

Ubuntu standalone and MCP stdio for `c20382e8` passed. [Ubuntu results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47408974929/job/145307066251)

Next was per-channel, per-window PCM16 endpoint comparison in `sdk/portable-dsp/examples/standalone/wav_preview.py`. Windows inspected two WAVs with `--inspect --include-window-pcm16-limits` and verified signed counts and manual differences for windows starting at 3, 5 and 7, with a one-frame final window. Reference: `artifacts/wav-gain-1796352668/window-endpoint-compare-reference.json`. External AI was unverified. Formal release was on hold.

<a id="対応する区間ごとのdcオフセットを比較する"></a>
## Compare DC offset across aligned windows

From `5ea180ed`, standalone comparison JSON, local JSON and MCP add per-window, per-channel DC values and signed deltas. Windows matched a shifted start, short final window and PCM16 endpoint delta `±65535/32768`. Two CTests, MCP and four guide examples passed. [Four-language guide](../sdk/portable-dsp/README.md#compare-dc-offset-across-aligned-windows)

Ubuntu CI for `5c87188b` passed. Next was comparing residual local bias after whole-file correction in `sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py`. Windows JSON verified the global mean reached zero while the first two windows retained opposite biases, with exact PCM and the source intact. Reference: `artifacts/wav-gain-1796352668/wav-dc-removal-residual-reference-diudle81/reference.json`. External AI was unverified. Formal release was on hold. [Ubuntu DC comparison CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47408038223/job/145303735247)

<a id="ゲイン処理後に指定範囲を比較する"></a>
## Compare a selected range after applying gain

From `41489e59`, MCP applies half gain and compares the same source range before and after. Windows MCP and the four guides verified windows of 2, 2 and 1 frames starting at 5, 7 and 9. The last window differed by −0.015625 in both channels. The independent test confirmed zero clips, exact reference PCM and both files intact after comparison. [Four-language guide](../sdk/portable-dsp/README.md#compare-a-selected-range-after-applying-gain)

Ubuntu CI for `70de8890` passed. Next was per-window DC offset and signed deltas in `sdk/portable-dsp/examples/standalone/wav_preview.py`. Windows compared three shifted windows against `artifacts/wav-dc-window-comparison-reference-4w226qpi/reference.json`. In the first window the PCM16 endpoint-to-endpoint deltas were `65535/32768` and `-65535/32768`. External AI was unverified. Formal release was on hold. [Ubuntu chain CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47407052827/job/145300306813)

<a id="加工前後のrmsを区間ごとに比較する"></a>
## Compare before-and-after RMS across successive windows

From `099c6e24`, standalone comparison JSON, local JSON and MCP can report each window's before and after RMS and signed difference. Two Windows CTests, MCP, CLI and all four guide examples passed. [Four-language guide](../sdk/portable-dsp/README.md#compare-the-change-in-rms-across-successive-windows)

Ubuntu CI for `d1458f48` passed. The next MCP replay in `sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py` starts mid-file and ends with a short window. Windows local JSON matched windows of 2, 2 and 1 frames starting at 5, 7 and 9. Reference: `artifacts/wav-gain-rms-window-reference-0dp2ub70/reference.json`. External AI was unverified. Formal release was on hold. [Ubuntu window RMS comparison](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47313388140/job/144974168517)

<a id="片チャンネルのピーク前後を書き出す"></a>
## Export audio around a single-channel peak

From `65752670`, MCP finds the right-channel peak, extracts its surroundings in stereo and exports just the right channel as mono. Windows extracted three frames centered on source frame 7 and confirmed PCM `[0, -16384, 0]`. Independent MCP preserved both inputs, and the four guide examples passed. [Four-language guide](../sdk/portable-dsp/README.md#export-the-audio-around-one-channels-peak)

Next was Ubuntu chain verification and returning per-window RMS and deltas in before-and-after comparisons in `sdk/portable-dsp/examples/standalone/wav_preview.py`. Formal release was on hold.

<a id="区間ごとに各チャンネルのピーク位置を調べる"></a>
## Find each channel's earliest peak within a window

From `f197724c`, CLI `--include-window-peak-frames` and JSON/MCP `includeWindowPeakFrames` return per-channel first peak positions counted from file start. Silent channels return `null`. Windows reference comparison, two CTests, MCP and four guide examples passed. [Four-language guide](../sdk/portable-dsp/README.md#find-each-channels-peak-frame-within-a-window)

Ubuntu CI for `6fff8d3c` passed. Next was extracting either side of a channel peak and writing that side alone in `sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py`. Windows local JSON found the right peak at frame 7 and produced `[0, -16384, 0]`. Reference: `artifacts/wav-gain-1796352668/wav-right-peak-excerpt-8jbskv8s/reference.json`. External AI remained unverified. Formal release was on hold. [Ubuntu peak-position CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47310971895/job/144965926534)

<a id="ゲイン処理前後のpcm16端点を区間ごとに比較する"></a>
## Compare PCM16 window endpoints after applying gain

From `bde77908`, the MCP example inspects, gains and reinspects a mono WAV by window. Windows found three output endpoints and two gain-time clips. One sample in the first window reaches 32767 exactly, and the other two are in the next window. Independent MCP verified the PCM and original bytes and all four guide examples were run. [Four-language guide](../sdk/portable-dsp/README.md#compare-pcm16-endpoints-by-window-after-applying-gain)

Next was Ubuntu and adding first file-relative peak frames per channel and window in `sdk/portable-dsp/examples/standalone/wav_gain.cpp`. Reference: `artifacts/wav-channel-window-peak-frames-4gqfjf3i/reference.json`. Formal release was on hold.

<a id="区間ごとのpcm16端点のサンプルを数える"></a>
## Count PCM16 endpoint samples across successive windows

From `07740bd8`, CLI `--include-window-pcm16-limits` and JSON/MCP `includeWindowPcm16Limits` return per-window counts of −32,768 and 32,767 in channel order. Windows matched an off-zero start, values adjacent to the endpoints, a short final window and an empty range. Two CTests, MCP and four examples passed. [Four-language guide](../sdk/portable-dsp/README.md#count-pcm16-endpoint-samples-across-successive-windows)

Ubuntu CI for `4d24ec0e` passed. The next example in `sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py` compares endpoint counts before and after constant gain. Windows local JSON confirmed three output endpoint samples and two actual clips. Reference: `artifacts/wav-gain-1796352668/wav-gain-window-limits-4vnpu309/reference.json`. External AI was unverified. Formal release was on hold. [Ubuntu endpoint CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47309658765/job/144961446339)

<a id="rmsが最も高い区間を切り出す"></a>
## Extract the window with the highest channel RMS

From `63074e0b`, the MCP example compares per-channel RMS and extracts the window with the highest value. Windows MCP and the four guide examples located the highest left peak at the window starting at frame 0 and the highest left RMS at the window starting at frame 3. The latter's three stereo frames were copied and checked. The source stayed intact. [Four-language guide](../sdk/portable-dsp/README.md#extract-the-window-with-the-highest-channel-rms)

Next was Ubuntu verification and adding per-window PCM16 endpoint counting in `sdk/portable-dsp/examples/standalone/wav_gain.cpp`. Reference: `artifacts/wav-window-pcm16-limits-reference-egm9l_nr/reference.json`. Formal release was on hold.

<a id="区間ごとのチャンネル別rmsを測る"></a>
## Measure per-channel RMS in successive windows

From `9842588c`, CLI `--include-window-rms` and JSON/MCP `includeWindowRms` return RMS in file channel order for mono and stereo windows. Windows matched the independent shifted-start, short final window and empty range cases. Two CTests, MCP and four guide examples passed. [Four-language guide](../sdk/portable-dsp/README.md#measure-per-channel-rms-across-successive-windows)

Ubuntu CI for `5b6f0fdf` passed. The next example in `sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py` distinguishes a high-peak burst from a sustained high-RMS sound. Windows local JSON measured maximum peak at frame 0 and maximum RMS at frame 3, then extracted the sustained window. Reference: `artifacts/wav-gain-1796352668/wav-channel-rms-excerpt-haky86vt/reference.json`. External AI was unverified. Formal release was on hold. [Ubuntu window RMS CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47308340826/job/144956977599)

<a id="偏りのある区間だけを補正する"></a>
## Correct only the biased window

From `3f130be5`, MCP finds a biased window even when the full-file DC mean is zero, then extracts, corrects and reinspects it. Windows reached zero DC on both channels and PCM `(1024, 1024), (-1024, -1024)`, with no clipping. It preserved the original and uncorrected excerpt. Independent MCP and four guide examples passed. [Four-language guide](../sdk/portable-dsp/README.md#center-an-excerpt-with-a-local-dc-offset)

Next was checking the Ubuntu chain and adding per-channel RMS per window for mono and stereo in `sdk/portable-dsp/examples/standalone/wav_gain.cpp`. Reference: `artifacts/wav-channel-window-rms-reference-_dwt15zp/reference.json`. Formal release was on hold.

<a id="区間ごとのdcオフセットを測る"></a>
## Measure DC offset in successive windows

From `84693eba`, CLI `--include-window-dc-offset` and JSON/MCP `includeWindowDcOffset` return mean linear amplitude in channel order for each window. A short final window uses its actual frame count, and an empty range has no windows. Windows reference comparison, two CTests, MCP and the four guide examples passed. [Four-language guide](../sdk/portable-dsp/README.md#measure-dc-offset-across-successive-windows)

Ubuntu CI for `dcaa29cb` passed. Next was extracting and correcting only a biased window in `sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py`. Windows local JSON matched the expected corrected PCM and preserved the original. The reference is `artifacts/wav-window-dc-correction-reference-6d3lxtya/reference.json`. External AI was unverified. Formal release was on hold. [Ubuntu window DC CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47305753749/job/144948192374)

<a id="逆極性の区間をモノラル試聴用に切り出す"></a>
## Extract an opposite-polarity window for mono preview

From `428738cd`, MCP finds a negative-similarity window, extracts it and downmixes it. The fixture has global similarity zero and window values `1, -1, null`. In the Windows MCP test, both mono frames from the stereo excerpt were zero and the two input files stayed byte-identical. All four guide examples were run. [Four-language guide](../sdk/portable-dsp/README.md#preview-an-opposite-polarity-window-in-mono)

Next was checking Ubuntu CI and adding windowed DC-offset inspection in `sdk/portable-dsp/examples/standalone/wav_gain.cpp`. Expected values are in `artifacts/wav-window-dc-reference-h49va1zr/reference.json`. External AI was unverified. Formal release was on hold.

<a id="区間ごとにステレオの相似度を調べる"></a>
## Compare stereo similarity across successive windows

From `1d787c8e`, CLI `--include-stereo-window-similarity` and JSON/MCP `includeStereoWindowSimilarity` return a normalized dot product per window, with `null` if one side is silent or the input is mono. [Four-language guide](../sdk/portable-dsp/README.md#compare-stereo-similarity-across-successive-windows)

Windows matched the identical, opposite-polarity, orthogonal, one-silent-side and empty-range cases. Two CTests, MCP and four guide examples passed, as did Ubuntu CI for `18e0951f`. [Ubuntu window similarity CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47304441094/job/144943759919)

Windows local JSON extracted two opposite-polarity frames from a WAV with whole-range similarity zero. Both output mono frames were zero. Reference: `artifacts/wav-gain-1796352668/wav-negative-window-preview-euhg935t/reference.json`. Adding this to `sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py` was next. External AI was unverified. Formal release was on hold.

<a id="区間ごとのmidside-rmsを測る"></a>
## Measure windowed Mid/Side RMS

From `6d00c7d7`, CLI `--include-mid-side-window-rms` and JSON/MCP `includeMidSideWindowRms` report pre-rounding RMS. A short final window uses its actual frame count. Mono window values are `null`; an empty range has no windows. [Four-language guide](../sdk/portable-dsp/README.md#measure-mid-and-side-rms-across-successive-windows)

Windows checked a shifted start, short final window and empty range against an independent WAV. Two CTests and MCP passed. In the four guide examples, windows with equal Side peaks yielded RMS values `0.25` and `0.25 / sqrt(2)`. Ubuntu CI for `cd249aba` passed. [Ubuntu window RMS CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47303538033/job/144940743851)

Next was computing per-window stereo similarity in `sdk/portable-dsp/examples/standalone/wav_gain.cpp`. `artifacts/wav-window-similarity-reference-b1hyj7lj/reference.json` records identical signals, opposite polarity, zero dot product and a silent side. Individual Windows calls agreed. External AI remained unverified. Formal release was on hold.

<a id="sideピークが最も強い区間を切り出す"></a>
## Extract the window with the strongest Side peak

From `f582b613`, MCP compares Side peaks across windows and extracts the exact peak and neighboring PCM from the strongest. Windows selected a short final window and extracted frame 9 and its predecessor. Independent MCP and all four guide examples passed. [Four-language guide](../sdk/portable-dsp/README.md#open-an-excerpt-around-the-strongest-side-peak)

Ubuntu CI for `22f9dd62` passed. Next was adding per-window Mid/Side RMS in `sdk/portable-dsp/examples/standalone/wav_gain.cpp`. Shifted-start and short final windows are in `artifacts/wav-gain-1796352668/mid-side-window-rms-reference.json`. Individual Windows calls agreed with the independent references. External AI remained unverified. Formal release was on hold. [Ubuntu chain CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47301951533/job/144935412460)

<a id="区間ごとのmidsideピークを測る"></a>
## Measure Mid/Side peaks across successive windows

From `0e85cb1d`, CLI `--include-mid-side-window-peaks` and JSON/MCP `includeMidSideWindowPeaks` return pre-rounding peaks for each positive-width window. Mono window values are `null`, and an empty range has no windows. [Four-language guide](../sdk/portable-dsp/README.md#measure-mid-and-side-peaks-across-successive-windows)

Windows matched independent values for a shifted start, short final window and empty range. Two CTests, MCP and the four guides passed. Ubuntu and using MCP to locate and extract the strongest Side window were next. Formal release was on hold.

<a id="ピーク位置の前後を切り出す"></a>
## Extract the frames around a peak

From `5b7c688e`, the MCP example finds Mid/Side peak positions and requests one neighboring frame on each side. For six frames, it extracted bounded ranges `[0, 2)` and `[4, 6)` at the first Mid and last Side peaks. Windows MCP and all guide examples matched the output PCM and preserved the source. [Four-language guide](../sdk/portable-dsp/README.md#extract-audio-around-a-mid-or-side-peak)

Ubuntu CI for `3dd5f321` passed the chain. Next was reporting multiple Mid/Side peak windows at once in `sdk/portable-dsp/examples/standalone/wav_gain.cpp`. The independent fixture in `artifacts/wav-mid-side-windows-reference-_qs0vnax/reference.json` includes an off-zero start, short final window and empty range. Window-by-window calls matched on Windows. External AI was unverified. Formal release was on hold. [Ubuntu chain CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47300753147/job/144931388228)

<a id="midとsideのピーク位置を調べる"></a>
## Find the first frame of each Mid and Side peak

From `85343676`, CLI `--include-mid-side-peak-frames` and JSON/MCP `includeMidSidePeakFrames` return the earliest maximum absolute Mid and Side frames counted from file start. Zero components have `null` positions, and mono returns `null` for the whole result. [Four-language guide](../sdk/portable-dsp/README.md#find-the-first-frame-of-each-mid-and-side-peak)

Two Windows CTests, MCP, guide examples and generation checks passed. Moving the range start from 480 to 481 moved an equal Mid peak from 480 to 481 while Side stayed at 482. Ubuntu CI for `8d39a3f7` also passed. [Ubuntu peak-position CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47299902537/job/144928548549)

Next was extracting a bounded excerpt in `sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py`. Windows local JSON extracted around peaks at file start and end and matched `artifacts/wav-peak-excerpt-reference-b59y0xfd/reference.json`. External AI was unverified. Formal release was on hold.

<a id="wavのmidsideピークを測る"></a>
## Measure Mid/Side peaks in a WAV

From `92d522fb`, `--include-mid-side-peak` and JSON/MCP `includeMidSidePeak` return the maximum absolute Mid and Side amplitudes within the range before PCM16 rounding. Silent or empty stereo ranges yield zero for both; mono yields `null`. [Four-language guide](../sdk/portable-dsp/README.md#measure-mid-and-side-peaks-in-a-wav)

Windows matched six independent cases including isolated peaks, half steps and PCM16 endpoints. Two CTests, MCP and the four guide examples passed. Ubuntu and returning the first file-relative frame for each peak in `wav_gain.cpp` were next. Formal release was on hold.

<a id="丸め前のmidと書き出したモノラルwavを比較する"></a>
## Compare unrounded Mid with the written mono WAV

From `82bf154f`, MCP inspects, downmixes and reinspects three frames whose stereo mean falls between adjacent PCM16 values. Windows observed unrounded Mid RMS `1/65536`, mono PCM `[1, -1, -1]` and mono RMS `1/32768`. The independent MCP check and four guide examples passed. [Compare before and after](../sdk/portable-dsp/README.md#compare-mid-with-the-written-mono-wav)

Ubuntu CI for `99c97b87` passed the half-step chain. Next was adding selected-range Mid/Side peaks in `sdk/portable-dsp/examples/standalone/wav_gain.cpp`. References for a peak near a block boundary, PCM endpoints, half steps, silence and an empty range are in `artifacts/wav-mid-side-peak-reference-3z06wpqy/reference.json`. External AI was unverified. Formal release was on hold. [Ubuntu chain CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47296539291/job/144917372220)

<a id="wavのmidside-rmsを測る"></a>
## Measure Mid/Side RMS in a WAV

From `ee2eecc3`, CLI `--include-mid-side-rms` and JSON/MCP `includeMidSideRms` return linear RMS before PCM16 rounding for the half-sum and half-difference. A silent or empty stereo range yields two zeros and mono yields `null`. [Four-language guide](../sdk/portable-dsp/README.md#measure-mid-and-side-rms-in-a-wav)

On Windows, six independent cases matched, including half steps and 4,103 opposite-polarity near-full-scale frames where Mid stayed at `1/65536`. Two CTests, MCP and guide generation passed. Ubuntu and comparing before-and-after downmix RMS in `test_wav_gain_mcp.py` were next. External AI was unverified. Formal release was on hold.

<a id="極性を補正してモノラル化の結果を比較する"></a>
## Correct polarity and compare the resulting mono mix

From `f74d509e`, the MCP example compares channels, explicitly inverts the right channel, reinspects and downmixes. On Windows, similarity went from −1 to 1 and mono PCM from `[0, 0, 0]` to `[8192, -4096, 0]`. All four guide examples reproduced the result. [Polarity correction example](../sdk/portable-dsp/README.md#verify-a-polarity-correction-before-mixing-to-mono)

Ubuntu CI for `d845b78a` passed the chain. Next was adding RMS of half the sum and half the difference in `sdk/portable-dsp/examples/standalone/wav_gain.cpp`. Unrounded references cover sub-sample-unit amplitude, 4,103 opposite-polarity full-scale frames, silence and an empty range. Local reference: `artifacts/wav-mid-side-rms-reference-tcfqiyg5/reference.json`. Real external AI clients were unverified. Formal release was on hold. [Ubuntu polarity-check CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47295196022/job/144912913192)

<a id="wavの左右チャンネルを比較する"></a>
## Compare left and right WAV channels

From `6803721b`, `--include-stereo-similarity` and JSON/MCP `includeStereoSimilarity` return one `stereoSimilarity` value for the range. It is the normalized dot product of aligned stereo samples, including DC offset. Mono, a silent channel or an empty range returns `null`. [Four-language guide](../sdk/portable-dsp/README.md#compare-the-left-and-right-channels-of-a-wav)

Windows matched the independent outputs `1, -1, 0, null, null` and preserved source files. Two CTests, MCP and the four guide examples passed. Ubuntu and an MCP chain covering comparison, explicit polarity inversion, reinspection and downmix in `test_wav_gain_mcp.py` were next. External AI had not been verified. Formal release was on hold.
