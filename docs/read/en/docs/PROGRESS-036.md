<a id="開発引き継ぎ記録"></a>

[SDK 1.1.27 · Integrated candidate](releases/SDK-1.1.27.md) · OSTF 6.0.0
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-036.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-036.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-036.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-036.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../PROGRESS.md)


[HPSS sustained and percussive components](../sdk/source-separation/README.md) passed on relocated Windows x64 shared and static libraries. An independent C host processed 2,880,037 stereo frames at 16 kHz in 44 blocks, with both outputs bit-identical to whole-clip processing. Three cancellation points, short reads and refused writes passed. Synthetic-hit leakage into sustained output was −3.69 dB. Recordings and other OSs remain untested. Next, run ctest --test-dir build-client -C Release -V on Linux and macOS.

[Monophonic vocal range editing](../sdk/portable-dsp/README.md#pitch-range-v1) was verified on develop at a74088f09. Six edits and thirteen analyses passed on Windows. Four takes by one singer gave a mean absolute error of 0.792 cents and a maximum of 3.489. All eight boundaries kept the same step size, and duration and exterior PCM matched. Listening and DAW tests remain pending. Next is blind boundary listening with multiple singers.

[Review and correct a PDF score](../examples/sdk/score-recognition/README.md) was implemented on develop. Windows verification with python examples/sdk/score-recognition/verify.py checked seven notes, one rest, accidentals and refusal of unread or conflicting data in two bars of vector and simulated scans. Corrected Core candidates matched byte for byte. Physical scans and external engines remain untested. Next, verify a rights-cleared physical scan.

[Scoped generation acceptance test](../examples/sdk/scoped-generation/README.md) was run for develop at 0a3cea3c0. The SDK 1.1.26 TypeScript build and four tests passed. Python and JavaScript matched two proposals for each of six selections, applied proposal B in one transaction and restored bytes with Undo. Tests covered 3/4 into 6/8, a held F and preservation of surrounding notes and unselected material. DAW and full-suite testing remain pending. Next, define 5/4 beat grouping and rerun.

[Offline singing integration example](../examples/sdk/offline-singing/README.md) was verified on Windows with Python and Node.js. Both checked consonant anticipation, tempo changes, two-voice PCM placement and pitch changes using probe tones. Singing quality, multilingual pronunciation and real-time processing remain unverified. Delay compensation is next.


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

[All entries](PROGRESS.md) · 3501–3532

<a id="2026-12-18-sdk-1126を正式公開"></a>
## 2026-12-18 Publish SDK 1.1.26

SHA-256 matched for all six assets. The published npm and wheel passed the acceptance ZIP replay with identical WAV after reopen and Undo.

## 2026-12-18 Independent distributions

[Release checklist](../../../releases/APPROVAL.txt) · FEATURES.tsv · Keys 0.24.0 · Windows x64 MSVC · 48000 samples · energy 113.58265251 · 2/2 ZIP.

[HPSS + Portable DSP 2026.12.18-rc.1](../../../releases/receipts/Independent-2026.12.18-rc.1.json) · GitHub Pre-release · 5c1cc1f30 · Windows x64 · C 1/1 · C++ 6/6 · SHA-256 OK · cleanup 1,460 files / 318,184,008 bytes.

## 2026-12-18 Keys 0.24.0

[Instrument DSP](../../../../sdk/instrument-dsp/README.md) · C++17 · sdk-v1.1.25 + 0ccdf7d · codex/keys-024 → develop. Windows x64 MSVC tests passed. All 30 WAVs matched the original. In 18 benchmark cases, some buffers missed deadlines. Other platforms unverified. SDK API and reader diagrams unchanged. Next, separate CPU and elapsed time using `cl /EHsc /std:c++17 /O2 benchmark.cpp && benchmark.exe`.

<a id="2026-12-18-受入zipで復元判定からundoまで検証"></a>
## 2026-12-18 Verify restore assessment through Undo from the acceptance ZIP

The isolated development build replayed fourteen native restore conditions. The same acceptance ZIP verified seven malformed inputs with Python, JavaScript and Package C, preset recovery, reopening and Undo. The original and existing output stayed intact, and the recovered WAV matched.

<a id="2026-12-18-ネイティブ状態の復元を事前判定"></a>
## 2026-12-18 Assess native state restoration before loading

The Python and JavaScript Plugin APIs agreed on fourteen native restore cases including an absent renderer, changed format, ID or version, bypass, missing saved state and a stale archive. The checks retained the original OSTFP and the saved-state identity.

<a id="2026-12-18-配布zipからostfp試験を再現"></a>
## 2026-12-18 Replay OSTFP tests from the distribution ZIP

With the 1.1.26 candidate npm archive and wheel, seven retained-audio diagnostics matched Package C. The restored WAV matched after opening and after Undo. The replay refused an incorrect ZIP hash and a modified project.

<a id="2026-12-18-sdk-1126-配布候補"></a>
## 2026-12-18 SDK 1.1.26 distribution candidate

SDK 1.1.26 aligns retained-audio and opaque binding diagnostics. Distribution and compatibility will be verified against the candidate commit on three operating systems.

<a id="2026-12-18-代替音声一覧の型違いを診断"></a>
## 2026-12-18 Diagnose malformed retained audio lists

On Windows x64, the C ABI, Python and JavaScript agreed on the location of a malformed alternative list or entry. All 31 retained audio cases and the replay of the same WAV after preset recovery passed.

<a id="2026-12-18-保存済み音声の範囲オブジェクトを検証"></a>
## 2026-12-18 Validate retained audio coverage objects

On Windows x64, the C ABI, Python and JavaScript identified the same alternative ID and coverage JSON Pointer when the coverage object was missing or was text. The 28 retained audio controls and the WAV replay after preset recovery passed.

<a id="2026-12-18-保存済み音声の試聴範囲を検証"></a>
## 2026-12-18 Verify retained audio coverage for preview

The Windows x64 C ABI, Python and JavaScript all blocked preview and identified the same alternative coverage when the start Tick was missing or duration was text. The 26 retained audio controls and the replay after withdrawing and restoring the preset passed with byte-identical WAV output.

<a id="2026-12-18-付随文書の素材紐付けを診断"></a>
## 2026-12-18 Diagnose bindings to companion documents

The Windows x64 C ABI, Python and JavaScript rejected four invalid bindings targeting required or optional supplement and metadata documents. The Manifest row, resource ID, and availability of the original and Score overview matched. Existing handling of companions without bindings was also exercised.

<a id="2026-12-18-sdk-1125-正式公開"></a>
## 2026-12-18 SDK 1.1.25 published

Published SDK 1.1.25. Distribution and native acceptance passed on Windows, Ubuntu and macOS. All six files downloaded from the public release matched their recorded byte lengths and SHA-256 digests. The release includes OSTFP acceptance fixtures, expected diagnoses and replay instructions.

<a id="2026-12-18-sdk-1125-配布候補"></a>
## 2026-12-18 SDK 1.1.25 distribution candidate

Prepared the SDK 1.1.25 distribution candidate with OSTFP diagnostics, Notation previews and independent-host CLAP seek evidence. The published specification remains 6.0.0. Distribution and native acceptance are to use the same candidate commit on three platforms.

<a id="2026-12-18-ostfp紐付けの欠落と重複を診断"></a>
## 2026-12-18 Diagnose missing and repeated OSTFP bindings

The Windows x64 C ABI, Python and JavaScript distinguished undeclared asset IDs, absent target documents and repeated resource bindings. All three agreed on the Manifest row, resource ID and rejection reason and retained access to the archive and Score overview. The existing strict C ABI rejected all three without writing output.

<a id="2026-12-18-ostfp素材種別の診断"></a>
## 2026-12-18 OSTFP resource kind diagnostics

On Windows x64, the C ABI, Python and JavaScript agreed on the Manifest binding location, resource ID and rejection reason when a DSP resource was assigned the Expression resource kind. The old DLL missed the mismatch. The archive and Score overview remained available and affected operations were blocked. Existing external asset reassessment and retained audio preview also passed.

<a id="2026-12-18-歌声合成の内部プレビュー"></a>
## 2026-12-18 Internal singing synthesis preview

Based on develop at e5995aea7, added the [Python singing synthesis example](../examples/sdk/singing/README.md) . On Windows, check.py and preview.py verified three OSTF 6.0.0 voices at 24 kHz and 16 bit, each five seconds long. Both timbres yielded an estimated 292.68 Hz for the opening solo D4. Listening and external editor import remain unverified. Next is explicit consonant anticipation. The specification and public APIs are unchanged.

<a id="2026-12-18--保存した音声の再読込"></a>
## 2026-12-18 — Reopening saved audio

C ABI 1, Python and JavaScript returned the same code, resource ID and binding location for three local binding cases with a mismatched hash, media type or byte length. Exact source retention and the verified Score overview stayed available. Edition reading, editing, preview and rendering were blocked.

The native-reader matrix now requires relocated recovery and the three-language opening report to identify the same archive and verified external files. It checks that a binding for one document does not affect another document with the same resource ID. Earlier release evidence still verifies with its existing criteria. The four API indexes reported stale by the Ubuntu documentation job were regenerated.

The relocated Package C replay now compares remaining local binding findings with the scripting fixture after external recovery. On Windows x64, five cases, two input controls, two buffer-overlap controls and local-file rechecks passed.

Package C now diagnoses missing local bindings for Core, Portable DSP and Musical Expression resources. The shared ID fixture returned three findings with no bindings, and two for Core and Expression after adding only the DSP binding. C ABI 1, Python and JavaScript agreed. The previous DLL failed this new acceptance check.

Package C opening now reports an unbound Production asset after verifying the external preset and audio. For one OSTFP, Windows x64 C ABI 1, Python and JavaScript agreed on the diagnostic code, member path and asset ID. Original identity and verified external identities remained available. Reopen and Undo checks passed.

Targeted wait sampling used the audio thread identified in a rehearsal in the same Transit process. The 59 queries took at least 28.9852 ms each, against a longest measured callback of 0.2952 ms. None fit the callback windows. Post-seek PCM matched the reference. Windows denied access to the finer-grained WPR profile in this environment.

The live-seek verifier accepts an independent Windows wait observation. Post-seek PCM matched the reference in the Null Audio run. None of the 35 samples fit inside a selected callback on its thread. The report exposes coverage and reasons for unassigned samples; scheduler waits remain unverified.

Calibrated counters measured a second live seek in both hosts. Neither boundary callback recorded tracked allocations, frees or I/O counter increments. Transit recorded one host-process other-I/O increment in a later callback. Both processors matched the reference, and QPC measured time between the calls. Wait causes and device output remain unverified.

A second Windows x64 host sought to zero during playback and reproduced all 48,000 frames byte for byte with the same recovered preset. The Null Audio session placed the media at frame 4096. Host status and the plug-in project clock were recorded separately. No explicit reset was observed.

A Windows x64 WASAPI host sought to zero during playback. Its 28,800 frames before the seek and 48,000 frames after it matched the reference PCM byte for byte. The trace recorded no explicit processor reset. This capture did not measure allocation, blocking or device output. The verifier and guide distinguish a live seek from a stop and restart.

The Windows x64 CLAP reference host verified an explicit reset after loading the recovered preset. Without a reset, detector history changed the first block. After resetting, all 48,000 PCM frames and the saved preset matched byte for byte with 256- and 509-frame blocks. Live seeking in a DAW and this test on Linux and macOS remain unverified.

Published SDK 1.1.24. Distribution checks passed on Windows, Ubuntu and macOS. All six GitHub Releases downloads matched the verified digests and byte lengths.

A second host using WASAPI matched all 48000 reference frames after restarting. The verifier also accepts a fixture placed at project frame zero.

An independent host using the recovered preset stopped during playback and restarted from frame zero. All 48000 stereo frames matched the reference after restart. The trace recorded no CLAP reset call. The checker rejected an incorrect start, a missing restart, changed PCM and a missed deadline.

The reference command verifies the capture archive using its independently reviewed digest. All four initial and reopened captures matched the reference. It rejected a changed WAV, a duplicate member, an incorrect start frame and a preset missing from the OSTFP declaration.

On Windows x64, REAPER 7.86 with WASAPI and Transit 0.7.6 with Null Audio used the same repacked OSTFP and verified CLAP preset. All 48000 stereo Float32 frames at 48 kHz matched the reference bytes on initial playback and after reopening in a new process. Each REAPER run covered 334 callbacks of 144 frames. Each Transit run covered 94 callbacks of 512 frames. No callback exceeded its block duration. Transit host-process counters recorded one other I/O event initially and twelve after reopening. Blocking and Transit's physical output were outside the measurement.

Prepared the SDK 1.1.24 distribution candidate. The baseline commit passed a local TypeScript build and 26 Notation tests per SDK. Three-platform distribution verification and publication for the candidate commit are pending.

The repacked OSTFP passed a fresh SHA-256 check and the required CLAP preset was restored. The offline 256- and 509-frame runs matched 48000 reference PCM frames at 48 kHz. REAPER 7.86 matched those frames in 334 callbacks in each of the initial and fresh-process reopen runs. The host used 144-frame callbacks, with no deadline overruns. Host I/O was observed during the initial run. Blocking was outside the measurement.

The saved Transit session and its media were relocated and reopened with the original WAV temporarily withheld. All 36000 Float32 frames at 48 kHz matched the earlier output. The reference rejects a missing saved WAV or a changed sample. All 32 regression tests passed. Five old verification or Rust files were copied to E and hash-verified, increasing free space on C by 89,710,592 bytes.

In Transit 0.7.6 on Windows x64, the same DAWproject opened directly. Move and Undo restored frames 12000 through 23999. The first and fresh-process reopened Float32 mixes matched across all 36000 frames. The maximum per-channel error against the expected mix with the host pan law was 2.5e-8.

External audio from the rebuilt OSTFP was exported as DAWproject, saved in REAPER 7.86 and reopened in a fresh process. Both exports matched all 36,000 mono PCM16 frames at 48 kHz, including the audio from frame 12,000 to 24,000 and silence on either side. All 31 reference tests passed.

The reference saver now combines Package C with scripting validation. For an OSTFP requiring external audio and a preset, Python and Package C agreed on the new ZIP hash and both assets. Retrying without audio kept the previous save intact. Six old Rust libraries were copied and hash-verified on E, increasing free space on C by 49,319,936 bytes.

The new reference saver verifies an external preset and rebuilds the OSTFP. Using SDK 1.1.23, Python saved ten members matching the original bytes and JavaScript returned the same opening assessment with the new hash. The checks refused the old hash, missing or wrong assets and an occupied destination. Removing four obsolete Rust intermediates totaling 69,233,450 bytes increased free space on C by 51,748,864 bytes.

Development resumed from SDK 1.1.23. The web receiver checks the PCM report, original OSTFP, sample rate and clip placement before starting the browser. All 30 tests and the 44.1 kHz and 48 kHz Edge comparisons passed with the isolated public Python wheel.

<a id="2026-12-17--外部プリセットの復旧再検査"></a>
## 2026-12-17 — External preset recovery and replay

> SDK 1.1.23 was published. Distribution and native acceptance passed on Windows, Ubuntu and macOS, and the sizes and SHA-256 digests of all ten public downloads matched. Automatic development pauses after publication verification, as requested. [Official release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.23) · [Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50043687368) · [Publication receipt](../../../releases/receipts/SDK-1.1.23.json)

Removed 656 obsolete Rust incremental compiler cache files from native-media-check and overview-proof to free space on the C drive. The removed files totaled 98,404,036 bytes. Linked binaries and verification records were retained.

Separate Edge processes reopened the saved DAWproject from two paths and produced byte-identical WAV files. All 88,200 mono PCM16 frames matched the reviewed window at 44.1 kHz. All 29 reference tests passed.

The receiving-host PCM comparator accepts the window report SHA-256. It refuses a replaced report before opening audio even when both the embedded PCM and its digest are replaced. The same report matched the retained 48 kHz independent DAW render and 44.1 kHz web receiver output.

SDK 1.1.23の配布候補に外部素材の復旧、譜面編集、CLAPサイドチェイン再生の検証を収録する。規格は6.0.0のまま、SDK 1.0の安定9操作と既存ABIを互換性の検査対象にする。

Regenerated the JavaScript and TypeScript archive API references after distribution CI caught outdated links. The OSTFP handoff sample line links were corrected in all four languages. Nine generated debug symbol files were copied to drive E and their SHA-256 digests verified before the redundant copies were removed from C, freeing 76,001,280 bytes.

The Ubuntu distribution job passed the two-asset local recovery replay. The subsequent preview handoff test expected the older diagnostic shape, so it was updated to compare the new field with the initial assessment without local inputs. Distribution verification now requires all three runners to agree on archive and asset identities and on operation decisions.

The packaged Package C acceptance can now verify a required audio file and preset after relocating them. It was replayed on Windows outside the source tree. Archive and Score identities stayed the same and operations that depend on the assets moved from blocked to requiring their own checks. Distribution CI now includes the same replay.

The Package C reference host now returns the archive identity, Score overview and operation decisions when a local recovery file cannot be read. Windows C, Python and JavaScript agreed for a missing first or second file and an oversized file. A changed archive hash refused recovery before opening any supplied inputs.

When a supplied file was missing or over the limit, the Python and JavaScript reference hosts returned the asset ID and input position alongside the archive identity and operation decisions. With published SDK 1.1.22, they preserved the Score overview and resumed reading the same OSTFP after receiving the correct file.

The sidechain verifier now accepts raw Windows kernel events from the same recording. It checks the process, QPC frequency and recording interval, then selects callback and positive-control threads automatically. Local WPR refused to start collection with access denied (0x80070005). Test data exercised raw conversion. Native collection from sustained playback in the independent host remains unverified.

The sidechain playback example can correlate Windows kernel waits and file reads with the callback intervals verified against PCM. It excludes events outside the selected callbacks and rejects lost events, missing thread coverage and marker-only data. Kernel recording of sustained playback in the independent host remains unverified.

Matched independent Windows wait observations to eight seconds of sidechain playback. The wait control succeeded, but none of the 185 samples could be attributed to the callback thread inside a callback. The result leaves callback waiting unqualified. The complete playing window remained verifiable when the PCM limit was reached after stop. A partial playing capture and samples from another process were refused.

An independent DAW at 48 kHz reproduced all eight threshold changes and 384,000 stereo frames during eight seconds of playback after reopening in a separate process. All 750 callbacks per run were within their block periods. The callback thread recorded zero Debug CRT allocations and frees, while process-wide counters recorded 19 and 45 other I/O operations. Per-thread I/O and waits were not measured.

The retained 96 kHz host comparison combines five callback recordings and four Float32 mixdowns in a ZIP. Replay from another directory checked event positions and PCM without loading the original hosts or plug-in. It rejected a digest mismatch, an extra member, and changes to the PCM and measurement receipt.

A second DAW accepted the 96 kHz fixture and dBFS threshold values and preserved both when the saved session was reopened in another process. Its 1024-frame offline callbacks and the other host's 144-frame callbacks delivered the change at frame 21120 and matched all 14,400 frames in the compared window. Silent-device realtime playback in the second DAW reproduced the same PCM in 512-frame callbacks.

The same threshold and release exercise ran in an independent DAW's 44.1 and 96 kHz offline renders. At each rate the event at 220 ms and callback PCM matched after reopening the saved session in another process. The Float32 WAV window from each render matched the callback. Device playback remained at 48 kHz and its trace was refused as evidence for a different rate.

An independent DAW at 48 kHz delivered the threshold step at frame 10560, offset 48 inside a 144-frame callback. Reopening the saved project in another process reproduced the event position and all 7200 PCM frames. The detector fell silent at frame 11040 and the maximum error against the analytic envelope was about 1.49e-8. The checker refused a one-frame event delay and altered PCM separately.

The Windows x64 CLAP reference host verified the threshold change at 20 ms and detector release at 30 ms at 44.1, 48 and 96 kHz. One callback and uneven callbacks matched byte for byte at each rate, with a maximum error of about 1.42e-8 against the analytic envelope. A separate Debug run detected its positive controls and observed no CRT allocations, frees or synchronous I/O in 512 callbacks per rate.

The published SDK 1.1.22 Windows x64 C ABI verified sidechain compression at 44.1, 48 and 96 kHz. The 10 ms attack and 20 ms release were expressed in frames for each rate. In the split run the curve change at 20 ms was at block offset zero. At each rate PCM matched byte for byte across partitions and all frames met the analytic envelope tolerance.

An offline Web Audio run on Windows x64 converted the same source to 44.1 kHz, rounded the clip end down to get [11025,38587), and had no tail. Its boundaries and all 88,200 PCM frames were checked separately from the DAW's rounded-up clip and 41-frame tail.

Checked a 44.1 kHz receiving export. The 48 kHz range [12000,42000) mapped to [11025,38588) with end rounding up. Without a declared tail, the comparison refused frame 38588. Supplying a separately rendered 41-frame tail matched the full 88,200-frame PCM output.

Loaded the retained WAV in an independent receiving host and compared its 96,000-frame, 48 kHz render byte for byte with the JavaScript checkpoint window. Changing one sample in the silent region reported the absolute mismatching frame.

Switched the Python playback reader to read-only SQLite. Compared Python and JavaScript diagnostics for a missing path, unrelated SQLite, non-SQLite data, a missing playback row and invalid UTF-8. No files were created and source bytes stayed identical.

The JavaScript reference reader now returns PCM16 for an absolute frame window from saved playback. It matched Python byte for byte at clip boundaries, in silent windows and for zero frames before and after Undo.

SDK 1.1.22 was published. The ten public downloads match the verified release candidate. [Official release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.22) · [Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50003029927) · [Publication receipt](../../../releases/receipts/SDK-1.1.22.json) · [External asset acceptance evidence](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.22/OSTFP-external-asset-acceptance.json) · [Offline preset recovery fixtures](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.22/OSTFP-offline-preset-acceptance.zip) · [Cross-host native recall fixture](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.22/OSTFP-cross-host-native-recall.zip)

Python and JavaScript matched the sample rate, frame count and SHA-256 of the saved PCM16. Both rejected a frame range made one frame longer with a recomputed route digest, preserving SQLite and WAV bytes.

Prepared the SDK 1.1.22 distribution candidate with OSTF 6.0.0. Distribution artifacts will be verified after the candidate commit passes checks on all three platforms.

Verified that the JavaScript reference reader identifies a repacked OSTFP with the same checkpoint revision, assets and WAV by checking the original checkpoint SHA-256. Refusal occurred before opening external files, and both saved checkpoints and the WAV were preserved.

Compared five two-asset OSTFP recovery cases in C ABI, Python and JavaScript. Partial recovery preserved the original bytes and kept preview and offline render blocked. Full recovery moved both operations to their separate checks.

The Windows and Linux distribution jobs found a stale declaration line in the TypeScript public API index. Regenerated the index and updated the declaration link in all four languages.

Compared C ABI 1 opening diagnostics with the reopened Python playback checkpoint before and after Undo using the same OSTFP and preset. Required-asset failures and the preview decision after recovery agreed. The saved WAV was preserved.

Rechecked a Python playback checkpoint in JavaScript over read-only SQLite. Compared the correct, missing and mismatched preset, stale revision, and reopening after Undo. Verification preserved the SQLite and saved WAV bytes.

Removed four regenerable CLAP test debug symbol files and reclaimed 36,986,880 bytes on the C drive. Ran the checks on the E drive.

The SQLite playback checkpoint now saves external asset identities verified at opening. The same assets were rechecked after reopen and Undo. Missing or mismatched inputs left the selection, PCM and project revision intact.

JavaScript rechecks the captured OSTFP and supplied assets in the SDK before writing retained audio or native state reviewed in Python. Missing or mismatched required presets report their Manifest locations. The approved delivery assessment and successful WAV bytes remained identical.

C, Python and JavaScript now report the ID, Manifest location, digest and byte length of verified external assets. Windows tests compared missing, incorrect and recovered presets, stale source and damage for the same OSTFP. Operation checks still apply after recovery.

Added a DAW-independent acceptance test to distribution CI. It distinguishes missing and incorrect required presets, checks recovery with correct bytes, refuses a moved clip, and verifies the new binding and PCM after Undo.

Imported the same WAV extracted from DAWproject into REAPER 7.86, saved the moved and undone states, and reopened both in separate processes. The moved save was refused. After Undo all 96,000 mono PCM frames at 48 kHz matched the initial export. The receiver now also checks the imported WAV SHA-256.

The receiver refused a Transit save after the clip moved from frame 12,000 to 24,000. Replacing only the declared placement still failed on the mixdown at frame 12,005. After Undo and resave, all 96,000 stereo frames matched at 48 kHz and the binding was verified in a separate process.

Added an empty MIDI track in Transit 0.7.6, saved as a new project, and reopened it in a separate process. The new track persisted, and all 96,000 stereo PCM frames at 48 kHz and the clip placement matched. A new binding required the previous save and its binding. A mismatched parent was refused.

The receiver writes a replacement binding only after rechecking both native saves and the previous binding. Verified the transfer using two archived DAW captures and refused a binding from another save or a different source archive.

The DAWproject receiver saves the link between the original OSTFP and the native project in a separate file for verification in a new process. Saving without reviewed source, replacing an existing record, and reusing it with a different DAW save were refused.

The DAWproject handoff record now identifies the original OSTFP score, production document, DSP, input, settings and retained WAV. Rechecked two saved DAW captures on Windows, preserving PCM and project bytes and rejecting a DSP mismatch.

The OSTFP preview and delivery examples now share save-failure diagnostics. On Windows an explicitly selected Python can publish to exFAT without replacing a file. Tested the NTFS link path and exFAT publication, refusals and a competing save.

The reference host now saves the original OSTFP and approved media, DSP and settings identities with the retained playback selection. Reopening rejects a different archive with the same PCM. Existing checkpoints were verified to remain playable.

The OSTF Tools reference batch host refuses Apply, Undo and reload before writing if device state bytes are unavailable. It checks every captured device again after Undo or rollback to detect incomplete restoration.

The verifier now compares DAW callback JSON and PCM directly with the reviewed OSTFP. Insertion PCM matched across three 48 kHz playbacks from two hosts. Modified PCM and a recording from an earlier run were rejected. Authored events exercised automatic QPC bounds.

The shared recorder passed the Windows control on GitHub Actions. A live DAW capture recorded 211 callbacks and both QPC controls at 48 kHz and 256 frames. The insertion PCM matched the previous verification. Kernel events from that DAW run remain unavailable. [Windows kernel callback evidence](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49971580154)

Bound Windows kernel attribution to the pinned native gain playback report and original OSTFP. Four retained 48 kHz playback captures from two independent DAWs shared the same verified insertion PCM. Authored event trials distinguished callback waits from background reads and rejected stale reports, incomplete coverage and foreign thread ownership.

The hosted Windows control passed with 5,913 native kernel facts and zero recorded loss. The callback and another thread reported separate waits and reads. The retained JSON replays against the shared verifier. Real DAW callback attribution remains to be tested.

Added a Windows acceptance job to compare independently captured kernel waits and reads with their controls and the callback window. Hosted verification is pending.

Added a native raw Windows ETL decoder and bounded thread selection before callback attribution. An MSVC build decoded 1,342 thread lifecycle facts from a public QPC ETL, the partial trace was rejected, and 37 Python checks passed. Windows denied live system capture in this account.

SDK 1.1.21 was published. The ten public downloads match the verified release candidate. [Official release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.21) · [Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49956295107) · [Publication receipt](../../../releases/receipts/SDK-1.1.21.json) · [External asset acceptance evidence](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.21/OSTFP-external-asset-acceptance.json) · [Offline preset recovery fixtures](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.21/OSTFP-offline-preset-acceptance.zip) · [Cross-host native recall fixture](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.21/OSTFP-cross-host-native-recall.zip)

Prepared SDK 1.1.21 with independent two-host recall and offline PCM comparison after required preset recovery, Windows wait diagnostics, and standalone Portable DSP effects. Distribution CI checks the exact candidate on three platforms against SDK 1.1.20.

A second independent DAW saved and reopened the same edited OSTFP with its required preset restored at 48 kHz. All 30,000 gain values and the post-automation state matched. Each host produced byte-identical PCM before and after reopening. The PCM24 and Float32 outputs differed by at most one PCM24 code across all 42,128 frames. The checker refused the same host reused as its peer and changes to the preset, gain or waveform.

An independent DAW rendered the edited OSTFP's recovered native route at 48 kHz offline. Its initial state matched the approved bytes. The 30,000 gain values, post-automation state and stereo PCM24 matched after reopening in a fresh process. Both renders were within one PCM24 code of the reference. Replay refused the old retained WAV, wrong preset, altered states and altered PCM. The older evidence replay also passed.

The OSTFP receiving example now assesses native-state preparation and retained WAV comparison independently. After required preset recovery, it prepares native state with the updated gain plan and refuses the old retained WAV. All 47 regression cases passed across runs, with JavaScript publishing on NTFS and native restoration using a rebuilt CLAP reference host. State loading and playback in an independent DAW remain to be checked.

Added a converter from decoded Windows kernel events to callback trace intervals. Reads belong to the initiating thread, and waits end when the thread becomes ready. Replay refuses losses, unmatched events, reused IDs and incomplete callback coverage. All 35 regression tests passed. Capturing and decoding kernel ETL from a live DAW remains unverified.

The Windows control process recorded wait and file-read ETW events and correlated raw QPC timestamps. Replay matched one wait and one read in the callback plus one concurrent read on another thread. No events or buffers were lost. The warning-as-error MSVC build and all 32 regression tests passed. Kernel-event verification in a live DAW remains open.

The independent Windows observer can now target a single thread. The warning-clean MSVC build detected a controlled wait, preserved process-wide sampling and refused foreign or exited threads. All 30 regression tests passed. In the retained live-host captures, queries on the callback thread took 41.2 ms on initial playback and 38.4 ms on reopen. The longest callbacks were 133.1 µs and 155.2 µs, respectively. The next check will evaluate event-based measurements for short callbacks.

The independent Windows wait report now explains why a query could not be associated with a callback. Of 44 queries for 89 callbacks in the retained fixture, 43 targeted other threads and one fell outside playback. All 29 clock and wait-observation regression tests passed. The next live run will focus the independent sampler on the thread handling the host callbacks.

SDK 1.1.20 was published. The nine public downloads match the verified release candidate. [Official release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.20) · [Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49936672818) · [Publication receipt](../../../releases/receipts/SDK-1.1.20.json) · [External asset acceptance evidence](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.20/OSTFP-external-asset-acceptance.json) · [Offline preset recovery fixtures](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.20/OSTFP-offline-preset-acceptance.zip)

The first SDK 1.1.20 candidate run rejected the retained 1.1.19 sidechain tests because the recorder versions differed. Replay now preserves the recorded version and verifies the archive, preset, media and PCM for compatible receipts. The published CLAP and VST3 fixtures passed with an isolated 1.1.20 wheel.

Prepared SDK 1.1.20. Both local packages reported the candidate version when loaded in isolation. Seven receiver regressions passed with the installed wheel. Native AU recovery also passed on macOS. Publication requires the distribution and compatibility results from the candidate commit on all three operating systems.

Added acceptance tests for required external AU presets. Five reference inputs were reconstructed on Windows from a retained macOS capture. Missing or mismatched presets reported the asset ID and Manifest location. After authorization the computed PCM matched at 44.1 and 48 kHz, and replay without authorization was refused. Native AU state readback and PCM will be checked on macOS CI. CLAP recovery passed on three operating systems, as did the API checks after the reference fix.

In [distribution CI 49929734176](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49929734176), Linux, macOS and Windows reference hosts all restored the preset and rendered the same OSTFP generated on Linux. The run retained the source and all three reports. [Run 49931019004](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49931019004) includes the Python API reference correction. Removed 76,506,647 bytes of temporary API index archives and copies from drive E.

The Linux recovery test passed in the three-platform distribution workflow. The distribution gate stopped because an existing Python API example anchor pointed to the wrong line. Regenerating the reference changed that link alone and the generator check passed.

Added cross-platform replay of an OSTFP with a required CLAP preset. Windows x64 with SDK 1.1.19 rejected missing and mismatched presets and a stale archive pin. The authorized preset produced 48,000 frames matching the reference bytes at block sizes of 256 and 509 without changing the archive. CI transfers the Linux-generated OSTFP to macOS and Windows for verification.

The CLAP recovery verifier now distinguishes events on the audio callback thread from concurrent events on another thread of the same host and from other processes. Sixteen regression tests passed. The process-filtered Windows file trace returned access denied (5) when enabling the provider. Its private session was stopped and its 65,536-byte temporary ETL was removed from drive E. Calibrated event capture still requires a Windows worker with access to the provider.

A separate Windows wait-chain sampler ran during restored CLAP playback over WASAPI. PCM and mutex controls passed before and after reopening. None of the 48 or 50 queries matched one of the 101 selected callbacks by both thread and complete time interval. Replay can now associate event or wait samples with the PCM comparison window. Next comes calibrated scheduler and file I/O capture.

On a second Windows x64 host, the callback and WASAPI process output matched all 48,000 reference frames before and after reopening. The maximum digital endpoint error was 1.93 × 10⁻⁹ at the observed volume. The verifier records both QPC anchors and rejected four altered inputs, including a modified channel. Next, use independent wait evidence to check I/O against the callback intervals.

After restoring a required CLAP preset with SDK 1.1.19, the Windows x64 WASAPI host matched 48,000 consecutive reference frames at 48 kHz. The longest of 334 calls was 305.1 µs, within the 3 ms block duration. Calibrated Debug CRT counters showed no allocations or frees. Host-wide counters recorded one write and one other I/O operation, with attribution and blocking still unresolved. The four reader editions include commands and a second host is the next check.

<a id="外部プリセットの復旧をvst3の参照ホストと独立dawで確認"></a>
## Verify external preset recovery in a VST3 reference host and independent DAW

The Windows x64 VST3 reference host restored the saved state in two processes with a stereo program and a mono detector. The auxiliary bus and 2,400 PCM frames matched. The independent DAW used a mono program and detector. Active, detached, Undo and fresh-process reopen matched with audio on the left and silence on the right. Both captures have separate acceptance fixtures that require local preset reauthorization. Eighteen Windows sidechain tests passed.

<a id="独立dawで外部プリセットを復旧しサイドチェーンを再読込"></a>
## Restore an external preset and reopen a sidechain in an independent DAW

An independent Windows x64 DAW restored a non-default preset and tested the connected route, detachment, Undo and reopen in a new process. All 2,400 stereo PCM frames at 48 kHz matched their references in each phase. The WAV container hashes differed. The ZIP uses portable paths. Replay from a separate directory refused the preset without authorization and matched the captures after authorization.

<a id="外部ホストのサイドチェーン受け渡し記録からプリセットを再照合"></a>
## Reverify the preset from an external host's sidechain preparation receipt

The external host preparation receipt records the preset and device identities. Replay requires explicit local file authorization again. Twenty-three Windows tests passed. Reference PCM derived from the staging CLI matched all four frames measured earlier in the actual CLAP host. Missing authorization, another ID, changed bytes and tampering with the receipt or saved state were refused. No new capture was taken in an independent DAW.

<a id="外部プリセットを照合して保存済みサイドチェーンを試聴"></a>
## Audition a saved sidechain after checking an external preset

The reference host checks the OSTFP identity first and compares the selected local preset with the bound device state. Seven regression tests passed on Windows. The actual CLAP host refused an audition with the preset missing. After recovery, the state and four frames of stereo PCM matched at block sizes 1 and 3. A stale archive pin stopped before the preset was read, and both files kept their original bytes. The adoption guide was updated in four languages.

<a id="clap参照ホストでリージョン選択の失敗位置を報告"></a>
## CLAP reference host locates a failed region selection

A region ID that does not match saved audio now identifies the Production member and the requested ID. A missing Production document points to the Manifest document list. The receiver preserves the reviewed OSTFP and stops before loading a device. Three tests with installed SDK 1.1.19 on Windows passed: the missing-region diagnostic, external preset recovery, and actual CLAP ordering and processing. A witness with a moved Production member confirmed its path. The adoption guide was updated in four languages. This change is separate from the pinned release candidate.

<a id="sdk-1119の公開候補を準備"></a>
## Prepare the SDK 1.1.19 release candidate

SDK 1.1.19 was published. The eight public downloads match the verified release candidate. [Official release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.19) · [Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49907170452) · [Publication receipt](../../../releases/receipts/SDK-1.1.19.json) · [External asset acceptance evidence](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.19/OSTFP-external-asset-acceptance.json)

The SDK 1.1.19 candidate includes saved-state and retained-audio delivery, saved CLAP order, external preset recovery and reduced compressor work on quiet signals. Publication requires compatibility against SDK 1.0.0 and the published SDK 1.1.18, and distribution evidence from the candidate commit on all three platforms.

<a id="サイドチェイン圧縮器の極小信号域の計算を削減"></a>
## Reduce repeated gain calculations for very quiet sidechain inputs

Reused a block-local compressor gain below the existing detector floor and recomputed it after curve events. Windows x64 exercised 16 CTest cases and the Python and WAV C ABI tests. An 8,191-frame stereo fixture at 44.1 kHz produced byte-identical PCM in the old and new CLAP, Python, JavaScript and C ABI. Reference-host subnormal-input median times moved from 13.9 to 6.2 µs at 48 kHz/256 frames, and from 3.6–3.7 to 1.6 µs at 44.1 kHz/64 frames. Both layouts still had blocks that exceeded their period. The local independent CLAP validator passed 32 cases including the prior warning case.

<a id="外部プリセットを補って複数デバイスの処理可否を再判定"></a>
## Recheck a multi-device chain after supplying an external preset

The receiver rejected a missing required preset, a hash mismatch and a match against another instance using the same OSTFP. Providing the correct file matched the target device's saved state. The Windows x64 CLAP reference host matched 30,000 stereo frames at 48 kHz against a previous independent DAW capture in saved order. The archive added a preset declaration and the previous capture was reused.

<a id="同種のclapを複数並べたときの保存順と状態を照合"></a>
## Check saved state and order for repeated CLAP effects

On Windows x64, two active CLAP gain slots restored distinct saved states and processed the input in order while skipping a bypassed slot. An independent DAW in the saved active order matched the reference stereo PCM for 30,000 frames at 48 kHz. The reversed export first differed in the left channel at frame 12,002. The acceptance test also confirmed that refusing the second state identifies its saved device and state location and does not report a completed PCM result.

<a id="独立dawで保存再オープンしたゲイン処理を照合"></a>
## Verify native gain after saving and reopening in an independent DAW

An independent DAW on Windows x64 used the same OSTFP state and WAV crop starting at input frame 11. Its initial 48 kHz export and the export after restarting and reopening its saved project both matched the reference stereo PCM from frame 12,000 through frame 41,999, with silence outside the region across 42,128 frames. A negative test inserted a right-channel sample just before the start and verified its reported location.

<a id="状態復元とネイティブのオフライン信号処理を個別に確認"></a>
## Check native state restoration and offline signal processing separately

Rebuilt the Windows x64 CLAP reference host and processed 30,000 frames at 48 kHz starting at input frame 11 of the reviewed WAV, using blocks of 127 and 256 frames. Both output channels matched the saved gain reference. The linear-automation example restored state and reported offline comparison outside its scope. The test also confirmed retained WAV delivery after state refusal. Regenerated the Python API reference locations rejected as stale in the previous CI.

<a id="実clapの状態復元結果で代替音声を選択"></a>
## Use a real CLAP restore result to select retained audio

Built Portable DSP and the CLAP reference host on Windows x64. The gain effect accepted one state and rejected another. Only rejection produced a new observation, and delivery confirmed the reviewed WAV while preserving the OSTFP. Failure to launch created no observation, and an existing observation was preserved. The test covers state restoration.

<a id="検出はできても復元できないエフェクトの代替音声"></a>
## Use retained audio when a discovered effect cannot be restored

Three Windows tests covered preparing a retained WAV in Python from a host's state-restoration failure record and confirming the same approval digest and WAV bytes in JavaScript. An obsolete failure record blocked both routes. JavaScript also refused to create output when the record changed after approval. The fixture supplied the host failure record. Loading a real plug-in was outside this test.

<a id="必須プリセット復旧後に代替音声とネイティブ状態を個別に判定"></a>
## Compare retained audio and native-state delivery after recovering a required preset

Added independent route assessment to the receiving example. Three Windows tests verified refusal of both routes without the required preset, retained WAV delivery after recovery, native-state readiness with a matching inventory and mapping, and isolation of a missing native automation map. The approved fallback digest supported a subsequent delivery without changing the OSTFP or previous inputs.
