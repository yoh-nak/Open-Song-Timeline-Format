<a id="sdk-coverage-plan--sdk対応範囲計画"></a>
# SDK 操作支持范围

[![English](../../../images/nav/lang-en.svg)](../../en/docs/SDK_COVERAGE_PLAN.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/SDK_COVERAGE_PLAN.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/SDK_COVERAGE_PLAN.md) [![简体中文](../../../images/nav/lang-zh.svg)](SDK_COVERAGE_PLAN.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../SDK_COVERAGE_PLAN.md)


[SDK 1.1.28](releases/SDK-1.1.28.md) · OSTF 6.0.0

> 测量记录保留原文。各条目链接提供相应语言的操作步骤与测试条件。

2026-12-23 - 9ad56aae4 - [Pitch batch history](../../../../tools/audio_editing.md#pitch-history) - Windows x64 Python and Node preview, 4 exact undo and redo pairs after relocation. Direct version selection matched undo on all four. [Natural breaks](../../../../tools/audio_editing.md#natural-breaks) preserved across four voiced edits in two recordings. [Selective restore](../../../../tools/audio_editing.md#restore-span) matched four donor spans and current exteriors, with undo and redo. A separate nonconstant curve matched on m2. [Direct Node history replay](../../../../tools/audio_editing.md#node-history) reproduced current and initial shaped versions on m2 and f1 (4 exact WAVs and receipts). [Native handoff](../../../../tools/audio_editing.md#native-handoff) matched all four via Node 24.19.0 with fresh Windows x64 Clang and MSVC pitch_pcm builds. [Native history preview](../../../../tools/audio_editing.md#native-history-preview) verified undo, redo and selection for both takes per build. [Native donor checks](../../../../tools/audio_editing.md#native-donors) matched mixed restores and comparison previews, including rejection of a second invalid donor. [Adjacent restore](../../../../tools/audio_editing.md#adjacent-restore) matched 4 takes on each route with mixed and shared donors. [Adjacent edits](../../../../tools/audio_editing.md#adjacent-edit) matched all 36 independently specified curve renders. [Pitch motion](../../../../tools/audio_editing.md#pitch-motion) measured 32 moving vowel windows across 8 spans. Maximum shift error 2.373 cents. tools/pitch_motion.py --opposite pitch-motion-pair/1 on Windows x64 Python 3.12.14 Node 24.19.0. Four VocalSet vowels, 32 matched windows at +/-200 cents. Max errors up/down 2.373/1.904 cents, largest paired magnitude gap 1.459 cents. Clang/MSVC reports identical on f1. tools/test_pitch_edges.py on Windows x64 Python 3.12.14 Node 24.19.0. Two 88200-frame VocalSet clips at +/-200 cents, 35 paired windows, max shift/step errors 2.732/3.635 cents. Exact m2 declared break (51888 frames), f1 undetected break (35880 frames) and at least 60 unchanged frames per voiced edge. tools/pitch_motion.py transitionSteps with tools/test_pitch_edges.py, Windows x64 Python 3.12.14 Node 24.19.0. Two clips at +/-200 cents, 16 joins. Max absolute join delta 50 PCM16 counts. Max same-frame step magnitude increase 1956 over 1103-step windows. Clang and MSVC workers matched all four Node reports each. No click audibility inference. tools/pitch_phrase_listen.py prepare --transitions and tools/test_pitch_phrase_listen.py on Windows x64 Python 3.12.14 Node 24.19.0. Four measured peaks, eight clips. Two simulated sessions (16 comparisons and 8 controls total), mixed studies rejected. Edge 159.0.4402.78 completed 24 muted plays and saved 12 simulated answers. No listener results. Windows x64 Python 3.12.14 Node 24.19.0. tools/test_pitch_phrase_listen.py checked repeatsByControl with 64 simulated combinations per study. tools/pitch_transition_study.py selected a 44-frame fade at 7/16 joins in memory, max absolute join delta 50 to 1, max increase over the fixed window unchanged at 1956 PCM16 counts. No renderer change or listener evidence. tools/pitch_phrase_listen.py prepare --fades, tools/pitch_transition_study.py and tools/test_pitch_phrase_listen.py on Windows x64 Python 3.12.14 Node 24.19.0. Seven same-shift pairs from two VocalSet takes, differences confined to 44 frames each. Edge 159.0.4402.78 completed 42 muted plays and saved 21 simulated answers. No human evaluation or default DSP change. tools/pitch_edge_worker.c --transition and tools/test_pitch_native_transition.py on Windows x64 Python 3.12.14 Node 24.19.0. Clang 23.1.6 and MSVC 19.44.35230 each matched the Python decisions at 16 joins (7 fades), all four candidate WAVs and 32 rounding cases. Private 44.1 kHz experiment only, no public ABI or listener results. tools/test_pitch_native_adjacent.py and tools/test_pitch_motion.py on Windows x64 Python 3.12.14 Node 24.19.0. Clang 23.1.6 and MSVC 19.44.35230 matched 8 adjacent candidates from 4 VocalSet vowels. 8/16 sides selected, maximum absolute transition delta 86 to 3 PCM16 counts. Unchanged pitch windows and exterior. No listening evidence or SDK renderer change. tools/pitch_phrase_listen.py prepare --adjacent and tools/test_pitch_phrase_listen.py on Windows x64 Python 3.12.14 Node 24.19.0. Clang 23.1.6 and MSVC 19.44.35230 matched 12 excerpts from 6 changed adjacent edits. Edge 159.0.4402.78 completed 36 muted plays and saved 18 simulated answers. No listener judgments or default DSP change. tools/pitch_phrase_listen.py sides and tools/test_pitch_phrase_listen.py on Windows x64 Python 3.12.14 Node 24.19.0. Two adjacent cuts, eight single-side comparisons, unchanged opposite PCM. Edge 159.0.4402.78 completed 48 muted plays and saved 24 simulated answers. Five study modes passed. No listener judgments or default renderer changes. [History comparison](../../../../tools/audio_editing.md#history-diff) identified four changed spans on two takes, excluding curve-only differences in undetected regions. [Verified selection](../../../../tools/audio_editing.md#restore-diff) reproduced two individual and two batch previews and rejected 18 invalid requests. Two multi-version restore batches matched in both orders with one undo/redo per batch. [Local A/B](../../../../tools/audio_editing.md#phrase-listen) checked 16 clips and 24 trials per session. Two simulated sessions yielded 32 comparisons and 16 controls. Duplicate sessions rejected. Device and LLM requests through host DSP are planned only. No DAW or listening evidence.
2026-12-23 - bb0e21a01 - [Batch pitch revision](../../../../tools/audio_editing.md#batch-span) - Windows x64 Python and Node preview, four two-span vocal edits, eight matches to independent spans. No DAW or listening evidence.
2026-12-22 · 978ca487e · [OSTFP for host-selected IPA voices](../examples/sdk/offline-singing/voice-archive.md#en) Windows x64, two voices, verified stored and resynthesized C# PCM. No DAW or real-time test.

2026-12-22 - a9ae98516 - [Relative pitch revision](../../../../tools/audio_editing.md#relative-span) - Windows x64 Python and Node preview, 8 vocal shifts and 8 exact inverse WAVs. No DAW or listening evidence.
2026-12-22 · 1b724bbd9 · [Host-selected IPA voices](../examples/sdk/offline-singing/voice-binding.md#en) Windows x64, two external formant files, exact C# PCM and singer switch. No DAW or real-time test.

2026-12-22 - aa067ed5a - [Pitch span revision](../../../../tools/audio_editing.md#revise-span) - Windows x64 Python and Node, 8 vocal and 2 synthetic edits, exact exterior PCM. No DAW or listening evidence.
2026-12-22 · 06d7ef0cb · [Node to C# stem patches](../examples/sdk/offline-singing/stem-session.md#en) Windows x64, two voices, exact reconstruction and superseded edits. No DAW or real-time test.

2026-12-22 - 12df08008 - [Pitch handoff](../../../../tools/audio_editing.md#handoff) - Windows x64 Python preview to Node, 13 exact replays after relocation. Re-edit and stale input checks. No real DAW or listening evidence.
2026-12-22 · e11b5a429 · [Partial singing updates to C#](../examples/sdk/offline-singing/refresh-host.md#en) Windows x64, two voices, checkpoint resume and exact track replacement, no DAW or real-time test.

2026-12-22 - ac3fb70d9 - [Pitch selection slide](../../../../tools/audio_editing.md#slide-curve) - Windows x64 Python preview and Node, 48 matching WAVs on four vocals. Overlapping equal-length ranges only. DAW and listening checks pending.
2026-12-22 · 3464c2ad2 · [OSTFP to C#](../examples/sdk/offline-singing/project-stems.md#en) Windows x64, stored and mixed playback, strict two-voice range, no DAW or real-time test.

2026-12-22 - e26d412cc - [Pitch curve extension](../../../../tools/audio_editing.md#extend-curve) - Windows x64 Python preview and Node, 48 exact extended WAVs across four vocals. No SDK or ABI change. Listening and DAW checks pending.


2026-12-23 · [ostf-local/1](EXTERNAL_SESSION.md#ja) · Experimental local Python SDK 1.1.27 host on Windows x64. Node CLI discovery, Lite to candidate OSTFP, optional Portable DSP C ABI 1 gain and simulated MIDI/OSC gates. [Virtual device](EXTERNAL_SESSION.md#virtual-device1) covers disconnect, timeout, emergency latch, rearming and four OSC UDP loopback datagrams. [Receiver](EXTERNAL_SESSION.md#osc-receiver1) detected gaps and silence in 10 localhost trials. Median deadline overrun 1.186 ms, maximum observed 15.8424 ms. [Ensemble](EXTERNAL_SESSION.md#ensemble) supports 2–8 virtual receivers. Two local UDP peers in 30 trials, median release skew 0.098 ms normally, 14.678 ms with a gap and 222.821 ms with silence. [Clock alignment](EXTERNAL_SESSION.md#clock) compares recorded OSC cues across synthetic clocks. A 40 s two-clock fixture eliminated 51730 µs of clock spread and retained an injected 3000 µs delay. Local expiry unchanged. No live device or realtime coverage.

[48 kHz nasal links](../examples/sdk/offline-singing/sea-links.md) · Windows x64 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc plus edits. examples/sdk/offline-singing/check_cast_nasal_curve.py passed. clap/render_voice.py and cast_worker.py --nasal-curve (worker requires --pin-profile), 48 kHz mixed.ostf variants, two matching 9000-frame lead windows, extended m +92.66 cents and compact-wide n -100.01 at frame 107600, old profile refused.

Windows x64 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc plus edits. examples/sdk/offline-singing/check_cast_nasal_curve.py build/singing-clap-207 passed. Pinned alto.formants.json lead only, unchanged lower PCM, wrong hash refused. At 48 kHz vowel +500 frames m +100.03 and n -99.89 cents. Two-voice CLAP cuts [103200,109920) matched longer windows at 44.1/48/96 kHz, peak error vs interpolation reference 2.96e-8. No listening or commercial DAW test.

Linked mode · Windows x64 CPython 3.12.14, 3 local voices, 6 RMS-matched WAVs, two seeks, partial edit and CLAP playback. Central dip reduced for m and increased slightly for n. Listening pending.

[Nasal onset links](../examples/sdk/singing/nasal-links.md) · Windows x64 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc plus edits. sdk/python/src/ostf_sdk/_singing.py now applies phrase dynamics after blending explicitly linked nasals. examples/sdk/singing/check_nasal_dynamics.py passed 24 PCM probes (m/n, two voices, three durations, 12 dB attack or release), closure attenuation 0 dB before and 9.526-12.788 dB after, peak reference error 0.66 PCM16 unit. Vibrato, silence, edit and undo matched. check_dynamics.py, check_timed_nasal_pitch.py and check_nasal_pcm.py passed. No listening or DAW test.

Windows x64 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc plus edits. sdk/python/src/ostf_sdk/_singing.py limits strong short nasal closure attenuation to 1 dB with timed links and vowel leveling. examples/sdk/singing/check_nasal_register_level.py 60 PCM probes (10 vowels, m MIDI 58/69/72 and n 61/72/82, 6.25 ms) max warm/bright spread 1.533 to 0.533 dB vs boost-only. First 20 ms vowel identical. check_brief_nasal_level.py, check_timed_nasal_pitch.py and examples/sdk/offline-singing/check_nasal_tempo.py passed. No listening or commercial DAW.

Windows x64 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc plus edits. sdk/python/src/ostf_sdk/_singing.py brief linked timed nasal support up to 1.5 dB with vowel leveling. examples/sdk/singing/check_brief_nasal_level.py reduced warm/bright closure spread in six 6.25-16.67 ms cases before /i/, retained 25 ms control and first 20 ms of following vowel, window and singer replay exact. check_timed_nasal_pitch.py, check_nasal_pcm.py and examples/sdk/offline-singing/check_nasal_tempo.py passed. No listening or DAW test.

Windows x64 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc plus edits. sdk/python/src/ostf_sdk/_singing.py timed IPA allows explicitly linked m/n from 150 frames at 24 kHz. examples/sdk/offline-singing/check_nasal_tempo.py verified 8 requests, matched absolute 24/48 kHz vowel clocks, 40 to 120 BPM within the nasal, shifted vowels and exact PCM undo. check_timed_nasal_pitch.py and check_timed_ipa.py passed. No listening or DAW test.

Windows x64 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc plus working edits. sdk/python/src/ostf_sdk/_singing.py smooths entry to the initial pitch offset over up to 24 ms of an explicitly linked timed IPA nasal. examples/sdk/singing/check_timed_nasal_pitch.py passed 12 cases on mixed.ostf note gates, 8.33/72.92/150 ms, warm and bright, m linear +100 and n step -100 cents. Vowel error <=0.82 cents at +550 frames, window and singer edit parity. check_nasal_pcm.py, check_timed_ipa.py and check_curve_links.py passed. No listening or DAW test.

Windows x64 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc plus working edits. sdk/python/src/ostf_sdk/_singing.py applies bounded join gain to explicit nasal links with vowel leveling. CPython examples/sdk/singing/check_nasal_balance.py passed, 420 cycle points across two timbres, three vowels and four pitch intervals. Maximum cycle deficit m 1.596 dB and n 1.719 dB to below 0.001 dB. Cycle tests only.

Windows x64 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc with working edits. sdk/python/src/ostf_sdk/_singing.py caps linked nasal opening recovery at 2 dB with vowel leveling. examples/sdk/singing/check_nasal_pcm.py matched build/nasal-links-104 prior WAVs exactly, 24 kHz RMS 3000, four joins, bright /no/ 40-50 ms relative to phrase -2.301 to -1.086 dB. Opening-only pitch estimate change up to 0.135 cents. check_nasal_balance.py, check_nasal_links.py and check_join_level.py passed. No listening or DAW test.

Prior measurements · Windows x64 CPython 3.12.14 at 24 kHz. Explicit links before /m/ and /n/ reduced the measured RMS dip from 12.22–12.85 to 1.04–2.55 dB in four cases. Pitch samples, PCM windows and incremental replay verified. Listening and 48 kHz integration remain open.

2026-12-22 · [Vowel transition RMS](../examples/sdk/singing/join-level.md) · Windows x64 CPython 3.12.14, 14 midpoint measurements within 0.08 dB. No listening test.

2026-12-22 · [Vowel RMS](../examples/sdk/singing/vowel-level.md) · Windows x64 CPython 3.12.14, 980 vowel/pitch/timbre combinations. No perceptual loudness test.

2026-12-22 · [Short vowel release](../examples/sdk/singing/short-tail.md) · Windows x64 CPython 3.12.14. All 60 probes ended at zero, split sustain matched. No listening test.

2026-12-22 · [Short CV attacks](../examples/sdk/singing/short-cv.md) · Windows x64 CPython 3.12.14, 17 consonants in both timbres. Vowel PCM unchanged. No intelligibility test.

2026-12-22 · [Short linked vowels](../examples/sdk/singing/short-links.md) · Windows x64 CPython 3.12.14, 6 durations, 2 timbres and 4 chained links, no listening or DAW test.

2026-12-22 · [Vowel links with pitch curves](../examples/sdk/singing/curve-links.md) · Windows x64 CPython 3.12.14. Two-voice PCM pitch and edit parity, no listening or DAW test.

2026-12-22 · [Early vowel release](../examples/sdk/singing/early-release.md) · Windows x64 CPython 3.12.14, 12 events aligned across two engines, original MIDI gates preserved, no listening test.

[Protected loop events](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 CPython 3.12.14 and Node 24.19.0 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_windows.py selectionImpact.loopEvents and clap/receive_selection.mjs prepareLoop protectLoop via clap/check_score_review.py --preflight --node-selection --selection-clap build/singing-clap-207 with sdk/python/src on PYTHONPATH and clap/check_selection.mjs. Node 44100/48000/96000 Hz variants.ostf two marker voices. Excluded adjacent notes and phonemes, including s.lead before lead.a within unit.sa. Reduced 24 alternatives to 4, none passed in that case. Accepted an extension inside an existing event. Rejected missing events, wrong clock, duplicate IDs, empty intervals and broken ownership. Trusted complete review required. Score intervals only. Existing CLAP playback regression only, no acoustic isolation, listening, commercial DAW or real-time validation.

[Loop boundary suggestions](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 CPython 3.12.14 and Node 24.19.0 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_selection.mjs advance.suggestLoop via clap/check_score_review.py --preflight --node-selection --selection-clap build/singing-clap-207 with sdk/python/src on PYTHONPATH and clap/check_selection.mjs. Two marker stems in window and resume modes. Node searched 24 alternatives around a blocked single-frame loop. Extending both edges by 1 frame at 44100/48000 Hz and 2 at 96000 Hz gave zero transition and subsequent steps. Verified no candidate, fixed edge, invalid bounds, cancellation, isolation and explicit adoption. Existing CLAP playback regression only. Offline, no automatic changes, commercial DAW, live switch or listening test.

[Loop step limits](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 CPython 3.12.14 and Node 24.19.0 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_selection.mjs prepareLoop maxIncrease and advance.seamReport via clap/check_score_review.py --preflight --node-selection --selection-clap build/singing-clap-207 with sdk/python/src on PYTHONPATH and clap/check_selection.mjs. Node at 44100/48000/96000 Hz with two marker stems, window and resume. Checked first-only and subsequent-only step increases, equality at limit, one-voice refusal retaining both at exact block end, report isolation and zero-growth pass. Existing CLAP playback regression only. No native switching, automatic smoothing, listening test, commercial DAW or device deadline measurement.

[Paired revision adoption at loop wrap](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 CPython 3.12.14 and Node 24.19.0 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_selection.mjs reserve().prepareLoop via clap/check_score_review.py --preflight --node-selection --selection-clap build/singing-clap-207 with sdk/python/src on PYTHONPATH and clap/check_selection.mjs. Two modified marker stems from Python window and resume plans at 44100/48000/96000 Hz. Node 7-frame loop over 36 frames, splits at 2/7/36, compared previous and adopted buffers. Verified cancellation, supersession, cursor and loop boundary refusals. Existing CLAP playback checks rerun. No native loop switching, de-click, commercial DAW, device deadline or listening test.

[Voice loops across consonants](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 CPython 3.12.14 and Node 24.19.0 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_selection.mjs createSelectionSession.readVoiceLoop via clap/check_score_review.py --preflight --node-selection --selection-clap build/singing-clap-207 with sdk/python/src on PYTHONPATH and clap/check_selection.mjs. Two marker voices at variants.ostf first phone positions, 44100/48000/96000 Hz. Four wraps from inside the loop matched absolute linear reference and 1/257/512 frame splits. Also verified 8192 one-frame wraps, 2000000000-second timeline shift and invalidation after adoption. Local CLAP --compare-f32 compared only 320 post-wrap frames from the note gate. Offline Node loop, no live looping, de-click, commercial DAW, device deadline or listening test.

[Independent voice entrances](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 CPython 3.12.14 and Node 24.19.0 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_selection.mjs createSelectionSession.readVoiceBlocks via clap/check_score_review.py --preflight --node-selection --selection-clap build/singing-clap-207 with sdk/python/src on PYTHONPATH and clap/check_selection.mjs. Separate marker PCM origins derived from variants.ostf first phones, lead /s/ at 21000 and lower vowel at note gate 24000 (48 kHz). Node verified solo entrance, overlap and solo tail in 1/257/512 frame blocks and one pass at 44100/48000/96000 Hz. Local CLAP --compare-f32 matched both voices over 320 host frames from the common gate. Host placement only, render receipts still require shared origin. No commercial DAW, device deadline or listening test.

[Host silence at stem boundaries](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 CPython 3.12.14 and Node 24.19.0 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_selection.mjs createSelectionSession.readBlock via clap/check_score_review.py --preflight --node-selection --selection-clap build/singing-clap-207 with sdk/python/src on PYTHONPATH and clap/check_selection.mjs. Two aligned marker stems at 44100/48000/96000 Hz. Node verified 577-frame onset/end windows with 257 silent host frames, all-silent reads, both edges, unaligned origin rejection. CLAP --compare-f32 matched 320-frame bodies in blocks 1/257/512. Host supplies silence. No negative timeline, commercial DAW, live swap, device deadline or listening test.

[Unequal release tails and undo](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 CPython 3.12.14 and Node 24.19.0 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_selection.mjs readThroughTail via clap/check_score_review.py --preflight --node-selection --selection-clap build/singing-clap-207 with sdk/python/src on PYTHONPATH and clap/check_selection.mjs. Two synthetic voices with 160/480 frame tails at 48000 Hz. Reopened adopted render receipts for an undo patch, rejected obsolete patch, restored both original PCM buffers exactly. Aligned origins only. Padded transport does not change cached stems. Local CLAP --compare-f32 matched reference for two 320-frame edge buffers per run plus the 769-frame edit test, window and resume at 44100/48000/96000 Hz, blocks 1/257/512. Final interpolation neighbor checked in Node. No commercial DAW, live swap, device deadline or listening test.

[Selection session to CLAP](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 CPython 3.12.14 and Node 24.19.0 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_selection.mjs createSelectionSession via clap/check_score_review.py --preflight --node-selection --selection-clap build/singing-clap-207 with sdk/python/src on PYTHONPATH and clap/check_selection.mjs. Superseded, cancelled, duplicate and wrong-base commits prevented. Both window and resume marker patches at 44100/48000/96000 Hz. Whole and cropped OSTFPCM1 in CLAP --compare-f32 matched 2 x 769 float32 frames with blocks 1/257/512. Existing local binaries SHA-256 host.exe 3c2eb9d9e32408995564298e332fd3ea42150927d17173cb45835cfcb33b2f71 and voice.clap 766a56dc4123b40b63825d8d15dbcab42df824ceb10bb5aa158f2ffb762cbe02. Control thread, common source range only. No commercial DAW, live swap, device deadline or listening test.

[Selection patch receiver](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 CPython 3.12.14 and Node 24.19.0 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_windows.py renderSelection(patches=True) to clap/receive_selection.mjs via clap/check_score_review.py --preflight --node-selection with sdk/python/src on PYTHONPATH and clap/check_selection.mjs. Host 44100/48000/96000 Hz, 48000 Hz engine. Both window and resume staged two stem-patch/1 entries. One changed marker frame, lower/lead payload 2/0 bytes excluding headers. Receiver PCM matched full output and rejected 15 mismatches per run without mutating held bytes. Trusted host pins required. Fixture uses stdin, no production transport, automatic adoption, real DAW, CLAP binary, listening or real-time test.

[Staging all voices](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_windows.py prepare_score_review renderSelection via clap/check_score_review.py --preflight with sdk/python/src on PYTHONPATH. Host 44100/48000/96000 Hz, engine 48000 Hz. Synthetic marker callback staged two voices with one call for the lower voice in window and resume modes. Rejected changed stored checkpoint, wrong restored state and one frame changed immediately before replacement. Cancellation inside callback discarded results. No automatic adoption, commercial DAW, CLAP binary, listening or real-time test.

[Prior stem verification](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_windows.py LoopTakes.prepare_score_review previous_render_dir, clap/check_score_review.py --preflight with sdk/python/src on PYTHONPATH. Two trusted local receipts in reversed order. Host 44100/48000/96000 Hz, engine 48000 Hz. Synthetic marker tests through reuse.py render matched window [154560,204000) and resume [154560,252480), overlap 46560 frames. Zero calls for unchanged lead and one for edited lower. Rejected stale selection request and one-byte PCM corruption. No automatic playback, engine state semantics, commercial DAW, CLAP binary, real-time or listening validation.

[Pronunciation render ranges](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_windows.py LoopTakes.prepare_score_review selectionImpact offline-selection/1 via clap/check_score_review.py --preflight with sdk/python/src on PYTHONPATH. Two-voice variants.ostf and melisma.ostf fixtures at 44100, 48000 and 96000 Hz with DC markers. Previous and new selection comparison for all voices, revert, unchanged and full fallback with release. Synthetic independent-phonemes/1 inventory with 1440-frame lookahead planned 48000 Hz render [108000,252000) and replacement [154560,204000). No verified prior PCM reuse. No automatic edits or renders. Host supplies trusted capabilities. Host binds the score, policy and PCM to a revision. No CLAP binary exercised in this test. Offline reference only, no commercial DAW, real-time or listening tests.

[Confirmed pronunciation projection](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_windows.py LoopTakes.prepare_score_review selection_payload offline-selection/1 via clap/check_score_review.py --preflight with sdk/python/src on PYTHONPATH. Two-voice variants.ostf and melisma.ostf fixtures at 44100, 48000 and 96000 Hz with DC markers. Selected lyrics and diagnostics in clipped loops and note spans, unchanged pitch and PCM, incremental confirmations, 48000 Hz recovered batch, solo and stale hidden voice rejection. No automatic edits or renders. Host supplies trusted capabilities. Host binds the score, policy and PCM to a revision. No CLAP binary exercised in this test. Offline reference only, no commercial DAW, real-time or listening tests.

[Explicit selection recovery](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_windows.py recover_saved_selection offline-selection/1 via clap/check_score_review.py --preflight with sdk/python/src on PYTHONPATH. Two-voice variants.ostf fixture, 48000 Hz stored capabilities from continuous.py including a restricted IPA inventory. Verified reuse, replacement, retirement, combined actions, no overrides, blocked voices, detached recovery, 10 refusals and reinspection of rebuilt bytes. No automatic edits or renders. Host supplies trusted capabilities. Host binds the score, policy and PCM to a revision. No CLAP binary exercised in this test. Offline reference only, no commercial DAW, real-time or listening tests.

[Saved pronunciation reinspection](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_windows.py inspect_saved_selection offline-selection/1 via clap/check_score_review.py --preflight with sdk/python/src on PYTHONPATH. Two-voice variants.ostf and melisma.ostf fixtures matched 48000 Hz inspect_only with continuous.py compact-unrounded for blocked and clear cases. Changed singer, IPA inventory, language limits, score, mismatched input digests and partial recovery checked. Reinspection uses stored capabilities only. No automatic edits or renders. Host supplies trusted capabilities. Host binds the score, policy and PCM to a revision. No CLAP binary exercised in this test. Offline reference only, no commercial DAW, real-time or listening tests.

[Confirmed pronunciation batches](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_windows.py LoopTakes.prepare_score_review prepareSelection offline-selection/1 via clap/check_score_review.py --preflight with sdk/python/src on PYTHONPATH. Two-voice variants.ostf fixture with authored alternatives and DC markers at 44100, 48000 and 96000 Hz. Independent choices for one shared unit, duplicate, oversized, unavailable and stale submissions, conflict recovery and expiry during validation. Both confirmed rows verified by 48000 Hz inspect_only with continuous.py compact-unrounded. No automatic edits or renders. Host supplies trusted capabilities. Host binds the score, policy and PCM to a revision. No CLAP binary exercised in this test. Offline reference only, no commercial DAW, real-time or listening tests.

[Visible pronunciation offers](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_windows.py LoopTakes.prepare_score_review read/readSpan include_issues offers via clap/check_score_review.py --preflight with sdk/python/src on PYTHONPATH. variants.ostf and melisma.ostf, DC markers at 44100, 48000 and 96000 Hz. Visible authored IPA alternatives per voice/unit, clipped three-note vowel and loop, language exclusions and explicit timing, detached choices. At 48000 Hz offline-selection/1 accepted by inspect_only against continuous.py compact-unrounded with timing retained and refused after switch to extended. No automatic edits or renders. Host supplies trusted capabilities. Host binds the score, policy and PCM to a revision. No CLAP binary exercised in this test. Offline reference only, no commercial DAW, real-time or listening tests.

[Diagnostic source overlaps](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_windows.py LoopTakes.prepare_score_review read/readSpan include_issues sourceOverlaps via clap/check_score_review.py --preflight with sdk/python/src on PYTHONPATH. variants.ostf and melisma.ostf, DC markers at 44100, 48000 and 96000 Hz. Direct IDs and tick-based source overlaps for split, merge, note continuations and clipped loop visits. Separate randomized comparison of 6607 selected intervals with independent per-frame ownership. Host supplies trusted capabilities. Host binds the score, policy and PCM to a revision. No CLAP binary exercised in this test. Offline reference only, no commercial DAW, real-time or listening tests.

[Clipped singer diagnostics](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_windows.py LoopTakes.prepare_score_review read/readSpan include_issues via clap/check_score_review.py --preflight with sdk/python/src on PYTHONPATH. variants.ostf and melisma.ostf, DC markers at 44100, 48000 and 96000 Hz. 28-frame loop diagnostic offsets 6/13/20/27 and lengths 4/4/4/1, simultaneous unsupported IPA and language restriction, no compatible candidate, unaffected window, detached results and a clipped two-note span. Host supplies trusted capabilities. Host binds the score, policy and PCM to a revision. No CLAP binary exercised in this test. Offline reference only, no commercial DAW, real-time or listening tests.

[Singer-specific review choices](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_windows.py LoopTakes.prepare_score_review singer_caps, singer_bindings, language_policies and singerReview via clap/check_score_review.py --preflight with sdk/python/src on PYTHONPATH. variants.ostf with ipa-choice/5, DC markers and stub delivery at 44100, 48000 and 96000 Hz. Swapped continuous.py extended and compact-unrounded profiles, language restrictions, no complete sequence, separate onset/vowel reads, stale identities, 48 kHz negotiate.run inspection agreement. Host supplies trusted capabilities. Host binds the score, policy and PCM to a revision. No CLAP binary exercised in this test. Offline reference only, no commercial DAW, real-time or listening tests.

[Synchronized block lyrics](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_windows.py LoopTakes.prepare_score_review read and readSpan(include_lyrics=True) via clap/check_score_review.py --preflight with sdk/python/src on PYTHONPATH. variants.ostf, choices.json, timing.json, melisma.ostf and melisma.json. DC markers at 44100, 48000 and 96000 Hz. Japanese display and reading, pre-note consonant outside pitch gate, two-voice English/Spanish choices, split and merged IDs, note-spanning vowel, repeated loop, detached lyrics and pending singer-dependent candidates. No measured acoustic F0. Host binds the score, policy and PCM to a revision. No CLAP binary exercised in this test. Offline reference only, no commercial DAW, real-time or listening tests.

[Looped score pitch](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_windows.py LoopTakes.prepare_score_review read(include_pitch=True) pitchRuns via clap/check_score_review.py --preflight with sdk/python/src on PYTHONPATH. melisma.ostf + melisma.json ipa-choice/3. DC markers, stub delivery and three-note vowel at 44100, 48000 and 96000 Hz. Two-voice block pitch checked against a PCM marker step on a note boundary with lead-in, seeks, wraps, straight playback, linear bend through a tempo change, approval during pitch projection and 8192 repeats of a one-frame loop. Independent enumeration of 94806 loop clocks. No measured acoustic F0. Host binds the score, policy and PCM to a revision. No CLAP binary exercised in this test. Offline reference only, no commercial DAW, real-time or listening tests.

[Clipped score pitch](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_windows.py LoopTakes.prepare_score_review readSpan(include_pitch=True) via clap/check_score_review.py --preflight with sdk/python/src on PYTHONPATH. melisma.ostf + melisma.json ipa-choice/3. DC markers, stub delivery and three-note vowel at 44100, 48000 and 96000 Hz. Two-voice score pitch metadata checked at note boundaries, step changes, linear ramps across tempo changes, loop seeks and one-frame reads. Independent reconstruction checked 22960 sample positions. No measured acoustic F0. Host binds the score, policy and PCM to a revision. No CLAP binary exercised in this test. Offline reference only, no commercial DAW, real-time or listening tests.

[Sustained vowel windows](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_windows.py LoopTakes.prepare_score_review symbol_span and readSpan via clap/check_score_review.py --preflight with sdk/python/src on PYTHONPATH. melisma.ostf + melisma.json ipa-choice/3. DC markers, stub delivery and three-note vowel at 44100, 48000 and 96000 Hz. Whole and clipped vowel including 3+8 frames across a note boundary, three loop visits, reverse-order preview comparison, expiry and invalid ranges. Separate enumeration of 230113 visit cases. Host binds the score, policy and PCM to a revision. No CLAP binary exercised in this test. Offline reference only, no commercial DAW, real-time or listening tests.

[Note-specific comparison cues](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_windows.py LoopTakes.prepare_score_review selectedSymbol and resolvedSymbols via clap/check_score_review.py --preflight with sdk/python/src on PYTHONPATH. melisma.ostf + melisma.json ipa-choice/3. DC markers, stub delivery and three-note vowel at 44100, 48000 and 96000 Hz. Verified original and regenerated event IDs, mixed note and symbol cues, loop seek, eight invalid cases per rate and 48000 Hz timing agreement with negotiate.py inspect_only continuous.py extended. Host binds the score, policy and PCM to a revision. No CLAP binary exercised in this test. Offline reference only, no commercial DAW, real-time or listening tests.

[Selected IPA comparison cues](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_windows.py LoopTakes.prepare_score_review with ipa_choices verified by clap/check_score_review.py --preflight with sdk/python/src on PYTHONPATH. variants.ostf, timing.json and a two-to-one merge fixture. DC markers and stub edits at 44100, 48000 and 96000 Hz, 9 new refusals per rate. Three ipa-choice/2 timing changes matched negotiate.py inspect_only with continuous.py extended at 48000 Hz. Host binds the score, policy and PCM to a revision. No CLAP binary exercised in this test. Offline reference only, no commercial DAW, real-time or listening tests.

[Authored comparison cues](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_windows.py LoopTakes.prepare_score_review verified by clap/check_score_review.py with sdk/python/src on PYTHONPATH. variants.ostf, DC markers and stub edit delivery at 44100, 48000 and 96000 Hz. Lead-in phone, lower note edges at 120 to 60 BPM, fractional 119.01 BPM, loop occurrences, 11 negative requests per rate and discarded revision checked. Host supplies the revision-specific score pin. No CLAP binary exercised in this test. Offline reference only, no commercial DAW, real-time or listening tests.

[Alternating comparison fades](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_windows.py LoopTakes.prepare_review_blocks(switches=...), clap/check_window_placement.py check_switches via check_cast_trio_recall.mjs --sparse-takes-only with existing CLAP 0.2.0 at 44100, 48000 and 96000 Hz. Optional alternating per-stem fades at two peak ceilings, 571 straight and 1152 looped frames including wraps at offsets 7 and 578, adjacent switches, silence, reverse-order reads and malformed plans. Separate rational oracle for 120120 samples and approval during 256-switch preparation. Offline reference only, no commercial DAW, real-time or listening tests.

[Fixed-gain comparison blocks](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_windows.py LoopTakes.prepare_review_blocks, clap/check_window_placement.py check_review_blocks via check_cast_trio_recall.mjs --sparse-takes-only with existing CLAP 0.2.0 at 44100, 48000 and 96000 Hz. Variable forward and reverse-order reads and seeks compared byte-for-byte to whole-window matching on 571 straight and 1152 looped frames plus silence, at two peak limits. Separate 21280 isolated spans including concurrent seeks, lead-in, loop-end start and expiry after approval. Offline reference only, no commercial DAW, real-time or listening tests.

[Matched review copies](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_windows.py LoopTakes.review_matched, clap/check_window_placement.py check_matched via check_cast_trio_recall.mjs --sparse-takes-only with existing CLAP 0.2.0 at 44100, 48000 and 96000 Hz. Pooled RMS, per-take gains, individual stem ceilings, raw PCM preservation on 571 straight and 1152 looped frames and silence. Separate isolated checks for invalid limits, silent sides, rounding and approval during review. Offline reference only, no commercial DAW, real-time or listening tests.

[Review level measurements](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_windows.py LoopTakes.review_levels, clap/check_window_placement.py check_levels via check_cast_trio_recall.mjs --sparse-takes-only with existing CLAP 0.2.0 at 44100, 48000 and 96000 Hz. Changed counts, first/last and peak offsets and absolute frames, RMS and dB ratios checked on 571 straight and 1152 repeated frames and silence. Separate 6232 stub windows and approval during measurement. Offline only, no commercial DAW, real-time or listening tests.

[Aligned review buffers](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_windows.py LoopTakes.review_pair, clap/check_window_placement.py check_review via check_cast_trio_recall.mjs --sparse-takes-only with existing CLAP 0.2.0 at 44100, 48000 and 96000 Hz. Unscaled active and held PCM matched 571 linear frames for three voices and 1152 looped frames for two selected voices. Outside silence, stale results dropped during approval and cancellation. Local stub index test 6232 windows. Offline only, no commercial DAW, real-time or listening tests.

[Host review of boundary warnings](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_windows.py LoopTakes.begin_edits review_limit and resolve_review, clap/check_window_placement.py check_review via check_cast_trio_recall.mjs --sparse-takes-only with existing CLAP 0.2.0 at 44100, 48000 and 96000 Hz. Held through two wraps, rejection, supersession, stale and duplicate decisions, approval and threshold equality. Separate 200 stub-loader approval/rejection races including nonfinite samples. Offline only, no commercial DAW, real-time or listening tests.

[Boundary diagnostics](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_windows.py LoopTakes.seam_report, clap/check_window_placement.py check_joined_jobs via check_cast_trio_recall.mjs --sparse-takes-only with existing CLAP 0.2.0 at 44100, 48000 and 96000 Hz. Three lower boundaries compared with PCM, no middle gap reported, pending and active, both orders, fades 32/128. Peak positive increase for 32/128 frames at 44.1, 48, 96 kHz respectively 0.01268867/0.01268867, 0.00540161/0, 0.00009155/0.00009155. Local isolated checks of thresholds, nonfinite samples, cancellation and 300 concurrent reads. Offline only, no commercial DAW, real-time or listening tests.

[Cross-job edit fades](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_windows.py LoopTakes.begin_edits optional joined_fade_frames, clap/check_window_placement.py check_joined_jobs via check_cast_trio_recall.mjs --sparse-takes-only with existing CLAP 0.2.0 at 44100, 48000 and 96000 Hz. Both job orders and 32/128-frame fades checked sample by sample. Lower one 552-frame run, middle two 257-frame runs separated by one original frame. Invalid fade lengths refused. 300 separate concurrent three-part tests using stub loaders. Offline only. No phase correction, commercial DAW, real-time or listening tests.

[Same-voice edits](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_windows.py LoopTakes.begin_edits and clap/check_window_placement.py check_same_voice via check_cast_trio_recall.mjs --sparse-takes-only with existing CLAP 0.2.0 at 44100, 48000 and 96000 Hz. Lower voice from two jobs in either order, second filled one-frame gap and appended 37 frames. Overlap of one frame refused, cancellation during merge preserved playback. Separate 300 three-way concurrency checks with stub loaders and index patterns. Per-job fades, offline only. No commercial DAW, real-time or listening tests.

[Grouped loop take edits](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_windows.py LoopTakes.begin_edits and clap/check_window_placement.py check_grouped_loop via check_cast_trio_recall.mjs --sparse-takes-only with existing CLAP 0.2.0 at 44100, 48000 and 96000 Hz. Two separate selective deliveries from repeated full-cast renders, lower and middle in either order. Held first part through wrap, rejected conflicts, cancelled or failed as a group, switched at offset 7. Three simultaneous callbacks tested separately with stub loaders and index patterns for 300 races. Disjoint voice IDs only. No automatic timeout, commercial DAW, real-time or listening tests.

[Partial loop take edits](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_windows.py LoopTakes.begin_edit and clap/check_window_placement.py check_sparse_loop via check_cast_trio_recall.mjs --sparse-takes-only with existing CLAP 0.2.0 at 44100, 48000 and 96000 Hz. Three-voice 571-frame loops, four ranges, lower then pair, held other voices, one-frame gap and margins. Two wraps and exact boundary, 32-frame joined edit fades. Swapped job and stale base refused. Latest reservation only. Offline Python, no wrap crossfade, commercial DAW, real-time or listening tests.

[Host requested intervals](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/play_stored_cast.mjs prepareRanges frozen requestedRanges, clap/receive_windows.py receive_selected, receive_tracks, receive_placed and PlacementTarget.begin optional publication_id and requested_ranges. clap/check_window_placement.py check_request_bounds via check_cast_trio_recall.mjs --sparse-takes-only with existing CLAP 0.2.0 at 44100, 48000 and 96000 Hz. 24 refusals per rate before PCM reads, exact split boundaries independent of padded destination, copied selection. Trusted offline hosts only, no commercial DAW, real-time or listening tests.

[Partial edit job identity](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_windows.py PlacementTarget.begin and receive_placed optional publication_id. clap/check_window_placement.py check_placement_id via check_cast_trio_recall.mjs --sparse-takes-only with existing CLAP 0.2.0 at 44100, 48000 and 96000 Hz. Identical four-span jobs, full/solo/pair both swaps refused before PCM read at each rate. Cancellation during selected PCM read preserved take, retry passed. Host registers ID independently. Offline only, no commercial DAW, real-time or listening tests.

[Repeated loop job identity](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/play_stored_cast.mjs prepareRanges, clap/receive_windows.py LoopTakes.begin_delivery optional publication_id, clap/check_window_placement.py via check_cast_trio_recall.mjs --sparse-takes-only with existing CLAP 0.2.0 at 44100, 48000 and 96000 Hz. Repeated full renders produced equal PCM and distinct publication IDs. Both swaps rejected at each rate, correct run accepted. Cancellation, supersession and one-use starts checked. Trusted host registers UUID before launch. Offline reference only, no commercial DAW, real-time or listening tests.

[Loop input identity](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_windows.py LoopTakes.begin_delivery and clap/check_window_placement.py check_loop_delivery via check_cast_trio_recall.mjs --sparse-takes-only with existing CLAP 0.2.0 at 44100, 48000 and 96000 Hz. Independent state and approved OSTFP pins. Six refusals per rate including same-length wrong take, archive, sparse output, swapped receipt and host digest. Supersession during I/O and correct switch verified. One full span only, trusted host must pair identical-input runs. Offline, no commercial DAW, real-time or listening tests.

[Loop job ordering](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_windows.py LoopTakes.begin and clap/check_window_placement.py check_loop_dispatch via check_cast_trio_recall.mjs --sparse-takes-only with existing CLAP 0.2.0 at 44100, 48000 and 96000 Hz. Delayed worker, reverse completion, cancellation before and after completion, incompatible and duplicate results, active take repeated until ready. Separate local index test 500 concurrent read/complete races at 48 kHz, 250 prior and 250 current, all coherent. Locked offline Python, host pairs jobs with callbacks. No commercial DAW, real-time or listening tests.

[Loop take switching](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_windows.py LoopTakes, clap/check_window_placement.py check_loop_takes via check_cast_trio_recall.mjs --sparse-takes-only with existing CLAP 0.2.0 at 44100, 48000 and 96000 Hz. Three voices, lead and middle locally muted on old take, first distinct frames 33076/36001/72001 at 44.1/48/96 kHz, reversed order, 37-frame loop and five starting positions per rate. Mid-block and exact boundary, repeat wraps, revision and configuration checks. Local index check 1240 blocks including cancel. Single-thread offline Python, no crossfade, commercial DAW, real-time or listening tests.

[Loop block reads](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_windows.py TrackBlocks.read_loop_into, clap/check_window_placement.py check_loops via check_cast_trio_recall.mjs --sparse-takes-only with existing CLAP 0.2.0 at 44100, 48000 and 96000 Hz. Per rate 210 blocks of 1/17/63/128/257 frames and 36 refusals across 1-3 voices. Lead-in, silent gaps, one-frame loops, multiple wraps, exact next positions and unchanged tails. Additional local 48000 Hz index pattern check 24288 windows. Offline Python, direct wrap without crossfade, no commercial DAW, real-time or listening tests.

[Prepared track block reads](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_windows.py TrackBlocks.read_into, clap/check_window_placement.py check_blocks via check_cast_trio_recall.mjs --sparse-takes-only with existing CLAP 0.2.0 at 44100, 48000 and 96000 Hz. One to three voices, exact reconstruction in 257-frame blocks plus 1/57 frames, backward seeks, zero padding, unchanged tails and invalid buffer rejection. Additional local index pattern check 12600 windows. Offline Python, temporary allocations, no native rebuild, commercial DAW, real-time or listening tests.

[New track buffers](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_windows.py receive_tracks, clap/check_window_placement.py check_tracks via check_cast_trio_recall.mjs --sparse-takes-only with CLAP 0.2.0 at 44100, 48000 and 96000 Hz. One to three ordered mono f32le buffers, 515 and 571 frames, zero gap of one frame and optional 19/37 margins. Eight refusals per rate. Offline reference only, full native render, host creates tracks. No commercial DAW or listening tests.

[Direct stem input](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_windows.py receive_selected, clap/check_window_placement.py check_direct via check_cast_trio_recall.mjs --sparse-takes-only with CLAP 0.2.0 at 44100 and 96000 Hz. No base take. Four absolute ranges, solo and pair matched full export, unrequested PCM omitted. Eight final-part failures per rate refused including missing, short, oversized and bit changes. Offline reference only, full native render, no commercial DAW or listening tests.

[Selective PCM delivery](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/render_reclock.mjs writePublishedWindows optional voiceIds and clap/receive_windows.py placement. clap/check_window_placement.py via check_cast_trio_recall.mjs --sparse-takes-only with CLAP 0.2.0 at 44100 and 96000 Hz. Full/solo/pair PCM 6168/2056/4112 bytes excluding JSON over 514 frames. Same placement, selection and folder mismatches refused. Full native render and metadata remain. Offline reference without commercial DAW or listening tests.

[Voice-specific take edits](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_windows.py voice_ids on PlacementTarget.begin and receive_placed, replace_voices for independent PCM edits. clap/check_window_placement.py via check_cast_trio_recall.mjs --sparse-takes-only with CLAP 0.2.0 at 44100 and 96000 Hz. Selected one/two of three, retained disjoint edits before and during verification, rejected overlap after undo and invalid edits. All stems still transferred and verified. Host reports edits, offline reference without commercial DAW or listening tests.

[Contiguous take edits](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_windows.py optional join_adjacent in PlacementTarget.begin and receive_placed. clap/check_window_placement.py via check_cast_trio_recall.mjs --sparse-takes-only with CLAP 0.2.0 at 44100 and 96000 Hz. Three contiguous parts 17+128+112 matched one 257-frame take byte for byte with 0/32/128-frame fades. One unselected frame retained before the next 257 frames. One verified delivery only, default per-part, offline reference without commercial DAW or listening tests.

[Host-controlled take fades](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_windows.py receive_placed and PlacementTarget.begin optional fade_frames, clap/check_window_placement.py via check_cast_trio_recall.mjs --sparse-takes-only with existing CLAP 0.2.0 at 44100 and 96000 Hz. 257/513-frame spans, 32/128-frame raised cosine edges matched independent sine squared weights, exact endpoints, interiors, gaps and unchanged voices. Default direct replacement, invalid lengths refused. Offline reference, no phase alignment, real DAW or listening evaluation.

[Pending take edits](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_windows.py PlacementTarget, clap/check_window_placement.py via check_cast_trio_recall.mjs --sparse-takes-only with existing CLAP 0.2.0 at 44100 and 96000 Hz. Held verified PCM before publication and rejected late results after edit, undo, cancellation and supersession. Duplicate and wrong receipt checks passed. Host must notify changes. Offline reference only, no commercial DAW, real-time or listening test.

[Sparse take placement](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/receive_windows.py receive_placed, clap/check_window_placement.py via check_cast_trio_recall.mjs --sparse-takes-only with existing CLAP 0.2.0. Repeated tickets 2/3 and 5/6, two /5 takes, reversed three-voice targets, 257+513 frames placed at 44100 and 96000 Hz. Gaps and edges exact, 5 refusals per rate. Host chooses base. No crossfade, DAW, latency or listening test.

[Isolated take exports](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/render_reclock.mjs writePublishedWindows, clap/receive_windows.py optional receiptSha256. check_cast_trio_recall.mjs --destination-only and --source-swap-only existing CLAP 0.2.0. Two ticket 1 deliveries, 48 kHz 3x6000, only lower changed. Swapped folders, altered lower plus matching hash and pre-export mutation refused. Legacy 44.1 kHz receiver passed. Trusted offline examples only, no sender authentication, commercial DAW or listening test.

[Native delivery receipts](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/play_stored_cast.mjs publicationId and requestIds, clap/render_reclock.mjs renderPublishedWindows and receivePublishedWindows, clap/receive_windows.py independent receipt and clock checks. check_cast_trio_recall.mjs --source-swap-only existing CLAP 0.2.0, repeated 44100 Hz 3x5512 output and two sparse frames, ID-only and stem substitution refused in Python, ticket, job, order and byte mismatch refused in Node. Trusted offline example, no sender authentication, DAW or listening test.

[Published intervals](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/play_stored_cast.mjs publishWithSources report.intervals. check_cast_trio_recall.mjs --source-swap-only with existing CLAP 0.2.0. Simultaneous middle/lower return and loss in both directions, only final retry tickets 5/9, sparse 10/11 separate clocks, denied lower preserved history. 44100 Hz 3x5512 float samples identical. Offline reference only, no commercial DAW, latency or listening test.

[Published voice sources](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/play_stored_cast.mjs publishWithSources, bank-loss-opt-in-required. check_cast_trio_recall.mjs --interrupt-recovery-only with existing CLAP 0.2.0. Interrupted recovery with lower fallback enabled, rejected consumer preserved history, sparse delivery and source restoration. 44100 Hz 3x5512 float samples identical for stored and restored. Offline only. No commercial DAW, latency or listening test.

[Interrupted recovery](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/play_stored_cast.mjs createWindowDestination preserves bank loss policy until first publication and records a disconnect while draining cancelled work. check_cast_trio_recall.mjs --interrupt-recovery-only /5 held terminal error and successful replies, denied lower fallback after supersession, cancelled fragment 2, 3 voices exact at 48 kHz 257 host frames and 96 kHz 514 host frames, retired cancel ignored. Offline control thread only, no commercial DAW or listening test.

[Active worker recovery](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/play_stored_cast.mjs createWindowDestination player.recover. check_cast_trio_recall.mjs --destination-only with existing CLAP 0.2.0. Active Python exit 23, uncommitted seek excluded, 5511 host frames at 44.1 kHz replayed on tickets 1-3, original 5998 frames at 48 kHz exact. Sparse 7+8 recovered after denied fallback. Explicit offline transport recovery, no real DAW, audio deadline or listening test.

[Worker exit isolation](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/paired_worker.mjs openWindowWorker, check_paired_worker.mjs exit/timeout/close/protocol/tickets, check_cast_trio_recall.mjs --destination-only with CLAP 0.2.0. Stalled old Python child terminated during replacement request and after acceptance. New 3x6000 frames at 48 kHz and next 96 kHz seek with 6001 source frames matched revised archive. Control thread only, no automatic retry, commercial DAW or listening test.

[Playback destination handoff](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/play_stored_cast.mjs createWindowDestination. check_cast_trio_recall.mjs --destination-only with existing CLAP 0.2.0 binaries. Two /5 archives, lower pitch -20 to +65 cents, wrong pin/approval/greeting rejected without retiring current session. Held and queued seeks retired, stale and duplicate publication refused, 3x6000 output samples exact at 48 kHz. Synchronous control-thread handoff only, host owns delivered audio and process lifetime. No commercial DAW, deadline or listening test.

[Archive verification reads](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/phoneme-window/read_cast.mjs same descriptor size check and bounded snapshot, simulated changed size both directions refused. examples/sdk/offline-singing/cast_worker.py _project_digest 64 KiB buffer. check_cast_preflight.py check_project_errors and check_stem_scope, check_cast_fallback.py and check_cast_trio_recall.mjs --native-reclock-only /5 CLAP 0.2.0 passed. Three voices, each of three warm requests scanned 1868742 bytes once, same-size final byte mutation stopped batch, next request reloaded, PCM exact. No physical I/O, memory peak or latency claim.

[Archive decode costs](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/cast_worker.py read_bundle and examples/sdk/phoneme-window/cast_fallback.py. check_exit_worker.py --trace-cost via check_cast_trio_recall.mjs --native-reclock-only /5 existing CLAP 0.2.0. Archive decodes 3/3/3/3 to 3/0/0/0, cached payload 1854768 to 1391775 bytes. Three rates exact. check_cast_recall.py cache metadata, PCM mutation, omission, reorder and same-size archive rejection. check_cast_preflight.py check_project_errors and check_stem_scope passed. check_cast_recall.py default and --profiled-state passed including off-window PCM drift and 11 recall combinations. check_cast_recall.mjs updated stale expectation for failed alias eviction and verified subsequent reuse. No total memory, latency or listening measurement.

[Isolated stem costs](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/phoneme-window/cast_fallback.py isolated validation via examples/sdk/offline-singing/negotiate.py, cast_worker.py reuses decoded stored stem. check_exit_worker.py --trace-cost and check_cast_trio_recall.mjs --native-reclock-only /5 CLAP 0.2.0. 7/8/7/8 frames, before and after render calls 2/0/0/0, cached live PCM 925920 bytes unchanged. Unused mix 231480 frames per request to zero, all three rate comparisons passed. check_negotiation.py validation and check_cast_fallback.py passed. No latency, total memory or listening measurement.

[Direct worker ranges](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/play_stored_cast.mjs createWindowSession.renderRanges, check_cast_trio_recall.mjs --native-reclock-only /5 same CLAP 0.2.0 binaries as nativeReclock. First requests 7 and 8 frames without gap, 2 isolated host frames at 44.1/96/48 kHz requested 4/4/2 source frames per voice with interpolation. Three native stems matched whole slices. Supersession, changed and denied sources and retained anchor verified. Request extents only, no synthesis cost or listening claim.

[Native partial output](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/render_reclock.mjs renderReclockParts, check_cast_trio_recall.mjs --native-reclock-only /5 using same CLAP 0.2.0 binaries as nativeReclock. 44100/96000/48000 Hz 3 voices including stored lower, 5 parts per rate at block 193 joined byte-exact to full 70515 float samples, two isolated frames per rate exact. Unordered, overlapping, out-of-group and disallowed requests rejected. Output slicing only. No commercial DAW, deadline or listening test.

[Native stem output](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/render_reclock.mjs, check_cast_trio_recall.mjs --native-reclock-only /5. Existing CLAP 0.2.0 binaries SHA256 host.exe 3c2eb9d9e32408995564298e332fd3ea42150927d17173cb45835cfcb33b2f71 and voice.clap 766a56dc4123b40b63825d8d15dbcab42df824ceb10bb5aa158f2ffb762cbe02. Three voices including stored lower. 44100/96000/48000 Hz output 5511/11996/5998 frames each. 70515 f32le samples matched independent linear interpolation and 128 vs 257 blocks. Shifted interval, disallowed stem and altered joined audio refused. Offline only, no rebuild, commercial DAW or listening test.

[Host rate changes](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/play_stored_cast.mjs createWindowSession.reclock, check_cast_trio_recall.mjs --independent-banks-only /5 tickets 70-86. Three voices, host 48/44.1/96/48 kHz, rejected seek and rate request, superseded request, receipts rejoined and 5998 source frames exact on return. Offline host addressing only. No resampling, DAW, deadline or listening test.

[Persistent seek permissions](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/stored_voice_policy.mjs shared by play_stored_cast.mjs and clap/paired_worker.mjs. check_cast_trio_recall.mjs --independent-banks-only /5 tickets 61-69 late loss, denied packet and group, restored PCM exact and accepted seek history retained. --reconnect-banks-only and check_paired_worker.mjs passed. Control thread examples only. Direct archive reads unchanged. No DAW, deadline or listening test.

[Per-voice archive permission](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/paired_worker.mjs renderWindowGroup storedVoiceIds host restriction. check_cast_trio_recall.mjs --reconnect-banks-only /5 opposite registration changes in both directions, 2 pitch edits, tickets 3-5, 6000 frames exact at 48 kHz, denied replacement and no opt-in refused. check_paired_worker.mjs simulated late loss and list validation. No SDK API or ABI change, DAW or listening test.

[Reconnect bank policy](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/paired_worker.mjs renderWindowGroup checks retryOnBankLoss on reconnect and reports bankChanges. Focused check_cast_preflight.mjs archive section with check_exit_worker.py --exit-ticket: /4 actual guest loss and return 2x18000 at 48 kHz exact, no opt-in, wrong bank pin and archive refused. check_paired_worker.mjs simulated post-greeting loss and transport tests passed. No resampling, SDK API or ABI change, DAW or listening test.

[Window reconnect](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/paired_worker.mjs renderWindowGroup dedicated worker. Focused check_cast_preflight.mjs archive section with check_exit_worker.py --stall-ticket 2: /4 18s response limit, original child exited first, replacement tickets 3 and 4, exact 2x18000 frames at 48 kHz. check_paired_worker.mjs passed retry bounds, scheduled late response, cancellation, wrong ticket and mocked registration rejection. No resampling, SDK API or ABI change, DAW or listening test.

[Window cancellation](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/play_stored_cast.mjs createWindowSession. check_cast_trio_recall.mjs --independent-banks-only /5 at 96 kHz transport, cancellation on retry, queued seek superseded, two unstable groups refused, three recoveries 3x6000 source frames exact at 48 kHz. Focused check_cast_preflight.mjs /4 simulated wrong ticket and disconnect while draining. Host owns timeout. No resampling, SDK API or ABI change, DAW or listening test.

[Grouped transport receipts](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/play_stored_cast.mjs renderWindowsWithReceipts. check_cast_trio_recall.mjs --independent-banks-only /5 96 kHz split: three groups accepted incl. two whole retries, two OSTFP replacements refused at fragment and retry. Receipt reassembly and 44.1 kHz packet-only regression exact vs 3x6000 frames at 48 kHz, no new renders tickets 21–40. No resampling, SDK API or ABI change, DAW or listening test.

[Stored project errors](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/cast_worker.py stored-project-* diagnostic codes. check_cast_trio_recall.mjs --independent-banks-only /5 bank conflict and same-size project replacement, missing file, recovery. 13 accepted 3x6000 windows at 48 kHz exact and 5 rejected without renders. check_cast_preflight.py check_project_errors covered cold and warm reads, simulated permissions, size and invalid ZIP. No resampling, SDK API or ABI change, DAW or listening test.

[Hybrid bank mismatch](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/phoneme-window/cast_fallback.py and examples/sdk/offline-singing/cast_worker.py discard hybrid stems by committed alias and drop the bundle on digest mismatch. check_cast_trio_recall.mjs --independent-banks-only /5: 10 accepted 3x6000 windows at 48 kHz exact, 1 rejected no PCM. Ticket 12 renders 2 to 0, 13 only middle. check_cast_preflight.py check_stem_scope shared active and absent aliases plus focused /4 session passed. No resampling, SDK API or ABI change, DAW or listening test.

[Independent banks](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/phoneme-window/cast_fallback.py keeps one local stem per voice in the reviewed hybrid cache across temporary absence. examples/sdk/offline-singing/check_cast_trio_recall.mjs --independent-banks-only /5 7 windows at 34000, 3x6000 frames 48 kHz exact, calls 5 to 3. check_cast_preflight.py check_stem_scope and focused /4 persistent session including digest refusal passed. No resampling, SDK API or ABI change, DAW or listening test.

[Hybrid stem reuse](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/cast_worker.py and examples/sdk/phoneme-window/{cast_fallback,xsampa_host}.py share exact local stems across reviewed route changes. check_cast_preflight.py + check_cast_preflight.mjs same six /4 requests 1/1/0/0/0/1 renders (5 to 3), five accepted 2x18000 frame windows exact at 48 kHz. Scope, command and job exclusions tested. check_cast_hybrid.py both directions, stale archive and request rejection passed. No resampling, SDK API or ABI change, DAW or listening test.

[Hybrid source session](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/play_stored_cast.mjs createSeekSession. check_cast_preflight.py + check_cast_preflight.mjs + check_exit_worker.py --trace-archive one /4 worker, lower missing, returned, repeated, missing, digest mismatch, returned. 1/2/0/1/0/1 renders, 3 lower source changes, 5 accepted windows 2x18000 frames at 48 kHz exact. Cancellation and supersession tested. No resampling, SDK API or ABI change, DAW or listening test.

[Hybrid batch receipt](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/play_stored_cast.mjs prepareSeek.acceptWithReceipt. check_cast_preflight.py + check_cast_preflight.mjs + check_exit_worker.py --trace-archive verified /4 hybrid 48/96 kHz transport batch. Lead rendered 1/0/0 times, lower stored, independent 48 kHz packets exact. False stored mode rejected. No resampling, SDK API or ABI change, DAW or listening test.

[Batch OSTFP recall](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/bake_preview.mjs bakeReviewedTake uses the local engine to bake the full score, checks the audition via independent Node reader. check_cast_preflight.py and check_cast_preflight.mjs batch /4 two voices stored without worker, registered guest loss, wrong digest rejected, local recall and seek matched 18000 frames each at 90000 and 21000 (48 kHz). CLI smoke passed. No SDK API or ABI change, DAW or listening test.

[Batch singer retry](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/cast_receiver.mjs retryCastSingers accepts host-selected replacements for multiple rejected voices together. check_cast_preflight.py and check_cast_preflight.mjs engine rejection plus language restriction, sequential vs batch, both input orders and 6 invalid batches. Matched cast review and independent 2 x 18000 frames from frame 90000 at 48 kHz. No SDK API or ABI change, DAW or listening test.

[Host singer retry](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/cast_receiver.mjs retryCastSinger checks an explicit host selection after a refusal. check_cast_preflight.py and check_cast_preflight.mjs manual IPA ɑ rejected on limited, guest retry matched guest X-SAMPA A for 2 x 18000 frames from frame 90000 at 48 kHz. Lower PCM unchanged, 8 invalid retries rejected. No SDK API or ABI change, DAW or listening test.

[Manual notation retry](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/cast_receiver.mjs retryCastNotation manual event IPA replacement in a new preflight. check_cast_preflight.py and check_cast_preflight.mjs passed 2 to 1 to 0 issues, immutable original, exact corrected fixture, two voices at 48 kHz matched 18000 frames each from 21000 and 90000. Nonzero s and ɯ across pickup and tempo fixture. No SDK API or ABI change, DAW or listening test.

[Notation preflight](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/cast_receiver.mjs derives notation errors from the source. check_cast_preflight.py and check_cast_preflight.mjs passed 45 Python X-SAMPA mappings and rejected 45 mismatches plus 7 invalid reports. Two unmapped voices. Separate mixed.ostf probe with namespace example.v1 on s.lead stopped before negotiation. Conversion only. No SDK API or ABI change, DAW or listening test.

[Timed phoneme checks](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/cast_receiver.mjs checks timed IPA and local X-SAMPA against per-unit languages. check_cast_preflight.py + check_cast_preflight.mjs rejected 8 inconsistent replies. Lead A to i with unchanged text and pronunciation, new IPA variant, stale review rejected, lower 18000 frames exact at 48 kHz. No SDK API or ABI change, DAW or listening test.

[Mixed pronunciation diagnostics](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/play_stored_cast.mjs error.pronunciationIssues in saved order with pinned lyric labels. check_cast_trio_recall.mjs --shared-timing-recast-only and --shared-recast-only en/es/ja policy errors 3 then 2, restored inventory warm 0 renders, 3x6000 PCM and JSON equal cold. No SDK API or ABI change, DAW or listening test.

[Persistent preflight](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/cast_receiver.mjs and play_stored_cast.mjs report preflight bank and pronunciation issues for candidate routes. clap/paired_worker.mjs keepOnPronunciationBlock and keepOnBankMismatch opt-ins. check_cast_trio_recall.mjs --shared-timing-recast-only and --shared-recast-only: 2 voices on mismatched mid bank, 1 manually blocked ja IPA event, zero rejected render calls, corrected retry 2 renders, cold 3x6000 PCM and JSON exact. check_paired_worker.mjs default and malformed rejection closure passed. No SDK API or ABI change, DAW or listening test.

[Persistent bank invalidation](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/cast_worker.py evicts the affected last-committed route on bank digest mismatch. clap/paired_worker.mjs opt-in keepOnBankMismatch. check_cast_trio_recall.mjs --shared-timing-recast-only and --shared-recast-only: same-size wrong file rejected before synthesis, prior take retained, 2 affected stems rendered and 1 reused on restoration, cold 3x6000 PCM and JSON exact. --shared-recovery-only and check_paired_worker.mjs passed. No SDK API or ABI change, DAW or listening test.

[Persistent recast](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/paired_worker.mjs openRecoveryWorker keeps one serial worker per registration set. check_cast_trio_recall.mjs --shared-timing-recast-only and --shared-recast-only using check_exit_worker.py --count-renders verified /4 and /5 engine calls 3 initial, 1 lower reassignment, 0 repeated after useStored, capability queries excluded. Cold 3x6000-frame PCM and export matched. check_paired_worker.mjs cancellation, rejection and close passed. No SDK API or ABI change, device latency, DAW or listening test.

[Recast packet references](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/cast_receiver.mjs and play_stored_cast.mjs use negotiated ostfpcm1-sha256/1 references for unchanged reviewed recast voices. check_cast_trio_recall.mjs --shared-timing-recast-only and --shared-recast-only verified one full and two referenced 6000-frame stems, full-transfer JSON identity and two invalid references refused per format. Transport only, no engine computation savings claimed. No SDK API or ABI change, DAW or listening test.

[Shared bank recast](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/cast_receiver.mjs accepts complete post-change languagePolicies for /4 and /5 with null original policies. check_cast_trio_recall.mjs --shared-timing-recast-only and --shared-recast-only verified manual five-language inventories, unchanged middle and lead, lower moved from alto to mid, boundary or pitch receipts preserved, new archive and local 3 x 6000 frames matched. --shared-recovery-only passed. No automatic pronunciation, public SDK API or ABI change, DAW or listening test.

[Shared bank recovery](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/phoneme-window/cast_routes.py and offline-singing/cast_worker.py resolve shared aliases once per pass. play_stored_cast.mjs rejects incomplete shared-bank diagnostics before retry. check_cast_routes.py verified independent equal-digest paths, per-voice bindings and 12000-frame mix. check_cast_trio_recall.mjs --shared-recovery-only verified /5 partial reports, 2/3/1/0 missing voices and same-worker restoration with 3 x 6000 matching frames. No SDK API or ABI change, device, DAW or listening test.

[Two-bank confirmation](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/play_stored_cast.mjs OSTF_BANK_CONFIRMATION_CONFLICT reports both attempts. check_review_archive.mjs --bank-conflict-only with and without --pitch: /4 and /5 two independent formant banks, three conflicting greetings and one conflicting render per format retained both 5000-frame stems. Confirmed double loss selected stored, available spare matched local. check_paired_worker.mjs passed. Reference host only, no SDK API or ABI change, DAW or listening test.

[Late bank loss](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/cast_worker.py delays pinned file-bank cache publication until recheck. play_stored_cast.mjs uses one explicit spare to confirm a missing-bank response. check_review_archive.mjs --recast-bank-only with and without --pitch and check_exit_worker.py --hold-before-commit verified /4 and /5 loss after PCM calculation, prior source retained without spare, changed digest refused, fresh confirmation and return to local. check_paired_worker.mjs and check_cast_recall.py --profiled-state passed. No continuous monitoring, SDK API or ABI change, DAW or listening test.

[Recast bank return](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/play_stored_cast.mjs and clap/paired_worker.mjs opt-in onMissingBank stored. check_review_archive.mjs --recast-bank-only with and without --pitch verified two loss/return cycles for a replacement formant-bank/1 on /4 and /5. Both voices matched 5000 source frames and adjacent host reads at 44.1/96 kHz. Unknown route, stale pin and forged transport loss rejected. check_paired_worker.mjs and check_cast_recall.py --profiled-state passed. Greeting only, no automatic watching, SDK API or ABI change, DAW or listening test.

[Recast export](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/play_stored_cast.mjs exportRecast and bake_preview.mjs /2 digest check. check_review_archive.mjs --recast-only with and without --pitch and check_cast_recall.py --profiled-state: separate restore_cast.mjs processes matched accepted stored and cold local PCM for both voices (231480 frames /2, 5000 each /4 and /5), crossed /4 and /5 original versus replacement archive pairs refused. Reference host only. No SDK API or ABI change, DAW or listening test.

[Reviewed archive recast](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/{cast_receiver,play_stored_cast,clap/paired_worker}.mjs reviewed /4 and /5 recovery recast. check_review_archive.mjs --recast-only with and without --pitch: language inventory refusal, 102000 to 103500 boundary, /5 two pitch points, cancellation, preflight timeout and fresh spare, 5000-frame lead preserved, 257-frame lower change and rollback. check_cast_pitch_batch.mjs offline --singer-only, check_paired_worker.mjs and check_cast_recall.py --profiled-state passed. Manual IPA policies only. No /3 recast, SDK API or ABI change, DAW or listening test.

[Explicit archive recast](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/cast_receiver.mjs prepareArchiveRecast, play_stored_cast.mjs activeChange and clap/paired_worker.mjs change option. check_cast_recall.py --profiled-state / check_stored_state.mjs verified /2 host lower voice replacement after unregistered route, silent primary to spare, 2x257 frames at 48 kHz matched separate process, unrelated ID and off-window byte drift rejected, stored reset. check_paired_worker.mjs passed. Temporary one-voice selection only, no edited state transfer, SDK API or ABI change, DAW or listening test.

[Recovery resources](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/play_stored_cast.mjs error.recovery maps host routes to rejected voices. check_cast_recall.py --profiled-state / check_stored_state.mjs verified no dispatch for missing pin-bound bank, stale version, singer ID or unexpected model dependency. Removed or changed file after greeting kept approved 48 kHz stored playback without retry. Duplicate and unknown voices refused normalization. No SDK API or ABI change, commercial model, DAW or listening test.

[Queued recovery](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/paired_worker.mjs createRecoveryRunner retains one pending launch and reports startupStage queue or hello. check_cast_recall.py --profiled-state / check_stored_state.mjs: IPC-held child, two queued startup expirations and 32 cancellations settled before release without a launch, ticket 74 after exit matched both 257-frame packets at 48 kHz. check_paired_worker.mjs passed. Offline example only. No SDK API or ABI change, DAW or listening test.

[Recovery process cleanup](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/clap/paired_worker.mjs createRecoveryRunner serializes direct children per runner. check_cast_recall.py --profiled-state verified 9 closed, peak 1, timeout, mismatch, abnormal exit, replacement and spare. check_paired_worker.mjs verified pipe destruction on cancellation with 0 or 1 reply. No process tree, real DAW, listening, public SDK API or ABI change.

[Recovery startup](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/play_stored_cast.mjs supports async hello(signal) and separate startupTimeoutMs. check_cast_recall.py --profiled-state and check_stored_state.mjs verified host termination of a silent Python child at a controlled 25 ms limit, one score dispatch to a lazy spare, late greeting rejection, cancellation and mismatch refusal. Not a latency benchmark, DAW or listening test. No public SDK API/ABI change.

[Independent retry connection](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/play_stored_cast.mjs accepts retry.timeoutMs. check_cast_recall.py --profiled-state with check_stored_state.mjs checkDualRecovery passed with two independent processes running the same Python engine, controlled primary delay and separate 15/90000 ms limits. Both 48 kHz two-voice packet groups matched the approved take. Late primary ignored after return to storage. No startup timing, different engines, device or listening test or SDK API/ABI change.

[Recovery timeout](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/play_stored_cast.mjs createCastRecovery supports per-exchange timeout, AbortSignal and one optional retry. check_cast_recall.py --profiled-state with check_stored_state.mjs passed controlled 15 ms stalls, double timeout, retry, rejection, cancellation, late success and existing two-voice 48 kHz continuity. No device deadline, commercial DAW or listening test, no public SDK API/ABI change.

[Stored-to-local recovery](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/play_stored_cast.mjs createCastRecovery switches the verified saved audition as a group. check_cast_recall.py --profiled-state and check_stored_state.mjs passed two-voice 257+257 frame continuity across a live Python reply at 48 kHz, 44.1/48/96 kHz transport source packet parity, bad replies, controlled late completions and return to storage. No commercial DAW, realtime deadline or listening assessment, no SDK API/ABI change.

[Independent recall checks](../examples/sdk/offline-singing/cast-recall.md) · Windows x64 Node 24.19.0 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/offline-singing/play_stored_cast.mjs assessCastRecall separates material availability, verified playback and automatic fallback. check_cast_recall.py --profiled-state with check_stored_state.mjs passed 11 combinations and 2 identity refusals, fresh and stored two-voice PCM at 48 kHz. No commercial DAW, device or listening test or public SDK API/ABI change.

[Preview resources](../examples/sdk/singing/refresh.md) · Windows x64 CPython 3.12.14 Node 24.19.0 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/singing/preview_resources.mjs, preview_runner.mjs, preview_host.mjs and refresh.py --bind-resources compare offline-render-profile/1 and per-track offline-singer/1. check_preview_host.py and check_preview_host.mjs rejected 8 changes using examples/sdk/offline-singing/alto.formants.json identities and stand-in PCM. check_preview_runner.py passed 7 reuse hits with source checks. No full runtime identity, external bank synthesis, DAW, listening or public API/ABI change.

[Preview reuse](../examples/sdk/singing/refresh.md) · Windows x64 CPython 3.12.14 Node 24.19.0 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/singing/preview_runner.mjs opts into last-take reuse via preview_host.mjs and preview_window.mjs. check_preview_runner.py and check_preview_burst.mjs verified 7 hits with no Python launch, 4 rate changes matching fresh PCM and misses for track order, singer and score edits. check_preview_host.py, check_preview_cache.py and check_preview_window.py passed. Fixed engine/settings only, no CPU, realtime, DAW or listening measurements, no SDK API or ABI change.

[Preview bursts](../examples/sdk/singing/refresh.md) · Windows x64 CPython 3.12.14 Node 24.19.0 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/singing/preview_runner.mjs retains one active child and only the latest waiting request. check_preview_runner.py with check_preview_burst.mjs measured 6 consecutive calls down from 6 launches to 1, 64 replacements during rendering launched one additional child, peak 1 per runner, snapshot and 44.1 kHz full PCM parity. check_preview_host.py passed. No CPU benchmark, realtime, DAW or listening test or public SDK API/ABI change.

[Preview worker cancellation](../examples/sdk/singing/refresh.md) · Windows x64 CPython 3.12.14 Node 24.19.0 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/singing/preview_runner.mjs manages direct refresh.py --voice-progress children. check_preview_runner.py and check_preview_runner.mjs observed SIGTERM after voice one for manual stop and replacement, exact replay, edited 44.1 kHz full parity, 24 kHz timing, launch and render failure recovery and cleanup. check_preview_host.py and check_recast.py passed. Fresh Python per job, cached Node mix. No CPU benchmark, realtime, DAW or listening test, no SDK API or ABI change.

[Preview request order](../examples/sdk/singing/refresh.md) · Windows x64 CPython 3.12.14 Node 24.19.0 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/singing/preview_host.mjs gates refresh.py --request-id results. check_preview_host.py and check_preview_host.mjs exercised parallel CLI jobs with controlled delivery, 5 reports, 3 accepted 44.1 kHz mixes equal full conversion, stale/duplicate/cancel and retry after score/singer/WAV mismatches. check_recast.py and check_preview_cache.py passed. One serialized offline host per mix, cancellation discards results only. No SDK API or ABI change, DAW or listening test.

[Saved mix cache](../examples/sdk/singing/refresh.md) · Windows x64 CPython 3.12.14 Node 24.19.0 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/singing/preview_window.mjs createPreviewCache compares verified saved takes and includes sinc margins. check_preview_cache.py and check_preview_cache.mjs verified 42 updates against full PCM at 24/44.1/48/96 kHz including skipped edits, boundary probes and rate reset, 4 mismatched pairs rejected. check_preview_window.py passed. Whole WAV read and full result copy, offline only, no public SDK API or ABI change, listening or DAW test.

[Saved preview windows](../examples/sdk/singing/timed-ipa.md) · Windows x64 CPython 3.12.14 Node 24.19.0 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/singing/refresh.py binds PCM16LE for project_timing.mjs and preview_window.mjs. check_preview_window.py verified 36 adjacent windows and 4 seeks against full saved mix conversion at 24/44.1/48/96 kHz, 400 scalar comparisons within one PCM unit and 5 rejections. check_project_timing.py and check_timed_edits.py passed. Offline only, no native higher-rate synthesis, listening or DAW test, no public API or ABI change.

[Host timing](../examples/sdk/singing/timed-ipa.md) · Windows x64 CPython 3.12.14 Node 24.19.0 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. sdk/python/src/ostf_sdk/_singing.py and examples/sdk/singing/refresh.py retain ticks and scoreClock. examples/sdk/singing/project_timing.mjs uses examples/sdk/offline-singing/score_clock.mjs. check_project_timing.py passed 12 schedules at 24/44.1/48/96 kHz and 4 rejections. check_timed_edits.py passed. check_fractional_clock.compare_clocks matched 12034 duet and dense ticks at 48 kHz. Timing only, no PCM conversion, DAW or listening test, no public API or ABI change.

[Timed voice edits](../examples/sdk/singing/timed-ipa.md) · Windows x64 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/singing/refresh.py returns timedUnits and per-voice timedIpa phonemes and pitchCurve with derived points from sdk/python/src/ostf_sdk/_singing.py. examples/sdk/singing/check_timed_edits.py passed 8 full mix comparisons at 24 kHz, isolated IPA, timing and pitch edits, metadata reuse, diagnostic recovery and 48 kHz request comparison on exact boundaries. check_recast.py and check_timed_nasal_pitch.py passed. No public API or ABI change, external audio, listening or DAW test.

2026-12-22 · [Timed IPA preview](../examples/sdk/singing/timed-ipa.md) · Windows x64 CPython 3.12.14. Voice-specific lead-in and pitch, 24/48 kHz timing probe. No listening or DAW test.

2026-12-22 · [Step tempo preview](../examples/sdk/singing/tempo.md) · Windows x64 CPython 3.12.14, 24 MIDI gates and 94200 PCM frames, no ramps or DAW test.

2026-12-22 · [Host vowel links](../examples/sdk/singing/vowel-links.md) · Windows x64 CPython 3.12.14. Two voices, pitch from PCM, edit and window checks. No DAW or listening test.

2026-12-22 · [Node candidate reader](../examples/sdk/phoneme-window/receiver.md) · [Contextual nasal](../examples/sdk/singing/nasal-context.md) · Windows x64, six selections, two nasal windows and exact PCM across three same-pitch subdivisions in both timbres. No DAW or listening test.

2026-12-22 · [Moraic nasal](../examples/sdk/singing/nasal.md) · Windows x64 CPython 3.12.14, ɴ and two kana, connected vowels, rest silence and MIDI lyric count. Listening pending.

2026-12-22 · [Affricates](../examples/sdk/singing/affricates.md) · Windows x64 CPython 3.12.14, tied IPA tokens, four kana and two timbres. Listening pending.

2026-12-22 · [Fricatives](../examples/sdk/singing/friction.md) · Windows x64 CPython 3.12.14, /ɕ ç ɸ/, six kana and two timbres. Listening pending.

2026-12-22 · [Tap and kana](../examples/sdk/singing/tap.md) · Windows x64 CPython 3.12.14, 44 additional kana, two timbres, 60 vowel tails. Listening pending.

[Voice cache](../examples/sdk/singing/refresh.md) · Windows x64 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. examples/sdk/singing/refresh.py caches unrounded voices from sdk/python/src/ostf_sdk/_singing.py at 24 kHz and reports voiceWindows. examples/sdk/singing/check_recast.py verified 8 two-voice full PCM comparisons, zero unchanged voice calls, rollback, --track-singer argument routing and 3 rejections. check_refresh.py and check_breath_edits.py passed. No public API or ABI change, new CLI WAV, DAW, listening or realtime test.

2026-12-22 · [Incremental singing preview](../examples/sdk/singing/refresh.md) · Windows x64 CPython 3.12.14, automatic selection in an independent-attack example host. 16 full PCM comparisons.

2026-12-22 · [PCM windows](../examples/sdk/singing/window.md) · Windows x64 CPython 3.12.14, two phase modes and raw PCM splice. Caller selects the affected interval.

2026-12-22 · [Voiced stops and independent attacks](../examples/sdk/singing/voiced.md) · Windows x64 CPython 3.12.14, /b d ɡ/, optional phase reset, full render only. Listening pending.

2026-12-22 · [Stop consonants](../examples/sdk/singing/stops.md) · Windows x64 CPython 3.12.14, /p t k/ and 26 single kana, 8-note melody. Listening pending.

2026-12-22 · [Voiced consonants](../examples/sdk/singing/sonorants.md) · Windows x64 CPython 3.12.14, /m n l/ attacks distinguished in PCM. Listening pending.

[Breath release](../examples/sdk/singing/breath.md) · Windows x64 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc + local edits. sdk/python/src/ostf_sdk/_singing.py anchors 24 kHz release air to track and absolute frame. Rebuild enabled breath caches. examples/sdk/singing/check_breath_edits.py measured 16 edits (+/-25 frames, warm/bright, n/linked vowel, 40/180 ms) with 480-frame air correlation above 0.99996, exact partial PCM and undo. Singer changes warm to bright to bright to warm rendered 95100/0/95100 frames with full PCM parity. check_breath, check_breath_threshold, check_linked_breath, check_nasal_split and check_refresh passed. No listening, DAW or 48 kHz verification in this run. No public API or ABI change.

Windows x64 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc plus edits. sdk/python/src/ostf_sdk/_singing.py scales preview breath amount with continuous vowel duration from 60 to 80 ms. examples/sdk/singing/check_breath_threshold.py 64 PCM comparisons at 24 kHz, 20/180 ms requests, two timbres. At 70 ms the wet-minus-dry RMS was 49.94-50.07 percent of the prior difference. check_linked_breath.py, check_breath.py, check_short_tail.py, check_nasal_split.py and check_refresh.py passed. No listening or DAW test.

Windows x64 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc plus edits. sdk/python/src/ostf_sdk/_singing.py limits release to final vowel across explicit links. examples/sdk/singing/check_linked_breath.py passed 18 cases with pitch, vibrato and dynamics, zero premature PCM differences, windows and undo exact. check_breath.py, check_early_release.py, check_nasal_split.py, check_vibrato_overlap.py and check_nasal_dynamics.py passed. No listening or DAW test.

2026-12-22 · [Breath release](../examples/sdk/singing/breath.md) · Windows x64 CPython 3.12.14, two phrase endings and two timbres, PCM replay. Listening pending.

2026-12-22 · [Phrase dynamics](../examples/sdk/singing/dynamics.md) · Windows x64 CPython 3.12.14, attack and release attenuation measured with vibrato. Listening pending.

[Vibrato](../examples/sdk/singing/vibrato.md) · Windows x64 CPython 3.12.14 develop 6fa7fc501af5b3f1d423edf9fa37a7a979de32fc plus edits. sdk/python/src/ostf_sdk/_singing.py multiplies overlapping vibrato ramps. examples/sdk/singing/check_vibrato_overlap.py passed, 325 ms m/n, two timbres at 4 and 8 Hz, 60 cents, 16 estimated PCM pitches within 0.644 cents and 32 matching windows. Non-overlap envelope samples exact at 6960 and 12000 frames after delay. check_vibrato.py, check_nasal_dynamics.py, check_dynamics.py and check_refresh.py passed. No listening or DAW test.

2026-12-22 · [Vibrato](../examples/sdk/singing/vibrato.md) · Windows x64 CPython 3.12.14, optional track controls, sustained D4 PCM, listening pending.

2026-12-22 · [Legato](../examples/sdk/singing/legato.md) · Windows x64 CPython 3.12.14, 10 joins within lyric alignments. Listening pending.

2026-12-22 · [Preview /s/ and /h/](../examples/sdk/singing/air.md) · Windows x64 CPython 3.12.14, 16 unchanged vowel tails. Listening pending.

2026-12-23 · [Timed X-SAMPA to WAV](../examples/sdk/phoneme-window/xsampa-host.md) · Windows x64 CPython 3.12.14, 12 events, two stems and mix identical, mixed notation reused both stems. With an explicit ipa-map/1, 4 approximations matched preview and only the lower voice was rebuilt. With ipa-choice/5 the second vowel candidate changed 49884 lower samples. Partial and fresh WAVs matched. A v1 boundary moved /s/ 4500 frames earlier across 120→60 BPM. Lead rebuilt and lower reused with fresh WAV equality. Explicit origin 12000 added 9000 silent frames. V3 lead gaps of 2000, 3600 and 1200 frames retained the lower voice. Pitch plans linked source and resolved notes. Both 160/320 ms vibrato starts stayed anchored to the vowel after the /s/ edit. A 62.5 ms delayed vowel crossed a tempo boundary. Four measured bend points were within 0.47 cents of the score. Pitch segments are clipped to each phone and note. No DAW or listening test.

2026-12-23 · [Timed IPA ↔ X-SAMPA](../examples/sdk/phoneme-window/timed-notation.md) · Windows x64 CPython 3.12.14 and Node 24.19.0, 8 events across 2 voices. Four unmapped events refused. No DAW or audio test.

2026-12-23 · [Phrase vibrato depth](../examples/sdk/offline-singing/phrase-depth.md) · Windows x64 CPython 3.12.14, 48 kHz, 4 phrases. PCM half-ranges of 0.193, 13.378 and 22.296 cents. Authored bend unchanged. Two routed voices measured 6.497 and 4.498 Hz. Lead pitch edit resumed at 156000 and matched fresh stems and mix. Seven onset cases included 350/500/800 ms vowels. Five active envelopes first moved one frame after 100/240/360 ms. No listening or DAW test.

2026-12-23 · [Singing PCM CLAP](../examples/sdk/offline-singing/clap/README.md) · Windows x64 C++17 host, optional org.ostf.example.offline-render/1 extension in 0.2.0. Both CPython worker results match OSTFP and standard state loading. The [approved OSTFP recall test](../examples/sdk/offline-singing/cast-recall.md) matched two isolated stems, a 9600-frame slice and bank recovery on Windows x64. Nine negative cases rejected. Optional --hybrid matched both isolated voices at [35000,44600) with either singer absent. Optional --reuse-hybrid matched seven 9600-frame requests with 1/0/0/1/0/0/1 synthesis calls, excluding capability checks. Invalid approval and cache receipts were rejected. [Worker benchmark](../../../../examples/sdk/offline-singing/bench_cast_seek.py) on Windows x64, one run each, median of seven warm 9600-frame hybrid seeks fell from 2121.94 to 1011.82 ms. The reader launched once instead of eight times. Archive SHA-256 and capability checks still run per request. The independent Node host tested live lead and stored lower, bad approval and invalid range. [Receiver](../../../../examples/sdk/offline-singing/cast_receiver.mjs) rejected 10 invalid handoffs. The C++17 CLAP --recall probe matched 983,520 samples over five stopped-load and seek passes at 48 kHz. The [persistent cast worker](../examples/sdk/offline-singing/cast-worker.md) changed one singer or bank at a time, reusing the other voice, and matched both 9600-frame slices on Windows x64. The [CLAP group example](../examples/sdk/offline-singing/clap/group.md) replaced two offline instances at 48 kHz and preserved both on two failed attempts (319,680 samples across four passes). The [two-engine session](../examples/sdk/offline-singing/voice-session.md) prepares a complete OSTFPCM1 group on the control worker. Windows x64 Node and CPython to independent C++17 CLAP playback matched 1,131,684 samples per voice and rejected stale completion. The [single-voice worker](../examples/sdk/offline-singing/clap/worker.md) exports OSTFPCM1 from a selected voice and a pinned profile or bank. Optional --start and --frames select absolute 48 kHz frames after full synthesis. Four windows matched byte for byte. [joinCast](../examples/sdk/offline-singing/cast-worker.md) assembled two 48 kHz synthesized stems before resampling. check_cast_worker.mjs matched the full lead at 44.1/48/96 kHz in a Windows x64 CLAP host and rejected eight invalid joins. [Approved OSTFP joins](../examples/sdk/offline-singing/cast-recall.md) matched both full stems for stored and hybrid playback in check_cast_recall.mjs. Seven rejected joins include an actual bank recovery despite identical PCM. The CLAP group test used the joined hybrid at 48 kHz. The optional local offline-render-profile/1 handshake (--pin-profile) compares the continuous.py source digest and pickup/nasal settings on requests, replies and reopen. Windows x64 check_cast_events.mjs --smooth-pickup-s rejected a real worker with identical cast but --anchor-pickup-s. No runtime or dependency pinning, OSTFP fallback or SDK ABI change. The host-only offline-cast-state/1 example stores an independently pinned JSON snapshot without PCM. check_cast_events.mjs launched restore_cast.mjs and a fresh worker for both edited scores. Both 231480-frame packets matched in saved lower-first order. A single altered PCM byte rejected the group. [State version 2](../examples/sdk/offline-singing/cast-worker.md) adds the exact cast digest and per-voice request IDs. check_cast_recall.py --stored-state compared the two-voice local render to independent Node and built TypeScript SDK playback of an approved offline-cast OSTFP without the bank. Both 231480 frames and [103501,108502) matched. Five refusals included a mix-only project, wrong archive pin and changed render identity. Version 1 remains synthesis only. inspectCastState reports route availability separately from validated playback. check_stored_state.mjs tested --on-missing-bank with a local pinned worker and removed alto file. Both archived packets matched. No output was created for a wrong approval, unknown route or mismatched bank pin. A simulated version change reported voicebank.version. This option operates only at open, before synthesis. check_cast_recall.py --profiled-state used examples/sdk/offline-singing/bake_cast.py with --smooth-pickup-s and --nasal-links. Windows x64 Node and CPython matched both 48 kHz voices over 231480 and 5001 frames. Changed engine digest and clock were refused by examples/sdk/phoneme-window/read_cast.mjs. Profiled --hybrid and --reuse-hybrid matched full local PCM across a seek, recovery and repeated bank loss. Unregistered routes, a different clock and simulated off-window PCM drift were refused before delivery. examples/sdk/offline-singing/check_cast_recall.py --profiled-state build/singing-clap-demo runs check_stored_state.mjs with clap/host.cpp --recall-rate. Windows x64 reference CLAP player, 2 voices after seek and repeated bank loss, exact whole vs isolated blocks 1/257/512 at 44.1/48/96 kHz, peak errors vs linear 1.94627e-8/0/0. On-time, late and cancelled handoffs passed. examples/sdk/offline-singing/cast_receiver.mjs savePreviewCastState offline-cast-state/3 saves pending shared boundaries separately. check_cast_events.mjs --smooth-pickup-s on Windows x64 Node and CPython reproduced both packets after a fresh restore_cast.mjs process for IPA and X-SAMPA M/s with the original score unchanged. Rejected a duplicate, changed tick, wrong score and missing event plan. examples/sdk/offline-singing/bake_preview.mjs now checks the /3 tick receipt and reopens the rendered project before exclusive output. Node --stored with built TypeScript SDK matched both voices without a singer for IPA and X-SAMPA M/s. A wrong tick failed on export and playback. Wrong project approval failed. check_cast_events.mjs with --smooth-pickup-s tested /3 --on-missing-bank and --hybrid-preview on Windows x64. X-SAMPA M/s with a registered missing alto bank matched both 48 kHz preview packets. Full local recovery ignored invalid archive approval. Both modes refused an unknown route, wrong bank digest or wrong archive approval. examples/sdk/offline-singing/check_cast_preflight.py tested offline-cast-preflight/1 with cast_worker.py --preflight and cast_receiver.mjs receiveCastPreflight. Windows x64 CPython, two IPA casts, 3 capability calls and zero renders. Node check_cast_preflight.mjs blocked X-SAMPA A on a limited bank at lead.1 [60000,103500), left lower supported and matched the next 5000 frames against a fresh worker. Supplied timed phones only. check_cast_preflight.py and check_cast_preflight.mjs tested prepareReviewedCast with --pin-profile --preflight. Windows x64 two reviewed 48 kHz slices matched over 4000 frames per voice. Changed score and profile failed before negotiation, simulated engine ID drift before cache and render. Cast, boundary, digest and reply changes refused. examples/sdk/offline-singing/check_cast_preflight.mjs exercised optional ipa-by-language/1 on Windows x64 Node and CPython. Host inventories for ja/en/es/zh/fr distinguished es-only s rejection from ja, missing en and engine IPA, ambiguous language, stale binding and policy changes. Reviewed 5000-frame pair matched. No language fluency evidence. Not persisted in /1 to /3. examples/sdk/offline-singing/cast_receiver.mjs saveReviewedCastState offline-cast-state/4 preserves optional language inventories, review and boundary edits. check_cast_preflight.mjs restored 2213 bytes in a new Node and CPython process on Windows x64. Both 5000-frame packets matched in reverse order. Changed inventory refused before output. Absent and metadata-only event plans retained. examples/sdk/offline-singing/check_review_archive.mjs on Windows x64 Node and CPython tested bake_preview.mjs and restore_cast.mjs --stored and --on-missing-bank. All three /4 event plan variants matched 2 x 5000 frames at 48 kHz. Rejected stale inventory, wrong approval, wrong bank pin and exchanged states even with equal PCM. /3 replay passed separately. check_review_archive.mjs also verified /4 --hybrid-preview in examples/sdk/offline-singing/restore_cast.mjs with Node, CPython and the built TypeScript reader on Windows x64. One live lead plus one stored lower matched all 3 plan variants. Warm repeat reused the lead, rejected stale negotiation and 4 altered replies. Legacy /3 hybrid passed. examples/sdk/offline-singing/check_cast_pitch.mjs tested clip-point-cents/1 under --pin-profile --event-plan --preflight. Windows x64 Node, CPython, CLAP reference player, 48 kHz. Lead end +100 to -50 cents and a shared boundary edit matched cold PCM and a 6000-frame seek. Lower reused. Estimated F0 near frame 57000 was 464.51 and 428.27 Hz. examples/sdk/offline-singing/save_cast_events.py save_score_edits and cast_receiver.mjs scoreEditRequest / reopenScorePreflight saved one authored point with optional boundary moves. check_cast_pitch.mjs verified exact scalar changes, preserved X-SAMPA and opaque decimal, stale and existing destination refusals, fresh language review and 2 x 231480 matching frames on Windows x64. Standalone score only. No listening verdict. examples/sdk/offline-singing/check_cast_pitch_batch.mjs verified clip-point-cents/2 in cast_worker.py and cast_receiver.mjs with ../phoneme-window/xsampa_host.py and save_cast_events.py on Windows x64, Node 24 and CPython 3.12.14. Four points across two voices at 120 to 60 BPM, exact 3000-frame seek and saved scalar bytes, 39000 matching frames per reopened voice and 48 kHz CLAP reference playback. Five invalid batches rejected. No commercial DAW or listening test. examples/sdk/offline-singing/cast_receiver.mjs offline-cast-state/5 local recall verified by check_cast_pitch_batch.mjs via restore_cast.mjs in a fresh Node host (2 x 39000 frames, original unchanged) and check_cast_pitch.mjs with boundary and language policy (2 x 231480 frames). Wrong source, missing capability and changed point frame rejected. Windows x64 examples/sdk/offline-singing/check_review_archive.mjs --pitch verified offline-cast-state/5 via bake_preview.mjs, bake_cast.py, play_stored_cast.mjs, restore_cast.mjs and cast_worker.py with examples/sdk/phoneme-window/cast_fallback.py. Stored only, missing registered bank and hybrid at 48 kHz matched 2 x 5000 frames with two pitch edits and a boundary move. Altered timing rejected. examples/sdk/offline-singing/play_stored_cast.mjs openStoredCast and restore_cast.mjs --stored-seek verified beyond [35000,40000) with check_review_archive.mjs --pitch and Windows x64 CLAP host --seek-rate at 44.1/48/96 kHz against two freshly synthesized 231480-frame stems. Original check_cast_recall.py --stored-state passed. Control thread only. Windows x64 examples/sdk/offline-singing/play_stored_cast.mjs prepareSeek, cast_receiver.mjs and restore_cast.mjs --hybrid-seek verified by check_review_archive.mjs --pitch with CLAP --seek-rate. Seven /5 hybrid seeks matched full PCM for both voices, lead full once then reused six times, registered missing alto stored throughout. Altered PCM in either voice and stale ticket refused. Windows x64 examples/sdk/offline-singing/cast_worker.py hybridPreview registered-bank-recall/1, cast_receiver.mjs and play_stored_cast.mjs prepareSeek verified by check_review_archive.mjs --pitch. One /5 worker started with both voices, lost alto, sought at 96 kHz, refused modified bank, recovered exact 3000-frame pair and lost alto again at 44.1 kHz. Offline requests only. examples/sdk/offline-singing/play_stored_cast.mjs renderWindows and cast_receiver.mjs prepareTransportCast verified in check_review_archive.mjs --pitch on Windows x64. /5 pitch and boundary changes, 96 kHz bank return and 44.1 kHz loss required one complete retry each, stable pair none. Rejected altered timing, audio and obsolete requests. Windows x64 examples/sdk/offline-singing/check_cast_trio_recall.mjs with cast_receiver.mjs and clap/host.cpp --trio-seek-rate on /5, two pitch edits and three voices. Partial bank recovery, additional loss and simultaneous swap each matched 3 x 6000 frames at 48 kHz after one retry. Disabled loss and unstable retry rejected. Windows x64 examples/sdk/offline-singing/check_cast_trio_recall.mjs verified 44.1/48/96 kHz partial bank transitions and stable joins with clap/host.cpp --trio-seek-rate. clap/group_handoff.hpp TrioHandoff and group_fade.hpp VoiceFade with --trio-handoff passed 9 simulated two-thread cases, unchanged lead and two chorus pitch edits. No physical device or listening test. Windows x64 examples/sdk/offline-singing/clap/group_sequence.hpp TrioSequence and host.cpp --trio-sequence tested by check_cast_trio_recall.mjs. Five preloaded switches including a separately reviewed middle singer, unchanged other stems, reuse and dependent cancellation at 44.1/48/96 kHz with 1/257/512 frames. Peak error below 5.47e-8. Windows x64 examples/sdk/offline-singing/clap/group_sequence.hpp SequenceStatus via status(index), host.cpp --trio-sequence and check_cast_trio_recall.mjs: staged middle voice completed after deadline, slots 0/2/4 accepted, 1 late, 3 dependency_skipped through rewind at 44.1/48/96 kHz. Simulated two-thread timing with pre-rendered PCM. Windows x64 examples/sdk/offline-singing/clap/prepared_group.hpp start_group, group_sequence.hpp and group_handoff.hpp immediately stop partially started replacements. host.cpp --trio-sequence via check_cast_trio_recall.mjs verified 21 simulated start_processing refusals at 44.1/48/96 kHz, previous PCM, dependent skip, independent recovery, rewind and once-only destruction. No device failure tested. Windows x64 examples/sdk/offline-singing/clap/group_handoff.hpp and host.cpp check_cancel_cleanup via check_cast_trio_recall.mjs --trio-handoff probe. 18 cases with 2/3 voices at 44.1/48/96 kHz, cancellation during start, after the final old-only block or without another render. Each incoming player stopped once on its startup thread and was destroyed once. Original PCM matched. Windows x64 examples/sdk/offline-singing/clap/group_sequence.hpp reserve_replacement and host.cpp check_replacement verified via check_cast_trio_recall.mjs at 44.1/48/96 kHz. 18 simulated 2/3 voice cases with original, replacement or late, index isolation and rewind, peak below 5.24e-8. Preloaded PCM only. Windows x64 examples/sdk/offline-singing/clap/group_sequence.hpp replace_pending and host.cpp check_replacement_chain via check_cast_trio_recall.mjs verified 12 simulated 2/3 voice chains at 44.1/48/96 kHz with 8 slots, invalid extent, factory failure, capacity refusal and deadline during preparation. Exact preloaded PCM against separate VoiceFade including rewind. Windows x64 examples/sdk/offline-singing/clap/group_sequence.hpp replace_pending_voice and host.cpp check_replacement_chain/check_voice_dependency via check_cast_trio_recall.mjs verified 12 simulated single-voice chains and 12 base dependency cases at 44.1/48/96 kHz for 2/3 voices. Seven timely edits created seven players beyond initial preparation. Exact preloaded PCM including rewind. Slots retain storage until teardown. Windows x64 examples/sdk/offline-singing/clap/group_sequence.hpp failed_voice/retry_failed_voice and host.cpp check_retry via check_cast_trio_recall.mjs verified 15 simulated 2/3 voice failures at 44.1/48/96 kHz. A new player for only the failed position restored exact PCM against a reference fade including rewind. Start, stop and destroy counts checked for stateless preloaded players. Windows x64 examples/sdk/offline-singing/clap/group_sequence.hpp reschedule_retry and host.cpp check_retry via check_cast_trio_recall.mjs verified 18 simulated 2/3 voice cases at 44.1/48/96 kHz. Late and cancelled retries moved without new players. Failure on a different voice needed another player. Exact PCM against reference fade including rewind and lifecycle counts checked. Windows x64 examples/sdk/offline-singing/clap/host.cpp --trio-stored-recovery via check_cast_trio_recall.mjs verified 12 simulated 2/3 voice cases at 44.1/48/96 kHz. A reserved replacement blocks moving its retry. Kept accepted replacements with zero saved players or explicitly loaded independent verified OSTFP /5 players after cancellation. Exact reference PCM including rewind. Wrong approval and changed packet refused. Windows x64 examples/sdk/offline-singing/restore_cast.mjs --inspect via check_cast_trio_recall.mjs verified independent archive and worker reports for /5. With two bank files absent, a fresh Node --stored process matched three stems and CLAP recovery, fresh synthesis refused. With both restored, incorrect archive approval did not block a separate fresh render and three stems matched. Windows x64 examples/sdk/offline-singing/restore_cast.mjs --inspect --greeting and --worker via check_cast_trio_recall.mjs verified stored playback independently of a missing executable, nonzero worker exit, invalid greeting JSON, changed profile and alternate bank v2. Fresh synthesis refused the version change. Synthetic model version fields tested without model audio. No timeout or real DAW test. Windows x64 examples/sdk/offline-singing/restore_cast.mjs --prepare-request and --accept-reply via check_cast_trio_recall.mjs verified host-owned offline-cast-worker/1 transport and exact /5 PCM for 3 stems. Shifted request, stale ticket, changed PCM, lost route and different bank version refused. Node and CPython only. Windows x64 examples/sdk/offline-singing/restore_cast.mjs --first-preflight/--first-check/--first-render/--first-accept via check_first_cast.mjs verified Node host and CPython offline-cast-worker/1 with mixed.ostf, no previous audio, external alto and built-in extended, [34000,40000) at 48 kHz. Exact two-stem recall. Switching lower left lead unchanged. Unsupported IPA, stale reply, duplicate and changed routing refused. Windows x64 examples/sdk/offline-singing/restore_cast.mjs first take --event-plan with cast_receiver.mjs preflight boundary receipt checks, check_first_cast.mjs and check_cast_preflight.py passed. Node/CPython mixed.ostf lower pitch 100 to -20 cents at frame 36000, lead boundary 102000 to 103500 at 48 kHz. Only targeted PCM changed in each step, /5 recall matched both 72000-frame stems. Windows x64 examples/sdk/offline-singing/restore_cast.mjs --language-policies and cast_receiver.mjs via check_first_cast.mjs and check_cast_preflight.py verified Node/CPython ipa-by-language/1 host declarations for authored ja/en/es/zh/fr. Spanish lead s blocked at [103500,108000), missing lower English distinguished. Stale singer, incomplete/duplicate inventory and five inconsistent diagnostic variants rejected. Two edited 72000-frame stems matched recall. No automatic pronunciation or listening claim. Windows x64 examples/sdk/offline-singing/restore_cast.mjs --singer-policies via check_first_cast.mjs verified host library lookup by full binding, shared singer, missing and duplicate match refusal. Lower Spanish /i/ at frame 108000 blocked under a restricted host declaration, unused /s/ omission accepted. Prior two 6000-frame stems recalled exactly after refusal. Node/CPython, no live DAW or automatic pronunciation. Windows x64 examples/sdk/offline-singing/restore_cast.mjs --first-candidates/--first-compare via check_first_cast.mjs verified three lower voice choices with host inventories, two supported, Spanish /i/ blocked for one. Five invalid batches refused. Explicit choice reused its preflight and matched the standalone two-stem PCM. Node/CPython reference only. Windows x64 examples/sdk/offline-singing/restore_cast.mjs --first-compare timing verified by check_first_cast.mjs with three candidates, 120 to 60 BPM, 5 refusal cases including unanimous wrong pitch frame. Selected two stems matched standalone 72000 frames each. Shared score_clock.mjs re-exported by receive_transfer.mjs, check_stored_ticks.py passed PPQ 960 and 960000. Windows x64 Node/CPython examples/sdk/offline-singing/restore_cast.mjs via check_candidate_clock.py and check_first_cast.mjs verified fractional tempos, two candidates, PPQ 960 and 960000. Pitch-only 2 x 54000 frames identical, lead-only boundary 83730 to 84811 at PPQ 960. Off-grid or ambiguous targets refused before dispatch and wrong pitch frame refused on single review. Windows x64 Node examples/sdk/offline-singing/restore_cast.mjs --boundary-options returns inclusive tick ranges and signed frame offsets without editing. check_candidate_clock.py verified 50 rational clock queries, ties to even and 256 vs 257 requests. At PPQ 960000 frame 84811 spans ticks 2789993-2790019. For target 84812 at PPQ 960 the host explicitly selected 84811 and 84847 with separate preflights. Only lead PCM changed over 54000 frames. check_first_cast.mjs passed. Windows x64 examples/sdk/offline-singing/restore_cast.mjs --event-plan offline-boundary-selection/1 via check_candidate_clock.py rejected stale selections in six first-take commands after a later tempo change, including move-only edits. Exact and earlier choices produced the same singing-region-events/1 job for the same destination. Windows x64 Node/CPython examples/sdk/offline-singing/cast_receiver.mjs checks both in-window sides of edited boundaries. check_candidate_clock.py check_pair at 48 kHz matched two independent /s/ edits over 6000 frames per voice and reversed 3000-frame cut. Four missing-event replies refused before output. Stale second edit yielded no partial review and same-worker retry matched fresh preflight. Fresh worker recall of both saved windows matched both OSTFPCM1 packets byte for byte. check_first_cast.mjs passed. Windows x64 Node/CPython examples/sdk/offline-singing/cast_receiver.mjs prepareReviewedSeek and restore_cast.mjs --prepare-seek / --accept-seek verified via check_candidate_clock.py. Five local seeks from a single reviewed /4 state matched two stems across both edited boundaries including 3-frame cuts and expansion from 3000 to 6000 frames. New state recall exact, wrong timing and sent job refused. Reviewed /5 pitch cuts matched 2 x 201 frames at PPQ 960 and 960000 with singer policies, changed pitch timing refused. check_first_cast.mjs passed. Windows x64 Node/CPython examples/sdk/offline-singing/cast_receiver.mjs createReviewedSeekController via check_candidate_clock.py and check_reviewed_seek.mjs reordered five recorded /4 replies, coalesced 1000 selections and refused incomplete, duplicate, cancelled or closed results. Offline control thread only, no worker interruption or live DAW measurement. Windows x64 Node/CPython examples/sdk/offline-singing/cast_receiver.mjs createReviewedSeekPlayer via check_first_cast.mjs and check_live_switch.mjs used two live workers with ticket 1. Host delayed old bank delivery, only lower PCM changed over 6000 frames at 48 kHz. Stale error ignored, invalid replacement retired old connection, singer.version drift diagnosed before dispatch. A held exchange callback with a configured 20 ms timeout rejected, cancelled dispatch settled before delivery, and a later valid seek matched both stems. This does not terminate synthesis. Windows x64 Node/CPython examples/sdk/offline-singing/cast_receiver.mjs createReviewedSeekPlayer optional recover via check_first_cast.mjs, check_live_switch.mjs and check_exit_worker.py. Exit 23 after request parsing, retry once on verified worker with ticket 4 and continued ticket 5 both matched 2 x 6000 frames. Stale selection, changed singer, repeated exit, stale ticket and recovery timeout guarded. Host owns process management. Windows x64 Node/CPython examples/sdk/offline-singing/cast_receiver.mjs recover(info, inspect) via check_first_cast.mjs and check_live_switch.mjs checkEditedRecovery: /5 external bank, four incompatible greeting fixtures excluded before dispatch, exit 23 and one retry over 2 x 70000 frames, subsequent 201-frame seeks at pitch/tempo and consonant edits matched saved render slices. Windows x64 Node/CPython examples/sdk/offline-singing/cast_receiver.mjs and play_stored_cast.mjs matchesStoredCast with check_review_archive.mjs --pitch: simulated exit to registered missing bank, real /5 hybrid lower stored and lead synthesized, two stems matched 3000 and 201 frame archive cuts. Five invalid or out-of-range attempts refused before dispatch. Windows x64 Node/CPython examples/sdk/offline-singing/cast_receiver.mjs dispatch(ticket, timeoutMs, localCandidate) via check_review_archive.mjs --pitch verified /5 hybrid to local with two full stems over 3000 and 201 frames. Missing bank, altered lower PCM and superseded delivery kept the original hybrid connection. Windows x64 Node/CPython examples/sdk/offline-singing/cast_receiver.mjs dispatch candidate.archive via check_review_archive.mjs --pitch: one live worker, explicit /5 stored-local cache-stored after repeated bank loss, each 2 x 3000 frames exact. Modified bank and incorrect project pin refused. Windows x64 Node/CPython examples/sdk/offline-singing/cast_receiver.mjs dispatchWithReceipt via check_first_cast.mjs and check_review_archive.mjs --pitch returns accepted retry ticket, 48 kHz interval, state and score digests, ordered bindings, worker-reported mode and packet hashes. Late/cancelled dispatches yield null. Windows x64 Node/CPython examples/sdk/offline-singing/restore_cast.mjs --with-receipt writes optional offline-cast-receipt/1 on local acceptance. check_candidate_clock.py independently checked four first takes, five seeks and one recall against PCM headers, file digests and selections. check_first_cast.mjs external bank recall matched dispatchWithReceipt. Windows x64 Node/CPython examples/sdk/offline-singing/restore_cast.mjs --with-receipt via check_review_archive.mjs --pitch checked stored, on-missing-bank and hybrid OSTFP playback against packet and project digests. Storage-only ticket null, hybrid stored lower and full lead, 96 kHz [71999,72005) maps to source [35999,36003). Windows x64 Node/CPython examples/sdk/offline-singing/cast_receiver.mjs selectTransport and withTransportInterval, restore_cast.mjs --stored-seek / --hybrid-seek optional receipt.transport verified by check_transport_receipts.py (2280 rational intervals, 6840 mismatches), check_first_cast.mjs and check_review_archive.mjs --pitch. 44.1/48/96 kHz requests retain the DAW clock, 48 kHz packet coordinates unchanged. Windows x64 Node/CPython examples/sdk/offline-singing/cast_receiver.mjs joinTransportReceipts via check_first_cast.mjs / check_live_switch.mjs and check_review_archive.mjs --pitch: live 96 kHz split at tempo change matched 2 x 72000 frames at 48 kHz, trusted stored receipt files 44.1/48/96 and hybrid 96 kHz matched, nine negative cases refused. Windows x64 Node/CPython examples/sdk/offline-singing/restore_cast.mjs --prepare-transport, --accept-transport and --join-receipts via check_candidate_clock.py: local 96 kHz split matched 2 x 6000 frames. check_review_archive.mjs --pitch matched four stored/hybrid joins with approved OSTFP and refused five invalid joins before output including rewritten packet and receipt. Windows x64 independent CPython examples/sdk/offline-singing/read_join.py: check_candidate_clock.py matched 2 x 11998 float32 frames at 96 kHz, refused four mismatches and checked 18 windows at three block sizes. check_review_archive.mjs --pitch compared four stored/hybrid cuts at 44.1/48/96 kHz sample by sample. Linear offline conversion only, no device or anti-alias filter. Windows x64 examples/sdk/offline-singing/clap/voice.cpp and host.cpp --compare-f32: resolved float32 mismatch at 44100 Hz frame 158760001 via integer phase for 44.1/48/96 kHz. clap/check_float.py matched two voices at 9 positions x 3 block sizes including latest valid seeks and rejected an altered lower sample. read_join.py rejects a 96 kHz interpolation beyond the source limit. clap/check.py passed live and stored recall. check_review_archive.mjs --pitch with native host matched four joined cuts. clap-validator 0.4.1: 19 passed, 25 skipped, zero failures or warnings. Short offline probes only. Windows x64 examples/sdk/offline-singing/clap/host.cpp --compare-f32 and voice.cpp: check.py two singers and check_float.py nine synthetic windows passed in-block stop/resume, missing seconds and jumps at 44.1/48/96 kHz with 512/127/37 blocks; three malformed event cases cleared output and returned error. clap-validator 0.4.1 passed 19, skipped 25, no failures or warnings. Windows x64 C++17 examples/sdk/offline-singing/clap/group_fade.hpp, group_handoff.hpp and group_sequence.hpp: host.cpp fault injection via clap/check.py and check_cast_trio_recall.mjs, each slot at 44.1/48/96 kHz, two and three voices, process error, short write and NaN: all silent for 257 frames then 127 exact. clap/check_float.py also exercised nine synthetic windows. Stateless offline reference only. Windows x64 C++17 examples/sdk/offline-singing/clap/group_sequence.hpp now decides all due slots after a failed slice. clap/host.cpp check_singer_recovery via check_cast_trio_recall.mjs matched a replacement singer, late versus ready third change, next fade and rewind in 36 cases (2/3 voices, 44.1/48/96 kHz, error/NaN/short write). Offline reference only. Windows x64 C++17 examples/sdk/offline-singing/clap/group_fade.hpp PlaybackReport and render_checked for VoiceFade, VoiceHandoff and VoiceSequence: host.cpp via check_cast_trio_recall.mjs, clap/check.py and clap/check_float.py confirmed voice, source, host frame slice, invalid sample, success reset and independent adoption in 36 singer recovery cases and separate edge probes. Short writes and NaNs share invalid_sample. Windows x64 C++17/Node/CPython examples/sdk/offline-singing/clap/host.cpp --report-singer and clap/playback_reports.mjs bindIncomingReports via check_cast_trio_recall.mjs --reports-only: 45 native incoming failures across five 2/3-player orders at 44.1/48/96 kHz mapped to voice.middle and its request and packet. Refused stale runs, wrong packets, duplicate IDs and invalid intervals. Trusted local process only. Windows x64 Node/CPython/C++17 examples/sdk/offline-singing/clap/playback_reports.mjs bindTransitionReports and clap/host.cpp --report-transition via check_cast_trio_recall.mjs --reports-only: 90 native reports at the same voice.middle slice resolved to mid or alto binding, request and packet for five 2/3-voice orders at 44.1/48/96 kHz. Legacy incoming 45 passed. One trusted local transition only, mix/retained attribution refused. Windows x64 examples/sdk/offline-singing/clap/group_bus.hpp VoiceBus::mix_checked and playback_reports.mjs resolveMix: check_cast_trio_recall.mjs --reports-only matched 15 injected mono bus overflows with retry and 15 synthetic per-voice crossfade records without singer attribution, plus existing 45/90 reports. group_fade.hpp avoided float difference overflow with opposite finite extremes. clap/check_float.py and clap/check.py passed. No limiting, device or listening test. Windows x64 examples/sdk/offline-singing/clap/group_bus.hpp GainPlan and VoiceBus::mix_automated, clap/host.cpp --gain-bus via check_cast_trio_recall.mjs --reports-only: 2/3 voices in five orders at 44.1/48/96 kHz, 45 continuous (1537 frames, 1/257/512 blocks) and 15 seeks (863 frames, block 37) byte exact against Node, six invalid inputs refused. Host automation only. Windows x64 examples/sdk/offline-singing/clap/group_bus.hpp VoiceBus::render_transition and clap/host.cpp --gain-transition via check_cast_trio_recall.mjs --reports-only: one middle singer replacement plus host gain curves in five 2/3-player orders at 44.1/48/96 kHz. Node matched 45 continuous renders and 60 seeks byte for byte, six invalid transitions refused. Host-managed offline mono, no device or listening test. Windows x64 examples/sdk/offline-singing/clap/render_transition.mjs offline-gain-transition/1 via check_cast_trio_recall.mjs --reports-only: 15 ID-based mid to alto seeks matched independent PCM across reversed saved order, five 2/3-player orders and 44.1/48/96 kHz. Ten invalid inputs refused and existing output preserved. Effective plan digest stable on gain key reorder, changed on mute. Trusted offline control only. Windows x64 examples/sdk/offline-singing/clap/receive_transition.py via check_cast_trio_recall.mjs --reports-only: independent CPython receipt verification and mono float WAV placement matched 15 cuts at 44.1/48/96 kHz plus fractional gains, 11 refusals before output. clap/check_gain_text.py matched 8165 Node gain strings. Trust requires original request and separately pinned renderer stdout. Windows x64 examples/sdk/offline-singing/clap/render_transition.mjs --split and receive_transition.py --join via check_cast_trio_recall.mjs --reports-only: 15 six-part transfers across 2/3 voices at 44.1/48/96 kHz matched all 1537 frames of one-shot and independent PCM, including single-frame edge cuts. Five invalid split requests and eleven invalid joins refused before output. Offline 1-64 parts within 60 seconds. Windows x64 examples/sdk/offline-singing/clap/render_transition.mjs --edit-gains via check_cast_trio_recall.mjs --reports-only: changing the lead gain at offset 257 reused 45 of 90 mix windows across five 2/3-player orders at 44.1/48/96 kHz. All 15 receive_transition.py --join WAV payloads matched cold mixes. A float32-equivalent edit reused all six without a native host. Six invalid edits or stale inputs refused. Offline mix only. Windows x64 examples/sdk/offline-singing/clap/render_transition.mjs --edit-singer via check_cast_trio_recall.mjs --reports-only: replaced outgoing or incoming chorus singer from reviewed PCM for 2/3 players at 44.1/48/96 kHz. Reused 24/72 mix parts. All 12 Python joins matched fresh CLAP mixes byte for byte. Simultaneous gain edits rejected. Offline only, no commercial DAW or listening test. Windows x64 examples/sdk/offline-singing/clap/render_transition.mjs --edit-fade via check_cast_trio_recall.mjs --reports-only: moved start by +/-1 source frame or shortened 257 to 193 frames, 2/3 players at 44.1/48/96 kHz. Reused 58/108 parts, 18 Python joins matched fresh CLAP mixes byte for byte. No-op without native host and three refusals checked. Offline only. Windows x64 examples/sdk/offline-singing/clap/render_transition.mjs --edit-mix via check_cast_trio_recall.mjs --reports-only: 6 gain/singer/fade chains and batches at 44.1/48/96 kHz for 2/3 players. 54 vs 24 native part renders, identical final pins, both Python joins matched fresh CLAP PCM. Stale pins refused in sender and receiver, block edits refused. Offline only, no latency or listening measurement. Windows x64 examples/sdk/offline-singing/clap/receive_transition.py --undo/--redo offline-mix-history/1 via check_cast_trio_recall.mjs --reports-only: 24 exact WAV restores from saved parts across three revisions, 2/3 players at 44.1/48/96 kHz. Eight cursor, boundary, digest, score or audio errors refused without output. No native player or model needed for restore. Host owns cursor and history persistence. Windows x64 examples/sdk/offline-singing/clap/receive_transition.py --branch via check_cast_trio_recall.mjs --reports-only: 6 offline-mix-history/1 branches after undo at 44.1/48/96 kHz for 2/3 voices. Redo of the new singer with the alternate fade matched fresh CLAP PCM. Old request and history refused under new pins in 12 cases, 5 branch errors refused, original history unchanged. Host owns adoption and locking. Windows x64 examples/sdk/offline-singing/clap/receive_transition.py --reopen and clap/render_transition.mjs prepareTransitionRecall via check_cast_trio_recall.mjs --reports-only: 6 current revisions restored from archived parts. Both casts regenerated through cast_worker.py, 2/3-player CLAP mixes and edited fades exact at 44.1/48/96 kHz. Simulated route/model mismatches kept stored mode, reversed replies and wrong bus digests rejected. Offline reference only. Windows x64 examples/sdk/offline-singing/clap/render_transition.mjs createTransitionRecallController via check_cast_trio_recall.mjs --reports-only: 6 physical test bank removals at 44.1/48/96 kHz for 2/3 voices. Stored WAV retained, wrong bank under original pin refused at startup, original restored with exact CLAP mix and fade edit. Stale requests, duplicate acceptance and disconnected edits refused. Host signals disconnect, no automatic file watch. Windows x64 examples/sdk/offline-singing/cast_worker.py missing-bank diagnostics and clap/render_transition.mjs acceptOrKeep via check_cast_trio_recall.mjs --reports-only and check_cast_interruption.py: 48 kHz, 2/3 players. Removed a temporary bank after request decoding before route resolution, once per side. Stored WAV unchanged. Both fresh requests on the same worker recovered exact CLAP PCM and fade edits. Independent check_cast_worker.mjs passed cast switches, note edits, joins and region checks. Offline only. Windows x64 examples/sdk/offline-singing/cast_worker.py and clap/render_transition.mjs via check_cast_trio_recall.mjs --reports-only: 48 kHz, 2/3 players. Two post-dispatch bank swaps and two missing/mismatched pairs rejected with side and voice IDs, saved WAV unchanged, same-worker recovery and fade edits byte exact. examples/sdk/phoneme-window/check_cast_routes.py, check_bank_recovery.py and check_formant_bank.py regression checks passed. Offline only. Windows x64 examples/sdk/offline-singing/clap/render_transition.mjs missingBanks via check_cast_trio_recall.mjs --reports-only and check_cast_interruption.py: two 48 kHz cases with 2/3 players. Startup and post-dispatch reported 4 uses across 2 pinned banks. Restoring alto left only mid missing, archived PCM stayed exact. Both restored on the same worker, fresh CLAP mix and gain edit exact. Offline reference only. Windows x64 examples/sdk/offline-singing/clap/render_transition.mjs controller.remapBanks via check_cast_trio_recall.mjs --reports-only: 2/3 players at 48 kHz, two local formant files moved to names with Japanese text and spaces. One restored kept stored mode. Both restored gave exact CLAP mix and gain edit. Original registration, score, request and state bytes unchanged. Eight wrong digest, relative path, unknown selection or stale registration cases refused. Offline control only. Windows x64 examples/sdk/offline-singing/clap/render_transition.mjs controller.reconnectBanks via check_cast_trio_recall.mjs --reports-only: 2/3 players, 48 kHz. After selection and before worker launch, 2 swaps rejected and 2 removals kept stored playback. Two late workers closed without submission. Newer sessions survived stale tickets with exact mix and gain edits. Host supplies private worker and timeout. Windows x64 examples/sdk/offline-singing/clap/render_transition.mjs controller.selectRevision via check_cast_trio_recall.mjs --reports-only: 2/3 players at 48 kHz, changed outgoing mid to extended after request dispatch or during worker cleanup. Four stale calls discarded after one close each. New PCM and fade edit matched fresh CLAP mixes. Wrong PCM or request kept the current editor. No forced cancellation or commercial host test. Windows x64 examples/sdk/offline-singing/clap/render_transition.mjs controller.previewPitch via check_cast_trio_recall.mjs --pitch-only: 48 kHz 3 voices, 6000 frames. Middle chorus step at clip tick 480 changed +27 to -73 cents for mid and alto. Four unaffected stems identical, both saved state bytes and CLAP mix matched independent fresh requests. Six refusals. Separate check_cast_pitch_batch.mjs passed four points on two voices at 120 to 60 BPM, 3000-frame seek and 39000-frame cold PCM. Existing clip-point-cents/2 overrides only, full offline render, no listening or commercial DAW test. Windows x64 examples/sdk/offline-singing/clap/render_transition.mjs candidate.save and clap/receive_transition.py --open-mix via check_cast_trio_recall.mjs --pitch-only: 48 kHz, 3 voices, 6000 frames. Two chorus overrides at frame 36000 updated together, both lead stems unchanged. Independent Python WAV and live CLAP recall matched the preview. Reverting lower alone matched the middle-only bus and receipt. Six save/open refusals. Offline reference folder, no embedded score or banks. Windows x64 examples/sdk/offline-singing/clap/render_transition.mjs previewPitch and cast_receiver.mjs readAuthoredPitchPoint via check_cast_trio_recall.mjs --tempo-pitch-only: added two lead overrides and updated the middle chorus across 120 to 60 BPM. 48 kHz frames 24000/36000/60000, three 257-frame seeks and 42000-frame Python WAV exact. Both lower stems unchanged. Rejected a non-authored tempo split and a stale score value. Regression checks check_cast_pitch_batch.mjs and check_cast_trio_recall.mjs --pitch-only passed. Existing v2 batches required, no score mutation. Windows x64 examples/sdk/offline-singing/clap/render_transition.mjs previewPitch reset via check_cast_trio_recall.mjs --tempo-pitch-only: 48 kHz 3 voices, 120 to 60 BPM. Partial reset of 2 lead points kept both harmonies. Full reset of 4 points produced reviewed /4 states and 6 stems identical to fresh score renders. Python WAV, live reopen and /5 re-edit matched expected 42000-frame PCM. Five invalid resets refused. Re-entered JSON keys differed in order, so compared parsed states and verified new pins against new bytes. --pitch-only regression passed. Windows x64 examples/sdk/offline-singing/check_cast_trio_recall.mjs --tempo-pitch-only with s.lead ending at 24750 instead of 24000: previewPitch returned per-voice timing on both sides across partial and full reset and live re-edit. Six stems matched direct renders. One-frame note offset drift refused. No historical timing comparison for /4 without event plans. Windows x64 examples/sdk/offline-singing/clap/render_transition.mjs previewBoundary via check_cast_trio_recall.mjs --boundary-only: 48 kHz s.lead 24750 to 25500, 3 pitch overrides retained, 6 stems matched fresh renders, 4 unchanged, Python WAV and live reopen exact. Undo to 24750, reset to 24000, reopen and add again recovered shifted PCM. Four invalid edits refused. Requires adjacent events visible on both sides. Windows x64 examples/sdk/offline-singing/check_cast_trio_recall.mjs --boundaries-only: previewBoundary accepts 1 to 64 moves per call. Tested three moves across two voices, middle onset 34500 to 40500 across 120 to 60 BPM, end 39000 to 43500 at 48 kHz. Six stems matched direct renders, Python WAV and live reopen matched, reversed undo restored original PCM and moves. Six invalid batches refused. Windows x64 examples/sdk/offline-singing/check_cast_trio_recall.mjs --combined-only: previewCombined tested 3 boundary changes with 2 pitch edits (lower -20 to 55 cents, lead reset) at 48 kHz across 120 to 60 BPM. One paired review and render. Six direct stems, Python WAV, live reopen and undo PCM matched. Five invalid combined edits stopped before dispatch. Windows x64 examples/sdk/offline-singing/check_cast_trio_recall.mjs --combined-retry-only: prepareCombined recovered an in-memory draft after simulated render transport loss, live recall and one explicit retry with fresh tickets. Six direct stems, WAV, reopen and undo matched. Cancellation, malformed replies, unmarked errors, repeated loss and stale drafts refused. Windows x64 examples/sdk/offline-singing/clap/paired_worker.mjs openPairedWorker via check_cast_trio_recall.mjs --worker-exit-only: dedicated CPython worker terminated after first of two render replies. Replacement recalled original PCM and retried both sides with fresh tickets. Six stems matched direct renders, WAV reopen and undo passed. check_paired_worker.mjs covered split UTF-8, malformed replies, EOF, size, exclusivity, ticket order and cancellation. Controlled termination only. Windows x64 examples/sdk/offline-singing/check_cast_trio_recall.mjs --worker-timeout-only with check_stalled_cast.py: CPython held ticket 10, second-reply deadline configured at 1500 ms, received 1, pending [10]. Fresh worker restored the original mix, retried 3 boundaries and 2 pitch changes, six stems matched direct renders. check_paired_worker.mjs verified hello, pair 0/2 and 1/2, partial lines, second-reply and close timeouts. No device timing claim. Windows x64 examples/sdk/offline-singing/check_cast_trio_recall.mjs --worker-cancel-only: AbortSignal after first paired render reply discarded +77 cents draft. New CPython worker recalled original PCM, new +55 cents edit matched 6 direct stems, WAV reopen and undo passed. check_paired_worker.mjs covered pre-abort and reuse, 0/2, buffered 1/2, progress snapshot and post-delivery abort. Cancellation stops the dedicated process during exchange. Windows x64 examples/sdk/offline-singing/check_cast_trio_recall.mjs --latest-only: latestCombined +77 cents cancelled after reply 1/2, +66 skipped before launch, +55 matched 6 direct stems, WAV, reopen and undo. Two sequential CPython preview workers. Mismatched greeting, stale save, late launch, failed startup and disconnect checked. Host provides full replacements relative to the selected revision. Windows x64 examples/sdk/offline-singing/check_cast_trio_recall.mjs --latest-singer-only: latestSinger replaced the middle voice after a superseded audition at reply 1/2. One stem changed, five retained, six matched direct renders. Pitch, timing, Python WAV, live reopen and undo verified. Seven invalid requests and a substituted guest bank with unchanged singer ID refused. Before-side change retained after-side PCM. Windows x64 examples/sdk/offline-singing/check_cast_trio_recall.mjs --singer-edits-only: latestCombined resubmitted 3 unsaved boundaries and middle 27 to -73 cents with a guest singer after first reply. One paired review/render, six stems matched direct renders, both lower stems unchanged, Python WAV, live reopen and undo exact. Five invalid combinations refused. --singer-pairs-only tested singer plus timing or pitch separately. Windows x64 examples/sdk/offline-singing/check_cast_trio_recall.mjs --singer-recovery-only: latestCombined opt-in retryTransport reserved 8 tickets. Terminated dedicated CPython worker after reply 1/2, closed it and rechecked greeting before paired review/render with new tickets. Guest singer + 3 boundaries + pitch change matched six direct stems, Python WAV, reopen and undo. Two marked losses stopped after one retry. Changed bank refused before dispatch. Windows x64 examples/sdk/offline-singing/check_cast_trio_recall.mjs --replace-startup-only: CPython stopped after 1/2 render replies. openPairedWorker startupSignal cancelled a replacement waiting for its greeting, which closed before the next launch. Tickets 11 through 14 not sent. Latest guest, 3 boundaries and -73 cents matched 6 direct stems, Python WAV, reopen and undo. check_paired_worker.mjs verified pre/during and post-greeting abort plus invalid option cleanup. Windows x64 examples/sdk/offline-singing/check_cast_trio_recall.mjs --history-recovery-only: selectRevisionAndWait during replacement CPython greeting. Invalid PCM left recovery active. Valid history cancelled the replacement, waited for close and returned a private 42000-frame 48 kHz mix at frame 21000. Superseded wait and injected close failure rejected. Python WAV, live recall and undo PCM matched. Windows x64 examples/sdk/offline-singing/check_cast_trio_recall.mjs --history-missing-only: stored.readFrames returned exact 257-frame blocks and a transition seek within a 42000-frame 48 kHz Python-reopened mix. Missing after-side guest bank identified without render requests. Wrong bank refused, verified relocation restored editing and undo. Mutated caller buffers, five invalid ranges and a stale reader checked. Offline copies only. Windows x64 examples/sdk/offline-singing/check_cast_trio_recall.mjs --history-loss-only: stored.recall returned the verified 42000-frame 48 kHz mix on a pinned guest absence at greeting or after launch. Rejected changed binding, stale paired reply and replaced bank. Restoring original guest bytes on the same worker enabled exact live recall and undo. --history-missing-only checked relocation. Windows x64 examples/sdk/offline-singing/check_cast_trio_recall.mjs --history-overlap-only: stored.recall passed AbortSignal on history selection after 1/2 replies. Invalid PCM left the pending job intact. A legacy callback delivered both valid replies late after a newer live recall without replacing its editor or mix. --history-loss-only checked missing-bank fallback and recovery. Windows x64 examples/sdk/offline-singing/check_cast_trio_recall.mjs --same-revision-only: invalid ticket, greeting and changed bank preserved pending recall. Changed bank preserved live editor. New valid request cancelled a dedicated CPython worker at reply 1/2. Late rejection ignored, newer request inside abort handler won. Pre-dispatch disconnect issued no exchange. Reopen and undo matched. --history-overlap-only rechecked cross-revision cancellation. Windows x64 examples/sdk/offline-singing/check_cast_trio_recall.mjs --competing-loss-only: stored.recall added recallTicket and isCurrent for delivered results. Delayed two complete live pairs past guest absence at greeting and render. Delayed missing-bank reply past restoration. Saved 42000-frame PCM and live mix at 48 kHz matched. Bad pin preserved current result. --history-loss-only rechecked replacement and recovery. Windows x64 examples/sdk/offline-singing/check_cast_trio_recall.mjs --staged-banks-only: stored.bankRecovery restored mid, guest and shared alto registrations in stages. Missing digests 3 to 2 to 1 to 0. Wrong file and failed launch preserved earlier paths. Only the last stage sent one paired render. Saved and live 42000-frame PCM matched at 48 kHz, undo and stale history checks passed. --competing-loss-only rechecked delayed replies. Windows x64 examples/sdk/offline-singing/check_cast_trio_recall.mjs --refresh-banks-only: recovery.refresh rechecked host paths. Missing counts 3 to 2 to 1 to 2 to 1 to 0. Changed bytes rejected and stored playback retained. One paired render matched 42000 frames at 48 kHz after restoration. --staged-banks-only passed again. Windows x64 examples/sdk/offline-singing/check_cast_trio_recall.mjs --competing-banks-only: bankRecovery signalled startup and paired exchange cancellation. Bad relocation left startup active. A valid relocation superseded refresh after reply one. Both stale workers closed, current registration retained, 48 kHz PCM exact and undo passed. --refresh-banks-only passed again. Windows x64 examples/sdk/offline-singing/check_cast_trio_recall.mjs --close-banks-only: recovery.close awaited both pending workers while a new recovery became editable. Saved PCM matched at 48 kHz, undo passed. Reentrant close propagated an injected cleanup failure via AggregateError. --competing-banks-only passed again. Windows x64 Node and CPython examples/sdk/offline-singing/check_cast_preflight.py: cast_receiver.mjs prepareSingerPreflight switched lead only on 5 tagged languages at 48 kHz. English X-SAMPA A and Spanish IPA s shared edited frame 103500. Separate language and engine refusals, unchanged lower and exact reverse PCM over 18000 frames. No listening test. Windows x64 Node and CPython examples/sdk/offline-singing/check_cast_pitch_batch.mjs --singer-only: cast_receiver.mjs prepareSingerAudition kept 4 pitch points and frame 103500 across lead replacement. Refused shifted point, changed boundary tick and one altered lower byte. Cold /5 matched both 90000-frame stems at 48 kHz. Deterministic offline fixture only. Windows x64 Node and CPython examples/sdk/offline-singing/check_cast_pitch_batch.mjs --held-singer-only and --singer-only passed. cast_receiver.mjs trial.prepare optional held Map checked before sending and on reference acceptance. Two voices 90000 frames at 48 kHz, lower reference, reserialized JSON 487549 to 247591 bytes. Full and reference saves identical, cold /5 exact. No speed measurement. Windows x64 Node and CPython examples/sdk/offline-singing/check_cast_pitch_batch.mjs --chain-singers-only and --held-singer-only passed. cast_receiver.mjs trial.render switched lead and back. Evicted lower retried once with a fresh ticket, unchanged 4 pitch points and boundary. Mixed malformed response refused. Cold /5 matched 90000 frames per voice at 48 kHz. Windows x64 Node and CPython examples/sdk/offline-singing/check_cast_pitch_batch.mjs --competing-singers-only and --chain-singers-only passed. cast_receiver.mjs createSingerAuditionSession discarded a delayed full retry after a newer lower selection. Invalid selection did not abort pending work. Preflight cancellation and cold /5 PCM verified over 90000 frames at 48 kHz. Host dispatch test only, worker cleanup remains host-owned. Windows x64 Node and CPython examples/sdk/offline-singing/check_cast_pitch_batch.mjs --shared-singers-only and --competing-singers-only passed. cast_receiver.mjs createSharedSingerWorker ran 3 editor sessions on one serial JSONL process. Drained ticket 21, skipped 22 and completed 23 through 26. Separate mismatch fixture stopped after one write. Host owns deadlines and process shutdown. Windows x64 Node and CPython examples/sdk/offline-singing/check_cast_pitch_batch.mjs --restart-shared-only and --shared-singers-only passed. check_exit_worker.py exited with 23 after ticket 19. Ticket 20 stayed unsent. cast_receiver.mjs hub.reconnect rejected singer version drift, accepted one matching replacement and resumed at 21 with the same editors. No automatic replay. The --restart-render-only run also passed on the same host. Both editors completed preflight at tickets 17 and 18. The process exited before replying to render 19, and queued render 20 stayed unsent. Windows x64 Node and CPython examples/sdk/offline-singing/check_review_archive.mjs --shared-fallback-only simulated link loss with a real missing-bank greeting. cast_receiver.mjs hub.fallback diagnosed alto and verified OSTFP /5 PCM for both voices over [35000,40000) at 48 kHz. Wrong pin and singer version refused. Repeated reconnect invalidated old playback. --restart-render-only passed. Windows x64 Node and CPython examples/sdk/offline-singing/check_review_archive.mjs --shared-bank-routes-only and --shared-fallback-only passed. cast_receiver.mjs hub.bankRecovery grouped two routes by one formant file digest. One host path restored both, a simulated partial greeting selected only the missing alias and one extra byte failed verification. Saved OSTFP /5 PCM matched and live switching resumed. Windows x64 Node and CPython examples/sdk/offline-singing/check_review_archive.mjs --distinct-banks-only verified cast_receiver.mjs recovery.stage with 2 distinct files. Missing 2 to 1 to 0, partial OSTFP /5 exact over 5000 frames per voice at 48 kHz, swapped files and changed earlier bytes refused. Live switching resumed. --shared-bank-routes-only and --shared-fallback-only passed. Windows x64 Node and CPython examples/sdk/offline-singing/check_review_archive.mjs --bank-launch-loss-only verified cast_receiver.mjs recovery.launch. Moving one bank before spawn retained verified OSTFP /5 playback, one replacement path restored live switching. Missing and superseded processes closed, mismatched greeting fixture rejected. --distinct-banks-only and check_cast_pitch_batch.mjs --restart-render-only passed. Windows x64 Node and CPython examples/sdk/offline-singing/check_review_archive.mjs --cancel-bank-launch-only verified cast_receiver.mjs recovery.cancel and hub.close. Delayed worker drained, cooperative startup aborted on valid replacement, successful worker retained, injected cleanup failure reported. --bank-launch-loss-only and check_cast_pitch_batch.mjs --restart-render-only passed. Windows x64 Node and CPython examples/sdk/offline-singing/check_review_archive.mjs --bank-startup-timeout-only verified cast_receiver.mjs recovery.launch timeoutMs. Host terminated check_stalled_cast.py after a 50 ms greeting deadline. Late worker closed, late cleanup failure reported, never-settling launch detached, saved /5 PCM exact and live retry succeeded. --cancel-bank-launch-only and --bank-launch-loss-only passed. Windows x64 Node and CPython examples/sdk/offline-singing/check_cast_pitch_batch.mjs --shared-timeout-only verified cast_receiver.mjs createSharedSingerWorker optional limits. check_exit_worker.py held render 19 with a 10000 ms deadline. Host killed the process. Ticket 20 stayed unsent and reconnect passed. A simulated cancelled preflight hit a 40 ms deadline. --restart-render-only and check_review_archive.mjs --bank-startup-timeout-only passed. Windows x64 Node and CPython examples/sdk/offline-singing/check_review_archive.mjs --timeout-playback-only verified cast_receiver.mjs editor.runWithFallback. check_exit_worker.py held render 13. Only its editor received approved OSTFP /5 packets for both previous singers at 48 kHz over [35000,40000). Queued job refused, wrong project and fake handle rejected, live switch after reconnect. --shared-timeout-only and --shared-fallback-only passed. Windows x64 Node and CPython examples/sdk/offline-singing/check_review_archive.mjs --timeout-seek-only with build/singing-clap-207 verified cast_receiver.mjs readTransport on approved OSTFP /5. Six two-voice windows at 44.1/48/96 kHz matched CLAP float32 exactly. Split reads matched, final overrun and stale reads refused. --shared-fallback-only also passed. Control-thread linear interpolation only. Windows x64 Node and CPython examples/sdk/offline-singing/check_review_archive.mjs --timeout-loop-only with build/singing-clap-207 verified cast_receiver.mjs readLoop. Two voices, 120 to 60 BPM, 1537-frame cycles at 44.1/48/96 kHz matched CLAP before repetition. Four wraps exact across seven chunks. Final single frame repeated 513 times. --shared-fallback-only passed. Hard wraps only, no listening test. Windows x64 Node and CPython examples/sdk/offline-singing/check_review_archive.mjs --timeout-queue-only with build/singing-clap-207 verified cast_receiver.mjs createQueue. Two independent queues, same-position loop replacement, stale blocks after reconnect and exact two-voice 96 kHz CLAP comparison. --shared-fallback-only passed. Control thread only. No commercial DAW or listening test. Windows x64 examples/sdk/offline-singing/check_review_archive.mjs --timeout-queue-only with build/singing-clap-207 passed. Node cast_receiver.mjs queued-voices/1 to independent CPython receive_queued.py probe, two voices at 48/96 kHz. Wrong order, short data, NaN, corruption, concurrent delivery, late and replayed replies rejected. Host PCM matched CLAP at 96 kHz for 512 frames. No remote playback. Windows x64 develop dde9f07bc4213fdcb1a8b052c5d1ed4c206b559e plus working edits, examples/sdk/offline-singing/check_review_archive.mjs --timeout-queue-only build/singing-clap-207 passed. queue_session.mjs to receive_queued.py --session verified persistent two-voice 48 kHz commit, discard, per-plane hashes, stale tickets and seek cleanup during stage and commit. No device playback or commercial DAW. Windows x64 develop 74222cb930aa46eb91b03abeebc5d6d08dc8d1d3 plus working edits. Node examples/sdk/offline-singing/check_review_archive.mjs --timeout-queue-only build/singing-clap-207 passed. queue_session.mjs openRecoveringReceiver and CPython check_queue_exit.py, exit 73 after commit before reply. 48 kHz two voices, 17 frames across loop and next 512 matched. One retry, repeated exit stopped, seek and close prevented relaunch. Volatile memory only, no device or commercial DAW. Windows x64 develop 24d56af10c84948bca97e0cd429f110e59218719 plus working edits. Node examples/sdk/offline-singing/check_review_archive.mjs --timeout-queue-only build/singing-clap-207 passed. cast_receiver.mjs and queue_session.mjs with CPython check_queue_partial.py and check_queue_stage.py, 48 kHz two voices. Exit after reading half the PCM or before stage reply. 17 loop frames and following 512 matched. Seek and close cancel. One retry total including commit. Receiver memory only, no device or commercial DAW. Next test pipe backpressure with large PCM blocks. Local synthesis only. No real-time synthesis. Offline synthesis only. No listening assessment. [Local phone previews](../examples/sdk/offline-singing/cast-worker.md) expose singing-region-events/1 via --event-plan. check_cast_events.mjs verified an exact 48 kHz shared boundary 102000→103500, manual IPA i→e, X-SAMPA M→ɯ, pitch targets and clipped PCM alignment on Windows x64. Both edits matched fresh synthesis, with no lower stem change. Optional audition_edits.mjs in check_cast_events.mjs captured all three CLAP takes on Windows x64 at unity gain. The /s/ shift changed 150393 samples across [102000,252431), extending beyond the edited consonant. The subsequent vowel edit changed 68211 samples across [108005,190672). With local --anchor-pickup-s in continuous.py and cast_worker.py, the same /s/ shift changed 6000 samples in [102000,108000) and none thereafter. check_cast_events.mjs tested a glottal extended lead, 125 to 93.75 ms, same flag on reopen. The default remains unchanged. No OSTFP fallback for this variant. The separate --smooth-pickup-s option tapers residual state with duration through 40 ms. check_smooth_pickup.py verified 12 durations per profile (extended and compact-wide) and checkpoint restarts. check_smooth_pickup.mjs on Windows x64 verified the next 48000 samples matched for 3850 vs 3800 frames of linked /s/ at 60 BPM. Fixed-gain worker WAV only, no listening assessment. Fixed-gain and RMS-matched WAV comparisons are available for listening. No perceptual result was inferred. In the same test, boundaryRequest and save_cast_events.py persisted the shared boundary in a new standalone score. Fresh workers without moves reproduced both preview stems for IPA and X-SAMPA. reopenCast checked the local receipt and destination bindings before rebuilding the request. Changing only the lower route to alto.formants.json changed only its PCM. Missing routes, changed singer versions and pre-edit replies failed. The optional [CLAP probe](../examples/sdk/offline-singing/clap/group.md) checked both reopened casts on Windows x64 at 48 kHz. Both channels matched the 5000-frame region starting at 103501 on seek, independent playback and repeat and the full 231480 frames on rewind. The same test with sourceWindow and --seek-rate compared full and isolated CLAP playback at 44.1/48/96 kHz. Both casts matched exactly for 4594/5000/10000 host frames respectively at block sizes 1/257/512. The 44.1 and 96 kHz cases needed one additional source sample for interpolation. joinTransportCast in cast_receiver.mjs combined three worker requests (257, 1 and remaining host frames) for each case. Both stems matched the single request and CLAP playback. Conflicting overlap on either stem failed. joinCast still rejects overlap. [prepareTransportCast](../examples/sdk/offline-singing/cast-recall.md) used the same window rules after lower bank recovery. check_cast_recall.mjs measured zero extra requests for stable hybrid playback and one group retry on recovery at each rate. The CLAP probe compared both voices to full playback. With host.retryOnBankLoss enabled, removing the lower bank after 257 host frames also caused one full interval retry per rate. The approved OSTFP lower stem and live lead matched the control. This stopped-playback test rejects an unregistered route, a wrong approval or another source change during retry. The separate --recall-rate CLAP probe then passed prepared loss and recovery packets to GroupHandoff during simulated playback on Windows x64. Across 24 two-thread cases (three rates, two directions, two starting casts and two publication times), 257-frame callbacks matched the scheduled 480-source-frame fade or retained the prior pair through a seek when late. Six more cases exercised [GroupHandoff::cancel](../examples/sdk/offline-singing/clap/group.md) after startup and before the first mixed block. Both prior channels survived cancellation and seek. The probe also cancelled before publication and during loading, and rejected cancellation after commitment. Synthesis preceded playback. No hardware deadline measurement. This control-thread example uses internal Python token editing, with no public API/ABI change, OSTFP rewrite, automatic reading or listening test. [Optional state reuse](../examples/sdk/offline-singing/cast-worker.md) negotiates ostfpcm1-sha256/1 and checks the complete packet at both ends. Windows x64 Node 24.19.0 and CPython 3.12.14 measured 1235647 JSON bytes full, 618403 after a lead change and 1163 unchanged excluding line endings. One-frame shift resent both voices. Optional [stem-patch/1](../examples/sdk/phoneme-window/stem-patch.md) via patchBases reduced the final lead note edit from 618496 to 130928 response bytes. The single changed span included release frames. Optional s16le-ranges/1 retained 126000 frames between two edits around a rest. The worker sent 274873 instead of 610827 JSON bytes. Both reconstructed voices matched a new process. check_cast_ranges_transport.py covers the 64-range limit and fallback to complete packets. Two restored packets matched fresh rendering and 1131684 CLAP lead samples matched at 44.1/48/96 kHz. Local synthesis only, up to 32 s per requested region, otherwise full changed packets. Stored and hybrid responses stay complete. No synthesis speed measurement. [GroupFade](../examples/sdk/offline-singing/clap/group.md) separately scheduled two preloaded pairs at frame 87001. Windows x64 check_cast_worker.mjs --fade checked 1/257/512-frame blocks at 44.1/48/96 kHz. Both voices matched continuous output at five seeks per rate. The 48 kHz source schedule stayed fixed. Maximum error vs independently interpolated PCM and gain was below 2.63e-8. Mismatched rates were rejected. Over the 480-frame switch at 48 kHz the peak adjacent step fell from 0.08368 to 0.06509 on lead and 0.06979 to 0.05219 on lower. GroupHandoff also loaded a new pair after the first callback on a separate control thread. At 44.1/48/96 kHz, the 257-frame probe retained the old pair during preparation and after late delivery, including a backward seek. One scheduled change per GroupHandoff run with pre-rendered PCM. [GroupSequence](../../../../examples/sdk/offline-singing/clap/group_sequence.hpp) supports eight nonoverlapping slots. GroupSequence::cancel in the Windows x64 check_cast_worker.mjs --fade run skipped a pending slot and its two dependent targets. Four independent transitions retained their schedule through rewind at 44.1/48/96 kHz. The 1/257/512-frame tests compared both channels to an independent fade reference within 1e-7. [Repeated pairs](../examples/sdk/offline-singing/clap/group.md) used return_to_initial and reuse at 44.1/48/96 kHz. Eight prepared changes with 16 seeks per rate matched 714324 float32 samples bit for bit with 4 players versus 18. PCM payload only, no process memory benchmark. GroupSequence::publish_voice uses the initial pair or a specified earlier slot. check_single_voice in clap/host.cpp matched 61620 samples at 44.1/48/96 kHz against full-pair replacements. Three single updates and two recalls used 3 additional players instead of 10. No synthesis cost measurement. check_cast_worker.mjs --fade scheduled five, skipped a late second pair and accepted the next three in a single 512-frame callback at 44.1/48/96 kHz. Rewind and out-of-order publication checked, maximum absolute error below 2.88e-8. No device timing or listening test. prepareCast re-requested both voices once after the bank returned and made no extra request on stable hybrid windows. Nine refusal paths covered invalid windows, stale edits, changed sources and corrupt replies. The host replaced both voices while stopped. Separate host runs at 44.1/48/96 kHz matched 2,263,368 float32 samples per pair against full local playback including transport probes. [Nasal region test](../../../../examples/sdk/offline-singing/check_sea_links.py) checked [147601, 157202) through the CLAP host at 44.1/48/96 kHz with maximum absolute error below 1.49e-8. Windows x64 CPython tests cover two aligned stems and rejection of unknown voices and mismatched banks. [Incremental requests](../examples/sdk/offline-singing/clap/edits.md) matched 2,404,800 callback samples across five 48 kHz snapshots. Render counts 2/1/1/2/0 exclude capability queries. Rejected stale, canceled and misaligned results. Two voices at 44.1/48/96 kHz, state reopen and seeks. clap-validator 0.4.1 passed 19, skipped 25. Commercial DAWs and real-time synthesis unverified.

2026-12-23 · [Final vowel ringing](../examples/sdk/phoneme-window/closure.md) · Windows x64 CPython 3.12.14. 106 of 270 probes had quieter releases, peak relative RMS dropped from -23.95 to -27.48 dB. Both restarts matched. No listening, DAW or realtime tests.

2026-12-23 · [Cast latency and release](../examples/sdk/phoneme-window/latency.md) · Windows x64 CPython 3.12.14. Node.js 24.19.0 verified simulated 317 and 997 frame delays, unequal 240/480/960 releases, both 240480-frame mixes and partial edit matched. No listening, DAW or realtime tests.

2026-12-23 · [Hybrid cast playback](../examples/sdk/phoneme-window/hybrid.md) · Windows x64 CPython 3.12.14. Node.js 24.19.0 verified 240480 frames both ways, 12000-frame missing file, live delta and stale request rejection. No listening, DAW or realtime tests.

2026-12-23 · [Isolated cast stems](../examples/sdk/phoneme-window/stems.md) · Windows x64 CPython 3.12.14. Node.js 24.19.0 verified both 12000-frame isolated voices and 240480-frame mix. Rejected reordered stems, changed sample, unknown voice and mix-only solo. No listening, DAW or realtime tests.

2026-12-23 · [Voicebank recovery](../examples/sdk/phoneme-window/backup.md) · Windows x64 CPython 3.12.14. Node.js 24.19.0 verified missing FileBank playback, mixed absence, five refusals and 12000 identical frames after restoration. No listening, DAW or realtime tests.

2026-12-23 · [Stored cast playback](../examples/sdk/phoneme-window/backup.md) · Windows x64 CPython 3.12.14. Node.js 24.19.0 playback with absent registration matched 12000 frames of offline synthesis. Seven refusals, two identity conflicts, three edge slices. No listening, DAW or realtime tests.

2026-12-23 · [Host voice assignments](../examples/sdk/phoneme-window/cast.md) · Windows x64 CPython 3.12.14. Host registry and live singer checks, exact 12000-frame region with pitch and timing edits. No listening, DAW or realtime tests.

2026-12-23 · [Brief vowel before s](../examples/sdk/phoneme-window/tiny-s.md) · Windows x64 CPython 3.12.14. Median absolute RMS deviation from no join fell from 2.04 to 0.39 dB, 62 closer and 18 unchanged. Five ms lost up to 7.75 dB. No listening, DAW or realtime tests.

2026-12-23 · [Short vowel before s](../examples/sdk/phoneme-window/body-s.md) · Windows x64 CPython 3.12.14. Median absolute RMS deviation from no join 2.11 to 0.73 dB. 168 closer and 72 unchanged. Six ms still loses up to 5.23 dB. No listening, DAW or realtime tests.

2026-12-23 · [Gap s join](../examples/sdk/phoneme-window/join-s.md) · Windows x64 CPython 3.12.14. Max first 3 ms RMS gap difference 25.05 to 1.65 dB in 48 comparisons. Two voice and noise traces, six exact score resumes. No listening, DAW or realtime tests.

2026-12-23 · [Gap s rise](../examples/sdk/phoneme-window/gap-s.md) · Windows x64 CPython 3.12.14. Two singer and friction combinations. Largest 0 to 1 frame gap difference fell from 39.27 to 20.81 dB. Two exact partial renders and four exact resumes. No listening, DAW or realtime tests.

2026-12-23 · [Short s rise](../examples/sdk/phoneme-window/rise.md) · Windows x64 CPython 3.12.14. Two synthetic singers and two friction paths. Less RMS loss in 36 of 72 isolated probes, 72 linked probes unchanged, eight exact restarts. No listening, DAW or realtime tests.

2026-12-23 · [Region gaps](../examples/sdk/phoneme-window/gaps.md) · Windows x64 CPython 3.12.14. Lead gap 4500 to 9000 to 4500 frames. Optional isolated s rise lowered initial 6 ms RMS by 11.39 dB. Two exact restarts. No listening, DAW or realtime tests.

2026-12-23 · [Region timing](../examples/sdk/phoneme-window/edge.md) · Windows x64 CPython 3.12.14. Shared boundary across 60 to 120 BPM. Partial lead and reused harmony matched fresh PCM and states. Six rejected edits and one rejected Spanish token. No listening, DAW or realtime tests.

2026-12-23 · [Region cache](../examples/sdk/phoneme-window/cache.md) · Windows x64 CPython 3.12.14. Two partial edits, seek without synthesis, lead-only singer change and rollback on mix failure. Full PCM and checkpoints matched fresh output. No listening, DAW or realtime tests.

2026-12-23 · [Pitch edit region](../examples/sdk/phoneme-window/edit-r.md) · Windows x64 CPython 3.12.14. Four matching 6900-frame previews, four exact partial renders, twelve stale edit or review refusals. No listening, DAW or realtime tests.

2026-12-23 · [Bent trill](../examples/sdk/phoneme-window/curve-r.md) · Windows x64 CPython 3.12.14. Two reference singers, rising and falling 75 ms trills across 60 to 120 BPM. Eight exact restarts. No listening, DAW or realtime tests.

2026-12-23 · [Short trill](../examples/sdk/phoneme-window/short-r.md) · Windows x64 CPython 3.12.14. Two of 96 direct probes above 50% RMS ratio before adjustment, zero after. Four exact score restarts at 60 to 120 BPM. No listening, DAW or realtime tests.

2026-12-23 · [Spanish trill](../examples/sdk/phoneme-window/trill.md) · Windows x64 CPython 3.12.14. Two synthetic singers, coro and corro, one and four RMS dips. Identical IPA and X-SAMPA WAVs, four exact restarts. No listening, commercial host or realtime tests.

2026-12-23 · [IPA delivery](../examples/sdk/phoneme-window/delivery.md) · Windows x64 CPython 3.12.14 and Node.js 24.19.0. 45 timed pairs, 135 labelled pairs, 12 deliveries. New phones not auditioned or rendered.

2026-12-23 · [Multi s](../examples/sdk/phoneme-window/multi-s.md) · Windows x64 CPython 3.12.14. Two IPA s gates, mixed plan selected for compact and global gate for extended. Eight exact mixed restarts. No listening, DAW or realtime tests.

2026-12-23 · [Cycle s](../examples/sdk/phoneme-window/cycle-s.md) · Windows x64 CPython 3.12.14. 90 original probes improved over off. Six of 96 extra probes regressed. Whole-take selection and six exact score resumes. No listening, DAW or realtime tests.

2026-12-23 · [Gate s](../examples/sdk/phoneme-window/gate-s.md) · Windows x64 CPython 3.12.14. 90 direct vowel-s-a probes. Peak RMS change dropped in 89 and increased in one compact /isa/ case. Six exact score resumes. No listening, DAW or realtime tests.

2026-12-23 · [Vowel margins](../examples/sdk/phoneme-window/local-late-core.md) · Windows x64 CPython 3.12.14. 96 direct post-consonant probes. Median harmonic distance 0.1272 to 0.0251. Both 6 ms margins exact in all 96 probes. Six exact score resumes. No listening, DAW or realtime tests.

2026-12-23 · [Late vowels](../examples/sdk/phoneme-window/late-linked.md) · Windows x64 CPython 3.12.14. 96 direct post-consonant probes. Median harmonic distance 0.1272 to 0.0251. Vowel margins changed in 16 cases. Six exact score resumes. No listening, DAW or realtime tests.

2026-12-23 · [Linked vowels](../examples/sdk/phoneme-window/linked-vowels.md) · Windows x64 CPython 3.12.14. 96 direct vowel sequences across two profiles. Median harmonic distance to control 0.1371 to 0.0238. Four exact resumes on separate score. No external editor verification. No listening, DAW or realtime tests.

2026-12-23 · [Short guard](../examples/sdk/phoneme-window/short-guard.md) · Windows x64 CPython 3.12.14. 120 short vowel probes across two profiles. Ten onset corrections suppressed at 50 ms, all 58-tick signals unchanged against guard. Four exact resumes on separate score. No external editor verification. No listening, DAW or realtime tests.

2026-12-23 · [Vowel pairs](../examples/sdk/phoneme-window/vowel-pairs.md) · Windows x64 CPython 3.12.14. 276 direct vowel transitions at three pitches. Guard reduced peak change in 66, increased in zero. Four exact resumes on separate score. No external editor verification. No listening, DAW or realtime tests.

2026-12-23 · [Vowel vibrato](../examples/sdk/phoneme-window/vowel-vibrato.md) · Windows x64 CPython 3.12.14. Two reference singers /m i a i/. Peak 5 ms level change reduced at three of four transitions, one unchanged. Four exact resumes. No external editor verification. No listening, DAW or realtime tests.

2026-12-23 · [Phrase vibrato](../examples/sdk/phoneme-window/phrase-vibrato.md) · Windows x64 CPython 3.12.14. Three-note /mi/ matched single-note stems and mixes for both reference singers. Four resumes matched. Full linear bends with matching endpoints only. No external editor verification. No listening, DAW or realtime tests.

2026-12-23 · [Bend vibrato](../examples/sdk/phoneme-window/bend-vibrato.md) · Windows x64 CPython 3.12.14. Node 24.19.0 reconstructed pitch bend plus vibrato and undo across 60 to 75 BPM. Added pitch error mean 1.62 cents in 79 PCM windows. Full-note linear curves only. No external editor verification. No listening, DAW or realtime tests.

2026-12-23 · [Host vibrato](../examples/sdk/phoneme-window/host-vibrato.md) · Windows x64 CPython 3.12.14. Node 24.19.0 reconstructed edited and restored vowel across 60 to 75 BPM. Estimated 4.998 and 6.257 Hz from PCM. Rebuild sampled curves after tempo edits. No external editor verification. No listening, DAW or realtime tests.

2026-12-23 · [Rest pitch](../examples/sdk/phoneme-window/rest-pitch.md) · Windows x64 CPython 3.12.14. Node 24.19.0 reconstructed a resized final ɛ and undo. Linear and step pitch, nine local 50 ms measurements within 1.06 cents. No external editor verification. No listening, DAW or realtime tests.

2026-12-23 · [Rest resize](../examples/sdk/phoneme-window/rest-resize.md) · Windows x64 CPython 3.12.14. Node 24.19.0 reconstructed a resized final ɛ after a rest and undo. Checkpoint restart matched full synthesis, including 46560 verified overlap frames. No final pitch curve. No external editor verification. No listening, DAW or realtime tests.

2026-12-23 · [Stem resize](../examples/sdk/phoneme-window/mix-resize.md) · Windows x64 CPython 3.12.14. Node 24.19.0 reconstructed both stems and mix exactly across four duration changes including truncation and extension beyond the lead. Fixed origins and voice IDs. No external editor verification. No listening, DAW or realtime tests.

2026-12-23 · [Voice tails](../examples/sdk/phoneme-window/mix-tails.md) · Windows x64 CPython 3.12.14. Node 24.19.0 restored both stems and mix for edit, undo and no-op on two profiles. Two rendered voices end 12000 frames apart. Last-event restart matches. No external editor verification. No listening, DAW or realtime tests.

2026-12-23 · [Node mix patch](../examples/sdk/phoneme-window/mix-patch.md) · Windows x64 CPython 3.12.14. Node 24.19.0 restored both stems and mix for edit, undo and no-op on two profiles. Unequal lengths tested on synthetic three-stem input. No state transfer. No external editor verification. No listening, DAW or realtime tests.

2026-12-23 · [Stem PCM patch](../examples/sdk/phoneme-window/stem-patch.md) · Windows x64 CPython 3.12.14. Two profiles, 100 ms /e/. Independent receiver restored both stems on edit and undo, 40 rejections. Equal layout only, no state transfer. No external editor verification. No listening, DAW or realtime tests.

2026-12-23 · [Rest s breath timing](../examples/sdk/phoneme-window/rest-s-clock.md) · Windows x64 CPython 3.12.14. Two /se/ edits. PCM matched from frame 124500 onward despite differing energy states at that boundary. Exact incremental edit and undo. No external editor verification. No listening, DAW or realtime tests.

2026-12-23 · [Rest s pickup edit](../examples/sdk/phoneme-window/rest-s-edit.md) · Windows x64 CPython 3.12.14. 216 isolated comparisons across /se/, /so/ and /su/. Two singers, /se/ after rest, exact incremental audio and states on edit and undo. No external editor verification. No listening, DAW or realtime tests.

2026-12-23 · [Isolated s phase](../examples/sdk/phoneme-window/rest-s-phase.md) · Windows x64 CPython 3.12.14. Engine -restsphase/1. Mean absolute onset level change for 1 ms edits fell from 1.243 to 0.282 dB across 144 comparisons. Both consonant and vowel restarts exact after rest. No external editor verification. No listening, DAW or realtime tests.

2026-12-23 · [Short post-s flat pitch](../examples/sdk/phoneme-window/short-flat-entry.md) · Windows x64 CPython 3.12.14. Engine -sflatentry/2. Short /s/ flat pitch discrepancies fell from 52/80 to 0/80. Both consonant and vowel restarts exact after rest. No external editor verification. No listening, DAW or realtime tests.

2026-12-23 · [Post-s flat pitch](../examples/sdk/phoneme-window/s-flat-entry.md) · Windows x64 CPython 3.12.14. Optional flat pitch onset matching. 32/40 mismatches reduced to 0/40. All 40 rising controls unchanged. Exact PCM and checkpoints on both vowel restarts. No external editor verification. No listening, DAW or realtime tests.

2026-12-23 · [Post-s i offset crest](../examples/sdk/phoneme-window/s-i-offset-crest.md) · Windows x64 CPython 3.12.14. Optional /si/ onset offsets. 48 of 96 probes changed. 32 zero-offset probes unchanged. Exact PCM and checkpoints on both vowel restarts. No external editor verification. No listening, DAW or realtime tests.

2026-12-23 · [Post-s i bend crest](../examples/sdk/phoneme-window/s-i-bend-crest.md) · Windows x64 CPython 3.12.14. Optional /si/ correction on gentle bends. Maximum two-cycle level relative to sustained vowel fell from +3.035 to +1.407 dB across 64 probes. Exact PCM and checkpoints on both vowel restarts. No external editor verification. No listening, DAW or realtime tests.

2026-12-23 · [Post-s i cycle crest](../examples/sdk/phoneme-window/s-i-cycle-crest.md) · Windows x64 CPython 3.12.14. Opt-in /si/ onset control. Peak two-cycle level relative to sustained vowel fell from +2.501 to +1.300 dB across 64 probes. Exact PCM and checkpoints on both vowel restarts. No external editor verification. No listening, DAW or realtime tests.

2026-12-23 · [Singer switch](../examples/sdk/phoneme-window/inventory-switch.md) · Windows x64 CPython 3.12.14. Two singer tables via IPA, two consonant lengths, exact fresh stems, checkpoints and mix. Four matched RMS previews. No external editor verification. No listening, DAW or realtime tests.

2026-12-23 · [Timing resume](../examples/sdk/phoneme-window/inventory-resume.md) · Windows x64 CPython 3.12.14. Lead resumed at 24000, 22560 frames verified. Lower reused. Full and incremental jobs, checkpoints, stems and mix matched. No external editor verification. No listening, DAW or realtime tests.

2026-12-23 · [Timing recall](../examples/sdk/phoneme-window/inventory-timing.md) · Windows x64 CPython 3.12.14. Shared boundary moved from frame 70500 to 66000 across tempo change, both stems and mix match direct IPA editing. Six refusals. No external editor verification. No listening, DAW or realtime tests.

2026-12-23 · [Singer inventories](../examples/sdk/phoneme-window/inventory-exchange.md) · Windows x64 CPython 3.12.14. Two pinned tables, 12 events, eight refusals, identical stems and mix after IPA recall for 112000 frames. No external editor verification. No listening, DAW or realtime tests.

2026-12-23 · [Notation matrix](../examples/sdk/phoneme-window/notation-matrix.md) · Windows x64 CPython 3.12.14. 21 IPA and X-SAMPA pairs round-tripped, three atomic refusals. No external editor verification. No listening, DAW or realtime tests.

2026-12-23 · [Slide region](../examples/sdk/phoneme-window/slide-region.md) · Windows x64 CPython 3.12.14. Paired vibrato and dry pitch estimates across two slides per profile. Held note regression passed. No listening, DAW or realtime tests.

2026-12-23 · [Held region](../examples/sdk/phoneme-window/held-region.md) · Windows x64 CPython 3.12.14. Three same-pitch notes, two host-selected profiles and two exact checkpoint restarts per singer. No listening, DAW or realtime tests.

2026-12-23 · [Region vibrato](../examples/sdk/phoneme-window/region-vibrato.md) · Windows x64 CPython 3.12.14. 5 and 6 Hz PCM measurements, 20-cent control measured 19.52 cents. No listening, DAW or realtime tests.

2026-12-23 · [Region pitch](../examples/sdk/phoneme-window/region-pitch.md) · Windows x64 CPython 3.12.14. 36 vowel observations across saved edits and singer changes. Maximum absolute deviation 0.236 cents rounded. No listening, DAW or realtime tests.

2026-12-23 · [Region phones](../examples/sdk/phoneme-window/region-events.md) · Windows x64 CPython 3.12.14. Saved IPA and X-SAMPA per voice, clipped pitch targets, ambiguous language preserved, exact region PCM. No listening, DAW or realtime tests.

2026-12-23 · [First region](../examples/sdk/phoneme-window/score-region.md) · Windows x64 CPython 3.12.14. Full in-memory synthesis from score, two file bank settings and unequal endings matched full WAV intervals. No listening, DAW, speed or realtime tests.

2026-12-23 · [Region ends](../examples/sdk/phoneme-window/region-ends.md) · Windows x64 CPython 3.12.14 and Node 24.19.0. Checked external formant bank binding, distinct voice ends and unequal engine tails. Four mixes matched original regions. No listening, DAW or realtime tests.

2026-12-23 · [PCM regions](../examples/sdk/phoneme-window/render-region.md) · Windows x64 CPython 3.12.14. Verified two-voice intervals from checkpoint rerenders through tail. Requires matching prior render. No speed, DAW or realtime tests.

2026-12-23 · [Lip join](../examples/sdk/phoneme-window/lip-join.md) · Windows x64 CPython 3.12.14. Opt-in vowel to /ɸ/ overlap. Two singers, exact suffix from frame 107000, gaps of 1, 48 and 960 frames unaffected. No listening, DAW or realtime tests.

2026-12-23 · [Brief lip](../examples/sdk/phoneme-window/brief-lip.md) · Windows x64 CPython 3.12.14. Opt-in /ɸ/ attack, 120 synthetic probes with identical release and vowel PCM. Two-voice partial mix matched fresh. No listening, DAW or realtime tests.

2026-12-23 · [Low vowel onsets](../examples/sdk/phoneme-window/valley-cycles.md) · Windows x64 CPython 3.12.14. Cycle weighting suppressed phase-dependent boosts on MIDI 36 in two singers. 144 synthetic probes, no listening, DAW or realtime tests.

2026-12-23 · [Vowel onset](../examples/sdk/phoneme-window/air-valley.md) · Windows x64 CPython 3.12.14. Opt-in --air-valley reduced the local RMS dip after /ɸ/ for two singers. No listening, DAW or realtime tests.

2026-12-23 · [Fricative notation](../examples/sdk/phoneme-window/fricative-map.md) · Windows x64 CPython 3.12.14. Shared 21-pair IPA and X-SAMPA table. Two fricatives, two selectable singers, identical WAVs by notation. No listening, DAW or realtime tests.

2026-12-23 · [Rest boundary resume](../examples/sdk/phoneme-window/rest-resume.md) · Windows x64 CPython 3.12.14. Opt-in rest-edge/1, 48 kHz internal rests, exact PCM, mix and state after restart. No listening, speed, DAW or realtime tests.

2026-12-23 · [Frame pickups](../examples/sdk/phoneme-window/frame-pickups.md) · Windows x64 CPython 3.12.14 and Node 24.19.0. Pinned 48 kHz origin, isolated starts and pre-rest releases, exact fresh IPA renders, full lead and reused lower. No listening, DAW or realtime.

2026-12-23 · [Frame boundaries](../examples/sdk/phoneme-window/frame-boundaries.md) · Windows x64 CPython 3.12.14 and Node 24.19.0. Two 600-frame moves across a tempo change, four selected pronunciations, 82 events and 249600 mix frames verified. No listening, DAW or realtime.

2026-12-23 · [Saved pronunciation batches](../examples/sdk/phoneme-window/saved-batch.md) · Windows x64 CPython 3.12.14 and Node 24.19.0. Four journal choices across two voices, 82 timed events per pass, untouched voice reused and exact undo. Fixture dictionary only, no listening, DAW or realtime.

2026-12-23 · [Saved pronunciation](../examples/sdk/phoneme-window/saved-pronunciation.md) · Windows x64 CPython 3.12.14. Manual X-SAMPA replay, IPA equality and exact undo, unchanged lower request. Spanish dictionary preview only. No listening, DAW or realtime.

2026-12-23 · [Singer and pitch review](../examples/sdk/phoneme-window/singer-pitch-review.md) · Windows x64 CPython 3.12.14 and Node 24.19.0. Seven stale reviews rejected before reuse, full and partial lead renders match fresh IPA with unchanged lower voice. One reference engine, no listening, DAW or realtime.

2026-12-23 · [Registered singer selection](../examples/sdk/phoneme-window/singer-nasal-release.md) · Windows x64 CPython 3.12.14. Three switches and exact lower voice reuse, two built-in singers and one registered formant bank. 45 of 47 paired release estimates improved with --nasal-blend. No listening, DAW or realtime.

2026-12-23 · [Nasal release pitch](../examples/sdk/phoneme-window/nasal-release-pitch.md) · Windows x64 CPython 3.12.14 and Node 24.19.0. Identical glottal pulses, two exact restarts, 90 of 96 paired WAV estimates improved with --nasal-blend. No listening, DAW or realtime.

2026-12-23 · [Nasal gate line](../examples/sdk/phoneme-window/nasal-gate-line.md) · Windows x64 CPython 3.12.14 and Node 24.19.0. 121 notes, two exact resumes, 9 paired nasal onset estimates and 96 paired release estimates. No listening, DAW or realtime.

2026-12-23 · [Bent nasal body](../examples/sdk/phoneme-window/bent-nasal-body.md) · Windows x64 CPython 3.12.14. 44 of 108 transitions changed, 216 exact restarts, 36 ms added lookahead. Same reference engine. No listening, DAW or realtime.

2026-12-23 · [Delayed vowel attacks](../examples/sdk/phoneme-window/delayed-attack.md) · Windows x64 CPython 3.12.14 and Node 24.19.0. IPA and X-SAMPA, 200-frame release edit, exact partial render and 32 pitch segments. Same reference engine only. No listening, real DAW or realtime.

2026-12-23 · [Curved vowel attack](../examples/sdk/phoneme-window/curved-attack.md) · Windows x64 CPython 3.12.14. --keep-vowel-attack, 135 unchanged leading consonants and 270 exact resumes. Synthetic 48 kHz, no DAW, listening or realtime.

2026-12-23 · [Short curved vowel nuclei](../examples/sdk/phoneme-window/curved-core.md) · Windows x64 CPython 3.12.14. --curved-vowel-core, 90 comparisons with same-vowel harmonics, unchanged incoming PCM and exact resumes. Synthetic 48 kHz only, no listening, DAW or realtime.

2026-12-23 · [Linear bend vowel transitions](../examples/sdk/phoneme-window/curved-vowels.md) · Windows x64 CPython 3.12.14 Node 24.19.0. --curved-vowel-level, 41/72 smaller RMS deviations, 18 exact resumes and 40 independently checked windows. Synthetic 48 kHz only, no listening, DAW or realtime.

2026-12-23 · [Tuned vowel transitions](../examples/sdk/phoneme-window/tuned-vowels.md) · Windows x64 CPython 3.12.14. --tuned-vowel-level, 68/162 lower RMS deviations, 54 exact resumes. Ten IPA/X-SAMPA mappings including e and o. Matched short-slide control in check_vowel_level.py. Synthetic 48 kHz only, no listening, DAW or realtime.

2026-12-23 · [Short tuned vowel level](../examples/sdk/phoneme-window/short-offset.md) · Windows x64 CPython 3.12.14. heldoffsetfade/1 replaces the combined flags cache identity. 36 exact resumes and two measured transitions across 125 to 60 BPM. Synthetic 48 kHz only, no listening, DAW or realtime.

2026-12-23 · [Held vowel offset slide](../examples/sdk/phoneme-window/held-offset-slide.md) · Windows x64 CPython 3.12.14 Node 24.19.0. Optional --held-offset-slide at gate tuning points, +1350 and -1375 cents, 3456 frames of lookahead, two exact resumes. Synthetic 48 kHz only, no listening, DAW or realtime.

2026-12-23 · [Held vowel language selection](../examples/sdk/phoneme-window/held-language.md) · Windows x64 CPython 3.12.14 Node 24.19.0. ipa-choice/3 via X-SAMPA host, three notes, two joins, five source events to four, six inconsistent links rejected. Synthetic 48 kHz, no listening, DAW or realtime test.

2026-12-23 · [Language-filtered IPA offers](../examples/sdk/phoneme-window/language-offers.md) · Windows x64 CPython 3.12.14. offline-selection/1 through the X-SAMPA host. Two explicit choices, stale source and changed offers blocked. Synthetic 48 kHz only, no listening, real DAW or realtime.

2026-12-23 · [Ranked singer language choices](../examples/sdk/phoneme-window/language-cache.md) · Windows x64 CPython 3.12.14. ipa-choice/5 now filters whole candidate sequences using optional host language limits. Two exact stem and mix comparisons, one cached refusal and updated diagnostics on reuse. No listening, real DAW or realtime test.

2026-12-23 · [Singer language limits](../examples/sdk/phoneme-window/language-limits.md) · Windows x64 CPython 3.12.14. Optional host policy on final IPA per bound voice. Six refusals and four explicit substitutions checked. 12 events, two stems and mix unchanged. Five language tags on built-in profiles only. No listening, DAW or realtime test.

2026-12-23 · [Vibrato hold slopes](../examples/sdk/phoneme-window/hold-slope.md) · Windows x64 CPython 3.12.14 Node 24.19.0. +score-vib/4 replaces /3. 30 exact resumes, 2002 subdivisions, both stems and mix matched full synthesis. Synthetic 48 kHz only. No listening, DAW or realtime test.

2026-12-23 · [Vibrato hold edits](../examples/sdk/phoneme-window/hold-edge.md) · Windows x64 CPython 3.12.14 Node 24.19.0. +score-vib/3 replaces /2. 21 exact vowel resumes, 481 subdivision checks, two stems and mix matched full synthesis at 24 ticks. Synthetic 48 kHz only. No listening, DAW or realtime test.

2026-12-23 · [Vibrato hold detection](../examples/sdk/phoneme-window/vibrato-hold.md) · Windows x64 CPython 3.12.14 Node 24.19.0. +score-vib/2 replaces /1. Twelve 48 kHz probes across three vowels. 2400 held frames unmodified. The 50 to 75 ms hold edit matched full synthesis. Faster ornaments remain ambiguous. No listening, DAW or realtime test.

2026-12-23 · [Sustained vibrato level](../examples/sdk/phoneme-window/vowel-motion.md) · Windows x64 CPython 3.12.14 Node 24.19.0. Offline 48 kHz +score-vib/1, 13/24 changed with exact resumes. The measured 4 to 6 Hz duet vowel span fell from 3.306 to 1.750 dB. Repeated ornaments may trigger adjustment. No DAW, listening or realtime test.

2026-12-23 · [Vowel pitch turns](../examples/sdk/phoneme-window/s-turn.md) · Windows x64 CPython 3.12.14 and Node 24.19.0. glottal-formants-file-sair-bend/3 replaces /2. 90 split and resume probes. Score-authored 5 Hz vibrato, 25 ms vowel edit with exact stems and mix. No DAW, listening or realtime test.

2026-12-23 · [Tempo split vowel level](../examples/sdk/phoneme-window/s-tempo.md) · Windows x64 CPython 3.12.14 and Node 24.19.0. glottal-formants-file-sair-bend/2 replaces /1 for --s-bend-level. 72 synthetic 48 kHz split and resume checks. At 120 to 60 BPM both stems and mix matched explicit score points. No listening, DAW or realtime test.

2026-12-23 · [Sibilant bend level](../examples/sdk/phoneme-window/s-bend.md) · Windows x64 CPython 3.12.14 and Node 24.19.0. Optional glottal-formants-file-sair-bend/1, 48 kHz. Nine vowels at four pitches, ±100 cents to zero over 100 ms. 24/72 changed with exact resumes. A 25 ms onset edit matched full synthesis on both stems and mix. No DAW, listening or realtime test.

2026-12-23 · [Sibilant vowel level](../examples/sdk/phoneme-window/s-register.md) · Windows x64 CPython 3.12.14 and Node 24.19.0. Optional glottal-formants-file-sair-level/1, 48 kHz. Nine vowels at eight MIDI pitches, 31/72 adjusted with exact resume. No pitch curves on adjusted notes, listening, DAW or realtime test.

2026-12-23 · [Short sibilant overlap](../examples/sdk/phoneme-window/short-s-air.md) · Windows x64 CPython 3.12.14. Optional glottal-formants-file-sair/2, 48 kHz. Nine vowels at MIDI 69, 162 exact resumes, 36 exclusions. Two 400-frame /s/ gates in a duet. Legacy /1 stems and mix identical. No listening, DAW or realtime test.

2026-12-23 · [Sibilant air overlap](../examples/sdk/phoneme-window/s-air.md) · Windows x64 CPython 3.12.14. Optional glottal-formants-file-sair/1 at 48 kHz. Eight joins in four duet conditions, 143280 exact resume frames and maximum absolute pitch error 0.717 cents over 16 selected /i/ windows. No listening, DAW or realtime test.

2026-12-23 · [Independent pitch receiver](../examples/sdk/phoneme-window/pitch-reader.md) · Windows x64 Node 24.19.0 and CPython 3.12.14. Two 12-event renders at 48 kHz, linear and step curves, 10 invalid plans rejected. Peak absolute estimated error 0.204 cents across 18 selected 30 ms vowel windows. Integral frames per tick only. No listening, DAW or realtime test.

2026-12-23 · [Independent phoneme diagnostics](../examples/sdk/phoneme-window/read-issues.md) · Windows x64 Node 24.19.0 and CPython 3.12.14. Two 12-event preflights at 48 kHz, four missing vowels per take, 15 inconsistent inputs rejected. Integral frames per tick only. No playback, DAW or realtime test.

2026-12-23 · [External formant bank](../examples/sdk/phoneme-window/formant-bank.md) · Windows x64 CPython 3.12.14, 48 kHz. Two locally pinned files, 60485 different lead samples, lower reused. Restored and edited mixes matched full renders. Missing and replaced files rejected. Five reduced inventories diagnosed before synthesis. Synthetic vowels only. No sampled voicebank, DAW, listening or realtime test.

2026-12-23 · [Host singer binding](../examples/sdk/phoneme-window/bound-singer.md) · Windows x64 CPython 3.12.14, 48 kHz. Mixed notation, 11 invalid bindings blocked before render, 3 exact mix comparisons, 240480 frames starting at 12000. Built-in vowel profiles only, no real voicebank, model, listening or DAW test.

2026-12-23 · [Joint timing and pitch preview](../examples/sdk/phoneme-window/joint-edit.md) · Windows x64 CPython 3.12.14, 48 kHz. Python shared-edge/1 capability, four partial takes, two undos, verified duet with lower voice reused. No DAW or listening.

2026-12-23 · [Pitch point preview](../examples/sdk/phoneme-window/pitch-edit.md) · Windows x64 CPython 3.12.14, 48 kHz. Four IPA and X-SAMPA edits matched full PCM and states. Two repeat and undo pairs, one unchanged lower voice reused. No listening, DAW or write-back.

2026-12-23 · [Cross-note nasal bends](../examples/sdk/phoneme-window/cross-note-bend.md) · Windows x64 CPython 3.12.14, 48 kHz, 44 glides to authored targets, maximum pickup change 400 to 1.35 cents per frame. Eight exact resumes. Prior edits at or after pickup onset are excluded. No listening or DAW test.

2026-12-23 · [Cross-note nasal pitch](../examples/sdk/phoneme-window/cross-note-nasal.md) · Windows x64 CPython 3.12.14, 48 kHz, 44 glides, maximum oscillator step 400 to 0.476 cents. PCM estimates available for 7/44 at −5 ms and 44/44 at +10 ms. Six exact resumes. No listening or DAW test.

2026-12-23 · [Connected nasal pickups](../examples/sdk/phoneme-window/nasal-legato.md) · Windows x64 CPython 3.12.14, 48 kHz. Two 12-note lines per singer, 150 to 100 BPM, 24 ticks of anticipation. Maximum excess 3.21 dB off, 2.07 dB delayednasal3, 1.72 dB delayednasal4. Reran 60 accelerating cases, 37.5 ms maximum now 1.25 dB. No listening or DAW test.

2026-12-23 · [Short nasal tempo change](../examples/sdk/phoneme-window/nasal-tempo.md) · Windows x64 CPython 3.12.14, 48 kHz, 100 to 150 BPM within /m n/. Across 60 cases maximum excess fell from 3.62 to 2.37 dB. Two voices each matched 400560 frames across notation. No listening or DAW test.

2026-12-23 · [Nasal release range](../examples/sdk/phoneme-window/nasal-range.md) · Windows x64 CPython 3.12.14, 48 kHz. Two voices, eight pitches, three note offsets. Maximum nasal excess 3.82 to 2.40 dB. IPA and X-SAMPA matched for 805080 frames per voice. No listening or DAW test.

2026-12-23 · [Delayed nasal release](../examples/sdk/offline-singing/delayed-nasal.md) · Windows x64 CPython 3.12.14, 48 kHz, 4 of 36 changed, MIDI 72 /ma na/ final nasal 10 ms maximum excess 3.19 to 1.12 dB. Four exact resumes. No listening or DAW test.

2026-12-23 · [Delayed vowel attack](../examples/sdk/offline-singing/cv-opening.md) · Windows x64 CPython 3.12.14, 48 kHz, 36 cases of /m n s/ into /a i/. Maximum 10–20 ms excess fell from 3.14 to 1.67 dB. Two exact resumes. No listening or DAW test.

2026-12-23 · [High vowel release shape](../examples/sdk/offline-singing/gap-tail.md) · Windows x64 CPython 3.12.14. 96 cases, gaptail2/1. Mean decay difference 1.310 to 1.012 dB across 24 upper pairs and 1.564 to 1.236 dB across 9 extra short gaps. Three 50 ms controls unchanged. No listening or DAW test.

2026-12-23 · [Pitch bends before short gaps](../examples/sdk/offline-singing/gap-bends.md) · Windows x64 CPython 3.12.14, 48 kHz, 9 cases, 3 changed only in the final 20 ms. Same-voice note overlap rejected. No listening or DAW test.

2026-12-23 · [Short-gap context comparison](../examples/sdk/offline-singing/gap-contexts.md) · Windows x64 CPython 3.12.14, 48 kHz, 60 cases before /ma na a/, identical early and aligned WAVs when enabled. No DAW or listening test.

2026-12-23 · [Short-gap vowel balance](../examples/sdk/offline-singing/gap-vowels.md) · Windows x64 CPython 3.12.14, 60 releases before /s/, 10 ms RMS spread decreased on both reference profiles. No DAW or listening test.

2026-12-23 · [Paired rest edits](../examples/sdk/phoneme-window/short-rest.md) · Windows x64 CPython 3.12.14, eight reversible onset positions, 25 ms lead gap across 120 to 60 BPM. No listening or DAW test.

2026-12-23 · [Pre-rest IPA release](../examples/sdk/phoneme-window/releases.md) · Windows x64 CPython 3.12.14, 48 kHz, 9000 silent lead frames, full and reused WAVs matched. No listening or DAW test.

2026-12-22 · [Isolated IPA lead-ins](../examples/sdk/phoneme-window/lead-ins.md) · Windows x64 CPython 3.12.14, 48 kHz, fixed frame 12000 and 208980 output frames including tail. No listening or DAW test.

2026-12-22 · [Voice event boundaries](../examples/sdk/phoneme-window/boundaries.md) · Windows x64 CPython 3.12.14, 48 kHz, onset 70500 to 66000, vowel fixed at 76500. Full lead, reused lower. No DAW or listening test.

2026-12-22 · [Saved voice policies](../examples/sdk/phoneme-window/voice-policies.md) · Windows x64 CPython 3.12.14, two reference processes at 48 kHz, strict inventory refusal and full/partial stem comparison. No DAW or listening test.

2026-12-22 · [Pronunciation edit history](../examples/sdk/phoneme-window/batch.md) · Windows x64 CPython 3.12.14 and Node 24.19.0, four mixed-language edits with one base, 6056 vs 24163 bytes, six PCM matches before WAV normalization. No DAW or listening test.

2026-12-22 · [Saved pronunciations](../examples/sdk/phoneme-window/candidates.md) · Windows x64 CPython 3.12.14 and Node 24.19.0, mixed ja/en/es, two preview timbres, rejection of stale edits, independent voice timings. No listening or DAW test.

2026-12-22 · [Phoneme candidates / 音素候補](../examples/sdk/phoneme-window/candidates.md) · Windows x64 Python example, eight dictionary entries, eight IPA ↔ X-SAMPA pairs. [Timed nasal trial](../../../../examples/sdk/phoneme-window/check_xsampa_nasal.py) verified 36 timed events round trip with 686880 identical PCM frames on extended. Uppercase N remains unmapped. No general G2P or audio test.

2026-12-22 · a055168aa · [C# singing stem transfer](../examples/sdk/offline-singing/native-stems.md#en) Windows, Node 24.19.0 to .NET Framework, 166 blocks per voice. No DAW or real-time test.

2026-12-22 - b991f9fe2 - [Pitch curve trim](../../../../tools/audio_editing.md#trim-curve) - Windows x64 Python preview and Node, 12 exact WAVs across four vocals. Fractional endpoints require opt-in rounding. Listening and DAW checks pending.

## Stable native OSTFP reading

The optional Package C ABI 1 contract covers reading within caller limits: exact archive identity, local member verification, external bytes selected by the host, and a verified Score overview for supported stored OSTFP. The accepted pairs are OSTFP 1.4.0 with Core 5.4.0 and OSTFP 2.0.0 with Core 6.0.0. Check the status and findings, then consult `operations.readScore` before using `scoreOverview`. The host retains the original bytes. Full project opening and playback have separate checks.

[Stable scope and report fields](../../../../sdk/SCOPE.json) · [C API and consumer](../../../../sdk/abi/README.zh.md) · [SDK 1.1.27 evidence](../../../releases/receipts/SDK-1.1.27.json)

2026-12-22 · 5bfc4dd55 · [Japanese stem inspection](../examples/sdk/offline-singing/morning-timing.md#en) Windows, two assignments, 34 gates, 136 sine controls, exact full PCM, CPython 3.12.14. Listening pending.

2026-12-22 · 6b8328d94 · [Japanese glide minimum](../examples/sdk/offline-singing/morning-timing.md#en) Windows, two assignments, 4/4 narrower semitone transitions, exact full PCM, CPython 3.12.14. Listening pending.

2026-12-22 · ac6993e61 · [Japanese glide timing](../examples/sdk/offline-singing/morning-timing.md#en) Windows, two assignments, 34 variable pitch transitions, exact full PCM, CPython 3.12.14. Listening pending.

2026-12-22 · 995fab6b1 · [Japanese pitch transitions](../examples/sdk/offline-singing/morning-pitch.md#en) Windows, two assignments, 34 pitch transitions, exact full PCM, CPython 3.12.14. Listening pending.

2026-12-22 · 92f76388b · [Japanese phrase dynamics](../examples/sdk/offline-singing/morning-arc.md#en) Windows, two assignments, 40 stem and 20 mix joins, exact full PCM, CPython 3.12.14. Listening pending.

2026-12-22 · 10284a72c · [Japanese phrase release](../examples/sdk/offline-singing/blue-morning.md#en) Windows, two assignments, 15 notes per voice, 2 rests, exact full PCM, CPython 3.12.14. Listening pending.

2026-12-22 · fb1104bdd · [Mixed consonant lengths](../examples/sdk/offline-singing/varied-s.md#en) Windows, two assignments, 24 mixes, 4 lengths, exact full PCM, CPython 3.12.14. Listening pending.

2026-12-22 · bc7989e62 · [Upper-band consonant balance](../examples/sdk/offline-singing/upper-s.md#en) Windows, two assignments, 48 mixes, 28 corrected consonants, exact full PCM, CPython 3.12.14. Listening pending.

2026-12-22 · 0b01e3b3c · [Dual-band consonant balance](../examples/sdk/offline-singing/dual-s.md#en) Windows, two assignments, 24 mixes, 3 corrected consonants, exact full PCM, CPython 3.12.14. Listening pending.

2026-12-22 · 9d454c3b8 · [Fricative balance](../examples/sdk/offline-singing/band-s.md#en) Windows, two assignments, 48 mixes, 33 corrected consonants, exact full PCM, CPython 3.12.14. Listening pending.

2026-12-22 · f6acb6d53 · [Short consonant support](../examples/sdk/offline-singing/short-s.md#en) Windows, two assignments, 24 mixes, 6.25 and 12.5 ms, exact full PCM, CPython 3.12.14. Listening pending.

2026-12-22 · c5375d3f6 · [Three-syllable mix support](../examples/sdk/offline-singing/chain-s.md#en) Windows, two assignments, 24 mixes, 12 corrected transitions, exact full PCM, CPython 3.12.14. Listening pending.

2026-12-22 · 8b8399c75 · [Connected syllable attenuation](../examples/sdk/offline-singing/joined-s.md#en) Windows, two assignments, 24 mixes, 12 rest controls, exact full PCM, CPython 3.12.14. Listening pending.

2026-12-22 · 6c96b5b96 · [Level-aware vowel focus](../examples/sdk/offline-singing/weighted-s.md#en) Windows, two assignments, 4 offsets, 3 faders, 48 mixes, exact full PCM, CPython 3.12.14. Listening pending.

2026-12-22 · bc83784c0 · [Staggered vowel focus](../examples/sdk/offline-singing/focus-s.md#en) Windows, two assignments, 75 ms overlap, 2 velocities, exact full PCM, CPython 3.12.14. Listening pending.

2026-12-22 · 48d57ede0 · [High vowel dynamics](../examples/sdk/offline-singing/dynamics-s.md#en) Windows, two assignments, 32 high vowels, 2 velocities, exact full PCM, CPython 3.12.14. Listening pending.

2026-12-22 · ef7b7aadc · [Local vowel shifts](../examples/sdk/offline-singing/shift-s.md#en) Windows, two assignments, 48 high vowels, 3 lengths, exact full PCM, CPython 3.12.14. Listening pending.

2026-12-22 · 51d92556a · [High vowel lengths](../examples/sdk/offline-singing/length-s.md#en) Windows, two assignments, 48 high vowels, 3 lengths, exact full PCM, CPython 3.12.14. Listening pending.

2026-12-22 · 79bf3e2a4 · [High vowel harmonics](../examples/sdk/offline-singing/high-s.md#en) Windows, two assignments, 16 high vowels, 288 controls, exact full PCM, CPython 3.12.14. Listening pending.

2026-12-22 · 8fc856f5a · [High sa phase](../examples/sdk/offline-singing/peak-sa.md#en) Windows, two assignments, 4 high sa entries, 192 controls, exact full PCM, CPython 3.12.14. Listening pending.

2026-12-22 · 44bf2c797 · [Sa register](../examples/sdk/offline-singing/register-sa.md#en) Windows, two assignments, 12 sa entries, 48 sine controls, exact full PCM, CPython 3.12.14. Listening pending.

2026-12-22 · 8c1e6cfef · [Vowel rotations](../examples/sdk/offline-singing/rotate-s.md#en) Windows, two assignments, 64 entries, four rotations, exact full PCM, CPython 3.12.14. Listening pending.

2026-12-22 · 5841c3aa1 · [Connected s vowels](../examples/sdk/offline-singing/s-vowels.md#en) Windows, two assignments, 16 entries, 1 bypass, exact full PCM, CPython 3.12.14. Listening pending.

2026-12-22 · ef5fea14b · [Overlapping envelope](../examples/sdk/offline-singing/contour-si.md#en) Windows, two assignments, 480 RMS windows, exact full PCM, CPython 3.12.14. Listening pending.

2026-12-22 · dd8501f8c · [Vowel envelope](../examples/sdk/offline-singing/envelope-si.md#en) Windows, two assignments, 288 RMS windows, exact full PCM, CPython 3.12.14. Listening pending.

2026-12-22 · c7e8894a0 · [Residual phase](../examples/sdk/offline-singing/residual-si.md#en) Windows, two assignments, 720 phase probes, exact full PCM, CPython 3.12.14. Listening pending.

2026-12-22 · ea9bf2023 · [Early turns](../examples/sdk/offline-singing/early-si.md#en) Windows, two assignments, 288 pitch probes, exact full PCM, CPython 3.12.14. Listening pending.

2026-12-22 · 8382941db · [Pitch turns](../examples/sdk/offline-singing/turn-si.md#en) Windows, two assignments, 144 pitch probes, exact full PCM, CPython 3.12.14. Listening pending.

2026-12-22 · b6c20e29a · [Pitch bends](../examples/sdk/offline-singing/bend-si.md#en) Windows, two assignments, 108 pitch probes, exact full PCM, CPython 3.12.14. Listening pending.

2026-12-22 · 42ba6856e · [Vowel onset](../examples/sdk/offline-singing/settle-si.md#en) Windows, two assignments, 60 pitch probes, exact full PCM, CPython 3.12.14. Listening pending.

2026-12-22 · 00ee66275 · [Adaptive sibilants](../examples/sdk/offline-singing/adaptive-si.md#en) Windows, two assignments, 20 gates, exact full PCM, CPython 3.12.14. Listening pending.

2026-12-22 · 91aac023d · [Soft sibilants](../examples/sdk/offline-singing/soft-si.md#en) Windows, two assignments, 8 gates, exact full PCM, CPython 3.12.14. Listening pending.

2026-12-22 · fef398b32 · [Velocity refresh](../examples/sdk/offline-singing/refresh-velocity.md#en) Windows, Node 24.19.0, two assignments, 630 of 677 blocks reused, exact full PCM, CPython 3.12.14. Listening pending.

2026-12-22 · fa17761b8 · [Velocity cache](../examples/sdk/offline-singing/cache-velocity.md#en) Windows, Node 24.19.0, two assignments, exact loop and full PCM, CPython 3.12.14. Listening pending.

2026-12-22 · 0627824e4 · [Velocity ranges](../examples/sdk/offline-singing/slice-velocity.md#en) Windows, Node 24.19.0, two assignments, 76 exact PCM ranges, CPython 3.12.14. Listening pending.

2026-12-22 · abb4fff5e · [Velocity replay](../examples/sdk/offline-singing/receive-velocity.md#en) Windows, Node 24.19.0, two assignments, stored and replay WAV match, CPython 3.12.14. Listening pending.

2026-12-22 · 50a84e58b · [Legato velocity](../examples/sdk/offline-singing/legato-velocity.md#en) Windows, two assignments, six measured vowel joins, full PCM match, CPython 3.12.14. Listening pending.

2026-12-22 · cfbbd16df · [Velocity remix](../examples/sdk/offline-singing/remix-si.md#en) Windows, two assignments, no engine process during remix, full PCM match, CPython 3.12.14. Listening pending.

2026-12-22 · 23d0e5f18 · [Dynamics and pitch](../examples/sdk/offline-singing/intent-si.md#en) Windows, two assignments, two velocities, 12 pitch probes, full PCM match, CPython 3.12.14. Listening pending.

2026-12-22 · 291cfb195 · [High notes](../examples/sdk/offline-singing/support-si.md#en) Windows, two assignments, eight raised vowels, full PCM match, CPython 3.12.14. Listening pending.

2026-12-22 · 2313da68e · [Short notes](../examples/sdk/offline-singing/register-si.md#en) Windows, two assignments, 16 short gates, full PCM match, CPython 3.12.14. Listening pending.

2026-12-22 · 78e6eb226 · [Swapped duet](../examples/sdk/offline-singing/swap-si.md#en) Windows, two assignments, 20 boundaries, full PCM match, CPython 3.12.14. Listening pending.

2026-12-22 · cb2f83e88 · [Routed duet](../examples/sdk/offline-singing/cross-s.md#en) Windows, two reference processes, 12 spectral windows, full PCM match, CPython 3.12.14. Listening pending.

2026-12-22 · f96192906 · [Level-dependent sibilant control](../examples/sdk/offline-singing/local-deess.md#en) Windows, 4 casts, 48 spectral windows, 6 kHz peak step 40 to 1, CPython 3.12.14. Listening pending.

2026-12-22 · 92c16af82 · [Overlapping consonants](../examples/sdk/offline-singing/paired-s.md#en) Windows, 4 casts, 48 spectral windows, 2 backing pitch resumes, CPython 3.12.14. Listening pending.

2026-12-22 · eecd7a555 · [Staggered voices](../examples/sdk/offline-singing/staggered-si.md#en) Windows, 4 casts, two independent ends, 2 backing pitch resumes, CPython 3.12.14. Listening pending.

2026-12-22 · d936311c8 · [Duet mix](../examples/sdk/offline-singing/connected-mix.md#en) Windows, 4 casts, 20 transitions, verified render receipts, CPython 3.12.14. Listening pending.

2026-12-22 · bb5a58051 · [Connected releases](../examples/sdk/offline-singing/connected-s.md#en) Windows, two resumed pitch edits, ten lead releases, five duet regressions, six controls, CPython 3.12.14. Listening pending.

2026-12-22 · a856c0b84 · [Onset phase](../examples/sdk/offline-singing/phase-si.md#en) Windows, two vowel seeks, 264 internal phase probes, 24 controls, 4 ms exceptions, CPython 3.12.14. Listening pending.

2026-12-22 · 5d53744c3 · [Low vowel periods](../examples/sdk/offline-singing/cycle-si.md#en) Windows, two vowel seeks, 192 isolated gates, 4 ms exceptions, CPython 3.12.14. Listening pending.

2026-12-22 · bf9973386 · [Vowel attack](../examples/sdk/offline-singing/ease-si.md#en) Windows, two vowel seeks, 164 isolated gates, low-note exceptions, CPython 3.12.14. Listening pending.

2026-12-22 · 72989b0f3 · [Vowel seek](../examples/sdk/offline-singing/join-si.md#en) Windows, two vowel seeks, six controls, 28 WAV probes, CPython 3.12.14. Listening pending.

2026-12-22 · 2140a71fe · [External /si/](../examples/sdk/offline-singing/engine-si.md#en) Windows, two external pitch resumes, 28 WAV probes, CPython 3.12.14. Listening pending.

2026-12-22 · 47e988cdb · [Duet /si/](../examples/sdk/offline-singing/duet-si.md#en) Windows, two casts, one friction source, 20 ms WAV spectra, CPython 3.12.14. Listening pending.

2026-12-22 · 045aab9d4 · [Duet balance](../examples/sdk/offline-singing/duet-fader.md#en) Windows, two casts, ten shared gates, 20 held-out windows, CPython 3.12.14. Listening pending.

2026-12-22 · b386520d9 · [Vowel level](../examples/sdk/offline-singing/duet-vowel-gain.md#en) Windows, 20 vowels, 208 pitch samples, four processed stem matches, CPython 3.12.14. Listening pending.

2026-12-22 · 4222997d5 · [Sustain preview](../examples/sdk/offline-singing/sustain-preview.md#en) Windows, two singers, 208 pitch samples, four partial matches, Node 24.19.0, CPython 3.12.14. Listening pending.

2026-12-22 · 5df7f07ae · [Steady entry](../examples/sdk/offline-singing/steady-entry.md#en) Windows, two singers, 384 repeated attacks, two exact resumes, CPython 3.12.14. Listening pending.

2026-12-22 · 41718f1d7 · [Phrase entry](../examples/sdk/offline-singing/phrase-entry.md#en) Windows, two singers, 96 attack probes, two exact resumes, CPython 3.12.14. Listening pending.

2026-12-22 · 1b2de3483 · [Rest release](../examples/sdk/offline-singing/rest-release.md#en) Windows, two singers, eight rest gates, two partial mixes exact, CPython 3.12.14. Listening pending.

2026-12-22 · 8a1a70865 · [Pitch edit PCM differences](../examples/sdk/offline-singing/pitch-dependency.md#en) Windows, two singers, four edit and undo matches, CPython 3.12.14. Listening pending.

2026-12-22 · 79213b747 · [Graded consonant level](../examples/sdk/offline-singing/graded-s.md#en) Windows, 36 duration probes, eight partial PCM matches, CPython 3.12.14. Listening pending.

2026-12-22 · 1159f1175 · [Relative consonant level](../examples/sdk/offline-singing/relative-s.md#en) Windows, 192 DSP cases, eight partial PCM matches, CPython 3.12.14. Listening pending.

2026-12-22 · ab0b78fe9 · [Sibilant attacks](../examples/sdk/offline-singing/parallel-sibilant.md#en) Windows, 48 DSP cases, eight partial PCM matches, CPython 3.12.14. Listening pending.

2026-12-22 · 3ade659be · [Adaptive vowel filters](../examples/sdk/offline-singing/adaptive.md#en) Windows, 112 DSP cases, three partial PCM matches, old pin playback only, CPython 3.12.14. Listening pending.

2026-12-22 · de697699a · [Rapid vowel filters](../examples/sdk/offline-singing/rapid.md#en) Windows, 96 DSP cases, two partial PCM matches, CPython 3.12.14. Listening pending.

2026-12-22 · b09b7fb52 · [Brief vowel filters](../examples/sdk/offline-singing/brief.md#en) Windows, 96 DSP cases, two partial PCM matches, CPython 3.12.14. Listening pending.

2026-12-22 · 0b2afe506 · [Parallel vowel filters](../examples/sdk/offline-singing/parallel.md#en) Windows, two casts, four partial PCM matches, CPython 3.12.14. Listening pending.

2026-12-22 · baf21ff63 · [OSTFP pitch approach](../examples/sdk/offline-singing/approach.md#en) Windows Node 24.19.0, 3 ranges, two casts, four partial WAVs exact, CPython 3.12.14. Listening pending.

2026-12-22 · cb33de8cd · [OSTFP selected IPA](../examples/sdk/offline-singing/cast-ranges.md#en) Windows Node 24.19.0, 16 selections, two casts, four IPA mappings, CPython 3.12.14. Listening pending.

2026-12-22 · a180c9a67 · [OSTFP strict tick resynthesis](../examples/sdk/offline-singing/fresh-ticks.md#en) Windows Node 24.19.0, 22 selections, two voices, 42 state resumes, CPython 3.12.14. Listening pending.

2026-12-22 · afe003890 · [OSTFP tick ranges](../examples/sdk/offline-singing/stored-ticks.md#en) Windows Node 24.19.0, 22 selections, two voices, playback only. Listening pending.

2026-12-22 · 60373c9d5 · [OSTFP stored ranges](../examples/sdk/offline-singing/stored-ranges.md#en) Windows Node 24.19.0, 16 selections, two voices, playback only. Listening pending.

2026-12-22 · d4adcdbb0 · [Empty context playback](../examples/sdk/offline-singing/empty-playback.md#en) Windows CPython 3.12.14, verified local lower voice playback, adapter exit 42. Listening pending.

2026-12-22 · 14e298442 · [Leading audio](../examples/sdk/offline-singing/leading-audio.md#en) Windows CPython 3.12.14, two voices, 57 verified selections and two profiles. Listening pending.

2026-12-22 · 534b5d03d · [Sharing render contexts](../examples/sdk/offline-singing/batch-context.md#en) Windows CPython 3.12.14, two voices, 54 verified selections and two profiles. Listening pending.

2026-12-22 · c30b57f47 · [Batch PCM across rests](../examples/sdk/offline-singing/batch-pcm.md#en) Windows CPython 3.12.14, two voices, 28 verified selections and two profiles. Listening pending.

2026-12-22 · fdd59c0f3 · [Descending octave vowel level](../examples/sdk/offline-singing/sweep-fall.md#en) Windows CPython 3.12.14, two voices, 8 external excerpts and two profiles. Listening pending.

2026-12-22 · debd0f49e · [Rising octave vowel level](../examples/sdk/offline-singing/sweep-bridge.md#en) Windows CPython 3.12.14, two voices, 8 external excerpts and two profiles. Listening pending.

2026-12-22 · 391fff3d7 · [Vowel level on rising fifths](../examples/sdk/offline-singing/sweep-support.md#en) Windows CPython 3.12.14, two voices, 8 external excerpts and two profiles. Listening pending.

2026-12-22 · 67a1fa3c7 · [Rising vowel transition](../examples/sdk/offline-singing/sweep-join.md#en) Windows CPython 3.12.14, two voices, 8 external excerpts and two profiles. Listening pending.

2026-12-22 · 30560c83a · [Vowel transition peaks](../examples/sdk/offline-singing/swept-level.md#en) Windows CPython 3.12.14, two voices, 8 external excerpts and two profiles. Listening pending.

2026-12-22 · 16748da14 · [Vowel release balance](../examples/sdk/offline-singing/vowel-release.md#en) Windows CPython 3.12.14, two voices, 4 external excerpts and two profiles. Listening pending.

2026-12-22 · 36656c413 · [Middle register vowel decay](../examples/sdk/offline-singing/register-release.md#en) Windows CPython 3.12.14, two voices, 4 external excerpts and two profiles. Listening pending.

2026-12-22 · 58474c821 · [Low final vowel decay](../examples/sdk/offline-singing/cycle-release.md#en) Windows CPython 3.12.14, two voices, 4 external excerpts and two profiles. Listening pending.

2026-12-22 · 7a111c351 · [Lead release before chorus end](../examples/sdk/offline-singing/chain-exit.md#en) Windows CPython 3.12.14, two voices, 12 external excerpts and two profiles. Listening pending.

2026-12-22 · 1faccfc91 · [Vowel onset recovery](../examples/sdk/offline-singing/quick-recovery.md#en) Windows CPython 3.12.14, two voices, 12 resumes and two profiles. Listening pending.

2026-12-22 · d0516306e · [Short vowel boundary gain](../examples/sdk/offline-singing/quick-level.md#en) Windows CPython 3.12.14, two voices, 12 resumes and two profiles. Listening pending.

2026-12-22 · efcecbe14 · [Tempo changes inside short vowels](../examples/sdk/offline-singing/quick-light.md#en) Windows CPython 3.12.14, two voices, 12 resumes and two profiles. Listening pending.

2026-12-22 · 324a4da2f · [Short consecutive reattacks](../examples/sdk/offline-singing/brief-light.md#en) Windows CPython 3.12.14, two voices, six resumes and two profiles. Listening pending.

2026-12-22 · 0d686d476 · [Light syllable reattack](../examples/sdk/offline-singing/light-reattack.md#en) Windows CPython 3.12.14, two voices, 12 excerpts and three profiles. Listening pending.

2026-12-22 · 28b068daf · [Spanish si onset](../examples/sdk/offline-singing/s-i-rise.md#en) Windows CPython 3.12.14, two voices, 12 excerpts and three profiles. Listening pending.

2026-12-22 · 3bc650069 · [Open vowel to s transition](../examples/sdk/offline-singing/open-s-release.md#en) Windows CPython 3.12.14, two voices, 12 excerpts and three profiles. Listening pending.

2026-12-21 · a3c2537ea · [Relative open vowel balance](../examples/sdk/offline-singing/open-relative.md#en) Windows CPython 3.12.14, two voices, 12 excerpts and three profiles. Listening pending.

2026-12-21 · 405f972ae · [Open vowels before s](../examples/sdk/offline-singing/open-vowel-balance.md#en) Windows CPython 3.12.14, two voices, 12 excerpts and three profiles. Listening pending.

2026-12-21 · 4c9565a38 · [Mixed-language vowel balance](../examples/sdk/offline-singing/open-mid-balance.md#en) Windows CPython 3.12.14, two voices, 12 excerpts and three profiles. Listening pending.

2026-12-21 · 784dee1d3 · [Stepped vowel balance](../examples/sdk/offline-singing/mid-vowel-step.md#en) Windows CPython 3.12.14, two voices, 76 excerpts and two vowels. Listening pending.

2026-12-21 · 0750b31bb · [Curved vowel balance](../examples/sdk/offline-singing/mid-vowel-curve.md#en) Windows CPython 3.12.14, two voices, 64 excerpts and two vowels. Listening pending.

2026-12-21 · 49b73a6a6 · [Sustained vowel balance](../examples/sdk/offline-singing/mid-vowel-balance.md#en) Windows CPython 3.12.14, two voices, 64 excerpts and two vowels. Listening pending.

2026-12-21 · aa65709db · [High pre-note /n/](../examples/sdk/offline-singing/high-rest-n.md#en) Windows CPython 3.12.14, two voices, 48 excerpts and two vowels. Listening pending.

2026-12-21 · edb1232c8 · [Pre-note /n/](../examples/sdk/offline-singing/rest-n-opening.md#en) Windows CPython 3.12.14, two voices, 48 excerpts and two vowels. Listening pending.

2026-12-21 · 8b73240b8 · [Nasal after a rest](../examples/sdk/offline-singing/rest-m-opening.md#en) Windows CPython 3.12.14, two voices, 48 excerpts and two vowels. Listening pending.

2026-12-21 · 37dac9450 · [Vowel after a rest](../examples/sdk/offline-singing/rest-air-span.md#en) Windows CPython 3.12.14, two voices, 40 excerpts and two vowels. Listening pending.

2026-12-21 · 937a66398 · [Vowel before silence](../examples/sdk/offline-singing/vowel-rest-edge.md#en) Windows CPython 3.12.14, two voices, 48 excerpts and two vowels. Listening pending.

2026-12-21 · b03501db8 · [High vowel recovery](../examples/sdk/offline-singing/high-mid-recovery.md#en) Windows CPython 3.12.14, two voices, 8 resumes and two vowels. Listening pending.

2026-12-21 · ac8700deb · [Held vowel slide peaks](../examples/sdk/offline-singing/held-slide-crest.md#en) Windows CPython 3.12.14, two voices, 8 resumes and two vowels. Listening pending.

2026-12-21 · 4d3747c6d · [Held vowel slide level](../examples/sdk/offline-singing/held-slide-level.md#en) Windows CPython 3.12.14, two voices, 4 resumes and lower reuse. Listening pending.

2026-12-21 · 4c74b15bc · [Wide held vowel slides](../examples/sdk/offline-singing/wide-held-slide.md#en) Windows CPython 3.12.14, two voices, 4 resumes and lower reuse. Listening pending.

2026-12-21 · c664eaa4c · [Held vibrato across note splits](../examples/sdk/offline-singing/held-vibrato-ramp.md#en) Windows CPython 3.12.14, two voices, 8 resumes and lower reuse. Listening pending.

2026-12-21 · 8fa20f69f · [Nucleus vibrato across tempo edits](../examples/sdk/offline-singing/nucleus-vibrato.md#en) Windows CPython 3.12.14, two voices, 12 excerpts and partial edit equality. Listening pending.

2026-12-21 · 53f552f8f · [Rapid vowel decay after descending tap](../examples/sdk/offline-singing/tap-fall-decay.md#en) Windows CPython 3.12.14, two voices, 12 excerpts and partial edit equality. Listening pending.

2026-12-21 · efa03a9e8 · [Vowel after descending tap](../examples/sdk/offline-singing/tap-fall.md#en) Windows CPython 3.12.14, two voices, 12 excerpts and partial edit equality. Listening pending.

2026-12-21 · 3b40620f9 · [Octave-crossing tap](../examples/sdk/offline-singing/wide-tap-slide.md#en) Windows CPython 3.12.14, two voices, 10 excerpts and partial edit equality. Listening pending.

2026-12-21 · e1b9294e7 · [Short tap pitch](../examples/sdk/offline-singing/full-tap-slide.md#en) Windows CPython 3.12.14, two voices, 10 excerpts and partial edit equality. Listening pending.

2026-12-21 · 8c5e3a5bc · [Brief voiced tap](../examples/sdk/offline-singing/brief-tap-bridge.md#en) Windows CPython 3.12.14, two lower routes, 10 excerpts and partial edit equality. Listening pending.

2026-12-21 · 960273b9a · [Short and sustained /si/](../examples/sdk/offline-singing/fast-si.md#en) Windows CPython 3.12.14 sientry/2, two lead singers, 101 lengths, partial edit and 24 prior WAVs matched. Listening pending.

2026-12-21 · 60f181f79 · [Vowel attacks after /s/](../examples/sdk/offline-singing/s-vowel-crest.md#en) Windows CPython 3.12.14, two lead singers, 8 excerpts and partial edit equality. Listening pending.

2026-12-21 · 56e06d762 · [High /e/ with pitch lanes](../examples/sdk/offline-singing/upper-rest-e.md#en) Windows CPython 3.12.14 upperreste/3. Vowel-end automation, two lead singers, 4488 windows, partial edit WAV equality. Listening pending.

2026-12-21 - 8577de77f - [Pitch reselection](../../../../tools/audio_editing.md#reselect) - Python preview, 52 selections and 156 exact baseline WAVs. One Node reopen. No DAW or listening claim.
2026-12-21 · af4a51d8d · [Offline audition](../examples/sdk/offline-singing/audition-duet.md#en) Windows x64 Python + Node timing probe, C++ verified playback, full render then slice. No SDK API change.

2026-12-21 - b70b074f0 - [Audio Editing direction and pitch evidence](../../../../tools/audio_editing.md) - 44 and 12 observations checked on four vocals, 12 exact baseline replays. Host source review only. Keep pitch first. Time and note rendering remain planned.

2026-12-23 · [Capability routes](CAPABILITY_ROUTES.md#en) · Windows x64 CPython 3.12.14, SDK 1.1.27. local-route-selective/1 reused 24 measurements and recomputed 14 on three OSTFP fixtures. All matched uncached results. No speed benchmark, full DSP render or DAW.

2026-12-21 - c93f49f69 - [Optional C99 pitch smoothing](../../../../tools/pitch_edge_study.md#smooth-native) - Windows x64 Node 24.22.3, 156/156 WAV hashes matched Python, four changed. External study only. Listening and real DAW checks pending.
2026-12-21 · a890d663c · [C++ offline duet](../examples/sdk/offline-singing/hybrid-duet.md#en) Windows x64, CPython 3.12.14, 13 cases passed. Per-voice exact regeneration or verified stored playback. No SDK ABI change.

2026-12-21 · c08c1ff63 · [Vocal edge smoothing](../../../../tools/pitch_edge_study.md#smooth) · Windows x64 Python 3.12.14 external trial, 156 replays, 4 retained ends met limits and 308 unchanged. Listen for clicks and timbre changes next. No DAW, listening or SDK adoption claim.
2026-12-21 · be3708ac4 · [Native stored singing](../examples/sdk/offline-singing/stored-duet.md#en) Windows x64 C++17 stored ZIP32 playback via a separately trusted singing-playback/1 receipt. Three casts and extracted kit checked. No public ABI or specification change.


2026-12-21 · 78e12d4ed · [Pitch edge positions](../../../../tools/pitch_edge_study.md#offsets) · Windows x64, 156 C99 replays from four overlapping vocal sweeps. Fixed-context f2/up player. 312か所中14か所を調整し、4か所は条件を満たさず現行版を保持。実DAW・聴感は未確認。
2026-12-21 · 1445a93fe · [Stored singing host](../examples/sdk/offline-singing/singing-project.md#en) Node.js reference adapter for verified singing-transfer/2 renders. Stored-only playback, hybrid per-voice routing, strict reproduction, short windows and async timeout tested. No SDK export, native package host or published format change.

[ostf_separation_planar_v1](../sdk/source-separation/README.md#planar) · [2026.12.21-rc.4](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.21-rc.4) · Windows x64, offline C host and dynamically loaded module with shared and static libraries. Mono/stereo HPSS and pitch-comb, progress and cancellation. No DAW or VST3 test.

[separation-host/1](../examples/sdk/separation-host/README.md#en) · Windows x64 C++17 offline example with rc.4. Rejects stale results after edits, undo, replacement and reopening. Full clip copy, no DAW test.

[separation-host/2](../examples/sdk/separation-host/README.md#blocks) · Windows x64 rc.4 block host. 8 kHz mono 180 s and stereo 90 s plus 37 frames. Temporary files, offline only.

[separation-host/3](../examples/sdk/separation-host/README.md#wav) · Windows x64 Python 3.12.14, rc.4. Two PCM16 WAVs matched the whole-clip reference on 12 renders. Eight rollback cases. No project import.

[separation-host/4](../examples/sdk/separation-host/README.md#import) · Windows x64 Python 3.12.14, rc.4. Both methods placed 70,037 frames at 48 kHz in mono and stereo. Temporary timeline only.

[separation-host/5](../examples/sdk/separation-host/README.md#session) · Windows x64 Python 3.12.14. Four committed pairs survived relocation, reopen and resave with exact WAVs. One reference session, no DAW or OSTFP.

[separation-host/6](../examples/sdk/separation-host/README.md#set) · Windows x64 rc.4, Python 3.12.14. 8 kHz mono/stereo blocks, 12 WAV comparisons and 8 rollback cases. Both methods placed and reopened 70,037 frames at 48 kHz. Three placements, six tracks, exact overlapping reads and rejection of a damaged pair. One rate, no DAW or OSTFP.

[separation-host/7](../examples/sdk/separation-host/README.md#remix) · Windows x64 rc.4, Python 3.12.14. Offline stereo float32 WAV with per-track gain and mute. All 70,140 frames matched at block sizes 257 and 4093. Failed reads left no output.

[separation-host/8](../examples/sdk/separation-host/README.md#controls) · Windows x64 rc.4, Python 3.12.14. Saved gain and mute survived move and relocation. Both muted and unmuted WAVs matched for 70,120 frames. Old readers reject /2.

[separation-host/9](../examples/sdk/separation-host/README.md#history) · Windows x64 rc.4, Python 3.12.14. One edit across three outputs. Undo and redo matched 70,116 frames each. Invalid edits preserved redo. 128 in-memory steps.

[separation-host/10](../examples/sdk/separation-host/README.md#cancel) · Windows x64 rc.4, Python 3.12.14. 60 s mix, 88 blocks. Cancel at start, mid-export or final count left no WAV. API and CLI retries matched 70,116 frames.

[separation-host/11](../examples/sdk/separation-host/README.md#queue) · Windows x64 rc.4, Python 3.12.14. One worker matched 70,116 frames. Stale edits, queued and active cancellation, file conflicts and failure cleanup verified.

[separation-host/12](../examples/sdk/separation-host/README.md#status) · Windows x64 rc.4, Python 3.12.14. Polled seven worker states over 60 s of repeated audio and short jobs. Full count did not publish. Late edits invalidated output.

[separation-host/13](../examples/sdk/separation-host/README.md#prepare-cancel) · Windows x64 rc.4, Python 3.12.14. Cancelled at four verification points in pair two. Temporary files closed. Retry matched all 70,116 frames.

[separation-host/14](../examples/sdk/separation-host/README.md#clip-counts) · Windows x64 rc.4, Python 3.12.14. Four stops and two binding errors kept one of two clips verified and zero frames staged. Retry verified both.

[separation-host/15](../examples/sdk/separation-host/README.md#failure) · Windows x64 rc.4, Python 3.12.14. Nine worker failures tested. Status reported stage, code and known clip index without paths. finish kept original exceptions.

[separation-host/16](../examples/sdk/separation-host/README.md#finish-result) · Windows x64 rc.4, Python 3.12.14. Path-free results tested with a real destination conflict and simulated link and cleanup errors. Published WAVs retained.

[separation-host/17](../examples/sdk/separation-host/README.md#submit-result) · Windows x64 rc.4, Python 3.12.14. Ten submission rejection codes, eight slots, recovery and 70,037-frame WAV match with legacy submit. Simulated I/O errors.

[separation-host/18](../examples/sdk/separation-host/README.md#queue-status) · Windows x64 rc.4, Python 3.12.14. Eight slots, six simultaneous job categories and out-of-order collection verified. Completed jobs retain slots until collected.

[separation-host/19](../examples/sdk/separation-host/README.md#cancel-queued) · Windows x64 rc.4, Python 3.12.14. Four waiting exports cancelled. Ready, running and newly started jobs matched 70,116 frames each. Collect to free slots.

[separation-host/20](../examples/sdk/separation-host/README.md#collect) · Windows x64 rc.4, Python 3.12.14. Listed terminal jobs without publishing. Discard preserved an external file. Selected WAV matched all 70,037 frames.

[separation-host/21](../examples/sdk/separation-host/README.md#preview) · Windows x64 rc.4, Python 3.12.14. Two stereo preview reads matched 70,140 saved frames. Discard and changed-size rejection tested. No device playback.

[separation-host/22](../examples/sdk/separation-host/README.md#solo) · Windows x64 rc.4, Python 3.12.14. Stereo mix preview and four solo roles matched 70,140 frames each. Post-gain solo matched the isolated WAV. No hardware playback.

[separation-host/23](../examples/sdk/separation-host/README.md#compare) · Windows x64 rc.4, Python 3.12.14. Original and solo windows matched 70,140 frames per role across four roles. Read retry verified. No playback.

[separation-host/24](../examples/sdk/separation-host/README.md#reconstruction) · Windows x64 rc.4, Python 3.12.14. Original/solo aligned. PCM16 reconstruction on 70,037 synthetic frames per channel, mono HPSS and stereo pitch-comb, no samples above tolerance. No leakage assessment in this test.

[separation-host/25](../examples/sdk/separation-host/README.md#quality) · Windows x64 rc.4, Python 3.12.14. Saved mono HPSS, MIT synthetic. H→P −21.03 dB, P→H −10.94 dB. Eight peaks aligned. First 10 ms lost 1.47–1.98 dB.

[separation-host/26](../examples/sdk/separation-host/README.md#stereo-quality) · Windows x64 rc.4, Python 3.12.14. Synthetic stereo HPSS. 16 peaks aligned, exact channel swap, silent side zero. First 10 ms lost 1.83–4.55 dB.

[separation-host/27](../examples/sdk/separation-host/README.md#interaction) · Windows x64 rc.4, Python 3.12.14. Synthetic stereo HPSS, six fixed-side tests. Adding opposite tone reduced first 10 ms energy by 0.36–2.52 dB. Peaks aligned.

[separation-host/28](../examples/sdk/separation-host/README.md#modes) · Windows x64 rc.4, Python 3.12.14. Synthetic HPSS A/B, linked vs two mono. Offset hit L/R error +1.83 vs +0.42 dB. No listening test.

[separation-host/29](../examples/sdk/separation-host/README.md#prepare-modes) · Windows x64 rc.4, Python 3.12.14. One stereo WAV to linked and independent HPSS. 70,037 frames per pass. Cancellation, retry and relocation verified.

[separation-host/30](../examples/sdk/separation-host/README.md#export-modes) · Windows x64 rc.4, Python 3.12.14. Linked or independent HPSS to two stereo float WAVs. All 70,037 frames matched previews. Starts in JSON. Rollback verified.

[separation-host/31](../examples/sdk/separation-host/README.md#import-modes) · Windows x64 rc.4, Python 3.12.14. Standalone Python import of linked and independent HPSS pairs. 70,140 frames each with padding. Corruption and cancellation tested.

[separation-host/32](../examples/sdk/separation-host/README.md#verify-modes) · Windows x64 rc.4, Python 3.12.14. Standalone HPSS import. Both modes matched original within 0.00004 over 70,037 synthetic frames. Right-only shift detected.

[separation-host/33](../examples/sdk/separation-host/README.md#verify-range) · Windows x64 rc.4, Python 3.12.14. Standalone HPSS reconstruction, seven selections per mode. Verified snapshot reuse, cancellation, retry and one-frame checks.

[separation-host/34](../examples/sdk/separation-host/README.md#error-spans) · Windows x64 rc.4, Python 3.12.14. Synthetic HPSS, right percussion shifted one frame. At 0.00004 the right had 236 linked and 18 independent spans, the left zero. Resume exact.

[separation-host/35](../examples/sdk/separation-host/README.md#error-regions) · Windows x64 rc.4, Python 3.12.14. HPSS stereo navigation. Nine injected error frames formed four regions per mode. Peak reads and resume matched. No DAW UI.


2026-12-21 · 01c0194f6 · [Pitch edge A/B](../../../../tools/pitch_edge_study.md#edge-listen) · Internal f2/up comparison on Windows x64. Balanced start and end pairs with separate identical controls. Muted Edge 159 playback and synthetic answer round trip only. 現行版と試作版の比較用。人の聴感と実DAWは未確認。既存の境界処理とSDKは変更なし。
2026-12-21 · d6df50e74 · [Native singing host](../examples/sdk/offline-singing/native-singing.md#en) singing-host/1 reference example. Windows x64 C++17 embedding CPython 3.12, Node.js parity for two stems, mix and six block reads. Extracted source kit rebuilt locally. Shared projection, no public ABI or real DAW verification.


2026-12-21 · 1a9c423fc · [Native pitch edge study](../../../../tools/pitch_edge_study.md#edge-native) · Windows x64, the same 12 saved vocal edits matched Python via Node alone, the installed rc.8 C ABI client plus C99 edges, and C++17 plus C99 edges. No SDK surface or renderer change. 境界処理はSDK外の比較試験で、実DAWと聴感は未確認。

[Effect folder discovery](../examples/sdk/tools-editing/README.md#effect-roots) · Windows x64 private roots. Both native reference formats survived removal, changed-file rejection and rediscovery with exact state, PCM and OSTFP bytes. Synthetic bundle contents were checked separately. No system-wide scanning, signing or external DAW evidence.

[Saved effect discovery](../examples/sdk/tools-editing/README.md#effect-discovery) · Windows x64 mixed VST3 and CLAP workers verified missing, duplicate and changed candidates, fresh grants, sibling Undo and restart PCM. Host-authorized factories only. [macOS 15 replacement and recovery evidence](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/51041607490/job/157590904846) covers the earlier explicit worker path.

[Unavailable effects](../examples/sdk/tools-editing/README.md#missing-effects) · Windows x64 and macOS 15 VST3 and CLAP reference workers retained each of the three onUnavailable preferences. Sibling edits and Undo, restart with both workers absent, identity rejection and staged recovery verified. The host reports unavailable DSP and does not synthesize fallback sound.

[Saved replacement](../examples/sdk/tools-editing/README.md#saved-replacement) · Windows x64 reference VST3 and CLAP workers verified reloading one device on a shared channel. Fresh session grants, refusal across concurrent save, both workers restarted, exact OSTFP Undo, state and stereo PCM. Same product and binding only.

[Live replacement](../examples/sdk/tools-editing/README.md#live-replacement) · Windows x64 and macOS 15 VST3 and CLAP reference workers verified that a replacement with identical state requires fresh access. Old proposals, receipts and Undo cannot target it. The sibling remains editable. No saved layouts, Project Sync or external DAW coverage.

[CLAP pair](../examples/sdk/tools-editing/README.md#clap-pair) · Windows x64 and macOS 15 arm64 reference hosts verified same-process stereo gain and state isolation through Undo and sibling destruction. Two workers separately verified saved device bindings, restart, stale rejection and Undo on one OSTFP channel. Windows also passed direct OSTFP storage. No external DAW certification.

[Mac native Tools](MAC_PLUGINS.md#en) · Revision 1, two concurrent VST3 instances, VST3 and CLAP OSTFP recall, audition and MIDI take adoption through the existing proposal IID. The new gain diagram records the two controller paths. No SDK declaration change. [Selected-track VST3 audition](MAC_PLUGINS.md#audition) verified two tones, matching PCM across block sizes and early stop on macOS 15 arm64 and Rosetta. [Tempo changes](MAC_PLUGINS.md#tempo-audition) matched direct event timing at 44.1, 48 and 96 kHz in the offline host. [Core Audio](MAC_PLUGINS.md#core-audio) matched both channels at all three rates and on the muted default output at 48 kHz. [Stop and disconnect](MAC_PLUGINS.md#live-stop) matched offline release and silence on both architectures at 48 kHz. [Replay](MAC_PLUGINS.md#replay) after release matched a fresh instrument on the same three pull rates and muted 48 kHz output. [Continuous output](MAC_PLUGINS.md#continuous-output) matched three fresh instruments across two scheduled stops without reopening Core Audio. Audible playback and latency remain unverified.

## Bidirectional file conversion / 双方向ファイル変換

2026-12-21 · [Format matrix](../../../../sdk/features/README.zh.md) · [対応一覧](../../../../sdk/features/README.zh.md) · Track each direction separately. Check external bytes against independent fixtures and compare musical fields after reimport. Record defaults, rounding, omissions and refusals.

| Format | Import to Core | Export from Core | Remaining work |
|---|---|---|---|
| [SMF 1](../examples/sdk/singing/import-smf.md) | Monophonic vocal tracks, automatic running status, lyrics, attack and release velocities, tempo and meter maps, clicks and channels in report, optional clip layout from matching report | Nonoverlapping vocal clips, optional running status, channels by order, ID or matching MIDI, opt-in sharing with conflict checks, fixed or matching MIDI clicks | Broader event support and public SDK integration |
| [MusicXML](../examples/sdk/musicxml-playback/README.md) | Opening tempo and bounded repeats | No general writer | Define and test a common note, rest, lyric and tempo subset in both directions |
| SVP, VSQ/VSQX, VPR, UST/USTX | No direct reader | No direct writer | Document common timing, lyric, pronunciation and curve semantics with independent fixtures. Product adapters stay outside this repository. |

[singing-smf/0.11](../../../../examples/sdk/singing/check_import_smf.py) · Windows Python 3.12.14 reference CLIs. Independent bytes, separate 4096-event tempo and meter tests, simultaneous changes at tick 720 (750 ms), 24 vocal events, 24/12/36 MIDI clocks per click after lyric and pitch edits, channels 3 and 16 restored after splitting clips, reordering same-name tracks and editing lyrics, two clips restored at ticks 120 and 810, all 128 release velocities and omission, 3 status bytes omitted and restored, 126 MIDI and 9 clip report refusals, 64 export refusals plus 5 channel CLI refusals. Shared channel 3 accepted different pitches and a one-tick gap, rejected touching and overlapping equal pitches in both orders. No SDK export or external DAW test.

2026-12-21 · [singing-smf/0.2](../examples/sdk/singing/import-smf.md) · Python reference import now accepts 1–4096 SMF 1 tempo events at fixed meter. Windows Python 3.12.14 verified exact source timing, lyric boundaries, 24 constant-tempo events, 107 rejections and CLI output. Export and preview remain constant-tempo only. No SDK API change.

[Mac plug-in matrix](MAC_PLUGINS.md#en) · Four ad hoc signed Universal 2 reference bundles ran on macOS 15 natively and through Rosetta. VST3 discovery and proposals, CLAP native notes and both gain sessions were checked. No external DAW or Intel hardware claim. Existing SDK figures still apply because the changes concern loading and controller input.

2026-12-21 · [singing-smf/0.1](../examples/sdk/singing/import-smf.md) · Python reference CLI only. SMF 1 to Core 6.0.0 candidate, constant tempo and meter, 1–8 monophonic vocal tracks. Windows Python 3.12.14 matched 24 note and lyric events and rejected 98 invalid or unsupported inputs. No SDK export, native project conversion or external host evidence. Next cover tempo changes.

[SDK feature reference](../../../../sdk/features/README.zh.md) · [SDK機能一覧](../../../../sdk/features/README.zh.md) · [Español](../../../../sdk/features/README.zh.md) · [简体中文](../../../../sdk/features/README.zh.md) · 2026-12-21. The seven tables separate SDK exports, native libraries, reference hosts and offline examples. [Studio integration by operation](../../../STUDIO_INTEGRATION.zh.md) · [Studio結合状況](../../../STUDIO_INTEGRATION.zh.md) · [Español](../../../STUDIO_INTEGRATION.zh.md) · [简体中文](../../../STUDIO_INTEGRATION.zh.md). Source-level findings are separate from SDK conformance.

2026-12-21 · 58ac54237 · [Pitch edge replay](../../../../tools/pitch_edge_study.md#pitch-edge-replay1) · Internal Python to Node replay of 12 saved edits, canonical mono PCM16 at 44.1 kHz. No SDK, ABI or pitch-render-v1 changes. 既存の境界処理の図と測定条件を維持。実DAW・聴感未確認。

2026-12-21 · 316659397 · [External singing host](../examples/sdk/offline-singing/singing-host.md#en) singing-host/1 draft, example JSONL worker and Node.js host callbacks. Strict inspect/render, bound request IDs, aligned PCM and block reads. No SDK export, published standard, engine protocol or native ABI change. Missing-engine OSTFP fallback integration remains separate.

2026-12-21 · 2dd55a29b · [Short tap opening](../examples/sdk/offline-singing/short-lyrics.md#en) optional offline-singing/0.2 reference engine. Requires --tap-opening. Engine identity changes. No added lookahead, checkpoint layout, SDK API, default or protocol change.


2026-12-21 - b7508cb04 - [Vocal edge study](../../../../tools/pitch_edge_study.md#en) Internal comparison only. Existing SDK, ABI and pitch-render-v1 unchanged. No real DAW or listener evidence.

2026-12-21 · b111bf6c8 · [Connected tap opening](../examples/sdk/offline-singing/short-lyrics.md#en) optional offline-singing/0.2 reference example. Requires --tap-smooth. Checkpoint suffix +tap-opening/1 stores two extra bytes for tap length, lookahead increases by 2832 frames at 48 kHz. Rebuild checkpoints for this engine. No SDK API, default or protocol change.


2026-12-21 · 63f7d7523 · [Four vocal takes](../../../../tools/pitch_vocal_audition.md#en) · Internal Windows x64 Python/Node evidence for pitch-render-v1. Twelve exact reopens, 32 audition clips, no listener or DAW acceptance. [4人の持続母音](../../../../tools/pitch_vocal_audition.md#ja) で固定移調と境界を測定。既存の処理図とSDK、ABIに変更なし。

2026-12-21 · e5d65115a · [Upper /mi/](../examples/sdk/offline-singing/short-lyrics.md#en) optional offline-singing/0.2 reference example. Requires --smooth-pickup-mi. Separate engine identity, no default, protocol, checkpoint layout or SDK API change.


2026-12-21 · b2bad4063 · [Pitch audition](../../../../tools/pitch_audition.md#en) · Internal pitch-ratings/1 evidence tool binds the existing 5 listening tasks to 6 verified renders and 20 source-frame excerpts. Synthetic round trip only. Existing DSP figures still describe the same renders. No change to SDK, ABI, release assets or format. [試聴と回答の照合](../../../../tools/pitch_audition.md#ja) は聴感合格を示さない。

2026-12-21 · 739bf9058 · [Rest-length sweep](../examples/sdk/offline-singing/short-lyrics.md#en) offline-singing/0.2 optional reference engine gain ramp. Requires --pickup-mi. Separate capability identity, unchanged default, checkpoint layout, protocol and SDK API.

2026-12-21 · 9eb79c985 · [Rested /mi/](../examples/sdk/offline-singing/short-lyrics.md#en) optional offline-singing/0.2 reference engine. Uses the existing rest checkpoint and a distinct capability identity. No SDK API, protocol, checkpoint layout or default output change.

2026-12-21 · e3ff9b470 · [Settled pitch release](../examples/sdk/offline-singing/short-lyrics.md#en) optional offline-singing/0.2 reference engine. Requires --breath-tail. Linear cents curves only. No SDK API, protocol, checkpoint layout or default output change.

2026-12-21 · 8eb7a3925 · [Morning Sea](../examples/sdk/offline-singing/short-lyrics.md#en) offline-singing/0.2 reference host. Optional --velocity applies velocity_host.py attenuation after matching on all voices. Existing default and SDK API unchanged. Resume the full vowel before cropping.

2026-12-21 · 56342e36d · [Weak vowel recovery](../examples/sdk/offline-singing/short-lyrics.md#en) optional offline-singing/0.2 host CLI. --recover includes contour matching and limits additional gain by window peaks. Existing modes, SDK API and engine protocol unchanged.

2026-12-21 · f5e0e233d · [Batch restart matching](../examples/sdk/offline-singing/short-lyrics.md#en) optional offline-singing/0.2 host CLI. One independent reference per voice/event pair. Validates selections before writing, retains single-target reports and existing engine protocol. No SDK API or format change.

2026-12-21 · 8abe222bc · [Restart contour](../examples/sdk/offline-singing/short-lyrics.md#en) optional offline-singing/0.2 host CLI. Requires both onset windows from the same engine and the original gate duration for resumed matching. No SDK API, protocol or default output change.

2026-12-21 · 278463fcb · [Restart comparison host](../examples/sdk/offline-singing/short-lyrics.md#en) optional offline-singing/0.2 host. Requires exact source and comparison renders with matching capabilities. No SDK API, normative format, engine or checkpoint changes.

2026-12-21 · 2f3db9c63 · [Descending vowels](../examples/sdk/offline-singing/short-lyrics.md#en) optional offline-singing/0.2 reference engine. nasal-core/7 reserves gap code 2 for descending whole tones. Regenerate checkpoints. No SDK API, normative format or default audio change.

2026-12-21 · ab6b5ba61 · [Whole-tone restart](../examples/sdk/offline-singing/short-lyrics.md#en) optional offline-singing/0.2 reference engine. nasal-core/6 reserves code 1 in the gap-level byte for local entry shaping. Rebuild checkpoints on changes. No SDK API, normative format or default PCM change.

2026-12-21 · 81412e161 · [Short gap vowel balance](../examples/sdk/offline-singing/short-lyrics.md#en) offline-singing/0.2 optional engine example. nasal-core/5 adds two bytes for reference level and weight. Regenerate checkpoints when switching. No SDK API, score schema or default engine change.

2026-12-21 · eb57cb043 · [Soft velocity host](../examples/sdk/offline-singing/short-lyrics.md#en) offline-singing/0.2 optional example. The host reads authored velocity from the exact score after dry synthesis. Attenuation is a local policy for aligned single vowels, not a transport field or a normative mapping. No SDK API or default rendering change.

2026-12-21 · 73c85cc67 · [Linked /i/ level](../examples/sdk/offline-singing/short-lyrics.md#en) offline-singing/0.2 optional example. --linked-i-body requires --linked-i and uses nasal-core/4 for the preceding vowel level. Regenerate checkpoints on changes. No default PCM, SDK API or format change. Offline reference only.

2026-12-21 · 3e24f1616 · [Nasal phase lead](../examples/sdk/offline-singing/short-lyrics.md#en) offline-singing/0.2 optional example. 2設定の基音位相・振幅・第2倍音、位相変更と再開を検証。既定音声、再開形式、仕様、SDK公開APIは不変。

2026-12-21 · 1244f0d67 · [Nasal phase](../examples/sdk/offline-singing/short-lyrics.md#en) offline-singing/0.2 internal diagnostic. 位相回転は試験用のみ。再開状態の外部出力、音声生成処理、仕様、SDK公開APIに変更なし。

2026-12-21 · 760c48d3a · [Wide nasal period](../examples/sdk/offline-singing/short-lyrics.md#en) offline-singing/0.2 optional example. 2設定の30 ms鼻音で前後2周期の混合、既知波形での測定誤差、再開、短縮版試聴用ファイルを検証。既定出音・仕様・SDK公開API変更なし。

2026-12-21 · b3b7adfa2 · [Nasal period](../examples/sdk/offline-singing/short-lyrics.md#en) offline-singing/0.2 optional example. 2設定の30 ms鼻音で指定周期近傍の波形推定・位相積分・再開を確認。既定音声、再開形式、仕様、SDK公開APIの変更なし。

2026-12-21 · ee87637b9 · [High /i/ to /n/](../examples/sdk/offline-singing/short-lyrics.md#en) offline-singing/0.2 optional example. 2設定の75 ms母音と30 ms先行鼻音、再開、カーブ付き対照を検証。既定出音・再開形式・仕様・SDK公開API変更なし。

2026-12-21 · 5768033fd · [Brief /i/ resonance](../examples/sdk/offline-singing/short-lyrics.md#en) offline-singing/0.2 optional example. 2設定で30〜120 msの /i/ と後続 /n/ の先行30 ms、区間再開と長音対照を検証。既定出音・仕様・SDK公開APIに変更なし。

2026-12-21 · 5bfd8c99a · [High /i/ resonance](../examples/sdk/offline-singing/short-lyrics.md#en) offline-singing/0.2 optional example. 2設定の /mi/ と /ni/ の倍音・時刻・再開状態を検証。曲線付きと上位共鳴に近い条件を保護。既定出音・仕様・SDK公開API変更なし。

2026-12-21 · 8d8762091 · [Nasal release](../examples/sdk/offline-singing/short-lyrics.md#en) offline-singing/0.2 optional example. 同音・上行・下降時に2設定で検証。音素時刻・ピッチ曲線・再開状態・後続母音PCMを維持。既定音声、公開仕様、SDK公開APIに変更なし。

2026-12-21 · 9f45f756f · [Upper nasal link](../examples/sdk/offline-singing/short-lyrics.md#en) offline-singing/0.2 optional example. 高音の /a/ から /mi/・/ni/ への補正。2設定の時刻・ピッチ曲線、区間再開、PCM上限を確認。追加の先読み・状態形式変更・既定出音変更・SDK公開API変更なし。

2026-12-21 · 2b4c35a00 · [Nasal link](../examples/sdk/offline-singing/short-lyrics.md#en) offline-singing/0.2 optional example. 下降時の母音末尾と鼻音の補正、専用再開状態、シンガー設定間の時刻一致を検証。既定音声・仕様・SDK公開APIの変更なし。

2026-12-21 · 35355a572 · [Low curved entry](../examples/sdk/offline-singing/short-lyrics.md#en) offline-singing/0.2 optional example. 5音高の母音冒頭、追加先読み45 ms、差分と途中再開を検証。既定音声・仕様・SDK公開APIの変更なし。

2026-12-21 · 4f0814aa0 · [Fricative lengths](../examples/sdk/offline-singing/short-lyrics.md#en) offline-singing/0.2 optional example. /s/ の長さ、/h/ と /z/ の対照、位相固定と二声での区間再開を検証。既定音声・仕様・SDK公開APIの変更なし。

2026-12-21 · 0e8de2709 · [Pitch reversals](../examples/sdk/offline-singing/short-lyrics.md#en) offline-singing/0.2 optional example. 1 tickの折り返し編集、長いベンドの保持音高、旧版比較と再開を検証。既定音声・仕様・SDK公開APIの変更なし。

2026-12-21 · af1bb82ab · [Bent vowel attack](../examples/sdk/offline-singing/short-lyrics.md#en) offline-singing/0.2 optional example. 水平・上昇・下降カーブでの周期別補正、カーブ削除、区間再開を検証。既定音声・仕様・SDK公開APIの変更なし。

2026-12-21 · c75d105ae · [Low vowel attack](../examples/sdk/offline-singing/short-lyrics.md#en) offline-singing/0.2 optional example. ピッチカーブのない母音の周期別補正、開始位相、音高編集と途中再開を検証。既定音声・仕様・SDK公開APIの変更なし。

2026-12-21 · ed9fe7be1 · [Voicing after s](../examples/sdk/offline-singing/short-lyrics.md#en) offline-singing/0.2 optional example. 母音立ち上がり、声部単位のシンガー変更、未対応IPA、ピッチ編集と区間再開を検証。既定音声・仕様・SDK公開APIの変更なし。

2026-12-21 · 85ab13e69 · [Brief s join](../examples/sdk/offline-singing/short-lyrics.md#en) offline-singing/0.2 optional example. 子音中のテンポ変化、声部ごとのフレーム丸め、時刻変更と音高変更で異なる再合成範囲を検証。既定音声・仕様・SDK公開APIの変更なし。

2026-12-21 · bf5b76406 · [Sibilant entry](../examples/sdk/offline-singing/short-lyrics.md#en) offline-singing/0.2 optional example. /i/ 末尾、/s/ の先行、鼻音対照と二声の途中再開を検証。既定音声・仕様・SDK公開APIの変更なし。

2026-12-21 · 74f4c7ead · [Short entry](../examples/sdk/offline-singing/short-lyrics.md#en) offline-singing/0.2 optional example. 短い /i/ と /k/ の接続、1 tick差、分割再開を照合。既定音声・仕様・SDK公開APIの変更なし。

2026-12-21 · febd3cfd4 · [Vowel pair](../examples/sdk/offline-singing/short-lyrics.md#en) offline-singing/0.2 optional example. 上行する /ɯ/ → /i/ の音量、区間再開と対照3例を確認。既定音声・仕様・SDK公開APIの変更なし。

2026-12-21 · cb4f44445 · [Vowel link](../examples/sdk/offline-singing/short-lyrics.md#en) offline-singing/0.2 optional example. 日本語とスペイン語の接続で補正後のPCM、保存状態、区間再開を照合。既定音声・仕様・SDK公開APIの変更なし。

2026-12-21 · d8686f547 · [Turn balance](../examples/sdk/offline-singing/short-lyrics.md#en) offline-singing/0.2 optional example. 5音域で基音補正と倍音比、差分合成を照合。既定音声・仕様・SDK公開APIの変更なし。

2026-12-21 · 376a37baa · [Vowel crest](../examples/sdk/offline-singing/short-lyrics.md#en) offline-singing/0.2 optional example. 頂点時刻と音程幅、正弦波での偏り、位相と区間再開を照合。既定音声・仕様・SDK公開APIの変更なし。

2026-12-21 · ddc0abacd · [Vowel return](../examples/sdk/offline-singing/short-lyrics.md#en) offline-singing/0.2 optional example. 下降時の共鳴と次の目標音程、短い母音の境界、途中再開を照合。既定音声・仕様・SDK公開APIの変更なし。

2026-12-21 · a9e3330d1 · [Vowel turn](../examples/sdk/offline-singing/short-lyrics.md#en) offline-singing/0.2 optional example. 低声部の母音共鳴の追従、頂点と下降の差、保存状態からの再開を検証。既定音声・仕様・SDK公開APIの変更なし。

2026-12-21 · 5eda6400b · [Slow clock](../examples/sdk/offline-singing/short-lyrics.md#en) offline-singing/0.2 example. 端数フレームの減速・再加速、時刻、位相、区間再開、差分合成を照合。エンジン・仕様・SDK公開APIの変更なし。

2026-12-21 · 64b7ef6c5 · [Duet clock](../examples/sdk/offline-singing/short-lyrics.md#en) offline-singing/0.2 example. 二声を別々に編集した場合の時刻、スコアとの対応、差分ミックス、試聴条件名を照合。エンジン・仕様・SDK公開APIの変更なし。

2026-12-21 · 82720acdd · [Nasal interval](../examples/sdk/offline-singing/short-lyrics.md#en) offline-singing/0.2 example. 第2倍音が共鳴を横切る例と横切らない例、差分ミックスを確認。既定音声・SDK公開API・仕様は変更なし。

2026-12-21 · 41c6dc4f6 · [Short descents](../examples/sdk/offline-singing/short-lyrics.md#en) offline-singing/0.2 example. 元の波形の周期推定とスコアに沿った時間軸補正を区別。公開SDK・既定音声・仕様は変更なし。

2026-12-21 · 9ca718e46 · [Nasal slide duration](../examples/sdk/offline-singing/short-lyrics.md#en) offline-singing/0.2 example. 子音長と下降時間、時刻変更後の再合成を照合。既定音声・公開SDK・仕様の変更なし。

2026-12-21 · 9e2929dde · [Nasal harmonic crossing](../examples/sdk/offline-singing/short-lyrics.md#en) offline-singing/0.2 example. /nɯ/ の下降時の共鳴調整と複数窓長での出力PCM測定。既定音声・公開SDK・仕様の変更なし。

2026-12-21 · b655e7efe · [Unrounded join and PCM periods](../examples/sdk/offline-singing/short-lyrics.md#en) offline-singing/0.2 example. /nɯ/ の共鳴補正と短区間の周期推定を照合。既定音声・公開SDK・仕様の変更なし。

2026-12-21 · 370dae3fb · [Curved nasal pitch](../examples/sdk/offline-singing/short-lyrics.md#en) offline-singing/0.2 example. ノートの直線・ステップ指定と参照エンジンの先行子音補間を区別。音声処理・公開SDK・仕様の変更なし。

2026-12-21 · c0b6b2751 · [Wide descending nasal](../examples/sdk/offline-singing/short-lyrics.md#en) offline-singing/0.2 example. 前の母音から高音域の /n/ にかけての共鳴と再開を照合。既定音声・公開SDK・仕様の変更なし。

2026-12-21 · 55cc43f77 · [Nasal opening in nu](../examples/sdk/offline-singing/short-lyrics.md#en) offline-singing/0.2 example. /n/ の終端と前音の編集後の再合成を照合。既定音声・公開SDK・仕様の変更なし。

2026-12-21 · aa4930546 · [Nasal opening before close back vowels](../examples/sdk/offline-singing/short-lyrics.md#en) offline-singing/0.2 example. /m/ の音量変化と先行音の編集後の再合成を確認。既定音声・公開SDK・仕様の変更なし。

2026-12-21 · bdffc6031 · [Labial resonance](../examples/sdk/offline-singing/short-lyrics.md#en) offline-singing/0.2 example. /mu/ と /mɯ/ の共鳴補正、編集と分割合成を検証。公開SDK・仕様・既定音声の変更なし。

2026-12-21 · 37f15d378 · [Nasal edits and transcription](../examples/sdk/offline-singing/short-lyrics.md#en) offline-singing/0.2 example. 日本語の鼻音編集と取り消し、再開状態の照合、聞き取りと自然さの別集計。公開SDK・仕様・既定音声は変更なし。

2026-12-21 · 7bd2ffa12 · [Upper nu onset](../examples/sdk/offline-singing/short-lyrics.md#en) offline-singing/0.2 example. 鼻音を識別する +nasal-core/2 の再開と母音の立ち上がりを照合。既定音声・公開SDK・仕様の変更なし。

2026-12-21 · 9f4046202 · [Japanese vowel recovery](../examples/sdk/offline-singing/short-lyrics.md#en) offline-singing/0.2 and ipa-map/1. 未対応の診断、言語限定の近似、シンガー切り替え後の再合成を検証。公開SDK・仕様・既定音声の変更なし。

2026-12-21 · 78876433a · [High close vowels before silence](../examples/sdk/offline-singing/short-lyrics.md#en) optional offline-singing/0.2 example. 休符前の /i u/ と発音編集後の差分合成を照合。既定音声・SDK・仕様の変更なし。

2026-12-21 · 12b76c70c · [Pre-rest breath on medium vowels](../examples/sdk/offline-singing/short-lyrics.md#en) optional offline-singing/0.2 example. 語尾の減衰、休符、音符長変更後の再合成を照合。既定音声・SDK・仕様の変更なし。

2026-12-21 · 3fb00e126 · [Vowel entry after sustained /n/](../examples/sdk/offline-singing/short-lyrics.md#en) optional offline-singing/0.2 example. 補正の併用、状態形式の変更、先読み増加と分割合成を確認。既定音声・SDK・仕様の変更なし。

2026-12-21 · defc155dd · [Descending /no/ release](../examples/sdk/offline-singing/short-lyrics.md#en) optional offline-singing/0.2 example. 3種類の時間窓と鼻音途中の分割合成を検証。既定音声・SDK・仕様の変更なし。

2026-12-21 · 3b882feb0 · [Verified checkpoint excerpts](../examples/sdk/offline-singing/short-lyrics.md#en) offline-singing/0.2 reference CLI only. 保存済みの未編集声部で範囲・再開・先読み・PCM一致を検査。SDK・仕様・合成音の変更なし。

2026-12-21 · 3d00df81d · [Pitch slides across tempo boundaries](../examples/sdk/offline-singing/short-lyrics.md#en) optional offline-singing/0.2 example. 変速位置編集時のホスト全体合成とエンジン直接再開を別々に検証。既定音声・SDK・仕様の変更なし。

2026-12-20 · 261316c62 · [Slower connected /mi/](../examples/sdk/offline-singing/short-lyrics.md#en) optional offline-singing/0.2 example. 100 msの休符後、低声部、従来の速い反復を照合。既定音声・SDK・仕様の変更なし。

2026-12-20 · cabe13f0c · [Connected upper /mi/](../examples/sdk/offline-singing/short-lyrics.md#en) optional offline-singing/0.2 example. 2声で音素境界、再開位相、音程編集後の差分合成を検証。既定音声・SDK・仕様の変更なし。

2026-12-20 · e2576438c · [Pitch reversal on /i/](../examples/sdk/offline-singing/short-lyrics.md#en) optional offline-singing/0.2 local level compensation. ベンド編集後の途中合成と反復母音を検証。既定音声・SDK・仕様の変更なし。

2026-12-20 · c06984d23 · [Low /i/ body](../examples/sdk/offline-singing/short-lyrics.md#en) optional offline-singing/0.2 reference resonance control. 二声の音域別共鳴と途中合成を照合。SDK・仕様・既定音声は変更なし。

2026-12-20 · 8d2a7e67d · [Singer switching and balance](../examples/sdk/offline-singing/short-lyrics.md#en) offline-singing/0.2 host example. 歌手の切り替えと別出力の試聴用ミックスを検証。標準ミックス・SDK・仕様は変更なし。

2026-12-20 · 86dfc18e2 · [Alternating nasal glides](../examples/sdk/offline-singing/short-lyrics.md#en) offline-singing/0.2 reference example with three tempi. 両声部の先行子音と差分合成を照合。SDK・仕様・既定音声は変更なし。

2026-12-20 · 0fc438d86 · [Nasal onset](../examples/sdk/offline-singing/short-lyrics.md#en) optional offline-singing/0.2 attack adjustment. 短い休符後の鼻音と差分合成を検証。既定音声・SDK・仕様は変更なし。

2026-12-20 · a5e272946 · [Rising nasal](../examples/sdk/offline-singing/short-lyrics.md#en) optional offline-singing/0.2 rising pitch control. 鼻音の上行・二声同期・途中再開を検証。既定音声・SDK・仕様の変更なし。

2026-12-20 · 6a1a334b1 · [Nasal glide](../examples/sdk/offline-singing/short-lyrics.md#en) optional offline-singing/0.2 descending pitch control. 1 tickの休符を挟む二声を検証。既定音声・SDK・仕様は変更なし。

2026-12-20 · 0fdb8007f · [One-tick gap](../examples/sdk/offline-singing/short-lyrics.md#en) optional offline-singing/0.2 gain continuity at nasal onsets. 短い休符の無音と再開を検証。既定音声・SDK・仕様の変更なし。

2026-12-20 · e43b9bde7 · [Wind and path](../examples/sdk/offline-singing/short-lyrics.md#en) offline-singing/0.2 example combining existing close-vowel options. 混在歌詞と歌手変更の再合成例。SDK・仕様・既定音声の変更なし。

2026-12-20 · e9e5da934 · [Upper nasal release](../examples/sdk/offline-singing/short-lyrics.md#en) optional offline-singing/0.2 reference adjustment with and without a bend. 高音の鼻音末尾とベンドの差分合成を検証。既定音声・SDK・仕様は変更なし。

2026-12-20 · 08b6013d2 · [Short upper /o/](../examples/sdk/offline-singing/short-lyrics.md#en) optional offline-singing/0.2 reference resonance, two F5 takes and four unrated pairs. 既定音声・SDK・仕様は変更なし。高音の短い母音だけを対象に検証。

2026-12-20 · 7db44b699 · [Vowel duration](../examples/sdk/offline-singing/short-lyrics.md#en) offline-singing/0.2 reference only. Full lower stem after retiming, partial after pitch edit. 2歌手×5条件で新規合成と照合。SDK・仕様・既定音声は変更なし。

2026-12-20 · 860ae35f0 · [Low rising /no/](../examples/sdk/offline-singing/short-lyrics.md#en) optional energy redistribution in the reference engine. No SDK export or schema change. 低声部の鼻音内だけを調整。既存の区間と音程を保ち、聴感は未評価。

2026-12-20 · 3dfd0c826 · [Nasal fourths](../examples/sdk/offline-singing/short-lyrics.md#en) combines existing reference controls in a bilingual example. PCM direction and blind audio pairs verified. No API change. 鼻音の音程移行は参照例のみ。試聴評価は未実施。

2026-12-20 · e2d048384 · [Medial /s/](../examples/sdk/offline-singing/short-lyrics.md#en) optional reference-engine release support with declared lookahead. No SDK or schema change. 日本語とスペイン語の二声で子音のPCMと時刻を保持。聴感未評価。

2026-12-20 · 81b36048b · [Short /u/ balance](../examples/sdk/offline-singing/short-lyrics.md#en) optional reference engine gain correction with the first 10 ms preserved. No SDK or schema change. 音域・長さ・子音別の試験は単体検証。実スコアは2種類で聴感は未評価。

2026-12-20 · 130329c4f · [Short /su/](../examples/sdk/offline-singing/short-lyrics.md#en) optional resonance adjustment in the offline-singing/0.2 reference. Phase trace, sine control and PCM estimates are separate. No public API change. 歌唱時刻は既存の区間表を維持。聞こえる音程と自然さは未評価。

2026-12-20 · 433fed831 · [Short vowels](../examples/sdk/offline-singing/short-lyrics.md#en) in the offline-singing/0.2 reference only. Short /so/ and /su/ measured with two profiles. Final comparison recovered separately after disk exhaustion. 短音の出音を検証。公開API変更なし。試聴未評価。


2026-12-20 · 6734148e5 · [offline-singing/0.2](../examples/sdk/offline-singing/s-curve-tract.md#en) optional curved onset control in the reference engine. The /se/ score clock is unchanged. Five-vowel probes cover two pitch ramps. No public API change. 5母音の音程移行を測定。実スコアの /se/ と単独の音素試験を区別し、聴感評価は保留。

2026-12-20 · 7cb764e9d · [offline-singing/0.2](../examples/sdk/offline-singing/s-curve-tract.md#en) optional reference engine colouring and onset control for /se/ with pitch curves. No SDK export or schema change. ピッチカーブ付きの /se/ で発音時刻と再開を検証。聞き取りと自然さの評価は未実施。

[C ABI usage and outcomes](../../../../sdk/abi/README.zh.md) · [使う場面と得られる結果](../../../../sdk/abi/README.zh.md) · Four languages cover 83 functions. Portable DSP has seven task groups. No export changes.

[C ABI reference](../../../../sdk/abi/README.zh.md) · [C ABIリファレンス](../../../../sdk/abi/README.zh.md) · 83 public declarations across OSTFP, Portable DSP, HPSS and separation. Header coverage only. 各配布版の対応機能は個別に確認してください。

[Portable DSP 2026.12.20-rc.8](../sdk/portable-dsp/README.md#pitch-c-abi) · 283c472ca · [Published preview](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/portable-dsp-v2026.12.20-rc.8), public download and clean installation verified. ABI 1 adds portable_dsp_c_pitch_render for offline mono PCM16. Installed Windows x64 C99 client verified against Python via Node. No SDK Core or file format changes. 原音照合はホスト側。実DAW・聴感は未検証。[Evidence](../../../releases/receipts/portable-dsp-v2026.12.20-rc.8.json)

2026-12-20 · 095a6cd1e · [singing-transport/1](../examples/sdk/offline-singing/variants-transfer.md#en) supports separate fadeOutFrames and fadeInFrames in optional adaptive-split mode. The existing timeline still applies. No SDK export or format changes. 前後の幅を別々に選ぶオフライン参照例。既存の再生区間と時刻を保持。聴感未評価。

[Portable DSP 2026.12.20-rc.7](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/portable-dsp-v2026.12.20-rc.7) · Published the C++17 offline pitch header and optional Node worker. Verified the public ZIP and installed header on Windows x64. No pitch C ABI, DAW or listening qualification.

[C++17 offline pitch](../sdk/portable-dsp/README.md#pitch-cpp) · Independent header-only render of verified mono PCM16 spans and absolute frame curves. The optional Node worker retains the existing receipt contract and source-frame diagrams. No C ABI or SDK package export change.

2026-12-20 · 2cbd21e5c · [singing-transport/1](../examples/sdk/offline-singing/variants-transfer.md#en) adds optional second-difference limits in the offline example. The existing timeline still applies. Phase probes use synthesized tones. No SDK or specification changes. 低音・位相試験は合成した正弦波を使用。再生時刻は既存の区間表と同じ。聴感は未検証。

[Portable DSP 2026.12.20-rc.6](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/portable-dsp-v2026.12.20-rc.6) · Published Node pitch replay reference, verified from the public ZIP on Windows x64. No new SDK exports, DAW or listener qualification.

2026-12-20 · 7794c4f0d · [singing-transport/1](../examples/sdk/offline-singing/variants-transfer.md#en) adds optional offline adaptive fades in the example only. Two casts passed PCM slope and subdivision checks on Windows. No SDK export, schema, real-time or perceptual claim. 歌唱再開時の可変フェードは参照例のみ。既存の区間表はそのまま適用できる。

[Node pitch rendering](../sdk/portable-dsp/README.md#pitch-node) · Node 24 independently renders pitch-session curves without Python. Existing v1 source-frame diagrams still apply. Windows fixture checks cover 16, 44.1 and 48 kHz. Analysis, listening and native DAW integration remain separate.

[Pitch-guided extraction](../sdk/source-separation/README.md#pitch-guided) · [2026.12.21-rc.3 pre-release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.21-rc.3) · In the Python --refine-harmonics example, false changes fell from 16 to zero across 64 synthetic mixtures lasting 80–200 ms. All 16 solo decay controls corrected ±25 cent offsets.

[Pitch-guided extraction](../sdk/source-separation/README.md#pitch-guided) · [2026.12.21-rc.2 pre-release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.21-rc.2) · The Python --refine-harmonics example reduced false guide changes from 16 to 0 in 32 synthetic mixtures. Across four takes by another singer, target error fell in 7 of 8 detuned cases compared with the uncorrected guide.

[Pitch-guided extraction](../sdk/source-separation/README.md#pitch-guided) · [2026.12.21-rc.1 pre-release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.21-rc.1) · The Python example adds --refine-harmonics. Target error fell in all 24 detuned cases across four VocalSet vowels. Backing leakage increased by up to 2.49 dB.

[Pitch-guided extraction](../sdk/source-separation/README.md#pitch-guided) · [2026.12.20-rc.6 pre-release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.20-rc.6) · The Python example steady-phase/3 accepts stable pitches with exponential decay. Corrections of a +25 cent offset on a synthetic 220 Hz tone rose from 6 to 12 of 12 cases. No false corrections occurred in 96 neighbor tests.

[Pitch-guided extraction](../sdk/source-separation/README.md#pitch-guided) · [2026.12.20-rc.5 pre-release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.20-rc.5) · The Python example uses steady-phase/2 to reduce false corrections. With a 220 Hz target and a 218 or 222 Hz neighbor, changes to the correct guide fell from 30 to 0 across 48 cases.

[Pitch-guided extraction](../sdk/source-separation/README.md#pitch-guided) · [2026.12.20-rc.4 pre-release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.20-rc.4) · Optional guide refinement in the Python example. For a 220 Hz tone with 277 Hz accompaniment, target error fell at ±25 and ±50 cents. The residual strike stayed at frame 72000 with 95.83% peak amplitude. Four VocalSet vowels at +25 cents were unchanged. No continuous tracking or instrument identification.

[Pitch-guided extraction](../sdk/source-separation/README.md#pitch-guided) · [Source Separation 2026.12.20-rc.3 pre-release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.20-rc.3). Three partitions matched in shared and static Windows x64 C hosts. Measured four VocalSet excerpts. Unison and harmonics pass. No instrument isolation, other OS or DAW qualification.

2026-12-20 · develop fb3985cc7 · [singing-transport/1](../examples/sdk/offline-singing/variants-transfer.md#en) supports ordered offline windows, repeated visits and optional cosine fades across discontinuities. Two casts and five jumps checked at 48 kHz. No SDK export, release unit, real host or listening claim. Next measure attack and vowel energy around cuts.

2026-12-20 · develop e255f3739 · [singing-placement/1](../examples/sdk/offline-singing/variants-transfer.md#en) places verified stems and a fixed-gain mix by host frame while retaining off-grid tick diagnostics. Twelve windows tested at 48 kHz, including five contiguous blocks and negative origin. Repository example only. No DAW, realtime or listening evidence. Next compare repeated and discontinuous transport ranges.

2026-12-20 · develop d4764dbcf · [Singing PPQ preflight](../examples/sdk/offline-singing/variants-transfer.md#en) reports signed target fractions, field paths and affected IDs without changing the mixed fixture. Original-clock stored and fresh WAVs verified independently. No SDK export, release unit or real DAW claim. Next test host placement on an incompatible tick grid.

2026-12-20 · develop 4b3be42c2 · [Singing PPQ](../examples/sdk/offline-singing/variants-transfer.md#en) compares 480, 960 and 1920 PPQ in the reference fixture generator and independent receiver. Four WAVs, checkpoints and twelve resumed ranges matched. No general score conversion, SDK export, DAW or listening evidence. Next exercise inexact phoneme and pitch point diagnostics.

2026-12-20 · develop 96f4294a7 · [Fractional singing clocks](../examples/sdk/offline-singing/variants-transfer.md#en) verify 12034 Python/Node positions and twelve resumed intervals at 960 PPQ with decimal step tempos. Repository reference only. No tempo ramps, real DAW or listening evidence. Next compare PPQ resolutions.

2026-12-20 · develop 279c86b88 · [Tempo-crossing singing onset](../examples/sdk/offline-singing/variants-transfer.md#en) checks absolute millisecond timing and shared PCM bounds across a 60→120 BPM change. Eight members and four resumed intervals matched. Reference receiver only, integral frames per tick at 960 PPQ. No listening or real DAW claim. Next test fractional frame clocks.

2026-12-20 · develop 8f99295f5 · [Syllable edits](../examples/sdk/offline-singing/variants-transfer.md#en) preserve a vowel-only harmony while editing an existing /s/ and vowel. Retiming regenerates the lead and reuses the lower WAV. Both stages matched all fresh members and eight resumed slices. Reference example only. No new API, release unit, DAW or listening claim. Next test onset timing across tempo changes.

2026-12-20 · develop 4c14ef006 · [Incremental singing edits](../examples/sdk/offline-singing/variants-transfer.md#en) rebuild the reference OSTFP after a MIDI pitch or shared single-vowel edit. Both stages matched full rendering for every member including checkpoints. No public API, independent release, general package editor, listening or DAW claim. Next test explicit consonant-vowel edits.

2026-12-20 · develop fe6a5fad7 · [singing-transfer/2 ranges](../examples/sdk/offline-singing/variants-transfer.md#en) adds optional voice-bound event checkpoints and an absolute frame range to the reference receiver. All 32 unedited windows matched full PCM. Legacy full rendering and per-voice stored fallback verified. No public API change, independent release unit, real DAW or listening claim. Next verify state invalidation after edits.

2026-12-20 · develop bf6fa2460 · [singing-transfer/2](../examples/sdk/offline-singing/variants-transfer.md) verifies per-voice native or explicitly approximated IPA, singer-specific stored audio and four full offline reproductions. Repository example only, no SDK export or release unit. No listening or real DAW evidence. Next compare stateful range resumes.


2026-12-20 · develop 82d09ad7f · [singing-transfer/1](../examples/sdk/offline-singing/transfer.md) uses SDK 1.1.27 sources and offline-singing/0.1 in a repository example. Python writes an OSTFP, Node checks the score projection and decodes stored stems without an engine. Two tone/1 reconstructions and eight range comparisons passed, with harmonic/1 pitch and diagnostic checks. Japanese IPA probe only. No independent package, SDK export, normative change, real host or listening claim. Next test mixed-language choices.

[Eighth pairs 0.3](../examples/sdk/score-recognition/README.md#eighth-notes) · Opt-in reference CLI. One pair per bar with explicit beam agreement, verified 240-tick Core gates on the two-bar study. [Four beam slopes](../examples/sdk/score-recognition/README.md#sloping-beams) preserve the same attacks on the study. [Printed spacing and downward stems](../examples/sdk/score-recognition/README.md#printed-spacing) add two tested distances and variable stem lengths. [Beat position checks](../examples/sdk/score-recognition/README.md#beat-positions) cover displaced first heads on beat two. [Quarter rest checks](../examples/sdk/score-recognition/README.md#quarter-rests) separate shifted rests from unread beats on the same study. [Review 0.4](../examples/sdk/score-recognition/README.md#long-rests) groups aligned half and whole rests in 4/4. [Review 0.5](../examples/sdk/score-recognition/README.md#mixed-eighths) preserves either order of one eighth note and one eighth rest. On Windows, staff-grid 0.13 matched 60 synthetic inputs with both stem directions and three eighth-rest heights and blocked 333 damaged or ambiguous cases. [Conflict checks](../examples/sdk/score-recognition/README.md#mixed-eighth-conflicts) on Windows with staff-grid 0.14 localized 36 conflicts, blocked 108 incomplete reviews and produced 36 corrected Core candidates. On Windows, [staff-grid 0.15](../../../../examples/sdk/score-recognition/check_adjacent.py) matched 24 shifted inputs and 24 two-beat corrections on the synthetic study. The [staff-grid 0.17 barline study](../examples/sdk/score-recognition/README.md#barline-review) on Windows matched 30 clean and 60 corrected inputs at five final-beat spacings and blocked 120 partial reviews and 12 damaged beats. The [staff-grid 0.18 pitch test](../../../../examples/sdk/score-recognition/check_final_pitch.py) matched 24 clean inputs and 72 corrected inputs at four pitches and two offsets on Windows. No notation export or general rhythm inference.

[Located review 0.2](../sdk/score-recognition/README.md#located-review-02) · Source-tree CLI using the Python SDK, no independent distribution or stable export. Three study inputs verify positional diagnostics, partial edits and stale approval refusal. Seeded mistakes remain separate from [staff-grid 0.3](../examples/sdk/score-recognition/README.md#header-recognition) image checks for meter and key on one engraving. No general OMR, real scanner, multi-voice or repeat conversion.

[Separation results](../sdk/source-separation/README.md#separation-result) · Separate HPSS and instrument-stem capabilities. Windows x64 installed C hosts passed shared and static builds, 44 blocks and partial failures. Python verified paired WAV and JSON delivery and rollback. Instrument methods are unavailable and unevaluated.

[Offline pitch session](../sdk/portable-dsp/README.md#pitch-session-v1) · Separate source-bound analysis, integer-cent curves and render receipts. Two reference hosts reopened six identical WAVs with one engine. Listening acceptance remains open. Existing frame diagrams apply because all positions use the original PCM clock. [Measurements](../../../../sdk/portable-dsp/examples/c-api/pitch_session_results.json)

[Mixed candidate origins](../examples/sdk/scoped-generation/README.md#mixed-history)
uses SDK 1.1.27 reference hosts on Windows with CPython 3.12.14 and Node 24.19.0.
A local melody retry retains a fixed provider bass. Recall reproduces the Python
result digest and Undo restores the original bytes. MixedHistoryTests also
checks denied use and incorrect parents without blocking the local selection.
No live provider, rights verification or DAW. The existing selection diagram
still applies because inspection adds no checkpoint event.

[Saved choice history](../examples/sdk/scoped-generation/README.md#recall) lists prior selections and recalls one into a new comparison with the same pending context. Node restarts between bass and melody retries, recall, application, Undo and Redo. No provider is called to recall a take.

[Single-part retry](../examples/sdk/scoped-generation/README.md#retry-part) creates a pending comparison from one replacement candidate and the stored selection. SQLite replay measures a bass-only difference with retained melody, rejects stale or mismatched records, and verifies Undo and Redo after process restarts.

[Combined melody and bass](../examples/sdk/scoped-generation/README.md#ensemble-infill) validates a complete role selection without changing the active choices. Python and Node compare two v5 combinations, apply and undo both tracks together and reject a bass collision without saving the melody.

[Multi-bar infill](../examples/sdk/scoped-generation/README.md#multi-infill) uses staged-arrangement-v5 for timed pitched bars mapped to one clip. Python and Node preserve D across the 5/4 to 7/8 change, skip a fully occupied first bar, reject a one-tick overlap and undo exactly.

[Retained notes](../examples/sdk/scoped-generation/README.md#infill) adds staged-arrangement-v4 for a single timed melody or bass bar with reused chords. Python and Node replay a 6/8 melody around an unchanged note, reject a one-tick overlap and undo. Both hosts preserve two melody notes at an F to G change. Python also checks a bass rest and a full clip.

[Held notes](../examples/sdk/scoped-generation/README.md#held-edges) reserves both edges of one timed pitched bar for notes in separate clips. The 6/8 melody replay covers exact contact, one-tick rejection and Undo.

[Inside a verse](../examples/sdk/scoped-generation/README.md#inset) covers whole bars within one existing section under reused harmony. Python and Node replay the selected melody and drums, retain the neighboring 3/4 and 4/4 bars and undo the 6/8 edit. Replacement requires a fully authorized target clip.

[Automatic groove](../examples/sdk/scoped-generation/README.md#groove) adds meter-relative v2 gates and v3 drum subdivisions to the staged reference hosts. The four-bar comparison keeps harmony fixed and changes the drum count from 32 to 36. This checkout example has no SDK export or separate distribution.

[Staged arrangement](../examples/sdk/scoped-generation/README.md#staged) is a Python checkout example using Tools revision 1. The selected template, harmony and part chain produces a detached preview. Verified local and simulated AI offers share a record. Existing SDK figures and declarations are unchanged. [Staged JavaScript replay](../examples/sdk/scoped-generation/README.md#staged-review) matched both Python result digests in four Windows cases. [Host-side SQLite sessions](../examples/sdk/scoped-generation/README.md#saved-session) retain candidate records across process restarts. [Multiple rounds](../examples/sdk/scoped-generation/README.md#saved-rounds) restored three levels of Undo and Redo across process restarts on Windows. Branch retention, concurrent selection and failed receipt rollback were checked. [Local patterns](../examples/sdk/scoped-generation/README.md#motif) add triad motif variation, chord-root approaches and a backbeat to existing part settings. The four-bar comparison measures pitch intervals, not listener preference. [Timed parts](../examples/sdk/scoped-generation/README.md#timed-parts) add rests, delayed attacks and variable gates within bar and chord limits. The v1 diagram still covers the initial round. Upgraded sessions require the v2 reader. This remains an example outside OSTFP. Live AI and DAW adoption remain open.

[Score layout 0.1.0-rc.1 preview](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)



[Stable scale additions](../examples/sdk/tools-editing/README.md#compare-score-edits) · SDK 1.x revision 1. Windows x64, Windows Server 2022 and Ubuntu 24.04 packaged consumers verified 286 Core cases per SDK and 20 paired host scenarios. The Windows VST3 fixture separately verified 10 scale pairs. The writer preserves existing Scale and Chord bytes and rejects conflicting IDs. See scaleAdditions in sdk/SCOPE.json.

[MIDI session preview](../examples/sdk/tool-session/README.md#installed-midi-session) · Python development wheel and separate npm Tool on Windows x64. The host supplies a track instrument, transactions and Undo. Core 6.0.0 supports whole static Take Groups. The isolated consumer checks selection and grant races, exact token preservation and SQLite rollback. No external DAW or listening claim.

[Score workspace preview](../examples/sdk/tools-editing/README.md#compare-score-edits) · The development Python wheel installs `ostf-score-edit`. Windows x64 tested the generated launcher with three operations on Core 6.0.0 and score-only OSTFP, competing saves, rollback, reopen and byte-exact single Undo. No released package, TypeScript CLI or independent DAW integration is implied.

[Immediate parameter changes](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · Revision 1 proposal checks in both installed SDKs cover 240 cases. Windows x64 VST3 and CLAP reference gain modules passed synchronous Apply, audio checks and Undo. Separate VST3 switch and choice tests passed saved round trips. Uncertain readback requires reopening. Independent DAW behavior remains unverified.

[Stable block automation validation](../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal) · SDK 1.x revision 1 step and linear ramp proposal decisions. Windows x64 installed Python and TypeScript consumers checked 900 boundary cases. VST3 and CLAP gain fixtures verified offline steps at frames 1 and 3. Scheduling across requests, real-time deadlines and native ramp playback remain separate.

[Stable saved device automation points](../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit) · SDK 1.x numeric step lanes. Windows x64 installed consumers produced identical OSTFP bytes for insertion, replacement and removal. SQLite reopen and Undo restored each original. Separate native VST3 Tool, Project Sync, VST3 and CLAP gain fixtures verified audio and competing saves. Independent DAW persistence is outside the SDK contract.

[Stable Parameter Catalog reads](../examples/sdk/tools-editing/README.md#read-a-typed-parameter-catalog) · SDK 1.x revision 1. Windows x64 installed Python and TypeScript consumers passed 122 paired cases. A separate CLAP pair checkpoint verified numeric gain isolation, restart and Undo. The SDK guarantee covers catalog decoding. Request binding belongs to the client. Native writes and independent DAWs are separate.

[Stable Project Sync notifications](../examples/sdk/tools-editing/README.md#refresh-background-harmony-after-a-commit) · SDK 1.x serialized in-process polling. Windows x64 installed Python and TypeScript packages passed 24 delivery orders each, competing publication and a paired harmony edit/Undo. No durable transport or independent DAW claim. See projectSyncNotifications in sdk/SCOPE.json.

[Stable selected note splitting](../examples/sdk/tools-editing/README.md#run-the-windows-vst3-comparison) · SDK 1.x revision 1 for direct notes in one Clip. Windows x64, Windows Server 2022 and Ubuntu 24.04 packaged consumers verified 268 Core cases per SDK and 22 paired host scenarios. Windows reference VST3 comparison verified 10 split pairs, including competing edits before commit and Undo. See selectedNoteSplit in sdk/SCOPE.json.

[Stable selected note velocity](../examples/sdk/tools-editing/README.md#compare-score-edits) · SDK 1.x revision 1 for direct notes in one Clip. Windows x64, Windows Server 2022 and Ubuntu 24.04 [local wheel and npm replay](../../../../tools/check_selected_velocity.py) verifies 147 Core cases per SDK, 22 paired Core and OSTFP scenarios and 16 prelaunch refusals. Scope and exclusions in sdk/SCOPE.json under selectedNoteVelocity. Host persistence and other Tools operations are rated separately.

[Stable Python Tools negotiation](../sdk/python/README.md#tools-negotiation) · The [isolated wheel consumer](../examples/sdk/tool-session/README.md#python-negotiation) passed 2,048 cases on Windows and Ubuntu. The published 1.1.27 wheel also passed on Windows. Both imports return independent results. Host execution remains separate.

[Stable TypeScript and JavaScript Tools negotiation](../sdk/typescript/README.md#tools-negotiation) · The [strict packed consumer](../examples/sdk/tool-session/README.md#negotiation) passed 2,048 cases each on Windows and Ubuntu. The published 1.1.27 baseline also passed on Windows. Discovery and DAW execution remain separate.

[Tools audition and take adoption](../examples/sdk/tool-session/README.md#en) · Optional revision 1 examples use existing SDK 1.1.27 negotiation and Core reads. Memory and SQLite verified the same saved Comp switch and exact Undo. The new MIDI diagram illustrates playback eligibility. Native VST3 and actual DAW audio remain open.

[Split a rest before the playing bar](../sdk/multi-rests/README.md#split-playhead) · Divide a saved rest at the start of the playing measure. Each side must retain at least two bars. 0.25.0-rc.1 · Public preview ZIP downloaded and verified at both ends of every bar on both passes. One part, fixed visits. No DAW or renderer test. (D6-113, Windows x64 CLI, CPython 3.12.14)

[Reveal the playing measure](../sdk/multi-rests/README.md#reveal-playhead) · Open the playing bar in a saved multi-measure rest. Keep remaining runs of two or more grouped. 0.23.0-rc.1 · Candidate. One part, fixed visits. No DAW or renderer test. (D6-113, Windows x64 CLI, CPython 3.12.14)

[Follow a multi-measure rest](../sdk/multi-rests/README.md#rest-playhead) · Locate the current bar within a saved rest group by Performance Tick. [0.22.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.22.0-rc.1) · Public preview. One part, fixed visits. No DAW or renderer test. (D6-113, Windows x64 CLI, CPython 3.12.14)

[Locate sounding notes](../sdk/multi-rests/README.md#playhead) · Find the measure, staff and current tied fragment for each sounding note in a voice. [0.20.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.20.0-rc.1) · Public preview. One voice in one part. No DAW or renderer test. (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27)

[Inspect repeated notes](../sdk/multi-rests/README.md#phrase-visits) · Find the playback positions of a written selection by voice, retaining note IDs and visit IDs. 0.18.0-rc.1 · Candidate. One voice in one part. No DAW or renderer test. (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27)

[Transpose a phrase](../sdk/multi-rests/README.md#transpose-phrase) · Shift chords and later notes by whole semitones in one voice. Keep ties, dynamics, other voices and the key signature. [0.17.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.17.0-rc.1) · Public preview. One voice in one part. No DAW or renderer test. (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27)

[Stretch a phrase](../sdk/multi-rests/README.md#stretch-phrase) · Scale durations and spacing around the fixed selection start. Reject fractional ticks. 0.16.0-rc.1 · Candidate. One voice in one part. No DAW or renderer test. (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27)

[Delete a phrase](../sdk/multi-rests/README.md#delete-phrase) · Erase a chord and later notes in one voice. Keep later bars and other voices in place. Optionally group the empty bars into multi-measure rests. 0.15.0-rc.1 · Candidate. One part. No DAW or rendering test. (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27)

[Move a phrase](../sdk/multi-rests/README.md#move-phrase) · 0.14.0-rc.1 candidate. Shift a chord and the following note together, even across their old positions. Keep IDs, spacing and the lower voice. Rebuild ties at barlines. (Python SDK 1.1.27, Windows x64 CLI)

[Copy a phrase](../sdk/multi-rests/README.md#phrase) · 0.13.0-rc.1 candidate. The Python SDK 1.1.27 example copies a triad and a later note with their leading silence and spacing. The bass stays in place. A note anywhere in the destination voice within the target range blocks the entire edit. No DAW tested.

[Copy a note or chord](../sdk/multi-rests/README.md#copy) · [public preview 0.12.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.12.0-rc.1). The Python SDK 1.1.27 example copies a triad across a barline with three new ties. The original notes, bass and dynamics stay in place. No DAW tested.

[Move a note or chord](../sdk/multi-rests/README.md#move) · [public preview 0.11.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.11.0-rc.1). The Python SDK 1.1.27 example moves an upper triad across a barline. All three notes get ties, the bass stays in place and the following two bars stay grouped. No DAW tested.

[Assign individual chord pitches](../sdk/multi-rests/README.md#revoice) · [public preview 0.10.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.10.0-rc.1). The Python SDK 1.1.27 example holds E in C–E–G while moving C to A and G to F in one edit. Ties and dynamics follow note IDs across pitch crossings. No DAW tested.

[Transpose selected chord members](../sdk/multi-rests/README.md#transpose-tones) · [public preview 0.9.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.9.0-rc.1). In the Python SDK 1.1.27 example, raising E and G together by three semitones changes C–E–G to C–G–A♯. Ties, dynamics and the following grouped rest remain intact. No DAW tested.

[Delete several chord members](../sdk/multi-rests/README.md#delete-tones) · [public preview 0.8.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.8.0-rc.1). In the Python SDK 1.1.27 example, deleting E and G together preserves the ties and dynamic on C. Delete all members and specify a range to group bars silent in all voices. No DAW tested.

[Add a chord member](../sdk/multi-rests/README.md#add-tone) · [public preview 0.7.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.7.0-rc.1). In the Python SDK 1.1.27 example, add F♯ to a D crossing the barline. Both pitches have ties on the same display staff and in the same voice. The following grouped rest stays intact. No DAW tested.

[Transpose and resize a chord](../sdk/multi-rests/README.md#chord) · [public preview 0.6.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.6.0-rc.1). In the Python SDK 1.1.27 example, select E to raise C–E–G by two semitones and extend it across a barline. D–F♯–A each get a tie. The lower voice and a three-bar rest remain intact. No DAW tested.

[Reveal by Source Tick and change a note](../sdk/multi-rests/README.md#change) · [public preview 0.5.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.5.0-rc.1). The standalone tool reveals grouped bars in a selection. The Python SDK 1.1.27 example changes pitch and duration at a fixed onset. Extending the lower note adds one tie and leaves two bars grouped. No DAW tested.

[Regroup and delete](../sdk/multi-rests/README.md#delete) · 0.4.0-rc.1. The SDK 1.1.27 example kept two groups of two bars around the surviving voice, then joined five bars after the final deletion. Undo restored the original. No DAW test. [GitHub · multi-rests-v0.4.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.4.0-rc.1) · [ZIP · 36,277 B](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/multi-rests-v0.4.0-rc.1/multi-rests-0.4.0-rc.1-58fd33e55901.zip)

[Reveal bars and enter a note](../sdk/multi-rests/README.md#entry) · 0.3.0-rc.1. Standalone reveal and optional SDK 1.1.27 example. One tied attack left groups of three and two bars. Undo restored the original. No DAW test.

[Multi-rest editing 0.2.0-rc.1](../sdk/multi-rests/README.md#edit) · Independent preview. Selection, resize, clear and undo verified on two voices over 11 bars. Four operations matched SDK 1.1.27 bytes. No DAW test.

[Multi-rests 0.1.0-rc.1](../sdk/multi-rests/README.md#api) · Independent Python and JSON CLI preview for one part. Four groups across 11 measures matched released SDK 1.1.27. OSTF and MusicXML display comparisons report lost ranges and symbol style. Fixture-only round trip, no DAW coverage. [GitHub · multi-rests-v0.1.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.1.0-rc.1) · [ZIP · 18,999 B](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/multi-rests-v0.1.0-rc.1/multi-rests-0.1.0-rc.1-68d9dd36aa3a.zip)

[HPSS 2026.12.20-rc.1](../sdk/source-separation/README.md) · The C ABI and two roles are unchanged. Windows x64 shared and static consumers matched 44 blocks. On four VocalSet vowel excerpts, leakage into percussion fell by 2.46–7.60 dB. No DAW or blind listening test.

[Pitch boundary listening pairs](../sdk/portable-dsp/README.md#pitch-listen) · Windows Python example with four additional singers and a local CSV rating page. Eight pairs matched the measured records after isolated extraction. No human ratings or DAW claims. The existing frame diagrams still apply because the edit and clock are unchanged.

[Single staff CLI](../sdk/score-layout/README.md) · Independent P5 geometry preview. [PDF study](../examples/sdk/score-recognition/README.md) verifies page-relative recognition after translation and scaling. No new SDK exports. Existing review diagrams still apply.

2026-12-20 · develop ebb224a6c · OSTF 6.0.0 offline-singing/0.2 [trio vibrato](../../../../examples/sdk/offline-singing/trio_vibrato.py) tests all three pitch correlations, two assignments, unchanged lead and middle-only partial/full equality. Example host only. Listening, external engines, realtime and conversion untested. Next measure simultaneous consonants and attacks.

2026-12-20 · develop 14d24bed6 · OSTF 6.0.0 offline-singing/0.2 [phrase phase](../../../../examples/sdk/offline-singing/check_phrase_phase.py) tests phrase-specific offsets in a staggered duet, singer swaps, replay and an unchanged earlier phrase after a partial edit. Optional example. Listening, realtime, conversion and external engines untested. Next assess three simultaneous voices.

2026-12-20 · develop d314e66b8 · OSTF 6.0.0 offline-singing/0.2 [staggered vibrato](../../../../examples/sdk/offline-singing/check_staggered_vibrato.py) selects one lower phase for overlapping sustained vowels with independent onset clocks. Aligned regression and edited replay passed with both assignments. Host example only. Listening, external engines, conversion and realtime untested. Next compare phrase-specific offsets.

2026-12-20 · develop 65f4ed679 · OSTF 6.0.0 offline-singing/0.2 [duet phase selection](../../../../examples/sdk/offline-singing/duet_vibrato.py) covers two aligned automatic vibrato windows, explicit control guards, swapped profiles and pinned lower phase during partial edits. Host example only. Listening, staggered gates, conversion, realtime and external engines untested. Next examine partially overlapping vowels.

2026-12-20 · develop f0508d8c9 · OSTF 6.0.0 offline-singing/0.2 [phrase v8](../examples/sdk/offline-singing/phrase-v8.md) bundles optional example controls. Two 36-note lines, Japanese/French IPA choices, swapped profiles, partial lead and reused lower voice matched fresh rendering. Listening, realtime, conversion and external engines untested. Next measure sustained-note variation.

2026-12-20 · develop 9b115df02 · OSTF 6.0.0 offline-singing/0.2 [portamento balance](../../../../examples/sdk/offline-singing/check_portamento_balance.py) covers 12 reduced boundary steps, 75 ms control, unchanged phases and 60 ms checkpoint replay with both assignments. Optional example. Listening, realtime, external engines and conversion untested. Next combine vowel controls across longer phrases and edits.

2026-12-20 · develop 95e5fc141 · OSTF 6.0.0 offline-singing/0.2 [vowel portamento](../../../../examples/sdk/offline-singing/check_vowel_portamento.py) measures seven gates, ascending and descending pitch, curve protection, replay and matched duet mixes. Optional example. Six of twelve affected level steps increased. Next examine the lower voice. Listening, external engines, conversion and realtime untested.

2026-12-20 · develop 6b1f406d4 · OSTF 6.0.0 offline-singing/0.2 [linked nuclei](../../../../examples/sdk/offline-singing/check_linked_nuclei.py) compares consecutive short vowels with sustained references. Two profiles, both voices, replay and matched A/B mixes at 12+12 ms. Optional example only. Listening, realtime, conversion and external engines untested. Next measure 60–150 ms connected vowels.

2026-12-20 · develop c044fb855 · OSTF 6.0.0 offline-singing/0.2 [brief nucleus](../../../../examples/sdk/offline-singing/check_brief_nucleus.py) covers a 12 ms vowel crash, optional preservation of early /e/, spectral distance and replay for a Japanese/Spanish duet. Example only. Intelligibility, external engines, conversion and realtime untested. Next measure consecutive short vowels.

2026-12-20 · develop 3a4810685 · OSTF 6.0.0 offline-singing/0.2 [vowel rise](../../../../examples/sdk/offline-singing/check_vowel_rise.py) measures 20 vowel joins across two assignments. Eight peak rises decreased with unchanged surrounding PCM, replay and partial/full equality. Optional example. Listening, external engines, conversion and realtime untested. Next examine short vowel contrast.

2026-12-20 · develop 4ad8b8e92 · OSTF 6.0.0 offline-singing/0.2 [plain z](../../../../examples/sdk/offline-singing/check_plain_z.py) tests short uncurved joins within one octave, six automatic vibrato probes, replay and adding a curve with partial/full equality in two assignments. Optional example. Listening, external engines, conversion and realtime untested. Next measure voiced joins and levels across the phrase.

2026-12-20 · develop 0a5ded132 · OSTF 6.0.0 offline-singing/0.2 [early z](../../../../examples/sdk/offline-singing/check_early_z.py) tests optional anticipation into an authored bend, both singer assignments, checkpoint replay, partial/full PCM equality and protection of the preceding curve. Example only. Listening, external engines, conversion and realtime untested. Next measure uncurved note pairs.

2026-12-20 · develop 9b13fb137 · OSTF 6.0.0 offline-singing/0.2 [short z](../../../../examples/sdk/offline-singing/check_short_z.py) covers the former 36 ms cutoff, two assignments, 25 ms gate, partial/full and checkpoint replay. A one-frame consonant still leaves a large pitch jump. Example only. Listening, conversion, realtime and external engines untested. Next evaluate anticipation from uncurved vowels.

2026-12-20 · develop c91d1a5b5 · OSTF 6.0.0 offline-singing/0.2 [z into a bend](../../../../examples/sdk/offline-singing/check_z_curve.py) checked both singer assignments, exact partial lead and reused harmony vs full render, minimal Japanese replay and source/PCM pitch probes. Optional example only. Listening, external engines, conversion and realtime untested. Next examine short z near 36 ms.

2026-12-20 · develop 24e108c3d · OSTF 6.0.0 offline-singing/0.2 [short hold between bends](../../../../examples/sdk/offline-singing/check_bend_onset.py) corrects explicit vibrato onset depth. Both profiles passed split replay. The edit rendered the entire lead and reused the lower stem. No SDK or schema changes. Listening, conversion, external engines and realtime untested. Next verify partial lead replay on a longer phrase.

2026-12-20 · develop a6a9437ac · OSTF 6.0.0 offline-singing/0.2 [vibrato onset](../../../../examples/sdk/offline-singing/check_vibrato_onset.py) checked two singer assignments, early pitch variation, curve and zero-depth identity, split sustain and partial/full equivalence. Optional example only. Listening, conversion, realtime and external engines untested. Next check a joined sustain immediately after an authored bend.

2026-12-20 · develop 01f9167b4 · OSTF 6.0.0 offline-singing/0.2 [vibrato depth](../../../../examples/sdk/offline-singing/check_vibrato_depth.py) verified reduced pitch excursions, zero-depth phrase descent, curve bypass, singer swaps, split-note and partial/full identity. Example only. Listening, conversion, realtime and external engines untested. Next inspect pitch during the transition into vibrato.

2026-12-20 · develop 17200af9f · OSTF 6.0.0 offline-singing/0.2 [blind phase comparison](../../../../examples/sdk/offline-singing/blind_phase.py) measures interval variation for three settings in two singer assignments. Verified six comparisons and two identical controls with no listener responses. Browser playback, realtime and third-party engines untested. Example only. Next evaluate independent vibrato depth.

2026-12-20 · develop 711a3cfd2 · OSTF 6.0.0 offline-singing/0.2 [optional vibrato phase](../../../../examples/sdk/offline-singing/check_vibrato_phase.py) checked singer swaps, split and single vowel identity, checkpoint replay, curve bypass and partial/full renders. Example only. No listening, conversion, realtime or third-party tests. Next measure the interval between parts across phase choices.

2026-12-20 · develop 8ad846fa5 · OSTF 6.0.0 offline-singing/0.2 [optional z entry](../../../../examples/sdk/offline-singing/check_z_entry.py) checks vowel and consonant resume, partial/full identity, 4–12 kHz power and unchanged release in both assignments. Example only. Listening, conversion, realtime and external engines untested. Next check the held /i/ into final /k/.

2026-12-20 · develop 58750e3fd · OSTF 6.0.0 offline-singing/0.2 [optional z opening](../../../../examples/sdk/offline-singing/check_z_opening.py) checked /yzi/ and /uzi/ on both parts, 4–12 kHz power, glottal phase, unchanged /i/, checkpoint and partial/full identity. Example only. Listening, conversion, realtime and third-party engines untested. Next examine the preceding vowel closure.

2026-12-20 · develop dcf0fa451 · OSTF 6.0.0 offline-singing/0.2 [phrase v7](../examples/sdk/offline-singing/phrase-v7.md) combines existing example options. Japanese/French two-voice renders checked singer swaps, explicit lossy IPA choices, tempo bend, expanded settings and edited partial/full identity. No SDK or schema change. Listening, conversion, realtime and third-party engines untested. Next measure /my/ and /mu/ into /zik/.

2026-12-20 · develop 6df5156cc · OSTF 6.0.0 offline-singing/0.2 [descending /no/ revision 2](../../../../examples/sdk/offline-singing/check_descending_no.py) compares damping and pressure in two transitions across two assignments. Full PCM agrees with the short probes through 20 ms after release. Partial/full and upper voice identity checked. Optional example only. Listening, realtime and other engines untested. Next check combined settings on independent mixed lyrics.

2026-12-20 · develop dbb2e5bb2 · OSTF 6.0.0 offline-singing/0.2 [descending /no/](../../../../examples/sdk/offline-singing/check_descending_no.py) tests two lower-voice closures, swapped profiles, unchanged upper PCM, explicit curve bypass and partial/full identity. Optional Python example only. No SDK or schema changes. Listening, other engines and realtime remain untested. Next measure early /i/ → /no/ phase drift.

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Wide descending m](../examples/sdk/offline-singing/phrase-v6.md) — Optional resonance damping during high descents into open vowels. /ma/ の位相差と音量変化を測定。聴感未評価。仕様、SDK API、既定値は変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Blind high-register phrases](../examples/sdk/offline-singing/blind-ni.md) — Six treatment pairs and two identical controls, scored separately. 日西二声の試聴ページと回答集計を検証。聴感評価は未実施。仕様、SDK API、音声処理の変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [High ni range](../examples/sdk/offline-singing/phrase-v6.md) — Optional singer-dependent resonance ceiling and nasal onset smoothing. 高い「に」の音量推移と倍音を測定。聴感未評価。仕様、SDK API、既定値は変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [High ni balance](../examples/sdk/offline-singing/phrase-v6.md) — Optional singer-dependent H3 control with versioned internal resume state. 高い「に」の第3倍音を測定。聴感未評価。仕様、SDK API、既定値は変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [High ni transition](../examples/sdk/offline-singing/phrase-v6.md) — Optional resonator handoff across nasal and vowel checkpoints. 高い「に」の倍音と再開波形を確認。聴感未評価。仕様、SDK API、既定値は変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [High n](../examples/sdk/offline-singing/phrase-v6.md) — Optional fundamental support during high /n/ closures, with paired mi and ni probes. 高音の鼻音を比較。音高感と聞き取りは未評価。仕様、SDK API、既定値は変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Pre-note m](../examples/sdk/offline-singing/phrase-v6.md) — Optional nasal resonance support with measured harmonic ratios and matched duet excerpts. /m/ の閉鎖中の響きを調整。聞き取りやすさは未評価。仕様、SDK API、既定値は変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Balanced breath](../examples/sdk/offline-singing/phrase-v6.md) — Optional release attenuation relative to each sustained vowel. Measured two singer assignments and four pitch targets. 長母音の語尾を実測レベルで調整。聴感未評価。SDK API、既定値、仕様の変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Unequal duet endings](../examples/sdk/offline-singing/phrase-v6.md) — Compared offline-mix/1 and /2 on the same score with both singer assignments. 声部別の余韻とミックスの整列を検証。聴感未評価。SDK API、既定値、仕様の変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Terminal breath](../examples/sdk/offline-singing/phrase-v6.md) — Optional earlier voicing decay on held final vowels. Measured /o/ with both assignments and two keys. 曲末の声と息の減衰を調整。聴感未評価。仕様、SDK API、既定値は変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Timed vibrato](../examples/sdk/offline-singing/phrase-v6.md) — Optional duration-dependent entrance with phase recovery before release. Checked both assignments, written pitch curves, fixed vibrato rate and incremental output. 長音の揺れ始めを調整。聴感未評価。仕様とSDK APIの変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Held detail preview](../examples/sdk/offline-singing/held-unison.md) — Optional frequency-dependent blend evaluated on eight saved duets. Four smoother attacks with slightly less cancellation recovery. 長音の試聴版で声部の倍音配分を調整。聴感未評価。仕様とSDK APIの変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Held unison preview](../examples/sdk/offline-singing/held-unison.md) — Rebalance long unbent vowels releasing into silence, keeping both stems and the default mix. Verified eight duets and one incremental edit. 長いユニゾンの試聴用処理。声部の比率は変化。聴感未評価。仕様とSDK APIの変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Rising /e/ to /i/](../examples/sdk/offline-singing/phrase-v6.md) — Optional gain carried across the vowel boundary with a distinct checkpoint format. Both fixed and sliding peak steps fell in the transposed duet set. 高音への移行を調整し、後続子音と下声部のPCM保持を確認。聴感未評価。仕様とSDK APIの変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Transposed duets](../examples/sdk/offline-singing/phrase-v6.md) — Optional upper-register /i/ timing. Six lead entries showed smaller sliding rises but a higher maximum at the fixed vowel boundary. 全音符を3〜5半音移調し、歌手交換と高音域の発音を確認。聴感未評価。仕様とSDK APIの変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Short high /i/](../examples/sdk/offline-singing/phrase-v6.md) — Optional earlier resonance with --close-support. Checked Japanese and Spanish entries in both singer assignments, including the following consonant and resumed PCM. 高音の短い /i/ の冒頭を補強。聴感未評価。仕様とSDK APIの変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Combined phrase example](../examples/sdk/offline-singing/phrase-v6.md) — Japanese/Spanish duet with nasal, vowel and stop controls, five tempos and two singer assignments. Worker exceptions preserve unsupported event IDs. 日西混在の二重唱で先行子音と差分合成を確認。聴感未評価。仕様とSDK APIの変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Duration-aware vowel recovery](../examples/sdk/offline-singing/phrase-v5.md) — The example's optional voicedrise/2 reduced late level steps versus /1 on a duet. Added a short OSTF score with 50, 60 and 75 ms vowels. 短音の末尾と声部同期を確認。聴感未評価。仕様とSDK APIの変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Voiced rise](../examples/sdk/offline-singing/phrase-v5.md) — Optional short-aspiration envelope. In 16 duet entries the first step shrank while subsequent changes grew. Verified phase, timing and incremental output. 例示エンジンで息から母音への音量変化を調整。聴感は未評価。仕様とSDK APIは変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Pre-note stops](../examples/sdk/offline-singing/phrase-v5.md) — Optional vowel decay before /p t k/. Verified /t/ in a Japanese/French duet, /p k/ by substitution, unchanged burst PCM and matching incremental output. 例示エンジンのみ。破裂音の直前で減衰を調整し、歌手交換と途中再開を確認。聴感未評価。仕様とSDK APIは変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Nasal measurement correction](../examples/sdk/offline-singing/phrase-v5.md) — Four example checks now compare local PCM estimates with the phase increment ending on the same frame. Remeasured all four suites, with unchanged WAVs and improvement decisions. 参照位置を1フレーム訂正し比較表を更新。合成器、仕様、SDK APIの変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Open vowel bridge](../examples/sdk/offline-singing/phrase-v5.md) — Example engine gain across descending /o/ to /a/. Verified both assignments, authored pitch, filtered air residual and restart parity. No SDK or specification change. 気流ノイズを除いた再合成との差は独立した息の音声ではない。聴感とリアルタイム性能は未評価。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Open vowel release](../examples/sdk/offline-singing/phrase-v5.md) — Optional example engine only. Verified descending /o/ to /a/ across Spanish and Japanese units with a linear incoming curve, two assignments, unchanged phase and noise sequence and checkpoint parity. No API or format change. 声帯音源の息の比率を測定。自然さ、外部製品、リアルタイム性能は未評価。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Long nasal descents](../examples/sdk/offline-singing/phrase-v5.md) — Example engine only. Measured a modified 70 → 60 score in two assignments and internal 40–90 ms controls. Verified pulse and excitation identity and restart parity. No API or specification change. 長い下行の鼻音を検証。言語全般の聴感やリアルタイム性能は未評価。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Timed nasal crossing](../examples/sdk/offline-singing/phrase-v5.md) — Optional example engine, 19 internal pitch pairs per singer plus unchanged controls and two original score assignments. No SDK API or specification change. 62.5 ms の鼻音で38条件を比較。70 → 60 の冒頭に誤差増加あり。聴感、リアルタイム動作は未評価。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Nasal crossing](../examples/sdk/offline-singing/phrase-v5.md) — Optional example engine damping for a descending /n/. Two assignments, two words, one descending interval. Verified unchanged excitation, lower PCM pitch discrepancy over each sampled segment, resume and partial/full parity. No API or specification change. 鼻音前半の局所的な差と聴感は引き続き評価対象。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Nasal slope](../examples/sdk/offline-singing/phrase-v5.md) — Optional example engine timing within pre-note nasals. Verified /n/ rising five and falling seven semitones, unchanged clocks, phase at vowel onset and partial/full parity. No SDK API or specification changes. 鼻音内の局所音程推定と声帯パルスは完全には一致せず、聴感とリアルタイム性能は未評価。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Optional no arrival](../examples/sdk/offline-singing/phrase-v5.md) — Two assignments on a Japanese/Spanish fixture, shared lookahead, oscillator phase, 20 vowel restarts and partial/full parity verified. No SDK API or specification changes. 混在スコアで /no/ の音量を実測。鼻音途中の音程推定と聴感評価は未完了。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Optional ma arrival](../examples/sdk/offline-singing/phrase-v5.md) — Engine example only. Verified two assignments, unchanged oscillator phase, restart and partial/full parity, pitch-curve and namespace exclusions. No public SDK or specification changes. 同一音符内の /ma/ を検証。多言語全般の聴感、リアルタイム動作、外部製品の互換性は未評価。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Adaptive release](../examples/sdk/offline-singing/phrase-v5.md) — Measured the optional duet preview on /no/ and /mi/ before /m/. Verified fixed versus adaptive gain, unchanged following phones and partial/full parity. No SDK or specification changes. 二声の試聴例で母音末尾の上昇を測定。聴感とリアルタイム性能は未評価。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [linked unison](../examples/sdk/offline-singing/phrase-v5.md) — Optional 48 kHz mono two-stem preview after a 1–2880 frame rest. Tested aligned /no/ and /mi/ pickups in both assignments, silence, cancellation, pitch, curve, timing and namespace exclusions and partial/full parity. No SDK API or format changes. 歌い出しの音量を実測。自然さ、多言語全般、外部エンジン、リアルタイム動作は未評価。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Sustained duet level / 二声の長音](../examples/sdk/offline-singing/phrase-v5.md).
The optional --sustain-level preview uses verified aligned stems and emits a separate WAV and sustain-level-preview/1 JSON report. check_sustain_level.py verifies moderate cancellation compensation and bypasses deep nulls, written bends and mismatches. No SDK or format declaration change. Listening and real time remain open.

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Lip opening / 唇の開き](../examples/sdk/offline-singing/phrase-v5.md).
Optional --mi-arrival adds 4224 frames of lookahead at 48 kHz and a versioned checkpoint byte. check_mi_arrival.py verifies the Spanish /m i/ transition and Japanese control, two singer assignments, vowel resume and pitch edit reuse. No SDK or format declaration change. Listening and real time remain open.

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Nasal pickup pitch / 休符後の鼻音の音程](../examples/sdk/offline-singing/phrase-v5.md).
Optional --pickup-slide uses the example engine's existing checkpoint slide field across short rests between identified phrases. check_pickup_slide.py verifies two Spanish syllables in a bilingual duet, local pitch estimates, checkpoint resume and edit reuse. No SDK or format declaration change. Listening and real time remain open.

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Short phrase gaps / 短い休符](../examples/sdk/offline-singing/phrase-v5.md).
Optional --close-phrases in the example engine scales the pre-rest release while keeping written silence. check_close_phrases.py checks two nasal pickups in a bilingual duet, zero-gap and 60 ms boundaries, singer swaps and pitch edit reuse. No SDK or format declaration change. Listening and real time remain open.

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Sustains and releases / 長音と語尾](../examples/sdk/offline-singing/phrase-v5.md).
Optional example --phrase-v5 combines articulation controls with graded vibrato and dynamics for separate vowels. check_phrase_v5.py verifies duration continuity on a mid-song gate, authored linear pitch, local PCM periodicity, two singer assignments and edit reuse. No SDK or format declaration change. Listening, tied vibrato and real time remain outside this check.

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Short tap timing / 弾き音の時刻編集](../examples/sdk/offline-singing/phrase-v4.md).
Example --tap-arrival now ramps from 28 to 34 ms and coordinates with --tap-approach. check_tap_span.py verifies timing edits with full lead replacement, pitch-only edits with suffix replacement, and unchanged lower-stem reuse. No SDK or format declaration change. Listening and real time remain open.

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Tap arrivals / 弾き音後の母音](../examples/sdk/offline-singing/phrase-v4.md).
The optional --tap-arrival example adds 3552 frames of lookahead at 48 kHz and versions its checkpoint state separately. check_tap_arrival.py verifies Spanish and Japanese vowel resumes, two assignments and edit reuse. No format or SDK declaration change. Listening and real time remain open.

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Rising /e i/ / 上行する連続母音](../examples/sdk/offline-singing/phrase-v4.md).
Optional example --ei-level shares the incoming /i/ checkpoint slot with --curved-oi-level. check_me_ire.py verifies level changes, onset resume, phase, two singer assignments and edit reuse on one Spanish/Japanese score. No SDK or format declaration change. Intelligibility and real time remain open.

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Adjacent front vowels / 連続する前舌母音](../examples/sdk/offline-singing/phrase-v4.md).
Example --clarify-e now declares at least 320 ms lookahead and uses harmonic support for short uncurved /e/ unless followed directly by /i/. check_front_vowels.py compares spelling へ, pronunciation え and IPA /e/ in two singer assignments. Reverse /e i/ coverage is internal PCM regression only. No SDK or format declaration change. Listening remains open.

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Vowel contrast / 母音の響き](../examples/sdk/offline-singing/phrase-v4.md).
Optional example --clarify-e in continuous.py. check_vowel_contrast.py measures a single /ne/ context per stem against 20 other vowels with two singer assignments and verifies early and later edit modes. Five-band distance is a signal measurement. Listening and intelligibility remain open. No SDK declaration or format change.

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Pitch approach / 目標音への移行](../examples/sdk/offline-singing/phrase-v4.md).
The optional example now balances gentle nonzero entries, fading out at 60 cents absolute initial offset. The --scoop fixture checks two singer assignments, phase and local PCM periodicity around the score pitch. This is neither octave detection nor a listening assessment. No schema or SDK API change.

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Post-s pitch bends / 子音後の音程変化](../examples/sdk/offline-singing/phrase-v4.md).
Example-only --bent-s-attack uses the first 40 ms of linear bends starting at zero cents. Verified opposite 30-cent excursions in two voice assignments, pre-roll PCM, phase, alignment and edited reuse with check_bent_s_attack.py. No SDK declaration or format change. Listening, general language coverage and real time remain open.

### 2026-12-20 · [Post-s vowel onset / 摩擦音後の母音](../examples/sdk/offline-singing/phrase-v4.md)

OSTF 6.0.0 offline-singing/0.2 example only, develop 53c236abd. check_s_attack_balance.py verified smaller peak 5 ms changes across four bilingual stems, two mixes and both recovery previews. Eighty internal pitch probes were measured separately. The optional pass excludes authored bends. Phase, resume and edited reuse checks passed. No SDK or format change. Listening pending.

### 2026-12-20 · [Unison crossfades / ユニゾン補正の両端](../examples/sdk/offline-singing/unison-recovery.md)

OSTF 6.0.0 offline-singing/0.2 preview example only, develop 68e5afa8e. Full check_unison_recovery.py and --verify passed. Independent entry and exit shapes reduced seven of eight maximum 5 ms level changes with one unchanged. Central PCM and consonants stayed exact. No SDK or format change. Listening pending.

### 2026-12-20 · [Unison recovery / ユニゾン相殺](../examples/sdk/offline-singing/unison-recovery.md)

OSTF 6.0.0 offline-singing/0.2 preview example only, develop 782acbb44. check_unison_recovery.py --verify and the CLI ran on existing verified bilingual renders. Four matched vowel interiors had reduced cancellation. Consonants, source PCM and the original mix stayed exact. The preview changes local voice weights. No SDK or format change. Listening pending.

### 2026-12-20 · [Nasal release into /a/ / 母音直前の鼻音](../examples/sdk/offline-singing/phrase-v4.md)

OSTF 6.0.0 offline-singing/0.2 example only, develop 17b2d26a8. check_ma_release.py verified smaller peak 5 ms changes in four bilingual stems, and 17 of 32 internal probes with 15 unchanged. Phase, checkpoint and edited reuse checks passed. No SDK or format change. Listening pending.

### 2026-12-20 · [Mid-register /n/ / 中音域の鼻音](../examples/sdk/offline-singing/phrase-v4.md)

OSTF 6.0.0 offline-singing/0.2 example only, develop 9632764c7. Optional --nasal-body records a resonance weight in +nbody/1. check_mano.py verified four bilingual stems, exchanged profiles, phase preservation, checkpoint resumes and edited reuse. Internal pitch probes are separate from host evidence. No SDK or format change. Listening pending.

### 2026-12-20 · [Descending /n/ in bilingual phrases / 混在歌詞の鼻音](../examples/sdk/offline-singing/phrase-v4.md)

OSTF 6.0.0 offline-singing/0.2 example only, develop 10327eb41. check_phrase_v4.py verified four smaller nasal level ranges relative to v3 with falling-n and curve options. Two profile assignments retained exact lead glottal phase and lower PCM. Resume and edited reuse checks passed. No SDK or format change. Listening and intelligibility pending.

### 2026-12-20 · [Unequal /o i/ gates / 異なる母音長](../examples/sdk/offline-singing/connected-lines.md)

OSTF 6.0.0 offline-singing/0.2 example only, develop 0d8b73146. check_unequal_oi.py verified tempo boundaries, six smaller sustained-vowel reversals and six smaller neighboring-vowel dips. Sixteen controls retained exact PCM and checkpoints. check_oi_handoff.py verified host reuse. check_long_oi.py reproduces the historical versions. Listening pending. No SDK or format change.

### 2026-12-20 · [Longer /i/ support / 長めの母音](../examples/sdk/offline-singing/connected-lines.md)

OSTF 6.0.0 offline-singing/0.2 example only, develop 4a46b4745. check_long_oi.py measured smaller dips in 30 upper cases with a slight increase in maximum overshoot. Four controls retained exact PCM and checkpoints. check_oi_handoff.py verified lower stems and host reuse. Engine ID changed, checkpoint layout retained. Listening pending. No SDK or format change.

### 2026-12-20 · [Upper /o i/ transition / 上声の母音接続](../examples/sdk/offline-singing/connected-lines.md)

OSTF 6.0.0 offline-singing/0.2 example only, develop 1b926f6ad. Optional --curved-oi-level uses a distinct +oilevel/1 checkpoint. check_oi_handoff.py matrix and edit cases ran separately. Seven upper dips decreased. All 12 lower stems remained exact. Partial reuse and full fallback agreed with fresh renders. No SDK or format change. Listening pending.

### 2026-12-20 · [Curved /o/ before /i/](../examples/sdk/offline-singing/connected-lines.md)

OSTF 6.0.0 offline-singing/0.2 example only, develop 2a657d809. check_curved_o.py compared 24 cases across two profiles. Four lower voice dips decreased, 20 unchanged. All six changed stems resumed exactly from both vowels. check_rising_curves.py isolates the earlier pitch comparison. No SDK or format change. Listening pending.

### 2026-12-20 · [Short rises / 短い上行](../examples/sdk/offline-singing/connected-lines.md)

OSTF 6.0.0 offline-singing/0.2 example only, develop 922b3cdb6. check_rising_curves.py verified the optional vowelarrival2 engine on two profiles and two voices, 24 short rises and eight unchanged 100 ms controls. Matched duet comparisons and exact suffix checks at 62.5 ms passed. The worst local RMS dip increased slightly. Listening pending. No SDK or format change.

### 2026-12-20 · [Connected vowels / 母音と指定音程](../examples/sdk/offline-singing/connected-lines.md)

OSTF 6.0.0 offline-singing/0.2 example only, develop f8b6577ad. check_connected_lines.py verified four descending arrivals into linear pitch curves, explicit ja/es IPA, two aligned profiles and swapped routing, anticipatory consonants, tempo changes and partial versus fresh PCM. The measured maximum oscillator step fell below 0.21 cents/sample. No SDK or format change. Listening, rising intervals and real-time use remain open.

[Short vowel level / 短い母音の終端音量](../examples/sdk/offline-singing/phrase-v3.md) · Optional shortoi2 example. Smaller second-half RMS drops in 13 cases, three non-dropping gates and eight controls unchanged. No SDK, default or protocol change. Listening pending.

[Short /o/ before /i/ · 語中の短い「お」](../examples/sdk/offline-singing/phrase-v3.md) · Optional shortOI example. Sixteen 8–14 ms gates, exact surrounding PCM and checkpoints, eight unchanged controls. No SDK, default or wire change. Listening pending.

[Unequal vowels / 長さの異なる母音](../examples/sdk/offline-singing/phrase-v3.md) · Optional quickcore2. Measured 32 unequal joins, 16 controls and 16 resumes. Existing /s/ release adapts within 6 ms. No default, SDK or protocol change. Listening pending.

[Short vowel nucleus / 短い母音の響き](../examples/sdk/offline-singing/phrase-v3.md) · Optional quickVowelCore in phrase-v3. Sixteen shorter /ne/ examples closer to aligned 160 ms reference, four 60 ms controls unchanged. No SDK, protocol or default change. Listening pending.

[Short vowel pitch / 短音の滑音](../examples/sdk/offline-singing/phrase-v3.md) · Optional shortslide2 example. Checked 20 vowel pairs at 25–60 ms and four 62.5 ms controls. Sixteen resumes matched. No SDK, protocol or default change. Listening pending.

[Brief descents / 短い母音の下行](../examples/sdk/offline-singing/phrase-v3.md) · Optional slide and level controls. Verified fifth and octave pitch trajectories through a tempo change, 100 ms controls and 16 resumes. No SDK, protocol or default change. Listening pending.

[Rising vowel / 低声上行](../examples/sdk/offline-singing/phrase-v3.md) · Optional vowellevel4 example. Twelve low-part approaches through one octave reached pitch and resumed exactly. Six smaller envelope steps, six unchanged. No SDK, default or protocol change. Listening pending.

[Vowel level / 母音の音量変化](../examples/sdk/offline-singing/phrase-v3.md) · Optional vowellevel3 example. Smaller maximum envelope steps than prior v3 on 24 e-o transitions. Two rising low cases still exceed v2. No SDK, default or protocol change. Listening pending.

[Connected vowel pitch / 連続母音のレガート](../examples/sdk/offline-singing/phrase-v3.md) · Optional phrase-v3 example bundle, equivalent to explicit options. Checked 24 rising/falling joins and resumes. Four e-o level steps increased. No SDK, wire or default change. Listening pending.

[Direct vowels / 連続母音](../examples/sdk/offline-singing/bilingual-gaps.md) · Optional briefgap2 example. Verified two voices and profiles across six gap lengths and 16 resumes at 10 ms. No SDK, wire or default change. Listening pending.

[Breath noise / 語尾の息](../examples/sdk/offline-singing/rest-e.md) · Optional clearreste3 engine example. Ten comparisons covering MIDI 51–53 at 84 BPM and MIDI 52 at 75/92 BPM. Phase and resume verified, perceptual quality unassessed. SDK and wire unchanged.

[Low /e/ · 低音の語尾](../examples/sdk/offline-singing/rest-e.md) · Optional clearreste2 example, MIDI 52 at three tempos on two voices. Five smaller harmonic rebounds and one larger rebound. Phase and resumed suffix checked. No SDK or wire change. Listening pending.

[Pre-rest /e/ · 休符前の長い /e/](../examples/sdk/offline-singing/rest-e.md) · Optional offline-singing/0.2 engine example. Measured harmonic balance and exact phase and resume behavior on two MIDI 62 stems. No format, SDK, default or adapter change. Perception, external engines and real-time use unverified.

[Sustained accents / 長音のアクセント](../examples/sdk/offline-singing/accent-host.md) · Optional host example. Duration-shaped accents preserve the last 260 ms of vowels longer than 445 ms. Tested 12 endings, s16 peak limits and strength edits. No SDK, wire, converter or format change. Listening, third-party engines and real-time behavior unverified.

[Whole-note accent host / 歌唱アクセント](../examples/sdk/offline-singing/accent-host.md) · Separate offline-singing/0.2 example. Explicit intensity and one timed vowel required. Dry input and source hashes tracked separately. Standard projection still rejects techniques. Two local engines checked for timing, only continuous for bilingual singing. No SDK, conversion or format changes. Listening and real-time operation unverified.

[Phrase vowel levels / 母音の強弱](../examples/sdk/offline-singing/phrase-level.md) · offline-singing/0.2 optional example `--phrase-level`. Two tempo maps, swapped singers, 168 Japanese/Spanish vowel gates and a partial mix verified. The level reference is specific to the example. No SDK, default, converter or format changes. Listening, third-party engines and real-time operation unverified.

[Nasal cycles / 鼻音の発声周期](../examples/sdk/offline-singing/nasal-core.md) · offline-singing/0.2 example `-nasalcurve5-restpitch/1` scales short descending level adjustments by accumulated cycles. Verified 5–30 ms gates, 17 phase variations, 12 renderer transpositions and a lower-voice partial edit. Listening, third-party engines and real-time behavior unverified. No SDK, format or converter change.

[Brief nasal leaps / 短い鼻音の跳躍](../examples/sdk/offline-singing/nasal-core.md) · offline-singing/0.2 example `-nasalcurve4-restpitch/1`. Tested 5–30 ms /m/ in two directions. Pitch followed the written slope, 10 and 15 ms descending levels were moderated. The 5 ms half-gate level rise remains. No SDK, converter or format changes. Listening, third-party engines and real-time operation unverified.

[Connected nasal leaps / 鼻音を挟む跳躍](../examples/sdk/offline-singing/nasal-core.md) · offline-singing/0.2 example `--nasal-curve` preserves both pitch endpoints above an octave for the tested 30 ms nasal. Two directions, 1200/1201/1460 cents, explicit Japanese mapping and partial render checked. No public SDK, converter or format changes. Listening, third-party engines and real-time operation unverified.

[Pre-note nasal pitch / 休符後の先行鼻音](../examples/sdk/offline-singing/nasal-core.md) · offline-singing/0.2 example `--nasal-curve` now keeps the receiving note's initial offset after silence. Tested /m/ with 50 and 200 ms rests and explicit Japanese substitution. Fresh /n/ tested only in the renderer. No SDK, format or converter changes. Listening, third-party engines and real-time operation unverified.

[Bent /mɯ/ and short gates / 短音とピッチカーブ](../examples/sdk/offline-singing/nasal-core.md) · offline-singing/0.2 optional `-nasalcore3/1` example. Verified two native routes, linear arrivals over 20–200 ms notes and an edited mix. No public SDK, converter, format or default changes. Listening, mapped bends, third-party engines and real-time operation unverified.

[Nasal onset energy / 鼻音後の音量](../examples/sdk/offline-singing/nasal-core.md) · offline-singing/0.2 optional `-nasalcore2/1` example, same checkpoint layout. Compared MIDI 69–81 on three routes, A4/D5 resume checked. Harmonic differences measured, perceptual distinction unverified. No public API, converter, format or default changes. Third-party engines and real-time behavior untested.

[High vowels after /m/ · 「む」の立ち上がり](../examples/sdk/offline-singing/nasal-core.md) · offline-singing/0.2 optional example engine state suffix `+nasal-core/1`. A4 and D5, three singer routes, exact vowel resume. H3/H2 contrast decreased slightly. Listening, external engines and real-time rendering unverified. No public SDK, format, default or conversion changes.

[Japanese /ɯ/ release / 日本語の語尾](../examples/sdk/offline-singing/close-tail.md) · offline-singing/0.2 example extension. D5 native release, strict diagnostic, explicit Japanese approximation, route swap and fresh vs reused mix checked. Updated optional engine identity for profiles supporting /ɯ/. No SDK, format, converter or default changes. Listening, third-party engines and real-time behavior unverified.

[High vowel endings / 高音の語尾](../examples/sdk/offline-singing/close-tail.md) · Optional offline-singing/0.2 example. Four D5 releases changed, 20 controls identical. Tested Spanish /u/, not Japanese /ɯ/. No public SDK, default, converter or format changes. Listening, external engines and real-time operation unverified.

[Terminal vibrato / 曲末のビブラート](../examples/sdk/offline-singing/smooth-cadence.md) · Optional offline-singing/0.2 example. Eight terminal /a/ stems, four descending pitch estimates each. Authored pitch curve and incremental PCM verified. No changes to SDK, defaults, converters or format. Perceptual quality, other engines and real-time use unverified.

[Breath before rests / 休符前の息遣い](../examples/sdk/offline-singing/breath-tail.md) · Optional offline-singing/0.2 renderer control. Eight slow pre-rest releases had smaller final level drops, increased air excitation energy and identical glottal phase. Partial lead edit matched fresh. No SDK, default, converter or specification changes. Listening and real-time operation unverified.

[Falling no / 下行する「の」](../examples/sdk/offline-singing/falling-no.md) · Optional offline-singing/0.2 control on top of phrase-v2. Four descending intervals changed and the first-line rise stayed above v1. Unchanged lead and slow PCM, lower edit matched fresh. No SDK, bundle default, converter or specification changes. Listening and real-time operation unverified.

[Three bilingual lines / 3行の混在歌唱](../examples/sdk/offline-singing/phrase-v2.md) · Optional offline-singing/0.2 renderer bundle. Two tempo maps and two route assignments, 12 matched comparisons. Fast lower-voice /n/ entry improved numerically while its internal rise steepened. No SDK, default, format or converter change. Listening, external engines and real-time operation unverified.

[Rising no / 上行する「の」](../examples/sdk/offline-singing/linked-no.md) · Optional offline-singing/0.2 example renderer. Four two-voice cases separated glide and level control. Early full and late incremental lead edits matched fresh output. No SDK, default, converter or format changes. Listening, other engines and real-time operation unverified.

[Lip closure in ma / 「ま」の強弱](../examples/sdk/offline-singing/ma-contrast.md) · Optional offline-singing/0.2 example renderer control. Eight Japanese/Spanish stems verified for unchanged vowel PCM, timing and glottal phase. One incremental lower-voice edit matched fresh output. No default, SDK, converter or format changes. Listening, external engines and real-time processing unverified.

[Shared frication / 摩擦音での接続](../examples/sdk/offline-singing/short-unison.md) · Optional offline-singing/0.2 example. Eight sample-identical /s/ transitions in 16 bilingual cases. Six flagged phone intervals remain. No changes to public SDK, format, converters or default rendering. Listening, external engines and real-time behavior unverified.

[Before release / 破裂前の接続](../examples/sdk/offline-singing/short-unison.md) · Optional offline-singing/0.2 example. Tested /t/ with both profile assignments, 8 transitions in 16 cases. Eight nasal controls retained their whole previews. This supersedes the earlier untested /t/ note for the new closure mode only. SDK, score contracts, defaults and converters unchanged. No external timing, listening or real-time claim.

[Stop transition / 無声破裂音での接続](../examples/sdk/offline-singing/short-unison.md) · Optional offline-singing/0.2 example preview only. Three p/k transitions at 48 kHz, nine unchanged whole-take previews. No remaining flagged intervals in this fixture. No SDK, format, default rendering or converter changes. Listening, /t/ and real-time behavior unverified.

[Harmony transitions / 和声との移行](../examples/sdk/offline-singing/short-unison.md) · Optional offline-singing/0.2 preview guards harmony and pitch curves. Twelve phase/interval cases at 48 kHz left four flagged phone intervals. Incremental edit matched fresh PCM. No public SDK, specification, converter or default synthesis change. Listening and real-time behavior unverified.

[Whole-take phase selection / フレーズ単位の位相選択](../examples/sdk/offline-singing/short-unison.md) · Optional short unison preview chooses among supplied receipts. Seven deliberately offset examples verified. No SDK, format, default rendering or real-time change. Listening pending.

[Short unison / 短いユニゾン](../examples/sdk/offline-singing/short-unison.md) · Optional two-stem preview limits constructive overlap on matching short vowels. Cancellation is reported only. No SDK, format or real-time change. Intelligibility untested.

[Brief /h/ / 短い息](../examples/sdk/offline-singing/first-hearing.md) · Optional offline example `--brief-h` changes pressure rise inside short IPA /h/ events. Verified two profiles and 24 entries with exact vowel resume. No intelligibility, real-time or SDK coverage claim.

[Fast phrases / 速い歌詞](../examples/sdk/offline-singing/first-hearing.md) · Optional offline example `-longair3` decouples gain from shortened aspiration. 24 fast voice renders compared with the option disabled. All vowel resumes matched. No format, SDK or real-time change. Listening pending.

[Onsets by phase / 位相別の発音](../examples/sdk/offline-singing/first-hearing.md) · Optional offline example `-longair2` balances the first 30 ms of qualifying vowels. Verified 32 phase pairs and 16 direct IPA probes. No SDK, format, real-time or language coverage change. Listening pending.

[Aspirated entries / 息から母音へ](../examples/sdk/offline-singing/first-hearing.md) · Optional offline example `--long-air-blend`. Seven of eight /ha, ho/ entries showed smaller peak RMS steps. One lower part worsened. No SDK, real-time or format change. Listening pending.

[Release trajectory / 語尾全体](../examples/sdk/offline-singing/first-hearing.md) · Optional offline example `-cleare4`. Measured 26 overlapping windows per matched clip, including an edited mixed-language duet. No SDK, format, conversion or real-time change. Listening pending.

[Air and harmonics / 息と倍音](../examples/sdk/offline-singing/first-hearing.md) · Optional offline example `-cleare3` adjusts mid-register closure timing. Tested periodic, gated and continuous air at MIDI 57 and partial edit at 56. No SDK, format or conversion changes. Listening pending.

[Pulse phase / 声帯の位相](../examples/sdk/offline-singing/first-hearing.md) · Five held /e/ cases at MIDI 55–57 and four pulse offsets. Spectral step decreased in 36/60 comparisons. No synthesis, SDK or format change. Listening pending.

[Middle register / 中間音域](../examples/sdk/offline-singing/first-hearing.md) · Optional offline example `-cleare2` filters terminal air. 22 suffix pairs include 4 bypass checks and 5 larger spectral changes. No SDK or format changes. Listening pending.

[Held final /e/ / 長い /e/ の音色](../examples/sdk/offline-singing/first-hearing.md) · Optional offline example flag `--clear-final-e`. Two profiles × two parts verified for spectral balance and checkpoint replay. No SDK, format, conversion or real-time change. Listening pending.

[Release air isolation / 語尾の息の分離](../examples/sdk/offline-singing/first-hearing.md) · Offline example only. Three /i/ probes separate periodic source motion, open-phase noise and terminal air. Normal WAV pairs unchanged. No listening verdict or SDK contract change.

[Release pitch audit / 語尾の音程測定](../examples/sdk/offline-singing/first-hearing.md) · OSTF 6.0.0 offline-singing/0.2 example only. Lag and phase trends differ for three of ten matched /i/ pairs. No listening, language or real-time claims. SDK and format unchanged.

[Held release rates](../examples/sdk/offline-singing/first-hearing.md) at 44773de83 covers offline-singing/0.2 control sweeps and 10 PCM rate probes. Two full-depth PCM cases showed larger rebounds. No SDK or specification change. Listening, external engines and real-time use remain unverified. Next compare independent pitch estimates after `check_release_rates.py held rates-next`.

[Held vowel releases](../examples/sdk/offline-singing/first-hearing.md) at e435f548c covers optional offline-singing/0.2 falling endings, 12 stems, exact resumes and partial duet rendering. No public API or format change. Listening, external engines and real-time use remain unverified. Next vary exit phases after `check_held_release.py held-next`.

[Stereo preview](../examples/sdk/offline-singing/first-hearing.md) at 6a9b116da covers optional post-mix stereo PCM in offline-singing/0.2 examples, 522240 exact fold-down frames and 28 nasal transitions. Engine output remains mono. No SDK or specification change. Listening, external engines and real-time use remain unverified. Next inspect longer phrase dynamics after `check_stereo_preview.py sung-n stereo-next`.

[Sung /n/](../examples/sdk/offline-singing/first-hearing.md) at faf91035e covers 28 /n/ gates in offline-singing/0.2 previews, 11 adjusted /ni/ entries and regression checks on /m/. Lower steps decreased, mono 5 ms steps stayed unchanged. No SDK or specification change. Listening, external engines and real-time use remain unverified. Next compare mono and stereo after `check_sung_n.py sung-n-next`.

[Shared nasal focus](../examples/sdk/offline-singing/first-hearing.md) at 76ced49f9 covers offline-singing/0.2 monitor mixes for 11 /m/ releases and byte-identical conventional previews for 16 pairs. Only synthetic gates covered /n/. No SDK or specification change. Listening, external engines and real-time use remain unverified. Next render /n/ controls after `check_nasal_focus.py harmony nasal-next`.

[Optional lead focus](../examples/sdk/offline-singing/first-hearing.md) at 2a114e432 covers offline-singing/0.2 monitor mixes, 16 aligned pairs, 21 attenuated vowels and 91 untouched vowels. No SDK or format changes. Some onset steps increase. Listening, external engines and real-time use remain unverified. Next inspect nasal onset steps after `check_lead_focus.py harmony focus-next`.

[Thirds and fifths](../examples/sdk/offline-singing/first-hearing.md) at 5124f65d2 covers offline-singing/0.2 aligned 3/4/7-semitone pairs with per-vowel guards, 112 interval estimates and exact partial editing. No SDK or specification change. Listening, arbitrary harmonies, external engines and real-time use remain unverified. Next inspect relative vowel levels after `check_thirds_fifths.py harmony-next`.

[Octave vowel bands](../examples/sdk/offline-singing/first-hearing.md) at a83fbf3b6 covers offline-singing/0.2 phase refinement with three equal-power band probes, 16 paired phrases, 112 vowels and exact partial editing. No SDK or format change. Listening, arbitrary harmony, external engines and real-time use remain unverified. Next compare non-octave intervals separately after `check_octave_contour.py hearing-contour octave-next`.

[Octave preview](../examples/sdk/offline-singing/first-hearing.md) at 6c444425b covers offline-singing/0.2 aligned octave receipts without pitch curves. Verified 16 pairs, lower pulse phase selection, rejection of mismatched scores and exact partial mix. No SDK or format change. Listening, arbitrary harmonies, external engines and real-time use remain unverified. Next inspect spectral balance after `check_octave_contour.py hearing-contour octave-next`.

[Optional phrase contour](../examples/sdk/offline-singing/first-hearing.md) at bfd622d61 covers offline-singing/0.2 example PCM, 16 leads, 112 center windows, written bends, exact resumes and partial duet rendering. No SDK or specification change. Listening, external engines and real-time use are unverified. Next measure lower parts and summed releases with `first_hearing.py --phrase-contour hearing-next`.

[Vowel rise after /s/](../examples/sdk/offline-singing/first-hearing.md) at 6a4566cdd covers offline-singing/0.2 example rendering, five window widths on two /se/ entries, 50 vowel/pitch probes and exact resumes. No public API or specification changes. Listening, external engines and real-time use remain unverified. Next measure pitch trajectories on the same eight scores from `first_hearing.py hearing-next`.

[Resonances before vowel onset](../examples/sdk/offline-singing/first-hearing.md) at 89dbf9f9f covers offline-singing/0.2 example PCM. Six of eight /s/ transitions had a smaller maximum 5 ms step. Two /se/ transitions stayed unchanged. Exact resumes and edited duet verified. No public API or specification change. Listening, external engines and real-time use unverified. Next inspect phrase 2 after `check_s_tract.py hearing-next tract-next`.

[Vowel entry comparison](../examples/sdk/offline-singing/first-hearing.md) at 3693d1fb8 covers offline-singing/0.2 example PCM, 112 Japanese/Spanish joins, four exact resumes and one byte-identical partial duet edit. No public API or format change. Human listening, external engines and real-time performance remain unverified. Next inspect residual /s/ steps with `check_air_onset.py hearing-next comparison-next`.

[First-hearing transcription](../examples/sdk/offline-singing/first-hearing.md) at 1419032bc covers two counterbalanced offline-singing/0.2 forms, 16 level-matched leads and separate first and replay answers. PCM and simulated control checks passed. Real browser playback, human intelligibility and naturalness unverified. No SDK or format change. Next measure transitions after `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/first_hearing.py hearing-next`.

[Blind expression study](../examples/sdk/offline-singing/blind-expression.md) at b6d0af6e0 covers eight offline-singing/0.2 example pairs with separate preference, paired naturalness and transcription fields. PCM, template syntax and decoding checked. No listener ratings or browser playback verification. No SDK or format change. Next prepare distinct lyrics for first-hearing trials after `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/blind_expression.py study-next`.

[Terminal vowel breath](../examples/sdk/offline-singing/breath-release.md) at 5956de019 covers optional --final-breath in the offline-singing/0.2 example. Two profiles, two voices, six vowel lengths, padded silence, resume and edited mix checked. No SDK or format change. Listening and real-time use unverified. Next prepare randomized listening comparisons from `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_final_breath.py final-next`.

[Falling /n/ in a bilingual duet](../examples/sdk/offline-singing/wave-release.md) at 46ac6c03b covers optional --falling-n in the offline-singing/0.2 example. Two lead profiles, 54 excerpts, tempo change, singer switch, resume and pitch edit verified. Listening, real-time use and broader language coverage unverified. No SDK or format change. Next examine repeated me and the ending after `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_falling_n.py falling-n-next`.

[Repeated duet inflection](../examples/sdk/offline-singing/repeated-s.md) at 8d47b6eb6 covers optional --s-inflection in the offline-singing/0.2 example. Two voices, two synthetic profiles, six notes, two rests, tempo change, resume and pitch edit verified. Pitch estimates search near the written period. Listening and real-time operation unverified. No SDK or format change. Next test mixed-language lines after `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_s_inflection.py sa-se-next`.

[Brief vowel entries after s](../examples/sdk/offline-singing/s-onset-level.md) at 591b9d345 cover --brief-s with --s-onset-level in the offline-singing/0.2 example. 135 excerpt checks, silence, resumed PCM and an edited mix passed. Listening and real-time use unverified. No SDK or format change. Next compare repeated syllables across a phrase after `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_brief_s_onset.py brief-entry-next`.

[Brief /s/ and /z/](../examples/sdk/offline-singing/fricative-z.md) at 05b217944 covers optional --brief-s in the offline-singing/0.2 example. Three profiles, three pitches, seven durations, resume and incremental mix checked. No SDK or specification change. Listening and real-time use remain unverified. Next compare different following vowels and rests after `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_brief_s.py brief-s-next`.

[Register and friction](../examples/sdk/offline-singing/wind-song.md) at b90a972e2 covers optional --z-balance in the offline-singing/0.2 example. Three profiles, 48 transpositions, bilingual PCM outside both /z/ intervals, resume and edited mix checked. No SDK or specification change. Listening and real-time use unverified. Next compare /s/ and /z/ on matched notes after `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_z_balance.py z-register-next`.

The [brief voiced z level example](../examples/sdk/offline-singing/wind-song.md) at 394629e0d checks PCM descriptors and oscillator pitch in 63 cases. Level range narrowed in 15 cases and the other 48 buffers were unchanged. No SDK or format change. Listening and real-time use remain unverified. Next compare nearby registers after `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_wide_z.py brief-z-next`.

[Short /z/ comparison](../examples/sdk/offline-singing/wind-song.md) at ae3eb4c1b covers 63 oscillator trajectories and matched bilingual audio in offline-singing/0.2. Full interval level range rose in the 46.875 ms case. Listening and real-time use remain unverified. No SDK or specification change. Next trace that interval with `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_wide_z.py short-z-next`.

In the [offline-singing/0.2 example](../examples/sdk/offline-singing/wind-song.md) at 24a79693f, joint gain after the first 6 ms of /z/ reduces mean range relative to glide alone across six descents per profile. Target MIDI 62, anticipation 75 ms. No SDK or specification change. Listening pending. Next vary both parameters after running `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_wide_z.py wide-z-next`.

The [wide z comparison](../examples/sdk/offline-singing/wind-song.md) on develop at c494a0e4d covers optional 13–18 semitone descents in the offline-singing/0.2 example. All 18 onset steps decreased, while the mean level range across the consonant increased in each profile. Pitch source, friction band, resume and edited mixes checked. Listening, other engines and real-time use remain unverified. No SDK or format change. Next, repeat `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_wide_z.py wide-z-demo` to evaluate the level trough.

The [rounded vowel level example](../examples/sdk/offline-singing/wind-song.md) on develop at 96a4b9c9b adds optional --rounded-level to continuous.py in OSTF 6.0.0 offline-singing/0.2. No SDK or format change. check_rounded_level.py passed across three lead profiles. Six pitches on each native profile retained over 95% of the original /y/ to /u/ harmonic distance. Compact uses an explicit approximation. Listening, external products and real-time use remain untested. Next run `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_rounded_level.py rounded-demo` and measure the following /z/ onset.

The [bilingual descent](../examples/sdk/offline-singing/wind-song.md) at develop cec7d5fbe adjusts continuous.py in OSTF 6.0.0 offline-singing/0.2. No SDK or format change. check_wind_fall.py and check_falling_nasals.py passed. Mean maximum 2 ms onset changes fell from 2.476 to 1.552 dB on extended and 2.376 to 1.290 dB on compact. The following /y/ remains weak. Listening, external products and real-time use remain untested. Next run `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_wind_fall.py wind-fall-demo` and compare /y/ and /u/ at the same pitch.

The [descending nasal comparison](../examples/sdk/offline-singing/mixed-nasal.md) at develop 0f48ceeab adjusts continuous.py in OSTF 6.0.0 offline-singing/0.2. No SDK or format change. check_falling_nasals.py, check_bent_closure.py and check_nasal_support.py passed. Mean whole /m/ range fell from 13.045 to 10.130 dB on extended and 11.452 to 8.692 dB on compact. Onset range rose by up to 0.55 dB. Listening, external products and real-time use remain untested. Next run `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_falling_nasals.py fall-demo` and vary /m/ duration in longer lyrics.

The [pitch curve and nasal example](../examples/sdk/offline-singing/mixed-nasal.md) at develop 39ecade8c adjusts continuous.py in OSTF 6.0.0 offline-singing/0.2. No SDK or format change. check_bent_closure.py, check_nasal_curve.py and check_upper_n.py passed. Mean largest 2 ms onset change fell from 2.276 to 1.527 dB on extended and 1.557 to 1.060 dB on compact. Whole nasal range rose up to 0.037 dB in individual cases. Listening, external products and real-time use remain untested. Next run `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_bent_closure.py bend-demo` and measure departing bends before descending /m/ and /n/.

The [high n comparison](../examples/sdk/offline-singing/mixed-nasal.md) at develop aaf30bc4b adjusts continuous.py in OSTF 6.0.0 offline-singing/0.2. No SDK or format change. check_upper_n.py and check_brief_closure.py passed. The whole nasal range at MIDI 78 fell from 7.274 to 3.182 dB on extended and 9.077 to 3.670 dB on compact. Compact /e/ at MIDI 80 increased by 0.34 dB. Listening, external products and real-time use are untested. Next run `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_upper_n.py upper-demo` and check bends and unequal intervals.

The [mixed nasal example](../examples/sdk/offline-singing/mixed-nasal.md) at develop b73cead45 adjusts continuous.py for OSTF 6.0.0 offline-singing/0.2. No SDK or format change. check_brief_closure.py passed with a 120 to 100 BPM change. Mean RMS ranges fell from 1.944 to 1.491 dB on extended and 1.513 to 0.856 dB on compact with explicit IPA mapping. Individual increases reached 0.179 dB. Listening, external products and real-time use remain untested. Next run `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_brief_closure.py closure-demo` and vary the register before nasal entries.

The [unequal pitch interval example](../examples/sdk/offline-singing/rounded-line.md) on develop at 658e28ea4 adjusts continuous.py in OSTF 6.0.0 offline-singing/0.2. No SDK or format change. check_back_exit.py, check_back_arrival.py and check_back_step.py passed. Mean exit range fell from 2.450 to 1.606 dB on compact-wide and 2.804 to 1.729 dB on extended. Two individual ranges increased. Harmonic comparisons do not establish intelligibility. External products and real-time use remain unverified. Next run `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_back_exit.py exit-demo` and check short vowels before consonants in mixed lyrics.

The [descending i/u example](../examples/sdk/offline-singing/rounded-line.md) on develop at d8aa35f35 adjusts continuous.py in OSTF 6.0.0 offline-singing/0.2. No SDK or format change. check_back_arrival.py and check_back_step.py passed. The full lead-in reduced the entry range from 3.908 to 1.282 dB on compact-wide and 2.011 to 1.033 dB on extended with short-vowel controls enabled. Exit range increased by up to 0.420 dB in the sweep. Listening, external products and real-time use remain unverified. Next run `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_back_arrival.py arrival-demo` and measure unequal intervals around /u/.

The [moving i/u example](../examples/sdk/offline-singing/rounded-line.md) on develop at ef730d2d8 extends continuous.py in offline-singing/0.2 for OSTF 6.0.0. No SDK or format change. check_back_step.py, check_back_join.py and check_front_step.py passed. Mean boundary ranges fell from 5.510 to 2.929 dB (extended) and 5.004 to 2.380 dB (compact-wide). Pitch probes, checkpoint resume and partial mix equality passed. Listening, external engines and real-time use remain unverified. Next run `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_back_step.py back-step-demo` and measure individual increases in context.

The [high i/u transition example](../examples/sdk/offline-singing/rounded-line.md) on develop at 46dcf7075 covers examples/sdk/offline-singing/continuous.py backjoin (OSTF 6.0.0, offline-singing/0.2). check_back_join.py and check_rounded_line.py verified level, pitch, control cases, resumed PCM and edited mix equality. No SDK or format changes. Listening, third-party and live tests remain open. Next run PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_back_join.py back-demo and compare unequal pitches.

The [brief high pitch steps](../examples/sdk/offline-singing/rounded-line.md) on develop at 54c19a25e cover examples/sdk/offline-singing/continuous.py frontslide (OSTF 6.0.0, offline-singing/0.2). check_front_step.py and separate bypass probes verified level, pitch, controls, exact resume and edited mixes. No SDK or format changes. Listening, external and live use remain open. Next run PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_front_step.py step-demo and measure transitions into /u/.

The [high front vowel example](../examples/sdk/offline-singing/rounded-line.md) on develop at 53148de04 covers examples/sdk/offline-singing/continuous.py briefjoin (OSTF 6.0.0, offline-singing/0.2). check_front_join.py and check_rounded_line.py passed for level, pitch, resumed PCM and edited mix. No SDK or format change. Listening, third-party and live tests remain open. Next run PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_front_join.py front-demo and compare unequal pitches.

The [rounded line](../examples/sdk/offline-singing/rounded-line.md) on develop at 87a55d777 tests examples/sdk/offline-singing/mixed_entries.py --line compact-wide and continuous.py briefcore (OSTF 6.0.0, offline-singing/0.2). check_rounded_line.py and the direct CLI verified three close vowels, resumed PCM, chorus reuse and edited mixes. No SDK or format changes. Tone, listening, third-party and live tests remain open. Next run PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_rounded_line.py demo and measure high-vowel pitch and level transitions.

The [mapped vowel line](../examples/sdk/offline-singing/mixed-entries.md) on develop at ae02af6b6 covers examples/sdk/offline-singing/mixed_entries.py --line (OSTF 6.0.0, offline-singing/0.2). check_mapped_line.py switch and edit checks, separate short probes, both CLI routes and check_mixed_entries.py passed. No SDK or format changes. Compact retains an approximate vowel. Listening, tone, third-party and live use remain untested. Next run PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_mapped_line.py demo and compare direct rounded vowel support.

The [eight-note line](../examples/sdk/offline-singing/vowel-level.md) on develop at f5037fb55 covers examples/sdk/offline-singing/continuous.py vowellevel2 (OSTF 6.0.0, offline-singing/0.2). check_vowel_line.py verified seven transitions across two profiles, pitch probes, exact resume and edited mix equality. No SDK or format changes. Listening, third-party engines and real-time operation remain untested. Next run PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_vowel_line.py line-demo and inspect pitch changes where approximations share a vowel.

The [voicing level example](../examples/sdk/offline-singing/rest-entry.md) on develop at ee8a7c6ec covers examples/sdk/offline-singing/continuous.py --rest-entry-level (OSTF 6.0.0, offline-singing/0.2). The 15 check_rest_entry_level.py cases, edited mixes and separate check_curve passed. Additional offline lookahead is 105 ms. No SDK or format changes. Listening, third-party engines and live use remain untested. Next run PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_rest_entry_level.py level-demo and compare longer phrases across vowels.

The [rest edge example](../examples/sdk/offline-singing/short-rest.md) on develop at 2b4bdb13b covers examples/sdk/offline-singing/continuous.py shortrest2 (OSTF 6.0.0, offline-singing/0.2). Both check_rest_edge.py sweeps and check_edit(240) ran separately. Silence, next onset, resume and mix equality were verified. Japanese phrase probes ran in memory due to low disk space. No SDK or format changes. Listening, external engines and live use remain untested. Next run PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_rest_edge.py edge-demo and inspect post-rest attack levels.

The [pre-rest fall example](../examples/sdk/offline-singing/reattack-core.md) on develop at 86e80b760 covers examples/sdk/offline-singing/continuous.py repeatcore6 (OSTF 6.0.0, offline-singing/0.2). check_rest_fall.py verified rest silence, unchanged following PCM and fresh mix equality after timing and pitch edits. No SDK or format changes. Listening, external engines and live use remain untested. Next run PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_rest_fall.py rest-demo and inspect short-gap releases and onsets.

The [short fall example](../examples/sdk/offline-singing/reattack-core.md) on develop at bc70d3cd0 tests examples/sdk/offline-singing/continuous.py repeatcore5 (OSTF 6.0.0, offline-singing/0.2). check_short_fall.py verified early peak reduction in both profiles, unchanged onset and release, exact resume and edited mixes. No SDK or format changes. Listening, external engines and live use remain untested. Next run PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_short_fall.py fall-demo and compare pre-rest gates.

The [one-sided slide example](../examples/sdk/offline-singing/reattack-core.md) on develop at d9b420039 covers examples/sdk/offline-singing/continuous.py repeatcore4 (OSTF 6.0.0, offline-singing/0.2). check_single_slide.py and check_reattack_core.py verified central pitch, exact resume and edited mixes. No SDK or format changes. Listening, external and live tests remain open. Next run PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_single_slide.py slide-demo and inspect boundary levels.

The [equal-pitch example](../examples/sdk/offline-singing/unison-core.md) on develop at 41e3c8df4 tests the optional repeatcore3 renderer in examples/sdk/offline-singing/continuous.py (OSTF 6.0.0, offline-singing/0.2). check_unison_core.py and check_reattack_core.py passed for harmonic variation, resumed PCM and edited mixes. No SDK or format changes. Listening, external engines and live use remain untested. Next run PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_unison_core.py unison-demo and vary just one interval.

The [middle vowel comparison](../examples/sdk/offline-singing/reattack-core.md) on develop at bc025cd6e updates the OSTF 6.0.0 offline-singing/0.2 reference engine identity to repeatcore2 for the optional reattack treatment. Five probes measured harmonic and level variation in extended. Compact output was unchanged. Both profiles passed resume and incremental checks. No SDK or format change. Listening, vowel discrimination, automatic readings, external engines, conversion and real-time operation remain untested. Next run `python examples/sdk/offline-singing/check_reattack_core.py core-demo` with PYTHONPATH=sdk/python/src and vary vowel duration and register.

The [middle syllable example](../examples/sdk/offline-singing/reattack-core.md) on develop at 1d8872b7f reserves pitch between two marked slides in the OSTF 6.0.0 offline-singing/0.2 reference engine. Two profiles verified five central pitch probes, four exact resumes and two partial edits. No SDK or format change. Listening, pronunciation, automatic readings, external engines, conversion and real-time operation remain untested. Next run `python examples/sdk/offline-singing/check_reattack_core.py core-demo` with PYTHONPATH=sdk/python/src and compare middle vowel levels and contrast.

The [short syllable example](../examples/sdk/offline-singing/brief-reattack.md) on develop at 76dc0a8a4 adds an optional +brief-reattack/1 checkpoint extension to the OSTF 6.0.0 offline-singing/0.2 reference engine. Two singers verified unequal vowel durations, four resumes and two incremental edits. No SDK or format change. Listening, pronunciation, automatic readings, external engines, conversion and real-time use remain untested. Next run `python examples/sdk/offline-singing/check_brief_reattack.py brief-demo` with PYTHONPATH=sdk/python/src and check three consecutive syllables.

The [close-vowel singer comparison](../examples/sdk/offline-singing/close-reattack.md) on develop at 8cf42b97e retains marked attacks across distinct close vowels in the OSTF 6.0.0 offline-singing/0.2 reference engine. Extended and compact verified fifths both ways, IPA decisions, score timing and four exact resumes. No SDK or format change. Listening, pronunciation accuracy, automatic readings, external engines, conversion and real-time use remain untested. Next run `python examples/sdk/offline-singing/check_close_reattack.py singer-demo` with PYTHONPATH=sdk/python/src and examine short mixed-language syllables.

The [slide landing example](../examples/sdk/offline-singing/slide-landing.md) on develop at c66b2bdcd trims local vowel peaks in the OSTF 6.0.0 offline-singing/0.2 reference engine. Compact verified octave levels, pitch and resume parity and unaffected fifths. No SDK or format change. Listening, pronunciation, other singers, external engines, conversion and real-time operation remain untested. Next run `python examples/sdk/offline-singing/check_slide_landing.py landing-demo` with PYTHONPATH=sdk/python/src and compare native and approximated vowels in memory.

The [wide slide example](../examples/sdk/offline-singing/wide-reentry.md) on develop at bbbecf90a scales explicit reentry duration in the OSTF 6.0.0 offline-singing/0.2 reference engine. Compact verified fifths and octaves both ways, four exact resumes and three unchanged intervals in memory. No SDK or format change. Listening, pronunciation, other singers, external engines, conversion and real-time use remain untested. Next run `python examples/sdk/offline-singing/check_wide_reentry.py wide-demo` with PYTHONPATH=sdk/python/src and examine level changes on wide descents.

The [sliding reattack example](../examples/sdk/offline-singing/reattack-slide-support.md) on develop at 6b7796d35 combines explicit slides and close-vowel support in the OSTF 6.0.0 offline-singing/0.2 reference engine. Compact verified two semitone directions, exact resumes and partial parity. No SDK or format change. Listening, pronunciation, other intervals, external engines, conversion and real-time use remain untested. Next run `python examples/sdk/offline-singing/check_reattack_slide_support.py slide-demo` with PYTHONPATH=sdk/python/src and probe larger intervals in memory.

The [mapped vowel example](../examples/sdk/offline-singing/reattack-support.md) on develop at b253a9650 preserves close-vowel resonance under marked attacks in the OSTF 6.0.0 offline-singing/0.2 reference engine. The five-language IPA fixture verifies compact and extended switching, four explicit approximations, vibrato reset, three resumes and partial parity. No SDK or format change. Listening, pronunciation, automatic readings, external engines, conversion and real-time operation remain untested. Next run `python examples/sdk/offline-singing/check_reattack_support.py mapped-demo` with PYTHONPATH=sdk/python/src and probe explicit slides across unequal pitches.

The [short hold example](../examples/sdk/offline-singing/curve-vibrato-exit.md) on develop at c6492ab39 scales vibrato before matching bends in the OSTF 6.0.0 offline-singing/0.2 reference engine. Two profiles verified a 250 ms Japanese vowel, split and resume parity and full lead regeneration with lower reuse. Compact also covered the 600 ms boundary. No SDK or format change. Listening, other languages, external engines, conversion and real-time use remain untested. Next run `python examples/sdk/offline-singing/check_curve_vibrato_exit.py exit-demo` with PYTHONPATH=sdk/python/src and compare mixed-language phrases.

The [vibrato entry example](../examples/sdk/offline-singing/curve-vibrato-entry.md) on develop at 7509dfc21 counts connected vowel time after a bend in the OSTF 6.0.0 offline-singing/0.2 reference engine. Two profiles verified pitch probes, explicit flat curves, reattack and mismatch guards and checkpoint resumes. An extended final-point edit verified partial parity separately. No SDK or format change. Listening, other languages, external engines, conversion and real-time operation remain untested. Next run `python examples/sdk/offline-singing/check_curve_vibrato_entry.py vibrato-demo` with PYTHONPATH=sdk/python/src and check short holds before bends.

The [curve swell example](../examples/sdk/offline-singing/curve-swell.md) on develop at 043419f3f shares phrase dynamics across matching bends in the OSTF 6.0.0 offline-singing/0.2 reference engine. Two profiles verified pitch probes, a deliberate semitone jump, checkpoint resumes and partial parity. No SDK or format change. Listening, other languages, external engines, conversion and real-time operation remain untested. Next run `python examples/sdk/offline-singing/check_curve_swell.py curve-demo` with PYTHONPATH=sdk/python/src and compare plain-to-curve transitions.

The [sustained vowel example](../examples/sdk/offline-singing/swell-voice.md) on develop at 73cc626df links pulse closure to existing phrase dynamics in the OSTF 6.0.0 offline-singing/0.2 reference engine. Two profiles verified one versus three notes, both checkpoint resumes and partial parity across a tempo change. No SDK or format change. Listening, other languages, external engines, conversion and real-time operation remain untested. Next run `python examples/sdk/offline-singing/check_swell_voice.py swell-demo` with PYTHONPATH=sdk/python/src and examine holds with authored pitch curves.

The [soft voice example](../examples/sdk/offline-singing/soft-voice.md) on develop at 0b97c2a72 varies glottal closure per singer in the OSTF 6.0.0 offline-singing/0.2 reference engine. The bilingual duet verifies pitch, harmonic balance, cache invalidation and partial rendering. No SDK or format change. Listening, external engines, conversion and real-time operation remain untested. Next run `python examples/sdk/offline-singing/check_soft_voice.py soft-demo` with PYTHONPATH=sdk/python/src and test effort changes during holds.

The optional [inhale level example](../examples/sdk/offline-singing/inhale-level.md) on develop at 78b1afa86 applies host gain to the OSTF 6.0.0 offline-singing/0.2 trio. It verifies local vowel tracking, silence, unchanged consonants and normal-level breaths. No SDK or format change. Listening, vocal effort, external engines, conversion and real-time operation remain untested. Next run `python examples/sdk/offline-singing/check_inhale_level.py quiet-demo` with PYTHONPATH=sdk/python/src and compare vowel harmonics at matched levels.

The [three-part inhale example](../examples/sdk/offline-singing/chorus-inhale.md) on develop at ffa4bfc0e uses OSTF 6.0.0 offline-singing/0.2 host-side layers. The Japanese/Spanish fixture verifies consonant protection, order independence and incremental parity after a middle entrance edit. No SDK or format change. Listening quality, external engines, conversion and real-time use remain unverified. Next run `python examples/sdk/offline-singing/check_chorus_inhale.py chorus-demo` with PYTHONPATH=sdk/python/src and compare soft passages.

### offline-singing/0.2 · develop ee9e9f5c8

[Staggered breathing / 交互の息継ぎ](../examples/sdk/offline-singing/staggered-inhale.md) covers optional --protect-voices in inhale_preview.py. Two stems checked for consonant protection, host recomputation after timing edits and original PCM preservation. Listening and larger ensembles remain open. 公開APIと仕様は変更なし。次は check_staggered_inhale.py を基に三声を検証。

### offline-singing/0.2 · develop bd89d8864

[Inhale stem / 吸気音の別トラック](../examples/sdk/offline-singing/inhale-preview.md) covers an optional host preview in inhale_preview.py. Verified explicit gap selection, separate 48 kHz WAV placement and dry-stem preservation. Listening remains open. 公開APIと仕様に変更なし。次は check_inhale_preview.py を基に他声部と重なる息継ぎを検証。

### offline-singing/0.2 · develop 74c725dc3

[Pitch turns and rests / 音程の折り返しと息継ぎ](../examples/sdk/offline-singing/bend-turn.md) covers bentsustain2 in continuous.py. Verified the 160 ms boundary, exhale duration, silent rest, four resumes and a partial edit. Listening remains open. 公開APIと仕様は変更なし。次は check_bend_turn.py を基に休符長と吐息を検証。

### offline-singing/0.2 · develop 2312997bb

[Final bends / 語尾の上行と下行](../examples/sdk/offline-singing/bent-sustain.md) covers optional --bent-sustain in continuous.py. Verified opposite bends, unchanged fast bends, four exact resumes and a partial edit. Listening remains open. 公開APIと仕様は変更なし。次は check_bent_sustain.py を基に音程の折り返しと息継ぎを検証。

### offline-singing/0.2 · develop 4cd1430bf

[Pitch bends / 混在歌詞の音程](../examples/sdk/offline-singing/pasito.md) covers optional --bent-air-level for small returning linear curves in continuous.py. Verified glottal pitch through a tempo change, swapped singers, six resumes and a curve-only partial edit. Listening remains open. 公開APIと仕様は変更なし。次は check_pasito.py を基に持続母音のカーブを検証。

### offline-singing/0.2 · develop 30f6c68e3

[A little star / きみとちいさなほし](../examples/sdk/offline-singing/little-star.md) covers optional --short-air-level in continuous.py. Measured six vowel attacks, two linked pitch glides, exact resumes and an incremental mix. Listening remains open. 公開APIと仕様は変更なし。次は check_little_star.py を基にピッチカーブと混在言語を検証。

### offline-singing/0.2 · develop 47cabf07d

[Ki, chi, shi / き・ち・し](../examples/sdk/offline-singing/ki-chi-shi.md) covers the dedicated /ɕ/ checkpoint marker and release exclusion in continuous.py. Verified 12 resumes, unchanged consonants, two protected endings and a partial lead edit. Listening remains open. 公開APIと仕様は変更なし。次は check_ki_chi_shi.py を基に旋律のある歌詞を検証。

### offline-singing/0.2 · develop 6989281ca

[Palatal /i/ onset / 「ひ」の強弱](../examples/sdk/offline-singing/palatal-i-level.md) covers optional --palatal-i-level in continuous.py. Measured a Japanese /çi/ duet and eight lower-part excerpt pitches, with suffix and edit checks. Listening and other consonants remain open. 公開APIと仕様は変更なし。次は check_palatal_i_level.py で他の口蓋音との接続を検証。

### offline-singing/0.2 · develop 1b605ef08

[Two sung lines / 二行の歌唱](../examples/sdk/offline-singing/phrase-v1.md) covers continuous.py --phrase-v1 and mirecovery2. Explicit flags and the combined option negotiated identical capabilities on both singers. Six resumes and a partial duet edit matched. Listening remains open. 公開APIと仕様は変更なし。次は check_phrase_v1.py を基に子音の異なる旋律を検証。

### offline-singing/0.2 · develop d53a0239d

[Mi and lead changes / 「み」と主声の切替](../examples/sdk/offline-singing/mi-recovery.md) covers optional --mi-recovery in continuous.py. Four resumed stems, unchanged vowel PCM, a lead-only switch and a repeated CLI render matched. Listening remains open. 公開APIと仕様は変更なし。次は check_mi_recovery.py を基に長い歌唱での併用を検証。

### offline-singing/0.2 · develop 69dbb369c

[Dynamics of me / 「me」の強弱](../examples/sdk/offline-singing/me-recovery.md) covers optional --me-recovery in continuous.py. Checked two /m/ entries per stem, 48 kHz phase and PCM timing, resumes and a compact duet edit. Listening remains open. 公開APIと仕様は変更なし。次は check_me_recovery.py を基に /mi/ とシンガー切替を検証。

### offline-singing/0.2 · develop 93da419a8

[Pitch after rests / 休符後の音程](../examples/sdk/offline-singing/rest-nasal-slide.md) covers optional --rest-nasal-slide in continuous.py. Checked /na/ phase trajectories, vowel PCM, eight resumes and a compact duet edit. Listening and /m/ remain open. 公開APIと仕様は変更なし。次は check_rest_nasal_slide.py を基に言語切替時の /m/ を検証。

### offline-singing/0.2 · develop 386daf953

[Short rests / 短い休符](../examples/sdk/offline-singing/na-attack.md) covers naattack2 in continuous.py. Checked 30–50 ms consonants, unchanged vowels and eight exact resumes at 48 kHz. Listening and pitch changes remain open. 公開APIと仕様に変更なし。次は check_short_na.py を基に休符後の音程移行を検証。

### offline-singing/0.2 · develop edc6deb3a

[Phrase-initial na / 「な」の歌い出し](../examples/sdk/offline-singing/na-attack.md) tests optional --na-attack in continuous.py with 50 and 60 ms nasal leads. Four resumes and the incremental mix matched. Short consonants and listening remain open. 公開APIと仕様は変更なし。次は check_na_attack.py で短い子音を検証。

### offline-singing/0.2 · develop 1c7e34e1e

[Two line endings / 二行の歌い終わり](../examples/sdk/offline-singing/wave-lines.md) covers optional --s-sustain in the example renderer. Checked Japanese/Spanish timing at 120 → 100 → 80 BPM, eight resumed stems and partial/reused mix equality. Listening, external engines, conversions and real-time behavior remain untested here. 公開APIと仕様に変更なし。次は check_wave_lines.py で休符後の母音を測る。

### OSTF 6.0.0 · offline-singing/0.2 · short bilingual gaps

On develop at 8ed199ab4 the [optional example](../examples/sdk/offline-singing/bilingual-gaps.md) adjusts voiced decay before short rests. With PYTHONPATH=sdk/python/src run `python examples/sdk/offline-singing/check_bilingual_gaps.py gap-demo`. Six gap lengths, two profiles and two voices preserved silence and the next consonant. Sixteen resumes and four repeatable WAVs passed. No SDK or score changes. Intelligibility, listening quality, other languages, external engines, conversion and real time remain untested. Next compare connected and separated words in a longer bilingual phrase.

### OSTF 6.0.0 · offline-singing/0.2 · repeated s

On develop at 586c0097e the [optional example](../examples/sdk/offline-singing/repeated-s.md) compares frame-anchored friction with and without interior smoothing. With PYTHONPATH=sdk/python/src run `python examples/sdk/offline-singing/check_repeated_s.py repeated-demo`. Two Japanese profiles and voices preserved articulation edges, vowels and rests with smoothing enabled. Sixteen resumes and eight repeatable WAVs passed. No SDK or score changes. Listening, other languages, external engines, conversion and real time remain untested. Next check bilingual lyrics with short gaps.

### OSTF 6.0.0 · offline-singing/0.2 · vowel entry after s

On develop at 00d0c4645 the [example engine](../examples/sdk/offline-singing/s-onset-level.md) optionally eases steep rises in the first 6 ms of a vowel. With PYTHONPATH=sdk/python/src run `python examples/sdk/offline-singing/check_s_onset_level.py onset-demo`. The bilingual fixture preserved consonant PCM, peaks, checkpoints and partial/full equality. In 40 engine probes 39 rises decreased and one stayed unchanged. No SDK or score changes. Listening, external engines, conversion and real time remain untested. Next compare repeated s across rests.

### OSTF 6.0.0 · offline-singing/0.2 · Japanese and Spanish nasal releases

On develop at 8184902dc the [optional example](../examples/sdk/offline-singing/wave-release.md) extends pre-note m and n releases into e. With PYTHONPATH=sdk/python/src run `python examples/sdk/offline-singing/check_wave_release.py wave-demo`. All 48 cycle comparisons improved, while the fixed 5 ms step rose on lower ne. Twelve resumes, a lead switch, lower reuse and partial/full equality passed. No SDK or score changes. Listening, other languages, external engines, conversion and real time remain untested. Next measure the final s to e onset.

### OSTF 6.0.0 · offline-singing/0.2 · low nasal release

On develop at 409d955fd the [optional example](../examples/sdk/offline-singing/low-ni.md) adjusts release duration by pitch period. With PYTHONPATH=sdk/python/src run `python examples/sdk/offline-singing/check_low_ni.py low-demo`. Full-cycle steps decreased for five notes, two profiles and four phase origins. Fixed 5 ms steps rose slightly at E3. Resume and previous linked nasal checks passed. No SDK or score changes. Listening, other languages, external engines, conversion and real time remain untested. Next compare mixed-language phrases with varied vowels.

### OSTF 6.0.0 · offline-singing/0.2 · connected nasal releases

On develop at 148f5d757 the [optional example](../examples/sdk/offline-singing/linked-nasals.md) scales the n to i transition by register. With PYTHONPATH=sdk/python/src run `python examples/sdk/offline-singing/check_linked_nasals.py linked-demo`. Japanese rising and falling duets passed phase, eight resume and four repeated WAV checks. No SDK or score changes. Listening, other languages, third-party engines, conversion and real time remain untested. Next measure the falling E3 release over whole pitch periods.

### OSTF 6.0.0 · offline-singing/0.2 · pre-note m into i

On develop at 665944c54 the [optional example](../examples/sdk/offline-singing/mi-opening.md) opens the tract over up to 34 ms. With PYTHONPATH=sdk/python/src run `python examples/sdk/offline-singing/check_mi_opening.py mi-demo`. Eight pitches and two profiles showed 14 smaller peak RMS steps, one tie and one increase of about 0.005 dB. G4 glottal phases matched despite differing waveform estimates. Two vowel resumes and repeated WAVs matched. No SDK or score change. Listening, other languages, third-party engines, conversion and real time remain untested. Next compare connected m and n releases into i.

### OSTF 6.0.0 · offline-singing/0.2 · even held accents

On develop at 181d288ce the [optional example](../examples/sdk/offline-singing/even-hold.md) keeps eight lead accents within a 0.14 dB range across 120→60 BPM on Japanese み. With PYTHONPATH=sdk/python/src run `python examples/sdk/offline-singing/check_even_hold.py even-demo`. Two profiles, unequal voice divisions, 16 exact resumes and four repeatable WAVs were checked. No score or SDK contract changes. Listening, other languages, third-party engines, conversion and real time remain untested. Next investigate the unchanged nasal onset pitch estimate against oscillator phase.

### OSTF 6.0.0 · offline-singing/0.2 · short holds

On develop at f1cca8c02 the [offline example](../examples/sdk/offline-singing/short-hold.md) scales a marked pulse with the shorter vowel. With PYTHONPATH=sdk/python/src run `python examples/sdk/offline-singing/check_short_hold.py short-demo`. Six G4 lengths and two profiles passed on Japanese み, including both resumes at 75 ms. Prior long PCM and states matched. No SDK or score changes. Listening, other languages, external engines, conversion and real time remain untested. Next check alternating durations across tempo changes.

### OSTF 6.0.0 · offline-singing/0.2 · light rearticulation

On develop at 1d4fc718d the [example engine](../examples/sdk/offline-singing/hold-attack.md) supports optional --hold-attack within a held vowel. check_hold_attack.py and check_reattack.py passed after recovering disk space. Lead PCM outside two 46 ms windows, lower PCM, oscillator phase, resumed output and edited partial synthesis matched their respective controls. No SDK or score change. Listening, third-party engines, conversion and real time remain untested. Next reduce intermediate storage and test shorter gates using `python examples/sdk/offline-singing/check_hold_attack.py attack-demo` with PYTHONPATH=sdk/python/src.

### OSTF 6.0.0 · offline-singing/0.2 · split holds

On develop at 445b4b950, [the optional preview](../examples/sdk/offline-singing/phrase-holds.md) joins aligned same-pitch IPA vowels across unequal note counts. Two runs of `python examples/sdk/offline-singing/check_phrase_holds.py hold-demo` with separate destinations and PYTHONPATH=sdk/python/src reproduced both WAV pairs. The four Japanese and Spanish RMS ranges decreased from 3.10–3.50 to 1.45–1.87 dB. Single-note checks and partial/full equality passed. No change to SDK or format contracts. Listening, external engines, conversion and real time remain untested. Next compare rendered reattacks at these boundaries.

[Unison within a phrase](../examples/sdk/offline-singing/phrase-unison.md) in offline-singing/0.2 (develop ba5d00257) tested two aligned single-note vowel holds in connected Japanese and Spanish, tempo changes and one edit out of unison. No public SDK or format change. Multi-note holds, listening, external engines and real-time use remain untested here.

[Joint unison comparison](../examples/sdk/offline-singing/unison-mix.md) in offline-singing/0.2 (develop 3f4941053) compared 60 trusted local renders and remeasured 15 written mixes. Three reduced level range by over 0.1 dB against both earlier methods. No public SDK or format change. Listening, connected lyrics, external engines and real-time use untested here.

[Balanced hold](../examples/sdk/offline-singing/balanced-hold.md) in offline-singing/0.2 (develop a2978cd41) tested a centered shelf for four retained Spanish unisons, 15 zero-offset mixes and an edit out of unison. This is an optional offline preview. No SDK or format change, listening, external engine or real-time evaluation.

[Five sustained vowels](../examples/sdk/offline-singing/unison-vowels.md) in offline-singing/0.2 (develop c8a4e7b07) tested optional three-band selection with 60 Spanish syllable renders and a separate vowel preview. Eleven of fifteen cases reduced level range. No SDK or format change. Continuous Spanish singing, listening, other engines and real-time use remain untested here.

[Sustained unison](../examples/sdk/offline-singing/unison-phase.md) in offline-singing/0.2 (develop c489b85ff) selected a lower oscillator offset on G4 /i/ with three vibrato settings. Minor third and changed final note excluded. Partial and full edits matched. No public SDK or format change. Other vowels, listening, external engines and real-time use untested here.

[Nasal interference](../examples/sdk/offline-singing/nasal-motion.md) in offline-singing/0.2 (develop 41efef77b) reduced measured short rises at a nine-semitone join. The octave control and a pitch edit exercised rejection. Edited and fresh previews matched, including combined consonant modes. No SDK or format change. Listening, external engines and real-time use untested.

[Oral opening](../examples/sdk/offline-singing/oral-opening.md) in offline-singing/0.2 (develop a3222f12c) tested optional pre-note m/n transitions to a/o, six resumes and an edited Spanish ma. Japanese no showed smaller lead rises and larger short-window duet rises. Unchanged defaults. No SDK or format change, listening test, external engine or real-time verification.

[Duet nasals](../examples/sdk/offline-singing/duet-nasals.md) in offline-singing/0.2 (develop b70b85247) tested aligned Japanese and Spanish m/n, combined stop previews and a partial pitch edit. The 3 dB cap left a 2.62 dB onset loss. No public SDK or format changes. Listening, real-time use and external engines untested.

[HPSS harmonic and percussive outputs](../sdk/source-separation/README.md) matched whole-clip processing bit for bit in a separate C host using relocated Windows x64 shared and static installs. Both outputs retained all 2,880,037 stereo frames at 16 kHz across 44 blocks. Three cancellation points, short reads and write rejection passed. Synthetic strike leakage into harmonic was −3.69 dB. Recordings and other systems remain untested.

[Offline pitch-shift v1](../sdk/portable-dsp/README.md#pitch-range-v1) binds a mono PCM16 selection and shared Audio Analysis windows to a WAV digest. Preview returns audition PCM. Apply checks the reviewed result before writing. [Four recorded takes](../../../../sdk/portable-dsp/examples/c-api/pitch_range_voice.json) cover waveform boundaries and pitch accuracy. Host integration and listening tests remain open.

[Score PDF export](../examples/sdk/score-pdf/README.md) · Stable contract · Python CLI, ReportLab 4.4.9. A4 treble melody, 3/4 or 4/4, 1–64 bars. Checks page count, cross-reference offset and file ending.

[Score recognition 0.1](../sdk/score-recognition/README.md) · Reviewed fixture JSON bridge for one monophonic 4/4 page of quarter beats. Two fixed-layout readers agree on reviewed Core 6.0.0 output. No general OMR, physical scan validation or Notation export. Existing SDK diagrams and public declarations are unchanged.

[Scoped offline generation](../examples/sdk/scoped-generation/README.md) is a development example for Core 6.0.0. Two reference hosts checked chord-only, single, paired and three-part proposals against revision, score bytes and role bindings. Existing SDK diagrams still apply because the adapter composes unchanged public generation and Tools calls. Operation v2 uses [grouped-meter](../sdk/grouped-meter/README.md) for 5/4 and 7/8 part proposals with explicit groups. The standalone timing source ships separately. Public phrase APIs and v1 still use the original meters. [Operation v3](../examples/sdk/scoped-generation/README.md#group-chords) checks existing chord IDs at each group boundary in both hosts. The new MIDI example covers two changes and a held chord. Real DAW Undo and changes inside a group remain open.

[Duet stops](../examples/sdk/offline-singing/duet-bursts.md) in offline-singing/0.2 (develop abc5d7ab5) verified limited burst compensation on aligned JA/ES k and t, a partial edit, dry regions and the vowel preview regression. No SDK or format change. Intelligibility, external engines and real-time use untested.

[Changing harmony](../examples/sdk/offline-singing/harmony-phase.md) in offline-singing/0.2 (develop 98a71f474) selected among 16 lower takes per lead at two silent rests. A switched lead and edited lower take matched fresh synthesis. The assembled preview has no restart state. No listening, real-time or external engine tests. No public SDK or format change.

[Duet phase](../examples/sdk/offline-singing/pulse-phase.md) in offline-singing/0.2 (develop 138ecac4b) tested eight glottal offsets on one JA/ES octave duet. Four resumed renders and a pitch edit matched full output. Zero preserved prior PCM. Listening and real-time use untested. No SDK or format change.

[Rising and falling short i](../examples/sdk/offline-singing/hibiki.md) in offline-singing/0.2 (develop 0ba543dfe) combines periodic and air level control, checking three profiles, pitch changes, curve exclusion and two-voice partial edits. No listening ratings, SDK or format changes.

[Periodic short i](../examples/sdk/offline-singing/periodic-i.md) in offline-singing/0.2 (develop 949656743) tests two JA/ES duets, eight direct attack variations per singer, noise rejection, shared lookahead, phase and restarts. No listener ratings or SDK and format changes.

[Brief bi](../examples/sdk/offline-singing/vida.md) in offline-singing/0.2 (develop bda2a1b4f) adds optional local support with 960 additional lookahead frames. Verified JA/ES singer change, alternate vowel, seven pitches, phase, resumes and partial edit. No listening results or SDK and format changes.

[Short vowels before voiced stops](../examples/sdk/offline-singing/manabi.md) in offline-singing/0.2 (develop 6f3be1cee) checks six Japanese vowels before b/d with optional tract timing, direct ɡ probes, phase, checkpoints and pitch edits. No listener ratings or SDK and format changes.

[Vowel opening after b](../examples/sdk/offline-singing/b-opening.md) in offline-singing/0.2 (develop 459227fc5) adds optional +b-opening/1 with one byte and 2880 extra lookahead frames. Verified two lead profiles, lower voice, short closures, curve guards, partial edits and prior PCM. No listener ratings or SDK and format changes.

[Rested high nasals](../examples/sdk/offline-singing/moon.md) in offline-singing/0.2 (develop 0aa8b6763) adjusts the combined register and rest response. JA/ES singer switch, checkpoints, partial edits, mix and four blind pairs verified. No listener answers, SDK or schema changes.

[Nasal register](../examples/sdk/offline-singing/waves.md) in offline-singing/0.2 (develop 893ab4460) adds optional low resonance adjustment for /m/. Two voices, five fixed pitches per profile, descending melody, phase, restart and partial render checked. No listener scores, SDK or specification changes.

[Nasal re-entry](../examples/sdk/offline-singing/nasal-reentry.md) in offline-singing/0.2 (develop a285ab3ab) reuses rest state for optional m/n attack shaping. Verified two JA/ES stems with /m/, direct m/n probes, pitch-curve exclusion and resume. No listener ratings or SDK and format changes.

[Final tap](../examples/sdk/offline-singing/tide.md) in offline-singing/0.2 (develop 8daa09a89) adds optional vowel taper with one checkpoint byte. Two JA/ES stems passed restart and mix comparisons with a 275 ms rest. No SDK declaration, schema, default or real-time change. No listening ratings.

[JA/ES singer switch](../examples/sdk/offline-singing/ruri.md) in offline-singing/0.2 (develop 0c8b1a8bb) verified explicit per-voice IPA alternatives, missing IPA diagnostics, restored singer, partial mix, authored curves and optional tap correction with 2880 additional lookahead frames and 8 state bytes. No listening ratings, default, SDK API or schema changes.

[Tap entries](../examples/sdk/offline-singing/tap-entry.md) in offline-singing/0.2 (develop 6b94180c2) verified optional phrase-initial attenuation on a Japanese octave duet, 6720 extra lookahead frames, restoration after rest and a partial edit. No listening ratings, default, SDK API or schema changes.

[Repeated taps](../examples/sdk/offline-singing/repeated-taps.md) in offline-singing/0.2 (develop f1f4e59bc) verified optional pre-contact attenuation, 768 extra lookahead frames, one checkpoint byte, pitch controls and partial rendering of an octave duet. No listening ratings, default, SDK API or schema changes.

[Tap release](../examples/sdk/offline-singing/tap-release.md) in offline-singing/0.2 (develop e18e85807) measured optional release attenuation in a JA/ES duet. Verified 2880 extra lookahead frames, unchanged vowel PCM, checkpoints, two restarts and a partial edit. No listening ratings, default, SDK API or schema changes.

[Staggered releases](../examples/sdk/offline-singing/staggered-preview.md) in offline-singing/0.2 (develop bd0326062) verified pre-rest sample preservation with offset JA/ES phonemes, lower-only re-render on timing edits and two partial renders on a fixed-time vowel edit. Optional offline-mix/1 preview only. No listening ratings, default, SDK API or schema changes.

[Vowel-only duet preview](../examples/sdk/offline-singing/vowel-preview.md) in offline-singing/0.2 (develop ad9134383) verified two render receipts, JA/ES consonants, gaps, release and a partial unison edit. Bounded IPA inventory and aligned offline-mix/1 only. No listening ratings, default, SDK API or schema changes.

[Duet vibrato](../examples/sdk/offline-singing/vibrato-duet.md) in offline-singing/0.2 (develop 5f37986af) verified optional voice rates and a separate aligned offline-mix/1 two-stem preview at 48 kHz, across 120 to 60 BPM and a partial edit. Lower pitch correlation did not ensure smaller unison mix swings. No listener ratings, default, SDK API or schema changes.

[Evolving vibrato](../examples/sdk/offline-singing/evolving-vibrato.md) in offline-singing/0.2 (develop a1a40f944) verified optional held-note motion across tempo changes, two profiles, explicit curves, restart and partial mix. [Low vowel probe](../examples/sdk/offline-singing/low-air-flow.md) covers 90 renderer cases including 17 wider initial level gaps. No listener ratings, default, SDK API or schema changes.

[Low-register excitation](../examples/sdk/offline-singing/low-air-flow.md) in offline-singing/0.2 (develop 9e0888f9a) verified an optional renderer ID, partial and fresh PCM, checkpoints and mixes for one JA/ES duet edit. No listener ratings, default, SDK API or schema changes.

[Vowel edits](../examples/sdk/offline-singing/vowel-context.md) in offline-singing/0.2 (develop 64db1e1c7) verified partial and fresh PCM, states and mixes on two explicit JA/ES scores. The 75 contextual probes include the preceding stop and phrase tail. No listener ratings, SDK API or schema changes.

[Air to voice](../examples/sdk/offline-singing/air-handoff.md) in offline-singing/0.2 (develop 82e4f71f6) optionally eases an energy dip during residual air. Six resumes, a partial pa edit, 75 fixed-state probes and four blind pairs checked. A4 /u/ retained a 4.45 dB dip in the probe. No listener ratings, SDK API or schema changes.

[Velar release](../examples/sdk/offline-singing/k-burst.md) in offline-singing/0.2 (develop 593856baf) optionally redistributes a strong /k/ burst into its following air. Fifteen vowel probes, 21 event guards, six resumes, partial ca edit, disabled parity and four blind pairs checked. The duet release fell about 0.20 dB. No listener ratings, SDK API or schema changes.

[Short vowel attacks](../examples/sdk/offline-singing/brief-entry.md) in offline-singing/0.2 (develop c785e39f8) optionally adapts the level reference for vowels between 70 and 125 ms. Six Japanese and Spanish /o/ sites, duration guards, six resumes, partial To edit and four blind pairs checked. No listener ratings, SDK API or schema changes.

[A5 upper resonances](../examples/sdk/offline-singing/high-vowel-level.md) in offline-singing/0.2 (develop 081814721) revises the experimental high vowel engine identity. Two isolated pairs matched stored previous renders. H3 gained about 0.96 dB with H1 within 0.36 dB. Compact-wide maximum 5 ms step rose from 0.31 to 0.42 dB. Ten unaffected mixes unchanged. No listener ratings, SDK API or schema changes.

[Upper vowel levels](../examples/sdk/offline-singing/high-vowel-level.md) in offline-singing/0.2 (develop a47d609fa) optionally smooths wide high rises and extends first-formant tracking for linked /ɯ/ and /u/. Six conditions, 18 controls, 18 resumes, incremental mix and 12 blinded pairs verified. Two G5 spans grew by up to 0.14 dB and two A5 harmonic ratios fell by about 8–10 dB. No listening ratings, SDK API or schema changes.

[Octave rise](../examples/sdk/offline-singing/rising-carry.md) in offline-singing/0.2 (develop 2c6ea3422) optionally extends marked vowel rises above eight through twelve semitones. Three leads, 18 extra intervals, three long gates, 30 controls, nine resumes, incremental mix and disabled-mode parity verified. Four extra rises widened level span by up to 0.27 dB. No listening ratings, SDK API or schema changes.

[Blind turn](../examples/sdk/offline-singing/blind-turn.md) in offline-singing/0.2 (develop 01f0a9848) combines two optional adjustments in a 2 × 2 comparison across three leads. Six balanced pairs, embedded offline playback, response export, independent PCM contrasts, two-part tempo alignment, nine resumes and incremental mix verified. No listening ratings, SDK API or schema changes.

[Palatal onset](../examples/sdk/offline-singing/palatal-rise.md) in offline-singing/0.2 (develop a5ec2a0d1) optionally eases the first 32 ms of close vowels after palatal opening. Three leads × eleven pitches, twelve guards, six resumes and incremental rendering checked. No added lookahead over settle-entry. Listening pending. No SDK API or schema change.

[Curve arrivals](../examples/sdk/offline-singing/carry-arrival.md) in offline-singing/0.2 (develop ab1b716ec) optionally anticipates a linear pitch point at the incoming gate of a marked vowel pair. Three leads, tempo-split bend, six offsets, 21 controls, six resumes, full lead on early edit and partial lead on later edit checked against fresh rendering. Listening pending. No SDK API or schema change.

[Falling sustains](../examples/sdk/offline-singing/falling-carry.md) in offline-singing/0.2 (develop efcfb1317) extends marked high descents by up to 24 ms. Three E5 to F4 leads, 12 extra descents, 21 controls, restart and incremental PCM checked. Five additional cases widened level span by up to 0.094 dB. Listening pending. No SDK API or schema change.

[Harmonic focus at E5](../examples/sdk/offline-singing/carry-focus.md) in offline-singing/0.2 (develop 7fa86d4ed) reduces added emphasis near the second resonance. Three leads, 30 probes, lower reuse, resumes and partial mix verified. Listening pending. No SDK API or schema change.

[Deep upper sustain](../examples/sdk/offline-singing/deep-carry.md) in offline-singing/0.2 (develop bb14d1581) uses optional +upper-carry/2 state. Two leads, lower reuse, 30 pitch probes, 300 ms return, suffixes and incremental mix verified. Raw pitch fit differed by up to 21.53 cents. Listening pending. No SDK API or schema change.

[Upper sustained vowels](../examples/sdk/offline-singing/upper-carry.md) in offline-singing/0.2 (develop 9fcf031cf) adds optional +upper-carry/1 checkpoint gain. Two leads, lower reuse, 30 pitch probes, phase and suffix equality, incremental mix verified. Raw pitch estimates exceeded 3 cents in the slide. Listening pending. No SDK API or schema change.

[Japanese-Spanish comparison](../examples/sdk/offline-singing/blind-phrase.md) in offline-singing/0.2 (develop 7cc41955e) validates four balanced blind pairs, explicit sustains and reattack, a two-event IPA fallback, timing, checkpoints and incremental mix. Listener ratings are empty. No SDK API or schema change.

[Alveolar burst balance](../examples/sdk/offline-singing/t-burst.md) in offline-singing/0.2 (develop 4d911a845) checks /t/ in と, た and tu. Identical closure and vowel PCM, lower voice reuse across lead switches, resumed PCM and incremental mix verified. Listening pending. No SDK API or schema change.

[Connected palatal friction](../examples/sdk/offline-singing/linked-palatal.md) in offline-singing/0.2 (develop 74aad2f65) uses existing tract state and gate length. Three profiles, four seeds each, unchanged timing, suffixes and incremental mix verified. Listening pending. No SDK API or schema change.

[Low-register sustain](../examples/sdk/offline-singing/low-carry.md) in offline-singing/0.2 (develop 51fb38128) saves optional --low-carry gain in +low-carry/1 checkpoints. Two smaller RMS ranges and ten unchanged PCM probes, restarts and partial mix verified. Listening pending. No SDK API or schema change.

[Wind sustained vowels](../examples/sdk/offline-singing/wind-sustain.md) in offline-singing/0.2 (develop f6127a5ec) uses explicit --carry-vowel pairs before IPA substitution. Three lead profiles, lower voice reuse, restarts and partial mix verified. Listening pending. No SDK API or schema change.

[Vowel onset](../examples/sdk/offline-singing/settle-entry.md) in offline-singing/0.2 (develop 0140c3fb9) adds 3840 frames of lookahead to the optional reference renderer. Two voices, eight pitch probes each, unchanged short vowels, identical restarts and incremental mix verified. Listening pending. No SDK API or schema change.

[Wind duet breath recovery](../examples/sdk/offline-singing/wind-breath.md) in offline-singing/0.2 (develop d3bac95f2) integrates short rests and phrase recovery in two parts across authored Japanese and French IPA. Listening pending. No SDK API or schema change.

[Terminal airflow](../examples/sdk/offline-singing/stop-air.md) in offline-singing/0.2 (develop 00a5d6671) covers two clock configurations, a final /k/ in a duet and /p t/ substitutions. Rebuild softend caches. Listening pending. No SDK API or schema change.

[Final stop ending](../examples/sdk/offline-singing/stop-ending.md) in offline-singing/0.2 (develop 8121ea6a7) covers same-note final /k/ in a duet and direct /p t/ probes. Rebuild softend caches. Listening pending. No SDK API or schema change.

[Voiced stop airflow](../examples/sdk/offline-singing/voiced-stop-clock.md) in offline-singing/0.2 (develop 39c27d408) compares vburst and vburst2 across b, d and ɡ in two profiles. Rebuild old burst caches. Listening pending. No SDK API or schema change.

[Velar closure support](../examples/sdk/offline-singing/wind-song.md) in offline-singing/0.2 (develop a632107ae) covers three leads, a lower voice, 44 resumes, repeated stops and a mora nasal join. Rebuild velar-g caches. Listening pending. No SDK API or schema change.

[Voiced z release](../examples/sdk/offline-singing/wind-song.md) in offline-singing/0.2 (develop bb61422bb) measures five window widths in four renders, preserving vowel samples and resume state. Rebuild zblend caches. Listening pending. No SDK API or schema change.

[Wind melody voiced z](../examples/sdk/offline-singing/wind-song.md) in offline-singing/0.2 (develop 1cd774005) covers 60 and 75 ms voiced fricatives in both parts, 4–12 kHz power share and pitch estimates. Listening pending. No SDK API or schema change.

[Wind melody pitch](../examples/sdk/offline-singing/wind-song.md) in offline-singing/0.2 (develop 24c6d6039) compares isolated nasal slide on three profiles across two 75 ms pre-note intervals. Listening pending. No SDK API or schema change.

[Wind melody nasal comparison](../examples/sdk/offline-singing/wind-song.md) in offline-singing/0.2 (develop 91aaba9ee) covers three lead profiles, explicit IPA choices and 20 resumes. High melody only. Listening pending. No SDK API or schema change.

[Tap level](../examples/sdk/offline-singing/tap-level.md) in offline-singing/0.2 (develop d46a9f208) covers connected IPA ɾ in two profiles, 24 probes, six resumes and partial remix. Listening pending. No SDK API or schema change.

[Voiced stop clock](../examples/sdk/offline-singing/voiced-stop-clock.md) in offline-singing/0.2 (develop 70bbb2194) checked b/d/ɡ on two profiles, 54 gate cases, exact closure and vowel PCM, resumes, partial mixes and a connected nasal transition. Listening, general language coverage, external engines and real time unverified. No SDK API or schema change.

[Unvoiced stop clock](../examples/sdk/offline-singing/stop-clock.md) in offline-singing/0.2 (develop 8a75b12f5) checked p/t/k on two profiles, 54 gate cases, exact vowel PCM, resumes and partial mixes. Listening, general language coverage, external engines and real time unverified. No SDK API or schema change.

[Repeated affricates](../examples/sdk/offline-singing/affricate-clock.md) in offline-singing/0.2 (develop 708d6b569) checked two profiles, four repetitions per phone, negative preroll, closure and vowel PCM, resumes and partial mixes. Listening, general language coverage, external engines and real time unverified. No SDK API or schema change.

[Repeated palatal friction](../examples/sdk/offline-singing/sh-clock.md) in offline-singing/0.2 (develop 32a98ca33) checked two profiles, four /ɕ/ entries, cross-voice noise, unchanged vowels, resume, retiming and partial pitch edits. Listening, general language coverage, external engines and real time unverified. No SDK API or schema change.

[Fricative lead-in level](../examples/sdk/offline-singing/fricative-level.md) in offline-singing/0.2 (develop 2aac8b21c) tested 36 duration pairs, two profiles, eight bends, exact checkpoints, resumes and partial mixes. Optional example flag only. Listening, general language coverage, external engines and real time unverified. No SDK API or schema change.

[Japanese し and Spanish sí](../examples/sdk/offline-singing/shi-entry.md) in offline-singing/0.2 (develop 5a8637b2c) tested 16 fixed and 8 bent explicit IPA probes, spectral contrast, exact resumes and partial mixes. Regenerate example checkpoints for +palatal/2. Listening, general language support, external engines and real time unverified. No SDK API or schema change.

[Resonance and bends](../examples/sdk/offline-singing/s-resonance.md) in offline-singing/0.2 (develop 0f7ad4165) checked 8 sweeps, 30 fixed notes, exact consonant PCM, resume and partial mixes. Whole-window pitch estimates only. Listening, external engines and real time unverified. No SDK API or schema change.

[High vowels after /s/](../examples/sdk/offline-singing/s-entry.md) in offline-singing/0.2 (develop 0f0635594) passed 72 consonant and 30 register probes, exact resume and mix comparisons. Explicit ja/es IPA fixture only. Listening, external engines and real time unverified. No SDK API or schema change.

[High vowel entries](../examples/sdk/offline-singing/voiced-entry.md) in offline-singing/0.2 (develop 69a21ad53) passed 72 probes and exact resume and mix comparisons on two profiles. Listening, language coverage, external engines and real time unverified. No SDK API or schema change.

[Vowel airflow](../examples/sdk/offline-singing/glottal-air.md) in offline-singing/0.2 (develop 1261b8c7d) uses voice and frame to vary turbulence across repeated entries. Verified two profiles, three A4 vowels, 100 ms rests, restart, harmony reuse and partial mix. Listening and real time untested. No SDK API or schema change.

[Long phrase dynamics](../examples/sdk/offline-singing/long-breath.md) in offline-singing/0.2 (develop 87a5e1355) optionally extends breath dynamics to eight seconds. Verified one lead profile, three rest lengths, pitch estimates, two restarts, harmony reuse and partial mix. Listening and real time untested. No SDK API or schema change.

[Breath and pitch](../examples/sdk/offline-singing/breath-curve.md) in offline-singing/0.2 (develop a74ce0171) separates the next curve offset from the current aspiration duration. Verified equivalent absolute pitch over three MIDI spellings, a connected positive offset, two profiles, restart and partial mix. Listening and real time untested. No SDK API or schema change.

[Repeated s](../examples/sdk/offline-singing/s-chain.md) in offline-singing/0.2 (develop 4a2fa81c7) uses the incoming resonance to shorten the friction attack. Verified eight connected boundaries, tempo change, aligned stems, one-frame gap, restart and partial vowel edits on both voices. Listening and real time untested. No SDK API or schema change.

[Quiet vowel onsets](../examples/sdk/offline-singing/s-balance.md) in offline-singing/0.2 (develop 5288eaf7d) limit excess s release energy with 432 extra lookahead frames. Verified 192 probes, unchanged vowel PCM, partial rendering, harmony reuse and restart. Listening and real time untested. No public SDK or schema change.

[Final s airflow](../examples/sdk/offline-singing/s-release.md) in offline-singing/0.2 (develop e2e523db4) optionally shapes up to 6 ms of friction toward the incoming vowel. Verified two profiles, 12 paired pitch/duration probes, gap exclusion, unchanged vowel PCM, partial rendering, harmony reuse and restart. Listening and real time untested. No public SDK or schema change.

[Sibilant shaping with resonance support](../examples/sdk/offline-singing/sibilant-support.md) in offline-singing/0.2 (develop 1e784f926) restores s filtering and onset air when later options extend the engine ID. Verified two profiles, three configurations against the combined lead, partial rendering, harmony reuse and restart. Listening and real time untested. No public SDK or schema change.

[Brief vowel slides](../examples/sdk/offline-singing/brief-slide.md) in offline-singing/0.2 (develop ef5b7d503) scale the approach duration over 40–85 ms. Verified 12 single-frame edits, two profiles, partial rendering, harmony reuse and restart. Listening and real time untested. No public SDK or schema change.

[Descending and rising close vowels](../examples/sdk/offline-singing/slide-close.md) in offline-singing/0.2 (develop e3e27c43e) carry low resonance during syllable slides. Verified local spectral peaks, RMS, two profiles, partial rendering, harmony reuse and restart. Listening and real time untested. No public SDK or schema change.

[Short i → u](../examples/sdk/offline-singing/graded-close.md) in offline-singing/0.2 (develop ddd0cde07) grades tract blending on brief close vowels. Verified 12 duration probes, two profiles, partial rendering, harmony reuse and restart. Listening and real time untested. No public SDK or schema change.

[Brief vowel joins](../examples/sdk/offline-singing/brief-vowel-join.md) in offline-singing/0.2 (develop 6235c6b3f) ease low resonance over 40–85 ms when both join and short support are enabled. Verified two profiles, partial rendering, harmony reuse and restart. Listening and real time untested. No public SDK or schema change.

[Equal-pitch close vowels](../examples/sdk/offline-singing/plain-vowel.md) in offline-singing/0.2 (develop e785be9f6) carry low resonance with --close-join on eligible plain notes. Two native inventories and a mapped reattack, boundary resumes, partial mix and zero-curve probes checked. Rebuild old caches. Listening pending. No public SDK or schema change.

[Holding pitch across vowels](../examples/sdk/offline-singing/vowel-hold.md) in offline-singing/0.2 (develop a914e595c) supports one-sided bends across eligible distinct close vowels. Two singers, i to y, i to u renderer probes, boundary resumes and partial mixes checked. Rebuild earlier caches. Listening pending. No public SDK or schema change.

[Matching bends and plain notes](../examples/sdk/offline-singing/bend-hold.md) in offline-singing/0.2 (develop cb6185407) preserve same-unit held close vowels under --curve-join. Two singers, three spellings, two durations, eight resumes and partial mixes checked. Rebuild earlier caches. Listening pending. No public SDK or schema change.

[Short high vowels](../examples/sdk/offline-singing/short-close.md) in offline-singing/0.2 (develop 00ebd8dfe) adapt the support envelope above A4 on request. Two singers, timed i and y or mapped i, eight pitches, eight resumes and pitch edit partial mix checked. Listening pending. No public SDK or schema change.

[Mixed nasal releases](../examples/sdk/offline-singing/mixed-nasal.md) in offline-singing/0.2 (develop f159f8a19) balance overlapping resonances on request. Timed ja/es/zh/fr IPA, three explicit approximations, singer round trip, 16 resumes and pitch edit partial mix checked. Listening, automatic reading and tones unverified. No public SDK or schema change.

[High n](../examples/sdk/offline-singing/nasal-n-support.md) in offline-singing/0.2 (develop 83483dda0) adjusts the lowest n resonance above 375 Hz on request. Two Japanese leads, nine pitches, m/n contrast, ten phrase resumes, four synthetic n-m-n resumes and pitch edit partial mix checked. Listening pending. No public SDK or schema change.

[High m](../examples/sdk/offline-singing/nasal-support.md) in offline-singing/0.2 (develop 15e6ee9e5) adjusts the lowest m resonance above 350 Hz on request. Two Japanese leads, nine pitches, source phase, ten resumes and pitch edit partial mix checked. Listening pending. No public SDK or schema change.

[Rapid nasal entry](../examples/sdk/offline-singing/nasal-entry.md) in offline-singing/0.2 (develop f8867816c) smooths m/n closure. Two Japanese leads, 12 resumes, pitch edit partial mix and timing edit full lead checked. Listening pending. No public SDK or schema change.

[Fast nasal releases](../examples/sdk/offline-singing/nasal-flow.md) in offline-singing/0.2 (develop c3cddc04f) smooth the 10 ms release switch. Two Japanese leads, 16 resumes, pitch edit partial mix and timing edit full lead checked. Listening pending. No public SDK or schema change.

[Short nasals](../examples/sdk/offline-singing/short-nasal.md) in offline-singing/0.2 (develop a599da480) retain target cents with +nasal-curve/2. Regenerate old checkpoints. Two Japanese leads, four resumes and partial mix checked. Listening pending. No public SDK or schema change.

[Nasal pitch](../examples/sdk/offline-singing/nasal-curve.md) in offline-singing/0.2 (develop 769537940) follows authored cents for contiguous pre-note m/n. Two Japanese renders, four resumes and partial mix checked. Listening pending. No public SDK or schema change.

[Tap pitch curves](../examples/sdk/offline-singing/tap-curve.md) in offline-singing/0.2 (develop 993457141) interpolate pre-note taps with an optional eight-byte state extension. Two profiles, Japanese taps, linear and step curves, four resumes and partial mix verified. Listening, other languages and real time remain open. No public SDK or schema change.

[Short voiced taps](../examples/sdk/offline-singing/short-tap.md) in offline-singing/0.2 (develop 7467cd383) adjust pitch carry over 6–12 ms. Two profiles, Japanese taps, a tempo change, four resumes and partial mix verified. Listening, other languages and real time remain open. No public SDK or schema change.

[High rounded bends](../examples/sdk/offline-singing/high-round.md) in offline-singing/0.2 (develop cf8655558) blend parallel low resonances. Two profiles, Spanish to French at MIDI 84, 31 local pitch windows, resumes and partial mixes verified. Listening, language accuracy and real time remain open. No public SDK or schema change.

[Rounded vowel bends](../examples/sdk/offline-singing/rounded-bend.md) in offline-singing/0.2 (develop 4b4c1f3c3) adapt the support resonance to the lower second formant. Two profiles, Spanish to French, five pitch windows, H3, resumes and partial mixes verified. Some higher notes still dip. Listening, language accuracy and real time remain open. No public SDK or schema change.

[Vowel harmonics](../examples/sdk/offline-singing/harmonic-blend.md) in offline-singing/0.2 (develop 52a8275a7) blend upper support with both vocal tracts. Two profiles, 21 harmonic windows, reverse probe, checkpoint and partial mixes verified. Listening, language accuracy and real time remain open. No public SDK or schema change.

[Distinct high vowels](../examples/sdk/offline-singing/native-curve.md) in offline-singing/0.2 (develop 39c198211) retain low resonance for eligible close vowels on continuous authored curves. Five-language fixture, two unmapped profiles, seven pitch windows, resumes and partial mixes verified. Pronunciation accuracy, listening and real time remain open. No public SDK or schema change.

[Singer switch and reattack](../examples/sdk/offline-singing/mixed-curve.md) in offline-singing/0.2 (develop bad298b89) retain resonance under a marked cross-unit reattack at matching authored pitch. Five-language fixture, explicit compact IPA approximations, restored mix, resumes and partial edit verified. Pronunciation accuracy, listening and real time remain open. No public SDK or schema change.

[Authored pitch connections](../examples/sdk/offline-singing/curve-join.md) in offline-singing/0.2 (develop d0290666f) optionally preserve close-vowel resonance at matching absolute pitch endpoints. Two profiles, Japanese mi, tempo change, linear bends, step endpoint checks, restart and partial mixes verified. Listening, other languages and real time remain open. No public SDK or schema change.

[Short vowel chains](../examples/sdk/offline-singing/vowel-chain.md) in offline-singing/0.2 (develop 5c2d7eff5) use 18-byte +close-join/2 state and at least 100 ms lookahead. Two profiles, Japanese mi, tempo change, vibrato, restart and partial mixes verified. Listening, other languages and real time remain open. No public SDK or schema change.

[Short passing notes](../examples/sdk/offline-singing/short-vibrato.md) in offline-singing/0.2 (develop 5393a3dcc) extend --close-join to 50 ms per side with cache invalidation. Japanese mi, two profiles, vibrato, tempo change, restart and partial mixes verified. Listening, other languages and real time remain open. No public SDK or schema change.

[Connected high notes](../examples/sdk/offline-singing/close-join.md) in offline-singing/0.2 (develop 604ea3ae0) carry a pitch-following resonator in an optional 17-byte checkpoint extension. Two profiles, one Japanese vowel, tempo change, two glides, restart and partial mix verified. Listening, other languages and real time remain open. No public SDK or schema change.

[High close vowels](../examples/sdk/offline-singing/close-support.md) in offline-singing/0.2 (develop 5f5c8b615) use an optional pitch-following resonance. Two profiles, Japanese i and ɯ, 56 isolated pitch cases and exact incremental mix verified. Listening, other languages and real time remain open. No public SDK or schema change.

[Syllable levels](../examples/sdk/offline-singing/syllable-balance.md) in offline-singing/0.2 (develop 50b66c48e) add 200 ms of lookahead for an optional same-note breath correction. Two Japanese voices, 54 pitch/position probes and exact incremental mix verified. Listening, multilingual coverage and real time remain open. No public SDK or schema change.

[Air levels](../examples/sdk/offline-singing/jet-balance.md) in offline-singing/0.2 (develop 2ca240b5e) covers bounded gain on h, ç and ɸ at twelve timeline positions. Verified vowel identity, resumes and a partial mix. Lower-part repeat differences increased. Listening remains open. No public API or schema change.

[Repeated words](../examples/sdk/offline-singing/phrase-air.md) in offline-singing/0.2 (develop a3cc0b9a8) varies h, ç and ɸ turbulence by voice and timeline. Verified two profiles, rest response, resumes and a partial mix. Listening remains open. No SDK API or schema change.

[Short vowel endings](../examples/sdk/offline-singing/gradual-release.md) in offline-singing/0.2 (develop cc22f7a7c) covers duration-dependent closure and aspiration. Verified six vowels, two profiles, seven gap lengths, checkpoint resumes and partial pitch editing. Listening remains open. No API or schema change.

[Breath before rests](../examples/sdk/offline-singing/breath-release.md) in offline-singing/0.2 (develop 48a680eb2) covers phrase-final o before two gaps. Silence, subsequent onsets, suffix resumes and pitch-edit mix verified. Event timing changes require full rendering of the affected voice. Listening remains open. No API or schema change.

[Glide level correction](../examples/sdk/offline-singing/carry-balance.md) in offline-singing/0.2 (develop 97274a6f3) covers bounded gain on marked high glides. Exact PCM outside transitions, suffix resumes and partial mix verified. Two direct probes rose under 0.0034 dB. Listening remains open. No API or schema change.

[Blinded vowel trials](../examples/sdk/offline-singing/blind-vowels.md) in offline-singing/0.2 (develop d89031326) covers six vowels, two high pitches, two profiles and three settings. Verified stimulus identity and rendering continuity. No listening scores, public API or schema change.

[High sustained vowels](../examples/sdk/offline-singing/carry-resonance.md) in offline-singing/0.2 (develop 593ec3a83) adjusts first resonance on marked carries. Verified ɯ and u in three profiles, resumes and a partial edit. Listening remains open. No public SDK or schema change.

[Explicit long vowels](../examples/sdk/offline-singing/long-vowel.md) in offline-singing/0.2 (develop 165fe9c94) connects selected event pairs across lyric units in the example engine. Verified ɯ and substitute u, checkpoint resumes and an edited descent. Listening remains open. No public API or schema change.

[Wind song](../examples/sdk/offline-singing/wind-song.md) in offline-singing/0.2 (develop 318d8d3a7) exercises ipa-choice/5 on a Japanese and French duet, nine explicit substitutions, singer changes and partial edits. Listening and automatic pronunciation remain open. No public API or schema change.

[Palatal airflow](../examples/sdk/offline-singing/palatal-flow.md) in offline-singing/0.2 (develop 25155ea73) covers 12 host cases and 108 direct renderer probes with timed ç, pitch variation and alternate noise seeds. Listening and cross-language testing remain open. No public API or schema change.

[Palatal opening](../examples/sdk/offline-singing/opening.md) in offline-singing/0.2 (develop c34eac5f4) compares two singers and six timed ç syllables each, vowel resumes and partial pitch editing. Two dips worsened. Listening remains open. No public API or schema change.

[Timed IPA ç](../examples/sdk/offline-singing/palatal-h.md) in offline-singing/0.2 (develop 6a63b3f42) covers two example singers, explicit h mapping, checkpoint resumes and a partial duet edit. Listening and general multilingual coverage remain open. No public SDK or schema change.

[Blue sky duet](../examples/sdk/offline-singing/blue-sky.md) in offline-singing/0.2 (develop 8ea726b9d) combines experimental timing and articulation in 18 notes per voice. Checked three tempos, a pitch curve crossing a tempo change, rests, releases, vibrato, resumes and partial mix. Listening untested. No public SDK or schema change.

[Stop release](../examples/sdk/offline-singing/release-bridge.md) in offline-singing/0.2 (develop 440d0f24b) reduces interior dips in p and t releases. Two singers, ten releases, burst contrast, unchanged vowels, short and gapped controls, exact resumes and partial mix verified. Listening untested. No public SDK or schema change.

[Vowel onset level](../examples/sdk/offline-singing/air-level.md) in offline-singing/0.2 (develop 808dce06c) attenuates early vowel energy in proportion to shortened air. Two singers, four k boundaries, unchanged s syllable, duration controls, exact resumes and partial mix verified. Listening untested. No public SDK or schema change.

[Rapid vowel voicing](../examples/sdk/offline-singing/quick-voicing.md) in offline-singing/0.2 (develop 433b7e6f4) shortens residual air in the experimental renderer. Two singers, six k/s boundaries, duration controls, exact resumes and partial mix verified. Listening and intelligibility remain untested. No public SDK or schema change.

[Short vowel spectra](../examples/sdk/offline-singing/vowel-core.md) in offline-singing/0.2 (develop 6b51fd70f) adds experimental timing for brief nuclei. Checked synthetic harmonic references, two singers, five pitches, four lengths, curve and gap guards, exact resumes and partial mix. Human intelligibility remains untested. No public SDK or schema change.

[Brief vowel overlap](../examples/sdk/offline-singing/brief-overlap.md) in offline-singing/0.2 (develop dab113b18) adjusts experimental overlap using duration and available voiced cycles. Two singers, connected and isolated entries, five pitches, one-frame edits, checkpoint and partial pitch mix checks passed. One local reversal increase remains. No public SDK or schema change.

[Vowel overlap levels](../examples/sdk/offline-singing/vowel-level.md) in offline-singing/0.2 (develop c267cfc40) adds experimental bounded attenuation within an uncurved overlap. Two singers, five pitches, two durations, one-frame edits, checkpoint and partial mix checks passed. No public SDK or schema change.

[Mixed vowels at compact scale](../examples/sdk/offline-singing/compact-wide.md) in offline-singing/0.2 (develop 81bf77d7f) adds the optional compact-wide experimental inventory. Both voices of mixed.ostf render without mapping. Three transitions, lower-only switch, resumes and partial mix verified. No public SDK or schema change.

[Unrounded IPA ɯ](../examples/sdk/offline-singing/unrounded-ku.md) in offline-singing/0.2 (develop 823f6e735) adds an optional compact-unrounded experimental inventory. Strict refusal, explicit Japanese approximation, five-language fixture, exact singer round trip, resumes and partial mix checked. No public SDK or schema change.

[Nasal to voiced stop](../examples/sdk/offline-singing/mora-stop.md) in offline-singing/0.2 (develop e7915a1dc) carries pitch and damping through the ɴ → ɡ boundary with optional +mora-stop/1 checkpoints. Two profiles, curve guards, exact resumes and partial mix checked. No public SDK or schema change.

[Medial nasal release](../examples/sdk/offline-singing/mora-release.md) in offline-singing/0.2 (develop c96d5b67f) balances ɴ before wider vowel openings in the experimental renderer. Two profiles, five vowel probes each, exact resumes and partial mix checked. No public SDK or schema change.

[Timed IPA ɴ](../examples/sdk/offline-singing/mora-nasal.md) in offline-singing/0.2 (develop 5b53e0e90) supports explicit nasal gates in the experimental renderer. Two-voice timing, rejection, resumes and partial mix verified. No automatic transcription, public SDK or schema change.

[Glide level](../examples/sdk/offline-singing/glide-balance.md) in offline-singing/0.2 (develop 0695c8881) blends semivowels with adjacent vowels. check_glide_balance.py verified six transitions, harmonic contrast, short and gapped controls, two profiles, resumes, harmony and partial mix. Some level fluctuation remains. Listening, general language support and real time are open. No public SDK or schema change.

[Semivowels](../examples/sdk/offline-singing/semivowels.md) in offline-singing/0.2 (develop 93377c2ab) independently enable timed j and w. check_semivowels.py verified harmonic contrast, vowel pitch, short timing, two profiles, resumes, harmony and partial mix. Level fluctuations remain. Listening, general language support and real time are open. No public SDK or schema change.

[Bilabial stops](../examples/sdk/offline-singing/lip-stops.md) in offline-singing/0.2 (develop 34571c0cf) independently enable timed p and b. check_lip_stops.py verified closure and release, short timing, two profiles, IPA substitution, resumes, harmony and partial mix. Listening, intelligibility, general language support and real time remain open. No public SDK or schema change.

[Voiced velar ɡ](../examples/sdk/offline-singing/velar-g.md) in offline-singing/0.2 (develop edfa4db72) supports timed U+0261 with a vowel-dependent release. check_velar_g.py verified closure, release spectrum, short timing, two profiles, resumes, harmony and partial mix. Listening, intelligibility, general language support and real time remain open. No public SDK or schema change.

[Voiced stop d](../examples/sdk/offline-singing/alveolar-d.md) in offline-singing/0.2 (develop 60e4068b2) retains periodic closure energy and releases within the authored gate. check_alveolar_d.py verified diagnostics, closure and release, short timing, two profiles, resumes, harmony and partial mix. Listening, intelligibility, general language support and real time remain open. No public SDK or schema change.

[Short vowel transitions](../examples/sdk/offline-singing/short-vowels.md) in offline-singing/0.2 (develop f8e2e785f) interpolate swept and parallel resonance states. check_short_vowels.py verified one-frame edits on both sides, endpoints, silent gap, resume, unchanged harmony and partial mix. Listening, intelligibility, general language support and real time remain open. No public SDK or schema change.

[Vowel resonance](../examples/sdk/offline-singing/vowel-blend.md) in offline-singing/0.2 (develop 06df5d51f) compensates shared excitation energy when blending adjacent vowels. check_vowel_blend.py verified two native vowel transitions, pitch, four resumes, unchanged harmony and partial mix. Listening, lexical tone, general language support and real time remain open. No public SDK or schema change.

[Re-entry pitch](../examples/sdk/offline-singing/reentry-slide.md) in offline-singing/0.2 (develop a9d578381) spans 48 ms at marked vowel boundaries. check_reentry_slide.py verified rising and falling PCM pitch, authored curve guards, exact resumes, unchanged harmony and partial mix. Listening, lexical tone, general language support and real time remain open. No public SDK or schema change.

[Mixed-language re-entry](../examples/sdk/offline-singing/mixed-entries.md) in offline-singing/0.2 (develop 1064590ef) uses explicit IPA substitutions and existing re-entry controls for distinct lyrics. check_mixed_entries.py verified five language tags, four substitutions, tempo, pitch, harmony, resume and partial mix. Listening, lexical tone, general language support and real time remain open. No public SDK or schema change.

[Repeated vowel attacks](../examples/sdk/offline-singing/breath-variation.md) in offline-singing/0.2 (develop 0cfac96f6) vary aspiration by voice and phoneme event ID. check_breath_variation.py verified repeated attacks, pitch, dry entries, two resumes, unchanged harmony and partial mix. Listening, general language support and real time remain open. No public SDK or schema change.

[Independent friction](../examples/sdk/offline-singing/friction-clock.md) in offline-singing/0.2 (develop 0d83c8350) anchors s and z noise to voice and frame. check_friction_clock.py verified one-frame changes, vowel noise, spectrum, resumes, unchanged harmony and partial mix. Listening, general language support and real time remain open. No public SDK or schema change.

[Voiced consonant transitions](../examples/sdk/offline-singing/voiced-smooth.md) in offline-singing/0.2 (develop ff4eac022) scale nasal and z slides and pre-z attenuation by duration. check_voiced_smooth.py verified pulse phase, pre-z level, vowel pitch, three resumes, unchanged harmony and partial mix. Listening, general language support and real time remain open. No public SDK or schema change.

[Tap duration](../examples/sdk/offline-singing/tap-smooth.md) in offline-singing/0.2 (develop c1891730f) scales vowel resonance and incoming pitch by duration. check_tap_smooth.py verified one-frame changes around 36/46 ms, six ramp boundaries, exact resumes, unchanged harmony and partial mix. Listening, general language support and real time remain open. No public SDK or schema change.

[Vowel before ɾ](../examples/sdk/offline-singing/tap-carry.md) in offline-singing/0.2 (develop 97108c0b4) carries the singer’s vowel into a long voiced tap. check_tap_carry.py verified a sustained vowel control, rising pitch, compact short gate, exact resumes, unchanged harmony and partial mix. Listening, general language support and real time remain open. No public SDK or schema change.

[Timed IPA ɾ](../examples/sdk/offline-singing/tap-r.md) in offline-singing/0.2 (develop cdc54d055) models a voiced tap with up to 22 ms of contact. check_tap_r.py verified strict diagnostics, two profiles, a short gate, pitch approach, exact resumes, harmony and partial mix. No public SDK or schema change. Listening, general language coverage and real time remain open.

[Phrase dynamics across rests](../examples/sdk/offline-singing/rest-dynamics.md) in offline-singing/0.2 (develop 1a472f6c7) preserve a weighted breath envelope within a lyric phrase. check_rest_dynamics.py verified 0/25/125/250 ms rests, different phrase control, exact silence, repeated-gap resumes, lower PCM and partial mix. Listening, general language coverage, real time and external engines remain open. No public SDK or schema change.

[Vowel entry after rests](../examples/sdk/offline-singing/rest-entry.md) in offline-singing/0.2 (develop 221f99001) blends aspiration over 20–100 ms rests and 50–125 ms vowels. check_rest_entry.py covered adjacent samples, five IPA vowels across two profiles, silence, exact resumes, harmony and incremental mix. Listening, general language coverage, external engines and real time remain open. No public SDK or schema change.

[Short-rest release](../examples/sdk/offline-singing/short-rest.md) in offline-singing/0.2 (develop 2609758b6) adjusts voiced release before supported IPA with 510 ms lookahead. check_short_rest.py verified 0/25/125/250 ms gaps, silence, unchanged suffix, resumes, full lead invalidation on timing edits and exact incremental mix after pitch edits. A 50 ms post-gap attack discontinuity remains. Listening, external engines and real time remain open. No public SDK or schema change.

[Held vowel dynamics](../examples/sdk/offline-singing/phrase-join.md) in offline-singing/0.2 (develop 3295b5acc) apply a shared swell and release with 1.5 s lookahead. check_phrase_join.py verified split and single PCM with vibrato, two profiles, 200 ms final notes, resumes, harmony and partial mix. The option also limits long single-note swell shoulders to 750 ms. Listening, external engines and real time remain open. No public SDK or schema change.

[Continuous vibrato](../examples/sdk/offline-singing/vibrato-join.md) in offline-singing/0.2 (develop 1da3c093a) carries phase and level followers across uncurved notes in one lyric unit. check_vibrato_join.py verified two profiles, the 600 ms threshold, single versus split PCM with matching first vowel ID and no phrase dynamics, resumes, reattack and curve guards, harmony and partial mix. Listening, external engines and real time remain open. No public SDK or schema change.

[Held high vowels](../examples/sdk/offline-singing/high-join.md) in offline-singing/0.2 (develop dd3f968ed) carry low resonance across eligible notes within one lyric unit. check_high_join.py verified single versus split PCM without vibrato, rising and falling joins, reattack and curve controls, resumes and incremental mix on both profiles. Continuous vibrato, listening, external engines and real time remain open. No public SDK or schema change.

[High-register vowel support](../examples/sdk/offline-singing/high-vowels.md) in offline-singing/0.2 (develop 2c838d3f0) mixes a glottal-driven low resonance between widely spaced formants. check_high_vowels.py measured harmonic levels on two synthetic profiles and verified low notes, four unchanged isolated vowels at MIDI 79, exact harmony, resumed PCM and incremental mix. Intelligibility, listening, external engines and real time remain unverified. No public SDK or schema change.

[Vibrato level correction](../examples/sdk/offline-singing/vibrato-level.md) in offline-singing/0.2 (develop 3cba2bc58) reduces excess sustained-vowel level modulation before phrase dynamics. check_vibrato_level.py compared two synthetic profiles and four notes. Fitted pitch differences stayed below 0.21 cents with identical attacks, curve-protected PCM, harmony and checkpoints. Incremental mix matched a fresh render. Listening, external engines and real time remain unverified. No public SDK or schema change.

[Voiced z level transitions](../examples/sdk/offline-singing/z-blend.md) in offline-singing/0.2 (develop a6a94798d) soften voiced gain independently of friction. check_z_blend.py verified reduced adjacent RMS differences at both boundaries with 5 and 1 ms strides, unchanged central PCM, harmony, vowel, resumes and incremental mix. No perceptual, external engine or real-time claims. No public SDK or schema change.

[Pre-note IPA z glide](../examples/sdk/offline-singing/z-slide.md) in offline-singing/0.2 (develop 31f8932b1) uses the preceding vowel pitch for up to 90 ms. check_z_slide.py measured both directions and verified exact resumed audio, unchanged harmony, incremental mix and authored curve protection. Perceptual quality, external engines and real time remain unverified. No public SDK or schema change.

[Timed IPA z](../examples/sdk/offline-singing/fricative-z.md) in offline-singing/0.2 (develop 4da852fc4) combines friction and voicing. check_fricative_z.py verified a 200-frame gate, 349.23 Hz energy, unsupported diagnostic, exact vowel resumes, partial mix and unchanged lower PCM. No listening, real-time or external engine claims. No SDK API or schema change.

[Timed IPA ɕ](../examples/sdk/offline-singing/fricative-sh.md) in the offline-singing/0.2 example (develop 99f181f90) adds sustained friction. check_fricative_sh.py verified contrast with s and t͡ɕ, diagnostic, resumes and exact partial mix. Two singers retained ɕ/s and timing on a five-language fixture with explicit approximations. Listening, free text and real time remain open. No SDK API or schema change.

[Timed IPA t͡ɕ](../examples/sdk/offline-singing/affricate-tch.md) in the offline-singing/0.2 example (develop 242dba087) uses a palatal release. check_affricate_tch.py verified contrast with t͡s, compact short gates, diagnostic and checkpoint behavior, exact partial mix and unchanged five-language fixture PCM. Listening, kana inference and real time remain open. No SDK API or schema change.

[Timed IPA t͡s](../examples/sdk/offline-singing/affricate-ts.md) in the offline-singing/0.2 example (develop a7e968123) treats the affricate as one event. check_affricate_ts.py verified closure and friction, strict diagnostics, compact mapping, vowel resume and exact partial mix. Listening, kana conversion and real time remain open. No SDK API or schema change.

[Timed IPA t](../examples/sdk/offline-singing/alveolar-t.md) in the offline-singing/0.2 example (develop 5e3f37876) shares stop timing logic with k. check_alveolar_t.py verified distinct burst spectra, short gates, strict diagnostics, vowel resumes and exact partial mix. Listening, affricates and real time remain open. No SDK API or schema change.

[Explicit IPA kʲ](../examples/sdk/offline-singing/palatal-k.md) in the offline-singing/0.2 example (develop dfe74d9ee) carries the palatal release into a resumed vowel. check_palatal_k.py verified diagnostics, ordinary k identity, two singer profiles, early harmonics and exact incremental mix. Listening, kana inference and real time remain open. No SDK API or schema change.

[Timed IPA k](../examples/sdk/offline-singing/velar-k.md) in the offline-singing/0.2 example (develop fc5459441) adds closure, burst and breath release. check_velar_k.py verified strict diagnostics, short compact gates, vowel resumes and incremental mix equality. Listening, palatalization and real time remain open. No SDK API or schema change.

[Parallel nasal closure](../examples/sdk/offline-singing/nasal-closure.md) in the offline-singing/0.2 example (develop d1ff2de71) blends into fixed nasal resonances over up to 24 ms. check_nasal_closure.py verified ten vowel probes and exact two-voice partial rendering after a shared lyric edit. Listening and real time remain open. No SDK API or schema change.

[Parallel nasal release](../examples/sdk/offline-singing/nasal-blend.md) in the offline-singing/0.2 example (develop 7d29918bd) uses two fixed resonator banks for up to 24 ms. check_nasal_blend.py verified source phase, ten vowel level probes, lower PCM and exact incremental mix. PCM period excursions decreased in two measured joins. Listening and real time remain open. No SDK API or schema change.

[Pre-note nasal pitch](../examples/sdk/offline-singing/nasal-slide.md) in the offline-singing/0.2 example (develop a39f9a737) carries pitch into m/n. check_nasal_slide.py verified 90 ms contours, timing, curves, resumes and incremental mix. Both controls and slides exhibit elevated period-based estimates at 110 ms. Transition accuracy and listening remain open. No SDK API or schema change.

[Pitch between distinct vowels](../examples/sdk/offline-singing/syllable-slide.md) in the offline-singing/0.2 example (develop a6d56d528) uses at most 72 ms of anticipation. check_syllable_slide.py verified rising and falling PCM pitch, curve protection, unchanged lower voice and exact incremental mix. Listening and real time remain unverified. No SDK API or schema change.

[Repeated vowel articulation](../examples/sdk/offline-singing/reattack.md) in the offline-singing/0.2 example (develop 8b6de7024) uses per-voice event IDs and glottal-repeat-state-le/1. check_reattack.py verified bounded PCM change, preserved held lyric, restart and incremental mix equality. Listening and real time remain unverified. No SDK API or schema change.

[Vowel entry](../examples/sdk/offline-singing/vowel-entry.md) in the offline-singing/0.2 example (develop 75dc52e05) uses glottal-entry-state-le/1 for bare vowels. check_vowel_entry.py verified 125 ms and 25 ms gaps, consonant bypass, origin, two resumes and exact incremental mix. Listening and real time remain unverified. No SDK API or schema change.

[Soft endings](../examples/sdk/offline-singing/soft-ending.md) in the offline-singing/0.2 example (develop 6570711e5) change closure duration and aspiration on final vowels. check_soft_ending.py verified six level and pitch windows, three vowel spectra, 75 ms bypass and incremental mix equality. Listening and real time remain unverified. No SDK API or schema change.

[Phrase dynamics](../examples/sdk/offline-singing/dynamics.md) in the offline-singing/0.2 example (develop a66e3a3f3) adds glottal-phrase-state-le/1 and 260 ms lookahead. check_dynamics.py verified five pitch and level windows, gap reset, unchanged lower PCM, origin invariance and exact incremental mix. Listening and real time remain unverified. No SDK API or schema change.

[Timed IPA ɸ](../examples/sdk/offline-singing/bilabial.md) in the offline-singing/0.2 example (develop 43add5755) uses lip friction with an airflow transition. check_bilabial.py verified strict diagnostics, explicit compact ɯ → u approximation, legacy h, vowel resumes and exact incremental mix. No automatic pronunciation, listening validation, SDK API or schema change.

[Timed IPA h](../examples/sdk/offline-singing/aspirate.md) in the offline-singing/0.2 example (develop ebed26b10) adds glottal-air-state-le/1 for up to 18 ms of airflow into the vowel. check_aspirate.py verified strict diagnostics, compact and extended timing, two exact checkpoint resumes and incremental mix equality. No automatic allophones, listening validation, SDK API or schema change.

[Delayed vibrato](../examples/sdk/offline-singing/vibrato.md) in the offline-singing/0.2 example (develop 1ad1c651f) preserves authored curves and requires 600 ms of vowel/note overlap. check_vibrato.py verified delayed PCM motion, origin independence, lower reuse and exact incremental mix. Listening, external engines, multilingual generalization and real time remain unverified. SDK API and score schema unchanged.

[Voiced n and m](../examples/sdk/offline-singing/nasal-n.md) adds optional timed IPA n and independent m/n inventory switches in the experimental Python engine. Windows checks covered spectral contrast at fixed pitch, timing, prior m-only audio, incremental restoration and lower reuse. No score schema or transport change.

[Voiced m](../examples/sdk/offline-singing/nasal.md) optionally adds timed IPA m to the Python glottal engine inventory. Two singer profiles, strict refusal on the original inventory, nasal pitch, rest reset and resume points were checked on Windows. No automatic text conversion, score schema or transport change.

[Sibilant onset](../examples/sdk/offline-singing/sibilant.md) adds optional s friction bands and vowel airflow to the glottal example engine. Windows checks covered spectral distribution, two onset lengths, rest reset and exact resumed PCM. No schema, IPA inventory or transport change.

[Legato](../examples/sdk/offline-singing/legato.md) optionally eases a repeated vowel across adjacent note gates in the Python glottal engine. Windows tests verified ascending and descending joins, protection of multi-point pitch curves and exact checkpoint recovery. Listening evaluation pending. No schema or transport change.

[Glottal excitation](../examples/sdk/offline-singing/glottal.md) is opt-in in the Python example engine. A distinct engine identity and opaque state support aspiration, smoothed dynamics and phrase-end release. Windows tests verified note targets, unchanged baseline WAV and exact partial PCM/state restoration. No score schema or engine transport change.

[Vowel level dips](../examples/sdk/offline-singing/vowel-gaps.md#levels) adds optional --level-dips to the offline-vowel-gaps/1 reader. Windows tests covered 5–40 ms block runs, quiet references, DC offset, note joins and exact gap precedence. Default output, engine protocol and score schema unchanged.

[Vowel gaps](../examples/sdk/offline-singing/vowel-gaps.md) reports exact zero runs of at least 96 frames on supported 48 kHz vowel spans. Windows checks covered note joins, exclusions and withholding overlapping pitch estimates. The experimental reader changes neither the score schema nor the engine protocol.

[Pitch uncertainty](../examples/sdk/offline-singing/compare-pitch.md#confidence) adds optional reasons to uncertain results in offline-pitch-comparison/1. Windows checks covered DC offset, shorter periods, tied minima and unsupported vowels. Six previous engine comparisons reproduced. No score schema or engine transport change.

[Two-engine pitch comparison](../examples/sdk/offline-singing/compare-pitch.md) reads trusted offline-singing/0.2 stems by voice ID and absolute frame. Windows checks verified six 250–500 Hz target-relative estimates, distinct origins, latency compensation, silence and lower reuse. No schema or engine transport change.

[Pitch plan](../examples/sdk/offline-singing/pitch-plan.md) adds optional offline-pitch-plan/1 per voice to the Python example host inspection and render reports. Windows checks measured a rising and falling vowel at six positions and verified exact mix equality after curve edits. No engine transport or schema change.

[Multi-note vowel reselection](../examples/sdk/offline-singing/melisma.md#reselect) supports explicit ipa-choice/3 noteIds and symbolIndices in offline-selection/1. Windows tests measured three pitches and verified stale choice refusal, lower reuse and exact mix equality. No schema or engine transport change.

[Unavailable alternatives](../examples/sdk/offline-singing/preflight.md#timing-recovery) add noAlternativeReason and, for retimed groups, the full timingChange to preflight and selection recovery. Windows tests covered partial split failure, merged pre-roll, a tempo crossing and explicit retry. No score schema or engine protocol change.

[Offline selection recovery](../examples/sdk/offline-singing/selection.md#recovery) adds optional offline-selection-recovery/1 data to conflicting selection errors. Windows tests verified a two-engine retry without another preflight, changed tempo, resolved units and duplicate rejection. Unselected means absent from the file. No score schema or engine protocol change.

[Rerouted selections](../examples/sdk/offline-singing/selection.md) report all conflicting saved rows in a structurally valid offline-selection/1 batch. A second inspection finds newly unsupported units. Windows Python and Node.js probes verified unchanged lead reuse, 256-frame latency compensation, unequal tails and exact restoration. No schema change.

[Explicit selections](../examples/sdk/offline-singing/selection.md) in the Python offline-singing/0.2 example bind offline-selection/1 rows to fresh voice requests and offered IPA sequences. Windows tests covered held vowels, stale input refusal and partial/full PCM equality. Engine identity relies on declared capabilities. No public SDK or score schema change.

[Offline preflight](../examples/sdk/offline-singing/preflight.md) aggregates unresolved phonemes after mapping across valid offline-singing/0.2 routes. Strict CLI failures return offline-preflight/1 JSON and status 2 before any render. Same-language suggestions remain advisory. Malformed input and other capability errors are not aggregated. No public SDK, score or engine protocol change.

[Voice-specific IPA files](../examples/sdk/offline-singing/voice-choices.md) bind independent ipa-choice/5 policies to voice IDs and report missing IPA for every candidate in the experimental offline-singing/0.2 host. A five-tag synthetic duet verified singer switching, isolated preference edits and agreement with shared policy inspection. No public SDK, score or engine protocol change.

[Ranked IPA](../examples/sdk/offline-singing/ranked.md) in experimental ipa-choice/5 selects the first complete authored same-language candidate supported by a singer before trying explicit approximation on the primary. Two synthetic singers, an incremental vowel edit and restoration passed on a Japanese example. Held-note selection was inspected. No public SDK, score or engine protocol change.

[Post-s vowel onset](../examples/sdk/offline-singing/onset.md) adds optional --soft-onset to the experimental Python example engine. The profile saves the leading s duration in an opaque checkpoint. Three s lengths, a short vowel, a gap and a causal resume were tested. No public SDK, score or host protocol change. Perceived quality remains unverified.

[Leading s transition](../examples/sdk/offline-singing/join.md) adds optional --soft-s to the experimental Python formant engine. A bounded release before the next lyric preserved timed gates and matched fresh rendering after edits. Only the example engine changed. No new score, SDK API or process requirement. Perceptual quality is untested.

[Pitch after note-off](../examples/sdk/offline-singing/coda.md) adds optional hold-last-frame/1 negotiation to the experimental offline-singing/0.2 process examples. Two independent engines retained the final in-gate pitch for a crossing phoneme. The downstream s was separately timed and diagnosed on the limited engine. No score or public SDK declaration change. General pronunciation quality remains untested.

[Per-voice endings](../examples/sdk/offline-singing/voice-ends.md) in the experimental offline-singing/0.2 host use optional --voice-ends and offline-mix/2 to preserve individual tails. Five synthetic voices matched the sample reference and a fresh mix. A later note with a shorter release did not truncate the lower voice. Six to eight voices remain untested. No public SDK, score or engine wire change.

[Fixed WAV origin](../examples/sdk/offline-singing/origin.md) adds --start-frame and planned body and stem lengths to the experimental offline-singing/0.2 host. An earlier fourth consonant and three retained voices matched full rendering. The separate per-voice ending example covers five voices. No public SDK, score or wire change.

[Three voices](../examples/sdk/offline-singing/trio.md) in the offline-singing/0.2 example host match prior verified stems by voice ID. Added, removed and reordered voices, a lower engine switch and a middle partial edit passed with synthetic engines. The separate start-frame example covers four voices. No public SDK or wire change.

[Aligned voice mix](../examples/sdk/offline-singing/held-duet.md) adds optional --mix to the offline-singing/0.2 example host. The offline-mix/1 sidecar records common placement and individual tail lengths. Two independent synthetic engines matched the full signed PCM reference and incremental edit. No public SDK, score or wire change. The separate trio example extends this check to three voices.

[Singer switching](../examples/sdk/offline-singing/switch.md) in experimental ipa-choice/4 selects one IPA per original event before repeating the held vowel across notes. Explicit compact mapping, unsupported diagnostics, harmony reuse and exact WAV restoration passed with two synthetic profiles. No change to the score, public SDK or engine protocol. Language quality remains untested.

[Held vowels](../examples/sdk/offline-singing/sustain.md) in the experimental offline-singing/0.2 host project a selected unassigned IPA vowel onto consecutive notes in one alignment. Both engines matched their own split-event WAV references on two voices. The harmonic probe silenced and reported s. No public API, schema or wire change. General pronunciation and real-time operation remain unverified.

[Melisma](../examples/sdk/offline-singing/melisma.md) in ipa-choice/3 binds a selected IPA sequence to contiguous, explicitly owned note events. The Extended example sustained the vowel across two joins. Gaps and unresolved note ownership remain unsupported.

[Per-voice IPA alternatives](../examples/sdk/offline-singing/choices.md) select written, equal-length token sequences before singer mapping. Version 1 retains its original boundaries. [Explicit single-note timing](../examples/sdk/offline-singing/timing.md) in ipa-choice/2 allows unequal counts with authored tick boundaries. It rejects gaps and multi-note partitions.

[Singer switching](../examples/sdk/offline-singing/mapping.md) projects timed IPA through optional exact engine and language rules. The two synthetic profiles preserved all 12 event intervals. Existing placement diagrams remain valid. Language inference and tone synthesis are outside this experiment.

[Partial singing renders](../examples/sdk/offline-singing/range.md) reuse checked local PCM for deterministic independent phonemes. Five edits matched ten reference WAVs on Windows. [Causal engines without lookahead](../examples/sdk/offline-singing/continuous.md) can opt into checkpoint restoration. A formant example matched six full stems and their states across three edits. [Bounded lookahead](../examples/sdk/offline-singing/lookahead.md) adds opt-in vowel transitions and prefix verification. Four WAVs and states matched full renders. The original placement diagram still describes whole stems.

[Offline singing 0.2 experiment](../examples/sdk/offline-singing/negotiation.md) adds per-voice capability queries, preflight refusal, synthetic delay compensation and retained tails. Source-clock figures still apply. Placement is measured with probes only.

[Offline singing I/O draft](../examples/sdk/offline-singing/README.md) covers timed phonemes, pitch curves and placed PCM for two test engines. It leaves the earlier preview and its figures unchanged. No stable API or specification change.

[Internal Python singing preview](../examples/sdk/singing/README.md) renders a bounded constant-tempo IPA subset to PCM and writes a lyric SMF example. Timed vocal performances, full language coverage, live switching and native project conversion remain open. Existing window diagrams still describe the unchanged SDK readers.



当已授权的素材字节与 Manifest 匹配时，C、Python 和 TypeScript 的打开报告返回 verifiedExternalAssets。试听保留音频还需要检查所选渲染及解码器。

Plugin API 的原生恢复预览将观察到的渲染器与已核验的 OSTFP、选中的活动设备和保存状态的标识绑定。如果项目记录了命名空间，则观察结果必须与之匹配。宿主另行检查版本兼容性并验证实际恢复。 [原生状态恢复预检](SDK_ADOPTION.md#check-native-restore-before-loading-a-plug-in)

SDK 1.1.27 的验收复现核对 Python、JavaScript 和 Package C 的逐项状态与诊断位置。接收端匹配、原生状态应用、静态输出验证和保留 WAV 复现各有独立证据。

Portable DSP 的 C++17 频谱分析器以 1024 个样本为窗口、256 个样本为步长处理单声道连续音频。尚未验证宿主内的处理时间及多声道同步。

C++17 频谱配置记录各频点平均和最大功率，比较所选片段的频带差异。暂不自动分类或去除噪声。

Python WAV 示例通过 Windows 本地识别器将转写候选映射到源音频帧。暂不支持说话人分离、歌词提取或写入乐曲文件。

WAV 歌词候选支持语音估计或按停顿分配已有歌词。JSON 保留源帧，简易 LRC 省略词时间及结束位置。尚未验证歌唱识别及 Core 采纳。

Python PCM16 示例独立检测有声区间和电平突升。已有歌词对齐可共用结束阈值和最短活动时长。暂不分类或修复。

C++17 立体声分析器接收同步样本对，返回零延迟相关性、中侧均方根、各频点功率和相位差。尚未验证宿主处理时限及独立设备间同步。

C++17 频带表汇总单声道、中、侧或立体声的连续频点功率，独立设置上升、下降与均方根峰值保持，每 256 帧更新。

Portable DSP 2026.12.20-rc.2 增加了响度 v1 的 Python PCM16 参考示例及 32 至 512 帧的 C++ 独立计时示例。尚未验证实际 DAW 的调度。

audio-analysis 示例在四段 MusicNet 独奏中比较均方根和频谱起音检测。实验方法仅供评估。

audio-analysis 时间评估以帧为单位报告提前和滞后，区分固定配对和重新匹配，不修改编辑建议。

audio-analysis 示例将波形与频谱逐个定位的结果同原始峰值及固定偏移比较，返回源帧与依据，不自动编辑。

audio-analysis 示例逐峰记录阈值和间隔判定，分类漏检与多检，并比较两种离线方法。编辑建议不变。

audio-analysis 示例测量频谱持续增强的比例，按源帧跟踪低音量标注匹配情况。仅用于离线评估，不修改编辑建议。

audio-analysis 示例测量频谱峰值附近的波形一阶差分，跟踪过滤后丢失和找回的短音起点。仅供离线比较，不改变编辑建议。

audio-analysis 示例测量瞬态候选前后的主峰频率变化、共同谐波和音量下降，跟踪同音再发音，不修改编辑建议。

audio-analysis 示例将漏检的同音再发音追溯到源帧候选，比较音量低点定位和弱峰补检，不修改编辑建议。

audio-analysis 示例按谐波相位变化与峰值相对高度选取相同数量的候选，跟踪音量下降较小的同音再发音，不修改编辑建议。

audio-analysis 示例检查不同频率分量在同一时间段内的相位变化，并与候选数量相同的方法比较。编辑建议不变。

audio-analysis 示例比较六段此前未使用的钢琴录音，每段四次同音再发音，报告各演奏者的计数、录音平均 F1 及逐段剔除后的结果。

audio-analysis 示例测量局部电平和一阶差分，再将相位候选与正在发声的音符对照。编辑建议保持不变。

audio-analysis 示例测量固定频带中分音的增幅，并在同一录音内比较匹配与未匹配的候选。

audio-analysis 示例用相同的分析窗测量基础检测和相位新增候选中的新频谱峰。

audio-analysis 示例在候选时刻和频谱通量峰处比较短暂瞬态的对比度和增幅，保留事件位置。

audio-analysis 示例比较估计起音与固定偏移，报告重新匹配的数量和原始配对的误差。

audio-analysis 示例跟踪钢琴起音偏移后的新增、丢失及重新分配的匹配，包括同音再发音。

audio-analysis 示例使用起音前的有效值比较选择性和统一延迟，并分别统计偏晚和偏早的检测。

audio-analysis 示例按录音和区间比较钢琴、长笛、小提琴和大提琴的起音时刻，并报告固定配对的误差。

audio-analysis 示例在不同弦乐片段上跟踪提前 10 ms 前后的同音再发音和有符号时间误差。

audio-analysis 示例跟踪弦乐同音再发音，并在 20 和 50 ms 容差下比较各类被排除的峰。

audio-analysis 示例以相同的每段新增数量比较四种弦乐弱峰筛选方法。

audio-analysis 示例以三种与已有弦乐起音的最小间隔比较相同数量的弱峰。

audio-analysis 示例在其他弦乐片段上比较弱峰筛选、不添加和固定添加五个候选。

离线示例 onset-pitch-ceiling/1 对长笛及大提琴519个窗口比较4种上限。1400 Hz相比700 Hz新增66个命中，丢失1个；谐波校验又丢失1个高音命中。默认值不变。

离线示例 onset-ceiling-context/1 在643个窗口中发现104例八度冲突。前后窗口无法决定时保留低音可恢复2个命中，但丢失29个高音命中。无自动应用。

离线示例 onset-adjacent-period/1 检查6例，要求前后两窗差值均较小后保留1个修正，误降从4例减少到2例。命中427例，原为428例。

StereoAlertBlocks 将各频带警告对应到源帧。44.1/48 kHz四种分块与整段输入一致。仅离线合成测试。
离线示例 marker_mono_loss_intervals 按平均功率和最短持续时间筛选。44.1/48 kHz PCM16/24验证短尾窗，48 kHz PCM16验证功率下限。未测试实际宿主。
离线示例 audition_band_markers 核对历史与提案，按候选ID提取立体声与单声道PCM。44.1/48 kHz合成PCM16/24验证。不播放。
离线示例 propose_band_markers 生成标记候选。44.1/48 kHz合成PCM16/24验证120至60 BPM变速。无编辑。
离线示例 audition_band_ranges 一次读取WAV提取同步全频带立体声及单声道PCM。44.1/48 kHz合成PCM16/24验证复判后历史。不播放。
离线示例 refilter_band_history 复用保存的JSON，无须读文件或重做FFT。44.1/48 kHz合成PCM16/24验证与重新分析结果及历史标识一致。宿主负责失效处理。
离线示例 min_simultaneous_bands 统计不重复的帧数和连续区间。44.1/48 kHz合成PCM16/24验证频带更替及末尾单帧。
离线示例 group_intervals=True 保留各频带依据，区分连通区间组和同时检出范围。44.1/48 kHz合成PCM16/24验证链式重叠及端点相接。
离线示例 stereo_selection_bands 的 below_correlation 检出分频带负相关区间。44.1/48 kHz合成PCM16/24验证电平下限、中断及短尾。边界按测量点划分。
离线示例 correlation_floor_dbfs 标记微弱声道并保留测量值。44.1/48 kHz合成PCM16/24验证最小量化步长信号及静音。不估算置信度。
离线示例 include_correlation=True 返回含直流的零延迟频带相关性。44.1/48 kHz PCM16/24核对双脉冲六频带理论值。不估计延迟。
离线示例 include_balance=True 返回左右能量平衡与右减左的dB差。44.1/48 kHz PCM16/24核对双脉冲六频带理论值。无听感定位。
离线示例 include_channels=True 返回左右能量、RMS和dBFS。44.1/48 kHz合成PCM16/24验证一侧满幅、另一侧最小量化步长。
离线示例 include_levels=True 返回输入、中间和侧信号的RMS及dBFS。用44.1/48 kHz合成PCM16/24验证时长不含FFT补零。
离线示例 stereo_selection_bands 指定score后转换每点两端。44.1/48 kHz合成立体声PCM16/24在120至60 BPM变速时与精确分数相符。乐曲字节须一致。
离线示例 stereo_selection_bands 按1024帧分组，最多4096点。用44.1/48 kHz合成PCM16/24核对各频带能量总和。仅返回已保存的边界时刻。
离线示例 stereo_selection_bands 无需阈值即可测量选区。44.1/48 kHz合成PCM16/24验证空选区、静音和同相。
离线示例 stereo_loss_bands 设置 include_mono=True 返回各频带保留率及dB变化。44.1/48 kHz合成PCM16/24验证静音、完全抵消和半个量化步长的残留。
离线示例 stereo_loss_bands 使用1024帧矩形窗FFT。44.1/48 kHz合成PCM16/24验证直流、奈奎斯特及边界频率损失。短音存在频谱泄漏。
离线示例 rank_stereo_intervals 按侧信号累计能量排序。保存值与44.1/48 kHz合成PCM16/24核对。无听感评价。
离线示例 audition_stereo_intervals 仅读取一次WAV。44.1/48 kHz合成PCM16/24批量结果与单次一致。输出PCM上限128 MiB。
离线示例 audition_stereo_interval 限制前后余量在测量范围内。用44.1/48 kHz合成PCM16/24核对原声及单声道。无播放。
离线示例 audition_stereo_interval 核对已保存的结果和WAV。用44.1/48 kHz合成PCM16/24验证原始字节和单声道均值。无播放。
离线示例 refilter_stereo_selection 复用分窗测量值，无需读取文件。44.1/48 kHz合成PCM16/24与直接分析结果及ID一致。宿主须使过期数据失效。未测试实际宿主。
离线示例 measure_stereo_selection 无需标记即可检测单声道损失。44.1/48 kHz合成PCM16/24验证静音间隙与短尾窗。PCM24跨速度变化与标记结果一致。未测试实际宿主。
离线示例 measure_stereo_selection 无需标记即可测量立体声与单声道功率保留率。44.1/48 kHz合成PCM16/24核对原始字节，支持可选Source Tick映射。未测试实际宿主。
离线示例 audition_mono_loss 可选返回同步float32单声道回听数据。44.1/48 kHz合成PCM16/24各窗功率与保存值一致。未测试播放或实际宿主。
离线示例 audition_mono_loss 返回已核对区间的原始立体声PCM。44.1/48 kHz合成PCM16/24逐字节一致。检查整个WAV，未测试播放或实际宿主。
离线示例 mono_loss_evidence 复核精简结果中的所选区间并返回测量窗口。44.1/48 kHz合成PCM16/24与保存值一致。需验证完整快照，未测试实际宿主。
离线示例 refilter_mono_loss 通过 intervals_only 输出区间及测量依据引用。44.1/48 kHz合成PCM16/24区间与完整结果一致。48 kHz PCM16两个示例的JSON分别缩小85.3%和38.6%。未测试实际宿主。
离线示例 prepare_mono_loss_review 与 refilter_mono_loss 复用测量值和Source Tick。44.1/48 kHz合成PCM16/24结果与重新分析一致。宿主须使过期数据失效。未测试实际宿主。
离线示例 marker_mono_loss_intervals 合并功率保留率低于阈值的回听窗口。44.1/48 kHz合成PCM16/24验证源帧和Source Tick。未测试实际宿主。
离线示例 marker_stereo_metrics 和 aggregate_marker_stereo 的 include_mono 比较左右半和功率与双声道平均功率。44.1/48 kHz合成立体声PCM16/24验证。未测试实际宿主。
离线示例 aggregate_marker_stereo 一次重算比较警告区间与含余量的回听区间。已核对44.1/48 kHz合成立体声PCM16/24。未测试实际宿主。
离线示例 aggregate_marker_stereo 合并包含余量的回听区间，排除间隙和重复帧。44.1/48 kHz合成PCM16/24验证重叠，48 kHz合成PCM16验证分离区间。未测试实际宿主。
离线示例 marker_stereo_metrics 使用全部采样测量L/R和M/S均方根、含直流的相关性及Side功率比。44.1/48 kHz合成PCM16/24验证，包括静音。未测试实际宿主。
离线示例 marker_scope_points 返回最多4096个窗口峰值帧的左右同步采样对。44.1/48 kHz合成PCM16/24验证。未测试GUI或实际宿主。
离线示例 recheck_marker_waveforms 一次重算批量复核保存的波形。44.1/48 kHz合成PCM16/24验证缩小后的JSON。未测试GUI或实际宿主。
离线示例 coarsen_marker_waveform 无需重读PCM即可按整数倍合并窗口。44.1/48 kHz合成PCM16/24的极值和位置与直接计算一致。仅限可信输入。未测试GUI或实际宿主。
离线示例 marker_waveforms 返回最多4096个窗口的左右声道带符号极值及原始帧位置。已验证44.1/48 kHz合成PCM16/24。未测试GUI或实际宿主。
离线示例 audition_markers 一次复核按顺序提取两个重叠片段，验证44.1 kHz PCM24及48 kHz PCM16。拒绝重复、过期ID和超限请求。未测试实际宿主。
离线示例 audition_marker 按候选ID从同一已验证WAV快照提取PCM。44.1/48 kHz合成立体声PCM16/24逐字节一致。未测试播放或实际宿主。
离线示例 stereo-review-markers/1 分开生成和复核标记与回听范围。44.1/48 kHz合成PCM16/24验证。未应用编辑，未测试实际宿主。
离线示例 stereo-review-ticks/1 映射复核后的警告和回听范围。44.1/48 kHz的PCM16/24验证速度变化。无变速，未测试实际宿主。
离线示例 stereo-wav-review/1 在提取PCM前重算警告依据。已验证44.1/48 kHz合成立体声PCM16/24。未测试实际宿主。
离线示例 audition_pcm 在44.1/48 kHz的12组合成WAV片段中返回相同的立体声PCM字节并拒绝已更改音源。未测试播放或实际宿主。
离线示例 group_auditions 将回听余量限于已分析范围。44.1/48 kHz验证跳转边界与待分析尾部。未测试实际宿主。
离线示例 group_auditions 合并重叠警告并保留频带依据。44.1/48 kHz验证重叠与端点接触区间。未测试实际宿主。
StereoAlertReview 返回排除待分析尾部的检查区间。44.1/48 kHz四种分块与整段输入一致。仅离线合成测试。
离线示例 CorrelationAlert 支持独立触发与解除阈值。在44.1/48 kHz下比较18组设置并验证无读数时的解除。未测试实际宿主。
在44.1/48 kHz下用24组合成条件比较弱相关误报和新检测。未测试实际宿主。
44.1/48 kHz下384组合成序列测量反转前波动和连续三次符号确认时间。未测试实际宿主。
44.1/48 kHz下48组合成极性反转测试测量符号变化和稳定时间。只计音频时间。未测试实际宿主。
离线立体声相关性示例支持毫秒指定并返回取整与实际测量时长。在44.1/48 kHz下验证8组条件。未测试实际宿主。
离线示例 stereo_measurement 返回每个频带的六个FFT频点和实际汇总时长。在44.1/48 kHz下核对24个频带。未测试实际宿主。
离线立体声相关性示例支持44100和48000 Hz。使用直接DFT核对24个合成频带。44100 Hz对比输出与原版一致。未测试实际宿主。
离线示例 RollingStereoBlocks 在44.1 kHz的63组合成测试中与固定窗口一致。重置前可查询待分析范围。未测试实际宿主。
离线示例 RollingStereo 汇总1、2、3或8个窗口的功率和交叉乘积。44.1 kHz合成信号验证84次更新。未测试实际宿主。
离线示例 local_stereo 在44.1 kHz的288个合成窗口比较局部相关性与单声道保留比例。单侧静音时相关性未定义。未测试实际宿主。
离线示例 fold_down 可设置功率下限以区分静音和微弱频带。44.1 kHz的9组合成测试中汇总保留比例符合直接DFT。未测试实际宿主。
离线示例 fold_down 在44.1 kHz的14组合成测试中符合单声道理论功率。无法判定延迟方向。未测试实际宿主。
离线示例 StereoBlockTracker 的MS选项在44.1 kHz的36组合成测试中保持局部总功率，相对误差不超过1e-12。未测试实际宿主。
离线示例 StereoBlockTracker 在44.1 kHz立体声54组合成测试中与左右独立单声道分析一致。失败后可重试两个声道。未测试实际宿主。
离线示例 BlockTracker 在44.1 kHz单声道24组合成测试中与固定窗一致。重置时返回未分析尾部。未测试实际宿主。
离线示例 onset-causal-noise/1 无前瞻测试了7680个合成信号窗口。最近三窗平均确认20 dB上升和下降的中位时间分别为四窗和五窗。未测试实时宿主。
离线示例 onset-noise-smoothing/1 以前瞻2048帧测试20组合成条件。三窗平均降低稳定噪声的波动，但上升时高估中位数为7.84–8.00 dB。

离线示例 onset-local-noise/1 测试20组合成条件。局部噪声绝对误差中位数为2.52–2.60 dB。差分噪声跨阶次平均后为4.96–4.99 dB。未降噪，未测录音。

离线示例 onset-odd-capped/1 比较5120次试验。4倍阈值、18 dB上限的重音试验在同步缩放噪声时避免7个误报，固定噪声时失去全部13个新增弱谐波检出。各上限均丢失2个录音命中。

离线示例 onset-odd-normalized/1 比较5120次试验。同步缩放噪声时归一化保持检出数。固定噪声变电平时，4倍阈值下每256次判定的新增弱谐波检出由13降至0。两种方式均丢失2个录音命中。

离线示例 onset-odd-sum/1 比较1024次合成试验。4倍阈值下每个信噪比的256次判定中，求和检出105个弱谐波，三窗确认检出9个。两者合成误报均为零。求和丢失2个录音命中。

离线示例 onset-odd-repeat/1 测试1024次合成注入。在1.25倍阈值下要求两侧确认后，各信噪比每256次判定误报由57降至5，未恢复录音中的582.18 Hz候选。

离线示例 onset-odd-limits/1 测量6912次合成试验。在两种含噪条件下，功率比从4降至1.25时，每256次判定的误报均从7增至57。36个录音中心在1.25倍时恢复1个命中，丢失3个。

离线示例 onset-odd-bands/1 在108窗检查432个频带。一个奇次谐波重复出现时切换12例，丢失2个小提琴命中。要求两个时未切换。均未恢复582.18 Hz。

离线示例 onset-wide-context/1 检查仅高上限有估计的36例共72个相邻窗。至少一侧支持时切换4例，丢失1个命中。要求两侧支持时未切换，未恢复582.18 Hz。

离线示例 onset-ceiling-groups/1 在1730例中为4个高八度错误找到符合标注的低候选。在仅高上限有估计的36例中，阈值0.2恢复1个命中，丢失7个。

离线示例 onset-period-transfer/1 比较544个长笛和99个大提琴中心。范围内无可恢复例，5种双侧残差比较均丢失同一个长笛命中。另有2例低上限命中因上限结果不同被排除。

离线示例 onset-shared-drift/1 在12窗中用3种共同偏移保持中央频率比。判定均与独立搜索相同，前后两窗比较恢复1个命中，丢失3个。

离线示例 onset-period-drift/1 在全部12个相邻窗口找到两个候选。要求前后差值均较小时保留1个修正，丢失3个命中，固定周期丢失2个。

离线示例 onset-double-period/1 在两个上限结果一致的596例中找到545个双倍周期附近的极小点。增加谐波条件后在相同片段纠正1例八度错误，丢失4个命中。无自动校正。

离线示例 onset-band-validation/1 在其他片段的1087个中心保留96个高音命中。135例冲突均无法通过切换恢复命中。小提琴2659中两个搜索结果均高了一个八度。

离线示例 onset-octave-bands/1 在104例冲突上测量2184列频谱。21窗表决丢失5个高音命中，事后尝试首尾窗口在相同片段恢复1个命中且未丢失命中。

离线示例 onset-half-period/1 发现长笛两例极小值略高于700 Hz。残差与谐波检查使两组5例低八度转为命中，保留135个可判定的命中，另3例被标记但仍超差。默认值不变。

离线示例 onset-signed-offsets/1 在长笛及大提琴345个窗口中估计153个音高。151例有外侧窗口，仅检查音高变化消除2例误报，42个偏差中漏报41个。无自动应用。

离线示例 onset-boundary-validation/1 在同一组4段录音的不同区间验证571个窗口。固定条件漏报两例偏差并误标一例命中。无自动应用。

离线示例 onset-period-harmonics/1 复测12例大提琴重试。事后核对相邻标注及峰值，标记3个偏差中的2个，9个命中均未标记。无自动编辑。

离线示例 onset-period-context/1 在弦乐786个窗口中对476个无估计窗口核对相邻音高。加入峰值校验后保留12例，9例在标注±25音分以内，3例偏差超过100音分。

离线示例 onset-period-limits/1 在小提琴及大提琴原音786个窗口上比较周期阈值。以0.3重试后新增133个命中和15个八度错误。默认值不变。

离线示例 onset-search-transfer/1 在长笛、小提琴和大提琴6段录音的458个单音标注上对比峰值搜索范围。两段钢琴录音均无合格样本。标注为名义音高。

离线示例 onset-octave-boundary/1 固定从5 kHz起估计噪声。对294 Hz合成音叠加4704 Hz起的干扰，将搜索下限降至4.5 kHz后，原先暂缓的72例均在25音分以内。默认设置不变。

离线示例 onset-octave-probe/1 独立于常规音高估计，比较主峰和一半频率。所有音高变化条件均暂缓判断，包括176个短高音误选案例。

离线示例 onset-octave-context/1 复用19个合成中心窗口。核对中央频谱后，恒定音高38例中27例在25音分以内，114个音高变化条件均暂缓判断。

离线示例 onset-noise-phase/1 对1152个合成窗口改变振幅比与相位差，音高误差在25音分以内的从逐次估计的599窗增至833窗。复核标记包含17个改善和2个退步案例。

离线示例 onset-noise-joint/1 中，联合拟合使216个等振幅、同初相位的近邻双峰窗口中音高误差在25音分以内的从16增至183。

离线示例 onset-noise-multi/1 在加入两个或三个谐波的324个合成音窗口中有285个误差在25音分以内，近邻双峰216个窗口中仅16个。216个对照窗口复现此前单峰结果。

离线示例 onset-noise-peaks/1 的噪声功率绝对误差中位数从9.37降至0.16 dB。在分析副本中重新估计周期后，324个合成音窗口中误差在25音分以内的从96增至288。

离线示例 onset-noise-covariance/1 使用两组噪声种子。在648个合成音窗口中，条件相关补偿使误差在25音分以内的从477增至585。

离线示例 onset-noise-shapes/1 的324个合成音窗口中237个误差在25音分以内。相邻求和噪声组没有改善。外部设备和LLM访问仅在规划中。

离线示例 onset-noise-grid/1 的285个合成测试中，补偿白噪声影响后，音高误差在25音分以内的从108增至129。−6 dB的45个样本均未估出初始周期。

离线示例 onset-tone-controls/1 在75个合成音中复核两倍周期后，音高变化误差在25音分以内的从62个增至75个。另测极弱基音时仍有八度误差。

离线示例 onset-string-ranks/1 比较了154对窗口中的130对。变化超过50音分的7对中，3对在同一录音中排名反转，4对位于相同或相邻频格。

离线示例 onset-string-boundary/1 将越界142帧置零后保留39个共同谐波次数案例，窗口外移后保留35个。三种方式均保留相同的58个完整主峰组。

离线示例 onset-string-windows/1 使用60 Hz下限，短窗不足时选用长窗，保留32个完整主峰组并补齐45个中的27个。仅比较覆盖率。

离线示例 onset-string-harmonics/1 的77个新增候选中，45个主峰不完整，另12个无共同谐波次数。三个连续候选中有两个匹配起音，未予排除。

离线示例 onset-string-audit/1 评估了24个单声道弦乐片段。20 ms 容差下新增的61次误检中，44次位于持续音内，距最近的计分起音超过50 ms。无自动编辑。

离线示例 audio-analysis/2 每次请求最多处理 192 万帧。分块读取保留音高窗口和起音历史，新请求重置状态。

仓库示例 audio-analysis/1 将音高、起音、速度和整体响度与原始帧、依据及未分析区间关联。提供曲谱和明确位置后计算分数 Source Tick。确认后的参考层与 WAV 渲染和曲谱编辑分开处理。

portable-dsp.loudness/1 定义 44.1 和 48 kHz 单声道与立体声的选区、已处理帧、单位及缺失值。播放中可获取峰值、M、S 及最大值。整体响度和 LRA 离线计算。WAV 报告附所选 PCM 的 SHA-256。

Python 离线示例可按解码后 PCM 的摘要和分析设置复用音高窗口。缓存容量有限，仅驻留内存，不验证整个文件的身份。

Python 版 Audio Analysis 原型测量一个 PCM 窗口的峰值、均方根和主音高。WAV 音高分析与离线移调共用估计器。已安装 SDK 的 API 和文件格式保持不变。

单行高音谱表，默认为 4/4 拍，1 至 64 小节，120 BPM，480 PPQ。每个声部按 240 tick 网格最多输入 512 个 MIDI 音符（0 至 127）。创建和重新打开时启用和弦，可将同一声部中起止时间相同的 2 至 8 个不同音高组成和弦。指定下声部后，两条音轨可以使用独立的节奏。每次编辑都需提交两个声部的完整音符列表。省略已有的下声部会报错，传入空列表则将下声部改为休止符。不支持直接编辑现有 OSTFP。

在钢琴大谱表中为左右手各记录一个声部。每次都要传入双手的完整音符列表，以及需要显示在另一行谱表上的全部音符 ID。空 ID 列表可恢复默认位置。延音线连接的所有音符片段一起移动，演奏的手、音轨、音高和时间保持不变。双手均可按旋律编辑的时间网格输入和弦。仅支持重新打开与 SDK 旋律或钢琴功能输出逐字节一致的文件。返回独立文件，不渲染乐谱或直接编辑已有 OSTFP。

旋律和钢琴编辑启用附点后，可按 120 tick 输入。仅当小节内剩余音长与附点时值完全相符时才合并。附点八分音符从八分音符边界开始，附点和复附点四分及二分音符从拍头开始。休止符不加附点。重新打开时如有附点或十六分音符则沿用此模式，否则默认使用 240 tick。关闭后，符合原网格的音符恢复延音线写法，不符合的输入将被拒绝。

每条音轨所选的一拍为 480 tick。八分音符三连音以三个代替两个，十六分音符五连音以五个代替四个，每格分别为 160 或 96 tick。空格自动补休止符，和弦各音共用同一格。持续音以延音线连接，不重复发音。省略连音组列表会保留已有设置。修改时提交完整列表，空列表表示全部移除。不接受偏离新网格的音符、同轨同拍重复设置、嵌套或其他比例。

在 SDK 乐谱编辑功能生成的原始文件中整体替换调号和音名。从第 0 小节开始，按升序列出调号变化。正数表示升号数量，负数表示降号数量。只为需要指定写法的音符提供字母。八度和变化量由 MIDI 音高确定。临时记号在同一小节、谱表、八度和音名内跨声部生效。延音线连接的后续音符保留音名，不重复临时记号。以后编辑音符时，ID 和音高均未改变的音符保留原写法。传入两个空列表可恢复原始规则。

编辑旋律和钢琴谱时，从第 0 小节开始按顺序提供小节索引、分子和分母。省略 meters 时，新建使用 4/4，再编辑保留原拍号。音符的绝对 tick 不变。缩短后若有音符超出范围，操作将被拒绝。连音仅支持 3/4 或 4/4 的四分音符拍。更改拍号后请重新自动生成符杠。

替换 SDK 旋律或钢琴谱中的全部反复段。小节从零编号，不包含结束索引对应的小节。按顺序指定互不重叠的区间，共演奏两至八遍。使用两个结尾时，第一遍演奏至第一结尾，第二遍从共同部分跳到第二结尾。

使用有限演奏计划播放反复段。源音符按谱面顺序保留。连续小节共用一次 Visit。跳转会截断延音，不会重新触发跳转目标之前的起音。不支持嵌套反复。

将所有声部均为全小节休止符的两个或更多完整小节合并显示。范围从零开始，含起点、不含终点，按顺序排列且不能重叠。调号、拍号或反复跳转位置需分组，不含弱起或缩短的末小节。加入音符或手动休止符前先取消分组。

开发版 SDK 可以建议添加多小节休止符。默认仅读取已保存的分组。传入 true 后，会加入所有声部连续休止至少两个完整小节的最长可用区间，保留原有分组边界。请先检查合并列表再应用。读取不会更改乐谱。

OSTF 6.0.0 不保证多小节休止符的显示。已发布的 SDK 1.1.25 可读取开发规范 D6-113，编辑时会迁移旧扩展。SDK 1.1.26 开发工作版保留旧编码，直到显式迁移。按公开规范导出时，只有允许丢失分组显示才会恢复逐小节休止符。

~~~text
examples/sdk/notation-melody/compatibility.py
PPQ 480    | 4/4 × 5 (twice) | 3/4 × 3 |
written      0 480 9600 12480
performed    0 480 9600 10080 19200 22080     end 23520
~~~

选择声部和从零开始的小节编号，再用 tick 指定小节内的起点和长度。每行写入一个休止符。用相邻的多行拆分休止符，或用较长的一行合并。分母为八的拍号要求每个休止符都位于同一拍组内。

整体替换手动指定的休止符。空列表恢复自动分组和全小节休止符。插入音符或连音组前先清除相应区间的指定。已有乐谱无需转换。旧版 SDK 编辑器可能拒绝含手动休止符的乐谱。

指定 Core 音符 ID 和从起音算起的 tick 数，每四分音符 480 tick。在音符内部选择十六分音符网格点或现有连音组的分界点。同一声部的整个和弦一起拆分。SDK 可按拍号补充延音线。

整体替换手动拆分位置。空列表恢复自动分组。移除延续音位置之前请先取消对应的提示性临时记号。已有乐谱无需转换。旧版 SDK 编辑器可能拒绝含手动拆分的乐谱。

使用 Core 音符 ID 指定延音线的首音，或使用倚音 ID 指定单个倚音。临时记号可不带括号、带圆括号或带方括号。记号随音名拼写和移调更新，播放音高不变。

跨小节延音线使用 Core 音符 ID 和延续音所在小节的索引，从零开始计数，弱起小节也计为零。即使前面的音符重新拆分，记号仍保留在指定小节开头。删除延续音前请先取消指定。原有的三字段写法仍然有效。

要标记小节内的延续音，请在末尾添加从小节起点算起的 tick 数。四分音符为 480 tick，省略时指定小节起点。该位置必须已有指定音符的延续音。若重新分组会移除该延续音，请先取消记号。

整体替换提示性记号，空列表恢复自动显示。删除音符前请先取消其指定。已有乐谱无需转换。

使用 Core 音符 ID 在延音线连接的首个音符前或末个音符后添加倚音。每个主音前后分别按输入顺序排列，沿用所依附音符的谱表、声部和小节内位置。

整体替换倚音列表，或用空列表清除。显示时值和斜线不占用节拍。Core 播放音符保持不变，倚音的演奏时间由宿主决定。

含倚音的乐谱在每小节开始时以调号为准，按谱表和八度判断记谱音的临时记号。同一时刻先处理上一音的后倚音，再处理下一音的前倚音和主音。延音线的延续音不重新标记。旧版乐谱仍可读取，下次编辑时采用新显示。

在 SDK 创建的旋律或钢琴谱中使用 Core 音符 ID。每条连奏线具有独立 ID，从首音起点延伸至同一声部后一个音符的终点。可嵌套或跨谱表，延音线单独保留。位置可选自动、上方或下方。

装饰记号附着于起音处。延长记号、换气和休止记号附着于延音线连接的最后一段末尾。同时替换两份列表，传入两个空列表仅清除本操作的记号和连奏线。保留力度记号、渐强渐弱线及演奏音符。装饰音的演奏方式和停顿时长由宿主决定。

在 SDK 创建的旋律或钢琴谱中，用 Core 音符 ID 替换两份列表。力度记号和演奏法附着于首次起音。渐强渐弱线延伸至同一声部中指定的后一个音符的起点。两端使用相同 ID 时，延伸至该音符的末尾，包括所有延音线连接的部分。

每个声部在同一起音位置只能有一个力度记号。同一声部的渐强渐弱线可共用端点，但不能重叠。删除音符前先清除相关记号。传入两个空列表仅清除力度记号、演奏法和渐强渐弱线。SDK 保留演奏力度与时间，由宿主决定如何解释记谱。

在 SDK 创建的旋律或钢琴谱中设置一次小节线处的跳转。小节从零开始编号，包含弱起。跳转与返回后的停止位置使用不含终点的边界，Segno 和 Coda 使用目标小节索引。省略 Segno 则回到曲首，省略停止位置则奏到结尾。仅指定停止位置表示 Fine，同时指定 Coda 表示 To Coda。

跳转前须结束所有反复。返回后跳过第一结尾，不再反复。Fine 和 To Coda 仅在返回后生效。清除跳转会保留反复，清除反复也会保留跳转。

对于 SDK 创建的旋律或钢琴谱，从末小节第一拍起指定长度。输入短于完整小节的 240 tick 正整数倍，或输入零恢复完整小节。弱起和末小节必须分开。默认使用终止线。片段和时间线的终点同步更新，音符位置和时长不变。

连音须位于单拍子的完整拍内。若音符或连音超出新终点，编辑将被拒绝。后续编辑保留末小节的长度和小节线。现有乐谱无需迁移。

旋律和钢琴谱中，5/8 默认分为 3+2，7/8 默认为 2+2+3。对于 5/8、6/8、7/8、9/8 或 12/8，可按两个或三个八分音符一组指定顺序，总和须等于分子。分组会显示在拍号中，并用于自动连接符杠。

弱起计为第 0 小节。其长度须为 240 tick 的正整数倍，且短于首个完整小节，按该小节末尾的拍位对齐。首个完整小节标为 1。再次编辑时省略长度可保留弱起，传入零可取消。弱起内不支持连音。

在 3/4 和 4/4 中按四分音符拍，在 6/8、9/8 和 12/8 中按附点四分音符拍连接八分音符和十六分音符。休止符或声部变化会断开符杠。和弦算一个位置。指定不重复的记谱事件 ID，在这些位置前断开。空列表恢复自动分组。Core 演奏音符保持不变。

为整个声部设置从记谱音到实音的音程，新设置替换旧设置。音级数和半音数均不含另行指定的八度。已有调号与延音线连接的音符会一并更新，不推断缺失的调号，Core 演奏音符不变。后续音名编辑使用记谱音名和调号。全部设为零可恢复实音记谱。支持指定重升和重降。调号超过七个升号或降号，或需要三重及以上变音记号时会拒绝操作。

独立 C ABI 预览版 ostf_hpss_v1 将单声道或立体声 PCM 离线分成两个估计分量。Windows x64 的 C 测试使用 440 Hz 音和八个脉冲，最大重建误差为 2.98e-8。尚未验证实际音乐质量、流式处理和其他平台。

Python 离线示例可将 16–48 kHz 单声道 PCM16 选区移调 ±600 音分。请选择基频稳定在 80–1000 Hz 的 50 毫秒至 1 秒片段。若分析窗不可靠或偏离中位数超过 15 音分，程序会拒绝处理。总帧数及选区外的 PCM 保持不变。不复制附加块，不保留共振峰，也不执行 Audio Model 编辑计划。 [WAV](../sdk/portable-dsp/README.md#shift-a-steady-note-in-a-wav)

离线 Python 示例在 PCM WAV 所选声道的有界窗口中估算音高轨迹。保留无有效音高的窗口，并将连续窗口分组为带有源帧边界的 MIDI 音符候选。TypeScript、JavaScript 和 C ABI 尚无等效分析入口。 [WAV 音高轨迹示例](../sdk/portable-dsp/README.md#estimate-a-pitch-contour-from-a-pcm-wav)

Python 示例使用乐曲速度图和明确的 WAV 起点，将音符候选边界映射为精确源 Tick。可选的网格预览报告舍入误差及长度为零的候选。CLI 已使用发布的 Python 1.0.0 wheel 验证。 [WAV 音符对齐示例](../sdk/portable-dsp/README.md#align-wav-note-candidates-to-the-score)

Python 示例将已确认的 WAV 音符候选暂存到一个启用的空旋律片段。它重新核验乐曲和分析结果，保留音符数组之外的字节，并拒绝重叠和长度为零的候选。示例已通过发布的 Python 1.0.0 wheel 验证。 [从 WAV 生成 Core 候选的示例](../sdk/portable-dsp/README.md#stage-wav-note-candidates-in-an-empty-clip)

JavaScript 和 Python 示例互换已确认的 WAV 转 Core 对齐报告，并生成相同的 Core 字节。使用已发布的 SDK 1.0.0 软件包在 Windows 上验证了小数速度对齐、预览有效性及拒绝长度为零的候选。 [JavaScript WAV 转 Core 示例](../sdk/portable-dsp/README.md#stage-wav-note-candidates-in-javascript)

Core API 可从指定起始 Tick 和采样率将按序音频帧位置转换为精确的分数源 Tick。TypeScript、JavaScript 和 Python 使用乐曲的速度图。WAV 音符示例现使用该公开 API。 [音频源 Tick 示例](../sdk/portable-dsp/README.md#align-wav-note-candidates-to-the-score)

Core 音符放置 API 可向已确认的 Core 6.0 乐曲中的启用空旋律片段添加最多 64 个按顺序排列且互不重叠的有音高音符。调用方提供片段和轨道 ID、原始乐曲 SHA-256、整数源 Tick 边界及音符 ID。SDK 保留该音符数组之外的字节，并拒绝目标轨道上的音符重叠。 [WAV 转 Core 示例](../sdk/portable-dsp/README.md#stage-wav-note-candidates-in-an-empty-clip)

运行产品中立的接入检查，对比能力所见、离线 DSP 的精确输出以及独立 Tools 宿主边界。 [SDK 接入与验收](SDK_ADOPTION.md)

运行参考验收矩阵以保存各检查结果、环境和产物摘要。原生能力需要相应的本地二进制文件。 [参考验收矩阵](SDK_ADOPTION.md#run-and-share-the-reference-acceptance-matrix)

可选的 Windows CLAP 增益示例在保存状态的播放检查中加入经过校准的回调资源测量。它单独验证效果器输出的 PCM。阻塞等待和物理设备处理仍待验证。 [播放已恢复的增益](SDK_ADOPTION.md#verify-the-restored-gain-during-playback)

Tools 启动检查器可将宿主事务日志与 Core 和 OSTFP 的预览、保存、重新打开及撤销产物核对。 [独立宿主事务审计](SDK_ADOPTION.md#match-an-independent-host-transaction-log)

草案归档编辑验收使用参考存储、本地分帧 Tool 以及 Python 和 JavaScript SDK，检查两种 OSTFP 保存模式。测试比对已保存的谱面和保留的素材字节，并拒绝过时的 Profile 和修订。 [归档编辑参考测试](SDK_ADOPTION.md#hand-off-a-draft-tool-reference-in-ostfp)

分发工作流已配置为在 Linux、macOS 和 Windows 上记录并比较可移植结果。 [跨平台比较](SDK_ADOPTION.md#compare-portable-captures-across-operating-systems)

可选的 Windows 端点探针记录事件驱动的共享渲染，并在静音提交前将预备的原生增益、滤波器和延迟输出与预期样本进行比较。 [Windows 音频端点观测](SDK_ADOPTION.md#observe-a-windows-audio-endpoint)

可选的 Windows 端点探针还会在静音提交前检查独立单声道检测、联动立体声衰减及检测样本保持。

独立 CLAP 验证可绑定到侧链复现模块，并与参考 OSTFP 和 PCM 证据一同保存。 [独立 CLAP 验证](SDK_ADOPTION.md#retain-independent-clap-validation-with-sidechain-replay)

侧链分发示例可以导出已验证的主输入和检测器 WAV，并逐样本检查另一宿主导出的立体声 WAV。 [DAW WAV 导出检查](SDK_ADOPTION.md#check-sidechain-wav-exports-from-another-host)

另一个 OSTFP 示例在三种原生绑定之间共享一个检测源，并检查局部增益编辑是否保留其他路由及已保存的设备状态。报告区分新采集的原生输出和参考结果。 [三种格式的侧链验收](SDK_ADOPTION.md#share-one-detector-between-clap-vst3-and-au)

必需预设的验收素材包含两个不同 Windows x64 宿主的主输出捕获，以及第二个宿主独立的离线导出。回调重放使用恢复音频核对恢复、撤回、新进程重新打开、实际启用事件和刻意延迟启用。素材也保留了第二个宿主拒绝直接打开 OSTFP 的记录。原生直接导入、物理输出及回调资源仍待独立验证。 [恢复预设的播放验收](SDK_ADOPTION.md#check-recovered-preset-playback-at-the-host-master)

乐器交接示例验证绑定原生状态和可选外部预设的摘要，并分别报告乐器不可用和状态被拒绝。 [乐器交接验收](SDK_ADOPTION.md#transfer-instrument-state-between-hosts)

参考接收方将精确匹配的 Bank 和 Program 映射到摘要固定的本地状态，并在试听前报告缺失或不唯一的映射。 [MIDI 音色映射验收](SDK_ADOPTION.md#resolve-a-midi-patch-in-the-receiving-host)

Instrument Preset Map 草案使用 SDK 1.0 提供 Python 预检查和 JavaScript 结果核验。可复现的素材涵盖一个固定 Visit 的 Program Change 和两种接收端绑定。Windows x64 上的 CLAP 和 FluidSynth 参考试听会先重新检查，再应用绑定状态或选择获授权音色库的预设。实际 DAW 集成需要单独验证。 [音色映射草案](SDK_ADOPTION.md#instrument-preset-map-draft-v1)

原生验收示例使用现有 ABI 1 处理器，在两种采样率下验证精确定位、清空状态后的定位、延迟对齐的旁路及延迟尾音。 [定位验收](SDK_ADOPTION.md#seek-latency-matched-bypass-and-tail)

TypeScript 和 Python 开发版提供版本 1 的 OSTFP 打开预检。它区分捕获原始字节和通过版本验证，并报告保存音频试听、离线渲染和宿主实时执行需要的额外检查。 [OSTFP 打开预检](SDK_ADOPTION.md#ostfp-opening-preflight)

两种语言的版本检查、验证和预检都可接收宿主授权的外部字节。必需素材通过声明的 SHA-256 解析。SDK 保留原始字节与 ZIP 内绑定。访问、素材使用和渲染分别验证。 [外部素材输入](SDK_ADOPTION.md#open-a-project-with-authorized-external-bytes)

宿主可以用 JavaScript 的 expectedArchiveSha256 或 Python 的 expected_archive_sha256 传入审核 OSTFP 时记录的 SHA-256。SDK 在解析 ZIP 或读取提供的素材之前对捕获的原始归档进行哈希校验。如果归档已变化，报告会保留观察到的归档标识，并在 /originalIdentity/sha256 返回 SDK.STALE_ARTIFACT。宿主重新审核新归档前，打开操作保持阻止。

JavaScript 和 Python 参考宿主接收经授权的本地文件后可以重新评估同一归档。两者都会核对所选归档的身份，并返回每项操作的当前判定。 [恢复与重新评估](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

<a id="2026-12-18-independent-distributions"></a>
## 2026-12-18 独立分发

[发布清单](../../../releases/APPROVAL.txt) · FEATURES.tsv · Keys 0.24.0 · Windows x64 MSVC · 48000 samples · energy 113.58265251 · 2/2 ZIP.

<a id="sdk-1-0-stability-scope"></a>

<a id="sdk-10-proposed-stable-operations"></a>
## SDK 1.0 稳定性候选操作

每行说明建议纳入稳定范围且已经测试的输入和行为。链接指向相应公开 API 的参考文档。TypeScript 入口也可用于 JavaScript。

| 操作 ID | 适用输入和行为 | 字体 / JavaScript | Python |
| --- | --- | --- | --- |
| `project-byte-preservation` | 在限制范围内打开 Core 5.4.0 或 6.0.0 与 OSTFP 1.4 或 2.0，并保留原始字节。使用对应版本的 Manifest 打包独立 Score。 | [openProject](../sdk/reference/typescript/archive.md#openproject) · [packageScore](../sdk/reference/typescript/archive.md#packagescore) | [open_project](../sdk/reference/python/archive.md#open_project) · [package_score](../sdk/reference/python/archive.md#package_score) |
| `bounded-lite-conversion` | 展开 Lite 1.0.0，并将支持的 Core 或 OSTFP 输入投影为 Lite。结果 API 报告完整、部分或拒绝转换以及相关损失。 | [convertLiteToCore](../sdk/reference/typescript/migrate.md#convertlitetocore) · [convertCoreToLiteResult](../sdk/reference/typescript/migrate.md#convertcoretoliteresult) · [convertOstfpToLiteResult](../sdk/reference/typescript/migrate.md#convertostfptoliteresult) | [convert_lite_to_core](../sdk/reference/python/migrate.md#convert_lite_to_core) · [convert_core_to_lite_result](../sdk/reference/python/migrate.md#convert_core_to_lite_result) · [convert_ostfp_to_lite_result](../sdk/reference/python/migrate.md#convert_ostfp_to_lite_result) |
| `core-resource-migration` | 调用方提供所有引用资源字节时，将独立 Core 5.4.0 Score 迁移至 6.0.0。保留已保存的 URI。 | [migrateCoreWithSuppliedResources](../sdk/reference/typescript/migrate.md#migratecorewithsuppliedresources) | [migrate_core_with_supplied_resources](../sdk/reference/python/migrate.md#migrate_core_with_supplied_resources) |
| `musicxml-opening-tempo` | 针对已有独立 Core 6.0.0 Score，预览并暂存来自未压缩 MusicXML 4.0 的开头速度。 | [previewMusicXmlInitialTempo](../sdk/reference/typescript/migrate.md#previewmusicxmlinitialtempo) · [stageMusicXmlInitialTempo](../sdk/reference/typescript/migrate.md#stagemusicxmlinitialtempo) | [preview_musicxml_initial_tempo](../sdk/reference/python/migrate.md#preview_musicxml_initial_tempo) · [stage_musicxml_initial_tempo](../sdk/reference/python/migrate.md#stage_musicxml_initial_tempo) |
| `musicxml-repeat` | 使用明确的小节映射，在 Core 6.0.0 或 OSTFP 2.0 中预览并暂存支持的有限反复。 | [previewMusicXmlRepeat](../sdk/reference/typescript/migrate.md#previewmusicxmlrepeat) · [stageMusicXmlRepeat](../sdk/reference/typescript/migrate.md#stagemusicxmlrepeat) · [previewMusicXmlOstfpRepeat](../sdk/reference/typescript/migrate.md#previewmusicxmlostfprepeat) · [stageMusicXmlOstfpRepeat](../sdk/reference/typescript/migrate.md#stagemusicxmlostfprepeat) | [preview_musicxml_repeat](../sdk/reference/python/migrate.md#preview_musicxml_repeat) · [stage_musicxml_repeat](../sdk/reference/python/migrate.md#stage_musicxml_repeat) · [preview_musicxml_ostfp_repeat](../sdk/reference/python/migrate.md#preview_musicxml_ostfp_repeat) · [stage_musicxml_ostfp_repeat](../sdk/reference/python/migrate.md#stage_musicxml_ostfp_repeat) |
| `ostfp-diagnostics` | 在调用方指定的限制内检查支持的 OSTFP 结构与引用。保留文档定义的诊断代码和位置。 | [validateOstfp](../sdk/reference/typescript/archive.md#validateostfp) · [validateEditionOstfp](../sdk/reference/typescript/archive.md#validateeditionostfp) | [validate_ostfp](../sdk/reference/python/archive.md#validate_ostfp) · [validate_edition_ostfp](../sdk/reference/python/archive.md#validate_edition_ostfp) |
| `serial-dsp-hard-clip` | 使用明确指定的 PCM 输入，渲染支持范围内包含硬削波的独立串行 DSP 图。 | [renderPortableDspSerial](../sdk/reference/typescript/audio.md#renderportabledspserial) | [render_portable_dsp_serial](../sdk/reference/python/audio.md#render_portable_dsp_serial) |
| `wave-pcm-comparison` | 使用明确阈值重新计算支持的 PCM16 和 PCM24 RIFF/WAVE 录音的比较结果。 | [recomputeImplementationObservationPcm](../sdk/reference/typescript/evidence.md#recomputeimplementationobservationpcm) | [recompute_implementation_observation_pcm](../sdk/reference/python/evidence.md#recompute_implementation_observation_pcm) |
| `offline-phrase` | 离线生成一个小节的内置乐句，并通过显式调用采用已验证的主旋律、贝斯和鼓候选。 | [generatePhrase](../sdk/reference/typescript/generation.md#generatephrase) · [materializePhraseCandidate](../sdk/reference/typescript/generation.md#materializephrasecandidate) | [generate_phrase](../sdk/reference/python/generation.md#generate_phrase) · [materialize_phrase_candidate](../sdk/reference/python/generation.md#materialize_phrase_candidate) |

串行 DSP 预检是 Python 和 JavaScript 的开发预览功能。宿主读取 PCM 前，可根据声道数和帧数上限检查拟执行的离线路径。

开发版对这些操作接受可选的 MusicXML 4.0 Partwise 标准 `PUBLIC` 声明。用于审核和计算源文件哈希的 XML 字节包含该声明。参阅 [MusicXML 示例与输入限制](../examples/sdk/musicxml-playback/README.md).

DAWproject 参考导出器使用已发布的 Python SDK，从经过审阅的有限 Visit 计划转交按拍计时的 MIDI 片段。它接受按固定顺序播放、仅含乐曲数据的 OSTFP。可选的采用测试可以复核两款独立宿主的音符和项目时钟观察记录。 [DAWproject 交接示例](../examples/sdk/musicxml-playback/README.md#notation-dawproject-handoff)

已发布的 SDK 0.15.0 使用 Node.js 22.0.0 和 Python 3.11.0 在 Windows、Ubuntu 和 macOS 上通过九项操作检查。1.0 候选版须隔离安装自身提交构建的包，与公开基线核对，并将同样的操作和运行时验证绑定到该提交。SQLite 存储有单独的运行时要求。原生格式读取器、Tools 草案和插件集成仍为预览。Portable DSP C ABI 按平台和库构建核对。 [机器可读范围](../../../../sdk/SCOPE.json) · [发布验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v0.15.0/SDK-0.15.0-verification.json) · [兼容性审查](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

两项 TypeScript 和 JavaScript 的 OSTFP 反复 API 已纳入稳定性候选范围。检查在候选包内进行。在最低运行时下，共享示例检查静态路由和原生 PCM 录音区间，并将候选 ZIP 与 Python 的结果对比。 [OSTFP 示例](../examples/sdk/musicxml-playback/README.md#repeat-order-ostfp-stage)

<a id="global-mix-control-development-plan"></a>
## Global Mix Control 开发计划

现有 Parameter Catalog 描述单个已授权实例，Project Sync 提供项目修订，Production Session 描述已保存的路由。第一阶段由宿主提供单一项目修订的实时快照。Python 参考实现筛选已授权的轨道、插件和连接，并验证已有目录。真实宿主需在其控制流程上捕获轨道、路由和插件链顺序，并按同一授权提供目录快照。下一步是连接实时参考适配器以及可选的只读 RPC，随后检查 TypeScript、原生宿主和 MCP 的一致性。快照模式和能力名称仍是草案。

Python 参考宿主在本地参数管道上提供只读清单。布局和授权目录与参数编辑走同一条串行控制路径。子进程测试使用内存效果器。原生 DAW 布局采集和其他传输方式仍是第一阶段的后续工作。

第二阶段按宿主轨道类型和音乐角色筛选，并针对明确的实例和目录修订提交批量提案。提案包含变更前后的值、理由、证据和各目标的诊断。预览为只读。应用时由宿主重新验证，并报告完全成功、拒绝或部分结果，同时列出未能恢复的目标。一次提交的批量变更对应一条撤销记录。共享语义 ID 需要兼容的类型、单位和转换方式。宿主声明的角色优先，推断结果单独记录来源和置信度。

Windows 第二阶段参考实现通过 JSON 管道和 MCP 验证原生 VST3 和 CLAP 的批量 Apply 和 Undo，覆盖有无 OSTFP 保存两种配置。进程内测试可从 SQLite 恢复丢失的保存响应。启用保存的传输测试确认，竞争获胜的包保持原样，失败的批量操作恢复两台设备并不产生回执。受信任的主机可重新载入下一保存版本，并在一个 Project Sync 修订下分发各自的视图。

第三阶段将插入、移除、重排、旁路、预设和状态恢复作为独立于参数写入的能力协商。宿主可通过具备相应能力的适配器提供 Portable DSP 处理器。第四阶段从 Score、MIDI、音频和路由收集证据，形成角色建议和混音提案。Studio 和独立 DAW 负责枚举、路由、处理、审批、播放和撤销。SDK 提供交换和验证契约。测试中的 VST3、CLAP 和 AU 标识不代表原生宿主能力。AAX 不在适配器范围内。

第三阶段参考主机可按修订号查询轨道中可见的效果。管道和 MCP 共用响应架构，按顺序返回效果 ID 与旁通状态。效果链编辑实现前，supportedOperations 列表为空。

重新排序预览将修改前后的顺序与指定修订下的完整授权效果链比较。授权不完整、顺序过期或效果成员变更时会拒绝。可选布局适配器可验证 Apply、回读、回滚和 Undo。主机提供适配器并授权时，管道与 MCP 会公开编辑操作。参考实现使用内存布局验证连接范围内的回执。拓扑保存和音频处理另行验证。

持久化参考适配器可在已绑定的 Production 通道内重新排序效果插槽，重新读取保存顺序，并在 Undo 时恢复完全一致的上一版归档。Windows 测试使用原生 VST3 和 CLAP 状态资源并核对 SQLite 存储。新顺序的音频处理仍待验证。

新 MCP 主机可在开放实时项目之前，加载 Production 中保存的顺序和绑定的原生状态。新会话使用自己的权限、回执和 Undo。Windows 测试核对重新载入的顺序以及新的 Apply 和 Undo。

插入预览使用按轨道权限筛选的宿主目录，按目录修订号核对确切的格式与插件 ID，并按工程修订号核对整条处理链的顺序。管道与 MCP 支持在运行中的参考适配器上确认插入和执行 Undo，操作回执限定在原连接内。Windows 参考测试在一个绑定的 OSTFP 通道中保存原生 CLAP 和 VST3。新的 MCP 宿主通过本地许可清单恢复效果器顺序与增益。原会话执行 Undo 后，恢复的包与原包完全一致。通用插件恢复与独立 DAW 支持尚待验证。

Windows 的保存插入测试覆盖独立 MCP 客户端在插入和 Undo 提交前后立即取消的情况。提交前，工程和包维持当前修订号。提交后，原连接可以找回操作回执。测试在 SQLite 的 DELETE 和 WAL 模式下运行。

Windows 参考测试按已公布的效果器顺序处理四个 Float32 采样。VST3 的输出会送入新增 CLAP 的左右声道。测试比较插入前、保存后、新 MCP 宿主重新打开后和 Undo 后的采样。验证范围是一条单声道到立体声的增益链。

Python 参考宿主及其管道和 MCP 适配器可在一个绑定的 Production 通道的当前修订中预览移除原生效果器。预览报告自动化和侧链引用。执行后移除无依赖插槽，并更新活动目录与 Project Sync。原连接通过 Undo 重新接入实例并原样恢复归档。管道和 MCP 对相同的请求 ID 与提案或 Undo 修订号返回原始结果。独立 DAW 支持尚待验证。

试听客户端可通过 MCP 返回效果测量值，无需保存 WAV 或调用独立检查器。低通和已保存的增益均支持可选帧窗口。

应用已保存增益曲线的试听使用与截止频率计划相同的 MCP 预览和 WAV 导出核对流程。客户端返回已保存的计划以及实测峰值和均方根。

生成乐句试听客户端会发现低通预览能力，并将滤波后的 WAV 导出绑定到试听 WAV、映射后的截止频率计划及实际帧区间。

SDK 分发任务保留低通截止频率计划的输入 WAV、计划和比对报告。独立构建的 Linux 库重新渲染 PCM 并计算电平，验证三个平台的报告。

独立的低通片段比较示例从 WAV 样本重新计算预览电平，并核对所选 PCM 是否与单独完整渲染的对应区间一致。完整渲染可使用另一份 C ABI 构建。

低通和增益预览会注明包含 24 位有效数据的 32 位输入容器。Windows 上已核对两种输入编码的截止频率计划测量值和紧凑 PCM24 输出，并拒绝所选区间之后的无效填充。

低通截止频率计划在导出时可核对预览使用的 WAV、归一化后的计划和实际帧区间。Windows 上已验证 CLI 和本地 MCP 导出一致，且检查期间修改 WAV 会丢弃输出。

低通截止频率计划的预览可以按声道在选定源帧区间及窗口内测量峰值和均方根，无需写出 WAV。在 Windows 上，CLI 和本地 MCP 的结果与输入及输出 PCM16 一致。

WAV 低通截止频率计划可导出绝对源帧范围。滤波状态和截止频率变化沿用原时间轴。Windows 上的 PCM 与完整渲染的片段一致。

增益片段验证工具核对清单校验值、PCM 片段和测量电平，也能独立重放计划。发行比较使用独立构建的 Linux 库检查 Linux、macOS 和 Windows 的记录。

发行测试将保存的 OSTFP 增益片段保留为独立重放归档，其中包含导出的计划、WAV、测量预览、渲染结果及各文件的 SHA-256。

增益预览可将后续渲染绑定到相同的 WAV、增益计划及实际帧范围。渲染前会核对标识，发布前再检查文件。Windows 验证了变更的拒绝和暂存输出的清除。

保存的 OSTFP 增益轨测试将导出的 268 帧计划送入独立 WAV MCP 适配器。Windows 将跨速度变化的片段及三个峰值和 RMS 测量区间与完整 PCM24 渲染进行了比对，结果一致。

增益计划渲染可保存绝对源帧区间，同时保留之前帧的增益状态。削波检查应用于写出的样本。Windows 验证了 PCM24 片段与完整渲染一致，并拒绝选中区间之后被截断的输入。

增益预览支持可选的绝对源帧范围，并沿用范围开始之前的渐变状态。Windows 将从渐变中途开始的 PCM24 预览与渲染 WAV 比较，并拒绝越界的选择。

GitHub Actions 运行 48075718493 的严格侧链比较在 Linux、macOS 和 Windows 上均通过。使用独立构建的 Windows C ABI 库对下载的记录进行重放，87 个渲染结果全部与托管比较一致。 [GitHub Actions 比较结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48075718493/job/147527494471)

增益计划渲染可拒绝 PCM 量化时会削波的样本。启用该选项后，渲染会在发布 WAV 前终止。Windows 验证了中途削波和范围内满量程 PCM16、PCM24 的正常写出。

增益预览可统计舍入后超出有符号 PCM 范围并被限制的输出样本。结果按声道提供整个文件及各区间的计数。Windows 验证了 PCM16 和 PCM24 的满量程样本与实际削波样本。

增益计划预览在整个文件的电平之外，最多返回 256 个连续源帧区间。Windows 将 PCM16 和 PCM24 的区间结果与渲染后的样本进行了比较，包括最后较短的区间。

增益计划预览执行原生处理而不创建文件。各声道的峰值和 RMS 反映 WAV 写出时的 PCM 舍入和削波。Windows 测试与实际渲染的 PCM16 和 PCM24 样本一致。

增益计划预检会读取 PCM 并检查事件是否落在输入帧数内，报告最后一个事件结束后的下一帧。Windows 上的 CLI 和 MCP 摘要一致，超出源文件的渐变被拒绝。

独立 WAV MCP 适配器在增益平滑器可用时提供逐帧的增益跳变和渐变。Windows 上的 CLI 和 MCP 输出一致，且拒绝无效的帧数和调度位置。

发行测试要求所有带曲线的侧链测量报告提供校验值，包括嵌套的位深、检测输入切换和增益记录。默认比较仍接受没有曲线校验值的历史报告。

新的自动侧链测量包含按原顺序排列的曲线计划的 SHA-256。曲线变化而校验值未随之改变时，验证会拒绝。旧报告仍可使用对应的 WAV 进行验证和重放。

新的侧链 CI 采集会保留实际使用的库和 WAV 检查工具。跨平台比较将各二进制与生产记录核对，并使用独立的本地 C ABI 库重新渲染 WAV。

侧链测量客户端在固定和曲线测量中都将原始 WAV 标识传给渲染器。Windows 上的 MCP 测试在渲染前替换检测 WAV，输出没有发布。

固定侧链预检会检查两路 PCM，要求采样率和帧数一致，并在不渲染的情况下返回输入 WAV 标识。Windows 上的 CLI 和 MCP 结果一致，渲染器接受了返回的标识。

固定和自动化侧链渲染均可核对已记录的输入 WAV 标识。固定渲染接受主输入和检测 WAV 记录，曲线渲染还要求计划校验值。Windows 上的 CLI 与 MCP 输出一致，并成功复现 Linux 和 Windows 的 58 个渲染记录。

复现侧链曲线时，渲染器接收记录中的主输入和检测 WAV 标识，并根据已保存的报告计算曲线标识。验证后发生变化的输入会被拒绝。使用独立构建在 Windows 上重新渲染 Linux 和 Windows 的留存记录，全部 58 个输出均一致。

Windows 的同产品 VST3 原生参考测试在一个已保存的 Production 声道上使用两个实例。八个 OSTFP 导出通过了运行时和离线验证。即使记录在每次重启时都沿用互换后的设备绑定，离线检查器也能检测并拒绝。

同产品的双 AUv3 原生工作流请求全部八个 OSTFP 来验证状态隔离。本地合成包测试将两台设备放在同一个声道，确认即使产品 ID 相同，也能检测到实例和设备绑定的互换。

macOS 的 AUv3 和 CLAP 混合工作流配置为导出八个 OSTFP，并在运行时和 Linux 离线检查中验证每个设备的原生状态隔离。运行结果记录在 CI 中。

原生检查器可验证两台已保存设备中每次 Apply 只改变目标设备绑定的状态字节。Windows VST3 和 CLAP 通过了 SQLite 重放，并使用两个中间 OSTFP 验证了离线证据。

外部检查器可从内部存储保留六个已保存 OSTFP 的导出，在离线环境验证字节和设备绑定。Windows 的 VST3 与 CLAP SQLite 重放通过，并检测到了缺失的导出以及来自其他阶段的有效 OSTFP。

同时要求保存归档与设备绑定检查时，外部检查器会独立打开直接保存的 OSTFP 检查点。它会在已保存的 Production 声道中解析两个设备，并验证产品标识和绑定的插件状态。Windows VST3 和 CLAP 的直接文件重放通过。

外部检查器会验证实时宿主和已记录证据中的目录响应。实时响应无效时，会在发送下一次请求前停止。Windows 上的 VST3 和 CLAP 通过了实际重放和离线验证。

原生检查器会在针对同一个未修改的 OSTFP 重试提案前核对两个已保存的增益目录和新的项目标识。Windows 上的 VST3 和 CLAP 通过了实际运行与离线验证。

检查器会在重开及撤销后重开时，先验证两个设备保存的增益目录，再请求回执或发送后续编辑。Windows VST3 和 CLAP 参考实现通过了 OSTFP 实际重放和离线证据验证。

OSTF Tools 检查点检查器会在新的宿主进程中发送首次编辑前核对两个初始参数目录。Windows 上的 VST3 和 CLAP 参考宿主通过了 OSTFP 保存及离线重放验证。独立 DAW 的验证仍待完成。

Windows 独立测试将 CLI 裁剪后的 PCM24 WAV 依次交给 MCP 进行直流校正、增益处理和检测。独立客户端验证已发布的输入输出架构，跟踪返回的文件名，并将最终峰值、RMS 和偏移与独立编制的样本核对。 [独立 WAV 工具](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)

Python 和 JavaScript 即时编辑参考宿主共用输出架构。Windows 上，独立 Python 客户端核对了 Node 宿主对可编辑设备和只读设备的声明及实际响应。macOS CI 用五种即时编辑响应架构验证了使用实机 AUv3 的 MCP 保存客户端。 [目录和编辑响应](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md)

参考管道与 MCP 公布实例发现的响应模式。列表包含各可见实例的 ID、原生格式及插件 ID。空列表也是成功响应。外部检查器仍兼容不公布此模式的早期宿主。

参考回放在请求编辑前，核对各目录与发现结果中的实例 ID、原生格式和插件 ID。使用两个设备的测试中，初始的两份目录还必须对应同一工程及其修订号。

参考管道和可选 MCP 适配器发布授权参数目录、即时 Preview、Apply、回执查询和撤销的输出架构。Windows 独立客户端验证实机 VST3 与 CLAP 响应，包括只读及不可用实例，以及两种 SQLite 日志模式下保存的 OSTFP 结果。macOS CI 核对了 AUv3 目录查询。跨字段约束仍由 SDK 解析器验证。 [响应架构查询](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md)

[HTTP 编辑恢复](../examples/sdk/network/README.md) ▁在Windows上使用SDK 1.1.27. Python和Node.js客户端在回回回回HTTP上交替两个预先批准的5.4标题提案. ▁主机从基座开始,只批准身份. ▁它要求缺失分数和分数范围,接受重排的重复,拒绝不匹配的清单,并在承诺前核实完整的成员。 Python▁为两个客户端准备消息. Python主机在解剖上保存了项目,之前的字节和SQLite的高效承诺Host检查站. 两份订单在被强迫出狱后收回了收据,并拒绝了一个陈旧的基地. ▁这包括当地高科技项目和每份提案的临时赠款。 密码 [WAV 重新启动测试](../../../../examples/sdk/network/test_wav_resume.py) 重用辅助资源并发送一个完整的替换WAV+两个文档. ▁经核实的6个范围在主机终止后幸存. Node.js给另外六个人发了新款 已承诺的工程和 Undo 字节匹配固定字节 。 腐败和被取消的集结无法恢复。 密码 [60秒WAV检查](../../../../examples/sdk/network/test_long_take.py) 使用Windows上的Python从SQLite容量限制中转和承诺期间恢复. 46个范围在SQLite文件中被坚持,并逐一重读. ▁最后审定实现了整个项目。 ZIP和扩展限制各为32 MiB. 密码 [相互的 TLS 示例](../examples/sdk/network/README.md#mtls) 以 TLS 1.3. 添加了 Windows回路 HTTPS. Python发送了6个范围,Node.js在重启时信任的参与者证书更改后发送了其余6个范围. 客户收回了200毫秒WAV的遗失承诺书. 密码 [Python 恢复客户端](../examples/sdk/network/README.md#delivery) 检查请求 IDs ,在重试前保存进度. 窗口回转 mTLS 测试已放弃应用程序请求和答复,并重放一个已停用范围的回复. ▁只有失落的射程 被怨恨的短暂 WAV. A 60 s WAV ▁尽管失去了第一次承诺请求和下一次答复. 密码 [独立审查 CLI](../examples/sdk/network/README.md#standalone) ▁在127.0.0.2上使用独立的Windows进程. ▁经批准的要约和公证书分别互换. ▁只有发送者需要拟议的 OSTFP. ▁主机对恢复的收件进行核查,并将承诺的项目输出到新文件中去. 存储的固定 完全匹配。 密码 [届会状态 CLI](../examples/sdk/network/README.md#status) ▁在不发放补助金或发送编辑的情况下核实进度和接收身份。 Windows回放检查保存了所有四个SQLite表格,贯穿了所有查询. 当地中止令在重新启动、冻结承诺和取消先前的赠款后幸存下来。 密码 [▁可选重新启动恢复](../examples/sdk/network/README.md#restart) ▁通过一个主机重启检查存储的数据库ID和访问生成 。 ▁一个Windows回放发送器在重启前和后期其余8个发送了4个WAV审查范围. 单独的失物招领回复只需在重新授权后进行收据查询。 数据库拷贝保留了他们的ID,因此回滚检测超出了范围. 身份注册、证书撤销、两设备测试和同步回放仍然开放。 [网络成熟度](../../../../sdk/features/maturity.zh.md#area-network)

已安装 SDK 的固定 Distributed Session 0.7 检查点测试涵盖 SQLite 确认响应丢失后的恢复。重试等价 JSON 可取回原结果；使用相同事件 ID 变更分配内容会被拒绝。两个进程以同一存储修订提交不同有效检查点，保存字节仅与获胜者一致。核验 macOS CI 构建的 npm 与 wheel 后，在 Windows 离线安装。两套 SDK 均保留原检查点标识，通过精确重发、接管、写入竞争、丢失响应及生命周期乱序投递测试。 [保存结果恢复](../../../guides/zh/sessions.md#session-save-recovery) · [macOS 候选分发包](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47623951466/artifacts/15976218749)

使用 MinGW 构建的 Windows 可选 CLAP 模块静态链接编译器运行库。在 `PATH` 仅包含 Windows 系统目录时，增益和限幅效果器、单音和八音乐器，以及三个测试插件均通过了 clap-validator 0.4.1。 [构建与分发](../sdk/portable-dsp/README.md#build-the-optional-clap-gain-effect)

Windows MinGW 参考宿主同样静态链接编译器运行库。可执行文件搜索路径仅包含 Windows 系统目录时，四项宿主测试均已运行。

同进程 OSTF Tools 参考宿主在读取原生状态后再次检查本地客户端权限。Windows VST3 和 CLAP 测试核对目录读取、Preview、Apply、回执恢复和撤销期间断开连接的情况。Project Sync 待发布时，获授权的重发仍能取回已提交结果并报告待发布状态。新写入与已确认的撤销等待发布。独立 DAW 接入与外部传输尚未验证。 [实机插件复现](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

四种语言阅读版从首次模拟参数编辑引导至 Windows 实机 VST3 和 CLAP 复现步骤，涵盖目录变更后过期的提案、按调用方隔离回执及 Project Sync 发布恢复。 [共用客户端步骤](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

独立 Portable DSP 的 WAV 检查与对齐比较支持单声道或立体声的打包 PCM24 RIFF WAVE。Windows CLI 与 MCP 核对有符号采样解码、归一化的范围与窗口测量及 PCM16 和 PCM24 比较。PCM16 端点计数要求 PCM16 输入。 [WAV 检查](../sdk/portable-dsp/README.md#measure-peak-and-rms-in-a-wav-file)

独立 WAV 增益在舍入和饱和前通过同一 Portable DSP Float32 阶段。支持打包 PCM24 和 32 位容器内含 24 个有效位且低位填充为零的 WAVE_FORMAT_EXTENSIBLE，两者均输出打包 PCM24。Windows CLI 与 MCP 测试核对位宽元数据、单位增益、中间值舍入、削波和块边界。 [WAV 增益](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)

独立峰值归一化接受打包 PCM24 及 32 位容器内 24 个有效位，写出打包 PCM24。Windows CLI 和 MCP 核对目标与实测峰值，包括小于 PCM16 一步的 PCM24 两步峰值。CLI 还检查非对称端点、静音、空 WAV 及后续立体声块中的峰值。 [WAV 归一化](../sdk/portable-dsp/README.md#normalize-a-wav-to-a-target-peak)

独立淡变支持打包 PCM24 和 32 位容器内的 24 个有效位，两者按相同淡变计划输出打包 PCM24。Windows CLI 核对两个端点及跨块立体声淡变的每个采样。MCP 验证报告峰值和输入容器位宽。 [WAV 淡变](../sdk/portable-dsp/README.md#fade-the-beginning-and-end-of-a-wav)

独立首尾裁剪支持打包 PCM24 和 32 位容器内 24 个有效位，均写出打包 PCM24 并报告源起点与帧数。Windows CLI 验证严格阈值比较及范围内安静帧的保留，MCP 在裁剪到淡变的链路中验证打包输出。 [WAV 裁剪](../sdk/portable-dsp/README.md#trim-quiet-audio-from-the-ends-of-a-wav)

独立降混和声道选择读取立体声打包 PCM24 或 32 位容器内的 24 个有效位，写出单声道打包 PCM24。Windows CLI 核对降混正负中间值、所选采样精确值、端点、块边界及空音频。MCP 检查单声道采样、峰值和源容器位宽。 [WAV 降混](../sdk/portable-dsp/README.md#convert-a-stereo-wav-to-mono) · [声道选择](../sdk/portable-dsp/README.md#export-one-channel-of-a-stereo-wav)

独立极性反转读取打包 PCM24 或 32 位容器内的 24 个有效位，可作用于全部声道或立体声的任一声道，输出打包 PCM24。Windows CLI 检查最小值饱和、未饱和采样的可逆性及任一声道填充无效时的拒绝。MCP 验证仅反转右声道再降混后的一步残差。 [WAV 极性反转](../sdk/portable-dsp/README.md#invert-the-polarity-of-a-wav)

独立直流偏移去除读取打包 PCM24 或 32 位容器内的 24 个有效位，在舍入与削波前减去各声道的精确均值，并输出打包 PCM24。Windows CLI 验证两端值、半步舍入和跨块立体声。MCP 核对输入偏移并单独检测校正后的 WAV。 [直流偏移去除](../sdk/portable-dsp/README.md#center-a-wav-around-zero)

独立 WAV 工具在 CLI 与 MCP 的输入元数据中按声道数公布支持的 WAVE_FORMAT_EXTENSIBLE 声道掩码。

对于扩展整数 PCM，独立 WAV CLI 和 MCP 还按容器位宽公布有效位数：16 位容器中的 16 位，24 位容器中的 24 位，以及 32 位容器中的 24 位。

WAV 写入描述符在 CLI、本地 JSON 工具和 MCP 中公布输出格式标签、输入到输出的编码映射和可能的声道数。

C ABI WAV 文件效果通过 CLI 和 MCP 公布输出格式标签及编码映射，并在 Python 3.12 及以后版本公布扩展格式的有效位数。

正弦单音、延迟发送和复音 WAV 描述符公布经典 PCM 标签，以及请求位宽对应的编码。

立体声合并和顺序连接通过 CLI、本地 JSON 工具和 MCP 公布两个输入必须相同的字段。

本地 WAV 适配器提供 `compare` 和 `describe-comparison` 子命令，用于比较对齐的峰值和 RMS，以及查询支持的功能。两者沿用本地 JSON 的请求和结果约定。

独立比较 CLI 按原生工具公布的窗口数上限分批测量长范围，并按绝对帧位置合并。整段 RMS 由原生工具对完整选区测量。

CLI 分批比较会在整段检测后和每批结束后核对两个输入文件的标识、大小与时间戳。检测到变化时返回 `input_changed`。

独立 WAV 比较 CLI 可通过原生的无窗口测量，返回带结果版本的范围摘要及各声道峰值和 RMS 差值。

独立 WAV 的范围摘要可通过本地 JSON 适配器及可发现的只读 MCP 工具调用。两者与 CLI 返回相同的带版本比较结果。

平面比较客户端的摘要模式优先调用检查服务公布的 WAV 摘要工具。旧版检查服务使用一个对齐窗口。两条路径都将测得的输出峰值与渲染报告核对。

当有效位数等于容器位宽，且声道掩码为前置中央单声道或前置左右立体声时，独立 WAV 工具还可读取 WAVE_FORMAT_EXTENSIBLE PCM16 与打包 PCM24。Windows CLI 验证两种位宽和布局，MCP 处理扩展格式单声道 PCM24。WAV 输出使用传统 PCM 头。 [WAV 输入格式](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)

独立检查和提取也支持扩展 PCM 的 32 位容器中 24 个有效位。提取时以打包 PCM24 保留有效采样。Windows CLI 与 MCP 核对元数据、有符号端点、范围和字节一致性。CLI 拒绝非零低位字节并清理中断输出。 [导入 PCM24](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)

Ubuntu 24.04 也通过 3ea4320c 独立源码分发的 CLI 和 MCP WAV 测试，包括打包 PCM24 与 32 位容器中的 PCM24。 [Ubuntu 独立作业](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47543538585/job/145746952747)

独立 WAV 区间提取保留所选帧范围内的打包 PCM24 采样字节和源格式。Windows CLI 核对单声道奇数字节填充、空区间及跨多个复制块的立体声范围。MCP 响应通过验证，写出的 WAV 与 CLI 逐字节相同。 [提取 WAV 区间](../sdk/portable-dsp/README.md#extract-a-pcm-frame-range-to-a-new-wav)

独立反转对打包 PCM24 或 32 位容器内 24 个有效位的帧重新排序，输出打包 PCM24。Windows CLI 验证单声道、空文件与跨块立体声，包括暂存输出后才发现的填充错误。CLI 与 MCP 核对两次反转后打包采样完全恢复。 [WAV 帧反转](../sdk/portable-dsp/README.md#reverse-a-wav-in-time)

独立补静音支持打包 PCM24 与 32 位容器内的 24 个有效位，输出打包 PCM24。Windows CLI 检查包含对齐字节的 RIFF 大小上限。CLI 和 MCP 验证静音帧、源容器位宽以及重新提取的采样与原始值完全一致。 [WAV 补静音](../sdk/portable-dsp/README.md#add-silence-to-the-ends-of-a-wav)

独立 WAV 工具可在打包 PCM24 和 32 位容器之间拼接兼容文件。Windows CLI 和 MCP 验证采样顺序、源帧数、拒绝 PCM16 与 PCM24 不匹配、拒绝后段发现的无效填充，并检查在拼接点提取时可精确恢复原采样。 [WAV 拼接](../sdk/portable-dsp/README.md#append-one-wav-after-another)

独立立体声合并接受兼容的单声道输入，可为打包 PCM24 或 32 位容器内 24 个有效位。两侧容器位宽可不同，输出统一为打包 PCM24。Windows CLI 和 MCP 核对采样交错正确，并报告每个带填充输入的容器位宽。CLI 还核对奇数字节单声道、字节率限制、帧数不匹配及拒绝混合 PCM16 与 PCM24。 [立体声合并](../sdk/portable-dsp/README.md#join-two-mono-wav-files-as-stereo)

独立 Portable DSP WAV 检查可选报告选定范围和连续窗口的逐声道峰值因数。Windows CLI 与 MCP 报告一致。静音或空声道报告 null。 [峰值因数测量](../sdk/portable-dsp/README.md#measure-per-channel-crest-factor)

Portable DSP 对齐 WAV 比较可为全范围及各窗口报告处理前后峰值因数和差值。Windows CLI 和 MCP 核对增益缩放、削波及静音时差值未定义。 [峰值因数比较](../sdk/portable-dsp/README.md#compare-crest-factor-before-and-after-processing)


[读取持续音期间的 MIDI 消息](../../../guides/zh/score.md#midi-messages) · [读取提前进入的辅音](../../../guides/zh/score.md#phoneme-window) · [读取所选唱段的音符和歌词](../../../guides/zh/score.md#lyric-window)

独立 Portable DSP 的可选 CLAP 正弦波示例支持对明确指定的持续发音 MIDI 音符应用音量表情。Windows 参考宿主验证逐音符隔离、整块与分块处理一致以及拒绝事件后输出和接收端状态不变。 [CLAP 音符音量](../sdk/portable-dsp/README.md#clap-sine-note-volume)

这些 CLAP 正弦波示例支持按明确通道和按键寻址，调整持续发声的 MIDI 音符的相对音高。Windows 测试验证了与通道弯音叠加、隔离其他通道的同键音符、音符开启时重置，以及拒绝块时跳过无效修改。 [CLAP 逐音符音高](../sdk/portable-dsp/README.md#clap-sine-note-tuning)

独立的 CLAP 原生音符示例支持八复音，通过宿主音符 ID 区分重叠音符。参考宿主验证独立调音和增益、释放及强制停止，还验证延迟的结束通知保留原始地址。 [CLAP 原生音符 ID](../sdk/portable-dsp/README.md#clap-native-note-id)

原生音符示例用与音符开启同帧且匹配的表情值设置起始音高和起音电平。参考宿主比较表情事件在音符开启前后的渲染结果，并验证了在该帧分块及两个音符在稍后的同一帧结束的情况。

CLAP 参考宿主以三种分块方式重放 640 帧的原生音符事件，将两个声道与五个独立声部对比，并核对五条音符结束通知的地址和样本位置。第四次运行暂时拒绝同一时刻的两条通知之一，并验证仅被拒绝的通知延迟送达。

原生 CLAP 参考宿主与已安装的 C ABI WAV 渲染器使用不同块大小重放同一段 640 帧演奏。在 Windows 上，PCM16 和紧凑 PCM24 的双声道样本全部一致。Linux 和 Windows 的 CLAP 工作流都会运行此对比。

对比也包含一个延长音符时序的 1.408 秒试听版本。在 Windows 上，CLAP 与 C ABI 输出的 67,584 帧 WAV 在两种 PCM 位深下均一致，包括最后一个音符之前和强制停止之后的静音。

CLAP 对比使用发送给 C ABI 渲染器的同一音符程序生成时间轴。图中将音高和增益事件标在源帧轴上，并区分释放尾音与立即停止。Linux 和 Windows 的 CLAP 工作流会将重新生成的试听时间轴与手册插图对比。

试听时间轴在同一帧轴上显示实测 CLAP PCM24 峰值。对比保留每个 384 帧窗口内跨双声道的最大绝对 PCM 整数值。Windows 上的 176 个窗口均与独立 WAV 检查工具一致。

CLAP 试听可以用现有的 C ABI 高通和独立 WAV 增益工具处理。Windows 示例验证了两种块大小的滤波结果一致、0.5 倍增益的 PCM 舍入准确，以及输入与输出的测量窗口对齐。 [试听效果链](../sdk/portable-dsp/README.md#clap-audition-effects)

OSTFP 对照示例保存试听 WAV 和相同的滤波与增益图。在 Windows 上，两个 SDK 输出的 Float64 音频逐字节一致，两种包检查均未报告诊断。图输出舍入为 PCM24 后，与分两步处理 WAV 的独立流程相比，最大相差一个采样码值。 [已保存的试听处理图](../sdk/portable-dsp/README.md#clap-audition-ostfp)

两个 SDK 分别解码绑定的 PCM24 WAV，再执行处理图。若中间 PCM 被修改、绑定的是 PCM16 WAV 或缺少 Core 绑定，对照会停止。 [试听对照](../sdk/portable-dsp/README.md#clap-audition-ostfp)

对照示例将已保存处理图的输出导出为 `output.wav`。JavaScript 逐个核对 PCM24 采样，独立的 WAV 检查工具核对峰值。 [试听输出](../sdk/portable-dsp/README.md#clap-audition-ostfp)

预览在相同的 384 帧区间比较绑定的原始 WAV 和渲染后的 WAV。在 Windows 上核对了两个录音的各声道峰值和 RMS，覆盖全部 176 个区间。 [已保存项目的电平对照](../sdk/portable-dsp/README.md#clap-audition-ostfp-levels)

可选的八声部计时测试在 128 个连续立体声块中核对直接处理与 CLAP 采样一致，每块包含 128 个指定目标的音量事件。文档中的 Windows 用时包含操作系统调度。 [高密度音符音量基准测试](../sdk/portable-dsp/README.md#measure-polyphonic-clap-note-volume)

OSTF Tools 的 Node.js 参考宿主使用模拟后端验证一个插件参数的编辑与撤销。示例复用 SDK 提案格式。原生适配器及已保存项目的互操作仍待验证。 [范围和示例](../examples/sdk/tools-editing/README.md#try-one-plug-in-parameter-edit)

JavaScript 与 Python 参考宿主回放相同的 19 个模拟混响编辑步骤，请求字节和观测结果一致。 [共用测试用例](../../../../examples/sdk/tools-editing/plugin-parameter-vectors.json)

Windows VST3 测试模块使用原生控制器和音频处理器验证公开增益参数。块起点写入影响四个单声道 Float32 采样。原生测试和 JavaScript、Python 参考宿主测试分别运行。 [原生探针](../sdk/cpp/README.md#windows-native-module-smoke-test)

Python 参考宿主也可用 JavaScript 和 Python 编码器生成的相同提案驱动实机 VST3 增益测试模块。Windows 测试在同一实际实例中检查 Apply、撤销及保留后续手动编辑。 [原生桥接](../examples/sdk/tools-editing/README.md#apply-the-same-request-to-a-live-vst3)

同一宿主驱动 VST3 测试模块及独立构建的 Portable DSP CLAP 增益。Windows 上相同请求的块起点即时值、原生读回、音频和撤销结果一致。精确读回会话拒绝 CLAP Float32 增益无法往返无损的百分比。 [VST3 与 CLAP 比较](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

一个 Python 参考项目会话向 JavaScript 提案客户端提供两个 Windows 测试模块，枚举获授权实例并共享项目修订。两个目标的 Preview、原生 Apply、读回与撤销均使用同一个带类型提案契约。这是同进程即时数值编辑参考。 [双实例示例](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

同一参考会话中的多个本地客户端获得权限限定的实例发现和请求回执。Windows 回放拒绝其他客户端的撤销、只读写入、过期编辑及断开后的操作。仍连接的客户端可继续编辑、读取和撤销。 [多客户端复现](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

双设备参考示例将发现、编辑与撤销权限绑定到 Project Sync 订阅，验证替换、重连、显式断开及项目关闭。Apply 或撤销在宿主串行控制路径中只发布一次。状态捕获失败会留下一个待发布修订，宿主无需再次写入实机插件即可发布。 [客户端连接与恢复](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

JSON 管道适配器会在分发前和写入前检查连接是否仍然有效。即使调用方只向管道提供连接状态，也会执行这些检查。缓冲区中尚有请求或确认途中断开时，参数值和修订号保持不变。断开前已提交的写入对新客户端仍然可见，旧回执和撤销项则仍归已关闭的连接所有。 [管道重放验证](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

Windows 保存项目参考示例从同一 OSTFP 检查点打开一个 VST3 和一个 CLAP。交错编辑后两套 SDK 解析出的绑定仍相同。最近一次撤销精确恢复先前 ZIP，含另一设备已保存状态；重开可恢复两台设备。 [共用检查点](../examples/sdk/tools-editing/README.md#save-both-devices-in-one-ostfp)

共享检查点也支持同一 Production 通道上的两个相同 VST3 产品实例。参考实现按通道和设备 ID 路由，拒绝两个实例指向同一保存设备，并在保存、撤销与重开时保持另一实例。 [同一产品双实例测试](../examples/sdk/tools-editing/README.md#save-both-devices-in-one-ostfp)

外部检查点检查器接受宿主签发的两个实例 ID，并记录各 ID 对应的角色供离线复查。在 Windows 上，独立 JavaScript 宿主验证了自定义 ID 在 Apply、重启和撤销过程中的表现，检查器拒绝了角色互换的记录。独立 DAW 的证据仍待补充。 [外部检查点回放](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

可选的 `--require-instance-scope` 检查宿主是否只列出获准的两台测试实例。JavaScript 检查点回放已通过。离线验证拒绝了初次发现以及撤销后重启时多出的实例。独立 DAW 的验证证据仍待补充。

修订版 6 检查点测试在 Windows VST3 与 CLAP 及 macOS AUv3 与 CLAP 的 CI 中均通过了保存、重新打开和撤销检查。独立宿主指南记录了路由、测试输入和证据要求。独立 DAW 的证据仍待补充。

修订版 2 在打开及每次重启后记录当前连接获准查看的实例。检查器在发送请求前将格式与产品身份同参数目录核对。Windows 的 JavaScript 证据复查拒绝重复 ID、目录不匹配和重启前后替换产品。修订版 1 的报告沿用原重放顺序。 [证据复查](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

重新构建的 Windows VST3 与 CLAP 原生参考实现使用 `--require-saved-ostfp` 通过了修订版 2 的发现、PCM 与 OSTFP 复查。此模式要求每个阶段都有观测数据，并检查首次 Apply 是否改变归档身份且只推进一次存储修订。此前的 macOS AUv3 试验通过了修订版 2 复查。独立 DAW 尚未验证。 [证据复查](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [macOS 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47585811976/job/145880439336)

Windows 分发 CI 使用固定版本的 Steinberg VST3 与 CLAP 接口构建原生模块，验证严格检查点配置并保留 `windows-tools-checkpoint`。本地相同的 Visual Studio Release 构建通过了双路 PCM、已保存 OSTFP 及四个二进制文件身份的核验。macOS 通过了严格的 AUv3 检查点验证。 [Windows 回放](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [macOS 测试](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47586323707/job/145882077366)

托管 Linux 复查核对 Windows VST3/CLAP 和 macOS AUv3 产物、报告中的源提交及检查器身份。两份报告均通过 `--require-device-bindings`。Windows 测试在产品 ID 不变的情况下，拒绝重启后缺失、重复或互换的保存设备。独立 DAW 的证据仍待补充。 [托管 CI 设备绑定检查](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47587740191/job/145887014969) · [证据验证](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

共享会话先从下一个外部检查点恢复两台设备，再发布新视图。原生测试令第二台设备恢复失败，观察到回滚且没有通知，然后验证重试成功。 [多设备重载](../examples/sdk/tools-editing/README.md#reload-an-external-multi-device-save)

在 Windows VST3/CLAP 和 VST3/VST3 回放中，竞争进程在两台设备的原生恢复之间保存更新的 ZIP。实时状态回滚且不发布，重新打开的会话从已先行提交的持久化修订继续编辑。 [重载期间的保存竞争](../examples/sdk/tools-editing/README.md#reload-an-external-multi-device-save)

若一台设备拒绝恢复保存状态且第一台设备拒绝回滚，参考实现会关闭会话。Windows 测试验证订阅、直接本地读取、提案、撤销及历史回执的权限均被撤销。新实例恢复已持久化 ZIP 后继续编辑。 [回滚失败](../examples/sdk/tools-editing/README.md#reload-an-external-multi-device-save)

两个原生增益测试模块都可在 Windows 的新实例中恢复自身记录的状态。参考测试核对原生回读、渲染采样、原始字节，并验证拒绝无效或外来的状态。测试使用独立的临时文件。 [状态恢复](../examples/sdk/tools-editing/README.md#restore-state-in-fresh-instances)

双格式参考测试生成一个包含两种原生状态的 OSTFP。JavaScript 与 Python 重新打开设备链并解析声明的状态绑定，随后 Windows 在新实例中恢复。在原生恢复前检查绑定互换、绑定缺失及包成员被修改的情况。 [OSTFP 状态回放](../examples/sdk/tools-editing/README.md#restore-state-in-fresh-instances)

TypeScript 与 Python 可在带一份 Production 文档的 OSTFP 2.0.0 中暂存对独占绑定的 VST3、CLAP 或 AU 状态的替换。Windows 原生参考测试替换 VST3 状态、保留 CLAP 状态和无关 WAV，并在新实例中恢复两种状态。macOS 测试替换两个同产品 AUv3 实例之一的状态后，两个 SDK 生成相同 OSTFP，并在新进程中核对选定参数和 PCM。 [参数与错误码](../sdk/API_REFERENCE.md#replace-saved-plug-in-state) · [macOS 原生回放](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47562233292/job/145805911324)

Windows 参考测试使用现有 SQLite 检查点存储，覆盖预备撤销、持久化保存回执与竞争写入。回滚日志与 WAL 重新打开后得到相同字节。另一进程可撤销已确认的编辑，过时的保存或撤销请求会保留之后的检查点。 [保存与撤销示意图](../examples/sdk/tools-editing/README.md#save-and-undo-with-a-competing-writer)

JavaScript 与 Python 的 Project Sync 参考宿主回放八个原生状态检查点。CLAP 保持选中时，编辑器刷新获准查看的 VST3 值。在同一进程内验证了缩小范围及拒绝过期通知。 [插件视图回放](../examples/sdk/tools-editing/README.md#refresh-authorized-plug-in-views-in-another-tool)

乐曲编辑比较通过标准输入输出和原生 VST3 提案接口验证独立 OSTF 与 OSTFP。独立的 JavaScript 和 Python Project Sync 示例保留所选 Note，在修订 2 发布新和声并在修订 3 撤销。 [乐曲编辑与后台和声示例](../examples/sdk/tools-editing/README.md#compare-score-edits)

Windows VST3 ABI 探针在两个运行中的测试 Tool 实例中回放各 SDK 导出的参数视图。它拒绝旧修订应答及范围缩小前的通知。重复通知和被拒绝的写入不产生额外快照。 [原生回放](../examples/sdk/tools-editing/README.md#replay-the-parameter-views-through-vst3)

TypeScript 与 Python 解码类型化参数目录草案。共享用例覆盖数值、布尔值、选项、有效权限、修订及无效目录。Windows 参考测试用两个 SDK 在 Apply 前后及撤销后读取 VST3 与 CLAP 增益。布尔值和选项的即时写入各有原生试验。macOS 使用 Apple Multichannel Mixer 验证即时增益编辑及 OSTFP 打开值的恢复。样本 375 的计划变更被接受，PCM 从样本 376 开始渐变。AU 逐采样精确阶跃、第三方 AU、调制 仍待验证。 [参数目录](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) · [macOS 测量](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47559121591/job/145796031956)

共用的 Python 参考宿主可以应用和撤销布尔及选项编辑。原生适配器转换数值，客户端发送 JSON 布尔值或目录选项 ID，无需单位。Windows 的 VST3 和 CLAP 参考测试通过 JSON 管道验证两种类型的回读、回执重试和撤销。

AUv3 参考测试通过在适配器中映射已知增益值，检验相同的两种离散编辑类型。运行 AU 参数树检查器时，请传入 `--discrete` 和已编译的探针。回放测量两个实例的输出，验证撤销，并在新实例中恢复编辑后的状态。

保存回放使用同一插件产品的两个实例测试布尔和选项编辑。宿主将编辑后的设备状态保存到 OSTFP，经 Project Sync 发布带类型的值，并在新实例中重开两个设备。撤销恢复原始 OSTFP 的字节。另一设备、乐曲文件及源 WAV 的字节在编辑过程中保持不变。

保存回放还会在第一个宿主等待确认时，由第二个宿主提交另一设备的编辑。第一个提案因过期被拒绝，且不留下回执或原生写入。显式同步后，先保存的 OSTFP 与带类型的 Project Sync 视图一致。使用旧修订号撤销时，先保存的归档保持原样。

参考测试还会检查写入原生插件后的保存冲突。如果第二个宿主先保存，原宿主将精确还原插件状态并保留当前的 Project Sync 视图。失败的编辑没有应用回执，也没有可用的撤销记录。显式同步后会载入先保存的状态。

参考测试模拟插件适配器载入已保存状态后报告失败。宿主恢复先前的实时状态并保留已发布的修订。重试成功后会载入已保存状态，并发布一个新修订。

如果原生恢复期间第二次保存超越了正在载入的带类型检查点，参考宿主会恢复之前的实时状态并保留当前 Project Sync 修订。重新打开时，会载入最新保存的归档并在新会话中发布恢复的带类型值。

如果原生恢复与回滚均失败，参考宿主会关闭受影响的工程会话。现有目录和编辑客户端失去访问权限，现有 Project Sync 订阅也无法继续读取。新会话可以载入最后一次提交的 OSTFP。

会话关闭后，之前连接的 JSON 管道客户端会收到空的实例列表和 null 目录。预览、应用、查询回执和撤销均被拒绝。返回值沿用已发布的输出模式。

应用或撤销保存失败可能留下已暂存的原生插件更改。如果原生设备无法回滚，参考宿主会返回 reopen-required，关闭客户端和 Project Sync 的访问，并允许新会话载入最后一次提交的 OSTFP。

在写入原生设备后撤销客户端的写入权限也可能需要回滚。如果回滚失败，同样关闭会话并返回 reopen-required。

MCP 保存回放在应用中断且无法回滚后重启宿主进程。重新打开的会话读取最后一次提交的 OSTFP，没有找到中断写入的成功回执，并拒绝发往已关闭会话的提案。为新会话创建的提案可以基于同一个已提交归档进行保存和撤销。

中断的撤销具有独立的持久回执标识。撤销未提交时，重新打开的宿主保留此前的应用及其保存检查点。应用回执仍留在存储中，但新连接没有已关闭 MCP 会话中的两个请求 ID。

已保存的应用在回复到达前可能被后续保存超越。MCP 参考实现保留两次保存各自的精确持久回执。如果过期的原生设备状态也无法回滚，客户端需要重新打开。撤销此前的应用无法覆盖更新的检查点。

如果恢复要求重新打开工程且原生回滚成功，参考实现会保留最后发布的目录，并拒绝该工程内所有实例的新写入和预览。重新打开后，客户端可以读取最新检查点并根据当前修订创建提案。

离线检查器核对外部宿主的 MCP 重新打开跟踪及两个阶段导出的 OSTFP。Windows 参考证据覆盖 SQLite 回滚日志和 WAL。

同一个离线检查器也可核验原生回滚无法恢复后关闭的 MCP 会话，包括被撤销的请求和重新打开后的胜出归档。

外部 MCP 检查器区分有新的胜出保存和中断保存从未提交的情况。后者会将阻止后与重新打开后的 OSTFP 同单独导出的编辑前文件核对。

可选的 MCP 重试证据核验新会话中的应用与撤销回执、仅目标设备的保存状态发生变化，以及精确恢复重新打开后的 OSTFP。

外部重试检查器还验证应用前后所有无关 OSTFP 成员的字节完全一致。

原生状态重试检查还验证 Manifest 与 Production Session 的变更仅限于目标状态的校验值和字节长度，以及更新后的文档校验值。

两个 SDK 都可在原生调度前检查类型化提案。共享调用方比较 23 个即时判定与 26 个块范围判定，包括权限优先级、过期目录、类型化值与帧边界。 [SDK API](../sdk/API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal) · [参考测试](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

宿主直接构造请求时，修订号必须是数值 1。两个 SDK 都会对布尔修订号返回 `invalid-proposal`。

macOS 参考测试在同一进程注册带分组参数树的 AUv3 子类。Node.js 中的 TypeScript SDK 与 Python 以低 32 位相同但整体不同的两个参数地址生成等价即时提案。应用并撤销 Node.js 对地址 `9007199254740993` 的编辑后，地址 `1` 不变。参考试验覆盖已注册测试单元的即时控制。 [macOS 测试](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47560386833/job/145800053616)

两个原生 AUv3 测试实例使用相同产品、ID 与打开值。参考宿主拒绝发往另一实例的即时提案，并隔离编辑回执和撤销。目标实例的离线 48 kHz 单声道 Float32 输出反映 Apply 与撤销。预览期间及另一实例的 PCM 保持不变。 [双实例回放](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47561031584/job/145802106374)

同一个 OSTFP 中，两个面向不同设备的 Production 初始点使用相同的完整 AUv3 地址。参考测试更新其中一点、重开包，并在撤销后显式重新应用 25% 的值。只有绑定实例的离线输出随之变化。 [OSTFP AUv3 回放](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47561401633/job/145803270777)

macOS 的独立试验捕获已注册 AUv3 单元的二进制文档状态，并读取绑定 OSTFP 成员的精确字节。在新进程恢复后，重现了保存的参数与目标实例的 PCM。外部 AUv3 插件及状态迁移尚未验证。 [AUv3 原生状态回放](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47561739861/job/145804337211)

共享保存宿主使用 SQLite DELETE 和 WAL 应用与撤销 AUv3 编辑。独立 SQLite 连接核对更新后的工程及撤销后与原始归档逐字节相同。Project Sync 准备视图时检查双路原生 PCM。提交前中断会保留已提交的字节与音频；提交成功后响应丢失可通过持久化回执恢复，重放同一请求不改变已提交修订或 PCM。 [AUv3 SQLite 回放](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47563320967/job/145809342418)

AUv3 的 MCP 保存试验通过同一连接操作可写混音及其只读副本。试验检查拒绝编辑时没有回执、跨检查点时副本保持一致，并在宿主两次确认时核对 PCM。本地模拟增益和托管 macOS 原生试验均通过，包括精确恢复 OSTFP、PCM、在授权范围内找回回执与重开。 [AUv3 原生 MCP 证据](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47630174612/job/146020665501) [AUv3 MCP 测试](../../../../examples/sdk/tools-editing/check_saved_au_mcp.py)

独立的 MCP 标准输入输出客户端在 SQLite 提交后取消 AUv3 Apply 与撤销的响应，并在同一连接找回两个结果。撤销一台设备的权限后，其旧回执不可用，另一台仍可见。新打开的项目不继承已关闭连接的回执或撤销记录。回放验证归档身份与原生 PCM。 [AUv3 MCP 回放](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47564082507/job/145811765690)

专用 AUv3 增益测试在帧 188 和 375 渲染两个已保存的阶跃点，与协商块的全部 512 个样本匹配。Node.js 客户端使用 TypeScript SDK 构造提案。离线宿主只允许渲染该块一次，确认后重新检查授权并拒绝无效的阶跃列表。Apple Multichannel Mixer 对已调度的增益事件表现出平滑过渡。 [AUv3 协商离线阶跃](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47565610749/job/145816567105) · [Apple 混音器测量](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47559121591/job/145796031956)

下一个 AUv3 离线块以原生参数树回读的 50% 为提案基准，拒绝过期的 75% 输入。两个 TypeScript 提案与全部 1024 个样本匹配，包括跨块的四个阶跃位置。独立的速度变化测试验证样本 511 和 512 的相邻阶跃，并拒绝舍入后落在同一样本的 Source Tick。 [连续 AUv3 块](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47566064106/job/145817965317) · [边界回放](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47566815528/job/145820330487)

专用 AUv3 测试还在两个离线块之间处理了从帧 508 至 516 的原生增益斜坡。在负责离线处理的线程上刷新测试缓存后，全部 1024 个 PCM 样本及参数树最终回读值匹配。通用类型化自动化提案仍传递离散点。 [AUv3 原生斜坡](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47567459244/job/145822365727)

AUv3 测试读取已保存的线性 Production 轨道，并转换为原生离线斜坡。在块边界及块内发生速度变化时，均核对两台设备的输出与 1024 个样本。探针在调度前验证两个条目，拒绝重叠斜坡或块外起点。非整数采样位置的端点不在验证范围内。 [块边界速度拆分](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47568344087/job/145825181873) · [块内速度拆分](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47568799687/job/145826598408)

TypeScript 与 Python 检查已签发块上单独协商的草案斜坡操作。共享用例覆盖数值参数的显式权限、时长、重叠及与阶跃提案的兼容性。参考宿主确认后复查请求，且每个处理授权仅使用一次。Windows 用模拟处理器回放三个已保存的增益方案。macOS AUv3 试验接受通用提案，并核对每个方案的全部 1024 个样本。其他原生试验拒绝在确认时撤权后的调度，也拒绝下一块中在活动斜坡终点前开始的阶跃或斜坡。在这一阶段，定时渲染授权仅在离线参考宿主内部使用。 [斜坡操作草案](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#linear-ramps-in-an-issued-block) · [原生通用提案回放](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47569769465/job/145829663450) · [撤权回放](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47569976619/job/145830331465) · [跨块预约](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47570284976/job/145831312430)

可选的本地管道和 MCP 路径签发带范围及时间约束的块，先预览，再经宿主确认后渲染。macOS AUv3 试验通过标准输入输出验证发现与失效。后续原生试验通过 MCP 核对 512 个 PCM 样本，并拒绝错误实例及重复执行。Windows 原生 VST3 与 CLAP 经本地管道核对帧 1 和 3 的变化及最终 25% 增益，并拒绝未授权连接和重复执行。证据仅覆盖参考插件的离线处理。 [定时发现与渲染](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#reference-timed-offer-discovery) · [AUv3 原生发现](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47571099333/job/145833858263) · [AUv3 原生渲染](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47571709281/job/145835811385) · [VST3 与 CLAP 回放](../../../../examples/sdk/tools-editing/check_native_automation.py)

独立的 MCP 标准输入输出进程验证 Windows 原生 VST3 与 CLAP 的阶跃测试。二者都以 48 kHz 渲染四帧供试听，返回保持增益并拒绝重复使用授权。VST3 检查单声道，CLAP 检查左右两声道。 [MCP 阶跃回放](../../../../examples/sdk/tools-editing/check_timed_step_mcp.py)

参考渲染授权和结果带有 PCM 采样率、帧数、通道数及排列方式。Windows 原生 MCP 测试验证单声道和平面式立体声结果，macOS 验证 AUv3 单声道。本地测试还验证了交错立体声和拒绝无效 PCM。定时管道描述符与 MCP 注册表公布相同的输出模式，Windows VST3 和 CLAP 客户端据此验证实际原生响应。 [PCM 契约](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#reference-timed-offer-discovery) · [AUv3 元数据与 PCM](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47572640777/job/145838740860)

定时 PCM 超出响应上限时，参考实现返回限量且仅当前连接可访问的快照。Windows 与 macOS 的 MCP 测试重组了合成立体声结果的全部 768000 字节并核对 SHA-256。取消已完成的渲染响应后，通过实例 ID 和块 ID 恢复原始音频描述而无需再次渲染。本地用例覆盖拒绝其他连接、权限撤销、过期及重复范围读取。macOS 原生 AUv3 在 96 个块中渲染 49152 个单声道帧，取消响应后取回全部 393216 字节。第二个实例保持原增益。 [分块 PCM 契约](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#pcm-that-exceeds-the-inline-limit) · [长音频原生回放](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47574272185/job/145843937062)

外部 MCP 参考测试还在没有插件宿主的情况下运行已安装的 Portable DSP C ABI。Windows 与 Linux 对 48000 帧试听数据应用两次固定增益阶跃，取回全部 768000 字节的交错立体声，核对摘要并拒绝重复执行。 [Portable DSP 试听回放](../../../../examples/sdk/tools-editing/check_timed_audio_mcp.py) · [Linux 验证](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47574815923/job/145845614831)

宿主侧斜坡回放使用独立 C++ GainTimeline 示例。Windows 与 Linux 以 511 和 512 帧的处理块检查相邻斜坡，并在取消 MCP 响应后验证全部立体声 PCM 字节。独立测试还比较 1、257、1024 和 48000 帧。适配器将 OSTF 中保持起始值的帧映射到 Portable DSP 的首个插值帧。 [独立斜坡示例](../../../../sdk/portable-dsp/examples/standalone/render_gain_timeline.cpp) · [Linux 块大小验证](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47575605533/job/145848084822)

Portable DSP ABI 1 提供有状态的可选交错增益斜坡。Windows 和 Linux 上使用已安装 ABI 的 C 测试验证跨块斜坡、拒绝输入时音频和状态不变、空输入及重置。Windows Python 绑定检测四个可选符号。新 C ABI 以 511 帧分块完成 MCP 试听渲染，取消响应后取回全部 768000 字节的立体声 PCM。固定增益动态链接测试仍在新旧共享库上通过。 [C 增益斜坡](../sdk/portable-dsp/README.md#carry-a-gain-ramp-across-c-audio-blocks) · [Python 增益斜坡](../sdk/portable-dsp/README.md#carry-a-gain-ramp-across-python-audio-blocks)

在 Windows 上，同一个用于测试有状态处理的历史 C 可执行文件分别使用原版和替换版 ABI 1 库运行。其断言覆盖有状态增益、延迟、平面布局滤波器、压缩器侧链、前瞻限幅器和正弦波音色处理。 [ABI 替换步骤](../sdk/portable-dsp/README.md#call-fixed-gain-through-the-c-abi-preview)

可选的平面式 C 入口对每个声道接收输入和输出缓冲区。Windows 和 Linux 验证原位写入与独立输出混用，以及从交错输入延续的斜坡。无效重叠或声道数不符时，样本与斜坡历史均保留。Windows Python 包装层直接借用可写 Float32 平面，也处理平面符号不可用的情况。参考 MCP 路径在取消响应后取得 768000 字节平面 PCM。 [C 使用方](../../../../sdk/portable-dsp/examples/c-api/main.c) · [Python 使用方](../../../../sdk/portable-dsp/examples/c-api/test_portable_dsp_gain_smoother.py)

定时 MCP 参考实现的 C ABI 渲染器也接受宿主提供的立体声信号。`--dsp-vary-input` 测试为每个声道使用不同的重复信号，包含静音及正负振幅。Windows 和 Linux 对两种排列分别逐样本核对取回的全部 768000 字节与预期增益。 [定时 MCP 参考](../../../../examples/sdk/tools-editing/check_timed_audio_mcp.py)

四种语言的阅读版也记录了 Windows VST3 和 CLAP 在 Apply 前、Apply 后及撤销后的目录回放，涵盖限定于调用方的回执及原生 Project Sync 视图。 [类型化目录回放](../examples/sdk/tools-editing/README.md#read-a-typed-parameter-catalog)

Python 参考宿主从两个 SDK 收到相同字节的类型化提案，将一个已确认的数值提案路由至 Windows VST3 或 CLAP 增益。适配器提供相同的当前快照与比较后写入接口。拒绝未公开 ID、错误单位、已撤权请求与过期重放，并检查实际音频与撤销。 [原生回放](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

Windows VST3 与 CLAP 参考适配器还公开注明来源的增益语义及百分比单位。客户端在获准的目录中发现该条目，并为返回的 ID 提议编辑。两个 SDK 的目录在 Apply 前、回读后和撤销后均一致。该映射用于试验。 [语义发现示例](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

同一回放在一个工程中找到两个语义匹配且可写的项。参考客户端在选定实例前不生成提案，两台设备原生状态与修订保持不变。只读客户端和无权访问选定设备的客户端也不生成提案。 [多设备示例](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

参考回放对两台实时插件模拟预览后及适配器调度时的目录修订变化。拒绝过期修订和从授权目录移除的标识符。读取刷新后的目录后，客户端可应用并撤销编辑。 [目录刷新回放](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

在编辑确认后模拟重新映射也会拦截旧撤销，且不发生原生写入或工程修订变化。新编辑拥有自己的撤销记录，可在两种格式中精确恢复该次编辑前的原生状态。 [重新映射后的撤销](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

Windows CLAP 参考测试在恢复状态时观察到实际的仅值重扫回调。重读授权目录不会改变其修订，基于先前值的提案被拒绝。新的 Apply 与撤销可恢复召回的状态字节。 [CLAP 重扫回放](../examples/sdk/tools-editing/README.md#clap-value-rescan)

Windows CLAP 元数据专用测试在标签变化时发出信息和值的合并通知。重读描述符会推进授权目录修订，工程修订和值保持不变。旧提案被拒绝，随后的仅值通知不改变目录修订。 [CLAP 元数据回放](../examples/sdk/tools-editing/README.md#clap-metadata-rescan)

Windows VST3 专用测试使用原生标题变化回调驱动同一共享目录路径。参考试验验证新标题、拒绝旧提案，并在进行新编辑并撤销后确认精确恢复原生状态。 [VST3 元数据回放](../examples/sdk/tools-editing/README.md#vst3-metadata-rescan)

两个原生元数据测试还共享一个参考工程。每个标题回调只使自身目录失效，另一设备的已预览提案仍可应用。确认编辑会推进共享工程修订。 [多设备元数据回放](../examples/sdk/tools-editing/README.md#multi-metadata-rescan)

项目参考实现公开订阅范围内的目录轮询。VST3 和 CLAP 的实际标题变更只送达具有目录读取权限的客户端，并未发布 Project Sync 修订。替换绑定会关闭旧轮询，重连从新的授权基准开始。 [目录轮询回放](../examples/sdk/tools-editing/README.md#multi-metadata-rescan)

若目录轮询期间无法读取设备，参考实现保留上一次成功读取的基准，恢复后返回尚未交付的变更。即使进行中的读取失败，权限撤销仍优先。 [目录轮询恢复](../examples/sdk/tools-editing/README.md#multi-metadata-rescan)

阅读指南区分两种情况：CLAP 恢复只改值且保留两种修订；元数据或标题回调仅推进通知来源设备的目录修订。 [原生通知检查](../examples/sdk/tools-editing/README.md#clap-value-rescan)

无法准确回读原生值时，CLAP 试验拒绝已确认的 25.5% 类型化提案。预览接受位于公开范围内的该值。原生拒绝会保留已确认的 25% 增益、修订、状态字节和可用的撤销。 [原生精度用例](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

类型化提案参考宿主在一个会话中保留已确认 Apply 的回执。Windows 上两种插件格式对获准且字节完全相同的重试返回原回执，撤销后也如此。复用 ID 但提案字节不同会冲突，撤权将阻止找回回执。Windows 回放让首次原生写入等待两个额外请求到达，两个适配器均只提交一次 Apply 并保留一个撤销。 [回执示例](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

参考宿主按本地调用方范围隔离回执。Windows VST3 与 CLAP 验证同一请求 ID 可独立使用、拒绝只读或已撤权调用方，并在两次各自的编辑后精确撤销。范围句柄仅在进程内有效。 [调用方范围示例](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

Python 参数绑定将调用方访问权限关联到 Project Sync 订阅。Windows VST3 和 CLAP 测试验证解绑、替换订阅及关闭工程都会撤销旧参数路径的权限。首个客户端解绑后，第二个客户端的订阅和回执仍可使用。 [关联订阅示例](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

VST3、CLAP 和 AUv3 参考客户端共用即时数值回放，涵盖发现、拒绝错误目标、预览、Apply、找回回执和撤销。Windows 验证原生回读、另一设备状态不变及每个目标恰好两次原生写入，并覆盖独立 JSON 管道进程。macOS 的进程内与独立 JSON 管道 AUv3 回放均核对了 Apply 前后及撤销后的目标和另一设备 PCM。 [共享客户端回放](../../../../examples/sdk/tools-editing/immediate_parameter_replay.py) · [macOS AUv3 验证](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47579210436/job/145859536667)

本地 JSON 管道客户端验证返回的目录，共享回放在 Apply、找回回执和撤销期间核对两个实例的工程修订及可读值。Windows VST3/CLAP 与 JavaScript 参考回放均通过。JavaScript 回放接受额外不可读描述项，并拒绝泄露其值或报告另一实例过期修订的注入响应。macOS 原生 AUv3 与 MCP 回放也通过目录和修订检查。 [外部宿主检查器](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [macOS 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47623283800/job/145998982667)

发现前，即时编辑管道检查器借助 SDK 在宿主公告的提案能力中协商修订 1 和类型化编辑操作。本地参考试验在读取目录前拒绝不支持的修订、缺失的操作、不同的目标与不可用的前置能力。JavaScript 和 Windows 原生测试模块通过同一发现检查。托管 macOS 作业通过了更新的外部试验与原生 AUv3 用例。 [操作协商与回放](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [macOS 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47623560697/job/145999834785)

可选的跨格式即时编辑草案规定宿主侧契约，声明支持某插件格式需要原生证据。参考证据覆盖所列测试范围内的 VST3、CLAP 和 AUv3。外部管道检查器还可测试同一连接下两个增益可读但仅一个可写的情况。在 Windows 上，只读 CLAP 拒绝预览和 Apply，不产生回执、修订变更、原生写入或确认请求，并在 VST3 编辑与撤销期间保持精确原状态。macOS CI 中的原生 AUv3 回放使用两个实例，其中一个只读，并核对撤销前后的双路 PCM。外部检查器在协商前使用 SDK 验证宿主能力声明，拒绝不完整或超限的响应、重复 JSON 键和非 JSON 数值常量。 [AUv3 原生证据](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47629092352/job/146017228033) 独立 DAW 运行仍待验证。 [跨格式即时编辑配置](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#cross-format-immediate-edit-profile) · [混合权限回放](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

一个参考会话可将即时编辑路由至两种不同原生插件格式中的任一个。Windows VST3 与 CLAP 和 macOS AUv3 与 CLAP 回放分别将设备 PCM 同其参考样本比较，并验证预览、Apply、重试与撤销期间另一设备的状态精确保留。Windows 组合还通过本地 JSON 管道测试，在批准时及独立客户端退出后采集原生 PCM。macOS JSON 管道试验已接入 CI。 [混合格式原生回放](../../../../examples/sdk/tools-editing/check_mixed_native_parameter.py) · [macOS 进程内结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47651053669/job/146086954271)

Windows MCP 标准输入输出回放也在同一连接测试可写 VST3 和可见的只读 CLAP。只读侧预览与 Apply 均被拒绝且没有回执。在 VST3 Apply 和撤销过程中，CLAP 目录值和原生状态始终不变。 [MCP 测试](../../../../examples/sdk/tools-editing/check_parameter_mcp.py)

macOS AUv3 与 CLAP 组合通过了即时 JSON 管道回放及独立的 OSTFP 检查点试验。保存测试在进程重启和撤销后核对每台设备的 PCM 与稳定的保存设备绑定。作业在发布证据前重新验证所记录的检查点和测试模块身份。 [macOS 保存回放](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47651632199/job/146088777144) · [保存参考适配器](../../../../examples/sdk/tools-editing/au_clap_checkpoint_adapter.py)

Windows 原生 MCP 回放还在宿主确认 VST3 Apply 和 CLAP 撤销时撤销写权限。两项操作均被拒绝，重试不会再次提示确认。被拒绝的撤销之前已经提交的 CLAP 编辑保持精确原生状态，两个目录均仍可读取。 [MCP 测试](../../../../examples/sdk/tools-editing/check_parameter_mcp.py)

支持保存的参考宿主在准备原生变更后、提交检查点前重新核对有效读写权限。Windows 实际 VST3 与 CLAP 的 MCP 回放在 SQLite 回滚日志及 WAL 下验证了准备阶段撤权会拒绝编辑、回滚原生状态并逐字节保留 OSTFP。恢复写入权限后仍可完成撤销。 [MCP 保存回放](../../../../examples/sdk/tools-editing/check_parameter_mcp_saved.py)

Windows 原生保存回放还在持久化的撤销计划已存在、对应保存回执尚未生成时撤销写入权限。独立 SQLite 读取方验证计划本身不能提交撤销。若工程修订不变，恢复权限后同一请求可提交，且回执与准备好的操作一致。 [MCP 保存回放](../../../../examples/sdk/tools-editing/check_parameter_mcp_saved.py) · [Windows DELETE 与 WAL 证据](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47631180097/job/146023848553)

Windows VST3 与 CLAP 经 JSON 管道及 MCP 找回已完成的撤销，并用原工程修订和请求 ID 重试。响应及工程修订与首次撤销一致，宿主不会再次请求批准或写入。macOS AUv3 的 JSON 管道回放也通过了同一撤销重试。 [MCP 客户端回放](../../../../examples/sdk/tools-editing/check_parameter_mcp.py) · [macOS AUv3 验证](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47579490334/job/145860427208)

外部管道检查器接受调用方提供的宿主可执行文件及参数。Windows 使用启动的原生 VST3/CLAP 测试模块验证按语义 ID 自动发现增益和显式指定公开 ID。独立 JavaScript 宿主使用 TypeScript SDK 和内存增益渲染器。每次写入后双路 Float32 PCM 匹配，每台设备记录两次写入，同时 Python 客户端检查回执及撤销。独立 DAW 的原生音频和持久化仍需另行验证。 [外部宿主说明](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

JavaScript 宿主检查点测试在发布每次编辑前保存内部 JSON 快照。Windows 与 macOS 在 Apply 和撤销后用新进程核对增益及 PCM，验证变更前拒绝保存、拒绝过期提案及会话结束导致回执失效。检查器也接受外部适配器命令并发现其工程及参数身份。Windows 另用不同工程 ID、两个不同增益 ID 与不同起始修订验证此入口。 [检查点回放](../../../../examples/sdk/tools-editing/check_parameter_checkpoint.py) · [macOS 验证](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47580689410/job/145864194431)

AUv3 检查点适配器将外部检查器接入 SQLite 存储的 OSTFP，重开时启动新 Project Sync 会话，并在每次保存成功及重开时报告 PCM。macOS 验证两个原生 AUv3 实例、拒绝旧会话请求及逐字节恢复 OSTFP 的撤销。Windows 使用替代 DSP 验证存储与协议，包括直接比较保存失败后的 PCM。 [AUv3 适配器](../../../../examples/sdk/tools-editing/au_parameter_checkpoint_adapter.py) · [macOS AUv3 原生验证](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47581791624/job/145867670213)

Windows 也验证了实际 VST3 与 CLAP 使用 SQLite 支持的 OSTFP。原生探针为 VST3 单声道与 CLAP 双声道各公开四帧 Float32 渲染结果。外部检查器核对重开、Apply 和撤销后的 PCM；适配器确认拒绝保存后 PCM 不变，撤销后的 OSTFP 逐字节一致。 [VST3 与 CLAP 检查点适配器](../../../../examples/sdk/tools-editing/vst3_clap_checkpoint_adapter.py)

检查点检查器在所有检查通过后可写入 JSON 证据。Windows 核对 VST3/CLAP 已记录的协议响应、PCM、文件身份及原生适配器的 OSTFP 身份，也核对 JavaScript 测试的检查点文件身份。失败运行不生成报告，并保留已有报告。 [检查点证据检查器](../../../../examples/sdk/tools-editing/check_parameter_checkpoint.py)

离线证据回放使用相同的测试预期，无需启动宿主。Windows 验证 VST3/CLAP 与 JavaScript 报告，并拒绝更改的请求、响应、PCM、检查点身份、阶段顺序及不匹配的输入文件。macOS 验证原生 AUv3 证据生成。 [macOS 证据生成](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47582947717/job/145871365846)

严格检查点证据要求每个持久化阶段之后均有非空保存文件，并且保存失败的目标路径不存在检查点。直接输出 OSTFP 时，将保存文件身份与最后报告的归档身份核对。Windows 验证了实际 VST3/CLAP 的 SQLite 保存证据，以及用模拟报告进行的直接文件离线验证。 [检查点回放](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

Windows 原生 VST3/CLAP 适配器还完成了直接文件保存的实际回放。核对相邻 SQLite 日志后从 OSTFP 文件恢复插件状态，并拒绝被更改的归档或缺失日志。此测试仅用单一写入方，独立 DAW 的实测尚未进行。 [直接文件保存回放](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

直接文件试验可以显式恢复中断的发布，条件是现有文件与记录中的前一版本完全一致，且日志持有当前保存修订的回执。Windows VST3/CLAP 验证 Apply 提交后中断的恢复、目标回读及另一设备 PCM 不变。专项测试也验证提交前中断及拒绝替换无关字节。 [恢复选项](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

Windows 原生撤销回放在日志提交撤销后中断文件替换。显式恢复后，两路 PCM 与编辑前的 OSTFP 均精确恢复。新会话拒绝旧提案，并启用新的回执范围和撤销历史。 [撤销中断回放](../../../../examples/sdk/tools-editing/test_direct_checkpoint_publication.py)

AUv3 参考适配器公开相同的直接文件和恢复操作。macOS CI 通过 AUv3 直接文件及撤销中断回放，Linux CI 将两个平台的直接文件报告与各自的 SQLite 报告一并复查。 [检查点结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47605368621)

在单写入方试验中，已提交回执与尚未发布的暂存文件匹配时也可恢复中断的首次发布。Windows 和 macOS CI 恢复了插件的原始 PCM。暂存不匹配、暂存未提交或首次成功发布后删除文件时均拒绝恢复。 [首次发布 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47605665560)

外部检查点回放可按公开参数 ID 为每个宿主实例选择可读写的百分比增益。Windows 验证无语义标签的 JavaScript 测试模块及明确指定 ID 的原生 VST3/CLAP 模块的实时与离线回放。检查器拒绝互换的值及配置实例范围外的 ID。 [外部检查点回放](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

类型化保存参考试验修改运行中设备的一个数值，将原生状态保存到 OSTFP 后再发布 Project Sync 视图。Windows VST3 和 CLAP 均验证观察方的已保存增益及撤销后 ZIP 逐字节一致。预览、拒绝和重试获取回执不发出新通知。 [保存编辑示例](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

四种语言的 Tools 编辑指南记录参考编辑及外部 DAW 的九步流程。阅读版生成器在四种语言中保留证据字段名和示例命令。检查器测试以测试适配器核对证据范围与已保存工程证据。独立 DAW 的结果需要在真实宿主运行。 [外部 DAW 流程](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

Windows 上的 SQLite 参考测试可保留原生 VST3 描述符、请求和提案，并与已提交的编辑核对。同一流程也可验证有状态 VST3 和单音符选择。 [外部 DAW 验证步骤](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

也可从现有 DAW 导出目录导入 Project Sync 证据。检查器使用同一测试样例验证跟踪、已保存的 OSTFP 和捕获的通信数据，并在报告中记录捕获模式。 [外部 DAW 验证步骤](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

编辑配置验证工具可保留请求、提案、已保存项目、重新打开的乐曲和最终导出。离线验证将记录的字节与指纹对照，并从这些文件重新检查编辑结果和最终状态。 [外部适配器验证记录](../examples/sdk/tools-editing/README.md#run-a-third-party-host-adapter)

编辑配置检查工具在运行时和离线模式下都会核对各用例的预期请求与提案，包括音符顺序和选区、绝对 Source Tick、和声范围边界以及故意构造的无效提案。

编辑配置的可选预览用例会将有效候选项目与预期编辑比较，并核对持久化项目与报告的 Tool 撤销深度在取消过程保持不变。用例覆盖 Core 和 OSTFP。

编辑配置的可选用例在应用前记录候选项目与工作项目，再检查保存和重新打开的乐曲以及撤销。预览时的撤销深度与起始深度比较，并独立于之后应用和撤销的计数。

SDK 分发 CI 在 Linux、Windows 和 macOS 上运行 Editing Profile 的标准输入输出测试，并启用两项预览检查。独立的 Linux 作业离线复查三个系统的报告和导出结果。

在可选的启动前声明测试中，两个参考宿主会在请求提案前拒绝新增未声明操作的运行时描述符。对照测试验证合规的能力收窄仍允许应用和撤销。

Editing Profile 的可选预检用于评估拟议的收窄规则，无需启动工具即可检测新增修订版本、新增操作和目标组合、放宽的宿主要求及重复组合。

Editing Profile 标准输入输出测试保留支持修订版本 1 的启动前声明，以及撤回该版本的运行时描述。两个参考宿主都必须停止发送请求并保留 Core、OSTFP 和撤销状态。

Editing Profile 的预检示例读取保存的宿主和工具能力 JSON，无需启动进程。它按修订版本 1 评估所选操作，并可与运行时描述符比较。

Editing Profile 标准输入输出证据可保留每条实际 describe 响应。离线重放核对存档字节并判断请求的操作是否满足条件。

Editing Profile 标准输入输出检查会在编辑独立 Core 或 OSTFP 前拒绝结构无效的描述符。两个参考宿主返回相同的结构化诊断，并保留项目字节和撤销状态。

Editing Profile 比较工具验证两份保留的标准输入输出记录，并比较两个参考宿主的 JSON 请求、提案、保存的音乐内容和撤销结果。

Editing Profile 验证器可在两个参考宿主上运行调用方提供的本地工具脚本。证据独立记录脚本和解释器的标识，并支持离线核对。

Editing Profile 验证器可运行 JavaScript 和 Python 两种工具。同一组 JavaScript 和 Python 参考宿主会验证两种工具的协商、预览、应用、保存及撤销。

Editing Profile 标准输入输出验证涵盖无共同修订版本和操作目标不匹配的工具。两个参考宿主都必须在 Core 与 OSTFP 中保留项目字节和撤销状态，并且不发送提案请求。

Editing Profile 的标准输入输出证据可标识实际启动的适配器脚本和解释器可执行文件。分发重放会用捕获的哈希核对 Python 参考适配器脚本。

标准输入输出的编辑配置测试也接受外部宿主适配器，并提供测试工具入口。SDK 分发 CI 通过该入口启动 Python 参考适配器，并保存项目与撤销观测供离线复查。

可选的标准输入输出用例会在保存并重新打开 Tool 编辑后保存一个竞争项目。验证工具检查过期撤销是否保留更新后的项目和报告的撤销深度。可移植 CI 用例覆盖 Core 和 OSTFP。

标准输入输出的 Python 参考适配器可以将项目保存到 SQLite。测试在预览时读取持久化修订号，应用和撤销时按修订号检查后替换内容。适配器导出最终检查点用于双宿主对照。

可移植 SQLite 参考宿主支持选择核验已关闭数据库。实时与离线复查均核对最终修订号、项目的精确字节和保持不变的第二个命名空间。每个 CI 环境均在上传前验证保存的文件。

编辑证据检查器也接受 Node.js 参考宿主作为适配器。Windows 核对 30 个原生 VST3 用例、三种撤销深度及预期导出。生成的报告标识参考构建。 [参考适配器命令](../examples/sdk/tools-editing/README.md#check-the-adapter-command-with-the-reference-host)

在 Windows 的两种格式下，另一个 SQLite 写入方在检查点竞争中先提交。未获提交的类型化编辑恢复实时状态，不产生通知或可用撤销。参考宿主重载胜出的后继修订，只发布一次其保存值，并接受新编辑及精确恢复 ZIP 的撤销。错过多个修订时要求重开。 [保存冲突及重载示例](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

带保存的类型化 Apply 使用精确的检查点回执恢复故意丢弃的 SQLite 响应。Windows VST3 和 CLAP 分别验证已提交尝试只发生一次写入与一次修订发布。提交前中断会恢复原生状态，不产生撤销或通知。 [保存恢复示例](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

带保存的类型化撤销使用相同的精确回执恢复。Windows VST3 和 CLAP 分别验证撤销保存响应丢失后只发布一次还原，且原始 Apply 和持久化撤销的回执仍可取得。独立进程无需再写检查点即可找回撤销修订。 [撤销恢复示例](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

Windows 两种格式还验证了找回已被另一 SQLite 进程后续保存覆盖的历史 Apply。存储保留较新的 ZIP，不发送旧通知，并要求重新打开后才能预览或应用下一次编辑。 [已有更新保存的示例](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

新的 VST3 与 CLAP 进程重开 SQLite 修订 8，创建从视图修订 1 开始的 Project Sync 实例，并继续保存 SQLite 修订 9 与 10。重开后的宿主拒绝旧实例提案，撤销逐字节恢复重开时的归档。 [重开示例](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

类型化保存检查器用 JavaScript 回放 VST3 与 CLAP 检查点归档。对每台设备，Python 的 17 个实际阶段与 JavaScript 的归档身份、参数值、视图修订和通知结果一致，包括重开后新建的连接。 [跨语言回放](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

Windows 原生 VST3 Project Sync 探针针对每个 17 阶段的类型化历史回放两种语言的视图字节。两个运行中的 Tool 测试实例在重开时替换订阅，拒绝已停用订阅的通知及低于请求修订的响应。重复和被拒请求不增加快照读取。 [原生类型化保存回放](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

已保存乐曲和带音频工程示例使用原生 VST3 Project Sync 探针，比对 JavaScript 与 Python 参考宿主记录的视图。Windows 验证独立重开时使用新订阅、保留归档与 WAV，并拒绝已失效授权。 [原生 Project Sync 构建与回放](../examples/sdk/tools-editing/README.md#verify-the-native-project-sync-binding)

带音频工程的保存回放记录撤销后的延迟响应、授权范围视图生成失败后重试成功，以及两个 SDK 重新打开力度编辑分支。参考试验验证检查点精确恢复，并在重开时每个新订阅仅抓取一次。 [恢复与重开](../examples/sdk/tools-editing/README.md#handle-delayed-notifications-and-retry-undo)

Windows CLAP 开关试验检查两个 SDK 对实时布尔参数的判定。确认编辑后立体声输出静音。撤销恢复原始字节和样本，新实例重开已保存的静音状态。 [布尔值回放](../examples/sdk/tools-editing/README.md#apply-and-undo-a-boolean-clap-switch)

Windows VST3 开关试验使用同一布尔提案并检查单声道音频。类标识及二进制状态属于 VST3 专用。 [双格式布尔值回放](../examples/sdk/tools-editing/README.md#apply-and-undo-a-boolean-clap-switch)

Windows CLAP 与 VST3 的选项试验将同样三个稳定 ID 映射到各自的原生枚举值。两个 SDK 均检查判定。原生探针验证 CLAP 立体声与 VST3 单声道输出、撤销及保存状态恢复。 [选项回放](../examples/sdk/tools-editing/README.md#apply-and-undo-a-clap-choice)

四种阅读版保留布尔值和选项回放的相同调用、VST3 构建参数及稳定提案 ID。Windows 参考试验验证复原保存的开关后增益为零，复原保存的选项后为 200%。 [本地化回放](../examples/sdk/tools-editing/README.md#apply-and-undo-a-boolean-clap-switch)

两个 SDK 验证宿主签发的渲染块中的类型化阶跃自动化。26 个共享用例覆盖偏移、修订、块身份，以及独立于写入权限的自动化权限。检查在原生调度前运行。 [自动化提案](../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

CLAP 增益回放将已确认的两点计划送入四帧立体声块，核对采样偏移与最终增益。参考试验也检查权限撤销、块重复使用和原生增益过期的情况。 [原生自动化回放](../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

VST3 自动化试验将同一已核验计划载入原生参数队列，结果与 CLAP 左声道一致。探针核对上一块延续的增益，并在修改输出前拒绝后续无效点。独立插件和宿主中的原生行为仍待验证。 [双格式自动化回放](../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

保存轨道回放用两个 SDK 重开同一个 OSTFP，按原生设备 ID 计算归一化阶跃值及跨速度变化的精确帧位置。两个适配器在各自的原生测试模块中生成相同增益计划。块终点上的点不属于该块，舍入至同一帧的点被拒绝。 [保存轨道回放](../examples/sdk/tools-editing/README.md#render-a-saved-device-automation-lane)

两个 SDK 均在空闲 Source Tick 插入一个归一化点，并保留已有点及无关成员的原始字节。Windows 核对样本帧 2 的插入值、CLAP 轨道不变及竞争保存前后的精确撤销。 [插入示例](../examples/sdk/tools-editing/README.md#insert-a-saved-device-automation-point)

两个 SDK 删除一个现有数值设备的阶跃点，并保留相邻 JSON 记号。Windows VST3 与 CLAP 在删除后继续保持前一个增益值，撤销恢复原始 ZIP 和 VST3 输出。写入方拒绝删除轨道中的最后一个点。 [删除示例](../examples/sdk/tools-editing/README.md#remove-a-saved-device-automation-point)

Windows VST3 Tool 试验协商删除已保存点，并返回与两个 SDK 相同范围的提议。并发修改点的请求先提交，优先于此前已审阅的删除。新的删除可提交，撤销会精确恢复先提交的 ZIP。 [删除提案回放](../examples/sdk/tools-editing/README.md#request-removal-of-a-saved-device-point)

两个 SDK 和两个 Windows VST3 Tool 测试模块在 12 个持久化删除检查点中重现限定范围的点视图。预览和拒绝的提案不产生额外快照读取。 [删除同步回放](../examples/sdk/tools-editing/README.md#sync-removal-of-a-saved-device-point)

Windows 保存自动化检查器使用支持自动化的 VST3 增益测试模块、CLAP 增益模块，以及可选的 VST3 原生提案与 Project Sync 探针。四种阅读版保留相同命令，区分实时音频、保存的 ZIP 和订阅方视图。 [已保存自动化指南](../examples/sdk/tools-editing/README.md#edit-and-undo-a-saved-device-automation-point)

保存插入参考试验协商专用宿主能力，要求固定 ZIP 中的目标 Tick 为空。TypeScript 与 Python 生成相同字节的提案。同 Tick 的 SQLite 竞争写入先提交时，失败的插入不会获得撤销记录，对已占用 Tick 的新请求也会被拒绝。 [插入提案回放](../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)

Windows VST3 Tool 测试模块公告插入能力，返回与两个 SDK 字节相同的限定范围提案。参考宿主使用该原生提议测试 SQLite 提交、冲突与撤销。Tool 拒绝无关轨道或使用替换结构的上下文。 [原生插入提议](../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)

两个 SDK 回放已保存点插入的 13 个阶段，涵盖提交及未发生变更的阶段。Windows 上的两个 VST3 Tool 读取相同范围的视图，包括撤销后明确为空的位置与同 Tick 保存竞争中胜出的值。被拒提案与重复通知不产生额外读取。 [插入同步](../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)

同一试验在两个 SDK 中比较五种块起点，涵盖延续增益、左边界变化及空窗口。首个窗口在原生测试模块中渲染。 [块比较](../examples/sdk/tools-editing/README.md#render-a-saved-device-automation-lane)

相邻窗口回放在每种格式的同一原生实例中渲染三个块并核对处理器实际延续的值。测试涵盖边界事件、无事件块及拒绝第二块的过期增益。 [相邻窗口](../examples/sdk/tools-editing/README.md#render-a-saved-device-automation-lane)

Windows 保存轨道回放还会在新实例中恢复准备好的 50% 增益状态，然后从样本 2 开始。两种格式均检查音频，并在渲染前拒绝未经准备、过期或外来的状态。验证范围是无需信号历史的测试增益。 [定位回放](../examples/sdk/tools-editing/README.md#render-a-saved-device-automation-lane)

四种阅读版说明提案时间轴与原生样本时间轴的区别、Source Tick 2 的速度变化，以及从保存轨道的其他位置开始回放。 [自动化操作指南](../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

TypeScript 与 Python 可准备修改已有数值设备阶跃点。参考测试检查其他包成员字节不变、原生音频更新、提交值回读，以及从独立进程撤销后恢复原始字节。 [已保存点 API 与示例](../sdk/API_REFERENCE.md#replace-a-saved-device-automation-point)

保存点参考编辑协商独立的持久化操作，比对编码字节，检查当前权限与修订，并测试检查点保存竞争。Python 宿主管理条件提交及撤销。 [持久化编辑协商](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#negotiating-a-persisted-edit)

两个 SDK 的 Project Sync 参考测试回放 SQLite 已提交检查点中获准查看的保存点视图。编辑器保留 CLAP 选择，在后台刷新 VST3 点，并可撤销该视图权限。提交和撤销发出通知，输掉竞争的编辑不发送额外通知。 [保存点同步](../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

Windows 参考命令同时运行 VST3 原生提案与 Project Sync 探针。四种阅读版分别展示已保存修订、增益及观测到的 Project Sync 通知。 [组合验证命令](../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

Windows VST3 ABI 探针在两个 Tool 实例中回放各 SDK 的七阶段保存点证据，核对视图精确字节、范围撤销、延迟响应和快照读取次数。 [原生保存点同步](../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

Windows 配置测试模块通过共享 VST3 Tool ABI 生成保存编辑提案。响应与两个 SDK 编码器输出一致，用于宿主保存、音频及撤销试验。 [VST3 提案回放](../examples/sdk/tools-editing/README.md#request-a-saved-point-edit-from-vst3)

保存点回放在竞争的 CLAP 保存后以及精确到字节的撤销后刷新原生提案。两个 SDK 比较提交及拒绝在内的七种状态，并通过原生音频确认另一轨道保留。 [修订与音频比较](../examples/sdk/tools-editing/README.md#request-a-saved-point-edit-from-vst3)

Windows VST3 探针回放各 SDK 独立的七阶段刷新证据。冲突与过期重试不增加快照读取。已提交的修订 2 至 5 更新两个 Tool 实例。 [原生冲突与刷新回放](../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

SDK 0.5.0 扩展 Core 6.0.0 的有限播放顺序查询，支持逐轨固定演奏与显式静音。文档记录未解析的开放 Part、未指定轨道及含 Clip Choices 查询的诊断，并列出支持的语言和版本。 [API 契约](../sdk/API_REFERENCE.md#read-a-finite-visit-note-window) · [乐曲与图解](../../../guides/zh/score.md#visit-parts)

SDK 0.4.0 的 TypeScript/JavaScript 与 Python 在 Core 6.0.0 的固定有限计划中，将与播放位置重叠的音符对应到原始音符。涵盖逐 Visit 的 Comp、显式静音以及相邻 Section 与切点。逐 Part 实现、Clip Choices、现场演奏、外部引擎和 C++、Rust 等效 API 仍待完善。 [范围与诊断](../sdk/API_REFERENCE.md#read-a-finite-visit-note-window)

可从各语言的用途索引查找公开 API。图示展示所选区间、发音、力度、和弦、速度及 PCM 变化。 [SDK 0.3.0 用途分类 API 参考](../../../../sdk/reference/README.zh.md)

SDK 0.3.0 的 TypeScript 与 Python 按 Source Tick 提取独立 Core 6.0.0 中已保存的音符。共享乐曲覆盖 24 个用例。C++ 与 Rust 预览分别具有自己的支持范围。 [按语言分类的 API](../../../../sdk/reference/README.zh.md) · [契约](../sdk/API_REFERENCE.md#read-a-core-note-window)

SDK 0.2.0 的两种语言均可读取独立 Lite 1.0.0 中与指定区间重叠的音符。整曲在限定范围内展开，返回 Source Tick 起止、片段 ID、音符 ID、MIDI 音高与可选力度。不覆盖 Core 多轨、Comp 选择及播放顺序。 [图解](../../../guides/zh/score.md#note-window) · [API](../sdk/API_REFERENCE.md#read-a-lite-note-window)

6.0 对 Distributed Session 0.8、Generation 1.2.0 与 Reproducibility 1.1.0 的读取检查角色、版本和 Score 关联、生成活动 ID 与素材声明、Snapshot 权限方及显式素材绑定。两个 Validator 的 `--auto` 和 `--candidate` 可打开新的角色组合，并检查无历史生成 ZIP 的音乐状态和可复现性引用图。读取测试不覆盖应用全部事件的会话引擎、执行生成模型或逐项实测全部声明。 [独立创建示例](../../../../examples/sdk/full_companions.py)

如果 Generation Context 声明或快照检查失败，验证器会返回能够确定的包内文件名和 JSON Pointer。 [生成快照诊断示例](../examples/sdk/validator-diagnostics.ja.md#generation-context-validation)

C++ 与 Rust 开发预览支持识别独立 Core 5.4.0 和 6.0.0 的资源。宿主可以核对用户选定录音与保存摘要；没有保存摘要时，可保留实际计算的身份。 [C++](../sdk/cpp/README.md) · [Rust](../sdk/rust/README.md)

JavaScript 与 Python SDK 开发版可渲染 Portable DSP 1.0.0 和 1.1.0 的静态 tanh 饱和。11 个参考用例覆盖两个版本，包括传递曲线、独立立体声通道、干湿混合与部分帧处理。此操作不含自动化或过采样。 [PCM](../../../guides/zh/audio.md#soft-saturation) · [JSON](../../../../sdk/fixtures/serial-tanh.json)

TypeScript/JavaScript 与 Python SDK 开发版在 Portable DSP 1.0.0 和 1.1.0 串行图中渲染静态归一化双二阶滤波器。共享脉冲、立体声、次正规数及数值故障检查比较两个版本的精确 float64 输出。 [脉冲响应](../../../guides/zh/audio.md#biquad) · [API](../sdk/API_REFERENCE.md#render-a-serial-portable-dsp-graph)

两个 SDK 均可通过 Rendering 入口调用现有的串行 PCM 渲染器。FIR 示例在隔离安装的 npm 和 wheel 中通过各自的功能入口重现相同的冲激响应。 [Rendering 功能入口](../sdk/API_ARCHITECTURE.ja.md#rendering-entry-points)

两个配置的同一串行渲染器均支持使用共享内联卷积核的 FIR 卷积。共享测试核对精确 float64 输出、抽头顺序、交错声道各自的历史及精确预算边界。 [FIR 脉冲响应](../../../guides/zh/audio.md#inline-fir) · [测试向量](../../../../sdk/fixtures/serial-inline-fir.json)

两个配置的串行渲染器也支持通过 OSTFP 绑定的有限 binary64 值 FIR 资源。渲染前检查声明的资源种类、系数数量和实际字节。 [资源绑定](../../../guides/zh/audio.md#resource-fir) · [测试向量](../../../../sdk/fixtures/serial-resource-fir.json)

两个配置均支持绑定至固定 Production Session 中 audioSource 素材的 PCM16 WAV 窗口。渲染器在卷积前检查采样率、声道映射和可用帧数。 [WAV 窗口图](../../../guides/zh/audio.md#wav-fir) · [测试向量](../../../../sdk/fixtures/serial-wav-fir.json)

基于 WAV 的 FIR 示例可通过 `--candidate` 显式打开 6.0 候选 OSTFP。在 Windows 上，两种已安装的 SDK 对原始 5.4 OSTFP、候选版及投影回 5.4 的文件产生了相同的 Float64 样本，包含尾音。对于另一个带参数的反馈图，两种渲染器均报告 `SDK.UNSUPPORTED_FORMAT`。 [投影与回放](../../../guides/zh/audio.md#wav-fir-projection)

两个配置均读取打包 PCM24 WAV 窗口，包括有效位数与容器宽度相同的扩展 PCM。测试比对等效 PCM16 与 PCM24 响应、有符号极值及不受支持的有效位宽。 [PCM24 示例](../../../guides/zh/audio.md#wav24-fir) · [测试向量](../../../../sdk/fixtures/serial-wav24-fir.json)

两个配置均读取有符号整数 PCM32 WAV 窗口。示例比较等效 PCM16、PCM24 与 PCM32 窗口并展示有符号 PCM32 端点。 [PCM32 示例](../../../guides/zh/audio.md#wav32-fir) · [测试向量](../../../../sdk/fixtures/serial-wav32-fir.json)

两个 FIR 渲染器也读取带经典或扩展元数据的有限 IEEE Float32 WAV 窗口。检查覆盖大于 1 的振幅及选定偏移处的非有限值。 [Float32 示例](../../../guides/zh/audio.md#float32-fir) · [测试向量](../../../../sdk/fixtures/serial-wav-float-fir.json)

FIR 音频素材路径也读取无符号 PCM8 WAV。示例验证无符号偏置、双声道共享单声道卷积核，以及奇数字节数据块与其 RIFF 填充字节的区别。 [PCM8 示例](../../../guides/zh/audio.md#pcm8-fir) · [测试向量](../../../../sdk/fixtures/serial-wav8-fir.json)

串行渲染器每帧对所有声道应用同一个采样峰值限幅增益。共享向量覆盖零前瞻、释放、增益与延迟组合，以及发生数值故障后只输出完整帧。 [Portable DSP](../../../guides/zh/audio.md#sample-peak-limiter)

使用有界正前瞻进行多声道联动采样峰值限幅渲染。

使用输入信号作为检测源，渲染静态联动压缩器。 [Portable DSP](../../../guides/zh/audio.md#linked-compressor)

设计用于流式去除直流分量的一阶高通滤波器，并使用已安装的 C++ Biquad 处理。 [独立 Portable DSP](../sdk/portable-dsp/README.md#streaming-dc-block)

独立 C++ 堆测试先观察延迟准备阶段的分配和释放，再检查处理线程中已准备好的增益、延迟、biquad、FIR、压缩器、前瞻限幅器和正弦波复音池。 [独立构建与测试](../sdk/portable-dsp/README.md#build-and-run)

独立 Portable DSP C++ 库与共享 C ABI 预览也可用中心频率、Q 和有符号 dB 增益设计钟形 EQ。独立 Python 示例通过已安装的 C 库应用返回的系数。Windows 验证中心响应、精确的 0 dB 旁通系数、无效设计处理和不受块大小影响的 Float32 输出。 [峰值 EQ 示例](../sdk/portable-dsp/README.md#boost-or-cut-one-frequency-band)

独立库的 C++ 与共享 C 预览还可用中心频率和 Q 设计陷波滤波器。Windows 对 Python 使用方以 60 Hz、120 Hz 合成音验证，稳定后的增益分别为 −153.6281 dB、−0.0765 dB。不同处理块大小的 Float32 输出一致。 [陷波示例](../sdk/portable-dsp/README.md#remove-a-narrow-tone-with-a-notch-filter)

独立 PCM16 WAV CLI 与可选的本地 MCP 适配器也公开此陷波。在 Windows 48 kHz 立体声回放中，60 Hz 声道稳定后的 RMS 降低超过 75 dB，120 Hz 声道变化为 −0.076 dB。不同块大小下 CLI 与 MCP 生成相同 WAV 字节。已安装 DLL 缺少陷波入口时，MCP 不提供该操作。 [WAV 与 MCP 示例](../sdk/portable-dsp/README.md#apply-the-notch-to-a-wav-or-over-local-mcp)

OSTFP 比较试验可将独立设计的陷波系数保存在现有 Serial Biquad 中。Windows 上两个 SDK 渲染的 Float64 完全一致，舍入为 Float32 后与独立 C ABI 一致。两个 Validator 均未报告诊断。 [OSTFP 比较](../sdk/portable-dsp/README.md#peaking-eq-biquad-project)

独立 C++ 库与 C ABI 预览亦可从中心频率和 Q 设计峰值增益为 1 的带通滤波器。Windows 原生测试验证直流和奈奎斯特频率处响应为零，Python 使用方验证 1200 Hz 通带、6000 Hz 衰减及块大小不变性。Windows 上 PCM16 WAV CLI 与本地 MCP 输出逐字节相同，1200 Hz 为 0.000 dB，6000 Hz 为 −28.099 dB。库缺少新设计函数时 MCP 不公开此操作。 [带通示例](../sdk/portable-dsp/README.md#isolate-a-frequency-band) · [WAV 与 MCP](../sdk/portable-dsp/README.md#apply-the-band-pass-to-a-wav-or-over-local-mcp)

OSTFP 比较试验还将 1200 Hz、Q 5 的设计保存到 Serial Biquad。Windows 上两个 SDK 的 Float64 输出相同，舍入至 Float32 后与独立 C ABI 一致。两个 Validator 均未报告诊断。 [带通 OSTFP 示例](../sdk/portable-dsp/README.md#band-pass-biquad-project)

钟形 EQ、陷波和带通的 WAV 命令及本地 MCP 操作也接受打包 PCM24，保留输入采样位宽并报告 `sampleBits: 24`。Windows 单声道回放核验 CLI/MCP 的带通字节一致、低于 PCM16 量化步长的输入、奇数长度的 RIFF 填充、零增益旁通、陷波衰减及拒绝发布截断输出。 [WAV 用法](../sdk/portable-dsp/README.md#apply-the-band-pass-to-a-wav-or-over-local-mcp)

WAV 高通和低通的 CLI 与 MCP 操作也保留打包 PCM24。Windows 立体声回放验证不同块大小的输出一致，包括低于 PCM16 量化步长的有符号直流分量由低通保留、由高通去除。 [截止滤波器 WAV 用法](../sdk/portable-dsp/README.md#apply-a-low-pass-to-a-pcm16-or-pcm24-wav)

Python 3.12 或更高版本的五种独立 WAV 滤波器支持 32 位容器内含 24 有效位的扩展 PCM，并写出打包 PCM24。Windows 带通回放中，CLI 与 MCP 的输出均匹配等效打包输入的结果。拒绝全宽 PCM32、未使用位非零及截断输入，并不发布输出。 [24 位存于 32 位的 WAV 输入](../sdk/portable-dsp/README.md#filter-24-bit-recordings-stored-in-a-32-bit-wav)

滤波器与独立 WAV 的 MCP 适配器在可选工具元数据中公开输入与输出编码。Windows 协议检查验证打包格式、仅支持输入的 24-in-32 编码及只读检查元数据。 [查询 WAV 格式](../sdk/portable-dsp/README.md#discover-input-and-output-wav-formats)

独立 PCM16 WAV 与本地 MCP 可应用同一设计并报告请求的中心频率、Q 和增益。Windows 测得 1200 Hz 为 +6.000 dB、6000 Hz 为 +0.241 dB，并确认不同块大小下 CLI 和 MCP 输出字节一致。仅当已安装 C 库同时导出设计及处理函数时，适配器才公开 EQ。 [WAV EQ 与 MCP](../sdk/portable-dsp/README.md#apply-a-bell-eq-to-a-pcm16-wav)

可将归一化原生系数记录复用到现有 OSTF 文档的 `biquad` 节点。对同一有限输入，Windows 验证两个 SDK 的 Float64 字节一致，舍入后与独立运行库的 Float32 字节一致。 [工程 Biquad 比较](../sdk/portable-dsp/README.md#high-pass-biquad-project)

相同的工程比较将原生钟形 EQ 保存至现有 `biquad` 节点，再用两个 SDK 重开。Windows 验证 Validator 零诊断、串行 Float64 输出一致，并与独立原生运行库的 Float32 字节一致。试验测得中心 1200 Hz 为 +6.000 dB，6000 Hz 为 +0.241 dB。 [峰值 EQ 工程](../sdk/portable-dsp/README.md#peaking-eq-biquad-project)

四种阅读版为同一高通滤波器提供 C ABI 设置、Python 处理、WAV 命令、本地 MCP 请求和实测 PCM16 窗口。 [阅读指南](../sdk/portable-dsp/README.md#streaming-dc-block)

首个获批的 SDK 实现使用 TypeScript/JavaScript 和 Python 基于独立 Core 6.0.0 离线生成四小节和声。同一候选检查接受调用方提供的 Provider，并可生成单独的乐曲文件供审阅。对已有 OSTFP 的限定编辑核对两项输入身份、更新兼容的 Production Session 引用并保留附件。真实 AI 通信另行开发。 [离线 Harmony API 与示例](../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

四小节 Harmony 生成使用选中的 3/4、4/4 或 6/8 拍号区间。选区前后可采用不同拍号，并在写入 Core 和 OSTFP 时保留速度与拍号声明。

两个 SDK 都为 Harmony、Melody、Bass、Rhythm 和 Phrase 从当前拍号变更的位置计算 Source Tick 小节网格。保存的 `timeline.barOrigin` 决定显示的小节编号，应用结果时继续保留。三声部示例在 480 PPQ 下使用 4/4 前奏之后从 Tick 1920 到 3360 的 6/8 小节。

`offline-harmony-3-4` 在 Source Tick 0 声明固定的 3/4 拍，每小节放置一个和弦。两个示例接受 `--waltz` 并重新打开生成的工程。

`offline-rhythm-6-8` 覆盖一个复合拍小节。默认模式在八分音符步 0 与 3 放置底鼓与军鼓，并在步 0 至 5 放置踩镲。自定义 Provider 接收显式 6/8 拍号和相同的六步网格。

`offline-harmony-6-8` 使用固定 6/8 拍号，生成四个各占一小节的和弦。Provider 每小节接收三个四分音符时值的 Source Tick。保存的拍号仍为 6/8。

`offline-harmony-ending` 支持在四小节范围内以主和弦、第五级和弦或变格终止结束。两个 SDK 将所请求的结尾传给自定义 Provider，并在生成和写入乐曲时验证所需和弦级数。

`offline-harmony-seed` 从无符号 32 位种子选择可重复的方案。Provider 上下文可获取该种子，写入乐曲时也会核对。对于带种子的请求，内置方案返回引擎版本 `2`。

`offline-harmony-minor` 可按具有明确音名拼写的主音生成自然小调和声。SDK 推导调内和弦音程，并核对请求的调式与已编写的 Key 及相交的 Harmony Scale。此操作的五级和弦为小三和弦。

`offline-harmony-harmonic-minor` 使用升高的第七级与大三和弦的五级。该操作沿用四小节 Core 写入与 Provider 契约。记载的 Key 仍为小调，所有相交的 Harmony Scale 声明须匹配请求的音高集合。

`offline-melody` 针对固定 4/4 小节内已有的空旋律 Clip，该小节包含结构化三和弦。TypeScript 与 Python SDK 采用本地音高选择或调用方提供的音高选择，精确核对 Core，并逐字节保留所选 Note 数组外的数据。 [旋律 API 与可运行示例](../sdk/API_REFERENCE.md#generate-a-melody-in-an-existing-clip)

`offline-melody-3-4` 在一个固定 3/4 小节上应用相同的 Clip 与 Chord 检查，返回三个四分音符。Provider 的可选拍数为 3。

`offline-melody-6-8` 使用覆盖整小节的结构化三和弦与偶数 PPQ，返回两个附点四分音符。自定义 Provider 接收拍号及精确拍时值。960 PPQ 试验保留原有 6/8 拍号，两个 SDK 输出逐字节相同，从只含乐曲的 OSTFP 重开的 Score 也一致。 [旋律 API](../sdk/API_REFERENCE.md#generate-a-melody-in-an-existing-clip)

两个 SDK 均可将同一候选写入带仅路由 Production 文档的已有 OSTFP 2.0。Windows 验证两项工件检查、跨 SDK 归档字节完全一致、保留范围内路由和附件，并在 Audio Model 需要审查时拒绝操作。 [已有工程示例](../../../../examples/sdk/melody-routing.ostfp)

`offline-bass` 在独立 Core 6.0 的一个已有空旋律 Clip 中生成并写入三个 Note。两个 SDK 核对记载的根音和第五音，共用 480 PPQ 输出测试。调用方的 Provider 可在相同三个位置从该组音高中选择。 [贝斯 API 与可运行示例](../sdk/API_REFERENCE.md#generate-a-bass-phrase-in-an-existing-clip)

`offline-bass-3-4` 在固定 3/4 拍生成两个 Note。内置 Provider 用两拍演奏根音、一拍演奏第五音。自定义 Provider 可为这两个位置选择音高。

`offline-bass-6-8` 将根音和记载的第五音放在两个附点四分音符位置。两个 SDK 均接受为这些位置注入的 Provider。PPQ 必须为偶数。

`offline-rhythm` 为现有 Drum Track 和一个空 Clip 中声明的三个 Sound Slot ID 生成并写入打击事件。两个 SDK 验证所属鼓组、唯一性及候选时效。共享示例含 12 个事件，包括不同槽位的同步打击。 [节奏 API 与可运行示例](../sdk/API_REFERENCE.md#generate-a-drum-pattern-in-an-existing-clip)

`offline-rhythm-3-4` 使用六个八分音符步，最多支持 18 个不同的打击事件。内置 Provider 在三个槽位上放置九个打击事件。

JavaScript 与 Python 的 Harmony 示例通过受限的本地 JSON 交换调用同一独立工作进程。两者均将原始 Core 保留在宿主内，并通过既有 Provider 路径验证工作进程返回的级数。Windows 验证输出 Core 哈希一致及相同的四种失败条件。 [本地 Harmony Provider 示例](../../../MUSIC_GENERATION_ENGINE.zh.md#local-harmony-provider)

本地示例可选用通信版本 2 发送固定拍号。两个宿主默认仍使用版本 1。独立工作进程在小节长度一致时区分 3/4 与 6/8；随附工作进程在两种通信版本下生成身份相同的 Score。 [含拍号的交换](../../../MUSIC_GENERATION_ENGINE.zh.md#local-harmony-provider)

试听示例在应用脚本中将获准的 Core 和弦映射为绝对帧位置的音符事件，并使用独立复音渲染器。Windows 在恒定速度及小节中途变速两种情况下，验证精确起始帧、释放边界及跨处理块划分的 WAV 身份一致。 [和声试听示例](../../../MUSIC_GENERATION_ENGINE.zh.md#audition-generated-harmony)

`offline-phrase` 在一个已编写小节的不同 Track 上生成 Melody、Bass 和 Rhythm 三个候选，并一同写入。两个 SDK 对照同一原始 Core 验证每个候选并返回组合结果。检查失败或超出字节上限时，原始数据不变。 [乐句 API 与可运行示例](../sdk/API_REFERENCE.md#generate-and-apply-one-three-part-phrase)

`offline-phrase-3-4` 在一小节中组合固定 3/4 拍的方案。独立示例从三个声部重新读取 14 个音符。

`offline-phrase-6-8` 在 PPQ 可被 4 整除时协调两个旋律音符、两个贝斯音符和八个鼓击。两个 SDK 生成逐字节相同的独立 Core，并从仅含乐曲的 OSTFP 重开同一 Score。

两小节串接和独立 Portable DSP 试听也覆盖固定 6/8。两个 SDK 为四个主旋律音、四个贝斯音和 16 个鼓击生成逐字节相同的 Core。渲染有音高的音符与鼓触发事件时，两种块长度生成相同立体声 WAV。 [6/8 试听](../../../MUSIC_GENERATION_ENGINE.zh.md)

四小节作曲示例也接受固定 6/8 的 Core 模板。两个 SDK 从种子生成并编排相同的四个和弦。独立试听以 48 kHz 渲染 288000 个立体声帧，两种块长度的 WAV 字节一致。 [6/8 四小节示例](../../../MUSIC_GENERATION_ENGINE.zh.md#audition-four-bars-in-68)

在 4/4 前奏和后续 3/4 段落之间，作曲示例在 Source Tick 1920 到 7680 之间写入四个完整的 6/8 小节。Windows 测试重新打开两份 OSTFP，读出的 Core 字节完全一致，保留的 Production 路由与附件以及更新的摘要也通过比对。 [拍号变化示例](../../../../examples/sdk/composition-mixed-meter.ostf)

两个 SDK 的进程内 Harmony Provider 上下文包含固定源拍号。早期候选缺少拍号时仍兼容；若声明了不匹配的拍号，则在应用时拒绝。 [Harmony API](../sdk/API_REFERENCE.md)

四小节应用示例将生成的每个 Harmony Chord 传入现有的单小节 Phrase 操作。两个已安装 SDK 的试验覆盖默认及带种子的作曲、字节一致性和最后一小节失败。也接受位于已准备小节边界的非零 Source Tick。两个 SDK 在前奏后生成相同的四个和弦与声部，保留前奏的和弦与音符，并拒绝重叠或小节中途的请求。符合条件的预备 Clip 可以使用自定义 ID，并在小节之前开始。两种绑定保留其局部时间；目标含糊时不生成乐曲文件。作曲器也接受调用方选择的 Track 和鼓槽 ID，并保留所选 Track 的鼓组。两个 SDK 均通过自定义路由测试，拒绝鼓组之外的槽位或重复 Track ID。独立试听 CLI 和 MCP 示例接受同一映射。Windows 在重命名每个 Track 与鼓槽后，验证两条渲染路径的音符程序与精确 WAV 字节。 [离线作曲](../../../MUSIC_GENERATION_ENGINE.zh.md#compose-four-bars-offline) · [前奏后作曲](../../../MUSIC_GENERATION_ENGINE.zh.md#compose-after-an-intro)

离线作曲示例对首选及备选片段使用相同的已启用、为空、覆盖整小节条件。只有唯一备选时才使用它。所选轨道的目标小节已有音符时，SDK 拒绝生成。

四小节作曲示例可通过 `--clip-map` 为旋律、贝斯和鼓按小节指定片段 ID。未指定的小节沿用常规选择规则，显式目标仍须通过轨道和小节范围的校验。

四小节作曲示例会在生成前报告同一声部中重复指定的片段 ID，并指出两个相关小节。

自动选择片段时，会保留同一声部中已显式分配给后续小节的目标。

Portable DSP 试听回归测试重新打开一个 OSTFP，其主旋律片段跨两个小节并预留给第二小节。第二小节的事件序列和 PCM24 WAV 与常规片段布局一致。测试还检查已保存的路由、乐曲数据摘要和附件。

试听客户端在报告成功前会检查 WAV 回执中的文件名、帧数、采样率、声道数和 PCM 位深是否符合请求。与旧版回执一样，省略位深表示 PCM16。

乐句试听客户端还会打开已保存的 WAV，将头部与同一请求核对，并读取最后一个 PCM 帧来检测截断。常规渲染流程无需可选的 WAV 检查工具即可执行此检查。

Core 和 OSTFP 的直接试听与 MCP 试听均接受 Source Tick 半开区间。此模式使用速度映射安排音符，支持拍号变化。

拍号在小节边界变化时，按小节编号试听会遵循拍号映射。若拍号在小节中途变化，则需显式指定 Source Tick 区间。

可选的试听乐曲时钟会报告区间内的拍号变化及其精确音频帧位置。测量 SVG 显示新拍号，并合并位置相同的速度与拍号标记。

两个示例均接受 `--list-clips` 以只读方式列出所选轨道上的候选片段 ID 和每小节的 Source Tick 范围。列表根据生成前的输入计算。

四小节离线作曲示例还可将 Harmony 和 Phrase 应用到现有 OSTFP。两套 SDK 示例均使用限定范围的包编辑，每一步重新打开包，四小节全部完成后输出最终归档。

两套离线作曲示例都可用 `--output` 将最终 Core 或 OSTFP 保存到新路径。生成的 OSTFP 可直接用于乐句试听。

6/8 作曲回归测试重新打开生成的路由 OSTFP，核对附件与 Production 路由，再将第 2 小节的试听事件和 PCM24 WAV 与独立 Score 比对。

在含拍号变化的作曲示例中，独立 Core 的第 2 至第 5 小节和 OSTFP 的 Source Tick 1920 至 7680 都产生相同的 96 个事件。在 Windows 上，4096 帧分块的直接渲染与 257 帧分块的 MCP 渲染产生字节完全一致的 308,571 帧立体声 PCM24 WAV。波形标记数据将 6/8 放在第 0 帧，并省略从区间终点开始的拍号。

原生 WAV 检查工具和 SVG 渲染器将同一拍号变化选段分为 13 个测量窗口进行验证。图中有两个声道面板，在第 0 帧显示 6/8，在第 308,571 帧标记选段终点。

试听客户端可以对同一个临时混音执行按 Source Tick 编排的低通计划，并比较处理前后的测量结果。变拍示例在第 102857 帧标记 6/8 拍的入口和首次截止频率切换。 [按乐曲位置设置滤波并比较效果](../../../MUSIC_GENERATION_ENGINE.zh.md#compare-a-filter-scheduled-in-score-time)

在一段速度由 120 BPM 切换到 90 BPM 的试听中，将全部 90 个测量窗口与按采样帧指定相同截止频率的结果对比。故意延迟一帧会改变速度边界附近的实测 RMS。

同一个按乐曲 Tick 设置的计划可以把经过滤波的 PCM16 或 PCM24 WAV 保存到新路径。保存的 PCM16 与直接按帧指定的方案逐字节一致。保存的 PCM24 试听片段也与滤波后的测量结果一致。 [保存滤波后的试听](../../../MUSIC_GENERATION_ENGINE.zh.md#save-the-filtered-audition-as-a-wav)

客户端在查询能力时检查已安装的库是否支持截止频率计划。在 Windows 上，历史版本的库拒绝了滤波导出和格式预览，但普通试听仍可保存 102857 帧 PCM16。

按 Source Tick 导出的回归测试在低通渲染之后、输出发布之前创建一个同名 WAV。客户端报告失败，逐字节保留先写入的 WAV，并清理临时文件。

试听时钟恰好落在两个采样帧中间时，舍入到最近的偶数帧。参考测试比较直接指定偶数帧的结果，并检查两个变更映射到同一帧和变更舍入到 WAV 排他结束帧时的诊断。

对于精确起点为 5/8 帧的片段，参考测试与直接指定片段内第 0、2 和 8 帧的结果逐字节一致。先对绝对帧位置舍入再减去起点会得到不同的 PCM。

示例解析一条 Production 阶跃轨，经绑定的处理图映射归一化值，并输出片段内的帧事件。Windows 上，独立 C 增益平滑器在三种处理块长度下生成的 482 个立体声帧完全一致。 [已保存的增益计划](../../../MUSIC_GENERATION_ENGINE.zh.md#prepare-portable-gain-events)

同一个计划器在速度变化处拆分线性增益轨，将其转换为按采样帧执行的斜坡。Windows 上，含有速度变化的 514 帧与独立的 Source Tick 计算一致，Float32 样本最大误差低于 1e-7。

从第 3 Source Tick 开始截取斜坡中间时，保留分数起点所对应的增益和采样相位。Windows 上，268 帧与独立计算一致，并检测到了先舍入起点所产生的差异。

独立 WAV 工具通过已安装的 Portable DSP C 库应用按帧设置的阶跃和斜坡。Windows 在不同块大小下验证了 PCM16 和 PCM24，并将已保存乐曲的 268 帧计划渲染为 PCM24。 [应用按帧设置的增益计划](../sdk/portable-dsp/README.md#apply-a-frame-gain-plan-to-a-wav)

独立的高通 WAV 示例允许通过 Python、CLI 和本地 MCP 指定源帧范围。滤波器会处理选区之前的采样以保留状态。Windows 验证了选区的 PCM 与完整渲染中的同一帧一致。 [WAV 滤波器](../sdk/portable-dsp/README.md#apply-a-low-pass-to-a-pcm16-or-pcm24-wav)

固定截止频率的低通滤波现在也支持相同的帧范围。Windows 测试使用不同块大小，比较了打包 PCM24 和 32 位 WAV 容器中具有 24 个有效位的两种输入。两个滤波器都输出打包 PCM24，并与完整渲染中的对应帧一致。 [WAV 滤波器](../sdk/portable-dsp/README.md#apply-a-low-pass-to-a-pcm16-or-pcm24-wav)

固定低通和高通的预览可测量处理前后的峰值与 RMS，并可选用帧窗口和削波计数。Python、CLI 和本地 MCP 均可在不指定输出路径时请求预览。 [导出前测量固定滤波器](../sdk/portable-dsp/README.md#measure-a-fixed-filter-before-export)

导出可以要求使用固定滤波预览所记录的源 WAV 标识、滤波器、截止频率和帧范围。CLI、Python 和本地 MCP 执行相同的检查，写入器也会在发布输出前再次检查源文件。

独立命令可将保存的固定滤波预览电平与输入输出 PCM 进行核对。可选的重放会用已安装的 C 库重新渲染并比较 WAV 的全部字节，涵盖峰值和 RMS 不变时的差异。

分发工作流在 Linux、Windows 和 macOS 上保存同一个源 WAV、两种固定滤波的预览和两段渲染输出。重放任务使用单独构建的库验证并比较产物。本地 Windows 测试中的两个已安装库结果一致。托管任务结果待确认。

Portable DSP 的低通和高通 WAV 导出可通过 CLI、Python 或本地 MCP 拒绝削波。检查只覆盖将写入目标的帧。滤波器仍会处理选区之前的采样以保留状态。

同一导出操作还可报告各声道被限制到 PCM 范围的采样数。计数在舍入后进行，只覆盖实际写入的帧。可以独立于拒绝削波选项启用。

独立的陷波、带通和峰值均衡现在可通过 CLI、Python 和本地 MCP 指定源帧范围并使用两种削波选项。滤波器会处理选区之前的源帧以保留状态。

三种滤波器的只读预览可测量选区及各窗口内量化后的峰值和 RMS。可选削波计数可预估导出时会被限制到 PCM 范围的采样数。

三种预览均可返回输入标识，用于受校验的导出。导出会在处理前核对 WAV、滤波器、中心频率、Q 值、适用的增益及源帧区间，并在发布输出之前再次检查 WAV。

增益计划预览测量处理前后的峰值和 RMS，并标出阶跃以及已完成斜坡的精确帧位置。Windows 验证了不同渲染块长度下实测 SVG 一致。 [增益计划的音频和实测图](../sdk/portable-dsp/README.md#listen-to-and-measure-a-gain-plan)

乐句试听示例将已保存的 Portable DSP 增益曲线应用于一个选定轨道。它会核对设备所属的 Production Session 通道，也支持输出干声。 [试听应用已保存增益曲线的轨道](../../../MUSIC_GENERATION_ENGINE.zh.md#audition-a-track-with-its-saved-gain-lane)

可比较同一次轨道试听在应用已保存增益曲线前后的峰值和 RMS。两次测量共用同一份源数据快照，以保持时间对齐。SVG 上图标记 Score 时间，下图标记增益事件。 [比较应用已保存增益前后的电平](../../../MUSIC_GENERATION_ENGINE.zh.md#compare-a-tracks-saved-gain-levels)

此示例也能处理一个已绑定的原生 Audio Region 的保存裁剪范围。它核对所属音频轨道、图的采样率和声道数，并返回裁剪后的 WAV 和对应的 Score 时间线范围。 [对录音片段应用已保存的增益](../../../MUSIC_GENERATION_ENGINE.zh.md#apply-saved-gain-to-an-audio-region)

原生片段放在非整数帧时，从片段内的首个整数帧渲染，在已保存的裁剪范围内插值，并在同一帧网格上计算增益。处理结果包含精确边界与插值相位。

测试确认在非整数帧位置的原生片段内改变速度时，同一条线性增益曲线的每样本斜率也会变化。对全部 375 帧立体声 PCM16 进行独立的有理数计算，误差不超过半个 PCM 单位。

可以按显式 Source Tick 区间导出选定 Audio Region 的一部分。操作保留原片段的源素材插值相位，并返回实际开始读取的位置。 [导出片段的一部分](../../../MUSIC_GENERATION_ENGINE.zh.md#export-part-of-a-native-audio-region)

Audio Region 示例先应用已保存的片段增益，再处理设备的增益曲线。两个处理阶段之间以浮点数保留采样值。 [先应用片段增益，再进行设备处理](../../../MUSIC_GENERATION_ENGINE.zh.md#apply-the-recorded-clip-level-before-the-device)

已保存的淡化在原片段的 Source Tick 时钟上采用线性幅度包络。即使原始淡化跨越速度变化，部分导出也保留相同的淡化电平。 [导出选区时保留原始淡化](../../../MUSIC_GENERATION_ENGINE.zh.md#keep-clip-fades-when-exporting-a-selection)

原生片段在时间线与已保存素材裁剪中较早到达的结束位置停止导出。结果同时提供这两个边界和实际导出的结束位置。 [在片段或素材较早结束的位置停止](../../../MUSIC_GENERATION_ENGINE.zh.md#stop-at-the-earlier-native-clip-endpoint)

音频轨道试听按各片段的素材插值相位、增益和淡化，以浮点数混合普通原生片段。保存的一级设备增益会处理混音及静音空隙，然后导出 PCM24。 [先混合原生片段，再处理轨道设备](../../../MUSIC_GENERATION_ENGINE.zh.md#mix-native-clips-before-the-track-device)

可选的推子后试听在设备增益之后、转换为 PCM24 前应用声道增益、声像和静音。立体声采用线性平衡，单声道要求声像居中。 [试听应用已保存推子和声像后的输出](../../../MUSIC_GENERATION_ENGINE.zh.md#listen-after-the-saved-fader-and-pan)

已保存的轨道自动化以原始 Score 时钟计算 dB 增益、声像和阶跃静音。推子前试听保留同一区间的设备输出。 [应用已保存的轨道自动化](../../../MUSIC_GENERATION_ENGINE.zh.md#follow-saved-track-automation)

可以在目标总线的输入处试听已保存的发送。试听会应用其推子前或推子后取样点、增益与启用自动化，以及源声道的静音。所选发送与轨道直接输出保持为不同路径。 [在总线输入处试听已保存的发送](../../../MUSIC_GENERATION_ENGINE.zh.md#preview-a-saved-send-at-the-bus-input)

可同时试听一条音频轨道发往同一总线的多个发送。试听在转换为 PCM24 前合并已启用的各路贡献。 [在同一个总线输入处合并轨道发送](../../../MUSIC_GENERATION_ENGINE.zh.md#combine-sends-at-one-bus-input)

总线输入试听也能合并明确选中的多条音频轨道。每个源在共享的 Score 帧网格上运行其已保存的增益设备和发送控制。对齐信号相加后只进行一次 PCM24 转换。 [合并多条音频轨道发往同一总线的发送](../../../MUSIC_GENERATION_ENGINE.zh.md#mix-sends-from-multiple-audio-tracks)

同一示例可在应用总线增益、立体声平衡和静音后导出选定的发送信号，使用 `--post-fader`。总线自动化在共同的 Source Tick 时钟上作用于合计信号。试听止于目标通道之前。 [合并多条音频轨道发往同一总线的发送](../../../MUSIC_GENERATION_ENGINE.zh.md#mix-sends-from-multiple-audio-tracks)

用途 `--bus-gain-lane` 在总线推子之前用一个已保存的 Portable DSP 增益设备处理合计信号。所选自动化轨道必须绑定到该总线唯一的设备，帧网格和声道数与选定发送一致。 [总线设备示例](../../../../examples/sdk/portable-gain-bus-device.ostfp)

用途 `--bus-direct-source` 以纳入已保存的、直接路由到所选总线的音频轨推子后信号。同一轨道同时选择直接输出和发送时，两条路径共用一个增益处理器。 [直接路由示例](../../../../examples/sdk/portable-gain-bus-direct.ostfp)

用途 `--master-output` 可沿所选总线的直接路由连接到声道数相同且无设备的主控。试听应用两级通道控制，并从主控输出导出所选总线的信号。 [主控输出示例](../../../../examples/sdk/portable-gain-bus-master.ostfp)

试听可合计直接连接到同一主控的多条选定总线。各总线分别应用自己的设备及推子，再将对齐的总线输出相加，最后应用主控设置并转换为 PCM。 [双总线示例](../../../../examples/sdk/portable-gain-master-two-buses.ostfp)

分组主控试听可沿已保存的总线间输出路由。父总线将子总线输出与选定的本地路由相加，再经过自身设备和混音控制。只有明确选定的音频轨路由会参与。 [嵌套总线示例](../../../../examples/sdk/portable-gain-nested-buses.ostfp)

用途 `--master-gain-lane` 可在总线输出合计后、应用主控混音设置前使用一个已保存的 Portable DSP 增益设备。增益轨道须属于主控，并与混音共享帧网格和声道数。 [主控设备示例](../../../../examples/sdk/portable-gain-master-device.ostfp)

用途 `--master-track-source` 可加入轨道保存的主控直连输出，信号取自轨道推子之后。可单独试听，或与同一轨道或其他轨道选择的总线路由一起试听。 [主控路由示例](../../../../examples/sdk/portable-gain-master-device.ostfp)

对于没有设备的单声道或立体声音频轨，用 `-` 代替增益轨道，并用 `--native-sample-rate` 指定源 WAV 采样率。试听保留已保存的片段及混音设置，并可在同一帧网格上合计原生轨道和处理后的轨道。 [无设备轨道示例](../../../../examples/sdk/portable-gain-master-native-track.ostfp)

无设备路由可直接使用 Production Session 和音频素材试听，无需 Portable DSP 文档或共享库。选用增益设备时，打开输出文件前必须提供共享库。 [仅含 Production Session 的示例](../../../../examples/sdk/portable-gain-production-only.ostfp)

用途 `--list-mixer-routes` 可在渲染前检查保存的输出、发送、源采样率和候选主控路由。每条路径给出输入选择和已保存混音轨道的参数。渲染时检查时间范围和音频数据。 [混音试听指南](../../../MUSIC_GENERATION_ENGINE.zh.md#mix-sends-from-multiple-audio-tracks)

用途 `--check-mix` 取代 WAV 输出路径，使用与渲染一致的片段、PCM 范围和混音检查来准备所选区间，并初始化选定的增益设备。报告在音频处理前列出计划帧数与格式。 [混音试听指南](../../../MUSIC_GENERATION_ENGINE.zh.md#mix-sends-from-multiple-audio-tracks)

事前检查按片段报告时间线上和源 WAV 的帧范围，并记录精确的分数帧起点。它还标记被静音排除的片段，以及混音前轨道上没有片段覆盖的区间。 [混音试听指南](../../../MUSIC_GENERATION_ENGINE.zh.md#mix-sends-from-multiple-audio-tracks)

同一事前检查还报告选定混音级的通道静音区间与发送关闭区间。两者使用与渲染相同的阶跃自动化，并与片段范围共用时间线帧网格。 [混音试听指南](../../../MUSIC_GENERATION_ENGINE.zh.md#mix-sends-from-multiple-audio-tracks)

事前检查将片段覆盖区间与路由控制合并，返回所选轨道、总线或主控试听点的可能输入区间。每行保留通道路径和相关发送 ID。实际电平仍取决于 PCM 与增益。 [混音试听指南](../../../MUSIC_GENERATION_ENGINE.zh.md#mix-sends-from-multiple-audio-tracks)

用途 `--measure-output` 在导出轨道、总线或主控 WAV 时统计所有声道为零的帧数、各声道 PCM 绝对峰值及非零帧的首尾范围。测量使用写入 WAV 的量化采样。 [混音试听指南](../../../MUSIC_GENERATION_ENGINE.zh.md#mix-sends-from-multiple-audio-tracks)

测量还会合并信号可能到达同一输出点的区间，并统计区间内外的非零 PCM 帧，以及区间内的零值帧。 [混音试听指南](../../../MUSIC_GENERATION_ENGINE.zh.md#mix-sends-from-multiple-audio-tracks)

启用测量时，导出会记录完整 WAV 的 SHA-256 和字节数，包含文件头和填充字节，便于将副本与报告进行比对。

独立校验工具只使用 WAV 和 JSON，即可核对文件身份、元数据及 PCM 测量值是否与混音报告一致。

只读校验命令可在打开文件之前返回两个文件输入、参数顺序及成功结果的架构。

可选的本地 MCP 适配器复用校验工具的成功结果架构，并读取启动时选定的报告与 WAV。工具参数为空对象。

启动时注册多组混音导出后，MCP 查询会列出已批准的组合标识，调用工具时可按标识选择。

MCP 校验失败时会返回可供程序读取的原因，用于区分无效报告、文件或 WAV 元数据不符、PCM 统计或来源区间统计不符。

Phrase 试听支持从 Core 开头按 1 起算的 Source Bar。应用在目标小节重新设定有理数速度时钟，再舍入到采样帧，并拒绝跨越所选区间的音符。Windows 验证含速度变化的 6/8 小节，以每块 257 和 4096 帧处理均得到相同的 90000 帧立体声 WAV。 [试听步骤](../../../MUSIC_GENERATION_ENGINE.zh.md#audition-four-composed-bars)

应用可将所选小节的相同音符事件提交给本地 Portable DSP MCP 正弦波声部池。Windows 验证 MCP 和直接渲染的 WAV 完全一致、原 Score 与已有 WAV 不变，并且空选择不生成输出。 [MCP 试听示例](../../../../examples/sdk/render-phrase-excerpt-mcp.py)

直接试听及 MCP 客户端可依据保存的 `timeline.barOrigin` 解析显式 `--display-bar`。Windows 验证显示小节 0 与非零起点。按显示小节选择的原生 MCP WAV 与按 Source Bar 选择的直接渲染输出一致。 [乐句试听测试](../../../../examples/sdk/test_preview_generated_phrase.py)

两条试听路径均接受 `--note-velocity` 以使用保存的音符力度，将已有增益乘以 `velocity / 127`。Windows 测试力度 1、64、127 及省略值。本地 MCP 与直接 C ABI 生成相同的更改后 90000 帧 WAV，并保留默认 WAV 的身份。 [力度试听](../../../MUSIC_GENERATION_ENGINE.zh.md#audition-four-composed-bars)

两条试听路径均可重复指定 `--part`，选择主旋律、贝斯或鼓触发。Windows 在启用音符力度时，直接 C ABI 与本地 MCP 的纯贝斯片段全部 90000 帧一致。全混音哈希保持不变。 [声部试听](../../../MUSIC_GENERATION_ENGINE.zh.md#audition-four-composed-bars)

MCP 片段客户端在声部池公开 PCM24 时接受 `--sample-bits 24`。Windows 核对力度缩放后纯贝斯片段的全部 90000 帧 WAV 与直接 C ABI 一致，保留低于一个 PCM16 量化步长的样本及相同片段坐标。默认仍为 PCM16。 [PCM24 试听](../../../MUSIC_GENERATION_ENGINE.zh.md#audition-four-composed-bars)

MCP 乐句试听可在渲染前描述所选片段及输出 WAV 格式。客户端也支持仅公布 sampleBits 架构的旧适配器。

MCP 乐句示例可用独立 WAV 检查器测量临时试听，并在不保存试听文件的情况下返回时长、峰值和 RMS。

临时乐句试听可报告各窗口的峰值、峰值帧和 RMS，并遵循原生检查器的窗口数量上限。

乐句测量可通过独立 WAV 预览保存包含峰值柱和窗口 RMS 线的 SVG。

按窗口测量乐句时，可以比较采样率、声道数和帧数一致的两个 Core 或 OSTFP。结果包含峰值和 RMS 差异，并可在同一尺度下绘图。

MCP 片段示例可通过本地 WAV 摘要适配器比较两份临时试听的整段峰值和 RMS，并返回两次渲染报告和带版本的比较摘要。

MCP 片段比较通过一次协商的复音池会话提交两次试听，为每次试听指定各自的程序和 WAV 文件名。

乐句试听可公布 Source Tick 边界处的精确相对帧位置，DSP 程序保持原样。比较时每个曲谱携带自己的时钟表。

乐句测量 SVG 可在同一 WAV 帧尺度上分别标出各曲谱的 Source Tick 边界。

乐句窗口报告可使用各曲谱的速度图，包含每个实测峰值的精确分数 Source Tick。

示例在处理上限内打开 OSTFP 2.0，试听 Manifest 声明的 Core Score。Windows 验证非默认 Manifest 乐曲路径、拒绝被更改的 Score 字节，并确认经 MCP 生成的 PCM24 WAV 与独立 Core 完全相同。 [OSTFP Score 试听](../../../MUSIC_GENERATION_ENGINE.zh.md#audition-four-composed-bars)

为两个离线 Phrase 示例指定新输出路径后，均可保存已验证且带路由的 OSTFP。在 Windows 上，JavaScript 与 Python 的归档逐字节一致，保留了制作路由和附件，且生成项目的 PCM24 试听结果与提取的 Score 一致。 [带路由的 Phrase 示例](../../../MUSIC_GENERATION_ENGINE.zh.md) · [Generation 导入入口与 Phrase 示例](../sdk/API_ARCHITECTURE.ja.md#generation-entry-points)

选定较短音符时，试听将共享的起音与释放控制在最短音符换算后的帧数内。Windows 验证 200 帧贝斯音符和结束后的静音，直接渲染与 MCP 的 PCM16 相同。不足三帧的音符被拒绝。适用常规包络的片段保留原 WAV 身份。 [试听包络](../../../MUSIC_GENERATION_ENGINE.zh.md#audition-four-composed-bars)

两个 SDK 均可在发布格式的现有 OSTFP 中写入三个声部，可选仅含路由的 Production。分别核对归档与内嵌 Core 的固定身份，更新受影响的 Score 和 Production 绑定并保留混音器设置与附件。 [带路由的乐句试验数据](../../../../examples/sdk/phrase-routing.ostfp)

两小节示例使用不同目标 Clip 串接单小节 API。每个新候选都绑定至前一个已验证的 Core。只有两小节均通过检查，应用才输出一个完整结果。 [两小节 Core 示例](../../../MUSIC_GENERATION_ENGINE.zh.md#sequence-two-phrase-bars)

可独立安装的 C++ Portable DSP 库还为 Float32 缓冲区提供联动压缩器。它跨块保留检测器包络，并仅在完整块处理成功后发布输出。 [C++ Portable DSP](../sdk/portable-dsp/README.md#stereo-compression)

独立 C++ 压缩器可使用单声道或立体声侧链衰减交错主信号。切换检测布局时包络连续，被拒绝的处理块保留主信号和检测状态。 [独立侧链](../sdk/portable-dsp/README.md#standalone-sidechain)

C++ 压缩器也支持分声道主信号和检测缓冲区。Windows 验证了流中切换布局，并确认无效或重叠的检测路由会保留主信号与包络。 [分声道侧链](../sdk/portable-dsp/README.md#standalone-planar-sidechain)

可选的 C ABI 1 提供带能力标识的交错和分声道侧链调用。在 Windows 上验证了使用已安装库的 C 示例、共享包络、无效路由以及数值错误。 [C 侧链](../sdk/portable-dsp/README.md#c-abi-compressor-sidechain)

独立 Python 压缩器使用相同的可选入口，并可按布局查询支持情况。在 Windows 上验证了两种布局、缓冲区检查，以及旧版 ABI 1 库仍可执行普通压缩。 [Python 侧链](../sdk/portable-dsp/README.md#python-compressor-sidechain)

独立 WAV 压缩器支持使用采样率和帧数相同的另一个 WAV 作为检测信号。Windows 验证了混用 PCM16 和 PCM24、不同块长输出完全一致，以及失败时不会发布未完成的输出。 [基于文件的侧链](../sdk/portable-dsp/README.md#compress-wav-with-sidechain)

可选的 CLAP 示例提供立体声主输入和专用单声道检测端口。参考宿主对照独立 C++ 压缩器检查了端口元数据、原地处理、分块处理和无效路由。 [CLAP 侧链](../sdk/portable-dsp/README.md#clap-sidechain-compressor)

CLAP 侧链以物理单位公开阈值和压缩比。参考宿主验证采样偏移变更、包络连续、状态恢复，以及拒绝截断的状态或无效音频块。 [CLAP 侧链控制](../sdk/portable-dsp/README.md#clap-sidechain-controls)

Windows 参考宿主在激活新实例前加载已保存的侧链设置。使用相同的立体声主输入和单声道检测信号时，两个实例在整块与分块处理中的输出均与 C++ 直接处理逐样本一致。

在 Windows 参考宿主中，处理期间载入相同的压缩曲线后，该块的自动化不会覆盖载入的值。宿主检查连续两块分别衰减 3 dB 和 6 dB，并检查参数值刷新通知。

OSTF Tools 参考测试在带类型的目录中公开已加载 CLAP 压缩器的阈值和压缩比。Windows 宿主使用静音或有效的检测信号，在两个立体声样本上检查预览、应用和撤销。过期提案和不符合步进精度的压缩比会被拒绝，设置保持原样。

CLAP 侧链存档测试保存同一混音通道上同一插件的两个实例中的一个。测试按保存的设备 ID 在新进程中恢复每个实例，验证立体声输出，逐字节保留乐曲、WAV 和另一个实例的状态，并在撤销时恢复原始 OSTFP。重新打开后由测试提供检测信号。

重新打开测试工程后，Windows 宿主沿 Production 已保存的侧链连接从源通道定位到绑定单声道 WAV 的一帧，并核对实际的 CLAP 检测端口。端口不匹配时拒绝连接，未连接的实例接收静音。测量输出覆盖推子前、0 dB 增益的取样。

另外六个已保存的测试文件比较推子前的负二分之一采样值、减半后的推子后采样值，以及通过连接增益恢复的采样值。CLAP 实际输出的两个通道均符合预期。关闭静音跟随时，已静音源仍可提供检测信号。禁用的连接发送静音。

单独的释放测试重新打开 4,500 帧的检测区域，排除保存裁剪范围之外的 WAV 帧，并比较整块与 127 帧恢复分块下的两个立体声输出。Windows 输出与独立的包络计算一致，最后恢复到原始音量。

Python 的 CLAP 参考宿主在原生播放模式下混合重叠且未静音的单声道 PCM16 区域。它用 SDK 的速度积分换算源 Tick 边界，在保存的源范围或时间范围结束时停止各片段，并将总和送入实际检测器。测试使用 48 kHz 音频、0 dB 区域增益且无淡入淡出。 [检测器原生播放区域测试](../../../../examples/sdk/tools-editing/check_clap_sidechain_parameter.py)

JavaScript 参考宿主使用 TypeScript SDK 重新打开同一个包含多个区域的 OSTFP，并把独立混合的检测信号送入另一 CLAP 进程。测试对比各片段的哈希和时间线位置、混合后的检测信号哈希，以及全部 3000 帧立体声输出。导出内容包含 OSTFP、观测到的 Float32 音频和独立的多区域观测记录。 [JavaScript CLAP 回放](../../../../examples/sdk/tools-editing/replay-clap-sidechain.mjs)

将多区域目录传给检查器，即可离线验证导出的观测记录。检查器解析保存的路由和绑定的原生状态，从裁剪片段重建主输入与检测输入，并将保存的立体声音频与参考压缩器响应比对。分发测试会拒绝被修改的裁剪偏移和检测信号哈希、取消区域静音后重新打包的项目，以及连同立体声哈希一起修改的输出。

```sh
python -B examples/sdk/tools-editing/check_clap_sidechain_evidence.py REPLAY_DIR/native-detector-regions --verify-native-regions
```

跨平台比较现在要求 Linux、macOS 和 Windows 各提供一份多区域导出结果。先离线验证各份结果，再比对保存的项目成员、裁剪片段的标识和位置、混合检测信号的标识以及立体声 PCM。报告保留原有的单区域结果，并增加已验证的多区域输入及各平台的最大输出差。 [跨平台比较](../../../../examples/sdk/tools-editing/compare_clap_sidechain_platforms.py)

速度变化测试将同一个检测区域放在源 Tick 32 到 96，并在 Tick 64 处将速度从 128 BPM 改为 96 BPM。在 48 kHz 下，两种情况都从第 750 帧开始，速度变化时在第 2500 帧结束，固定速度时在第 2250 帧结束。原生素材片段按保存的采样率继续播放。两个参考宿主及离线检查器比对全部 3000 帧，跨平台任务要求两份导出结果。

遇到分数位置时，参考宿主只在时间线和源的精确半开区间内输出整数帧。从精确起点向上取整后的帧开始，按原始分数源位置进行线性插值。当下一采样点超出保存的裁剪范围时，保持最后一个有效采样点的值直至裁剪结束。观测记录将边界的精确分数和渲染帧数与裁剪哈希一并保存。此插值方式是参考宿主的策略。

两个 SDK 都能查询保存的原生 Audio Region 位置，包括按绑定素材采样率表示的精确时间线边界及保存的裁剪范围。CLAP 参考宿主在固定速度、速度变化和分数帧三种测试中使用此查询。 [原生 Audio Region 位置](../sdk/API_REFERENCE.md#read-a-saved-native-audio-region-placement)

批量查询按调用顺序返回相同的区域位置。CLAP 参考宿主通过一次有上限的查找读取所有检测区域位置，并按源采样率分组计算精确边界。

分数帧测试也使用原生区域位置来放置立体声主输入。在 48 kHz 下，保存的裁剪从第 399 帧播放到第 1898 帧，区域外为静音。检测输入稍后开始。两个输入的记录均标识裁剪范围和混合后的 Float32 信号。离线验证器先检查主输入的位置，再验证压缩器输出。

原生观测记录现在标明两个输入和输出的采样率及通道顺序。单独的参考适配器按 48 kHz、主输入为左至右的立体声、检测输入为单声道的请求，重新打开已经验证的分数帧 OSTFP。运行工具验证保存的归档、未被改动的请求、采集的 PCM 及返回的输入观测。适配器在渲染之前拒绝左右顺序颠倒的请求。 [原生重新打开工具](../../../../examples/sdk/tools-editing/run_clap_sidechain_host.py)

```sh
python -B examples/sdk/tools-editing/run_clap_sidechain_host.py REPLAY_DIR/native-detector-fractional HOST_RUN --native-regions --host-name "CLAP reference" --host-build BUILD_ID --host-adapter node examples/sdk/tools-editing/clap-sidechain-reference-adapter.mjs CLAP_PROBE CLAP_MODULE
python -B examples/sdk/tools-editing/check_clap_sidechain_evidence.py HOST_RUN --verify-native-regions
```

跨平台任务也验证各平台原生适配器的采集结果。它从已经验证的分数帧导出结果重建预期的重新打开请求，检查保存的请求哈希和输入观测，并对比适配器的立体声 PCM。报告保留各平台请求的哈希并记录最大采样差。 [跨平台比较](../../../../examples/sdk/tools-editing/compare_clap_sidechain_platforms.py)

CLAP 分发测试将原生探针和模块保存在 `sidechain-replay/reference-binaries`是的使用 `--require-reference-binaries` ，可按重放记录核验文件长度和哈希。该比较独立记录此项核验，以及宿主适配器的请求和 PCM 结果。

44.1 kHz 测试使用原生 WAV 素材，并以相同采样率启用参考 CLAP 压缩器。主输入区域的精确起点为第 367.5 帧，后续检测区域从第 735 帧开始，压缩器的 50 毫秒释放时间占 2205 帧。两个参考宿主及独立的重新打开适配器均比对立体声输出。离线检查器会拒绝将此归档误记为 48 kHz 的观测。跨平台比较要求提供 44.1 kHz 的重新打开记录，并在 Linux、macOS 和 Windows 上比对请求、包内文件和立体声 PCM。

原生区域增益测试在混合前将立体声主输入和后续单声道检测区域的振幅减半。较早的检测区域保持原电平。捕获记录分别保存增益和原始片段的哈希。离线验证重建输入，并检查压缩器的输出，包括独立重新打开适配器的输出。

原生取样点测试使用相同的音频区域，对比推子前和推子后的捕获结果。观测记录分别保存区域混合及路由后的检测信号哈希。离线检查器根据保存的 OSTFP 重建两种信号，拒绝观测中被修改的取样点，并验证重新打开后的立体声输出。

原生静音测试重新打开源通道已静音的推子后路径。启用 followMute 时，路由后的检测信号为静音，压缩器原样输出主输入。禁用时，输出与源通道未静音时一致。两种情况都在观测记录中保留原始区域混合结果，并独立验证路由后的检测信号。

已禁用原生路径的测试使用未静音的源通道。宿主恢复效果器，核对保存的路径与实际端口后提供静音检测信号。观测保留原始区域混合结果，并单独记录路径禁用状态。离线验证会拒绝将该路径标记为启用的观测。

已禁用的原生检测路径在保存的源素材未绑定时也可以重新打开。观测记录未绑定素材的 ID 和静音路由输入的哈希。原始包和保存的路径均保留。测试启用同一路径并确认不会写入捕获结果。

该增益编辑测试在 WAV 源未绑定的已禁用原生路径上预览更改。TypeScript 与 Python 生成相同的包成员。提交后仅更新路径增益与 Production 哈希，并保留未绑定的素材引用。保存和撤销后重新打开时保持相同的立体声输出，撤销逐字节恢复原始档案。

参考重新绑定测试为 Production 素材未绑定的 OSTFP 提供原始检测 WAV，核对已审查的档案标识和保存的 WAV 哈希、长度与音频布局。候选档案添加 WAV 和 Manifest 绑定，保留原始 Production 和 Score 字节。Windows 核对两种保存的路径状态，并拒绝过时项目、字节不同的 WAV 和已绑定的源素材。

TypeScript、JavaScript 和 Python 将原始 WAV 绑定到 OSTFP 2.0.0 中明确选定的未绑定 Production 音频资源。Musical Expression 和 Portable DSP 保留字节、Production 和 Score 校验信息及现有绑定。嵌入的历史保留项目和证据的原始字节。CLAP 和分发测试比对两套 SDK 的候选包成员。 [火灾合同](../sdk/API_REFERENCE.md#bind-the-original-production-wav)

分发测试也会在无插件的 OSTFP 中绑定立体声录音。验证所选音频区域的位置、另一资源的未绑定状态以及两套 SDK 的包成员一致性。拒绝不同的项目、音频或声明布局不符、重复绑定、输出路径冲突以及档案超限。

显式审查选项保存编辑前的 OSTFP，并针对加入 WAV 绑定的 Manifest 重新签发嵌入的包证据。测试恢复原始证据 ZIP，并核对新的可复现性断言为未知。两套 SDK 生成等价的证据文档，即使 JSON 数字格式不同。

Windows 上的参考示例读取外部 WAV，将绑定后的 OSTFP 保存为新文件，并将原始 ZIP 恢复为另一个新文件。输出路径已存在或历史 ID 未知时均拒绝执行。已验证文件导出与恢复。DAW 自身的保存与撤销仍须通过宿主的修订号检查事务验证。

已安装的 TypeScript 和 Python SDK 还使用 SQLite 测试带修订号检查的保存与撤销。两者均重新打开保存的归档、逐字节恢复原始归档，并在保存或撤销迟到时保留优先提交的修订。

两种 SDK 还通过两次审核后的编辑将两个 WAV 绑定到同一 OSTFP。最终证据引用两条 WAV 绑定。可按各自的历史 ID 逐字节恢复归档。

重新打开项目后，一次读取即可取得两个原生音频区段的位置。测试按各 WAV 的采样率核对通道、源裁剪范围和时间线位置。在完成第二次绑定前，同时请求两个区段会报告未解析的素材。

无需设备的测试将重新打开的裁剪区段渲染为 48 kHz 的有符号 16 位立体声 PCM。参考做法在转换采样率时保持前一个样本，并将单声道裁剪送往两个通道。两种 SDK 的输出逐字节一致，包括区段之间的静音。该做法仅用于此测试。

宿主制作的测试包仅缩短单声道源裁剪。两种 SDK 重新打开修改后的包，通过参考 PCM 确认立体声片段及单声道之前的静音保持一致。测试包保留两个 WAV，并在历史中保留原始包。Python 宿主验证此次裁剪的保存和撤销是否检查修订号。

同一裁剪现通过 TypeScript 和 Python 的内部暂存函数处理，适用于无设备的 Production 以及已绑定的原生 PCM WAV。写入器仅修改两个源帧字段、刷新 Production 摘要，并针对新主体重新签发经审核的包证据。分发包测试验证字节保留、精确恢复、无变化请求、过期标识、缺少证据审核、长度为零和越界裁剪。

TypeScript 和 Python 的包入口可准备原生音频区段裁剪。同一测试覆盖审核过的证据与无历史条目的普通包。预览、条件保存和撤销由宿主管理。

SQLite 参考宿主从预览时取得的检查点字节和修订准备裁剪。预览保留当前修订与保存回执。若同一项目的另一裁剪率先保存，较早预览的确认会失败且不产生回执。重试已提交的保存会返回原始回执，同时保留较新的编辑或撤销。

两种 SDK 在进行原生裁剪时都会更新仅声明资源的 Expression 和 DSP 文档的 Production 摘要及 Manifest 条目。重新打开时核验同一共享资源及原始 WAV 字节。含已编写表情轨道的包需要更广的审核，因此拒绝裁剪。

组合测试在 Manifest 中将配套文档声明排在 Production 前面。一次裁剪中，两种 SDK 均更新 Expression 的引用，逐字节保留无 Production 引用的 DSP 文档，按更新后的声明重新签发证据，并按历史 ID 精确恢复裁剪前的归档。

两种 SDK 还可按源 Tick 暂存原生音频区段移动，沿用相同的依赖和证据策略。48 kHz 参考 PCM 证实单声道片段从输出帧 11250 移动到 5625，而立体声片段保持精确一致。测试拒绝负起点以及终点超出安全 Tick 范围的移动。

第二个移动测试跨越从 128 BPM 到 96 BPM 的速度变化。两种 SDK 保留原生源裁剪，并以 48 kHz 取得相同的精确帧分数及就近取偶索引。两个 SQLite 参考宿主验证了预览、保存、过期确认、撤销及原始保存回执恢复。

重叠测试将两个普通区段移到同一 Tick 区间，并保留两份 WAV 和已保存的淡变字段。两种 SDK 返回的包字节一致。共享 Production 验证拒绝淡变总长度超过区段长度的情况，也拒绝在有受管理音频分组的项目中移动区段。

无设备的重叠测试按已保存的线性 Tick 淡变，将重新打开的两个区段渲染为 48 kHz 输出。先将两路相加，再一次性舍入为有符号 16 位 PCM。JavaScript 和 Python 参考结果的 47 个立体声帧全部一致，包括手工核对的淡变边界采样值。源采样率转换保持前一个采样值。

可变速度测试在立体声淡入中途从 128 BPM 变为 96 BPM。两个参考实现均使用各 Tick 边界的精确帧位置来求取每个输出样本的淡变值。86 个立体声 PCM 帧逐字节一致，包括速度变化两侧的采样值。

有限 Visit 选择源区间 [0, 1) 和 [2, 3)，两者之间发生硬切。两个参考实现均使用原始区段偏移和切换点的小数帧播放位置。55 个 PCM 帧逐字节一致，包括进入已保存淡出的位置。

第二个 Visit 从下一 Performance Tick 起重复两个源区间。两种 SDK 对每个 Visit 均返回相同的局部源切片和原生相位。参考宿主在两个 Visit 间保持同一个输出采样时钟，因此重复段以不同的小数帧相位开始。110 个立体声 PCM 帧逐字节一致。

已保存的音频录制组覆盖仅在第二次 Visit 为房间声 Comp 选择显式静音。两个参考宿主均使用 SDK 返回的活动音频区段切片。前 55 个 PCM 帧与普通重复一致，第二次 Visit 只保留立体声源。原始房间声 WAV 仍已绑定且字节保持不变。

另一项测试只在第二次 Visit 选择不同的房间声 Comp。两种 SDK 均报告此 Visit 中其绑定输出可听，并在 Visit 外相同的源 Tick 保留已保存的默认选择。两个参考宿主的 110 个 PCM 帧全部一致，包括原来的第一次 Visit，并保留两份房间声 WAV。

Windows 测试样例还从已核对的 OSTFP 原件生成第二次 Visit 的选择候选，并在包历史中保留该文件。Python 通过 SQLite 验证预览、保存、过期保存拒绝、撤销、过期撤销拒绝以及保存回执重放。JavaScript 重新打开候选、恢复历史条目，并将恢复的每个成员与自行绑定 WAV 的结果比对。测试样例负责写入 Production 选择。通用 SDK 写入器和独立 DAW 验证仍待完成。

TypeScript 和 Python 的公开 API 为一个有限 Visit 生成 Comp 或显式静音的候选。清除 API 移除对应的覆盖，使播放采用 Audio Take Group 已保存的选择。清除不存在的覆盖会返回原始归档，其他 Visit 的设置会保留。无设备的项目可包含仅声明资源的 Expression 和 Portable DSP 文档。SDK 更新已有的 Production 引用摘要，保留未引用 Production 的文档和共享资源。命令行示例为每个结果创建新文件。

JavaScript 和 Python 参考宿主会预览清除第二次 Visit 的显式静音，再通过 SQLite 核对修订并保存。撤销会恢复宿主保留的原始 OSTFP 字节。如果选择另一 Comp 的并发编辑已保存，过期的保存或撤销不会覆盖该编辑。两个宿主均会重新打开每种结果、核对第一次 Visit 的显式选择，并针对默认、静音或另一 Comp 的预期输出核对全部 110 帧立体声 PCM。独立 DAW 的验证仍待完成。

Visit Comp 写入器也接受显式的包证据审阅信息。写入器刷新受支持的附属文档引用，归档原始输入字节，并为更新后的 Manifest 重新签发证据。参考宿主测试了两次已审阅的编辑以及核对修订后的保存和撤销。每个宿主都能精确恢复自己的两份原始归档。不同语言保留的成员字节一致，重新签发的证据描述等价内容。历史标识对应各宿主自身的归档字节。

Visit Comp 编辑会保留使用内联基本维度、Source Tick 以及曲目或 Core 轨道目标的已编写 Expression 轨道。设置或清除 Comp 后，两个 SDK 均核对轨道目标及插值结果。Production 实体目标仍需要独立的编辑约定。

Visit Comp 编辑还可保留独立的增益和 FIR 效果或工具，它们只有一个必需的主输入且无图参数。测试使用固定的 Production WAV 作为 FIR 核，并改变重复 Visit 是否播放与该素材相关的 Comp 输出。在两种编辑前后显式运行处理图，结果一致。写入器核对已绑定的核依赖，图中仅更新现有的 Production 引用摘要。侧链和替代渲染仍不在此范围内。

Visit Comp 编辑可保留绑定到唯一 Audio Track 插槽的已启用 Portable DSP 效果，适用于相同的固定图子集。参考宿主解析已保存的轨道、设备、图和主输出路由。在 Visit 入口从选中的原生 Audio Region 读取一帧，并显式执行图。默认 Comp、另一 Comp、静音和清除覆盖均在两个 SDK 中产生预期样本。声道数不匹配的插槽会被拒绝。完整混音渲染与原生插件路径仍待验证。

带路由的测试在连续的 48 kHz 时钟下，将两次 Visit 的完整房间信号一次性送入双抽头 FIR。通过直接卷积核对前一个样本在硬切和重复边界处的贡献。两个参考宿主都先将滤波后的房间信号与未经处理的立体声轨道混合，再量化为 PCM16。默认、另一 Comp、静音和清除覆盖的全部 110 帧立体声输出一致，且四种状态中的第一次 Visit 相同。此测试覆盖单一固定输入的已保存音轨效果，通用混音器路由仍待验证。

四插槽 Audio Track 测试按保存的设备顺序应用增益、硬削波和 FIR，并旁路另一增益设备。改变第二次 Visit 的 Comp 后，两个 SDK 的全部 110 帧 PCM 一致。调换增益和硬削波的顺序会改变输出，取消零增益设备的旁路也会得到不同的输出。第一次 Visit 保持一致，对照结果验证参考宿主遵循已保存的顺序和旁路状态。

带审阅的四插槽测试会预览并保存清除覆盖的操作，在撤销时精确恢复使用另一 Comp 的归档，并在并发编辑先保存时保留显式静音。两个 SQLite 参考宿主为每种结果重新打开项目并渲染全部 110 帧。重新签发的证据引用更新后的 DSP 文档，效果链保留相同的插槽顺序、旁路设置和作为核的 WAV。该测试使用一个显式主输入。

测试把重复播放的房间轨道接到另一 Audio Track 的压缩器检测端口。参考宿主使用已保存的端口绑定、Visit 播放通断状态和已绑定的 Audio Region 区间组装输入信号。两个宿主的全部 110 帧检测输入一致。推子后取样将信号减半；跟随静音或禁用连接时输入为零。显式静音只影响第二次 Visit。忽略源声道静音时，主输出路由被阻断，检测信号依然可用。

Portable DSP 串行渲染器接收一个由图端口 ID 指定的侧链信号。两个 SDK 均用 110 帧的 Visit 测试核对压缩器输出、可选静音、缺失必需信号、端口和长度不符、尾部补零、处理上限和非有限检测帧。宿主组装并提供侧链信号。

Visit Comp 编辑支持已保存的从单声道或立体声 Audio Track 直连单压缩器 Portable DSP 图的路由。立体声测试使检测信号的峰值在第二次 Visit 从左声道转到右声道，并验证两个输出声道使用同一增益。两个 SDK 均清除覆盖设置、比较重新打开的全部 110 帧（48 kHz）、验证带修订检查的保存和撤销，并拒绝接入立体声检测器的单声道来源。独立 DAW 的符合性仍待验证。

参考宿主还重放已保存固定增益插入效果的检测信号来源。两个取样点都应用 4 倍增益，推子后取样还会应用保存的 0.5 倍声道增益。旁路恢复原来的检测电平。测试核对全部 110 个单声道帧，并在 Visit 编辑、保存和撤销时保留插入效果、取样点和路由。

第二个源轨道测试按保存的顺序应用增益和硬削波，再在推子后取样。调换设备顺序或先应用推子都会改变检测信号。两个 SDK 均核对全部 110 个单声道帧，并在清除第二次 Visit 的覆盖设置、保存和撤销时保留两个设备插槽的处理链。

检测信号来源的双抽头内联 FIR 在播放跳转和重复 Visit 边界处连续处理。第二次 Visit 静音时，仅首帧保留上一次 Visit 的贡献。两个 SDK 将检测信号和压缩器输出与直接计算对照，在编辑中保留滤波核，并拒绝超出依赖检查预算的系数。

相同的双抽头 FIR 可通过 Manifest 中的显式绑定读取系数文件。在第二次 Visit 已选择、静音或已清除覆盖设置的情况下，两个 SDK 均核对了与内联测试一致的全部 110 帧检测信号和压缩器输出。保存时保留系数的原始字节。缺少绑定、系数数量不符或系数非有限时拒绝编辑。

两个 SDK 还将从已绑定的 Float32 WAV 截取的两个 FIR 系数与相同的内联参考进行对照。窗口在 WAV 首帧之后开始，保存编辑时保留整个资源。测试拒绝越界的窗口、采样率不符及声道数不符。

立体声 WAV 测试通过 parallel 映射为左右声道应用不同系数，并验证压缩器对两个输出声道应用同一增益。条件相同的 mono-shared 测试保持左侧检测信号，同时改变右侧检测信号。两个 SDK 均在 Visit 编辑、保存和撤销过程中保留 WAV 与路由，并拒绝将单声道 WAV 用作并行立体声滤波核。

侧链检查 API 返回已保存的来源声像。参考宿主用线性立体声平衡比较居中与 +0.5 的声像。声道推子和声像均不作用于推子前的检测信号。推子后，左侧为居中电平的一半，右侧与居中电平相同。测试验证 Visit 编辑、保存和撤销保留声像。此平衡方式由参考宿主采用。

阶跃声像测试在播放跳转后按各 Visit 的原始 Source Tick 读取保持值。开始时使用保存的 +0.5；跳过的 Tick 1 发生变化，Source Tick 2 使用保持的 −0.5。第二次播放重复同一变化。两个参考宿主验证了推子后检测信号变化、推子前信号一致，以及 Visit 编辑、保存和撤销后保留自动化轨道。

同一检测信号来源同时使用阶跃推子和声像时，推子增益从一半变为单位增益后，推子后检测信号的振幅是只改变声像的对照信号的两倍。两个参考宿主在每次 Visit 中核对该变化，并确认推子前信号一致。保存和撤销均保留两条自动化轨道。

线性增益和声像测试根据速度与 Visit 分段求出全部 110 个输出帧的小数 Source Tick。参考宿主在连续曲线的整数 Tick 求值之间插值，并与直接公式对照。两个宿主在跳转、重复播放和保存 Comp 编辑时均保留曲线。取样策略由参考宿主采用。

另一项线性自动化测试在首个声像点之前使用保存的声像值，并在播放源跳转之后保持推子的最后一个控制点。两个宿主均用分段曲线核对全部 110 帧，并在保存和撤销中保留两条自动化轨道。每次重复 Visit 都使用其原始 Source Tick 对应的曲线区段。

OSTFP 测试文件将两条无效果器的立体声音轨直接汇入无效果器的总线，再将推子后的混音发送给压缩器检测器。Windows 上的 JavaScript 和 Python 参考宿主核对了 110 帧，并为清除重复段覆盖和设置显式静音生成了相同的候选文件。一条音轨静音时另一条仍有信号。带修订检查的保存和精确撤销保留路由与 WAV 素材。嵌套总线输入会被拒绝。 [Fixture](../../../../tools/check_production_wave_binding.py)

同一总线现在也可提供推子前信号。Windows 上的 JavaScript 和 Python 参考宿主在保存的总线衰减、偏右平衡和两种静音策略下对比了 110 帧。总线静音会断开主输出路径。连接忽略源静音时，检测器仍能接收混音。清除重复段的选择后，保存和精确撤销都会保留取样位置与静音策略。

Visit 编辑器保留检测器总线及两条直接输入音轨的阶梯和线性增益及声像。Windows 上的 JavaScript 和 Python 宿主以原始 Source Tick 对比了 110 个立体声帧。音轨自动化在求和前只影响该轨信号，并送达总线的两种取样。总线自身控制仅作用于推子后取样。保存和精确撤销保留输入自动化轨道以及 WAV。本测试中指向压缩器所在通道的自动化轨道会被拒绝。 [Fixture](../../../../tools/check_production_wave_binding.py)

Windows 单效果器测试在自动化推子和总线求和前对其中一条输入进行硬削波。两个宿主对比了 110 个立体声帧的检测信号和压缩器输出，辨别出反向处理顺序，旁通时结果与无效果器对照一致。清除重复段选择后仍保留图，精确撤销恢复原始文件。同一个设备槽会拒绝 tanh 饱和器。

另一个测试将左右系数不同的两抽头 WAV 内核绑定到输入总线的一条音轨。两个宿主验证了跨源时间跳转和重复段的连续 FIR 历史。若在重复段将该轨设为显式静音，上一样本仍会贡献一帧，另一条音轨会继续播放。保存和精确撤销保留 WAV 字节和绑定。缺少绑定或超出 DSP 检查预算的立体声内核会被拒绝。

直接输入总线的音轨可以串联受支持的源效果器。两个 Windows 宿主确认，先增益后硬削波和逆序处理在求和前的结果不同。旁通增益后与仅硬削波的对照一致。清除重复段选择并保存时保留两个图和设备槽顺序，精确撤销可恢复原始文件。

检测器总线本身也支持相同的源效果器。两套 Windows 参考宿主先对立体声求和结果进行硬削波，再进行检测取样，并区分了与逐条输入削波的不同。总线推子和声像仅影响推子后取样。旁通可恢复未处理的求和信号。清除重复段选择时，保存和精确撤销保留图与路由。编辑器不支持无关总线上的效果器。

Visit 编辑器接受两条以上直接输入检测器总线的立体声音轨。在三输入测试中，第三条音轨仅贡献右声道，将其静音可恢复双输入对照。重复段显式静音时，其余音轨在两类取样中均保留信号。两个压缩器可读取同一总线上的不同取样点。超出检查预算的路由在生成候选文件前会被拒绝。

Visit 编辑器保留检测器路径中嵌套的立体声总线输出。在 Windows 测试中，内层总线先对前两条音轨进行削波并应用其静音、增益和声像，随后检测器总线加入第三条音轨。两个 SDK 验证两种取样、内层总线阶梯自动化、重复段显式静音、带修订检查的保存和精确撤销。在此范围内会拒绝循环路由与只有一路输入的内层总线。

检测路径也可接收已启用的立体声发送。两套 Windows 参考宿主在主输出单独进入主控的音轨上验证了发送增益与推子前后取样的位置。禁用发送或静音信号源时，该路对检测器的贡献被移除。清除重复段选择并保存、精确撤销时，发送与独立输出均被保留。

Visit 编辑器保留检测器路径中总线的阶跃静音自动化。在 Windows 测试中，源位置跳转后总线停止普通输出。检测信号按设定跟随静音，并在重复 Visit 开始时恢复。JavaScript 和 Python 对比了 110 帧，并验证了带修订检查的保存和精确撤销。

多级总线测试还在检测器总线已静音且 `followMute` 关闭时，验证上游总线的阶跃静音。每次上游静音期间，检测器仍接收独立的第三条音轨，并在重复 Visit 开始时恢复上游信号。清除已保存的 Visit 覆盖后再次比较，并验证带修订检查的保存和精确撤销。

Visit 编辑还会保留已验证检测路径中源音轨的阶跃静音。Windows 参考宿主在源位置跳转和重复时对比两种静音策略下的直接检测输入，以及混音器输出和推子前发送。清除覆盖、保存和撤销都会保留自动化轨道。无关音轨的静音自动化会被拒绝。

连续 Visit 测试将阶跃静音点设在源区段内部。在 48 kHz 下，检测器的直接输入和经总线输入都在从零计数的第 24 和 79 帧改变状态，并在第 55 帧恢复非静音状态。Windows 参考宿主与静音及非静音对照信号比较，并验证清除 Visit 覆盖仍保留切换且支持精确撤销。

Windows 参考宿主还验证推子前发送在其音轨静音的同一 Source Tick 启用。该发送在音轨解除静音后才提供信号。其他总线输入始终保留。110 帧比对涵盖首次 Visit、重复和清除覆盖，并验证带修订检查的保存与精确撤销。

Visit 编辑器还会保留检测器路径上普通原生音频区段的增益和静音自动化，前提是素材已绑定。Windows 参考宿主比较了 110 帧，其中一个区段独立自动化，另两路输入不受影响。测试验证终点数值不会延长区段，保存和撤销会保留自动化，受 Comp 管理或路径外的目标会被拒绝。

对于源音轨带有 FIR 效果、且直接连接检测器的路径，Windows 参考宿主还对比了 110 个立体声帧在小数源节拍处的区段线性增益。测试确认将增益放在 FIR 之后会得到不同的采样值，区段增益不包含结束点，并且清除另一条音轨的 Visit 覆盖不会改变检测输入。

同一 Visit 编辑也支持已绑定素材、采用 fit 模式且音高策略为 followRate 的普通音频区段。Windows 参考宿主将小数源节拍映射到带非零起点的 63 帧裁剪范围，对比检测器直接输入中的 110 个立体声帧的线性区段增益，并验证清除 Visit 覆盖仍保留裁剪范围和策略。该编辑会拒绝保留音高的 fit 以及超出素材的裁剪范围。

当两个宿主分别将插值后的区域增益从 dB 转换为振幅时，跨语言检测器测试按绝对误差 1e-14 比较样本。每个宿主严格核对自身侧链输入的摘要。其他检测器用例沿用现有比较规则，并继续逐字节比较保存的工程、绑定的 WAV 和撤销结果。

Windows 参考宿主还将同一检测器源音轨上重叠的 native 和 fit 区段混合后送入共用 FIR。fit 区段静音时停止向 FIR 提供新输入，滤波器状态仍保留上一帧。native 区段继续播放。比对涵盖重复 Visit、清除覆盖、保存和撤销。

TypeScript 和 Python 包读取器可查询已绑定素材的 fit 音频区段。对范围内的整数源节拍，它返回精确的有理数素材位置和已保存的音高策略。Windows 测试验证非零裁剪与区段起点、排除结束点、两种音高策略和查找失败。

fit 帧批量查询只需查找一次区段，即可映射整数和有理数源节拍。Windows 参考宿主以此查询 110 个检测器帧并与测试中的 PCM 素材位置对比。乱序或重复的输入仍按原顺序返回。无效的分数对、超出范围或检查预算耗尽会使整个查询失败。

Plan 源节拍查询按有序有限 Visit 和保存的速度映射转换输出帧。Windows 测试验证速度与 Visit 的整数及分数边界、重复与乱序请求，以及传入 fit 区段批量查询的 110 帧。

仅包含乐谱的 OSTFP 测试检查精确十进制速度值 96.100000000000001 和 96.1。即使这两个值舍入为相同的浮点数，Windows 宿主也得到不同的有理数结果。序号不变时，将保存的 Visit 数组倒序不会改变结果。重复序号会被拒绝。

TypeScript 和 Python 的 fit 区域批量查询接受 Plan 输出帧查询返回的精确 Source Tick 分数。输入和约分后的结果中，分子和分母各有 4096 位的上限。

原生区域批量查询从保存的区域起点开始，以素材采样率对乐曲经过的时间积分。裁剪范围内返回精确素材帧，区域范围外或裁剪用尽后返回空位置。

原生区域参考测试使用 48 kHz 的 Plan 和绑定的 44.1 kHz WAV，实际读取 110 帧立体声 PCM16。JavaScript 和 Python 比较连续读取和分别请求的区块，涵盖裁剪结束与 Visit 重复。

检测器源路径上的发送可以在保存时禁用，并在播放时由阶梯自动化启用。两套 Windows 参考宿主对比了跨源时间跳转和重复段的阶梯与线性发送增益。编辑器将可能启用的发送与其源纳入依赖检查，保存和精确撤销保留自动化轨道，并拒绝检测路径之外的发送自动化。

单声道检测器总线接收匹配的单声道输入。Windows 上的 JavaScript 和 Python 测试使用两个单声道 WAV，将总线合流与各个输入对比，并验证硬削波、旁通和两种取样。重复段显式静音时另一条音轨仍有信号。保存和精确撤销保留 WAV 和路由。

Visit 编辑器保留单声道音轨与另一条独立立体声音轨输出到立体声检测器总线的路径。Windows 参考宿主以等幅复制和等功率居中声像对比同一个项目的 110 帧。检测器信号随宿主规则而变化。两套 SDK 在保存和精确撤销时保留路由与素材，并拒绝将单声道信号直接接入立体声检测端口。

支持反向的混音路由。立体声与单声道音轨共同输入单声道检测器总线。Windows 参考宿主使用平均和等功率下混对比同一个项目的 110 帧。清除选择与精确撤销保留路由及 WAV 字节。将立体声信号直接接入单声道检测端口会被拒绝。

带审阅的保存与撤销测试也包含该绑定了 Production 摘要的 FIR 图。两个宿主重新打开保存后的变更、撤销恢复的原始归档和并发编辑的结果，并向 FIR 传入相同的显式输入。测试检查新证据是否引用更新后的 DSP 文档，并验证即使 Manifest 与证据摘要一致，DSP 的 Production 引用过期也会阻止重新打开。

释放测试通过两个独立的 WAV 绑定和不同的保存偏移解析立体声主输入和单声道检测输入。Windows 宿主检查裁剪区间、逐样本比较不同块大小的输出，并验证输出准确恢复为保存的立体声主输入。

JavaScript 和 Python SDK 分别打开同一个保存的路由和 WAV 裁剪区间。Windows 测试核对裁剪内容，并逐字节比较两个原生 CLAP 进程输出的全部 4,500 帧 Float32 立体声音频。

Windows 参考宿主在插件清单中找不到对应 CLAP 效果时检查保存的旁通策略。宿主报告插件缺失，并预听未经处理的主输入。离线修改乐曲标题会逐字节保留两个 WAV 和不透明设备状态，并保留侧链路由。新 CLAP 进程可从编辑后的 OSTFP 复现原始处理输出。

测试将相同的离线编辑和重新播放检查扩展到静音和仅报告。清单中包含显示名称相同但 ID 或格式不同的条目。参考宿主按精确的格式和 ID 选择渲染器，并在三种保存策略下均报告效果不可用。

CLAP 回放验证材料包含保存的 OSTFP、实测 Float32 PCM 和验证记录。独立检查器验证状态、路由、两个绑定的 WAV 裁剪区间，并根据检测信号计算响应。它还可以在不加载插件的情况下核对外部宿主提供的立体声 PCM。

采集检查器可在新记录中保存提交方提供的宿主名称、构建版本、输入压缩包标识和 PCM 标识。检查器根据原始测试工程核对 PCM，并将工程路由恢复标记为未验证。Windows 测试核对了实际参考宿主采集结果，并拒绝不同的输入工程和被篡改的路由声明。

可选的宿主路由观察将实际检测端口、源通道、设备状态和两个 WAV 区间与工程文件及采集的 PCM 关联。Windows 参考测试独立核对记录，并拒绝不同的端口、源、裁剪区间、设备或采集标识。记录报告参考工程的一致性，并单独保留 DAW 路由恢复状态。

保存前后对照覆盖通过 OSTF Tools 修改阈值和压缩比并保存到绑定的 CLAP 状态。新进程重新打开已编辑工程。检查器核对两次立体声采集，并确认路由、输入裁剪区间、另一实例的状态及其他工程成员保持一致，同时拒绝用原始采集作为保存后结果。

宿主采集记录可以验证提交的已保存 OSTFP，以及重新打开后的 PCM。检查器比较预期的状态变化和保留内容，不受 ZIP 成员顺序影响，并将可选路由观察绑定到提交的工程。Windows 参考测试拒绝旧 PCM 和无关的混音修改。

参考运行器在独立的保存与重新打开进程中调用宿主适配器。Windows JavaScript 适配器使用实际的 CLAP 测试插件与 TypeScript SDK 写出已编辑 OSTFP，再以新的调用读取文件，并导出立体声 PCM 和路由观察记录。运行器验证这些输出，并拒绝对提供的输入文件的修改。

Linux、macOS 和 Windows 任务共用一个发布检查器，核对 OSTFP 对照回放、外部采集以及适配器分别保存和重新打开的操作。macOS 和 Windows 的产物与 Linux 包含相同类别的记录。共用检查器已在 Windows 本地运行。

离线比较任务重新验证各平台的导出结果、比较保存的工程成员和输入绑定，并测量三个采集阶段的立体声 PCM 差异。GitHub Linux 与本地 Windows 的每次采集均产生逐字节一致的 4,500 帧 PCM。报告保留各平台的原生二进制文件标识。

TypeScript 和 Python 可以暂存对限定范围内 Production Session 的检测输入增益修改。Windows 回放比较了两套 SDK 修改后的成员。原生 CLAP 回放验证了降低约 6.02 dB 后检测信号振幅减半，且立体声输出与独立计算一致。修改保留 Score、WAV 和原生状态的字节，并拒绝过时的压缩包、错误的目标或超出范围的增益。 [火灾合同](../sdk/API_REFERENCE.md#edit-a-saved-sidechain-connection-gain)

增益编辑测试为同一个 CLAP 效果器的两个实例分别保存检测输入连接。修改第二条连接会保留第一条连接的字段和禁用状态。重新打开两个实例后，第一路检测输入保持静音，其立体声输出与原始输入一致。

Windows 参考实现会在提交音频前拒绝把声明为立体声的源连到实际的单声道检测端口。即使绑定了单声道 WAV 且端口 ID 相同，也会检查声明的声道数。Python、JavaScript 和离线证据验证器都会拒绝同一个保存样例。

TypeScript 和 Python 将保存的侧链与宿主提供的原生输入元数据进行比较。Windows 参考测试验证了 CLAP 和 VST3。macOS 的 AUv3 参考测试重新打开保存的状态，匹配单声道辅助输入，并拒绝立体声源和误接主输入的情况。原生渲染的四个采样值均符合预期。 [检查原生输入](../sdk/API_REFERENCE.md#check-a-saved-sidechain-against-a-live-native-input) · [macOS 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47809251715/job/146595111651)

在 Windows x64 上重新准备 VST3 参考处理器后，44.1 和 48 kHz 两种采样率下，两种分块的侧链 PCM 都完全一致。调用期间未观测到共享 Debug CRT 或进程 I/O 活动。结果仅覆盖参考处理器。DAW 调度和设备输出另行测量。

macOS 的 AU 回放使用起始帧不同的主信号和检测信号 WAV 并通过测试。参考验证器可从提供的 OSTFP 重建输入截取范围，并离线复核保存的路由观测和 PCM 捕获。 [保存的 WAV 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47810291366/job/146598630208)

macOS 的 AU 参考捕获已下载并在 Windows 复核。独立宿主验证器采用与 CLAP 适配器相同的重开参数顺序。它核对输入 OSTFP 原始字节、设备、端口、源截取范围和 PCM，并能离线重新验证保存的结果。 [AU 捕获产物](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47811280069/artifacts/16056556104)

独立原生 AU 宿主的凭据也通过了 Windows 离线验证。保存增益对比使用与 CLAP 参考样例相同的 TypeScript 和 Python 写入 API，并保留 AU 状态和源音频截取范围。 [原生 AU 宿主成果物](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47812604346/artifacts/16055952336)

保存增益验证器会离线一并核对编辑和原始重开。Windows 模拟 AU 探针测试中，它拒绝了不一致的 TypeScript 结果和冒充原始重开的编辑后捕获。 [核对 AU 保存的增益](../examples/sdk/tools-editing/README.md#check-an-au-auxiliary-input)

TypeScript 和 Python 按连接 ID 提供保存的侧链控制值。CLAP 参考实现使用同一结果处理取样点、增益和静音跟随。AU 证据验证器用它来获取保存的检测信号。 [保存的侧链控制值](../sdk/API_REFERENCE.md#read-saved-sidechain-controls)

宿主也可按设备 ID 列出保存的路由，顺序与 Production 文档一致，并包含已禁用的连接。CLAP 回放和 AU 重新打开适配器通过此查询查找所选设备的检测器连接。 [查找设备的侧链连接](../sdk/API_REFERENCE.md#read-saved-sidechain-controls)

macOS 上原生 AU 增益编辑及两份重开捕获通过了 Windows 的独立验证。TypeScript 和 Python 输出的归档成员字节一致，只有选中的增益及 Production 摘要发生变化。 [原生 AU 保存增益成果物](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47814767167/artifacts/16057582836)

可选的本地 PCM16 MCP 服务器公开已安装的独立压缩器，返回新 WAV 文件名与处理元数据。Windows 标准输入输出测试验证不同块长度下的完整输出与直接 CLI 一致，旧版库不公开该操作。 [本地 PCM16 压缩器](../sdk/portable-dsp/README.md#compress-wav-over-mcp)

独立 Portable DSP 侧链 WAV 工具支持在联动峰值检测前调节检测增益。CLI、MCP 和保存测量的重放采用同一设置。Windows 测试覆盖衰减、紧凑 PCM24 检测信号无削波放大，以及含阈值与压缩比自动化的重放。

[共享检测输入验收](SDK_ADOPTION.md#share-a-saved-detector-between-vst3-and-clap)

独立 WAV 侧链事件更改不同参数时可以共用帧号。WAV 适配器会在调用原生压缩器前合并这些事件，拒绝同帧重复更改同一参数，并在测量报告中保留输入事件数量。

独立侧链曲线检查可验证同步 WAV 输入与自动化计划而无需渲染。CLI 不需要原生库。只读 MCP 操作返回相同的帧范围、原始事件数和不同变更帧数。

只读 CLI 和 MCP 曲线检查可返回合并后的曲线计划，每个变化帧一条记录，保留声明的 dB 值和省略参数。Windows 参考测试重新渲染返回的计划，并核对输出逐字节一致。

只读侧链曲线检查可报告两个输入 WAV 的 SHA-256，以及原始曲线按对象键排序、以紧凑 UTF-8 JSON 序列化后的 SHA-256。Windows 测试覆盖独立计算哈希、输入变动，以及拒绝检查过程中被修改的 WAV。

独立侧链曲线渲染可以要求只读检查返回的 inputIdentities。CLI 和 MCP 在渲染前核对已检查的 WAV 和原始曲线，在发布前再次检查 WAV 文件状态。Windows 测试覆盖已变更的输入及发布前修改的检测 WAV。

独立 WAV 侧链曲线可在绝对帧同时更改阈值、压缩比与检测增益。旧事件沿用先前的增益。Windows 测试覆盖紧凑 PCM24 立体声检测、增益替换与保持，以及 CLI、MCP 和测量记录的精确重放。

独立 WAV 侧链自动化允许事件只更新发生变化的参数。每个绝对帧至少要指定阈值、压缩比或检测增益之一。有效值一致时，完整事件与部分事件生成相同 WAV。

工作流客户端可将压缩后产物交给独立的本地检查工具。工具对齐原始与处理后的窗口，返回各声道峰值与 RMS。Windows 以解码后的 PCM 独立核验这些值，并覆盖末尾短窗口和空输出。 [实测比较](../sdk/portable-dsp/README.md#measure-wav-compression)

独立 C++ 库对交错或平面 Float32 缓冲区应用零前瞻采样峰值限幅。共享增益和释放状态在有效块之间延续。Windows 原生及安装后使用方测试覆盖样本上限、不同块布局、重置及拒绝无效块。 [独立限幅器与设置](../sdk/portable-dsp/README.md#sample-peak-limiter)

两个 SDK 将 Core 5.4.0 或 6.0.0 的非递减 Source Tick 映射为约分后的精确帧分数和中点取偶后的样本索引。它们使用保存的阶跃速度 BPM 记号及与原生音频相位相同的积分方法。Windows 验证小数 BPM、半帧中点以及不同语言绑定的 Portable DSP 试听输出一致。 [源刻度转帧 API](../sdk/API_REFERENCE.md#map-core-source-ticks-to-sample-frames)

分发测试在两种已安装的 SDK 中验证 Source Frame 契约，覆盖 Core 5.4 的非零位置、Core 6.0 跨速度变化的精确十进制 BPM、舍入中点以及无效时钟或上限。

共享的 Source Frame 案例将相同 Core 字节传给四种绑定。测试比较共同范围内的精确分数，以及原生分数组件超过 64 位或 TypeScript 和 Python 的舍入位置超过安全整数范围时的拒绝。 [共用用例](../../../../sdk/fixtures/core-source-frame-interop.json)

独立 C++ 硬削波对 Float32 缓冲区应用驱动、对称的湿信号上限及干湿混合。支持交错和平面缓冲区，不保存流状态，并在写入前拒绝非有限样本。Windows 测试覆盖精确阈值、分块与安装后的使用方。 [独立硬削波](../sdk/portable-dsp/README.md#standalone-hard-clip)

独立 C++ tanh 饱和器沿用相同的控制参数和缓冲区契约，但采用独立的软传递曲线。Windows 测试覆盖传递值、同一构建下不同分块的完全一致，以及使用已安装的 C++ 库。 [独立 tanh 饱和](../sdk/portable-dsp/README.md#standalone-tanh-saturation)

独立 C++ 库支持调用方指定内存预算的正前瞻及流末尾的有界排空。Windows 测试覆盖延迟前缀、尾部、块切分、无效输入和重置。此试验不涵盖插件的延迟报告。 [前瞻示例](../sdk/portable-dsp/README.md#standalone-limiter-lookahead)

可选 C ABI 为交错缓冲区公开独立限幅器。安装后 C 使用方检查零前瞻、正前瞻的延迟、排空及重置。Windows DLL 核验确认新增三个导出及 ABI 版本 1 原有的全部 26 个导出。 [通过 C 使用限幅器](../sdk/portable-dsp/README.md#c-abi-sample-peak-limiter)

独立 Python 示例通过 ctypes 使用同一已安装的库。Windows 测试检查连续缓冲区间的释放、重置、后段出现的数值错误及兼容不带限幅器函数的早期 ABI 1 库。 [Python 限幅器示例](../sdk/portable-dsp/README.md#python-sample-peak-limiter)

独立 Python 示例还可报告启动延迟并将尾部排入调用方持有的 Float32 缓冲区。Windows 测试覆盖部分排空、重置、无效容量，以及仍支持零前瞻的早期 ABI 1 库。 [Python 前瞻示例](../sdk/portable-dsp/README.md#python-limiter-lookahead)

WAV 限幅器在 PCM16 量化后也应用上限。Windows 验证位于 PCM16 量化阶之间的 −1 dBFS 上限、不同块大小输出一致、空输入与截断输入，以及保护已有文件。 [WAV 命令和描述符](../sdk/portable-dsp/README.md#limit-peak-in-pcm16-wav)

可选 WAV 前瞻命令移除原生启动延迟，并使用排出的样本维持原时长。Windows 验证不同块大小完全一致、短输入以及选定上限在 PCM16 量化后仍得到遵守。JSON 描述符列出正前瞻帧数和历史所需的字节预算。 [延迟补偿 WAV 命令](../sdk/portable-dsp/README.md#limit-wav-lookahead)

可选本地 MCP 服务器在导出相应 C ABI 的库中发现 WAV 限幅器。Windows 验证输出与直接 CLI 的字节一致，旧版库不会公开该工具。 [MCP 参数与结果](../sdk/portable-dsp/README.md#limit-wav-over-mcp)

本地 MCP 服务器单独发现补偿延迟的 WAV 前瞻工具。Windows 验证 CLI 与 MCP 产物字节一致、无效内存预算及目标路径的处理，以及有无前瞻库的发现差异。 [MCP 前瞻调用与结果](../sdk/portable-dsp/README.md#limit-wav-lookahead-over-mcp)

可选独立 CLAP 限幅器通过 CLAP 延迟扩展报告配置的前瞻长度。Windows 宿主试验核对两种采样率下的 48 和 45 帧、音频对齐与重新激活。独立验证器通过该固定设置预览的所有适用检查。生产 DAW 延迟补偿尚未验证。 [CLAP 延迟与源代码](../sdk/portable-dsp/README.md#clap-lookahead-limiter)

CLAP 宿主回归测试在两种激活采样率下比较规则与不规则块长的前瞻限制器立体声输出，也检查原位缓冲区处理。

x86-64 适配器仅在音频处理期间将次正规值清零。Windows 宿主验证成功和被拒的块处理后线程状态均恢复。可独立使用的 Portable DSP 限幅器保留原有数值契约。

独立 C++ 乐器基础组件以相对于块的音符事件渲染一个正弦波声部，输出交错或平面 Float32。Windows 验证事件顺序、跨块起音与释放、独立音符 ID，以及切换布局后输出一致。 [SineVoice API 与可运行示例](../sdk/portable-dsp/README.md#standalone-sine-voice)

使用已安装库的 C++ 示例将立体声乐器送入具有独立增益的直达和延迟路径。应用将两路相加，并验证不同块切分下 Float32 输出相同。 [乐器与效果路由](../sdk/portable-dsp/README.md#mix-a-voice-with-delay)

独立正弦波声部和声部池可在指定采样帧改变持续音符的频率，同时延续振荡器相位与包络。Windows 验证逐声部独立路由、不同分块结果一致以及已安装库的 C++ 示例输出。 [正弦波音符频率](../sdk/portable-dsp/README.md#standalone-sine-note-frequency)

Portable DSP 源码 ZIP 可由已提交的源码单独生成。归档包含源提交、成员校验和、构建说明、MIT 许可证和可选适配器。Windows 将其解压至检出目录之外，构建了库及独立 C++、C 使用方。 [独立构建与打包说明](../sdk/portable-dsp/README.md)

Portable DSP 的 CMake 安装包公布 Core 和可选 C ABI 组件，并在配置阶段诊断缺失的必需组件。

Portable DSP C ABI 安装为非 CMake 客户端提供 pkg-config 元数据。模块报告 C ABI 版本，并可从相对于安装前缀的位置解析头文件和链接库。

加载后的 Portable DSP C ABI 可通过 `portable_dsp_c_capability_id` 枚举处理器、缓冲布局、系数设计器和事件能力 ID。动态客户端保留对早期 ABI 1 库的符号检查，无法枚举时将新增事件类型的支持情况视为未知。

正弦波 WAV CLI 和本地 MCP 示例读取音源类别及事件 ID，以公布逐音符静音、增益与音高调整。无法枚举的早期 ABI 1 库仍使用独立音频验证。

在 Apple 平台上，Portable DSP 共享库在 CMake 配置期间从公开头文件生成 C 导出符号。安装校验会逐一核对构建产物能否解析公开声明。

Portable DSP C ABI 可将单声部正弦音源与声部池直接渲染到分离的 Float32 声道缓冲区。两个入口沿用交错渲染的句柄状态与事件时刻，并公布各自的布局能力 ID。

Portable DSP C ABI 固定延迟通过 `delay-planar` 支持分声道 Float32 输入和输出。同一声道可以共用相同的输入和输出缓冲区。分声道调用和交错调用共享延迟历史。

独立 Python 示例 `FixedDelay` 提供 `supports_planar`，并通过 `process_planar` 借用分声道 Float32 缓冲区。交错处理也支持较早的 ABI 1 库。

Portable DSP C ABI 压缩器通过 `compressor-planar` 接收分离的 Float32 声道缓冲区。分声道与交错调用共享联动检测器的状态，拒绝无效音频时均保留输出与包络。

独立 Python 示例 `Compressor` 通过 `process_planar` 借用分声道 Float32 缓冲区，并通过 `supports_planar` 报告支持情况。较早的压缩器库仍可用 `process` 进行交错处理。

Portable DSP 的 C 样本峰值限幅器可以处理分离的 Float32 声道，C 和 C++ 均可将前瞻尾音读入分声道缓冲区。交错与分声道布局共享待输出数据与延迟，读出尾音后均需重置才能继续输入。

独立 Python 限幅器示例通过 `process_planar` 借用分声道 Float32 缓冲区。`LookaheadSamplePeakLimiter.drain_planar` 返回写入帧数，较早且支持前瞻的 ABI 1 库仍可用 `process` 和 `drain` 执行交错处理。

Portable DSP C ABI 的低通、双二阶与 FIR 滤波器支持分离的 Float32 声道，并在布局切换时保留各声道的历史。双二阶与 FIR 在分声道调用中区分缓冲区路由错误和数值错误。

独立 Python 示例 `OnePoleLowPass`、`Biquad` 和 `Fir` 通过 `process_planar` 借用分声道 Float32 缓冲区，并报告已安装库是否支持该操作。较早的 ABI 1 库仍可使用交错 `process`。

独立 Python 处理链在共享的左右声道缓冲区上执行低通与前瞻限幅。它补偿启动延迟并输出尾音，即使输入短于前瞻，输出帧数也与输入相同。

独立 C++ 低通滤波器可在两次处理调用之间改变截止频率，无需重新分配内存，并保留各声道历史。测试比较不同分块的交错与分平面处理，检查无效截止频率被拒绝，并确认重置后仍保留新的截止频率。 [截止频率变更示例](../sdk/portable-dsp/README.md#change-the-low-pass-cutoff-while-processing-a-stream)

当 C ABI 1 提供可选能力时，C 和 Python 应用可改变同一个已准备的低通滤波流的截止频率。Python 测试还检查旧库保留的固定截止频率处理。 [从 C 和 Python 改变截止频率](../sdk/portable-dsp/README.md#change-the-cutoff-through-c-and-python)

改变 WAV 的截止频率 [独立 WAV 工具在指定输入帧改变截止频率并保留边界前的滤波历史。Windows 测试比较不同块长及 CLI、MCP 的 PCM16，并核对在第零帧切换的紧凑 PCM24。只有原生入口存在时，本地 MCP 才公开此功能。](../sdk/portable-dsp/README.md#change-the-low-pass-cutoff-at-a-wav-frame)

JSON 计划可按严格递增的输入帧顺序携带多次变更。Windows 验证了三次变更都处于同一输入块时仍保留滤波历史，并且 CLI 和 MCP 使用相同计划时输出字节完全一致。帧号重复或超出范围时不发布输出。 [安排 WAV 截止频率变更](../sdk/portable-dsp/README.md#schedule-cutoff-changes-in-a-wav)

独立示例绘制处理前后的实测峰值和 RMS，并标出切换的确切帧。Windows 上使用不同处理块长度生成的 SVG 完全一致。 [测量截止频率计划](../sdk/portable-dsp/README.md#measure-a-cutoff-plan-and-plot-the-result)

已安装库的 C++ 示例也能串联分声道低通和前瞻限幅。它使用宿主缓冲区并排出剩余输出，多种块长度下的结果均与帧对齐的交错参考匹配。

独立 C++ API 提供低通截止频率及采样峰值限幅上限、释放与前瞻的类型化描述。准备代码采用这些数值边界，并检查音频流配置和内存限额。

使用已安装库的 C++ 示例还可在准备音频处理器前，显示宿主所选采样率对应的类型化参数范围。

C++ 限幅器可在不分配内存的情况下查询所选音频流与预算所允许的最大前瞻。处理器准备时采用同一上限。

C ABI 1 的可选能力 `sample-peak-limiter-lookahead-budget` 将无需分配内存的同一上限查询提供给 C 宿主。

独立 Python 提供同一前瞻上限查询。缺少可选 ABI 1 符号时返回 `None`；已提供查询但无法使用正前瞻时可返回零。

WAV 处理链支持自定义前瞻及历史内存预算，在发布输出文件前进行延迟补偿和预算检查。

独立比较客户端可传入所选前瞻和历史预算，再对输出 WAV 分窗口比较或进行全文件汇总。

独立的平面 WAV CLI 和 Python 示例可在不渲染的情况下校验输入，并查询指定历史内存预算下的预读上限。结果区分原生查询不可用与上限为零帧。

平面渲染工具可用时，可选的本地 MCP 适配器会将 WAV 预算预检作为只读工具列出。它接收配置的音频目录中的源文件名，并返回与 CLI 相同的结构化报告。

显式设置预读或历史内存时，比较客户端在请求渲染前通过 MCP 预检预算。原生查询不可用时，渲染器仍会在准备阶段校验预算。

WAV 预算预检分块校验原始 PCM。渲染器在转换为浮点数前共用帧长度和 32 位容器内 24 位 PCM 的零填充检查。

平面 WAV 比较在渲染前、渲染后和检测后核对本地文件标识、大小与时间戳。检测到源文件变化时，客户端会舍弃比较结果。

独立 WAV 示例将单声道或立体声 PCM 分块送入低通与限幅器，保留输入的采样率、声道数和时长。采样峰值上限可在 −120 至 0 dBFS 之间配置，默认值为 −6 dBFS。

分声道 WAV 示例将每个声道实际写入的峰值报告为整数 PCM 满量程的线性比例。空输入的各声道均返回 0。

可选本地 MCP 适配器与 CLI 共用分声道 WAV 处理链描述及渲染器。工具发现要求提供分声道低通、分声道前瞻限幅和分声道排空函数。结果提供新 WAV 的文件名以及按声道排列的实际写入峰值。

MCP 示例客户端利用独立分析服务器比较写出的 WAV 和输入，并将测得的各声道峰值与处理报告核对。

比较客户端根据检查服务器公布的窗口数上限拆分长范围，确认返回窗口按顺序覆盖所请求的帧，再合并为一份报告。

分声道比较客户端也可只返回整个文件的各声道峰值与 RMS，省略窗口列表。

使用已安装库的 C++ 和弦示例为三个单音声部分配不同音符 ID 与释放时间。应用将各自的立体声输出相加，检查最后一次释放后静音及不同分块的输出一致。 [独立声部组合](../sdk/portable-dsp/README.md#mix-three-instrument-voices)

同一 C++ 和弦示例将排序后的音符事件一次性、按 8 帧和按 17 帧交给声部池，分别与独立声部混音比较。

使用已安装库的 C++ 和弦示例还可以在未使用的路径写入可播放的立体声 PCM16 WAV。测试独立读取文件，检查音符与包络位置、释放后的静音以及重复请求时文件是否保持原样。

同一和弦示例接受每样本占 3 字节的 PCM24。回归测试核对两种位深的事件时序和帧数，并验证一个在 PCM16 中会舍入为零的非零 PCM24 样本。

在 Windows 上，独立 C++ 和 C ABI 渲染器输出的和弦在 PCM16 和 PCM24 的每个立体声帧中相差至多一个量化级。Linux、macOS 和 Windows 的源码 ZIP 检查均包含此比较。

和弦示例在第 8192 帧将中间音符的线性增益减半，并在第 8224 帧从 E4 升至 F4。Windows 测试在不同的块边界下比较了两种 PCM 位深，并用独立计算验证了变调时的相位连续性。

Linux、macOS 和 Windows 的源代码 ZIP 作业要求独立使用已安装库的示例同时注册和弦 WAV 与 WAV 工具的回归测试。

C++ 的 `SineVoicePool` 将音符分配至预留容量。应用选择事件与存储预算。释放期间槽位保持占用。调用方可严格拒绝整个块，也可只丢弃未获分配的 Note On 并读取其数量。Windows 验证两种策略、槽位复用、重新触发、平面输出，以及与独立声部组合完全一致。 [声部分配 API](../sdk/portable-dsp/README.md#sine-voice-pool)

C ABI 1 声部池沿用交错 Float32 的现有正弦波事件格式。安装后 C 示例检查声部耗尽、释放边界处复用、超预算拒绝与重置。Windows DLL 保留 ABI 1 的全部既有导出。 [C 声部池](../sdk/portable-dsp/README.md#c-abi-sine-voice-pool)

可选 Python ctypes 示例使用现有正弦波事件类型公开同一声部池。Windows 检查旧版单声部 DLL 的能力界限、并行音符、释放边界复用及原子拒绝。 [Python 声部池](../sdk/portable-dsp/README.md#python-sine-voice-pool)

独立渲染器接受同一绝对帧 JSON 程序内重叠的音符事件。Windows 验证不同块大小的 PCM 完全一致，且后续块超出容量时也不会发布部分输出。 [复音 WAV 示例](../sdk/portable-dsp/README.md#render-sine-voice-pool-wav)

可选本地 MCP 适配器根据已安装 C 库将声部池公开为独立工具。Windows 验证字节与 CLI 相同，且旧单声部 DLL 不会公告该工具。 [通过 MCP 渲染复音 WAV](../sdk/portable-dsp/README.md#render-sine-voice-pool-over-mcp)

Python WAV 示例也组合 C ABI 的可选正弦波声部与固定延迟。两条路径相加后仅执行一次 PCM16 量化，报告路由参数并保留程序声明的时长。 [独立乐器发送至 PCM16](../sdk/portable-dsp/README.md#render-sine-delay-send-wav)

本地标准输入输出适配器将组合渲染器公开为独立工具，接受一个内联程序及有界发送设置。Windows 探针确认描述符验证、与 CLI 字节一致，以及缺少声部导出的旧库不公开该工具。 [通过 MCP 组合渲染](../sdk/portable-dsp/README.md#mix-sine-delay-send-over-mcp)

可选 C ABI 为交错 Float32 公开同一乐器。安装后 C 使用方验证预分配的事件容量、音符时间、重置及整块拒绝。Windows 保留 ABI 1 原有的全部 29 个导出，并新增四个声部函数。 [乐器 C ABI](../sdk/portable-dsp/README.md#c-abi-sine-voice)

可选的独立 Python 示例通过 ctypes 渲染已安装的乐器。Windows 验证跨块音符播放、无效事件回滚、参数边界以及检测不带声部导出的早期 ABI 1 库。 [Python 乐器示例](../sdk/portable-dsp/README.md#python-sine-voice)

独立 PCM16 WAV 命令读取包含绝对采样帧音符事件的 JSON 程序，并且无需加载库即可公开输入输出说明。Windows 验证不同块切分下字节一致、严格校验程序且不留部分输出。 [JSON 程序与 WAV 命令](../sdk/portable-dsp/README.md#sine-voice-program-wav)

可选本地 MCP 适配器在库导出乐器 API 时接受同一内联程序。Windows 验证与直接渲染字节一致，两个早期 ABI 1 库均不公告该工具。 [通过 MCP 使用音符程序](../sdk/portable-dsp/README.md#sine-voice-program-over-mcp)

独立 MCP 客户端可将渲染后的 WAV 基本文件名交给独立检查工具，返回各声道的实测峰值、峰值位置及窗口 RMS，并附有乐器元数据。 [渲染并检查音符程序](../sdk/portable-dsp/README.md#inspect-sine-voice-over-mcp)

可选独立 CLAP 正弦波模块接受 MIDI 1.0 的 Note On 与 Note Off，并使用 Portable DSP 平面输出。Windows 宿主及独立验证器检查采样率处理、MIDI 事件时间及立体声渲染。生产 DAW 集成尚未验证。 [CLAP 正弦波乐器](../sdk/portable-dsp/README.md#clap-sine-instrument)

乐器公开全局线性输出增益。宿主可在采样偏移处自动化，或通过参数刷新设置下一块的值。Windows 验证增益变化顺序及独立的 CLAP 状态记录，包括短读写、新实例召回、拒绝无效输入和音频自动化期间的召回。生产宿主集成仍待验证。

独立八声部 CLAP 乐器使用已安装的声部池，只丢弃超出容量的新音符。Windows 验证重叠发音、各自释放、第九个音符的容量限制及增益状态召回。 [复音 CLAP 预览](../sdk/portable-dsp/README.md#clap-polyphonic-sine-instrument)

可选计时探针用 256 帧缓冲区比较直接使用已安装 DSP 与使用 CLAP 模块。报告耗时百分位及超过缓冲区周期的次数。Windows 参考宿主的部分调用超过该周期。 [已记录负载与计时探针](../sdk/portable-dsp/README.md#measure-polyphonic-clap)

<a id="ai-connection-for-ostf-clients"></a>
## OSTF 客户端的 AI 连接

 [候选人验证合同](../examples/sdk/generation-validation/README.md#validation) 稳定7个本地诊断类别,用于检查的世代交易所 1.1.0证据。 跨语言回放覆盖了源标签 sdk-v1.1.27并开发. 检查的完整性、采用性和产生者行为仍然是分开的。

[AI 连接草案](../spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md)为 DAW 和扩展定义授权、限定范围提交、断开、取消及重连。TypeScript/JavaScript 与 Python 提供管理器及 Generation Exchange 1.1 适配器，处理已检查的 Submit。预写日志与只读 Provider 查询支持客户端重启后恢复。两种实现均在读取前及返回回执前检查授权。JavaScript SQLite 示例通过环回 HTTP 验证新授权、撤权及 Provider、乐曲范围与请求方隔离。真实 Provider 认证和原生 DAW 集成仍待验证。 [API 与示例](../sdk/API_REFERENCE.md#resume-an-ai-job-after-restarting-the-client)

JavaScript 参考传输也承载状态查询与取消请求。它在同步 SQLite 写入边界重新检查权限，并验证只有工作进程更新才能确认已请求的取消。此阶段为既有公开 SDK 调用补充集成证据。 [参考传输顺序](../../../../examples/sdk/daw-extensions/README.md#check-and-cancel-the-recovered-job)

TypeScript/JavaScript 和 Python 的任务快照公开已记录的取消标志。两个重启示例均在 SQLite 提交后丢弃响应，并通过状态查询恢复标志，无需再次取消。 [恢复顺序](../../../../examples/sdk/daw-extensions/README.md#recover-after-losing-the-cancellation-reply)

<a id="ostf-interoperability-for-daw-extensions"></a>
## DAW 扩展的 OSTF 互操作

[外部文件与共享会话草案](../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md#external-session)在 TypeScript/JavaScript 与 Python 中实现为进程内管理器。[参考示例](../../../../examples/sdk/daw-extensions/README.md#manage-an-external-session)测试各自授权、限定范围同步、过期提案、撤销与重做、来自另一 SQLite 连接的竞争写入，以及导出独立 Core 文件。JavaScript IPC 示例连接两个独立参与者，验证绑定到通道的订阅、拒绝过期响应和显式重连新会话。调用方提供了解格式的投影器、操作处理器、已认证传输和条件写入器。跨产品通信、原生 DAW 绑定及安全替换普通 OSTF 文件仍待完成。 [流程图](../../../../examples/sdk/daw-extensions/README.md#connect-independent-participants)

在 JavaScript 重启示例中，独立管理器进程打开其前任保存在 SQLite 中的确切乐曲。新会话排除未保存编辑并拒绝旧订阅。参考试验核对乐曲字节恢复并开始新的会话修订序列。 [重启示意图](../../../../examples/sdk/daw-extensions/README.md#reopen-a-saved-score-after-restarting-the-manager)

同一示例验证过期管理器不能覆盖其他独立管理器已更新的 SQLite 检查点，即使竞争写入恢复了原始字节。保留本地工作编辑及更新的持久化修订。 [保存冲突示意图](../../../../examples/sdk/daw-extensions/README.md#detect-a-save-conflict-between-managers)

JavaScript 与 Python 的 SQLite 适配器可以原子地存储条件保存与操作回执。两种实现均测试精确重放、拒绝同一已提交操作 ID 下的不匹配输入，以及创建回执失败时回滚。JavaScript 示例丢弃已提交写入的响应，通过只读回执查询恢复原修订。 [保存回执示意图](../../../../examples/sdk/daw-extensions/README.md#confirm-a-save-when-the-reply-is-lost)

跨语言示例从同一 SQLite 文件读取两种实现创建的回执，验证两个方向均可精确重放，且不推进当前存储修订。 [跨语言示意图](../../../../examples/sdk/daw-extensions/README.md#read-receipts-across-javascript-and-python)

两个 SQLite 绑定均接受保留的精确字节身份来查询回执。JavaScript 试验分别在独立 Core 或带音频 OSTFP 保存提交前后终止管理器。独立进程读取原回执，区分无回执与其他写入方保存了相同字节的情况，并重新打开包含原始 WAV 的当前包。 [保存中断示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-after-the-ostfp-manager-stops)

使用 `--python` 选项后，分别由两个 SDK 写入带音频 OSTFP 的日志并停止。独立 JavaScript 与 Python 读取方对全部八份恢复报告一致，包括原回执及当前归档和 WAV 身份。 [恢复测试](../../../../examples/sdk/daw-extensions/README.md#recover-a-save-after-the-manager-stops)

两个绑定均显式重放单独保留的 OSTFP 提案。示例覆盖条件提交、已有回执、冲突、ZIP 缺失和另一有效 ZIP。字节缺失或不匹配时，两个绑定均保留检查点。五份报告中的当前归档和 WAV 身份一致。 [重放示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#retry-with-the-retained-ostfp)

从同一修订出发，两项分别写入日志的保存可提出相同 ZIP 字节。不论以哪种顺序重放，都仅确认实际提交的操作，第二项发生冲突。Python 选项使其可分别作为成功方与冲突方运行。 [重放示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#retry-with-the-retained-ostfp)

[DAW 扩展草案](../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md)为乐器、效果器和其他扩展规定可选的文件导入、工程读取、已提交修订同步与编辑提案。[读取与同步参考示例](../../../../examples/sdk/daw-extensions/README.md)使用既有 TypeScript Project Sync 和歌词窗口 API，在同一进程验证不同授权视图、提交/撤销、过期响应及权限撤销。VST3 与 M4L 专用绑定和宿主编辑事务仍待完成。

## OSTF Tools Project Sync

[Project Sync 规范](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md)定义 Tool 窗口显示范围外的自动快照刷新。TypeScript 与 Python 提供进程内限定范围的订阅、修订检查，以及拒绝迟到响应并隐藏失效视图的 Tool 客户端。Windows 上两个原生测试实例通过草案 ABI 验证通知、快照获取及撤销。独立 DAW 集成仍待验证。

Windows 测试还验证宿主仍有旧绑定的排队通知时替换读取权限。旧数据源拒绝获取快照，新 Tool 视图跟随新工程的区段修订。 [原生顺序及测试](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#verify-a-queued-notice-across-a-subscription-change)

TypeScript/JavaScript 和 Python 提供替换活跃 Project Sync 订阅的宿主操作。外部会话管理器可用同一操作替换获准的编辑处理器。SQLite 示例验证订阅替换，并跨保存、重开和撤销拒绝旧读取、通知与编辑提案。 [授权替换示例](../../../../examples/sdk/daw-extensions/README.md#replace-the-read-and-edit-grant)

JavaScript IPC 参考示例在参与进程保持连接时重新分配订阅。它验证其他通道不能使用替换订阅，客户端在撤销后拒绝迟到的旧范围响应。 [独立参与方示例](../../../../examples/sdk/daw-extensions/README.md#connect-independent-participants)

Windows 参考示例从共享 VST3 提案接口接收音阶编辑并拒绝过期重用。两个运行中的测试组件读取基于已保存到 SQLite 的 Core 编辑与撤销的视图。一个 Tool 在权限收窄后保留所选音符，另一个跟随已保存和声及其恢复。 [已保存编辑与撤销示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-views-from-a-saved-edit-and-undo)

同一 Windows 试验使用绑定 WAV 与 Production Session 的 OSTFP。核对已保存 Score 和 Production 的哈希，保留音频成员及制作设置，撤销后恢复原 ZIP。加入可选 Python 参考宿主时，两个宿主取得同一原生提案、生成相同的保存成员字节，并各自撤销独立的 SQLite 保存。 [OSTFP 运行](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-views-from-a-saved-edit-and-undo)

存在竞争 SQLite 写入时，OSTFP 参考试验检查保存失败、重试和试图保存本地撤销均保留较新检查点。只有本地重做与撤销推进 Project Sync 修订。冲突与通知检查使用 JavaScript 宿主侧 SDK。

JavaScript 与 Python 外部会话管理器可在没有未保存变更的会话修订显式加载已验证的存储工件。SQLite 示例验证拒绝有未保存变更时的操作、相同字节重载不改变状态、投影失败时订阅方不变，以及基于新基准的下一次条件保存。 [重载示例](../../../../examples/sdk/daw-extensions/README.md#reload-an-externally-saved-score)

TypeScript/JavaScript 会话在不复制任一完整归档的情况下检查工件完全一致。重载及不会改变工件的编辑均以至多 64 KiB 的分块比较自有快照。Python 直接比较其不可变字节。

JavaScript 与 Python 的带音频 OSTFP 参考示例从获准重载继承 SQLite 存储修订。二者都测试成功保存、在更新的存储修订重载相同字节及后续竞争写入。对于已保存、本地未保存和竞争方的包，两个绑定的 ZIP 成员名与内容均匹配。 [OSTFP 存储修订测试](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#reload-an-ostfp-and-carry-its-storage-revision-forward)

两个参考示例在后续提交保存不同标题之后，通过独立 SQLite 连接找回重载后首次 Save 的回执。找回回执保留较新的存储包，订阅方在显式重载后看到其标题。 [保存回执恢复顺序](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-a-save-response-after-reload)

两个参考示例均测试视图投影失败后的重试。在重载成功之前，工程修订、订阅视图与条件保存令牌均保留先前基准。 [OSTFP 存储修订测试](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#reload-an-ostfp-and-carry-its-storage-revision-forward)

两个参考示例确认，用不同操作 ID 保存相同字节，并不能确认从未到达 SQLite 的操作。重放报告冲突，撤销在现有重载保护条件下发布新的工程修订。 [保存回执确认顺序](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-a-save-response-after-reload)

在两个绑定中，由管理器明确确认的丢弃并重载可以替换已审阅的未保存修订。带音频 OSTFP 的参考示例验证保留订阅、清理历史，以及使用所得存储令牌进行条件保存。 [丢弃并重载示例](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

Windows VST3 测试在丢弃并重载前后使用按权限限定的 OSTFP 快照。两个实例均拒绝过期响应。将音符授权替换为区段授权后，参考宿主丢弃为旧绑定排队的通知，SDK 客户端拒绝旧快照。标题订阅仍活跃。下一次编辑使两个 Tool 各刷新一次，保存不触发新视图获取。 [原生 VST3 验证](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

重新打开已保存 OSTFP 后，参考示例将区段 Tool 重新绑定到修订 1 的新会话。旧会话排队的修订 9 通知被丢弃，第一个 Tool 继续使用原连接。 [原生 VST3 验证](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

C++ 参考宿主为每个 Tool 使用一个通知路由器。它拒绝另一 Tool 的令牌，在变更被拒时保留先前的绑定令牌，并丢弃已停用绑定的通知。 [参考宿主辅助组件](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

Windows 测试将第三个 Tool 绑定至独立 OSTFP 会话。两会话均拒绝其他工程的通知。各 Tool 仅在收到自身绑定的通知时重新获取视图。 [独立工程测试](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

两个 OSTFP 会话各生成两个编辑修订。Windows 测试混合递送较新、较旧、重复、外来和已停用绑定的通知，验证各 Tool 仅对其最新修订获取一次快照。JavaScript 客户端等待该修订时拒绝过期或外来快照。 [混合通知测试](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

Windows 测试令一个数据源停留在修订 2，而其 Tool 请求修订 3。无关 Tool 可以刷新；滞后源追上后，其 Tool 无需再次接收修订 3 通知即可读取该修订。 [数据源滞后测试](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

原生探针在等待修订 4 时解绑，并将同一个 Tool 绑定到修订 1 的新标题订阅。原数据源不能递送新快照，SDK 客户端拒绝已结束会话的迟到视图。 [待读取时重连测试](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

原生 Tool 还接收替换订阅的首次编辑，并只获取一次修订 2。旧会话迟到通知和新修订的重复通知均不产生额外快照获取。 [重连后的首次编辑](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

Windows 探针在工程修订 1 替换授权前后，从同一 Tool 获取相同的音阶提案。拒绝已撤权订阅的提案不会改变存储或通知。宿主接受并保存替换订阅的提案，保留 WAV 与原检查点。 [重连后的提案](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

两个宿主绑定处理来自已停用、只读及可写原生绑定的相同提案。只读提案在权限替换前后均无法应用，仅保存通过可写订阅获得的提案。两个绑定均拒绝重放、核对所有保存的 OSTFP 成员，并在保存撤销时恢复原 ZIP。 [撤销与重放检查](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

即使沿用同一可写订阅，若宿主编辑标题并推进修订，两个绑定也拒绝待处理提案。针对当前乐曲的新 VST3 请求返回相同提案字节。应用此新响应会保留已保存标题。两次保存撤销依次恢复仅改标题的 ZIP 和原 ZIP。

精确恢复原 ZIP 后，从未应用的修订 1 提案仍过期。两个绑定通过重做恢复两个检查点，核对限定范围的标题与和声视图及精确保存字节。

重做恢复的音阶尚未保存时，独立 SQLite 写入方先完成保存。两个宿主拒绝保存及重试，保留本地字节和视图，并逐个核对胜出 OSTFP 的成员。 [重做后保存冲突示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

已确认的丢弃并重载采用胜出的存储令牌，保留订阅并清除此前历史。新的原生提案在两个绑定中均可保存，保存后的撤销逐字节恢复胜出的 ZIP。

Windows 的两个 VST3 测试实例分别回放 JavaScript 与 Python 宿主的通知和限权视图。两个 SDK 的 44 个阶段结果一致。每次提交编辑、重载、撤销或重做，各实例只抓取一次视图。拒绝的操作及保存无需抓取。

第二次回放先递送音阶编辑通知，再送达排队的重载通知，并重复两者。各实例仅获取一次自己的修订 11 视图，跳过中间修订。

若仅和声视图滞后，标题 Tool 仍取得修订 11。和声 Tool 收到较旧通知时继续等待修订 11，待数据源追上后无需额外通知便抓取一次。

原生回放还撤销待处理的和声绑定。两个 SDK 宿主均在同一修订签发替代的区段授权，并拒绝以已失效权限读取。原生 Tool 在绑定时及撤销后读取所记录的区段视图。已有的标题 Tool 继续使用原授权跟随工程。

恢复冲突时，在同一修订将编辑授权替换为只读区段授权，两个 SDK 示例均拒绝未提交的 VST3 音阶提案。不调用旧处理器。宿主保留工作与存储工件，不发通知。

若未知读取范围导致替换失败，两个示例均保留原授权。待处理的 VST3 编辑可依原授权保存一次，重复请求被拒绝，撤销精确恢复已保存 OSTFP。

原生回放在拒绝范围替换后保留 Tool 绑定。下一次提交编辑与撤销各获取一次视图，被拒的切换及两次保存不触发获取。

当修订 14 的撤销通知先于修订 13 的编辑通知到达时，即使其视图与修订 12 相同，Tool 也只获取一次修订 14。迟到的修订 13 通知不触发额外获取。

Windows Tool 拒绝迟到的修订 13 快照，也拒绝携带已恢复内容但标记为修订 13 的响应。直到收到标记正确且获准的快照前，最低要求修订保持为 14。

JavaScript 与 Python SDK 客户端对标题、和声和区段直接执行相同的过期响应检查。来自另一订阅的修订 14 响应也被拒绝。客户端接受自己的修订 14 视图后清除待刷新状态。

撤销在修订 14 精确恢复相同 OSTFP 后，两个宿主仍拒绝从未应用的修订 12 VST3 提案。使用未变授权的新提案在修订 15 保存，随后撤销精确恢复外部 ZIP。

若准备编辑时缺少所需视图，两个宿主均保留工程、存储包和所有当前视图。所有视图可用后，使用同一提案 ID 与基准修订重试只会提交一次。

原生回放在投影失败与两次保存时均不获取视图。两个测试 Tool 均在修订 15 编辑成功及修订 16 撤销时各获取一次。

发布已准备的重试候选前，JavaScript 示例检查进行中的异步编辑，Python 检查同步处理器重入。读取仅返回已提交修订，其他编辑、保存、权限替换与撤销均在发布完成前被拒绝。

两个宿主还测试撤销与重做期间的视图投影失败。失败操作保留历史、视图与存储；每次重试均精确保存对应的早先包。 [视图发布与重试](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#retry-when-an-authorized-view-cannot-be-generated)

Windows 回放验证两次失败的恢复及其保存均不触发快照获取。每个 Tool 在撤销和重做重试成功时及后续撤销时各获取一次视图。

VST3 力度编辑失败后，两个宿主均保留待执行的音阶重做。从同一已恢复 ZIP 成功编辑力度会清除旧重做记录。两个宿主均可保存力度变更、保留 WAV 并执行撤销。

在新历史分支的九阶段回放中，一个原生 Tool 读取标题，另一个读取所选音符。编辑失败、拒绝重做和保存均不触发读取。音符视图在修订 21 显示力度 90，修订 22 撤销后恢复为 100。

独立 Node 宿主直接从 SQLite 打开已保存的力度编辑。核对包与定位后的 WAV 身份，使两个视图从修订 1 开始，并拒绝原保存宿主订阅的读取请求与通知。

两个 SDK 还在独立进程中重开对方保存的力度编辑。两个交接方向的标题、所选音符、ZIP 与 WAV 身份以及已保存 SQLite 修订一致。

Windows 探针在修订 1 回放两个独立读取视图。每次新绑定首次获取视图之前和之后，均丢弃排队的修订 21 通知。

各重开宿主随后在修订 2 本地编辑标题。标题视图改变，音符力度仍为 90，WAV 与已保存的 SQLite 检查点不变。原生 Tool 在新绑定上各获取一次修订 2。

在独立保存路径中，重开宿主以力度检查点为基准有条件地保存标题编辑。两个原宿主均拒绝本地撤销后的过期保存。独立读取方确认保存的标题、音符与未更改的 WAV。

原宿主随后显式丢弃未保存的撤销，保留两个范围限定的订阅，并采用新存储修订。此后两个 SDK 均以该修订保存后续标题编辑。独立读取与成员比对确认恢复后的标题、力度和 WAV。

Windows 回放覆盖原宿主的恢复。保存和重载被拒时，Tool 保留本地视图。每个 Tool 对修订 25 采用的标题与音符，以及修订 26 的后续编辑，各获取一次视图。

重开宿主将保存回执记录到 SQLite。之后再次保存时，独立读取方可使用原预期修订、操作 ID 及包的精确身份找回先前回执。最新 OSTFP 与以其字节发起的查询分别检查。

交接还在写入前记录拟写入工件的身份。两个写入方均提交后退出，不返回保存响应。原宿主无需再次保存，凭预先记录的身份找回回执，然后继续编辑。

若同一写入方在 SQLite 写入前退出，查询不返回回执，原检查点字节与修订保持不变。显式重试可基于该修订提交。两个 SDK 也验证独立写入方可用不同操作 ID 保存同一 OSTFP。被中断操作仍无回执，使用旧存储修订重试会产生冲突。

Windows OSTFP 参考试验在各 SDK 写入方到达 SQLite 提交锁时保持读取事务打开。已有读取方看到旧 OSTFP，且无新回执。新读取验证提交后的新包及对应回执，或超时回滚后的原包且无新回执。

在单独使用 WAL 模式的 SQLite 数据库中，两个 SDK 写入方均可在已有读取事务保持打开时提交。新的 SDK 连接看到精确提交的 OSTFP 和对应回执；已有读取方结束之前的读取事务后可看到两者。

Windows 原生 Project Sync 测试还使用独立安装的 Ubuntu CI npm 与 wheel 包通过。隔离使用方回放限权 VST3 读取、过期通知与提案、重连、回执恢复，以及独立 Core 与带音频 OSTFP 的精确保存撤销/重做。两个绑定均重开 WAL 检查点并保留音频素材。另一份下载的 Windows CI 报告在 Windows 使用方通过九阶段和导出检查，并拒绝替换的源提交及重开导出中被改动的一个字节。 [已安装包](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47619899099/artifacts/15975421026) · [原生回放报告](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47627017220/artifacts/15978450141)

在 WAL 模式下故意引入回执插入失败，会一并回滚检查点更新。已有与新读取方都看到精确的旧 OSTFP，且无新回执。消除故障并重试同一保存后，每个 SDK 的存储修订均只推进一次。

四种阅读版记录按操作 ID 进行只读恢复，以及默认回滚日志与 WAL 在读取可见性上的已验证差异。 [保存回执与 SQLite 隔离](../examples/sdk/tools-editing/README.md#recover-a-lost-save-response-by-operation-id) · [Project Sync 宿主重开与保存冲突](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#verify-which-save-committed-after-reopening)

四种阅读版还覆盖在新 VST3 与 CLAP 实例恢复、仅替换共享 OSTFP 中的 VST3 状态，以及旧撤销与并发保存冲突时保留胜出检查点。 [原生状态操作指南](../examples/sdk/tools-editing/README.md#restore-state-in-fresh-instances)

进程内 Python 参考客户端通过相同的限权方法发现并编辑 Windows VST3 和 CLAP 增益。宿主确认提案，并在撤销时核对已审阅的项目修订。发起操作的客户端在连接存续期间可找回 Apply 结果，无需再次写入或提示。此试验未覆盖外部传输与重启恢复。 [宿主确认的参考客户端](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

宿主管理的子进程可通过有界本地二进制管道执行相同操作。Windows 用 Python 和 Node.js 测试同一原生 VST3 与 CLAP 会话。TypeScript SDK 为 Node.js 创建提案并解析目录。测试覆盖精确撤销、回执隔离、拒绝调用方代为确认，以及审批期间进程退出。网络传输和独立 DAW 集成仍待验证。 [本地管道回放](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

参考管道的 `describe` 方法独立于调用方的授权公告帧上限、请求 JSON Schema 和提案协商。在 Windows 上，只读客户端可以发现 Apply，但宿主在提示确认前拒绝编辑。 [协议发现](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

可选 MCP 标准输入输出适配器对宿主授权的客户端采用同一输入模式与校验。独立 JSON-RPC 客户端验证 Windows 两个原生测试模块、宿主确认、结构化回执、撤销及只读拒绝。生产 DAW 和托管代理集成仍待验证。 [MCP 参考回放](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

Windows MCP 生命周期回放检查原生写入前的取消和断开、已提交编辑的响应被取消后找回回执，以及相同 ID 与字节的 Apply 并发请求。参考实现防止重复原生写入及重复 MCP 响应。 [取消回放](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

使用方宿主可为 MCP 参考实现提供控制线程执行器。Windows 测试断言原生读写、确认和关闭连接在该线程执行。同样的生命周期用例也在默认工作线程通过。 [控制线程生命周期回放](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

Windows MCP 保存回放使用 OSTFP 检查点后端测试该执行器。在条件保存前观测到取消会恢复预备的原生变更，提交后取消则仍可找回 Apply 结果。两种 SQLite 日志模式均重开同一原生状态，并支持精确到归档字节的撤销。 [保存 MCP 回放](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

本地与 MCP 客户端也可为撤销附上操作 ID 和预期工程修订。已提交撤销的响应被取消后，查询回执及相同重试均可找回之前的结果，同时保留后来保存的编辑。结果仅限最初仍有效的连接。 [撤销回执回放](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

macOS `tools-au-reference` 作业通过通用参考宿主验证目录发现、25% 输出音量编辑、在新的 Apple Multichannel Mixer 显式重放限定值及撤销。48 kHz 离线单声道 Float32 验证编辑与重放输出一致，撤销恢复原样本。仅加载原生属性列表时混音器仍为 100%。第三方 AU 与定时自动化仍待验证。 [AU 参考步骤](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) · [macOS 音频作业](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47557949853/job/145792404162)

AU 参考试验还在 Source Tick 0 将 25% 增益保存为 Production 设备的归一化阶跃点。macOS 回放从重开的 OSTFP 恢复预期采样，并拒绝产品或限定参数不匹配。此试验覆盖初始点，定时 AU 自动化仍待验证。 [macOS OSTFP 作业](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47558519598/job/145794180770)

原读取方保持打开，期间提交第二次标题编辑。新 SDK 连接以精确身份核对两个回执并读取最新 OSTFP。使用另一包身份查询任一回执都会被拒绝。

在单独的 WAL 撤销用例中，每个重开宿主恢复标题和音符视图，并保存与先前检查点逐字节一致的 OSTFP。首次保存与保存撤销具有独立操作 ID 和存储修订。即使旧 OSTFP 字节与当前文件相同，以早期存储修订执行条件写入仍发生冲突。

重开宿主随后重做标题编辑，刷新 SDK 标题与音符视图，并以第四个操作 ID 保存第二份 ZIP 的精确副本。四个回执均可继续读取。重做之后，使用第二个修订的条件写入仍然冲突。

Windows VST3 试验在标题和音符 Tool 实例上回放各 SDK WAL 运行中的七个记录阶段。各 Tool 在打开、编辑、撤销和重做时分别获取一次视图。三次保存均不产生额外获取。 [WAL 保存与 Tool 通知示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-wal-saves-and-follow-undo-and-redo)

迟到通知回放在数据源修订推进时暂缓撤销通知。两个 Tool 保留修订 2 视图，直至重做通知到达后抓取一次修订 4。迟到撤销和重复重做送达时仍保留修订 4。

另一次 WAL 回放在重做后仅将音符数据源留在修订 3。标题 Tool 立即读取修订 4。音符 Tool 继续等待修订 4，数据源追上后无需再次通知即可获取一次。

回放还返回标记为修订 3、字节却与修订 4 期望值完全相同的音符视图。Tool 拒绝该视图，继续等待修订 4，仅接受标记正确的响应。标题 Tool 不再获取。

两个 SDK 在修订 4 将音符订阅替换为仅音高范围。Windows 回放在较广范围的音符读取仍待完成时绑定音高源。已停用源不再收到请求，标题 Tool 保留修订 4 视图而无需再次获取。

既有标题授权随后可在修订 5 发布并保存新标题。原生标题 Tool 和仅音高 Tool 各读取一次新修订。保存生成对应回执，不产生额外获取或向已停用数据源发出请求。

两个 SDK 宿主先拒绝通过已停用的完整音符授权和仅音高读取授权提交的相同标题提案。编辑处理器未调用，工程修订、视图、检查点与回执保持不变。随后用既有标题授权提交时仅提交一次。

四种阅读版涵盖 WAL 回放中延迟到达的撤销通知、将等待读取的音符订阅替换为仅音高订阅，以及重开后拒绝已停用授权。 [WAL 通知与授权回放](../examples/sdk/tools-editing/README.md#refresh-wal-views-after-delayed-notifications) · [范围替换与保存冲突示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#narrow-a-subscription-and-keep-editing-after-reopening)

Project Sync 的四种阅读版含编辑保存命令、音符至仅音高的交接，以及全部 36 张源图。Windows 回放先验证独立 Core 路径，再用两个 SDK 验证 OSTFP 路径，直至重做后的力度编辑。 [音符编辑与仅音高视图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#keep-note-editing-separate-from-pitch-only-views)

保存后，两个宿主通过获准的标题授权在当前工程修订重放该提案。均返回 `SDK.IDEMPOTENCY_CONFLICT`，保留较新回执、精确的 OSTFP 与限定范围视图。VST3 回放不额外获取视图。

同一标题授权仍可用新提案 ID 应用不同标题。两个 SDK 保存工程修订 6，保留早期回执，并为精确的 OSTFP 返回新回执。两个活跃 VST3 视图在编辑时各刷新一次，保存时继续使用缓存。

使用另一 SDK 的独立进程重开 WAL 检查点，核对 OSTFP、WAV 和两个标题编辑回执，再从工程修订 1 新建标题与仅音高订阅。先前的通知及读取 ID 被拒绝。原生回放在每个新 Tool 的唯一一次获取前后都丢弃旧绑定通知。

重开宿主拒绝先前的标题授权，即使提案指向当前工程修订。经新授权发送相同提案，只在修订 2 应用一次，并以重开时的存储修订为基准保存。两个新原生视图在编辑时各获取一次，拒绝和保存不增加获取。

重开宿主持有未保存的标题编辑时，独立进程先提交竞争的 WAL 保存。发生冲突时，两个 SDK 宿主保留本地编辑与仅音高授权。原生 Tool 在本地编辑及显式丢弃并重载时获取视图，拒绝保存不会额外获取。

宿主随后使用现有授权发布新标题编辑，并按重载采用的存储修订保存。WAV 精确字节与仅音高视图不变。恢复后的保存与竞争保存的回执均可读取，被拒绝保存没有回执。

参考试验通过使回执插入失败，回滚恢复后的首次写入。实时编辑与采用的检查点保持不变。以相同操作 ID 显式重试只保存一次，两次尝试都不触发原生视图获取。

在另一 WAL 检查点，回滚与重试之间有独立保存推进存储修订。两个 SDK 拒绝过期重试、保留实时标题和仅音高视图，不改变竞争方的 OSTFP 与回执。原始操作没有回执。

两个宿主随后显式丢弃过期草稿，重载期间保存的 OSTFP，并基于其存储修订保存新编辑。原生 Tool 在重载和编辑时各读取一次授权视图，保存不触发额外获取。

撤销新编辑会逐字节恢复期间保存的 OSTFP，并以新回执保存。原回执仍可查询，即使字节一致，基于较早存储修订的写入仍冲突。原生 Tool 在撤销时读取一次，保存期间保持缓存。

保存重做会在新存储修订写回恢复后那次编辑的 ZIP。该 ZIP 的两个回执仍有效。即使字节与原编辑相同，使用其旧修订的条件写入仍会冲突。Windows 回放在重做时每个 Tool 获取一次，保存不额外获取。

两个参考 SDK 宿主在重做后使用新音符编辑授权。验证完整音符视图的力度变化、仅音高视图保留同一音高及两个宿主保存的 OSTFP 字节一致。精确 WAV 与有效 Score 绑定保留。Windows 回放核对编辑时刷新一次，保存时不刷新。

先用仅音高授权提交相同提案时，编辑处理器未调用、检查点不变且不会创建回执。Windows 回放在拒绝时不额外获取视图。获准编辑方仍可应用并保存该提案。

各 SDK 独立打开对方保存的力度检查点。新标题、仅音高和音符订阅从修订 1 开始，拒绝写入方会话的通知及读取 ID。读取方核对已保存音符、精确 WAV，以及重做和力度保存回执。

Windows VST3 参考探针还回放重开后的音符及仅音高视图。两个实例在修订 1 各获取一次，并拒绝旧绑定迟到的修订 10 通知。

音符快照未就绪时，新仅音高 Tool 仍可获取视图。音符 Tool 继续请求修订 1，并在自己的快照可用后的刷新中获取一次。

重开宿主利用新授权保存标题编辑。两个 SDK 生成相同 OSTFP 字节并保留力度与音频。尽管通知重复，每个重开的 VST3 Tool 仅获取一次修订 2；新保存回执及先前的力度回执均可读取。

同一宿主保存该编辑的撤销，并逐字节恢复力度编辑后的 OSTFP。原力度回执与撤销回执指向相同字节，但存储修订不同。每个 VST3 Tool 在工程修订 3 获取一次视图，保存时继续使用缓存。

保存重做会以独立回执恢复标题编辑后的 ZIP。使用与该标题 ZIP 匹配的旧修订执行条件写入会冲突且不创建回执。Windows 的两个 VST3 Tool 各读取一次修订 4，保存时保留缓存。

Windows VST3 在直接加载和连接回放中均在重做后返回新的力度提案。Node 与 Python 拒绝通过仅音高授权发送的提案，通过音符授权保存相同的编辑后 OSTFP。只有音符视图公开力度 65。原始 WAV 和先前回执均保留。

外部 Project Sync 检查器独立于 Editing Profile 检查器验证 DAW 实测轨迹。其适配器接口覆盖两个活跃订阅、范围替换、旧绑定回放、保存、撤销、重做及重开。检查两次导出中的 Score、已绑定 WAV 及 Manifest 和 Production 哈希。检查器已有模拟适配器回归测试，独立 DAW 执行仍待验证。 [外部检查器](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

检查器保留核对过的精确导出文件，并在离线状态下对照报告和参考测试数据复核。Windows 模拟适配器测试拒绝被修改的导出哈希、即使报告哈希已更新也拒绝变更的绑定 WAV，并拒绝与嵌入副本不同的轨迹。离线通过仅证明所提供工件符合检查；第三方 DAW 支持声明仍需原始运行及宿主记录。 [离线验证流程](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

Windows SDK 参考证据宿主使用实际 Editing Profile VST3 力度提案、两个 TypeScript Project Sync 客户端及 SQLite 持久化运行完整外部检查场景。检查器通过观测到的九个阶段，并离线复核两份实际 OSTFP 导出。这是参考宿主证据，独立 DAW 执行仍待验证。 [参考证据宿主](../../../../examples/sdk/tools-editing/project-sync-evidence-host.mjs)

Windows CI 构建 Editing Profile 测试模块，发布 Project Sync 报告和导出供 Linux 离线验证。参考适配器在编辑进程退出后通过新进程重开 SQLite。CI 采集和重放验证新订阅、保存与重开导出的 OSTFP 逐字节一致，以及源提交与检查器身份。 [GitHub Actions 回放](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47610218587/job/145958325014)

Project Sync 第 4 版跟踪验证已关闭实例的编辑订阅无法修改重新打开的实例。两个会话都从修订号 1 开始。Windows 参考宿主拒绝了使用当前已保存音符值和新提案 ID 的提案，保留了 SQLite 保存点和可见的乐曲数据，没有产生新通知或读取。实时采集和离线复核已在本地通过，独立 DAW 验证尚待进行。 [验证重新打开后的订阅隔离](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

第 5 版跟踪将每个 OSTFP 导出文件的哈希与适配器读取的保存修订对应。它验证首次保存、撤销后保存和重做后保存的修订各不相同，并检测拒绝过期提案、无权限提案或来自旧订阅的提案后，保存修订是否在字节不变的情况下发生变化。Windows 参考宿主读取了 SQLite 修订。验证器也接受其他存储适配器提供的非数字修订标识。 [验证保存修订的步骤](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

两个独立写入方均报告就绪后，提交相同操作 ID、预期存储修订和 OSTFP 字节。修订只推进一次，两者取得同一已保存修订。对其他有效 OSTFP 字节复用该 ID 时，两个 SDK 均返回 `SDK.IDEMPOTENCY_CONFLICT`，保留检查点及其回执。

若已准备好的写入方用同一新操作 ID 提交不同 OSTFP 字节，则只有一次保存推进修订。另一请求以相同诊断失败。使用被拒字节查询回执也会失败，保存的 ZIP 与胜出请求逐字节一致。

四种阅读版涵盖 WAL 回滚后重试、精确的保存撤销与重做，以及使用同一操作 ID 的两个并发测试。 [并发保存操作指南](../examples/sdk/tools-editing/README.md#resolve-concurrent-saves-using-the-same-operation-id)

本地 Node.js IPC 示例验证独立编辑器与效果器客户端在保留读取范围的同时拒绝旧视图。条件保存后，新管理器精确重开带音频 OSTFP 并签发新订阅。 [独立参与方示例](../../../../examples/sdk/daw-extensions/README.md#recover-an-ostfp-with-independent-participants)

可选跨语言试验在 Python 打开 JavaScript 检查点。竞争的 JavaScript 保存阻止 Python 的过期尝试。Python 经管理器批准后丢弃并重载，再依据更新的存储修订保存。新 JavaScript 管理器验证三份已提交保存回执、被拒保存无回执、标题与时序视图，以及归档和解析后的 WAV 身份。 [跨语言交接](../../../../examples/sdk/daw-extensions/README.md#recover-an-ostfp-with-independent-participants)

<a id="ostf-tools-editing-profile"></a>
## OSTF Tools 编辑配置

开发中的 SDK 为力度、音阶和音符拆分提供同一套包依赖检查。参考宿主在联系工具之前检查读取的 OSTFP。拆分时也在内存中以空提案检查源文件。独立 DAW 的验证结果另行记录。

[编辑互操作规范](../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)定义 DAW 所需操作与保存的音乐等价性。参考试验使用独立 Core 与仅含 Score 的 OSTFP，在 JavaScript 和 Python 宿主运行同一 Tool。Windows 还运行原生 VST3，在 Python 宿主测试检查修订的 SQLite 提交、重开和撤销。外部适配器通过参考环回验证验收接口。第三方 DAW 须通过其实际保存及撤销操作运行相同用例。

不依赖 VST3 的发现草案具有搜索根目录、描述符、安装暂存及本地授权的参考测试。帧协议适配器测试涵盖启动拒绝、编辑、保存与撤销冲突，以及重新打开同一 SQLite 存储。独立 DAW 仍需验证实际的扫描器、启动器和项目事务。 [DAW 集成验证记录](../examples/sdk/tools-editing/README.md#verify-a-daw-integration-against-a-recorded-source-revision)

JavaScript 和 Python 的单提案参考适配器在使用工具回复前要求工具正常退出。工具可以在初始化时声明支持明确的关闭确认。旧版工具仍在输入结束时关闭。Windows 测试覆盖提案帧中断、子进程异常退出、拒绝关闭、关闭响应 ID 不匹配和关闭超时。失败时会保留独立项目或现有的 OSTFP 检查点，且不会产生预览、保存或撤销产物。 [帧连接适配器示例](../examples/sdk/tools-editing/README.md#verify-a-daw-integration-against-a-recorded-source-revision)

外部启动检查工具可以保留并核验两种文件格式下工具端的关闭交换。正常时检查编辑保存及撤销。响应 ID 不匹配或被拒绝时检查原有状态是否保留，启用 SQLite 检查时也核验检查点。 [采集与离线核验步骤](../examples/sdk/tools-editing/README.md#check-a-local-approval-before-starting-the-tool)

<a id="track-freeze"></a>
## 轨道冻结

[轨道冻结草案](../spec/6.0/TRACK_FREEZE_DRAFT.md)定义状态检查、冻结、解冻与回放渲染结果。TypeScript/JavaScript 与 Python 检查声明、验证绑定 PCM WAVE 并暂存完整 ZIP。两个参考宿主均测试 SQLite 条件保存、重开与撤销，包括竞争的混音器保存。单区域试验验证选定的推子前 PCM 样本。MIDI 信号试验检查乐器和插入效果的切换，并测量推子前后发送。两个 SDK 通过回放检查报告保存的各发送取样点。原生渲染与音频设备播放由宿主负责。 [MIDI 信号测试](../examples/sdk/track-freeze/README.md#follow-a-midi-freeze-through-two-sends)

离线 DAW 采集检查器针对 MIDI 或单个原生音频区域验证六个已保存归档和 24 个 WAV。音频配置解析原始绑定 WAV，并独立于宿主实时采集核对源帧偏移、放置位置与区域外静音。合成测试覆盖有效证据、被改变的过期归档、错误发送取样点、双重播放、错误源偏移和解冻时区域编辑。独立 DAW 采集仍待完成。 [DAW 采集流程](../examples/sdk/track-freeze/README.md#check-a-daw-capture)

暂存冻结或解冻前，两个 SDK 检查原区域声明的帧窗口、淡化及媒体绑定。对于可识别的整数 PCM WAVE 源，将实际帧数、采样率和通道数与保存元数据核对。共享 WAV 检查器接受标准 PCM 以及整数 PCM 子类型、有效位宽与容器位宽相同且为单声道或双声道的 WAVE_FORMAT_EXTENSIBLE。 [暂存约束](../examples/sdk/track-freeze/README.md#stage-a-render-for-conditional-save)

检查目标通道上启用的 Portable DSP 槽与图的映射及所需媒体绑定。布尔设备自动化同时影响该检查及原生状态检查；冻结时检查渲染区间，解冻时检查实时播放时间轴。暂存更新 Production 中固定的 Portable DSP 引用及其 Manifest 摘要，并保留图与资源字节。 [Portable DSP 依赖示例](../examples/sdk/track-freeze/README.md#portable-dsp-dependencies)

四种语言的读者版涵盖声明、绑定渲染的检查、暂存、替换、解冻、参考宿主的保存和撤销、MIDI 信号路由及全部四种 DAW 捕获配置。28 个图和代码块均与原文一致。本地验证覆盖了 360,000 个 PCM 帧和 29 项合成捕获回归测试。 [日文指南](../examples/sdk/track-freeze/README.md)

JavaScript 和 Python 参考宿主会拒绝冻结期间对源设备自动化的编辑，并演示如何在一个保存修订中同时解冻和编辑源设备，以及撤销和重做。该编辑规则由宿主操作处理程序执行。 [冻结期间编辑的参考测试](../examples/sdk/track-freeze/README.md#edit-a-frozen-track)

可选的离线捕获配置使用 11 个 OSTFP 检查点、44 个 PCM WAV 文件和报告中的修订记录来验证相同的编辑。基础的六检查点配置仍可使用。独立 DAW 的捕获仍待验证。 [扩展 DAW 捕获](../examples/sdk/track-freeze/README.md#capture-device-edits-while-frozen)

捕获检查器可使用机器可读的用例为两种捕获版本运行 DAW 适配器，并验证输出。子进程测试使用模拟文件。 [适配器执行与用例字段](../examples/sdk/track-freeze/README.md#run-a-daw-capture-adapter)

两个 SDK 都可以使用宿主新渲染的 WAVE，暂存一个明确替换指定冻结记录的候选文件。候选文件保留旧 WAVE、其他冻结记录及混音器编辑。 [暂存替换](../examples/sdk/track-freeze/README.md#replace-a-saved-freeze-render)

Node.js 和 Python 参考宿主会比较相互冲突的重新渲染保存，并在重新加载后拒绝旧的渲染摘要。保存后会验证选中的 WAV，并核对撤销和重做是否精确恢复。 [参考宿主的替换和撤销](../examples/sdk/track-freeze/README.md#save-a-replacement-and-undo-it)

可选的重新渲染捕获配置使用 12 个 OSTFP 检查点、48 个 WAV 文件和报告中的修订验证相同步骤。现有捕获配置仍可使用。 [重新渲染的捕获步骤](../examples/sdk/track-freeze/README.md#capture-a-replacement-freeze-render)

两个 SDK 都可以在一个候选文件中验证并清除所有已保存的冻结记录。操作保留渲染素材、绑定和混音器设置。如果实时输入不可用，则整个操作失败。 [解冻所有轨道](../examples/sdk/track-freeze/README.md#unfreeze-all-tracks-in-one-save)

两个参考宿主都验证了含冻结 MIDI 和音频轨道的项目的一次条件保存和一次撤销。竞争的混音器保存保留两处冻结，重试成功后可通过已发布的包读取器重新打开项目。 [全轨道解冻的保存与撤销](../examples/sdk/track-freeze/README.md#save-all-track-unfreeze-and-undo-it)

可选的全轨道捕获配置使用 13 个 OSTFP 检查点、59 个 WAV 文件及报告中的修订来验证这组操作。它比较独立音频的发送和主输出，以及单独的 MIDI 推子前输入。独立 DAW 的捕获仍待验证。 [全轨道捕获步骤](../examples/sdk/track-freeze/README.md#capture-all-track-unfreeze)

<a id="match-an-audio-boundary-to-the-tempo-saved-in-the-score"></a>
## 按保存的速度计算音频边界

将波形与保存的作品对齐时，把 Core 原始字节传给 ostfElapsedSourceSampleFrames。每四分音符 480 tick、速度 120.1 BPM、采样率 44,100 Hz 时，第一个 tick 恰好持续 55125/1201 个采样帧。Rust 的 elapsed_sample_frames 得到相同分数。如果 C++ 编辑器已在内存中修改速度，请用 ostfElapsedSampleFrames 计算编辑后的值。

<a id="place-a-selection-on-the-audio-sample-grid"></a>
## 以音频帧数衡量选区

在 44,100 Hz 下，此文件的第一拍占 42,336 帧，第二拍占 21,168 帧，共计 63,504 帧。仅选择第一个 tick 得到 441/10 帧（44.1 帧）。宿主可以保留分数，直到需要确定波形或缓冲区的整数边界。

<a id="liteの曲を-ostfl-で保存する"></a>
## 将 Lite 歌曲保存为 .ostfl

6.0 的 develop 分支使用 `.ostfl` 保存新的 Lite 歌曲。仍可打开 5.4 示例中的 `.ostfl.json`。仅文件名发生变化。

[D6-112](../spec/6.0/SPECIFICATION.md#lite-filename) · [practice.ostfl](../../../../examples/sdk/practice.ostfl)

<a id="show-the-duration-of-a-selection-in-a-rust-editor"></a>
## 在 Rust 编辑器中显示选区时长

示例文件每四分音符有 960 tick。第一拍为 62.5 BPM，时长 0.96 秒；下一拍为 125 BPM，时长 0.48 秒。Rust 预览中选择这两拍会得到 1.44 秒。计算使用源 Score 的 tick。演奏计划中反复段落每次播放的位置单独计算。

`elapsed_score_seconds(&score, start_tick, end_tick)`

传入解析后的 ScoreOverview 和起止 tick。起点的速度变更立即生效，终点的变更属于下一个区间。空区间返回零秒。非空区间的起点需要有已生效的速度。区间颠倒、速度表无效或秒数超出有限浮点数范围时返回错误。

[selection_time.rs](../../../../sdk/rust/examples/selection_time.rs)

<a id="try-a-two-bar-song-in-34"></a>
## 试用两个 3/4 拍小节

两种安装后的 SDK 均展开了图示的两个 3/4 拍小节，并还原了相同的音乐数据。Python CLI 报告与实际输入输出字节一致。每种 SDK 还验证了九个用例，涉及重复键、数值舍入、修改 ID、超出段落的音符时值，以及歌曲语言与歌词语言的区别。

[practice.ostfl](../../../../examples/sdk/practice.ostfl)

<a id="keep-the-source-uri-when-the-musician-switches-songs"></a>
## 切换歌曲后仍可识别转换来源

在 JavaScript 编辑器中，用户可以在导出 Lite 时打开另一首歌。报告保留导出开始时的输入和输出 URI，包括宿主通过 getter 提供 URI 的情况。可用报告中的源文件指纹确认导出的和弦进行属于哪首歌。

<a id="choose-an-export-by-its-input-file"></a>
## 根据打开的文件选择导出操作

显示导出操作前，先读取已安装 SDK 的能力声明。独立 Score 使用 Core 对应的声明，项目使用 OSTFP 对应的声明。两者均有输入条件。实际转换文件并检查报告后，再分享和弦进行。

| | `offer.id` | `module / action` |
| --- | --- | --- |
| `.ostf` | `core-song-metadata-to-lite` | `lite / convert` |
| `.ostfp` | `project-song-metadata-to-lite` | `lite / convert` |

<a id="export-four-chords-from-a-score-only-project"></a>
## 从仅含 Score 的项目导出四个和弦

`projectOstfpToLite` · `project_ostfp_to_lite`

乐队需要项目中的四个和弦。打开示例并允许省略歌曲副标题和语言列表。SDK 返回带和弦进行的 Lite 文件，报告中列出被省略的两个字段在 Score 中的位置。源文件的 SHA-256 对应整个项目。如果项目包含录音或制作文档，请保留项目并查看拒绝报告。

<a id="keep-the-original-song-when-a-lite-export-is-refused"></a>
## Lite 导出被拒绝时保留原曲

投影被拒绝时，捕获 LiteCollapseError 并读取报告。源标识覆盖完整 Core，包括允许省略的字段。损失项指出仍无法表示的内容，未声明输出产物。无效的省略请求以及超出字节或事件上限各有独立诊断。

[从 Core 转为 Lite](../../../guides/zh/score.md#lite-projection)

Core 到 Lite 的结果 API 返回完整、部分或拒绝状态及现有报告。安装包验证比较结果与损失位置，核对 Lite 数据相同，并将各输出摘要与对应 SDK 返回的实际字节核对。 [结果 API 和示例](../sdk/API_REFERENCE.md#core-to-lite-result)

同一结果 API 契约也支持 OSTFP 到 Lite。检查将拒绝与实际 Manifest 或 Score 成员匹配，并验证源身份对应输入归档的原始字节。 [OSTFP 转换结果 API](../sdk/API_REFERENCE.md#ostfp-to-lite-result)

<a id="2つの録音の振幅差を照合"></a>
## 核对两段录音的振幅差

传入绑定校验参数和正数帧预算。为每个输入提供完整的格式 1 RIFF/WAVE 文件，并声明其有符号 16 位或紧凑 24 位小端解码器。两个输入的位深可以不同。采样率、声道数和比较帧数须相同。可通过公共窗口或各输入独立的帧选择器限制比较范围。

[PCM](../../../guides/zh/audio.md#pcm-depth) · [JSON](../../../../sdk/fixtures/pcm-depth-comparison.json) · [Audio Analysis 导入入口和 PCM 比较](../sdk/API_ARCHITECTURE.ja.md#audio-analysis-entry-points)

<a id="sdk-090のハードクリップ"></a>
## SDK 0.9.0 的硬削波

JavaScript 和 Python 在两种 DSP 文档版本中均生成了预期的 PCM 字节。每个实现均通过八组信号和十七组参数或连接测试，涵盖单声道、立体声以及削波后的延迟。数值出错时只保留完整帧。新能力声明仅涵盖固定参数硬削波，自动化与 tanh 暂不支持。

[PCM](../../../guides/zh/audio.md#hard-clip) · [API](../sdk/API_REFERENCE.md#render-a-serial-portable-dsp-graph)

<a id="ハードクリップの適合試験を準備"></a>
## 硬削波一致性测试基线

已安装的 SDK 0.8.0 的两种实现均打开了立体声示例，在两个 DSP 文档版本的八组输入上都报告暂不支持该处理图。测试向量记录了下一步实现所需核对的输出和首个数值错误的位置。

[PCM](../../../guides/zh/audio.md#hard-clip) · [JSON](../../../../sdk/fixtures/serial-hard-clip.json)

<a id="javascriptとpythonでプロジェクトを受け渡す"></a>
## 在 JavaScript 和 Python 之间交换工程

已安装的正式版和开发版共四种搭配都能双向还原同一个 7116 字节工程。接收端接受逆序传输和原样重发；区间缺失、回复与请求不匹配或内容被修改时均报错。此次使用本地管道交换消息。真实网络、身份验证和断线恢复另行验证。

[Daybreak](../../../guides/zh/workshop.md#exchange)

<a id="daybreakのスコアと録音を一緒に移行する"></a>
## 连同 WAV 迁移 Daybreak 歌曲文件

开发版 JavaScript、TypeScript 和 Python SDK 支持按素材 ID 提供完整字节，将独立 Core 5.4 文件迁移到 Core 6.0。转换后宿主仍可使用原素材 URI。

[API](../sdk/API_REFERENCE.md#migrate-a-standalone-score-with-its-recordings) · [Daybreak](../../../OVERVIEW.zh.md#standalone-media)

<a id="check-a-supplied-core-resource-by-id"></a>
## 按 ID 核对独立 Core 引用的资源

DAW 可在替换录音前确认所选文件是否为曲中指定的录音。按已保存的 ID 选择资源，并传入所选文件的完整字节。支持独立 Core 5.4.0 和 6.0.0 的四类资源。URI 按原文返回，由宿主管理文件及网络访问。

[API](../sdk/API_REFERENCE.md#check-a-supplied-core-resource-by-id) · [JSON](../../../../sdk/fixtures/core-supplied-resource.json)

<a id="読み込み時の版の識別"></a>
## 阅读时的版本识别

一般OSTFP阅读由第三方添加 `supplement` 和 `metadata` 将其列为未解释的文件,并将必定指定分开报告。可以查看附加文件的黑客和旧ZIP。每次编辑操作,请确保文件依赖。[附加文件的规则](../spec/6.0/NATIVE_MIGRATION_DRAFT.md#任意補足文書)

创建新的包装。 `packageScore` / `package_score` 使用。存储固定 5.4 和 6.0 的单个分数在同一个字段,并检查新Manifest的分数分数,ZIP 最高限度,重新打开。[新项目的保存例子](../sdk/DEVELOPER_GUIDE.ja.md#自作スコアを新規プロジェクトとして保存する)

兩個 SDK 的共通入口開啟固定版本和 6.0 的Score 和 OSTFP。使用方指定输入大小、会员数量、扩展班的最高限度。保留前职位和呼叫后输入变更的分离,未知版本和初步草案的诊断在共同案例中进行了检查。[SDK 使用例子](../sdk/DEVELOPER_GUIDE.ja.md)

<a id="portable-dspの単体c実行"></a>
## 在独立 C++ 程序中运行 Portable DSP

独立示例 `portable_dsp_wav_gain` 对单声道或立体声 16 位整数 PCM WAV 应用线性增益，生成新的 WAV 和机器可读结果。Windows 测试核对了输出 PCM、JSON 结果、削波以及拒绝覆盖输入。 [独立 WAV 示例](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)

`--describe` 以 JSON 返回处理能力、音频格式、增益单位与范围及结果版本。Windows 测试核对了使用已声明增益上下限生成的 WAV 及结果版本。

可选的 Python 客户端可查询 WAV CLI 的能力，在独立进程中执行处理并接收结果。Windows 测试核对了生成的 PCM 与 JSON 结果、失败时的错误代码及现有文件的保留。 [Python 客户端用法](../sdk/portable-dsp/README.md#call-the-wav-tool-from-python)

本地 JSON 适配器根据支持的格式及增益范围返回输入架构，并处理启动时指定音频目录中的 WAV。Windows 测试核对了日文文件名、处理后的 PCM，以及拒绝访问目录之外的路径和覆盖文件。 [本地 JSON 适配器用法](../sdk/portable-dsp/README.md#use-the-local-json-tool)

可选的 MCP 标准输入输出适配器提供相同的增益操作。Windows 上的独立 JSON-RPC 客户端核对了工具发现、PCM 输出、结构化结果和错误。 [MCP 适配器用法](../sdk/portable-dsp/README.md#connect-a-local-mcp-client)

只读 WAV 分析返回单声道或立体声 PCM16 各声道的线性峰值和 RMS。Windows 测试通过 CLI 和独立 MCP 客户端确认了数值及输入文件的保留。 [WAV 分析用法](../sdk/portable-dsp/README.md#measure-peak-and-rms-in-a-wav-file)

通过 CLI、本地 JSON 或 MCP 标准输入输出检查 WAV 时，可按声道统计选定范围内达到 PCM16 正负边界的样本。Windows 测试覆盖了完整、部分和空范围，以及与其他检查项的组合。 [PCM16 边界样本计数](../sdk/portable-dsp/README.md#count-pcm16-limit-samples-in-a-wav)

通过 CLI、本地 JSON 或 MCP 标准输入输出检查 WAV 时，可获得选定范围内左右 PCM16 样本的归一化内积。Windows 测试涵盖了相同波形、反极性、内积为零、单侧静音、单声道和空范围。 [比较 WAV 左右声道](../sdk/portable-dsp/README.md#compare-the-left-and-right-channels-of-a-wav)

独立比较 JSON、本地 JSON 及 MCP 标准输入输出会报告每个对齐区间处理前后的立体声相似度及有符号差值。Windows 测试核对了差值 −2、内积为零、单侧静音或单声道时的 null，以及较短的最后区间。 [按区间比较立体声相似度](../sdk/portable-dsp/README.md#compare-stereo-similarity-across-aligned-windows)

相同的比较接口会返回每个对齐区间处理前后的 Mid/Side RMS 及有符号差值。Windows 测试核对了极性、静音、单声道及 PCM16 舍入为整数之前的值。 [按区间比较 Mid/Side RMS](../sdk/portable-dsp/README.md#compare-midside-rms-across-aligned-windows)

可选的 C ABI 预览提供 ABI 版本查询，并可对调用方提供的 Float32 缓冲区应用固定增益。Windows 测试确认了安装后的独立 C 调用、参数无效时缓冲区保持原样以及导出的符号。 [通过 C ABI 应用固定增益](../sdk/portable-dsp/README.md#call-fixed-gain-through-the-c-abi-preview)

同一 C ABI 预览通过不透明句柄准备、处理、重置和释放固定延迟。Windows 上的独立 C 示例核对了跨块历史、拒绝无效大小以及重置后的静音。 [通过 C ABI 处理固定延迟](../sdk/portable-dsp/README.md#process-a-fixed-delay-across-c-audio-blocks)

独立 C++ 运行时的一阶低通滤波器会在交错与平面 Float32 缓冲区中保留各声道历史。Windows 测试核对了跨块脉冲响应、48 kHz 和 96 kHz 的频率响应，以及拒绝重叠缓冲区。 [Float32 流的一阶低通滤波器](../sdk/portable-dsp/README.md#filter-a-float32-stream-with-a-one-pole-low-pass)

独立 C++ 二阶滤波器使用归一化系数和 binary64 历史处理 Float32。Windows 测试核对了脉冲、分块处理和拒绝超范围数值时的状态保留。 [归一化二阶滤波器](../sdk/portable-dsp/README.md#apply-a-normalized-biquad-to-a-float32-stream)

独立 C++ FIR 滤波器会复制应用提供的系数，并处理交错和平面 Float32。Windows 上链接到已安装库的另一 C++ 项目核对了三抽头脉冲响应。 [固定脉冲响应](../sdk/portable-dsp/README.md#standalone-fir)

可选 C ABI 将同一二阶滤波器应用于交错 Float32。Windows 独立 C 测试确认了无效大小与数值错误的状态码不同，并核对了失败后的样本和历史保持原样。 [通过 C ABI 使用二阶滤波器](../sdk/portable-dsp/README.md#process-a-normalized-biquad-through-the-c-abi)

独立 Python 示例向同一个 C ABI 二阶滤波器传入归一化系数。Windows 测试核对了跨块脉冲、数值错误的区分以及输入和历史的保留。 [在 Python 中使用归一化二阶滤波器](../sdk/portable-dsp/README.md#process-normalized-biquad-coefficients-from-python)

可选 C ABI 可准备同一个一阶低通滤波器，处理交错 Float32，以及重置和释放滤波器。Windows 测试运行了使用已安装库的 C 示例，并检查现有 Python 增益和延迟功能是否出现回归。 [通过 C ABI 使用一阶低通滤波器](../sdk/portable-dsp/README.md#process-a-one-pole-low-pass-through-the-c-abi)

独立 Python 示例使用 C ABI 的一阶低通滤波器处理连续音频块。Windows 测试核对了脉冲响应、无效块保持原样、截止频率校验以及释放。 [在 Python 中使用一阶低通滤波器](../sdk/portable-dsp/README.md#filter-consecutive-float32-blocks-from-python)

PCM16 WAV 低通示例使用已安装的滤波器处理单声道及立体声音频。Windows 测试核对了不同块大小下输出一致、舍入及对现有文件的保护。 [对 WAV 文件应用低通滤波](../sdk/portable-dsp/README.md#apply-a-low-pass-to-a-pcm16-wav)

库提供所需的 C 函数时，本地 MCP 可发现并执行 WAV 低通处理。Windows 测试核对了新旧 DLL 的识别，并确认仅支持延迟的旧 DLL 仍可执行延迟。 [通过 MCP 对 WAV 低通滤波](../sdk/portable-dsp/README.md#discover-and-apply-the-wav-low-pass-over-mcp)

可通过另一条 MCP 连接，将低通处理后的输出与原始 WAV 比较。Windows 测试将输出各区间的峰值和 RMS 与依据 PCM16 计算的数值进行了核对。 [低通滤波前后的峰值和 RMS](../sdk/portable-dsp/README.md#measure-peak-and-rms-changes-after-a-low-pass)

独立 Python 示例仅使用标准库，通过已安装的 C ABI 调用固定增益。Windows 测试核对了 ABI 版本、缓冲区布局以及原地处理。 [在 Python 中应用固定增益](../sdk/portable-dsp/README.md#call-the-installed-c-library-from-python)

同一个 Python 示例可持有固定延迟句柄、处理音频块、重置并释放句柄。Windows 测试核对了拒绝无效块、保留跨块历史以及发生异常时释放句柄。 [在 Python 中使用固定延迟](../sdk/portable-dsp/README.md#keep-delay-state-across-python-blocks)

独立 Python WAV 示例分块对 PCM16 应用固定延迟，可选择保留原始时长或包含延迟尾部。Windows 测试核对了 PCM16 正负边界、短单声道输入、空输入及对现有输出的保护。 [在 Python 中为 WAV 应用固定延迟](../sdk/portable-dsp/README.md#delay-a-pcm16-wav-from-python)

外部客户端可从 WAV 延迟的能力说明获取所需 ABI、输入单位和默认值，以及成功结果中的帧数。Windows 测试确认了无需加载库即可查询能力，并核对了实际输出。 [WAV 延迟能力说明](../sdk/portable-dsp/README.md#discover-the-wav-delay-parameters)

可选 MCP 标准输入输出适配器使用已安装的 C 库，在指定音频目录内对 PCM16 WAV 应用延迟。Windows 的独立客户端核对了工具发现、结构化输出、延迟尾部和现有输出保护。 [通过本地 MCP 使用 WAV 延迟](../sdk/portable-dsp/README.md#run-the-wav-delay-as-a-local-mcp-tool)

客户端示例可使用第二个 MCP 工具检查延迟工具返回的文件。Windows 测试核对了两个声道的峰值位置变化，以及空输入返回 null。 [测量延迟后的峰值位置变化](../sdk/portable-dsp/README.md#measure-the-peak-shift-after-a-delay)

也可按区间比较 Mid/Side 的最大绝对振幅。Windows 上的独立 MCP 测试和四种语言的示例在同一请求中获得 RMS 和峰值，核对了含静音的区间内两者数值不同。 [比较 Mid/Side 的峰值和 RMS](../sdk/portable-dsp/README.md#compare-midside-peaks-and-rms-together)

通过 CLI、本地 JSON 或 MCP 标准输入输出检查 WAV，可取得左右声道半和和半差的 Mid/Side RMS。Windows 测试覆盖了舍入前的半步值、接近满刻度、静音、空范围、单声道和指定范围。 [Mid/Side RMS](../sdk/portable-dsp/README.md#measure-mid-and-side-rms-in-a-wav)

CLI、本地 JSON 和 MCP 标准输入输出也可返回 Mid/Side 最大绝对振幅。Windows 测试使用独立参考值核对了单个峰值、满刻度、半步值、静音和空范围。 [Mid/Side 峰值](../sdk/portable-dsp/README.md#measure-mid-and-side-peaks-in-a-wav)

指定区间长度后，检查结果还会返回连续区间的 Mid/Side 峰值。Windows 测试核对了非零起始位置、较短的最后区间、空范围和单声道区间。 [各区间的 Mid/Side 峰值](../sdk/portable-dsp/README.md#measure-mid-and-side-peaks-across-successive-windows)

同一区间可取得舍入前的 Mid/Side RMS 并与峰值比较。Windows 测试核对了较短最后区间的 RMS，以及峰值相同而 RMS 不同的区间。 [各区间的 Mid/Side RMS](../sdk/portable-dsp/README.md#measure-mid-and-side-rms-across-successive-windows)

CLI、本地 JSON 和 MCP 标准输入输出可按区间返回立体声相似度。Windows 测试核对了同时包含相同和反极性波形、内积为零、单侧静音、较短最后区间和空范围这几种情况。 [各区间的立体声相似度](../sdk/portable-dsp/README.md#compare-stereo-similarity-across-successive-windows)

MCP 示例截取相似度为负的区间并混合为单声道。Windows 测试核对了输出 PCM 及输入文件的保留。 [以单声道试听反极性区间](../sdk/portable-dsp/README.md#preview-an-opposite-polarity-window-in-mono)

CLI、本地 JSON 和 MCP 标准输入输出可返回各区间的 DC 偏移。Windows 测试核对了正负样本相消、非零起始位置、较短区间、单声道和空范围。 [各区间的 DC 偏移](../sdk/portable-dsp/README.md#measure-dc-offset-across-successive-windows)

MCP 示例只截取带偏移的区间，去除 DC 偏移后再次检查。Windows 测试核对了校正后的 PCM 以及原文件保持原样。 [校正片段的 DC 偏移](../sdk/portable-dsp/README.md#center-an-excerpt-with-a-local-dc-offset)

CLI、本地 JSON 和 MCP 标准输入输出可返回每个区间内各声道的 RMS。Windows 测试核对了单声道、左右声道电平切换、较短最后区间和空范围。 [各区间的逐声道 RMS](../sdk/portable-dsp/README.md#measure-per-channel-rms-across-successive-windows)

MCP 示例比较峰值最高和 RMS 最高的区间，并按 RMS 截取音频。Windows 上的独立 MCP 测试和四种语言的示例核对了输出 PCM。 [截取声道 RMS 最高的区间](../sdk/portable-dsp/README.md#extract-the-window-with-the-highest-channel-rms)

CLI、本地 JSON 和 MCP 标准输入输出可统计各区间内达到 PCM16 上下限的样本数。Windows 测试排除了紧邻上下限的值，并核对了较短区间、空范围和单声道结果。 [各区间达到 PCM16 上下限的样本数](../sdk/portable-dsp/README.md#count-pcm16-endpoint-samples-across-successive-windows)

独立比较 JSON、本地 JSON 和 MCP 标准输入输出会返回对齐区间处理前后各声道达到上下限的计数及有符号差值。Windows 测试核对了非零起始位置、仅一帧的最后区间、空范围和排除紧邻上下限的值。 [比较各区间达到上下限的计数](../sdk/portable-dsp/README.md#compare-pcm16-limit-counts-across-aligned-windows)

MCP 示例将增益处理输出的文件名传给按区间执行的上下限比较请求。Windows 的独立 MCP 测试和四种语言的示例核对了处理时的 2 次削波及 3 个达到上下限的输出样本。 [比较应用增益后的 PCM16 上下限计数](../sdk/portable-dsp/README.md#compare-pcm16-endpoints-by-window-after-applying-gain)

CLI、本地 JSON 和 MCP 标准输入输出可返回各区间内每个声道的峰值帧。Windows 测试核对了正负峰值相等时取最早一帧、非零起始位置、静音、空范围和 PCM16 满刻度。 [各区间的逐声道峰值帧](../sdk/portable-dsp/README.md#find-each-channels-peak-frame-within-a-window)

独立比较 JSON、本地 JSON 和 MCP 标准输入输出可报告对齐区间处理前后的峰值位置及有符号差值。Windows 测试核对了非零起始位置、并列时取最早一处、单侧静音时的 null 和较短最后区间。 [比较峰值帧位置](../sdk/portable-dsp/README.md#compare-peak-frame-positions-across-aligned-windows)

MCP 截取示例以比较得到的处理前后各自的左声道峰值为中心，各截取三个立体声帧。Windows 的独立 MCP 测试和四种语言的示例核对了输出 PCM。 [以两个峰值为中心截取片段](../sdk/portable-dsp/README.md#extract-excerpts-centered-on-both-peaks)

MCP 示例截取一个声道峰值周围的立体声音频，然后仅将该声道导出为单声道。Windows 测试核对了输出 PCM 及原文件的保留。 [导出一个声道峰值周围的音频](../sdk/portable-dsp/README.md#export-the-audio-around-one-channels-peak)

MCP 示例选择 Side 峰值最强的区间，检查峰值位置并截取音频。Windows 测试核对了较短的最后区间与输出 PCM，还运行了四种语言的示例。 [截取最强 Side 峰值](../sdk/portable-dsp/README.md#open-an-excerpt-around-the-strongest-side-peak)

同一检查还会返回各峰值首次出现的帧编号，以文件开头为基准。Windows 测试核对了选定范围、绝对位置、并列情况及静音时的 `null`。 [峰值位置](../sdk/portable-dsp/README.md#find-the-first-frame-of-each-mid-and-side-peak)

MCP 示例截取测得的峰值位置前后的音频，并将范围限制在文件内。Windows 运行了峰值位于文件开头和结尾的独立 MCP 测试，以及四种语言的示例。 [截取峰值周围的音频](../sdk/portable-dsp/README.md#extract-audio-around-a-mid-or-side-peak)

MCP 联动示例比较包含半步值的 Mid RMS 和导出单声道后的 RMS。Windows 测试核对了 PCM 舍入和 RMS，并运行了四种语言的示例。 [比较导出前后](../sdk/portable-dsp/README.md#compare-mid-with-the-written-mono-wav)

MCP 可翻转指定声道的极性，并比较处理前后同一区间的立体声相似度和单声道输出。Windows 的独立 MCP 测试和四种语言的示例核对了首个区间差值为 2、末尾静音，以及两个单声道输出的 PCM。 [极性校正示例](../sdk/portable-dsp/README.md#verify-a-polarity-correction-before-mixing-to-mono)

MCP 示例在增益处理前后检查 WAV，比较输出中 3 个达到 PCM16 上下限的样本和处理时实际削波的 2 个样本。Windows 运行了四种语言的示例。 [检查增益处理前后](../sdk/portable-dsp/README.md#inspect-before-and-after-applying-gain)

检查范围由起始帧和帧数指定。Windows 测试核对了跨越处理块边界的参考值、文件末尾的空范围，以及拒绝超范围请求。

同一检查可附加各区间内各声道的峰值。Windows CLI 和独立 MCP 客户端核对了不完整的最后区间、区间和声道顺序，以及上限。 [波形预览数据](../sdk/portable-dsp/README.md#get-peaks-for-a-waveform-preview)

独立 Python 示例将区间峰值绘制为 SVG。Windows 测试核对了与帧数成比例的条宽、各声道的条高，以及重新生成文档中的图。 [绘图示例](../sdk/portable-dsp/README.md#draw-the-waveform-preview)

同一示例可将两个检查结果绘制在共同的帧轴和振幅刻度上。Windows 测试将应用 0.5 倍增益后的 PCM 与柱高进行核对，并确认会拒绝设置不同的比较输入。 [比较原始与处理后的波形](../sdk/portable-dsp/README.md#compare-original-and-processed-waveforms)

可比较两个检查 JSON 结果，并导出各区间处理前后的线性峰值及其有符号差值。Windows 测试核对了独立 PCM 参考值、交换输入以及静音区间。 [以 JSON 导出峰值差值](../sdk/portable-dsp/README.md#export-the-peak-differences-as-json)

本地 JSON 和 MCP 适配器可直接从两个 WAV 文件获取同格式的比较结果。Windows 测试核对了只读行为、有符号差值、MCP 输出架构和拒绝不匹配的输入。

启用 RMS 后，比较会返回所选范围内各声道处理前后的 RMS 和差值。Windows 测试使用独立 PCM 核对了结果，并验证了空范围和 MCP 输出架构。 [比较 RMS](../sdk/portable-dsp/README.md#include-the-change-in-rms-for-the-selected-range)

比较还可返回各区间处理前后的 RMS 和差值。Windows 测试核对了独立比较 JSON、本地 JSON 和 MCP 输出，以及较短最后区间的结果。 [按区间比较 RMS](../sdk/portable-dsp/README.md#compare-the-change-in-rms-across-successive-windows)

处理前后的对齐比较可报告各区间内各声道的 DC 偏移及有符号差值。Windows 测试核对了上下限之间的差值、较短区间，以及同时请求 RMS 的情况。 [按区间比较 DC 偏移](../sdk/portable-dsp/README.md#compare-dc-offset-across-aligned-windows)

MCP 示例去除整个 WAV 的 DC 偏移后比较各区间，显示全局平均值为零时局部仍可能存在偏移。Windows 的独立 MCP 测试和四种语言的示例均通过。 [去除全文件 DC 偏移后比较区间](../sdk/portable-dsp/README.md#check-local-bias-after-removing-the-whole-file-offset)

MCP 示例将增益处理和按区间比较 RMS 串联起来，使用从文件中间开始的 2、2、1 帧区间。Windows 通过了四种语言的示例，以及核对输出 PCM 和文件保留的独立测试。 [比较应用增益后的指定范围](../sdk/portable-dsp/README.md#compare-a-selected-range-after-applying-gain)

独立 CLI 可将指定 PCM16 帧范围截取到新的 WAV 文件。Windows 测试核对了与独立参考 WAV 的逐字节一致性、空范围和拒绝覆盖。 [截取 PCM16 帧](../sdk/portable-dsp/README.md#extract-a-pcm-frame-range-to-a-new-wav)

本地 JSON 和 MCP 适配器也可以在指定目录内截取范围。Windows 测试核对了输出 PCM、MCP 输出架构，以及拒绝超范围请求和覆盖。

独立 CLI 可将单声道或立体声 PCM16 WAV 归一化到目标峰值，并返回实测输入和输出峰值以及削波数。Windows 和 Ubuntu 测试核对了参考 PCM、静音和两个 PCM16 边界。本地 JSON 和 MCP 也能在配置的音频目录内生成归一化 WAV。Windows 核对了两种适配器的请求及结果、输出 PCM 和拒绝覆盖。 [峰值归一化](../sdk/portable-dsp/README.md#normalize-a-wav-to-a-target-peak)

独立 MCP 客户端使用归一化返回的文件名比较原始和输出 WAV，并核对各区间的峰值与全文件 RMS。 [比较归一化后的电平](../sdk/portable-dsp/README.md#compare-levels-after-normalization)

独立 CLI 可为单声道或立体声 PCM16 WAV 的开头和末尾应用线性淡入淡出。Windows 和 Ubuntu 测试核对了跨越 4,096 帧处理边界的输出 PCM、淡入淡出端点与文件保留。本地 JSON 和 MCP 也可在配置的音频目录内生成淡入淡出后的新 WAV。Windows 核对了两种适配器的输出 PCM 和拒绝覆盖。 [WAV 淡入淡出](../sdk/portable-dsp/README.md#fade-the-beginning-and-end-of-a-wav)

独立 MCP 客户端将截取返回的文件名传给淡入淡出工具。输出与预期 PCM 一致，原始 WAV 和截取文件均保留。 [截取片段并应用淡入淡出](../sdk/portable-dsp/README.md#extract-a-clip-and-fade-its-edges)

独立 CLI 对左右声道取平均，将立体声 PCM16 WAV 转换为单声道 PCM16 WAV。Windows 和 Ubuntu 测试核对了包含相消、舍入和处理边界的输出 PCM，以及采样率和帧数。本地 JSON 和 MCP 也可进行转换。Windows 测试核对了声道数、输出 PCM 和拒绝覆盖。 [立体声转单声道](../sdk/portable-dsp/README.md#convert-a-stereo-wav-to-mono)

独立 MCP 客户端将转换结果传给检查工具，核对了单声道的各区间峰值及全文件 RMS。 [测量转换后的音频](../sdk/portable-dsp/README.md#measure-the-mono-wav-after-conversion)

独立 CLI 检查可选测量各声道的 DC 偏移。Windows 和 Ubuntu 测试核对了全文件与指定范围的正负值、空范围和 PCM16 上下限。本地 JSON 和 MCP 可通过 `includeDcOffset` 请求该值。两种系统均验证了架构、常规检查和峰值比较。 [测量 DC 偏移](../sdk/portable-dsp/README.md#measure-dc-offset-in-a-wav)

独立 CLI 可校正 PCM16 WAV 的 DC 偏移并写入另一个 WAV。Windows 和 Ubuntu 测试核对了单声道和立体声参考 PCM、校正前后的实测偏移、削波数和输入保留。本地 JSON 和 MCP 也可校正。两种系统均核对了输出 PCM、重新测量及拒绝覆盖。 [校正 DC 偏移](../sdk/portable-dsp/README.md#center-a-wav-around-zero)

独立 CLI 可裁掉开头和末尾峰值小于或等于指定阈值的帧，并返回保留的 PCM 及其在原文件中的起始帧。Windows 和 Ubuntu 测试核对了处理边界、等于阈值的帧、零帧输出及拒绝覆盖。本地 JSON 和 MCP 也可裁剪。两种系统均验证了帧信息和零帧 WAV 检查。 [裁掉 WAV 两端的低电平音频](../sdk/portable-dsp/README.md#trim-quiet-audio-from-the-ends-of-a-wav)

客户端可将裁剪返回的文件名传给淡入淡出工具，并保存原始起始帧和输出帧数。Windows 和 Ubuntu 的独立 MCP 客户端核对了最终 PCM，并验证了拒绝无效的淡入淡出范围。 [对已裁剪片段应用淡入淡出](../sdk/portable-dsp/README.md#fade-a-trimmed-clip-and-keep-its-source-position)

独立 CLI 可将立体声 PCM16 WAV 的左声道或右声道导出为单声道 WAV。Windows 和 Ubuntu 测试核对了参考 PCM、空输入和拒绝覆盖。本地 JSON 和 MCP 也可导出单个声道，两种系统均核对了左右输出。 [导出一个声道](../sdk/portable-dsp/README.md#export-one-channel-of-a-stereo-wav)

独立 CLI 可将采样率和长度相同的两个单声道 PCM16 WAV 组合成立体声。Windows 和 Ubuntu 测试核对了左右次序、参考 PCM、拒绝不匹配和拒绝覆盖。本地 JSON 和 MCP 也可组合。两种系统均核对了拆分后重组 PCM 不变。 [将单声道 WAV 合成立体声](../sdk/portable-dsp/README.md#join-two-mono-wav-files-as-stereo)

独立 MCP 客户端通过文件名和声道信息识别提取出的左右文件。重新合并恢复了原始 PCM，交换输入后输出声道也随之交换。 [拆分并重新合成立体声](../sdk/portable-dsp/README.md#split-and-rejoin-a-stereo-wav-with-mcp)

独立 CLI 可按播放顺序连接采样率和声道数相同的 PCM16 WAV。Windows 和 Ubuntu 测试核对了 PCM、接缝、空输入和拒绝不匹配。本地 JSON 和 MCP 也可连接 WAV。两种系统均核对了连接截取结果、输入顺序及空输入。 [连接 WAV 文件](../sdk/portable-dsp/README.md#append-one-wav-after-another)

独立 CLI 可反转 PCM16 WAV 的帧顺序。Windows 和 Ubuntu 测试核对了处理边界、声道顺序和空输入。本地 JSON 和 MCP 也可反转 WAV。两种系统均验证了单声道、立体声和空输入连续反转两次及文件保留。 [反转 WAV 的时间顺序](../sdk/portable-dsp/README.md#reverse-a-wav-in-time)

独立 CLI 可在 PCM16 WAV 的开头和末尾添加指定帧数的静音。Windows 和 Ubuntu 测试核对了 PCM、原始帧的起始位置、空输入和拒绝超出上限的请求。本地 JSON 和 MCP 也可添加静音。两种系统均使用返回的帧信息提取了原始 PCM。 [给 WAV 添加静音](../sdk/portable-dsp/README.md#add-silence-to-the-ends-of-a-wav)

添加静音返回的起始位置和长度可用于截取原始音频，并保留其中原有的静音。Windows 和 Ubuntu 的独立 MCP 测试核对了帧信息以及与原始 PCM 的一致性。 [通过 MCP 恢复原始帧](../sdk/portable-dsp/README.md#recover-the-original-frames-after-adding-silence)

独立 CLI 可将 PCM16 WAV 的所有声道或立体声中的一个声道反相。Windows 测试分别核对了左右声道输出 PCM、处理边界和饱和计数。 [反转 WAV 极性](../sdk/portable-dsp/README.md#invert-the-polarity-of-a-wav)

本地 JSON 和 MCP 标准输入输出提供相同的极性反转。Windows 的独立 MCP 测试核对了输入输出架构、生成的 PCM、饱和计数及输入 WAV 保留。 [反转 WAV 极性](../sdk/portable-dsp/README.md#invert-the-polarity-of-a-wav)

MCP 可先反转一个声道的极性，再混合为单声道。Windows 测试核对了相同波形的抵消及 PCM16 上限处的残留。 [极性反转后的抵消](../sdk/portable-dsp/README.md#check-cancellation-after-a-polarity-inversion)

MCP 提供 WAV 检查和增益成功结果的输出架构。Windows 的独立客户端核对了架构与实际处理结果的一致性。

可选 CLAP 示例使用已安装的 Portable DSP 库和官方 CLAP 1.2.7 头文件，在指定帧改变立体声 Float32 增益。Windows 测试宿主加载了 `.clap`，核对独立输出和原地输出，并将通过 CLAP 状态扩展保存的增益恢复到新实例。独立 DAW 测试以及 VST3 和 AU 集成属于该示例的后续工作。 [CLAP 示例](../sdk/portable-dsp/README.md#build-the-optional-clap-gain-effect) · [保存和恢复状态](../sdk/portable-dsp/README.md#save-and-restore-the-clap-gain)

Windows 上的独立 `clap-validator` 0.4.1 通过了 32 项检查，跳过了 12 项不适用的检查。测试覆盖了状态字节一致、短处理块、自动化和输入输出缓冲区。 [独立验证命令](../sdk/portable-dsp/README.md#run-independent-clap-validation)

Windows 测试宿主确认，正在处理的音频块中的自动化没有覆盖为下一块同时恢复的增益值。实际 DAW 工程的重开仍待验证。 [状态恢复验证](../sdk/portable-dsp/README.md#save-and-restore-the-clap-gain)

`GainSmoother` 和 `Delay` 的 `process_planar` 可保留输入数组并写入独立输出。同一声道输入和输出完全重合时使用原地处理。处理前会拒绝部分重叠和不同声道之间的重叠。Windows 测试核对了原地输出与独立输出的样本一致。 [输入和输出缓冲区](../sdk/portable-dsp/README.md#write-to-separate-output-buffers)

`GainSmoother::process_planar` 和 `Delay::process_planar` 直接处理各声道的 Float32 数组。Windows 测试将分块输入、中途切换缓冲区布局，以及拒绝空声道或无效布局后的状态，与交错处理进行了对照。 [逐声道缓冲区](../sdk/portable-dsp/README.md#process-separate-channel-buffers)

`portable_dsp::GainTimeline` 将宿主的绝对帧计划映射为各块的 `GainRampEvent`。调用方指定输出数组容量。容量不足时返回所需数量，数组保持原样。`restore_before` 无需重新处理音频即可恢复指定帧之前的 `GainSmoother` 状态。Windows 验证了跳转后的输出与连续播放一致。延迟等历史的恢复及插件格式集成属于后续工作。 [将计划映射到音频块](../sdk/portable-dsp/README.md#map-scheduled-gain-to-audio-blocks) · [跳转后恢复增益](../sdk/portable-dsp/README.md#restore-gain-after-a-seek)

`portable_dsp::process_gain_events` 按块内帧偏移切换固定增益，并将最后一个值传递到下一块。`portable_dsp::GainSmoother` 采用同样的偏移规则，处理指定帧数、可跨块的线性振幅渐变。独立 C++ 应用可调用两者。各宿主格式的事件转接属于后续工作。 [在指定帧改变增益](../sdk/portable-dsp/README.md#change-gain-at-a-frame-within-a-block) · [跨块渐变增益](../sdk/portable-dsp/README.md#ramp-gain-across-block-boundaries)

`sdk/portable-dsp` 最初是一个 C++17 源码预览，可独立于 OSTF 文档读取，在 Float32 缓冲区中原地处理固定线性增益和固定长度延迟。公开入口是 `portable_dsp::process_gain` 和 `portable_dsp::Delay`。Windows 测试复制该目录后独立构建和安装，并从另一 CMake 项目链接 `PortableDSP::portable_dsp`。立体声分块处理的输出及延迟尾部一致，重置恢复静音。图执行、乐器和宿主格式适配器是当时的后续工作。 [独立构建和 API](../sdk/portable-dsp/README.md)

<a id="portable-dspの音声出力"></a>
## Portable DSP 的音效输出

兩個SDK可從初始狀態進行固定、候選人直線基因及延遲圖表。通过已知的斯特里奥信号对样品单位进行比较,检查2框的<unk>和修复量,无限输入和接收过流中断时的输出范围。固定案例04的工具和复合效应,Production整体的发音和混合,参数流的实现是剩余的工作。[SDK的执行条件](../sdk/API_REFERENCE.md#render-a-serial-portable-dsp-graph)

<a id="再現性の観測記録"></a>
## 重复性观测记录

固定Reproducibility 1.0.0 的观测创建符合本地资产存储比特与 JSON 值的比较。条件性主张、重新执行过程、对候选版Package Evidence的观察重新发布将作为另一种路径追踪。[观察创建API](../sdk/API_REFERENCE.md#record-a-packaged-equality-observation)

<a id="expressionの数値処理"></a>
## 表达的数字处理

对于固定版和候选版的Core Note,SDK 都可以从单个解释地图中创建执行报告。处理必需列的不一致性,最高优先级的竞争,重量平均,双数圆和主机的限制判断。多个地图、演奏的Visit、Production和歌曲的目的地、编辑的招聘仍在单独追踪。[相应的API](../sdk/API_REFERENCE.md#interpret-a-source-tick-note-velocity)

即使你读到单个列,你也可以用SDK处理固定版本和6.0候选人的Source Tick。固定例03的线形补贴、阶段补贴、范围终端、点数上限、错误基本词典和点列以共同输入进行检查。[火焰和限制](../sdk/API_REFERENCE.md#sample-an-expression-source-lane)

<a id="固定版交換形式と60候補の境界"></a>
## 固定版本交换格式和6.0候选人的界限

固定版SDK合同的17个操作 `sdk/SCOPE.json` 和 `STATUS.json` 跟踪它。部分實施有實際上可以召喚的處理。例如,分散编辑的接收者可以使用原始照合、准备、照会、确认、破坏,主持人负责批准和持久。在发送方面创建完整编辑提案的过程,与接收者进行检查独立跟踪。各操作的范围 [SDK 合同表](../sdk/API_REFERENCE.md#sdk-contract-coverage) 参见。

候选版本的秒数上限比较涉及乐器的Source Tick、LimitVisit的Performance Tick和同包PCM资产的Source Frame。Source Frame 解决了 Production 的 Asset ID 和包装连接,并确保WAVE 的框架数量、频道数量和速度相匹配。相应的符号化是8/16/24/32位全数PCM的单元斯特里奥。[资产的例子](../sdk/DEVELOPER_GUIDE.ja.md#音声素材の末尾から03秒を選ぶ)

生成输入测试是针对候选OSTFP的活跃包装证据 0.1.0。兩個 SDK 都會返回相關的 ID、原始字符、完整的 ZIP 識別,並在依賴的資源未解決或與記錄的 ZIP 不相同的情況下返回診斷。[使用例子](../sdk/DEVELOPER_GUIDE.ja.md#生成入力を選び同じファイルで再開する)

候选人Expression/DSP继承了关于解释报告的基础和替代音源的关系和基础的固定版本结构。打开固定 5.4 存储的替代音源时,SDK 将单独返回作者声明和 Production 的选择。实施报告的重新发布和音频比较需要对各个对象进行执行证据。[继承规则](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md#54の各系列を60候補と併用する場合)

TypeScript 和 Python 可以通过 SHA-256 连接到固定、第 1 个草案和候选人的 OSTFP,单意宣布的Score 或同包文件的字符串。如果在候选人Expression 和 Portable DSP 中有未知的名称空间扩展,则需要通过此操作获得原文,而Score 的更改则需要单独确认依赖关系。[文件接收API](../sdk/API_REFERENCE.md#read-a-declared-ostfp-document)

在分布报告格式2中,从npm和wheel中获取的声明将保存为单独的JSON。如何找到与此声明相应的审计[开发版分配品的验证程序](RELEASE_POLICY.ja.md)参见。

TypeScript 和 Python 返回正在运行的 SDK 自己的 Implementation Profile 1.0.0。初步声明处理单一Lite 1.0.0和Core 5.4.0的双向转换,可获得响应范围和功能ID。[API 和目标范围](../sdk/API_REFERENCE.md#describe-this-implementation)

在候选人目录v3中,主持人可以从同包的图书馆和锁中识别每个固定版本的确认所需的原件。Windows 兼容性测试直接从 5.4.0 ZIP 的步骤下载所需的图表。[配件的组成](../spec/6.0/DRAFT_SCHEMA_BUNDLE.md)

固定版本的适用期限已注册7种类型的文件。候选方案的测试工具通过其转换报告的定义来验证固定Lite转换API的执行报告。此外,对固定版本的生成请求、交换消息、插件、实施文件和Plugin Context的结构和版本进行检查。SDK 可以执行的操作符合各 API 的响应范围。[識別與規範的対応](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md#独立して交換する固定版文書の識別)

<a id="候補midi-take-groupの検査"></a>
## MIDI Take Group 候选人测试

在从固定版本转移时,两SDK都使用相同的诊断。选择无音Comp的Score将返回候选人→固定→草案→候选人的原始工作,参照终点将留在单一·OSTFP的过渡计划中。在Windows的源测试中,我确认了这种旅行和写作拒绝。

TypeScript 和 Python 的候选核心测试共享固定版本的 Take Group 和 Clip Choice 测试。Validator 适用于单个 Score 和 Manifest 的 Score 会员。使用保存的候选人剪辑和选择的无声Comp,并通过SDK验证了未解决的Comp参考、测试量上限和输入版本处理。[火焰参考](../sdk/API_REFERENCE.md#candidate-midi-take-group-validation) · [诊断例子](../examples/sdk/validator-diagnostics.ja.md#midiテイクの選択を確認する)

<a id="候補ostfpのc同梱文書照合"></a>
## 候选人OSTFP的C++同包文件

C++ 清晰验证 API 将与候选人OSTFP 的 Production Session、Musical Expression、Portable DSP 版本和Score 参考相结合,并进行声明的 Production 依赖测试。在Windows中接受了TypeScript生成的正常例子,并更新了Manifest的黑客,但Expression的参考修正拒绝了旧例子。Portable DSP 版本不一致与 Production 依赖不一致在共享候选人的拒绝案例中进行审查。在CI 46263010073的Ubuntu macOS本地工作中,Python获得了连接因素的完整比特,拒绝了长度不一致,C++从Deflate重新存储版本获得了相同因素的SHA-256。在没有明确的关节的输入中,我们确认Windows的TypeScript、Python、C++无法解决文档参考。CI 46263123489的Ubuntu 和 macOS 也经过了本地工作,Rust 确认资产的存在,并返回了无属资产。长度和媒体类型与相同的不同资产的错误连接确认拒绝在Windows的TypeScript、Python、C++。

<a id="cの和声読み取り検査"></a>
## C++ 和谐阅读和测试

在Ubuntu MacOS的候选OSTFP测试中,确认了Chord ID的重复拒绝(46243278644)、同一ID被指定为Chord的Scale对象的接受和当被指定为Note时的拒绝(46243354963)、在Harmony Scale中缺少Pitch 0的拒绝(46243414264)、全曲的Scale正常例、ID冲突、Pitch重复判断(46243474208)。harmony 概述将返回 Chord Scale 的 ID 和 Tick 区域,并将描述的 pitch 和字体音名和明确参考。在两款OS中,对象的输出(46243741183)、主音、根音和皮奇(46243805162)、重复音和零速度的Chord音(46243873243)、全曲的Scale输出(46243959419)与原名候选人Score相匹配。多个对象的顺序和速度序列错误已在两台操作系统中确认(46244373067)。与CI实效Key起源的Scale确认了调整时交换、不调、未知模式、同时竞争未解决、后续调整的恢复。7 模式 所有 pitch 输出都配备了两台操作系统(46244442985)。Improvisation Direction 的 Harmony Scale 参见、范围内重复拒绝和范围外重复接收(46244669035)、全曲和明确Scale 参见(46244741717)已在两台操作系统中确认。实效Key的全区间考试(46244803566)也通过了两台OS,终端仅接受到无调的变更,如果进入区域拒绝。一般的 Harmony Scale 的自动选择尚未实施。

<a id="cのtrack-direction読み取り検査"></a>
## C++ 的 Track Direction 阅读测试

候选人OSTFP的Ubuntu macOS原始考试确认了phrasing的长度范围(46245115825),vocalFreedom的Voice参见(46245173810),替代字母Phrase的文档属性(46245224766)。phrasing 的列表值在两台操作系统中也被确认(46245289218)。公开概述的点、区域、播放角色、音域和Improvisation 参数在两台操作系统中均为输出(46245508808、46245577466)。包括小型单元密度的phrasing和替代Phrase列的vocalFreedom的输出也在Ubuntu macOS(46245654255、46245732533)中进行调整。卖家身份信息测试正在进行验证。由 Direction 的句子生成, lyrics 的选择, rendering 是本阅读的对象。

<a id="cのmidi読み取り検査"></a>
## C++ MIDI 阅读和测试

已在Ubuntu MacOS上测试OSTFP。逻辑巴士和模式MPE区域范围(46242525094)、事件绝对Tick(46242582254)、Pitch Bend值(46242641234)、笔记参见(46242707208)、明确笔记频道(46242779192)经过。在上方的MPE区接受了会员的笔记频道,拒绝了大师(46242855732、两台OS)。物理端口分配和MIDI播放不属于此范围。

<a id="候補scoreproduction編集の検証範囲"></a>
## 候选人Score/Production编辑的验证范围

目标版本是Core 6.0.0 候选人,Manifest 2.0.0 候选人,如果相匹配,Production 0.8.0 候选人。TypeScript 和 Python 的 SDK 开发版显示您所执行的操作。

| 操作 | 单身OSTF | OSTFP | 进行的测试 |
|---|---|---|---|
| 速度的变化 | 直接笔记,多个剪辑,指定Comp的输出笔记 | 相同的对象。提前检查是否需要包装评论和获得ZIP识别 | 与选择时间和保存时间的值相匹配,拒绝与外界笔记竞争。符合配置的资产、生产参考、工具状态保持 |
| 额外的尺寸 | 阅读主机创建代码,并将其添加到指定的范围 | 保持相同的建议。参见主持人与竞争拒绝和Undo | 匿名 VST 3 获取的提议通过两分布 SDK 确认和重新阅读。在 Undo 中恢复 ZIP 原始 |
| 注意分割 | 直接分配笔记,并添加Harmony Scale参见指示额外的片段 | 保持合适的Production、Asset 和Limit Performance Plan。 | 兩個分配的SDK將互相重新閱讀出力,Score byte一致。保持三个Visit的Comp选择和无声指定,拒绝未解决的方向更换 |
| 生产主机扩展 | 生产包装在包装中。 | 阅读、注册、更换、删除、转移已审查的数据 | 将元 ZIP 和前 ZIP 识别符合并并保持Score。依赖文件与 Production 参考的组成拒绝更新 |

取消产品独特的审计分区的委员会 0c7b444 通过了 Ubuntu 和 macOS 的隔离npm 轮分布审计和分布结果的合并。Windows 匿名 VST3 的过去规模建议测试记录在 sdk-distribution-P8Oao1 ,有限Visit 的额外测试记录在 sdk-distribution-THIOzk。各操作的外部依赖 [火焰参考](../sdk/API_REFERENCE.md) 参见。 [分布审计 46239525070](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46239525070)

**计划文件 · 启动 0.1.0 · 2026-11-26**

<a id="固定54から継承する系列と候補検査"></a>
### 固定 5.4 继承的系列和候选人测试

| 合适的书籍系列 | 候选人的形式及验证范围 |
|---|---|
| 核心OSTFP宣言 | 候选人Core `6.0.0` 和Manifest `2.0.0`是的。候选人Reader 将符合真实会员版,SHA-256、明确资产的约束。 |
| 制作、音频模型、插件背景 | 制作 `0.8.0` 由Audio Model 组成。保存的参考和检查当地状态。插件运行和音频重复需要产品方面的另一个测试。 |
| 音乐表达、传输 DSP | 候选人 `1.1.0` 在同包文件中,检查Score参考和资产绑定。音频处理和表达的实行是另一个合适点。 |
| 分布式会议 | 候选人准备好了Snapshot `0.1.0` 检查的分数和计划的束缚。与固定 0.7 事件系列有不同的版本连接。 |
| Generative Music 播放能力 | 候选人的入门证据 `0.1.0` 要检查固定文件的存档。未在候选人的证据阅读中显示固定个人资料的全部操作。 |
| Common、Musical Model、Notation、Interchange、Special Tracks | 固定 5.4 的依赖方案将与候选人的公开计划配置相匹配。阅读时的关系测试因系列而异。包括 Interchange 1.0 的候选人单个Score 符合 Source 的资源 ID 和 SHA-256 声明。在两SDK的源合适性考试中确认了参考创建、缺点、达吉斯特不一致。候选人Reader 将对 Special Tracks 的 Lyrics 、语音字符串参考、Musical Model 的时钟端点和Notation 的评分参考进行测试。时钟端点和Span Anker确认通过两SDK的隔离分配Validator接受和拒绝单个Score和OSTFP。明确指定和自动判断的诊断 JSON 与终止代码相匹配。 |
| Generation Exchange、Efficient Exchange、Implementation Profile、Lite | 跟踪固定标准、计划和各系列的实施证据在合适性记录中。候选人Core/OSTFP的Validator合格不能确定交换协议或Lite转换整体合适性。 |

[19 系列合适图书](../../../../registry/conformance-inventory.json) · [候选人计划和固定依赖](../spec/6.0/DRAFT_SCHEMA_BUNDLE.md)

Fixed Distributed Session 0.7 的独立历史验证,将输入可靠的准备文件和顺序的事件。兩個隔離分配SDK導出相同的狀態、Visit、改變,整個工作只接受了相同的重送一次。共通检查点的保存工作在两源考试中相匹配。候选人包内准备的文件和固定0.7 历史的验证和保存将由另一个 API 合同处理。

在本地SQLite分布测试中,TypeScript在Python中重新打开了关闭的DB,并将Python确定的事件重新阅读到TypeScript。主持人提供的参与者ID和手表安卡将SDK验证输入。參與者認證,時鐘同步期,通信傳送和產品獨特的障礙恢復需要個別適合考試。

Rust SDK 的 Asset 参考、Score 概述、Prepared Session 和 Package Evidence 的已完成阅读范围为符合性记录。 `rustReaderEvidence` 使用分类账检查来核实测试是否存在。 [SDK 功能目录](../../../../sdk/features/README.zh.md) 参见。

此表地图显示了通过的 OSTF 5.4 SDK 合同实施工作中的十七个概念入门点。它不是一个实施档案,也不是这些API执行的证据。方法名称是概念性的; Python、TypeScript 和后续链接可以使用语言公约,同时保持可观察的语法。

 [SDK 范围](../../../../sdk/SCOPE.json) 记录观察到Windows x64运行时间、核心和显明版本以及安装包检查所涵盖的有限操作。范围不列出本地模块符合要求。是的, [发展状态](../../../../STATUS.json) 记录工作超越这些审计案例。

<a id="1-seventeen-entry-points"></a>
## 1。七十个入口点

2026-11-28 地方验证进行了正式的 TypeScript 5.9.3 构建和 45 个内置输出测试,以及 36 Python 3.13.9 测试。當地安裝的npm和輪子都通過了Validator和Converter煙試,包括成功的PCM檢查案例和六個共享的CLI診斷案例。这些结果涵盖了所进行的行动,并记录在 `STATUS.json`.

两种 SDK 均可读取 Implementation Profile 1.0、匹配单项能力，并解析 Reproducibility 1.0 声明及观测。可核验资源字节、比较字节或 JSON 值，并在相容帧区间上计算有符号 16 位和紧凑 24 位 PCM WAVE 的最大绝对误差或均方根误差。报告的状态与测量值和测量域分别核对。可选检查涵盖依赖字节和关系、过程与环境引用、环境产物，以及外部方法或协议的字节。其余 PCM 解码器和运行时协商仍待开发。

Baseline Special Tracks 1.0 参考检查是由 SDK 编写的,与核心草案共享语音所有权检查,并将其转移到步骤 OSTFP 和单独的核心 CLI 验证。TypeScript 检查字体/语音/语音参考,与笔记和替代标题 ID 的冲突,未解决的性能笔记,以及在 OSTFP 周期旅行中准确的分数保存。C++ 候选人评分概述也拒绝了 Special Tracks ID 与选择的核心声明的碰撞。Ubuntu 和 macOS CI 46239525070 确认拒绝,当一个歌曲替代标题重新使用个人资料 ID。跟踪 CI 46239773895 也确认,在一个模糊的 Score 字段中,相同的 ID 不会改变任何 OS 的概述。CI 46240003804 确认,一个冲突的 Clip Choice 候选人 ID 被拒绝,而一个单独的 ID 允许在两个平台上阅读相同的概述。C++ 原住民候选人 CI 46240211757 也确认了在 Ubuntu 和 macOS 上的剪辑中拒绝双重笔记 ID。46240352954、46240419559和46240480301在两平台上进行验证的双重Clip ID,Clip-Track碰撞和Section-Track碰撞。C++ CI 46240620609 确认了在特殊轨道阅读路径中的两个平台上的语音跟踪 ID 碰撞的拒绝。CI 46240737614在两个平台上的特殊轨道的候选人中确认了未解决的明确语音性能笔记参考的拒绝。在 Ubuntu 和 macOS 上, CI 46241157184 确认了语音父母和匹配参考和一个积极的非档案分数; CI 46241230316 和 46241314997 确认了明确的语音所有权和语音笔记拒绝。Ubuntu 和 macOS 原始 CI 46241702278 验证了地板门端点和正常呼吸强度。Ubuntu 和 macOS CI 46241791277 确认拒绝未解决的语音性能声音,当字体块不存在时。Ubuntu 和 macOS CI 46241991617 已确认在最安全的 Clip 终端点接受,并拒绝一个点超越它。继承的 Core ID 名称空间的完整覆盖仍然开放。

步骤 5.4 OSTFP 验证器现在在 Interchange 检查后引用了有限的活跃代文档比较。它在现有包限制下比较了精确的音乐文件和解决的依赖。此覆盖范围适用于父母/snapshot 新鲜度,并让全代交换功能开放。

| 概念入口点 | 计划阶段 | 第一次有限实施 | 广告前所需的证据/行为 |
|---|---|---|---|
| `openProject` | M1 | 部分:核心 5.4.0 金属数据和原始比特;与数据描述器,Manifest 1.4.0 会员哈希和明确的本地资源链接相结合 ZIP32 和 ZIP64。明确的封闭形式,认可的补充身份和粘贴的Unicode 15ZIP路径碰撞检查被授权。资源声明、明确的强制性错误和可再生性资源依赖图被编写。所选的表达和 DSP 参考网站报告本地强制性状态。DSP参考报告还报告了对直接图形检查的同步长度和样品窗口金属数据问题。静态可携带设备选择、打字端口、即时循环、作者输出先祖和路径范围被限制的报告覆盖。生产插槽的所有权、效应/用途宽度以及所需的侧链输入被静态检查。宣布的生产路线图表报告未解决的链接和组合周期。保存音频区选项报告直接来源前提条件,并将候选人和不活跃的计算结果分开。原住民和保留的交付协会检查保留其独立可用性和选择性。Finite Audio Visits 已揭示了 Comp 选择、源与访问相关的 Tick 滑板、边界标记和理想适合和本地框架坐标以及本地宣言窗口耗尽。免费的直播音频启动支持呼叫者提供的选择输入和明确保存落后。生产自动化可在原始源点查询,并与保存的音频区域和设备选择进行本地播放预先检查,包括有限的输出/发送/侧链门,主可访问性和Solo/SoloSafe源选择。有限的终端访问查询将 Comp 选项、原始阶段和在地图上的 Tick 的生产状态与单独的 Core Track 可选性相结合。完整的负载计划、结合的临时播放状态和更广泛的语法阅读仍然开放。 | 保留原创,诊断不受支持的家庭组合和缺乏资源,防止呼叫器变冷状态;没有随机播放。 |
| `describeCapabilities` | M1 | 两家 SDK 都宣布了单独的 Lite 转换、源时钟表达样本、速度提议、序列获益/延迟发布和包装平等观察的有限报价。 | 比较所选择的报价的家庭、版本、行动和限制与实际输入。 |
| `selectOffer` | M1 → M4 | 选择一个宣布的匹配和报告审查的报价,准确的模块和家庭版本,固定Lite指南,宣布的限制和依赖可用性。 | 解决主机实际支持范围内的额外功能词汇和现场外部依赖。 |
| `makeInventory` | M4 和 Efficient Exchange 1.0.0 | 从固定 5.4 的所有项目和音乐扫描图创建目录和BoundInventory原创。除了父母的已知历史之外,投影也可在SDK上提供。 | 與所有成員相結束。在投影中保留属于Score、Production、Expression、DSP的资产。可能依赖其他角色和历史的扩展需要审查。 |
| `readBlobRange` | M4 和 Efficient Exchange 1.0.0 | 连接 TypeScript/Python 接收要求和主机允许的字节供应,并满足要求 `blobChunk` 要创造。 | 整個資產的識別、區域、回應長、區域間的哈希相匹配。存储权和存储权由主机管理。 |
| `readFragment` | M4 | 从一个粘贴的存储库中解释 JSON 选项。 | 精确选择的值和诚实的遗弃/依赖覆盖;碎片从来没有像完整的项目那样隐藏。 |
| `makeProposal` | M4 和 Efficient Exchange 1.0.0 | 从两个关闭的音乐扫描片创建可在接收者侧重新审查的提议原件。符合文件和资产的变更、许可和保护指标。 | 目录将分开交付,所需的资产将以完整的工作方式交付。发送方的分配处方未实施。 |
| `stageProposal` | M4 | 地点限制在主持人权威下。 | 重建完整的提议状态,区分等待/准备/拒绝,保留交易身份,留下活跃音乐不变。 |
| `queryTransaction` | M4 | 保留本地交易/收入商店。 | 单调状态,准确的提议身份,明确的终止/未知的结果;一个查询永远不会创造新的编辑。 |
| `commitProposal` | M4 | 原子力承诺一个完全实行的地方建议。 | 回收现有基础、范围和联系;适用一次,持久的结果;旧基础和双重/冲突的能力是明确的。 |
| `discardProposal` | M4 | 取消/释放未经命令的步行。 | 它不排除应用状态或删除共享的现场资产;按照协议进行承诺/分歧竞赛和未知结果。 |
| `expandLite` | M3 | 正確 Lite 1.0 採用 Core 5.4 地圖化。 | 规定的 ID、默认情况、点击转换、序列命令、部分/字符和错误;没有发明的笔记声音或语音时间。未来的 6.0 目标需要自己的定义地图。 |
| `collapseToLite` | M3 | 严格可代表的子组,以及明确的投影/损失模式。 | 方向和损失报告覆盖未支持的音乐/项目数据;保留原始附件不会使投影无损。 |
| `interpretExpression` | M4 之后 M2 | 一个明确确定的词汇/地图和其数字提案。 | 单位、集合、表演访问和平等优先事项冲突如规定的解决;没有隐藏的频道音乐重写或普遍的情感规模。 |
| `renderPortableDsp` | M6 或单独选择的后列 | 首先,使用原始/域名支持和明确的数字/时间合同开始。 | 现有支持的处理、输入/状态、延迟/排序和选择的传输器;阅读图表或返回存储的WAV不是传输实施。 |
| `submitGeneration` | M4 | 工作/候选人交换客户端为一个准确支持的协议/报价。 | 冷冻请求/能力/项目身份,状态和取消规则,候选人关闭和清晰的分离从主持人接受。客户端不是本地AI引擎。 |
| `recordObservation` | M2 记录处理; M4/M6 实际运行集成 | 保存/阅读记录,并提供接收真实观察数据的授权路径。 | 起源、物品、环境和实际结果是明确的。预期停留 `not-run`召唤者不能沉默地将它们描述为测量观察。 |

原始 SDK 合同不需要所有这些输入点在一个图书馆或所有同时。可以以文档的行为引入额外的异常助理,如储蓄/出口;他们不得改变本地合同或涉及不受支持的操作。

<a id="2-moduleaction-matrix"></a>
## 二。模块 / 行动矩阵

下面是开发优先地图,而不是支持能力报告。原住民行动保持独立: `read`, `preserve`, `write`, `edit`, `render`, `generate`, `convert`, `exchange`.

| 模块 | 第一個有用的發展目標 | 下一篇: 保持独立的后续工作 |
|---|---|---|
| `basic` | M1 限制检查和原始比特出口; M2 解散的歌曲参考验证开始。 | 完整的模块解释,准确支持的版本和更大的输入限制。 |
| `midi` | M2 明确的笔记/事件/时间解释和分散编辑。 | MIDI 进口/出口方向、性能实现和音频发动机选择。 |
| `notation` | 尽早保留未修改的数据和引用，按编辑需要解析。[MusicXML 参考宿主](../examples/sdk/musicxml-playback/README.md#tempo-import-ostfp-save)核对了独立 Core 和使用静态路由的 OSTFP 在保存竞争、精确撤销和重做，以及 SQLite 回执方面的一致性。[多区域保存示例](../examples/sdk/musicxml-playback/README.md#multiple-recordings-save)验证了仅保存 Manifest、替换 WAV 或移动区域后的重新审核。[离线 DAW 捕获检查](../examples/sdk/musicxml-playback/README.md#daw-tempo-capture)在 12 kHz 或 48 kHz 下验证五个 OSTFP 状态和十个推子前 WAV，检查 PCM 样本与 RIFF 结构。[诊断用测试数据和四语指南](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md#diagnostic-fixture)在 Ubuntu 的 develop 检查中覆盖 12 kHz 和 48 kHz，每个采样率生成一份报告。本地适配器运行时可使用 `--require-evidence` 要求保存轨迹及两项时序批准。 | 独立 DAW 捕获及音频输出、其他随时间变化的 Production 状态、MusicXML 自动转换、乐谱显示和排版实现。 |

[转换工人v1](../examples/sdk/conversion-host/README.md#wire) ^ Windows x64 独立的 C++20 客户端, DAWproject 1.0 注意两种方式和 SVP 100, VS 4, USTX 0.6▁导出. ▁主机和macOS arm64未验证.

[DAWproject Python 键 CLI 预览](../examples/sdk/dawproject-cli.md#en) 开发Python CLI, 1–8个轨道。 重开24个音符和速度,检查两个XML计划并拒绝▁stale批准. Windows x64,仅限本地车轮. ▁没有DAW的验证。

[Vocal 交换预览](../examples/sdk/vocal-cli.md#guide) Python CLI 预览, LibreSVIP 2.9.3. 重新检查了3个音轨和24个音符上的计时,发音和歌词,包括4个格式之间的直接交换. Python CLI 预览, Shift_JIS kana. VSQ 3道/24道音符,UST 1道/8道音符. ▁在独唱声中检查了6个格式之间的全部30个方向. 仅信任投入。 ▁没有调音或编辑器回放验证 。

[稳定 MusicXML 导入](../examples/sdk/musicxml-playback/stable-import.md) 包括打开Core的节奏,以及一个被映射到Core或被支持的OSTFP的有限度重复. Windows x64回放与13个SDK 1.1.27结果相匹配. 开发增加了10个回放节奏界限和输入错误的情况。 MXL和全注往返在合同之外。

[MusicXML 交换](../examples/sdk/musicxml-playback/roundtrip.md) ▁对未压缩的XML和单分数的MXL有稳定的开发配置. 密码 [稳定开发 Python CLI 出口合同](../examples/sdk/musicxml-playback/export.md) ▁在写作前检查候选人。 已安装的7个 CLI 输出值与预选的字节基准字节相匹配. 编剧和实验性独立阅读器覆盖1-8对齐的部分,每部分配有1名员工或2个钢琴节. ▁再导出在写入 Core 之前比较已恢复正常的▁XML 。 Windows x64的测试覆盖了音符门,跨工作人员的和弦和领带,皮克,仪表变化,小提琴和节奏. 笛子和钢琴的例子将每个季度的12个和4个分会合并. 由8个部分组成的测试覆盖了小块块,领带和米表的变化. [合唱团输入](../../../../examples/sdk/musicxml-playback/choir-input.musicxml) 练习两节,五个文本组件,三个相声,Unicode和一个半音符,在3/4的节拍上两个. ▁导出时拼写为"捆绑". 密码 [双点示例](../../../../examples/sdk/musicxml-playback/dotted-input.musicxml) ▁在八号门上留一通管弦和一通1680特克门 绑在半个点上 测试涵盖5个点值并拒绝不一致或有风格的点. 密码 [triad](../../../../examples/sdk/musicxml-playback/chord-input.musicxml) 保留中间的音标,横跨三段。 2和8并发的双点音符也相继来回. 拒绝9个投出或不平等释放. 密码 [实例](../../../../examples/sdk/musicxml-playback/rests-input.musicxml) 保持单独的第八休息,▁一个点点的四分之一休息 和两个半休息在一个静默的酒吧。 独立检查第二个声音 。 [外部转换请求](../examples/sdk/external-conversion.md#plan) 仅计划从设备或 LLM 工具。 语言扩展,电话,布局,一般重复,多资源MXL和主机回放仍然开放.

TypeScript、JavaScript 和 Python 的 Conversion API 可预览并生成候选，将未压缩 MusicXML 4.0 的起始速度导入现有的独立 Core 6.0.0。分发测试比较结果报告、候选的精确字节和省略位置。 [起始速度 API](../sdk/API_REFERENCE.md#import-an-opening-tempo-from-musicxml)

安装后的两个 SDK 会比较两种结果：严格拒绝省略所选 sound 元素中的播放力度，及允许省略踏板命令时的部分速度转换候选结果。 [转换操作指南](../examples/sdk/musicxml-playback/README.md#inspect-the-initial-tempo-before-importing)

TypeScript、JavaScript 和 Python 可通过显式小节映射，在独立 Core 或受限 OSTFP 中预览及暂存 MusicXML 有限反复。在静态路由和原生 PCM 录音用例中，隔离安装的 SDK 返回相同的预览和候选 ZIP 字节。 [反复导入 API](../sdk/API_REFERENCE.md#import-one-finite-repeat-into-ostfp)

MusicXML 反复读取器可从一组显式反复，以及可选的第一和第二结尾，推导有限的播放顺序。示例重放会将计算结果与 Core Visit 实际得到的音符播放位置进行核对。多组或嵌套反复、跳转、以及声部之间仅部分一致的情况仍待支持。 [反复播放顺序读取器](../examples/sdk/musicxml-playback/README.md#repeat-order-reader)

指定目标 PPQ 后，MusicXML 读取器还能构建精确到 tick 的 Core Visit 计划。参考实现测试了和弦和装饰音的光标行为、跨声部的 backup 与 forward、小节间 divisions 变化、各声部范围一致性以及拒绝小节长度为分数 tick。 [Core Visit 的源 tick 范围](../examples/sdk/musicxml-playback/README.md#repeat-order-core-visits)

独立 Core 参考工具使用显式的 Notation 小节 ID 和时间线段落 ID 生成获准的反复计划候选。它验证源范围和三个输入的摘要，保留乐曲文件中的其他字节，并用 Core Visit 读取器核对候选。 [预览并生成反复候选](../examples/sdk/musicxml-playback/README.md#repeat-order-core-stage)
| `vocal` | 保留核心文本、语音和特殊轨道参考。 | 合并的语音/语音编辑,外部歌曲引擎和实际复合。 |
| `audio` | 保存源字节和描述器,而无需解码或执行它们。 | 区域/编辑计划执行、地板操作、源隔离和明确可执行的域名。 |
| `production` | 保留频道、设备、路线、自动化和不活跃的替代品。 | Routing-aware 编辑、 Take/Comp 选择、实际处理器和播放。 |
| `generative` | M4 请求 / 候选人阅读 / 写作 / 交换客户端。 | 供应商执行、实际生成、结果评估和授权接待。 |
| `expression` | 保持准确的伴侣和词汇依赖。 | M4 有限的解释和接受的具体编辑。 |
| `portable-dsp` | 保留图表/资源和明确的选择。 | M6 实行执行原始/域,数字条件和保留的转换替代品。 |
| `reproducibility` | 保留索赔/观察区别和准确的证据身份。 | 记录实际跑步或比较只有当它们发生时。 |
| `lite` | M3扩展,随后独立连接崩溃。独立的 Score-only 投影已经被编写了。 | 其他本地目标版本仅在其地图定义后。 |
| `efficient-exchange` | M4 地方资源 / 投资 / 交易实施。 | 网络运输适配器、部署和真正的多方互动性。 |

保留一个不透明的伴侣不会建立种族主义 `read` 这个模块。编辑一个核心参考可能需要了解伴侣,即使界面只会改变一个笔记。当这种关系不受支持时,一个有限的SDK拒绝或缩短操作,而不是沉默地删除数据。

<a id="候補coreの曲名副題編集と54互換投影"></a>
### 候选人Core的曲名、副主题编辑和5.4兼容投影

| 入口 | TypeScript 和 Python 操作 | 符合條件 |
|---|---|---|
| 单人候选人OSTF | 替换曲名、添加、更换、删除副标题,并应对单核心的 5.4 投影。 | SDK 编辑需要原始 SHA-256 和工作长。转换器返回输入和输出标识符,拒绝对现有输出进行上写。投影需要固定 5.4 的响应范围和重新转移的完整一致性。 |
| 候选人OSTFP | 在包中更改Score的曲名,并添加、更换或删除副标题。更新依赖文件的束缚,并将相应的资产和文件投影到5.4。 | 每个操作依赖文件的条件,请参见API参考。保存Render、证据和准备会议有个别的条件。 |

在候选人合格考试中,固定可携带DSP例04的随机补充文件的Manifest宣言和完整工作,在候选人编辑后和投影到5.4之后,合并。在Windows上,两SDK的投影ZIP的SHA-256相匹配。返回测试也成功了Ubuntu 24.04和macOS 15的隔离分布CI 46255458309。避免未回应的随意补充到历史,从候选人完全恢复前ZIP的路径也确认了两台OS的隔离分配CI 46256197194。从目前状态的 5.4 输出中删除脱离文件,并返回历史 ID 的对比在 Windows 的 SDK 两者中确认。JSON 只添加改造,宣布旧 SHA-256 的输入,这两者都是 SDK。 `SDK.INVALID_MANIFEST` 我拒绝了。拒绝案例也通过了Ubuntu 24.04和macOS 15的隔离分布CI 46255726775。

使用固定可携带 DSP 例04 的分布式 CLI 考试将对同一候选人评分的曲名编辑和副标题添加、更换、删除的单一OSTF 和OSTFP 投影的 5.4 个评分进行完整比特比较。

<a id="3-capability-record-requirements"></a>
## 3、能力记录要求

在实施操作时,至少在实施文件中记录下列内容,并在作者情况下记录本地实施档案:

| 现场或事实 | 需要的治疗 |
|---|---|
| 实施身份/版本 | 命名现有代码发布/构建正在描述。初始版本、规格版本和SDK版本仍然分开。 |
| 正確的文件家庭 | 列出准确支持的版本,不 `latest`,一个野生卡,或一个假设的未来6.0家庭。 |
| 操作 | 只列出在该范围内实施的行动。 `read` 不包含 `edit`, `render` 或 `generate`. |
| 完整/限制范围 | 国家缺少的结构、转型方向、原始和域。助手类型或分裂骨骼不是完整的模块支持。 |
| 限制 | 在相关单位中宣布操作限制;返回限制错误,而不是失败的成功。 |
| 依赖关系 | 识别现有可用/不可用/未知的处理器、资产或许可,而无授权。 |
| 一致的报价 | 国家组合实际上支持在一起。消费者不应结合与不相关的报价。 |
| 证据基础 | 用途 `self-declared`, `authored-fixture` 或 `reported-observation` 根据实际基础。一个源文件单独不提供运行时间观测。 |

SDK 覆盖计划本身使用步骤,而不是规则 `claims`/`offers` 形状不要将这条路线图作为实施档案进行序列化。一个标准模块符合要求需要完整的相应的本地结构和语法。

<a id="4-testfixture-design-for-later-work"></a>
## 4、测试/固定设计后工作

案例应该区分行为,实施可能会否则混淆:

1. 原始比特与 JSON 值以不同的白空间/命令重新编辑。
2. 保留原始档案,而不是新 ZIP 包含同等会员付费。
3. 一个可变的呼叫器泡沫,而不是一个不可变的项目/请求手册。
4. 一个理解的字段,而不是一个模糊的保存的延伸。
5. 一个完整的项目与缺乏保护或需要依赖的碎片相比。
6. 一个一致的报价与不一致的能力的联盟相比。
7. 现有基础与旧基础在表达或DSP后改变。
8. 接收的候选人对接收到主办项目的候选人。
9. 一个预期的观察/预期的观察,而不是真正的获取结果。
10. 混合波形状与笔记标签相反,独立编辑的源组件。

使用准确的作者 5.4 字符作为源材料,但不要将其预期的结果作为新测量的通道进口。在随后授权的检查,记录语言/运行时间,代码审查,固定身份,命令和结果。在不验证指示下,保留相同的案例并标记执行 `not-run` 没有阻止授权实施。

<a id="5-sources-and-version-boundary"></a>
## 5、来源和版本边界

- [通过的SDK合同,第2至10节](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/SDK_CONTRACT.md)
- [采用实施资料,第3至10节](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/IMPLEMENTATION_PROFILES.md)
- [现行发展计划](DEVELOPMENT_PLAN.ja.md)

兩個 SDK 都會實施未確認的預測和更換已有的獨立核心 5.4.0 子標值,分享比特準備路徑。标题插入和明确删除有未经记录的预览和写作为单独的核心和相同的有限的OSTFP范围。兩個 SDK 也實施了未經登記的 OSTFP 子標預覽和替代,為同一結束的伴侶設定,如標題作者,並且獨立的標題替代,以原始 SHA-256 和比特長度。此操作保留所有源字符在标题值标志之外,并返回一个单独的字符字符。预览共享替代路径,并报告原始和结果的身份,预先和提议的标题,以及更改的指标。包标题预测的存储影响的分数和生产排泄物和显明文件描述,并分享作家成员准备预测目标排泄物,当审查是不必要的。兩個 SDK 也分享存储的 ZIP32 尺寸和出發限制檢查,在預覽和寫作之間。包装和历史文件需要在包装编辑之前进行审查。兩個 SDK 都會實施未經註冊的最小 OSTFP 標題替代,更新在 Manifest 的 Score 消化器,並發出存储的 ZIP32 排放器。资产意识变量保留原始本地资产成员比特和强制性描述。兩個 SDK 都實施了目前的 Production 0.7、Expression 1.0 和 Portable DSP 1.0 同行的未經登記的標題連結。他们更新支持的分数点,任何声明表达或DSP生产点,以及受影响的 Manifest 消化器。Opaque 扩展、表达报告、 DSP 显示替代品和 Production Audio Model 数据仅可进行审查。

参考内容随后可用 `python tools/bootstrap_baseline.py`是的所有未来的 6.0 更改都必须跟踪到一个实际的草案决策和支持的版本强制性。这个计划的存在并不定义一个新的电线格式。

兩個 SDK 實施未確認的固定跟踪事件檢查,並提供實質化 Core MIDI Comp 選項。现行单组会员选项是实施和未经批准的。兩個 SDK 都報告未經登記的外部 MIDI 入口警告,在持續源運行之前,可獲得授權的 CC、Program Change 和 Pitch Bend,並保留了論理的 Bus 搜尋和有限的渠道解析度。Entry-Tick 命令密钥诊断涵盖未针对的控制变更、程序变更和 Pitch Bend 以及连接和未解决路线报告。两个 SDK 显示每个支持的输入参数的最终明确写的值在一个解决的逻辑路线上,并将关闭的终端密钥留下未解决。两国SDK报告未登记的入口银行选择和计划变更协会。完整的设备状态仍然被排除。兩個 SDK 都會實施未經檢查的 Core MIDI Comp 地圖分區和源引用檢查,以便固定軌道。SDKs 检查 Core Take Group 部分 anchor 交叉和集体本地 acyclic 父母 接收参考。固定跟踪事件通行检查保存了核心访问选项参考,包括在所需计划或访问之外的过渡。生产音频访问检查共享相同的存储过剩对和源间隔检查,并验证集体本地音频计算ID。核心 MIDI 和 生产 音频访问检查 分享 部分 anchor 和 parent 接收验证。两台SDK检查生产音频计算覆盖、区域参考和物质化输出存在。两台 SDK 都检查了 Audio Comp 过渡组合、作者候选人 Tick 覆盖、窗口覆盖和输出模式兼容性。对于输出区域,两SDK检查每个输出超越符合已宣布的线性过渡和其保存的Fade-out和Fade-in时间。SDK 检查候选人和输出板的总和框窗对声明的音频源代数据,包括显示的输出。两家SDK的报告限制了过渡自由地区模式输出,单个候选人任务。种植报告区分存储的利润和折叠包平等,揭示准确的合理框架终点,并确定区域领域无法代表的部分折叠。两个SDK检查在一个音频接收中超越候选人,在一个生产渠道上超越音频接收集团,而未管理的区域则跨越一个团体范围。SDK 两者均在 Core MIDI 和 Production Audio Visit 检查中验证保存的直播政策和选择历史序列,而 Audio Live Resolution 则共享相同的验证。Core Visit 检查检查了组身份、所有者跟踪 ID 和存储了活跃选项,即使在固定重演之外。音频播放存储报告不合格的 Take Group 频道所有者,并保留缺乏活跃诊断。兩個 SDK 都展示了集團和 Comp ID 的連結 Core Take Group Validator,擁有 Track,儲存了活躍的選項,並儲存了最終的 Visit 超過。Core and Production Validators 分享最终访问和源范围检查。单独的核心验证器报告Clip Choice选择,候选人参考,承担所有权冲突和有限依赖诊断。单独的验证器解决了所有粘贴 Core 5.4 ref 类型的当前依赖。非当前依赖性保留,而不需要现场参考解析。固定访问检查使用相同的依赖性检查和报告影响固定轨道与未支持的,当共享Clip Choice依赖性未解决时。该包验证报告保存了 Production Audio 选项问题与会员路径和 JSON 指标,包括保存了 Audio Visit 超级参考和源选项诊断。核心和包验证器将指标添加到存储的直播政策、历史、部分 anchor 和父母接诊。两位证书员还报告了团体和候选人间隔冲突,缺席或出境的候选人,以及未经管理的内容,跨越一个团体。两位验证员还报告计算地图漏洞、过渡、分组间隔以及无效的来源或沉默参考。他们检查物质化产量存在和本地所有权,管理会员重复使用,保存旗帜,并超越MIDI产量剪辑。核心验证器检查笔记链接端点和双重对,独立输出笔记 ID,并适当的输出门,反对明确的计算沉默。该包 Validator 共享 Audio Comp 过渡窗口、材料化过渡窗口和 Fade 检查与 Audio Visit 检查。管理区域的分裂和源窗诊断指向个区域或声明资产领域。包作物诊断指向相应的产量区域,并包含有限的比较证据。目前的解码源覆盖和过渡收获相关性仍在等待。他们还检查每个带或 Comp 内部的 Clip 过渡,在固定轨道上过渡组和未经管理的 Clips 跨越组序列。他们还检查了核心MIDI Comp笔记链接,并启用了非零概率门,反对明确的沉默。完整的 Comp 输出通信和外部 MIDI 状态恢复仍然被放弃。

M3 開始於兩個 SDK 的無限 Lite 1.0.0 論理價值擴展。它发行Core 5.4.0的时间线,和谐,旋律和无时的字母根据规则。兩個 SDK 也解密有限的 UTF-8 输入,保留原始文件,拒絕複製鍵,並拒絕在有效的時刻網上數字旋轉。Opt-in 序列化返回有限的核心字节和源/输出身份。严格独立的逻辑价值崩溃正在实施和不受影响。严格的单个字节转换返回保存的源字节,有限的输出和两个身份。兩個 SDK 都展示了根據代碼和源 JSON 顯示器的結合結構發現。严格的崩溃现在接受一个有限的 Score-only OSTFP 与一个明确确定的 Wrapper-only 项目 ID 和 redundant 标题。成功的严格的比特转换可以发出与实际物品相关的实施报告。有限的拒绝报告和明确授权的歌曲数据投影是授权和未经批准的。对总体投影的全面损失分析仍在继续。

严格的比特合并结构拒绝可以携带一个被拒绝实施报告,仅涵盖发现的发现。破坏和限制失败,以及一个完整的损失存储仍在这个道路之外。

OSTFP的严格崩溃现在将Manifest和Score结构拒绝的发现结合在一个单一的有限报告中,每个问题都归咎于其来源文件。候选人验证故障可能会导致在得分根上出现严重拒绝。准确的源地准备诊断和损失转换仍在等待。

严格的候选人建设现在指向测量,速度,节点时间,板位置/标签和笔记时间/点/速度的源字段。其他早期失败仍然可以指向父母或根。允许损失的预测仅限于下面明确列出的甲状数据。

兩個 SDK 都實施了未確認的允許-損失計劃,以便明確命名獨立的歌曲字幕和描述線以及歌曲水平語言序列。它记录了每一个被删除的字段,并要求其余文件的准确重新扩展。总体音乐和OSTFP损失项目仍在等待。

小比特扩张和崩溃共享圆轮十级警卫,包括节奏。序列化现在在两条连接中发行 UTF-8 Unicode,并适用于加密输出的比特限制。数学的分数仍然可以有所不同。这些纠正是不可否认的。

共享 Lite 开发 vectors 覆盖了准确的曝光和合理的时间表,数字旋转拒绝,离线时间表,复制解码密钥, Unicode 输出,以及在发行 UTF-8 位长度和一个位低于它的限制。既存的 SDK 测试输入点都使用它们。作者所期望尚未实现。

Python CLI 展示了本地单独的 Lite 扩展和严格的核心崩溃,可选的实施报告文件以及配置的输入/输出/事件限制。TypeScript SDK 仍然作为图书馆。CLI 是作者和未经编辑的。

共享的严格相匹配的开发引导器记录了Lite频道输出、完成报告中的实际来源和输出身份、源仅拒绝的报告以及64查找证据的记录。粘着的Lite配置区分扩展到崩溃。这些 vectors 不执行,并覆盖单独的核心;包装包装和授权的错误仍然需要共享 vectors。

共享开发案例现在涵盖最小 OSTFP 档案身份,结合 Manifest 和 Score 发现,以及明确的 meta 数据错误与拒绝,当未透露的错误需要时。TypeScript 覆盖 SDK 存储的 ZIP32 输出和 Python 作者与标准图书馆 ZIP 作者输入。执行仍在等待。

M4 已未经验证的 Efficient Exchange 1.0.0 存储库,在 SDK 中进行查询。它验证了请求包装和付费负载,保留原始比特,并且不满足请求。Standalone BoundInventory 强制性和声明会员覆盖检查是授权和未注册的。可选的本地会员比特对已宣布的身份进行检查,与单独的显示视图比较。强制性终点和关键独特性在马尼菲斯特级别上进行检查。SDK 现在正在检查本地身份验证文件中的资源侧声明,并报告每项约束证据。全本地依赖验证和交易交易仍在等待。

當地 M3 檢查,當允許時,請獨立檢查 Lite 擴展和嚴格崩潰與共享的固定,然後檢查成功/拒絕的報告身份和 Python CLI 以保留现有檔案。作者 vectors 不设定方向范围的兼容性。

目前,Efficient Exchange 存储回复包已在两台 SDK 中进行检查。共享作者 vectors 覆盖包装和解码比特,本地可用性和强制性证据,以及错误阅读值的拒绝。执行仍在等待。

兩個 SDK 都有一個未經確認的 Efficient Exchange 泡沫要求和反應檢查,以便明確的比特範圍。一个单一的全范围的<unk>子也检查了整个消化。集合组合检查过度一致性,完整覆盖和最终全块消化。持久的转移状态和有限范围服务正在等待。

有效的交换本地范围响应编写是实施和未经审查。共享的作者 Blob  vectors 捕获 out-of-order overlap,冲突的 overlap,漏洞,空白的 blobs 和全身失败。这些 vector 与 SDK 测试输入点的集成仍在等待。

共享 blob 集合设置现在提供 SDK 测试输入点。兩個 SDK 也檢查了有限的 FragmentRequest 合成,包括正確的路徑和平面指標合成以及可選的共同單位引用。决策和依赖性覆盖仍在等待。这些路径是无限的。

當地碎片負載建設現在支持清晰的指標到身份檢查的分數和伴侶文件。节点 24.19.0 进行了 13 个源运行时间测试,包括选择、忽视、不完整的依赖覆盖和付费负载限制。类型检查、编制包装验证和Python执行等待。

碎片响应包装检查和有限的核心跟踪/部分 ID 验证在两条连接中都是经授权的。Node 24.19.0 源时间测试通过了 13 个案例,其中包括有效的回复和重复输入拒绝。接收者可以将返回值与准确的本地文件和每输入证据报告进行比较。本地生成列出支持的核心资源选择器的直接相关资产依赖性。过渡依赖的关闭仍然是无限的。

兩個 SDK 實施獨立的 Efficient Exchange BlobRecipe 重建,從明確不可改變的本地入口。TypeScript 源执行包括成功的重建和缺失、错误或过量输入。强制性提议包和比特强制性检查正在实施中,包括截图身份和结果的食谱输出会员资格在供应时。文件和资产描述形式、指标合成和变成会员会计进行检查。交付的准确文件对值级指标点进行检查,并对申报变更进行检查。原住民的强迫性和步行仍在等待。

當地提案資源預算現在通過現有的 OSTFP 閱讀器檢查了兩個完整的本地成員集,包括宣告資源連結和正確的 Manifest 平等。报告失踪身份证或当地检查已通过。托管准备状态,持久记录保留,食谱驱动的步行和原子承诺仍在等待。

當地提议預告片現在重建了從呼叫者提供的完整副本來源和字母的錯過結果。该报告缺乏复制身份证,并实施综合重建比特预算。主持人接受、持久保留和原子应用仍在等待。

Efficient Exchange 既存在 SDK 中的内存每电话/服务交易商店。它支持无能保留、局部预光更新、明确主机接收和终端记录保留。Wire statusRequest/discard parsing 和 ProposalStatus serialization 正在实施。状态接收现在证实了单调的更新和冲突的传输。实施了 Namespace-bound 检查点出口和验证恢复。由主持人管理的可持续写作、旋转保护和原子应用仍在等待。

兩個 SDK 都有一個記憶體效應交換参考承諾主持人與本地音樂 - 拍攝新鮮度,明確的同步主持批准,終端應用狀態和無能的接收。有限的承诺请求和相关的承诺结果检查和序列化正在实施。联合检查点出口/恢复和明确未知的接收回收正在实施。SQLite 适配器提供条件的原子检查点替换和不确定的认可和解。托管集成必须从可靠的检查点发布,并保护其存储;完整的可持续应用集成仍在等待。

<a id="generation-exchange-11-の成果物照合"></a>
### Generation Exchange 1.1 的成果

兩個 SDK 都會測試固定 5.4.0 要求和候選 ProjectArtifact 描述與完整的 ZIP 一致性,並將其交付到已有的 OSTFP 閱讀。可以单独执行会员的职位约定。Node 的固定例子。Python 运行, 全部提交, 候选文件和依赖关系的完整性, 工作转移, 招聘未确认或未实施。

对于固定 5.4.0 Submit,在两个SDK中实施了Base64、比特识别器、内线值和选定的会员的合并。在 Node 中确认了固定例子。存储护照的自动选择,要求的整体意义验证,与候选人保持联系。

固定 5.4.0 的候选人通知要求、工作合并、结果合作伙伴和标准、出口的直接资源解决方案都实施了SDK。转移依赖、状态迁移、招聘仍在继续。

对于固定 5.4.0 候选人的 OSTFP 内包,请在 SDK 中的 Score 和 Production 的 ID 和已知的直接参考。固定例12的标准和输出组在Node中进行验证。出力选择、音乐状态的同一性和依赖关系的整体检查仍然存在。

兩個 SDK 固定 5.4.0 的候選出力要求 ID 相匹配,解決出力背景的 JSON Pointer。实体、时间范围、覆盖和音乐状态的相同性仍在应对。

在SDK中比较活跃背景和候选ZIP的主要音乐文档和直接连接的相同性。Submit 的同等测试,整个推力依赖和输出覆盖仍然存在。

在SDK中,Submit的伴侣的存储要求,选择能力和报价,标准背景解决方案添加。完全的能力合适性和流动依赖仍然存在。

在完整的覆盖声明中,将整个项目或完全一致的纯粹JSON Pointer集合与SDK相结合。EntityRef、时间范围、部分集合和包含合并不符合。

候选人选择的所有者没有Core Track 部分参考解决在两个SDK。额外的实体类型、持有者参考、时间范围留下。

对候选人的源点和订购Finite的性能点进行积极的区域,并通过SDK进行测试。反号框、点、真实的声音不响应。

源框中,通过两个SDK连接的全数PCM WAV的框架界限进行检查。压缩音源及其他形式、点处理仍存在。

標準文脈的 insert/continue 寫入對象的 source/performance tick 點與 SDK 相結合。框点和应用时编辑范围的验证仍然存在。

候选人Core和Production EntityRef的反应表被添加到SDK。模型、Notation、Audio 的参考类型和覆盖性运行确认将留下。

候选人选择的Model、Notation、Audio的EntityRef 兼容表被添加到两SDK。行程依赖的检查和全面执行确认仍在继续。

在 SDK 中,插入和继续的完整数量的PCM WAV框点相匹配。其他音频格式、应用时编辑范围验证、EntityRef 的流程依赖仍存在。

要求的条件输入、重复性指定和候选人的输出、评估和编辑能力的明确资源将与SDK相匹配。其余的直接参考和流程依赖等持续条件正在处理中。

限制、连续状态和选择引擎的明确资源将与两SDK相结合。模型、笔记和音频的流动依赖仍然存在。

从 Audio Model 的选择路线跟踪主要直接领域的推移依赖测试添加到两个SDK。接入字段、操作、模型和笔记的过渡仍然存在。

Audio Model 的 Edit Plan 操作和主要输入参照的旋转依赖都与 SDK 相匹配。通过模型和笔记,其余的Audio的证据测试正在进行中。

模型和Notation的主要参见在SDK中进行转换。其余的插件参照和音频过渡未完成。

在两SDK中添加了Notation的内置安卡、工具、和谐、性能计划参考。音频交叉正在处理中。

Audio Object 的模型参考和 Model 和 Notation 作为起点的后续依赖都与 SDK 相匹配。从 Score 到 Audio 的路径和直播证据仍然存在。

Audio Model 的 Asset 设置、Render 输入、Score 插件将与 SDK 相结合。如果固定 5.4 保存的 Render 的重新发布条件未确定,则 Windows 确保 SDK 和 Converter 都可以以完整的字符串提取受审查的 Production 文档。提取符合上限,转换器保护现有输出点。全位提取和上写拒绝也通过了Ubuntu MacOS的隔离分布CI 46258573400。如果您指定相同的ZIP评论对外的Score,则在Windows中确认了没有输出而拒绝的额外对比。保存 Render 重新发布,如果未知的 Production 扩展留下,转移计划将保留。此对比通过了Ubuntu MacOS的隔离分布CI 46258978642。保留时的记录将返回计划相同的JSON诊断,如果输出不存在,则不会创建新的,如果已经存在,则将保持内容的Windows的两个转换器。

在 Windows 中,OSTFP 和 STFT 窗口和资产 ID 的插入,以及准备编辑计划和未解决的 ID 的插入。 `SDK.INVALID_MANIFEST` 我在SDK中确认了这两件事。反对异常宣言也成功了Ubuntu MacOS的隔离分布CI 46257331232。在Windows上,正常的候选人OSTFP在两个SDK上下载,并确保原始ZIP和清晰连接的面具资产完全兼容。对资产窗口的明确连接和指数长度的测试通过了Ubuntu macOS的隔离分布CI 46258004416。保存Render的窗口输入缺陷、拒绝SHA-256不一致的后续对抗已在Windows的SDK中确认。在 CI 46267371324 的 Ubuntu 和 MacOS 隔离分布中,Audio Model 的 CLI 自动识别了 5.4 和 6.0 候选人,并拒绝了 Manifest 草案。通过短 STFT 窗口的诊断和 Render 的检查保留也通过隔离npm 轮子确认。个人资料交叉依赖关系和音频处理后重组的实质性测量仍然存在。

在原始试验的阅读路径中,分析区、假设选择、估计对象、无操作的准备计划和预频代替雷德的参考都以SDK进行测试。TypeScript 确认了分析、计划的接受和旧的ScorePin的拒绝。完整的Render接收和在Python中的操作未被验证。

随后的TypeScript验证确认了与WAV和Production区的存储Render接收,输出比特恢复,输入和设置的pin缺乏和旧设置SHA-256拒绝。设置资产的束缚。 `dataInputs` 测试已经在SDK上实施,Python 还没有运行。

分析进程测试了资产、框架坐标、行尺寸和保存Render的输入点。通过 TypeScript 查看路径。Python 和音频信号的转换结果未被验证。

对非破坏编辑计划的gain、pitch-shift、formant-shift、reverse、time-warp、replace 进行两项 SDK 的评论。通过TypeScript查看 gain・time-warp·replace的阅读路径。Python、处理结果和播放未被验证。

与曲线和STFT面具相匹配的编辑操作的单位、坐标和资产连接都用SDK进行测试。通过 TypeScript 查看了 picch-curve 和 spectral-mask 的阅读路径。Python 和处理结果未被验证。

音源分解的组合波形、选择频道行、残差、重组证据和非线形处理资产的连接,都用SDK进行检查。通过 TypeScript 查看阅读路径。Python 和 PCM 的重新配置未被验证。

发动机操作、能力要求、处理器的自我声明、设置和参数资产的pin 都用SDK进行检查。通过 TypeScript 查看阅读路径。Python、发动机运行和替代播放未被验证。

opaque asset、未解决计划和替代Render的存储选项将通过SDK进行检查。TypeScript 确认保存原始字节,拒绝同时选择,并保留已转换未解决的 Render。Python、Visit 和其他播放和delta 未被验证。

德拉的原、出力区一对一应、宣言格里德和保存选项,两SDK进行检查。通过TypeScript确认了指定的常规位置和Visit位置的delta测试。Python 和 Visit 的 Comp 交换等全域和信号添加未验证。

添加了没有保存Render的Audio Model的自动转换到两个SDK。TypeScript 确认了分解和资产转移,保留旧OSTFP 的完整字节,Visit 的Comp 转换的替代竞争拒绝。Python 和保存 Render 的新Score 重新发布未被验证。

明确指定保存Render的重新发布添加到两SDK。通过 TypeScript 确认了新的 ID、Score pin、参考历史和资产的保留。Python 和所引入的历史参考的独立认证未被验证。

随后的两个SDK,可以将呼叫方指定的上限历史、过渡时的Score、Production、资产束缚相匹配。通过 TypeScript 确认了对合并成功和拒绝修改。Python 和语言之间的联系尚未验证。

保存 Render 转换 将 Validator 添加到 SDK 两者。通过 TypeScript 确认了历史、Production、Manifest asset 连接的诊断位置。Python 尚未运行。

原始音频模型的阅读测试可从两个SDK的Validator中获取。返回资产、范围和保存Render的第一个错误的Production路径和JSON Pointer。通过 TypeScript 确认诊断位置。Python 尚未运行。

在随后的实施中,两SDK的Validator将总结并报告独立的proxy、分解和编辑操作的诊断。无法验证依赖的存储Render将被从测试对象中删除。TypeScript 已确认了多种诊断和Warpe anchor位置。Python 尚未运行。

两SDK的试验Validator以ID单元跟踪无效的来源、分析、对象、代表和计划,并继续独立保存Render的测试。在 TypeScript 中,我确认了多个分支和正常阅读。Python 尚未运行。

保留Render的ID、文件通道JSON Pointer和第一次影响的诊断都包括在SDK的Validator结果中。通过 TypeScript 确认了来自故源缺、循环、无效源、Object・Representation 的传输。Python 尚未运行。

Audio Model Object 的模型相关和父母/替代系谱用 SDK 进行测试。TypeScript 确认操作的所有权计划,混合循环,缺失的祖先,从 5.4 保持转移。Python 尚未运行。

分析和编辑计划的替代序列也通过SDK进行检查。TypeScript 确认了循环、前任缺陷、保留Render 的原因位置、正常序列的保留转移。Python 尚未运行。

存储无Render的Audio Model 可用 SDK 编辑OSTFP 的Score 标题和副标题。通过 TypeScript 查看参考更新、资产和历史保存、保存Render 的 Manifest 标题编辑。Python 尚未运行。

以清晰的指定保存Render的重新发布和编辑之前进行试用OSTFP的历史保存,并添加了在两个SDK中打开历史的API。通过 TypeScript 验证了新旧的 Score Pin 和 比特保存。Python 與重新發行證據的獨立結合並未實現。

随后的两个SDK可以单独和一致结合与Score meta数据编辑相伴的Render重新发布证据。通过 TypeScript 确认了段落的合并和变化的诊断。Python 和多个阶段的自动连接尚未实现。

多阶段的Render证据,与段数和累积比特数量的最高限度相匹配的API添加到两SDK。TypeScript 确认了两次编辑和 5.4 转变链、每个上限和路途变化诊断。Python 尚未运行。

在 SDK 中,从Score侧返回Audio的模型参考。依赖的测试结果和必需的输出与Validator诊断的连接是下一个工作。

兩個SDK合併的候選人必須出力、依賴、資產及背景診斷。状态通行、取消、招聘仍在继续。

在SDK中,Submission和即时Job State的联系和转移相结合。与候选人通知相匹配、过去历史、填写和取消留下。

在SDK中保持Job State和候选人公开。存储过去顺序、填写和取消的回复记录将留下。

SDK 和 Status Request 和 Job State 都将符合近期同一阶段的进展。取消和过去的历史将留下。

在SDK中,取消批准、终止、拒绝的答案相匹配。与过去的Snapshot的竞争跟踪仍在继续。

将保留的Generation Exchange历史和候选人公开信息添加到SDK。能力交谈,诊断信息,客户集成仍然存在。

在 SDK 中,满足Generation Exchange的能力查询、答案和提供的基本条件。必需功能的覆盖检查和诊断客户集成仍然存在。

在 SDK 中,将Generation Exchange 的诊断通知和历史记录集成到本地。提供的必需功能检查和客户存储协调正在进行中。

选择Offer的条件输入、输出、编辑和限制声明将与SDK相匹配。资产声明的封闭、语言、长度和个性化功能的评估将留下。

在 SDK 中,将广告设置、环境资产和冻结Submit的声明和链接结合起来。语言、时间限、功能不同兼容性正在响应中。

两SDK处理提供的语言、一定速度和整数上限时间合并、自定义限制的证据不足。可变的节奏等时间相匹配。

将报价的可变速度区域与SDK相匹配。有限Visit和框架的上限仍然存在。

在 SDK 和 Limited Visit 和 PCM WAV 连接的单个范围与 优惠上限相匹配。接入诊断合适表和共同验证例子是下一个项目。

固定例子10-13的Discovery、Submit、候选人、历史、诊断和取消竞赛中,两SDK的回归测试被添加。Node 的源源已验证。Python 运行,TypeScript 正式构建,提供者永久性仍然存在。

在SDK中实现了供应方的本地Submit等性。永久化工作状态、候选人公开、失效和状态损失仍存在。

在两SDK中处理提供方方平等性记录的检查点和失效、状态损失标志。乔布斯纳普肖特和候选人工作的核共存仍然存在。

提供方的台帳、Snapshot、候選ZIP的共同保存添加到兩個SDK。在 Node 中重新启动 SQLite。与前版的移行限制和Python运行仍然存在。

共同检查点的前版与转移测试添加到两SDK。原子更新与提交和公开响应的提供方合作仍在继续。

Generation Exchange 1.1 提供商已经实施了 Submit 的确认保存和重新发送答案。候选人、Job State的共同发布、供应商的Status Request、Cancel处理、实际转移与相互操作、TypeScript型测试和Python运行等。

提供方候选人通知和结果ZIP和Job State的共同公开添加到两SDK。提供方的状态照明、取消和实际运输将留下。

双方SDK提供商可接受状态照和永久取消接收。工人的明显状态转移、实际运输、相互运营仍在继续。

提供方工的开始、进展和终结委托加入了两SDK。Node 的 SQLite 运行已验证。Python 型测试和实际转移的相互操作仍然存在。

Generation Exchange 的操作 `spec/6.0/CONFORMANCE_AND_VERSIONING.md` 参见。Status Reply 记录回复 ID 错过时的束缚强度。M5的转移前测试是下一个项目。

M5的OSTFP转移前测试被添加到两SDK。已在Node中确认现有固定 5.4.0 包和创建的旧版本声明。单一的核心和正式的转移仍然存在。

两SDK的过渡前测试扩展到单一核心,并添加了旧版本的Core、OSTFP和依赖缺陷的回归例子。原始转型形式正在制定中。

M5的原生转型合同草案和历史部分计划。试用识别器的列表 `registry/native-migration-draft-1.json` 为参考。两个 SDK 均可转换无素材声明的独立 Core 以及包含受支持 Production、Expression 和 DSP 文档的包。保留 DSP 示例文档与已保存音频的绑定，也保留 Expression 示例中未引用证据素材的报告。其他渲染的证据、扩展与实现报告、其他配套文档及 Python 运行验证仍待处理。

SDK 将 5.4 包在历史上开放到独立的顶端,并获得Generative Music 和 Reproducibility 宣言。处理外部连接的创建和合并,以及与Manifest的射影连接的生成背景和未确定的重复性声明的包装内存。旧证据的活跃转移、候选和观察包内存储未实施。

尝试Manifest或Score的名称更改应对新ID的明确性产生和重复性文件的重新发布。Score 编辑将对目标范围的 Production、Expression、DSP 重新连接。返回旧 ZIP 和旧文件,并保留对外成员的完整工作。编辑Score的合作伙伴,包括活跃的会议和证据,需要另一个合同。

當地實驗計劃 `tools/build_native_draft_schemas.mjs` 以便组成。继承结构与SDK操作范围的差异 `spec/6.0/DRAFT_SCHEMA_BUNDLE.md` 我记录了。SDK 的下载不包含外部 Schema 验证器。

固定案例03至05的转移输出与生成方案相匹配的独立脚本添加。在目前的环境中,Ajv无法获得,Draft 2020-12的全面验证尚未进行。文件版本和有限的个人资料条款在Node.js上相匹配。

两SDK验证的外部背景的试用生成要求创建和验证。结果文件的标识符和简单的笔记差异,Manifest的变化,伴侣pin的重新计算,检查剩余成员的身份。考验的候选人在当地条件店招募,通过招聘ID进行重新发送。报告列车的有效性重新验证,Python的运行确认未实施或未验证。

`examples/sdk/draft-adoption.md` 这里有语言接收回报样本。在 Node.js 中创建和重新发送。通过 Python 打开相同 SQLite 的相互操作验证未进行。

在 SDK 中,您将创建、验证和存储分布式会议的准备截图。检查有限计划的所有Visit的ID和源范围、开始位置和计划顺序的交换、同一时钟和UTC时间顺序、认证ID的开始和停止。对候选人重新绑定,将每个Visit区的所有区域进行比较。访问开始位置和保持播放长度的后续区域之间的移动仅拒绝,在CI 46247998990的Ubuntu macOS候选职位确认了两SDK。认证本身,网络转让,时钟同步,事件包内存储未实现。

OSTFP 5.4 音频模型验证器适用于两台 SDK。TypeScript 源套件练习 Render pins 和 Scoped 诊断。Python 运行时间验证、全Visit Fallback 验证和音响验证仍在等待。

两家SDK实施最终草案 Visit Audio 模型对部分和参与区域边界进行选择检查。參與地區的步驟滑點在選項檢查中得到支持。音频验证和Python运行时间验证仍在等待。

兩個 SDK 報告保存了 Visit 選擇與 Render 和 Edit Plan 身份、源 Tick 和半開的 Visit 間隔的衝突。TypeScript 还执行未解决的计划,由 Visit override 选择。验证范围已保存选择。

Standalone 项目核心到基线 5.4 投影在两个 SDK 中实施,以便通过前进迁移可重复输入。双方都实施了对生产、表达、可携带DSP和经授权DSP补充的相关现状草案。可选存储的音频模型雷达可以用基线插槽重新发行。独立选择的Render投影验证使用准确的ZIP草案,并比较结果的基层成员身份。Batch 诊断共享一个单一的重演为提供的 ZIP 草案。草案会议和证据投标和完整的个人资料一致性仍然不完整。

共享草案计划检查,在可选、必要、未知和错误的补充声明上进行两项实习。已知的可选例子在移民和投影中保持比特相同。其余的三个案例保留了原始来源,并返回路径的移民阻塞器。

兩個 SDK 在每個語言內使用一個常規檢查,為計劃會議準備、固定 0.7 個事件位置和 Generation Exchange Performance Tick 順序。此覆盖问题已订购终端访问通道和范围解决方案。源条款和剩余的时钟转换工作在 D6-104 地图中进行 `spec/6.0/DECISIONS.md`.

十进制时长 API 支持 OSTF 5.4.0、6.0.0-draft.1 以及候选 6.0.0 中的一次有限 Visit，也支持在显式给出时间线时长的候选 Score 中按 Source Tick 选区。两者均使用 Score 和 Offer 的原始字节。Source Tick 与反向 Visit 的示例覆盖不同时钟、精确相等、较小十进制数舍入到相同 binary64 值、速度变化及 128 个区间的边界。不支持跨多个 Visit 比较。

两家SDK报告了独立的基线投影阻塞器,用于项目生成、可再生性和分布式会议伴侣。存档提取保留了被阻止的会员和他们的ZIP身份在两个SDK。活跃的遗产重新解除仍在等待。

兩個 SDK 的作者獨立分配 0.7 準備了明確的參與者<unk>和計劃的 Score 點。在基线包装投影期间进行明确准备的会议重新审议。兩個 SDK 檢查準備會議投影,反對供應的來源 ZIP 和 Roster。活跃的生命周期的预测仍在继续。

兩個 SDK 作者 一個外部 可再生性 1.0 資源 - 只有在重新播放和檢查一個基線投影後報告。Standalone Active Generation 1.1 背景编辑适用于关闭的音乐拍摄子组。兩個 SDK 都支持附加新一代 1.1 背景,並提供獨立的連結拍攝。两个SDK独立验证现有伴侣的活跃背景。请求重新解除仍在等待。

兩個 SDK 都支持在基線投影期間投影計劃生產和可再生成員的投影檔案。外部投影来源支持相同的选项。保存的草案证据仍然与其原始主题有关。

明确的证据档案通过投影、登记和准备会议验证以及外部来源认证支持。TypeScript 源套件覆盖了从验证的设计音乐截图中重新创建一个新的基线 世代背景。

创建的草案宣言计划确保支持的强制性类型,单曲的活跃角色和相应的所有者的存在。SDK 读者继续执行准确的文档路径和资源链接。这些附加拒绝示例的独立 AJV 检查被授权,但在当前环境中不进行。

草案包证据主体图表引用所产生的宣言,并排除包证据描述者。读者比较了真正的计划的宣言。TypeScript 源测试实行重复证据和非零准备的审查拒绝。

草案宣言、历史、会议和证据方案共享准确的身份限制。创建的草案路径执行语法限制,而读者执行Unicode标准化和档案会员资格。TypeScript 执行 ID 长度限制。

草案外部证据和 发明请求/结果计划共享艺术品连接结构。请求文本在读者和图表中排除单独的字符。作者计划的见证人被列入AJV检查器。

TypeScript 和 Python 使用共享草案 要求 边界和结果新鲜度 vectors。TypeScript 执行已完成。Python 执行正在等待。

共享一代固定练习 注明边界容器和准确的生产分数回归。它包含一个替代的资产,具有自定义的插槽,并确认这一点仍然落在笔记仅包范围之外。TypeScript 运行了这些案例。Python 仍然是未经修复的。

两个SDK从一个提议的分数中实施分散的候选人包装,返回候选人ZIP、输出背景、结果和包范围验证。TypeScript 包含依赖于生产、表达和 DSP 插件。Python 运行时间覆盖仍在等待。

TypeScript 通过 SQLite 验证了 SDK 授权的候选人的采用,可接受的重复播放和基于钢铁的拒绝。候选人作者报告不支持依赖的证据,并提出重新审议。相应的Python采用测试是作者和未执行的。

准备的会话重新连接支持在两个 SDK 中进行分散的笔记更新。TypeScript 验证了新的 Score 插件,并拒绝了更改的权威; Python 运行时间覆盖仍在等待。

注明候选人编辑支持明确重新提交内置草案的《世代与可再生性证据》在两个SDK。TypeScript 测试角色和独立的候选人验证。Python 执行正在等待。

兩個 SDK 檢查已保存的 Render 依賴於所提出的分數,並報告受影響的 Render 和之前的出發身份。候选人作者拒绝未支持的Render替代。TypeScript 测试了预测和拒绝; Python 仍然是未编码的。

兩個 SDK 檢查一個獨立供應的替代 Render 的連結。兩個 SDK 都會檢查單位轉換包的子套件,並提供一種精確的生產成果和其他成員的準確保留。准确的表达和可携带的 DSP pin 更新在更换包验证器中得到支持。确认单租替代的明确采用使用现有条件检查点合同。报告重新发布、Python运行时间验证和音频检查仍在等待。

一个存储库内的 Node 24 源运行器运行了两种 TypeScript 测试文件。它不设置编译器、声明、Python或图表符合性。查看目前的发布阅读审查,在docs/RELEASE_POLICY.ja.md。

共享间接 vectors pin 固定迁移档案和一个完整的单一Render替代采购交易。TypeScript 在 Node 24 下运行 vectors; Python 消耗相同的 bytes 但仍然是未经记录的。

共享间接测试还覆盖了基线逆向投影、固定资产比特和保存的Render 重新播放。TypeScript 在 Node 24 中通过了这些案例。Python 交叉运行时间确认仍在等待。

<a id="efficient-exchange-の再開ケース"></a>
### 重新启动 Efficient Exchange

[共通的维克特](../../../../sdk/fixtures/efficient-blob-cases.json) resume-with-retained-pieces 是用来补充缺点的路径,保持所测试的范围。通过 Node 24.19.0 的 TypeScript 源测试验证。虽然 Python 方面也包含了相同的输入和预期值,但 Python 运行时间无法使用。重新启动存储未被验证。

添加了两个SDK存储的请求和回复的重新检查API。TypeScript 确认了拒绝错误的答案和整个黑客的合并。Python 已完成,并且仍有执行确认。

固定案例04和其验证的衍生案例,确认了TypeScript的审查文件检测、标题编辑后Score、Production、DSP、Manifest的直播链、ZIP长的预测、资产比特保持。Python 添加相同的验证,并留下运行验证。

基于固定例04的相同资产的文件共享、重复绑定和不一致资产的测试被添加到两个SDK。TypeScript 源的运行确认,并留下 Python 的运行确认。

Core 5.4 资源线结构Validator 已添加到两个 SDK。TypeScript 已确认未宣布的项目、指示器的滑板、必备项目、旧字符保存。Python 运行和 OSTFP 会员护照的集合将继续存在。

從 OSTFP 獲得Score 資源線構造診斷的 API 加入了兩個 SDK。确认了在 TypeScript 中输入的Score 会员的位置以及 ZIP 和 Score 的完整字符。Python 仍然存在执行验证。

OSTFP的资源结构诊断对象添加了Portable DSP 1.0.0。TypeScript 已运行固定例04 和其衍生例。Python 验证和其他伴随文件的支持仍然存在。

OSTFP 添加了 Music Expression 1.0.0 到资源线的结构诊断。按固定例03和衍生例进行TypeScript验证后,Python的执行验证将留下。

基于固定例子09和10的Reproducibility和Generative Music的资源诊断已通过TypeScript验证。Python 运行和输入器的结构诊断仍然存在。

在固定例子09、10的衍生例中,DecodedAudio 和 extensions 的插件诊断、显示器的滑板、旧 ZIP 保持在 TypeScript 中确认。Python 已被验证。

在固定例04的衍生例中,我们通过TypeScript验证了Production asset行的使用条件和额外字段。Python 添加了平行执行和测试定义,并留下运行确认。

Manifest 的 Asset 和 Binding 的专门结构诊断添加到 SDK 两者。通过 TypeScript 确认了多种违规行为的集合,并保留了前 ZIP 和 Manifest 的完整字符。Python 已被验证。

添加了Manifest的路线、Score、伴随文件的基本结构和Score版本相应的Session的插图。TypeScript 已确认混合结构的集成。Python 已被验证。

在 Manifest 结构诊断中报告伴随文件的条件和没有必要的文件的束缚。TypeScript 已确认,Generation 版本的差异和重复,DSP 的同行文件缺乏。Python 尚未运行。

固定 5.4.0 OSTFP 的步骤 Validator 已向 SDK 发布。通过 TypeScript 检查所有 4 个阶段的诊断路径,然后让 Python 运行。

兩個 SDK 的 CLI 可用於固定 5.4.0 OSTFP 的階段測試。Node 源 CLI 的正常输出、ZIP 诊断、输入错误和论点已确认。通过 Python CLI 和分布器的操作未被验证。

兩個SDK的Validator CLI加入了單一Core 5.4.0的資源構造和Song参考模式。固定案例02和衍生案例的 Node 源 CLI 已运行。Python CLI 和分布未被验证。

Core Take Group 测试连接到 CLI 和 OSTFP Validator。已确认在 TypeScript 中输入的Score 的未解决轨道。Python 和固定版本的类型参考的额外诊断仍然存在。

固定 5.4.0 的交换资源参考连接到单一的核心 API、CLI 和OSTFP Validator。TypeScript 已执行声明确认、实用工作限制和缺乏时拒绝。Python 和模型转换的验证仍然存在。

TypeScript 确认了原件丢失时的碎片保持、不绑定和 Interchange 声明黑客的不一致性。Python 的运行确认仍在继续。

Interchange 的 mapped・estimated 转换先的类型和所有权的斯科普已通过 TypeScript 验证。在单一核心中延迟需要的参考,并在OSTFP无法解决的情况下返回错误。Python 仍在运行。

并添加了两SDK的Interchange路由器测试。通过 TypeScript 验证了 byteRange 的边界和 stale 保持。Python 未被验证。

兩個SDK的Interchange轉換記錄加上特點範圍及損失和出口資源的診斷。通过 TypeScript 验证缺陷和不一致性,并留下 Python 的运行确认。

已添加到两个SDK的原始提取物,指定了固定版本Interchange的Source ID。TypeScript 确认了准确的字节识别器和缺乏源、mapped、omitted 的参考诊断差异。Python 仍在运行。

Converter CLI 添加了保留原始输出。Node 的源 CLI 确认了完整的字符和输出前的非上文。Python 和包装同行命令的运行仍然存在。

添加了安装的成果的Smook验证。通过Node的实验转换,通过npm tgz引入了本地,并确认了与Validator Converter的输出竞争。正式的TypeScript构建和Python wheel未被验证。

固定案例02的单一Core旅行和例例09、10、12的证据重新发行的诊断和提取添加到共同验证。TypeScript 已运行,Python 未被验证。

添加了资源束缚到Generation・Reproducibility的证据提取,并在固定例子09、10、12中从TypeScript确认了资产的完整比特。Python 将继续运行和重新发布。

固定例10、12的Generation Context重新发布准备在两SDK实施。用 TypeScript 相匹配了旧的 Snapshot 和独立的顶限。Python 运行和创建新的背景。

固定案例10、12的要求、候选人、Context之间的响应和Snapshot诊断的传输在TypeScript上进行。Python 运行和创建新的 Context 仍然存在。

从历史Generation Context中添加了创建另一个ID的外部试用Context操作。TypeScript 确认了从固定例 12 创建、验证、历史 ZIP 的字符一致、ID 重复使用拒绝。Python 仍在运行。

在固定例12中,通过TypeScript进行了将新背景与过去候选人连接的SDK的历史测试。Python 未被验证。

对于基于转移的Context的新要求,在TypeScript中确认了固定例12的来史、Context识别器、新指示和历史要求ID的拒绝。Python 仍在运行。

使用固定例12的转换要求的候选人需要重新发布表达报告。TypeScript 确认了结构化错误和招聘库的无变化。Python 运行和报告重新发布。

固定例12的候选人以TypeScript创建和采用,保持转型ZIP的Expression报告。Python 运行和历史不一致的额外测试仍然存在。

固定案例12的衍生案例确认历史报告缺乏和拒绝修改。在招募历史化第一名候选人后,下名候选人将保持前ZIP的全职工作。TypeScript 的源路径已运行。Python 可验证。

固定例09的Reproducibility历史化和新未知的证据通过TypeScript验证。与 Python 共享资产的额外案例仍然存在。

通过 TypeScript 运行了由固定例09 和共享资产的衍生例的原始 ZIP 恢复。通过 Python 和 Converter CLI 的运行仍然存在。

在 SDK 的 Converter 中添加了 restore-source。使用实验性转换器安装的npm包中确认了原来的ZIP恢复和非上写。正式构建和Python未被验证。

固定案例09的规划、明确历史化、恢复已在Node源CLI上确认。在 npm 安装的路径中,确认了正常转移、默认拒绝和恢复。正式构建和Python未被验证。

固定例05的音频模型衍生例中,确认了由Node源的Converter明确重新发布和SDK输出一致。Python 运行和正式构建尚未验证。

在固定例05的衍生例中,从Node源的Converter转换器与转换Render相结合,并确认与SDK结果一致和没有转换记录的情况区别。Python 和正式分配的运行未被验证。

使用实验转换器安装的npm CLI,确认了Render的历史ID不一致,没有过渡记录,版差异的诊断。Python 和正式构建尚未验证。

在固定例05的衍生例中,从 Node 源 CLI 将 3 段的 Render 来历史结合起来,区分段数上限和未连接的结果。通过Python和分布的运行未被验证。

使用实验转换器安装的npm CLI,验证了试用历史的完整字节恢复、历史ID失踪、现有输出拒绝和破碎的Render历史。Python 和正式构建尚未验证。

<a id="ノート分割の保存"></a>
### 笔记分配保存

独立考试主持人确认了候选OSTFP的编辑草案改为SQLite,并确认了ZIP原始的完全恢复,通过拒绝竞争,保留不同的项目和Undo后重新连接。

与公开VST3 IID的独立测试工具分配的建议,在隔离TypeScript和Python SDK中存储到 5.4 和 6.0 候选人的OSTFP。兩個 SDK 重新加載的 Score 與 BIT 相一致,並保持非選項的 Notes 和候選人的插件狀態。独立主持人拒绝竞争和Undo之后的原始一致也确认了。

TypeScript 和 Python 的试用 API 适用于 Core 5.4.0 的单片的直接笔记。有限Performance Plan 将检查并保持 Visit、Section、Track 参考。Visit Part 的 PlayingRole 替代仅限于同一 Track 交叉区域的参考。pitchRange 测试音域和区域, improvisation 的 explicitScale 和 songScale 测试主音和间隔,而 EffectiveKeyScale 则解决并保持区域内的有效调节。harmonyScales 解决了按时参考,拒绝在区域内重复参考点。将分配的笔记附加到附加零件ID的发音顺序。OSTFP 1.4 允许没有伴侣或没有生产 0.7.0 的设备跟踪音频跟踪和巴士大师路由,并允许非循环的转换,可解决参考,并更新Score和Production的黑客参考。Channel 发送验证的混合器自动化和明确的本地连接的生产 `other` 资产或 `audioSource` 资产保留内容。通常的音频区域将与框架范围和配置相匹配保存。Comp 和没有选择的简单音频Take Group 会检查和保留穆特和候选人的所有权和区域。无转移的区域方式Comp检查选择状态和输出框架,基因,费德。如果有线形转移,则通过Validator检查出力和源区之间的一致性,并且与转移窗口不交叉的输出和从费德方向可以单意识别候选人的转移输出力,也将与框架盖因费德相匹配。线形转移的Comp将保存,如果所有输出的合并成功。由Validator检查,已排序的输出与前候选人没有共享资产声明。如果资产的束缚和再生选择是合理的,保存时也保持原始工作。探测雷达的历史是另一个项目。可保持性能计划的Score编辑,可以检查有限Visit的解决方案和区域交叉,并保持Visit的另一个音频Comp指定。直播选项的候选人和重量,检查选项历史的序列,并保持在历史上删除的Comp ID。Section 束縛與親Take 的解決、非循環性,並保持候選人的起源和評估。顯示的發行速度將轉移到所有分配先。顯示的確率0、1和所有發音的範圍內相對速度偏差也繼承。中间的可能性,固定驱动器和其他Companion依赖是不同的项目。 [API](../sdk/API_REFERENCE.md) · [共同的样本](../../../../sdk/fixtures/tool-note-split-cases.json) Core 5.4.0 的 Chord 会检查并保持单一的 ID、Tick 区域、标签、指定路径、半音间隔、基于声音。指 Chord 的 Scale 对象 ID 保持。Core 5.4.0 扩展指南检查并保持点的at 或 start 和 duration 区域,以及名称空间的参数。数据中的单独参考不被解释或转换,在单独的工具方面判断分配后应用。


阅读“readDraftScaleContext” / “read_draft_scale_context”的背景。Harmony 背景的阅读结果包括原始、PPQ、要求区和半开放间隔交叉的 Chord Scale。保持原始顺序和各个项目的所有字段。拒绝重复同类ID和不合法时刻,包括区域外。确认时的ID测试适用于整个Score。


在 Production Session 0.7.0 中,无论是有效、无效或Bipass状态,在原始VST3的utility或instrument中,可保留无可携带DSP、专用自动化的设备列,每个ID都有单一的所有权频道,并且经过路线检查时可存储。按顺序、启用、交换、插件描述和指定的onUnavailable 保持。与 Score 编辑相关的工具不会重新运行或重新生成列表。如果有 stateAssetId,则将明确绑定的本地pluginState 保持在原始字符中。如果状态参考未解决,则报告 production-plugin-state-unresolved。SDK 不会加载插件,发现是在主机侧的 IID 查询中进行的。


重新打开时保存的设备列按 channel.deviceIds 顺序获取。可以返回 enabled、bypass、plugin 描述器、onUnavailable 和状态资产的解决状态,并仅以原始资产获得已解决的本地资产。这是存储时间的值,自动化应用后的状态将单独评估。TypeScript 使用 project.inspectProductionDeviceChain(channelId),Python 使用 project.inspect_production_device_chain(channel_id)。

兩個 SDK 都展示了一個只閱讀的托管資料,為檢查的 OSTFP。它报告已宣布的版本和与原始ZIP身份的本地资产链接。基线落后预测证人将相同的ZIP上的两份报告进行比较。两套SDK套件还检查外部声明和无线资源是独立的。

兩個 SDK 都會檢查在獨立的 Core 5.4 Comp 發行速度編輯中進行擴展檢查。依赖编辑输出笔记需要审查。只提到链接和未改变的来源 Take Note 的扩展保留为 byte-for-byte。

OSTFP Note 分裂证据包含 Core 5.4.0 与 Manifest 1.4.0 和本地资产。兩個 SDK 都拒絕目前的延伸依賴於分裂源筆記,並以獨立的延伸和未改變的資產比特重新開啟包。合并生产 0.7.0 固定器确认,同行只会改变其分数消化,显现消化器匹配输出成员两者,而生产资产连接仍然解决相同的比特。

共享的核心速度证人确认一个未知的未经记录的延伸的比特保存,并在两个SDK中没有任何依赖范围的草案迁移、编辑和基线投影。

基线落后预测目击者发出固定基线项目、移民原住民草案、预定基线以及每个选择落后报告。兩個 SDK 都被檢查了這三個檔案。Playback 仍然是不可侵犯的。

该设计符合性检查器通过 SDK 预览 API 运行基线示例 09, 10 和 12 ,并检查了正确的封锁会员路径和源字节。示例 09 还检查了明确的可再生性档案迁移和准确的历史恢复。示例10和12还确认了明智的传记移民和准确的恢复。两套SDK套件都使用正确恢复的样本12档案,以验证新请求对移民历史候选人的拍摄。活跃一代结果证据的回报仍在此验证的路径之外。

<a id="core歌詞歌唱参照"></a>
## Core lyrics 歌曲 参见

TypeScript 与 Python 的 Core 引用检查覆盖 5.4.0、6.0.0-draft.1 和候选 6.0.0 中的本地歌词、Voice 和 VocalPerformance。即使输入没有 Special Tracks，仍会按声明顺序返回文档与 Voice ID，并返还原件。歌词转换和歌声合成是单独的操作。 [火焰参考](../sdk/API_REFERENCE.md)

候选人OSTFP的现有Audio Comp选项可用于TypeScript和Python存储。解除选项,现有输出的模块和Production黑客的更新已通过源SDK确认。包含附件的包装编辑和Render生成不符合。

[离线参数均衡器](../sdk/portable-dsp/README.md#parametric-eq-wav) · 支持单声道及立体声 PCM16 和 PCM24。32 位容器内的 24 位输入按三字节保存。不复制元数据，不支持实时自动化。

独立 C++ 示例以 48 kHz 在两组固定八段均衡设置间交叉淡化。公开 SDK 和 C ABI 保持不变。

独立 C++ 示例以 48 kHz 实现固定参数的立体声和乒乓延迟。尚未实现速度自动化或插件。

C++ 回声示例支持固定速度下的普通、附点和三连音时值。不读取宿主时钟或速度映射。

独立磁带延迟示例结合双声道共享的慢速与快速抖动、饱和、低通滤波以及可调反馈与混合比例。示例采用固定速度，未验证与实体设备的等效性。

独立立体声合唱示例以 48 kHz 处理生成的和弦，可调制速度、深度、左右相位差与混合比例。尚不支持外部音频输入和宿主自动化。

C++ 镶边示例对生成的和弦施加正负反馈与围绕 2.5 毫秒变化的延迟。尚不支持外部 WAV 输入和宿主自动化。

独立 C++ 移相器示例使用两级、四级、六级或八级全通滤波器和正负反馈处理生成的和弦。尚不支持外部 WAV 输入和宿主自动化。

震音和自动声像使用固定频率或固定速度的正弦波或三角波调制生成的和弦。不支持宿主时钟或外部 WAV 输入。

48 kHz C++ 房间和大厅示例处理生成的乐句或脉冲，可调节初始反射时间和反馈衰减。不支持外部 WAV 输入或宿主集成。

48 kHz C++ 板式混响示例通过立体声全通滤波器扩散生成的乐句或脉冲。不含外部输入和实体板复现。

Python 离线示例使用 C ABI 1 对 PCM WAV 实施软削波、硬削波及非对称削波。不含实时宿主集成。

Python 离线示例组合有符号量化与采样保持，保留 WAV 时间轴。未提供原生 ABI 或实时宿主集成。

Python 动态均衡示例通过 C ABI 1 使用立体声联动均方根检测衰减单个频段。不支持宿主自动化或前瞻。

Python WAV 示例通过 C ABI 1 实现三个独立的立体声联动峰值压缩器和 FIR 分频延迟补偿。不支持宿主自动化。

Python 离线 PCM16/24 WAV 示例支持声道联动的噪声门和向下扩展器。C ABI 未更改，不含宿主自动化。

Python 离线 De-esser 使用 C ABI 1 的 FIR 和延迟进行立体声联动频段衰减，可单独导出被移除的信号。

Python 离线 Transient Shaper 以立体声联动增益调整起音与余音，发生削波时拒绝导出。C ABI 未更改。

Python 离线 Ducker 复用同步侧链 WAV 输入，支持固定衰减量和重新触发保持时间。C ABI 未更改。

Python 离线 Stereo Imager 使用 C ABI 1 的 FIR 和延迟实现延迟补偿与双频段立体声宽度调节。

Python 离线 Auto Pan 按固定 Hz 或 BPM 将单声道或立体声 WAV 输出为立体声，可将仅在一侧的声音移到另一侧。

Python 离线 Auto Wah 使用联动包络检测来控制带通滤波器双向扫频。C ABI 未更改。

Python 离线 Ring Modulator 支持正弦波或同步 WAV 载波及干湿混合。未使用过采样，C ABI 未更改。

Python 离线 Frequency Shifter 使用 C ABI 1 的 FIR 和延迟，将单声道或立体声 WAV 的各分量平移固定的赫兹数。

Python 离线 Vocoder 通过 C ABI 1 双二阶滤波器在同步 WAV 之间传递 18 个频段的联动包络。

Python 离线 Granular Delay 叠加正向或反向颗粒，双声道共享随机延迟并保留有限尾音。C ABI 未更改。

离线 Spectral Freeze 结合 C++17 的 SpectrumAnalyzer 与 Python WAV 处理，最多可保持 30 秒。ABI 未更改。

离线 Spectral Delay 结合 C++17 和 Python WAV 处理，对三个 FFT 频段独立设置延迟。ABI 未更改。

离线 Shimmer Reverb 通过 C++17 和 Python 处理 WAV，将升高一个八度的信号送入现有的 48 kHz 立体声大厅混响。ABI 未更改。

离线 Reverse Reverb 复用 48 kHz 大厅和升八度发送，可报告开头新增帧数或保留原始时间线。ABI 未更改。

## 2026-12-18 Keys 0.24.0

[Instrument DSP](../../../../sdk/instrument-dsp/README.md) · C++17 · Windows x64 · 测试通过，30 个 WAV 完全一致。18 种负载条件中部分出现超时。下一步将单独测量 CPU 时间。

Portable DSP 的 offline_reverb.hpp 支持离线 48 kHz 普通与反向混响、侧链压低混响及 v1 方案恢复。配置 examples/reverb-consumer 后运行 ctest --test-dir check -V。真实宿主尚未验证。

## 2026-12-20 · Instrument DSP 0.25.0-rc.1

[独立 C++17 源码](../../../../sdk/instrument-dsp/README.md) 新增可选 INSTRUMENT_KEYS_FAST_SINE 及 [最小宿主示例](../../../../sdk/instrument-dsp/minimal_host.cpp). [Windows 验证](../sdk/instrument-dsp/FAST_SINE.ja.md) 覆盖 12 项连续播放比较及静音 WASAPI 共享输出。仍有超时，未验证其他系统或 DAW。接口和图示不变。

Portable DSP 2026.12.20-rc.1 通过 ReverbPlan.space 新增离线正反向 Room 和 Plate。需重新编译 C++ 客户端。reverb-consumer 已验证反射时刻和 v1 恢复。未测试实时宿主。

## 2026-12-20 · Instrument DSP KeysState 1

[状态交换与播放验证记录](../sdk/instrument-dsp/STATE_TRANSFER.ja.md) 范围为独立 C++17 Keys 0.26.0-rc.1 源码。激活前核验标识和状态回读。 [独立使用方](../../../../sdk/instrument-dsp/restore_consumer.cpp) 和 [writer](../../../../sdk/instrument-dsp/save_host.cpp) 使用不同的本地适配器。此用例验证离线输出。任意原生插件状态及 DAW 支持超出范围。Windows 共享音频仍有超时。OSTF 架构与 TypeScript、Python API 未变，现有示意图继续描述同一公开范围。

[Keys 0.26.0-rc.1 公开验证](../../../releases/receipts/Keys-0.26.0-rc.1.json) 涵盖 Windows x64 独立源码使用方、离线音频一致性和拒绝对照。实时期限保证与商用 DAW 验证仍待完成。

Portable DSP C ABI 1 的 offline-reverb-v1 复现了 641dae018 的六个 48 kHz 方案。独立 C++ 增益与响度表测试不保证处理期限。固定区间与实时历史使用 portable-dsp.loudness/1，已验证 44100 和 48000 Hz。

Portable DSP rc.5 验证了 44100 和 48000 Hz 下八秒静音后的响度检测。请重新编译 C++ 客户端。未保证 DAW 处理期限。

[关键词回收参考](../examples/sdk/keys-recovery/README.md#en) 消耗公钥0.26.0-rc.1 存档,有明确的帧位置和完整的事件历史. ▁所有36个下线病例都传入了Windows x64. ▁没有 SDK▁导出或软件包更改 。 现有的SDK图仍然适用。 设备时钟恢复和最后期限遵守情况未经核实。

[效果宿主示例](../examples/sdk/effects-host/README.md#zh)使用已安装的 Portable DSP rc.5。在 44.1 和 48 kHz 下通过离线重置与事件缺失测试。WASAPI 共享输出为 48 kHz 静音。未保证 DAW 和处理期限。

[密钥设备时钟示例](../../../../examples/sdk/keys-recovery/clock_recovery.cpp) ▁在Windows 11 x64上扩展独立的0.26.0-rc.1主机. 12个无声的WASAPI在48kHz重启,并有480个帧 DSP 块和一个1440个帧队列在被测量到的设备间隔后匹配了入模参考. 现有的图表说明了固定的离线外壳。 完全停用时间、可调出的产出和遵守最后期限的情况仍未核实。 ▁没有SDK API或发行变更.

[效果宿主时钟](../examples/sdk/effects-host/README.md#zh)比较 Portable DSP rc.5 下的 IAudioClock 与 QPC。仅验证 Windows 共享输出。SDK API 未更改，未验证 DAW。

[键重新开始时间](../examples/sdk/keys-recovery/README.md#restart-timing--windows-11-x64) 添加 steady-clock 观测结果 30 ▁针对密钥的静音窗口试验 0.26.0-rc.1. 计票延迟已包括在内. ▁没有 SDK 出口、软件包变更、可听取的延迟性或截止日期资格。

[密钥事件比较](../examples/sdk/keys-recovery/README.md#event-comparison) 措施 30 交替无声 WASAPI 双对对同键 0.26.0-rc.1 固定图. 现有的时间表图仍然适用于两个等待战略. ▁没有 SDK ▁导出或软件包更改. 重启后连续再填充,可听取的空闲度仍未核实.

[立体声回声恢复](../examples/sdk/effects-host/README.md#zh)组合了 Portable DSP rc.5 的增益、延迟和响度。五项记录检查通过。仅验证源连续性，未验证 DAW 或听觉恢复。

[源时间前进时的回声恢复](../examples/sdk/effects-host/README.md#zh)采用已安装的 Portable DSP rc.5 和明确的恢复位置。44.1 和 48 kHz 各验证八个边界。未更改 SDK API，未验证 DAW。

[连续重填密钥](../examples/sdk/keys-recovery/README.md#continuous-refill) 扩展独立的0.26.0-rc.1主机. 重启后,24个静默的WASAPI试验以精确的内出输出达到流尾. ▁在48千赫时,正常的零铺设观测数据为:1440帧为2/566,2880帧为0/551. ▁没有 SDK▁导出, 软件包更改, 无法辨认的退出或截止日期限制 。

[反馈延迟](../examples/sdk/effects-host/README.md#zh)使用已安装的 rc.5 Delay，延迟 125 ms，反馈 50%。测量四个尾音周期。PCM24 试听文件离线生成。尚未验证 DAW 处理时限。

[键重填配置](../examples/sdk/keys-recovery/README.md#refill-cpu) 分离事件等待,注入睡眠,提交时间,周期和运行级别CPU在一个默默的0.26.0-rc.1消费者中. ▁在1440帧控制中又增加了两个空观察,比排队能力要等得更久. ▁只有排程的归属和可听取的空闲度仍未核实。 ▁没有SDK或软件包的更改.

[分块反馈](../examples/sdk/effects-host/README.md#zh)保留不足 512 帧的部分。三次恢复峰值与旧记录一致。未保证 DAW 处理时限。

[键等位置](../examples/sdk/keys-recovery/README.md#wait-position) 向独立键0.26.0-rc.1的消费者添加了被觉醒装置和流时钟和队列读取. ▁一个空队列仍然有流进取等待 。 ▁没有 SDK▁导出, 包的更改或可听觉的退出资格 。

[连续播放](../examples/sdk/effects-host/README.md#zh)分别测量等待、获取、DSP 和归还。每种容量静音运行一次，未验证 DAW 或可闻断音。

[重新启动密钥观测](../examples/sdk/keys-recovery/README.md#startup) Start和第一个事件在独立的0.26.0-rc.1消费者中等待。 一次开始后读取显示零铺垫,1440个流框中有662个已经通过. 沉默的时间证据。 ▁没有SDK API或软件包更改 。

[交替反馈测试](../examples/sdk/effects-host/README.md#zh)核对六份记录的实际容量与时间顺序。未保证 DAW 处理时限。

[提前补充密钥](../examples/sdk/keys-recovery/README.md#early-refill) 比较可选的等待前提交和等待通知。 八个普通的填充试验中有一个有空间。 ▁在延迟检查时,▁所有五个空的首个提交文件已经空出 。 仅以寂静为主机示例. ▁没有默认, SDK▁导出或软件包更改 。

[反馈 CPU 诊断](../examples/sdk/effects-host/README.md#zh)将计数器测量与交替试验分开。未估算系统等待时间，未验证 DAW。

[密钥设备框对](../examples/sdk/keys-recovery/README.md#frame-pairs) 与独立的0.26.0-rc.1主机相比,增加了一个静默的Windows计时比较. 32个完整配对中的4个配对设备推进,队列被固定并恢复帧. 一项未完成的运行被排除在外。 ▁没有SDK,软件包或默认更改.

[分段测量](../examples/sdk/effects-host/README.md#zh)轮换五次核对增益波形、反馈与表头历史。离线结果不能验证设备处理时限。

[键离线队列重放](../examples/sdk/keys-recovery/README.md#queue-replay) ▁对两个独立的主机政策使用相同的记录清除,对Keys 0.26.0-rc.1。 两者都与30个历史的参照波相匹配。 仅模拟了额外需求。 ▁没有SDK,默认或发行更改.

[表头输入与读取](../examples/sdk/effects-host/README.md#zh)采用 44.1 kHz 合成分包与 48 kHz 实测包长。仅离线复制状态，未验证 DAW。

[键盘计时后重放](../examples/sdk/keys-recovery/README.md#timed-replay) 检查缓冲器获取前的队列和已过期的估计值。 6个故意的摊位中有5个耗尽了正积分。 575个普通回填没有看到过渡. 仅静默参考主机. ▁没有SDK或分布变化.

[Ping Pong Delay](../examples/sdk/effects-host/README.md#zh)离线生成 PCM24 对比音频并测量静音、切断与尾音。未验证 DAW。

[密钥 WASAPI 移交](../examples/sdk/keys-recovery/README.md#handoff) ▁在独立的0.26.0-rc.1消费者中分别计量缓冲获取、立体分离和无声释放。 ▁所有1111个发货都符合他们的包裹期限。 ▁只检查出处。 ▁没有SDK或软件包的更改.

[Ping Pong Delay 跳转](../examples/sdk/effects-host/README.md#zh)在停止播放时重建原声和增益变化。后退从零开始。未验证 DAW 时限。

[钥匙持续交接](../examples/sdk/keys-recovery/README.md#sustained) 将0.26.0-rc.1的参考消费者扩展至11个MIDI短语而无需重置引擎. ▁所有12732个无声释放时间都不到1毫秒. 正常的480个机身在获得前使相距达到28.5481毫秒,并有零挂接. ▁没有 CPU 属性, 无法听觉的退出资格, SDK 或软件包更改 。

[Ping Pong Delay 循环](../examples/sdk/effects-host/README.md#zh)仅重复原声。离线 PCM24 对比，不做交叉淡化，未验证 DAW。

<a id="2026-12-21--keys-render-interval-replayexamplessdkkeys-recoveryreadmemdrender-cycles"></a>
### 2026-12-21 · [键使间隔重放](../examples/sdk/keys-recovery/README.md#render-cycles)

仅参考主机,仪器-dsp-v0.26.0-rc. 1. Windows 11 x64固定将48克Hz的480帧渲染与127帧离线控制进行比较. 2025年所有重复区块都相接了10ms. 8个无声的WASAPI运行显示有3个晚点在别处产生,2个排出正常排行. 线程一直低于每个对应的p99. 调度员的归属和可调取的产出仍未核实。 ▁没有 SDK▁导出, 声音更改或主机认证 。

[循环增益](../examples/sdk/effects-host/README.md#zh)仅改变输入，保留之前回声的原始增益。仅供离线比较。

<a id="2026-12-21--keys-scheduler-windowsexamplessdkkeys-recoveryreadmemdscheduler"></a>
### 2026-12-21 · [密钥调度窗口](../examples/sdk/keys-recovery/README.md#scheduler)

Windows 11 x64 仅参考,仪器-dsp-v0.26.0-rc. 1. ▁主机录制的QPC渲染窗口为48 kHz. 6个480个机身再装填超过10ms. ETW访问被拒绝(5),因此开关关联只具有合成覆盖. ▁没有 SDK▁导出, CPU 属性或 DAW 资格 。

[中断增益渐变](../examples/sdk/effects-host/README.md#zh)从前一帧增益开始并保留已有回声。仅供离线比较。

<a id="keys-thread-cpu-accountingexamplessdkkeys-recoveryreadmemdcpu-batch"></a>
### [密钥线程 CPU 会计](../examples/sdk/keys-recovery/README.md#cpu-batch)

Windows 11 x64 参考主机,仪器-dsp-v0.26.0-rc. 1. 6个后期48kHz位置再下线. GetThreadTimes 返回了所有240个 480 帧的0 。 被观测到的分批CPU Dertas为多相15.625▁ms. ▁每块CPU和调度器等待仍然需要独立证据. ▁没有 SDK 输出或 DAW 资格 。

<a id="keys-consecutive-restartsexamplessdkkeys-recoveryreadmemdrestarts"></a>
### [连续重新启动密钥](../examples/sdk/keys-recovery/README.md#restarts)

Windows 11 x64 → 仪器-dsp-v0.26.0-rc.1 → 48 kHz 立体声 → 480帧. ▁每4个空队列恢复一个玩家 。 ▁两个无声的WASAPI捕捉器都通过了所有138240恢复帧的源比较. 64个恢复到启动间隔中,有7个超过10米,包括验证。 ▁没有可调取的输出或外部 DAW 证据 。

<a id="keys-restart-stage-timingexamplessdkkeys-recoveryreadmemdrestart-stages"></a>
### [键重新开始阶段时间](../examples/sdk/keys-recovery/README.md#restart-stages)

Windows 11 x64,仪表-dsp-v0.26.0-rc.1,48克Hz立体声,480帧. 八个无声的WASAPI捕捉. ▁在256个回收量超过10毫秒的所有35个计量阶段中,启动是10个阶段中最长的。 耗时时间无法识别排程器等待或听觉空闲. ▁在重试成功之前, 单独检查一次遗留漏洞失败 。

<a id="keys-running-refillexamplessdkkeys-recoveryreadmemdrefill-pairs"></a>
### [正在运行的密钥重新填充](../examples/sdk/keys-recovery/README.md#refill-pairs)

Windows 11 x64,仪表-dsp-v0.26.0-rc.1,48克Hz立体声,480帧. 3个完全无声比较,4个被8192帧间隙后卫所阻止. ▁在8/96号案件中,重新填充超过10毫秒,而在56/96号案件中重新开始,包括停止。 ▁所有首次观察到的推进都超过了确认时的10毫秒。 ▁没有可听取或第三方东道方资格。

<a id="keys-stopped-long-gap-recoveryexamplessdkkeys-recoveryreadmemdlong-gap"></a>
### [密钥停止了长差距恢复](../examples/sdk/keys-recovery/README.md#long-gap)

Windows 11 x64参考主机,仪器-dsp-v0.26.0-rc.1,48克Hz立体,480帧. 悬浮控制线程在私人玩家上重放最多4个被捆绑的块. 10起下线案件和回滚检查通过. ▁所有24个无声的WASAPI试验都符合所保存的立体声源. 追回的8件超过10毫秒。 SDK和运行中的再填充限制保持不变.

<a id="keys-c-abi-1sdkinstrument-dspc-apireadmemd"></a>
### [密钥 C ABI 1](../sdk/instrument-dsp/c-api/README.md)

独立来源候选人 0.27.0-rc.1,现有 KeysState 身份说明 0.26.0-rc.1. 6个导出 C 函数,立体平面输出, block-relative MIDI. MSVC 2022 窗口 11 x64 孤立的 C11▁主机. 离线精确的重放和两个无声 WASAPI 运行通过样本比较. 其中一个 300 480-frame 超过提交数 10 分钟. 外部 DAWs 其它平台仍未核实。

<a id="keys-continuous-c11-consumerexamplessdkkeys-c-hostreadmemd"></a>
### [钥匙连续C11 消费者](../examples/sdk/keys-c-host/README.md)

窗口 11 x64, instrument-dsp 0.27.0-rc.1 C ABI 1. 参考主机最多将可变请求切入 512 处理前的框架和拒绝无效事件密度. ▁二个 18-second ▁无声 WASAPI 运行匹配的离线控制 48 kHz. 其中一个 1794 现场直播 480-frame 超过 10 分钟. ▁无 897 现场直播 960-frame 超过 20 分钟. 已安装 DLL 并出口 ABI 不变。

<a id="keys-0270-stable-scopesdkinstrument-dspc-apistabilitymd"></a>
### [键 0.27.0 稳定范围](../sdk/instrument-dsp/c-api/STABILITY.md)

Windows x64 C ABI 1保留了6个调用,块和MIDI语义,出错值和KeysState 1对现有身份的还原. 以前的 C▁可执行文件随重建的 DLL 相接而来 。 SDK主要出口没有改变. ▁在无声的WASAPI中有两个空观察排除了连续性的保证. 设备时间, C++ 对象布局和 DAW 集成在本合同之外.

[美化标记](../examples/sdk/notation-melody/stable.md#melody) · 4/4中的1个声音在8个音符网格上。 创建、替换和重开 联系和休息。 TypeScript和Python,Windows x64,159个案例.

[扩展标记](../examples/sdk/notation-melody/voices.md#voices) ▁* 一名工作人员,每个和弦最多2个声音和8个音符。 仪表变化,接车,点缀节奏,三重奏和五重奏. TypeScript and Python, Windows x64, 72个案例.

[稳定下线序列 DSP](../examples/sdk/serial-dsp/stable.md#serial) · TypeScript和Python − 便携式DSP 1.0.0从重置,单相/立体离线。 Windows x64,SDK 1.1.27 和开发建设,每作50个案例. 本地ABI和实时主机除外.

<a id="managed-project-sync"></a>
### 管理项目同步

Python 开发预览 [ostf_sdk.project_sync](../sdk/python/README.md#managed-project-sync-preview) 显示项目会议、项目查看和订阅,以更新范围背景和一个模拟倒置/重置级别。 [安装了主机和 JS 重放](../examples/sdk/tools-editing/README.md#managed-project-sync). 持久性和独立性 DAWs 继续分开。

<a id="stored-project-sync"></a>
### 存储的工程同步

Python 开发预览 [StoredProjectSession](../sdk/python/README.md#stored-project-sync-preview) 将有条件的 SQLite 保存和确认的重新装入到项目会议 。 [两次连接和失联反应](../examples/sdk/tools-editing/README.md#stored-project-sync). ▁没有自动合并,处理未保存编辑的崩溃恢复或独立的 DAW 验证.

[和弦和比例分析](../sdk/theory/planning.md) · 独立 0.3.0- 弧度1级。 Windows x64 C++17 范围适合,节点 24.19.0 序列规划和JUCE 9.0.5 JavaScript▁主机检查. Python SDK 键盘 1.1.28 接受修订 1 添加并拒绝▁stale 输入。 流派重量由宿主提供. 轨迹变化仍是提议。 完整编辑器替换、保存和撤消已打开 。


[呼吸层](../examples/sdk/offline-singing/breath-layer.md) · 开发6fa7fc501 + 本地编辑,Windows x64 CPython 3.12.14. sdk/python/src/ostf_sdk/_breath.py 内部和实例/sdk-offline-sing/inhale_preview.py.▁check_inhale-previval.py和check_breat_layer.py。 193▁ms 匹配-40 dBFS,能量中间行星82.60/91.96/69.62▁ms. 仅下线. 下一次验证本地准备的呼吸回放 。 ▁无有放出.


[离线工人投入](../examples/sdk/offline-singing/clap/worker-input.md) 开发 6fa7 fc501 + 本地源, Windows x64 CPython 3.12.14. 实例/sdk/offline-sing/clap/resident_voice.py▁通过ceck-render_breaths.py通过扩展并使用孤立的解译器进行压缩。 48 kHz OSTFPCM1 帧 [6000,84000),吸入/出气,哑声,干声保存,第二声不变,求声,相接拒绝,未定时的IPA/kana等同和三音符等同. 仅供参考工作者使用。 ▁没有商业主机,本地MIDI,监听或计时保证. 下一次验证主机中性已准备的回放和实时事件交接 。


[准备相声 MIDI](../examples/sdk/offline-singing/clap/vocal-player.md) · 开发 6fa7 fc501 + 本地编辑. example/sdk/offline- singing/clap/vocal_player.hpp 由▁check_vocal-players.cpp 测试,在 Windows x64 LLVM-MinGW clang 23.1.6 C++17. 44100/4800/96000 Hz 相同区块 1/257/512上延长二重唱.ostf OSTFPCM1 . 寻求抵消,烤制空气压制, MIDI 1.0▁注上/下, 投出弯曲, CC11/120/123。 仅引用回放 。 ▁没有原生的DAW,实时截止日期,监听或活体合成测试. 下一次验证持续元音循环与保存的发音和放出.


[Vowel 维持和CC64](../examples/sdk/offline-singing/clap/vocal-player.md) 发展6fa7fc501 + 地方变化。 Windows x64 crange 23.1.6 C++17 example/sdk/offline-sing/clap/vocal_player. hpp VocalSample:::通过检查_vocal-player活塞.cpp在延长的二重奏上以44100/4800/96000 Hz测试. 1/257/512号区块和脚踏板的放行匹配. ▁在48克Hz源攻击和后断面相匹配. 480帧相重叠 RMS相差0.309139至0.078342,所选帧为16138. 一次WAV试镜仍为循环和合成. ▁主机选择元音边界. ▁没有现场直播的主持人,召回截止日期或组建保证. 接下来从主机电话计时中获取安全支撑区域 。


[自动元音握住](../examples/sdk/offline-singing/clap/vocal-player.md) 开发 6fa7fc501 + 本地变化。▁例如/sdk/offline- singing/clap/render_voice.py -- sustain- plan to sign_player.hpp▁通过检查_sustain_worker.py和检查_vocal_players.cpp. Windows x64 CPython 3.12.14和LLVM-MinGW crange 23.1.6.▁二重唱.ostf extensed/compact-wide,44100/4800/96000 Hz,1/257/512和CC64. ▁每张档案有6个▁stale-input▁checks. 只有一个完整的音符,没有直播主机. 一次延长的WAV试镜仍为自行车. 接下来通过自动支撑来验证预滚并释放出呼吸位置.


[▁可选预卷](../examples/sdk/offline-singing/clap/vocal-player.md) 开发 6fa7fc501 + 本地变化. example/sdk/offline- singing/clap/resander_voice.py相声-sustain 1 语音StartFrame 并检查_sustain_worker.py 检查_攻击以检查_vocal_player.cpp. Windows x64 CPython 3.12.14 clang 23.1.6 扩展/压缩宽度 44100/4800/96000 Hz. 15000 源框被跳过,2 s干差数 <1e-6,CC64取消并更换密钥,准确释放出48kHz,包括呼气. 禁止监听或限时测试 下区分重叠的同键事件 。


[重复的密钥](../examples/sdk/offline-singing/clap/vocal-player.md) ^ 开发 6fa7fc501 + 本地变化. example/sdk/offline- singing/clap/vocal_ player.hpp VocalEvent.noteId,通过check_sustain_worker.py检查_vocal-player.cpp检查NoteIds. Win x64 crange 23.1.6 CPython 3.12.14▁有气和无气相通的扩展/配合,44100/4800/96000 Hz, 1/257/512帧. ▁用脚踏板把同键和零平相接 给相同的PCM来控制 ▁一个声音/频道,未加标记的MIDI模糊. ▁无 DAW 或最后期限测试 。 接下来用明显的攻击来验证相邻的音节.


[▁可执行的连接](../examples/sdk/offline-singing/clap/vocal-player.md) 正在开发 6fa7fc501 + 本地变化。▁例如/ sdk/offline- singing/clap/vocal_ player.hpp VocalEvent.join,▁check_vocal-player.cpp▁checkJoin和check_sustain_worker.py。 Windows x64 crange 23.1.6 CPython 3.12.14 扩展/压缩范围,sa为单独编写。 44100/4800/96000 Hz,132/144/288 输出框架线性重叠,出错 <1e-6,同分数为1/257/512. ▁没有监听, DAW 或最后期限测试。 下一次测试 改变投出和取货日程。


[攻击位置](../examples/sdk/offline-singing/clap/vocal-player.md) 开发 6fa7fc501 + 本地变化. example/sdk/offline- singing/clap/vocal_player.hpp VocalPlayer. PlanAttack,通过check_sustain_worker.py检查_vocal- player.cpp检查Placement. Windows x64 crange 23.1.6 CPython 3.12.14 延伸/压缩宽sa到自身,MIDI 57/64/72/81 常弯0/+0.5. 最大放置出错0.5/0.481336/0.404177 帧于44100/4800/96000 Hz,同为257-帧分出. 排出时间,没有现场主持人或监听。 接地时下一个手柄会弯曲变化 。


[步入弯曲](../examples/sdk/offline-singing/clap/vocal-player.md) · 开发 6fa7fc501 + 本地变化. example/sdk/offline- singing/clap/vocal_ player. hpp plan BentAttack 并检查_vocal-player.cpp通过检查_sustain_worker.py检查 BentPickup. Windows x64 crange 23.1.6 CPython 3.12.14 扩展/通缩,sa至se键 72 踩出弯道,44100/4800/96000 Hz▁在半边框内,同 1/257/512 PCM. ▁没有连续的内插或活宿主. 下个测试短语排程 。


[重播词组](../examples/sdk/offline-singing/clap/vocal-player.md) ^ 开发 6fa7fc501 + 本地变化. example/sdk/offline- singing/clap/vocal_ speaten.hpp VocalPhrase,▁check_vocal-player.cpp▁checkPhrese▁通过check_sustain_worker.py. Windows x64 crange 23.1.6 CPython 3.12.14 扩展/配合宽sa/se/sa,主机120至60 bpm,休息,44100/4800/96000 Hz. ▁同种手动事件PCM,257/512分机和6个求取. 单道制取样品,工人回放可达60多分. ▁没有DAW或听。 接下来验证多条同步道.


[同步树干](../examples/sdk/offline-singing/clap/vocal-player.md) 开发 6fa7fc501 + 本地变化。 例/ sdk/offline- sing/ clap/vocal_ speaten. hpp VocalEnsemble 和▁check_vocal- player.cpp▁checkEnsemble▁通过check_sustain_worker.py. Windows x64 crange 23.1.6 CPython 3.12.14▁二重奏.ostf lead/下同分长和全收缩互换. 44100/4800/96000 Hz 257/512帧并有3个寻求匹配相隔的PCM. ▁两个只有准备的茎。 ▁没有公共直播引擎,DAW或截止日期测试. 下个封面未计时的文本和语音材料相容性 。


[混合电话计时](../examples/sdk/offline-singing/clap/worker-input.md) 开发 6fa7fc501 + 本地变化。 例/ sdk/ 离线- singing/ clap/ render_voice.py -- fill-untimed,▁check_mixed_timing.py and▁check_reners_breaths.py。 Windows x64 CPython 3.12.14 扩展/压缩范围. 手动sa外加推想出与OSTFPCM1明确时间匹配。 整个缺失的单位。 ▁没有MIDI或听。 接下来比较语音材料相容性.


[登记在册的WAV](../examples/sdk/offline-singing/clap/vocal-player.md) ^ 开发6fa7fc501 + 本地变化. example/sdk/offline- singing/clap/ recorded_voice.py 准备_recording,▁check_ recording_vocal_player.cpp 检查记录. Windows x64 CPython 3.12.14 crange 23.1.6 单PCM16 44100/4800 Hz至44100/4800/96000 Hz. 仅合成固定装置,每个源速率11次拒绝,持有,放出并寻求. ▁没有别名导入,投出检测,歌手等同或 DAW 校验. 下一次验证主机提供的样本标记 。


[注册的别名](../examples/sdk/offline-singing/clap/vocal-player.md) 开发 6fa7fc501 + 本地变化。 例/ sdk/ 离线- singing/ clap/ recorded_alias.py 准备_alias▁通过 recording_voked_vocal_ player.cpp. Windows x64 CPython 3.12.14 crange 23.1.6.▁中国植物物种信息数据库. 单卡纳萨,UTF-8 BOM和CP932,正/负截取,合成44100/4800至44100/4000/96000 Hz. 精确直接PCM,每输入率有11个别名拒绝. ▁没有真正的银行,非零先发制人或重叠,投出检测或DAW测试. 下一次验证明确发端和重叠标记.


[录音时间](../examples/sdk/offline-singing/clap/vocal-player.md) 开发 6fa7 fc501 + 本地变化。 例/ sdk/ 离线- singing/ clap/ recorded_alias.py prepare_timed_alias, sample_ player.hpp VocalEvent.overlap▁通过▁check_ recording_vocal_ players.cpp▁checkMarkers。 Windows x64 CPython 3.12.14 crange 23.1.6.▁中国植物物种信息数据库. 合成 WAV 44100/4800至44100/4800/96000 Hz,键69/81,前切除 40▁ms和相重叠 10▁ms, 12 与PCM 错误相接 <1e-6和精确的入会中寻找.▁check_sustain_worker.py通过. ▁没有负面重叠,真实的银行,现场主机或监听. 下一次验证投出估计 。


[已录制投出](../examples/sdk/offline-singing/clap/vocal-player.md) ^ 开发 6fa7fc501 + 本地变化. example/sdk/offline- singing/clap/ recorded_voice.py可选 root=none, 声- player.hpp prepared,▁check_ recording_vocal_player.cpp▁checkTuning. Windows x64 CPython 3.12.14 crange 23.1.6. 20平稳合成信号 82.41至659.25 Hz▁在44100/4800 Hz,最差的0.656分圆. 432 Hz到MIDI 69▁在44100/48000/96000 Hz.▁check_sustain_worker.py通过. ▁没有录制歌手,出品人保存或现场主机测试. 下一次验证成型剂保存。


[稳定元音转换](../examples/sdk/offline-singing/clap/vocal-player.md) ^ 开发 6fa7fc501 + 本地变化. example/sdk/offline- singing/clap/ recorded_voice.py retune_vowel,▁check_retune.py和check_vocal_player.cpp▁checkRetuned. Windows x64 CPython 3.12.14 crange 23.1.6.▁中国植物物种信息数据库. ▁两个合成口琴信封,44100/4800 Hz来源,MIDI 52至47/57. 双波段峰值误差和相差8起. 44100/4800/96000 Hz 持有,放出并精确求取.▁check_ recorded_voice.py通过. ▁没有真正的歌手,监听,动态投出或现场主机验证. 下一次验证所记录的元音转换.


[录音分数投出](../examples/sdk/offline-singing/clap/vocal-player.md) ^ 开发 6fa7fc501 + 本地变化. example/sdk/offline- singing/clap/ recorded_voice.py 准备_score_note,▁check_ recording_curve.py和check_vocal_player.cpp▁checkCurve. Windows x64 CPython 3.12.14 clang 23.1.6.▁二重奏.ostf变型120至60 bpm,44100/4800出处,每线性/步例有5个样本. <0.2分 恒合成输入误差。 44100/4800/96000回放,2回放攻击后 <1e-6.▁请检查date=中的日期值 (帮助) Check_ record_voice.py和check_retune.py通过. 准确的合适。 ▁没有歌手或现场DAW测试。 下一个适应期。


[沃韦尔持续时间](../examples/sdk/offline-singing/clap/vocal-player.md) ^ 开发 6fa7fc501 + 本地变化. example/ sdk/offline- singing/clap/ recorded_voice.py 准备_score_note fit_vowel, 发声_ player. hpp 搜索Packet▁通过check_ recording_curve.p和check_vocal_ players.cpp▁checkCurve. Windows x64 CPython 3.12.14 crange 23.1.6.▁中国植物物种信息数据库. 合成 CV 44100/4800输入,节奏120至240/80/40/24,线性/步/无曲线,24相合0.5-2x. 4个投出探测器,最差的 <1.36分 44100/48000/96000回放 两次追逐斜坡 <1e-6.▁check_retune.py,▁check-record_voice.py和check_sustain_worker.py通过. ▁没有真正的歌手或现场主持人。 下一个加注


[已录音的词组](../examples/sdk/offline-singing/clap/vocal-player.md) ^ 开发 6fa7fc501 + 本地变化. example/sdk/offline- singing/clap/ recorded_voice.py prepare_score_plate, compare_voice-py -- recordings,▁check_cord_plate.py和check_vocal_player.cpp▁checkCurve. Windows x64 CPython 3.12.14 crange 23.1.6.▁中国植物物种信息数据库. 合成 sa/se/so 44100/4800 Hz 输入,144-帧相接,静静休息,CLI全和320-帧相匹配的窗口,分数和地图拒绝. 44100/4800000/96000回放,有5个追逐斜坡 <1e-6.▁请检查access-curve.py通过. 仅明确时间。 ▁没有录制歌手或 DAW 测试。 接下来连接呼吸和表达.


[录音的词组呼吸](../examples/sdk/offline-singing/clap/vocal-player.md) 开发 6fa7fc501 + 本地变化 。 例/ sdk/ 离线- singing/ clap/ breath_placement. py 由 commer_voice.py 和 recording_voice:py 准备_ score_plate 分享 。 Windows x64 CPython 3.12.14.▁check_ recorded_speak.py 合成WAV▁在44100/4800 Hz,明确两个吸气和一个出气,唱字节范围不变,从6000分起162000帧,CLI 2400帧的收成精确度,每个速率3个相撞被拒绝. ▁没有真正的歌手,听或DAW。 下一次验证表达式控制 。


[录音投出意向](../examples/sdk/offline-singing/clap/vocal-player.md) 开发 6fa7 fc501 + 本地变化。▁例如 / sdk/offline- singing/clap/ recorded_ service.py▁通过 recording_voice.py 和 compare_voice:py -- recordlings。 Windows x64 CPython 3.12.14▁check_ recorded_Production.py 48克Hz合成WAV,以44个探测器的2.27分以内活活塞活塞活化,勺/倒,节奏变化,CLI等分,自来追求后坡道,7个输入拒绝和2个口罩效果检查. 仅供参考工作者使用。 ▁没有DAW或监听测试。 下一个封面口音和表达式 Curves.


[已录音的元音口音](../examples/sdk/offline-singing/clap/vocal-player.md) 开发 6fa7fc501 + 本地变化。▁例如/sdk/offline- singing/clap/ recorded_ Production.py通过 recording_voice.py -- commer_voice -- py -- 记录。 Windows x64 CPython 3.12.14▁check_ recorded_delive.py 48克Hz 合成WAV,口音有发音和CLI等同,头室有限,呼吸和相容不变,RMS比为5-15▁mss 1.167/1.334. ▁不进行DAW,活体合成或监听测试. 下一个表达式 Curves.


[记录动态](../examples/sdk/offline-singing/clap/vocal-player.md) 开发 6fa7fc501 + 本地变化。▁例如/sdk/offline- singing/clap/ recorded_ differences.py▁通过 compare_voice.py -- recordings。 Windows x64 CPython 3.12.14▁check_ recorded_Production.py 合成 48 kHz WAV,3 x 39000 精确样本有注覆,倒回,节奏分出,没有改变分气,CLI等分并有8个拒绝. ▁只有动态。 ▁不进行活体合成,DAW或监听测试. 下个表达式参数 。


[▁每张发票发送深度](../examples/sdk/offline-singing/clap/vocal-player.md) 开发 6fa7 fc501 + 本地变化。▁例如 / sdk/offline- singing/clap/ respect_voice.py 收录-句式/2 交付深度▁通过收录-voice.平并收录_交付.py。 Windows x64 CPython 3.12.14▁check_ recorded_Production.py 合成48克Hz WAV. 下行0/0.5/1,/1PCM平分,6个地图拒绝. ▁没有 DAW, 实时参数坡道或监听测试 。 下一次验证现场发送更改 。


[准备语音替换](../examples/sdk/offline-singing/clap/vocal-player.md) ^ 开发出 6fa7fc501 + 本地变化. example/sdk/offline- singing/clap/vocal_player. hpp VocalPlayer::取而代之的Packet. Windows x64 C++17 clang++和CPython▁check_ recorded_delive.py +▁check_vocal_player.cpp --重置. 以44.1/48/96克Hz,1/257/512帧区块,相匹配消散后目的地,制备合成WAV送出深度为0或0.5至1,15毫秒. ▁不进行活合成,DAW装入或监听测试. 下一次验证主机出版物和数据包寿命 。


[工作到音频交接](../examples/sdk/offline-singing/clap/vocal-player.md) · 开发 6fa7fc501 + 本地变化. example/sdk/offline- singing/clap/vocal_handoff. hpp VocalHandoff通过ceck_vocal-player.cpp▁checkHandoff 和cook_ recorded_ext.py. Windows x64 crange++ C++17 合成PCM在48 kHz, 15个同时的工人更新,▁stale/ full, 720-frame 淡出和144-frame相接寿命. 曲线和词组测试通过. ▁没有DAW,截止日期剖面,种族探测器或活合成. 下一代主机在运输重置时装订.


[搜索后重播生成](../examples/sdk/offline-singing/clap/vocal-player.md) · 开发 6fa7fc501 + 本地变化. example/sdk/offline- singing/clap/vocal_player.hpp 攻击Generation和相声-handoff.hpp出版For. Windows x64 crange++ C++17▁check_vocal_player.cpp▁checkSeekHandoff▁通过ceck_corded_交付.py,合成PCM中假求取,修订重启,同ID回取器并停止在44.1/48/96 kHz. ▁没有DAW,活合成或听取测试. ▁下次验证多通道传输变化 。


[▁同时更换相声](../examples/sdk/offline-singing/clap/vocal-player.md) · 开发 6fa7fc501 + 本地变化. example/sdk/offline- singing/clap/vocal_handoff.hpp polveGroup, 声优- player.hpp. Windows x64 crange++ C++17 检查_vocal_player.cpp通过检查_录制_交付.py检查GroupHandoff. ▁两条合成通道被延迟,繁忙,被取代,寻找并停在44.1/48/96克Hz x 1/257/512帧上,精确的后失效PCM. 曲线和词组测试通过. ▁没有DAW,活合成或听取测试. 下一个验证较大的组和不平等的短语长度 。


[相接的相声部分](../examples/sdk/offline-singing/clap/vocal-player.md) 开发 6fa7fc501 + 本地变化。▁例如/sdk/offline- singing/clap/vocal_handoff.hpp pollGroup 需要口罩 。 Windows x64 clang++ C++17▁check_vocal_player.cpp通过check_ recorded_ext.py进行交接. 4个合成PCM部件,长度和起源不均,参与者为3/4/3/1/0,放行和被打碎的警卫,准确的后假PCM为44.1/48/96克Hz. 曲线和短语回归通过. ▁没有DAW或活体合成。 下一次验证主机整个排程暂停 。


[自动相声排程](../examples/sdk/offline-singing/clap/vocal-player.md) 开发 6fa7 fc501 + 本地变化。▁例如/sdk/offline- singing/clap/vocal_schedule.hpp VocalSchedule。 Windows x64 crange++ C++17▁check_vocal_player.cpp▁checkSchedule▁通过check_ recorded_交付.py. 合成 PCM▁二道,直接事件等同44.1/48/96克Hz x 1/257/512帧;同位ID相邻并相分离出出提示,求取,阻断工人拒绝. 曲线和短语回归通过. ▁没有DAW或活体合成。 下一次验证外部主机节奏编辑并计划更改 。


[Tempo 编辑回放](../examples/sdk/offline-singing/clap/vocal-player.md) 开发 6fa7 fc501 + 本地变化。 例/ sdk/ 离线- singing/clap/vocal_schedule.hpp Vocal▁Transport and compress_voice.py recorded-policy/3▁通过 recording_voice-py.py。 Windows x64 crang++ C++17 和 CPython 检查_ recorded_ext.py +▁check_vocal_player.cpp▁checkTempo. 合成 /s/ 3000至3750帧,120/60至96/80 BPM,主机提供出出1 680个锚,双回放测试PCM,15ms已淡出并精确地在44.1/48/96克Hz x 1/257/512帧后取出后取出样品. 曲线和短语回归通过. ▁没有DAW,活合成或听取测试. 下一个自动调速锚地映射 。


[队列节奏变化](../examples/sdk/offline-singing/clap/vocal-player.md) · 开发6fa7fc501 + 本地变化。▁例如/sdk/offline- singing/clap/tempo_anchor.py 声波-tempo-anchor/1和声波_chedule.hpp Vocal▁Transport队列/cancel。 Windows x64 CPython and crang++ C++17▁check_ recorded_ext.py plus▁check_vocal_player.cpp▁checkTempo. 互联网档案馆的存檔,存档日期2013-12-20. 工人在120/60至96/80 BPM中标出1680分,精确的预定/直接PCM对等,为44.1/48/96克Hz x 1/257/512帧,PPQ转换和5次拒绝. 曲线和短语回归通过. ▁没有DAW或活体合成。 ▁主机在过渡通过之前和期间寻求取消. 下一次检查主机绑定 。


[已核实的录制](../examples/sdk/offline-singing/clap/vocal-player.md) 开发 6fa7fc501 + 本地变化。▁例如/sdk/offline- singing/clap/resander_voice.py -- recording-recept and receive_recordings.py record-render/1, 仅用完整包的可信任的工人▁stdout。 Windows x64 CPython 和 crang++ C++17 检查_已记录_交付.py并检查_vocal_player.cpp --tempo-pair. 将440/220 Hz信号分出两个分数,8个装订拒绝,精确的开关检查在44.1/48/96 kHz x 1/257/512帧. 曲线和短语回归通过. ▁没有DAW,活合成或听取测试. 下一个本地主机装订 。


[原生记录接收器](../examples/sdk/offline-singing/clap/vocal-player.md) ^ 开发 6fa7fc501 + 本地变化. example/sdk/offline- singing/clap/ recorded_host.hpp 并用 sdk/cpp/src/byte_identity_win.cpp 检查_ recording_host活字.cpp. Windows x64 clang++ C++17▁通过检查_ recorded_delive.py 与可信赖的 Python 工人▁stdout. ▁两个合成声音为440/220 Hz,原生回放为257-帧回放为44.1/48/96克Hz,通过放出精确的后失效PCM,9个无效输入外加路由和得分比针不匹配检查. 曲线和短语回归通过. ▁不进行DAW,原生合成或听取试验. 接下来是整合东道方工人的调度


[原生元音 MIDI 示例](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发 6fa7 fc501 + 本地变化. example/sdk/offline- singing/clap/formats_instrument.hpp,▁check-format-instruction.cpp Windows x64 clang++ C++17/20, 549个元音/键表和MIDI区块平分 1/257/512,在44.1/48/96 kHz.▁check_formatant_spectrum.py C++/17 vs SDK_sing._setrum 854表,24136个调谐音最大常振误差4.228e-6或更低. 仅举一例. ▁没有实际的提高妇女地位司、最后期限、监听或配合。 下回接合拍车


[本地计时 IPA 音节](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发 6fa7 fc501 + 本地变化. example/sdk/offline- singing/clap/formant_ sylliable.hpp 和▁check_formant_instrument.cpp Windows x64 clang++ C++17/20, MIDI 69, 44.1/48/96 kHz 90 CV对,最大计划发端出错 <0482▁主机框架, 边界 PCM 错误 <3e-8对样本插值. 词组会加入,会弯曲,会休息,会寻求和块 1/257/512.▁check_format_spectrum.py元音回归通过. ▁没有 DAW 、 监听或表达的发端验证 。 接下来的鼻腔相通


[原生发作](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发 6fa7fc501 + 本地变化。▁例如/sdk/offline- singing/clap/format_ sylliable.hpp,▁check_format-instrument.cpp和check_framant_spectrum.py。 Windows x64 C++17/20, 17发出相×9个元音▁在MIDI 69, 44.1/48/96 kHz, 放置错误 <0.495帧. ▁两个银行,5306 表示样本对 Python, 最大 s16 错误 1(在爆炸前停止). 仅举一例. ▁没有DAW,听或者公开的ABI验证. 下个测试独立的摩拉底鼻和词组过渡.


[原生的喉咙](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发6fa7fc501 + 本地变化. 例/sdk/下行- singing/clap/format_instrument.hpp和相声-player.hpp,明确IPA U+0274和帧-零回路锚. Windows x64 C++17/20▁check_formant_instrument.cpp, 44.1/48/96 kHz 相接并被隔离,弯曲,休息, 1/257/512, 求取.▁check_ formant_spectrum.py 976表, 27584口琴对 Python, 最大出错 <0.000004290. C++17▁check_vocal_player.cpp▁有铅.ostfpcm通过. 仅示例,不录入选择, DAW 或监听测试. 接下来比较背景的鼻部目标 。


[原生鼻环境](../examples/sdk/offline-singing/clap/formant-instrument.md) 开发 6fa7fc501 + 本地变化。▁例如/ sdk/offline- singing/clap/formant_ sylliable.hpp link Nasal 和 声- player.hpp 延迟循环混合 。 Windows x64 C++17/20▁check_formant_instrument.cpp 44.1/48/96 kHz,五种上下文,固定IPA,休息/通道隔离,弯道,1/257/512和求取.▁check_ formant_spectrum.py 1220表,34480口琴对Python,出错 <0.000004290. C++17▁check_vocal_player.cpp通过. 重建实例消费者。 ▁没有DAW或监听测试。 下一个封面绑住鼻音


[原生鼻结](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发 6fa7fc501 + 本地变化。 例/ sdk/ 离线- singing/ clap/ formant_ sylliable. hpp 准备 NasalTies 和 voice_ speak.hpp 准备 WithPitchOffsets。 Windows x64 C++17/20▁check_format_instrument.cpp▁checkTies▁二跑,44.1/48/96 kHz,区块 1/257/512,寻求,拒绝和分数接取. C++17▁check_vocal_player.cpp▁有铅.ostfpcm. 仅举一例. 东道主宣布联系。 转动起形剂. ▁没有DAW或听测试。 接下来比较投出特定成型表.


[原生鼻音投球表](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发 6fa7fc501 + 本地变化。▁例如/sdk/离线- singing/clap/format_ sylliable.hpp NasalRun.useKeyTables and sigm-player.hpp, Windows x64 C++17/20▁check_format-institution.cpp▁checkKeyTetables▁二库,44.1/48/96 kHz,相位,鼻过渡,1/257/512并寻求。 MIDI 69至81 vs 持有 81,峰值绝对谐振相差 (1-10) <0.0000562. C++17▁check_vocal_player.cpp通过. 重建实例客户端 。 弯道还是会变形的 ▁没有DAW或听测试。 下一回检查银行后置发音路由.


[原生词组选择](../examples/sdk/offline-singing/clap/formant-instrument.md) 开发 6fa7 fc501 + 本地变化。▁例如/sdk/离线- singing/clap/formant_lyric.hpp 准备 Lyric。 Windows x64 C++17/20▁check_formant_instrument.cpp▁checkLyrics and▁check_ formant_spectrum.py. 118 kana,354 pick▁match vs Python,等同文本/reading/IPA的相同PCM,22个在第二岸缺失的U+026F诊断. 单曲预分出kana,主机选择IPA变体. ▁没有DAW或听测试。 下一次检查多单元主机短语路由 。


[原生主机词组](../examples/sdk/offline-singing/clap/formant-instrument.md) 制定6fa7fc501 + 本地变化。▁例如/sdk/离线- singing/clap/formant_plate.hpp FormantPhase 工人计划。 Windows x64 C++17/20▁check_format_instrument.cpp▁checkHostPphase 6个注解4个单元,44.1/48/96克Hz,区块1/257/512,休息,找,失败的银行开关保存回放. PCM与手册IPA相匹配. C++17 成型器.md 准备Host和准备 相接已建立和渲染. 单行道,只支持kana或主机解读. ▁没有DAW或听测试。 接下来核查同时存在的独立车道.


[原生主机综艺节目](../examples/sdk/offline-singing/clap/formant-instrument.md) 开发 6fa7 fc501 + 本地变化。▁例如/sdk/下行- sing/clap/formant_ semble.hpp Formant Ensemble 和 voice_ speak.hpp 共享接线对齐。 Windows x64 C++17/20▁check_formant_instrument.cpp▁check HostEnsemble 2 broade vs s solo, 44.1/48/96 kHz, 1/257/512,主机被放大了120到60个BPM,范围,孤立的银行开关和回滚. 16个完全相同的bround x 257帧. C++17 向导并检查_sustain_worker.py通过. 禁止监听或限时测试 下一次验证主机已准备好的声音的交接 。


[原生主机交接](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发6fa7fc501 + 本地变化. example/sdk/offline-sing/clap/formant_handoff.hpp FormantHandoff, formatt_usemble.hpp sampleRate. Windows x64 C++17/20▁check_formant_instrument.cpp▁checkSwitch at 44.1/48/96 kHz, 1/257/512 and full block, 2 broade, 不变铅PCM, pick edit, 221/240/480-frame 淡出,迟到,工人回收和每分12个取消赛. C++17开关Chorus指南通过. ▁一个生产者和消费者,仅持续运输。 ▁没有DAW,最后期限或监听测试. 接下来是无序运输。


[原住地运输](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发6fa7fc501 + 本地变化。▁例如/sdk/离线- singing/clap/format_transport.hpp Formant▁Transport。 Windows x64 C++17/20▁check_formant_instrument.cpp▁check▁Transport at 44.1/48/96 kHz:▁二起起起伏, 1/257/512和整块PCM平分, 1/7/113/257-帧回转,后起伏找取,起伏和漏跑,每起取消比赛12起. C++17 循环 Duo 指南通过. ▁一个生产者和消费者。 精确剪切可能点击 。 ▁没有DAW,最后期限或监听测试. 接下来的测试传输,有录音的语音材料.


[录音和原生的树干](../examples/sdk/offline-singing/clap/vocal-player.md) 开发 6fa7fc501 + 本地变化。▁例如/ sdk/offline- singing/ clap/ recorded_ commble.hpp Recorded Ensemble: prepare 。 Windows x64 C++17/20▁check_ recorded_host.cpp▁checkMixed▁通过check_recorded▁_ description.py,合成固定装置,混合原生和录制-reserve/1道,44.1/48/96克Hz(49613/5400/108000帧),48克Hz统一PCM精确,257帧块,范围,313帧环,隔离开关和7个拒绝. C++17 成型回归和向导拒绝通过. ▁没有原始的语音库导入, DAW 或监听测试. 下一次验证录制的摩拉选择和投出标记 。


[已登记的银行票据](../examples/sdk/offline-singing/clap/vocal-player.md) · 开发 6fa7fc501 + 本地变化. example/sdk/offline- singing/clap/ recorded_alias.py prepare_bank_note, recording_voice.py 本地投球分数,bank_ note.hpp. Windows x64 CPython和 C++17/20▁check_bank_note.py 合成 PCM16 44.1/48克Hz, C++活性CP932别名 11/11 MIDI 65 估计出错 <=1.73分, 44.1/48/96克Hz 257-frame并寻求等价.▁check_ recorded_voice.py,▁check_retune.py和check_ recoorded_plate.py通过. ▁没有私人的音频捆绑, DAW 或监听测试。 接下来将纸币与主干运输整合.


[注册银行](../examples/sdk/offline-singing/clap/formant-instrument.md) 开发 6fa7fc501 + 本地变化。 例/ sdk/ 离线 sing/ clap/formant_ seremble.hpp 仅编写 Voices 参考。 Windows x64 C++17/20 + CPython▁check_bank_note.py合成校正,C++17 MIDI 65上有11个日本私人音符并被合成和谐. 44.1/48/96 kHz,精确kana/IPA和257帧等分,范围与交接,拒绝保存状态. C++17 检查_格式_仪器.cpp,检查_格式-光谱.py,检查_记录_交付.py和向导通过. ▁没有DAW,听或者公开的ABI的声称. 下一个涵盖持续多音符单位和整个记录过渡的表达方式。


[持有的银行音节](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发 6fa7fc501 + 本地变化。▁例如/sdk/offline- singing/clap/format_semble.hpp BankGate: 接续引用。 Windows x64 CPython + C++17/20▁check_bank_note.py校正,C++17 local /sa/▁在MIDI 65,44.1/48/96 kHz. 3个有弯曲和放行的音符 匹配一个连续的样本, 寻找,下一个皮卡 和没有休息,▁八次拒绝。 C++17 指南通过. 恒定速度,速度会变快 ▁没有公开的API,DAW或监听主张. 接下来支持在录音期间持续动态。


[持有的注解动态](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发 6fa7fc501 + 本地变化. example/sdk/offline- singing/clap/vocal_player.hpp notelevel, sample_plate.hpp 和 formant_semple.hpp hpp 所持速度 。 Windows x64 CPython + C++17/20▁check_bank_note.py校正,C++17 local /sa/, 44.1/48/96 kHz. 速度 100/32/127 vs 独立信封,峰值绝对错误 <4e-7发布前. 中取取取取入取取取出取取取去取取取回取取取快再取取取用取取取来取取取,取取取已取取取的已取取出去取取出而取出取出取入取出取去取出取回取出取来取出取用取出取自取出取的取出取而取出. C++17 向导,成型谱和所记录的送出回归通过. 仅获得,没有公开的API,DAW或监听要求. 下一次测试外部连续表达曲线比被记录的短语.


[变相增益曲线](../examples/sdk/offline-singing/clap/formant-instrument.md) 开发 6fa7fc501 + 本地变化。 例/ sdk/ 离线- singing/ clap/formant_ commble.hpp Formant Ensemble: setGainCurve。 Windows x64 CPython and C++17/20▁check_bank_note.py校正,C++17▁日本银行11/11,44.1/48/96 kHz. 独立干法收益与257个框架块的参考PCM、512个框架范围以及1291个框架回转相匹配,7个无效编辑被拒绝。 C++17 向导,▁check_formant_spectrum.py,▁check-record_Production.py 包括check_record-host.cpp 已校验回放收益通过. ▁只有工人准备的振幅。 ▁没有公开的API,DAW或监听主张. 下一封封面主机直播歌手交换机的表达事件.


[活干表达式](../examples/sdk/offline-singing/clap/formant-instrument.md) 开发 6fa7fc501 + 本地变化。▁例如/sdk/离线- singing/clap/formant_handoff.hpp FormantHandoff: renderWith Expression。 Windows x64 CPython and C++17/20▁check_bank_note.py校正,C++17▁日本银行11/11,44.1/48/96 kHz. ▁两架飞机在合成到银行交接过程中得到的改变 符合113帧对全PCM。 8个被拒绝的批次保留了队列,位置和输出. C++17 向导,成型谱和所记录的送出回归通过. 持续运行,只有固定的飞机。 ▁没有公开的API,DAW最后期限或监听要求. 下一次验证横跨不连续传输和回路变化的活性表达式 。


[运输表达式](../examples/sdk/offline-singing/clap/formant-instrument.md) 开发 6fa7fc501 + 本地变化。 例/ sdk/ 离线- singing/ clap/formant_transport.hpp 发布 With Levels/nderAtWith Expression,干-expression.hpp与format_handoff.hpp共享。 Windows x64 CPython + C++17/20▁check_bank_note.py校正和C++17▁日本样本11/11在MIDI 65,44.1/48/96 kHz. 1/7/113室,精确的37个框架对等,等级无效,分级的ID并寻求重置. C++17 向导,成型谱和所记录的送出回归通过. 分离出交接和运输测试. ▁没有公开的API,DAW最后期限或监听要求. 下一次验证循环回放时歌手更改的单一主机路径 。


[循环歌手切换](../examples/sdk/offline-singing/clap/formant-instrument.md) 开发 6fa7fc501 + 本地变化。▁例如/sdk/离线- singing/clap/format_transport.hpp 发布Switch。 Windows x64 CPython + C++17/20▁check_bank_note.py校正和C++17▁日本标本11/11在MIDI 65,44.1/48/96 kHz.▁checkLoopswitch 合成到注册语音,113帧回路有增益斜道和曲线,精确的37帧等分,光标被错过并被中断了淡出. C++17 向导,成型谱和所记录的送出回归通过. 单一待定过渡。 ▁没有公开的API,DAW最后期限或监听要求. 接下来通过独立的插头消费者验证主机回调预算和整合.


[活的 CLAP 成型剂](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发6fa7fc501 + 本地变化.例/sdk/离线- singing/clap/live_formaters.cpp和活-formatants.h,实验性CLAP 1.2.7例0.1.0. Windows x64 LLVM-MinGW C++17▁check_live_formants.cpp▁加载活.clap,MIDI 2频道,IPA和歌手选择不活动时,113/257对等与9216帧,重置和拒绝检查. 44.1/48/96 kHz p99 56.73.1.51.6 Wes for 256帧,2000调用/速率有2个被持有的音符. ▁没有DAW,音频设备,监听或公开SDK ABI索赔. 接下来将 Lyric 和 CV 排序连接到动态主机 。


[现场CLAP歌词](../examples/sdk/offline-singing/clap/formant-instrument.md) 发展6fa7fc501 + 地方变化。 examples/sdk/offline-singing/clap/live_formants.cpp 和活性成型剂.h,实验性CLAP 1.2.7 实例 0.2.0 live-lyrics/1. Windows x64 LLVM-明格W C++17/20 检查_live_formaters.cpp▁两条MIDI行, kana/reading ▁对IPA,歌手重建, 113/257 vs 9216▁对等 44.1/48/96 (原始内容存档于2013-10-12). kHz. 持有元音基准 C++17 256-帧超支 2/2000 ▁在96千赫时,较早的不完整建筑 5/2000 ▁在44.1, C++20▁无。 禁止监听或限时监听 ▁下次连接已记录的银行到动态主机 。


[现场CLAP录音](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发6fa7fc501 + 本地变化。▁例如/sdk/离线- singing/clap/live_formaters.cpp和活-formats.h 实验性CLAP 1.2.7 例0.3.0活-记录/1。 Windows x64 C++17/20 独立检查_live_formants.cpp +▁check_bank_note.py-clap校正与 C++ 17 本地日语录音 MIDI 65. ▁有录音的旋律,合成和谐,不活跃的歌手变化,10个拒绝,113/257 vs 8192 blocks at 44.1/48/96 kHz. ▁没有真实的DAW,记录的回调截止日期或监听请求. 下个处理 CLAP 内部活动歌手过渡 。


[直播 CLAP 程序](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发6fa7fc501 + 局部变化.例/sdk/下行- singing/clap/live_formaters.cpp和活-formatants.h 实验性CLAP 1.2.7例0.4.0活-程序. Windows x64 C++17/20 独立检查_live_formants.cpp +▁check_bank_note.py-clap校正,C++17 本地日语录音 11/11. 44.1/48/96 kHz,下注选择,程序返回,频道隔离,回滚. C++17 1000个切换区块每速率与和谐相通,256帧,不超支. 持有元音测试1/2000每分44.1分和96克Hz. ▁没有DAW或听测试。 下一个连接主机搜索和 Lyric 光标恢复 。


[Live CLAP 寻找](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发6fa7fc501 + 本地变化。 例/sdk/离线- singing/clap/live_formaters.cpp和活-formats.h 实验性CLAP 1.2.7例0.5.0活-seek/1。 Windows x64 C++17/20▁check_live_formaters.cpp +▁check_bank_note.py-clap, C+++17 本地日语 11/11. 44.1/48/96克Hz位置,检查点与控制器重放以及程序1,113/257个区块中准确的4096个样本,▁stale拒绝. C++17以44.1为元音3/2000的超音速,以96kHz为交换1/1000. ▁没有DAW或听测试。 接下来将自动传输映射整合到一个独立的主机中.


[CLAP 时间表主机](../examples/sdk/offline-singing/clap/formant-instrument.md) 开发 6fa7fc501 + 本地变化。 例/ sdk/offline- sing/clap/ live_timeline.hpp▁主机适配器,用于无变化的活塞克/1 CLAP 例0.5.0. Windows x64 C++17/20▁check_live_formaters.cpp +▁check_bank_note.py --clap,C++17 本地日文 11.11. 44.1/48/96克Hz,六通求取, 1/7/113-帧回路和37-帧分拆对直接MIDI,停止,▁stale和重放限制检查. 持有 C++17 元音基准1/2000▁在96 kHz 时超额. 需要主机集成和有节奏的MIDI. ▁没有DAW、监听或时间期限要求。 下一次测试修订会随着主机节奏编辑而改变.


[CLAP 节奏主机](../examples/sdk/offline-singing/clap/formant-instrument.md) 发展6fa7fc501 + 地方变化。 examples/sdk/offline-singing/clap/live_tempo.hpp ▁未修改 CLAP 示例的主机适配器 0.5.0. 视窗 x64 C++17/20 检查_live_formatants.cpp + 检查_bank_note.py-clap, C++17▁日本录音 11/11. 44.1/48/96 kHz, 120至80 BPM 步骤编辑、 精确地合成和记录 seek/loop PCM 与直接帧排程,负接取, revision/order/overflow 检查。 Python_在15个位置上进行小时比较. 离线重出炉了 ▁没有真正的提高妇女地位司, 监听或最后期限要求。 下一个处理连续主机节奏变化, 并准备替换时间表 。


[CLAP 活节奏开关](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发 6fa7 fc501 + 本地变化. 例/ sdk/offline- singing/clap/live_timeline.hpp 和 live_tempo.hpp▁主机例,用于无变化的 CLAP 0.5.0. Windows x64 C++17/20▁check_live_formaters.cpp +▁check_bank_note.py-clap, C++18▁日本录音11/11.44/1/48/96克Hz,120至80 BPM预定开关,准确合成并录制的PCM vs直接排行. 更改了过去 MIDI 拒绝 。 仅以相接相接相相接. ▁没有提高妇女地位司、监听或截止日期要求。 下一次验证同步主机队列和连续节奏坡道 。


[CLAP 节奏队列](../examples/sdk/offline-singing/clap/formant-instrument.md) 发展6fa7fc501 + 地方变化。 examples/sdk/offline-singing/clap/live_tempo.hpp LiveTempoQueue, CLAP 示例 0.5.0. Windows x64 独立 C++17/20 检查_live_formatants.cpp + 检查_bank_note.py-clap, C++17▁日本录音 11/11. 44.1/48/96 (原始内容存档于2013-10-12). kHz. 固定分出两道线程, 1 000 cancelled/rejected 请求和每次1次申请。 单独的257个框架 on-time/late PCM检查. 固定回放的最后期限已错过 。 ▁没有提高妇女地位司、监听或截止日期要求。 ▁在搜索和循环之间等待编辑的下一个地址。


[CLAP 运输通行证](../examples/sdk/offline-singing/clap/formant-instrument.md) 开发 6fa7fc501 + 本地变化。▁例如/sdk/offline- singing/clap/live_timeline.hpp 和 live_tempo.hpp postFor for CLAP 例0.5.0. Windows x64 独立 C++17/20▁check_live_formancants.cpp +▁check_bank_note.py-clap, C++18 日语录音 11/11. 44.1/48/96 kHz,在搜索,停止,重启和循环后被否决的旧工作,113/339/350帧匹配了直接调度. 遗事寄出无所入. 超过期限,没有DAW或监听测试。 下一项措施是在同时回放下进行运输工作。


[CLAP 呼吸包](../examples/sdk/offline-singing/clap/formant-instrument.md) 开发6fa7fc501 + 本地变化. 例/sdk/离线- singing/clap/live_formaters.h和活-formats.cpp CLAP 例0.6.0活-呼吸/1 + 声-玩.hpp Airstop. Windows x64 独立的 C++17/20 检查_live_breaths.py,▁check_live-formants.cpp 和▁check_bank_note.py-clap,C++17▁check_vocal_player.cpp和日语录音11/11. 44.1/48/96 kHz,明确SDK 吸气/呼气,CC20/21关卡,仅限空站,寻取和循环. 各种节目的频道约束一直存在。 单独的回放截止时间超时 。 ▁没有DAW或听测试。 接下来将呼吸资产绑入歌手节目中.


[CLAP 程序呼吸](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发6fa7fc501 + 本地变化.例/sdk/离线- singing/clap/live_formaters.h和活-formats.cpp CLAP 例0.7.0活-程序-呼吸/1。 Windows x64 独立的 C++17/20 检查_live_breaths.py,▁check_live-formaters.cpp 并检查_bank_note.py-clap,C++17 日语录音 11/11. 44.1/48/96 kHz,每个程序吸入/呼气,缺少旗帜,有声音,同帧顺序,寻求并记录攻击. ▁主机用品在为每位歌手做准备后,验证了包. 先前的超支,没有DAW或监听测试. 下一次验证时速的气息位置 与变化的节奏相对应


[CLAP 定时呼吸](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发 6fa7fc501 + 本地变化。▁例如/sdk/offline- singing/clap/live_tempo.hpp LiveTempo: breathFrames 和定时CC20/21, CLAP 例0.7.0. 独立 Windows x64 C++17/20▁check_live_breaths.py,▁check_ live_formaters.cpp和check_bank_note.py-clap. C++17 日语录音 11/11. 44.1/48/96克Hz活出120-80 BPM跨出吸气和出气,寻找并循环相匹配的直接CC. ▁主机提供捆绑包长 。 ▁没有伸展, DAW 或听测试。 稳定的回放超支。 下一个验证来自活动程序绑定的包长 。


[CLAP 呼吸库存](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发6fa7fc501 + 本地变化. 例/sdk/offline-sing/clap/live_formaters.h和活-formats.cpp 例0.8.0活-呼吸-info/1,活-时线.hpp和活-tempo.hpp. Windows x64 C++17/20 独立检查_live_breaths.py,▁check_live-formaters.cpp 并检查_bank_note.py-clap. 44.1/48/96 kHz. 检查了活动程序长度并拒绝120至40个BPM更改保留了PCM. C++17▁在48kHz对0.7.0的明确长度,日文录音11/11. 截止日期超期。 ▁没有DAW或听测试。 接下来用程序绑定来验证歌手和银行身份.


[CLAP 语音选择](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发6fa7fc501 + 本地变化.例/sdk/下行- singing/clap/live_formaters.h和活-formatants.cpp 例0.9.0活-语音-match/1。 Windows x64 C11头,独立的C++17/20▁check_live_formaters.cpp,▁check_live_breaths.py和check_bank_note.py-clap,44.1/48/96 kHz. C++17 日语录音 11/11. 激活在银行版本更改上被拒绝,并丢失了被记录的程序. ▁主机验证资产内容 。 先前的最后期限已超过。 ▁没有DAW或听测试。 ▁下次检查通过主机项目重装保存了语音路由 。


[CLAP 语音状态](../examples/sdk/offline-singing/clap/formant-instrument.md) 发展6fa7fc501 + 地方变化。 examples/sdk/offline-singing/clap/live_formants.h 和 live_formaters.cpp 实例 0.10.0 掌声 状态和 live-voice-requirements/1. Windows x64 C11 标题, 独立的 C++17/20 检查_live_formaters.cpp,检查_liev_breaths.py和检查_bank_note.py --clap. 装入内存的重载,每件8192个样品 synth/recorded 程序相同时 44.1/48/96 (原始内容存档于2013-10-12). kHz. C++17 日语录音 11/11. 腐败和缺失的资源遭到拒绝。 ▁主机必须恢复得分和资产. 超过期限,没有DAW或监听测试。 接下来验证完整的主机事件序列随着程序变化和呼吸而得到恢复.


[CLAP▁主机召回](../examples/sdk/offline-singing/clap/formant-instrument.md) 发展6fa7fc501 + 地方变化。 examples/sdk/offline-singing/clap/live_recall.hpp CLAP 实例的主机适配器 0.10.0. Windows x64 独立检查_live_formaters.cpp和检查_bank_note.py-clap. 44.1/48/96 kHz, 257 vs 113 帧块, 完整的PCM 和▁三条搜索在重新装入后与程序开关相匹配, 定时吸气, 节奏步骤, 弯曲和表达. C++17 本地日文11个单元 C++20▁二个单元. 东道方用品和资产得分。 截止日期超期。 ▁没有DAW或听测试。 ▁下次用独立的管弦光标验证多通道回放 。


[CLAP▁二重奏回忆](../examples/sdk/offline-singing/clap/formant-instrument.md) 发展6fa7fc501 + 地方变化。 examples/sdk/offline-singing/clap/live_tempo.hpp LiveTempo:: 命令: perChannel for CLAP 示例 0.10.0. Windows x64 独立检查_live_formaters.cpp和检查_bank_note.py-clap. 完全单 PCM 时 44.1/48/96 kHz 和▁三条搜索在两道调回后配有开关、接车、定时吸气和节奏编辑。 C++17 日文 11+2 个单元, C++17/20 试验2+2。 东道方用品和资产得分。 截止日期超期。 ▁没有DAW或听测试。 接下来验证音符内部的表达和投出过渡.


[CLAP 语言表达](../examples/sdk/offline-singing/clap/formant-instrument.md) 发展6fa7fc501 + 地方变化。 examples/sdk/offline-singing/clap/live_formants.h 和 live_formaters.cpp 实例 0.11.0 live-articulation/1, live_ recall.hpp 和相声_播放器.hpp. Windows x64 C11 标题, 独立的 C++17/20 检查_live_formaters.cpp,检查_bank_note.py --clap和检查_liev_breaths.py at 44.1/48/96 (原始内容存档于2013-10-12). kHz. C++17▁check_vocal_player.cpp 所有权和日文11个单位所持注,3个搜索匹配. (原始内容存档于2019-03-27). Elected-lected CC22. 单独的最后期限超时。 ▁没有DAW或听测试。 接下来验证投出过渡和计时的纸币内手机.


[CLAP 投球滑翔](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发6fa7fc501 + 本地变化. 例/sdk/离线- singing/clap/live_formaters.h和活-formats.cpp 0.12.0活-滑翔1,声-player.hpp. Windows x64 C11头, C++17/20▁check_live_formaters.cpp 相重叠键,弯曲,CC22,皮克排除和两个精确求取为44.1/48/96 kHz. C++17 检查_vocal_player.cpp 横跨后在0.001源框下方的斜坡出错.▁check_bank_note.py --clap和check_live_breaths.py通过. 稳定回放截止时间超时. ▁没有DAW或听测试。 下个覆盖短放缺口和门特异性曲线.


[CLAP 释放窗口](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发6fa7fc501 + 本地变化. 例/sdk/下行- singing/clap/live_formaters.h和活-formats.cpp 0.13.0活-phrasing/1,相声-player.hpp. Windows x64 C11头, C++17/20▁check_live_formaters.cpp 3/12▁ms 释放边界,出站口盖,空隙求取于44.1/48/96 kHz. C++17 检查_vocal_player.cpp pedal/重置和无声漏洞.▁check_bank_note.py --clap和check_live_breaths.py通过. 96 kHz最后期限超时. ▁没有DAW或听测试。 下一次验证每个纸币手势排除和计时的纸币内手机.


[CLAP 注释条目](../examples/sdk/offline-singing/clap/formant-instrument.md) 发展6fa7fc501 + 地方变化。 examples/sdk/offline-singing/clap/live_formants.h 和活体成份. cpp 0.14.0 live-entry/1, live_ recall.hpp 和相声_播放器.hpp. Windows x64 C11▁页眉, C++17/20 检查_live_formaters.cpp▁两个程序,弯曲,CC22和精确求取 44.1/48/96 (原始内容存档于2013-10-12). kHz. C++17 检查_vocal_player.cpp 条目斜坡并检查_bank_note.py --clap 11+2 recall,▁check_live_breaths.py regress. 截止日期超期。 ▁没有DAW或听测试。 ▁下次验证延迟的表达式和电话调度 。


[CLAP 元音条目](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发6fa7fc501 + 本地变化. 例/sdk/离线- singing/clap/live_formaters.h和活-formats.cpp 0.15.0活-invers/2,活- recall.hpp和声-player.hpp. Windows x64 C11头, C++17/20▁check_live_formants.cpp 合成元音条目和两条求取于44.1/48/96 kHz. C++17▁check_vocal_player.cpp 弯曲并标记界限,check_bank_note.py --clap 日语前缀和11+2▁二重奏回放. C++20 2+2 recover,▁check_live_breaths.py回归通过. 禁止监听或限时监听 下一次验证注内定时的更改 。


[CLAP 定时短语](../examples/sdk/offline-singing/clap/formant-instrument.md) 开发 6fa7fc501 + 本地变化。 例/ sdk/offline- singing/clap/live_ speaten.hpp, live_tempo.hpp , live- recall.hpp。 CLAP 0.15.0. 0 的主机实例. Windows x64 C++17/20▁check_live_formants.cpp 5分时合成IPA单元超过3个音符,节奏步骤, Stale▁map 和 3求取于44.1/48/96 kHz. C++17 引导片段和6,000分节奏位置, 检查_ bank_ note.py -- clap 和▁check_lives_breaths.py regress. 96 kHz 最后期限被突破 。 ▁没有DAW或听。 下一次验证分数ID和记录标记的绑定.


[CLAP 分数绑定](../examples/sdk/offline-singing/clap/formant-instrument.md) 开发 6fa7fc501 + 本地变化。▁例如/sdk/offline- singing/clap/live_ score.py 和 live_score.hpp▁主机适配器,用于 CLAP 0.15.0. Windows x64 CPython, C++17/20▁check_live_formants.cpp -- score by▁check-live_score.py at 44.1/48/96 kHz.▁二重奏.stf voices 分开,一个音符上有两个单元. 精确的笔记启动搜索 。 皮奇曲线排除. 不准监听 也不准保证最后期限 下一个地图作者的投出曲线 。


[CLAP 投出曲线](../examples/sdk/offline-singing/clap/formant-instrument.md) 开发 6fa7fc501 + 本地变化。 例/ sdk/offline- singing/ clap/ live_ score.py, live_score.hpp, live-formaters.h,活_formatants.cpp和声-player.hpp。 CLAP案例0.16.0活-pitch/1. Windows x64 CPython, C11 标题 C++17/20▁check_live_formaters.cpp -- score by▁check_ live_score.py at 44.1/48/96 kHz. 线性与步分,节奏变化,CC22和两个精确的搜索. C++17 检查_vocal_player.cpp 坡道,检查_bank_note.py --clap 11+2和检查_live_breaths.py. 截止时间按所有三种费率计算。 ▁没有DAW或听测试。 下一次以内部匹配的时间验证投出 。


[正在唱 DSP C++17](../sdk/singing-dsp/README.md) 发展6fa7fc501 + 地方变化。 sdk/singing-dsp/include/ostf/singing.hpp 财务报告和审定财务报表 example/main.cpp. Windows x64 LLVM- MinGW 窗口 23.1.6计算 4.5.1,独立迁移的 C++17/20 消费者 44.1/48/96 kHz,▁两个声音, 准确 1/257 PCM (中文(简体) ). examples/sdk/offline-singing/clap/live_formants.cpp 0.17.0 使用 SDK, 检查_ live_ score.py 内部对齐和曲线, C++17 检查_vocal_player.cpp 源位和检查_bank_note.py.py-11+2, 检查-live_breaths.py。 截止日期超期。 ▁没有真正的DAW,▁听或稳定ABI。 仅限本地来源快照 。 接下来验证主机独立的样本和表达式的等同性.


[唱出DSP送货单](../sdk/singing-dsp/README.md) 发展6fa7fc501 + 地方变化。 sdk/singing-dsp/include/ostf/singing/pitch_gesture.hpp 和相声_播放器.hpp, examples/sdk/offline-singing/clap/live_score.py, live_score.hpp, live-formaters.cpp 数据输入系统 0.18.0. Windows x64 LLVM-明格W C++17/20, 44.1/48/96 kHz, 检查_ live_ score.py LSP1/2/3口音 配音 精准的PCM C++17▁check_vocal_player.cpp 分离空气,check_bank_note.py 11+2,check-lives_breaths.py. 重建C++消费者. ▁每个音符一个口音。 ▁没有真正的DAW, 监听或最后期限保证。 下一次验证记录和现场表达等同.


[正在唱 DSP 分层投出](../sdk/singing-dsp/README.md) · 开发6fa7fc501 + 本地变化. sdk/ sing-dsp/包含/ostf/ sing/pitch_gesture.hpp和example/main.cpp. Windows x64 C++17/20,44.1/48/96 kHz. examples/sdk/offline-sing/clap/live_score.py和活_score.hpp. 检查_live-score. py 以0.18.0 CLAP为例,分层回放对接0.001%以内的三个独奏,口音,节奏步骤和求取. recorded_Production.py.▁check_cord-corded-priend.py:440 Hz at 48 kHz,7个PCM投放量估算 1.70分以内. ▁同种重叠被拒绝. 禁止监听或限时监听 接下来验证语音库等同性和相通相通的手势时间.


[唱出 DSP 记录了元音](../sdk/singing-dsp/README.md) 开发6fa7fc501 + 本地变化。 sdk/ sing-dsp/包含/ostf/ sing/ record_vowel.hpp 和 example/main.cpp。 Windows x64 C++17/20 工人,220至440 Hz保留了880 Hz的峰值和前缀,有7个拒绝. example/sdk/offline-sing/clap/check_bank_note.cpp和check_Bank_not.py --光谱-clap,corded_voice.py全速测量. CLAP 0.18.0 独立接收器. C++17 11个日本私人单位在MIDI 65,48 kHz的投出中位误差低于0.05%,C++20▁两个校正速率在键54/60. 44.1/48/96 kHz 求取和两相声PCM相配. ▁没有DAW,监听或召回保证. 下一次验证单位之间的相位对接,并改变活投.


[正在唱 DSP 元音相间](../sdk/singing-dsp/README.md) · 开发6fa7fc501 + 本地变化. sdk/ sing-dsp/包含/ostf/ sing/vocal_player.hpp和例/main.cpp相干. Windows x64 C++17/20 44.1/48/96 kHz,循环时正常峰值错误低于0.001,密钥变化和弯曲. example/sdk/offline-sing/clap/live_formants.h和活_formatants.cpp0.19.0,check_live-formaters.cpp-phase:倒置了440 Hz,在两个前缀自由元音行上选入,攻击和CC22,113/257完全相同. 单独的 C++17 检查_ bank_note.py -- s光谱 -- clap 11+2 默认关闭. ▁在同时检查时,在44.1/48/96克Hz时,在C++17 1/0和C++20 0/2/2预算的基础上,2000年被持有的通道载荷×256克. 禁止监听或限时监听 下一次在不移出记录的光谱信封的情况下验证更改的发音 。


[正在唱 DSP 直播频谱](../sdk/singing-dsp/README.md) · 开发6fa7fc501 + 本地变化. sdk/ sing-dsp/包含/ostf/ sing/vowel_spectrum.hpp,相声_sample.hpp ,相声-vowel.hpp所收录的相声_player.hpp和例/main.cpp. Windows x64 C++17/20 44.1/48/96 kHz,220至440 Hz校正保留了880 Hz. example/sdk/offline-sing/clap/live_formants.h和活_formaters.cpp0.20.0,▁check_live-forments.cpp -- spectrum和 --phase,113/257完全相同. C++17▁check_bank_note.py --光谱-clap 11个日本单位,精确弯曲检查点512对113+399. ▁两个光谱校正声音,弯曲2000 x 256; C++17▁在尾端被打出0/0后; C+ 20▁同时被打入0/0/2;▁在44.1/48/96 kHz. 禁止监听或限时监听 接下来验证更长的短语和在密集记录光谱上的回调负载.


[正在唱出 DSP 周期缓存](../sdk/singing-dsp/README.md) · 开发6fa7fc501 + 本地变化. sdk/ sing-dsp/包含/ostf/ sing/vowel_spectrum.hpp和相声_player.hpp,例/main.cpp. Windows x64 LLVM-MinGW 23.1.6 C++17/20. example/sdk/offline-sing/clap/live_formaters.h和liver_formalants.cpp 0.21.0,▁check_live_ formaters.cpp -- spectrum和 --recordings-spectrrum. C++17▁check_bank.py -- specal --clap 11个日本私自录音,11个有弯曲的相声,缓存113/256同同,44.1/48/96克Hz相对RMS vs 直接低于0.000015. 96克HZ 256中位数351.3至69.8▁我们,缓存了113个错过了6/9345最后期限. 单独同时校正也错过了最后期限。 C++20▁两个校正单元. 玩家79376字节. ▁没有DAW或听测试。 接下来在多声波下验证持续密集的投出曲线和内存.


[歌唱 DSP 投出跟踪](../sdk/singing-dsp/README.md) 发展6fa7fc501 + 地方变化。 sdk/singing-dsp/include/ostf/singing/vowel_spectrum.hpp 和相声_播放器.hpp, example/main.cpp. Windows x64 LLVM- MinGW 窗口 23.1.6 C++17/20. examples/sdk/offline-singing/clap/live_formants.h 和活体成份. cpp 0.22.0, live_ recall.hpp 交付 ,▁check_live_formaters.cpp -- spectrum and▁check_bank_note.py -- tracking --clap. C++17▁两个声音,11个日本私人单位,紫外线和弯曲, 44.1/48/96 kHz, 跟踪 113/256 准确、相对的RMS对直接低于0.000205, 独立召回 257/113 96克赫兹256中位数387到100 1/4125 失事,113起失事,伤势严重 6/9345. C++20 校准. 玩家79888字节. ▁没有DAW或听测试。 LiveRecall:: Slot::表达出投出和口音恢复所有三种求取后的速率相匹配,重复投出框并拒绝混合速率. 接下来在多声波下验证同时投出和相相相还原和内存.


[唱歌的手势深度](../sdk/singing-dsp/README.md) 开发 6fa7fc501 + 本地变化 . sdk/ sing-dsp/ 包含/ostf/ sing/vocal_player.hpp 和 example/main.cpp. Vocal Action::gesture Depth,可选入的投出和口音缩放,坡道倒转和通道隔离. Windows x64 LLVM-MinGW 23.1.6 C++17/20. example/sdk/offline-sing/clap/life_formaters.h和活_formalants.cpp 0.23.0,活_ recall.hpp,通过check_live_formants.cpp通过check-bank_note.py -- tracking-clap. CC23新召回精确为257/113, 包括3起44.1/48/96克赫兹的追索。 C++17 11个日本单位, C++20 校正. 玩家 80144 字节. ▁没有提高妇女地位司、监听或期限保证。 下一次检查在节奏变化时每通手机的重刻度 。


[唱歌有时间](../sdk/singing-dsp/README.md) 开发 6fa7 fc501 + 本地变化。 sdk/ sing-dsp/ 包含/ostf/ sing/ hold_timing.hpp 和 example/main.cpp。 ▁主机-帧重回时速 HeldTargets,被钉住的收音机,相撞回滚. example/sdk/offline-sing/clap/live_tempo.hpp▁stage Held and▁check_live_formants.cpp通过check_bank_note.py -- tracking-clap. Windows x64 LLVM-MinGW 23.1.6 C++17 11个日语录音,C++20 3▁一个测试音调的明显别名. CLAP例0.23.0,120至60/240 BPM▁在元音或接取中,独立阶地图精确PCM并求取于44.1/48/96克Hz. ▁一个持有MIDI纸条,▁其他控制固定。 禁止监听或限时监听 下一个处理时间化合成行跨节奏修改 。


[歌唱修正逐渐淡出](../sdk/singing-dsp/README.md) 开发 6fa7fc501 + 本地变化. sdk/ sing-dsp/ 包含/ostf/ sing/ revision_fade.hpp, formant_transport.hpp 例/main.cpp. 例/sdk/offline-sing/clap/live_timeline.hpp并检查_live_formants.cpp,CLAP 例0.23.0. Windows x64 LLVM-MinGW 23.1.6 C++17/20,在44.1/48/96克Hz时有两个独立的分时合成实例. 调和、元音和休息期间的交接。 221/ 240/ 480 帧转换在 1e-6 内进行平滑步骤检查, 精确的前缀、 后缀、 查找和前期编辑重放 。 ▁没有真正的 DAW, 过渡期限或监听测试 。 下一次检查为小块和重复编辑的绑定交接工作 。


[唱歌准备开关](../sdk/singing-dsp/README.md) 开发 6fa7 fc501 + 本地变化 . sdk/ sing-dsp/包含/ostf/ sing/revision_fade.hpp 链和例/main.cpp. 例/sdk/offline-sing/clap/live_timeline. hpp 准备汉道克和接发,检查_live_formants.cpp,CLAP 例0.23.0. Windows x64 LLVM-MinGW 23.1.6 C++17/20,在44.1/48/96克Hz,32/64/128帧. 与普通开关相同,重叠在 1e-6 以内已淡出三分之一,求精确. C++17▁一个孤立的运行 0/288开关 加上第一个区块漏了, 最大32.5我们排除准备。 C++20 0/288 最大25.7我们,▁同时检查。 单独的C++20 96 kHz 两种光谱回路/bends测试错过了1/2000的最后期限. 不得生产DAW,限期或监听保证. 下一次验证外部插件主机的语音身份和准备寿命 。


[歌曲资源检查](../examples/sdk/offline-singing/clap/formant-instrument.md) 开发 6fa7fc501 + 本地变化 . sdk/ sing-dsp/包含/ostf/ sing/vowel_ spectrum.hpp 模式 ()和 例/main.cpp. 例子/sdk/offline- sing/clap/live_formaters.h,活_formants.cpp,活_resources.hpp,活-timeline.hpp和▁check_live_field_formans.cop. CLAP例0.24.0,Windows x64 LLVM-MinGW 23.1.6 C++17/20. ▁在44.1/48/96 kHz的节奏修订之间共用的可选确切参考。 版本, 成形尺度, 预算和无守护的开关被拒绝 。▁check_ bank_ note.py -- tracking -- clap at 48 kHz: 记录和吸入一位元的更改和模式不匹配,▁在原被销毁后检测到 。 C++17 11个日本单位, C++20 校正. ▁主机认证来源 。 ▁没有DAW或听测试。 接下来验证歌手的故意改变 和持有的笔记所有权▁通过谨慎的修改。


[正在唱另选曲](../examples/sdk/offline-singing/clap/formant-instrument.md) 开发 6fa7fc501 + 本地变化. example/sdk/offline- singing/clap/live_resources.hpp 准备 Alternate,活_timeline.hpp handoffAlternate 并检查_live_formaters.cpp. CLAP案例0.24.0. Windows x64 LLVM-MinGW 23.1.6 C++17/20,位于44.1/48/96克赫兹. 守护了第一个程序 1 选择,拥有 CC22 的所有权,▁有▁三条寻求匹配的延迟选择. ▁同帧 CC22 和纸币攻击在合成库上测试.▁check_bank_note.py -- tracking --clap▁从合成到以节奏步骤记录,C++17 11个日本单位和C++20 3 校正别名. ▁没有生产DAW或监听测试。 ▁下次检查后切换并重用已选中的插槽 。


[唱歌重复选择](../examples/sdk/offline-singing/clap/formant-instrument.md) 开发 6fa7fc501 + 本地变化。 例/ sdk/offline- singing/clap/ live_formaters.h 和活_formalants.cpp活-route/1,活_timeline.hpp route (),活_tempo.hpp▁stageSelection and▁check_live_formants. cpp. CLAP例0.25.0,Windows x64 LLVM-MinGW 23.1.6 C++17/20,在44.1/48/96 kHz. 重复的 B/A/B▁有 CC22 匹配延迟选择.▁check_bank_note.py -- tracking --clap▁有 节奏变化匹配新召回和 3 reference, C++17 11个日本单位和 C++20 3 校正别名. 拒绝固态路线,没有呼吸 和错误的身份。 ▁两个已经装入的声音。 ▁没有生产DAW或监听测试。 ▁在两个节目响起之后,第三个歌手的下一个历史保留下来。


[歌词历史](../examples/sdk/offline-singing/clap/formant-instrument.md) 发展6fa7fc501 + 地方变化。 CLAP的例子 0.26.0 例子/sdk/offline-sing/clap/live_htory.hpp▁有活_timeline.hpp 和▁check_live_formaters.cpp. Windows x64 LLVM-MinGW 23.1.6 C++17/20 (英语). 3个独立合成声音,有节奏和CC22,113帧块,3个求和回路,与44.1/48/96克Hz的单独制得的总和完全相同. 和不足的预卷哑弹。 最多16个专用实例,没有中注替换,没有生产DAW或监听测试. 下一次测试记录了各版本重叠的短语.


[唱歌有选择](../examples/sdk/offline-singing/clap/formant-instrument.md) 发展6fa7fc501 + 地方变化。 CLAP的例子 0.27.0 实例/sdk/下行- singing/clap/live_htory.hpp和检查_live_formaters.cpp. Windows x64 LLVM-MinGW 23.1.6▁check_bank_note.py -- tracking --clap with C++17 私人日语录音(11)和C++20校正别名(3). ▁两个中间音符开关,位于44.1/48/96克Hz,127个机身区块. 最大绝对差2.98023e-08 与独立平滑步相接相接,在淡出时精确求取并循环. ▁只对齐了预加载实例 。 禁止监听或限时测试 下一次检查 CV 银行的清晰跨语言电话分拆 。


[唱出元音滑动](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发6fa7fc501 + 本地变化. sdk/ sing-dsp/包含/ostf/ sing/vowel_glide.hpp plan VowelGlide 和 example/main.cpp. CLAP的例子 0.28.0 例子/sdk/offline-sing/clap/live_plate.hpp 和▁check_live_formants.cpp. Windows x64 LLVM-MinGW 23.1.6 C++17/20 (英语). 5个显式IPA或ARPAbet核,选入5-伏尔近似. 合成PCM与手动分拆单元相匹配,并寻求在44.1/48/96克Hz后进行节奏更改. ▁没有自动读取,生产DAW或听取测试. 下一次用源代码验证所记录的 CV 检查 。


[歌唱录制了滑翔机](../examples/sdk/offline-singing/clap/formant-instrument.md) 发展6fa7fc501 + 地方变化。 CLAP的例子 0.29.0 例/sdk/下行- singing/clap/ recorded_glide.hpp,▁check_live_formants.cpp和check_bank_note.py -- tracking-clap. Windows x64 LLVM-MinGW 23.1.6 C++17 日语录音 C++20 校正别名. 明确S AY和IPA在一纸纸上为sa + i,120至80 BPM,113个方格块,精确直接MIDI和2个要求为44.1/48/96 kHz. ▁没有自动读取,生产DAW或听取测试. 下个扩展录入的路由到混合词组.


[演唱录制的词组](../examples/sdk/offline-singing/clap/formant-instrument.md) 发展6fa7fc501 + 地方变化。 CLAP 实例 0.30.0 examples/sdk/offline-singing/clap/recorded_glide.hpp 已录入的Phase, live_tempo.hpp sattackFrame和通过check_bank_note.py -- tracking --clap检查_live_formants.cpp. Windows x64 LLVM- MinGW 窗口 23.1.6 C++17 私人日语录音和C++20校正别名. 3个音符,4个单元,日文读取 / 明确 S AY / kana, 节奏步骤, 条子和休息。 127帧的回放与直接的MIDI相匹配, 4个精确的求取 44.1/48/96 (原始内容存档于2013-10-12). kHz. ▁一个键,没有字典,DAW或听取测试. 下一次检查带有 pitch 更改并重选一个语音的混合短语 。


[演唱录制的音标](../examples/sdk/offline-singing/clap/formant-instrument.md) 发展6fa7fc501 + 地方变化。 CLAP 实例 0.31.0 examples/sdk/offline-singing/clap/recorded_pitch_bank.hpp,录入_glide.hpp和通过check_bank_note.py -- tracking --clap检查_live_formants.cpp。 Windows x64 LLVM- MinGW 窗口 23.1.6 C++17 私人日语录音和C++20校正别名. ▁三把钥匙▁四把笔记▁五把 Recorded/synthetic/recorded ▁在中注选择中,精确查找4个职位,即: 44.1/48/96 (原始内容存档于2013-10-12). kHz. ▁没有生产DAW或监听测试。 下一次检查不同记录的银行的路径是否一致 。


[唱歌录制的演员](../examples/sdk/offline-singing/clap/formant-instrument.md) 发展6fa7fc501 + 地方变化。 CLAP的例子 0.32.0 例/sdk/下行- singing/clap/ recorded_cast.hpp和通过check_bank_note.py -- tracking --clap检查_live_formants.cpp. Windows x64 LLVM-MinGW 23.1.6 C++17 一台日本私人收藏分出为两个部分库 C++20 校正别名. 1和3频道,3个键,4个音符,5个单元,换了接车。 ▁没有单独的真正的歌手, DAW 或听测试。 接下来验证跨语言的相容映射与清晰的诊断处理.


[唱英语CV](../examples/sdk/offline-singing/clap/formant-instrument.md) 开发 6fa7 fc501 + 本地变化 . sdk/ sing-dsp/ including/ostf/ sing/japanese_cv.hpp plan JarianCV 和 example/main.cpp, CLAP 示例 0.33.0 examples/sdk/offline-sing/clap/ record_glide.hpp,▁check_live_formants.cpp 和▁check-bank_note.py -- tracking-clap. Windows x64 LLVM-MinGW 23.1.6在AA之前安装了C++17/20消费者 23 IPA/ARPAbet发作. C++17 日语录音和 C++20 校正别名 TH AA, SH IY, N AA, M AA相匹配 kana PCM,▁有两款求取价为 44.1/48/96 kHz. ▁没有字典, DAW 或听测试。 接下来验证多通电话的起发和可达时间.


[歌唱英语团体](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发6fa7fc501 + 本地变化. sdk/ sing-dsp/including/ostf/ sing/japanese_cv.hpp 计划日语Sybase and example/main.cpp, CLAP 例0.34.0 examples/sdk/offline-sing/clap/ recorded_glide.hpp, recording_cast.hpp and▁check_live_formants.cpp▁通过ch_bank_note.py -- tracking-clap. Windows x64 LLVM-MinGW 23.1.6 安装了 C++17/20 消费者. S K AY N▁有两种明确的AA支持元音,记录了kana目标300/600/1027/1200勾. C++17▁日本录音,C++20校正,113帧区块和4个请求与直接MIDI完全相同,位于44.1/48/96克Hz. ▁没有自动分片,DAW或听取测试. 下一次在不存在作者组时验证主机时间 。


[自动演唱时间](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发6fa7fc501 + 本地变化. sdk/ sing-dsp/包含/ostf/ sing/japanese_cv.hpp时间 日语Sybase和例/main.cpp, CLAP例0.35.0 例/sdk/offline-sing/clap/ recorded_glide.hpp,活_tempo.hpp和通过check_bank_note.p. -- tracking-clap. Windows x64 LLVM-MinGW 23.1.6 安装了 C++17/20 消费者. 明确S K AY N,AA支持和自动计时. ▁日本唱片C++17和校正化名C++20在44.1/48/96 kHz,79-帧回放和4个匹配的直接MIDI. ▁没有文字检索,听或者DAW测试. 接下来验证多个音节和主机词典输入.


[唱出主机词典](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发6fa7fc501 + 本地变化. sdk/sing-dsp/包含/ostf/sing/word_pronition.hpp resolution WordPronition and example/main.cpp. CLAP例0.36.0 例/sdk/下行- singing/clap/ recorded_words.hpp和通过check_bank_note.py -- tracking-clap检查_live_formants.cpp. Windows x64 LLVM-MinGW 23.1.6已安装C++17/20. ▁两个主机条目,三个音符上四个音节,日语录音C++17和校正化名C++20,在44.1/48/96克Hz. 97帧回放,并有3个取相匹配的直接MIDI. ▁没有通用词典,听取或 DAW 测试. 接下来验证手动音节编辑和明确的时间.


[唱词修订](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发6fa7fc501+本地变化. sdk/sing-dsp/including/ostf/sing/word_pronition.hpp修订Word发音和实例/main.cpp. CLAP例0.37.0 例/sdk/下行- singing/clap/ recorded_words.hpp和通过check_bank_note.py -- tracking-clap检查_live_formants.cpp. Windows x64 LLVM-MinGW 23.1.6 迁移到 C++17/20. 将第二个音节和目标勾选810改为840分跨节930分. 日文录音 C++17并校正别名 C++20▁在44.1/48/96 kHz. ▁未更改前缀,97-帧回放匹配直接MIDI,已准备搜索995匹配连续PCM. 零重播预算需要检查点. Stale 编辑失败 。 ▁没有DAW或听测试。 ▁下次检查未分割的字典符号输入 。


[唱出英语音节边界](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发6fa7fc501 + 本地变化. sdk/ sing-dsp/包含/ostf/ sing/word_pronition.hpp 将 EnglishWord 和 example/main.cpp 分开. CLAP实例 0.38.0 例/sdk/下行- singing/clap/check_live_formaters.cpp通过检查_bank_note.py -- tracking-clap. Windows x64 LLVM-MinGW 23.1.6 迁移到 C++17/20. 平面 M AA1 M AH0 匹配预分单元, Stale pression 拒绝. 3个音符上有4个音节与直接MIDI相匹配,并用日本录音C++17和校正别名C++20编写求解,位于44.1/48/96 kHz. ▁只有元数据有压力 ▁没有DAW或听测试。 下一次验证持续表达时的选入应力.


[歌词压力](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发6fa7fc501 + 本地变化. sdk/ sing-dsp/包含/ostf/ sing/vocal_player.hpp VocalStress 和 example/main.cpp. CLAP的例子 0.39.0 例/sdk/下行- singing/clap/ recorded_words.hpp活_ recall.hpp live_formants.h/.cpp▁check_life_formants.cpp▁通过check_bank_note.py -- tracking-clap. Windows x64 LLVM-MinGW 23.1.6 迁移到 C++17/20. ▁每个音节可选的第一个非支持包. 日文录音 C++17并校正别名 C++20▁在44.1/48/96 kHz. RMS在第420和1050号比分时对1024个框架没有变化,分别约为1.06和0.94. 已编制 995 和 97 个框块相匹配。 手动口音冲突被拒绝. 皮管控制比对和没有压力。 ▁没有DAW或听测试。 下一个手柄作者 kana 与 英文 音节对齐 。


[歌唱卡塔克纳调制](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发6fa7fc501 + 本地变化. sdk/ sing-dsp/包含/ostf/ sing/katakana_word.hpp 使 Katakana Word 和 example/main.cpp 一致. CLAP例0.40.0例/sdk/offline-sing/clap/ recorded_words.hpp▁check_live_formaters.cpp通过check_bank_note.py -- tracking-clap. Windows x64 LLVM-MinGW 23.1.6 迁移到 C++17/20. 街上、灯光、手和手都不对劲 作者妈妈将直接MIDI比对了跨节奏,113帧块并用日文录音C++17和校正化名C++20准备了995的求取,标注在44.1/48/96 kHz. 错误的版本和部分匹配保留了先前的计划 。 有限kana,主机时间,没有DAW或监听测试. 下一次验证对等卡纳的加权时间 。


[歌唱卡塔克纳计时](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发6fa7 fc501 + 本地变化. sdk/ sing-dsp/包含/ostf/ sing/katakana_word.hpp time Katakana Word和例/main.cpp. CLAP实例 0.41.0 实例/sdk/下行- singing/clap/ recorded_words.hpp▁check_live_formants.cpp通过check_bank_note.py -- tracking-clap. Windows x64 LLVM-MinGW 23.1.6 迁移到 C++17/20. 长标和主应力将第二个目标从810个移动到995个,在840个时通过节奏变化,明确目标930保留. Direct MIDI,113帧区块并被制取出与日文录音C++17相匹配的1050个求同器和校正别名C++20在44.1/48/96 kHz. 有限对齐的kana,没有DAW或监听测试。 下一次验证无词典的字面读取的时间 。


[歌词卡纳](../examples/sdk/offline-singing/clap/formant-instrument.md) 开发 6fa7fc501 + 本地变化。 sdk/ sing-dsp/ 包含/ostf/ sing/kana_word.hpp 读取 KanaWord, TimeKanaWord 和 example/main.cpp。 CLAP实例 0.42.0 例/sdk/offline- singing/clap/claps/ recorded_words.hpp▁check_live_formants.cpp通过check_bank_note.py -- tracking-clap. Windows x64 LLVM-MinGW 23.1.6 迁移到 C++17/20. 文学卡纳从读取和显示没有字典。 ▁第二目标在8: 40横跑947分 Direct MIDI,113帧区块并被制取出与日文录音C++17相匹配的1050个求同器和校正别名C++20在44.1/48/96 kHz. 失踪的银行行和小Tsu保留了先前的计划. 有限卡纳,没有DAW或监听测试。 接下来处理明确的关闭间隔 。


[歌唱卡纳关闭](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发 6fa7 fc501 + 本地变化. sdk/ sing-dsp/包含/ostf/ sing/kana_word.hpp和相声_player.hpp close Vowel, example/main.cpp. CLAP的例子 0.43.0 实例/sdk/offline-sing/clap/claps/croduced_words.hpp live_formaters.cpp live- recall.hpp▁check_live_formalants.cpp▁通过check_bank_note.py -- tracking-clap. Windows x64 LLVM-MinGW 23.1.6 迁移了 C++17/20. 3▁ms 坡道和静音从tick 700起,到取道894转速840起. Direct MIDI,113帧块并被制备的760和1050号请求与日文录音C++17相匹配,并被校准别名C++20,位于44.1/48/96克Hz. ▁没有初始或重复关闭,没有隔离的发作,没有DAW或监听测试. 下一次检查有防腐材料 和触摸大门。


[歌唱的风情](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发6fa7fc501 + 本地变化. sdk/ sing-dsp/包含/ostf/ sing/vocal_player.hpp VocalFritical and example/main.cpp. CLAP实例 0.44.0个实例/sdk/offline-sing/clap/ recorded_words.hpp live_formaters.cpp live-recall.hpp▁check_live_formants.cpp通过check_bank_note.py -- tracking-clap. Windows x64 LLVM-MinGW 23.1.6 迁移到 C++17/20. 防守的圈圈,一个被守的门和两个触摸的门,拒绝休息. Direct MIDI,113帧块并被制备的740和1050号索赔与日文录音C++17相匹配并被校正别名C++20,位于44.1/48/96 kHz. 测试中间一半的皮卡。 ▁没有口述隔离, DAW 或监听测试。 下一回验证歌手候补和路线编辑 friticative hold 。


[歌谣流传路线](../examples/sdk/offline-singing/clap/formant-instrument.md) 发展6fa7fc501 + 地方变化。 CLAP的例子有:0.45.0个实例/sdk/offline-sing/clap/live_formaters.h活_formalants.cpp活_timeline.hpp活_tempo.hpp▁check_life_formants.cpp通过check_bank_note.py -- tracking-clap. Windows x64 LLVM-MinGW 23.1.6. (中文(简体) ). C++17▁日本银行和C++20的校正别名以44.1/48/96克Hz为标准,一个来源和两个测试身份并带有半模相交接接器. 早期开关并准备寻找匹配的新恢复 。 持有CC22保留车主,不匹配触摸攻击被拒绝. 检测到一帧窗口变化 。 ▁没有两个独立的歌手,DAW或听取测试. 下一次在节奏编辑后验证关闭时间, 以及程序特定抓取的更改 。


[唱结束时间](../examples/sdk/offline-singing/clap/formant-instrument.md) 开发 6fa7 fc501 + 本地变化。 sdk/ sing-dsp/ 包含/ostf/ sing/ hold_timing.hpp 有效的 Closure Window, example/main.cpp 。 CLAP的例子 0.46.0 实例/sdk/offline-sing/clap/live_tempo.hpp活_ recall.hpp录入_words.hpp▁check_live_formants.cpp通过check_bank_note.py -- tracking-clap. Windows x64 LLVM-MinGW 23.1.6 C++17▁日本银行和C++20校正别名,44.1/48/96 kHz. 备用接取+480源帧. 临时修订符合新的召回和直接MIDI。 短封口被拒绝, 持有标记长度编辑测试 。 ▁没有两位独立录制的歌手, DAW 或收听测试. 下一次验证关闭时重复的频道编辑和重置 。


[唱多声调](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发6fa7fc501 + 本地变化. sdk/ sing-dsp/包含/ostf/ sing/vocal_polyphony.hpp和相声_player.hpp,例/main.cpp. CLAP 0.47.0 实例/sdk/离线-sing/clap/live_formaters.cpp live_formalants.h▁check_live-formats.cpp. Windows x64 LLVM-MinGW 23.1.6 C++17和C++20在44.1/48/96 kHz. ▁在SDK 16个笔记和拒绝声明 ▁同声道双键成型PCM等于与CC11相接而成的相接相接相和,弯曲相接,关闭相接和出站相接相通. 默认的单行日语录入和校正回归通过check_bank_note.py -- tracking --clap. ▁主机必须在每次负载中选择. ▁没有DAW,最后期限或监听测试. 下个地址多声道回放和编辑。


[唱多声调的回忆](../examples/sdk/offline-singing/clap/formant-instrument.md) 发展6fa7fc501 + 地方变化。 CLAP 0.48.0个实例/sdk/offline-sing/clap/live_formants.cpp live_recallants.h live_ recall.hpp live-timeline.hpp活_tempo.hpp 并检查_life_formants.cpp. Windows x64 LLVM-MinGW 23.1.6 C++17和C++20在44.1/48/96 kHz. ▁两个合成程序,MIDI键60和67,四行,节奏120到80. 重叠关闭期间的程序编辑和检查点与恢复的PCM匹配. ▁在修复了44.1千赫的四舍五入差异后,仅将60个键延伸至勾选出256个匹配的新成像。 C++17/20▁check_live_keys.cpp 覆盖有支撑的池限. ▁通过检查_bank_note.py -- tracking --clap 默认的日本银行和校正回归. ▁每个频道订购一首歌词列表 。 ▁没有商业DAW, 最后期限或监听测试。 下个测试同时录制歌手和按键歌词并配有交错接取.


[演唱录制的综艺节目](../examples/sdk/offline-singing/clap/formant-instrument.md) 发展6fa7fc501 + 地方变化。 CLAP的例子 0.49.0 实例/sdk/offline-sing/clap/claps/ recorded_cast.hpp 录音卡斯特::prepare Ensemble, live_formants.cpp和通过check_bank_note.py -- tracking-clap. Windows x64 LLVM-MinGW 23.1.6, C++17▁日本一行拆分为两套,C++20校正别名. 频道1和3,独立歌词,120至80 BPM,并发元音目标并分出接取. ▁在48千赫时,46180帧的录音和50578分校准两个单独的信号都是非零的。 组合PCM与人工MIDI的总和完全相同,在127个方块和5个找法中计算出44.1/48/96克Hz。 ▁一行内重叠,未经批准的近似被否决. ▁没有两位独立录制的歌手,外部的DAW或收听测试. 下一个处理歌手在链接的便条跟随可变的接取时会改变.


[歌唱链接发布](../examples/sdk/offline-singing/clap/formant-instrument.md) 发展6fa7fc501 + 地方变化。 CLAP例0.50.0例/sdk/offline-sing/clap/ recorded_cast.hpp live_ recall.hpp活_tempo.hpp sive_formaters.cpp▁check_live_keys.cppch_live-formatants.capp通过check_bank_note.py -- tracking-clap. Windows x64 LLVM-MinGW 23.1.6,C++17 1个日语录制集和C++20 校正别名,44.1/48/96 kHz. 链接的放出和攻击通过节奏步骤跟随程序选择. 活开关,准备分数恢复,直接MIDI并寻求生成相同的样品. 拒绝孤儿, 错误的密钥/ 通道,▁stale pick 和零空隙,▁即使主机四舍五入会增加一个框架 。 ▁没有独立录制的歌手,DAW或收听测试. 接下来验证频道间程序与相重叠的呼吸进行编辑.


[唱出呼吸续作](../examples/sdk/offline-singing/clap/formant-instrument.md) 发展6fa7fc501 + 地方变化。 CLAP的例子有: 0.51.0个实例/sdk/offline singing/clap/live_formaters.cpp活_formalants.h活_ recall.hpp活_tempo.hpp live_timeline.hpp▁check_life_formants.cpp▁通过check_live_breaths.py. Windows x64 LLVM-MinGW 23.1.6 C++17/20,位于44.1/48/96克Hz并有3840-frame Python SDK呼吸. 1频道在滴答24分,2频道同时呼出,120至80 BPM在滴答36分,通过程序开关进行吸入或呼出. 即时更改,准备恢复,要求42和72,延迟开关在抽查60同样。 ▁每道一口气来. 默认仍然停止在范围开关上 。 ▁还通过了0.50.0 C++17主机-呼吸器,并配有0.51.0插件. ▁没有真正的DAW,▁听或最后期限测试。 下一次验证有记录的带有同时呼吸门和主机编辑的便条接头.


[唱出呼吸的车](../examples/sdk/offline-singing/clap/formant-instrument.md) 开发 6fa7 fc501 + 本地变化. sdk/ sing-dsp/包含/ostf/ sing/ hold_timing.hpp plan BreathGate 和 example/main.cpp. CLAP 0.52.0个实例/sdk/offline-sing/clap/live_tempo.hpp活_ recall.hpp live_formaters.cpp▁check_live_keys.cppch_live-formatants.capp通过check_bank_note.py -- tracking --clap和check_lifit_breaths.py. Windows x64 LLVM-MinGW 23.1.6 C++17 日语录制集和 C++20 校正色调为44.1/48/96 kHz. ▁可选的早期呼吸在所选的皮卡上逐渐淡出,现场选择,恢复事件,手动MIDI并寻求匹配. 明确的重叠控制得到保留。 CC22工人测试包括了另一个通道. ▁没有独立录制的歌手, DAW, 截止日期或收听测试. 下一个支持在编辑所持音符时一起移动一个依赖的 CC22 和呼吸门 。


[歌声被屏住呼吸编辑](../examples/sdk/offline-singing/clap/formant-instrument.md) 发展6fa7fc501 + 地方变化。 CLAP示例 0.53.0 实例/sdk/offline-sing/clap/live_tempo.hpp▁stage Held,活_formaters.cpp,▁check_live_keys.cpp▁通过ceck_lives_breaths.py. Windows x64 LLVM-MinGW 23.1.6 C++17/20,位于44.1/48/96克赫兹. 由CC20/21进行合成双通道编辑,程序开关匹配新鲜的MIDI分数PCM并切入搜索. 数据包不足, 并改变了过去保留的旧音频 。 后退检查_bank_note.py -- tracking --clap 与 C++17▁一个日本银行和 C++20 校正. ▁没有完整的DAW,监听或截止日期验证. ▁下次检查持续时间会编辑带有表达窗口的定时合成行.


[演唱时间 IPA 编辑](../examples/sdk/offline-singing/clap/formant-instrument.md) 发展6fa7fc501 + 地方变化。 CLAP的例子 0.54.0 例/sdk/offline-sing/clap/live_ speaten.hpp LivePhrase: 调整大小的Held,活的-成型者.cpp,▁check_live_formants.cpp. Windows x64 LLVM-MinGW 23.1.6 C++17/20 最小主机在44.1/48/96克Hz. 合成时间将投资促进机构缩短一个节奏步骤,并在皮克内进行扩展。 手动计数参考书目,5毫秒交接,32/64/128帧编写剪接并寻求核实. 电网外起动、过去攻击边界、重叠和固定闸口冲突都遭到拒绝。 ▁没有真正的DAW,监听,录制的语音大小或截止日期验证. 下一个带有定时编辑的外部手势和口音窗口协调 。


[唱歌表达式编辑](../examples/sdk/offline-singing/clap/formant-instrument.md) 发展6fa7fc501 + 地方变化。 CLAP例0.55.0 例/sdk/offline-sing/clap/live_score.hpp LiveScore: 调整海尔德,live_formaters.cpp,▁check_live-formats.cpp和check-live_score.py. Windows x64 LLVM-MinGW 23.1.6 C++17/20 最小主机 44.1/48/96 kHz. 跨节奏变化的合成IPA有步调或线性投出或分音/活字/倒接,外加口音. PCM 匹配独立勾选任务和旧前缀, 寻求匹配, 短窗口被拒绝 。 ▁没有实际的 DAW,▁听觉, 主动的手势信封连续性, 记录的声音大小调整或截止日期验证 。 下一次检查剪切在活动表达窗口内并进行活交接 。


[唱歌的手势加入](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发6fa7fc501 + 本地变化。 sdk/ sing-dsp/包含/ostf/ sing/pitch_gesture.hpp 加入PitchGestures和例/main.cpp。 CLAP的例子 0.56.0 例/sdk/offline-sing/clap/live_score.hpp LiveScore: 调整大小的Held,live_formaters.cpp,▁check_live_ formatants.cpp和check-live_score.py. Windows x64 LLVM-MinGW 23.1.6 CMake 4.5.1 安装了 C++17/20 消费者和 CLAP▁主机在44.1/48/96 kHz. 合成相重叠的活体,倒下和口音. PCM▁前缀在扩展时匹配,然后缩短,准备交接并寻求匹配, Stale 曲线和速率被拒绝. ▁没有实际的DAW,收听,录制的声音大小或截止日期验证. 下一个手柄增益在重音放出内部编辑.


[唱出口音的释放](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发 6fa7 fc501 + 本地变化. sdk/ sing-dsp/ 包含/ostf/ sing/vocal_ player. hpp VocalAccent: resize Held and example/main.cpp. CLAP例0.57.0例/sdk/offline-sing/clap/live_score.hpp,活_formaters.h/.cpp OSTF_LIVE_ACCENT_EDITS_V1,检查_live_formants.cpp和检查-活_score.py. Windows x64 LLVM-MinGW 23.1.6 C++17/20,44.1/48/96 kHz. 重叠编辑上的合成增益前缀,vibrato/fall shitchoff 跨越已过时的便条,求取和无效的历史. 重新编译 C++ 预览消费者,每口音8个编辑. ▁没有实际的DAW,收听,录制的声音大小或截止日期验证. 接下来,当所有16个MIDI活道被占用时,提供明确的语音替换.


[演唱现场语音替换](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发6fa7fc501 + 本地变化. sdk/ sing-dsp/包含/ostf/ sing/vocal_polyphony.hpp 调度 Replacing First, sign_player.hpp and example/main.cpp. CLAP实例 0.58.0个实例/sdk/offline-sing/clap/live_formaters.h/.cpp OSTF_LIVE_REPLACEMENT_V1,检查_live_ formaters.cpp和检查-live_score.py. Windows x64 LLVM-MinGW 23.1.6 C++17/20,44.1/48/96 kHz. 合成活的MIDI,▁第17次攻击默认拒绝或明确替换,每个通道控制,▁stale note-off, lyric s光标, 资源不匹配并寻求. ▁没有实际的DAW,监听或截止日期验证. 用于明确请求替换的下一个地址保存分数验证和密钥所有权 。


[歌曲保存的语音替换](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发6fa7fc501 + 局部变化。 sdk/ sing-dsp/包含/ostf/ sing/vocal_polyphony.hpp 确定道再利用。 CLAP示例 0.59.0 例/sdk/offline-sing/clap/live_formants.h/.cpp OSTF_LIVE_REPLACEMENT_MODE_V1,活_ recall.hpp,活_timeline.hpp.活_tempo.hpp 检查_live_keys.cpp,检查_liforments.capp,检查_活_live-score.p. Windows x64 LLVM-MinGW 23.1.6 C++17/20,44.1/48/96 kHz. 合成保存的事件与直接MIDI匹配, 三个寻求跨节奏变化, CC22和▁stale off. 拒绝重新订购小卡车,继续流离失所。 ▁没有实际的DAW,监听或截止日期验证. 下一次在替换时验证已录制的歌手任务和程序更改.


[歌唱接管程序](../examples/sdk/offline-singing/clap/formant-instrument.md) 发展6fa7fc501 + 地方变化。 CLAP的例子有:0.60.0个实例/sdk/offline-sing/clap/live_formaters.cpp,活_ recall.hpp,活-timeline.hpp;活-tempo.hpp 检查-life_keys.cpp 检查_life-formaties.cpp▁通过检查-bank_note.py -- tracking-clap. Windows x64 LLVM-MinGW 23.1.6 C++17▁一个日文源库和C++20 校正通音,44.1/48/96 kHz. 原始程序在踏板和CC22上检查. ▁两个16个音符和弦的替换,现场选择匹配的手动MIDI和四个搜索. 不同的皮卡▁从同一来源。 ▁没有独立录制的歌手,DAW,监听或截止日期验证. 接下来调查CV录音缺失时与已录入的元音明确合成相符合.


[▁用合成发作来唱录入的元音](../examples/sdk/offline-singing/clap/formant-instrument.md) 开发 6fa7fc501 + 本地变化. sdk/ sing-dsp/ 包含/ostf/ sing/ record_cv.hpp 记录 CV: 预和例/main.cpp. CLAP的例子 0.61.0 实例/sdk/下行- singing/clap/ recorded_onset.hpp,活_formaters.cpp 和▁check_live_formants.cpp▁通过check_bank_note.py -- tracking-clap. Windows x64 LLVM-MinGW 23.1.6 C++17 一台日语录制机和C++20 校正声调,44.1/48/96 kHz. ▁在记录 /i/ 之前合成 / k/ , 并有 50 ms 的接车跨节奏步骤, 手动 MIDI 和▁三 个搜索匹配 。 精确记录优先级, 提议, 错误的版本, 重复和不支持的启动检查 。 ▁在144个框后准确的Vowel字节. ▁没有实际的DAW,监听或截止日期验证. 下一个支持缺失 CV 在一个持有的多单元录入的短语中 。


[▁经每个单位同意后演唱录制的词组](../examples/sdk/offline-singing/clap/formant-instrument.md) 发展6fa7fc501 + 地方变化。 CLAP的例子有: 0.62.0个实例/sdk/offline singing/clap/ recorded_onset.hpp 录音OnsetLine:: prepare, live_formaters.cpp和通过check_bank_note.py -- tracking --clap. Windows x64 LLVM-MinGW 23.1.6 C++17 一台日语录制机和C++20 校正声调,44.1/48/96 kHz. ▁有两次CC22更改,准确和产生攻击,连接/连接,休息,节奏步骤和6次匹配的人工MIDI。 同意、预算包、重叠和不支持的启动检查。 ▁没有实际的DAW,监听或截止日期验证. 接下来比较记录的鼻部攻击和持续鼻部尸体.


[唱着有记录的鼻活](../examples/sdk/offline-singing/clap/formant-instrument.md) 发展6fa7fc501 + 地方变化。 sdk/singing-dsp/include/ostf/singing/recorded_nasal.hpp 录音纳萨尔:预; example/main.cpp 财务报告和审定财务报表 examples/sdk/offline-singing/clap/recorded_alias.py 允许_nasal=True, 检查_bank_note.py --nasal, 检查-live_formaters.cpp -- spectrum. Windows x64 LLVM- MinGW 窗口 23.1.6 C++17/20 已安装的消费者CTest和CLAP实例 0.62.0. 一台日本私人银行 ma to moraic nasal at MIDI 65, 修剪铅, 持有CC22, 外加单独的220 Hz 校正前缀. 113/257 框架 PCM 匹配于 44.1/48/96 (原始内容存档于2013-10-12). kHz. ▁没有DAW或听测试。 单独的光谱压力 错过最后期限。 接下来独立校验收录的鼻音前缀有发音和节奏变化.


[唱鼻音前缀调音](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发 6fa7fc501 + 本地变化. sdk/ sing-dsp/ including/ostf/ sing/ recorded_nasal.hpp▁有记录的纳萨尔阿塔克: 预和实例/main.cpp,例/sdk/offline-sing/clap/ recotted_naal_link.hpp,▁check_bank_note.p.p --naal-m/--naal-n 和check_live_formants.cpp. Windows x64 LLVM-MinGW 23.1.6安装了C++17/20消费者CTest,校准MIDI 55至57最大绝对PCM错误 4.24389e-5在帧 96.1199. CLAP案例0.62.0,一家日本私人银行. 测量到的鼻前缀为m 62.8637和n 62.5244到MIDI 65,在48 kHz时加入有记录的摩来克鼻前缀. CC22,节奏步骤120至80 BPM在26ms前缀,弯道和6个相匹配的人工MIDI在44.1/48/96克Hz. 源域主机已核实, 组装符会移动 。 ▁没有实际的提高妇女地位司、监听或截止日期保证。 下一次将记录的句号与主机核准的边界作比较。


[单声道的歌声停止了](../examples/sdk/offline-singing/clap/formant-instrument.md) 开发 6fa7fc501 + 本地变化 . sdk/ sing-dsp/ 包含/ostf/ sing/vocal_stop.hpp 和 example/main.cpp, examples/sdk/offline-sing/clap/live_formaters.h和.cpp OSTF_LIVE_STOP_V1, live_ recall.hpp, live-tempo.hpp;▁check_live-formats.cpp and▁check_bank_note.p --▁stops。 Windows x64 LLVM-MinGW 23.1.6安装了C++17/20 CTest. CLAP例0.63.0,一家日本私人银行,b d克(IPA U+0261),MIDI 65.96源帧至取取取,共计3120. ▁没有循环, 静默检查▁从80毫秒的音符关闭。 Tempo 120至80 BPM和6人以44.1/48/96克赫兹的相配手动MIDI。 ▁没有DAW或听测试。 ▁无期限保证. 下一次支持在无记录突起时明确选择合成释放.


[歌声产生的声响停止](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发 6fa7fc501 + 本地变化. sdk/ sing-dsp/ including/ostf/ sing/vocal_stop.hpp Vocal▁stop::: synthesize, formant_ sylable.hpp and example/main.cpp, examples/sdk/offline-sing/clap/live_formants.h和.cpp OSTF_LIVE_SYNTH_STOP_V1,live_ recall.hpp和ch_live_s-formans.cpp-gen-stop. Windows x64 LLVM-MinGW 23.1.6安装了C++17/20 CTest. CLAP案例0.64.0. 明确bd克(U+0261),两个合成程序,65ms,节奏变化和6个求取匹配的人工MIDI为44.1/48/96克Hz. 复选后的资源检查,比例和种子编辑. 已录制 --▁stops rerun. 禁止监听或限时监听 下一次检查与主机选中的录制窗口相隔的未收音机兼容 。


[唱着孤立的无声配乐](../examples/sdk/offline-singing/clap/formant-instrument.md) 开发 6fa7 fc501 + 本地变化 . sdk/ sing-dsp/ including/ostf/ sing/vocal_stop.hpp 准备和合成▁未发声的,例/main.cpp,例/sdk/offline-sing/clap/live_formats.h和.cpp OSTF_LIVE_UNVOICED_V1,活的- recall.hpp,▁check_live_ife_formants.cpp -- 生成的-未发声的和check_bank_note.py-unvoiced. Windows x64 LLVM-MinGW 23.1.6安装了C++17/20 CTest,十个生成发芽,被记录的校正压缩和重叠. CLAP例0.65.0. ▁一个日本私人银行和两个合成程序,s k h, 65▁ms, 节奏变化和6个搜索匹配的人工MIDI at 44.1/48/96 kHz. 录音和生成的表达停止重跑 。 禁止监听或限时监听 接下来检查主机批准的相隔相通的相通相通映射 。


[唱孤立的英语配音](../examples/sdk/offline-singing/clap/formant-instrument.md) 开发 6fa7fc501 + 本地变化 . sdk/ sing-dsp/ 包含/ostf/ sing/japanese_cv.hpp plan Jarian Consonant and example/main.cpp, examples/sdk/offline- sing/clap/ sislated_line.hpp, live_formatants.cpp and▁check_live_formants.cpp -- 生成-stops/--生成-无声+check_bank_note.p --stops /----无声. Windows x64 LLVM-MinGW 23.1.6安装了C++17/20 CTest. 24个IPA和ARPAbet对入9个不支持,3个鼻道. CLAP 0.66.0,一个日本私人银行和两个合成程序. TH k HH和B d G在44.1/48/96 kHz与日本的直接MIDI相匹配,并有节奏变化和6次探索。 TH到S需要批准。 来源保留。 禁止监听或限时监听 接下来连接英国手机的孤立鼻道.


[唱出英语记录的鼻线](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发 6fa7fc501 + 本地变化。 例/ sdk/下行- singing/clap/ solate_line. hpp 孤立Line:: 预录,活-成型者.cpp 0.67.0,▁check-live-formaters.cpp和check-bank_note.py -- english-nasals。 Windows x64 LLVM-MinGW 23.1.6 C++17/20,一款日本私人录音机MIDI 65. M k n NG▁有经核实的前缀和经批准的花瓣近似物,▁在 n 期间为120至80 BPM,▁有7个搜索物与手工组装的 SDK 包相匹配,▁在 44.1/48/96 kHz 。 缺少或错误的前缀,▁stale 批准,身份,字节预算被拒绝. ▁没有实际的DAW,监听或截止日期验证. 接下来在合成计划中支持孤立的英国鼻口目标.


[唱出孤立的合成鼻音](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发 6fa7fc501 + 本地变化. sdk/ sing-dsp/ including/ostf/ singant_sill. hpp 格式音节: prepare Nasal and example/main.cpp. examples/sdk/offline-sing/clap/life_formants.h和.cpp OSTF_LIVE_NASAL_V1, 孤立_line.hpp 准备合成,活_ recall.hpp和▁check_live_forants.c-synthe-nas. Windows x64 LLVM-MinGW 23.1.6 安装了 C++17/20 CTest,三种明显的鼻波形并中性地控制了MIDI 36.96. CLAP例0.68.0,MIDI 65,Mk n NG. ▁两个合成程序,弯曲,n期间120至80个BPM,有7个在44.1/48/96克Hz时寻找匹配的手动MIDI. ▁有记录的鼻音、发音和无声音的回归案例重新运行。 ▁没有实际的DAW,监听或截止日期验证. 接下来比较孤立的发酵剂和发酵剂。


[单声道的歌声](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发 6fa7fc501 + 本地变化. sdk/ sing-dsp/ including/ostf/ singant_sill.hpp 准备 Voiced, japanese_cv.hpp planSynthesonant and example/main.cpp 实例/sdk/offline-sing/clap/live_formants.h和.cpp OSTF_LIVE_VOICED_V1, 孤立_line.hpp, live_recall.hpp和ch_live-formants.c-solate-voidents. Windows x64 LLVM-MinGW 23.1.6 C++17/20 安装了CTest,在MIDI 36.96上有9个不同表达的对称. CLAP 0.69.0, MIDI 65, DH JH L R V W Y ZH 分三批分出 k,▁二个程序, 弯曲, 节奏 120至 80,▁有7个求取匹配的 MIDI 手动 分出 44.1/48/96 kHz. 唯能合成相. 禁止监听、监听或限期核查。 下一次检查将英文单词和时间与孤立的路由连接起来.


[唱连通的合成词](../examples/sdk/offline-singing/clap/formant-instrument.md) ^ 开发 6fa7fc501 + 本地变化. 例/ sdk/offline- singing/clap/ synthetic_words. hpp 合成词: 预发,活式-成型. cpp 0.70.0,▁check_live-formants.cpp-synthetic-words。 Windows x64 LLVM-MinGW 23.1.6 C++17/20 (英语). ▁通过阅读,展示和直接IPA三个英文单词. 明确削减、自动分配、11个单元、120至80个BPM、休息和7个对应的人工MIDI(44.1/48/96克赫兹)。 双音节词典任务正在准备中检查 。 唯能合成相. 压力保持不变,但未得到应用。 ▁没有实际的提高妇女地位司、监听或截止日期核查。 下一条路由的音节应激和表达通过连接单元.


[歌唱连接的元音压力](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发 6fa7fc501 + 本地变化. sdk/ sing-dsp/ including/ostf/ sing/vocal_player.hpp和相声_polyphony.hpp 发音 被支持,例/main.cpp. example/sdk/offline-sing/clap/live_formants.h和.cpp OSTF_LIVE_STRESS_JOIN_V1,合成-words.hpp,活_ recall.hpp.▁check_live_pants.c-synthe-worders。 Windows x64 LLVM-MinGW 23.1.6 C++17/20已安装CTest. CLAP例0.71.0,语音/雨/本,词典主,主机二级和未加固,120至80 BPM,▁有7个在44.1/48/96 kHz搜索匹配的手动MIDI. 最大抽样绝对PCM出错 8.95e-8 或更小于干数 VocalStress:gain in vonel insides (20▁ms后发作到10▁ms后后发作, abs干出) >=0.01). 禁止监听、监听或限期核查。 下一次检查连接的单词投出手势, 并带有有限的相容攻击 。


[歌唱连接的单词投出](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发6fa7fc501 + 本地变化. sdk/ sing-dsp/包含/ostf/ sing/pitch_gesture.hpp s切克-PitchCurve和例/main.cpp. 例/sdk/offline-sing/clap/ synthetic_words.hpp,活_score.hpp.活_tempo.hpp和▁check_live_formaters.cpp-synthe-words。 Windows x64 LLVM-MinGW 23.1.6 C++17/20 安装了CTest,框架线性与步骤比较. CLAP的例子为: 0.72.0 语音/雨/声,步,活字,线性,应力,120-80 BPM, 7 求取匹配的手动MIDI并发音绑定在44.1/48/96 kHz. ▁有限度的对接会消耗时间而不进行投出转换。 禁止监听、监听或限期核查。 下一次检查音符动态 和攻击口音跨接通的电话。


[唱出分层音符](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发 6fa7fc501 + 本地变化. sdk/ sing-dsp/including/ostf/sing/vocal_player.hpp和相声_polyphony.hpp 设置备注并阐明 Layered, 例/main.cpp. 例/sdk/离线 sing/clap/life_formants.h和.cpp OSTF_LIVE_NOTE_ACCENT_V1, 合成-words.hpp, live_ recall.hpp.▁check_live_formants.cpp-synthe-worders. Windows x64 LLVM-MinGW 23.1.6 C++17/20安装了CTest,有半深度和音符身份. CLAP 0.73.0 合成语音/发音/有压力、发音、有限度相通和120至80 BPM。 最大绝对错误 4.12e-8 或更小于 accent PCM 乘以 VocalAccent: again at 44.1/48/96 kHz. 7项搜索符合顺序的PCM。 禁止监听、监听或限期核查。 下一次检查在有限的攻击中连接到的单词级别自动化 。


[▁按音符唱出振幅曲线](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发 6fa7fc501 + 本地变化. sdk/ sing-dsp/ including/ostf/ singing/vocal_player.hpp和相声_polyphony.hpp VocallevelCurve:: prepare and setNote LevelCurves, example/main.cpp. examp. /sdk/offline-sing/clap/live_formants.h和.cpp OSTF_LIVE_NOTE_LEVEL_V1,合成-words.hpp,live_recall.hpp.cpp-synthe-wers. Windows x64 LLVM-MinGW 23.1.6 C++17/20安装了CTest,重叠了同键音符ID和另一个通道. CLAP 0.74.0 合成语音/发音/有压力、发音、有限度相通和120至80 BPM。 峰值绝对PCM错误低于 5.07e-8,而线性振幅为44.1/48/96克Hz. 静静的间隔和7个请求得到证实。 禁止监听、监听或限期核查。 下一次检查未准备的MIDI词条攻击,并保留备注身份与已准备的回放.


[自动唱出 MIDI 配音](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发 6fa7fc501 + 本地变化. sdk/ sing-dsp/ including/ostf/ sing/vocal_player. hpp VocalmidiRun和VocalWheel, example/main.cpp. examp.sdk/offline-sing/clap/live_formants.h和.cpp OSTF_LIVE_MIDI_R_UN_V1, 合成-words.hpp armmidi,▁check_live_ formants (中文).c-synthe-worders. Windows x64 LLVM-MinGW 23.1.6 C++17/20在0,2,12,24个半音位上安装了CTest,16384个轮值,同时带有两个端点政策. CLAP 0.75.0 合成语音/雨/有3个MIDI门的相匹配的11个扩展行,为44.1/48/96克赫兹,包括7个请求。 测试的释放精确地在初变时,下个单词恢复和对称轮. ▁每个通道都持有一个密钥,准备了密钥顺序,节奏变化需要重新准备. 禁止监听、监听或限期核查。 接下来将自动行路由延伸至相重叠的被持有的密钥,并独立发布.


[重复的 MIDI 表达](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发 6fa7fc501 + 本地变化. sdk/ sing-dsp/ including/ostf/ sing/vocal_polyphony.hpp预览 重置,例/main.cpp. 例/sdk/offline-sing/clap/live_formants.cpp 独立运行光标,合成_words.hpp 准备PolyMidi和midiGates,▁check_liformaters.c-synthe-words。 Windows x64 LLVM-MinGW 23.1.6 C++17/20已安装CTest. CLAP 0.76.0合成语音/雨在MIDI 65和67上重叠,与44.1/48/96 kHz的相匹配。 ▁在过渡时独立发布,4个寻求,16个待修改加拒绝或替换第17个键. 共享16个声音,每行1个已准备好的频道,不同时输入同键分数. 禁止监听、监听或限期核查。 下一次检查在同步自动音节跨歌手开关时持有程序所有权 。


[▁按音符唱的节目选择](../examples/sdk/offline-singing/clap/formant-instrument.md) ^ 开发出 6fa7fc501 + 本地变化. 例/sdk/offline- singing/clap/ synthetic_words.hpp门:: program,▁check_live_formaters.cpp-synthetic-words . Windows x64 LLVM-MinGW 23.1.6 C++17/20 CLAP 0.77.0. ▁一个频道的两位重叠合成歌手与两个程序变化的孤立组合一致,四个搜索频率为44.1/48/96克赫兹。 检查了同时事件顺序, 缺少槽和选择无效 。 ▁没有DAW,监听或最后期限测试。 下一次在未预先指定投出的情况下验证计划外的 MIDI 密钥选择 。


[正在唱出键盘范围](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发 6fa7fc501 + 本地变化。▁例如/sdk/离线- singing/clap/live_formaters.h 和活-formats.cpp OSTF_LIVE_KEYBOARD_V1,▁check_live-formants.cp -- synthetic-words。 Windows x64 LLVM-MinGW 23.1.6 C++17/20 CLAP例0.78.0. MIDI 65和67在两个相重叠的合成歌手上将精确的密钥PCM与四个搜索匹配. ▁日本卡在36和96键上也匹配44.1/48/96克赫兹. 检查容量,外出跳出并严格恢复. 仅能合成出1024行/键对. C++17 默认主机并检查_live_score.py通过. ▁没有DAW,听或回调的最后期限测试。 下一次检查可重复的每把键表达, 独立于 Lyric 光标 。


[唱出按键的配音](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发6fa7fc501 + 本地变化. sdk/ sing-dsp/including/ostf/ sing/vocal_player.hpp VocalKeyMap, example/main.cpp. examples/sdk/offline-sing/clap/live_formaters.h和活_formants.cpp OSTF_LIVE_KEY_MAP_V1,▁check_live-formants.cpp -- synthe-words和 --相. Windows x64 LLVM-MinGW 23.1.6安装了CTest C++17/20 CLAP实例0.79.0. 重复两位相重叠的合成歌手将独唱配以程序开关并寻找. OSTFPCM1 校正通音孔弹出57 69 57相匹配相继相继的PCM▁在44.1/48/96克Hz. 重复和缺失的关键测试。 ▁每个程序每个密钥一个组. C++17 默认主机并检查_live_score.py通过. 孤立的 API 索引再生和检查 与无关的归档/ 工具通过, 引导差异未触及 。 ▁没有DAW,监听或最后期限测试。 ▁在 MIDI 事件中的下一次检查表达式修改会抵消而不重建实例 。


[▁回放时唱出表达式变化](../examples/sdk/offline-singing/clap/formant-instrument.md) 发展6fa7fc501 + 地方变化。 sdk/singing-dsp/include/ostf/singing/vocal_player.hpp VocalKey Choices, (英语:Vocal Key Choices), (中文(中国大陆) ). example/main.cpp. examples/sdk/offline-singing/clap/live_formants.h 和 live_formaters.cpp OSTF_LIVE_KEY_CHOICES_V1, 检查_live_formants.cpp --同名词和 --相. Windows x64 LLVM- MinGW 窗口 23.1.6 已安装 CTest C++17/20 CLAP 实例 0.80.0. ▁在匹配 CC22 的307 帧内举行 OSTFPCM1 测试音调变化,仅次于保留了在 44.1/48/96 (原始内容存档于2013-10-12). kHz. 合成行128,待和内行拒绝. C++17 默认主机并检查_live_score.py通过. 孤立的API再生和检查通过,无关 archive/tools 向导差异未调整 。 仅限平面单行挂载更新 。 ▁没有DAW,监听或最后期限测试。 下一次核查替换持有的音符边界上待发的自动电话组。


[演唱会举行小组替换](../examples/sdk/offline-singing/clap/formant-instrument.md) 发展6fa7fc501 + 地方变化。 examples/sdk/offline-singing/clap/live_formants.h 和 live_formaters.cpp OSTF_LIVE_KEY_CHOICES_V2,检查_live_formants.cpp --合成-词和 --相. Windows x64 LLVM- MinGW 窗口 23.1.6 C++17/20 CLAP 实例 0.81.0. 替换装有256个框架的合成组,与预定的PCM相匹配。 44.1/48/96 kHz在单体和多体中,有程序改变,回起速度,提前发布,四起搜索, 113/256 帧和 V1 拒绝 。 以一行取代取消待决组 。 C++17 默认主机并检查_live_score.py通过. ▁只有简单的头部。 ▁没有DAW,监听或最后期限测试。 下一次检查记录和有限的对齐组更改 。


[歌唱有一致的改变](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发 6fa7fc501 + 本地变化 . sdk/ sing-dsp/ including/ostf/ sing/vocal_player.hpp 和相声_polyphony.hpp retrigger Held, example/main.cpp. examples/sdk/offline-sing/clap/liformants.h和活_formans.cpp OSTF_LIVE_KEY_CHOICES_V3,▁check_live_formants.cp - 生成-stopers -- 生成-unvoided,▁check-bank-note.py --▁stops -- unvoid. Windows x64 LLVM-MinGW 23.1.6安装了CTest和CLAP实例0.82.0 C++17/20. 合成和私人CP932 d/k,以44.1/48/96克Hz的单相和多相配定的PCM。 提前释放,按键拒绝,▁三求,V2拒绝. 分开SDK脚踏板和错误的笔记 身份证检查。 ▁没有DAW,监听或最后期限测试。 下一次验证持有的输入和表达式自动化更改 。


[唱有表达变化](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发6fa7fc501 + 本地变化. sdk/ sing-dsp/including/ostf/ sing/vocal_player.hpp和声-polyphony.hpp Vocal-attack Control and retrigration Expressive, example/main.cpp. examples/sdk/offline-sing/clap/live-formants.h和活-formaters.cpp OSTF_LIVE_KEY-CHOICES_V4,▁check_live_formans.c -- synthe-words and --phase. Windows x64 LLVM-MinGW 23.1.6安装了CTest和CLAP实例0.83.0 C++17/20. ▁在单体和多体模式下,在44.1/48/96克Hz时拥有与预定的PCM相匹配的合成输入、发音、口音和等分。 个别的遗漏改变了PCM。 4个寻求, V3 拒绝, SDK 无效倒置回滚. C++17 默认主机并检查_live_score.py通过. 孤立的 API 索引再生和检查通过,无关的归档/工具引导差异未触及. C++17 私人CP932 V3记录了停站和无声回归通过. ▁没有DAW,监听或最后期限测试。 接下来核查所记录的表达式变化,并找出剩余的语音库限制.


[演唱录制的表达式变化](../examples/sdk/offline-singing/clap/formant-instrument.md) 开发 6fa7fc501 + 本地变化。 例/ sdk/ 离线- singing/ clap/ live_formaters.h 和 live-formats.cpp OSTF_LIVE_NOTE_ACCENT_V2, live- recall.hpp 记录的分层表达式,通过▁check_live_formalants.capp▁通过▁check_bank_note.py --▁stops -- unvoid. Windows x64 LLVM-MinGW 23.1.6 CLAP例0.84.0 C++17/20. 私人CP932 da和 ka在单体和多体模式下,以44.1/48/96克Hz的标注口音、语法压力、入场、投出和水平对应的预定PCM进行了改动。 个别的遗漏改变了PCM。 输入和投出不影响完整的前缀框 。 4个求取,V1拒绝,无效偏移,C++17合成单词和相位回归. ▁没有DAW,监听或最后期限测试。 下一次调查记录 持续时间独立于投出。


[唱出录制的元音持续时间](../examples/sdk/offline-singing/clap/formant-instrument.md) 开发 6fa7fc501 + 本地变化 . sdk/ sing-dsp/ including/ostf/ sing/vowel_spectrum.hpp gate48 构造器, sourceFrame并维持 End48, samp_player.hpp 首通时间. examp/sdk/offline-sing/clap/ live_formants.h和活-formatants.cpp OSTF_LIVE_SSPARN_V1,活- recall.hpp交付:gate48. Windows x64 LLVM-MinGW 23.1.6 C++17/20 安装了CTest跟踪对直接相对RMS <=0.0068▁有弯曲和紫外线. CLAP实例 0.85.0▁check_live_formants.cpp -- spectrum 220 Hz 振幅 0.152205 vs 土生土长的0.216803 以 300-400ms.▁check_bank_note.py --▁stops -- unvoiced profile da/ka▁前缀,持有表达式和四种求取相匹配的两种模式的44.1/48/96 kHz. ▁只有第一个光谱传出。 ▁没有DAW,监听或最后期限测试。 下一次将持续时间绑定在一个节奏图上并验证节奏编辑.


[唱出节奏绑定的元音持续时间](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发 6fa7fc501 + 本地变化. 例/ sdk/offline- singing/clap/live_ recall. hpp LiveRecall:: restoreTimed and live_tempo.hpp Evention::sstain48, CLAP 例0.86.0. Windows x64 LLVM-MinGW 23.1.6 C++17/20▁check_live_formants.cpp -- spectrum 220 Hz at 44.1/48/96 kHz. 120至80 BPM 配有与手动62400源框相匹配的皮克 62400源帧并有4个求取,链接放出分出24000+38400,▁stale▁map and 缺失放出被拒绝. 平行的光谱基准出现96千赫的超支。 Solo C++17 双回路有弯曲2000×256每回速率,无超支,96千赫最大2227.9等. C++17 普通主机,▁check_live_score.py 和▁check_bank_note.py --▁stops和 -- 已通过。 ▁没有DAW或监听测试。 下一次比较可打开的键盘维护.


[唱出打开的键盘](../examples/sdk/offline-singing/clap/formant-instrument.md) 开发 6fa7fc501 + 本地变化. sdk/ sing-dsp/ 包含/ostf/ sing.hpp hold and hold-half48, signal-player.hpp open support. example/sdk/offline- sing-clap/life_formaters.h and live_formants.cpp_LIVE_HOLD_V1,活地-召回.hpp交付: half48. Windows x64 LLVM-MinGW 23.1.6 C++17/20 已安装CTest通过. C++17 跟踪 vs 直接相对 RMS 低于 0.00068 并有紫外线并弯曲. CLAP示例 0.87.0▁check_live_formaters.cpp - spectrum 220 Hz,发行和四起求取为44.1/48/96 kHz.▁check_bank_note.py --▁stops --▁未发声的私人 da/ka▁有控件和前缀. ▁没有提高妇女地位司、监听、截止日期或完整的移民申请。 接下来比较短门上记录的发车时间 。


[歌唱表达的过渡](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发 6fa7 fc501 + 本地变化. sdk/ sing-dsp/ including/ostf/ sing/vowel_spectrum.hpp 开通和稳定Frame48/ 到达Frame48, 发声- player.hpp内插边界. examples/sdk/offline-sing/clap/liformants.h和活-formaters.cpp OSTF_LIVE_Opening_V1,活- recall.hpp交付:stable48. Windows x64 LLVM-MinGW 23.1.6 C++17/20 已安装CTest通过. C++17 跟踪 vs 直接相对 RMS 低于 0.00068 并有紫外线并弯曲. CLAP例为:0.88.0▁check_live_formaters.cpp -- spectrum 220 Hz振幅0.149281 vs 0.121696 100▁ms 发音门,手动和节奏出自PCM,并有4个请求:44.1/48/96 kHz.▁check_bank_note.py --▁stops --▁未发音的有测试标记的私人da/ka,控有控制和前缀. ▁没有注释推论、提高妇女地位司、监听、截止日期或全部移民申请。 接下来比较明显的稳定端与回路混合.


[唱出稳定的元音终点](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发 6fa7fc501 + 本地变化. sdk/ sing-dsp/ including/ostf/ sing/vowel_spectrum.hpp 开通时间:last48和lastFrame48,声-player.hpp循环独立维持和发布. examples/sdk/offline-sing/clap/liformants.h和活-formants.cpp OSTF_LIVE_OPLENING_V2,活- recall.hpp交付时间:lust48. Windows x64 LLVM-MinGW 23.1.6 C++17/20 已安装CTest通过. C++17 跟踪 vs 直接相对 RMS 低于 0000067▁有活字形并弯曲. CLAP实例 0.89.0▁check_live_formaters.cpp -- spectrum 220 Hz 有限和开放的大门,释放和4个求取在44.1/48/96 kHz.▁check_bank_note.py --stops --▁未发声的有测试标记的私人da/ka,持有控制和前缀. ▁没有注释推论、提高妇女地位司、监听、截止日期或全部移民申请。 ▁对主机提供的已记录银行进行下一次比对。


[演唱录制的皮克预算](../examples/sdk/offline-singing/clap/formant-instrument.md) 发展6fa7fc501 + 地方变化。 sdk/singing-dsp/include/ostf/singing/bank_note.hpp BankNote::fitPickup and sign_player.hpp 补偿发作时钟. examples/sdk/offline-singing/clap/live_recall.hpp LiveRecall:在主机自动化前:fitPickup. Windows x64 LLVM- MinGW 窗口 23.1.6 C++17/20 已安装的 CTest 通过了 。 CLAP 实例 0.90.0 ▁check_live_formaters.cpp -- spectrum 2400-960 帧,校正44.1 kHz相位漂移后,对齐的音调相对 RMS 出错 0▁从 20 ms到 1 s, 手动 vs 和▁四起求取 : 44.1/48/96 kHz.▁check_bank_ note.py --▁stops --▁未收声的私人 da/ka 拥有控制。 压抑可选,可能改变投出和起伏. ▁没有自动注释、提高妇女地位司、监听、截止日期或全部移民申请。 下一次验证邻近的纸币上的皮卡计划


[唱出句子的皮克计划](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发6fa7fc501 + 本地变化. sdk/ sing-dsp/包含/ostf/ sing/bank_note.hpp Bank Note: PlanPickups and example/sdk/offline-sing/clap/live_ recall.hpp LiveRecall:fitPhrase. Windows x64 LLVM-MinGW 23.1.6 C++17/20被安装的CTest通过,包括元音滞后和uint64时钟限制. CLAP的例子 0.91.0▁check_live_formaters.cpp -- spectrum▁三试注, PPQ 480,▁第 120至 80 BPM▁在勾选 24 时. 将接车960和休息接车900帧相接48千赫,手动PCM和4个对接44.1/48/96千赫的求车. 拒绝压缩时段不变 。 ▁每通电话有一个录制的单声道,在自动化前准备,没有踏板,DAW,监听,截止日期或全部迁移申请. 接下来验证歌手变化和多频道规划.


[唱综艺小提琴计划](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发 6fa7fc501 + 本地变化。 例/ sdk/offline- singing/clap/ live_ recall. hpp LiveRecall:: fitEnsemble, CLAP 例 0.92.0。 Windows x64 LLVM-MinGW 23.1.6 C++17/20▁check_live_formants.cpp -- spectrum▁两个单声道测试通道,互放链接放出,1频道的程序切换为120至80 BPM. 计划600和1200帧,休息后900帧。 手动PCM和4个搜索匹配44.1/48/96克赫兹. 更改备用元音更改了第二个音符,更早的PCM保存了下来. 2频道拒绝保留了1频道和事件顺序. ▁每个频道的时钟,音符和程序仅限,在自动化前准备. ▁没有提高妇女地位司、监听、截止日期或完整的移民申请。 下一个控制器在计划皮克时的处理时间.


[唱歌的皮卡控制时间](../examples/sdk/offline-singing/clap/formant-instrument.md) 开发 6fa7fc501 + 本地变化。▁例如/ sdk/offline- singing/clap/ live_ recall.hpp LiveRecall:: fitEnsemble, CLAP 例 0.93.0. Windows x64 LLVM-MinGW 23.1.6 C++17/20▁check_live_formants.cpp -- spectrum▁两个单声道测试通道,互放链接释放,程序开关,120到80 BPM. Pitch弯曲,表达式为CC11,手势深度为CC23并维持CC64保留了它们的滴滴. Omitting 各自离开早期的PCM完全相同并更改了后期输出. 手动排程和4个要求对应44.1/48/96克赫兹。 ▁每道时钟,控制需要原始的勾选顺序. ▁没有实际的提高妇女地位司、监听、截止日期或全部移民申请。 接下来在皮克规划中整合出明确的呼吸事件.


[唱出清晰的呼吸生成和接取时间](../examples/sdk/offline-singing/clap/formant-instrument.md) · 开发6fa7fc501 + 本地变化. sdk/sing-dsp/包含/ostf/sing/vocal_breath.hpp VocalBreath, singing.hpp和example/main.cpp. Windows x64 LLVM-MinGW 23.1.6 C++17/20 安装了CTest固定和外部进度,明确沉默和状态复制. 流动收益不同于离线正常化。 单独的 CLAP 数据包路径示例/sdk/offline-sing/clap/read_ recall.hpp 0.94.0 适配词和适配词.▁check_live_formaters.cpp -- spectrum CC20/21 计时闸门带有程序更改并有四个搜索. 校正包只与门内干燥不同,在299/300/300前固定,600前源框封顶为44.1/48/96克Hz. C++17 检查_live_breaths.py通过. ▁没有提高妇女地位司、监听、截止日期或完整的移民申请。 接下来评估内部的电话时间和相机行为以替换引擎.


[唱出内部配音时间](../sdk/singing-dsp/README.md) 开发 6fa7 fc501 + 本地变化. sdk/ sing-dsp/包含/ostf/ sing/vocal_phone_timing.hpp 和相声_player.hpp, example/main.cpp 内部Phones. Windows x64 LLVM-MinGW 23.1.6 C++17/20 安装了 CTest, Vocalnote Envelope 36和44▁ms 表示释放和1/36 秒无声释放,m j a 42/32/126▁ms 重回26/16/63▁ms,边界样本连续性,前包退役,新键和相接期间释放时间为44.1/48/96 kHz. ▁主机准备包并驱动时钟 。 ▁无监听,真实的DAW,截止日期或完全迁移索赔. sdk/sing-dsp/包含/ostf/sing/vocal_sample. hpp VocalSample: packet48,单PCM16LE 16/24/48克赫兹源网格 C++17/20. 本地C++17干燥运行39分以16克Hz为主,120分以24克Hz▁为主,所有原始帧均精确且不沉淀的有限输出均以所有三种宿主速率进行. 中性根和键 60,▁不调音或调音等同 . sdk/ sing-dsp/ 包含/ostf/ sing/ recorded_vowel.hpp和元音- spectrum.hpp 选入可变时段 。 C++17/20 合成 248-272 Hz▁在名义上为220 Hz,沉默拒绝了. 私人C++17 15个英语和5个日语元音,四舍五入估计的MIDI +/-3. 将8.3分之内的40个产出下线,通过1/4的正常相关性抵消52毫秒以上(整数滞后,银行专用下限,而不是精确的担保)。 跟踪模式128-帧区块在44.1/48/96克Hz,在120个案例中超过半秒的有限非零输出。 没有任何困难或最后期限要求。 接下来用活的手势验证相容的边界和完整的被记录的短语.


[已录制的相和元音边界](../sdk/singing-dsp/README.md) ^ 开发出 6fa7fc501 + 本地变化. sdk/ sing-dsp/ 包含/ostf/ sing/ 收录_articulation.hpp,元音_spectrum.hpp 和 example/main.cpp 收录Articulation . Windows x64 LLVM-MinGW 23.1.6已安装C++17/20. 被保护的接车,可变时期证据间隔与保留释放,两个手势启用的门在1对128帧,沉默和DC拒绝. 本地 C++17 单行道 120 个日本包, 估计边界, 交替 MIDI 键 65/66, 勺子/活口/倒地, 128个框架块, 44.1/48/96克Hz, 119个精确边界样本,▁每包退休。 ▁没有独立的调音/标记真实性、倾听、提高妇女地位司、截止日期或全部移民申请。 下回检查录入的元音和相声轨迹.


[录音电话转接和时间](../sdk/singing-dsp/README.md) 开发6fa7fc501 + 本地变化. sdk/ sing-dsp/包含/ostf/ sing/vowel_spectrum.hpp▁Traversal和相声_ player.hpp spliceTimedPhone. Windows x64 LLVM-MinGW 23.1.6 安装了 C++17/20 例/main.cpp 线性并被放宽的位置,持有进度上限,1/128-帧等同,55ms的未投放音效在+/-2半通弯下完全相同. 私人 C++17 4 发音和 20 分时对齐为 15 个英语元音,每分50 ms + 250 ms。 360 以 44.1/48/96 kHz 的每分分别加入,并有准确的第一样本、有限的输出、先前的包退休和持有的键 60 报告。 本地诊断估计器在最终运行前改正为捆绑的短录音. ▁没有声波,语言精度, DAW 或最后期限要求. 下个比较注解再计分和直播电话在全分数上的变化.


[短门安装和直播持续时间编辑](../sdk/singing-dsp/README.md) 开发 6fa7 fc501 + 本地变化 . sdk/ sing-dsp/ 包含/ostf/ sing/ record_articulation.hpp fitGate和相声_ player.hpp retimePhone. Windows x64 LLVM-MinGW 23.1.6 安装了 C++17/20 example/main.cpp 4个72▁ms的门和8▁ms的间隙,压缩同意,后缀身份,有限度的再扫描和转录连续性. 本地C++17 120个日本样本,可压缩72▁ms,先用36▁ms和不变后缀表示出标记. 24 x 15个英文组合在每部手机内以44.1/48/96 kHz重新计时. 禁止监听 提高妇女地位司或限期索赔 接下来用点名的身份证和滑翔机来验证梅莉丝玛


[美利美和注解式电话时间](../sdk/singing-dsp/README.md) 开发6fa7fc501 + 本地变化。 sdk/ sing-dsp/包含/ostf/ sing/melisma.hpp, singing.hpp 和 example/main.cpp unsplit Words。 Windows x64 LLVM-MinGW 23.1.6已安装C++17/20. 订购了稳定的音符ID,5个被推迟的diphthong,有明确的IPA核,固定和加权持续时间以及严格的写出框边. 1/2, 1/4, 1/3 秒的三道门上时间的 C++17 本地英语录音,输入ID异常. 5个音响,4个精确的边界样本,放出和44.1/48/96克Hz的47775/52000/104000门框. ▁主机提供词典,时间地图和歌手. 禁止监听、提高妇女地位司、自动语言或全部移民申请。 接下来比较分数的路由,活的MIDI和源回倒在了综合路径上.


[Vocal 线回放和直播](../sdk/singing-dsp/README.md) · 开发6fa7fc501 + 本地变化. sdk/ sing-dsp/including/ostf/ sing/vocal_line.hpp,相声-口号.hpp 相声-player.hpp相声-polyphony.hpp和相声/主声/cpp相声LineChecks. Windows x64 LLVM-MinGW 23.1.6 安装了C++17/20门,与发音和口音,表达和明确呼吸,求取,全线保存替代,▁stale 身份/距离拒绝和同键音符ID在44.1/48/96 kHz. C++17 本地120个日语片段,以257 vs 128帧为分叉/vibrato/fall,一个英文单词在三道门上,以157 vs  128. 帧为分码,与直接SDK发送进行精确比较. ▁前一个 CLAP 示例 -- spectrum▁在定时曲线变化后通过 。 ▁主机供应词典,节奏转换,装订验证和被钉入的银行. VocalLine, DAW 内部没有软件包认证, 无法监听或完整迁移请求 。 接下来比较分数相通的跨语言语音选择并合成回落.


[在一个有记录的银行进行混合读取](../sdk/singing-dsp/README.md) · 开发6fa7fc501 + 本地变化. sdk/ sing-dsp/包含/ostf/ sing/arpabet_bank.hpp, word_pronucation.hpp , signal_line.hpp; sing.hpp和example/main.cpp▁mixbankChecks. Windows x64 LLVM-MinGW 23.1.6 C++17/20已安装消费者. Kana 和 明确的 IPA 投影 与 批准 和 符号 诊断 时间 元音应力 分层▁有 音符口音,回滚▁在缺失的歌手上. C++17 当地39个英语录音,提供根数估计,120个经批准的日本卡纳单位和一个英语单词跨越121个出入口,有限度地非零输出,120个精确的接合和在44.1/48/96克赫兹的英语出入口内找寻. ▁不收听,全由日语报道,DAW或完全重置索赔. 接下来验证对等的 CV- Bank 路径和缺失-接地合成.


[记录的CV查取和启动替换](../sdk/singing-dsp/README.md) 开发6fa7fc501 + 本地变化. sdk/ sing-dsp/包含/ostf/ sing/ recorded_mora.hpp,相声_line.hpp; sing.hpp和example/main.cpp 相声录制. Windows x64 LLVM-MinGW 23.1.6已安装C++17/20. CV检索,映射批准,压缩政策,只生成发端,干后缀字节比较,回滚,出闸率和求取. 本地C++17 120个日语kana + 15个英语元音符 + 1个K AY 被强制丢失 CV,136个非零有限度的门,有135个精确的边界标本,最后一道门求取于44.1/48/96 kHz. 只有一个综合攻击。 ▁主机必须提供所选择的银行和经批准的标记. ▁在一次CV投影,监听,真实的DAW或完全的移民主张中,没有可达. 接下来连接孤立的英语codas和同线中被选中的-bank鼻结.


[孤立的英语配音和codas](../sdk/singing-dsp/README.md) · 开发6fa7fc501 + 本地变化. sdk/ sing-dsp/包含/ostf/ sing/ recorded_english.hpp和 recording_nasal.hpp, example/main.cpp records Articulation. Windows x64 LLVM-MinGW 23.1.6 安装了C++17/20灯/时间,使用校正音频,放出边界,鼻头,拒绝回滚和求取. 当地C++17在44.1/48/96克Hz与日语所记录的元音相接,6个闭口鼻体相接,还生成相和. AY前后相接24个相和,48个有限度的非零相接门每分速率,47个相接等分相接,而最终相接的相接门每个相接相接. ▁没有真正的DAW,▁听或完全重置索赔。 C++17/20时间,220Hz校正攻击转移到了60号钥匙上,在48kHz时,不断上升的过道182-185帧相去甚远,63号钥匙被否决了,之前的准备被保留. 接下来比较活的振荡器过渡.


[活源和共振发音](../sdk/singing-dsp/README.md) 开发 6fa7fc501 + 本地变化. sdk/ sing-dsp/包含/ostf/ sing/live_formant_voice.hpp,相声_手机_timing.hpp , example/main.cpp liveResonanceChecks. Windows x64 LLVM-MinGW 23.1.6已安装 C++17/20和C++17 指南节选. 30起,块分拆,状态复制,关闭,连接攻击,放出,四个手势,无效事件保留. ▁在44.1/48/96克Hz,22发×5个元音×3个滑翔设置,在键57上160ms+160ms连接元音,最大绝对PCM三角洲1.50e-8或更干并用7.46e-9等并用并用手势. ▁没有主机截止时间,真正的DAW,监听或完全重置索赔. 下一次验证有共享音符所有权的已记录和共振道之间的源变化.


[一张录音和合成来源](../sdk/singing-dsp/README.md) ^ 开发出 6fa7fc501 + 本地变化. sdk/ sing-dsp/including/ostf/ sing/live_formant_voice.hpp,相声_player.hpp ,元音_spectrum.hpp▁有例/主.cpp▁有记录的发音. Windows x64 LLVM-MinGW 23.1.6 安装了 C++17/20 和 C++取用例. ▁同音符干录和活共振开关,投出,投出曲线,回放后 Stale放出/重放,定时再放出,短音0/10/20毫秒的空隙与明确弯道核对. 本地 C++17 120 日语录音,每集以44.1/48/96克Hz为单位,每集240个正合,以127个方格块相同重放. 1.50e-8. 保持干和显源等式比较。 ▁主机针发声和曲线,使检查站恢复的已停滞事件无效. ▁没有实际的提高妇女地位司、截止日期或监听要求。 下一次统一多声道发送和表达,用于混合源.


[▁多声道MIDI和自动电话更改](../sdk/singing-dsp/README.md) · 开发6fa7fc501 + 本地变化。 sdk/ sing-dsp/包含/ostf/ sing/live_vocal_mixer.hpp, sd克/ sing -- dsp/example/main.cpp 混合MidiChecks, 混合BankCheck,▁有记录的解析。 Windows x64 LLVM-MinGW 23.1.6安装了C++17/20和C++取出导片段. MIDI 顺序回滚 16个插槽 溢出  Stale 释放 CC11 弯曲 独立呼吸 干燥和合成源交换 K Y AA 自动节奏变化匹配手动边界和PCM,时间为44.1/48/96 kHz. 本地 C++17 120个日语片段分出15组,每组为干8个外加8个合成声音,127帧重放完全相同,0个计分的scalar操作员在重置,发送,回放和切换时新呼叫. ▁每发一发3秒的音频只用0.785/0.777/1.612 s进行连续渲染通话。 ▁这个建筑上的固定泳池16816字节. ▁没有DAW,主机截止日期,监听或完全更换索赔. 接下来比较有记录的攻击与持续相接的相接相接相通相接相继相接相去相接相隔相接相续相接相相接相邻相接相遇相接相距相接相近相接相离相接相被接相接时相接相机相接相向相接相合相接相逢相接相差相接相干相接相同相通相通相相接接相相通相遇相遇相相相相接互接相相相遇相通相同相接相会相接相交相相相被相接相取相相相同相相相通的相相相取相接相中相相相离相相相有相相相会相相相的相相接而相相相能相相相可相相相向相相相去相相相交相接相有相接相后相相相后相接相.


[录音发音和元音相](../sdk/singing-dsp/README.md) 开发 6fa7fc501 + 本地变化. sdk/ sing-dsp/ 包含/ostf/ sing/ recorded_mora.hpp, sive_formant_voice.hpp , synual_spectrum.hpp. 声优- player.hpp和例/main.cpp 记录的发音和混合 BankChecks. Windows x64 LLVM-MinGW 23.1.6已安装了C++17/20,C++717 向导片段. ▁在44.1/48/96克Hz时,当地C++17用120个日语片段,112位测量出非零接力. 48克Hz峰值边界阶次为0.104133至0.0000948,周围为相差5米的RMS 0.01705至0.01752. 114个特意不使用同银行元音制成的CV,32个软,40站,42个风切变相测试. 220个Hz相位测试在25米后,相对RMS在10-20米的不间断声调下从1.979到0.0213相差48克Hz. 120活元音转换率再被分出缓冲压. ▁没有提高妇女地位司、监听或完整的重置索赔。 接下来比较所记录的周期过渡并验证所剩的银行选择行为.


[已录制的歌手选择和连接周期](../sdk/singing-dsp/README.md) · 开发 6fa7fc501 + 本地变化. sdk/ sing-dsp/ 包含/ostf/ sing/ record_cv_bank.hpp, recorded_mora.hpp , kana_word.hpp. record-articulation.hpp; sive_formant_vocal_mixer.hpp▁有选择的银行检查和混合银行检查。 Windows x64 LLVM-MinGW 23.1.6已安装了C++17/20,C++717指南节选. Mixer 50608字节外加交易副本. 本地主机以44.1kHz为标准解码了154个别名,在MIDI 60/48kHz上增加了137个并非0个,重复了7个,不支持了10个读取. ▁在相对拒绝之前精炼出投手候选人. 本地120个相接元音,114个被强制丢失的CV,113个非零攻击标记,位于44.1/48/96克Hz. 频道选择, 旧的符号拒绝, 保留对等, 中断 10 ms 周期过渡 。 ▁没有自动文件加载、 DAW、▁听取或全部迁移要求 。 下一次审计仍保持得分和MIDI处理当前引擎.


[运输和定时电话播放](../sdk/singing-dsp/README.md) 开发 6fa7 fc501 + 本地变化。 sdk/ sing-dsp/包含/ostf/ sing/live_vocal_ score.hpp 和 example/main.cpp 活分数检查和混合银行检查。 Windows x64 LLVM-MinGW 23.1.6已安装了C++17/20,C++ 17 README节选. ▁在44.1/48/96千赫时,有7部记录的手机经过了中音节变换,与直接勾选的PCM匹配,捆绑的交付与手动语音匹配,呼吸匹配样本At,缺失源和无效时钟被拒绝. C++17 本地120 CV录音外加15个被映射出英国元音和一出被生成的发作案例按每分速打出136个闸门. Mono道, Cold 寻求重启电话, 复制光标以精确地继续 。 ▁没有DAW或听。 ▁下次比较作者的皮卡调度和字典处理 。


[计分一致的职位](../sdk/singing-dsp/README.md) 开发 6fa7 fc501 + 本地变化 . sdk/ sing-dsp/ 包含/ostf/ sing/live_vocal_ score.hpp plan Onsets and example/main.cpp liveScorececks. Windows x64 LLVM-MinGW 23.1.6▁在44.1/48/96 kHz安装了C++17/20,C++取17 README节选和136个本地出入口. 已验证的65▁ms领先120至60 BPM,44▁ms放出空间,短空,有明显的音符和前置位置,被阻断重叠,同时起步和不匹配. ▁主机对匹配的符号进行分类,并且提供孤立的匹配. ▁没有DAW或听。 接下来将混音解析度与现有的SDK单词和mora API进行比较.


[混合词组和分词](../sdk/singing-dsp/README.md) · 开发 6fa7 fc501 + 本地变化。 sdk/ sing-dsp/ 包含/ostf/ sing/ lyric_ speak.hpp 校正 LyricPhase 和 example/main.cpp lyri克Phasechecks。 Windows x64 LLVM-MinGW 23.1.6安装了C++17/20和C++ 17 README节选. 日语kana,分出英文拼写,压力,与Katakana相匹配,人工保护和全字拒绝. C++17 本地 126052-enter lexicon 使用外接解码和合成拼音分解,125921相匹配音节边界并保留了手机和应力,109615多音节. 不包括114个外接拼音过滤器和17个没有核或足够字母. ▁主机用品订购了单元和版本候选人. ▁没有DAW或听。 下一张地图单位的ID, 以记出包括melisma和缺失的ID开始 。


[语言标识任务和注释发布](../sdk/singing-dsp/README.md) · 开发6fa7fc501 + 本地变化. sdk/ sing-dsp/包含/ostf/ sing/lyric_ degion.hpp, melisma.hpp 例/main.cpp 分配检查和混合银行检查。 Windows x64 LLVM-MinGW 23.1.6 已安装 C++17/20 3 相继运行 C++ 17 README splippe. 平稳而不完整的时钟,一对多,组合并配对的ID,有明显的IPA核,日语长元音,闭塞,鼻音和英语双音符固定有最后一站,非零校正的银行PCM为44.1/48/96克Hz. 较早的一次C++20测试在重新运行时没有重复的呼吸门检查后崩溃,减少了多声测试堆栈的使用,并在地址Sanitizer下检查了测试. 原因未证实。 人工投资促进机构需要东道主的时间安排。 ▁没有DAW或听。 下一个手柄独立地继续标记和关闭,然后横跨相邻的音符。


[▁日本的长度标记和连接的关闭](../sdk/singing-dsp/README.md) 开发 6fa7 fc501 + 本地变化 . sdk/ sing-dsp/ 包含/ostf/ sing/ 连接_lyrics.hpp, lyric_ department.hpp , liric_ speak.hpp和 example/main.cpp 连接检查. Windows x64 LLVM-MinGW 23.1.6 已安装 C++17/20 3▁各运行. ▁日本元音和鼻接续,前缀和独立的标记相接,闭塞抑制了缺口,和弦和重叠,缺少了材料. 局部C++17 S/SH,CV和持续的元音录音,压缩启用,以44.1/48/96克Hz为6个3个音符序列. ▁所有槽非零,整个输出等于257个帧块. 之前的测试套接字堆叠 复制在地址安全器下 。 分离出主巢独立检查,将所记录的元音测试副本移动到堆放地. C++17 地址 Sanitizer 完整实例以 1 MiB 堆栈通过▁三通运行 。 被录制为元音固定堆放框943512至119672字节. ▁没有自动的英语至日语长度映射,没有DAW或收听. 接下来比较罗马化的mora输入和字典优先.


[罗马化读物和字典优先](../sdk/singing-dsp/README.md) · 开发 6fa7 fc501 + 本地变化. sdk/ sing-dsp/ including/ostf/ sing/ sinked_lyrics. hpp plan SungTokens, lyric_ speater.hpp, kana_word.hpp , 收录_cv_bank.hpp(收录_mora.hpp), arpabet_bank (收录).hpp和例/main.cpp romanchecks, 所选的 Bankchecks. Windows x64 LLVM-MinGW 23.1.6已安装了C++17/20. 170合成单摩拉因以48克Hz出产了非零输出. 当地C++17 174个日文表格和未发号施令,提供条目:103个字典和71个日文. HI 映射到与 kana 相同的 IPA. 密钥 65 的120个本地 CV 剪辑, 并允许压缩, 360 完全一样的非零 kana 与 roman PCM▁在 44.1/48/96 kHz 的比较. 手动,模棱两可和版本测试, C++17 指南节选. ▁主机用品词典. ▁没有不受限制的自动语言检测,未知的拼写被拒绝. ▁没有DAW或听。 下一次针对需要的引擎行为审计剩余主机适配器和源路径.


[分离 MIDI 表达式和打分的手势窗口](../sdk/singing-dsp/README.md) · 开发 6fa7 fc501 + 本地变化. sdk/ sing-dsp/包含/ostf/ sing/live_vocal_keyboard.hpp,活_vocAL_mixer.hpp ,活_formant_voice.hpp和活-vocal-score.hpp. Windows x64 LLVM-MinGW 23.1.6 安装了 C++17/20 例/main.cpp 键盘检查和分数GestureChecks. ▁在44.1/48/96克Hz对接手动PCM,用于所持序列变化,一用求同,呼吸,同时放出和有节奏意识的表达窗口. 检查了 Stale 选择,回滚, 半毫分秒圆。 C++17 向导节选和2048-键探测器,134496字节,零观测到普通新/新[] 发送/移交时的电话。 ▁主机提供不可改变的装订和解码包. ▁没有DAW,最后期限或监听要求. 接下来对照已存在的回放比较完整已录入并合成的短语路径,包括源切换.


[混合源重播](../sdk/singing-dsp/README.md) 发展6fa7fc501 + 工作树. sdk/ sing-dsp/包含/ostf/ sing/live_vocal_part.hpp和活活活活-vocal-score.hpp. Windows x64 LLVM-MinGW 23.1.6 安装了 C++17/20 例/main.cpp sivePartChecks. 有序行道,明确读取,CV,成形元音,成形和长度标记. ▁在44.1/48/96克赫兹120至150个BPM全速区块上,257个框架配有回滚、求取和银行保留。 合成JA到ARPAbet,AA到CV只有48千赫. C++17 README和本地120个日语录音,收视率为三等分,音符ID和正峰仅收视. ▁没有DAW、监听或旧式对等索赔。 下一次检查缺失的关闭发布和源代码变化的匹配接合 。


[禁闭时间和重播](../sdk/singing-dsp/README.md) 开发6fa7fc501 + 工作树. sdk/ sing-dsp/包含/ostf/ sing/live_vocal_part.hpp. Windows x64 LLVM-MinGW 23.1.6 安装了 C++17/20 例/main.cpp sibilantPartChecks. 合成 S/SH 关闭,沉默,早期口音排斥,多摩拉接车,内置时间,不匹配和相冲突的边缘在44.1/48/96 kHz. 本地C++17 S和SH录音有CV或元音,3放入×3速率. 257帧的所有18个输出都与直接活VocalScore全缓冲PCM相匹配. ▁没有遗留的引擎 PCM, DAW 或监听索赔. ▁下次将选中的部分源连接到 MIDI 补丁而不重复歌手映射 。


[共享 MIDI 和分数电话序列](../sdk/singing-dsp/README.md) 发展6fa7fc501 + 工作树. sdk/ sing-dsp/包含/ostf/ sing/live_vocal_part.hpp,活活活活键盘.hpp和活活活-vocal-mixer.hpp. Windows x64 LLVM-MinGW 23.1.6 安装了 C++17/20 例/main.cpp partKeyboardChecks. ▁一个持有的MIDI密钥在5个有记录的和有表情的成型阶段间切换. 相匹配的257帧MIDI对分44.1/48/96克Hz. ▁在部分处理,节奏更新和密钥不匹配后检查了寿命 。 本地C++17在关闭,早期和内部布置下记录了S/SH和CV,18个匹配的MIDI vs得分PCM和绝对帧间隔. 引导探测器观测到零个普通新/新[] 仅限装订、装订和记事。 重新编译预览标题 。 ▁没有DAW、截止日期或旧式PCM索赔。 下一次在直接键盘输入中验证缺失的字典和默认的表达覆盖.


[MIDI 频道元音和未指定的音符](../sdk/singing-dsp/README.md) 发展6fa7fc501 + 工作树. sdk/ sing-dsp/包含/ostf/ sing/live_vocal_part.hpp和活活活活键盘.hpp. Windows x64 LLVM-MinGW 23.1.6 安装了 C++17/20 例/main.cpp 默认键盘检查和活部分检查. 已验证128个密钥,每键重置,▁stale selection 拒绝,读取错误并重复ID拒绝,未指定音符并仅用呼吸回放. 48千赫时合成CV和英语AA. C++17指南和当地录制的日文a/i,195ms,速度100,128键×3速率(44.1/48/96克Hz),768个有限度的非零MIDI输出量相匹配于257个框架块中的明确分数PCM. ▁没有遗留的二进制,音频截止日期, DAW 或监听要求. 下一次审计仍然是与现有引擎相对应的直接表述和源库路径。


[直接表述和准确记录选择](../sdk/singing-dsp/README.md) · 开发6fa7fc501 + 工作树. sdk/ sing-dsp/包含/ostf/ sing/连接_lyrics.hpp, lyric-dignation.hpp , communant_lyri克.hpp.活_formant_vocal_part.hpp;活-vocal-bank.hpp和record_english.hpp。 Windows x64 LLVM-MinGW 23.1.6 安装了 C++17/20 例/main.cpp 直接部件检查和活性部件检查. 手动IPA计时,持有元音,无效单位和准确的别名诊断. 48千赫时24个孤立英语对齐的合成模型. C++17 向导示例和当地120-记录的日本国道在120-后为150 BPM,44.1/48/96 kHz. 直接投资促进机构有明确的出借词记录,与所有360卡纳产出相符。 ▁没有绑定的wo使用普通的别名. ▁没有任意IPA分割,遗留引擎PCM,DAW或监听主张. 下一次审计对单独的滑行和交付控制进行实时输入处理.


[独立滑翔和音符表达式](../sdk/singing-dsp/README.md) 开发6fa7fc501 + 工作树. sdk/ sing-dsp/包含/ostf/ sing/live_vocal_part.hpp. Windows x64 LLVM-MinGW 23.1.6 安装了 C++17/20 例/main.cpp 直接ExpressionChecks和livePartCheckers. 显性平面滑翔和斜面滑翔,平面,四个同时表达和每样覆盖。 257帧的Frant MIDI相匹配分数,48千赫的合成ARPAbet滑翔和应力探测器. C++17指南和120个本地日语录音,包括25个独立的滑翔控制器,120后为150 BPM,44.1/48/96 kHz. 具有毫秒窗口的直接IPA匹配了全部360kana和绝对tick PCM输出. ▁没有遗留的引擎PCM, DAW, 截止日期或监听请求. 下一次审计剩下的引擎依赖性的原始语音库和发音路径.


[模拟日本 CV 记录导入](../sdk/singing-dsp/README.md) · 开发6fa7fc501 + 工作树. sdk/ sing-dsp/包含/ostf/ sing/cv_bank_import.hpp和录入_cv_ bank.hpp. Windows x64 LLVM-MinGW 23.1.6 安装了 C++17/20 例/main.cpp 银行导入检查. 合成立体声PCM8/16/24/32并浮32▁第1通道,正负截取,CP932卡纳,故障及部分负载诊断. C++17指南和120个通过文件名和UTF-8表格导入的本地WAV匹配了直接的单包. 120分后150分BPM的分数回放比对了257个方块中44.1/48/96克Hz的360分比较. ▁主机供应文件字节并转码为非kana后遗症名. ▁没有遗产二进制, DAW 或监听主张 。 ▁下次审计 英国银行调音和记录源选择。


[测量英语电话调音器](../sdk/singing-dsp/README.md) 开发6fa7fc501 + 工作树. sdk/ sing-dsp/包含/ostf/ sing/arpabet_bank.hpp. Windows x64 LLVM-MinGW 23.1.6 安装了 C++17/20 例/main.cpp▁在 16/24/48 kHz 输入时测量出 BankChecks. C++17指南和39个本地16kHz剪辑. 默认36被接受,AO/UH/UW需要审查. 明确的季度估计数与19个参考根吻合,20个未调整。 SDK回放与明确根相匹配 117个全257个机身 得出44.1/48/96克Hz。 ▁没有 DAW, 遗留的二进制或监听测试. live_vocal_part.hpp 发布 RegionChecks 和元音 Only EntryCheckers (最大开口错误 2.98e-8), 映射了 MIDI 密钥 0/35/97/127 . C++17▁有5个记录的释放量,分3个速率. 本地名词126044音节分出并有8个直接相通的条目. 混合的日文/英文有吸气,手势和120至150个BPM相匹配127/509帧区块,所有三种速率. ▁有收录的英语音节通过活地_vocal_part.hpp,收录于_english.hpp 收录于-nasal.hpp和相声-stop.hpp. ▁在MIDI 35/57/97号站,无论有无尸体,合成都维持了M/N。 48kHz的本地C++17接受了2/8测量出M/N窗口,并演奏了有明确CV根的8/8. ▁这并不能验证投出感知. ▁主机供应词典和批准的框架. 接下来将消耗宿主整合到这个 SDK 之外.
