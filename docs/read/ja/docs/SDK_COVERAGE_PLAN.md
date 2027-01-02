<a id="sdk-coverage-plan--sdk対応範囲計画"></a>
# SDKの操作別対応範囲

[![English](../../../images/nav/lang-en.svg)](../../en/docs/SDK_COVERAGE_PLAN.md) [![日本語](../../../images/nav/lang-ja.svg)](SDK_COVERAGE_PLAN.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/SDK_COVERAGE_PLAN.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/SDK_COVERAGE_PLAN.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../SDK_COVERAGE_PLAN.md)


[SDK 1.1.28](releases/SDK-1.1.28.md) · OSTF 6.0.0

> 開発時の計測記録は原文です。各項目のリンクから各言語の手順と測定条件を確認できます。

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

[Stable scope and report fields](../../../../sdk/SCOPE.json) · [C API and consumer](../../../../sdk/abi/README.ja.md) · [SDK 1.1.27 evidence](../../../releases/receipts/SDK-1.1.27.json)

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

2026-12-21 · [Format matrix](../../../../sdk/features/README.ja.md) · [対応一覧](../../../../sdk/features/README.ja.md) · Track each direction separately. Check external bytes against independent fixtures and compare musical fields after reimport. Record defaults, rounding, omissions and refusals.

| Format | Import to Core | Export from Core | Remaining work |
|---|---|---|---|
| [SMF 1](../examples/sdk/singing/import-smf.md) | Monophonic vocal tracks, automatic running status, lyrics, attack and release velocities, tempo and meter maps, clicks and channels in report, optional clip layout from matching report | Nonoverlapping vocal clips, optional running status, channels by order, ID or matching MIDI, opt-in sharing with conflict checks, fixed or matching MIDI clicks | Broader event support and public SDK integration |
| [MusicXML](../examples/sdk/musicxml-playback/README.md) | Opening tempo and bounded repeats | No general writer | Define and test a common note, rest, lyric and tempo subset in both directions |
| SVP, VSQ/VSQX, VPR, UST/USTX | No direct reader | No direct writer | Document common timing, lyric, pronunciation and curve semantics with independent fixtures. Product adapters stay outside this repository. |

[singing-smf/0.11](../../../../examples/sdk/singing/check_import_smf.py) · Windows Python 3.12.14 reference CLIs. Independent bytes, separate 4096-event tempo and meter tests, simultaneous changes at tick 720 (750 ms), 24 vocal events, 24/12/36 MIDI clocks per click after lyric and pitch edits, channels 3 and 16 restored after splitting clips, reordering same-name tracks and editing lyrics, two clips restored at ticks 120 and 810, all 128 release velocities and omission, 3 status bytes omitted and restored, 126 MIDI and 9 clip report refusals, 64 export refusals plus 5 channel CLI refusals. Shared channel 3 accepted different pitches and a one-tick gap, rejected touching and overlapping equal pitches in both orders. No SDK export or external DAW test.

2026-12-21 · [singing-smf/0.2](../examples/sdk/singing/import-smf.md) · Python reference import now accepts 1–4096 SMF 1 tempo events at fixed meter. Windows Python 3.12.14 verified exact source timing, lyric boundaries, 24 constant-tempo events, 107 rejections and CLI output. Export and preview remain constant-tempo only. No SDK API change.

[Mac plug-in matrix](MAC_PLUGINS.md#en) · Four ad hoc signed Universal 2 reference bundles ran on macOS 15 natively and through Rosetta. VST3 discovery and proposals, CLAP native notes and both gain sessions were checked. No external DAW or Intel hardware claim. Existing SDK figures still apply because the changes concern loading and controller input.

2026-12-21 · [singing-smf/0.1](../examples/sdk/singing/import-smf.md) · Python reference CLI only. SMF 1 to Core 6.0.0 candidate, constant tempo and meter, 1–8 monophonic vocal tracks. Windows Python 3.12.14 matched 24 note and lyric events and rejected 98 invalid or unsupported inputs. No SDK export, native project conversion or external host evidence. Next cover tempo changes.

[SDK feature reference](../../../../sdk/features/README.ja.md) · [SDK機能一覧](../../../../sdk/features/README.ja.md) · [Español](../../../../sdk/features/README.ja.md) · [简体中文](../../../../sdk/features/README.ja.md) · 2026-12-21. The seven tables separate SDK exports, native libraries, reference hosts and offline examples. [Studio integration by operation](../../../STUDIO_INTEGRATION.ja.md) · [Studio結合状況](../../../STUDIO_INTEGRATION.ja.md) · [Español](../../../STUDIO_INTEGRATION.ja.md) · [简体中文](../../../STUDIO_INTEGRATION.ja.md). Source-level findings are separate from SDK conformance.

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

[C ABI usage and outcomes](../../../../sdk/abi/README.ja.md) · [使う場面と得られる結果](../../../../sdk/abi/README.ja.md) · Four languages cover 83 functions. Portable DSP has seven task groups. No export changes.

[C ABI reference](../../../../sdk/abi/README.ja.md) · [C ABIリファレンス](../../../../sdk/abi/README.ja.md) · 83 public declarations across OSTFP, Portable DSP, HPSS and separation. Header coverage only. 各配布版の対応機能は個別に確認してください。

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



C、Python、TypeScriptの開封結果は、許可した素材のバイト列がManifestと一致すると verifiedExternalAssets を返します。保存済み音声の試聴には、対象レンダーとデコーダーの検査も必要です。

Plugin APIの復元プレビューは、観測したレンダラーを照合済みのOSTFP、選択中の有効なデバイス、保存状態の識別情報と結び付けます。保存された名前空間があれば観測値との一致を要求します。版の互換性と復元結果はホストが別途検証します。 [ネイティブ復元の事前判定](SDK_ADOPTION.md#check-native-restore-before-loading-a-plug-in)

SDK 1.1.27の受入再現は、Python・JavaScript・Package Cで操作の状態と診断位置を照合します。受け側の照合、ネイティブ状態の適用、静的出力の検証、代替WAVの再現はそれぞれ証拠を分けます。

Portable DSPのC++17スペクトル解析器は1チャンネルの連続音声を1024サンプルの窓で256サンプルごとに解析する。ホスト上の処理時間と多チャンネル同期は未検証。

C++17のSpectralProfileで周波数ごとの平均と最大パワーを記録し、選択区間の帯域差を測れる。ノイズの自動判別と除去は対象外。

PythonのWAV実行例ではWindowsのローカル認識器を使い、発話と単語の候補を元音声のフレームに対応付ける。話者分離、歌詞の自動抽出、スコアへの採用は対象外。

WAVの歌詞候補は発話推定または休止で分けた区間への既知歌詞の割り当てに対応する。JSONで元のフレームを保ち、簡易LRCでは単語時刻と終端を省く。歌唱認識とCoreへの採用は未検証。

PythonのPCM16実行例で音のある区間と急な音量上昇を別々に検出する。既知の歌詞の割り当てと終了しきい値、最小発音時間を共有できる。音の分類と修復は対象外。

C++17のステレオ解析器は同期した左右の入力から時間差ゼロの相関、MidとSideの実効値、周波数別パワーと位相差を返す。ホストの処理期限と独立した機器間の同期は未検証。

C++17の帯域メーターはモノ、Mid、Side、ステレオで連続するビンのパワーを合算する。上昇、下降、実効値のピーク保持を個別に設定し、256フレームごとに更新する。

Portable DSP 2026.12.20-rc.2でラウドネスv1のPCM16用Python参照例と32～512フレームのC++単体計測例を追加した。実際のDAWでの処理期限は未検証。

audio-analysisの参照例でMusicNetの独奏4曲に対して音量とスペクトルの変化による発音検出を比較できる。試作方式は評価専用。

audio-analysisの時刻評価はフレーム単位で発音の早まりと遅れを返し、対応を固定した比較と再照合を区別する。編集候補は変更しない。

audio-analysisの参照例は波形とスペクトルから発音ごとに開始位置を推定し、無補正と固定補正に照らして比較する。元音声のフレームと根拠を返し、自動編集は行わない。

audio-analysisの参照例は山ごとにしきい値と間隔による採否を記録し、見逃しと余分な検出を分類してオフラインの2方式を比較する。編集候補は変更しない。

audio-analysisの参照例はスペクトルの増加が続く割合を測り、低音量の注釈との一致を元音声のフレームで追跡する。オフライン評価専用で編集候補は変更しない。

audio-analysisの参照例でスペクトルの山の前後の波形差分を測り、判定で失った短い発音と再検出した発音を追跡する。オフライン比較専用で編集候補は変更しない。

audio-analysisの参照例は発音候補前後の主な周波数の幅、共通の倍音と音量の落ち込みを測り、同音再発音を追跡する。編集候補は変更しない。

audio-analysisの参照例は見逃した同音再発音を元音声の候補位置まで追跡し、音量の谷による時刻調整と弱い候補の追加を比較する。編集候補は変更しない。

audio-analysisの参照例で倍音の位相変化と山の相対的な強さから同数の候補を選び、音量の落ち込みが小さい同音再発音を追跡する。編集候補は変更しない。

audio-analysisの参照例は複数の周波数成分で位相変化が同じ時間帯に重なるかを調べ、同数の候補を選ぶ方式と比較する。編集候補は変更しない。

audio-analysisの参照例で未使用のピアノ6録音を同音再発音4件ずつにそろえ、奏者別の件数、録音別F1の平均と1録音ずつ除いた結果を返す。

audio-analysisの参照例で局所的な音量と波形の一次差分を測り、位相から追加した候補を発音中の音符と照合する。編集候補は変更しない。

audio-analysisの参照例で固定帯域の倍音の変化を測り、同じ録音内で注釈と一致した候補と未一致の候補を比較する。

audio-analysisの参照例で通常検出と位相から追加した弱い候補に同じ解析窓を使い、新しい周波数ピークを測る。

audio-analysisの参照例で発音候補の位置を保ち、候補時刻とスペクトル変化のピークで過渡音の強さを前後の区間と比較する。

audio-analysisの参照例で立ち上がり時刻と一律の時刻補正を比較し、再照合した一致数と元の対応を固定した誤差を返す。

audio-analysisの参照例でピアノの発音時刻の補正に伴う一致の増減と対応の変更を同音再発音も含めて追跡する。

audio-analysisの参照例で発音直前の実効値による選択補正と一律補正を比較し、発音候補の遅れと早まりを分けて集計する。

audio-analysisの参照例でピアノ、フルート、ヴァイオリン、チェロの発音時刻を録音別・区間別に比較し、元の対応を固定した誤差も返す。

audio-analysisの参照例で弦楽器の別区間を使い、10 ms早める前後の同音再発音と符号付き時刻誤差を追跡する。

audio-analysisの参照例で弦楽器の同音再発音を追跡し、除外段階ごとに候補を戻した結果を20 msと50 msで比較する。

audio-analysisの参照例で弦楽器の弱いピークを選ぶ4方式を、区間ごとの追加件数をそろえて比較する。

audio-analysisの参照例で弦楽器の既存の発音候補からの最小間隔を3通りに変え、同数の弱いピークを追加して比較する。

audio-analysisの参照例で弦楽器の別区間を使い、弱い候補の追加を見送る条件を追加なし・固定5件と比較する。

オフライン例 onset-pitch-ceiling/1 はフルートとチェロ519区間で上限4種を比較。1400 Hzでは700 Hzに対し一致66件を得て1件を失った。倍音照合で高域の一致をさらに1件失った。既定値は維持。

オフライン例 onset-ceiling-context/1 は643区間中104件でオクターブ違いを確認。前後の窓で決められない場合に低い候補を残すと一致2件を回復したが、高音の一致29件を失った。自動適用なし。

オフライン例 onset-adjacent-period/1 は6件の前後両窓で低い候補の差が小さいことを求めると修正1件を維持し、誤った引き下げを4件から2件に減らした。元の一致428件に対して427件。

StereoAlertBlocks で帯域別の警告判定を元音声フレームに対応付け。44.1/48 kHzの4分割条件で一括入力と一致。合成信号のオフライン試験のみ。
オフライン例 marker_mono_loss_intervals で左右の平均パワーと最短継続時間による絞り込みに対応。短い末尾は44.1/48 kHz PCM16/24、入力下限の境界は48 kHz PCM16の合成音で検証。実DAW未検証。
オフライン例 audition_band_markers で履歴と提案を照合し、候補IDから原音とモノラルPCMを抽出。44.1/48 kHzの合成PCM16/24で検証。再生なし。
オフライン例 propose_band_markers で同時検出区間のマーカー候補を生成。44.1/48 kHzの合成PCM16/24で120から60 BPMをまたぐ時刻を検証。編集なし。
オフライン例 audition_band_ranges でWAVを1回読み込み、全帯域の原音とモノラルPCMを同期抽出。44.1/48 kHzの合成PCM16/24で再判定後の履歴を照合。再生は対象外。
オフライン例 refilter_band_history は保存JSONからファイル読込・FFTなしで再判定。44.1/48 kHzの合成PCM16/24で再測定と履歴IDまで一致。変更時の無効化はホスト側。
オフライン例 min_simultaneous_bands で同時検出フレーム数と継続区間を集計。44.1/48 kHzの合成PCM16/24で帯域の入れ替わりと末尾1フレームを照合。
オフライン例 group_intervals=True で各帯域の検出根拠を保持し、確認用の範囲と同時検出範囲を区別。44.1/48 kHzの合成PCM16/24で連鎖と端点の接触を検証。
オフライン例 stereo_selection_bands の below_correlation で帯域別の負相関区間を抽出。44.1/48 kHzの合成PCM16/24で左右下限・途切れ・短い末尾を検証。境界は測定点単位。
オフライン例 correlation_floor_dbfs で測定値を保持したまま左右のレベル下限を判定。44.1/48 kHzの合成PCM16/24で最小刻みの信号と無音を確認。信頼度推定は対象外。
オフライン例 include_correlation=True で直流を含む時間差ゼロの帯域別相関を取得。44.1/48 kHzのPCM16/24で2インパルスの6帯域理論値と照合。遅延推定は対象外。
オフライン例 include_balance=True で左右のエネルギーバランスと右から左を引いたdB差を取得。44.1/48 kHzのPCM16/24で2インパルスの6帯域理論値を照合。聴感上の定位は対象外。
オフライン例 include_channels=True で左右別のエネルギー・RMS・dBFSを取得。44.1/48 kHzの合成PCM16/24で最大振幅と最小刻みを左右に分けて検証。
オフライン例 include_levels=True で入力・Mid・SideのRMSとdBFSを取得。44.1/48 kHzの合成PCM16/24でFFTのゼロ埋めを測定時間から除外することを確認。
オフライン例 stereo_selection_bands に元のスコアを指定し各点の両端を変換。44.1/48 kHzの合成ステレオPCM16/24で120から60 BPMをまたぐ分数時刻と一致。スコアのバイト一致が必要。
オフライン例 stereo_selection_bands で1024フレーム単位の時系列を最大4096点取得。44.1/48 kHzの合成PCM16/24で帯域別エネルギーの合計を照合。保存済み境界の時刻のみ。
オフライン例 stereo_selection_bands は閾値なしで選択範囲全体を測定。44.1/48 kHzの合成PCM16/24で空範囲、無音、同相を確認。
オフライン例 stereo_loss_bands の include_mono=True で帯域別残存率とdB変化を算出。44.1/48 kHzの合成PCM16/24で無音、完全な打ち消し、最小刻みの半分の残留を区別。
オフライン例 stereo_loss_bands は1024フレームの矩形窓FFTを使用。44.1/48 kHzの合成PCM16/24で直流・ナイキスト・境界周波数の損失を照合。短い音は帯域をまたぐ。
オフライン例 rank_stereo_intervals は検出区間をサイド成分の積算エネルギー順に整理。保存値を44.1/48 kHzの合成PCM16/24と照合。聴感評価は対象外。
オフライン例 audition_stereo_intervals はWAVを1回読み込み、44.1/48 kHzの合成PCM16/24で一括抽出と個別抽出が一致。出力PCM合計は128 MiBまで。
オフライン例 audition_stereo_interval の前後余白を測定範囲内に制限。44.1/48 kHzの合成PCM16/24で原音とモノラルを照合。再生は対象外。
オフライン例 audition_stereo_interval で保存結果とWAVを照合。44.1/48 kHzの合成PCM16/24で原音バイト列とモノラル平均値を検証。再生は対象外。
オフライン例 refilter_stereo_selection で保存済みの窓別測定値を再利用。44.1/48 kHzの合成PCM16/24で再解析と結果IDまで一致。変更時はホスト側で無効化。実DAW未検証。
オフライン例 measure_stereo_selection でマーカーなしにモノラル低下区間を検出。44.1/48 kHzの合成PCM16/24で無音の隙間と短い末尾を検証。PCM24でテンポ変更をまたぐマーカー経由の結果と一致。実DAW未検証。
オフライン例 measure_stereo_selection でマーカーなしの任意区間を測定。44.1/48 kHzの合成PCM16/24で全帯域のステレオ測定とモノラル残存率を元音声と照合。Source Tick変換は任意。実DAW未検証。
オフライン例 audition_mono_loss で原音と同期したfloat32モノラル試聴用PCMを任意取得。44.1/48 kHzの合成PCM16/24で窓別パワーが保存値と一致。再生・実DAW未検証。
オフライン例 audition_mono_loss で照合済み低下区間の原音を取得。44.1/48 kHzの合成ステレオPCM16/24でバイト一致。WAV全体を照合。再生・実DAW未検証。
オフライン例 mono_loss_evidence で軽量出力から選択区間を照合し、測定窓を取得。44.1/48 kHzの合成PCM16/24で保存値と一致。保存データ全体の検証が必要。実DAW未検証。
オフライン例 refilter_mono_loss で intervals_only により測定根拠への参照を残して区間を出力。44.1/48 kHzの合成PCM16/24で全出力と一致。48 kHz PCM16の2例でJSONを85.3%と38.6%削減。実DAW未検証。
オフライン例 prepare_mono_loss_review と refilter_mono_loss で測定値とSource Tickを再利用。44.1/48 kHzの合成PCM16/24で再解析と一致。変更時はホスト側で無効化。実DAW未検証。
オフライン例 marker_mono_loss_intervals でモノラル合成時のパワー残存率が指定値を下回る試聴窓を連結。44.1/48 kHzの合成PCM16/24で元音声フレームとSource Tickを検証。実DAW未検証。
オフライン例 marker_stereo_metrics と aggregate_marker_stereo の include_mono で左右の平均パワーとモノラル合成後のパワーを比較。44.1/48 kHzの合成ステレオPCM16/24で検証。実DAW未検証。
オフライン例 aggregate_marker_stereo で警告区間と余白込みの試聴区間を1回の再解析で比較。44.1/48 kHzの合成ステレオPCM16/24と照合。実DAW未検証。
オフライン例 aggregate_marker_stereo で試聴区間を余白込みで集計し、隙間と重複を除外。重複は44.1/48 kHzの合成PCM16/24、離れた区間は48 kHzの合成PCM16で検証。実DAW未検証。
オフライン例 marker_stereo_metrics で試聴窓内の全サンプルからL/R・M/SのRMS、直流成分を含む相関、Sideパワー比を測定。無音を含む44.1/48 kHzの合成PCM16/24で検証。実DAW未検証。
オフライン例 marker_scope_points で各窓のピーク時の左右同期点を最大4096点取得。44.1/48 kHzの合成PCM16/24で検証。GUI・実DAW未検証。
オフライン例 recheck_marker_waveforms で保存波形を1回の再解析と照合。44.1/48 kHzの合成PCM16/24で縮小後のJSONを一括検証。GUI・実DAW未検証。
オフライン例 coarsen_marker_waveform でPCMを再読込せず整数倍の窓幅に統合。44.1/48 kHzの合成PCM16/24で極値・位置が直接計算と一致。確認済みの入力に限定。GUI・実DAW未検証。
オフライン例 marker_waveforms で左右の符号付き極値と元音声フレーム位置を最大4096窓まで取得。44.1/48 kHzの合成PCM16/24で検証。GUI・実DAW未検証。
オフライン例 audition_markers で1回の再解析による選択順のPCM取得を検証。重なる2区間を44.1 kHz PCM24と48 kHz PCM16で確認。重複・古いIDと容量超過を拒否。実DAW未検証。
オフライン例 audition_marker で同じWAVのスナップショットから候補IDで試聴用PCMを取得。44.1/48 kHzの合成ステレオPCM16/24でバイト一致を確認。再生・実DAW未検証。
オフライン例 stereo-review-markers/1 でマーカー候補と試聴範囲を分けて生成・再照合。44.1/48 kHzの合成PCM16/24で検証。編集適用なし、実DAW未検証。
オフライン例 stereo-review-ticks/1 で再検証した警告と試聴範囲をSource Tickに対応付け。44.1/48 kHzのPCM16/24でテンポ変更を検証。ワープなし、実DAW未検証。
オフライン例 stereo-wav-review/1 でPCM取得前に保存警告の根拠を再計算。44.1/48 kHzの合成ステレオPCM16/24で検証。実DAW未検証。
オフライン例 audition_pcm で44.1/48 kHzの合成WAVから試聴用ステレオPCMを取得し、12条件で元バイトと一致。変更音源を拒否。再生・実DAW未検証。
オフライン例 group_auditions の試聴余白を解析済み範囲に限定。44.1/48 kHzでシーク境界と未解析末尾を検証。実DAW未検証。
オフライン例 group_auditions で帯域別の根拠を保持して警告区間を統合。44.1/48 kHzで重なりと端点のみの接触を検証。実DAW未検証。
StereoAlertReview で未解析末尾を除く確認区間を取得。44.1/48 kHzの4分割条件で一括入力と一致。合成信号のオフライン試験のみ。
オフライン例 CorrelationAlert に警告開始と解除の個別しきい値を追加。44.1/48 kHzで18条件を比較し、測定不能時の解除も検証。実DAW未検証。
弱いステレオ相関のオフライン試験で誤警告と新規検出を44.1/48 kHzの合成24条件で比較。実DAW未検証。
ステレオ相関の安定性試験で44.1/48 kHzの合成384系列の反転前のばらつきと3回連続の符号確認時間を測定。実DAW未検証。
ステレオ相関の極性反転試験で44.1/48 kHzの合成48条件の符号変化と整定時間を測定。音声上の時間のみ。実DAW未検証。
ステレオ相関のオフライン例がミリ秒指定に対応。丸め後と実測の時間幅を返し、44.1/48 kHzで8条件を検証。実DAW未検証。
オフライン例 stereo_measurement で各帯域のFFT測定点6個と実際の集計時間を取得。44.1/48 kHzで24帯域を照合。実DAW未検証。
ステレオ相関のオフライン例が44100・48000 Hzに対応。合成24帯域で直接DFTと照合。44100 Hzの比較対象は変更前と一致。実DAW未検証。
オフライン例 RollingStereoBlocks は44.1 kHzの合成63条件で固定窓と一致。リセット前も未解析範囲を参照可能。実DAW未検証。
オフライン例 RollingStereo で1・2・3・8窓のパワーと相互成分を集計。44.1 kHzの合成信号で84回の更新を検証。実DAW未検証。
オフライン例 local_stereo で44.1 kHzの合成288窓の帯域別相関とモノラル残存率を比較。片側無音時の相関は未定義。実DAW未検証。
オフライン例 fold_down に無音と微小帯域を区別する任意の下限を追加。44.1 kHzの合成9条件で集計残存率が直接DFTと一致。実DAW未検証。
オフライン例 fold_down は44.1 kHzの合成14条件でモノラル化後の帯域別パワーが理論値と一致。遅延方向は判定不可。実DAW未検証。
オフライン例 StereoBlockTracker のMS指定で44.1 kHzの合成36条件を検証。合計局所パワーは相対誤差1e-12以内で一致。実DAW未検証。
オフライン例 StereoBlockTracker は44.1 kHzのステレオ合成54条件で左右別のモノラル解析と一致。失敗時は両側を再試行可能。実DAW未検証。
オフライン例 BlockTracker は44.1 kHzモノラルの合成24条件で固定窓と一致。リセット時に未解析の末尾を返す。実DAW未検証。
オフライン例 onset-causal-noise/1 で合成信号7680窓を先読みなしで検証。直近3窓平均で20 dBの上昇を中央値4窓、下降を5窓で確認。実時間ホストは未検証。
オフライン例 onset-noise-smoothing/1 は2048フレーム先読みで合成20条件を検証。3窓平均は雑音一定時のばらつきを抑えたが、上昇時は中央値で7.84～8.00 dB過大推定した。

オフライン例 onset-local-noise/1 は合成20条件で局所雑音の絶対誤差中央値が2.52～2.60 dB。差分雑音で複数次数を平均すると4.96～4.99 dB。雑音除去と実録音の試験は未実施。

オフライン例 onset-odd-capped/1 は5120試行を比較。4倍条件で18 dB上限はアクセント時に雑音連動なら誤検出7件を防いだが、雑音一定では弱い倍音の新規検出13件をすべて失った。録音では各上限で一致2件を失った。

オフライン例 onset-odd-normalized/1 は5120試行を比較。雑音も音と同じ比率で変えると正規化で検出数を維持。雑音一定の強弱試験では4倍条件で弱い倍音の新規検出が256件中13件から0件に減った。録音では両方式とも一致2件を失った。

オフライン例 onset-odd-sum/1 は合成信号1024試行を比較。4倍条件で各S/N比の弱い倍音256件中、3窓合計で105件、全窓での確認で9件を検出。合成試験の誤検出はともに0件。合計では録音の一致2件を失った。

オフライン例 onset-odd-repeat/1 は合成信号1024試行を測定。パワー比1.25倍で両側の確認を求めると各S/N比の誤検出は256件中57件から5件に減少したが、実録音の582.18 Hz候補を回復できなかった。

オフライン例 onset-odd-limits/1 は合成信号6912試行を測定。雑音ありの各S/N比でパワー比を4倍から1.25倍に下げると誤検出が256判定中7件から57件に増えた。録音36件では1.25倍で一致1件を回復し3件を失った。

オフライン例 onset-odd-bands/1 は108窓で432帯域を照合。奇数次倍音1種類の再検出で12件を切り替え、バイオリンの一致2件を失った。2種類では切り替えなし。どちらも582.18 Hzを回復できなかった。

オフライン例 onset-wide-context/1 は高い上限のみで推定できた36件の前後72窓を比較。片側以上で4件を切り替え、一致1件を失った。両側では切り替えがなく、582.18 Hzを回復できなかった。

オフライン例 onset-ceiling-groups/1 は1730件中1オクターブ高い4件すべてで一致する低い候補を検出。上限1400 Hzのみで推定できた36件では閾値0.2で1件回復、7件を失った。

オフライン例 onset-period-transfer/1 はフルート544件とチェロ99件で比較。対象内で回復可能な例はなく、前後の誤差を比べた5方式ともフルートの同じ一致1件を失った。上限で推定が異なる対象外の2件は低い候補が一致。

オフライン例 onset-shared-drift/1 は前後12窓で中央の周波数比を保つ共通変位3方式を比較。どれも個別探索と同じ判定で、前後両窓の誤差比較で一致1件を回復し3件を失った。

オフライン例 onset-period-drift/1 は前後12窓すべてで両候補を検出。前後とも低い候補の差が小さい場合に修正1件を維持したが、失った一致は固定周期の2件から3件に増えた。

オフライン例 onset-double-period/1 は両上限で一致した推定596件中545件に2倍周期付近の極小点を検出。倍音条件を加えて同じ区間で1件を修正し4件の一致を失った。自動補正なし。

オフライン例 onset-band-validation/1 は別区間1087件で高音の一致96件を維持。オクターブ違い135件に切り替えで回復できる例はなく、バイオリン2659では両探索が同じ1オクターブ上の値を返した。

オフライン例 onset-octave-bands/1 は104件でスペクトル2184列を測定。21窓の多数決で高音の一致を5件失った。事後に試した前後の窓の照合では同じ区間で一致1件を回復し、失った一致はなかった。

オフライン例 onset-half-period/1 はフルート2件で700 Hzをわずかに超える極小点を確認。残差と倍音で2群の低いオクターブ5件が一致し、判定対象の一致135件は維持。印を付けたほか3件は範囲外。既定値は維持。

オフライン例 onset-signed-offsets/1 はフルートとチェロ345区間中153件で音高を推定。外側の窓が揃う151件では音高変化時に絞ると誤検出2件が消え、範囲外42件中41件を見逃した。自動適用なし。

オフライン例 onset-boundary-validation/1 は同じ4録音の別区間571件を検証した。隣接音の確認条件は注釈から外れた2件をともに見逃し、一致1件を誤検出した。自動適用なし。

オフライン例 onset-period-harmonics/1 はチェロの再推定12件を再測定した。隣接音の注釈とピークで事後的に照合し、範囲外3件中2件に印が付き、一致9件には付かなかった。自動編集なし。

オフライン例 onset-period-context/1 は弦楽器786区間中の推定なし476件で前後の音高を照合した。ピーク照合も通過した12件中9件は注釈の±25セント以内、3件は差が100セントを超えた。

オフライン例 onset-period-limits/1 はバイオリンとチェロの原音786区間で周期検出条件を比較した。推定なしの場合に0.3で再試行すると注釈との一致が133件増え、オクターブ誤りが15件増えた。既定値は維持。

オフライン例 onset-search-transfer/1 はフルート、バイオリン、チェロの6録音で単音注釈458件に対するピーク探索範囲の影響を比較した。ピアノ2録音は該当なし。注釈は音符の基準音高を示す。

オフライン例 onset-octave-boundary/1 は雑音推定を5 kHz以上に固定。合成音294 Hzに4704 Hzからの干渉を加え、ピーク探索を4.5 kHzまで広げると保留72件すべてが±25セント以内になった。既定値は変更なし。

オフライン例 onset-octave-probe/1 は通常の音高推定と別に主ピークと半分の周波数を候補として比較した。短い高音を低く選んだ176件を含め、音高変化時はすべて保留した。

オフライン例 onset-octave-context/1 で確認対象の合成音19窓を再利用した。中央のスペクトルも照合すると、音高一定で38件中27件が25セント以内、音高変化時の114件は全件保留となった。

オフライン例 onset-noise-phase/1 で振幅比と位相差を変えた合成音1152窓を測定した。音高誤差が25セント以内の窓は逐次推定の599窓から833窓に増えた。確認フラグには改善17窓と悪化2窓が含まれる。

オフライン例 onset-noise-joint/1 で近接ピークを同時推定すると、音高誤差が25セント以内の合成音は216窓中16窓から183窓に増えた。2成分の振幅と初期位相は同じ。

オフライン例 onset-noise-multi/1 で高域の倍音を2～3個加えた合成音324窓中285窓が25セント以内だった。近接する2成分では216窓中16窓。対照216窓は前回の単一ピーク解析と一致した。

オフライン例 onset-noise-peaks/1 で雑音パワーの絶対誤差の中央値が9.37 dBから0.16 dBに低下した。解析用コピーで周期を再推定すると合成音324窓中25セント以内の窓は96窓から288窓に増えた。

オフライン例 onset-noise-covariance/1 で雑音の乱数を変えた2組の合成音を測定した。条件付き相関補正で音高誤差が25セント以内の例は648件中477件から585件に増えた。

オフライン例 onset-noise-shapes/1 で合成音324件中237件が25セント以内だった。隣接和の雑音では改善しなかった。外部機器とLLMからの解析依頼は計画段階。

オフライン例 onset-noise-grid/1 の合成音285件で白色雑音の影響を補正すると、音高誤差が25セント以内の例は108件から129件に増えた。−6 dBの45件はすべて初期周期を推定できなかった。

オフライン例 onset-tone-controls/1 の合成音75件で倍の周期を照合すると、音高変化の誤差が25セント以内の例は62件から75件に増えた。別の微弱な基音ではオクターブ誤推定が残った。

オフライン例 onset-string-ranks/1 で154組中130組の窓を比較した。50セント超の7組中3組は同じ録音でピーク順位が逆転し、4組は同じか隣の周波数区画に留まった。

オフライン例 onset-string-boundary/1 で境界を越える142フレームをゼロにすると共通の倍音次数がある39件を維持し、窓を移すと35件になった。全方式で同じ58件の主ピークが揃った。

オフライン例 onset-string-windows/1 では下限60 Hzで短い窓を優先し、不足時に長い窓を使うと、主ピークが揃う32件を維持し、未取得45件中27件を補えた。取得率のみの比較。

オフライン例 onset-string-harmonics/1 で追加77件中45件は主ピークが揃わず、別の12件は共通の倍音次数がなかった。連続と判定した3件中2件は発音注釈に一致したため、除外は行わない。

オフライン例 onset-string-audit/1 で弦楽器のモノラル24区間を集計した。20 ms判定で増えた誤検出61件中44件は、最寄りの発音注釈から50 msを超えて離れた持続音内だった。自動編集は行わない。

オフラインの参照例audio-analysis/2は1回に最大192万フレームを扱う。読み込み境界で音高窓と発音履歴を保ち、別の依頼では初期化する。

リポジトリの参照例audio-analysis/1は音高、オンセット、テンポ、統合ラウドネスを元音声のフレーム、根拠、未解析区間に結び付ける。スコアと明示した配置から分数のSource Tickを求める。承認したガイド、WAVの書き出し、スコア編集を分けて扱う。

portable-dsp.loudness/1は44.1 kHzと48 kHzのモノ・ステレオについて、指定区間、処理済みフレーム、単位、欠測を定めるSDK契約。再生中はピーク、M、Sと最大値を取得でき、統合値とLRAはオフラインで集計する。WAVレポートには選択したPCMのSHA-256が付く。

Pythonのオフライン例では、復号したPCMのハッシュと解析条件を照合して音程の解析窓を再利用できる。キャッシュは容量を制限したメモリ内に保持する。ファイル全体の同一性は判定しない。

PythonのAudio Analysis試作はPCMの一区間でピーク、実効値、主要な音程を測る。WAVの音程解析とオフライン移調は推定処理を共有する。インストール版SDKのAPIとファイル形式に変更はない。

ト音記号の五線1段、初期設定は4/4拍子、1〜64小節、120 BPM、480 PPQに対応します。各声部にMIDI音高0〜127の音を240 tick刻みで最大512音入力できます。作成時と再読込時に和音を有効にすると、同じ声部で開始と終了が一致する異なる高さの2〜8音をまとめます。下声を指定すると独立したリズムを2トラックで重ねられます。毎回、両声部の全音を渡してください。既存の下声を省略するとエラーになり、空の配列を渡すと下声を休符に置き換えます。既存OSTFPの直接編集は対象外です。

ピアノ大譜表に左右各1声を記録します。両手の全ノートと、反対の五線に表示する音のIDを毎回すべて指定します。空のID一覧で標準の配置に戻せます。タイで結ばれた音符はまとめて移り、担当する手、トラック、音高、演奏時刻は変わりません。各手で旋律編集と同じ時間単位の和音を扱えます。再読込できるのはSDKの旋律・大譜表編集で生成したバイト列と一致するスコアです。単体スコアを返します。描画と既存OSTFPの直接編集は対象外です。

旋律とピアノの編集で付点を有効にすると、120 tick刻みで入力できます。小節内の残りの音の長さが付点音価と一致するときにまとめます。付点八分音符は八分音符の境界から、付点・複付点の四分音符と二分音符は拍頭から使います。休符に付点は付きません。再読込時は付点または十六分音符があればこのモードを引き継ぎ、それ以外は240 tick刻みが既定です。無効に戻すと従来のグリッドに合う音はタイで表し、合わない入力は拒否します。

トラックごとに指定した1拍（480 tick）を、八分音符2個分の三連符または十六分音符4個分の五連符に分けます。1音分の長さはそれぞれ160 tickと96 tickです。空きは休符で埋め、和音は同じ位置にまとめます。持続音はタイで結び、再発音させません。連符一覧を省略すると既存の指定を維持します。変更時は全指定を渡し、すべて外す場合は空の一覧を渡します。変更後のグリッドに合わない音、同じトラックの同一拍への重複指定、入れ子、その他の比率は拒否します。

SDKの楽譜編集で生成したスコアに、調号と音名をまとめて指定します。最初の小節を0とし、調号を変更する小節を昇順に並べます。正の数はシャープ、負の数はフラットの個数です。音名を指定したい音だけ英字を渡すと、MIDI音高からオクターブと変化量が決まります。臨時記号は同じ小節・五線・オクターブ・音名の中で声部を越えて有効です。タイの継続音は音名を保ち、臨時記号を繰り返しません。その後のノート編集ではIDと音高が変わらない音の表記を保ちます。両方の一覧を空にすると元の表記規則に戻ります。

旋律とピアノの編集では、小節番号・分子・分母の組を第0小節から昇順に指定します。metersを省くと新規作成時は4/4、再編集時は元の拍子を使います。音符の位置は絶対tickで維持し、音符が収まらない短縮は拒否します。連符は3/4と4/4の四分音符の拍に指定できます。拍子変更後は連桁を自動生成し直してください。

SDKで作成した旋律やピアノのスコアで反復区間をまとめて置き換えます。小節番号は0から数え、終了位置の小節は範囲に含めません。重ならない区間を昇順に指定し、演奏回数は合計2〜8回とします。括弧を使う場合は、1回目に1番括弧まで演奏し、2回目は共通部分から2番括弧に進みます。

反復を再生するには有限の演奏プランを使います。元の音符は楽譜の順に保持されます。連続する小節を一つのVisitにまとめ、跳躍時に持続音を切ります。移動先より前に始まった音は鳴らし直しません。反復の入れ子には未対応です。

全声部が全小節休符の小節を2小節以上まとめます。先頭を0と数え、開始位置と終了小節の次の位置を指定します。範囲は重ねず記譜順に並べ、調号や拍子の変更、反復や跳躍の位置で区切ります。弱起と短縮した最終小節は対象外です。範囲内に音符や休符を手動で配置する前に長休符を解除します。

開発版SDKでは長休符の候補を追加できます。通常の読み込みは保存済みの範囲だけを返します。true を指定すると、全声部が休む完全な小節が2つ以上続く区間を、まとめられる最長の範囲で加えます。保存済みの区切りは維持されます。一覧を確認してから編集を適用してください。読み込みだけではスコアは変わりません。

公開仕様 OSTF 6.0.0 は長休符の表示を保証しません。公開 SDK 1.1.25 は開発仕様 D6-113 を読み、旧拡張を再編集時に移行します。SDK 1.1.26 の開発作業版では旧形式を保ち、移行を明示します。公開仕様向けの書き出しでは、表示の損失を許可した場合だけ各小節の休符に戻します。

~~~text
examples/sdk/notation-melody/compatibility.py
PPQ 480    | 4/4 × 5 (twice) | 3/4 × 3 |
written      0 480 9600 12480
performed    0 480 9600 10080 19200 22080     end 23520
~~~

声部と0から数えた小節番号を選び、小節先頭からの位置と長さをティックで指定します。1行が休符1つです。隣り合う区間を別々の行にすると休符を分割でき、長い休符1つにまとめることもできます。分母が8の拍子では、各休符を拍のまとまりの中に収めます。

手動指定は一括で置き換えます。空のリストで自動配置と全小節休符に戻ります。指定区間に音符や連符を入れる前に該当する指定を外してください。既存のスコアは変換不要です。旧版のSDKでは手動配置した休符を含むスコアを編集できない場合があります。

Coreの音符IDと音符の開始からのティック数を指定します。四分音符を480ティックとし、音符の内側にある十六分音符の刻みか、既存の連符の区切りを選びます。同じ声部の和音は一緒に分割します。拍子に合わせて追加のタイが付くことがあります。

手動の分割位置は一括で置き換えます。空のリストで自動分割に戻ります。継続音の位置をなくす前に、その位置の注意喚起の臨時記号を外してください。既存スコアの変換は不要です。旧版のSDKでは手動分割を含むスコアを編集できない場合があります。

Coreの音符IDでタイの先頭、装飾音IDで個々の装飾音を指定します。臨時記号は括弧なし、丸括弧、角括弧から選べます。異名同音の書き換えや移調に合わせて記号が変わり、再生音は変わりません。

小節線をまたぐタイには、Coreの音符IDと継続先の小節番号を指定します。先頭の小節を0とし、弱起があれば弱起を0と数えます。手前の音符の分割が変わっても指定した小節の先頭に記号が残ります。継続音がなくなる編集の前には指定を外してください。従来の3項目の指定も使えます。

小節内でタイの継続音を指定するときは、小節先頭からのティック数を末尾に加えます。四分音符は480ティックです。省略すると小節先頭を指定します。その位置に指定した音符の継続音が必要です。音符の分割を変えて継続音がなくなる場合は、先に記号の指定を外してください。

注意喚起の指定は一括で置き換えます。空のリストで自動表示に戻ります。対象音を削除する前にその指定を外してください。既存のスコアは変換不要です。

Coreの音符IDを指定すると、タイでつないだ最初の音符の前、または最後の音符の後に装飾音を置けます。主音の前後それぞれで入力順に並び、基準の音符と同じ譜表、声部、小節内位置を使います。

装飾音を一括で置き換え、空のリストですべて外せます。表示音価や斜線にかかわらず拍を消費せず、Coreの再生音符も変わりません。演奏時の時間配分はホストが決めます。

装飾音を含む楽譜では、小節ごとに調号を基準として、譜表とオクターブごとに記譜音の臨時記号を判定します。同じ時刻では、直前の音の後打音、次の音の前打音、次の主音の順に読みます。タイの継続音では臨時記号を付け直しません。旧版の装飾音付きスコアも読み込め、次の編集で新しい表示になります。

SDKで作成した旋律やピアノのスコアでCoreの音符IDを使います。各スラーにIDを付け、最初の音の開始位置から同じ声部の後の音の終了位置までを結びます。スラーは入れ子にしたり、五線をまたいだりできます。タイは別に保持します。スラーごとに自動配置、上側、下側を選べます。

装飾記号は音の開始位置に、フェルマータ、ブレス、カエスーラはタイでつないだ最後の音符の終了位置に付きます。記号とスラーの一覧を一緒に置き換えます。空の一覧を2つ渡すと、この操作で付けた記号とスラーだけを解除できます。強弱記号、ヘアピン、演奏ノートは維持されます。装飾音の鳴らし方や休止の長さはホストが決めます。

SDKで作成した旋律やピアノのスコアで、Coreの音符IDを使って記号とヘアピンの一覧を置き換えます。強弱記号とアーティキュレーションは音符の最初の発音位置に付きます。ヘアピンは同じ声部で指定した後の音符の開始位置まで伸びます。両端に同じIDを指定すると、タイの継続音を含む1音の終わりまで伸びます。

同じ声部の同時刻には強弱記号を1つ指定できます。ヘアピンは端点を共有できますが、同じ声部では重ねられません。音符を削除する前に、その音符に付けた記号を外します。空のリストを2つ渡すと強弱記号、アーティキュレーション、ヘアピンだけを解除できます。ベロシティと発音時間は変わりません。演奏への反映方法はホストが選びます。

SDKで作成した旋律やピアノのスコアで、小節線に戻りの指示を1か所設定します。弱起を含めて小節を0から数えます。戻る指示と復帰後の停止位置には直後の小節番号を、セーニョとコーダには移動先の小節番号を指定します。セーニョを省くと曲頭に戻ります。停止位置を省くと最後まで演奏し、停止位置だけならフィーネ、コーダも指定するとTo Codaになります。

反復は戻る指示の位置までに完了させます。戻った後は反復を行わず、1番括弧を飛ばします。フィーネとTo Codaは戻った後だけ有効です。戻る指示を解除しても反復は残り、反復を解除しても戻る指示は残ります。

SDKで作成した旋律またはピアノのスコアで、終止小節の頭からの長さを指定します。完全な小節より短い240 tickの正の倍数を指定し、0で拍子どおりの長さに戻します。弱起と終止小節は別の小節にします。既定の小節線は終止線です。各クリップとタイムラインの終端を更新し、音符の位置と長さは維持します。

連符は単純拍子の完全な拍に配置します。音符や連符が新しい終端を越える編集は拒否します。以後の編集でも終止小節の長さと小節線は維持されます。既存のスコアに移行作業は不要です。

旋律とピアノのスコアでは、5/8を3＋2、7/8を2＋2＋3にまとめます。5/8・6/8・7/8・9/8・12/8では、分子と合計が一致するように8分音符を2個または3個ずつに分け、その並びを指定できます。指定した並びを拍子記号と連桁の自動生成に使います。

弱起を小節数に含め、先頭を第0小節とします。長さは冒頭の完全な小節より短い240 tickの正の倍数で指定し、拍の末尾に合わせます。次の完全な小節を第1小節と表示します。再編集時に長さを省くと弱起を維持し、0を指定すると解除します。弱起内に連符は指定できません。

3/4と4/4では四分音符、6/8・9/8・12/8では付点四分音符を1拍として、8分音符と16分音符をまとめます。休符と声部の境界で連桁を切り、和音は一つの位置として扱います。分割したい位置の先頭の記譜イベントIDを重複なく指定します。空のリストで自動生成に戻せます。Coreの演奏ノートは変わりません。

パート全体に、記譜音から実音への音程を指定します。以前の設定は置き換わります。音名の移動数と半音数にオクターブ分は含めません。既存の調号とタイの継続音も更新します。調号がない場合は補いません。Coreの演奏ノートは変わりません。その後の音名編集では記譜上の音名と調号を指定します。すべて0にすると実音表記に戻ります。音名指定ではダブルシャープとダブルフラットも使えます。調号がシャープまたはフラット7個を超える場合や三重以上の変化記号が必要な場合は拒否します。

単体C ABIプレビューのostf_hpss_v1はモノラルかステレオのPCMをオフラインで2成分に分けます。Windows x64のC試験で440 Hzと8個のインパルスを重ね、再合成の最大誤差は2.98e-8でした。実楽曲の品質、ストリーミング、他環境は未検証です。

Pythonのオフライン例では、16〜48 kHzのモノラルPCM16を±600セントまで移調できます。基本周波数が80〜1000 Hzで安定した50ミリ秒から1秒の区間を指定します。推定が不確かな窓や中央値から15セントを超える変動がある場合は処理を中止します。フレーム数と区間外のPCMは変わりません。付加チャンクの複製、フォルマントの保持、Audio Modelの編集計画の実行には未対応です。 [WAV](../sdk/portable-dsp/README.md#shift-a-steady-note-in-a-wav)

Pythonのオフライン解析例では、PCM WAVの指定チャンネルに区間を設けて音程の推移を推定します。推定できなかった区間を残し、隣接区間を元のフレーム範囲付きのMIDIノート候補にまとめます。TypeScript、JavaScript、C ABIでの同等機能は未実装です。 [WAVのピッチ推移を調べる例](../sdk/portable-dsp/README.md#estimate-a-pitch-contour-from-a-pcm-wav)

Pythonの位置合わせ例は、テンポマップとWAVの開始位置からノート候補の正確なSource Tickを求めます。グリッドへの丸めを指定すると、時刻の誤差と長さがゼロになる候補を示します。CLIは公開済みのPython 1.0.0のwheelで検証しました。 [WAVノート候補の位置合わせの例](../sdk/portable-dsp/README.md#align-wav-note-candidates-to-the-score)

Pythonの実行例では、確認済みのWAVノート候補を有効で空のメロディークリップに保存します。スコアと解析を照合し、ノート配列の外側のバイトを保持します。衝突や長さがゼロになる候補は拒否します。公開済みのPython 1.0.0のwheelで検証しました。 [WAVからCoreの保存候補を作る例](../sdk/portable-dsp/README.md#stage-wav-note-candidates-in-an-empty-clip)

JavaScriptとPythonの参照例は、WAVのノート候補をCoreに位置合わせした確認結果を相互に読み込み、同じCoreバイトを出力します。公開済みSDK 1.0.0を使い、Windowsで小数テンポ、確認結果の有効性、丸めで長さがゼロになる候補の拒否を検証しました。 [JavaScriptのWAVからCoreへの実行例](../sdk/portable-dsp/README.md#stage-wav-note-candidates-in-javascript)

CoreのSource Tick APIは、開始Tickとサンプルレートを指定すると、昇順の音声フレーム位置をSource Tickの既約分数に変換します。TypeScript、JavaScript、Pythonはスコアのテンポマップを使います。WAVのノート候補の実行例もこの公開APIを利用します。 [音声フレームをSource Tickに変換する例](../sdk/portable-dsp/README.md#align-wav-note-candidates-to-the-score)

Coreのノート配置APIは、確認済みのCore 6.0スコアにある、有効で空のメロディークリップへ、開始時刻が昇順で重ならない最大64音を追加します。トラックとクリップのID、原本のSHA-256、整数Source Tickの境界とノートIDを呼び出し側が指定します。対象のノート配列の外側は原本のバイトを保持し、同じトラック上の既存ノートとの重なりを拒否します。 [WAVからCoreへの実行例](../sdk/portable-dsp/README.md#stage-wav-note-candidates-in-an-empty-clip)

製品非依存の導入試験で、能力照会の所見、オフラインDSPの出力バイト、独立したToolsホストの境界を照合します。 [SDKの導入と受入試験](SDK_ADOPTION.md)

参照受入試験で各試験の結果、実行環境、成果物のダイジェストを保存します。ネイティブの能力確認には対応するローカルバイナリーが必要です。 [参照受入試験の検証表](SDK_ADOPTION.md#run-and-share-the-reference-acceptance-matrix)

Windows用のCLAPゲインの例では、保存済み状態の再生時に校正済みのコールバック資源計測を追加できます。ゲインの出力PCMは個別に検証し、ブロッキング待機と実機での処理は未検証です。 [復元したゲインの再生](SDK_ADOPTION.md#verify-the-restored-gain-during-playback)

Tools起動チェッカーは、ホストの操作ログをCoreとOSTFPのプレビュー、保存、再読込、Undoの成果物と照合できます。 [独立ホストの操作ログ監査](SDK_ADOPTION.md#match-an-independent-host-transaction-log)

ドラフトのOSTFP編集受入試験は、参照ストレージ、ローカルのフレーム化通信Tool、PythonとJavaScriptのSDKを使って両方の保存経路を検証します。保存したスコアと素材のバイト列を照合し、古いProfileや改訂を拒否します。 [OSTFP編集の参照試験](SDK_ADOPTION.md#hand-off-a-draft-tool-reference-in-ostfp)

配布ワークフローはLinux、macOS、Windowsで移植可能な試験結果を記録して比較する構成です。 [OS間の比較](SDK_ADOPTION.md#compare-portable-captures-across-operating-systems)

任意のWindows音声出力試験は、イベント駆動の共有モードで、準備済みのゲイン、フィルター、ディレイのサンプルを期待値と照合し、無音送信時の観測値を記録します。 [Windows音声出力の観測](SDK_ADOPTION.md#observe-a-windows-audio-endpoint)

任意のWindows音声出力試験では、独立したモノ検出信号、ステレオを連動させた減衰、検出サンプルの保持も無音送信前に照合します。

独立CLAP検証の証拠をサイドチェイン再現で使ったモジュールに結び付け、参照OSTFPとPCMの証拠と一緒に保存できます。 [独立したCLAP検証](SDK_ADOPTION.md#retain-independent-clap-validation-with-sidechain-replay)

サイドチェインの配布検証例は、検証済みの主入力・検出入力WAVを書き出し、別のホストが書き出したステレオWAVをサンプル単位で照合できます。 [DAWのWAV書き出し照合](SDK_ADOPTION.md#check-sidechain-wav-exports-from-another-host)

別のOSTFPサンプルでは3形式が1つの検出素材を共有します。ゲインを編集したとき、対象外の経路と保存済みのデバイス状態が保持されることを検証します。レポートでは、新しく取得したネイティブの出力と参照計算の結果を分けて記録します。 [3形式のサイドチェイン受入試験](SDK_ADOPTION.md#share-one-detector-between-clap-vst3-and-au)

必須プリセットの受入素材には、異なる二つのWindows x64ホストのマスター収録と、第二ホストの独立したオフライン書き出しを収めています。コールバックのリプレイでは、復旧、取り消し、別プロセスでの再オープン、実際の有効化イベント、意図的な遅延適用を復旧済み音声に照合します。第二ホストがOSTFPの直接読み込みを拒否した結果も収録しています。ネイティブの直接インポート、物理出力、コールバックの資源使用は引き続き検証対象です。 [復旧したプリセットの再生受入](SDK_ADOPTION.md#check-recovered-preset-playback-at-the-host-master)

音源引き継ぎ例は、束縛済みのネイティブ状態と任意の外部プリセットをダイジェストで照合し、音源の利用不可と状態の読み込み拒否を個別に報告します。 [音源引き継ぎの受入試験](SDK_ADOPTION.md#transfer-instrument-state-between-hosts)

参照受信側はBankとProgramの指定をダイジェストで固定されたローカル状態へ割り当て、割り当ての欠落や曖昧さを試聴前に報告します。 [MIDI音色割り当ての受入試験](SDK_ADOPTION.md#resolve-a-midi-patch-in-the-receiving-host)

Instrument Preset Map草案ではSDK 1.0を使い、Pythonで事前検査、JavaScriptで結果の照合を行います。固定VisitのProgram Changeと受け側の2種類の束縛を再現できます。Windows x64のCLAPとFluidSynthの参照試験では、改めて検査してから保存状態を適用するか、認可済み音源のプリセットを選択します。実DAWとの連携は別の能力です。 [音色の割り当て草案](SDK_ADOPTION.md#instrument-preset-map-draft-v1)

ネイティブの受入例では、既存のABI 1プロセッサーを使い、2種類のレートでシーク時の状態再現とリセット、遅延を揃えたバイパス、末尾の残響を検証します。 [シークの受入試験](SDK_ADOPTION.md#seek-latency-matched-bypass-and-tail)

TypeScriptとPythonの開発版に、OSTFPを開く前のバージョン1の事前判定を追加しました。原本バイトを取得できたかと版に応じた検証の成否を分け、保存済み音声の試聴、オフラインレンダー、ホストでのリアルタイム実行に必要な追加検証を示します。 [OSTFPを開く前の事前判定](SDK_ADOPTION.md#ostfp-opening-preflight)

両言語のエディション検査・検証・事前確認では、ホストが許可した外部素材を任意で渡せる。必須素材は宣言済みSHA-256で照合する。SDKは元のバイト列とZIP内の束縛を維持する。ホストでのアクセス、素材の使用、レンダーは個別に検証する。 [外部素材の入力](SDK_ADOPTION.md#open-a-project-with-authorized-external-bytes)

ホストはOSTFP確認時に記録したSHA-256を、JavaScriptではexpectedArchiveSha256、Pythonではexpected_archive_sha256で渡せます。SDKはZIPを解析したり提供素材を調べたりする前に、取り込んだ原本のハッシュを照合します。差し替えがあれば実際の原本識別情報を保持し、/originalIdentity/sha256にSDK.STALE_ARTIFACTを返します。ホストが新しい原本を確認するまで、開封は拒否されます。

JavaScriptとPythonの参照ホストは、許可されたローカルファイルを受け取った後に、同じアーカイブを再判定できます。両方とも指定された原本を照合し、操作ごとの最新の判定を返します。 [素材の復旧と再判定](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

<a id="2026-12-18-independent-distributions"></a>
## 2026-12-18 独立配布

[公開チェックリスト](../../../releases/APPROVAL.txt) · FEATURES.tsv · Keys 0.24.0 · Windows x64 MSVC · 48000 samples · energy 113.58265251 · 2/2 ZIP.

<a id="sdk-1-0-stability-scope"></a>

<a id="sdk-10-proposed-stable-operations"></a>
## SDK 1.0の安定化候補

各行は、安定化候補として検証した入力と動作を示します。リンクから対応する公開APIのリファレンスを開けます。TypeScriptの入口はJavaScriptでも使えます。

| 操作ID | 対象の入力と動作 | タイトル / JavaScript | Python |
| --- | --- | --- | --- |
| `project-byte-preservation` | Core 5.4.0・6.0.0またはOSTFP 1.4・2.0を指定した上限内で開き、原本バイトを保持します。単体スコアは対応する版のManifestとともにパッケージ化できます。 | [openProject](../sdk/reference/typescript/archive.md#openproject) · [packageScore](../sdk/reference/typescript/archive.md#packagescore) | [open_project](../sdk/reference/python/archive.md#open_project) · [package_score](../sdk/reference/python/archive.md#package_score) |
| `bounded-lite-conversion` | Lite 1.0.0を展開し、対応範囲のCoreやOSTFPをLiteへ変換します。結果APIは完全変換、一部変換、拒否と、該当する情報損失を返します。 | [convertLiteToCore](../sdk/reference/typescript/migrate.md#convertlitetocore) · [convertCoreToLiteResult](../sdk/reference/typescript/migrate.md#convertcoretoliteresult) · [convertOstfpToLiteResult](../sdk/reference/typescript/migrate.md#convertostfptoliteresult) | [convert_lite_to_core](../sdk/reference/python/migrate.md#convert_lite_to_core) · [convert_core_to_lite_result](../sdk/reference/python/migrate.md#convert_core_to_lite_result) · [convert_ostfp_to_lite_result](../sdk/reference/python/migrate.md#convert_ostfp_to_lite_result) |
| `core-resource-migration` | 呼び出し側が参照素材の全バイトを渡して、単体Core 5.4.0を6.0.0へ移行します。保存済みURIを保持します。 | [migrateCoreWithSuppliedResources](../sdk/reference/typescript/migrate.md#migratecorewithsuppliedresources) | [migrate_core_with_supplied_resources](../sdk/reference/python/migrate.md#migrate_core_with_supplied_resources) |
| `musicxml-opening-tempo` | 非圧縮MusicXML 4.0の冒頭テンポを、既存の単体Core 6.0.0に取り込む前に確認し、変更候補を作ります。 | [previewMusicXmlInitialTempo](../sdk/reference/typescript/migrate.md#previewmusicxmlinitialtempo) · [stageMusicXmlInitialTempo](../sdk/reference/typescript/migrate.md#stagemusicxmlinitialtempo) | [preview_musicxml_initial_tempo](../sdk/reference/python/migrate.md#preview_musicxml_initial_tempo) · [stage_musicxml_initial_tempo](../sdk/reference/python/migrate.md#stage_musicxml_initial_tempo) |
| `musicxml-repeat` | 対応する有限反復を、明示した小節対応を使ってCore 6.0.0またはOSTFP 2.0へ取り込む前に確認し、変更候補を作ります。 | [previewMusicXmlRepeat](../sdk/reference/typescript/migrate.md#previewmusicxmlrepeat) · [stageMusicXmlRepeat](../sdk/reference/typescript/migrate.md#stagemusicxmlrepeat) · [previewMusicXmlOstfpRepeat](../sdk/reference/typescript/migrate.md#previewmusicxmlostfprepeat) · [stageMusicXmlOstfpRepeat](../sdk/reference/typescript/migrate.md#stagemusicxmlostfprepeat) | [preview_musicxml_repeat](../sdk/reference/python/migrate.md#preview_musicxml_repeat) · [stage_musicxml_repeat](../sdk/reference/python/migrate.md#stage_musicxml_repeat) · [preview_musicxml_ostfp_repeat](../sdk/reference/python/migrate.md#preview_musicxml_ostfp_repeat) · [stage_musicxml_ostfp_repeat](../sdk/reference/python/migrate.md#stage_musicxml_ostfp_repeat) |
| `ostfp-diagnostics` | 呼び出し側が指定した上限内で、対応するOSTFPの構造と参照を検査します。定義済みの診断コードと位置を返します。 | [validateOstfp](../sdk/reference/typescript/archive.md#validateostfp) · [validateEditionOstfp](../sdk/reference/typescript/archive.md#validateeditionostfp) | [validate_ostfp](../sdk/reference/python/archive.md#validate_ostfp) · [validate_edition_ostfp](../sdk/reference/python/archive.md#validate_edition_ostfp) |
| `serial-dsp-hard-clip` | 明示したPCM入力に対して、ハードクリップを含む対応範囲の独立した直列DSPグラフをレンダーします。 | [renderPortableDspSerial](../sdk/reference/typescript/audio.md#renderportabledspserial) | [render_portable_dsp_serial](../sdk/reference/python/audio.md#render_portable_dsp_serial) |
| `wave-pcm-comparison` | 明示したしきい値を使い、対応するPCM16・PCM24のRIFF/WAVE録音の比較結果を再計算します。 | [recomputeImplementationObservationPcm](../sdk/reference/typescript/evidence.md#recomputeimplementationobservationpcm) | [recompute_implementation_observation_pcm](../sdk/reference/python/evidence.md#recompute_implementation_observation_pcm) |
| `offline-phrase` | 内蔵のオフライン生成で１小節のフレーズ候補を作り、検証済みのメロディー・ベース・ドラム候補を明示的な呼び出しで採用します。 | [generatePhrase](../sdk/reference/typescript/generation.md#generatephrase) · [materializePhraseCandidate](../sdk/reference/typescript/generation.md#materializephrasecandidate) | [generate_phrase](../sdk/reference/python/generation.md#generate_phrase) · [materialize_phrase_candidate](../sdk/reference/python/generation.md#materialize_phrase_candidate) |

直列DSPの事前診断はPythonとJavaScriptの開発プレビューです。ホストがPCMを読み込む前に、チャンネル数とフレーム上限からオフライン実行の予定を検査します。

開発版では、これらの操作でMusicXML 4.0 Partwiseの任意の標準 `PUBLIC` 宣言を受け付けます。確認と入力ハッシュの計算には、宣言を含むXMLのバイト列を使います。 [MusicXMLの例と入力上限](../examples/sdk/musicxml-playback/README.md).

DAWprojectの参照エクスポーターは公開済みPython SDKを使い、レビュー済みの有限Visitから拍単位のMIDIクリップを引き継ぎます。入力は固定の演奏順を持つスコアのみのOSTFPです。採用試験のオプションで、独立した2つのホストのノートとプロジェクトの時間設定を再照合できます。 [DAWprojectへの引き継ぎ例](../examples/sdk/musicxml-playback/README.md#notation-dawproject-handoff)

公開SDK 0.15.0はWindows・Ubuntu・macOSで、Node.js 22.0.0とPython 3.11.0を使った９操作の検証に合格しました。1.0の候補版では、候補コミットから作った配布物を隔離導入し、同じ操作とランタイムを公開版と照合します。SQLiteストレージには個別の実行条件があります。ネイティブの形式読取、草案段階のToolsとプラグイン連携はプレビューです。Portable DSP C ABIの対応範囲は、環境とライブラリのビルドごとに照合します。 [機械可読の対応範囲](../../../../sdk/SCOPE.json) · [公開時の検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v0.15.0/SDK-0.15.0-verification.json) · [互換性の確認手順](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

TypeScriptとJavaScriptのOSTFP反復API 2件を安定化候補に加えました。候補パッケージで宣言を照合します。最小ランタイムの共通例では、静的ルーティングとネイティブPCM録音の区間を確認し、候補ZIPをPythonと比較します。 [OSTFPサンプル](../examples/sdk/musicxml-playback/README.md#repeat-order-ostfp-stage)

<a id="global-mix-control-development-plan"></a>
## Global Mix Controlの開発計画

既存のParameter Catalogは許可済みの一つのインスタンスを記述する。Project Syncはプロジェクト改訂を、Production Sessionは保存済みのルーティングを扱う。Phase 1では単一改訂のライブスナップショットをホストから受け取る。Python参考実装が許可されたトラック、プラグイン、接続を抽出し、既存カタログを検証する。実ホストは制御処理上でトラック、ルーティング、チェーン順を一度に取得し、同じ認可でカタログを供給する。次にライブ参考アダプターと任意の読み取りRPCを接続し、TypeScript、ネイティブホスト、MCPで照合する。スナップショットのスキーマと能力名は草案段階。

Python参考ホストはローカルのパラメーターパイプで読み取り専用の一覧を提供する。レイアウトと権限内の現在のカタログを、パラメーター編集と同じ直列化された制御経路で取得する。別プロセスの試験ではメモリー内のエフェクトを使う。実DAWからのレイアウト取得と他の接続方式はPhase 1の残作業。

Phase 2ではホストのトラック種別と演奏上の役割で絞り込み、対象インスタンスとカタログ改訂を明示して一括提案を作る。変更前後の値、理由、根拠、対象別診断を含める。プレビューは読み取り専用とする。Apply時にホストが再検証し、全体成功、拒否、部分成功を区別して、復元できなかった対象を報告する。確定した一括操作はホストのUndo一件とする。共通の意味IDを使う場合は型・単位・変換の互換性を確認する。ホストが宣言した役割を優先し、推定は情報源と信頼度を添えて別に保持する。

WindowsのPhase 2参考実装では、OSTFP保存の有無にかかわらず、VST3とCLAPの一括Apply・UndoをJSONパイプとMCPから検証しました。プロセス内の試験では、失われた保存応答をSQLiteから回収しました。接続の試験では、先に保存したアーカイブを維持し、競合で後続の一括操作が両機器を元に戻し、その要求の確定結果が発行されないことを確認しました。ホストは次の保存済み改訂を読み直し、各参照先へProject Syncで同じ改訂を配信できます。

Phase 3ではチェーンの挿入・削除・並べ替え・バイパス・プリセット・状態復元を、パラメーター書き込みから独立した能力として交渉する。対応するホストアダプターでPortable DSPを処理候補にできる。Phase 4ではScore、MIDI、音声、ルーティングから役割の根拠やミックス案を作る。Studioと独立DAWが列挙、ルーティング、処理、承認、再生、Undoを担当する。SDKは交換と検証の共通契約を担う。フィクスチャ内のVST3・CLAP・AUの識別子は、実ホストの機能を示さない。AAXはアダプターの対象外とする。

Phase 3の参考ホストでは、特定の改訂でトラック上の参照可能なエフェクトを照会できます。パイプとMCPは同じ応答スキーマを使い、エフェクトのIDとバイパス状態を順番に返します。チェーン編集が未実装の間、supportedOperationsは空です。

並べ替えプレビューは、指定改訂の参照可能なチェーン全体と変更前後の順序を照合します。権限が不足する場合、順序が古い場合、構成が変わった場合は拒否します。任意で有効にするレイアウトアダプターでApply、読み戻し、復元、Undoを検証しました。ホストがアダプターと権限を提供すると、パイプとMCPで編集操作を利用できます。参考実装はメモリ内のレイアウトで接続単位の確定結果を検証します。チェーンの保存と音声処理は別工程です。

保存用の参考アダプターは、対応付けられた1つのProductionチャンネル内でエフェクトを並べ替え、保存済みの順序を読み直し、Undoで元のアーカイブを正確に復元します。Windowsの試験はVST3とCLAPのネイティブ状態を使い、SQLiteへの保存を確認します。新しい順序での音声処理は今後検証します。

新しいMCPホストは、ライブプロジェクトの公開前に、保存済みのProductionの順序と対応付けられたネイティブ状態を復元できます。セッションの権限、確定結果、Undoは新しい接続に属します。Windowsの試験では再読込後の順序と、新たなApply・Undoを確認しました。

挿入のプレビューでは、トラックの権限で絞り込んだホストのカタログを使います。形式とプラグインIDをカタログ改訂で照合し、チェーン全体の順序をプロジェクト改訂で確認します。パイプとMCPは稼働中の参考アダプターで承認付き挿入とUndoに対応し、確定結果は接続ごとに保持します。Windowsの参考試験では1本のOSTFPチャンネルにCLAPとVST3を保存します。新しいMCPホストはローカルで許可した識別子を使って順序とゲインを復元します。元のセッションのUndoでパッケージを完全に復元します。汎用的なプラグインの復元と独立DAWの検証は今後の範囲です。

Windowsの保存済み挿入の再現試験では、別のMCPクライアントから挿入とUndoそれぞれの保存直前・直後にキャンセルします。保存前はプロジェクトとパッケージの改訂が維持され、保存後は元の接続から確定結果を回収できます。SQLiteのDELETEとWALで実行します。

Windowsの参考試験では、公開されたチェーン順に4個のFloat32サンプルを処理します。VST3の出力は、挿入したCLAPの左右のチャンネルに入ります。挿入前、保存後、新しいMCPホストでの再読込後、Undo後のサンプルを比較します。検証範囲はモノ入力とステレオ出力のゲインチェーン1本です。

Pythonの参考ホストとパイプ・MCPアダプターは、1本のProductionチャンネルの現在の改訂に対してネイティブエフェクトの削除をプレビューできます。オートメーションとサイドチェーンの参照を報告します。削除を適用すると、参照のないスロットが外れ、稼働中の一覧とProject Syncが更新されます。操作元の接続でUndoすると同じインスタンスと元のパッケージが戻ります。パイプとMCPでは同じ要求ID・提案またはUndoの改訂に元の確定結果を返します。独立DAWでの検証は今後の範囲です。

試聴クライアントはWAVの保存や別の測定ツールを実行せずにMCPから測定値を取得できる。ローパスと保存済みゲインはどちらもフレーム区間を指定できる。

保存済みゲインレーンの試聴は、カットオフ計画と同じ方法でMCPプレビューとWAV書き出しを照合する。試聴クライアントは保存済みゲイン計画とピーク・RMSの測定値を返す。

生成フレーズの試聴クライアントはローパスのプレビュー対応を確認し、試聴WAV、フレームに変換したカットオフ計画、実際のフレーム範囲を照合して書き出す。

SDKの配布ジョブはローパスの入力WAV、カットオフ計画、照合レポートを再現用に保存する。独立ビルドのLinuxライブラリで3環境のPCMを再処理し、出力と測定値を照合する。

ローパス区間の照合例はWAVからプレビューの測定値を再計算し、選択範囲のPCMを別の全体レンダーと比較する。全体レンダーには別ビルドのC ABIライブラリを指定できる。

ローパスとゲインのプレビューは、24ビットの有効データを持つ32ビット容器を結果に明記する。Windowsで両入力形式の測定値と3バイトPCM24の出力を照合し、範囲より後にある不正なパディングを拒否した。

ローパス計画の書き出し時に、プレビューのWAV、正規化したカットオフ計画、実際のフレーム範囲を照合できる。WindowsでCLIとローカルMCPの出力の一致と、照合付き書き出しの途中でWAVを変更したときの出力の破棄を確認した。

ローパスのカットオフ計画はWAVを書き出さずに、指定した入力フレーム範囲や区間のピーク・RMSをチャンネル別に測れる。WindowsでCLIとローカルMCPの結果が入力・出力のPCM16と一致した。

WAVのローパス計画は入力フレーム範囲を指定して書き出せる。フィルター状態とカットオフ変更は元の時間軸に従う。Windowsでは全体をレンダーして切り出したPCMと一致した。

ゲイン抜粋の検証ではマニフェストのハッシュ、PCMの切り出し、測定値を確認し、保存した計画を独立して再処理できる。配布比較はLinux・macOS・Windowsの記録を独立ビルドのLinuxライブラリで検証する。

配布試験は、保存済みOSTFPのゲイン抜粋を独立して再現できるように、出力した計画、WAV、測定プレビュー、レンダー結果、各ファイルのSHA-256をアーカイブに残す。

ゲインプレビューで、書き出しに使うWAV、ゲイン計画、フレーム範囲を照合できる。レンダーは識別情報を照合し、確定前にファイルをもう一度確認する。Windowsで入力の差し替えの拒否と一時出力の破棄を確認した。

保存済みOSTFPのゲインオートメーションを268フレームの計画に出力し、独立したWAV MCPアダプターに渡す。Windowsでテンポ変更をまたぐ抜粋と3区間のピーク・RMSを、全体のPCM24レンダーに照合した。

ゲインプランのWAVレンダーは、前のフレームから続くゲイン状態を保って入力上の範囲を書き出せる。クリップ判定は書き出すフレームに適用する。WindowsではPCM24区間が全体レンダーと一致し、選択範囲より後に破損のある入力を拒否した。

ゲインプレビューでは入力WAV上のフレーム範囲を指定でき、範囲の手前から続くランプの状態を反映する。Windowsでランプ途中からのPCM24プレビューが出力WAVと一致し、範囲外の指定は拒否された。

曲線のチェックサムを必須にしたサイドチェイン横断比較が、GitHub Actionsの実行48075718493でLinux・macOS・Windowsすべてに対して通過した。取得した記録を独立ビルドのWindows C ABIで再処理し、87件すべてがホスト側の比較結果と一致した。 [GitHub Actionsの比較結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48075718493/job/147527494471)

ゲインプランの書き出しでは、PCM量子化時に範囲外となるサンプルを拒否できる。オプションを指定するとWAV確定前に中止する。WindowsでPCM16・PCM24の途中クリップと、範囲内のフルスケールサンプルの正常な書き出しを確認した。

ゲインプレビューは、丸めた出力が符号付きPCMの範囲外にあり、上下限へ収められたサンプルを数えられる。ファイル全体と指定区間の件数をチャンネル別に返す。WindowsでPCM16・PCM24のフルスケールと実際のクリップを確認した。

ゲインプランのプレビューはファイル全体の値とともに、最大256件の連続するフレーム区間の値を返せる。WindowsでPCM16・PCM24の区間を測定し、最後の短い区間も実際に書き出したサンプルと照合した。

ゲインプランのプレビューは、ファイルを作らずネイティブ処理を実行する。各チャンネルのピークとRMSにはWAV書き出しのPCM丸めとクリッピングが反映される。WindowsでPCM16とPCM24の出力サンプルと一致することを確認した。

ゲインプランの事前検査は、PCMを読み、入力のフレーム数にイベントが収まるかを確認し、最後のイベントの終了境界を返す。WindowsのCLIとMCPで結果が一致し、末尾を越えるランプを拒否した。

単体WAVのMCPアダプターは、ゲインスムーザーが利用できる場合にフレーム単位のゲイン変更とランプを提供する。WindowsでCLIとMCPの出力が一致し、フレーム数やスケジュールが不正な場合は拒否された。

配布試験では、ビット深度、検出信号の切り替え、検出ゲインの内訳を含め、すべての曲線付き測定レポートに曲線のチェックサムを必須とする。既定の比較はチェックサムを持たない旧レポートにも対応する。

新しい曲線付きサイドチェイン測定では、順序を保持した曲線計画のSHA-256を記録する。曲線だけを変更すると検証で拒否する。旧レポートも保存したWAVを使って照合・再レンダーできる。

新しいサイドチェーンCIの計測には、実際に使用したライブラリとWAV検査ツールが含まれる。複数OSの比較で各バイナリを計測元の記録と照合し、別途ビルドしたローカルC ABIライブラリでWAVを再レンダーする。

サイドチェイン測定クライアントは、固定設定と曲線付きの両方で元のWAVの識別情報をレンダーへ渡す。WindowsのMCP試験では、レンダー前に検出WAVを差し替えると出力が確定されなかった。

固定サイドチェインの事前検査は、両方のPCMとサンプルレート・フレーム数の一致を検査し、レンダーせずに入力WAVの識別情報を返す。WindowsでCLIとMCPの結果が一致し、返された識別情報をレンダーに渡せることを確認した。

固定設定と曲線付きのサイドチェインレンダーで、記録済み入力WAVの識別情報を照合できる。固定設定はプログラムと検出の情報を受け取り、曲線付きでは曲線のチェックサムも必要。WindowsでCLIとMCPが一致し、LinuxとWindowsで採取した58件を再現した。

サイドチェイン曲線の再レンダーでは、記録済みのプログラムWAVと検出WAVの識別情報をレンダーに渡し、保存済みレポートから曲線の識別情報を計算する。照合後に入力が変わった場合は拒否する。LinuxとWindowsの採取記録を独立ビルドで再レンダーした結果、Windowsで58件すべてが一致した。

Windowsのネイティブ参照試験では、同じVST3製品の2インスタンスを保存済みProductionの同一チャンネルに置きます。OSTFP 8個の実行時検証とオフライン照合が通過しました。試験記録上で再読込後も一貫して紐付けを入れ替えているケースを、オフラインで拒否しました。

同一製品のAUv3を2台使うネイティブジョブでも、デバイスごとの状態を検証するために8個のOSTFPを書き出します。ローカル試験では、同じチャンネルに置いた2台の製品IDが同じ場合でも、インスタンスとデバイスの紐付けの入れ替えを検出しました。

macOSのAUv3／CLAP混在ジョブは8個のOSTFPを書き出し、実行時とLinuxのオフライン検証でデバイス別のネイティブ状態を照合する設定です。実行結果はCIに記録されます。

ネイティブチェックポイント検査は、2台の保存済みデバイスのうち各Applyの対象だけが状態のバイト列を変えることを検証できます。WindowsのVST3・CLAPでは、中間のOSTFPを2個書き出したSQLite試験とオフライン照合が通過しました。

外部チェックポイント検査では、内部保存形式の詳細に依存せず、書き出した6個のOSTFPを保持し、バイト列とデバイスの紐付けをオフラインで検証できます。WindowsのVST3・CLAPのSQLite試験が通過し、書き出しの欠落と別段階で保存した有効なOSTFPへの差し替えを検出しました。

保存アーカイブとデバイスの紐付けの両方を必須にすると、外部チェッカーは直接保存されたOSTFPを独立して開きます。保存済みProductionのチャンネルで両デバイスを解決し、製品IDと紐付いたプラグイン状態を検証します。WindowsのVST3・CLAPで直接保存の再現試験が通過しました。

外部チェックポイント検査は実行中のホストと試験記録の両方でカタログ応答を検証します。実行中に不正な応答を受け取ると、次の要求を送る前に試験を停止します。WindowsのVST3・CLAPで実行試験とオフライン照合が通過しました。

ネイティブチェックポイント検査は、同じ未変更のOSTFPで提案を再試行する前に、2台の保存済みゲインのカタログと新しいプロジェクトIDを照合します。WindowsのVST3・CLAPの実行試験とオフライン照合が通過しました。

チェックポイント検査は再読込後とUndo後の再読込で、確定結果の照会や次の編集を送る前に、2台の保存済みゲインのカタログを確認します。WindowsのVST3・CLAP参照でOSTFPの実行試験と試験記録のオフライン照合が通過しました。

OSTF Toolsのチェックポイント検査は、新しいホストプロセスで最初の編集を送る前に2台の開始時のパラメーターカタログを照合します。WindowsのVST3・CLAP参照ホストでOSTFP保存とオフライン照合を確認しました。独立DAWでの実行は未検証です。

Windowsの単体試験では、CLIでトリムしたPCM24 WAVをMCPのDC補正、ゲイン、計測に順に渡します。独立クライアントは公開された入出力スキーマを検証し、返されたファイル名を引き継ぎ、処理後のピーク・RMS・オフセットを別途作成したサンプルと照合します。 [単体WAVツール](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)

PythonとJavaScriptの即時編集参照ホストは共通の出力スキーマを使います。Windowsでは、独立したPythonクライアントが編集可能なデバイスと読み取り専用デバイスについて、Nodeホストの宣言と実際の応答を照合しました。macOS CIでは、保存に対応する実AUv3のMCPクライアントを5種類の即時編集応答スキーマで検証しました。 [カタログと編集の応答](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md)

参照パイプとMCPはインスタンス一覧の応答スキーマを公開します。一覧には参照できるインスタンスのID、ネイティブ形式、プラグインIDが入ります。空の一覧も正常な応答です。外部チェッカーは、このスキーマを公開しない旧ホストにも対応します。

参照試験のクライアントは、編集を要求する前に各カタログのインスタンスID、ネイティブ形式、プラグインIDが一覧と一致することを確認します。2台を使う試験では、開始時の両カタログのプロジェクトと改訂番号も照合します。

参照パイプと任意のMCPアダプターは、許可範囲のパラメーターカタログ、即時Preview、Apply、確定結果の照会、Undoの出力スキーマを公開します。Windowsの独立クライアントは、読み取り専用や利用不可のインスタンスを含む実VST3・CLAPの応答と、両方のSQLiteジャーナル方式でのOSTFP保存結果を検証しました。macOS CIはAUv3のカタログ照会を確認しました。複数フィールドにまたがる制約は引き続きSDKパーサーが検証します。 [応答スキーマの照会](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md)

[HTTP の編集の回復](../examples/sdk/network/README.md) Windows で SDK 1.1.27 を使用します。 Python および Node.js クライアントは、ループバック HTTP 上で 2 つの事前承認 5.4 のタイトル提案を交互にしました。 ホストは、ベースと承認されたアイデンティティのみから始まります。 スコアとマニフェストの欠如範囲を要求します。, 再注文された重複を受け入れます, 不一致の発明を拒否し、コミットする前に、完全なメンバーを検証. Python は、両方のクライアントのメッセージを準備します。 Python ホストは、SQLite でプロジェクト、以前のバイト、および効率的なCommitHost チェックポイントをアトマイズに保存します。 どちらの注文も、強制終了後に領収書を回復し、階段基地を拒絶しました。 ローカル HTTP および提案ごとの一時的な助成金をカバーします。 ザ・オブ・ザ・ザ・ [WAV 再起動テスト](../../../../examples/sdk/network/test_wav_resume.py) バックアップリソースを再利用し、完全な交換WAVと2つの文書を送信します。 6つの検証範囲は、ホストの終了を存続させます。 Node.js は、新しい付与後に他の 6 つを送信します。 コミットされたプロジェクトとUndoのバイトはフィクスチャと一致します。 腐敗・退去は再開できません。 ザ・オブ・ザ・ザ・ [60秒のWAVチェック](../../../../examples/sdk/network/test_long_take.py) Windows で Python を使用して SQLite 容量から回復するには、ミッドトランスファーとコミット中に制限します。 46 の範囲は SQLite ファイルで永続化され、個別に再読み込みされます。 最終的な検証は、完全なプロジェクトを材料化します。 ZIP および拡大された限界はそれぞれ 32 の MiB です。 ザ・オブ・ザ・ザ・ [相互TLS例](../examples/sdk/network/README.md#mtls) Windows ループバック HTTPS を TLS 1.3 で追加します。 Python は 6 つの範囲と Node.js が、信頼できる参加者の証明書が再起動時に変更された後、残りの 6 を送信します。 クライアントは、200 ms WAV に対して失われたコミットの返信を回復しました。 ザ・オブ・ザ・ザ・ [Pythonの回復クライアント](../examples/sdk/network/README.md#delivery) チェック依頼 IDs 再試行の前に保存された進捗. Windowsのループバック mTLS アプリケーションのリクエストをドロップし、応答を繰り返して、スタンル範囲応答を再生するテスト. 不足している範囲だけは、不足している範囲が不足しているだけ WAV. A 60 s WAV 最初のコミットリクエストと次の返信を失うにもかかわらずコミット. ザ・オブ・ザ・ザ・ [スタンドアローンのレビュー CLI](../examples/sdk/network/README.md#standalone) 127.0.0.2の独立したWindowsプロセスを使用します。 承認されたオファーと公的証明書は別々に交換されます。 送信者だけが提案されたOSTFPを必要としています。 ホストは、復元されたレシートを検証し、コミットしたプロジェクトを新しいファイルにエクスポートします。 保存された備品は正確に一致しました。 ザ・オブ・ザ・ザ・ [セッションステータス CLI](../examples/sdk/network/README.md#status) 助成金を発行したり、編集を送ったりすることなく、進捗と領収書を識別します。 Windows のループバックは、すべての 4 つの SQLite のテーブルをクエリ全体に保存されていることを確認します。 ローカルサスペンションは、コミットをブロックし、事前の助成金を無効にしました。 ザ・オブ・ザ・ザ・ [オプションの再起動回復](../examples/sdk/network/README.md#restart) 保存したデータベース ID と 1 つのホストの再起動でアクセス生成を確認します。 Windows のループバック送信機は、再起動前に 4 つの WAV のレビュー範囲と後続 8 残りの 8 範囲を配信しました。 再承認後にレシートルックアップだけを要求する別の失われたコミット応答。 データベースのコピーはIDを保持するので、ロールバックの検出はスコープ外です。 アイデンティティの登録、証明書の取消、ツーデバイスのテストおよび同期再生は開いたままです。 [ネットワークの成熟度](../../../../sdk/features/maturity.ja.md#area-network)

インストール済みSDKの固定Distributed Session 0.7チェックポイント試験は、SQLite保存応答の消失からの復旧も扱います。同等のJSONの再送では元の結果を返し、同じイベントIDで割り当て内容が変わると拒否します。2つのプロセスが同じ保存改訂に対して異なる有効なチェックポイントを保存し、確定した側のバイト列だけが残ることを確認しました。macOS CIで生成したnpmとwheelを検証してWindowsにオフラインでインストールしました。両SDKとも元のチェックポイントの識別情報と一致し、完全再送、引き継ぎ、保存競合、応答消失、ライフサイクルの通知が順不同で届く試験を通過しました。 [保存結果の復旧](../../../guides/ja/sessions.md#session-save-recovery) · [macOSの候補パッケージ](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47623951466/artifacts/15976218749)

WindowsのMinGWでビルドする任意のCLAPモジュールは、コンパイラーのランタイムを静的にリンクします。ゲイン、リミッター、単音・8音の音源、および試験用プラグイン3種が、Windowsのシステムディレクトリーだけを `PATH` に設定してclap-validator 0.4.1を通過しました。 [ビルドと配布](../sdk/portable-dsp/README.md#build-the-optional-clap-gain-effect)

WindowsのMinGW参照ホストもコンパイラーのランタイムを静的にリンクします。実行ファイルの検索パスをWindows標準ディレクトリだけに限定して、4件のホスト試験を実行しました。

同一プロセスのOSTF Tools参照ホストは、実プラグインの状態取得後にローカルクライアントの権限を再確認します。WindowsのVST3・CLAP試験では、カタログ取得、Preview、Apply、確定結果の照会、Undoの途中で切断した場合を検証します。Project Syncへの通知待ちでも、許可済みの同一要求を再送すると確定結果と通知待ちの状態を取得できます。新しい書き込みと確認済みのUndoは通知完了を待ちます。独立DAW接続と外部搬送は未検証です。 [実プラグインでの再現](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

4言語の閲覧版は、模擬パラメーター編集の最初の例から、Windowsの実VST3・CLAPでの再現手順へ案内します。カタログの変更で古くなった提案、呼び出し元ごとの確定結果、Project Syncの通知復旧を扱います。 [共通クライアントの手順](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

独立Portable DSPのWAV検査とフレームを揃えた比較は、モノラルまたはステレオのパック形式PCM24 RIFF WAVEにも対応します。WindowsのCLIとMCPで、符号付きサンプルの復号、正規化した範囲と窓ごとの計測、PCM16とPCM24の比較を確認しました。PCM16の端点カウントにはPCM16入力が必要です。 [WAV検査](../sdk/portable-dsp/README.md#measure-peak-and-rms-in-a-wav-file)

単体WAVのゲイン処理には、丸めと飽和の前に共通のPortable DSP Float32処理を適用します。パック形式PCM24と、32ビットコンテナに24有効ビットを格納し下位のパディングがゼロのWAVE_FORMAT_EXTENSIBLEに対応し、どちらもパック形式PCM24を出力します。WindowsのCLIとMCPで、ビット幅の情報、等倍ゲイン、中間値の丸め、クリップ、ブロック境界を検証しました。 [WAVゲイン](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)

単体のピーク正規化はパック形式PCM24と32ビットコンテナ内の24有効ビットを入力でき、パック形式PCM24を書き出します。WindowsのCLIとMCPで目標と実測のピークを照合し、PCM16の1段分より小さいPCM24の2段分のピークも検証しました。CLIでは正負で異なる端点、無音、空のWAV、後続のステレオブロックのピークも確認しました。 [WAV正規化](../sdk/portable-dsp/README.md#normalize-a-wav-to-a-target-peak)

単体のフェードはパック形式PCM24と32ビットコンテナ内の24有効ビットに対応し、同じフェードの設定でパック形式PCM24を書き出します。WindowsのCLIではフェードの両端点と、ブロック境界をまたぐステレオの全サンプルを照合します。MCPでは報告されたピークと入力コンテナのビット幅を検証します。 [WAVフェード](../sdk/portable-dsp/README.md#fade-the-beginning-and-end-of-a-wav)

単体の先頭・末尾トリムはパック形式PCM24と32ビットコンテナ内の24有効ビットに対応します。いずれもパック形式PCM24を書き出し、元の開始位置とフレーム数を報告します。WindowsのCLIで厳密なしきい値比較と範囲内の静かなフレームの保持を確認し、MCPではトリムからフェードへつないだときのパック形式出力を検証します。 [WAVトリム](../sdk/portable-dsp/README.md#trim-quiet-audio-from-the-ends-of-a-wav)

単体のダウンミックスとチャンネル選択は、ステレオのパック形式PCM24または32ビットコンテナ内の24有効ビットを読み、モノラルのパック形式PCM24を書き出します。WindowsのCLIでは、ダウンミックス時の正負の中間値、選択チャンネルの値の完全一致、端点、ブロック境界、空音声を照合します。MCPではモノラルサンプル、ピークと入力コンテナのビット幅を検証します。 [WAVダウンミックス](../sdk/portable-dsp/README.md#convert-a-stereo-wav-to-mono) · [チャンネル選択](../sdk/portable-dsp/README.md#export-one-channel-of-a-stereo-wav)

単体の極性反転はパック形式PCM24または32ビットコンテナ内の24有効ビットを読み、全チャンネルまたはステレオの片側に適用してパック形式PCM24を書き出します。WindowsのCLIでは最小値の飽和、飽和しないサンプルの可逆性、左右どちらかに不正なパディングがある場合の拒否を確認しました。MCPでは右チャンネルを反転してダウンミックスした後に残る1段分を検証しました。 [WAVの極性反転](../sdk/portable-dsp/README.md#invert-the-polarity-of-a-wav)

単体のDCオフセット除去はパック形式PCM24または32ビットコンテナ内の24有効ビットを読み、丸めとクリップの前に各チャンネルの正確な平均値を引き、パック形式PCM24を書き出します。WindowsのCLIでは両端点、中間値の丸め、複数ブロックにまたがるステレオを検証しました。MCPでは入力のオフセットを確認し、補正済みWAVを独立の検査処理で測定しました。 [DCオフセット除去](../sdk/portable-dsp/README.md#center-a-wav-around-zero)

単体WAVツールはWAVE_FORMAT_EXTENSIBLEで対応するチャンネルマスクをチャンネル数ごとにCLIとMCPの入力情報に示します。

独立WAV CLIとMCPは、拡張形式の整数PCMの有効ビット数を格納幅ごとに示します。格納幅と有効ビット数はそれぞれ16と16、24と24、32と24です。

WAV書き出しの記述子は、CLI、ローカルJSONツール、MCPで出力の形式タグ、エンコードの対応、チャンネル数の候補を公開します。

C ABIを使うWAVファイル用エフェクトはCLIとMCPで出力の形式タグとエンコードの対応を公開し、Python 3.12以降では拡張形式の有効ビット数を示します。

サイン波の単音、ディレイセンド、複数音のWAV記述子は、従来のPCMの形式タグと指定ビット幅に対応するエンコードを公開します。

ステレオ結合と連結は、2つの入力で一致させる項目をCLI、ローカルJSONツール、MCPで公開します。

ローカル WAV アダプターの `compare` と `describe-comparison` で、位置をそろえたピークとRMSの比較と、対応機能の確認を行える。入出力にはローカルJSONと同じ契約を使う。

独立した比較CLIは、ネイティブツールが示す窓数上限に合わせて長い範囲を分割し、絶対フレーム位置を保って結合する。範囲全体のRMSはネイティブツールが指定範囲を通しで測定する。

分割比較CLIは、範囲全体の計測後と各分割区間の計測後に、両方の入力のファイル識別子・サイズ・時刻情報を照合する。変更を検出すると `input_changed` を返す。

独立WAVの比較CLIは、窓を作らないネイティブ計測を使い、範囲内のチャンネル別ピーク差とRMS差を結果バージョン付きで取得できる。

独立WAVの範囲サマリーを、ローカルJSONと読み取り専用のMCPツールから利用できる。両方ともCLIと同じ結果バージョンと比較結果を返す。

プラナー比較クライアントのサマリーモードは、解析サーバーが範囲サマリーを公開していればそれを呼び出す。従来の解析サーバーでは1つの窓として計測する。どちらも計測した出力ピークを書き出し結果と照合する。

単体WAVツールは、有効ビット数とコンテナ幅が一致し、チャンネルマスクがフロント中央のモノラルまたはフロント左・右のステレオを示す場合に、WAVE_FORMAT_EXTENSIBLEのPCM16とパック形式PCM24も読み取れます。WindowsのCLIは両方のビット幅と配置を検証し、MCPは拡張形式のモノラルPCM24を処理しました。WAV書き出しは通常のPCMヘッダーを使います。 [WAVの入力形式](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)

単体の検査と区間抽出は、拡張PCMの32ビットコンテナ内の24有効ビットにも対応します。抽出は有効なサンプルをパック形式PCM24で保持します。WindowsのCLIとMCPではメタデータ、正負の端点、範囲、バイト一致を照合しました。CLIは下位バイトがゼロでない入力を拒否し、中断時の出力を削除します。 [PCM24の取り込み](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)

Ubuntu 24.04でも、3ea4320cの独立ソース配布からCLIとMCPのWAV試験が通過しました。パック形式PCM24と32ビットコンテナ内のPCM24を含みます。 [Ubuntu単体ジョブ](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47543538585/job/145746952747)

単体WAVの区間抽出は、選択したフレーム範囲のパック形式PCM24のサンプルバイト列と元の形式を保持します。WindowsのCLIでは、奇数バイトのモノラルデータのパディング、空区間、複数のコピー用ブロックをまたぐステレオ区間を検証しました。MCP応答はスキーマに適合し、書き出したWAVはCLIとバイト単位で一致しました。 [WAVの区間抽出](../sdk/portable-dsp/README.md#extract-a-pcm-frame-range-to-a-new-wav)

単体の逆順処理はパック形式PCM24または32ビットコンテナ内の24有効ビットのフレーム順を反転し、パック形式PCM24を書き出します。WindowsのCLIではモノラル、空ファイル、複数ブロックのステレオと、出力の仮書き込み後に見つかるパディングエラーを検証しました。CLIとMCPの両方で、2回反転するとパック形式のサンプルが完全に戻ります。 [WAVの逆順処理](../sdk/portable-dsp/README.md#reverse-a-wav-in-time)

単体の無音追加はパック形式PCM24と32ビットコンテナ内の24有効ビットを受け取り、パック形式PCM24を書き出します。WindowsのCLIでは、アラインメント用の1バイトを含めたRIFFサイズの上限を照合しました。CLIとMCPで追加した無音フレーム、入力コンテナのビット幅、再抽出したサンプルが元と完全に一致することを検証しました。 [WAVの無音追加](../sdk/portable-dsp/README.md#add-silence-to-the-ends-of-a-wav)

単体WAVツールは、互換性のあるパック形式PCM24と32ビットコンテナのファイルを組み合わせて連結できます。WindowsのCLIとMCPで、サンプルの順序、各入力のフレーム数、PCM16とPCM24の混在拒否、後半で見つかった不正パディングの拒否、連結位置で元のサンプルを完全に抽出できることを確認しました。 [WAVの連結](../sdk/portable-dsp/README.md#append-one-wav-after-another)

単体のステレオ結合は、パック形式PCM24または32ビットコンテナ内の24有効ビットを持つ互換性のあるモノラル入力を受け取ります。左右でコンテナ幅が異なっても、パック形式PCM24で出力します。WindowsのCLIとMCPでサンプルのインターリーブが正確であることと、パディングありの各入力でコンテナ幅が報告されることを確認しました。CLIでは奇数バイトのモノラル入力、バイトレート上限、フレーム数不一致、PCM16とPCM24の混在拒否も検証しました。 [ステレオ結合](../sdk/portable-dsp/README.md#join-two-mono-wav-files-as-stereo)

独立Portable DSPのWAV検査は、選択範囲と連続する窓について、チャンネルごとのクレストファクターをオプションで報告します。WindowsのCLIとMCPの報告は一致します。無音や空のチャンネルはnullです。 [クレストファクターの計測](../sdk/portable-dsp/README.md#measure-per-channel-crest-factor)

フレームを揃えたPortable DSPのWAV比較では、全範囲と窓ごとに処理前後のクレストファクターとその差を含められます。WindowsのCLIとMCPで、ゲイン処理、クリップ、無音時に差が定義されない場合を検証しました。 [クレストファクターの比較](../sdk/portable-dsp/README.md#compare-crest-factor-before-and-after-processing)


[D4を伸ばしている間のMIDI操作を読む](../../../guides/ja/score.md#midi-messages) · [ノートより先に始まる子音を読む](../../../guides/ja/score.md#phoneme-window) · [選んだ区間のノートと歌詞を読む](../../../guides/ja/score.md#lyric-window)

独立Portable DSPの任意のCLAP正弦波サンプルは、明示的に指定した発音中のMIDIノートの音量表現に対応します。Windowsの参照ホストでは、ほかのノートとの分離、ブロックを一括処理した場合と分割した場合の一致、拒否されたイベントの後も出力と受信側の状態が変わらないことを確認しました。 [CLAPのノート音量](../sdk/portable-dsp/README.md#clap-sine-note-volume)

CLAPのサイン波音源サンプルは、チャンネルとキーで指定した発音中のMIDIノートの相対音程に対応する。Windowsの試験で、チャンネルピッチベンドとの合成、別チャンネルの同じキーへの影響の分離、ノートオン時のリセット、不正な編集を適用せずにブロックを拒否することを確認した。 [CLAPのノート音程](../sdk/portable-dsp/README.md#clap-sine-note-tuning)

別モジュールのCLAPネイティブ音源サンプルは、同時に8音まで鳴らし、重なった音をホストのノートIDで指定する。参考ホストでは、個別の音量と音程、リリースとチョーク、再送した終了通知に元のアドレスが含まれることを確認する。 [CLAPネイティブのノートID](../sdk/portable-dsp/README.md#clap-native-note-id)

CLAPネイティブのサンプルでは、ノートオンと同じフレームの対象に一致する演奏表現から、発音開始時の音程とアタックの音量を決める。参考ホストはノートオンの前後にイベントを送る場合と、そのフレームでブロックを分けた場合の波形を比較し、後続の同じフレームで2音の終了通知を確認する。

CLAP参考ホストは640フレームのネイティブノートイベントを3通りのブロック分割で再生する。両チャンネルの波形を個別にレンダーした5ボイスと照合し、5件の終了通知のアドレスとサンプル位置を確認する。4回目の実行では同時の2件のうち1件を拒否し、その通知だけを遅れて受け取ることを確認する。

CLAPネイティブの参考ホストとインストール済みC ABIのWAVレンダラーが、同じ640フレームの演奏を異なるブロックサイズで処理する。WindowsではPCM16と3バイト格納PCM24で両チャンネルの全サンプルが一致した。LinuxとWindowsのCLAP検証でこの比較を実行する。

比較にはノートの間隔と長さを伸ばした1.408秒の試聴版もある。Windowsでは、最後の音の前後にある無音を含め、CLAPとC ABIの67,584フレームのWAVが両方のPCM形式で一致した。

CLAPの比較機能は、C ABIレンダラーに送るノートプログラムからタイムラインを生成する。音程とゲインのイベントをソースフレーム軸に置き、リリースの余韻とチョークを区別する。LinuxとWindowsのCLAP検証は、再生成した試聴版の図をマニュアルの図と照合する。

試聴版のタイムラインには、CLAPのPCM24 WAVから測ったピークも同じ軸に表示する。比較機能は384フレームごとに両チャンネルを対象とした最大絶対PCM値を保持し、Windowsでは176区間が独立したWAV検査ツールと一致した。

CLAPの試聴版は、既存のC ABIハイパスと独立WAVゲインツールで処理できる。Windowsの例では、2種類のブロックサイズでフィルター出力が一致し、ゲイン0.5のPCM丸めと処理前後の測定区間が合うことを確認した。 [試聴版のエフェクトチェーン](../sdk/portable-dsp/README.md#clap-audition-effects)

OSTFPの比較例は、試聴WAVと同じフィルター・ゲインのグラフを保存します。Windowsでは両SDKのFloat64音声が全バイト一致し、パッケージ検査はいずれも診断なしでした。グラフの出力をPCM24に丸めると、ファイルを介して2段階で処理した結果との差は最大1サンプルコードでした。 [保存した試聴用グラフ](../sdk/portable-dsp/README.md#clap-audition-ostfp)

両SDKは、紐付けられたPCM24 WAVをそれぞれデコードしてからグラフを実行します。中間PCMの改変、PCM16 WAVへの差し替え、Coreリソースの紐付け欠落を検出すると比較を中止します。 [試聴の比較手順](../sdk/portable-dsp/README.md#clap-audition-ostfp)

比較例は保存したグラフの処理結果を `output.wav`へ書き出します。JavaScriptは全PCM24サンプルを自分の処理結果と照合し、単体のWAV検査ツールがピークを確認します。 [試聴用の出力](../sdk/portable-dsp/README.md#clap-audition-ostfp)

保存プロジェクトのプレビューは、紐付けられた元WAVと出力WAVを同じ384フレーム区間で比較します。Windowsで両音声・両チャンネルのピークとRMSを176区間すべてで照合しました。 [保存プロジェクトの音量比較](../sdk/portable-dsp/README.md#clap-audition-ostfp-levels)

任意の8ボイス試験では、各ブロックに宛先を指定した音量イベントを128件入れ、128個の連続ステレオブロックで直接処理とCLAP処理のサンプルが一致することを検証します。資料に示すWindowsの測定時間にはOSのスケジューリングが含まれます。 [高密度ノート音量の計測](../sdk/portable-dsp/README.md#measure-polyphonic-clap-note-volume)

OSTF ToolsのNode.js参照ホストは、模擬バックエンドでパラメーター1項目の編集とUndoを確認します。既存のSDK提案形式を再利用します。ネイティブ接続と保存済みプロジェクトの相互運用は今後の課題です。 [対応範囲と例](../examples/sdk/tools-editing/README.md#try-one-plug-in-parameter-edit)

JavaScriptとPythonの参照ホストは、模擬リバーブ編集の同じ19段階を再生し、要求バイト列と観測結果が一致します。 [共通試験ケース](../../../../examples/sdk/tools-editing/plugin-parameter-vectors.json)

WindowsのVST3試験モジュールは、実コントローラーと音声プロセッサーで公開ゲインパラメーターを検証します。ブロック先頭での書き込みがモノラルFloat32の4サンプルに反映されます。ネイティブ試験とJavaScript・Python参照ホストの試験は別々に実行します。 [ネイティブ試験](../sdk/cpp/README.md#windows-native-module-smoke-test)

Python参照ホストは、JavaScriptとPythonのエンコーダーが生成した同一の提案で、実VST3のゲイン試験モジュールも操作できます。Windows試験は1つの実インスタンスでApply、Undo、その後の手動編集の保持を確認します。 [ネイティブ接続](../examples/sdk/tools-editing/README.md#apply-the-same-request-to-a-live-vst3)

同じホストはVST3試験モジュールと独立ビルドしたPortable DSPのCLAPゲインを操作します。Windowsでは同じ要求に対するブロック先頭の即時変更、ネイティブの読み戻し、出音、Undoの結果が一致しました。読み戻しの完全一致を要求するセッションでは、CLAPのFloat32ゲインで往復できない割合を拒否します。 [VST3とCLAPの比較](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

Pythonの参照プロジェクトセッション1つで、JavaScriptの提案クライアントからWindowsの両試験モジュールに接続できます。許可されたインスタンスを列挙し、両方でプロジェクト改訂を共有します。Preview、ネイティブApply、読み戻し、Undoはいずれの対象でも同じ型付き提案の契約を使います。同一プロセスでの即時数値編集の参照例です。 [2インスタンスの例](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

同じ参照セッションの複数のローカルクライアントに対し、権限範囲内のデバイス情報と要求ごとの確定結果を返します。Windowsの再現試験は、別クライアントのUndo、読み取り専用での書き込み、古い編集、切断後の操作を拒否します。残ったクライアントは編集、読み取り、Undoを続けられます。 [複数クライアントの再現](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

2デバイスの参照例は、デバイスの照会、編集、Undoの権限をProject Sync購読に結び付け、差し替え、再接続、明示的な切断、プロジェクト終了を確認します。ApplyとUndoはホストの直列化された制御経路で1回だけ通知します。状態取得に失敗しても通知待ちの改訂が1つ残り、実プラグインへの書き込みを繰り返さずに通知できます。 [クライアント接続と復旧](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

JSONパイプのアダプターは、要求の処理前と書き込み直前に接続を確認します。この確認は、パイプに接続状態を渡し、クライアント権限には渡さない呼び出し元にも適用されます。受信済みの要求が残っていた場合も、承認中に切断した場合も、値と改訂は変わりません。切断前に確定した変更は新しい接続から読めます。旧接続の処理結果とUndoは閉じた接続に属します。 [JSONパイプの再現試験](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

Windowsの保存プロジェクト参照例は、VST3とCLAPを1つずつ共通のOSTFPチェックポイントで開きます。交互に編集した後も両SDKは同じバインディングを解決します。直近のUndoで他方の保存済み状態を含む以前のZIPが完全に戻り、再読込で両方のデバイスが復元されます。 [共通チェックポイント](../examples/sdk/tools-editing/README.md#save-both-devices-in-one-ostfp)

共通チェックポイントでは、1つのProductionチャンネルに挿した同一VST3製品の2インスタンスも扱います。参照実装はチャンネルIDとデバイスIDで操作先を特定し、同じ保存先への重複割り当てを拒否します。保存・Undo・再読込を通じて、もう一方のインスタンスを保持します。 [同一製品の2インスタンス試験](../examples/sdk/tools-editing/README.md#save-both-devices-in-one-ostfp)

外部チェックポイントチェッカーはホストが発行した2つのインスタンスIDを受け取り、オフライン再検査用に役割との対応を記録します。Windowsでは別プロセスのJavaScriptホストで、独自IDを使ったApply・再起動・Undoを確認しました。検証器は役割を入れ替えた証跡を拒否しました。独立DAWでの証跡は未取得です。 [外部チェックポイントの再現試験](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

任意の `--require-instance-scope` で、ホストが許可された試験用インスタンス2台だけを一覧に返すことを検査します。JavaScriptの保存・再読込試験は通過しました。オフライン検証では、最初の照会時とUndo後の再起動時に余分なインスタンスを拒否しました。独立DAWでの証跡は未取得です。

改訂6の保存試験は、WindowsのVST3・CLAPとmacOSのAUv3・CLAPの両方で、CIの保存・再起動・Undoの検査を通過しました。独立ホスト用の手順に経路・試験入力・証跡の要件を記載しました。独立DAWでの証跡は未取得です。

証跡の改訂2では、初回と再起動後に、その接続に許可されたインスタンス一覧を記録します。チェッカーは要求を送る前に、形式と製品IDをパラメーターカタログと照合します。WindowsのJavaScript証跡再検査では、IDの重複、カタログとの不一致、再起動を挟んだ製品のすり替えを拒否します。改訂1の証跡は従来の順序で再検査します。 [証跡の再検査](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

再ビルドしたWindowsのVST3・CLAP参照実装は、`--require-saved-ostfp` を指定した改訂2の照会、PCM、OSTFPの再検査に通過しました。このモードは全工程の観測を要求し、最初のApplyでアーカイブの識別情報が変わり、保存の改訂が1つだけ進むことを確かめます。以前のmacOS AUv3試験も改訂2に通過しました。独立DAWは未検証です。 [証跡の再検査](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [macOSの結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47585811976/job/145880439336)

Windowsの配布CIは、固定版のSteinberg VST3とCLAPのインターフェースを使ってネイティブモジュールをビルドし、厳格なチェックポイントプロファイルを検証して `windows-tools-checkpoint` を保存します。ローカルの同じVisual Studio Release構成で、両方のPCM、保存済みOSTFP、4バイナリーの識別情報を照合できました。macOSも厳格なAUv3プロファイルに通過しました。 [Windowsの再現試験](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [macOSの試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47586323707/job/145882077366)

ホスト型Linuxの再検査では、WindowsのVST3・CLAPとmacOSのAUv3で生成された成果物、記録されたソースコミット、チェッカーの識別情報を照合します。両方の証跡が `--require-device-bindings` に通過しました。Windowsの試験では、製品IDが同じでも、再起動後に保存先が欠落・重複・入れ替わった証跡を拒否しました。独立DAWでの証跡は未取得です。 [ホスト型CIの保存先照合](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47587740191/job/145887014969) · [証跡の検証](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

共有セッションは次の外部チェックポイントから両デバイスを復元してから、新しいビューを公開します。ネイティブ試験では2台目の復元を失敗させ、通知を送らずに状態を戻した後、再試行が成功することを確認しました。 [複数デバイスの再読込](../examples/sdk/tools-editing/README.md#reload-an-external-multi-device-save)

WindowsのVST3・CLAPおよびVST3同士の試験では、2台を順に復元する途中で別プロセスが新しいZIPを保存します。ライブ状態は公開せずに前の状態に戻り、開き直したセッションは先に確定した保存改訂から編集を続けます。 [再読込中の保存競合](../examples/sdk/tools-editing/README.md#reload-an-external-multi-device-save)

一方のデバイスが保存状態を拒否し、最初のデバイスの復元も失敗すると、参照実装はセッションを閉じます。Windowsの試験では購読、直接のローカル読み取り、提案、Undo、過去の確定結果へのアクセスが失効することを確認しました。新しいインスタンスが保存済みZIPを復元し、編集を再開します。 [ロールバック失敗](../examples/sdk/tools-editing/README.md#reload-an-external-multi-device-save)

Windowsでは両方のネイティブゲイン試験モジュールが、新しいインスタンスで自身の保存状態を復元します。参照試験は実機の読み戻し、レンダーサンプル、元のバイト列、不正な状態や別製品の状態の拒否を確認します。試験ごとに別の一時ファイルを使います。 [状態の復元](../examples/sdk/tools-editing/README.md#restore-state-in-fresh-instances)

2形式の参照試験では、両方のネイティブ状態を収めたOSTFPを1つ作ります。JavaScriptとPythonがデバイスチェーンを再読込して宣言済みの状態との対応を解決し、Windowsの新規インスタンスで復元します。対応の入れ替えや欠落、パッケージ内ファイルの改変は、ネイティブ復元前に検査します。 [OSTFPの状態復元試験](../examples/sdk/tools-editing/README.md#restore-state-in-fresh-instances)

TypeScriptとPythonは、Production文書が1つあるOSTFP 2.0.0で、単一デバイスだけに紐付いたVST3・CLAP・AUの状態の置換を準備します。Windowsのネイティブ試験はVST3状態を置換し、CLAP状態と無関係のWAVを保持して、新規インスタンスに両状態を復元します。macOSでは、同一製品のAUv3が2台あるうち1台の状態を置換した後、両SDKで同一のOSTFPを生成し、新規プロセスで対象パラメーターとPCMを確認しました。 [パラメーターとエラーコード](../sdk/API_REFERENCE.md#replace-saved-plug-in-state) · [macOSネイティブ試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47562233292/job/145805911324)

Windows参照試験は、既存のSQLiteチェックポイントストレージで、準備済みUndo、永続的な保存結果、同時書き込みを確認します。ロールバックジャーナルとWALのどちらでも、再読込したバイト列は一致します。別プロセスで確定済みの編集をUndoでき、古い保存やUndoの要求は後から確定したチェックポイントを変更しません。 [保存とUndoの図](../examples/sdk/tools-editing/README.md#save-and-undo-with-a-competing-writer)

JavaScriptとPythonのProject Sync参照ホストは、ネイティブ状態の8つのチェックポイントを再生します。CLAPを選択したまま、エディターは許可されたVST3の値を更新します。対象範囲の縮小と古い配信の拒否は同一プロセス内で確認しました。 [プラグイン表示の再現試験](../examples/sdk/tools-editing/README.md#refresh-authorized-plug-in-views-in-another-tool)

スコア編集の比較では、単体のOSTFとOSTFPを標準入出力とネイティブVST3の提案インターフェースで検証します。別々のJavaScriptとPythonのProject Sync例では、選択中のNoteを保ちながら、改訂2で新しいハーモニーを公開し、改訂3でUndoします。 [スコア編集とバックグラウンドのハーモニー更新](../examples/sdk/tools-editing/README.md#compare-score-edits)

WindowsのVST3 ABIプローブは、各SDKが出力したパラメータービューを実際に動作する2つの試験用Toolで再生します。古い改訂の応答と範囲縮小前の通知を拒否し、重複通知や拒否された書き込みでは追加のスナップショットを取得しません。 [ネイティブの再現試験](../examples/sdk/tools-editing/README.md#replay-the-parameter-views-through-vst3)

TypeScriptとPythonは、草案の型付きパラメーターカタログを解釈します。共通試験は数値・真偽値・選択肢、実効権限、改訂、不正なカタログを扱います。WindowsではApplyの前後とUndo後に、両SDKでVST3・CLAPのゲインを読み取ります。真偽値と選択肢の即時変更は個別にネイティブ試験があります。macOSではApple Multichannel Mixerの即時ゲイン編集とOSTFPの初期値の再適用を確認しました。サンプル375の変更予約は受理され、PCMはサンプル376から徐々に変化しました。AUでサンプル単位のステップ再生、外部AU、モジュレーションは未検証です。 [パラメーターカタログ](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) · [macOSでの測定](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47559121591/job/145796031956)

共通のPython参照ホストは真偽値と選択肢の編集・Undoに対応します。値の変換はネイティブアダプターが担当し、クライアントは単位を付けずにJSONの真偽値またはカタログの選択肢IDを送ります。WindowsのVST3・CLAP参照試験は、両方の型をJSONパイプで使い、読み戻し、応答の再取得、Undoを検証します。

AUv3の参照試験では、アダプターで既知のゲイン値を真偽値と選択肢に対応づけます。ビルドしたプローブを指定して、AUパラメーターツリーのチェッカーを `--discrete` 付きで実行します。2台の出力測定、Undo、別インスタンスでの編集済み状態の復元を照合します。

保存の参照試験では、同一製品を2つ読み込んで真偽値と選択肢を編集します。ホストは変更したデバイス状態をOSTFPに保存し、Project Syncで型付きの値を公開して、両デバイスを新しいインスタンスで開き直します。Undoで元のOSTFPのバイト列を復元します。もう一方のデバイス、スコア、元のWAVのバイト列は編集を通して保持されます。

保存の参照試験では、最初のホストが確認を待つ間に、別ホストがもう一方のデバイスの編集を保存します。最初の提案は古い改訂として拒否され、応答記録やネイティブ書き込みは発生しません。明示的に取り込むと、保存されたOSTFPとProject Syncの型付きビューが一致します。古い改訂でのUndoは、先に保存されたアーカイブを保持します。

参照試験では、真偽値・選択肢を実プラグインに書き込んだ後の保存競合も確認します。別ホストが先に保存した場合、元のホストはプラグイン状態をバイト単位で復元し、Project Syncのビューを保持します。古い編集に適用の応答記録や有効なUndoは残りません。明示的に再同期すると、先に保存された状態を読み込みます。

参照試験では、保存した状態を読み込んだ後にプラグインアダプターが失敗を返す状況を模擬します。ホストは取り込み前の状態に戻し、公開済みの改訂を保持します。再試行に成功すると、保存状態を取り込み、新しい改訂を一度だけ公開します。

ネイティブ状態の復元中に別ホストがさらに新しい改訂を保存した場合、参照ホストは取り込み前の状態に戻し、Project Syncの改訂を保持します。開き直すと最新の保存済みOSTFPを読み込み、新しいセッションで型付きの値を公開します。

ネイティブ状態の取り込みと取り込み前の状態への復元が両方失敗すると、参照ホストは対象のプロジェクトセッションを閉じます。既存のカタログと編集のクライアントはアクセスできなくなり、Project Syncの購読からも読み取れなくなります。新しいセッションでは最後に保存したOSTFPを開けます。

セッションを閉じると、接続済みのJSONパイプクライアントには、空のインスタンス一覧とnullのカタログが返ります。プレビュー、適用、応答記録の照会、Undoは拒否されます。応答には既存の公開済み出力スキーマを使います。

適用やUndoの保存に失敗した場合、実プラグインには書き込み途中の状態が残ることがあります。元の状態へ戻せない場合、参照ホストは再オープンが必要と応答し、クライアントとProject Syncのアクセスを閉じます。新しいセッションでは最後に保存したOSTFPを開けます。

ネイティブに値を書き込んだ後でクライアントの書き込み権限を取り消す場合も、元の状態に戻す必要があります。復元できなければ、同じ再オープン応答を返してセッションを閉じます。

MCPの保存試験では、適用の保存に失敗して元に戻せない場合に、ホストプロセスを再起動します。開き直したセッションは最後に保存したOSTFPを読み込み、失敗した書き込みの成功記録は見つからず、閉じたセッション宛ての提案を拒否します。新しいセッション向けに作った提案は同じ保存済みOSTFPを基準に保存とUndoを実行できます。

中断したUndoにも固有の保存記録の識別情報があります。Undoが確定していなければ、新しいホストはその前に確定した適用と保存済みOSTFPを保持します。適用の成功記録は保存ストアに残りますが、閉じたMCPセッションのどちらのリクエストIDも新しい接続には引き継がれません。

適用を保存した後、その応答が返る前に別の保存が入ることがあります。MCP参照ホストは両方の保存に対応する正確な成功記録を保持します。古いネイティブ状態へ戻せない場合は再オープンが必要です。先の適用のUndoでは後から保存された状態を上書きできません。

ネイティブ状態を元に戻せてもプロジェクトの再オープンが必要な場合、参照ホストは最後に公開したカタログを保持し、そのプロジェクトのすべてのインスタンスで新しい書き込みとプレビューを拒否します。開き直せば最新の保存済みデータを読み、その改訂に対する提案を作れます。

オフライン検証器は外部ホストのMCP再オープントレースと両段階のOSTFPを照合します。Windows参照ホストの証跡はSQLiteのロールバックジャーナルとWALに対応します。

同じオフライン検証器で、ネイティブ状態を復元できず閉じたMCPセッションのアクセス停止と、再オープン後に最新のOSTFPが維持されることも照合できます。

外部MCP検証器は、後から別の保存が入った場合と、中断した保存が一度も確定しなかった場合を区別します。後者では、停止後と再オープン後のOSTFPを別に書き出した編集前のファイルと照合します。

MCPの再試行の証跡を指定すると、再オープン後の適用とUndoの応答記録、対象デバイスの保存状態だけが変わること、再オープン直後のOSTFPが完全に復元されることを照合します。

外部の再試行チェッカーは、適用の前後で編集対象外のすべてのOSTFPメンバーがバイト単位で一致することも確認します。

ネイティブ状態の再試行の検証では、ManifestとProduction Sessionの変更が、対象の状態のチェックサムとバイト数、および更新された文書のチェックサムに限られることも確認します。

両SDKはネイティブAPIに渡す前に型付き提案を検証できます。共通試験は即時操作23件とブロック単位26件の判定を比較し、権限の優先順、古いカタログ、型付きの値、フレーム境界を確認します。 [SDK API](../sdk/API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal) · [参照試験](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

ホストが直接組み立てた要求の改訂番号は数値の1で指定します。真偽値を指定すると、両SDKで `invalid-proposal` が返ります。

macOS参照試験では、グループ化されたパラメーターツリーを持つAUv3サブクラスを同一プロセス内で登録します。Node.js上のTypeScript SDKとPythonは、下位32ビットが同じで全体は異なる2つのアドレスを使い、同等の即時編集提案を生成しました。Node.jsからアドレス `9007199254740993` を編集してUndoしても、アドレス `1` は変わりませんでした。確認範囲は登録した試験用ユニットの即時操作です。 [macOSの試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47560386833/job/145800053616)

AUv3試験用の2つのネイティブインスタンスは、製品、ID、初期値が同じです。参照ホストは別のインスタンス宛ての即時提案を拒否し、編集の確定結果とUndoもインスタンスごとに扱います。対象側のオフライン48 kHz・モノラルFloat32の出力はApplyとUndoに対応し、Preview時と対象外インスタンスのPCMは変わりませんでした。 [2インスタンスの再現試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47561031584/job/145802106374)

1つのOSTFPに、同じ完全なAUv3アドレスを使うProductionの初期値ポイントをデバイス別に2つ保存します。参照試験は1つを更新して開き直し、Undo後に25%の値を明示的に再適用します。対応するインスタンスのオフライン出力だけが変わります。 [OSTFPでのAUv3再現試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47561401633/job/145803270777)

macOSの別試験では、登録済みAUv3ユニットのバイナリー文書状態を取得し、対応するOSTFP内ファイルの正確なバイト列を読みます。新規プロセスで復元すると、保存したパラメーターと対象インスタンスのPCMが再現されました。外部AUv3と状態の移行は未検証です。 [AUv3ネイティブ状態の復元](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47561739861/job/145804337211)

共通の保存ホストはSQLiteのDELETEとWALでAUv3の編集を適用・Undoします。別のSQLite接続で更新後のプロジェクトとUndo後の元のアーカイブの完全一致を照合します。Project Syncでビューを準備する際に両方のネイティブPCMを検査します。コミット前の中断では確定済みのバイト列と音声が保たれます。コミット成功後に保存結果の応答を失っても永続化した確定結果を取得でき、同じ要求を再送しても確定改訂とPCMは変わりません。 [AUv3のSQLite試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47563320967/job/145809342418)

AUv3の保存操作をMCP経由で試す例では、同じ接続で編集可能なミックスと、読み取り専用のコピーを扱います。拒否した編集の確定結果が記録されないこと、チェックポイントをまたいでもコピーが同じこと、ホストでの2回の確認時点のPCMを照合します。ローカルの模擬ゲイン試験とCI上のmacOSネイティブ試験で、OSTFPの完全復元、PCM、権限範囲内の確定結果の再取得、再読込が通過しました。 [AUv3ネイティブMCPの証跡](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47630174612/job/146020665501) [AUv3 MCPの試験コード](../../../../examples/sdk/tools-editing/check_saved_au_mcp.py)

別プロセスのMCP標準入出力クライアントが、SQLiteで確定した後のAUv3 ApplyとUndoの応答を取り消し、同じ接続で両方の結果を取得し直します。一方のデバイスの権限を取り消すと、そのデバイスの過去の結果は取得できなくなり、もう一方は引き続き表示されます。開き直したプロジェクトは閉じた接続の結果やUndoを引き継ぎません。試験ではアーカイブの識別情報と実機のPCMを確認しました。 [AUv3 MCPでの再現試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47564082507/job/145811765690)

専用AUv3ゲイン試験は、フレーム188と375の保存済みステップ点をレンダーし、合意したブロックの全512サンプルが一致することを確認しました。Node.jsクライアントはTypeScript SDKで提案を作ります。オフラインホストはブロックのレンダーを1回だけ許可し、確認後に権限を再検査して、不正なステップ一覧を拒否します。Apple Multichannel Mixerでは、予定したゲイン変更に平滑化がかかりました。 [AUv3のオフラインステップ試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47565610749/job/145816567105) · [Appleミキサーの測定](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47559121591/job/145796031956)

次のAUv3オフラインブロックは、ネイティブのパラメーターツリーから読み戻した50%を提案の基準にし、古い75%の入力を拒否します。TypeScriptの2つの提案に対して、ブロックをまたぐ4つのステップ位置を含む全1024サンプルが一致しました。別のテンポ変更試験ではサンプル511と512に隣接したステップを確認し、丸めで同じサンプルに重なるSource Tickを拒否しました。 [連続するAUv3ブロック](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47566064106/job/145817965317) · [境界の再現試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47566815528/job/145820330487)

専用AUv3試験では、2つのオフラインブロックをまたいでフレーム508から516までゲインのランプも処理しました。オフライン処理を担当するスレッドでキャッシュを更新した後、全1024 PCMサンプルとパラメーターツリーから読み戻した最終値が一致しました。共通の型付きオートメーション提案は引き続き離散点を渡します。 [AUv3ネイティブランプ](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47567459244/job/145822365727)

AUv3試験は、保存済みの線形Productionレーンを読み、ネイティブのオフラインランプに変換します。ブロック境界とブロック内の両方でテンポ変更を試し、両デバイスの出力で1024サンプルを照合しました。プローブは予約前に2つの項目を検査し、重複するランプやブロック外からの開始を拒否します。終点がサンプル位置の整数にならない場合は検証範囲外です。 [テンポ分割とブロック境界](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47568344087/job/145825181873) · [ブロック内のテンポ分割](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47568799687/job/145826598408)

TypeScriptとPythonは、発行済みブロックに対して別途交渉したランプ操作の草案を検証します。共通試験は数値パラメーターの明示的な操作権限、継続時間、重複、ステップ提案との互換性を扱います。参照ホストは確認後に要求を再検査し、処理枠を一度だけ使います。Windowsは3つの保存済みゲイン計画を模擬プロセッサーで再現し、macOSのAUv3試験は共通提案を受け入れて各計画の全1024サンプルと一致しました。別のネイティブ試験では、確認時に権限を取り消した後の処理と、次のブロックで継続中のランプの終点より前に始まるステップおよびランプを拒否しました。この段階の時間指定レンダーの処理枠は、オフライン参照ホストの内部で利用します。 [ランプ操作の草案](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#linear-ramps-in-an-issued-block) · [共通提案のネイティブ試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47569769465/job/145829663450) · [権限取り消しの試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47569976619/job/145830331465) · [ブロックをまたぐ処理の予約](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47570284976/job/145831312430)

任意のローカルパイプとMCPの経路は、範囲と時刻を限定したブロックを発行し、プレビュー後にホストの確認を経てレンダーします。macOS AUv3の試験は標準入出力での照会と失効を確認しました。後続のネイティブ試験はMCPで512 PCMサンプルが一致し、別インスタンスからの要求や再実行を拒否しました。WindowsのネイティブVST3・CLAPをローカルパイプで試した結果、フレーム1と3の切り替えと最終ゲイン25%が一致し、無許可接続からの要求や再実行を拒否しました。確認範囲は参照プラグインのオフライン処理です。 [時間指定の照会とレンダー](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#reference-timed-offer-discovery) · [AUv3ネイティブ照会](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47571099333/job/145833858263) · [AUv3ネイティブレンダー](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47571709281/job/145835811385) · [VST3とCLAPの再現試験](../../../../examples/sdk/tools-editing/check_native_automation.py)

別プロセスのMCP標準入出力クライアントで、WindowsのネイティブVST3・CLAPのステップを検証します。両方とも48 kHzで4フレームを試聴用にレンダーし、保持ゲインを返します。同じ処理枠の再利用は拒否します。VST3は1チャンネル、CLAPは左右両チャンネルを検証します。 [MCPステップの再現試験](../../../../examples/sdk/tools-editing/check_timed_step_mcp.py)

参照実装の処理枠とレンダー結果には、PCMのサンプルレート、フレーム数、チャンネル数、並び順が含まれます。WindowsのネイティブMCP試験ではモノラルとプレーナー形式のステレオ、macOSではAUv3のモノラルを確認しました。ローカル試験ではインターリーブ形式のステレオと不正なPCMの拒否も確認しました。時間指定パイプの記述子とMCPレジストリーは同じ出力スキーマを公開し、WindowsのVST3・CLAPクライアントは実際の応答をそのスキーマで検証しました。 [PCMの契約](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#reference-timed-offer-discovery) · [AUv3のメタデータとPCM](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47572640777/job/145838740860)

参照実装は応答上限を超える時間指定PCMを、サイズ上限付きで接続内だけから参照できるスナップショットとして返します。WindowsとmacOSのMCP試験は合成ステレオ結果の全768000バイトを再構成してSHA-256を照合しました。完了後の応答を取り消しても、再レンダーせずにインスタンスIDとブロックIDで元の音声情報を取得しました。ローカル試験は別接続からの要求の拒否、権限の取り消し、期限切れ、同じ範囲の再読み取りを扱います。macOSのネイティブAUv3は96ブロックでモノラル49152フレームをレンダーし、応答取り消し後に全393216バイトを取得しました。2台目のゲインは元のままです。 [PCM分割取得の契約](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#pcm-that-exceeds-the-inline-limit) · [長い音声のネイティブ試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47574272185/job/145843937062)

外部MCPの参照試験は、インストール済みのPortable DSP C ABIをプラグインホストなしで実行します。WindowsとLinuxで、48000フレームの試聴用処理に固定ゲインのステップ変更を2回入れ、インターリーブのステレオ全768000バイトを取得してダイジェストを検証し、再実行を拒否しました。 [Portable DSP試聴の再現試験](../../../../examples/sdk/tools-editing/check_timed_audio_mcp.py) · [Linuxでの検証](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47574815923/job/145845614831)

ホスト側のランプ再現試験は、単体C++のGainTimelineサンプルを使います。WindowsとLinuxで処理ブロック511と512フレームにおける隣接ランプを確認し、MCPの応答を取り消した後にステレオPCMの全バイトを照合しました。単体試験は1・257・1024・48000フレームも比較します。アダプターは、OSTFで元の値を保持する開始フレームを、Portable DSPで最初に補間値が出るフレームに対応づけます。 [単体ランプのサンプル](../../../../sdk/portable-dsp/examples/standalone/render_gain_timeline.cpp) · [Linuxのブロックサイズ検証](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47575605533/job/145848084822)

Portable DSP ABI 1は、状態を保持するインターリーブ音声向けゲインランプを任意機能として公開します。WindowsとLinuxでインストール済みABIを使うC試験は、ブロックをまたぐランプ、不正入力を拒否しても音声と状態が変わらないこと、空入力、リセットを確認しました。WindowsのPythonバインディングは4つの任意シンボルを検出します。新しいC ABIを使ったMCP試聴では511フレームの分割でレンダーし、応答の取り消し後にステレオPCMの全768000バイトを取得しました。動的リンクの固定ゲイン試験は旧版と新版の共有ライブラリで通過しています。 [Cのゲインランプ](../sdk/portable-dsp/README.md#carry-a-gain-ramp-across-c-audio-blocks) · [Pythonのゲインランプ](../sdk/portable-dsp/README.md#carry-a-gain-ramp-across-python-audio-blocks)

Windowsでは、状態を持つ処理を試験する旧C実行ファイルを、当時のABI 1ライブラリと現在のABI 1ライブラリで動かした。試験はゲイン、ディレイ、プレーナー形式のフィルター、コンプレッサーのサイドチェーン、先読みリミッター、サイン波ボイスの処理を検査した。 [ABIの差し替え手順](../sdk/portable-dsp/README.md#call-fixed-gain-through-the-c-abi-preview)

任意のプレーナー形式向けCエントリーポイントは、チャンネルごとに入力・出力バッファーを受け取ります。WindowsとLinuxでは、入力と同じ領域への書き込みと別領域への書き込みの混在、インターリーブ入力から続くランプを確認しました。不正な領域の重なりやチャンネル数の不一致では、サンプルとランプ履歴が保たれました。WindowsのPythonラッパーは書き込み可能なFloat32プレーンを借用し、プレーナー用シンボルが利用できない場合を処理しました。参照MCP経路では応答の取り消し後にプレーナーPCMの768000バイトを取得しました。 [Cでの利用例](../../../../sdk/portable-dsp/examples/c-api/main.c) · [Pythonでの利用例](../../../../sdk/portable-dsp/examples/c-api/test_portable_dsp_gain_smoother.py)

時間指定MCPの参照例では、ホストが供給したステレオ信号もC ABIで処理できます。`--dsp-vary-input` の試験では、無音と正負の振幅を含む繰り返し信号をチャンネルごとに変えます。WindowsとLinuxで、両方の並び順について、取得し直した全768000バイトをゲイン適用後の期待値とサンプル単位で照合しました。 [時間指定MCPの参照例](../../../../examples/sdk/tools-editing/check_timed_audio_mcp.py)

4言語の閲覧版では、WindowsのVST3・CLAPでApply前、Apply後、Undo後にカタログを再検査した記録も読めます。呼び出し元に限定した確定結果と、ネイティブのProject Syncビューも扱います。 [型付きカタログの再現試験](../examples/sdk/tools-editing/README.md#read-a-typed-parameter-catalog)

Pythonの参照ホストは両SDKから同じバイト列の型付き提案を受け取り、確認済みの数値提案をWindowsのVST3またはCLAPのゲインへ送ります。両アダプターは同じ形式で現在値を取得し、元の値を照合してから書き込みます。未公開ID、単位の不一致、取り消された権限、古い提案の再送を拒否し、実際の音声とUndoを確認します。 [ネイティブの再現試験](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

WindowsのVST3・CLAP参照アダプターは、出所を示したゲインの意味とパーセント単位を公開します。クライアントは許可されたカタログを検索し、返されたIDを指定して編集を提案します。両SDKが読むカタログは、Apply前、読み戻し後、Undo後のそれぞれで一致しました。この対応づけは試験用です。 [意味情報から検索する例](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

同じ試験では、1つのプロジェクトで意味が一致する書き込み可能な候補が2つ見つかります。参照クライアントはインスタンスを選ぶまで提案を作らず、両デバイスのネイティブ状態と改訂を保持します。読み取り専用のクライアントや、選んだデバイスにアクセスできないクライアントも提案を作りません。 [複数デバイスの例](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

参照試験は、両方のネイティブプラグインを対象に、プレビュー後とアダプターから処理を送る時点でカタログの改訂が変わるケースを模擬します。古い改訂と、許可済みカタログから削除されたIDは拒否されます。更新後のカタログを読むと、編集を適用してUndoできます。 [カタログ更新の再現試験](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

確定編集の後にパラメーターの対応変更を模擬すると、古いUndoが拒否され、ネイティブへの書き込みとプロジェクト改訂の変更は発生しません。新しい編集は自身のUndoを持ち、どちらの形式でも、その編集前のネイティブ状態をバイト単位で復元します。 [対応変更後のUndo](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

WindowsのCLAP参照試験は、状態の復元時に実際の値変更のみの再スキャン通知を観測します。許可済みカタログを読み直しても改訂番号は変わらず、復元前の値を前提にした提案は拒否されます。新しいApplyとUndoを行うと、復元時の状態バイト列に戻ります。 [CLAP再スキャン試験](../examples/sdk/tools-editing/README.md#clap-value-rescan)

WindowsのCLAPメタデータ専用試験は、ラベルを変更すると情報と値をまとめた通知を送ります。記述子を読み直すと許可済みカタログの改訂が進み、プロジェクト改訂と値は変わりません。古い提案は拒否され、続く値のみの通知ではカタログ改訂が変わりません。 [CLAPメタデータの再現試験](../examples/sdk/tools-editing/README.md#clap-metadata-rescan)

WindowsのVST3専用試験は、ネイティブのタイトル変更通知を共通カタログの更新経路につなぎます。参照実装は新しいタイトルを照合し、古い提案を拒否してから、新しい編集とUndoでネイティブ状態が完全に戻ることを確認します。 [VST3メタデータの再現試験](../examples/sdk/tools-editing/README.md#vst3-metadata-rescan)

2つのネイティブのメタデータ試験は、1つの参照プロジェクトも共有します。タイトル変更通知は対象デバイスのカタログだけを無効にし、もう一方で既にプレビューした提案は適用できます。編集を確定すると共通のプロジェクト改訂が進みます。 [複数デバイスのメタデータ試験](../examples/sdk/tools-editing/README.md#multi-metadata-rescan)

プロジェクト参照実装は、購読権限に応じたカタログのポーリングを公開します。VST3とCLAPの実際のタイトル変更はカタログを読み取れるクライアントだけに届き、Project Syncの改訂は公開されませんでした。アタッチメントを差し替えると旧ポーリングは終了し、再接続では新しい権限範囲を基準に取得します。 [カタログのポーリング試験](../examples/sdk/tools-editing/README.md#multi-metadata-rescan)

カタログのポーリング中にデバイスが読み取れなくなった場合、参照実装は前回成功した取得結果を基準として保持し、復旧後に未配信の変更を返します。実行中の読み取りが失敗した場合も、権限の取り消しを優先します。 [ポーリングの復旧](../examples/sdk/tools-editing/README.md#multi-metadata-rescan)

閲覧版の手順では、カタログとプロジェクトの両改訂を保つCLAPの値のみの復元と、通知元デバイスのカタログ改訂だけを進めるメタデータまたはタイトルの通知を区別しています。 [ネイティブ通知の確認](../examples/sdk/tools-editing/README.md#clap-value-rescan)

CLAP試験は、ネイティブ値を正確に読み戻せないとき、確認済みの25.5%の型付き提案を拒否します。Previewでは公開範囲内の値として受け付けます。ネイティブ側の拒否後も、確定済みの25%のゲイン、改訂、状態バイト列、実行可能なUndoが保たれます。 [ネイティブ値の精度に関する試験](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

型付き提案の参照ホストは、1セッションの間、確定済みApplyの結果を保持します。Windowsでは両プラグイン形式が、認可された同一バイト列の再送に対して、Undo後も元の確定結果を返しました。同じIDで異なる提案バイト列を送ると競合になり、権限を取り消すと取得できません。最初のネイティブ書き込みを待機させた間に2つの要求が到着する試験でも、両アダプターはApplyを1回だけ確定し、Undoを1件保持しました。 [確定結果の取得例](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

参照ホストは、確定結果をローカルの呼び出し元の権限範囲ごとに分けます。WindowsのVST3・CLAPでは、同じ要求IDを独立して使えること、読み取り専用または権限を取り消した呼び出し元が拒否されること、両方の編集を正確にUndoできることを確認しました。権限範囲を表すハンドルは同じプロセス内でだけ有効です。 [呼び出し元の権限範囲の例](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

Pythonのパラメーター接続は、呼び出し元のアクセス権をProject Syncの購読に結び付けます。WindowsのVST3・CLAPでは、接続解除、購読の差し替え、プロジェクトの終了により古い経路の権限が失効することを確認しました。先に接続したクライアントを解除しても、もう一方の購読と確定結果は引き続き使えます。 [購読への接続例](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

VST3・CLAP・AUv3の参照クライアントは、デバイス照会、誤った対象の拒否、Preview、Apply、確定結果の取得、Undoを同じ即時数値変更の手順で試します。Windowsでは別プロセスとのJSONパイプも使い、ネイティブ値の読み戻し、対象外デバイスの状態保持、対象ごとのネイティブ書き込みが2回であることを確認しました。macOSでは、同一プロセスと別プロセスとのJSONパイプの両方で、Apply前、Apply後、Undo後に対象側ともう一方のPCMが期待値と一致しました。 [共通クライアントの再現試験](../../../../examples/sdk/tools-editing/immediate_parameter_replay.py) · [macOS AUv3の検証](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47579210436/job/145859536667)

ローカルJSONパイプのクライアントは返されたカタログを検証します。共通試験は、Apply、確定結果の再取得、Undoを通じて、両インスタンスのプロジェクト改訂と読み取り可能な値を照合します。WindowsのVST3・CLAPとJavaScriptの参照試験が通過しました。JavaScript試験は読み取り不可の項目が追加されたカタログを受け入れ、その値を漏らす応答や、もう一方の古い改訂を返す応答を拒否しました。macOSでも同じ照合を含むネイティブAUv3試験とMCP試験が通過しました。 [外部ホストのチェッカー](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [macOSの結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47623283800/job/145998982667)

即時編集のパイプチェッカーは、カタログを照会する前に、ホストが公開した提案機能から改訂1と型付き編集操作をSDKで交渉します。ローカル参照試験では、非対応の改訂、操作の欠落、異なる対象、前提機能の不足をカタログの読み取り前に拒否します。JavaScriptとWindowsのネイティブ試験モジュールは同じ照会に通過しました。macOSのCIでも、更新した外部試験とネイティブAUv3のケースが通過しました。 [操作の交渉と再現試験](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [macOSの結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47623560697/job/145999834785)

形式をまたぐ任意の即時編集プロファイルの草案はホスト側の契約を定義し、プラグイン形式への対応を示すにはネイティブの証跡を求めます。参照試験は、記載した試験モジュールの範囲でVST3・CLAP・AUv3を扱います。外部パイプチェッカーでは、2台のゲインの読み取りが可能で、そのうち1台だけに書き込める接続も試せます。Windowsでは、読み取り専用のCLAPがPreviewとApplyを拒否しても、確定結果の記録、改訂変更、ネイティブ書き込み、確認要求は発生せず、VST3の編集とUndoの間もCLAPの状態は完全に保持されました。macOSのCIでは、読み取り専用の1台を含むAUv3の2インスタンスで、Undo前後の両PCMが一致しました。外部チェッカーは交渉前にSDKでホストの機能宣言を検証し、不完全または大きすぎる応答、JSONの重複キー、JSONで許されない数値定数を拒否します。 [AUv3のネイティブ証跡](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47629092352/job/146017228033) 独立DAWでの実行は引き続き未検証です。 [形式をまたぐ即時編集プロファイル](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#cross-format-immediate-edit-profile) · [異なる書き込み権限の再現試験](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

参照セッション1つで、異なるネイティブプラグイン形式の2台のどちらにも即時編集を送れます。WindowsのVST3・CLAPとmacOSのAUv3・CLAPでは、各デバイスのPCMをそれぞれの参照サンプルと比較し、Preview、Apply、再送、Undoを通じて対象外デバイスの状態が完全に保たれることを確認しました。WindowsではローカルJSONパイプを介した試験も通過し、ホストの承認時とクライアントプロセス終了後にネイティブPCMを記録しました。macOSのJSONパイプ試験はCIに組み込まれています。 [混在形式のネイティブ試験](../../../../examples/sdk/tools-editing/check_mixed_native_parameter.py) · [macOS同一プロセス内の結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47651053669/job/146086954271)

WindowsのMCP標準入出力試験では、1つの接続に書き込み可能なVST3と表示できる読み取り専用のCLAPを割り当てました。読み取り専用側のPreviewとApplyは拒否され、確定結果は記録されません。VST3のApplyとUndo中も、CLAPのカタログ値とネイティブ状態は変わりませんでした。 [MCP参照試験](../../../../examples/sdk/tools-editing/check_parameter_mcp.py)

macOSのAUv3・CLAPの組み合わせは、JSONパイプでの即時編集試験と、独立したOSTFP保存試験に通過しました。保存試験はプロセスの再起動とUndoの後に各デバイスのPCMと保存先IDの安定性を確認しました。CIジョブは証跡を公開する前に、記録されたチェックポイントと試験モジュールの識別情報を再検証しました。 [macOSの保存試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47651632199/job/146088777144) · [保存の参照アダプター](../../../../examples/sdk/tools-editing/au_clap_checkpoint_adapter.py)

WindowsネイティブのMCP試験では、ホストがVST3のApplyとCLAPのUndoを確認している間に、書き込み権限を取り消しました。両方の操作が拒否され、再送しても確認は表示されません。拒否されたUndoより前に確定済みのCLAP編集はネイティブ状態を完全に保持し、両カタログは読み取り可能なままでした。 [MCP参照試験](../../../../examples/sdk/tools-editing/check_parameter_mcp.py)

保存対応の参照ホストはネイティブ側で変更を準備した後、チェックポイントを書き込む前に実効的な読み書き権限を再検査します。Windowsの実VST3・CLAPをMCPで試し、SQLiteのロールバックジャーナルとWALのどちらでも、準備中の権限取り消しを受けて編集を拒否し、ネイティブ状態を戻してOSTFPをバイト単位で保持しました。書き込み権限の回復後はUndoが完了しました。 [MCPでの保存試験](../../../../examples/sdk/tools-editing/check_parameter_mcp_saved.py)

Windowsのネイティブ保存試験では、Undoの計画が永続化された後、対応する保存の確定結果が記録される前にも書き込み権限を取り消します。独立したSQLite読み取り側で、その計画だけではUndoが確定していないことを確認します。プロジェクト改訂が同じなら、権限の回復後に同じ要求を確定でき、確定結果は準備済みの操作と一致します。 [MCPでの保存試験](../../../../examples/sdk/tools-editing/check_parameter_mcp_saved.py) · [Windows DELETE・WALの証跡](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47631180097/job/146023848553)

WindowsのVST3・CLAPをJSONパイプとMCPで試し、完了済みのUndoの結果を取得し直し、元のプロジェクト改訂と要求IDで再送しました。応答とプロジェクト改訂は最初のUndoと一致し、ホストは2回目の確認や書き込みを記録しませんでした。macOSのAUv3をJSONパイプで操作する試験でも同じUndoの再送が通過しました。 [MCPクライアントの再現試験](../../../../examples/sdk/tools-editing/check_parameter_mcp.py) · [macOS AUv3の検証](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47579490334/job/145860427208)

外部パイプチェッカーは呼び出し元が指定したホスト実行ファイルと引数を受け付けます。WindowsのVST3・CLAP試験では、意味IDによるゲインの自動検出と公開IDの明示指定を確認しました。別プロセスのJavaScriptホストはTypeScript SDKとメモリー上のゲインレンダーを使います。書き込みのたびに両方のFloat32 PCMが一致し、デバイスごとに2回の書き込みが記録されました。その間、Pythonクライアントは確定結果とUndoを確認しました。独立DAWの実音声と保存は別途検証が必要です。 [外部ホストの手順](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

JavaScriptホストのチェックポイント試験は、編集結果を公開する前に内部のJSONスナップショットを保存します。WindowsとmacOSで、ApplyとUndoの後に別プロセスでゲインとPCMを照合し、変更前の保存失敗、古い提案の拒否、セッションの終了による確定結果の失効を確認しました。チェッカーには外部アダプターのコマンドも指定でき、プロジェクトとパラメーターのIDを照会できます。WindowsではプロジェクトID、2つのゲインID、開始時の改訂を変えてこの経路を検証しました。 [チェックポイントの再現試験](../../../../examples/sdk/tools-editing/check_parameter_checkpoint.py) · [macOSでの検証](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47580689410/job/145864194431)

AUv3のチェックポイントアダプターは、外部チェッカーをSQLiteで保存するOSTFPにつなぎ、開き直すと新しいProject Syncセッションを開始します。保存成功後と再読込時にPCMを報告します。macOSではネイティブAUv3の2インスタンス、旧セッションの要求の拒否、OSTFPのバイト単位のUndoを検証しました。Windowsでは代替DSPで保存とプロトコルを検査し、保存失敗直後のPCMも直接比較しました。 [AUv3アダプター](../../../../examples/sdk/tools-editing/au_parameter_checkpoint_adapter.py) · [macOSのネイティブAUv3検証](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47581791624/job/145867670213)

Windowsでは実VST3・CLAPをSQLiteに保存したOSTFPで復元する試験も通過しました。ネイティブプローブはVST3のモノラルとCLAPの両チャンネルのFloat32レンダーを各4フレーム返します。外部チェッカーは再読込、Apply、Undoの後にPCMを照合しました。アダプターは保存拒否直後にPCMが変わらず、Undo後のOSTFPがバイト単位で一致することを確認しました。 [VST3・CLAPの保存アダプター](../../../../examples/sdk/tools-editing/vst3_clap_checkpoint_adapter.py)

チェックポイントチェッカーは全検査が通った後にJSONの証跡を書き出せます。WindowsでVST3・CLAPの記録済みプロトコル応答、PCM、ファイルの識別情報、ネイティブアダプターが報告したOSTFPの識別情報を照合しました。JavaScript試験のチェックポイントファイルの識別情報も確認しました。試験失敗時には新しい証跡を作らず、既存の証跡を保持します。 [チェックポイントの証跡チェッカー](../../../../examples/sdk/tools-editing/check_parameter_checkpoint.py)

オフラインで証跡を再検査する場合も、同じ試験の期待値を使い、ホストは起動しません。WindowsでVST3・CLAPとJavaScriptの証跡を照合し、要求、応答、PCM、チェックポイントの識別情報、工程順の変更や、照合用ファイルの不一致を拒否しました。macOSではネイティブAUv3の証跡出力を確認しました。 [macOSの証跡出力](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47582947717/job/145871365846)

厳格なチェックポイント証跡では、永続化する各工程の後に空でない保存ファイルがあり、保存失敗先にはチェックポイントがないことが必要です。OSTFPに直接保存する場合は、実ファイルの識別情報を最後に報告されたアーカイブの識別情報と照合します。WindowsではSQLiteに保存する実VST3・CLAPの証跡と、模擬証跡を使った直接保存ファイルのオフライン検証を確認しました。 [チェックポイントの再現試験](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

WindowsのネイティブVST3・CLAPアダプターは、ファイルへの直接保存でも実機試験を完了しました。隣接するSQLiteジャーナルと照合してからOSTFPファイルでプラグイン状態を復元し、改変されたアーカイブやジャーナルの欠落を拒否しました。この試験の書き込み元は1つで、独立DAWでの計測は未実施です。 [直接保存の再現試験](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

直接保存の試験モジュールは、保存先ファイルが記録された直前の版と完全に一致し、ジャーナルに現在の保存改訂の確定結果がある場合に、中断した書き出しを明示的な操作で再開できます。WindowsのVST3・CLAPで、Apply確定後の中断から復旧し、対象値の読み戻しと対象外デバイスのPCMが変わらないことを確認しました。個別試験では確定前の中断と無関係なバイト列の置換拒否も検証しました。 [復旧オプション](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

WindowsのネイティブUndo試験では、Undoをジャーナルで確定した後にファイル置換を中断します。明示的に復旧すると、両方のPCMと編集前のOSTFPがバイト単位で戻ります。新しいセッションは古い提案を拒否し、確定結果を取得できる範囲とUndo履歴を新しく開始します。 [Undo中断の再現試験](../../../../examples/sdk/tools-editing/test_direct_checkpoint_publication.py)

AUv3参照アダプターも同じ直接保存と復旧の操作を公開します。macOSのCIでAUv3の直接保存とUndo中断の試験が通過し、LinuxのCIでは両プラットフォームの直接保存の証跡をSQLiteの証跡とあわせて再検査しました。 [チェックポイントの結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47605368621)

書き込み元が1つの試験では、確定結果が未反映の一時ファイルと一致すれば、中断した初回保存も復旧できます。Windows・macOSのCIではプラグインの元のPCMが戻りました。一時ファイルが一致しない場合、保存が未確定の場合、初回保存が成功した後に保存ファイルを削除した場合は、復旧を拒否しました。 [初回保存のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47605665560)

外部チェックポイントの再現試験では、ホスト側のインスタンスごとに、読み書き可能なパーセント単位のゲインを公開パラメーターIDで選べます。Windowsでは、意味タグのないJavaScript試験モジュールと、明示的なIDを指定したネイティブVST3・CLAPを対象に、実行時検査とオフライン再検査を確認しました。値の入れ替えと、指定したインスタンスの範囲外のIDは拒否されました。 [外部チェックポイントの再現試験](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

型付き編集の保存参照試験は、動作中のデバイスの数値を1つ変更し、ネイティブ状態をOSTFPに保存してからProject Syncビューを公開します。WindowsのVST3とCLAPの両方で、購読側から読める保存済みゲインとUndo後のZIPの完全一致を確認しました。プレビュー、拒否、確定結果の再取得では新しい通知は出ません。 [保存付き編集の例](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

Tools編集の4言語ガイドに、参照編集と外部DAW向けの9段階の手順を記載しています。閲覧版の生成では証跡のフィールド名とサンプルコマンドを4言語で共通に保ちます。チェッカーの試験は試験用アダプターで証跡の対象範囲と保存済みプロジェクトを確認します。独立DAWでの結果には、実際のホストでの試験が必要です。 [外部DAWの手順](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

WindowsのSQLite参照試験では、ネイティブVST3の記述子・要求・提案を保存し、確定した編集と照合できる。同じ手順で状態付きVST3と単一ノート選択も検査できる。 [外部DAWの検証手順](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

Project Syncの証拠は、DAWが作成した既存のエクスポートディレクトリからも取り込める。チェッカーは同じ試験入力でトレース、保存済みOSTFP、採取した通信データを検証し、報告に取り込み方式を記録する。 [外部DAWの検証手順](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

Editing Profileの検証ツールは要求、提案、保存済みプロジェクト、再読込したスコア、最終出力を保持できる。オフライン検証では保存したバイト列のハッシュを照合し、ファイルから編集内容と最終状態を再確認する。 [外部アダプターの検証記録](../examples/sdk/tools-editing/README.md#run-a-third-party-host-adapter)

Editing Profileの検証ツールは、実行時とオフラインで試験ケースごとの期待する要求と提案を確認する。ノートの順序と選択、絶対Source Tick、和声範囲の境界、意図的に無効な提案を照合する。

Editing Profileの任意のプレビュー試験では、有効な候補を期待する編集結果と照合し、取り消しまで保存済みプロジェクトと報告されたTool編集のUndo件数が維持されることを確認する。CoreとOSTFPの両方を対象とする。

Editing Profileの任意試験では、プレビュー候補と保存状態を適用前に記録し、保存・再読込とUndoを検証する。適用とUndoの件数とは別に、プレビュー中のUndo件数を試験開始時と比較する。

SDK配布のCIではLinux、Windows、macOSでEditing Profileの標準入出力と両方のプレビューを検証する。別のLinuxジョブが3環境すべてのレポートと出力をオフラインで照合する。

事前宣言を使う任意の参考試験では、両ホストが未宣言の操作を追加した実行時記述子を拒否してから、提案の要求を止める。別の対照試験では正当な絞り込み後も適用・Undoが可能であることを確認する。

Editing Profileの事前照合例は、任意で実行時能力を絞り込む案を評価できる。Toolを起動せずに、追加されたリビジョン・操作と対象の組、緩和されたホスト要件、重複する組を検出する。

Editing Profileの標準入出力の検証では、リビジョン1に対応する事前の宣言と、その対応を外した実行時の記述子を保存する。両参照ホストは編集要求を送らず、CoreとOSTFPのプロジェクト、およびUndoを保持する。

Editing Profileの事前照合例は、ホストもToolも起動せずに保存した能力JSONを読み取る。選択した操作をリビジョン1で評価し、記録済みの実行時記述子と比較できる。

Editing Profileの標準入出力の証跡は実際のdescribe応答を保存できる。オフライン再検証は応答のバイト列を照合し、要求した編集が成立する条件だったかを判定する。

標準入出力のEditing Profile試験は、構造が不正なTool記述子を単体CoreとOSTFPの編集前に拒否する。両参照ホストが同じ構造化診断を返し、プロジェクトのバイト列とUndoを保持する。

Editing Profileの比較ツールは、2つの標準入出力の保存済み記録をそれぞれ検証し、両方の参照ホストでJSON要求・提案、保存した曲データ、Undoの結果を比較する。

Editing Profileの検証は、利用者が指定したローカルToolのスクリプトを2つの参照ホストで実行できる。参照ホストとは別にスクリプトとインタープリターの識別情報を記録し、オフラインで照合できる。

Editing Profileの検証ではJavaScript製Toolに加え、Python製Toolを起動できる。同じJavaScriptとPythonの参照ホストで、両Toolの能力合意、プレビュー、Apply、保存、Undoを確認する。

Editing Profileの標準入出力の検証は共通リビジョンがないToolと、操作の対象が合わないToolを試す。両参照ホストは単体CoreとOSTFPで編集要求を送らず、プロジェクトのバイト列とUndoを保持する。

Editing Profileの標準入出力の証跡は、インタープリターの実行ファイルに加えて起動スクリプトも識別できる。配布ジョブの再検証では、Python参照アダプターのスクリプトを記録済みのハッシュと照合する。

標準入出力のEditing Profile検証は、外部アダプターに試験用Toolの入口を渡せる。SDK配布CIは、この入口を使うPython参照アダプターを起動し、保存済みプロジェクトとUndoの観測をオフライン再検証のために保持する。

標準入出力の任意試験では、Tool編集を保存して再読込した後に競合する別のプロジェクトを保存する。古いUndoから新しいプロジェクトと報告されたUndo件数を保持できるか照合する。移植可能なCIの試験ではCoreとOSTFPを対象とする。

標準入出力のPython参照アダプターはSQLiteにプロジェクトを保存できる。プレビュー中の保存改訂を読み取り、適用とUndoでは改訂を照合してから置き換える。最終チェックポイントは2ホストで比較するために出力する。

移植可能なSQLite参照試験では、閉じたデータベースの証跡を任意で検証できる。実行時とオフライン再検証で、最終改訂、プロジェクトの正確なバイト列、維持された別プロジェクトを確認する。各CI環境はアップロード前に保持ファイルを再検証する。

編集証跡チェッカーはNode.jsの参照ホストをアダプターとして利用できます。Windowsでは、ネイティブVST3の30ケース、3段階のUndo深度、期待される出力を照合しました。レポートには参照ビルドの識別情報が含まれます。 [参照アダプターのコマンド](../examples/sdk/tools-editing/README.md#check-the-adapter-command-with-the-reference-host)

Windowsの両形式で、別プロセスのSQLite書き込みが先にチェックポイントを確定する競合を試しました。競合で拒否された型付き編集はライブ状態を元に戻し、通知も実行可能なUndoも作りません。参照ホストは先に確定した次の改訂を再読込して保存値を一度だけ公開し、新しい編集とZIPを完全に戻すUndoを受け付けます。複数の改訂を取りこぼした場合は、開き直す必要があります。 [保存競合後に読み直す例](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

保存付きの型付きApplyでは、意図的に失ったSQLiteの応答の代わりに、該当するチェックポイントの確定結果を取得します。WindowsのVST3とCLAPで、確定した試行について書き込みと改訂の公開がそれぞれ1回であることを確認しました。確定前の中断ではネイティブ状態を戻し、Undoや通知は作りません。 [保存結果の復旧例](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

保存付きの型付きUndoも、該当する確定結果で同じように復旧します。WindowsのVST3とCLAPで、Undoの保存応答が失われた後も、復元結果の公開が1回であり、元のApplyと保存済みUndoの確定結果を両方取得できることを確認しました。別プロセスはチェックポイントを追加で書き込まずにUndoの改訂を取得します。 [Undoの確定結果の復旧例](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

別プロセスのSQLite書き込みで新しい保存が確定した後、過去のApplyの結果を取得し直すケースも、Windowsの両形式で確認しました。新しいZIPを保持し、古い通知は送らず、次のプレビューまたは編集の前にプロジェクトの再読込を求めます。 [後続保存が確定した場合の例](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

新しいVST3とCLAPのプロセスがSQLite改訂8を開き直し、ビュー改訂1のProject Syncインスタンスを新たに開始して、SQLite改訂9と10へ保存を続けます。再読込したホストは旧インスタンス宛ての提案を拒否し、Undoで再読込時のアーカイブをバイト単位で戻します。 [再読込の例](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

型付き編集の保存チェッカーは、VST3・CLAPのチェックポイントアーカイブをJavaScriptで再検査します。デバイスごとに、Pythonが実行した17工程とJavaScript側で、アーカイブの識別情報、パラメーター値、ビューの改訂、通知の結果が一致しました。再読込後の新しい接続も確認範囲に含まれます。 [言語間の再現試験](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

WindowsのネイティブVST3 Project Syncプローブは、型付き編集の17工程ごとに両言語のビューのバイト列を再生します。動作中の2つの試験用Toolは、再読込時に購読を差し替え、終了した購読からの通知や、要求した改訂より古い応答を拒否します。重複や拒否の要求で追加のスナップショットは読み取りません。 [型付き編集のネイティブ保存試験](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

保存済みスコアと音声素材を含むプロジェクトの例では、ネイティブVST3 Project Syncプローブを使い、JavaScriptとPythonの参照ホストが記録したビューを比較します。Windowsで、独立した再読込時の新規購読、アーカイブとWAVの保持、終了した購読の権限の拒否を確認しました。 [ネイティブProject Syncのビルドと再現試験](../examples/sdk/tools-editing/README.md#verify-the-native-project-sync-binding)

音声素材を含む保存プロジェクトの再現試験では、Undo後に遅れて到着した応答、権限範囲内のビュー作成が失敗した後の再試行、ベロシティ編集へ分岐したプロジェクトを両SDKで開き直す手順を記録しています。参照試験は、復元したチェックポイントの完全一致と、再読込時に新しい購読ごとにビューを1回だけ取得することを確認します。 [復旧と再読込](../examples/sdk/tools-editing/README.md#handle-delayed-notifications-and-retry-undo)

WindowsのCLAPスイッチ試験は、動作中の真偽値パラメーターについて両SDKの判定を確認します。確定した編集でステレオ出力がミュートになります。Undoは元のバイト列とサンプルを復元し、新規インスタンスは保存済みのミュート状態を開きます。 [真偽値の再現試験](../examples/sdk/tools-editing/README.md#apply-and-undo-a-boolean-clap-switch)

WindowsのVST3スイッチ試験は同じ真偽値の提案を使い、モノラルの音声を確認します。クラスの識別情報とバイナリー状態はVST3固有です。 [2形式の真偽値の再現試験](../examples/sdk/tools-editing/README.md#apply-and-undo-a-boolean-clap-switch)

WindowsのCLAPとVST3の選択肢試験は、共通の3つの安定IDを各ネイティブ列挙値に対応づけます。両SDKで判定を検査し、ネイティブプローブでCLAPのステレオ出力、VST3のモノラル出力、Undo、保存状態の復元を確認します。 [選択肢の再現試験](../examples/sdk/tools-editing/README.md#apply-and-undo-a-clap-choice)

真偽値と選択肢の試験では、4言語の閲覧版に同じ実行コマンド、VST3のビルドフラグ、固定の提案IDを掲載しています。Windowsでは保存済みのスイッチを復元した後のゲインがゼロになり、保存済みの選択肢を復元した後は200%になることを確認しました。 [各言語版の試験手順](../examples/sdk/tools-editing/README.md#apply-and-undo-a-boolean-clap-switch)

両SDKは、ホストが発行したレンダーブロック用の型付きステップオートメーションを検証します。共通の26ケースは、オフセット、改訂、ブロック識別子、書き込み権限から独立したオートメーション権限を確認します。検査はネイティブ処理へ渡す前に行います。 [オートメーション提案](../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

CLAPゲイン試験では、確認済みの2点の変更計画を4フレームのステレオブロックへ渡し、サンプルオフセットと最終ゲインを照合します。参照試験では、権限取り消し済み、使用済みブロック、古いネイティブゲインの場合も検査します。 [ネイティブオートメーション試験](../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

VST3のオートメーション試験は、検証済みの同じ計画をネイティブのパラメーターキューに渡し、CLAPの左チャンネルと一致することを確認します。プローブは前のブロックから保持したゲインも照合し、後続の点が無効なら出力を変更する前に拒否します。独立したプラグインとホストでのネイティブ動作は未検証です。 [2形式のオートメーション試験](../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

保存レーンの試験は、両SDKで同じOSTFPを開き直し、ネイティブデバイスIDごとに正規化したステップ値を評価し、テンポ変更をまたいだ正確なフレーム位置を計算します。アダプターは各ネイティブ試験モジュールで同じゲイン計画を生成します。ブロック終端の点はそのブロックに含めず、丸めで同じフレームに重なる点は拒否します。 [保存レーンの再現試験](../examples/sdk/tools-editing/README.md#render-a-saved-device-automation-lane)

両SDKは未使用のSource Tickに正規化した点を1つ挿入し、既存の点と無関係のパッケージ内ファイルのバイト列を保持します。Windowsではサンプルフレーム2に挿入した値、CLAPのレーンが変わらないこと、保存競合の前後でUndoが元の状態を正確に復元することを確認しました。 [挿入の例](../examples/sdk/tools-editing/README.md#insert-a-saved-device-automation-point)

両SDKは既存の数値デバイスのステップ点を1つ削除し、前後のJSONトークンを保持します。WindowsのVST3とCLAPは削除後も直前のゲインを保持し、Undoは元のZIPとVST3の出力音を復元します。レーンの最後の1点を削除しようとすると書き込み側が拒否します。 [削除の例](../examples/sdk/tools-editing/README.md#remove-a-saved-device-automation-point)

WindowsのVST3 Tool試験では、保存済みの点を削除する機能を交渉し、両SDKと同じ対象範囲の提案を返します。同時に点を変更する要求が先に確定すると、確認済みの削除提案は適用できません。新しい削除提案は確定でき、Undoは先に確定したZIPを完全に復元します。 [削除提案の再現試験](../examples/sdk/tools-editing/README.md#request-removal-of-a-saved-device-point)

両SDKとWindowsの2つのVST3 Tool試験モジュールで、点の削除に関する12の永続チェックポイントを通じて、許可範囲内の点のビューを再現しました。Previewや拒否された提案では追加のスナップショットを読みませんでした。 [削除時の同期試験](../examples/sdk/tools-editing/README.md#sync-removal-of-a-saved-device-point)

Windowsの保存済みオートメーションチェッカーは、オートメーション対応のVST3ゲイン試験モジュールとCLAPゲインモジュールを使い、必要に応じてVST3ネイティブ提案とProject Syncのプローブも使います。4言語の閲覧版は同じコマンドを掲載し、ライブ音声、保存済みZIP、購読側のビューを区別します。 [保存済みオートメーションのガイド](../examples/sdk/tools-editing/README.md#edit-and-undo-a-saved-device-automation-point)

保存済みポイントへの挿入試験は、専用のホスト機能を交渉し、固定したZIPで対象Tickが空いていることを求めます。TypeScriptとPythonはバイト単位で同じ提案を生成します。別のSQLite書き込みが同じTickに先に確定すると、競合に負けた挿入操作にUndoは作られず、そのTickへの新しい挿入要求も拒否されます。 [挿入提案の再現試験](../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)

WindowsのVST3 Tool試験モジュールは挿入機能を公開し、両SDKとバイト単位で同じ範囲付き提案を返します。参照ホストは、このネイティブ提案をSQLiteでの確定、競合、Undoの試験に使います。Toolは無関係のレーンや既存点の置換を指定する文脈を拒否します。 [ネイティブ挿入提案](../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)

両SDKは、保存済みレーンへの挿入で、確定した場合と変更されなかった場合を含む13工程を再現します。Windows上の2つのVST3 Toolが同じ権限範囲のビューを読み、Undo後に点が空いていることと、同じTickで先に確定した保存値を確認します。拒否された提案と重複通知で追加の読み取りは発生しません。 [挿入時の同期試験](../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)

同じ試験では両SDKで5つのブロック開始位置を比較し、前区間から引き継いだゲイン、開始境界の変更点、イベントのない区間を確認します。最初の区間はネイティブ試験モジュールでレンダーします。 [ブロックの比較](../examples/sdk/tools-editing/README.md#render-a-saved-device-automation-lane)

隣接区間の試験は、各形式について同じネイティブインスタンスで3ブロックをレンダーし、プロセッサーが実際に引き継いだ値を照合します。境界イベント、イベントのないブロック、第2ブロックで古いゲインを拒否するケースを含みます。 [隣接する区間](../examples/sdk/tools-editing/README.md#render-a-saved-device-automation-lane)

Windowsの保存レーン再生試験は、用意したゲイン50%の状態を新規インスタンスで復元してから、サンプル2を起点に再生するケースも扱います。両形式で音声を照合し、未準備・古い・別の形式の状態をレンダー前に拒否します。確認範囲は過去の信号に依存しない試験用ゲインです。 [再生位置を移動する試験](../examples/sdk/tools-editing/README.md#render-a-saved-device-automation-lane)

4言語の閲覧版では、提案の時間軸とネイティブ音声のサンプル時間軸の違い、Source Tick 2でのテンポ変更、保存レーンの途中から再生する手順を説明しています。 [オートメーションの手順](../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

TypeScriptとPythonは、既存の数値デバイスのステップ点の変更を準備できます。参照試験では、他のパッケージ内ファイルがバイト単位で変わらないこと、ネイティブ出力が更新されること、確定値の読み戻し、別プロセスからのUndoで元のバイト列に戻ることを確認します。 [保存済みの点を編集するAPIと例](../sdk/API_REFERENCE.md#replace-a-saved-device-automation-point)

保存済みの点の参照編集では、永続化する操作を別途交渉し、エンコーダーのバイト列を比較します。現在の権限と改訂を確認し、チェックポイントの保存競合も試します。条件付きの確定とUndoはPythonホストが管理します。 [保存操作の交渉](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#negotiating-a-persisted-edit)

両SDKのProject Sync参照試験は、SQLiteで確定したチェックポイントから許可範囲内の保存済みの点をビューとして再生します。エディターはCLAPの選択を維持しながらVST3の点を裏で更新し、そのビューの権限を取り消せます。確定とUndoは通知を送り、競合で拒否された編集は追加の通知を送りません。 [保存済みの点の同期](../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

Windowsの参照コマンドは、VST3ネイティブ提案のプローブとProject Syncのプローブを一緒に実行します。4言語の閲覧版では、保存した改訂とゲインを、観測したProject Syncの通知と区別して示します。 [同時に検証するコマンド](../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

WindowsのVST3 ABIプローブは、保存済みの点に関する各SDKの7工程の証跡を2つのToolインスタンスで再生します。ビューのバイト列、対象範囲の失効、遅延応答、スナップショット読み取り回数を照合します。 [ネイティブでの保存点同期](../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

Windowsのプロファイル試験モジュールは、共通VST3 Tool ABIを通じて保存付き編集の提案を生成します。応答は両SDKのエンコーダー出力と一致し、ホストの保存、音声、Undoの試験に使われます。 [VST3提案の再現試験](../examples/sdk/tools-editing/README.md#request-a-saved-point-edit-from-vst3)

保存済みの点の試験は、競合したCLAP側の保存が確定した後と、バイト単位で復元するUndoの後にネイティブ提案を取り直します。両SDKで、確定・拒否を含む7つの状態を比較し、ネイティブ出力で別のレーンが保持されたことを確認します。 [改訂と音声の比較](../examples/sdk/tools-editing/README.md#request-a-saved-point-edit-from-vst3)

WindowsのVST3プローブは、各SDKの独立した7工程の更新証跡を再生します。競合と古い要求の再送では追加のスナップショットを読みません。改訂2から5の確定に応じて2つのToolインスタンスが更新されます。 [ネイティブの競合・更新試験](../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

SDK 0.5.0では、Core 6.0.0の有限の演奏順検索で、トラックごとの固定演奏と明示的な無音を扱えます。未解決のopen Part、未指定トラック、Clip Choicesを含む照会で返る診断と、対応する言語・版を記載しています。 [API契約](../sdk/API_REFERENCE.md#read-a-finite-visit-note-window) · [スコアと図解](../../../guides/ja/score.md#visit-parts)

SDK 0.4.0のTypeScript/JavaScript・Pythonは、Core 6.0.0の固定・有限プランで、演奏位置に重なるノートを元ノートに対応づけます。Visit別Comp、明示的な無音、連続するSectionとカットを扱います。Part別の実現方式、Clip Choices、ライブ演奏、外部エンジン、C++・Rustの同等APIは継続課題です。 [範囲と診断](../sdk/API_REFERENCE.md#read-a-finite-visit-note-window)

公開APIは、言語ごとの目的別索引から探せます。図は選択区間、発音、ベロシティ、コード、テンポ、PCMの変化を示します。 [SDK 0.3.0の目的別APIリファレンス](../../../../sdk/reference/README.ja.md)

SDK 0.3.0のTypeScript・Pythonは、単体Core 6.0.0の保存済みノートをSource Tickで抽出します。共通スコアで24ケースを検証しています。C++とRustのプレビューには、それぞれ独立した対応範囲があります。 [言語別API](../../../../sdk/reference/README.ja.md) · [契約](../sdk/API_REFERENCE.md#read-a-core-note-window)

SDK 0.2.0の両言語は、単体Lite 1.0.0で指定区間に重なるノートを取得します。曲全体を上限付きで展開し、Source Tickの開始・終了、クリップID、ノートID、MIDIピッチ、任意のベロシティを返します。Coreの複数トラック、Compの選択、演奏順はこの対応範囲外です。 [図解](../../../guides/ja/score.md#note-window) · [API](../sdk/API_REFERENCE.md#read-a-lite-note-window)

6.0のDistributed Session 0.8、Generation 1.2.0、Reproducibility 1.1.0の読込では、役割・版・Scoreとの結合、生成のアクティブIDと素材宣言、Snapshotの権限者、明示的な素材束縛を確認します。両Validatorの `--auto` と `--candidate` は新しい役割の組み合わせを開き、履歴のない生成用ZIPの音楽状態と再現性の参照グラフを確認します。全イベントを適用するセッションエンジン、生成モデルの実行、全主張の実測は、この読込試験の確認範囲外です。 [独立した作成例](../../../../examples/sdk/full_companions.py)

Generation Contextの宣言またはスナップショットの検査が失敗したときは、特定できた同梱文書とJSON Pointerを返す。 [生成スナップショットの診断例](../examples/sdk/validator-diagnostics.ja.md#generation-context-validation)

C++・Rustの開発プレビューでは、単体Core 5.4.0と6.0.0のリソースを識別できます。ホストはユーザーが指定した録音を保存済みのダイジェストと照合し、ダイジェストがなければ実測した識別情報を保持できます。 [C++](../sdk/cpp/README.md) · [Rust](../sdk/rust/README.md)

JavaScriptとPythonの開発版SDKは、Portable DSP 1.0.0と1.1.0の固定tanhサチュレーションをレンダーします。11の参照ケースは両版を対象に、伝達曲線、ステレオのチャンネル分離、ドライ・ウェットのミックス、一部フレームの処理を確認します。この処理はオートメーションとオーバーサンプリングを扱いません。 [PCM](../../../guides/ja/audio.md#soft-saturation) · [JSON](../../../../sdk/fixtures/serial-tanh.json)

TypeScript/JavaScript・Pythonの開発版SDKは、Portable DSP 1.0.0と1.1.0の直列グラフで固定の正規化バイクアッドをレンダーします。共通試験ではインパルス、ステレオ、サブノーマル値、数値異常を対象に、両版のfloat64出力を厳密に比較します。 [インパルス応答](../../../guides/ja/audio.md#biquad) · [API](../sdk/API_REFERENCE.md#render-a-serial-portable-dsp-graph)

両SDKのRendering入口から既存の直列PCMレンダーを呼べる。FIRの例では、隔離インストールしたnpmとwheelから機能別インポートを使い、同じインパルス応答を再現する。 [Renderingの機能別入口](../sdk/API_ARCHITECTURE.ja.md#rendering-entry-points)

同じ直列レンダラーは両プロファイルで、チャンネル間で共有するインラインカーネルを使ったFIR畳み込みに対応します。共通試験ではfloat64出力の完全一致、タップ順、インターリーブされた各チャンネルの履歴、処理上限の境界を確認します。 [FIRのインパルス応答](../../../guides/ja/audio.md#inline-fir) · [テストベクトル](../../../../sdk/fixtures/serial-inline-fir.json)

直列レンダラーは両プロファイルで、OSTFPを介して紐付けた有限のbinary64値から成るFIRリソースにも対応します。レンダー前に、宣言された種類、係数の個数、実ファイルのバイト列を確認します。 [リソースの紐付け](../../../guides/ja/audio.md#resource-fir) · [テストベクトル](../../../../sdk/fixtures/serial-resource-fir.json)

両プロファイルは、内容を固定したProduction SessionでaudioSource素材に紐付けたPCM16 WAVの範囲も処理できます。レンダラーは畳み込み前にサンプルレート、チャンネルの対応、読み取り可能なフレーム数を検査します。 [WAVの範囲を示す図](../../../guides/ja/audio.md#wav-fir) · [テストベクトル](../../../../sdk/fixtures/serial-wav-fir.json)

WAVを係数に使うFIRの例は、`--candidate` で6.0候補OSTFPを明示的に開けます。Windowsでは、元の5.4 OSTFP、候補版、5.4互換出力のすべてで、両SDKがテールを含む同一のFloat64サンプルを返しました。別のパラメーター付きフィードバックグラフは、両レンダラーが `SDK.UNSUPPORTED_FORMAT` と診断しました。 [5.4互換出力と再生](../../../guides/ja/audio.md#wav-fir-projection)

両プロファイルは、PCM24のパック形式のWAV範囲を読み込めます。拡張形式では有効ビット数がコンテナ幅と等しいものを含みます。試験ではPCM16とPCM24の等価な応答、符号付きの最大値と最小値、非対応の有効ビット幅を確認します。 [PCM24の例](../../../guides/ja/audio.md#wav24-fir) · [テストベクトル](../../../../sdk/fixtures/serial-wav24-fir.json)

両プロファイルは、符号付き整数PCM32のWAV範囲を読み込めます。サンプルでは、等価なPCM16・PCM24・PCM32の範囲を比較し、符号付きPCM32の最小値と最大値を示します。 [PCM32の例](../../../guides/ja/audio.md#wav32-fir) · [テストベクトル](../../../../sdk/fixtures/serial-wav32-fir.json)

両FIRレンダラーは、従来形式または拡張形式のメタデータを持つ、有限のIEEE Float32値から成るWAV範囲も読み込みます。振幅が1を超える値と、選んだオフセットにある非有限値を検査します。 [Float32の例](../../../guides/ja/audio.md#float32-fir) · [テストベクトル](../../../../sdk/fixtures/serial-wav-float-fir.json)

音声素材を使うFIRの経路は、符号なしPCM8 WAVも読み込みます。サンプルでは符号なし値のバイアス、2チャンネルで共有するモノラルカーネル、データチャンクが奇数バイトのときに付くRIFFの埋め合わせバイトの扱いを確認します。 [PCM8の例](../../../guides/ja/audio.md#pcm8-fir) · [テストベクトル](../../../../sdk/fixtures/serial-wav8-fir.json)

直列レンダラーは、フレームごとに1つのサンプルピークリミッターのゲインを全チャンネルへ適用します。共通テストベクトルは、先読みなし、リリース、ゲインと遅延の組み合わせ、数値異常後も完全なフレームだけを返すことを検証します。 [Portable DSP](../../../guides/ja/audio.md#sample-peak-limiter)

上限内の正の先読みを使い、全チャンネル共通のサンプルピークリミッターでレンダーできます。

入力信号を検出に使い、設定が固定されたチャンネル連動コンプレッサーでレンダーできます。 [Portable DSP](../../../guides/ja/audio.md#linked-compressor)

ストリーミングでDC成分を除去する一次ハイパスを設計し、インストール済みのC++ Biquadで処理できます。 [独立Portable DSP](../sdk/portable-dsp/README.md#streaming-dc-block)

単体C++のヒープ試験は、Delay準備中の割り当てと解放を確認し、処理スレッドで準備済みのゲイン、Delay、biquad、FIR、コンプレッサー、先読みリミッター、正弦波ボイスプールを検査します。 [単体ビルドと試験](../sdk/portable-dsp/README.md#build-and-run)

独立Portable DSPのC++ライブラリと共有C ABIのプレビューでは、中心周波数、Q、正負のdBゲインからベルEQも設計できます。単体のPythonサンプルは、返された係数をインストール済みCライブラリで適用します。Windowsでは中心周波数の応答、0 dBでの正確なバイパス係数、無効な設計入力の処理、ブロックサイズに依存しないFloat32出力を確認しました。 [ピーキングEQの例](../sdk/portable-dsp/README.md#boost-or-cut-one-frequency-band)

独立ライブラリのC++と共有Cプレビューでは、中心周波数とQからノッチフィルターも設計できます。WindowsでPythonの利用例を60 Hzと120 Hzの合成トーンで検証しました。応答が安定した後のゲインは、それぞれ−153.6281 dBと−0.0765 dBでした。処理ブロックサイズを変えてもFloat32出力は一致しました。 [ノッチフィルターの例](../sdk/portable-dsp/README.md#remove-a-narrow-tone-with-a-notch-filter)

単体PCM16 WAVのCLIと任意のローカルMCPアダプターでも、このノッチフィルターを使えます。Windowsの48 kHzステレオ試験では、安定後の60 HzチャンネルのRMSが75 dBを超えて低下し、120 Hzチャンネルの変化は−0.076 dBでした。ブロックサイズを変えても、CLIとMCPのWAVはバイト単位で一致しました。インストール済みDLLにノッチ設計のエントリーポイントがない場合、MCPは操作を公開しませんでした。 [WAVとMCPの例](../sdk/portable-dsp/README.md#apply-the-notch-to-a-wav-or-over-local-mcp)

OSTFPでの比較例は、単体ライブラリで設計したノッチ係数を既存のSerial Biquadに保存できます。Windowsでは両SDKのFloat64レンダーが一致し、Float32に丸めると単体C ABIの結果にも一致しました。両Validatorの診断件数はゼロでした。 [OSTFPでの比較](../sdk/portable-dsp/README.md#peaking-eq-biquad-project)

単体C++ライブラリとC ABIのプレビューでは、中心周波数とQからピークゲインが1のバンドパスも設計できます。Windowsのネイティブ試験は直流とナイキスト周波数で応答がゼロであることを検証し、Pythonの利用例は1200 Hzの通過、6000 Hzの減衰、ブロックサイズを変えても出力が一致することを確認しました。WindowsではPCM16 WAVのCLIとローカルMCPの出力がバイト単位で一致し、1200 Hzで0.000 dB、6000 Hzで−28.099 dBでした。ライブラリに新しい設計関数がなければMCPはこの操作を公開しません。 [バンドパスの例](../sdk/portable-dsp/README.md#isolate-a-frequency-band) · [WAVとMCP](../sdk/portable-dsp/README.md#apply-the-band-pass-to-a-wav-or-over-local-mcp)

OSTFPでの比較例は、1200 Hz・Q 5で設計した係数もSerial Biquadに保存します。Windowsでは両SDKのFloat64出力が一致し、Float32に丸めた結果は単体C ABIとも一致しました。両Validatorの診断件数はゼロでした。 [バンドパスのOSTFP例](../sdk/portable-dsp/README.md#band-pass-biquad-project)

ベルEQ、ノッチ、バンドパスのWAVコマンドとローカルMCP操作は、パック形式のPCM24も受け付け、入力のビット幅を保持して `sampleBits: 24` を返します。Windowsのモノラル試験では、バンドパス出力がCLIとMCPでバイト単位で一致すること、PCM16の量子化刻みより小さい入力、奇数長RIFFの埋め合わせ、ゲイン0のバイパス、ノッチの減衰、切り詰められた出力を書き出さないことを検証しました。 [WAVでの使い方](../sdk/portable-dsp/README.md#apply-the-band-pass-to-a-wav-or-over-local-mcp)

ハイパスとローパスのWAV CLI・MCP操作も、パック形式のPCM24を保持します。Windowsのステレオ試験は、ブロックサイズを変えても同じ出力になることを確認しました。PCM16の量子化刻みより小さい正負のDC成分は、ローパスでは保持され、ハイパスでは除去されました。 [カットオフフィルターをWAVに使う](../sdk/portable-dsp/README.md#apply-a-low-pass-to-a-pcm16-or-pcm24-wav)

Python 3.12以降では、単体WAV用の5つのフィルターが、32ビットコンテナに24有効ビットを格納した拡張PCMを受け付け、パック形式のPCM24を書き出します。Windowsのバンドパス試験では、CLIとMCPの両方で、等価なパック形式の入力の出力と一致しました。全ビットを使うPCM32、未使用ビットが0でない入力、途中で切れた入力は拒否し、出力を公開しませんでした。 [24-in-32 WAV入力](../sdk/portable-dsp/README.md#filter-24-bit-recordings-stored-in-a-32-bit-wav)

フィルターと単体WAVのMCPアダプターは、任意のツールメタデータで入出力のエンコード情報を公開します。Windowsのプロトコル試験は、パック形式、入力専用の24-in-32形式、読み取り専用の検査操作のメタデータを照合しました。 [WAVの対応形式を取得する](../sdk/portable-dsp/README.md#discover-input-and-output-wav-formats)

単体PCM16 WAVとローカルMCPは同じ設計を適用でき、指定した中心周波数、Q、ゲインを返します。Windowsで1200 Hzの+6.000 dBと6000 Hzの+0.241 dBを測定し、ブロックサイズが異なってもCLIとMCPの出力がバイト単位で一致することを確認しました。インストール済みCライブラリが設計関数と処理関数の両方を公開する場合に限り、アダプターはEQを公開します。 [WAVのEQとMCP](../sdk/portable-dsp/README.md#apply-a-bell-eq-to-a-pcm16-wav)

ネイティブの正規化係数を既存のOSTF文書の `biquad` ノードで再利用できます。Windowsでは同じ有限値の入力に対し、両SDKのFloat64バイト列が一致し、Float32に丸めたバイト列は独立ランタイムとも一致しました。 [プロジェクト内Biquadとの比較](../sdk/portable-dsp/README.md#high-pass-biquad-project)

同じプロジェクト比較では、ネイティブで設計したベルEQを既存の `biquad` ノードに保存し、両SDKで開き直します。WindowsではValidatorの診断がゼロで、直列Float64出力が両SDKで一致し、独立ネイティブランタイムとはFloat32バイト列が一致しました。この試験で、中心の1200 Hzに+6.000 dB、6000 Hzに+0.241 dBを測定しました。 [ピーキングEQのプロジェクト例](../sdk/portable-dsp/README.md#peaking-eq-biquad-project)

4言語の閲覧版は、同じハイパスについて、C ABIの準備、Pythonでの処理、WAVコマンド、ローカルMCPの要求、実測したPCM16の範囲を掲載しています。 [閲覧ガイド](../sdk/portable-dsp/README.md#streaming-dc-block)

承認済みの最初のSDK実装では、TypeScript/JavaScriptとPythonが単体Core 6.0.0で4小節のハーモニーをオフライン生成します。同じ候補検査は呼び出し元が指定したProviderを受け付け、確認用の別スコアを作成できます。既存OSTFPの範囲付き編集は、2つの入力の識別情報を照合し、互換性のあるProduction Sessionの参照を更新して添付を保持します。外部AIとの実通信は別の開発項目です。 [オフラインHarmonyのAPIと例](../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

Harmonyの4小節生成には、選択範囲に適用される3/4・4/4・6/8の拍子を使う。選択範囲の前後には別の拍子を置ける。CoreとOSTFPへ反映するときにテンポと拍子の宣言を保持する。

両SDKはHarmony、Melody、Bass、Rhythm、Phraseの小節境界を、有効な拍子の変更位置からSource Tickで求めます。保存した `timeline.barOrigin` は表示上の小節番号に反映され、生成結果をスコアに反映するときも保持されます。480 PPQの3パートの例では、4/4のイントロに続くTick 1920から3360までの6/8の小節を使います。

`offline-harmony-3-4` はSource Tick 0に固定の3/4拍子を指定し、1小節にコードを1つ置きます。両言語のサンプルは `--waltz` を受け付け、生成したプロジェクトを開き直します。

`offline-rhythm-6-8` は複合拍子1小節に対応します。既定のパターンはキックとスネアを8分音符のステップ0と3に置き、ハイハットをステップ0から5に置きます。独自のProviderにも明示した6/8拍子と同じ6ステップのグリッドを渡します。

`offline-harmony-6-8` は固定の6/8拍子で、各1小節のコードを4つ生成します。Providerには各小節について4分音符3つ分のSource Tickを渡します。保存する拍子は6/8のままです。

`offline-harmony-ending` は、4小節の範囲で主和音、第5度の和音、または変格終止で曲を結びます。両SDKは指定した終止形を独自のProviderに渡し、生成時と保存用スコアに反映する時に必要な和音の度数を検証します。

`offline-harmony-seed` は符号なし32ビットのシードから再現可能なパターンを選びます。シードはProviderのコンテキストで利用でき、生成結果をスコアに反映する際に検査されます。組み込みパターンは、シード付きの要求にエンジン版 `2` を返します。

`offline-harmony-minor` は音名の綴りを指定した主音を基準に、自然短音階のハーモニーを生成します。SDKは音階内の和音の音程を求め、要求した旋法が記述済みのKeyと、生成区間に重なるHarmony Scaleに一致することを確認します。この操作では第5度の和音は短三和音です。

`offline-harmony-harmonic-minor` は第7音を半音上げ、第5度に長三和音を使います。4小節をCoreに反映する処理とProvider契約は共通です。記譜上のKeyは短調のままで、該当区間に重なるHarmony Scaleの宣言は、要求した音の集合と一致する必要があります。

`offline-melody` は、三和音の構成が記述された固定4/4拍子の1小節にある、既存の空のメロディーClipを対象にします。TypeScriptとPythonのSDKは内蔵処理または呼び出し元が指定した音高の選択を使えます。Coreの入力を厳密に照合し、対象のNote配列以外のデータをバイト単位で保持します。 [メロディーAPIと実行例](../sdk/API_REFERENCE.md#generate-a-melody-in-an-existing-clip)

`offline-melody-3-4` は固定3/4拍子の1小節で同じClip・Chordの検査を行い、4分音符3つを返します。Providerに渡す任意の拍数は3です。

`offline-melody-6-8` は、小節全体をカバーする構造化された三和音と偶数のPPQを使い、付点4分音符2つを返します。独自のProviderには拍子と正確な拍の長さを渡します。960 PPQの試験では記述済みの6/8拍子をそのまま保持し、両SDKの出力がバイト単位で一致しました。スコアだけを入れたOSTFPを開き直した場合も同じです。 [メロディーAPI](../sdk/API_REFERENCE.md#generate-a-melody-in-an-existing-clip)

ルーティングだけを持つProduction文書付きの既存OSTFP 2.0にも、両SDKで同じ候補を反映できます。Windowsでは2つの入力成果物を照合し、両SDKのアーカイブがバイト単位で一致すること、対象範囲のルーティングと添付が保持されること、Audio Modelの確認が必要なら処理が拒否されることを検証しました。 [既存プロジェクトの例](../../../../examples/sdk/melody-routing.ostfp)

`offline-bass` は、単体Core 6.0の既存の空のメロディーClip 1つに3つのNoteを生成して反映します。両SDKは、記述されたルートと第5音を検証し、480 PPQの出力試験データを共用します。呼び出し元のProviderは、同じ3つの位置で対象の音高から選べます。 [ベースAPIと実行例](../sdk/API_REFERENCE.md#generate-a-bass-phrase-in-an-existing-clip)

`offline-bass-3-4` は固定3/4拍子でNoteを2つ生成します。組み込みProviderはルートを2拍、第5音を1拍使います。独自のProviderは、その2つの位置に置く音高を選べます。

`offline-bass-6-8` はルートと記述済みの第5音を、付点4分音符2つ分の位置に置きます。両SDKは、その2つの位置に外部からProviderを指定できます。PPQは偶数が必要です。

`offline-rhythm` は、既存のDrum Trackと空のClip 1つで、宣言済みの3つのSound Slot IDを対象に打音を生成して反映します。両SDKはキットに含まれること、一意性、候補が現在も適用可能なことを確認します。共通例には異なるスロットの同時打音を含む12イベントがあります。 [リズムAPIと実行例](../sdk/API_REFERENCE.md#generate-a-drum-pattern-in-an-existing-clip)

`offline-rhythm-3-4` は8分音符6ステップを使い、異なる打音を最大18件まで扱います。組み込みProviderは3つのスロットに9件の打音を配置します。

JavaScriptとPythonのHarmony例は、サイズ上限を設けたローカルのJSON通信で、同じ独立ワーカーを呼び出します。両方とも元のCoreをホスト内に保持し、既存のProvider経路でワーカーが返した度数を検証します。Windowsで、出力Coreのハッシュが一致することと、同じ4つの失敗条件を検証しました。 [ローカルHarmony Providerの例](../../../MUSIC_GENERATION_ENGINE.ja.md#local-harmony-provider)

ローカルの例では、通信版2を指定すると固定の拍子も送信できます。両ホストの既定は版1です。独立ワーカーは同じ小節の長さでも3/4と6/8を区別でき、同梱ワーカーはどちらの通信版でも同じ識別情報のスコアを生成しました。 [拍子を送る通信形式](../../../MUSIC_GENERATION_ENGINE.ja.md#local-harmony-provider)

試聴例は、承認済みのCoreのコードをアプリケーションスクリプトで絶対フレーム位置のノートイベントに変換し、独立したポリフォニックレンダラーで処理します。Windowsでは、一定テンポでも小節途中でテンポを変えた場合でも、開始フレームとリリース境界が正確で、処理ブロックの分け方を変えてもWAVの識別情報が一致することを確認しました。 [ハーモニー試聴の例](../../../MUSIC_GENERATION_ENGINE.ja.md#audition-generated-harmony)

`offline-phrase` は、記述済みの1小節の異なるTrackに対してMelody・Bass・Rhythmの3候補を生成し、まとめて反映します。両SDKは同じ元のCoreで各候補を検証し、1つにまとめた結果を返します。検証に失敗した場合やバイト数の上限を超えた場合は、元のCoreを維持します。 [フレーズAPIと実行例](../sdk/API_REFERENCE.md#generate-and-apply-one-three-part-phrase)

`offline-phrase-3-4` は、固定3/4拍子のパターンを1小節に組み合わせます。単体サンプルは、3パートを通じて計14ノートを読み直します。

`offline-phrase-6-8` は、4で割り切れるPPQで、メロディー2音、ベース2音、ドラム8打音を組み合わせます。両SDKの単体Coreの出力はバイト単位で一致し、スコアだけを入れたOSTFPを開き直した場合も同じスコアを取得できました。

2小節をつなぐ処理と独立Portable DSPによる試聴は、固定6/8拍子にも対応します。両SDKはリード4音、ベース4音、ドラム16打音について、バイト単位で同じCoreを生成します。音高付きノートとドラムの発音イベントをレンダーした結果、ブロック長を2通りに変えても同じステレオWAVになりました。 [6/8の試聴](../../../MUSIC_GENERATION_ENGINE.ja.md)

4小節の作曲例は、6/8拍子に固定したCoreテンプレートも受け付けます。両SDKは同じシードから同じ4つのコードを生成して配置します。独立した試聴処理は48 kHzでステレオ288000フレームをレンダーし、ブロック長を2通りに変えてもWAVのバイト列が一致しました。 [6/8の4小節例](../../../MUSIC_GENERATION_ENGINE.ja.md#audition-four-bars-in-68)

4/4のイントロと後続の3/4区間がある曲で、作曲サンプルはSource Tick 1920から7680までの6/8の4小節を書き込む。Windowsでは、両OSTFPを開き直して同じCoreバイト列を得た。保持したProductionのミキサー経路と添付ファイル、更新したダイジェストも照合した。 [拍子変更の例](../../../../examples/sdk/composition-mixed-meter.ostf)

両SDKで、プロセス内のHarmony Providerに、固定のソース拍子をコンテキストとして渡します。以前の候補に拍子の記載がなくても読み込めます。拍子が記載されていて一致しない候補は、適用するときに拒否されます。 [Harmony API](../sdk/API_REFERENCE.md)

4小節のアプリケーション例は、生成したHarmony Chordを1つずつ既存の1小節Phrase操作に渡します。インストール済みの両SDKで、既定値とシードを使う作曲、出力バイトの一致、最終小節での失敗を検証します。準備した小節境界にある0以外のSource Tickからも生成できます。両SDKでイントロ後に同じ4和音とパートを生成し、イントロの和音とノートを保持しました。既存部分との重複や小節途中からの要求は拒否しました。条件を満たす準備済みClipは、任意のIDを持ち、小節より前から始められます。両SDKはClip内の相対タイミングを保持し、対象が曖昧ならスコアを作成しません。呼び出し元がTrackとドラムスロットのIDを指定でき、選んだTrackのキット割り当てを保持します。両SDKで独自ルーティングを確認し、キットにないスロットや重複Track IDを拒否しました。単体試聴CLIとMCPの例にも同じ割り当てを渡せます。Windowsでは全Track・ドラムスロットの名前を変えた後、両レンダー経路でノートイベントとWAVのバイト列が一致することを確認しました。 [オフライン作曲](../../../MUSIC_GENERATION_ENGINE.ja.md#compose-four-bars-offline) · [イントロの後に作曲する](../../../MUSIC_GENERATION_ENGINE.ja.md#compose-after-an-intro)

オフライン作曲例は、既定・代替どちらのクリップにも有効・空・小節全体を覆う条件を適用する。代替は候補が1つの場合に選び、対象小節の同じトラックに既存ノートがある場合はSDKが生成を拒否する。

4小節の作曲例は、`--clip-map` でメロディー・ベース・ドラムのクリップIDを小節ごとに指定できる。未指定の小節は通常の選択規則で選び、指定したクリップも対象トラックと小節の条件を検証する。

4小節の作曲例は、同じパートの明示指定に重複したクリップIDがあると生成前に検出し、該当する両方の小節を表示します。

クリップの自動選択では、同じパートの後続小節に明示指定されたクリップを予約します。

Portable DSPの試聴試験では、2小節にまたがるメロディーのクリップを第2小節向けに指定して保存したOSTFPを開き直します。第2小節のイベントとPCM24 WAVを通常のクリップ配置と比較し、保存したルーティング、スコアのダイジェスト、添付ファイルも確認します。

フレーズ試聴クライアントは、ファイル名、フレーム数、サンプルレート、チャンネル数、PCMビット深度をWAVの応答と照合してから成功を返します。従来の応答と同じく、ビット深度が省略された場合はPCM16として扱います。

試聴クライアントは保存したWAVを開き、ヘッダーを同じ要求と照合してから最終PCMフレームを読み、末尾欠損を検出します。通常の書き出しで実行され、オプションのWAV検査ツールは不要です。

通常の試聴とMCP経由の試聴では、CoreとOSTFPでSource Tickの半開区間を指定できます。ノートの位置はテンポマップから求め、拍子が変わるスコアにも対応します。

拍子が小節境界で変わる場合は、拍子マップに基づいて小節番号から試聴範囲を求めます。小節途中で拍子が変わる場合は、Source Tickで範囲を指定します。

試聴結果のオプションのスコアクロックに、範囲内の拍子変更と正確なフレーム位置を記録します。計測SVGでは変更後の拍子を表示し、同じ位置のテンポ変更とマーカーを共有します。

両方の例で `--list-clips` を使うと、選んだトラック上の候補クリップIDと小節別のSource Tick範囲を読み取り専用で確認できます。一覧は生成前の入力から作ります。

4小節のオフライン作曲例は、既存のOSTFPにHarmonyとPhraseを反映できる。両SDKのサンプルは対象を限定したパッケージ編集を使い、段階ごとに再読込し、4小節がすべて成功した時点で完成したアーカイブを出力する。

両SDKのオフライン作曲例は、`--output` で完成したCoreまたはOSTFPを新しいパスに保存できる。生成したOSTFPはそのままフレーズ試聴に渡せる。

6/8の作曲回帰テストは、生成したOSTFPを再読込して添付素材とProductionルーティングを確認し、第2小節の試聴イベントとPCM24 WAVを単体スコアと照合する。

拍子が変わる曲の作曲例では、単体Coreの第2〜5小節とOSTFPのSource Tick 1920〜7680から同じ96イベントが得られる。Windowsでは、ブロック長4096の直接レンダーと257のMCP経由で、ステレオ308,571フレームのPCM24 WAVがバイト単位で一致した。波形用マーカーデータではフレーム0に6/8を置き、範囲の終端から始まる拍子は含めない。

同じ拍子変更の試聴例を、現行のWAV検査ツールで13区間に分けて計測し、SVGを検証した。図には2つのチャンネルがあり、フレーム0に6/8、フレーム308,571に試聴範囲の終端を表示する。

試聴クライアントは、Source Tickで指定したローパスの処理前後を同じ一時ミックスで測定する。変拍子の例では、6/8に入る位置と最初のカットオフをフレーム102857に示す。 [スコア上の位置を指定してフィルターの効果を比較する](../../../MUSIC_GENERATION_ENGINE.ja.md#compare-a-filter-scheduled-in-score-time)

120 BPMから90 BPMに変わる試聴で、同じカットオフをサンプルフレームで指定した結果と全90窓を比較する。意図的に1フレーム遅らせると、テンポ境界付近の実測RMSに差が出る。

同じSource Tickの計画で、処理後のPCM16またはPCM24 WAVを新しいパスに保存できる。保存したPCM16はフレームを直接指定した結果とバイト単位で一致する。保存したPCM24の抜粋も処理後の計測結果と一致する。 [ローパス処理後の試聴を保存する](../../../MUSIC_GENERATION_ENGINE.ja.md#save-the-filtered-audition-as-a-wav)

クライアントは機能の照会時に、インストール済みライブラリがカットオフ変更に対応するかを確認する。Windowsでは旧ライブラリがフィルター付きの保存と事前確認を拒否し、通常の試聴ではPCM16の102857フレームを保存できた。

Source Tickで指定する書き出しの回帰試験では、ローパス処理後、出力確定直前に別のWAVを保存する。クライアントは失敗を報告し、競合したWAVをバイト単位で保持し、一時ファイルを片付ける。

試聴の時刻がサンプルのちょうど中間にあるときは、最も近い偶数フレームに丸める。参考試験では、偶数フレームを直接指定した結果と比較し、同じフレームに重なる変更とWAV終端に丸められる変更の診断も確認する。

5/8フレームの位置から始まる抜粋で、フレーム0、2、8を直接指定した処理とバイト単位で一致した。開始位置を引く前に曲全体での位置を丸めると、異なるPCMになる。

サンプルはProductionのステップレーンを1本解決し、紐付いたDSPグラフで正規化値を変換し、抜粋内の音声フレームのイベントを出力する。WindowsではCのゲインスムーサーで3種類のブロック長のステレオ482フレームがすべて一致した。 [保存済みゲイン計画](../../../MUSIC_GENERATION_ENGINE.ja.md#prepare-portable-gain-events)

同じ変換サンプルは、線形ゲインレーンをテンポ変更点で分け、サンプルフレーム単位のランプに変換する。Windowsではテンポ変更を含む514フレームをSource Tickから独立に計算した結果と比較し、Float32の最大サンプル誤差は1e-7未満だった。

Source Tick 3からランプの途中を抜粋しても、分数の開始位置でのゲインとサンプル位置が保たれる。Windowsでは268フレームを独立計算と照合し、開始位置を先に丸めた場合との差も確認した。

単体WAVツールはインストール済みのPortable DSP Cライブラリでフレーム単位のステップとランプを適用する。Windowsでは異なるブロック長でPCM16とPCM24を照合し、保存済みのスコアから生成した268フレームの計画をPCM24に書き出した。 [フレーム単位のゲイン計画を適用する](../sdk/portable-dsp/README.md#apply-a-frame-gain-plan-to-a-wav)

単体のハイパスWAVサンプルでは、Python、CLI、ローカルMCPから入力のフレーム範囲を指定できます。フィルターは区間より前のサンプルも処理して状態を保持します。Windowsで、選択したPCMが全体処理後の同じフレームと一致しました。 [WAVフィルター](../sdk/portable-dsp/README.md#apply-a-low-pass-to-a-pcm16-or-pcm24-wav)

固定カットオフのローパスも同じ範囲指定に対応しました。Windowsの試験では、ブロック長を変え、3バイト格納のPCM24と32ビット容器に24有効ビットを格納したWAVで両フィルターを比較しました。出力は3バイト格納のPCM24で、全体処理から切り出した同じフレームと一致します。 [WAVフィルター](../sdk/portable-dsp/README.md#apply-a-low-pass-to-a-pcm16-or-pcm24-wav)

固定ローパスとハイパスのプレビューでは、処理前後のピークとRMSを測定できます。フレーム窓とクリップ数は任意です。Python、CLI、ローカルMCPのいずれからも、出力先を指定せずにプレビューできます。 [固定フィルターを出力前に測定](../sdk/portable-dsp/README.md#measure-a-fixed-filter-before-export)

固定フィルターのプレビューで得た入力WAVの識別情報、フィルター種別、カットオフ、フレーム範囲を、書き出し時の必須条件にできます。CLI、Python、ローカルMCPは同じ項目を照合し、出力を公開する直前にも素材が変わっていないことを確認します。

独立したコマンドで、保存した固定フィルターのプレビュー値を入力・出力PCMと照合できます。オプションでインストール済みのCライブラリを使って再レンダーし、ピークとRMSが変わらない音声の変更も含め、WAVの全バイトを比較します。

配布ワークフローではLinux、Windows、macOSで入力WAV、2つの固定フィルターのプレビューと区間出力を保存します。再検証では別にビルドしたライブラリで各出力を検査・比較します。手元のWindowsでは2つのライブラリ間で一致し、GitHub Actionsの結果は未確認です。

Portable DSPのローパス・ハイパスWAV書き出しでは、CLI、Python、ローカルMCPからクリップ時の拒否を指定できます。検査の対象は書き出すフレームだけです。フィルターは区間前のサンプルも処理し、状態を保持します。

同じ書き出しで、PCMの範囲に収めたサンプルのチャンネル別件数を報告できます。丸めた後の値を調べ、実際に書き出すフレームだけを数えます。クリップ時の拒否とは独立して指定できます。

単体のノッチ、バンドパス、ピーキングEQはCLI、Python、ローカルMCPから入力フレーム範囲と両方のクリップオプションを指定できます。区間前のフレームも処理し、フィルターの状態を保持します。

3種類のフィルターの読み取り専用プレビューでは、指定区間と測定窓ごとに量子化PCMのピークとRMSを測定します。クリップ数も指定でき、書き出し時にPCMの範囲に収められるサンプルの件数を確認できます。

3種類のプレビューは、照合付き書き出しに使う識別情報も返せます。処理前にWAV、フィルター種別、中心周波数、Q、該当するゲイン、フレーム範囲を照合します。出力の公開直前にもWAVを確認します。

ゲイン計画のプレビューは処理前後のピークとRMSを測定し、ステップと完了したランプの正確なフレーム位置を示す。Windowsでは処理ブロック長が異なっても計測SVGが一致することを確認した。 [ゲイン計画の音声と実測図](../sdk/portable-dsp/README.md#listen-to-and-measure-a-gain-plan)

フレーズの試聴例では、選んだ1トラックに保存済みのPortable DSPゲインレーンを適用できる。Production Sessionで対象チャンネルを確認し、ドライ音声も書き出せる。 [保存済みのゲインレーンでトラックを試聴する](../../../MUSIC_GENERATION_ENGINE.ja.md#audition-a-track-with-its-saved-gain-lane)

同じトラックの試聴で、保存されたゲインレーンの適用前後のピークとRMSを比較できる。両方の測定は同じ時点に読み込んだスコアから行う。SVGは上段にスコア上の位置、下段にゲインイベントを示す。 [保存済みゲインの処理前後で音量を比較する](../../../MUSIC_GENERATION_ENGINE.ja.md#compare-a-tracks-saved-gain-levels)

ゲイン処理の例では、バインド済みのネイティブAudio Regionを指定して、保存された範囲の素材を処理できる。所属するAudio Trackと、グラフとクリップのサンプルレート・チャンネル数を確認し、切り出したWAVと曲のタイムライン上の範囲を返す。 [録音クリップに保存済みゲインを適用する](../../../MUSIC_GENERATION_ENGINE.ja.md#apply-saved-gain-to-an-audio-region)

ネイティブクリップの小数フレーム配置では、クリップ内の最初の整数フレームから、保存済みの範囲内で素材を補間し、同じ位置でゲインを評価する。処理結果には正確な境界と補間位置を含める。

テンポ変更を含むテストでは、小数フレームに配置したネイティブクリップ内でテンポが変わると、同じ線形ゲインレーンでもサンプルごとの傾きが変わることを検証した。ステレオPCM16の全375フレームが、独立した有理数計算と0.5 PCM単位以内で一致した。

選択したAudio Regionの一部をSource Tickで指定して書き出せる。元のクリップの補間位相を保持し、素材内で実際に読み始めた位置を返す。 [クリップの一部を書き出す](../../../MUSIC_GENERATION_ENGINE.ja.md#export-part-of-a-native-audio-region)

Audio Regionの例では、保存されたクリップゲインをデバイスのゲインレーンより先に適用する。2段の処理の途中もサンプル値を浮動小数点で保持する。 [デバイス処理の前にクリップのゲインを適用する](../../../MUSIC_GENERATION_ENGINE.ja.md#apply-the-recorded-clip-level-before-the-device)

保存済みフェードは、元のクリップのSource Tickに沿って振幅が直線的に変化する形で処理する。テンポ変更をまたぐ場合も、区間書き出しのフェードのレベルは全体を書き出した場合と一致する。 [区間を書き出しても元のフェードを維持する](../../../MUSIC_GENERATION_ENGINE.ja.md#keep-clip-fades-when-exporting-a-selection)

ネイティブクリップの書き出しは、タイムラインの終点と保存された素材の切り出し範囲の終点のうち、先に来る位置で終わる。処理結果は両方の境界と実際の出力終点を返す。 [タイムラインと素材のうち先に終わる位置で止める](../../../MUSIC_GENERATION_ENGINE.ja.md#stop-at-the-earlier-native-clip-endpoint)

Audio Trackの試聴では、通常のネイティブクリップをそれぞれの補間位相、音量、フェードで処理し、浮動小数点で合算する。無音の隙間を含めて保存済みデバイスのゲインを1段適用し、PCM24に書き出す。 [同じトラックのクリップを重ねてからゲインを適用する](../../../MUSIC_GENERATION_ENGINE.ja.md#mix-native-clips-before-the-track-device)

ポストフェーダー試聴では、デバイスゲインの後、PCM24への変換前にチャンネルの音量、パン、ミュートを適用する。ステレオはリニアバランスを使い、モノラルのパンは中央を要求する。 [保存済みフェーダーとパンを反映して試聴する](../../../MUSIC_GENERATION_ENGINE.ja.md#listen-after-the-saved-fader-and-pan)

保存されたトラックオートメーションは、元のスコアの時計でdB音量、パン、段階的なミュートを評価する。プリフェーダーでは同じ区間でデバイスの出力を保持する。 [保存済みのトラックオートメーションを反映する](../../../MUSIC_GENERATION_ENGINE.ja.md#follow-saved-track-automation)

保存済みのセンドは、送信先バスの入力で試聴できる。プリ／ポストフェーダーの位置、センドの音量と有効状態のオートメーション、送信元チャンネルのミュートを反映する。選択したセンドとトラックの直接出力は別経路になる。 [保存済みセンドをバスの入力で試聴する](../../../MUSIC_GENERATION_ENGINE.ja.md#preview-a-saved-send-at-the-bus-input)

1つのAudio Trackから同じバスへ向かう複数のセンドをまとめて試聴できる。有効な各センドを合算してからPCM24へ変換する。 [同じバスへ送るセンドを合算して試聴する](../../../MUSIC_GENERATION_ENGINE.ja.md#combine-sends-at-one-bus-input)

バス入力の試聴では、明示的に選んだ複数のAudio Trackも扱える。各トラックのゲインデバイスとセンド設定を共通の曲のフレーム位置に揃え、信号を合算してからPCM24へ一度だけ変換する。 [複数トラックから同じバスへ送る音を合わせて試聴する](../../../MUSIC_GENERATION_ENGINE.ja.md#mix-sends-from-multiple-audio-tracks)

同じサンプルで、選んだセンドにバスの音量・左右バランス・ミュートを反映して書き出すには、次のオプションを使う `--post-fader`。共通のSource Tickに沿って、合算信号にバスのオートメーションを適用する。送り先のチャンネルに入る前の信号を書き出す。 [複数トラックから同じバスへ送る音を合わせて試聴する](../../../MUSIC_GENERATION_ENGINE.ja.md#mix-sends-from-multiple-audio-tracks)

用途 `--bus-gain-lane` を使うと、合算信号を一つの保存済みPortable DSPゲインデバイスでバスのフェーダー前に処理できる。選択したレーンはそのバスにある唯一のデバイスに結び付き、フレーム位置とチャンネル数はセンドと一致する。 [バスデバイスのサンプル](../../../../examples/sdk/portable-gain-bus-device.ostfp)

用途 `--bus-direct-source` を使うと、選択したバスへ直接出力されるオーディオトラックのフェーダー後の信号が加わる。同じトラックを直接出力とセンドの両方で選ぶと、両経路は一回のゲイン処理を共有する。 [直接出力のサンプル](../../../../examples/sdk/portable-gain-bus-direct.ostfp)

用途 `--master-output` で選んだバスの直接出力先をたどる。マスターは同じチャンネル数で、デバイスチェーンが空のものを使う。両方のチャンネルの設定を適用し、選んだバスからマスターに届いた信号を書き出す。 [マスター出力のサンプル](../../../../examples/sdk/portable-gain-bus-master.ostfp)

同じマスターに直接接続する複数のバスを選んで試聴できる。バスごとにデバイスとフェーダーを適用し、出力のフレーム位置をそろえて合算してからマスター設定とPCM変換を適用する。 [2つのバスのサンプル](../../../../examples/sdk/portable-gain-master-two-buses.ostfp)

複数バスを選ぶマスター試聴では、バス間の保存済み出力先をたどれる。親バスは子バスの出力と選択済みのローカル入力を合算し、自身のデバイスとミキサーで処理する。オーディオトラックからの入力は明示的に選択した経路に限る。 [親子バスのサンプル](../../../../examples/sdk/portable-gain-nested-buses.ostfp)

用途 `--master-gain-lane` を使うと、選んだバスの出力を合算した後、マスター設定の前に保存済みのPortable DSPゲインを一つ適用できる。ゲインレーンはマスターに属し、ミックスとフレーム位置およびチャンネル数が一致する。 [マスターデバイスのサンプル](../../../../examples/sdk/portable-gain-master-device.ostfp)

用途 `--master-track-source` で、マスターへの保存済み直接出力をフェーダー後から取り出せる。単独でも、同じトラックや別のトラックのバス経路と一緒でも試聴できる。 [マスターのルーティング例](../../../../examples/sdk/portable-gain-master-device.ostfp)

モノまたはステレオのデバイスなしトラックは `-` をゲインレーンの代わりに使い、 `--native-sample-rate` に元のWAVのサンプルレートを指定する。保存済みのクリップとミキサーの設定を保ち、デバイス付きトラックと同じフレーム位置で合算できる。 [デバイスなしトラックのサンプル](../../../../examples/sdk/portable-gain-master-native-track.ostfp)

デバイスなしの経路は、Production Sessionと音声素材からPortable DSP文書や共有ライブラリなしで試聴できる。ゲインデバイスを選んだ場合は、出力ファイルを開く前にライブラリが必要になる。 [Production Sessionだけで試聴するサンプル](../../../../examples/sdk/portable-gain-production-only.ostfp)

用途 `--list-mixer-routes` を使うと、書き出さずに保存済みの出力先、センド、素材のサンプルレート、マスターへの候補経路を確認できる。各候補には入力を選ぶ引数と、保存済みミキサーレーンの引数が入る。時間範囲と音声データは書き出し時に検証する。 [ミキサー試聴ガイド](../../../MUSIC_GENERATION_ENGINE.ja.md#mix-sends-from-multiple-audio-tracks)

用途 `--check-mix` をWAVの出力先の代わりに指定すると、実際の書き出しと同じクリップ、PCM範囲、ミキサー経路を検証し、選んだゲインデバイスを初期化できる。音声処理前に予定フレーム数と形式を返す。 [ミキサー試聴ガイド](../../../MUSIC_GENERATION_ENGINE.ja.md#mix-sends-from-multiple-audio-tracks)

事前検証はクリップごとにタイムラインと元のWAVの範囲を返し、正確な分数フレームの開始位置も示す。ミュートで除外したクリップと、ミキサーに入る前にクリップがない区間も確認できる。 [ミキサー試聴ガイド](../../../MUSIC_GENERATION_ENGINE.ja.md#mix-sends-from-multiple-audio-tracks)

同じ事前検証で、選択したミキサー段のチャンネルミュート区間とセンド無効区間を報告する。どちらも書き出しと共通のステップオートメーションを使い、クリップ範囲と同じフレーム位置で示す。 [ミキサー試聴ガイド](../../../MUSIC_GENERATION_ENGINE.ja.md#mix-sends-from-multiple-audio-tracks)

事前検証はクリップ配置と経路の制御を合わせ、選択したトラック、バス、マスターの出力点で信号が届き得る区間を返す。各行にはチャンネル経路と、該当する場合はセンドIDが入る。信号レベルはPCMとゲインにも依存する。 [ミキサー試聴ガイド](../../../MUSIC_GENERATION_ENGINE.ja.md#mix-sends-from-multiple-audio-tracks)

用途 `--measure-output` をトラック、バス、マスターのWAV書き出しに加えると、全チャンネルがゼロのフレーム数、チャンネルごとのPCM絶対ピーク、先頭から最後の非ゼロフレームまでの範囲を報告する。実際にWAVに書いた量子化済みのサンプルを使う。 [ミキサー試聴ガイド](../../../MUSIC_GENERATION_ENGINE.ja.md#mix-sends-from-multiple-audio-tracks)

実測では、同じ出力点に信号が届き得る区間をまとめ、書き出したPCMの非ゼロフレームを区間内外で集計します。区間内にあるゼロフレームの数も表示します。 [ミキサー試聴ガイド](../../../MUSIC_GENERATION_ENGINE.ja.md#mix-sends-from-multiple-audio-tracks)

計測時はヘッダーとパディングを含む完成済みWAVのSHA-256とバイト数を記録するので、コピーしたファイルを計測結果と照合できます。

独立した照合スクリプトは、WAVとJSONだけで、ファイルの同一性、WAVの形式、PCMの計測値をミキサーの書き出しレポートと照合できます。

読み取り専用の照合CLIは、両方のファイル入力、引数の順序、成功結果のスキーマをファイルを開く前に返します。

任意で利用できるローカルMCPアダプターは、照合ツールと同じ成功結果のスキーマを使い、起動時に選択したレポートとWAVを読み取ります。ツールの引数は空のオブジェクトです。

起動時に複数の書き出し結果を登録すると、MCPのツール照会で組のIDが分かり、呼び出し時にそのIDで選べます。

MCPの照合失敗には機械可読な理由が付きます。不正なレポート、ファイルやWAVの形式の不一致、PCM集計や区間内外の集計の不一致を判別できます。

Phraseの試聴では、Coreの先頭を1小節目とするSource Barを指定できます。アプリは有理数のテンポ計算をその小節の先頭からやり直してからサンプルフレームに丸め、指定区間をまたぐノートを拒否します。Windowsでは、テンポ変更を含む6/8の小節を、1ブロック257フレームと4096フレームで処理し、同じ90000フレームのステレオWAVが得られました。 [試聴手順](../../../MUSIC_GENERATION_ENGINE.ja.md#audition-four-composed-bars)

アプリは同じ小節のノートイベントを、ローカルPortable DSP MCPの正弦波ボイスプールへ送れます。WindowsではMCPと直接レンダラーのWAVが完全に一致し、元のScoreと既存WAVを保持しました。選択区間が空の場合は出力を作りませんでした。 [MCPで試聴する例](../../../../examples/sdk/render-phrase-excerpt-mcp.py)

直接試聴とMCPクライアントは、指定した `--display-bar` を保存済みの `timeline.barOrigin` に照らして解決できます。Windowsでは、表示小節番号が0の場合と、小節番号の起点が0以外の場合を確認しました。表示小節番号を指定したネイティブMCPのWAVは、Source Barで指定した直接レンダーの出力と一致しました。 [フレーズ試聴のテスト](../../../../examples/sdk/test_preview_generated_phrase.py)

両方の試聴経路は `--note-velocity` で保存済みのノートベロシティを使えます。各ゲインに `velocity / 127` を掛けます。Windowsではベロシティ1・64・127と未指定の場合を試し、ローカルMCPと直接C ABIで、変更後の90000フレームのWAVが一致しました。既定のWAVの識別情報も保持されました。 [ベロシティ付き試聴](../../../MUSIC_GENERATION_ENGINE.ja.md#audition-four-composed-bars)

両方の試聴経路で `--part` を複数指定し、リード、ベース、ドラムの発音イベントを選べます。Windowsではノートベロシティを有効にしたベースだけの抜粋で、全90000フレームが直接C ABIとローカルMCPで一致しました。全パートのミックスのハッシュは変わりませんでした。 [パート別の試聴](../../../MUSIC_GENERATION_ENGINE.ja.md#audition-four-composed-bars)

MCPの抜粋試聴クライアントは、ボイスプールがPCM24に対応するときに `--sample-bits 24` を指定できます。Windowsではベロシティでゲインを調整したベースだけの抜粋で、全90000フレームのWAVが直接C ABIと一致し、PCM16の量子化刻みより小さいサンプルと抜粋区間の位置を保ちました。既定値はPCM16です。 [PCM24での試聴](../../../MUSIC_GENERATION_ENGINE.ja.md#audition-four-composed-bars)

MCPのフレーズ試聴は、レンダー前に選択区間と出力WAV形式を確認できます。sampleBitsのスキーマでのみ出力幅を示す旧アダプターにも対応します。

MCPのフレーズ試聴では、独立WAV解析ツールで一時試聴を測定し、WAVを保存せずに長さ、ピーク、RMSを取得できます。

フレーズ試聴の一時測定では、区間ごとのピーク、ピークのフレーム位置、RMSを取得できます。区間数は解析ツールの上限に従います。

フレーズの測定結果は、独立WAVプレビューを使って、ピークの棒と区間ごとのRMSの線をSVGに保存できます。

フレーズの区間測定では、サンプルレート、チャンネル数、フレーム数が一致する2つのCoreまたはOSTFPを比較できます。ピークとRMSの差を取得でき、同じ尺度で図示できます。

MCPのフレーズ試聴例では、ローカルWAVサマリーを使い、2つの一時試聴のピークとRMSを範囲全体で比較できる。書き出し結果2件とバージョン付きの比較サマリーを返す。

MCPのフレーズ比較は、ボイスプールを確認した1つの接続で両方の試聴を書き出す。それぞれにプログラムとWAV名を指定する。

フレーズ試聴では、DSPプログラムを変えずにSource Tick境界の正確な相対フレーム位置を照会できます。比較時はスコアごとに対応表を持ちます。

フレーズの測定SVGでは、共通のWAVフレーム尺度にスコアごとのSource Tick境界を表示できます。

フレーズの区間測定結果には、各スコアのテンポマップを使って、測定ピークの正確な分数Source Tickを含められます。

サンプルは処理上限を設けてOSTFP 2.0を開き、Manifestが指定するCoreスコアを試聴できます。Windowsでは、既定以外のManifest内のスコアパスを確認し、スコアのバイト列の改変を拒否しました。MCPで試聴したPCM24のWAVは単体Coreの出力と完全に一致しました。 [OSTFP内のスコアを試聴](../../../MUSIC_GENERATION_ENGINE.ja.md#audition-four-composed-bars)

両方のオフラインPhrase例は、新しい出力先を指定すると、検証済みのルーティング付きOSTFPを保存できる。Windowsでは、JavaScriptとPythonでアーカイブのバイト列が一致し、制作ルーティングと添付ファイルが保持された。生成したプロジェクトのPCM24試聴結果は、抽出したScoreの試聴結果と一致した。 [ルーティング付きPhraseの例](../../../MUSIC_GENERATION_ENGINE.ja.md) · [Generationのインポート先とPhraseの例](../sdk/API_ARCHITECTURE.ja.md#generation-entry-points)

短いノートを選んだときは、試聴処理が共通のアタックとリリースを、換算後の最短ノートのフレーム数に収めます。Windowsでは200フレームのベースノートと、終端後の無音を確認し、直接レンダーとMCPのPCM16が一致しました。3フレーム未満のノートは拒否します。通常のエンベロープに収まる抜粋では、元のWAVの識別情報が保持されました。 [試聴時のエンベロープ](../../../MUSIC_GENERATION_ENGINE.ja.md#audition-four-composed-bars)

両SDKは、公開形式の既存OSTFP 1つに3つのパートを反映できます。ルーティング情報だけを持つProduction文書は任意です。アーカイブと内包Coreの識別情報を別々に照合し、影響を受けるScore・Productionの紐付けを更新して、ミキサー設定と添付を保持します。 [ルーティング付きフレーズの試験データ](../../../../examples/sdk/phrase-routing.ostfp)

2小節の例では、別々の出力先Clipを使って1小節用のAPIを順に呼び出します。新しい候補はそれぞれ、直前に検証したCoreに結び付きます。両方の小節が検証を通過してから、アプリは1つの完成した結果を出力します。 [2小節のCore例](../../../MUSIC_GENERATION_ENGINE.ja.md#sequence-two-phrase-bars)

独立してインストールできるC++版Portable DSPライブラリは、Float32バッファー用のチャンネル連動コンプレッサーにも対応します。検出用のエンベロープをブロック間で保持し、ブロック全体の処理が成功してから出力を返します。 [C++ Portable DSP](../sdk/portable-dsp/README.md#stereo-compression)

独立C++コンプレッサーは、別のモノまたはステレオの検出信号でインターリーブされた処理対象の音量を下げられます。検出入力のレイアウトが変わっても状態を引き継ぎ、不正なブロックでは処理対象のサンプルと検出状態を保持します。 [単体版のサイドチェーン](../sdk/portable-dsp/README.md#standalone-sidechain)

C++コンプレッサーは処理対象と検出信号のチャンネル別バッファーにも対応します。Windowsで同じストリームの途中で形式を切り替え、不正または重複する検出経路で音声と検出状態が維持されることを確認しました。 [チャンネル別のサイドチェーン](../sdk/portable-dsp/README.md#standalone-planar-sidechain)

オプションのC ABI 1でインターリーブ形式とチャンネル別形式のサイドチェーンを利用でき、対応機能IDで判別できます。Windowsではインストール済みライブラリを使うCサンプル、状態の引き継ぎ、不正経路と数値エラーを確認しました。 [Cのサイドチェーン](../sdk/portable-dsp/README.md#c-abi-compressor-sidechain)

単体Pythonコンプレッサーは同じオプション関数を使い、バッファー形式ごとに利用可否を確認できます。Windowsで両形式の処理、バッファーの検証、旧ABI 1ライブラリで通常の圧縮を続けられることを確認しました。 [Pythonのサイドチェーン](../sdk/portable-dsp/README.md#python-compressor-sidechain)

単体WAVコンプレッサーは、サンプルレートとフレーム数が同じ別のWAVを検出信号にできます。WindowsでPCM16・PCM24の混在、ブロック長を変えたときの完全一致、異常時に途中の出力が作られないことを検証しました。 [ファイルによるサイドチェーン](../sdk/portable-dsp/README.md#compress-wav-with-sidechain)

オプションのCLAP例はステレオ主入力と専用のモノ検出入力を公開します。参照ホストでポートの宣言を確認し、上書き処理、ブロック分割、不正な経路を独立C++コンプレッサーと照合します。 [CLAPのサイドチェーン](../sdk/portable-dsp/README.md#clap-sidechain-compressor)

CLAPサイドチェーンはしきい値と比率を物理単位で公開します。参照ホストでサンプル位置での変更、エンベロープの継続、設定の再読込、途中で切れた状態や不正な音声ブロックの拒否を検証します。 [CLAPサイドチェーンの設定](../sdk/portable-dsp/README.md#clap-sidechain-controls)

Windowsの参照ホストは、新しいインスタンスの有効化前に保存したサイドチェーン設定を読み込む。同じステレオ主入力とモノ検出信号を使うと、一括・分割のどちらでも両インスタンスはC++の直接処理とサンプル単位で一致する。

Windowsの参照ホストは、ブロック処理中に同じ曲線を読み込み、処理中のオートメーションで設定が上書きされないことを確認する。連続するブロックでの3 dBと6 dBの減衰および設定値の再取得通知を検証する。

OSTF Toolsの参照サンプルは、読み込んだCLAPコンプレッサーのしきい値と圧縮比を型付きカタログに公開する。Windowsのホストは、検出信号が無音の場合と信号がある場合について、両チャンネルの出力を使ってプレビュー・適用・Undoを検証する。古い提案と分解能に合わない圧縮比は設定を変えずに拒否する。

CLAPサイドチェーンの保存サンプルは、同じミキサーチャンネル上の同じプラグインの2つのインスタンスのうち一方を保存する。保存済みデバイスIDで新しいプロセスにそれぞれを復元してステレオ出力を確認し、スコア、WAV、もう一方の状態をバイト単位で保持する。UndoではOSTFPの原本が戻る。再読込後の検出信号は試験側が渡す。

Windowsの参照ホストは再読込後に、Productionの保存済みサイドチェーン接続を音源チャンネルからたどり、結び付けたモノWAVの1フレームを読み込む。CLAPの実際の検出ポートIDを検証し、不一致は拒否し、未接続のインスタンスには無音を送る。測定範囲はプリフェーダー、ゲイン0 dBの入力。

追加した6つの保存例では、プリフェーダーでの −0.5、ポストフェーダーでその半分になる値、接続ゲインで元の値に戻ることを照合する。CLAPの実出力は両チャンネルで期待値と一致する。ミュート追従が無効ならミュート中の音源からも検出信号が届き、無効化した経路は無音を送る。

リリース試験では、4500フレームの検出リージョンを開き直し、保存区間外のWAVフレームを除外し、一括処理と回復時の127フレーム分割処理を両チャンネルで照合する。Windowsの出力は独立計算したエンベロープと一致し、最後は元の音量に戻る。

PythonのCLAP参考ホストは、ネイティブ再生モードで重なる非ミュートのモノラルPCM16リージョンを合成します。SDKのテンポ積分でソースTickの境界をフレームに変換し、素材またはタイムラインの終端で各切り出しを止め、合計を実際の検出入力へ送ります。参考試験では48 kHzの音声を使い、リージョンゲインは0 dBでフェードはありません。 [ネイティブ再生の検出リージョン試験](../../../../examples/sdk/tools-editing/check_clap_sidechain_parameter.py)

JavaScriptの参考ホストは同じ複数リージョンのOSTFPをTypeScript SDKで開き直し、独立に合成した信号を別のCLAPプロセスの検出入力に送ります。試験では各切り出しのハッシュとタイムライン上の位置、合成した検出信号のハッシュ、ステレオ出力の全3000フレームを照合します。OSTFP、観測したFloat32音声、複数リージョン用の観測記録を書き出します。 [JavaScriptのCLAP再生試験](../../../../examples/sdk/tools-editing/replay-clap-sidechain.mjs)

複数リージョンのディレクトリを検証コマンドに指定すると、書き出した観測記録をオフラインで検証できます。保存済みの経路とネイティブ状態の束縛を解決し、主入力と検出入力を素材の切り出しから再構成して、保存したステレオ音声を参照コンプレッサーの応答と照合します。配布試験では、切り出し位置や検出信号のハッシュの変更、リージョンのミュートを解除して再梱包したプロジェクト、出力音声とそのハッシュを両方変えた記録を拒否します。

```sh
python -B examples/sdk/tools-editing/check_clap_sidechain_evidence.py REPLAY_DIR/native-detector-regions --verify-native-regions
```

OS間の比較では、Linux、macOS、Windowsそれぞれの複数リージョンの成果物を必須にしました。各成果物をオフラインで検証したうえで、保存したプロジェクト内のファイル、切り出しの識別情報と位置、合成後の検出信号の識別情報、ステレオPCMを照合します。報告には単一リージョンの結果も残し、検証済みの複数リージョン入力とOSごとの出力の最大差を追加します。 [OS間の比較](../../../../examples/sdk/tools-editing/compare_clap_sidechain_platforms.py)

テンポ変更の試験では、同じ検出リージョンをソースTick 32から96に配置し、Tick 64で128 BPMから96 BPMへ変えます。48 kHzではどちらもフレーム750から始まり、終端は一定テンポの2250に対し変更ありでは2500です。素材は保存したサンプルレートで再生を続けます。2つの参考ホストとオフラインの検証ツールが全3000フレームを照合し、OS間の比較ジョブでは両方の成果物を必須とします。

端数のある位置では、参考ホストはタイムラインと素材の正確な半開区間に入る整数フレームを出力します。最初の出力は開始位置を切り上げたフレームに置き、素材の正確な端数位置を線形補間します。次のサンプルが保存範囲外なら、範囲が終わるまで最後の有効サンプルの値を使います。観測記録には切り出しのハッシュとともに、境界を正確な分数で、出力フレーム数を整数で記録します。この補間方法は参考ホストの方針です。

両SDKで、保存したネイティブAudio Regionの配置を取得できます。束縛済み素材のサンプルレートにおける正確なタイムライン境界と、保存済みの切り出しを返します。CLAPの参考ホストは、一定テンポ、テンポ変更、端数フレームの試験でこのAPIを使います。 [ネイティブAudio Regionの配置](../sdk/API_REFERENCE.md#read-a-saved-native-audio-region-placement)

一括取得は同じ配置情報を要求順で返します。CLAPの参考ホストは一度の上限付き検索で全検出リージョンの配置を読み、素材のサンプルレートごとに正確な境界位置を計算します。

端数フレームの試験では、ステレオの主入力にもネイティブリージョンの配置を使います。48 kHzでは、保存された素材をフレーム399から1898まで再生し、範囲外は無音です。検出入力は後から始まります。両入力の観測記録に切り出し範囲と合成後のFloat32信号を記載し、オフライン検証ではコンプレッサーの出力に先立ち、主入力の配置を確認します。

ネイティブ観測記録に、2つの入力と出力のサンプルレートおよびチャンネル順を記録します。別の参考アダプターは48 kHz、主入力はステレオの左・右、検出入力はモノラルという要求で、検証済みの端数フレームOSTFPを開き直します。実行ツールは、保存済みのアーカイブ、要求が変更されていないこと、取得したPCMと入力の観測を検証します。左右を逆にした指定は音声処理前に拒否します。 [ネイティブ再オープン用ツール](../../../../examples/sdk/tools-editing/run_clap_sidechain_host.py)

```sh
python -B examples/sdk/tools-editing/run_clap_sidechain_host.py REPLAY_DIR/native-detector-fractional HOST_RUN --native-regions --host-name "CLAP reference" --host-build BUILD_ID --host-adapter node examples/sdk/tools-editing/clap-sidechain-reference-adapter.mjs CLAP_PROBE CLAP_MODULE
python -B examples/sdk/tools-editing/check_clap_sidechain_evidence.py HOST_RUN --verify-native-regions
```

OS間の比較では、各OSのネイティブアダプターで取得した結果も検証します。検証済みの端数フレームの成果物から期待される再オープン要求を再構成し、保存された要求のハッシュと入力の観測を確認して、ステレオPCMを照合します。報告には各OSの要求ハッシュと最大サンプル差を記録します。 [OS間の比較](../../../../examples/sdk/tools-editing/compare_clap_sidechain_platforms.py)

CLAPの配布試験では、ネイティブホスト実行ファイルとモジュールを次の場所に保存する。 `sidechain-replay/reference-binaries`」利用 `--require-reference-binaries` を指定すると、再生記録のサイズとハッシュを照合できる。この照合はホストアダプターの要求とPCM結果とは別に記録される。

44.1 kHzの試験はネイティブWAV素材を使い、CLAP参考コンプレッサーを同じサンプルレートで起動します。主入力の正確な開始位置は367.5フレーム、後から加わる検出リージョンの開始はフレーム735、50 msのリリースは2205フレームです。両参考ホストと別プロセスの再オープン用アダプターがステレオ出力を照合します。このアーカイブの観測記録を48 kHzと記載すると、オフライン検証で拒否されます。OS間の比較では44.1 kHzの再オープン記録も必須とし、Linux・macOS・Windowsで要求、パッケージの内容、ステレオPCMを照合します。

リージョンゲインの試験では、ステレオの主入力と後から重なるモノラルの検出リージョンを、合成前に半分の振幅にします。先に流れる検出リージョンは元のレベルを使います。記録には保存したゲインと元のクロップのハッシュが入ります。オフライン検証では入力を再構成し、別プロセスの再オープン分を含めてコンプレッサーの出力を照合します。

ネイティブのタップ位置試験では、同じ音声リージョンでプリ／ポストフェーダーの出力を比較します。観測記録には、リージョンを合成した音声とルーティング後の検出信号それぞれのハッシュを保存します。オフライン検証ではOSTFPから両方を再構成し、観測記録のタップ位置の改変を拒否して、再オープン後のステレオ出力を照合します。

ネイティブのミュート試験では、送信元チャンネルをミュートしたポストフェーダー経路を再オープンします。followMute を有効にすると検出信号が無音になり、コンプレッサーは主入力をそのまま出力します。無効にすると、送信元をミュートする前と同じ出力になります。両ケースとも元のリージョン合成結果を観測記録に保存し、経路適用後の検出信号を照合します。

無効なネイティブ経路の試験では、送信元チャンネルをミュートせずに経路だけを無効にします。ホストはエフェクトを復元し、経路と実ポートの対応を確認してから、無音の検出信号を渡します。観測記録には元のリージョン合成結果と経路の無効状態を保存し、経路を有効とした記録はオフライン検証で拒否します。

無効なネイティブ検出経路は、保存した素材への束縛がない場合も再オープンできます。観測記録には未束縛の素材IDと無音の検出信号のハッシュを残します。元のパッケージと保存された経路を維持します。同じ経路を有効にした試験では、出力が作られないことを確認します。

ゲイン編集の試験では、WAV素材が未束縛の無効なネイティブ経路で変更をプレビューします。TypeScriptとPythonは同じ内容のパッケージを作ります。確定後は経路ゲインとProductionのハッシュが更新され、未束縛の素材参照は保持されます。保存後とUndo後に再オープンしてもステレオ出力は一致し、Undoで元のパッケージをバイト単位で復元します。

参考実装の再束縛試験では、Production素材が未束縛のOSTFPへ元の検出用WAVを渡します。確認済みのパッケージの識別情報、保存済みのWAVのハッシュ、長さ、音声レイアウトを照合します。保存候補にWAVとManifestの束縛を加え、ProductionとScoreの元のバイトを保持します。Windowsで無効と有効の両経路を照合し、古いプロジェクト、バイトが異なるWAV、束縛済みの素材を拒否します。

TypeScript、JavaScript、Pythonで、OSTFP 2.0.0の未束縛のProduction音声素材を指定し、元のWAVを束縛できます。Musical ExpressionとPortable DSPは、原本のバイト、ProductionとScoreの照合情報、既存の束縛を保持します。埋め込み履歴はプロジェクトと証拠の原本を保持します。CLAPと配布の試験で両SDKの保存候補を照合します。 [API契約](../sdk/API_REFERENCE.md#bind-the-original-production-wav)

配布試験ではプラグインを持たないOSTFPでもステレオ録音を束縛します。選択した音声リージョンの配置、別の素材の未束縛状態、両SDKのメンバー内容を照合します。別のプロジェクト、音声や宣言レイアウトの不一致、二重束縛や出力パスの衝突、アーカイブ上限の超過は拒否します。

明示的な確認オプションを指定すると、編集前のOSTFPを履歴に保存し、新しいWAV束縛を持つManifestに対応するパッケージ証拠を再発行します。試験では元の証拠ZIPを復元し、新しい再現性の判定が未確認であることを照合します。両SDKはJSONの数値表記が異なる場合も同等の証拠文書を作成します。

Windowsの参考例では外部WAVを読み込み、束縛済みOSTFPを新規ファイルに保存し、元のZIPをさらに別の新規ファイルに復元しました。既存の出力先と未知の履歴IDはいずれも拒否されました。ファイルへの書き出しと復元を検証済みです。DAW本体の保存とUndoはホストの改訂を照合する処理で検証する必要があります。

インストール済みのTypeScriptとPython SDKでSQLiteを使い、改訂を照合する保存とUndoも検証します。両SDKで保存済みアーカイブを再度開き、元のバイト列を復元し、遅れて届いた保存やUndoが先に確定した改訂を上書きしないことを確認します。

両SDKで、同じOSTFPに二つのWAVをそれぞれ確認して束縛します。最終版の証拠は両方のWAV束縛を参照します。各履歴IDを指定すると対応するOSTFPをバイト単位で復元できます。

プロジェクトを開き直して、二つのネイティブAudio Regionの配置を一度に読み取ります。試験では各WAVのサンプルレートに基づいてチャンネル、素材内の切り出し、タイムライン上の位置を照合します。二つ目を束縛する前に両リージョンを指定すると、未解決の素材が報告されます。

デバイス不要の試験で、再読込した切り出し範囲から48 kHzの符号付き16ビットステレオPCMを出力します。参考処理はレート変換時に直前のサンプルを保持し、モノラル素材を両チャンネルに配ります。リージョン間の無音を含めて両SDKの出力がバイト単位で一致します。この処理方法は試験用です。

参考ホストが作る試験ではモノラル素材の切り出しだけを短くします。両SDKで変更後のパッケージを再読込し、参考PCMでステレオ部分とその後に続く無音を照合します。二つのWAVと元のパッケージを履歴に保持します。Pythonホストは改訂を照合してこの変更の保存とUndoを検証します。

同じ切り出しを、デバイスを使わないProductionと束縛済みのネイティブPCM WAVを対象としたTypeScriptとPythonの内部処理で保存候補にします。二つの素材フレーム項目だけを変更し、Productionのハッシュを更新し、新しい状態に対応する確認済みパッケージ証拠を再発行します。配布版の試験ではバイト列の保持と復元、変更がない場合、古い編集元、証拠の確認漏れ、長さゼロ、素材範囲外を照合します。

TypeScriptとPythonのパッケージ入口からネイティブAudio Regionの切り出しを準備できます。同じ試験で証拠付きの編集と履歴を追加しない通常のパッケージを検証します。プレビュー、条件付き保存、Undoはホストが管理します。

SQLiteの参考ホストはプレビュー時の改訂とチェックポイントのバイト列で切り出し候補を準備します。プレビューは現在の改訂と保存記録を変更しません。同じプロジェクトの別の切り出しが先に保存された場合は古い確定を拒否し、保存記録を作りません。確定済みの保存を再送すると後続の編集やUndoを上書きせず元の保存記録を返します。

両SDKはネイティブの切り出し時に、資源宣言だけを持つExpressionとDSPのProduction参照ハッシュとManifestの項目を更新します。再読込して同じ共有資源と元のWAVバイト列を照合します。演奏表現レーンがある場合はより広い検討が必要なため拒否します。

複合試験ではManifestのProductionより前に付随文書を宣言します。一度の切り出しで、両SDKはExpressionのハッシュを更新し、Production参照のないDSP文書をバイト単位で保持し、更新された宣言に対応する証拠を再発行します。履歴IDを指定して切り出し前のアーカイブをそのまま復元します。

両SDKで、切り出しと同じ依存関係・証拠の扱いでネイティブAudio RegionをSource Tick単位で移動できます。48 kHzの参考PCMではモノラル部分が11250フレーム目から5625フレーム目に移り、ステレオ部分は完全に保持されます。負の開始と終端が安全なTickの範囲を超える移動を試験で拒否します。

二つ目の移動試験では128 BPMから96 BPMへのテンポ変更をまたぎます。両SDKはネイティブ素材の切り出し範囲を保持し、48 kHzのフレーム位置を同じ分数と丸め後のインデックスで取得します。二つのSQLite参考ホストで、プレビュー、保存、古い確定、Undo、元の保存記録の復元を検証します。

重なりの試験では二つの通常リージョンを同じTick区間に置き、両方のWAVとフェード項目を保持します。両SDKが返すパッケージはバイト単位で一致します。共通のProduction検証がリージョン長を超えるフェード合計を拒否し、Audio Take Groupが管理するプロジェクト内での移動も拒否します。

デバイスを使わない重なりの試験では、開き直した二つのリージョンを、保存済みのTick単位の線形フェードを使って48 kHzで出力します。両方を加算してから一度だけ符号付き16ビットPCMに丸めます。フェードの境界で手計算したサンプルを含め、JavaScriptとPythonの全47ステレオフレームが一致します。サンプルレート変換では直前の素材サンプルを保持します。

可変テンポの試験ではステレオのフェードインの途中で128 BPMから96 BPMに変わります。両参考ホストは各Tick境界の正確なフレーム位置を使い、出力サンプルごとにフェードを評価します。テンポ境界の前後を含め、ステレオPCMの全86フレームがバイト単位で一致します。

有限Visitは元のタイムラインから [0, 1) と [2, 3) を選び、その間に切り替えが生じます。両参考ホストは元のリージョンのオフセットと、切り替え点での小数フレームの再生時刻を使います。保存済みフェードアウトへの入り口を含め、55フレームのPCMがバイト単位で一致します。

二度目のVisitは次のPerformance Tickから同じ二つの素材区間を繰り返します。両SDKは各Visitで同じ素材範囲とネイティブ位相を返します。参考ホストは二つのVisitで出力サンプルクロックを共有するため、繰り返しの先頭の小数フレーム位相は異なります。全110ステレオPCMフレームがバイト単位で一致します。

Audio Take Groupに保存した上書きは、二回目のVisitだけでルームCompを明示的な無音にします。両参考ホストはSDKが返す有効なAudio Regionの区間を使います。最初の55 PCMフレームは通常の繰り返しと一致し、二回目にはステレオ素材だけが残ります。元のルームWAVは束縛とバイト列を保持します。

別の試験では二回目のVisitだけ別のルームCompを選びます。両SDKはそのVisitで束縛済み出力を再生対象とし、Visit外の同じSource Tickでは保存済みの既定値を保持します。両参考ホストのPCMは元の一回目を含む全110フレームで一致し、二つのルームWAVも保持されます。

Windowsのフィクスチャは、確認済みのOSTFPから二回目のVisitの選択候補を作り、元のOSTFPを履歴に保持する。PythonはSQLiteでプレビュー、保存、古い保存の拒否、Undo、古いUndoの拒否、保存結果の再取得を検証する。JavaScriptは候補を開いて履歴を復元し、復元した各メンバーを独自にWAVを紐付けた結果と照合する。Productionの選択を書き込むのはフィクスチャ。汎用SDKライターと独立したDAWでの検証が残る。

TypeScriptとPythonの公開APIは、有限VisitにComp IDまたは明示的な無音を指定する候補を作ります。解除APIは該当する指定を削除し、Audio Take Groupの保存済み選択で再生するようにします。指定のないVisitを解除すると元のアーカイブを返し、別のVisitの指定は保持します。デバイスがなく、素材の宣言だけを含むExpressionやPortable DSPの付随文書があるOSTFPも対象です。SDKは既存のProduction参照のダイジェストを更新し、Productionへの参照を持たない文書と共有素材を保持します。コマンド例は結果ごとに新しいファイルを作成します。

JavaScriptとPythonの参考ホストは、二回目のVisitの明示的な無音を解除する候補をプレビューし、SQLiteで改訂を照合して保存します。Undoはホストが保持していたOSTFPのバイト列を復元します。別のCompを選ぶ編集がすでに保存されている場合、古い保存やUndoでもその編集を保持します。両ホストが各結果を開き直し、一回目の明示的な指定を確認し、既定の選択、無音、別のCompの各再生結果でステレオPCM全110フレームを照合します。独立したDAWでの検証が残ります。

Visit別Compのライターは、明示的なパッケージ証跡の確認情報も受け取ります。対応する付随文書の参照を更新し、元のOSTFPをバイト単位で保存して、更新後のManifestに対して証跡を再発行します。参考ホストで確認済みの編集を2回行い、改訂を照合する保存とUndoを検証しました。各ホストは自分が保存した2つの原本を正確に復元します。両言語で保持対象のメンバーはバイト単位で一致し、再発行された証跡が示す内容も対応します。履歴の識別子は各ホストのアーカイブのバイト列に対応します。

Visit別Compの編集は、組み込みの基本ディメンションを使い、曲全体またはCoreトラックを対象とするSource TickのExpressionレーンを保持します。両SDKでCompの指定と解除の後に、レーンの対象と補間値が一致することを確認します。Productionの対象には別の編集契約が必要です。

Visit別Compの編集は、必須のメイン入力が一つでグラフパラメーターがない、独立したゲイン・FIRのエフェクトやユーティリティも保持します。検証用のFIRはProductionの固定WAVを係数に使い、そのWAVを使うComp出力を繰り返しのVisitで切り替えます。明示的にグラフを実行すると、指定と解除の前後で同じ結果になります。ライターは束縛済みのカーネルを確認し、既存のProduction参照だけを更新します。サイドチェーンとレンダー代替は対象外です。

Visit別Compの編集は、対応グラフを一意に割り当てたAudio Track上の有効なPortable DSPエフェクトも扱えます。参考ホストは保存したトラック、デバイス、グラフ、マスターへの経路を解決します。Visit開始位置に対応する、選択済みのネイティブAudio Regionの1フレームを読み、グラフを明示的に実行します。既定のComp、別のComp、無音、指定解除で、両SDKは期待どおりのサンプルを出力しました。チャンネル幅の合わないスロットは拒否します。ミキサー全体のレンダリングとネイティブプラグイン経路の検証は残ります。

ルーティングの検証では、連続する48 kHzの出力クロックで2回のVisitのルーム信号全体を一度に2タップFIRへ渡します。直接計算した畳み込みと比べて、再生位置が飛ぶ箇所と繰り返しの境目で直前のサンプルが寄与することを確認します。両参考ホストは処理したルーム信号と未処理のステレオトラックをミックスしてからPCM16に量子化し、既定のComp、別のComp、明示的な無音、指定解除の全状態で全110フレームが一致します。1回目のVisitは4つの状態で一致します。この検証は固定入力一つを持つ保存済みの音声トラックエフェクトを対象とします。一般的なミキサールーティングの検証が残ります。

4スロットのAudio Trackを使う検証では、保存された順序でゲイン、ハードクリップ、FIRを処理し、もう一つのゲインデバイスをバイパスします。2回目のVisitでCompを切り替えた後、両SDKで全110フレームのPCMが一致します。ゲインとハードクリップの順序を逆にすると出力が変わり、ゲインゼロのデバイスのバイパスを解除しても出力が変わります。1回目のVisitの一致と各対照結果によって、参考ホストが保存済みの順序とバイパス指定を使うことを確認できます。

4スロットの証跡付きフィクスチャでは、上書き指定の解除をプレビューして保存し、Undoで別のCompを選んでいたOSTFPをバイト単位で復元します。競合する編集が先に保存された場合は、明示的な無音指定が保持されます。SQLiteを使う両参考ホストが各結果を開き直して全110フレームを出力します。再発行した証跡は更新後のDSP文書を参照し、チェーンは同じスロット順、バイパス指定、カーネルWAVを使います。この検証では明示的なメイン入力を一つ使います。

検証用のサイドチェーンは、繰り返すルームトラックを別のAudio Trackのコンプレッサーの検出ポートへ送ります。参考ホストは保存済みのポート束縛、Visit再生の通過条件、束縛済みAudio Region区間を使って入力信号を作ります。両SDKで検出信号の全110フレームが一致します。ポストフェーダーでは信号が半分になり、ミュートへの追従や接続の無効化では入力がゼロになります。明示的な無音指定は2回目のVisitだけをゼロにします。ミュートに追従しない場合はマスター出力へのルートが抑止されても検出信号が残ります。

直列Portable DSPレンダラーには、グラフのポートIDを指定してサイドチェーン信号を一つ渡せます。両SDKで110フレームのVisitのコンプレッサー出力を照合し、任意入力の無音、必須信号の欠落、ポートと入力長の不一致、テールのゼロ、処理上限、非有限の検出フレームを検証します。ホストがサイドチェーン信号を組み立てて渡します。

Visit別のComp編集は、Audio Trackから単一コンプレッサーのPortable DSPグラフに直接送る保存済みのモノラル・ステレオ経路に対応します。ステレオの参考テストでは、2回目のVisitで検出信号のピークが左から右へ移り、出力の左右に同じゲインがかかることを確認します。両SDKで指定を解除して再読込し、48 kHzの全110フレームを照合します。改訂を確認する保存とUndoを検証し、ステレオの検出入力につながるモノラル経路は拒否します。独立したDAWでの適合検証は残っています。

参考ホストは、固定ゲインの挿入エフェクトが保存された検出信号の送信元も再生します。4倍のゲインは両方のタップに反映され、ポストフェーダーでは保存されたチャンネルの0.5倍のゲインもかかります。バイパスすると元の検出レベルに戻ります。参考テストでは、モノラルの全110フレームを照合し、Visitの編集、保存、Undoでインサート、タップ、経路を保持することを確認します。

別の送信元の参考テストでは、保存した順序でゲインとハードクリップを適用し、その後のポストフェーダーから信号を取ります。エフェクトの順序を入れ替えたり、フェーダーを先に適用したりすると、検出信号は変化します。両SDKでモノラルの全110フレームを確認し、2回目のVisitの指定解除、保存とUndoで2スロットのチェーンを保持することを検証します。

検出信号の送信元に置いた2タップのインラインFIRは、再生位置のジャンプと繰り返すVisitの境目をまたいで処理を続けます。2回目のVisitを無音にすると、その最初のフレームだけに前のVisitの成分が残ります。両SDKで検出信号とコンプレッサー出力を直接計算した値と比較し、編集時にカーネルを保持し、依存関係の検証上限を超える係数を拒否します。

同じ2タップのFIRで、Manifestの明示的な束縛をたどって係数ファイルを読めます。両SDKで2回目のVisitの選択、無音、指定解除を試し、インライン係数の場合と検出信号・コンプレッサー出力の全110フレームが一致することを確認します。保存時は係数のバイト列を保持します。束縛の欠落、係数の個数の不一致、非有限の係数は拒否します。

両SDKで、束縛したFloat32 WAVから2フレームを使うFIRを、同じインライン係数の参考値と照合します。使用する範囲はWAVの先頭フレームより後から始まり、編集を保存しても素材全体を保持します。WAVの範囲外、サンプルレートの不一致、チャンネル数の不一致を拒否します。

ステレオWAVの参考テストでは、左右で異なる係数をparallelで割り当て、コンプレッサーが両出力チャンネルに同じゲインを適用することを確認します。同条件のmono-sharedでは、左の検出信号を保ったまま右の検出信号が変わります。両SDKがVisitの編集、保存、UndoでWAVと経路を保持し、ステレオのparallelカーネルにモノラルWAVを使うと編集を拒否します。

側鎖の確認APIから保存した送信元のパンを取得できます。参考ホストはリニアなステレオバランスで、パン中央と+0.5を比較します。パンを設定しても、プリフェーダーにはゲインもパンもかかりません。ポストフェーダーでは中央時の左レベルが半分になり、右は変わりません。Visitの編集、保存、Undoでパンを保持することを確認します。このバランス方式は参考ホストが採用しています。

段階式パンの参考テストでは、再生位置が飛んだ後も各Visitの元のSource Tickで保持値を読みます。最初は保存した+0.5を使い、飛び越えたTick 1の変更によりSource Tick 2では−0.5になります。2回目も同じ切り替えをたどります。両参考ホストがポストフェーダーの検出信号の変化、プリフェーダーの一致、Visit編集・保存・Undo後のレーンの保持を確認します。

同じ検出信号の送信元に段階式のフェーダーとパンを設定しました。フェーダーが半分から等倍に変わると、ポストフェーダーの検出信号の振幅はパンだけを変えた対照ケースの2倍になります。両参考ホストが各Visitでこの変化とプリフェーダー信号の一致を確認します。保存とUndoで両方のレーンを保持します。

線形ゲインとパンの参考テストでは、テンポとVisitの区間から全110出力フレームの小数付きSource Tickを求めます。参考ホストは連続したカーブ上で整数Tickの評価値を補間し、直接計算した値と照合します。再生位置のジャンプ、反復、コンプ編集の保存を通して両方のカーブを保持します。フレームごとの評価方法は参考ホストが採用しています。

別の線形オートメーションの参考テストでは、パンの最初の点より前は保存値を使い、再生位置が飛んだ後はフェーダーの最後の値を保持します。両参考ホストが全110フレームを区間ごとの計算値と照合し、保存とUndoで両レーンを保持します。反復する各Visitも、元のSource Tickに対応する区間を使います。

保存済みOSTFPで、エフェクトを持たない2本のステレオAudio TrackをエフェクトのないBusに直接出力し、そのフェーダー後のミックスを検出器へ送る。WindowsのJavaScript・Python参照ホストは110フレームを照合し、反復区間の指定解除と明示的な無音で同じ保存候補を生成した。片方を無音にしてももう片方の寄与が残る。改訂を確認した保存と元のバイト列へのUndoで経路とWAVを保持し、入れ子のBusは拒否される。 [Fixture](../../../../tools/check_production_wave_binding.py)

同じBusでフェーダー前の信号も供給できる。WindowsのJavaScript・Python参照ホストは、保存されたBusの減衰と右寄りのバランス、および両方のミュート設定で110フレームを照合した。Busのミュートはマスターへの経路を閉じる。接続がソースのミュートに従わない設定なら、検出用ミックスは維持される。反復区間の指定解除を保存・Undoしても、取り出し位置とミュート設定を保持する。

Visit編集APIは検出用Busと、それへ直接入力する2本のAudio Trackの段階式・線形ゲインとパンを保持する。WindowsのJavaScript・Python参照ホストで、元のSource Tickに対応する110ステレオフレームを照合した。入力側の制御は合流前にそのトラックの信号だけに作用し、Busの両方の取り出し位置へ届く。Bus自身の制御はフェーダー後だけに作用する。保存と正確なUndoでは入力レーンとWAVを保持した。この例でコンプレッサーを置いたチャンネルへのオートメーションは拒否される。 [Fixture](../../../../tools/check_production_wave_binding.py)

Windowsの単一エフェクトのフィクスチャでは、一方の入力にクリップ処理をかけてからオートメーションでフェーダーを制御し、Busで合流する。両参照ホストで110ステレオフレームの検出信号とコンプレッサー出力を照合し、処理順を逆にした場合の違いと、バイパス時にエフェクトなしの対照と一致することを確認した。反復区間の指定解除でもグラフを保持し、Undoで元のアーカイブを完全に復元した。同じスロットのtanhサチュレーターは拒否する。

もう一つの例では、左右で係数が異なる2タップのWAVカーネルを、Busへ出力する片方のAudio Trackに紐付ける。両参照ホストで、元の再生位置のジャンプと反復をまたいでFIRの履歴が継続することを確認した。片方を明示的な無音にした反復では、直前のサンプルがもう1フレームだけ残り、もう片方のトラックは鳴り続ける。保存と正確なUndoでWAVのバイト列と紐付けを保持する。紐付けがない場合と、DSPの検査上限を超えるステレオカーネルは拒否される。

Busへ直接出力するトラックでは対応するソースエフェクトを直列に使える。Windowsの両参照ホストで、ゲインの後にハードクリップをかけた場合と逆順の場合で、合流前の信号が異なることを確認した。ゲインをバイパスするとハードクリップのみの対照と一致した。反復区間の指定解除を保存しても両グラフとデバイス順を保持し、Undoで元のアーカイブを復元した。

検出用Bus自体にも同じソースエフェクトを配置できる。Windowsの両参照ホストで、ステレオの合流後、検出信号の取り出し前にハードクリップを適用し、両入力を別々にクリップした場合と区別した。Busのフェーダーとパンはフェーダー後の取り出し位置にだけ作用する。バイパスで未処理の合流信号に戻り、反復区間の指定解除の保存と正確なUndoでグラフと経路を保持する。無関係なBusのエフェクトはこの編集APIでは対応しない。

Visit編集APIは、検出用Busへ直接出力するステレオトラックを3本以上扱える。3入力の例では、3本目は右チャンネルだけに寄与し、ミュートすると2入力の対照と一致する。フェーダー前後の両方と反復区間の明示的な無音で、ほかのトラックの信号が残る。同じBusの異なる取り出し位置を2台のコンプレッサーが参照できる。検査上限を超えた経路は保存候補を作る前に拒否する。

Visit編集APIは検出経路上の入れ子のステレオBusも保持する。Windowsの例では内側のBusが最初の2本をクリップし、ゲイン、パン、ミュートを適用してから、検出用Busが3本目を加える。両SDKでフェーダー前後の取り出し位置、内側のBusの段階式オートメーション、反復区間の明示的な無音、改訂を確認した保存と正確なUndoを照合した。この範囲では循環配線と、入力が1本だけの内側Busを拒否する。

検出経路は有効なステレオSendも受け取れる。Windowsの両参照ホストで、メイン出力を別途マスターへ送るトラックについて、保存されたSendのゲインとフェーダー前後の取り出し位置を照合した。Sendの無効化やソースのミュートは、その検出信号への寄与だけを外す。反復区間の指定解除を保存し、正確にUndoしても、Sendと別のメイン出力を保持する。

Visit編集は、検出経路にあるBusのステップ式ミュートを保持する。Windowsの試験では、元の曲位置が飛んだ後にBusの通常出力が止まる。検出信号は設定に従ってミュートされ、反復の冒頭で再開する。JavaScriptとPythonで110フレームを比較し、改訂を照合する保存と正確なUndoを確認する。

多段Busの試験では、検出用Bus自体をミュートし、 `followMute` をオフにした状態で、上流Busのステップ式ミュートも確認する。上流Busがミュートされる間も検出器には別経路のトラックが届き、反復の冒頭で上流の信号が戻る。Visitの上書きを解除した後も同様に照合し、改訂を確認した保存と正確なUndoを検証する。

Visit編集は、検証済みの検出経路にあるAudio Trackのステップ式ミュートも保持する。Windowsの参照ホストは、元の曲位置のジャンプと反復にわたり、検出ポートへの直接入力を両方のミュート設定で照合し、ミキサー出力とフェーダー前Sendからの信号も照合する。上書きを解除して保存とUndoを行ってもレーンが保たれる。無関係なトラックのミュートレーンは拒否する。

連続したVisitの試験では、ソース区間内にステップ式ミュート点を置く。48 kHzで検出ポートへの直接入力とBus経由の信号は0始まりの24・79フレーム目で切り替わり、55フレーム目でミュートが解除される。Windowsの参照ホストはミュートあり・なしの比較用信号と照合し、Visitの上書き解除後も切り替わりが維持され、正確にUndoできることを確認する。

Windowsの参照ホストでは、トラックがミュートされるのと同じSource Tickで有効になるフェーダー前Sendも検証する。Sendの信号はトラックのミュート解除後に届き、Busへの別入力はその間も残る。110フレームの照合には、最初のVisit、反復、上書き解除後の再生を含め、改訂を確認した保存と正確なUndoを検証する。

Visit編集は、検出経路上のAudio Trackにある、素材を結び付けた通常のネイティブAudio Regionのゲインとミュートを保持する。Windowsの参照ホストは、独立して制御したリージョンと影響を受けない他の2入力を110フレームで照合する。終端の値がリージョンを延長しないこと、保存とUndoでレーンが保たれること、Comp管理下や経路外の対象が拒否されることを検証する。

直接検出入力とソーストラックのFIRエフェクトを使い、Windowsの参照ホストで小数Source Tickの線形リージョンゲインを110ステレオフレーム照合する。FIRの後にゲインを適用した場合にサンプルが異なること、リージョンゲインは終端を含まないこと、別トラックのVisit上書き解除後も検出入力が変わらないことを確認する。

このVisit編集は、素材が結び付いた通常のリージョンを、fit方式かつfollowRateの場合にも扱う。Windowsの参照ホストでは、小数Source Tickを先頭からずれた63フレームの素材範囲へ対応付け、110ステレオフレームの直接検出入力で線形ゲインを比較する。Visitの上書きを解除しても素材範囲と方式が保たれることを確認する。音程を維持するfitと、素材をはみ出す範囲はこの編集で拒否する。

2つのホストが補間したリージョンゲインを独立にdBから振幅へ変換する部分は、言語間で絶対誤差1e-14以内のサンプルを照合する。各ホストは自身のサイドチェーン入力のダイジェストを厳密に確認する。ほかのディテクター試験は従来の照合方法を使い、保存プロジェクト、結び付けたWAV、Undoのバイト列も完全一致で確認する。

Windowsの参照ホストでは、同じ検出元トラックで重なったnativeとfitのリージョンを共通のFIRの前で合流させる。fitをミュートするとFIRへの新しい入力が止まるが、フィルターには前のフレームが残る。nativeは再生を続ける。反復、Visit上書き解除、保存とUndoを照合する。

TypeScriptとPythonのパッケージリーダーは、素材が結び付いたfit Audio Regionのフレームを問い合わせられる。リージョン内の整数Source Tickに対し、元の素材上の正確な分数位置と保存済みの音程方針を返す。Windowsの試験では、切り出しとリージョンの非ゼロ開始位置、除外される終端、両方の音程方針と拒否条件を照合する。

fitのフレーム一括取得は、一度のリージョン探索で整数と分数のSource Tickを変換する。Windowsの参照ホストは110フレームの検出信号の素材位置を求め、試験データで期待するPCM位置と照合する。順序がばらばらでも重複していても入力順を維持する。分数の組が不正、位置が範囲外、検査予算を使い切った場合は、リクエスト全体が失敗する。

PlanのSource Tickを読むAPIは、順序付き有限Visitと保存済みテンポマップから出力フレームを元の曲位置へ対応付ける。Windowsの試験では、テンポとVisitの整数・分数境界、重複や順序を入れ替えた入力、fitリージョンの一括取得へ渡した110フレームを検証する。

ScoreだけのOSTFPを使い、96.100000000000001と96.1のテンポ値を検査する。浮動小数点数に丸めると同じ値になる場合でも、Windowsの参照ホストは異なる分数結果を得る。Visitの順序番号を維持して保存配列を逆順にしても結果は一致する。順序番号の重複は拒否する。

TypeScriptとPythonのfitリージョン一括APIは、Planの出力フレームAPIが返す正確なSource Tickの分数を受け取る。入力と既約分数の結果について、分子・分母それぞれの上限は4096ビット。

nativeリージョンの一括APIは、リージョンの保存された開始位置からのスコア時間を素材のサンプルレートで積分する。切り出し内では正確な素材フレームを返し、リージョンの範囲外や切り出し終了後では空の位置を返す。

nativeリージョンの参照試験は、48 kHzのPlanと紐付けた44.1 kHzのWAVを使い、実際のステレオPCM16を110フレーム読み出す。JavaScriptとPythonで、切り出し終了とVisit反復をまたぐ連続読み出しを、個別に要求した区間の読み出しと比較する。

検出用のソース経路につながるSendは、保存時に無効でも、段階式オートメーションで有効にできる。Windowsの両参照ホストで、ジャンプと反復をまたぐSendの段階式・線形ゲインを照合した。編集APIは有効になる可能性のあるSendとソースを依存関係として検査し、保存と正確なUndoでレーンを保持する。検出経路の外にあるSendのオートメーションは拒否する。

モノラルの検出用Busはモノラル入力を受け取れる。WindowsのJavaScript・Pythonの試験では2本のモノラルWAVを使用し、それぞれの信号とBusの合流結果を照合した。Busのハードクリップとバイパスを使い、フェーダー前後の両方を確認した。反復区間で片方を明示的な無音にしても、もう片方の信号は残る。保存と正確なUndoでWAVと経路を保持する。

Visit編集APIは、モノラルトラックと独立したステレオトラックをステレオの検出用Busにつなぐ配線を保持する。Windowsの参照ホストで、同じプロジェクトの110フレームを、モノラルを左右へ等倍で送る場合と等電力のセンターパンで照合した。ホストのパン則に応じて検出信号は変わる。両SDKは保存と正確なUndoで配線と素材を保持し、ステレオの検出ポートへモノラルを直接つなぐ経路は拒否する。

逆方向のミキサー経路も保持できる。ステレオトラックとモノラルトラックをモノラルの検出用Busへ送る。Windowsの参照ホストで、同じプロジェクトの110フレームを、左右の平均と等電力係数によるダウンミックスで照合した。指定解除と正確なUndoで配線とWAVのバイト列を保持し、モノラルの検出ポートへのステレオ直接接続は拒否する。

証跡付きの保存・Undoの検証には、同じ参照付きFIRグラフを含めます。両参考ホストは、保存後、Undoで戻した原本、競合する編集の各OSTFPを読み直し、同じ入力でFIRを実行します。更新した証跡が編集後のDSP文書を参照することと、Manifestと証跡のダイジェストが一致しても、DSP文書のProduction参照が古ければ再読込が拒否されることを確認します。

リリース試験は、異なる保存開始位置を持つ別々のWAVバインディングから、ステレオ主入力とモノ検出入力を解決する。Windowsのホストは、各切り出し区間、異なるブロックサイズでの出力のサンプル単位の一致、保存済みステレオ主入力への正確な回復を確認する。

JavaScriptとPythonのSDKは同じ保存済み経路とWAV区間を独立に開く。Windowsの試験は両方の切り出し素材を照合し、別々のCLAPプロセスで得た4500フレームすべてのステレオFloat32出力をバイト単位で比較する。

Windowsの参照ホストは、対応するCLAPエフェクトが利用可能な一覧にないときに、保存されたバイパス方針を確認する。プラグインの不在を報告し、主入力をそのままプレビューする。不在時のスコアタイトル編集では2つのWAVとデバイス状態がバイト単位で保持され、サイドチェーン接続も残る。新しいCLAPプロセスは編集後のOSTFPから元の処理音を再現する。

同じ不在時編集と再生の試験を、無音と報告のみのプレビューにも適用する。同じ表示名でIDや形式が異なる候補を一覧に加え、参照ホストは形式とIDの完全一致でレンダラーを選ぶ。保存済みの3つの方針すべてでプラグインの不在を報告する。

CLAPの再生検証セットには、保存したOSTFP、計測したFloat32 PCMと照合記録が入る。独立した検査ツールが保存済みの状態と経路、2つのWAVの切り出し区間、検出信号から計算した応答を照合する。プラグインを起動せずに、外部ホストのステレオPCMも検査できる。

照合ツールは提出されたホスト名、ビルド、入力アーカイブ、PCMの識別情報を新しい記録に残せる。元の入力に照らしてPCMを検査し、プロジェクトの経路復元は未検証と記録する。Windowsの試験は参照ホストの実出力を検査し、別のアーカイブや変更された経路復元の主張を拒否する。

任意のホスト接続記録は、実ポート、送信元チャンネル、デバイス状態と2つのWAV区間を、入力アーカイブと採取PCMに結び付ける。Windowsの参照試験で独立に照合し、異なるポート、送信元、切り出し範囲、デバイスや出力識別情報を拒否する。検査結果には検証セットとの一致と、DAW内部の復元状況がそれぞれ記録される。

保存前後の検証セットは、OSTF Toolsからしきい値と圧縮比を編集し、束縛されたCLAP状態を保存する試験を収録する。新しいプロセスで編集後のOSTFPを開き直し、両方のステレオ出力、接続、入力区間、別インスタンスの状態、ほかのメンバーの保持を照合する。保存後の結果として編集前の記録が渡された場合は拒否する。

ホストの照合記録では、提出された保存済みOSTFPと開き直した後のPCMを検査できる。意図した状態変更と保持された内容をZIPのメンバー順に依存せず比較し、任意の接続記録を提出されたアーカイブに結び付ける。Windowsの参照試験は変更前のPCMと編集対象外のミキサー変更を拒否する。

参照ランナーはアダプターを保存と再読込で別々に起動する。WindowsのJavaScriptアダプターは実際のCLAP試験用モジュールとTypeScript SDKで編集後のOSTFPを書き出し、新たな起動で読み直してステレオPCMと経路の観測を出力する。ランナーは結果を照合し、入力ファイルの変更を拒否する。

Linux、macOS、WindowsのジョブはOSTFPの保存前後の再生、外部キャプチャ、別々のSaveとReopenを共通の配布検査で確認する。macOSとWindowsはLinuxと同じ種類の記録を出力する。共通検査はWindowsでローカル実行済み。

オフライン比較ジョブは各OSの出力を再検査し、保存メンバーと入力の結び付けを比較し、3つの出力のステレオPCM差を計算する。GitHubのLinuxと手元のWindowsでは、各4500フレームがバイト単位で一致した。報告には各OSのネイティブ実行ファイルの識別情報を残す。

TypeScript と Python で、対応範囲内の Production Session の検出入力ゲインを編集できます。Windows の試験では両 SDK が編集したメンバーを照合しました。実 CLAP で約 6.02 dB 下げると検出信号の振幅が半分になり、ステレオ出力は独立計算と一致しました。Score、WAV、ネイティブ状態のバイトを保持し、古い ZIP、異なる送信先、範囲外のゲインは拒否します。 [API契約](../sdk/API_REFERENCE.md#edit-a-saved-sidechain-connection-gain)

ゲイン編集の試験では、同じCLAPエフェクトの別々のインスタンスに検出入力を接続して保存します。2番目を編集しても1番目の接続の項目と無効状態は保持されます。双方を開き直し、1番目の検出入力が無音で、ステレオ出力が元の入力と一致することを確認します。

Windows の参照実装では、実際の検出ポートがモノラルの場合に保存上ステレオと宣言された送信元を音声処理前に拒否します。モノラル WAV が関連付けられ、ポート ID が一致している場合も、宣言されたチャンネル数を照合します。Python、JavaScript、オフラインの証跡検証はいずれも同じ保存ファイルを拒否します。

TypeScript と Python は、保存済みのサイドチェーンをホストから受け取ったネイティブ入力情報と照合します。Windows では CLAP と VST3 を確認しました。macOS の AUv3 参照実装は保存状態を開き直し、モノラル補助入力との一致、ステレオ送信元とメイン入力への誤接続の拒否を確認しました。実際の出力4サンプルも期待値と一致しました。 [ネイティブ入力の照合](../sdk/API_REFERENCE.md#check-a-saved-sidechain-against-a-live-native-input) · [macOS の結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47809251715/job/146595111651)

Windows x64のVST3参照プロセッサーは、再準備後も44.1 kHzと48 kHzのそれぞれで、2通りのブロック分割に対して同一のサイドチェインPCMを出力しました。これらの呼び出し中に、共有Debug CRTとプロセスI/Oの計測で増分は観測されませんでした。対象は参照プロセッサーで、DAWのスケジューリングとデバイス出力は別途計測します。

macOS の AU 再生試験では、異なる開始フレームで切り出したメイン音声と検出信号を使って検証が通過しました。参照検証ツールは、渡された OSTFP から入力範囲を再構成し、保存されたポート照合記録と PCM をオフラインで再検証できます。 [保存済み WAV の検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47810291366/job/146598630208)

macOS で作成した AU の参照キャプチャを取得し、Windows で再検証しました。別プロセスのホスト検証では CLAP アダプターと同じ順序で再読込の引数を渡します。入力 OSTFP の原本、デバイス、ポート、素材範囲、PCM を照合し、記録した結果をオフラインで確認できます。 [AU のキャプチャ成果物](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47811280069/artifacts/16056556104)

別プロセスの実 AU ホストで作った照合結果も Windows でオフライン検証を通過しました。保存ゲインの比較では、CLAP の参照試験と同じ TypeScript と Python の API を使用し、AU の状態と素材範囲を保持します。 [実 AU ホストの成果物](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47812604346/artifacts/16055952336)

保存ゲインの検証ツールは、変更後と元の再読込結果をオフラインで一緒に照合します。Windows の模擬 AU 試験では、異なる TypeScript 出力と、元の再読込結果に差し替えた変更後のキャプチャを拒否しました。 [AU の保存ゲインを検証する](../examples/sdk/tools-editing/README.md#check-an-au-auxiliary-input)

TypeScript と Python は、接続 ID で保存済みのサイドチェーン設定を取得できます。CLAP の参照実装では、タップ位置、ゲイン、ミュート追従に共通の結果を使います。AU の検証ツールでも、保存済みの検出信号を求める際に使用します。 [保存済みサイドチェーン設定](../sdk/API_REFERENCE.md#read-saved-sidechain-controls)

ホストはデバイスIDから、無効な接続も含めて保存済みの経路をProductionの記録順に取得できます。CLAPの再生試験とAUの再オープン用アダプターは、この取得結果から対象デバイスの検出入力への接続を探します。 [デバイスのサイドチェーン接続を探す](../sdk/API_REFERENCE.md#read-saved-sidechain-controls)

macOS で実 AU のゲインを編集し、元のファイルと変更後のファイルを開き直した結果は、Windows の単独検証を通過しました。TypeScript と Python のアーカイブはメンバーのバイトが一致し、変更箇所は指定ゲインと Production のハッシュだけでした。 [実 AU の保存ゲイン成果物](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47814767167/artifacts/16057582836)

任意のローカルPCM16 MCPサーバーは、インストール済みの単体コンプレッサーを公開し、新しいWAV名と処理メタデータを返します。Windowsの標準入出力試験では、異なるブロックサイズでCLIの全出力と一致し、古いライブラリではこの操作が公開されないことを確認しました。 [ローカルPCM16コンプレッサー](../sdk/portable-dsp/README.md#compress-wav-over-mcp)

Portable DSPの単体WAVツールは、左右を連動させたピーク検出の前に検出ゲインを掛けられる。CLI、MCP、保存済み測定の再レンダーで同じ設定を使う。Windowsで、減衰、パックPCM24の検出信号をクリップせず増幅する処理、しきい値と圧縮比の自動化を含む再レンダーを確認した。

[検出入力共有の受入試験](SDK_ADOPTION.md#share-a-saved-detector-between-vst3-and-clap)

スタンドアロンのWAV用サイドチェインでは、変更する項目が異なれば、複数のイベントに同じフレームを指定できる。WAVアダプターはネイティブのコンプレッサーに渡す前にそれらをまとめる。同じフレームで同じ項目が重複した場合は拒否し、測定レポートには入力イベントの件数を保持する。

スタンドアロンのサイドチェイン曲線検査は、同期したWAVと自動化の予定をレンダー前に検査する。CLIはネイティブライブラリ不要。読み取り専用のMCP操作でも同じフレーム範囲、元のイベント件数、統合後の変更フレーム数を返す。

読み取り専用のCLIとMCPの曲線検査は、変更フレームごとに1件へまとめた曲線を返せる。指定されたdB値と省略した項目を保持する。Windowsの参照試験で、返された曲線でレンダーし、出力WAVがバイト単位で一致することを確認した。

読み取り専用のサイドチェイン曲線検査では、両入力WAVと、キー順をそろえた空白なしのUTF-8 JSONで表した元の曲線のSHA-256を取得できる。Windowsで独立に求めたハッシュとの照合、各入力の変更、検査中のWAV変更の拒否を確認した。

スタンドアロンのサイドチェイン曲線レンダーでは、読み取り専用検査のinputIdentitiesを要求できる。CLIとMCPはレンダー前にWAVと元の曲線を照合し、出力を確定する前にWAVファイルの状態を再確認する。Windowsで古くなった入力と確定前に変更された検出WAVを試験した。

スタンドアロンのWAV用サイドチェイン曲線は、しきい値と圧縮比とともに検出ゲインを指定フレームで変えられる。従来のイベントでは直前のゲインが保たれる。Windowsでは、パックPCM24ステレオ検出、ゲインの切り替えと保持、CLI・MCP・保存済み測定からの厳密な再現を確認した。

スタンドアロンのWAV用サイドチェイン自動化では、イベントに変更する項目だけを記述できる。各フレームでは、しきい値・圧縮比・検出ゲインのうち少なくとも1項目が必要。適用される値が同じなら、全項目を明示するイベントと一部を省略するイベントで同じWAVになる。

処理手順のクライアントは、圧縮後のファイルを独立したローカル検査ツールへ渡せます。処理前後の範囲を揃え、チャンネルごとのピークとRMSを返します。WindowsでデコードしたPCMから独立に算出した値と照合し、最後の範囲が短い場合や出力が空の場合も確認しました。 [実測値の比較](../sdk/portable-dsp/README.md#measure-wav-compression)

単体C++ライブラリはインターリーブ形式とプレーナー形式のFloat32バッファーに、先読みなしのサンプルピークリミッターを適用できます。全チャンネル共通のゲインとリリース状態は有効なブロック間で引き継ぎます。Windowsのネイティブ試験とインストール済みライブラリの利用試験は、サンプルの上限、異なるブロックの並び、リセット、無効なブロックの拒否を確認します。 [単体リミッターと設定](../sdk/portable-dsp/README.md#sample-peak-limiter)

両SDKはCore 5.4.0または6.0.0の、前の値を下回らないSource Tick列を、既約分数による正確なフレーム位置と、ちょうど中間なら偶数になるよう丸めたサンプル番号に変換します。保存済みの段階的テンポのBPM表記を使い、ネイティブ音声の位相と同じ方法で積算します。Windowsでは小数のBPM、半フレームの丸め、言語バインディング間でのPortable DSP試聴出力の一致を確認しました。 [Source Tickからフレームへ変換するAPI](../sdk/API_REFERENCE.md#map-core-source-ticks-to-sample-frames)

配布試験は、両言語でインストール済みSDKのSource Frame契約を検査する。Core 5.4の非ゼロ位置、Core 6.0のテンポ変更をまたぐ十進BPMの正確な計算、半フレームの丸め、不正なクロックや上限が含まれる。

共通のSource Frameケースでは、同じCoreのバイト列を4言語の実装に渡します。共通範囲の正確な分数、ネイティブ側で分数の成分が64ビットを超えた場合の拒否、TypeScriptとPythonで丸めた位置が安全な整数の範囲を超えた場合の拒否を照合します。 [共通の試験ケース](../../../../sdk/fixtures/core-source-frame-interop.json)

単体C++のハードクリップは、Float32バッファーにドライブ、処理音の対称な振幅上限、ドライとウェットのミックスを適用します。インターリーブ形式とプレーナー形式を受け付け、ストリーム状態を持たず、非有限サンプルを出力への書き込み前に拒否します。Windows試験では正確な閾値、ブロック分割、インストール済みライブラリからの利用を確認します。 [単体ハードクリップ](../sdk/portable-dsp/README.md#standalone-hard-clip)

単体C++のtanhサチュレーターは、同じ設定とバッファー契約を使い、別のソフトな伝達特性を適用します。Windowsでは伝達特性の出力値、同じビルドでブロック分割を変えた際の完全一致、インストール済みC++ライブラリの利用を検証します。 [単体tanhサチュレーション](../sdk/portable-dsp/README.md#standalone-tanh-saturation)

単体C++ライブラリは、呼び出し元が指定したメモリー上限の範囲内で先読みを行い、ストリーム終端では上限付きで残りのサンプルを取り出せます。Windows試験は、遅延による先頭部分、末尾、ブロック分割、不正入力、リセットを検証します。プラグインからのレイテンシー報告はこの試験の確認範囲外です。 [先読みの例](../sdk/portable-dsp/README.md#standalone-limiter-lookahead)

任意のC ABIは、インターリーブ形式向けの独立リミッターを公開します。インストール済みABIを使うC試験で、先読みなしの設定、先読みを有効にした場合のレイテンシー、残りのサンプルの取り出し、リセットを確認します。WindowsのDLL検証では、追加された3つのエクスポートと、従来のABI版1の26エクスポートすべてを確認しました。 [Cから使うリミッター](../sdk/portable-dsp/README.md#c-abi-sample-peak-limiter)

単体Pythonサンプルはctypesを介して、同じインストール済みライブラリを使います。Windowsでは連続するバッファーをまたぐリリース、リセット、処理途中での数値エラー、リミッター関数を持たない旧版ABI 1ライブラリの扱いを確認します。 [Pythonリミッターの例](../sdk/portable-dsp/README.md#python-sample-peak-limiter)

単体Pythonサンプルは、開始時のレイテンシーを報告し、呼び出し元のFloat32バッファーに残りのサンプルを取り出すこともできます。Windowsでは末尾の一部の取り出し、リセット、不正な容量、先読みなしの処理に対応する旧ABI 1ライブラリを検証します。 [Pythonの先読み例](../sdk/portable-dsp/README.md#python-limiter-lookahead)

WAVリミッターはPCM16量子化後にも振幅上限を適用します。Windowsでは−1 dBFSがPCM16の量子化刻みの間にあるケース、異なるブロックサイズでの出力一致、空や途中で切れた入力、既存ファイルを上書きしないことを検証しました。 [WAVコマンドと記述子](../sdk/portable-dsp/README.md#limit-peak-in-pcm16-wav)

任意のWAV先読みコマンドは、ネイティブ処理の開始遅延を取り除き、末尾に残ったサンプルを使って元の長さを保ちます。Windowsではブロックサイズを変えても出力が完全に一致すること、短い入力、PCM16量子化後も設定した上限を守ることを確認しました。JSON記述子には、正の先読みフレーム数と履歴に必要なバイト数を記載します。 [遅延補正付きWAVコマンド](../sdk/portable-dsp/README.md#limit-wav-lookahead)

任意のローカルMCPサーバーは、対応C ABIを公開しているライブラリでWAVリミッターを検出します。Windowsでは直接CLIと出力バイト列が一致し、古いライブラリではこのツールが公開されないことを確認しました。 [MCPの引数と結果](../sdk/portable-dsp/README.md#limit-wav-over-mcp)

ローカルMCPサーバーは、遅延補正付きのWAV先読みツールを別に検出します。WindowsでCLIとMCPの成果物のバイト列が一致すること、不正なメモリー上限と出力先の扱い、先読みに対応するライブラリと非対応のライブラリで公開される操作が異なることを確認しました。 [先読みのMCP要求と結果](../sdk/portable-dsp/README.md#limit-wav-lookahead-over-mcp)

任意の独立CLAPリミッターは、設定した先読み長をCLAPのレイテンシー拡張で報告します。Windowsのホスト試験では、2つのサンプルレートで48フレームと45フレームを確認し、音声の位置揃えと再アクティブ化も検証しました。独立Validatorでは設定固定のこのプレビューに該当する全検査が通過しました。実運用DAWのレイテンシー補正は未検証です。 [CLAPのレイテンシーとソース](../sdk/portable-dsp/README.md#clap-lookahead-limiter)

CLAP参照ホストの試験は、一定長と不揃いなブロックで先読みリミッターのステレオ出力をサンプル単位で比較します。2つの有効化サンプルレートと、入出力に同じバッファーを使う場合を検証します。

x86-64アダプターはオーディオ処理中だけサブノーマル値をゼロとして扱います。Windowsのホスト試験は、処理に成功したブロックと拒否されたブロックの両方について、スレッドの元の状態に戻ることを確認します。単体でも使えるPortable DSPリミッターには、従来の数値処理の契約が適用されます。

単体C++の音源コンポーネントは、ブロック先頭からの相対位置を持つノートイベントから、正弦波1ボイスをインターリーブまたはプレーナー形式のFloat32にレンダーします。Windowsでは、イベントの順序、ブロックをまたいだアタックとリリース、独立したノートID、並び順を切り替えたときの出力一致を確認しました。 [SineVoice APIと実行例](../sdk/portable-dsp/README.md#standalone-sine-voice)

インストール済みライブラリを使うC++の例では、ステレオ音源を独立したゲインを持つ直接経路とディレイ経路へ送ります。アプリケーションは2経路を加算し、ブロック分割が異なってもFloat32出力が一致することを確認します。 [音源とエフェクトのルーティング](../sdk/portable-dsp/README.md#mix-a-voice-with-delay)

独立した正弦波ボイスとボイスプールは、発音中のノートの周波数を指定のサンプルフレームで変更し、発振器の位相とエンベロープを引き継げます。Windowsで、ボイスごとのルーティング、ブロック分割間の一致、インストール済みライブラリを使うC++例の出力を確認しました。 [正弦波ノートの周波数](../sdk/portable-dsp/README.md#standalone-sine-note-frequency)

Portable DSPのソースZIPは、コミット済みソースから単体で作成できます。アーカイブにはソースのコミット、各ファイルのチェックサム、ビルド手順、MITライセンス、任意のアダプターが入ります。Windowsではリポジトリの外に展開し、ライブラリと独立したC++・Cの利用例をビルドしました。 [単体ビルドとパッケージ作成手順](../sdk/portable-dsp/README.md)

Portable DSPのCMakeパッケージはCoreと任意のC ABIを公開し、必須コンポーネントが不足している場合は設定時に診断します。

Portable DSPのC ABIは、CMakeを使わないクライアント向けにpkg-config情報をインストールします。C ABIの版を照会でき、プレフィックスからの相対配置でヘッダーとリンク用ライブラリを解決できます。

読み込んだPortable DSP C ABIは、`portable_dsp_c_capability_id` で処理、バッファ配置、係数設計、イベントの機能IDを列挙できます。動的ロードでは旧ABI 1に対するシンボル照合を維持し、機能を列挙できない場合は新しいイベント種別の対応を不明として扱います。

正弦波音源のWAV CLIとローカルMCPの例は、音源の種類とイベントの機能IDを読み、ノート単位の即時消音・音量・音程操作を公開します。機能一覧のない旧ABI 1では、従来の独立した音声試験を使います。

Apple向けPortable DSP共有ライブラリは、CMake構成時に公開ヘッダーからCの公開シンボルを生成します。インストール検証では、すべての公開宣言が実際のバイナリで解決できることを照合します。

Portable DSPのC ABIは、単音と複音の正弦波音源をチャンネル別のFloat32バッファに直接出力できます。両関数はインターリーブ出力と同じハンドル状態とイベント時刻を使い、それぞれに対応する機能IDを公開します。

Portable DSPのC ABIの固定ディレイは、`delay-planar` でチャンネル別のFloat32入出力に対応します。同じチャンネルの入力と出力には同じバッファも使えます。インターリーブ処理とチャンネル別処理で同じ遅延履歴を使います。

独立Pythonサンプルの `FixedDelay` は `supports_planar` を公開し、`process_planar` でチャンネル別のFloat32バッファを借用します。旧ABI 1でもインターリーブ処理を使えます。

Portable DSPのC ABIコンプレッサーは、`compressor-planar` でチャンネル別のFloat32バッファを処理できます。チャンネル別処理とインターリーブ処理は左右共通の検出器の状態を共有し、いずれも不正な音声を拒否した場合に出力とエンベロープを保持します。

独立Pythonサンプルの `Compressor` は `process_planar` でチャンネル別のFloat32バッファを借用し、対応の有無を `supports_planar` で示します。旧版のコンプレッサーでも `process` でインターリーブ処理ができます。

Portable DSPのCサンプルピークリミッターはチャンネル別Float32入出力に対応し、CとC++の両方で先読みの末尾をチャンネル別に読み出せます。インターリーブとチャンネル別処理は保留出力と遅延を共有します。末尾を取り出した後に新しい入力を処理するには、どちらの形式でもリセットが必要です。

独立Pythonサンプルのリミッターは `process_planar` でチャンネル別のFloat32バッファを借用します。`LookaheadSamplePeakLimiter.drain_planar` は書き出したフレーム数を返します。旧ABI 1の先読み対応ライブラリでは、従来の `process` と `drain` でインターリーブ処理を使えます。

Portable DSPのC ABIのローパス、バイクアッド、FIRはチャンネル別のFloat32入出力に対応し、形式を切り替えても各チャンネルの履歴を保ちます。バイクアッドとFIRはチャンネル別処理でも、不正なバッファの割り当てと数値エラーを区別します。

独立Pythonサンプルの `OnePoleLowPass`、`Biquad`、`Fir` は `process_planar` でチャンネル別のFloat32バッファを借用し、インストール済みライブラリの対応を確認できます。旧ABI 1でもインターリーブの `process` が使えます。

独立Pythonの処理チェーンは左右のバッファを共有して、ローパスと先読みリミッターを適用します。最初の遅延を補正して末尾も書き出すため、先読みより短い音声も入力と同じフレーム数になります。

単体C++のローパスは、処理呼び出しの間に、メモリーの再確保やチャンネルごとの履歴の消去をせずにカットオフを変更できる。異なるブロック分割でのインターリーブとチャンネル別処理を照合し、範囲外のカットオフを拒否し、リセット後も新しいカットオフを使うことを確認する。 [カットオフの変更例](../sdk/portable-dsp/README.md#change-the-low-pass-cutoff-while-processing-a-stream)

C ABI 1がオプション機能を公開している場合、CとPythonのアプリから準備済みの同じローパスのカットオフを変更できる。Python試験では旧ライブラリの固定カットオフ処理も確認する。 [CとPythonでのカットオフ変更](../sdk/portable-dsp/README.md#change-the-cutoff-through-c-and-python)

WAVのカットオフ変更 [単体WAVツールは入力の指定フレームでカットオフを変更し、境界をまたいでフィルターの履歴を保持する。WindowsではPCM16を異なるブロック長、CLIとMCPで照合し、フレーム0でのpacked PCM24処理も確認した。ローカルMCPはネイティブ関数が存在するときに変更機能を公開する。](../sdk/portable-dsp/README.md#change-the-low-pass-cutoff-at-a-wav-frame)

JSONで複数のカットオフ変更を入力フレームの昇順で指定できる。Windowsでは3回の変更が同じ入力ブロックにある場合も履歴が続き、同じ計画でCLIとMCPの出力バイト列が一致した。フレームに重複がある場合や範囲外の場合は出力しない。 [WAVのカットオフ変更を予定する](../sdk/portable-dsp/README.md#schedule-cutoff-changes-in-a-wav)

単体サンプルは処理前後のピークとRMSの実測値を描き、変更したフレームを正確に示す。Windowsでは異なる処理ブロック長で同じSVGを得た。 [カットオフ変更前後を測定する](../sdk/portable-dsp/README.md#measure-a-cutoff-plan-and-plot-the-result)

インストール済みC++ライブラリの実行例でも、左右別のローパスと先読みリミッターをつなげます。ホストのバッファを使い、リミッターに残る出力を取り出し、複数のブロック長でフレーム位置をそろえた基準処理と照合します。

独立C++ APIからローパスのカットオフとサンプルピークリミッターの上限、リリース、先読みの範囲を型付きで取得できます。準備処理はその範囲に加え、ストリーム構成やメモリ上限を確認します。

インストール済みC++のサンプルは、ホストが選んだサンプルレートで、音声処理の準備前に型付きの設定範囲を表示できます。

C++のリミッターは、選択したストリームと履歴用メモリ上限から、メモリを割り当てずに先読みの最大値を取得できます。準備処理も同じ上限を使います。

C ABI 1のオプション機能 `sample-peak-limiter-lookahead-budget` から、Cホストもメモリを確保せず同じ上限を取得できます。

独立Pythonでも同じ先読み上限を取得できます。オプションのABI 1シンボルがなければ `None`、シンボルがあり先読みを有効にできなければ0です。

WAV処理チェーンは、指定した先読みと履歴用メモリ上限を使い、遅延を補正して出力を作ります。予算に収まることを確認してから出力ファイルを公開します。

独立した比較クライアントも、指定した先読みと履歴メモリの上限で書き出したWAVを、区間比較またはファイル全体の要約で測定できます。

独立したプラナー WAV の CLI と Python サンプルでは、書き出し前に入力を検査し、指定した履歴用メモリで確保できる先読み上限を取得できる。ネイティブの問い合わせが利用できない場合と上限が0フレームの場合を区別する。

任意のローカル MCP アダプターでは、プラナー処理が利用できるときに WAV の先読み上限を読み取り専用ツールで取得できる。設定済みの音声ディレクトリから入力ファイル名を指定すると、CLI と同じ項目を返す。

先読みまたは履歴用メモリの値を明示した場合、比較クライアントは書き出し依頼の前にMCPで上限を照会する。ネイティブの照会が利用できない場合は書き出し側の準備処理で予算を検証する。

WAVの先読み予算の事前確認では、PCMのバイト列を一定量ずつ検査する。書き出し側も同じフレーム長と24-in-32のゼロパディングの検査を適用してから、浮動小数点に変換する。

プラナー WAV の比較では、書き出し前、書き出し後、計測後にローカルのファイル識別子、サイズ、時刻情報を照合する。元ファイルの変化を検出すると比較結果を返さない。

左右別に処理する独立WAVサンプルは、モノラルまたはステレオのPCMをブロック単位でローパスとリミッターに渡します。サンプルレート、チャンネル数、長さは入力と同じです。サンプルピークの上限は−120から0 dBFSまで指定でき、既定値は−6 dBFSです。

左右別に処理するWAVサンプルは、書き出した各チャンネルのピークを整数PCMのフルスケールに対する比率で返します。空の入力では全チャンネルが0になります。

オプションのローカルMCPアダプターは、CLIと同じWAV処理チェーンのスキーマと処理を使います。ツール一覧に表示するには、チャンネル別ローパス、チャンネル別先読みリミッター、末尾取り出しの関数が必要です。結果には新しいWAVのファイル名と、書き出したサンプルのチャンネル別ピークが含まれます。

MCPクライアントのサンプルは、書き出したWAVと入力を別の解析サーバーで比較し、チャンネル別の実測ピークを処理時の報告と照合します。

比較クライアントは解析サーバーが公開する区間数上限に従って長い範囲を分割します。応答の区間が指定範囲を先頭から順に埋めていることを確認し、1つのレポートにまとめます。

左右別WAV処理の比較クライアントは、区間の一覧を省き、ファイル全体のチャンネル別ピークとRMSを返すこともできます。

インストール済みライブラリを使うC++の和音の例では、3つのモノフォニックボイスに異なるノートIDとリリース時間を割り当てます。アプリケーションは各ボイスのステレオ出力を加算し、最後のリリース後に無音になること、ブロック分割が変わっても出力が一致することを確認します。 [独立ボイスを組み合わせる](../sdk/portable-dsp/README.md#mix-three-instrument-voices)

同じC++の和音サンプルは、順序付けたノートイベントをボイスプールに一括で渡す場合と8フレーム、17フレームに分ける場合を、各ボイスの個別合成と比較します。

インストール済みライブラリを使うC++の和音サンプルは、未使用のパスに再生用のステレオPCM16 WAVを書き出せます。試験は別の処理で読み直し、音符とエンベロープの位置、リリース後の無音、再実行時のファイル保持を確認します。

同じ和音サンプルは3バイト格納のPCM24にも対応します。両形式のイベント位置とフレーム数が一致し、PCM16ではゼロに丸められるサンプルがPCM24では保持されることを試験します。

Windowsでは、独立C++とC ABIで書き出した和音のPCM16・PCM24が、全ステレオフレームで量子化の1段階以内で一致した。この比較はLinux・macOS・WindowsのソースZIP検証に含まれる。

和音サンプルは真ん中の音のリニアゲインをフレーム8,192で半分にし、フレーム8,224でE4からF4に変更する。Windowsでは異なるブロック境界を使って両方のPCM形式を比較し、音程が変わるときも位相が連続することを独立した計算と照合した。

ソースZIPの試験では、Linux、macOS、Windowsでインストール済みライブラリを使う独立サンプルに和音WAVとWAVツールの両試験が登録されていることを確認します。

C++の `SineVoicePool` は事前に確保した容量の範囲でノートを割り当てます。アプリがイベントとストレージの上限を指定します。スロットはリリース中も占有されます。呼び出し元は、収まらないブロック全体を拒否するか、割り当てられなかったノートオンだけを破棄して件数を読むかを選べます。Windowsで両方針、再利用、再発音、プレーナー出力、独立ボイスを組み合わせた場合との完全一致を検証しました。 [ボイス割り当てAPI](../sdk/portable-dsp/README.md#sine-voice-pool)

C ABI 1のボイスプールは、インターリーブFloat32で従来の正弦波イベント形式を使います。インストール済みライブラリを使うCの例で、ボイスを使い切った場合、リリース境界での再利用、上限超過の拒否、リセットを確認します。Windows DLLでは従来のABI 1のエクスポートがすべて保持されます。 [Cから使うボイスプール](../sdk/portable-dsp/README.md#c-abi-sine-voice-pool)

任意のPython ctypes例は、既存の正弦波イベント型で同じボイスプールを公開します。Windowsで、単一ボイスのみの旧DLLとの機能差、複数ノートの同時発音、リリース境界での再利用、失敗時に部分適用せずに拒否することを確認しました。 [Pythonのボイスプール](../sdk/portable-dsp/README.md#python-sine-voice-pool)

単体レンダラーは、絶対フレーム位置で記述した同じJSONプログラム内で重なり合うノートイベントを受け付けます。Windowsではブロックサイズを変えてもPCMが完全に一致し、後のブロックで容量を超えた場合にも不完全なファイルを公開しないことを確認しました。 [ポリフォニックWAVの例](../sdk/portable-dsp/README.md#render-sine-voice-pool-wav)

任意のローカルMCPアダプターは、インストール済みCライブラリの機能に応じて、ボイスプールを独立したツールとして公開します。WindowsではCLIとのバイト単位の一致を確認し、単一ボイスのみの旧DLLではツールが公開されませんでした。 [MCPでポリフォニックWAVを生成](../sdk/portable-dsp/README.md#render-sine-voice-pool-over-mcp)

PythonのWAV例は、C ABIの任意の正弦波ボイスと固定ディレイも組み合わせます。2経路を加算してからPCM16への量子化を一度だけ行い、ルーティングの設定を返し、宣言されたプログラムの長さを保ちます。 [単体音源のセンドをPCM16に出力](../sdk/portable-dsp/README.md#render-sine-delay-send-wav)

ローカル標準入出力アダプターは、組み合わせたレンダラーを独立したツールとして公開し、1つのインラインプログラムと上限付きのセンド設定を受け付けます。Windowsのプローブは、記述子の検証、CLIとのバイト単位の一致、ボイスのエクスポートがない旧ライブラリでは公開されないことを確認しました。 [MCPで組み合わせたレンダー](../sdk/portable-dsp/README.md#mix-sine-delay-send-over-mcp)

任意のC ABIは、同じ音源をインターリーブFloat32向けに公開します。インストール済みライブラリを使うC試験で、事前確保したイベント容量、ノートの発音時刻、リセット、ブロック全体の拒否を確認しました。Windowsでは従来のABI 1の29エクスポートをすべて保持し、ボイスの関数を4つ追加しました。 [音源のC ABI](../sdk/portable-dsp/README.md#c-abi-sine-voice)

任意の単体Python例は、ctypesでインストール済み音源をレンダーします。Windowsで、ノートが複数ブロックにまたがる再生、不正イベントのロールバック、パラメーターの上下限、ボイスのエクスポートがない旧ABI 1ライブラリの検出を確認しました。 [Python音源の例](../sdk/portable-dsp/README.md#python-sine-voice)

単体のPCM16 WAVコマンドは、サンプルフレームの絶対位置でノートイベントを記述したJSONプログラムを読みます。処理の入出力の説明はライブラリを読み込まずに表示できます。Windowsではブロック分割を変えたときのバイト単位の一致、プログラムの厳密な検証、途中までの出力を残さないことを確認しました。 [JSONプログラムとWAVコマンド](../sdk/portable-dsp/README.md#sine-voice-program-wav)

任意のローカルMCPアダプターは、ライブラリが音源APIを公開していれば同じプログラムをインラインで受け取ります。Windowsでは直接レンダーとのバイト単位の一致と、2つの旧ABI 1ライブラリではツールが公開されないことを確認しました。 [MCPでノートプログラムを使う](../sdk/portable-dsp/README.md#sine-voice-program-over-mcp)

単体MCPクライアントは、レンダーしたWAVのファイル名を独立したWAV検査ツールに渡せます。音源のメタデータとともに、チャンネル別の実測ピーク、ピーク位置、区間ごとのRMSを返します。 [ノートプログラムのレンダーと検査](../sdk/portable-dsp/README.md#inspect-sine-voice-over-mcp)

任意の独立CLAP正弦波モジュールは、MIDI 1.0のNote OnとNote Offを受け取り、Portable DSPのプレーナー出力を使います。Windowsの参照ホストと独立Validatorは、サンプルレートの取り扱い、MIDIイベントの時刻、ステレオレンダーを確認しました。実運用DAWへの統合は未検証です。 [CLAP正弦波音源](../sdk/portable-dsp/README.md#clap-sine-instrument)

音源は全体のリニア出力ゲインを公開します。ホストはサンプルオフセットでゲインを自動化でき、パラメーターのflushで次のブロックの初期値も設定できます。Windowsではゲイン変更の順序と独立したCLAP状態の保存を試し、途中までの読み書き、新規インスタンスでの復元、不正入力の拒否、オーディオオートメーション中の復元を確認しました。実運用ホストへの統合は未検証です。

別の8ボイスCLAP音源は、インストール済みボイスプールを使い、容量を超えた新規ノートだけを破棄します。Windowsで、音が重なる発音、個別のリリース、9音目の上限、ゲイン状態の復元を確認しました。 [ポリフォニックCLAPプレビュー](../sdk/portable-dsp/README.md#clap-polyphonic-sine-instrument)

任意の計時プローブは、256フレームのバッファーで、インストール済みDSPを直接使う場合とCLAPモジュールを使う場合を比較します。経過時間のパーセンタイルと、バッファーの処理期限を超えた回数を報告します。Windowsの参照ホストでは、一部の呼び出しがこの期限を超えました。 [計測した負荷と計時プローブ](../sdk/portable-dsp/README.md#measure-polyphonic-clap)

<a id="ai-connection-for-ostf-clients"></a>
## OSTFクライアントのAI接続

対象の [候補の検証契約](../examples/sdk/generation-validation/README.md#validation) 検査された世代別交換のための7つのローカル診断カテゴリを安定させます 1.1.0 証拠証拠. Cross-language replay カバー ソースタグ sdk-v1.1.27 開発・開発. 検査の完全性、採用および発電機の行動は別々に残ります。

[AI接続の草案](../../../../spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md)は、DAWと拡張向けに、認可、権限範囲付きの送信、切断、キャンセル、再接続を定義します。TypeScript/JavaScriptとPythonは、内容確認済みのSubmitを扱うマネージャーとGeneration Exchange 1.1アダプターを提供します。先行書き込みジャーナルと読み取り専用のProvider照会により、クライアント再起動後の復旧に対応します。両実装は読み取り前と確定結果の返却前に認可を検査します。JavaScriptのSQLite例はループバックHTTPで新しい権限の付与と取り消し、Provider・スコアの範囲・依頼元の分離を確認します。実Providerの認証とネイティブDAW統合は未検証です。 [APIと例](../sdk/API_REFERENCE.md#resume-an-ai-job-after-restarting-the-client)

JavaScriptの参照通信はステータス照会とキャンセル要求も扱います。同期SQLite書き込みの直前に権限を再検査し、キャンセル要求を確定できるのはワーカーの更新だけであることを確認します。この工程は既存の公開SDK呼び出しに関する統合試験の証跡を追加します。 [参照通信の手順](../../../../examples/sdk/daw-extensions/README.md#check-and-cancel-the-recovered-job)

TypeScript/JavaScriptとPythonのジョブスナップショットは、記録済みのキャンセルフラグを公開します。両方の再起動例では、SQLiteのコミット後に応答を破棄し、キャンセルを再送せずに状態照会でフラグを取得します。 [復旧手順](../../../../examples/sdk/daw-extensions/README.md#recover-after-losing-the-cancellation-reply)

<a id="ostf-interoperability-for-daw-extensions"></a>
## DAW拡張のOSTF相互運用

[外部ファイルと共有セッションの草案](../../../../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md#external-session)はTypeScript/JavaScriptとPythonのプロセス内マネージャーとして実装されています。[参照例](../../../../examples/sdk/daw-extensions/README.md#manage-an-external-session)では、接続ごとの権限、範囲付き同期、古い提案、Undo/Redo、別のSQLite接続からの競合書き込み、単体Coreファイルへの書き出しを試します。JavaScriptのIPC例は、独立した2参加者を接続し、通信チャネルに紐付いた購読、古い応答の拒否、新しいセッションへの明示的な再接続を確認します。形式に対応するビュー生成器、操作ハンドラー、認証済み通信、条件付き書き込みは呼び出し元が用意します。異なる製品間での通信、ネイティブDAW用バインディング、通常のOSTFファイルの安全な置換は継続課題です。 [処理の図解](../../../../examples/sdk/daw-extensions/README.md#connect-independent-participants)

JavaScriptの再起動例では、独立したマネージャープロセスが、前のプロセスがSQLiteに保存したスコアをバイト単位で一致する状態で開きます。新しいセッションは未保存の編集を含めず、古い購読を拒否します。参照試験はスコアのバイト列の復元を確認し、新しいセッション改訂の系列を開始します。 [再起動の図解](../../../../examples/sdk/daw-extensions/README.md#reopen-a-saved-score-after-restarting-the-manager)

同じ例は、別のマネージャーが新しい改訂をSQLiteに保存した場合、古いマネージャーがチェックポイントを上書きできないことも確認します。競合した保存が元のバイト列に戻す場合も同様です。ローカルの編集中の内容と、新しく確定した保存改訂が両方とも保持されます。 [保存競合の図解](../../../../examples/sdk/daw-extensions/README.md#detect-a-save-conflict-between-managers)

JavaScriptとPythonのSQLiteアダプターは、条件付き保存と操作の確定結果を同時に記録できます。両言語の試験は同じ結果の再取得、確定済み操作IDの下で異なる入力を拒否すること、確定結果の記録に失敗したときのロールバックを確認します。JavaScript例は確定済み書き込みの応答を破棄し、読み取り専用の結果照会で元の改訂を取得します。 [保存結果の図解](../../../../examples/sdk/daw-extensions/README.md#confirm-a-save-when-the-reply-is-lost)

言語間のサンプルは、両実装が作成した確定結果を同じSQLiteファイルから読み込みます。どちらの方向でも同じ結果を再取得でき、現在の保存改訂は変わらないことを確認します。 [言語間連携の図解](../../../../examples/sdk/daw-extensions/README.md#read-receipts-across-javascript-and-python)

両SQLite実装では、保持している正確なバイト列の識別情報で保存の確定結果を照会できます。JavaScriptの試験は、単体Coreまたは音声素材付きOSTFPの保存が確定する前と後に、マネージャープロセスを終了します。独立プロセスは元の確定結果を読み取り、結果がない場合を別の書き込み元が同じバイト列を保存した場合と区別し、元のWAVを含む現在のパッケージを開き直します。 [保存中断の図解](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-after-the-ostfp-manager-stops)

`--python` を指定した場合を含め、各SDKは音声素材付きOSTFPのジャーナルを書き、別々の試行で停止します。独立したJavaScriptとPythonの読み取り側で、元の確定結果、現在のアーカイブとWAVの識別情報を含む8件の復旧レポートすべてが一致しました。 [復旧の試験手順](../../../../examples/sdk/daw-extensions/README.md#recover-a-save-after-the-manager-stops)

両実装は別途保持したOSTFP提案を明示的に再送します。条件付きの確定、既存の確定結果、競合、ZIPの欠落、別の有効なZIPを試します。バイト列を取得できない場合や一致しない場合はチェックポイントを保持します。5件すべてのレポートで、現在のアーカイブとWAVの識別情報が一致しました。 [再送の図解](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#retry-with-the-retained-ostfp)

1つの改訂を起点に、別々にジャーナルへ書いた2つの保存要求が同じZIPのバイト列を提案できます。どちらの順で再送しても、確定した操作だけが成功し、後の操作は競合になります。Pythonのオプションを使うと、Pythonを確定側と競合側の両方で試せます。 [再送の図解](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#retry-with-the-retained-ostfp)

[DAW拡張の草案](../../../../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md)では、音源、エフェクト、その他の拡張が任意に実装できるファイル取り込み、プロジェクト読み取り、確定改訂の同期、編集提案を定義します。[読み取りと同期の参照例](../../../../examples/sdk/daw-extensions/README.md)は既存のTypeScript Project Syncと歌詞範囲読み取りAPIを使い、同一プロセス内で権限の異なるビュー、確定とUndo、古い応答、権限の取り消しを検証します。VST3・M4L専用のバインディングとホスト側の編集トランザクションは継続課題です。

<a id="ostf-tools-project-sync"></a>
## OSTF ToolsのProject Sync

[Project Sync仕様](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md)は、Toolウィンドウが表示していない範囲もスナップショットを自動更新する仕組みを定義します。TypeScriptとPythonは、プロセス内での権限範囲付き購読、改訂チェック、遅れて届く応答を拒否して失効したビューを隠すToolクライアントを提供します。Windowsの2つのネイティブ試験インスタンスで、草案のABIを使った通知、スナップショット取得、Undoを確認しました。独立DAWへの統合は未検証です。

Windowsの試験は、ホストに旧接続向けの通知が待機している間に読み取り権限を差し替えるケースも確認します。旧データソースはスナップショット取得を拒否し、新しいToolビューは新しいプロジェクトのセクション改訂に追従します。 [ネイティブの手順と試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#verify-a-queued-notice-across-a-subscription-change)

TypeScript/JavaScriptとPythonは、有効なProject Sync購読を差し替えるホスト操作を提供します。外部セッションのマネージャーは、同じ操作で認可済みの編集ハンドラーも差し替えられます。SQLite例は差し替えを試し、保存・再読込・Undoを通じて古い読み取り、通知、編集提案を拒否することを確認します。 [権限を差し替える例](../../../../examples/sdk/daw-extensions/README.md#replace-the-read-and-edit-grant)

JavaScriptのIPC参照例は、参加者のプロセスが接続したまま購読を差し替えます。別の通信チャネルから新しい購読を利用できないことと、Undo後に届く古い範囲の遅延応答をクライアントが拒否することを確認します。 [独立した参加者の例](../../../../examples/sdk/daw-extensions/README.md#connect-independent-participants)

Windowsの参照例は、共通VST3の提案インターフェースからスケール編集を受け取り、古い提案の再適用を拒否します。2つのネイティブ試験コンポーネントが、SQLiteへ保存したCore編集とUndoに基づくビューを読みます。一方のToolは権限範囲を縮小しても選択済みノートを保持し、もう一方は保存済みのハーモニーとその復元を追跡します。 [保存済み編集とUndoの図解](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-views-from-a-saved-edit-and-undo)

同じWindows試験を、WAVとProduction Sessionを紐付けたOSTFPでも実行します。保存済みScoreとProductionのハッシュを照合し、音声ファイルと制作設定を保持して、Undoで元のZIPを復元します。任意のPython参照ホストを使う場合、両ホストが同じネイティブ提案を取得し、保存する各ファイルのバイト列が同じになり、それぞれのSQLiteへの保存をUndoできます。 [OSTFPでの試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-views-from-a-saved-edit-and-undo)

SQLiteへの競合書き込みがあった場合、OSTFP参照試験は、保存の失敗、再送、ローカルUndoの保存の試行によって新しいチェックポイントが変更されないことを確認します。Project Sync改訂を進めるのはローカルのRedoとUndoだけです。競合と通知の確認には、JavaScriptのホスト側SDKを使います。

JavaScriptとPythonの外部セッションマネージャーは、未保存の変更がないセッション改訂で、検証済みの保存成果物を明示的に読み込めます。SQLite例は未保存の状態での拒否、同じバイト列を読み直したときに変更しないこと、ビュー生成に失敗しても購読側が変わらないこと、新しい基準に対する次回の条件付き保存を検証します。 [再読込の例](../../../../examples/sdk/daw-extensions/README.md#reload-an-externally-saved-score)

TypeScript/JavaScriptのセッションは、アーカイブ全体を複製せずに成果物が完全に一致するかを調べます。再読込でも成果物を変更しない編集でも、管理下のスナップショットを最大64 KiBずつに分けて比較します。Pythonは変更不能なバイト列を直接比較します。

JavaScriptとPythonの音声素材付きOSTFP参照例は、受理した再読込からSQLiteの保存改訂を引き継ぎます。両方で、保存成功、新しい保存改訂で同じバイト列を再読込するケース、その後の競合書き込みを試します。保存済み、未保存のローカル版、競合側の各パッケージについて、ZIP内のファイル名と内容が両実装で一致します。 [OSTFPの保存改訂の試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#reload-an-ostfp-and-carry-its-storage-revision-forward)

両参照例は、後の確定で別のタイトルが保存された後、独立したSQLite接続から、再読込後の最初の保存の確定結果を取り直します。結果を取得しても新しい保存済みパッケージは変わらず、購読側は明示的な再読込後にそのタイトルを取得します。 [保存結果の取得手順](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-a-save-response-after-reload)

両参照例は、ビュー生成に失敗した後の再試行を試します。再読込が成功するまで、プロジェクト改訂、購読中のビュー、条件付き保存用のトークンは従来の状態を保ちます。 [OSTFPの保存改訂の試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#reload-an-ostfp-and-carry-its-storage-revision-forward)

両参照例は別の操作IDで同じバイト列が保存されても、SQLiteに届かなかった元の操作が確定したことにはならないと確認します。再送は競合を返し、Undoでは従来の再読込条件を適用しながら、新しいプロジェクト改訂を公開します。 [保存結果の確認手順](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-a-save-response-after-reload)

両実装で、マネージャーが明示的に確認した破棄と再読込は、確認対象の未保存改訂を置き換えられます。音声付きOSTFPの参照例で、購読を保持し、履歴を消去し、更新されたストレージトークンで条件付き保存ができることを確認します。 [破棄と再読込の例](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

WindowsのVST3試験は、破棄と再読込の前後で、購読権限に応じたOSTFPのスナップショットを使います。2つのインスタンスが古い応答を拒否しました。ノートの閲覧権限をセクションに変更すると、参照ホストは古い接続に対する待機中の通知を破棄し、SDKクライアントは古いスナップショットを拒否します。タイトルの購読は引き続き有効です。次の編集で両Toolが1回ずつ更新され、保存操作だけでは新たなビュー取得は生じません。 [ネイティブVST3の検証](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

保存済みOSTFPを開き直した後、参照例はセクション用Toolを改訂1の新しいセッションに接続し直します。旧セッションで待機していた改訂9の通知は破棄され、最初のToolは元の接続に留まります。 [ネイティブVST3の検証](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

C++の参照ホストには、Toolごとに1つの通知ルーターがあります。ルーターは別のToolのトークンを拒否し、接続の差し替えが拒否された場合は従来の接続トークンを保持し、終了した接続からの通知は破棄します。 [参照ホストのヘルパー](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

Windowsの試験では3つ目のToolを別のOSTFPセッションに接続します。どちらのセッションも他方のプロジェクトからの通知を拒否しました。各Toolは自身の接続を対象とする通知を受け取った場合だけ、ビューを再取得します。 [別プロジェクトでの試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

両OSTFPセッションで編集により2つずつ改訂が生じます。Windowsの試験は、新旧、重複、別プロジェクト、終了済み接続の通知を混在させ、各Toolが最新改訂を1回だけ取得することを確認します。JavaScriptクライアントは最新改訂を待つ間に届く古いスナップショットや別プロジェクトのスナップショットを拒否します。 [異なる通知を混在させる試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

Windowsの試験は、一方のデータソースを改訂2に留めたまま、対応するToolに改訂3を要求させます。別のToolは更新できます。遅れていたデータソースが改訂3に達すると、2回目の改訂3の通知なしで対応するToolが改訂3を読み取ります。 [データソースの遅延試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

ネイティブプローブは続いて、改訂4を待つ間に接続を解除し、同じToolを改訂1の新しいタイトル購読へ接続します。以前のデータソースから新しいスナップショットは届かず、SDKクライアントは終了済みセッションの遅延ビューを拒否します。 [読み取り待ちでの再接続試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

ネイティブToolは差し替え先の購読でも最初の編集通知を受け取り、改訂2を1回だけ取得します。前セッションの遅延通知や、新しい改訂の重複通知で追加の取得は発生しません。 [再接続後の最初の編集](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

Windowsのプローブは、プロジェクト改訂1での権限差し替えの前後に、同じToolから同一のスケール編集提案を取得します。失効した購読の提案が拒否されても、保存内容と通知は変わりません。ホストは差し替え先の提案を受理して保存し、WAVと元のチェックポイントを保持します。 [再接続後の提案](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

両ホスト実装は、終了済み、読み取り専用、書き込み可能のネイティブ接続から得た同一の提案を処理します。読み取り専用の提案は権限差し替えの前後とも適用できず、書き込み可能な購読で取得した提案だけが保存されます。両実装は再送を拒否し、保存したOSTFP内の全ファイルで一致し、保存済みUndoで元のZIPを復元します。 [Undoと再送の検証](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

両実装は、同じ書き込み可能な購読が有効なままでも、ホストがタイトルを編集して改訂が進むと、保留中の提案を拒否します。現在のスコアに対してVST3へ新しく要求すると、同じ提案バイト列が返ります。その新しい応答を適用しても保存済みタイトルを保持します。2回の保存付きUndoで、タイトルだけを変更したZIP、元のZIPの順に復元します。

元のZIPをバイト単位で復元した後でも、一度も適用しなかった改訂1の提案は期限切れのままです。両実装はRedoで2つのチェックポイントを復元し、権限範囲に応じたタイトルとハーモニーのビュー、保存バイト列の完全一致を確認します。

Redoで戻したスケールが未保存の間に、独立したSQLite書き込み元が先に保存を確定します。両ホストは保存とその再送を拒否し、ローカルのバイト列とビューを保持して、先に確定したOSTFPの全ファイルを照合します。 [Redo後の保存競合の図解](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

確認済みの破棄と再読込では、先に確定した保存トークンを採用し、購読を保持して、それまでのUndoとRedoの履歴を消去します。新しいネイティブ提案は両実装で保存でき、保存付きUndoは先に確定したZIPをバイト単位で復元します。

Windowsの2つのVST3試験インスタンスは、JavaScriptとPythonのホストが出した通知と権限範囲付きビューを別々に再生します。44工程の結果は両SDKで一致しました。各インスタンスは、編集の確定・再読込・Undo・Redoのたびに1回だけビューを取得し、拒否された操作や保存では取得しません。

別の再現試験では、待機中の再読込通知より先にスケール編集通知を届け、両方を重複して送ります。各インスタンスは自身の改訂11のビューを1回だけ取得し、途中の改訂は取得しません。

ハーモニーのビューだけが遅れていても、タイトル用Toolは改訂11を取得します。ハーモニー用Toolは古い通知が届いても改訂11を待ち続け、データソースが追いついた時点で追加通知なしに1回だけ取得します。

ネイティブ試験では、取得待ちのハーモニー接続の権限も取り消します。両SDKホストは同じ改訂でセクションの権限を新たに発行し、失効した権限での読み取りを拒否します。ネイティブToolは接続時とUndo後に記録済みのセクションビューを読み取ります。既存のタイトル用Toolは元の権限でプロジェクトの更新に追従します。

競合からの復旧中、同じ改訂のまま編集権限を読み取り専用のセクション権限へ差し替えると、両SDKの例でVST3の未確定のスケール提案が拒否されます。古いハンドラーは呼び出されません。編集中と保存済みの成果物はいずれも保持され、通知は送られません。

未定義の読み取り範囲を指定して差し替えに失敗すると、両方の例で元の権限が残ります。保留中のVST3編集はその権限で一度だけ保存でき、重複した要求は拒否されます。Undoは保存済みのOSTFPをバイト単位で復元します。

ネイティブ試験では、範囲の差し替えが拒否された後もToolの接続を維持します。次の編集確定とUndoで1回ずつビューを取得し、拒否された差し替えと2回の保存では取得しません。

改訂13の編集通知より先に改訂14のUndo通知が届くと、ビューの内容が改訂12と同じでも、Toolは改訂14を1回だけ取得します。遅れて到着した改訂13の通知では追加取得は発生しません。

WindowsのToolは、遅れて到着した改訂13のスナップショットも、復元後の内容を持ちながら改訂13と記された応答も拒否します。正しい改訂と権限を持つスナップショットが届くまで、要求する最低改訂は14のままです。

JavaScriptとPython SDKのクライアントは、タイトル、ハーモニー、セクションについて、古い応答を拒否する同じ検査を直接行います。別の購読から届いた改訂14の応答も拒否されます。自身の改訂14のビューを受理すると更新待ちが解除されます。

Undoが改訂14でバイト単位で同じOSTFPを復元しても、一度も適用していない改訂12のVST3提案は両ホストで拒否されます。同じ権限で取得した新しい提案は改訂15で保存でき、その後のUndoは外部から保存されたZIPを完全に復元します。

編集の準備時に必要なビューが1つでも生成されなければ、両ホストはプロジェクト、保存パッケージ、現在のすべてのビューを保持します。同じ提案IDと元の改訂で再送すると、すべてのビューが揃った時点で1回だけ確定します。

ネイティブ試験では、ビュー生成に失敗したときも、2回の保存時も、ビューを取得しません。両方の試験Toolは編集が成功した改訂15と、Undoの改訂16でそれぞれ1回取得します。

準備済みの再送候補を公開する前に、JavaScript例は進行中の非同期編集を、Python例は同期ハンドラーへの再入を検査します。読み取りは確定済みの改訂だけを返し、公開完了までは別の編集、保存、権限差し替え、Undoを拒否します。

両ホストはUndo・Redo中のビュー生成失敗も試します。失敗した操作では履歴、ビュー、保存内容を保持し、それぞれの再試行で対応する以前のパッケージをバイト単位で保存します。 [ビュー公開と再試行](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#retry-when-an-authorized-view-cannot-be-generated)

Windowsの試験では、失敗した2回の復元とその保存でビューを取得しないことを確認します。各Toolは、再試行でUndo・Redoが成功したときと、その後のUndoで1回ずつビューを取得します。

VST3のベロシティ編集に失敗した後、両ホストはスケールのRedoを実行できる状態を保持します。同じ復元済みZIPを起点にベロシティ編集に成功すると、以前のRedo履歴を消去します。両ホストでベロシティの変更を保存でき、WAVを保持してUndoもできます。

新しい編集履歴の分岐を扱う9工程の試験では、ネイティブToolの一方がタイトルを、もう一方が選択済みノートを読み取ります。編集失敗、Redoの拒否、保存ではビューを読みません。ノートビューは改訂21でベロシティ90を示し、Undo後の改訂22で100に戻ります。

独立したNodeホストは、保存済みのベロシティ編集をSQLiteから直接開きます。パッケージと参照先WAVの識別情報を照合し、両ビューを改訂1で開始し、保存元ホストの購読からの読み取り要求と通知を拒否します。

両SDKは、互いが保存したベロシティ編集を独立プロセスで開き直します。双方向の引き継ぎで、タイトル、選択済みノート、ZIPとWAVの識別情報、SQLiteの保存改訂が一致します。

Windowsのプローブは、独立した2つの読み取りビューを改訂1で再生します。新しい接続ごとに、最初のビュー取得の前後に届く旧改訂21の通知を破棄します。

開き直した各ホストは続いて、改訂2でローカルのタイトルを編集します。タイトルビューは変わりますが、ノートのベロシティは90のままで、WAVとSQLiteの保存済みチェックポイントは変わりません。ネイティブToolは新しい接続で改訂2を各1回取得します。

別の保存経路では、開き直したホストはベロシティ変更のチェックポイントを基準に、タイトル編集を条件付きで保存します。元の両ホストは、ローカルUndo後の古い保存要求を拒否します。独立した読み取り側が保存済みのタイトルとノート、変わっていないWAVを確認します。

元のホストは未保存のUndoを明示的に破棄し、範囲付きの両購読を維持して、新しい保存改訂を採用します。その後でタイトル編集を行うと、両SDKはその改訂を基準に保存します。独立した読み取りとパッケージ内ファイルの比較で、再開後のタイトル、ベロシティ、WAVを確認します。

Windowsの再現試験は元のホストが復旧する経路を扱います。保存や再読込が拒否されても、Toolはローカルビューを維持します。各Toolは改訂25で採用したタイトルとノート、改訂26で行った後続編集のビューを、それぞれ1回ずつ取得します。

開き直したホストは保存の確定結果をSQLiteに記録します。その後に別の保存が行われた場合でも、独立した読み取り側は、元の期待改訂、操作ID、パッケージの正確な識別情報を使って以前の確定結果を取得できます。最新のOSTFPと、そのバイト列を使った照会は別々に確認します。

引き継ぎの際は、書き込み前に提案した成果物の識別情報も記録します。両方の書き込み側は保存を確定し、応答を返さずに終了します。元のホストは保存を再送せず、記録した識別情報で確定結果を取得して編集を再開できます。

同じ書き込み側がSQLiteへの書き込み前に終了した場合、確定結果の照会は該当なしを返し、元のチェックポイントのバイト列と改訂は変わりません。その改訂を基準に明示的に再送すれば確定できます。両SDKでは、独立した書き込み側が同じOSTFPを別の操作IDで保存する場合も確認します。中断した操作には確定結果がなく、以前の保存改訂を基準に再送すると競合になります。

WindowsのOSTFP参照試験は、各SDKの書き込み側がSQLiteのコミットロックを取ろうとしている間、読み取りトランザクションを開いたままにします。既存の読み取り側から見えるのは以前のOSTFPで、新しい確定結果は見えません。新規の読み取りでは、コミット後に新しいパッケージと確定結果がそろうこと、タイムアウトでロールバックされた場合は元のパッケージだけが残ることを確認します。

WALを有効にした別のSQLiteデータベースでは、既存の読み取りトランザクションを開いたままでも両SDKの書き込み側がコミットできます。新しいSDK接続は確定済みOSTFPの正確なバイト列と対応する確定結果を取得します。既存の読み取り側も、以前の読み取りトランザクションを終了すれば両方を取得できます。

WindowsのネイティブProject Sync試験は、Ubuntu CIで作成したnpm・wheelを別環境へインストールしても通過しました。隔離した利用側で、権限範囲内のVST3読み取り、古い通知と提案の拒否、再接続、結果の再取得、単体Coreと音声付きOSTFPの保存済みUndo・Redoの完全復元を確認しました。両実装はWALチェックポイントを開き直し、音声素材を保持しました。別途取得したWindows CIのレポートは、Windowsの利用環境で9工程と出力検査に通過しました。別のソースコミットへのすり替えと、再読込時の出力の1バイト改変は拒否されました。 [インストール済みパッケージ](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47619899099/artifacts/15975421026) · [ネイティブ再現試験のレポート](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47627017220/artifacts/15978450141)

WALモードで意図的に確定結果の挿入を失敗させると、チェックポイントの更新もロールバックされます。既存と新規の読み取り側はいずれも、以前のOSTFPをバイト単位で取得し、新しい確定結果は取得できません。障害を取り除き同じ保存を再送すると、両SDKで保存改訂が1回だけ進みます。

4言語の閲覧版には、操作IDによる読み取り専用の復旧と、既定のロールバックジャーナルとWALで読み取り側から見える内容の違いを検証した結果を掲載しています。 [保存結果とSQLiteの分離](../examples/sdk/tools-editing/README.md#recover-a-lost-save-response-by-operation-id) · [Project Syncホストの再読込と保存競合](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#verify-which-save-committed-after-reopening)

4言語の閲覧版は、新しいVST3とCLAPインスタンスでの復元、共通のOSTFPでVST3状態だけを置き換える操作、過去のUndoが並行した保存と競合した場合に先に確定したチェックポイントを保持するケースも扱います。 [ネイティブ状態の復元手順](../examples/sdk/tools-editing/README.md#restore-state-in-fresh-instances)

同一プロセス内のPython参照クライアントは、権限範囲付きの同じメソッドで、Windows上のVST3・CLAPのゲインを照会して編集します。ホストは提案を確認し、Undo時には確認済みのプロジェクト改訂を照合します。提案を送ったクライアントは、接続中であれば再度書き込んだり確認を表示したりせずにApplyの結果を取得できます。外部通信と再起動後の復旧は、この試験の対象外です。 [ホスト確認付き参照クライアント](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

ホストが管理する子プロセスは、上限付きローカルバイナリーパイプを通じて同じ操作を使えます。WindowsではPythonとNode.jsから同じネイティブVST3・CLAPセッションに接続します。Node.jsはTypeScript SDKで提案を作成し、カタログを解析します。正確なUndo、確定結果の分離、クライアントが送った確認の拒否、承認中のプロセス終了を検証しました。ネットワーク通信と独立DAWへの導入は未検証です。 [ローカルパイプの再現試験](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

参照パイプの `describe` メソッドは、フレームの上限、要求のJSON Schema、提案の交渉方法を、クライアントに与えた権限とは別に公開します。Windowsでは、読み取り専用クライアントはApplyを見つけられますが、ホストは確認を表示する前に編集を拒否します。 [プロトコル機能の照会](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

任意のMCP標準入出力アダプターは、ホストから権限を与えられたクライアントに同じ入力スキーマと検証を使います。独立したJSON-RPCクライアントで、Windowsの両ネイティブ試験モジュール、ホスト確認、構造化された確定結果、Undo、読み取り専用での拒否を検証しました。実運用DAWとホスト型エージェントへの統合は未検証です。 [MCP参照試験](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

WindowsのMCPライフサイクル試験は、ネイティブ書き込み前のキャンセルと切断、編集の確定後に応答がキャンセルされた場合の結果取得、IDとバイト列が同じApply要求の重複実行を確認します。参照実装はネイティブ書き込みやMCP応答の重複を防ぎます。 [キャンセルの再現試験](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

利用側ホストは、MCP参照実装に制御スレッドで動かす処理を渡せます。Windowsの試験は、ネイティブの読み書き、確認、接続終了がそのスレッドで実行されることを確認します。同じライフサイクルの試験は既定のワーカースレッドでも通過します。 [制御スレッドでのライフサイクル試験](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

WindowsのMCP保存試験は、OSTFPチェックポイントの保存機能とともに制御スレッド実行を検証します。条件付き保存の前にキャンセルを検出するとネイティブ側の仮変更を元に戻し、確定後にキャンセルされてもApplyの結果を取得できます。SQLiteの両ジャーナル方式で同じネイティブ状態を開き直せ、Undoで元のアーカイブを完全に復元できます。 [MCPでの保存試験](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

ローカルクライアントとMCPクライアントは、Undoにも操作IDと期待するプロジェクト改訂を指定できます。確定したUndoの応答がキャンセルされた場合は、確定結果の照会と同一要求の再送で以前の結果を取得し、その後に保存した編集を保持します。この結果は元の有効な接続に限定されます。 [Undoの確定結果を取り直す試験](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

macOSの `tools-au-reference` ジョブは、共通参照ホストでカタログの照会、出力音量を25%に変更、新しいApple Multichannel Mixerへ対象値を明示的に再適用、Undoを検証しました。48 kHzのモノラルFloat32をオフラインで確認し、編集直後と再適用後の出力が一致し、Undoで元のサンプルに戻りました。ネイティブのプロパティリストだけを読み込むと、そのミキサーの値は100%のままでした。外部AUと時間指定のオートメーションは未検証です。 [AUの参照試験手順](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) · [macOS音声試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47557949853/job/145792404162)

AU参照試験は、25%のゲインをSource Tick 0のProductionデバイス用の正規化ステップ点としても保存します。macOSでは開き直したOSTFPから期待どおりのサンプルを復元し、製品または許可範囲に含まれるパラメーターが一致しなければ拒否しました。確認範囲は初期値の点で、時刻を指定したAUオートメーションは未検証です。 [macOSのOSTFP試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47558519598/job/145794180770)

元の読み取り側が開いたまま、2回目のタイトル編集を確定します。新しいSDK接続は正確な識別情報で両方の確定結果を照合し、最新のOSTFPを読み取ります。それぞれの結果を、もう一方のパッケージの識別情報で照会すると拒否されます。

別のWALを使ったUndo試験では、開き直した各ホストがタイトルとノートのビューを復元し、以前のチェックポイントとバイト単位で同じOSTFPを保存します。最初の保存と保存付きUndoは操作IDと保存改訂が別々です。元のOSTFPのバイト列が現在のファイルと一致していても、以前の保存改訂を指定した条件付き書き込みは競合します。

開き直したホストはタイトル編集をRedoして、SDKのタイトルとノートのビューを更新し、2つ目のZIPと完全に一致する内容を4番目の操作IDで保存します。4件の確定結果は引き続き読み取れます。Redo後も、2番目の改訂を指定した条件付き書き込みは競合します。

WindowsのVST3試験は、各SDKのWAL試験の記録7工程を、タイトルとノートのToolインスタンスで再生します。各Toolは、オープン、編集、Undo、Redoで1回ずつビューを取得します。3回の保存では追加取得は発生しません。 [WAL保存とTool通知の図解](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-wal-saves-and-follow-undo-and-redo)

通知を遅らせる試験では、データソースの改訂を進めながらUndo通知を保留します。両ToolはRedoが届くまで改訂2のビューを維持し、改訂4を1回取得します。その後に遅れたUndoや重複Redoが届いても、改訂4を保持します。

別のWAL試験では、Redo後にノートのデータソースだけを改訂3に留めます。タイトル用Toolは改訂4をすぐに読み、ノート用Toolは改訂4の要求を保留します。データソースが追いつくと、追加通知なしに改訂4を1回取得します。

同じ試験は、改訂4で期待されるバイト列を含みながら、改訂3と記されたノートビューも返します。Toolはこのビューを拒否し、改訂4の要求を保留したまま、正しいラベルの応答だけを受理します。タイトル用Toolは取得を繰り返しません。

両SDKは改訂4で、ノートの購読を音高だけに限定した購読へ差し替えます。Windows試験では、広い範囲のノート読み取りを待っている間に、ホストが音高データソースを接続します。終了したデータソースには以後の要求が届かず、タイトル用Toolは再取得せずに改訂4のビューを保持します。

既存のタイトル権限で、新しいタイトルを改訂5として公開し、保存できます。ネイティブのタイトル用Toolと音高専用Toolは新しい改訂を各1回読み取ります。保存では対応する確定結果が記録され、追加のビュー取得や終了済みデータソースへの要求は発生しません。

両SDKホストはまず、終了済みの全ノート権限と音高専用の読み取り権限で送った同じタイトル提案を拒否します。編集ハンドラーは呼ばれず、プロジェクト改訂、ビュー、チェックポイント、確定結果は変わりません。その後、既存のタイトル権限で送ると1回だけ確定します。

4言語の閲覧版では、WALの再現試験で遅れて届くUndo通知、読み取り待ちのノート購読を音高専用に差し替える操作、開き直した後に失効済み権限を拒否する手順を扱います。 [WAL通知と権限の再現試験](../examples/sdk/tools-editing/README.md#refresh-wal-views-after-delayed-notifications) · [権限範囲の差し替えと保存競合の図解](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#narrow-a-subscription-and-keep-editing-after-reopening)

4言語のProject Sync閲覧版には、編集を保存するコマンド、ノート購読から音高専用購読への切り替え、ソースの全36図があります。Windowsの試験では、単体Coreの経路に続き、両SDKでOSTFPの経路を実行し、Redo後のベロシティ編集まで確認しました。 [ノート編集と音高専用ビュー](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#keep-note-editing-separate-from-pitch-only-views)

保存後、両ホストは現在のプロジェクト改訂で、認可済みタイトル権限を使って同じ提案を再送します。応答は `SDK.IDEMPOTENCY_CONFLICT` で、新しい確定結果、OSTFPの正確なバイト列、範囲付きビューを保持します。VST3試験では追加のビュー取得は発生しません。

同じタイトル権限でも、新しい提案IDで異なるタイトルを適用できます。両SDKはプロジェクト改訂6を保存し、以前の確定結果を保持しながら、そのOSTFPの正確な識別情報を持つ新しい確定結果を返します。有効な2つのVST3ビューは編集時に1回ずつ更新され、保存中はキャッシュ済みのビューを保持します。

別のSDKを使う独立プロセスは、WALチェックポイントを開き直し、OSTFP、WAV、タイトル編集の確定結果2件を確認します。続いて改訂1からタイトル用と音高専用の購読を開始します。以前の通知と読み取りIDは拒否されます。ネイティブ試験では、新しいToolごとの1回の取得の前後で、以前の接続の通知を破棄します。

開き直したホストは、提案が現在のプロジェクト改訂を指していても以前のタイトル権限を拒否します。同じ提案を新しい権限で送ると、改訂2で1回だけ適用し、再読込時の保存改訂を基準に保存します。2つの新しいネイティブビューは編集時に各1回取得されます。拒否と保存では追加取得は発生しません。

開き直したホストに未保存のタイトル編集がある間に、別プロセスが競合するWAL保存を先に確定します。両SDKホストは競合時にローカル編集と音高専用の権限を保持します。ネイティブToolはローカル編集と明示的な変更破棄・再読込でビューを取得し、保存が拒否されたときは追加取得しません。

ホストは既存の権限で新しいタイトル編集を公開し、再読込で採用した保存改訂を基準に保存します。WAVのバイト列と音高専用ビューは変わりません。編集再開後の保存と競合側の保存では確定結果をどちらも取得でき、拒否された保存の結果は記録されません。

参照試験では、確定結果の挿入を失敗させて、編集再開後の最初の書き込みをロールバックします。ライブ編集と採用したチェックポイントは変わりません。同じ操作IDで明示的に再送すると1回だけ保存され、どちらの試行でもネイティブToolはビューを取得しません。

別のWALチェックポイントでは、ロールバックから再送までの間に独立した保存で保存改訂が進みます。両SDKは古い再送を拒否し、ライブのタイトルビューと音高専用ビューを維持し、競合側のOSTFPと確定結果を変更しません。元の操作には確定結果がありません。

両ホストは古い下書きを明示的に破棄し、その間に保存されたOSTFPを読み直して、新しい編集をその保存改訂を基準に保存します。ネイティブToolは再読込と編集のそれぞれで、許可されたビューを1回ずつ読み、保存時には追加取得しません。

新しい編集をUndoすると、その間に保存されたOSTFPがバイト単位で復元され、新たな確定結果とともに保存されます。元の確定結果も引き続き取得できます。バイト列が同じでも古い保存改訂を指定した書き込みは競合します。ネイティブToolはUndoで1回読み取り、保存時にはキャッシュ済みのビューを保持します。

Redoの結果を保存すると、復旧後の編集のZIPを新しい保存改訂に戻します。同じZIPに対応する2つの確定結果は両方とも有効です。元の編集と同じバイト列でも、条件付き書き込みに元の古い改訂を指定すると競合します。Windowsの試験では、RedoでToolごとに1回取得し、保存では追加取得しません。

両SDKの参照ホストは、Redo後に新しいノート編集権限を使用します。全ノートビューでベロシティが変わり、音高専用ビューには同じ音高だけが残ること、両ホストが保存したOSTFPがバイト単位で一致することを確認します。元のWAVと有効なScoreの紐付けは保持されます。Windowsの試験では編集時に1回更新し、保存時は更新しません。

同じ提案を最初に音高専用の権限で送ると、編集ハンドラーは呼ばれず、チェックポイントは変わらず、確定結果も作られません。Windowsの試験では、拒否時に追加のビュー取得はありません。編集権限を持つクライアントは引き続き同じ提案を適用し、保存できます。

各SDKは相手が保存したベロシティのチェックポイントを独立して開きます。新しいタイトル・音高専用・ノートの購読は改訂1から始まり、保存元セッションの通知と読み取りIDを拒否します。読み取り側は、保存済みノート、WAVの正確なバイト列、Redoとベロシティ編集の保存結果を確認します。

WindowsのVST3参照プローブは、開き直したノートビューと音高専用ビューも再生します。両インスタンスは改訂1を1回だけ取得し、以前の接続から遅れて届いた改訂10の通知を拒否します。

ノートのスナップショットがまだ利用できない間に、新しい音高専用Toolが自身のビューを取得します。ノート用Toolは改訂1を要求し続け、自身のスナップショットが利用可能になった後の更新で1回だけ取得します。

開き直したホストは新しい権限でタイトル編集を保存します。両SDKは同じOSTFPのバイト列を生成し、ベロシティと音声を保持します。再接続したVST3 Toolは通知が重複しても改訂2を各1回だけ取得し、新しい保存結果と以前のベロシティ編集の保存結果をどちらも読み取れます。

同じホストはその編集のUndoを保存し、ベロシティ編集後のOSTFPをバイト単位で復元します。元のベロシティ編集とUndoの確定結果は同一バイト列を指し、保存改訂は異なります。各VST3 Toolはプロジェクト改訂3で1回取得し、保存時にはキャッシュしたビューを保持します。

Redoを保存すると、タイトル変更後のZIPが別の確定結果で保存されます。同じZIPに対応する以前のタイトル改訂を指定した条件付き書き込みは競合し、確定結果を作りません。WindowsのVST3 Toolは両方とも改訂4を1回読み取り、保存時はキャッシュ済みのビューを保持します。

WindowsのVST3は、直接読み込んだ場合と接続した状態での再現試験の両方で、Redo後の新しいベロシティ提案を返します。NodeとPythonは、音高専用の権限を通した提案を拒否し、ノート編集権限を通すと同じ編集済みOSTFPを保存します。ベロシティ65が見えるのはノートビューだけです。元のWAVと以前の確定結果は保持されます。

外部Project Syncチェッカーは、Editing Profileチェッカーとは別に、DAWで実測した証跡を検証します。アダプターのインターフェースは有効な2つの購読、権限範囲の切り替え、旧接続の通知を使った再現試験、保存・Undo・Redo・再読込を扱います。2つの出力についてScoreと紐付いたWAV、ManifestとProductionのハッシュを確認します。チェッカー自体は模擬アダプターで回帰試験済みです。独立DAWでの実行は未検証です。 [外部チェッカー](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

チェッカーは照合済みの出力をそのまま保持し、レポートと参照試験データに照らしてオフラインで再検証します。Windowsの模擬アダプター試験は、改変した出力ハッシュ、レポート側のハッシュも更新して改変した紐付きWAV、埋め込まれた複製と異なるトレースを拒否しました。オフライン合格が示すのは提出物の検証結果です。第三者DAWでの動作を示すには、元の実行とホストの記録も必要です。 [オフライン検証手順](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

WindowsのSDK参照ホストは、実際のEditing Profile VST3のベロシティ提案、2つのTypeScript Project Syncクライアント、SQLite保存を使って、外部チェッカーの全シナリオを実行しました。観測した9工程は検査に通過し、2つの実際のOSTFP出力もオフラインで再検証できました。これは参照ホストでの結果で、独立DAWでの試験は未実施です。 [証跡を出力する参照ホスト](../../../../examples/sdk/tools-editing/project-sync-evidence-host.mjs)

Windows CIはEditing Profileの試験モジュールをビルドし、Linuxでのオフライン検証用にProject Syncレポートと出力を公開します。参照アダプターは、編集プロセスの終了後に新しいプロセスでSQLiteを開き直します。CIで取得・再生した証跡から、新しい購読、保存直後と再読込後のOSTFPのバイト単位の一致、ソースコミットとチェッカーの識別情報を確認しました。 [GitHub Actionsの検証](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47610218587/job/145958325014)

Project Syncトレース版4は、閉じたセッションの編集購読で、開き直したセッションを編集できないことを検証します。どちらのセッションも改訂1から始まります。Windows参考ホストは、現在の保存済みノート値と新しい提案IDを使った提案を拒否し、SQLiteの保存内容と表示中のスコアを保持しました。通知や読み取りも発生しませんでした。実行時の採取とオフライン照合はローカルで通過しました。独立DAWでの実行は今後の検証です。 [再読込後の接続分離を検証する手順](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

トレース版5では、各OSTFP出力のハッシュと、アダプターが読み取った保存改訂を対応付けます。保存、Undo、Redoの保存改訂がそれぞれ異なることを確認し、古い提案、権限外の提案、解除済み接続からの提案を拒否した後に、ファイルのバイト列が同じでも保存改訂が変われば検出します。Windows参考ホストではSQLiteの改訂を読み取りました。検証ツールは、他の保存アダプターが発行した数値以外の改訂も扱えます。 [保存改訂を検証する手順](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

2つの独立した書き込み元は、両方の準備が整った後、同じ操作ID、期待する保存改訂、OSTFPのバイト列を送ります。保存改訂は1回だけ進み、両者は同じ確定済み改訂を受け取ります。同じIDを別の有効なOSTFPのバイト列に使うと、両SDKで `SDK.IDEMPOTENCY_CONFLICT` が返り、チェックポイントと確定結果は変わりません。

準備済みの書き込み元が、共通の新しい操作IDで異なるOSTFPのバイト列を送ると、保存改訂を進めるのは片方だけです。もう一方は同じ診断で失敗します。拒否されたバイト列での確定結果の照会も失敗し、保存されたZIPは先に確定した要求とバイト単位で一致します。

4言語の閲覧版は、WALのロールバック後の再試行、バイト単位で復元する保存付きUndoとRedo、同一操作IDを使う2種類の同時保存試験を扱います。 [同時保存の手順](../examples/sdk/tools-editing/README.md#resolve-concurrent-saves-using-the-same-operation-id)

ローカルNode.jsのIPC例は、独立したエディターとエフェクトの両クライアントが読み取り範囲を保持しながら、古いビューを拒否することを確認します。条件付き保存の後、新しいマネージャーは音声素材付きOSTFPをバイト単位で同じ状態で開き直し、新しい購読を発行します。 [独立した参加者の例](../../../../examples/sdk/daw-extensions/README.md#recover-an-ostfp-with-independent-participants)

任意の言語間試験では、JavaScriptが作ったチェックポイントをPythonで開きます。競合したJavaScriptの保存が先に通ると、Pythonの古い改訂に基づく保存は拒否されます。Pythonはマネージャーの承認を受けて破棄・再読込し、新しい保存改訂を基準に保存します。新しいJavaScriptマネージャーは、確定済みの3件の保存結果、拒否された保存に結果がないこと、タイトルとタイミングのビュー、アーカイブと参照解決したWAVの識別情報を照合します。 [言語間の引き継ぎ](../../../../examples/sdk/daw-extensions/README.md#recover-an-ostfp-with-independent-participants)

<a id="ostf-tools-editing-profile"></a>
## OSTF Tools編集プロファイル

開発中のSDKは、ベロシティ、音階、ノート分割に共通のパッケージ依存関係検査を提供します。参照ホストは、読み込んだOSTFPをToolへの接続前に照合します。ノート分割では、メモリー上で空の提案を使い、元のスコアも検査します。独立したDAWの検証状況は別途記録します。

[編集の相互運用仕様](../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)は、DAWに必要な操作と、保存結果が音楽的に等価となる条件を定義します。参照試験は単体CoreとScoreだけのOSTFPを使い、同じToolをJavaScriptとPythonのホストで実行します。Windows試験は実VST3も動かし、Pythonホストで改訂照合付きのSQLite確定、再読込、Undoを試します。外部アダプター試験は、参照ループバックで適合試験のインターフェースを確認します。第三者DAWでは同じケースを実際の保存・Undo経路で実行する必要があります。

VST3に依存しない発見仕様案には、検索先、記述子、インストールの準備、ローカル許可の参考試験があります。フレーム接続のアダプター試験では、起動拒否と編集、保存とUndoの競合、同じSQLiteを使ったホストの再起動を扱います。第三者DAWでは、実際の検索・起動・プロジェクト編集処理の検証が残っています。 [DAW連携の検証記録](../examples/sdk/tools-editing/README.md#verify-a-daw-integration-against-a-recorded-source-revision)

JavaScriptとPythonの参考アダプターは、1件の編集案を受け取り、ツールの正常終了を確認してから使います。ツールは初期化時に終了応答への対応を宣言できます。従来のツールは入力のEOFで終了します。Windowsでは提案フレームの中断、子プロセスの異常終了、終了要求の拒否、応答IDの不一致、期限切れを検証しました。いずれの失敗でも単体プロジェクトまたは既存のOSTFPの保存状態を保持し、プレビュー・保存・Undoの出力は作成しません。 [フレーム接続アダプターの例](../examples/sdk/tools-editing/README.md#verify-a-daw-integration-against-a-recorded-source-revision)

外部ホスト用の検証ツールでは、両方のファイル形式について終了要求と応答をツール側で保存し、再検証できます。正常時は保存後の編集とUndoを確認します。応答IDの不一致や拒否の場合は元の状態が維持されたかを確認し、SQLiteの検証が有効な場合はチェックポイントも照合します。 [記録の取得・再検証手順](../examples/sdk/tools-editing/README.md#check-a-local-approval-before-starting-the-tool)

<a id="track-freeze"></a>
## トラックフリーズ

[トラックフリーズの草案](../spec/6.0/TRACK_FREEZE_DRAFT.md)は状態検査、フリーズ、解除、レンダー結果の再生を定義します。TypeScript/JavaScriptとPythonは宣言を調べ、紐付いたPCM WAVEを確認し、完全なZIPの書き出しを準備します。両参照ホストは条件付きSQLite保存、再読込、Undoを試し、競合するミキサー設定の保存も扱います。単一リージョンの試験は選択したプリフェーダーPCMサンプルを検証します。MIDI信号経路の試験は音源とインサートの切り替えを確認し、プリフェーダーとポストフェーダーのセンドを測定します。両SDKは再生情報の検査で各センドの保存済み取り出し位置を報告します。ネイティブレンダーと音声デバイスでの再生はホストが担当します。 [MIDI信号経路の試験](../examples/sdk/track-freeze/README.md#follow-a-midi-freeze-through-two-sends)

オフラインDAWキャプチャーチェッカーは、MIDIまたは単一のネイティブ音声リージョンについて、保存アーカイブ6件とWAV 24件を検証します。音声プロファイルは紐付いた元のWAVを解決し、ソースフレームのオフセット、配置、リージョン外の無音をホストのライブキャプチャーとは別に確認します。合成試験は有効な証跡、改変された古いアーカイブ、センドの取り出し位置の誤り、二重再生、ソースオフセットの誤り、解除時のリージョン編集を扱います。独立DAWのキャプチャーは未取得です。 [DAWキャプチャー手順](../examples/sdk/track-freeze/README.md#check-a-daw-capture)

フリーズまたは解除を準備する前に、両SDKは元リージョンで宣言されたフレーム範囲とフェード、メディアの紐付けを確認します。認識できる整数PCM WAVEソースについては、実際のフレーム数、サンプルレート、チャンネル数を保存メタデータと照合します。共通WAV検査ツールは、標準PCMと、整数PCMサブタイプのWAVE_FORMAT_EXTENSIBLEで、有効ビット幅とコンテナ幅が等しいモノラルまたはステレオを受け付けます。 [準備時の制約](../examples/sdk/track-freeze/README.md#stage-a-render-for-conditional-save)

対象チャンネルの有効なPortable DSPスロットについて、グラフとの対応と必要なメディアの紐付けを確認します。真偽値のデバイスオートメーションはこの確認とネイティブ状態の確認の双方で考慮します。検査区間は、フリーズ時はレンダー区間、解除時はライブ再生のタイムラインです。準備処理はPortable DSPのProduction参照の固定値とManifestのダイジェストを更新し、グラフとリソースのバイト列を保持します。 [Portable DSPの依存関係の例](../examples/sdk/track-freeze/README.md#portable-dsp-dependencies)

4言語の閲覧版は、宣言、紐付けたレンダーの検査、保存準備、差し替え、解除、参照ホストのSaveとUndo、MIDIの信号経路、4つのDAWキャプチャープロファイルを扱います。28件の図とコードブロックが原文と一致し、ローカルでPCM 360,000フレームと29件の模擬キャプチャー回帰試験を確認しました。 [日本語ガイド](../examples/sdk/track-freeze/README.md)

JavaScriptとPythonの参照ホストは、フリーズ中の元デバイスのオートメーション編集を拒否します。解除と元デバイスの編集を1改訂で保存し、UndoとRedoできることも確認します。編集可否はホストの操作ハンドラーが判定します。 [フリーズ中の編集の参照試験](../examples/sdk/track-freeze/README.md#edit-a-frozen-track)

任意のオフラインキャプチャープロファイルは、11件のOSTFPチェックポイント、44件のPCM WAV、報告された改訂履歴で同じ編集を検証します。6チェックポイントの基本プロファイルも利用できます。独立DAWでのキャプチャーは未検証です。 [拡張DAWキャプチャー](../examples/sdk/track-freeze/README.md#capture-device-edits-while-frozen)

キャプチャーチェッカーは、どちらのキャプチャー版でも機械可読の試験ケースをDAWアダプターに渡し、出力を検証できます。サブプロセス試験には模擬ファイルを使います。 [アダプターの実行と試験ケースの項目](../examples/sdk/track-freeze/README.md#run-a-daw-capture-adapter)

両SDKは、ホストが新たにレンダーしたWAVEを使い、保存済みのフリーズ1件を明示的に差し替える保存候補を作成します。候補には以前のWAVE、ほかのフリーズ、ミキサー編集が残ります。 [差し替えの保存準備](../examples/sdk/track-freeze/README.md#replace-a-saved-freeze-render)

Node.jsとPythonの参照ホストは、競合する再レンダー保存を比較し、再読込後に古いレンダーのハッシュを拒否します。保存後に選択したWAVを確認し、UndoとRedoでの正確な復元を照合します。 [参照ホストでの差し替えとUndo](../examples/sdk/track-freeze/README.md#save-a-replacement-and-undo-it)

任意の再レンダー用キャプチャープロファイルは、12件のOSTFPチェックポイント、48件のWAV、報告された改訂で同じ手順を検証します。既存のキャプチャープロファイルも利用できます。 [再レンダーのキャプチャー手順](../examples/sdk/track-freeze/README.md#capture-a-replacement-freeze-render)

両SDKは保存済みのフリーズをすべて検査し、1件の保存候補で一括解除できます。レンダー素材、紐付け、ミキサー設定は保持されます。ライブ入力がそろわない場合は操作全体が失敗します。 [全トラックのフリーズ解除](../examples/sdk/track-freeze/README.md#unfreeze-all-tracks-in-one-save)

両参照ホストで、MIDIとオーディオの両トラックをフリーズしたプロジェクトに対し、1回の条件付き保存と1回のUndoを確認します。競合するミキサー保存では両方のフリーズが残り、再試行が成功すると公開パッケージリーダーで開き直せます。 [全トラック解除の保存とUndo](../examples/sdk/track-freeze/README.md#save-all-track-unfreeze-and-undo-it)

任意の全トラック用キャプチャープロファイルは、13件のOSTFPチェックポイント、59件のWAV、報告された改訂でその手順を確認します。分離したオーディオのセンドとマスター出力、別のMIDIプリフェーダー入力を比較します。独立DAWのキャプチャーは未検証です。 [全トラックのキャプチャー手順](../examples/sdk/track-freeze/README.md#capture-all-track-unfreeze)

<a id="match-an-audio-boundary-to-the-tempo-saved-in-the-score"></a>
## スコアに保存したテンポでオーディオの境界を求める

波形を保存済みのスコアに合わせるときは、Coreの元のバイト列を ostfElapsedSourceSampleFrames に渡します。四分音符が480 tick、120.1 BPM、44,100 Hzなら、最初の1 tickは正確に55125/1201フレームです。Rustの elapsed_sample_frames でも同じ分数になります。C++エディターでテンポを編集中なら、編集後の概要を ostfElapsedSampleFrames に渡すと、画面上のテンポで計算できます。

<a id="place-a-selection-on-the-audio-sample-grid"></a>
## 選択区間の長さをオーディオのフレーム数で読む

この曲を44,100 Hzで扱うと、最初の1拍は42,336フレーム、次の1拍は21,168フレーム、合わせて63,504フレームです。最初の1 tickだけなら441/10フレーム（44.1）です。波形上の位置やバッファーの長さを整数で決める時点まで、ホストは端数を保持できます。

## Liteの曲を .ostfl で保存する

6.0系のdevelopでは、新規Liteの曲を `.ostfl` で保存します。5.4の例で使われた `.ostfl.json` も引き続き開けます。変わるのはファイル名だけです。

[D6-112](../spec/6.0/SPECIFICATION.md#lite-filename) · [practice.ostfl](../../../../examples/sdk/practice.ostfl)

<a id="show-the-duration-of-a-selection-in-a-rust-editor"></a>
## Rustエディターで選択区間の秒数を表示する

この例は4分音符あたり960 tickです。最初の1拍は62.5 BPMで0.96秒、次の1拍は125 BPMで0.48秒です。Rustプレビューで2拍を選択すると1.44秒と表示できます。この計算で使う位置は元のスコアのtickです。演奏プランで同じ小節を繰り返した場合、各回の再生位置は別に扱います。

`elapsed_score_seconds(&score, start_tick, end_tick)`

読み込んだScoreOverviewと開始・終了tickを渡します。開始位置のテンポ変更は選択範囲に含まれ、終了位置の変更は次の範囲に適用されます。空の範囲は0秒です。長さがある範囲では開始位置に有効なテンポが必要です。開始と終了の逆転、テンポ列の不正、秒数が有限値に収まらない場合はエラーを返します。

[selection_time.rs](../../../../sdk/rust/examples/selection_time.rs)

<a id="try-a-two-bar-song-in-34"></a>
## 3拍子の2小節を試す

3拍子の2小節を図示し、導入済みの両SDKで展開と逆変換を実行した。復元した演奏データが一致し、Python CLIのレポートは入出力の実バイトに一致した。重複キー、丸められる数値、変更されたID、セクション外のノート長、曲の言語一覧と歌詞の言語の区別を含む追加の9ケースも各SDKで確認した。

[practice.ostfl](../../../../examples/sdk/practice.ostfl)

<a id="keep-the-source-uri-when-the-musician-switches-songs"></a>
## 曲を切り替えても変換元を特定する

JavaScriptのエディターで書き出し中に別の曲を開いても、レポートには書き出し開始時の入出力URIが残ります。ホストがgetterでURIを返す場合も同じです。返ってきたコード進行がどの曲のものかは、レポートの元ファイルのSHA-256で確認できます。

<a id="choose-an-export-by-its-input-file"></a>
## 開いたファイルから書き出し操作を選ぶ

書き出し操作を表示する前に、導入済みSDKの対応宣言を読みます。単体スコアを開いたときはCore用、プロジェクトを開いたときはOSTFP用の宣言を選びます。どちらも入力条件があります。実際のファイルを変換して、レポートを確認してからコード進行を共有できます。

| | `offer.id` | `module / action` |
| --- | --- | --- |
| `.ostf` | `core-song-metadata-to-lite` | `lite / convert` |
| `.ostfp` | `project-song-metadata-to-lite` | `lite / convert` |

<a id="export-four-chords-from-a-score-only-project"></a>
## スコアだけのプロジェクトから4つのコードを渡す

`projectOstfpToLite` · `project_ostfp_to_lite`

バンドに渡したいのはプロジェクト内の4つのコードです。下の例では曲の副題と言語一覧の省略を許可します。返ってくるのはコード進行を含むLiteと、省いた2項目の保存場所を示すレポートです。元データのSHA-256はプロジェクト全体を指します。録音素材や制作文書も含む場合は、元のプロジェクトを保持して拒否レポートを確認します。

<a id="keep-the-original-song-when-a-lite-export-is-refused"></a>
## Liteに書き出せないときに元の曲を残す

変換が拒否されたらLiteCollapseErrorのreportを読みます。sourceは、省略が許可された項目も含む元のCore全体を識別します。lossesの各位置は変換できなかった残りの内容を示し、出力は記録されません。省略指定の誤りやバイト数・イベント数の上限超過は、それぞれの診断で区別できます。

[CoreからLiteへ](../../../guides/ja/score.md#lite-projection)

CoreからLiteへの結果APIは、既存の報告付きで完全変換、部分変換、拒否を返します。インストール後の検証では、各結果と損失位置、Liteデータの一致を確認し、各出力ダイジェストを実際に返ったバイト列と照合します。 [結果APIとサンプル](../sdk/API_REFERENCE.md#core-to-lite-result)

同じ結果APIの契約をOSTFPからLiteへの変換にも使えます。拒否箇所が実際のManifestまたはScoreメンバーを指すこと、入力アーカイブの識別情報が元のバイト列と一致することを確認します。 [OSTFP変換の結果API](../sdk/API_REFERENCE.md#ostfp-to-lite-result)

## 2つの録音の振幅差を照合

束縛の検証引数と比較フレーム数の上限を渡します。各入力にはPCM方式1のRIFF/WAVEファイル全体を渡し、符号付き16ビットまたは3バイト詰め24ビットのリトルエンディアンデコーダーを宣言します。左右のファイルはビット深度が異なっていても比較できます。サンプルレート・チャンネル数・比較フレーム数を一致させ、必要に応じて共通の窓または各入力のフレーム範囲を指定します。

[PCM](../../../guides/ja/audio.md#pcm-depth) · [JSON](../../../../sdk/fixtures/pcm-depth-comparison.json) · [Audio Analysisのインポート先とPCM比較](../sdk/API_ARCHITECTURE.ja.md#audio-analysis-entry-points)

## SDK 0.9.0のハードクリップ

JavaScript・Pythonの両方で2つのDSP文書版から期待どおりのPCMバイト列を得た。各実装で入力8ケースと設定・接続17ケースを検証し、モノラル、ステレオ、クリップ後のディレイも確認した。数値エラー時は完了フレームまでを返す。新しい対応宣言は設定値が固定のハードクリップを対象とする。オートメーションとtanhは未対応。

[PCM](../../../guides/ja/audio.md#hard-clip) · [API](../sdk/API_REFERENCE.md#render-a-serial-portable-dsp-graph)

## ハードクリップの適合試験を準備

導入済みのSDK 0.8.0でステレオの例を開き、2つのDSP文書版と8種類の入力で、JavaScript・Pythonの双方が未対応を返すことを確認した。次の実装と照合するため、期待する出力と数値エラーが最初に起きる位置を記録した。

[PCM](../../../guides/ja/audio.md#hard-clip) · [JSON](../../../../sdk/fixtures/serial-hard-clip.json)

## JavaScriptとPythonでプロジェクトを受け渡す

公開版と開発版の全4組み合わせで、インストール済みのJavaScriptとPythonが同じ7,116バイトのプロジェクトを双方向に復元した。逆順到着と同一区間の再送に成功し、区間欠落、別の要求への応答、内容改変はエラーになった。今回の検証はローカルのパイプでメッセージを受け渡す範囲。実ネットワーク、認証、切断からの復帰は別途検証する。

[Daybreak](../../../guides/ja/workshop.md#exchange)

## Daybreakのスコアと録音を一緒に移行する

開発版のJavaScript・TypeScript・Python SDKは、素材IDごとに全バイトを渡すことで、単体Core 5.4をCore 6.0へ移行できます。変換後もホストは元の素材URIを使えます。

[API](../sdk/API_REFERENCE.md#migrate-a-standalone-score-with-its-recordings) · [Daybreak](../../../OVERVIEW.ja.md#standalone-media)

<a id="check-a-supplied-core-resource-by-id"></a>
## 素材IDを指定して単体Coreの参照を照合する

DAWで録音を差し替える前に、選んだファイルが曲で指定したテイクか確認できます。素材IDで宣言を選び、利用者が選択したファイルの全バイトを渡します。単体Core 5.4.0・6.0.0の4種類の素材に対応します。URIは記録された文字列のまま返し、ファイルやネットワークへのアクセスはホストが管理します。

[API](../sdk/API_REFERENCE.md#check-a-supplied-core-resource-by-id) · [JSON](../../../../sdk/fixtures/core-supplied-resource.json)

## 読み込み時の版の識別

一般のOSTFP読込は第三者が追加した `supplement` と `metadata` を未解釈の文書として列挙し、必須指定を別に報告する。追加文書のハッシュと元ZIPを検査できる。対応する編集操作ごとに、文書の依存を保てるかを確認する。[追加文書の規範](../spec/6.0/NATIVE_MIGRATION_DRAFT.md#任意補足文書)

新規パッケージの作成には `packageScore` / `package_score` を使う。固定5.4と6.0の単体Scoreを同じバイトで格納し、新しいManifestのScoreダイジェスト、ZIP上限、再オープンを検査する。[新規プロジェクトの保存例](../sdk/DEVELOPER_GUIDE.ja.md#自作スコアを新規プロジェクトとして保存する)

両SDKの共通入口で固定版と6.0のScore・OSTFPを開ける。利用側は入力サイズ、メンバー数、展開バイトの上限を指定する。元バイトの保持と呼出後の入力変更からの分離、未知の版と初期草案の診断を共通のケースで検査した。[SDKの使用例](../sdk/DEVELOPER_GUIDE.ja.md)

## Portable DSPの単体C++実行

独立サンプルの `portable_dsp_wav_gain` は、モノラル・ステレオの16ビット整数PCM WAVに線形ゲインを適用し、新しいWAVと機械可読の結果を出力する。Windowsでは出力PCM、結果JSON、クリッピングと入力の上書き拒否を照合した。 [独立WAVサンプル](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)

`--describe` は処理機能、音声形式、ゲインの単位と範囲、結果の版をJSONで返す。Windowsで、定義の上下限を渡したWAV出力と実行結果の版を確認した。

任意のPythonクライアントはWAV CLIの機能を照会し、別プロセスで処理して結果を受け取る。Windowsで、生成したPCMと結果JSONの一致、失敗時のエラーコード、既存ファイルの保持を確認した。 [Pythonクライアントの使い方](../sdk/portable-dsp/README.md#call-the-wav-tool-from-python)

ローカルJSONアダプターは、対応形式とゲインの範囲から入力スキーマを返し、起動時に指定した音声フォルダー内のWAVを処理する。Windowsで日本語ファイル名、処理後のPCM、フォルダー外の参照と上書きの拒否を確認した。 [JSONアダプターの使い方](../sdk/portable-dsp/README.md#use-the-local-json-tool)

任意のMCP標準入出力アダプターは同じゲイン操作を公開する。Windowsの独立JSON-RPCクライアントで、ツール発見、PCM出力、構造化結果とエラーを照合した。 [MCPアダプターの使い方](../sdk/portable-dsp/README.md#connect-a-local-mcp-client)

読み取り専用のWAV解析は、モノラル・ステレオのPCM16からチャンネル別の線形ピークとRMSを返す。WindowsではCLIと独立MCPクライアントで数値と入力ファイルの保持を確認した。 [WAV解析の使い方](../sdk/portable-dsp/README.md#measure-peak-and-rms-in-a-wav-file)

CLI・ローカルJSON・stdio MCPのWAV検査は、指定時に選択範囲の正負のPCM16端点をチャンネル別に数える。Windowsで全体・部分範囲・空範囲と他の検査項目との併用を検証した。 [PCM16端点の件数](../sdk/portable-dsp/README.md#count-pcm16-limit-samples-in-a-wav)

CLI・ローカルJSON・stdio MCPのWAV検査では、指定範囲の左右PCM16サンプルの正規化内積も取得できる。Windowsで同じ波形・逆極性・内積ゼロ・片側無音・モノラル・空範囲を検証した。 [WAVの左右チャンネル比較](../sdk/portable-dsp/README.md#compare-the-left-and-right-channels-of-a-wav)

スタンドアロンの比較JSON・ローカルJSON・stdio MCPで、対応区間ごとに加工前後のステレオ類似度と符号付き差分を取得できる。Windowsで差分−2、内積ゼロ、片側無音やモノラルのnull、末尾の短い区間を確認した。 [区間ごとのステレオ類似度比較](../sdk/portable-dsp/README.md#compare-stereo-similarity-across-aligned-windows)

同じ比較経路で、対応区間ごとに加工前後のMid/Side RMSと符号付き差分を取得できる。Windowsで極性、無音、モノラル、PCM16を整数に丸める前の値を照合した。 [区間ごとのMid/Side RMS比較](../sdk/portable-dsp/README.md#compare-midside-rms-across-aligned-windows)

任意ビルドのC ABIプレビューは、ABI版の照会と、呼び出し元が用意するFloat32バッファーへの固定ゲインを提供する。Windowsでインストール後の独立C利用例、無効な引数でバッファーが変わらないこと、公開シンボルを確認した。 [固定ゲインのC ABI](../sdk/portable-dsp/README.md#call-fixed-gain-through-the-c-abi-preview)

同じC ABIプレビューで、オブジェクトのレイアウトを公開せずに固定ディレイを準備、処理、リセット、解放できる。Windowsの独立C利用例で、ブロック間の履歴、無効なサイズの拒否とリセット後の無音を確認した。 [固定ディレイのC ABI](../sdk/portable-dsp/README.md#process-a-fixed-delay-across-c-audio-blocks)

独立C++ランタイムの1次ローパスは、インターリーブとチャンネル別のFloat32バッファーで各チャンネルの履歴を保持する。Windowsでブロック間のインパルス応答、48 kHzと96 kHzの周波数応答、重なったバッファーの拒否を確認した。 [Float32ストリームの1次ローパス](../sdk/portable-dsp/README.md#filter-a-float32-stream-with-a-one-pole-low-pass)

独立C++ランタイムの2次フィルターは、正規化係数とbinary64の履歴でFloat32を処理する。Windowsでインパルス、分割ブロック、数値範囲外のブロックを拒否した際の状態保持を確認した。 [正規化2次フィルター](../sdk/portable-dsp/README.md#apply-a-normalized-biquad-to-a-float32-stream)

独立C++ランタイムのFIRは、アプリが渡す係数をコピーし、Float32のインターリーブとプレーナーを処理する。Windowsでインストール済みライブラリにリンクした別のC++プロジェクトが、3タップのインパルス応答を照合した。 [固定インパルス応答](../sdk/portable-dsp/README.md#standalone-fir)

オプションのC ABIは、同じ2次フィルターをインターリーブFloat32に適用する。Windowsの独立C試験で、無効なサイズと数値エラーが別の状態コードになり、失敗後のサンプルと履歴が保たれることを照合した。 [C ABIでの2次フィルター](../sdk/portable-dsp/README.md#process-a-normalized-biquad-through-the-c-abi)

独立Python例で、同じC ABIの2次フィルターに正規化係数を渡して処理できる。Windowsでブロック間のインパルス、数値エラーの区別、入力と履歴の保持を確認した。 [Pythonでの正規化2次フィルター](../sdk/portable-dsp/README.md#process-normalized-biquad-coefficients-from-python)

オプションのC ABIで同じ1次ローパスを準備し、インターリーブしたFloat32を処理、リセット、解放できる。Windowsでインストール済みライブラリを使うC例と、既存Pythonゲイン・ディレイへの影響を検証した。 [C ABIでの1次ローパス](../sdk/portable-dsp/README.md#process-a-one-pole-low-pass-through-the-c-abi)

独立Python例は、C ABIの1次ローパスを使って連続ブロックを処理できる。Windowsでインパルス応答、無効なブロックの保持、カットオフの検証、解放を確認した。 [Pythonでの1次ローパス](../sdk/portable-dsp/README.md#filter-consecutive-float32-blocks-from-python)

PCM16 WAVのローパス例は、インストール済みのフィルターを使ってモノラル・ステレオを処理する。Windowsで複数のブロック幅での一致、丸め、既存ファイルの保護を確認した。 [WAVへのローパス処理](../sdk/portable-dsp/README.md#apply-a-low-pass-to-a-pcm16-wav)

対応するC関数を持つライブラリでは、ローカルMCPでWAVのローパスを発見して実行できる。Windowsで新旧DLLの検出を照合し、従来のディレイ専用DLLでもディレイを利用できることを確認した。 [MCPでのWAVローパス](../sdk/portable-dsp/README.md#discover-and-apply-the-wav-low-pass-over-mcp)

ローパスの生成物を別のMCP接続で元のWAVと比較できる。Windowsで加工後の区間別ピークとRMSをPCM16から計算した値に照合した。 [ローパス前後のピークとRMS](../sdk/portable-dsp/README.md#measure-peak-and-rms-changes-after-a-low-pass)

標準ライブラリだけを使用する独立Python例で、インストール済みのC ABIから固定ゲインを呼び出せる。WindowsでABI版の照合、バッファーのレイアウト検査、インプレース処理を確認した。 [Pythonでの固定ゲイン](../sdk/portable-dsp/README.md#call-the-installed-c-library-from-python)

同じPython例から、固定ディレイのハンドルを所有してブロック処理、リセット、解放ができる。Windowsで不正ブロックの拒否、ブロック間の履歴、例外時の解放を確認した。 [Pythonでの固定ディレイ](../sdk/portable-dsp/README.md#keep-delay-state-across-python-blocks)

固定ディレイを使う独立PythonのWAV例は、PCM16をブロック単位で処理し、元の長さと余韻を含む長さを選べる。WindowsでPCM16上下限の保持、短いモノラル入力、空入力、既存出力の保護を確認した。 [PythonでWAVに固定ディレイをかける](../sdk/portable-dsp/README.md#delay-a-pcm16-wav-from-python)

外部クライアントはWAVディレイの機能記述から、必要なABI、入力の単位と既定値、成功時のフレーム集計を取得できる。Windowsでライブラリなしでの機能取得と実際の出力を確認した。 [WAVディレイの機能記述](../sdk/portable-dsp/README.md#discover-the-wav-delay-parameters)

オプションのstdio MCPアダプターで、インストール済みCライブラリのPCM16 WAVディレイを音声フォルダー内のファイルに適用できる。Windowsで独立クライアントを使い、ツール発見、構造化出力、余韻、既存出力の保護を確認した。 [WAVディレイのローカルMCP](../sdk/portable-dsp/README.md#run-the-wav-delay-as-a-local-mcp-tool)

クライアント例で、ディレイが返したファイルをもう一つのMCPツールで検査できる。Windowsで両チャンネルのピーク位置の移動と、空入力のnullを照合した。 [ディレイ後のピーク位置の測定](../sdk/portable-dsp/README.md#measure-the-peak-shift-after-a-delay)

Mid/Sideの最大絶対振幅も区間別に比較できる。Windowsの独立MCP試験と4言語の掲載例で、RMSとピークを同じリクエストで取得し、無音を含む区間で値が異なることを照合した。 [Mid/SideのピークとRMSの比較](../sdk/portable-dsp/README.md#compare-midside-peaks-and-rms-together)

CLI・ローカルJSON・stdio MCPのWAV検査では、左右の和と差を半分にしたMid/SideのRMSも取得できる。Windowsで、丸め前の半刻み、フルスケール近傍、無音、空範囲、モノラルと範囲指定を検証した。 [Mid/Side RMS](../sdk/portable-dsp/README.md#measure-mid-and-side-rms-in-a-wav)

Mid/Sideの最大絶対振幅もCLI・ローカルJSON・stdio MCPで取得できる。Windowsで独立参照の単発ピーク、フルスケール、半刻み、無音、空範囲を照合した。 [Mid/Sideピーク](../sdk/portable-dsp/README.md#measure-mid-and-side-peaks-in-a-wav)

区間幅を指定する場合は、区間ごとのMid/Sideピークも取得できる。Windowsで途中開始、短い最終区間、空範囲の結果とモノラル区間を検証した。 [区間ごとのMid/Sideピーク](../sdk/portable-dsp/README.md#measure-mid-and-side-peaks-across-successive-windows)

同じ区間で丸め前のMid/Side RMSを取得し、ピークと比較できる。Windowsで短い最終区間のRMSと、同じピークでRMSが異なる例を照合した。 [区間ごとのMid/Side RMS](../sdk/portable-dsp/README.md#measure-mid-and-side-rms-across-successive-windows)

CLI・ローカルJSON・stdio MCPは区間ごとのステレオ相似度も取得できる。Windowsで同一波形と逆極性が混在する例、内積ゼロ、片側無音、短い最終区間と空範囲を照合した。 [区間ごとのステレオ相似度](../sdk/portable-dsp/README.md#compare-stereo-similarity-across-successive-windows)

相似度が負の区間だけを切り出してモノラル化するMCP例を、Windowsで出力PCMと入力保持まで照合した。 [逆極性の区間のモノラル試聴](../sdk/portable-dsp/README.md#preview-an-opposite-polarity-window-in-mono)

CLI・ローカルJSON・stdio MCPで区間別にDCオフセットを取得できる。Windowsで正負が相殺する範囲、途中開始、短い区間、モノラルと空範囲を照合した。 [区間ごとのDCオフセット](../sdk/portable-dsp/README.md#measure-dc-offset-across-successive-windows)

偏りのある区間だけを切り出し、DCオフセットを除去して再検査するMCP例を、Windowsで補正PCMと原本の保持まで照合した。 [区間のDCオフセット補正](../sdk/portable-dsp/README.md#center-an-excerpt-with-a-local-dc-offset)

CLI・ローカルJSON・stdio MCPでは、各区間のチャンネル別RMSも取得できる。Windowsでモノラル、左右のレベルの切り替わり、短い最終区間と空範囲を照合した。 [区間ごとのチャンネル別RMS](../sdk/portable-dsp/README.md#measure-per-channel-rms-across-successive-windows)

MCPの例では、ピーク最大の区間とRMS最大の区間を比較し、RMSを基準に波形を切り出せる。Windowsで独立MCP試験と4言語の例を実行し、出力PCMを照合した。 [RMSが最も高い区間の切り出し](../sdk/portable-dsp/README.md#extract-the-window-with-the-highest-channel-rms)

CLI・ローカルJSON・stdio MCPは、各区間でPCM16の上下限に達するサンプル数も取得できる。Windowsで端点に隣接する値を除外し、短い区間・空範囲・モノラルの結果を照合した。 [区間ごとのPCM16端点](../sdk/portable-dsp/README.md#count-pcm16-endpoint-samples-across-successive-windows)

スタンドアロンの比較JSON・ローカルJSON・stdio MCPは、対応区間ごとに加工前後のチャンネル別端点件数と符号付き差分を返す。Windowsで途中開始、1フレームの最終区間、空範囲、上下限の直前の値の除外を照合した。 [区間ごとの件数を比較する](../sdk/portable-dsp/README.md#compare-pcm16-limit-counts-across-aligned-windows)

ゲイン処理前後の端点件数を区間ごとに比較するMCP例では、処理結果のファイル名を比較リクエストへ渡す。Windowsの独立MCP試験と4言語の掲載例で、処理時のクリップ2件と出力で上下限に達した3サンプルを照合した。 [ゲイン処理前後の区間別端点](../sdk/portable-dsp/README.md#compare-pcm16-endpoints-by-window-after-applying-gain)

CLI・ローカルJSON・stdio MCPで区間内のチャンネル別ピーク位置を取得できる。Windowsで正負同値の先着、途中開始、無音、空範囲、PCM16フルスケールの測定を照合した。 [区間ごとのチャンネル別ピーク位置](../sdk/portable-dsp/README.md#find-each-channels-peak-frame-within-a-window)

スタンドアロンの比較JSON・ローカルJSON・stdio MCPで、対応区間ごとに加工前後のピーク位置と符号付き差分を取得できる。Windowsで途中開始、同値の先着、片側が無音の場合のnull、短い最終区間を確認した。 [加工前後のピーク位置の比較](../sdk/portable-dsp/README.md#compare-peak-frame-positions-across-aligned-windows)

MCPの切り出し例では、比較で得た加工前後の左ピークそれぞれを中心に、左右両チャンネルの3フレームを取得する。Windowsの独立MCP試験と4言語の掲載例で出力PCMを照合した。 [加工前後のピークを中心に切り出す](../sdk/portable-dsp/README.md#extract-excerpts-centered-on-both-peaks)

MCP例では、片チャンネルのピーク前後をステレオで切り出し、そのチャンネルだけをモノラルに書き出す。Windowsで出力PCMと原本の保持を確認した。 [片チャンネルのピーク前後の書き出し](../sdk/portable-dsp/README.md#export-the-audio-around-one-channels-peak)

区間ピークを使ってSideが最も強い区間を選び、位置検査から切り出しまでつなぐMCP例もある。Windowsで短い最終区間と出力PCMを照合し、4言語の掲載例を実行した。 [最も強いSideピークの切り出し](../sdk/portable-dsp/README.md#open-an-excerpt-around-the-strongest-side-peak)

同じ検査で、各ピークが最初に現れるファイル先頭基準のフレーム番号も取得できる。Windowsで選択範囲と絶対位置、同値の扱い、無音の `null` を検証した。 [ピークの位置](../sdk/portable-dsp/README.md#find-the-first-frame-of-each-mid-and-side-peak)

MCPの例では、検査で得た位置の前後をファイル範囲内に収めて切り出す。Windowsで先頭・末尾にあるピークを用いた独立MCP試験と4言語の掲載例を実行した。 [ピークの前後を切り出す](../sdk/portable-dsp/README.md#extract-audio-around-a-mid-or-side-peak)

MCPの連携例では、半刻みのMid RMSとモノラル書き出し後のRMSを比較できる。WindowsでPCMの丸めとRMSを照合し、4言語の例を実行した。 [書き出し前後の比較](../sdk/portable-dsp/README.md#compare-mid-with-the-written-mono-wav)

MCPで指定チャンネルを反転し、同じ区間の加工前後の類似度とモノラル出力を比較できる。Windowsの独立MCP試験と4言語の掲載例で、先頭区間の差分2、末尾の無音、両モノラル出力のPCMを照合した。 [極性補正の例](../sdk/portable-dsp/README.md#verify-a-polarity-correction-before-mixing-to-mono)

ゲイン処理をWAV検査で挟むMCP例は、出力でPCM16端点にある3サンプルと、ゲイン処理で実際にクリップした2サンプルを照合する。Windowsで4言語の掲載例を実行した。 [ゲイン処理前後の検査](../sdk/portable-dsp/README.md#inspect-before-and-after-applying-gain)

解析範囲は開始フレームとフレーム数で指定できる。Windowsで処理ブロック境界をまたぐ選択範囲の参照値、終端の空範囲、範囲外指定の拒否を確認した。

同じ解析で区間ごとのチャンネル別ピークを追加取得できる。WindowsのCLIと独立MCPクライアントで末尾の端数、区間とチャンネルの順序、上限を検証した。 [波形プレビュー用データ](../sdk/portable-dsp/README.md#get-peaks-for-a-waveform-preview)

独立Pythonサンプルはその区間ピークをSVGに描く。Windowsでフレーム数に比例する棒の幅、チャンネル別の高さ、掲載図の再生成を確認した。 [描画サンプル](../sdk/portable-dsp/README.md#draw-the-waveform-preview)

同じサンプルで2つの解析結果を共通のフレーム軸と振幅スケールに描ける。Windowsで0.5倍のゲインを適用したPCMと図の高さを照合し、条件が異なる比較入力の拒否を確認した。 [加工前後の比較](../sdk/portable-dsp/README.md#compare-original-and-processed-waveforms)

2つの解析JSONの比較を、区間ごとの加工前・加工後の線形ピークと符号付き差分のJSONとして書き出せる。Windowsで独立したPCMの参照値、入力を逆にした場合、無音区間を照合した。 [ピーク差のJSON](../sdk/portable-dsp/README.md#export-the-peak-differences-as-json)

ローカルJSONとMCPは同じ形式を2つのWAVから直接取得できる。Windowsで読み取り専用の動作、符号付きの差分、MCP出力スキーマと不一致の拒否を検証した。

比較でRMSを指定すると、選択範囲全体のチャンネル別RMSの加工前・加工後・差分を返す。Windowsで独立PCMとの照合、空範囲、MCP出力スキーマを確認した。 [RMS比較](../sdk/portable-dsp/README.md#include-the-change-in-rms-for-the-selected-range)

比較では、各区間の加工前・加工後・差分のRMSも取得できる。Windowsでスタンドアロンの比較JSON、ローカルJSON・MCP、および最後が短い区間の結果を照合した。 [区間別RMS比較](../sdk/portable-dsp/README.md#compare-the-change-in-rms-across-successive-windows)

加工前後の区間比較では、チャンネル別DCオフセットと符号付き差分も取得できる。Windowsで端点間の差分、短い区間、RMSとの併用を照合した。 [区間別DCオフセット比較](../sdk/portable-dsp/README.md#compare-dc-offset-across-aligned-windows)

WAV全体のDC除去を区間別比較につなぐMCP例では、全体平均がゼロになっても局所的な偏りが残る場合を確認できる。Windowsで独立MCP試験と4言語の掲載例が通過した。 [全体のDCを除去した後の比較](../sdk/portable-dsp/README.md#check-local-bias-after-removing-the-whole-file-offset)

MCPのゲイン処理と区間別RMS比較をつなぐ例では、途中からの2・2・1フレームの区間を比較する。Windowsで4言語の掲載例と、出力PCMおよびファイル保持を照合する独立試験が通過した。 [ゲイン処理後の指定範囲の比較](../sdk/portable-dsp/README.md#compare-a-selected-range-after-applying-gain)

独立CLIは指定範囲のPCM16を新規WAVに切り出せる。Windowsで独立した参照WAVとのバイト一致、空範囲、上書きの拒否を確認した。 [PCM16の切り出し](../sdk/portable-dsp/README.md#extract-a-pcm-frame-range-to-a-new-wav)

ローカルJSONとMCPからも指定フォルダー内で切り出せる。Windowsで出力PCM、MCP出力スキーマ、範囲外と上書きの拒否を確認した。

独立CLIはモノラル・ステレオのPCM16 WAVを指定ピークに正規化し、入力・出力の実測ピークとクリップ数を返す。WindowsとUbuntuで参照PCMとの一致、無音、PCM16の正負の上限を確認した。ローカルJSONとMCPでも、設定した音声フォルダー内で正規化して新しいWAVを生成できる。Windowsで両方の入力と結果、出力PCMと上書き拒否を照合した。 [ピーク正規化](../sdk/portable-dsp/README.md#normalize-a-wav-to-a-target-peak)

独立MCPクライアントで、正規化時に返ったファイル名を使って元のWAVと出力を比較し、区間ごとのピークとファイル全体のRMSを照合した。 [前後比較の実行例](../sdk/portable-dsp/README.md#compare-levels-after-normalization)

独立CLIでモノラル・ステレオのPCM16 WAVの先頭・末尾に線形フェードを適用できる。WindowsとUbuntuで4,096フレームの処理境界をまたぐ出力PCM、端点とファイル保持を照合した。ローカルJSONとMCPでも、設定した音声フォルダー内でフェードを適用して新しいWAVを生成できる。Windowsで両アダプターの出力PCMと上書き拒否を確認した。 [WAVフェード](../sdk/portable-dsp/README.md#fade-the-beginning-and-end-of-a-wav)

独立MCPクライアントから、切り出しで取得したファイル名をフェードに渡す組み合わせを確認した。期待PCMと一致し、元のWAVと切り出し結果も保持される。 [切り出しとフェードの実行例](../sdk/portable-dsp/README.md#extract-a-clip-and-fade-its-edges)

独立CLIでステレオPCM16 WAVを左右の平均によるモノラルPCM16 WAVへ変換できる。WindowsとUbuntuでサンプルの打ち消し、丸め、処理境界を含む出力PCMと、サンプルレート・フレーム数を照合した。ローカルJSONとMCPでも変換でき、Windowsでチャンネル数、出力PCMと上書き拒否を確認した。 [ステレオからモノラルへの変換](../sdk/portable-dsp/README.md#convert-a-stereo-wav-to-mono)

独立MCPクライアントから変換結果を解析に渡し、モノラルの区間ピークとファイル全体のRMSを照合した。 [変換後の測定例](../sdk/portable-dsp/README.md#measure-the-mono-wav-after-conversion)

独立CLIのWAV解析で、各チャンネルのDCオフセットを任意で測定できる。WindowsとUbuntuで全体と指定範囲の正負の値、空範囲、PCM16の上限を照合した。ローカルJSONとMCPでは `includeDcOffset` で測定値を要求でき、Windows・Ubuntuでスキーマと通常の解析・ピーク比較を検証した。 [DCオフセット測定](../sdk/portable-dsp/README.md#measure-dc-offset-in-a-wav)

独立CLIでPCM16 WAVのDCオフセットを補正し、別のWAVを作成できる。WindowsとUbuntuでモノラルとステレオの参照PCM、補正前後の実測オフセット、クリップ数と入力保持を照合した。ローカルJSONとMCPでも補正でき、WindowsとUbuntuで出力PCM、再測定と上書き拒否を確認した。 [DCオフセット補正](../sdk/portable-dsp/README.md#center-a-wav-around-zero)

独立CLIで明示したピークしきい値以下の先頭・末尾を切り詰め、残した範囲のPCMと開始フレーム番号を取得できる。WindowsとUbuntuで処理境界、しきい値と等しいフレーム、0フレーム出力、上書き拒否を照合した。ローカルJSONとMCPでも実行でき、両OSでフレーム情報と0フレームWAVの解析を検証した。 [WAVのトリム](../sdk/portable-dsp/README.md#trim-quiet-audio-from-the-ends-of-a-wav)

トリムで取得したファイル名をフェードに渡し、元の開始フレーム番号と出力フレーム数をクライアント側で記録できる。WindowsとUbuntuの独立MCPクライアントで最終PCMとフェード範囲の拒否を照合した。 [トリムとフェードの実行例](../sdk/portable-dsp/README.md#fade-a-trimmed-clip-and-keep-its-source-position)

独立CLIはステレオPCM16 WAVの左または右を選んでモノラルWAVを生成できる。WindowsとUbuntuで参照PCM、空入力、上書き拒否を照合した。ローカルJSONとMCPでも利用でき、両OSで左右の出力を確認した。 [片側チャンネルの書き出し](../sdk/portable-dsp/README.md#export-one-channel-of-a-stereo-wav)

独立CLIはサンプルレートと長さのそろったモノラルPCM16 WAVをステレオに組み立てられる。WindowsとUbuntuで左右の順序、参照PCM、不一致と上書きの拒否を照合した。ローカルJSONとMCPでも利用でき、両OSで左右の取り出しと再結合のPCM一致を確認した。 [ステレオの組み立て](../sdk/portable-dsp/README.md#join-two-mono-wav-files-as-stereo)

独立MCPクライアントで、取り出した左右のファイルを名前とチャンネル情報で対応付け、再結合で元のPCMに戻ることと、入力を交換すると左右が入れ替わることを確認した。 [左右の分離と再結合](../sdk/portable-dsp/README.md#split-and-rejoin-a-stereo-wav-with-mcp)

独立CLIはサンプルレートとチャンネル数が同じPCM16 WAVを再生順につなげられる。WindowsとUbuntuでPCM、つなぎ目、空入力、不一致の拒否を照合した。ローカルJSONとMCPでも利用でき、両OSで切り出し結果からの連結、入力順と空入力を照合した。 [WAVの連結](../sdk/portable-dsp/README.md#append-one-wav-after-another)

独立CLIはPCM16 WAVのフレーム順を反転できる。WindowsとUbuntuで処理境界、チャンネル順と空入力を照合した。ローカルJSONとMCPでも利用でき、両OSでモノラル、ステレオ、空入力の2回反転とファイル保持を確認した。 [WAVの逆再生](../sdk/portable-dsp/README.md#reverse-a-wav-in-time)

独立CLIはPCM16 WAVの先頭と末尾に指定フレーム数の無音を追加できる。WindowsとUbuntuでPCM、元のフレームの開始位置、空入力と上限の拒否を照合した。ローカルJSONとMCPでも利用でき、両OSで追加結果のフレーム情報から元のPCMを取り出せることを確認した。 [WAVへの無音追加](../sdk/portable-dsp/README.md#add-silence-to-the-ends-of-a-wav)

無音追加で返った開始位置と長さを使って、元の音声に含まれていた無音も保持して切り出せる。WindowsとUbuntuの独立MCP試験で切り出しのフレーム情報と元のPCMの一致を確認した。 [MCPの実行例](../sdk/portable-dsp/README.md#recover-the-original-frames-after-adding-silence)

独立CLIはPCM16 WAVの全チャンネル、またはステレオの片側の極性を反転できる。Windowsで左右別の出力PCM、処理境界、飽和数を照合した。 [WAVの極性反転](../sdk/portable-dsp/README.md#invert-the-polarity-of-a-wav)

ローカルJSONとstdio MCPでも同じ極性反転を呼び出せる。Windowsの独立MCP試験で入出力スキーマ、生成PCM、飽和数、入力WAVの保持を確認した。 [WAVの極性反転](../sdk/portable-dsp/README.md#invert-the-polarity-of-a-wav)

MCPで片側の極性反転をモノラル化につなぎ、Windowsで同じ波形の打ち消しとPCM16上限での残差を照合した。 [打ち消しの例](../sdk/portable-dsp/README.md#check-cancellation-after-a-polarity-inversion)

MCPではWAVの解析とゲインの成功結果に出力スキーマが付く。Windowsの独立クライアントで処理結果との一致を確認した。

CLAPの任意サンプルはインストール済みPortable DSPと公式CLAP 1.2.7ヘッダーを使い、ステレオFloat32のゲインをフレーム単位で変更する。Windowsでテストホストが `.clap` をロードし、別出力とインプレースの結果、CLAP状態拡張で保存したゲインの別インスタンスへの復元を確認した。実DAWでの検証、VST3とAUへの接続は後続工程。 [CLAPサンプル](../sdk/portable-dsp/README.md#build-the-optional-clap-gain-effect) · [状態の保存](../sdk/portable-dsp/README.md#save-and-restore-the-clap-gain)

独立した `clap-validator` 0.4.1ではWindowsで32件が通過し、12件が対象外だった。状態のバイト一致と短い入出力、オートメーション、入出力バッファーを確認した。 [独立検証のコマンド](../sdk/portable-dsp/README.md#run-independent-clap-validation)

Windowsのテストホストでは、処理中のブロックと並行してゲインを復元しても、そのブロックのオートメーションが次のブロックの復元値を上書きしないことを確認した。実DAWでのプロジェクト再読込は検証待ち。 [状態復元の検証](../sdk/portable-dsp/README.md#save-and-restore-the-clap-gain)

`GainSmoother` と `Delay` の `process_planar` は、入力配列を保持して別の出力へ書き込める。完全に一致する同一チャンネルの入出力はインプレースとして扱い、部分重複や別チャンネル間の重複は処理前に拒否する。Windowsでインプレースと別出力のサンプル一致を確認した。 [入出力バッファー](../sdk/portable-dsp/README.md#write-to-separate-output-buffers)

`GainSmoother::process_planar` と `Delay::process_planar` はチャンネル別のFloat32配列を直接処理する。Windowsでブロックを分割した入力、途中でのバッファー形式の切り替え、nullチャンネルや形式違反を拒否した後の状態をインターリーブ処理と照合した。 [チャンネル別バッファー](../sdk/portable-dsp/README.md#process-separate-channel-buffers)

`portable_dsp::GainTimeline` はホストの絶対フレームの予定を、各ブロック用の `GainRampEvent` に割り当てる。呼び出し側が出力配列の容量を指定し、不足時は変更なしで必要件数を受け取る。`restore_before` は音声を再処理せず、指定フレーム直前の `GainSmoother` の状態を復元する。Windowsでシーク後と連続再生の一致を確認した。ディレイなどの履歴の復元とプラグイン形式への接続は後続工程。 [予定とブロックの対応](../sdk/portable-dsp/README.md#map-scheduled-gain-to-audio-blocks) · [シーク後のゲイン](../sdk/portable-dsp/README.md#restore-gain-after-a-seek)

`portable_dsp::process_gain_events` はブロック内フレームで固定ゲインを切り替え、最後の値を次のブロックへ引き継ぐ。`portable_dsp::GainSmoother` は同じオフセットの規則で、指定フレーム数の線形振幅ランプをブロックをまたいで処理する。独立したC++アプリから利用できる。ホスト形式ごとのイベント転送は後続工程。 [フレーム単位の変更](../sdk/portable-dsp/README.md#change-gain-at-a-frame-within-a-block) · [ゲインのランプ](../sdk/portable-dsp/README.md#ramp-gain-across-block-boundaries)

`sdk/portable-dsp` は、OSTFを読まずに固定線形ゲインと固定長ディレイをFloat32バッファーへインプレースで適用するC++17ソースプレビュー。公開入口は `portable_dsp::process_gain` と `portable_dsp::Delay`。Windowsでこのディレクトリだけをコピーしてビルド・インストールし、別のCMakeプロジェクトから `PortableDSP::portable_dsp` をリンクした。ステレオのブロック分割で出力と遅延の末尾が一致し、リセットで無音に戻ることを確認した。グラフ実行、楽器、ホスト形式へのアダプターは後続工程。 [単体ビルドとAPI](../sdk/portable-dsp/README.md)

## Portable DSPの音声出力

両SDKで固定・候補の直列ゲイン・遅延グラフを初期状態から実行できる。既知のステレオ信号によるサンプル単位の比較、2フレームのテールと補正量、非有限入力・乗算オーバーフローで中断した際の出力範囲を検査する。固定例04の楽器・複合エフェクト、Production全体の発音・ミックス、パラメーターストリームの実現は残作業。[SDKの実行条件](../sdk/API_REFERENCE.md#render-a-serial-portable-dsp-graph)

## 再現性の観測記録

固定Reproducibility 1.0.0での観測作成は、ローカル素材の保存バイトとJSON値の比較に対応する。条件付きの主張、プロセス再実行、候補版Package Evidenceへの観測再発行は別の経路として追跡する。[観測作成API](../sdk/API_REFERENCE.md#record-a-packaged-equality-observation)

## Expressionの数値処理

固定版と候補版のCoreノートに対して、両SDKは1件の解釈マッピングから実行レポートを作れる。必須レーンの不一致、最高優先順位の競合、重み付き平均、偶数丸めとホストの制約判定を扱う。複数のマッピング、演奏上のVisit、Productionや歌唱への宛先、編集の採用は引き続き個別に追跡する。[対応するAPI](../sdk/API_REFERENCE.md#interpret-a-source-tick-note-velocity)

個々のレーンを読む場合も、固定版と6.0候補のSource Tickを両SDKで扱える。固定例03の線形補間、段階補間、範囲終端、点数上限、誤った基本語彙・点列を共通入力で検査する。[APIと制限](../sdk/API_REFERENCE.md#sample-an-expression-source-lane)

## 固定版交換形式と6.0候補の境界

固定版SDK Contractの17操作は `sdk/SCOPE.json` と `STATUS.json` で追跡する。部分実装には実際に呼び出せる処理がある。たとえば、分散編集の受信側では原本照合、準備、照会、確定、破棄を利用でき、ホストが認可と永続化を担当する。送信側で完全な編集提案を作る処理は、受信側の検査と独立して追跡する。各操作の対応範囲は [SDK Contract対応表](../sdk/API_REFERENCE.md#sdk-contract-coverage) を参照。

候補版の秒数上限比較は、楽譜のSource Tick、有限VisitのPerformance Tick、同梱PCM素材のSource Frameを扱う。Source FrameではProductionの素材IDとパッケージ束縛を解決し、WAVEのフレーム数・チャンネル数・レートとの一致を確認する。対応する符号化は8/16/24/32ビット整数PCMのモノラル・ステレオ。[素材の例](../sdk/DEVELOPER_GUIDE.ja.md#音声素材の末尾から03秒を選ぶ)

生成入力の検査は候補OSTFPのアクティブなPackage Evidence 0.1.0を対象とする。両SDKは、コンテキストのID・原本バイト・完全ZIPの識別子を返し、依存する資源が未解決のときや記録済みZIPと同一でないときには診断を返す。[使用例](../sdk/DEVELOPER_GUIDE.ja.md#生成入力を選び同じファイルで再開する)

候補Expression／DSPは解釈レポートの根拠と代替音源の関係・根拠について固定版の構造を継承する。固定5.4の保存済み代替音源を開くと、両SDKは作者の申告とProductionの選択を個別に返す。実装レポートの再発行と音響比較には各対象に対する実行証拠が必要になる。[継承規則](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md#54の各系列を60候補と併用する場合)

TypeScriptとPythonは固定・第1草案・候補のOSTFPから、一意に宣言されたScoreまたは同梱文書のバイト列をSHA-256で照合して取得できる。候補ExpressionとPortable DSPで未知の名前空間付き拡張がある場合は、この操作で元文書を取得し、Scoreの変更は別途依存関係の確認を要する。[文書取得API](../sdk/API_REFERENCE.md#read-a-declared-ostfp-document)

配布レポート形式版2では、npmとwheelから取得した宣言を個別のJSONとして保存する。この宣言と対応する監査の見つけ方は[開発版配布物の検証手順](RELEASE_POLICY.ja.md)を参照。

TypeScript・Pythonは実行中のSDK自身のImplementation Profile 1.0.0を返す。初期の宣言は単体Lite 1.0.0とCore 5.4.0の双方向変換を扱い、対応範囲と機能IDを取得できる。[APIと対象範囲](../sdk/API_REFERENCE.md#describe-this-implementation)

候補カタログv3では、ホストが同梱の台帳とロックから各固定版の検証に必要な原典を特定できる。Windowsの適合試験はステージングした5.4.0 ZIPから必要なスキーマを直接読み込む。[配布物の構成](../spec/6.0/DRAFT_SCHEMA_BUNDLE.md)

固定版スキーマの適用先を7種類の文書について登録した。候補スキーマの検査ツールは、固定Lite変換APIの実行報告をそのうちの変換報告書の定義で検証する。また、固定版の生成依頼、交換メッセージ、インベントリ、実装プロファイル、Plugin Contextについて構造と版を検査する。SDKが実行できる操作は各APIの対応範囲に従う。[識別子と規範の対応](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md#独立して交換する固定版文書の識別)

## 候補MIDI Take Groupの検査

固定版からの移行時にも両SDKが同じ診断を使用する。無音Compを選択したScoreは候補→固定→草案→候補で元のバイトに戻り、参照切れは単体・OSTFPの移行計画に位置付きで残る。Windowsのソース試験でこの往復と書き込みの拒否を確認した。

TypeScript・Pythonの候補Core検査は固定版のTake Group・Clip Choiceの検査を共用する。Validatorは単体ScoreとManifestのScoreメンバーに同じ規則を適用する。保存された候補クリップと選択中の無音Compを使い、未解決のComp参照、検査量の上限、入力版の扱いを両SDKで検証した。[APIリファレンス](../sdk/API_REFERENCE.md#candidate-midi-take-group-validation) · [診断例](../examples/sdk/validator-diagnostics.ja.md#midiテイクの選択を確認する)

## 候補OSTFPのC++同梱文書照合

C++の明示検証APIで、候補OSTFPのProduction Session、Musical Expression、Portable DSPの版とScore参照を照合し、宣言のあるProduction依存も検査する。WindowsでTypeScript生成の正常例を受理し、Manifestのハッシュを更新してもExpressionの参照改訂が古い例を拒否した。Portable DSPの版不一致とProduction依存不一致は共有候補の拒否ケースで検査する。CI 46263010073のUbuntu・macOSネイティブジョブでは、Pythonが束縛された係数の完全バイトを取得して長さ不一致を拒否し、C++はDeflate再格納版から同じ係数のSHA-256を取得した。明示束縛を欠く入力では、WindowsのTypeScript・Python・C++が文書参照を解決しないことを確認した。CI 46263123489のUbuntu・macOSネイティブジョブも通過し、Rustは素材の存在を確認したうえで束縛済み素材なしを返した。長さとメディア型が同じ別素材への誤束縛はWindowsのTypeScript・Python・C++で拒否を確認した。

## C++の和声読み取り検査

Ubuntu・macOSの候補OSTFP試験で、Chord IDの重複拒否（46243278644）、同じIDをChordとして指定したScale対象の受理とNoteとして指定した場合の拒否（46243354963）、和声Scaleで音程0が欠落した場合の拒否（46243414264）、曲全体のScaleの正常例・ID衝突・音程重複の判定（46243474208）を確認した。和声概要はChord・ScaleのIDとTick区間、記載された音程・綴り付き音名・明示参照を返す。両OSで対象の出力（46243741183）、主音・根音と音程（46243805162）、重複音とnull速度を含むChordボイシング（46243873243）、曲全体のScaleの出力（46243959419）を元の候補Scoreと照合した。複数対象の順序と速度配列省略は両OSで確認済み（46244373067）。同CIで実効Key由来のScaleは調変更時の切替、無調・未知モード・同時刻競合の未解決、後続の調変更による回復を確認した。7モードすべての音程出力を両OSで照合済み（46244442985）。Improvisation Directionの和声Scale参照、範囲内の重複拒否と範囲外の重複受理（46244669035）、曲全体・明示Scale参照（46244741717）を両OSで確認済み。実効Keyの全区間試験（46244803566）も両OSで通過し、終端ちょうどの無調への変更は受理し、区間内へ入る場合は拒否した。一般の和声Scaleの自動選択は未実装。

## C++のTrack Direction読み取り検査

候補OSTFPのUbuntu・macOSネイティブ試験で、phrasingの長さ範囲（46245115825）、vocalFreedomのVoice参照（46245173810）、代替歌詞Phraseの文書所属（46245224766）を確認した。phrasingの列挙値も両OSで確認済み（46245289218）。公開概要の点・区間、演奏ロール・音域とImprovisationパラメーターは両OSで出力照合済み（46245508808、46245577466）。小数オンセット密度を含むphrasingと、代替Phrase列を含むvocalFreedomの出力もUbuntu・macOSで照合済み（46245654255、46245732533）。vendor識別情報の試験は確認中。Directionからのフレーズ生成、歌詞の選択、レンダリングはこの読取の対象外。

## C++のMIDI読み取り検査

候補OSTFPをUbuntu・macOSで検査した。論理バスとモード・MPEゾーン範囲（46242525094）、イベント絶対Tick（46242582254）、Pitch Bend値（46242641234）、Note参照（46242707208）、明示Noteチャンネル（46242779192）が通過した。上側MPEゾーンでメンバーのNoteチャンネルを受理し、マスターを拒否した（46242855732、両OS）。物理ポート割り当てとMIDI再生はこの範囲に含まない。

## 候補Score・Production編集の検証範囲

対象版はCore 6.0.0候補、Manifest 2.0.0候補、同梱する場合はProduction 0.8.0候補。TypeScriptとPythonの開発版SDKについて、実行した操作を示す。

| 操作 | 単体OSTF | OSTFP | 実行した検査 |
|---|---|---|---|
| ベロシティ変更 | 直接Note、複数Clip、指定Compの出力Note | 同じ対象。事前検査でパッケージレビュー要否とZIP識別子を取得 | 選択時と保存時の値を照合し、範囲外Noteと競合を拒否。対応構成で素材、Production参照、ツール状態を保持 |
| スケール追加 | ホスト作成コードを読み、指定範囲に追加 | 同じ提案を保存。参照ホストで競合拒否とUndo | 匿名VST3から取得した提案を両配布SDKで確定・再読込。UndoでZIP原本を復元 |
| ノート分割 | 直接Noteを分割し、追加片を指すHarmony Scale参照を追加 | 対応するProduction、素材および有限Performance Planを保持 | 両配布SDKが互いの出力を再読込しScoreバイトが一致。3つのVisitのComp選択と無音指定を保持し、未解決のDirection差し替えを拒否 |
| Productionホスト拡張 | Productionはパッケージに同梱 | 読み取り、登録、既存データの置換、削除、レビュー済みデータの移行 | 元ZIPと移行先ZIPの識別子を照合し、Scoreを保持。Production参照を持つ依存文書のある構成では更新を拒否 |

製品固有の監査分岐を削除したコミット 0c7b444 では、Ubuntu・macOSの隔離npm・wheel配布監査と配布成果物の照合が通過した。Windowsの匿名VST3による過去のスケール提案試験は sdk-distribution-P8Oao1、有限Visitの追加試験は sdk-distribution-THIOzk に記録している。各操作の対応外の依存は [APIリファレンス](../sdk/API_REFERENCE.md) を参照。 [配布監査 46239525070](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46239525070)

**計画文書 · スタート 0.1.0 · 2026-11-26**

### 固定5.4から継承する系列と候補検査

| 適合性台帳の系列 | 候補の形式・検証範囲 |
|---|---|
| Core・OSTFP Manifest | 候補Core `6.0.0` とManifest `2.0.0`。候補Readerが実メンバーの版、SHA-256、明示素材束縛を照合する。 |
| Production・Audio Model・プラグイン文脈 | 制作 `0.8.0` と継承Audio Modelスキーマ。保存済み参照とローカル状態を検査する。プラグイン実行と音の再現は製品側の別の試験を要する。 |
| Musical Expression・Portable DSP | 候補 `1.1.0` の同梱文書でScore参照と素材束縛を検査する。音響処理や表現の実演は別の適合項目。 |
| 配布セッション | 候補の準備済みスナップショット `0.1.0` のScoreと計画への束縛を検査する。固定0.7のイベント系列とは異なる版結合を持つ。 |
| Generative Music・Reproducibility | 候補の埋込証拠 `0.1.0` と固定資料の履歴保持を検査する。固定プロフィールの全動作を候補の証拠読み取りで表明しない。 |
| Common・Musical Model・Notation・Interchange・Special Tracks | 固定5.4の依存スキーマを候補の公開予定配置に同梱する。読込時の関係検査は系列によって異なる。Interchange 1.0を含む候補単体ScoreはSourceのリソースIDと宣言SHA-256を照合する。両SDKのソース適合試験で参照成立・欠落・ダイジェスト不一致を確認した。候補ReaderはSpecial Tracksの歌詞・ボーカル・コーラス参照、Musical Modelのクロック端点、Notationの譜面上の参照を検査する。クロック端点とSpanアンカーは、両SDKの隔離配布Validatorで単体Score・OSTFPの受理・拒否を確認済み。明示指定と自動判定の診断JSONと終了コードを照合した。 |
| Generation Exchange・Efficient Exchange・Implementation Profile・Lite | 固定の規範・スキーマと系列ごとの実装証拠を適合性台帳で追跡する。候補Core/OSTFPのValidator合格から交換プロトコルやLite変換全体の適合は判定できない。 |

[19系列の適合性台帳](../../../../registry/conformance-inventory.json) · [候補スキーマと固定依存の対応](../spec/6.0/DRAFT_SCHEMA_BUNDLE.md)

固定Distributed Session 0.7の独立履歴検証は、信頼済みの準備済み文書と順序付きイベントを入力とする。両隔離配布SDKで同じ状態・Visit・改訂を導出し、完全バイトが同じ再送を一度だけ受理した。共通チェックポイントの保存バイトは両ソース試験で照合した。候補パッケージ内の準備済み文書と、固定0.7履歴の検証・保存は別のAPI契約で扱う。

ローカルSQLiteの配布試験では、TypeScriptが閉じたDBをPythonで開き直し、Pythonが確定したイベントをTypeScriptで再読込した。ホストが渡す参加者IDと時計アンカーをSDKの検証入力とする。参加者認証、時計同期、通信配送、および製品固有の障害復旧は個別に適合試験を要する。

Rust SDKの素材参照、Score概要、Prepared Session、Package Evidenceの実行済み読取範囲は、適合性台帳の `rustReaderEvidence` を参照。台帳検査は試験の所在を照合する。現在の対応状況は [SDK機能カタログ](../../../../sdk/features/README.ja.md) を参照。

この表では、OSTF 5.4 SDK 契約の実施作業に関する 17 つの概念入門点を図っています。それは実施プロファイルではありませんし、これらのAPIが実行しているという証拠ではありません。方法名は概念的であり、Python、TypeScript、およびその後の結合は、観測可能なセマンティックを維持しながら、言語コンベンションを使用することができます。

対象の [SDK 範囲](../../../../sdk/SCOPE.json) 記録は、Windows x64の実行タイム、Core と Manifest のバージョン、およびインストールされたパッケージ監査でカバーされている制限された操作を観察しました。範囲は、先住民のモジュール合意の要求を記載していません。☆ ☆ ☆ ☆ [開発状況](../../../../STATUS.json) 記録は、これらの監査のケースを超えて動作します。

<a id="1-seventeen-entry-points"></a>
## 1位17 入場点

2026-11-28 ローカル検証は、正式な TypeScript 5.9.3 構築と 45 内蔵出力テスト、36 Python 3.13.9 テストを実行しました。ローカルにインストールされたnpmと車輪構造は、成功したPCM検査ケースと6つの共有CLI診断ケースを含む、両方、ValidatorとConverterの煙テストを通過しました。これらの結果は、実施された行動をカバーし、記録されている。 `STATUS.json`.

両SDKはImplementation Profile 1.0を読み、単一のオファーを照合し、Reproducibility 1.0の主張と観測を解決します。素材のバイト、バイトまたはJSON値の一致、対応するフレーム区間の符号付き16ビット・3バイト詰め24ビットPCM WAVEの最大絶対誤差とRMS誤差を確認します。観測に記録された判定と測定値・測定領域は個別に照合します。依存先のバイトと参照関係、Processと環境の参照、環境の成果物、外部手法・プロトコルのバイトも選択的に検証できます。他のPCMデコーダーと実行時の交渉は開発対象です。

Baseline Special Tracks 1.0 参照検査は両方の SDK で作成され、プロジェクト Core と共に音声所有権チェックを共有し、ステージ OSTFP と単独の Core CLI 認証に導入されます。TypeScript は、文字/音声/コラムの参照、ノートと代替タイトルIDとの衝突、未解決のパフォーマンスノート、および OSTFP ラウンドツアーで正確なスコア保存をチェックします。C++ 候補者 スコア 概要はまた、選択されたコア 声明と Special Tracks ID の衝突を否定します。Ubuntu と macOS CI 46239525070 は、プロフィール ID を再利用した曲の代替タイトルで拒否を確認しました。フォローアップ CI 46239773895 はまた、曖昧なスコア フィールドの同じ ID がどの OS でも概要を変更しないことを確認しました。CI 46240003804 は、衝突する Clip Choice 候補者の ID が拒否されていることを確認し、別々の ID が両プラットフォームで同じ概要を読むことを可能にします。C++の先住民候補者CI 46240211757はまた、UbuntuおよびmacOSのクリップを通じて複数のノートIDを拒否することを確認しました。46240352954, 46240419559 と 46240480301 は、両プラットフォーム上のトラック、クリップ・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラックC++ CI 46240620609は、Special Tracks 読書パス内の両プラットフォームで Voice-Track ID の衝突を確認した。CI 46240737614 両プラットフォームで特別トラックを搭載した候補者の未解決の明確な音声パフォーマンスノート参照の拒否を確認しました。Ubuntu と macOS では、CI 46241157184 は、リリックの親と調和の参照とポジティブなプロフィールなしのスコアを確認し、CI 46241230316 と 46241314997 は、明確な音声所有権と音声ノートの拒否を確認しました。Ubuntu と macOS の先住民 CI 46241702278 は、フィッチゲートの端点と正常呼吸強度の両方を確認しました。Ubuntu と macOS CI 46241791277 は、文字ブロックが欠席したときに解決されていない音声パフォーマンスの声を拒否することを確認しました。Ubuntu と macOS CI 46241991617 は、最大の安全なクリップエンドティックで認証を受け入れ、1 つのティックを超えて拒否します。相続されたCore ID名称スペースの完全なカバーが開放されます。

ステージ 5.4 OSTFP Validator は現在、Interchange チェックの後、アクティブな Generation Context 比較をリクエストしています。それは、既存のパッケージ制限の下で正確な音楽文書と解決された依存を比較します。このカバーは、親/スナップショットの新鮮さに適用され、Generation Exchange の完全なコンフォーマンスが開きます。

| コンセプト入り点 | 計画段階 | 最初の制限実施 | 関連する行動を広告する前に必要な証拠/行動 |
|---|---|---|---|
| `openProject` | M1 | 部分:コア 5.4.0 メタデータとオリジナルのバイト; ZIP32 と ZIP64 をデータ説明器、Manifest 1.4.0 メンバー ハッシュ、および明確な地元のリソース リンクで結びつける。明らかに閉鎖された形状、認定された補足アイデンティティ、および Unicode 15 ZIP トラック衝突検査が許可されています。リソース宣言、明示的な拘束力の欠陥および再生性リソース依存グラフが著作されています。選択した表現とDSP参照サイトは、地元の強制状態を報告します。DSP参照はまた、直接グラフ検査のための合計長さとサンプルウィンドウメタデータの問題を報告しました。静的携帯デバイスの選択、タップポート、インスタントサイクル、著作出力先祖およびロープラインは、制限されたレポートでカバーされています。生産スロットの所有権、効果/有用性幅および必要なサイドチェーン入力は静的に検査されます。宣言された生産ルートグラフは、未解決のリンクや組み合わせサイクルを報告します。保存されたオーディオ地域の選択は、直接ソースの前提条件を報告し、候補者と非アクティブなコンピュータ出力を分離します。原住民および保留されたレンダー協会チェックは、独立した利用可能性と選択を保有します。Finite Audio Visits は、 Comp 選択、ソースおよび Visit-relative Tick スライス、境界マーク、理想に適合し、先住民のフレーム コードネート、先住民の宣言されたウィンドウの枯<unk>を発見しました。無料のライブオーディオリリースは、通話者が提供する選択入力と明示的に保存された落下をサポートします。生産自動化は、オリジナルソースのTicksで要求され、保存されたオーディオ地域とデバイスの選択と組み合わせて、ローカルプレビューの前提検査のために、制限された出力/送信/サイドチェーンゲート、マスターアクセス可能性、ソロ/ソロセーフソースの選択を含む。限られた最終的な訪問問い合わせは、コンパの選択、オリジナルの段階、およびマッピングされたチックの生産状態を、別々のコアトラックの有効性と組み合わせます。完全な負荷スケジュール、合併されたタイムリービュー状態、広範囲のセマンティックな読み込みが開放されます。 | オリジナルを保持し、サポートされていない家族の組み合わせや資源が欠けていることを診断し、冷凍状態の変異を防止し、暗示的な再生はありません。 |
| `describeCapabilities` | M1 | 両SDKは、独自のLite変換、ソース時計表現サンプル、スピードオファー、連続利益/遅延レダリング、パッケージされた平等観測のための制限されたオファーを発表しています。 | 選択したオファーのファミリー、バージョン、アクション、および制限を実際の入力に対して比較します。 |
| `selectOffer` | M1 → M4 | 1 つの宣言された試合と調査されたオファーのレポート、正確なモジュールとファミリーバージョン、固定Liteの方向、宣言された制限および依存性の利用可能性を選択します。 | ホストの実際のサポート範囲内で追加の機能辞書や生きた外部依存を解決します。 |
| `makeInventory` | M4・Efficient Exchange 1.0.0 | 固定5.4の全プロジェクトと音楽スナップショットから目録とBoundInventory原本を作成する。親から既知の履歴を除く投影も両SDKで提供する。 | 全メンバーと束縛を照合する。投影ではScore・Production・Expression・DSPに所属する素材を保持する。他の役割や履歴に依存し得る拡張は要レビュー。 |
| `readBlobRange` | M4・Efficient Exchange 1.0.0 | TypeScript/Pythonの受信要求とホストの許可済みバイト供給を結び、要求に対応する `blobChunk` を作成する。 | 完全素材の識別・区間・応答長・区間のハッシュを照合する。アクセス権とストレージはホストが管理する。 |
| `readFragment` | M4 | JSONの選択肢をスイッチインベンチャーから説明します。 | 正確に選択された価値観と誠実な無視/依存性のカバー; フラグメントは決して完全なプロジェクトとして隠されません。 |
| `makeProposal` | M4・Efficient Exchange 1.0.0 | 二つの閉じた音楽スナップショットから受信側で再検査できる提案原本を作成する。文書と素材の変更、許可・保護ポインタを照合する。 | 目録は別途受け渡し、必要な素材は完全なバイトで転送する。送信側の差分レシピ作成は未実装。 |
| `stageProposal` | M4 | ホスト権限の下で地元に制限されたステージ。 | 完全に提案された状態を再構築し、待つ/準備/拒否を区別し、取引のアイデンティティを維持し、アクティブな音楽を変わらないままにします。 |
| `queryTransaction` | M4 | 地元の取引/収益店を保有。 | 単音状態、正確な提案のアイデンティティ、明確な終了/未知の結果、質問は決して新しい編集を生み出さない。 |
| `commitProposal` | M4 | 完全に地元のプロジェクトの原子力構成。 | 現在の基盤、範囲および結合を解消し、持続可能な結果をもって一度適用し、古い基盤および複製/衝突するアイデンパシーは明確である。 |
| `discardProposal` | M4 | キャンセル/未定のステージをリリース。 | 適用された状態を無効にしたり、共有されたライブ資産を削除したりし、プロトコルに従って競争や未知の結果を排除したりしない。 |
| `expandLite` | M3 | 正確なLite 1.0 は Core 5.4 マッピングを採用しました。 | 指定ID、デフォルト、チック変換、順序オーダー、セクション/コードおよび欠陥; 発明されたノートの音声または音声タイミングはありません。将来の6.0ターゲットには、独自の定義されたマッピングが必要です。 |
| `collapseToLite` | M3 | 厳格な表現可能なサブセットと明確なプロジェクション/損失モード。 | 方向と損失報告書は、サポートされていない音楽/プロジェクトデータをカバーし、オリジナルの付属を保持することは、プロジェクションを無損にすることはありません。 |
| `interpretExpression` | M4 後 M2 | 1 明確に特定された辞書/マッピングとその数値提案。 | ユニット、スコープ、パフォーマンス訪問、平等優先事項の紛争は、定められたように解決され、隠されたカノニック・ミュージック・リエストや普遍的な感情スケールはありません。 |
| `renderPortableDsp` | M6または別々に選択された後のミリストーン | 初期/ドメインサポートと明確な数値/時間契約でスタートします。 | 現在のサポートされた処理、入力/状態、遅延/タイヤおよび選択されたレンダー; グラフを読むか、保存されたWAVを返すことは、レンダー実施ではありません。 |
| `submitGeneration` | M4 | 正確にサポートされたプロトコル/オファーを1つ提供するための雇用/候補交換クライアント。 | 凍結申請/能力/プロジェクトのアイデンティティ、州およびキャンセル規則、候補者の閉鎖およびホスト採用からの明確な分離。クライアントは地元のAIエンジンではありません。 |
| `recordObservation` | M2 レコード処理; M4/M6 実際の実行統合 | 記録を保存/読み、実際の観察されたデータを受け取る著作権の道を提供します。 | 起源、芸術品、環境、実際の結果は明確である。予想されるフィクション `not-run`呼び出し者は、それらを測定された観察として静かにリラベルすることはできません。 |

オリジナルのSDK契約は、これらのすべての入力ポイントを一つの図書館またはすべてを同時に要求するものではありません。貯蓄/輸出などの追加の異常なアシスタントは、文書化された行動で導入することができる; 彼らは本土契約を変更したり、サポートされていない取引を意味しない。

<a id="2-moduleaction-matrix"></a>
## 2位モジュール/アクションマトリックス

以下は開発優先地図であり、サポートされた能力レポートではありません。原住民の行動は独立している: `read`, `preserve`, `write`, `edit`, `render`, `generate`, `convert`, `exchange`.

| モジュール | 第一役に立つ開発目標 | 独立した仕事を続けること。 |
|---|---|---|
| `basic` | M1は制限インスペクションとオリジナルのビット輸出を開始し、M2は曲参照の認証を開始しました。 | 完全モジュール解釈、正確にサポートされたバージョン、より大きな入力制限。 |
| `midi` | M2 明確なノート/イベント/タイムの解釈およびスコットされた編集 | MIDI 輸入/輸出方向、パフォーマンス実現および音響エンジン選択。 |
| `notation` | 変更していないデータと参照を早い段階で保持し、編集に必要な箇所を解釈する。[MusicXML参照ホスト](../examples/sdk/musicxml-playback/README.md#tempo-import-ostfp-save)は、単体Coreと静的ルーティングのOSTFPで、保存競合、Undo・Redoでの完全な復元、SQLiteの確定結果が一致することを確認する。[複数リージョンの保存例](../examples/sdk/musicxml-playback/README.md#multiple-recordings-save)は、Manifestだけの保存、WAVの差し替え、リージョンの移動の後に再確認できることを検証する。[オフラインDAWキャプチャー検査](../examples/sdk/musicxml-playback/README.md#daw-tempo-capture)は、12 kHzまたは48 kHzでOSTFPの5状態と10個のプリフェーダーWAVを使い、PCMサンプルとRIFF構造を確認する。[診断用試験データと4言語のガイド](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md#diagnostic-fixture)に沿ってUbuntuのdevelop検証を12 kHzと48 kHzで実行し、それぞれのレポートを出力する。ローカルアダプターの実行には `--require-evidence` で保存トレースと2件のタイミング承認を必須にできる。 | 独立DAWでのキャプチャーと音声出力、その他の時間依存のProduction状態、自動MusicXML変換、楽譜表示とレイアウトの実装。 |

[変換ワーカーv1](../examples/sdk/conversion-host/README.md#wire) ·Windows x64スタンドアロンC ++20クライアント、DAWproject 1.0は、両方の方法とSVP 100、VSQX 4、USTX 0.6エクスポートをノートします。 ホストと macOS の arm64 は、統一しました。

[DAWproject Python CLI プレビュー](../examples/sdk/dawproject-cli.md#en) ・Python CLI、1～8トラックの開発 24 個のノートと場所をリオープンし、XML スキーマの両方を確認し、ステープルの承認を拒否します。 Windows x64のローカル ホイールだけ。 DAWの検証はありません。

[ボーカル交換プレビュー](../examples/sdk/vocal-cli.md#guide) · Python CLI プレビュー、LibreSVIP 2.9.3。 タイミング、ピッチ、歌詞を3つのトラックと24のノートで再チェックし、4つのフォーマット間の直接交換を含みます。 Python CLI プレビュー、Shift_JIS カナ。 VSQ 3トラック/24のノート、UST 1トラック/8のノート。 ソロボイスで6つのフォーマット間の30方向すべてをチェックしました。 信頼される入力だけ。 チューニングや編集者の再生検証は行いません。

[安定したMusicXMLの輸入](../examples/sdk/musicxml-playback/stable-import.md) 開口部をコアにカバーし、フィンライトをコアまたはサポートされたOSTFPに1つマッピングしました。 Windows x64 は 13 SDK 1.1.27 の結果を再生しました。 開発は10の再生のテンポの境界およびmalformed入力例を加えます。 MXLとフルノテーションの往復は契約の外に残ります。

[MusicXML インターチェンジ](../examples/sdk/musicxml-playback/roundtrip.md) 圧縮されていないXMLおよび単スコアMXLのための安定した開発のプロフィールがあります。 ザ・オブ・ザ・ザ・ [Python CLIエクスポート契約を安定的に開発](../examples/sdk/musicxml-playback/export.md) 筆記前の候補をチェックします。 セブン インストールされた CLI の出力は、 バイトの [基本行バイト] にマッチします。 作家と実験的なスタンドアロンリーダーカバー1–8は、パート1人またはパート2人のピアノストーブと一直線に並べ替えられた部分をカバーします。 再エクスポートは、コアを書く前に正規化されたXMLを比較します。 Windowsのx64テストはノートのゲート、十字スタッフのコードおよびタイ、積み込み、メートルの変更、小道具およびテンポを覆います。 フルートとピアノの例は、毎四半期に12と4の分を組み合わせます。 8 部テストは、小冊子、タイ、メートルの変更をカバーします。 [合唱入力](../../../../examples/sdk/musicxml-playback/choir-input.musicxml) 2つの詩、5つのテキストコンポーネント、3つのボーカルボイス、Unicode、および3/4のビート2のハーフノートを練習します。 文字を刻印した四半期にエクスポートします。 ザ・オブ・ザ・ザ・ [二重点例](../../../../examples/sdk/musicxml-playback/dotted-input.musicxml) 1680 tick ゲートを 1 台と 1 台を 8 階に1 台に固定します。 テストは5つの点の点数をカバーし、矛盾するか、または様式を付けられた点を拒否します。 ザ・オブ・ザ・ザ・ [triad](../../../../examples/sdk/musicxml-playback/chord-input.musicxml) 3つのセグメントにミドルピッチのリリックを保持します。 2と8つの同時ダブルドットノートも往復します。 Nine のピッチまたは非等しいリリースは拒否されます。 ザ・オブ・ザ・ザ・ [残りの例](../../../../examples/sdk/musicxml-playback/rests-input.musicxml) 8つの休符、付点休符と2つの二分休符をサイレントバーに分け続けます。 第二の音声は独立してチェックされます。 [外部変換リクエスト](../examples/sdk/external-conversion.md#plan) デバイスから LLM ツールは計画されているだけ. 歌詞の拡張子、phonemes、レイアウト、一般的な繰り返し、 multi-resource MXL ホストの再生は開いたままです。

TypeScript、JavaScript、PythonのConversion APIは、非圧縮のMusicXML 4.0の冒頭テンポを既存の単体Core 6.0.0に取り込むためのプレビューと候補生成に対応します。配布検査では変換レポート、候補の正確なバイト列、省略箇所を照合します。 [冒頭テンポのAPI](../sdk/API_REFERENCE.md#import-an-opening-tempo-from-musicxml)

インストール済みの両SDKで、同じsound要素にある再生の強弱を厳密変換で拒否し、ペダルの省略を許可した場合はテンポの部分変換候補を返すことを照合します。 [変換手順](../examples/sdk/musicxml-playback/README.md#inspect-the-initial-tempo-before-importing)

TypeScript、JavaScript、Pythonでは、明示的な小節対応を使って単体Coreまたは範囲を限定したOSTFPにMusicXMLの有限反復を取り込めます。静的ルーティングとネイティブPCM録音の共通例では、隔離導入したSDKのプレビューと候補ZIPが一致しました。 [反復取り込みAPI](../sdk/API_REFERENCE.md#import-one-finite-repeat-into-ostfp)

MusicXMLの繰り返しリーダーは、明示された反復記号1組と任意の第1・第2括弧から、有限の再生順を求めます。作例では、その順序がCore Visitで実際に得られるノートの再生位置と一致することを確認します。複数・入れ子の繰り返し、ジャンプ、一部のパートだけに指示がある場合の変換は今後の実装対象です。 [繰り返しの再生順リーダー](../examples/sdk/musicxml-playback/README.md#repeat-order-reader)

MusicXMLのリーダーは、対象のPPQが指定されると、整数tickで正確なCore Visitプランも作ります。和音と装飾音のカーソル処理、声部間のbackupとforward、小節間のdivisions変更、パート間での一致、整数tickにならない長さを拒否する処理を参考実装で検証しています。 [Core Visitの元tick範囲](../examples/sdk/musicxml-playback/README.md#repeat-order-core-visits)

単体Coreの参考実装は、明示されたNotation小節IDとタイムラインのセクションIDを使って、承認済みの繰り返しプランの候補を作ります。元tick範囲と3つの入力ダイジェストを照合し、スコアのほかのバイト列を保ち、Core Visitリーダーで候補を確認します。 [繰り返しのプレビューと候補生成](../examples/sdk/musicxml-playback/README.md#repeat-order-core-stage)
| `vocal` | コア文字、音声、特別トラックの参照を保存します。 | リリック/フォネム編集、外部歌唱エンジン、実際の再合成。 |
| `audio` | ソースバイトや説明書を解読または実行せずに保存します。 | 地域/編集計画の実行、フィッチ作業、ソース隔離および明示的に実行可能なドメイン。 |
| `production` | チャンネル、デバイス、ルート、自動化、非アクティブな選択肢を保存します。 | Routing-aware 編集、Take/Comp 選択、実際のプロセッサ、およびプレイバック。 |
| `generative` | M4 リクエスト/候補読書/書き込み/交換クライアント | プロバイダーの実施、実際の生産、結果評価および認定ホスト採用。 |
| `expression` | 正確な同伴と辞書依存を保つ。 | M4 制限解釈と受け入れられた具体的な編集。 |
| `portable-dsp` | グラフ/リソースと明確な選択を保存します。 | M6 原始/ドメイン、数値条件、および保留・レンダーの選択肢による実行。 |
| `reproducibility` | 主張/観察の区別と正確な証拠のアイデンティティを保存する。 | 実際のレースや比較を記録する場合のみ。 |
| `lite` | M3拡張、その後独立して結びついた崩壊。独立したスコアだけのプロジェクションがすでに作成されています。 | 追加の先住民ターゲットバージョンは、マッピングが定義された後にのみ。 |
| `efficient-exchange` | M4 現地資源/インベンチャー/トランザクションの実施 | ネットワーク輸送アダプター、実装および実際のマルチパーティーの相互作用。 |

無視の仲間を守ることは、セマンティックを確立しない。 `read` そのモジュール。コアの参照を編集するには、UIが1つのノートのみを変更した場合でも同伴者を理解する必要があるかもしれません。その関係がサポートされていない場合、制限されたSDKはデータを静かに削除する代わりに、明確な損失処理で操作を拒否または縮小します。

### 候補Coreの曲名・副題編集と5.4互換投影

| 入力 | TypeScript・Pythonの操作 | 対応条件 |
|---|---|---|
| 単体候補OSTF | 曲名の置換、副題の追加・置換・削除、単体Coreの5.4への投影に対応する。 | SDKの編集では元のSHA-256とバイト長が必要。Converterは入力と出力の識別子を返し、既存出力への上書きを拒否する。投影は固定5.4の対応範囲と再移行の完全一致を要求する。 |
| 候補OSTFP | パッケージ内Scoreの曲名を置換し、副題を追加・置換・削除する。依存する文書の束縛を更新し、対応する素材や文書を5.4へ投影する。 | 操作ごとの依存文書の条件はAPIリファレンスを参照。保存Render、証拠、準備済みセッションには個別の条件がある。 |

候補適合試験では、固定Portable DSP例04の任意補足文書のManifest宣言と完全バイトを、候補編集後と5.4への投影後に照合した。Windowsで両SDKの投影ZIPのSHA-256が一致した。往復テストはUbuntu 24.04とmacOS 15の隔離配布CI 46255458309でも成功した。未対応の任意補足を履歴に退避し、候補から元ZIPを完全復元する経路も両OSの隔離配布CI 46256197194で確認した。退避文書を現在状態の5.4出力から外し、履歴IDを返す対照はWindowsの両SDKで確認した。JSONに改行だけを追加して旧SHA-256を宣言した入力は、両SDKが `SDK.INVALID_MANIFEST` で拒否した。拒否ケースもUbuntu 24.04とmacOS 15の隔離配布CI 46255726775で通過した。

固定Portable DSP例04を用いた配布CLI試験では、同じ候補Scoreへの曲名編集と、副題の追加・置換・削除について、単体OSTFとOSTFPから投影した5.4のScoreを完全バイトで比較する。

<a id="3-capability-record-requirements"></a>
## 3位能力記録要件

操作が実施された場合、実施文書に少なくとも以下の事項を記録し、著作した場合、先住民実施プロファイルを記録する。

| フィールドまたは事実 | 必要な治療 |
|---|---|
| 実施アイデンティティ/バージョン | 実際のコードリリース/構築が説明されている名前。スタートバージョン、仕様バージョン、SDKバージョンは別々に残ります。 |
| 正確な文書ファミリー | 正確にサポートされているバージョンのリスト、ノー `latest`ワイルドカード、あるいは将来の6.0ファミリーを推定する。 |
| 操作 | この範囲内で実施された行動のみを記載します。 `read` 関連しない `edit`, `render` あるいは `generate`. |
| 完全/限られた範囲 | 国家が欠けている構造、変換方向、原始的、ドメイン。ヘルパータイプまたはパルサー骨は完全なモジュールサポートではありません。 |
| 上限・制約 | 関連ユニットにおける運用制限を明らかにし、トランクされた成功の代わりに制限エラーを返します。 |
| 依存関係 | 現在の利用可能/未利用可能/未知のプロセッサ、資産または許可を認定し、権限を与えることなく確認する。 |
| ■一貫したオファー | 実際のところ、国連は協力してきた。消費者は、無関係のオファーを組み合わせることはできません。 |
| 証拠ベース | 用途 `self-declared`, `authored-fixture` あるいは `reported-observation` 実際の基礎に基づいて。ソースファイルだけでは、実行時間の観察を提供しません。 |

SDKカバープラン自体は、規制ではなく、ミリステージを使用しています。 `claims`/`offers` 形状このルートマップを実施プロフィールとしてシリアル化しないでください。標準的なモジュール・コンフォーマンスの要求には、完全に適切な先住民構造とセマンティクスが必要です。

<a id="4-testfixture-design-for-later-work"></a>
## 4位テスト/固定デザイン後期作業

ケースは、実施が違って混乱する可能性のある行動を区別しなければなりません:

1. オリジナルバイト対 JSON 値は、異なるホワイトスペース/オーダーで再現されます。
2. 保存されたオリジナルのアーカイブ対新しいZIPが同等のメンバーの支払いを含む。
3. 変動可能な通話バッファー対変動可能なプロジェクト/リクエストマニュアル。
4. 理解されたフィールド対無形保存された拡張。
5. 完全なプロジェクトと保護された依存症が欠けているフラグメント。
6. 1つ一貫したオファー対不一致能力の連合。
7. 現在のベースは、Expression または DSP が変更された後の古いベースに比べて変更されました。
8. 受付された候補者対ホストプロジェクトに採用された候補者。
9. 計画/予想の観察対実際の収集結果
10. ノートラベルと独立して編集可能なソースコンポーネントとの混合波形。

正確に書かれた 5.4 フィクションをソース材料として使用するが、予想される結果を新しく測定されたパスとして輸入しないでください。後に認定されたチェック、記録言語/実行時間、コード修正、固定アイデンティティ、コマンドおよび結果。未確認指示の下で、同じケースを保存し、実行をマークします。 `not-run` 許可された実施を阻止することなく、

<a id="5-sources-and-version-boundary"></a>
## 5位ソースとバージョン限界

- [SDK契約、セクション2～10](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/SDK_CONTRACT.md)
- [採択された実施プロファイル、セクション3～10](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/IMPLEMENTATION_PROFILES.md)
- [現在のステージ開発計画](DEVELOPMENT_PLAN.ja.md)

SDK は既存の独自の Core 5.4.0 サブタイトル値の未確認のプレビューと置き換えを実施し、バイト準備パスを共有します。サブタイトルの挿入と明確な削除は、無制限の予測と単一のコアと同じ制限されたOSTFP範囲のための書き込みを持っています。両SDKはまた、オリジナルのSHA-256とバイトの長さに固定された独自のタイトル交換と、タイトル作家と同じ結びついた同伴のための未確認のOSTFPサブタイトルプレビューと置き換えを実施します。この操作は、タイトル値トークンの外のすべてのソースバイトを保存し、別々のバイトアーティファクトを返します。プレビューは代替コースを共有し、元と結果のアイデンティティ、以前と提案されたタイトル、変更された指標を報告します。パッケージタイトルは、スコアと生産の消化器に影響を及ぼすインベンチャーを予測し、マニフェストドキュメントの説明者を表示し、レビューが不必要であるときにターゲット消化器を予測するための作家のメンバーの準備を共有します。両方のSDKはまた、プレビューと書き込みの間で保存されたZIP32サイズと出力制限チェックを共有しています。パッケージ編集の前に、パッケージおよび歴史を含む文書は、パッケージ編集の前に検討する必要があります。両方のSDKは、マニフェストのスコア消化を更新し、ZIP32に保存されたエミットを発行する未確認の最小 OSTFPタイトル交換を実施します。資産証明のバージョンは、オリジナルの地元の資産メンバービットと結合記述を保存します。両SDKは、現在の Production 0.7、Expression 1.0、Portable DSP 1.0 の同伴者に対して、未確認のタイトル再結合を実施しています。彼らはサポートされたスコアピン、宣言された表現またはDSP生産ピン、および影響を受けたマニフェスト消化器を更新しています。Opaque 拡張子、Expression レポート、DSP レンダー 代替品、Production Audio Model データは、レビューのみで残ります。

参考文は、その後、 `python tools/bootstrap_baseline.py`」すべての将来の 6.0 の変更は、実際のプロジェクト決定とサポートされたバージョンバージョンに追跡されなければなりません。この計画の存在は、新しい線形形式を定義するものではありません。

両方のSDKは、実質化されたCore MIDI Compの選択で未確認の固定トラックイベント検査を実施します。単一グループメンバーシップの現在のクリップオプションは実施され、無制限です。両方のSDKは、継続的なソース実行前に有効な著作権 CC、プログラム変更およびピッチベンドのための未確認の外部MIDI入力警告を報告し、論理的なバス検索と制限されたチャンネル解像度を保存しました。Entry-Tick コマンドキー診断は、非ターゲットコントロール変更、プログラム変更、ピッチベンドをカバーし、接続と未解決のルートが報告されています。両方のSDKは、解決した論理的なルートでサポートされた入力パラメーターごとに明確に書かれた最終値を示し、結びついた最終キーが解決されていない。SDKの両方とも、入国地点の銀行選択とプログラム変更協会の未確認を報告しています。完全装置状態が残ります。両方のSDKは、固定トラックのための未確認のCore MIDI Compマップパーティションとソース参照チェックを実施します。両方のSDKは、Core Take Group Section anchor 交差点とグループ・ローカル・アシクリック・マザーの参照をチェックします。固定トラックイベントパスは、Core Visit 選択参照を保存し、求められたプランまたは Visit 以外の過剰レベルを含みます。プロデュースオーディオ訪問検査は、同じ保存・超過のカップルとソース・インターバルチェックを共有し、グループ・ローカル・オーディオ・コンパ ID を認証します。Core MIDI and Production Audio Visit inspection share Section anchor and parent Take validation セクションアンカーと親が認証する。両方のSDKは、プロデュースオーディオコンパカバー、地域参照、および生産物質化の存在を検証します。両方のSDKは、Audio Compの移行合金、著名な候補者Tickカバー、ウィンドウオーバーラップ、および出力モードの互換性をチェックします。出力地域の場合、両方の SDK は、出力のすべての過剰が宣言された線形移行と保存された fade-out と fade-in の期間と一致することを確認します。SDK は、候補者と出力フェードの合計とフレームウィンドウを表示されたオーディオソースメタデータに対してチェックし、 rendered outputs を含む。両SDKは、単一の候補者任務を含む移行フリー地域モード出力のための収穫段階の接続を制限した。収穫報告書は、保存された利益とフィード・エンボループの平等を区別し、正確な合理的なフレームエンドポイントを明らかにし、地域のフィールドが表すことができない部分的なフィードを特定します。両方のSDKは、Audio Take の内部で候補者を超越し、Audio Take Group を 1 つの生産チャンネルで超越し、管理されていない地域がグループ範囲を越えることを確認します。SDK は、Core MIDI と Production Audio Visit インスペクションで保存されたライブ ポリシーと選択史の順序を有効化し、Audio Live Resolution が同じ有効性を共有します。Core Visit インスペクションは、グループアイデンティティ、オーナーのトラック ID、および固定再生外でも保存されたアクティブな選択をチェックします。オーディオプレイバックの記録は、Take Groupチャンネルの所有者を無効に報告し、行方不明のアクティブな診断を保持します。両方のSDKは、グループおよびコンパ IDのための限定されたCore Take Group Validatorを展示し、トラックを所有し、アクティブな選択を保存し、最終的な Visit オーバーリードを保存します。Core and Production Validators は、最終訪問とソース範囲のチェックを共有しています。独自のコア認証は、Clip Choiceの選択、候補者の参照、所有権紛争、および制限依存症の診断を報告します。独自の認証は、すべてのコア 5.4 ref タイプの現在の依存を解決します。非現在の依存症は、ライブ参照解像度を必要とせずに保存されます。Fixed Visit Inspection は、共有の Clip Choice 依存症が解決されていない場合にサポートされていない固定トラックに影響を及ぼす依存チェックと報告と同じを使用します。パッケージ Validator レポートは、メンバーパスと JSON Pointers で Production Audio 選択の問題を保存し、保存された Audio Visit override 参照とソース-selector 診断を含みます。コアおよびパッケージの確認器は、保存されたライブポリシー、歴史、セクションアンカーおよび親の診断に指標を追加します。両方の認定者はまた、グループと候補者間隔紛争、欠席または外部候補者、グループを交差する管理されていない材料を報告します。両方の認証者はまた、コンピュータマップの格差、スーパーラップ、グループ外の間隔、および不適切なソースまたは沈黙の参照を報告します。彼らは、物質化された出力の存在と地元の所有権、管理メンバーシップの再利用、保存旗、およびMIDI出力クリップを上回ることをチェックします。Core Validator は、ノートリンクの端点と複数のカップル、独立した出力ノートID、および適切な出力ゲートを明確な Comp 沈黙に対してチェックします。パッケージ Validator は、Audio Comp 移行ウィンドウ、材料化されたオーバーラップ、および Audio Visit インスペクションのフェードチェックを共有します。管理地域のフィードおよびソースウィンドウ診断は、個々の地域または宣言された資産フィールドを指します。パッケージの作物診断は、関連する生産地域を指し、制限された比較証拠を含みます。現実のデコードソースカバーおよび移行収穫関連性はまだ待っている。彼らはまた、各TakeまたはCompの内部でクリップをチェックし、固定トラックのグループをクリップし、管理されていないクリップがグループランキングを交差する。彼らはまた、Core MIDI Comp Note リンクをチェックし、非ゼロ確率のゲートを有効にし、明確な沈黙に対して。完全コンパ出力通信と外部MIDI状態の回復は、残留します。

M3 は、Lite 1.0.0 の論理値拡張が両 SDK で未確認で始まります。Core 5.4.0 タイムライン、ハーモニー、メロディー、および無時間の文字をピンクされたルールに基づいて発行します。両方のSDKはまた、UTF-8の入力を解読し、オリジナルのアーティファクトを保存し、ダブルキーを拒否し、有効なタイミングネットワークに数値回転を拒否します。Opt-in セリアリズムは、制限された Core バイトとソース/出力 アイデンティティを返します。厳格な独立した論理価値崩壊が実施され、無効化されます。厳格な独自のバイト変換は、保存されたソースバイト、制限出力、および両方のアイデンティティを返します。両方のSDKは、理由コードとソースJSONポインターで結びついた構造的発見を示しています。厳格な崩壊は現在、明確に特定されたウラッパーのみプロジェクトIDとリダンダータイトルを持つ限定スコアのみのOSTFPを受け入れる。成功した厳格なバイト変換は、実際のアーティファクトに結びついた実施レポートを発行することができます。制限された拒否レポートと明示的に許可された歌のメタデータプロジェクションは、許可され、未確認されています。総合予測のための完全な損失分析はまだ続きます。

厳格なバイテコラップ構造拒否は、発見された発見のみをカバーする拒否された実施報告書を含むことができます。失敗を破り、制限し、完全な損失の記録がこの道の外に残ります。

OSTFPの厳格な崩壊は現在、マニフェストとスコアの構造拒否の発見を一つの限定レポートで組み合わせ、それぞれの問題がそのソースドキュメントに割り当てられています。候補者の認証の失敗は、スコアの根に厳しい拒否を生み出す可能性があります。正確なソース・ローカル準備診断と損失変換はまだ待っている。

厳格な候補構造は、メーター、ペース、セクションタイミング、コードポジション/ラベル、ノートタイミング/ピッチ/スピードのソースフィールドを指摘しています。他の早期の失敗は、まだ親や根を指摘することができます。許可損失プロジェクションは、以下に明示的に記載されているメタデータに限定されています。

両SDKは、明示的に名付けられた独立した歌のサブタイトルと説明ラインと歌レベルの言語の順序のために、無制限の許可損失プロジェクションを実施します。それはすべての削除されたフィールドを記録し、残りの文書を正確に再拡張する必要があります。一般音楽とOSTFPの損失プロジェクションはまだ待っている。

小さなバイトの拡張と崩壊は、ペースを含む、丸いトリップのデシマルガードを共有します。シリアリゼーションは現在、UTF-8 Unicode を両方のバンドで発行し、バイト制限が暗号化された出力に適用されます。数値はまだ異なります。これらの修正は無効である。

共有Lite開発ベクターは、正確なエクスポートと合理的なタイミング、数値回転拒否、オフネットワークタイミング、複数の解読キー、ユニコード出力、および発行されたUTF-8バイトの長さとその下の1バイトの制限をカバーします。既存のSDKテスト入力ポイントは両方使用します。著者の期待は実現されていない。

Python CLI は、地元の独立した Lite 拡張と厳格な Core 崩壊、オプションの実装レポートファイル、および設定された入力/出力/イベントの制限を示しています。TypeScript SDK は図書館として利用できます。CLIは著作権と非編集。

共有された厳密なコラップス開発ベクターは、カノニカルLiteの生産、完成したレポートの実際のソースおよび生産アイデンティティ、ソースのみ拒否されたレポート、および64検索証拠キャップを記録しています。ピンクされたLiteプロファイルは、崩壊から拡大を区別します。これらのベクターは無効であり、独立したコアをカバーし、パッケージの包装と許可された欠陥はまだ共有ベクターが必要です。

共有開発のケースは、現在、最低限のSTFPアーカイブアイデンティティ、マニフェストとスコアの結論、明確なメタデータ欠陥と拒否をカバーし、未明の欠陥が要求される。TypeScript は、SDK に保存されている ZIP32 出力と Python 作家が標準図書館 ZIP 作家でその入力をカバーします。執行が待っている。

M4 は、Efficient Exchange 1.0.0 インベンチャーを無効にしており、両 SDK でリクエスト検査を行っています。リクエストの包装および支払い負荷を有効にし、オリジナルのバイトを保存し、リクエストを満たさない。Standalone BoundInventory 強制的および宣言されたメンバーのカバー検査は、認定および未確認です。オプションの地元メンバービートは、別々のマニフェストビジョン比較で宣言されたアイデンティティに対してチェックされます。結末点と鍵のユニークさは、マニフェストレベルでチェックされます。SDKは現在、地元のアイデンティティチェックされた文書に資源側の声明を検証し、関連する証拠を報告しています。完全な先住民依存認証および取引業務はまだ続いている。

許可された場合、M3 のローカル検証には、Lite 拡張および厳格な崩壊を共有するフィクションに対して独立してチェックし、成功/拒否レポートのアイデンティティと既存のファイルの保存のために Python CLI をチェックします。著作ベクターは方向幅の合意を確立しません。

Efficient Exchange インベンチャー 応答 コレクションは現在、両 SDK で検証されています。共有の著作ベクトルは、包装と解読バイト、地元の利用可能性と強制証拠、誤った読みやすい値の拒否をカバーします。執行が待っている。

両方のSDKは、明確なバイト範囲のための無制限のEfficient Exchange blobリクエストおよび回答検査を有しています。単一の全範囲のチュンクも全体の消化をチェックします。バッチの組み立ては、過剰な一貫性、完全なカバーおよび最終全体ブロブ消化をチェックします。継続的な転送状態と制限範囲のサービスが待っている。

効率的な交換ローカル範囲の応答の著作権が実施され、無制限です。共有著作のブロブベクターは、オーダーの外に、紛争の上に、欠陥、空っぽのブロブ、および完全な失敗を捕獲します。これらのベクターとSDKテスト入力ポイントの統合はまだ待っている。

共有ブロブの組み立て設定は、現在、SDKテスト入力ポイントの両方を供給しています。両方のSDKは、正確なパスと平らな指標の合成と選択可能な共通エンティティ参照を含む、関連するFragmentRequest合成も検証します。解散と依存性のカバーはまだ待っている。これらの道は無限です。

地元のフラグメント・パイロット構造は、現在、アイデンティティチェックされたスコアと同伴文書への明確な指標をサポートしています。ノード 24.19.0 は、選択、無視、不完全な依存性カバー、および負荷制限を含む 13 のソース実行時間テストを実施しました。タイプチェック、パッケージ検証、Python実行が待っている。

Fragment response envelope inspection and bounded Core Track/Section ID corroboration are authorized in both bondings. フラグメント反応封筒検査と結びついたコアトラック/セクションIDコロボレーションは、両方の結合で認定されています。ノード 24.19.0 ソースタイムテストは、有効な回答と複数の入力拒否を含む 13 件のケースを通過しました。受信者は、返品された値を正確な地元文書と報告書の入力証明書と比較することができます。ローカル生産は、サポートされたコアリソースセレクターの直接関連資産依存をリストします。移行依存症の閉鎖は未定です。

両SDKは、明確に変わらない地元の入力から独立したエフェシティブな交換 BlobRecipe 再構築を実施します。TypeScript ソースの実行は、成功した再構築と欠けている、不適合または過剰な入力をカバーしました。強制提案包装およびバイト強制検査が実施され、サンプルアイデンティティを含み、配達時にレシピ出力メンバーシップの結果を含む。ドキュメントおよび資産説明形状、指標合成および変更メンバー会計が検証されます。提供された正確な文書は、価値レベルの指標スコープに対してチェックされ、マニフェストの強制的な変更は、宣言された変更に割り当てられるためにチェックされます。ネイティブな結びつきセマンティクスとステージングはまだ待っている。

地元の提案資源プレフライトは現在、既存のOSTFPリーダーを通じて完全な先住民の両方のセットを検査し、宣言された資源関連性と正確なマニフェスト平等を含みます。行方不明のアイデンティティや地元のチェックが通過したことを報告しています。ホストの準備状態、持続可能な記録保留、レシピによるステージング、原子のコミットメントはまだ待っている。

地元の提案のプレフライトは現在、呼び出しが提供する完全なコピーソースと文字から欠けている結果のブロブを再構築しています。コピーアイデンティティが欠けていることを報告し、総合的な再建ビット予算を実施しています。ホスト受け入れ、持続可能な保留および原子アプリケーションはまだ待っている。

Efficient Exchange には、両 SDK に in-memory per-caller/service トランザクションストアがあります。無力保存、地元のプレフライトリフレッシュ、明確なホスト受け入れ、ターミナルレコード保存をサポートします。Wire statusRequest/discard parsing と ProposalStatus シリアリズムが実施されます。ステータス受信は現在、モノトニックなアップデートと紛争の転送を確認しています。名スペース関連チェックポイントの輸出と有効な回復が実施されます。ホスト管理の持続可能な書き込み、ローラーバック保護および原子アプリケーションはまだ待っている。

両方のSDKには、内蔵音楽スナップショットの新鮮さ、明確な同期ホスト承認、ターミナル適用状態、および無力な受信を含むメモリエフェシティブ交換参照コミットホストがあります。制限されたコミットリクエストと関連するコミットリクエスト検査とセリアリゼーションが実施されます。共同チェックポイント輸出/復元および明示的に未知の収入回復が実施されます。SQLite アダプターは、条件的な原子チェックポイントの置き換えと不確実な認識の和解を提供します。ホスト統合は信頼できるチェックポイントから公開され、そのストレージを保護しなければなりません; 持続可能なアプリケーション統合はまだ待っている。

### Generation Exchange 1.1 の成果物照合

両SDKは固定5.4.0の要求・候補の ProjectArtifact 記述子と完全ZIPの一致を検査し、既存のOSTFP読み取りへ渡す。要求メンバーのバイト照合を個別に実行できる。Nodeの固定例で確認済み。Python実行、Submit全体、候補文書と依存関係の完全性、ジョブ遷移、採用は未確認または未実装。

固定5.4.0 Submitについて、両SDKでBase64、バイト識別子、インライン値、選択済みメンバーの照合を実装した。Nodeで固定例を確認済み。格納パスの自動選択、要求全体の意味検証、候補との関連付けは残る。

固定5.4.0の候補通知の要求・ジョブ照合、結果コンパニオンと基準・出力の直接リソース解決を両SDKで実装した。推移依存、状態遷移、採用は残る。

固定5.4.0 Candidateの内包OSTFPについて、両SDKでScore・Productionの識別子と既知の直接参照を確認する。固定例12の基準・出力の組をNodeで検証した。出力選択、音楽状態の同一性と依存関係全体の検証は残る。

両SDKで固定5.4.0の候補出力を要求IDに照合し、出力コンテキストのJSON Pointerを解決する。エンティティ、時間範囲、カバレッジ、音楽状態の同一性は引き続き対応対象。

アクティブなコンテキストと候補ZIPの主要音楽文書・直接バインディングの同一性を両SDKで比較する。Submitの同等検査、推移依存全体と出力カバレッジは残る。

両SDKでSubmitのコンパニオンに対する保存要求、選択CapabilityとOffer、基準コンテキストの解決を追加した。完全なCapability適合性と推移依存は残る。

完全カバレッジ宣言のうち、プロジェクト全体または完全一致する純粋なJSON Pointer集合を両SDKで照合する。EntityRef、時間範囲、部分集合と包含照合は未対応。

候補選択のownerなしCore Track・Section参照を両SDKで解決する。追加エンティティ型、owner付き参照、時間範囲は残る。

候補のsource-ticksとorderedFiniteのperformance-ticksについて正の区間を両SDKで検査する。復号フレーム、点、実際の音声は未対応。

source-framesのうち、両SDKでバインド済み整数PCM WAVのフレーム境界を検査する。圧縮音源その他の形式、点の扱いは残る。

基準コンテキストのinsert・continue書き込み対象についてsource/performance tick点を両SDKで照合する。フレーム点と適用時の編集範囲の検証は残る。

候補のCoreおよびProduction EntityRefの対応表を両SDKに追加した。Model、Notation、Audioの参照型と網羅的実行確認は残る。

候補選択のModel・Notation・AudioのEntityRef対応表を両SDKに追加した。推移依存の検査と網羅的な実行確認は残る。

両SDKでinsert・continueの整数PCM WAVフレーム点を照合する。その他の音声形式、適用時の編集範囲検証、EntityRefの推移依存は残る。

要求の条件入力・再現性指定と候補の出力・評価・編集可能性の明示リソースを両SDKで照合する。継続条件など残りの直接参照と推移依存は対応中。

制約・継続状態・選択エンジンの明示リソースを両SDKで照合する。Model・Notation・Audioエンティティからの推移依存は残る。

Audio Modelの選択ルートから主要な直接フィールドをたどる推移依存検査を両SDKに追加した。入れ子フィールド、操作、Model・Notationへの横断は残る。

Audio ModelのEdit Plan操作と主要な入れ子参照の推移依存を両SDKで照合する。Model・Notationの横断、Audioの残りの証拠検査は対応中。

ModelとNotationの主要参照を両SDKで推移照合する。残りの入れ子参照とAudio横断は未完了。

両SDKでNotationの入れ子アンカー・楽器・和声・Performance Plan参照を追加した。Audio横断は対応中。

Audio Objectの型付き参照とModel・Notationを起点とする後続依存を両SDKで照合する。Scoreから再びAudioへ至る推移経路とダイジェスト証拠は残る。

Audio Modelの素材・設定・Render入力・Scoreピンを両SDKで照合する。 固定5.4で保存済みRenderの再発行条件が未指定の場合、Windowsで両SDKと両Converterがレビュー対象のProduction文書を完全バイトで取り出せることを確認した。抽出は上限に従い、Converterは既存の出力先を保護する。完全バイトの抽出と上書き拒否はUbuntu・macOSの隔離配布CI 46258573400でも通過した。同じZIPのレビュー対象外Scoreを指定した場合に出力を作らず拒否する追加対照はWindowsで確認済み。保存Renderの再発行を指定しても未知のProduction拡張が残ると移行計画は保留となる。この対照はUbuntu・macOSの隔離配布CI 46258978642で通過した。保留時の書き出しが計画と同じJSON診断を返すこと、出力先が存在しない場合は新規作成せず、既に存在する場合は内容を保持することをWindowsの両Converterで確認した。

Windowsでは、草案・候補両方のOSTFPで、組み込みSTFT窓と素材IDの併記、およびready編集プランと未解決IDの併記を `SDK.INVALID_MANIFEST` とすることを両SDKで確認した。異常宣言の対照はUbuntu・macOSの隔離配布CI 46257331232でも成功した。Windowsでは正常な候補OSTFPを両SDKで読み込み、原本ZIPと明示束縛されたマスク素材が完全バイトで一致することを確認した。素材窓の明示束縛と係数長の検査はUbuntu・macOSの隔離配布CI 46258004416で通過した。保存Renderの窓入力欠落・SHA-256不一致を拒否する後続の対照はWindowsの両SDKで確認した。 CI 46267371324のUbuntu・macOS隔離配布ではAudio ModelのCLIが5.4と6.0候補を自動判別し、草案Manifestを拒否した。短いSTFT窓による診断とRenderの検査保留も隔離npm・wheelで確認した。 プロファイル横断の依存関係と、音響処理後の再構成の実測は残る。

ネイティブ試作の読取経路では解析区間、仮説選択、推定Object、操作なしのready計画、pre-channel replacement Renderの参照を両SDKで検査する。TypeScriptで解析・計画の受理と古いScoreピンの拒否を確認済み。完全なRender受理とPythonでの動作は未検証。

後続のTypeScript検証で、WAVとProductionリージョンを持つ保存Renderの受理、出力バイトの復元、入力や設定のpin欠落と古い設定SHA-256の拒否を確認した。設定素材の束縛と `dataInputs` の検査は両SDKに実装済みで、Pythonは未実行。

解析プロキシは両SDKで素材、フレーム座標、行列寸法、保存Renderの入力pinを検査する。TypeScriptで読取経路を確認済み。Pythonと音声信号の変換結果は未検証。

非破壊編集計画のgain、pitch-shift、formant-shift、reverse、time-warp、replaceについて両SDKで宣言を検査する。gain・time-warp・replaceの読取経路をTypeScriptで確認した。Python、処理結果、再生は未検証。

曲線とSTFTマスクに対応する編集操作の単位、座標、素材束縛を両SDKで検査する。TypeScriptでpitch-curveとspectral-maskの読取経路を確認した。Pythonと処理結果は未検証。

音源分解の構成波形、選択チャンネル行列、残差、再構成証拠と非線形処理素材の束縛を両SDKで検査する。TypeScriptで読取経路を確認した。PythonとPCMによる再構成は未検証。

エンジン操作、能力要件、プロセッサの自己申告、設定とパラメーター素材のpinを両SDKで検査する。TypeScriptで読取経路を確認した。Python、エンジン実行、代替再生は未検証。

opaque素材、未解決計画、置換Renderの保存選択を両SDKで検査する。TypeScriptで原バイトの保持、同時選択の拒否、ミュートされた未解決Renderの保持を確認した。Python、Visit別の再生とdeltaは未検証。

deltaの元・出力リージョンの一対一対応、宣言グリッドと保存選択を両SDKで検査する。指定した通常位置およびVisit位置でのdelta検査をTypeScriptで確認した。Python、VisitのComp切替を含む全域と信号の加算は未検証。

保存RenderのないAudio Modelの自動移行を両SDKに追加した。TypeScriptで分解と素材の移行、元OSTFPの完全バイト保持、VisitのComp切替による置換競合の拒否を確認した。Pythonと、保存Renderの新しいScoreに対する再発行は未検証。

明示指定による保存Renderの再発行を両SDKに追加した。TypeScriptで新ID、Score pin、履歴への参照と素材の保持を確認した。Pythonと、持ち込まれた履歴参照の独立した認証は未検証。

後続の両SDKで、呼び出し側が指定した上限付きの履歴、移行時のScore・Production、素材束縛を照合できる。TypeScriptで照合成功と改変の拒否を確認した。Pythonと言語間の照合は未検証。

保存Render移行の一括Validatorを両SDKに追加した。TypeScriptで履歴・Production・Manifest素材束縛の診断位置を確認した。Pythonは未実行。

ネイティブAudio Modelの読取検査を両SDKのValidatorから利用できる。素材、範囲と保存Renderの最初のエラーにProductionのパスとJSON Pointerを返す。TypeScriptで診断位置を確認した。Pythonは未実行。

後続の実装で両SDKのValidatorが独立したプロキシ、分解、編集操作の診断をまとめて報告する。依存を検証できない保存Renderは検査対象から外す。TypeScriptで複数の診断とワープアンカー位置を確認済み。Pythonは未実行。

両SDKの試作Validatorは無効なソース、解析、Object、Representationと計画をID単位で追跡し、独立した保存Renderの検査を継続する。TypeScriptで複数の枝と通常の読取を確認した。Pythonは未実行。

保留RenderのID・文書パス・JSON Pointerと、最初に影響を与えた診断を両SDKのValidator結果に含める。TypeScriptで親ソース欠落、循環、無効ソース・Object・Representationからの伝播を確認した。Pythonは未実行。

Audio Model Objectの型付き関連と親・置換系譜を両SDKで検査する。TypeScriptで操作の所有計画、混在循環、欠落した祖先、5.4からの保持移行を確認した。Pythonは未実行。

解析と編集計画の置換系譜も両SDKで検査する。TypeScriptで循環、前任欠落、保留Renderの原因位置、正常な系譜の保持移行を確認した。Pythonは未実行。

保存RenderのないAudio Model付き試作OSTFPのScoreタイトル・副題を両SDKで編集できる。TypeScriptで参照更新、素材と履歴の保持、保存Render付きの場合のManifest題名編集を確認した。Pythonは未実行。

明示指定で保存Renderの再発行と編集前の試作OSTFPの履歴保持を行い、履歴を別の上限で開くAPIを両SDKに追加した。TypeScriptで新旧のScore pinとバイト保持を確認した。Pythonと再発行証拠の独立した照合は未実施。

後続の両SDKでScoreメタデータ編集に伴うRender再発行証拠を個別・一括で照合できる。TypeScriptで一段階の照合と改変の診断を確認した。Pythonと複数段階の自動照合は未実施。

複数段階のRender証拠を、段数と累積バイト量の上限付きで照合するAPIを両SDKに追加した。TypeScriptで2回の編集と5.4移行の連鎖、各上限、途中の改変診断を確認した。Pythonは未実行。

両SDKでScore側からAudioへ戻る型付き参照もたどる。依存の検査結果と必須出力のValidator診断への接続は次工程。

両SDKで照合済み候補の必須出力・依存・素材・コンテキスト診断を出す。状態通番、キャンセル、採用は残る。

両SDKでSubmissionと直近Job Stateの相関と遷移を照合する。候補通知との照合、過去履歴、ポーリングとキャンセルは残る。

両SDKで保持Job Stateと候補公開を照合する。過去順序の保存、ポーリングとキャンセルの応答照合は残る。

両SDKでStatus RequestとJob State応答、直近の同一フェーズの進捗を照合する。キャンセルと過去履歴は残る。

両SDKでキャンセル肯定・終端済み・拒否の応答を照合する。過去のスナップショットとの競合追跡は残る。

保持したGeneration Exchange履歴と候補公開の照合を両SDKに追加した。Capability交渉、診断メッセージ、クライアント統合は残る。

両SDKでGeneration ExchangeのCapability問い合わせ・応答とOfferの基本条件を照合する。必須機能の網羅チェックと診断クライアント統合は残る。

両SDKでGeneration Exchangeの診断通知と履歴をローカルで照合する。Offerの必須機能検査とクライアントの保存連携は対応中。

選択Offerの条件入力・出力・編集・制約の宣言を両SDKで照合する。素材宣言の閉包、言語、長さ、個別機能の評価は残る。

両SDKで広告の設定・環境素材と凍結Submitの宣言・バインディングを照合する。言語と時間上限、機能別適合性は対応中。

両SDKでOfferの言語、一定テンポと整数上限の時間照合、カスタム制約の証拠不足を扱う。可変テンポなどの時間照合は残る。

Offerの可変テンポ区間を両SDKで照合する。有限Visitとフレームの上限は残る。

両SDKで有限Visitとバインド済み整数PCM WAVの単一範囲をOffer上限に照合する。診断の適合表への接続と共通検証例は次工程。

固定例10–13のDiscovery、Submit、候補、履歴、診断、キャンセル競合について、両SDKの回帰テストを追加した。Nodeのソース実行で確認済み。Python実行、TypeScript正式ビルド、提供側永続化は残る。

両SDKで提供側のローカルSubmit冪等性を実装した。永続化されたジョブ状態、候補公開、失効と状態喪失は残る。

両SDKで提供側冪等性台帳のチェックポイントと失効・状態喪失マーカーを扱う。ジョブスナップショットと候補バイトの原子的な共同保存は残る。

提供側の台帳・スナップショット・候補ZIPの共同保存を両SDKに追加した。NodeでSQLite再オープンを確認済み。前回版との遷移制約とPython実行は残る。

共同チェックポイントの前回版との遷移検査を両SDKに追加した。原子的更新と提出・公開応答の提供側連携は残る。

Generation Exchange 1.1の提供側はSubmitの確定保存と再送応答を実装した。Candidate・Job Stateの共同公開、provider側のStatus Request・Cancel処理、実トランスポートと相互運用、TypeScript型検査・Python実行が残る。

提供側の候補通知・結果ZIP・Job Stateの共同公開を両SDKに追加した。提供側の状態照会・キャンセルと実トランスポートは残る。

両SDKの提供側で状態照会と永続キャンセル受付が利用できる。ワーカーの明示的状態遷移、実トランスポート、相互運用は残る。

提供側ワーカーの開始・進捗・終端コミットを両SDKに追加した。NodeのSQLite実行を確認済み。Python・型検査・実トランスポートの相互運用は残る。

Generation Exchangeの操作別監査は `spec/6.0/CONFORMANCE_AND_VERSIONING.md` を参照。Status Replyで返信IDを省略した場合の束縛強度を記録する。M5の移行前検査は次工程。

M5のOSTFP移行前検査を両SDKに追加した。固定5.4.0の現行パッケージと作成した旧版宣言をNodeで確認済み。単体Coreと正式移行は残る。

両SDKの移行前検査を単体Coreに拡張し、旧版Core・OSTFPと依存欠落の回帰例を追加した。移行先のネイティブ形式は策定中。

M5のネイティブ移行契約案と履歴部分スキーマを作成した。試作識別子の一覧は `registry/native-migration-draft-1.json` を参照。両SDKで素材宣言のない単体Coreと、対象範囲のProduction・Expression・DSPを持つパッケージを変換する。DSP固定例の作例文書と保存済み音声の関連付け、Expression固定例の証拠素材を参照しない作例レポートを保持する。他のレンダーの証拠、拡張・実装レポート、他のコンパニオン、Pythonの実行確認は残っている。

両SDKで履歴内の5.4パッケージを独立した上限で開き、Generative MusicとReproducibilityの宣言を取得する。外部束縛の作成・照合と、Manifestの射影に束縛された生成コンテキストおよび未確定の再現性主張のパッケージ内格納を扱う。旧証拠のアクティブ移行、候補・観測のパッケージ内格納は未実装。

試作ManifestまたはScoreの題名変更では、新規IDの明示による生成・再現性文書の再発行に対応する。Score編集では対象範囲のProduction・Expression・DSPを再束縛する。旧ZIPと旧文書を返し、対象外メンバーを完全バイト保持する。アクティブなセッションや証拠を含むコンパニオンを持つScoreの編集には別の契約を要する。

ローカルの試作スキーマを `tools/build_native_draft_schemas.mjs` で組み立てる。継承構造とSDKの操作範囲の差は `spec/6.0/DRAFT_SCHEMA_BUNDLE.md` に記録した。SDKの読み込みには外部Schema検証器を組み込んでいない。

固定例03〜05の移行出力を生成スキーマに照合する独立スクリプトを追加した。現環境ではAjvを取得できず、Draft 2020-12の全面検証は未実施。文書の版と限定されたプロファイル条件はNode.js上で照合した。

両SDKで検証済み外部コンテキストに対する試作生成要求を作成・検証する。結果文書の識別子と単純なNote差分、Manifestの変更、コンパニオンpinの再計算、残るメンバーの同一性を検査する。検査済み候補をローカルの条件付きストアで採用し、採用IDによる再送照合を行う。レポート・レンダーの有効性再確認、Pythonの実行確認は未実装または未検証。

`examples/sdk/draft-adoption.md` に言語間の採用再送サンプルがある。Node.jsで作成と再送を確認した。Pythonから同じSQLiteを開く相互運用確認は未実施。

両SDKでDistributed Sessionの準備済みスナップショットの作成・検証とドラフトパッケージへの格納を行う。有限計画の全VisitのIDとソース範囲、開始位置と計画順の切替、同一時計とUTC時刻の順序、認証済みIDでの開始・停止を検査する。候補への再束縛はVisitごとの全区間を比較する。Visit開始位置と演奏長を保った後続区間だけの移動は拒否することを、CI 46247998990のUbuntu・macOS候補ジョブで両SDKについて確認した。認証自体、ネットワーク転送、時計同期、イベントのパッケージ内格納は未実装。

OSTFP 5.4 Audio Model Validator は、両方の SDK で実装されます。TypeScript ソース スイートは、レンダー ピンとスコット 診断を実施します。Pythonの実行時間検証、全Visit Fallback 認証および音響検証はまだ待っている。

両SDKは、セグメントおよび参加地域の境界線で最終的なプロジェクト Visit Audio Model 選択チェックを実施します。参加地域のステップムートポイントは、選択チェックでサポートされます。音響認証とPythonの実行時間検証はまだ待っている。

両方のSDKのレポートは、RenderとEdit Planのアイデンティティ、ソースTick、半開いたVisitの間隔との訪問選択の紛争を保存しました。TypeScript はまた、 Visit override によって選択された未解決のプランを実行します。検証範囲は選択を保存しています。

Standalone プロジェクト Core to Baseline 5.4 プロジェクションは、前進移行によって再生可能な入力の両方の SDK で実施されます。両SDKは、生産、表現、携帯DSPおよび著作権DSP補足のための現在の制限プロジェクトSTFPプロジェクションを実施しています。適切に保存されたオーディオモデルレンダーは、ベースラインピンで再発行できます。独立して選択されたレンダープロジェクション検証は、正確なZIPの設計を使用し、結果のベースラインメンバーのアイデンティティを比較します。バッチ診断は、提供されたプロジェクトZIPのための単一の再生を共有します。プロジェクトセッションと証拠プロジェクションと完全なプロフィールコンフォーマンスは不完全です。

共有計画のチェックは、選択的、必要、未知および誤った補足申告に両方のSDKを実施します。既知のオプション例は、移住とプロジェクションの両方を通じてバイテ同一である。残りの3つのケースは、元のソースを保有し、パス・スケープの移住ブロッカーを返します。

両方のSDKは、プロジェクトセッションの準備、固定 0.7 イベントポジション、Generation Exchange Performance Tick ランキングのために、各言語内で 1 つの通常のチェックを使用します。このカバー関心事項は、最終訪問通路および範囲解析を注文しました。ソース条項および残りの時計変換作業は、D6-104の下でマップされます。 `spec/6.0/DECISIONS.md`.

10進数で時間を比較するAPIは、OSTF 5.4.0、6.0.0-draft.1、候補6.0.0の有限なVisitを1回扱えます。タイムラインの長さを明示した候補ScoreではSource Tickの選択範囲も使えます。どちらもScoreとOfferの原本バイト列を使います。Source Tickと逆向きのVisitの例で、異なる時計、厳密な一致、丸めると同じbinary64値になる小さな十進値、テンポ変化、128区間の境界を確認します。複数Visitをまたぐ比較は対象外です。

両SDKは、プロジェクト生成、再生性、配布セッションのパートナーのための独立したベースラインプロジェクションブロッカーを報告します。アーカイブ抽出は、ブロックされたメンバーと両SDKのZIPアイデンティティを保存します。遺産の再発はまだ続いています。

両方のSDKの著者は、スタンダル・ディストリビューション 0.7 は、明確な参加者ロスターとプロジェクトされたスコアピンで準備されたスナップショットを撮影しました。ベースラインパッケージプロジェクションの間、明確に準備されたセッションの再解散が実施されます。両方のSDKは、供給されたソースZIPとロスターに対して準備されたセッションプロジェクションを確認します。活発なライフサイクルプロジェクションが続きます。

両方のSDKの著者は、再生可能性 1.0 リソースのみの外部レポートを再生し、ベースラインプロジェクションを確認した後です。Standalone Active Generation 1.1 コンテキスト作家は、閉鎖された音楽スナップショットサブセットのために実施されます。両方のSDKは、別々の結びついたスナップショットを搭載した新しい世代1.1のコンテキストを追加することをサポートしています。2つのSDKは、既存の同僚の積極的な文脈を独立して確認します。訴訟の再解除はまだ続く。

両方のSDKは、ベースラインプロジェクションの間にプロジェクト生成および再生可能性メンバーのオプトインアーカイブをサポートします。外部プロジェクション出身は同じオプションをサポートします。保存されたプロジェクトの証拠は、そのオリジナルの主題に結びついている。

明確な証拠アーカイブは、プロジェクション、レンダーおよび準備セッション検証、外部出身認定を通じてサポートされています。TypeScript ソース スイートは、検証されたプロジェクトされた音楽のスナップショットから新しいベースライン ジェネレーション コンテキストを再開することをカバーしています。

生成されたプロジェクト・マニフェスト・スケジュールは、サポートされた結合の種類、シングルトンアクティブな役割、および関連する所有者の存在を確保します。SDKの読者は、正確なドキュメントパスとリソースリンクを実行し続ける。これらの追加拒否例のための独立したAJVチェックは著作ですが、現在の環境では実行されません。

プロジェクトパッケージ証拠の対象スケジュールは、生成されたマニフェストを参照し、パッケージ証拠の説明者を排除します。読者は、実際に計画されたマニフェストと比較します。TypeScript ソーステストは、再度の証拠を実施し、非ゼロ準備された修正の拒否を行いました。

プロジェクトマニフェスト、歴史、セッションおよび証拠スケジュールは、正確なアイデンティティ制限を共有します。作成されたプロジェクトパスは、読者がユニコードの標準化とアーカイブメンバーシップを実施する間に、論文制限を実施します。TypeScript は ID 長さの限界を実行します。

外部証拠の設計および世代要求/出力スケジュールは、アーティファクト結合構造を共有します。リクエストテキストは、読者とスケジュールの両方で隔離されたスローガットを排除します。AJVチェックに書かれたスケジュールの証人が含まれています。

TypeScript と Python は、Generation が要求する範囲と結果の新鮮さベクターを共有します。TypeScript 実行が終了しました。Pythonの実行が続く。

共有世代の固定は、ノートの限界容器と正確な生産スコア再結合を実行します。それには、自己一貫したピンで置き換えられた資産が含まれ、これがまだノートのみのパッケージ範囲外にあることを確認します。TypeScript はこれらのケースを実行しました。Python は未定です。

両SDKは、提案されたスコアからスコアされた候補者パッケージを実施し、候補者のZIP、出力コンテキスト、結果およびパッケージ範囲検証を返します。TypeScript は、依存生産、表現および DSP ピンをカバーします。Pythonの実行時間カバーはまだ続きます。

TypeScript は、SDK の著名な候補者の採用を SQLite を通じて確認し、容量の高い受信再生とステールベースの拒否を行います。候補者の著作権報告は依存証拠をサポートしなかったし、再審を提出した。Python の採用テストは、著作され、実行されていません。

準備されたセッション再接続は、両SDKのスパックされたノートアップデート中にサポートされます。TypeScript は、新しい Score ピンを確認し、変更された権限を拒否し、Python の実行時間のカバーが待っている。

ノート候補の著作権は、両SDKにおける組み込まれたプロジェクト「世代と再生性証拠」の明確な再編を支持します。TypeScript は、役割と独立した候補者検証の両方をテストします。Pythonの実行が続く。

両SDKは、提案されたスコアの保存されたレンダー依存を検証し、影響を受けたレンダーと以前の出力アイデンティティを報告します。候補者著作権者は、未支援のレンダー代替を拒否します。TypeScript は、プレフライトと拒否をテストし、Python は未確認です。

両SDKは、独立して供給された代替レンダーの結びつきを確認します。両方のSDKは、単一の代替パッケージのサブセットを、生成結果と他のメンバーの正確な保留で確認します。正確な表現とポータブル DSP ピンアップデートは、代替パッケージの検証にサポートされています。確認された単一レンダー代替の明確な採用は、既存の条件チェックポイント契約を使用します。レポート再開、Pythonの実行時間検証および音響チェックはまだ待っている。

リポジトリのノード24ソースランナーは、TypeScriptテストファイルの両方を実行します。コピーラー、宣言、Python、またはスケジュールの合致を確立しない。現在のリリース・レディニティ・オーディションを docs/RELEASE_POLICY.ja.md でご覧ください。

共有インタップベクターは固定移行ファイルと完全な単一レンダー交換採用取引をピンします。TypeScript は Node 24 の下でベクターを実行し、Python は同じバイトを消費しますが、無制限です。

共有インタップテストはまた、ベースラインの逆プロジェクション、固定資産バイト、保存されたレンダーリリース再生をカバーしています。TypeScript はこれらのケースを Node 24 の下で通過しました。Python クロスタイムの確認はまだ待っている。

### Efficient Exchange の再開ケース

[共通ベクトル](../../../../sdk/fixtures/efficient-blob-cases.json) の resume-with-retained-pieces は、検査済みの範囲を保持したまま不足分を追加する経路を扱う。Node 24.19.0 の TypeScript ソーステストで確認した。Python 側にも同じ入力・期待値を組み込んだが、Python ランタイムは利用できず未実行。ストレージをまたぐ再開は未検証。

両SDKに保存済み要求・応答の再検査APIを追加した。TypeScriptでは応答の取り違えの拒否と全体ハッシュの照合を確認した。Pythonは実装済みで実行確認が残る。

固定例04とその検証用派生例で、TypeScriptの要レビュー文書検出、タイトル編集後のScore・Production・DSP・Manifestのダイジェスト連鎖、ZIP長の予測、素材バイト保持を確認した。Pythonにも同じ検証を追加し、実行確認を残す。

固定例04をもとにした同一素材の文書間共有、重複束縛、不整合な素材のテストを両SDKに追加した。TypeScriptのソース実行で確認し、Pythonの実行確認を残す。

Core 5.4 資源行の構造Validatorを両SDKに追加した。TypeScriptで未宣言項目、ポインターのエスケープ、必須項目、元バイト保持を確認した。Python実行とOSTFPメンバーパスを含む集約が残る。

OSTFPからScore資源行の構造診断を取得するAPIを両SDKに追加した。TypeScriptでネストしたScoreメンバーの場所と、ZIP・Scoreの完全バイト保持を確認した。Pythonは実行確認が残る。

OSTFPの資源構造診断の対象にPortable DSP 1.0.0を追加した。TypeScriptでは固定例04とその派生例を実行済み。Python検証と他の同伴文書の対応は残る。

OSTFP資源行の構造診断にMusical Expression 1.0.0を追加した。固定例03と派生例によるTypeScriptの検証を実行済みで、Pythonの実行確認が残る。

固定例09と10に基づくReproducibilityおよびGenerative Musicの資源診断をTypeScriptで確認した。Python実行および入れ子の構造診断が残る。

固定例09・10の派生例で、decodedAudio と extensions の入れ子の診断、ポインターのエスケープ、元ZIP保持をTypeScriptで確認した。Pythonの実行確認が残る。

固定例04の派生例でProduction素材行の用途条件と余分なフィールドをTypeScriptで確認した。Pythonは並行実装とテスト定義を追加し、実行確認を残す。

Manifestの素材・束縛の専用構造診断を両SDKに追加した。TypeScriptで複数違反の集約と元ZIP・Manifestの完全バイト保持を確認した。Pythonの実行確認が残る。

Manifestのルート、Score、同伴文書の基本構造およびScore版に応じたSessionの照合を追加した。TypeScriptでは混在する構造所見の集約を確認済み。Pythonの実行確認が残る。

Manifest構造診断で同伴文書の条件と必要な文書がない束縛を報告する。TypeScriptでGeneration版違いと重複、DSPの同伴文書欠落を確認した。Python実行は未実施。

固定5.4.0 OSTFPの段階別Validatorを両SDKに公開した。TypeScriptで全4段階の診断経路を確認し、Python実行を残す。

両SDKのCLIで固定5.4.0 OSTFPの段階別検査を利用できる。NodeソースCLIの正常出力、ZIP診断、入力エラー、引数を確認済み。Python CLIと配布物経由の動作は未検証。

両SDKのValidator CLIに単体Core 5.4.0の資源構造・Song参照モードを追加した。固定例02と派生例に対するNodeソースCLIは実行済み。Python CLIと配布物は未検証。

Core Take Group検査をCLIおよびOSTFP Validatorに接続した。TypeScriptでネストしたScoreの未解決トラックを確認済み。Pythonおよび固定版の型付き参照の追加診断は残る。

固定5.4.0のInterchange資源参照を単体Core API・CLIとOSTFP Validatorに接続した。TypeScriptで宣言の確認、実バイトの束縛と不足時の拒否を実行済み。Pythonと型付き変換先の検証は残る。

TypeScriptで元資料省略時の断片保持、束縛欠落、Interchange宣言ハッシュの不一致を確認した。Pythonの実行確認は残る。

Interchangeのmapped・estimatedの変換先の型と所有スコープをTypeScriptで検証した。単体CoreでProduction文脈が必要な参照を延期し、OSTFPでは解決できない場合にエラーを返す。Python実行が残る。

両SDKのInterchangeロケータ検査を追加した。TypeScriptでbyteRangeの境界とstale保持を検証した。Python実行は未検証。

両SDKのInterchange変換記録に特徴範囲と損失・出力資源の診断を追加した。TypeScriptで欠落および不一致を検証し、Pythonの実行確認を残す。

固定版InterchangeのSource IDを指定した原本抽出を両SDKに追加した。TypeScriptで正確なバイト・識別子と欠落Source、mapped・omittedの参照診断差を確認した。Python実行は残る。

Converter CLIに保持原本出力を追加した。NodeのソースCLIで完全バイトと出力先の非上書きを確認した。Pythonとパッケージ同梱コマンドの実行は残る。

インストール済み成果物のスモーク検証を追加した。Nodeの実験的トランスパイル経由のnpm tgzをローカルに導入し、Validator・Converterと出力競合を確認した。正式TypeScriptビルドとPython wheelは未検証。

固定例02の単体Core往復と、例09・10・12の証拠再発行の診断・抽出を共通検証に追加した。TypeScriptは実行済みでPythonは未検証。

Generation・Reproducibilityの証拠抽出に資源束縛を追加し、固定例09・10・12で素材の完全バイトをTypeScriptから確認した。Python実行と再発行の手順が残る。

固定例10・12のGeneration Context再発行準備を両SDKに実装した。TypeScriptで元スナップショットと独立上限を照合した。Python実行と新規文脈の作成は残る。

固定例10・12の要求、候補、Context間の対応とスナップショット診断の伝播をTypeScriptで実行確認した。Python実行と新規Contextの作成は残る。

履歴Generation Contextから別IDの外部試作Contextを作成する操作を追加した。TypeScriptでは固定例12からの作成・検証、履歴ZIPのバイト一致、ID再利用拒否を確認した。Python実行が残る。

固定例12で新規文脈と過去の候補を結ぶSDKの来歴検査をTypeScriptから実行した。Python実行は未検証。

移行済みContextを基準とした新規要求について、TypeScriptで固定例12の来歴、Context識別子、新規指示、履歴要求IDの拒否を実行確認した。Python実行が残る。

固定例12の移行済み要求を使った候補作成はExpression報告の再発行を必要とする。TypeScriptで構造化エラーと採用ストアの無変更を確認した。Python実行と報告再発行は残る。

固定例12の候補を、移行元ZIPのExpression報告を保持したままTypeScriptで作成・採用した。Python実行と履歴不一致の追加試験は残る。

固定例12の派生例で履歴報告欠落と改変の拒否を確認した。履歴化した第一候補を採用した後、次の候補でも元ZIPを完全バイトで保持する。TypeScriptのソース経路を実行済み。Python検証は残る。

固定例09のReproducibility履歴化と新規unknown証拠をTypeScriptで検証した。Pythonと共有素材の追加ケースは残る。

固定例09と共有素材を持つ派生例からの元ZIP復元をTypeScriptで実行した。PythonおよびConverter CLI経由の実行は残る。

両SDKのConverterに restore-source を追加した。実験的トランスパイルを使ったインストール済みnpmパッケージで元ZIP復元と非上書きを確認した。正式ビルドとPythonは未検証。

固定例09の計画・明示履歴化・復元をNodeソースCLIで確認した。npmのインストール済み経路では通常移行、既定拒否、復元を確認した。正式ビルドとPythonは未検証。

固定例05のAudio Model派生例で、NodeソースのConverterによる明示的な再発行とSDK出力一致を確認した。Python実行と正式ビルドは未検証。

固定例05の派生例で、NodeソースのConverterから移行Renderを照合し、SDK結果との一致と移行記録のない場合の区別を確認した。Pythonと正式配布物の実行は未検証。

実験的トランスパイルを使ったインストール済みnpm CLIで、Renderの来歴ID不一致、移行記録なし、版違いの診断を確認した。Pythonと正式ビルドは未検証。

固定例05の派生例で3段のRender来歴をNodeソースCLIから照合し、段数上限と未接続の結果を区別した。Pythonと配布物経由の実行は未検証。

実験的トランスパイルを用いたインストール済みnpm CLIで、試作履歴の完全バイト復元、履歴ID不明、既存出力拒否、壊れたRender来歴を検証した。Pythonと正式ビルドは未検証。

### ノート分割の保存

独立試験ホストは候補OSTFPの編集案をSQLiteへ改訂付きで確定し、競合拒否、別プロジェクトの保持、Undo後の再接続によるZIP原本の完全復元を確認した。

公開VST3 IIDを備えた独立試験ツールの分割提案を、隔離TypeScript・Python SDKで5.4と6.0候補のOSTFPへ保存した。両SDKが再読込したScoreはバイト一致し、選択外のNoteと候補のプラグイン状態を保持した。独立ホストで競合の拒否とUndo後の原本一致も確認した。

TypeScript・Pythonの試作APIはCore 5.4.0の単一Clipの直接Noteを対象とする。有限Performance PlanはVisit・Section・Track参照を検査して保持する。Visit PartのplayingRole置換は、同一Trackの交差する区間への参照に限定する。pitchRangeは音域と区間を検査し、improvisationのexplicitScale・songScaleは主音と間隔を検査し、effectiveKeyScaleは区間内の有効な調を解決して維持する。harmonyScalesは時刻付き参照を解決し、区間内の参照先の重複を拒否する。分割対象Noteへの束縛には追加断片のIDを発音順で加える。OSTFP 1.4では、Companionなし、またはProduction 0.7.0のデバイスなしTrack・Audio Track・Bus・Masterルーティングと、参照が解決できる非循環のセンドを許容し、ScoreとProductionのハッシュ参照を更新する。Channel・Sendの検証済みミキサーオートメーションと、明示的なローカル束縛を持つProductionの `other` 素材または `audioSource` 素材は内容を保持する。通常の音声領域は、フレーム範囲と配置を照合して保存する。Compと選択を持たない単純な音声Take Groupは、ミュートと候補の所有・区間を検査して保持する。遷移なしのregions方式Compは、選択状態と出力のフレーム、ゲイン、フェードを検証する。線形遷移がある場合は、出力の和集合とソース区間の一致をValidatorで検査し、遷移窓と交差しない出力と、フェードの向きから候補を一意に特定できる遷移出力は、フレーム・ゲイン・フェードも照合する。線形遷移付きCompは全出力の照合に成功した場合に保存する。レンダー済み出力は、元候補と素材宣言を共用していないことをValidatorで検査する。素材の束縛と再生選択が妥当なら保存時も原本のバイトを保持する。レンダリングの来歴を証明する検査は別工程。Performance Planを保持できるScore編集では、有限Visitの解決と区間の交差を検査し、Visit別の音声Comp指定を保持する。ライブ選択の候補と重み、選択履歴の連番を検査し、履歴上の削除済みComp IDは維持する。Section束縛と親Takeの解決・非循環性を照合し、候補の出自と評価も保持する。明示されたリリースベロシティは分割先すべてに引き継ぐ。明示された確率0・1と、全発音で範囲内の相対ベロシティ偏差も継承する。中間確率、固定トリガーおよび他のCompanion依存は別工程。 [API](../sdk/API_REFERENCE.md) · [共通サンプル](../../../../sdk/fixtures/tool-note-split-cases.json) Core 5.4.0のChordは、一意なID、Tick区間、ラベル、指定されたルート・半音間隔・ベース・ボイシングを検査して保持する。Chordを指すScaleの対象IDは維持する。Core 5.4.0の拡張Directionは、一点のatまたはstartとdurationによる区間、および名前空間付きのparametersを検査して保持する。data内の独自参照は解釈・変換せず、独自ツール側で分割後の適用を判断する。


和声文脈の読み取り "readDraftScaleContext" / "read_draft_scale_context"。和声文脈の読取結果は原本、PPQ、要求区間と、半開区間に交差するChord・Scaleを含む。元の順序と各項目の全フィールドを保つ。区間外を含め同種のID重複と不正な時刻を拒否する。確定時のID検査はScore全体を対象とする。


Production Session 0.7.0では、有効・無効またはバイパス状態を問わず、ネイティブVST3のutilityまたはinstrumentで、Portable DSP・専用オートメーションがないデバイス列を、各IDに一意の所有チャンネルがあり経路検査に合格する場合に保持できる。順序、enabled・bypass、プラグイン記述子と指定されたonUnavailableは維持する。Score編集に伴うツールの再実行やレンダーの再生成は行わない。stateAssetIdがあれば、明示的に束縛されたローカルのpluginStateを原本のバイトで保持する。状態参照が未解決の場合は production-plugin-state-unresolved を報告する。SDKはプラグインをロードせず、発見はホスト側のIID照会で行う。


再オープン時の保存済みデバイス列は channel.deviceIds の順序で取得する。enabled、bypass、プラグイン記述子、onUnavailable、状態素材の解決状況を返し、解決済みのローカル素材だけを元のバイトで取得できる。これは保存時点の値であり、オートメーション適用後の状態は別途評価する。 TypeScriptでは project.inspectProductionDeviceChain(channelId)、Pythonでは project.inspect_production_device_chain(channel_id) を使う。

両方のSDKは、検査されたOSTFPのための読書のみホストインベンチャーを展示します。報告されたバージョンとオリジナルのZIPアイデンティティを含む地元の資産関連を解散した。ベースラインの落下予測証は、同じZIP上の両方のレポートを比較します。SDKのスイートは、外部の声明や無線資源が独立していることを確認する。

両方のSDKは、独立したCore 5.4 Comp出力速度編集で拡張チェックを確認します。編集された出力ノートに依存するには、レビューが必要です。拡張子は、リンクされた情報源と変更されていない情報源のみを参照し、Byte-for-Byte に保存されます。

OSTFP ノートの分割証明書は、Manifest 1.4.0 とCore 5.4.0 と地元の資産をカバーしています。両方のSDKは、分割ソースノートに現在の拡張依存を拒否し、独立した拡張と変わらない資産バイトでパッケージを再開します。組み合わせの生産 0.7.0 固定は、同伴がスコア消化器のみを変更することを確認し、マニフェスト消化器は両方の出力メンバーと一致し、生産資産の結合はまだ同じバイトを解決します。

共有コアスピード証人は、両SDKのプロジェクト移行、編集およびベースラインプロジェクションを通じて依存範囲を含む未知の未確認の拡張子のビット保存を確認します。

ベースライン落下予測の目撃者は、固定ベースラインプロジェクト、移住先住民計画、計画されたベースライン、および各選択した落下のレポートを発行します。両方のSDKがこれらの3つのアーカイブに対してチェックされました。Playbackは無効です。

プロジェクトコンフォーマンスチェックは、SDKのプレフライトAPIsを通じてベースライン例09、10、12を実行し、ブロックされたメンバーパスとソースバイトを正確にチェックします。例09はまた、明確な再生性ファイル移行と正確な歴史回復を確認します。例10と12はまた、明確なアーカイブの移行と正確な回復を確認します。SDKのスイートは、正確に回復した例12アーカイブを使用して、移住した歴史的な候補者のスナップショットに対して新鮮なリクエストを確認します。アクティブ・ジェネレーション・結果証明書の再発は、この確認された道の外に残ります。

## Core歌詞・歌唱参照

TypeScript・PythonのCore参照検査は5.4.0、6.0.0-draft.1、候補6.0.0のローカル歌詞・Voice・VocalPerformanceを対象にする。Special Tracksを持たない入力でも宣言順の文書・Voice IDと原本を返す。歌詞内容の変換や歌唱合成は別操作とする。 [APIリファレンス](../sdk/API_REFERENCE.md)

候補OSTFPの既存Audio Comp選択はTypeScriptとPythonで保存できる。選択解除、既存出力のミュート、Productionハッシュの更新をソースSDKで確認済み。付随文書を持つパッケージの編集とRender生成は未対応。

[オフラインのパラメトリックEQ](../sdk/portable-dsp/README.md#parametric-eq-wav) · モノラルとステレオのPCM16・PCM24に対応。32ビット容器の24ビット音声は3バイト詰めで保存します。メタデータの複製とリアルタイム制御は対象外です。

単体C++例は48 kHzで2組の固定8バンドEQをクロスフェードします。公開SDKとC ABIに変更はありません。

単体C++例は48 kHzで固定設定のステレオディレイとピンポンディレイを処理します。テンポの自動追従とプラグイン化は対象外です。

C++のディレイ例は固定テンポで通常音符、付点音符、三連符に対応します。ホストのクロックやテンポマップは読みません。

単体テープディレイ例は左右共通のワウとフラッター、飽和処理、ローパスフィルターを組み合わせ、フィードバックと混合比を調整できます。固定テンポの実行例で、特定の実機の再現性は評価していません。

単体ステレオコーラス例は生成した和音を48 kHzで処理し、揺れの速さ、深さ、左右の位相差、混合比を指定できます。外部音声の入力とホストの自動制御は未対応です。

C++のフランジャー例は生成した和音に正負のフィードバックと2.5ミリ秒を中心とする可変遅延を適用します。外部WAV入力とホストの自動制御は未対応です。

単体C++のフェイザー例は生成した和音を2・4・6・8段のオールパスフィルターで処理し、正負のフィードバックを指定できます。外部WAV入力とホストの自動制御は未対応です。

トレモロとオートパンは生成した和音を正弦波または三角波で変調します。固定周波数と固定テンポに対応し、ホスト同期と外部WAV入力は未対応です。

48 kHzのC++例はルームとホールの初期反射の時刻と残響の減衰を調節し、生成したフレーズやインパルスを処理します。外部WAV入力とホスト連携は未対応です。

48 kHzのC++プレート例は生成したフレーズとインパルスを左右のオールパスフィルターで拡散します。外部入力と実機の再現は対象外です。

Pythonのオフライン例はC ABI 1を使い、PCM WAVにソフトクリップ、ハードクリップ、非対称クリップを適用します。リアルタイムのホスト連携は未対応です。

Pythonのオフライン例で符号付き量子化とサンプル保持を組み合わせ、WAVの時間軸を保ちます。ネイティブABIとリアルタイムのホスト連携は対象外です。

PythonのダイナミックEQ例はC ABI 1を使い、左右の実効値を基準に1帯域を連動して抑えます。ホストの自動制御と先読みは未対応です。

PythonのWAV例はC ABI 1で3帯域独立のステレオ連動ピーク圧縮とFIR分割の遅延補正を行います。ホストの自動制御は未対応です。

Python のオフライン PCM16/24 WAV 例で左右連動の Noise Gate と下方 Expander に対応した。C ABI の変更はなく、ホストのオートメーションは対象外。

Python のオフライン De-esser は C ABI 1 の FIR とディレイを使い、左右連動で帯域を抑え、取り除いた音だけを書き出せる。

Python のオフライン Transient Shaper は左右連動で立ち上がりと余韻を調整し、クリッピング時は書き出しを中止する。C ABI の変更はない。

Python のオフライン Ducker は同期したサイドチェインWAVの入力処理を再利用し、一定量の減衰と再検出による保持時間の延長に対応した。C ABI の変更はない。

Python のオフライン Stereo Imager は C ABI 1 の FIR とディレイで遅延を補正し、2帯域のステレオ幅を調整する。

Python のオフライン Auto Pan は固定Hzまたは固定BPMでモノラルとステレオのWAVをステレオ出力する。片側だけの音も反対側へ移動できる。

Python のオフライン Auto Wah は左右共通の音量検出でバンドパスフィルターの中心周波数を上下に動かす。C ABI の変更はない。

Python のオフライン Ring Modulator は正弦波または同期したWAVで変調し、原音と混ぜられる。オーバーサンプリングは未対応で、C ABI の変更はない。

Python のオフライン Frequency Shifter は C ABI 1 の FIR とディレイを使い、モノラルまたはステレオのWAVの各成分を一定のHz数だけ移動する。

Python のオフライン Vocoder は C ABI 1 のバイクアッドで、同期したWAV間で18帯域の音量変化を左右連動で移す。

Python のオフライン Granular Delay は順方向または逆方向の粒を重ね、遅れのばらつきを左右で共有し、最大遅延分の余韻を書き出す。C ABI の変更はない。

オフラインの Spectral Freeze は C++17 の SpectrumAnalyzer と Python のWAV処理を組み合わせ、最大30秒間響きを持続させる。ABI の変更はない。

オフラインの Spectral Delay は C++17 と Python のWAV処理を組み合わせ、FFTで分けた3帯域に独立した遅延を設定する。ABI の変更はない。

オフラインの Shimmer Reverb は既存の48 kHzステレオホールに1オクターブ上げた音を送り、C++17 と Python でWAVを処理する。ABI の変更はない。

オフラインの Reverse Reverb は48 kHzのホールと Shimmer を再利用する。追加した先頭フレーム数を返し、元の長さを保つ設定にも対応する。ABI の変更はない。

## 2026-12-18 Keys 0.24.0

[Instrument DSP](../../../../sdk/instrument-dsp/README.md) · C++17 · Windows x64 · テスト合格。WAV 30件が一致。負荷計測18条件の一部で処理期限を超過。次はCPU時間を分けて測定します。

Portable DSPのoffline_reverb.hppは48 kHzの通常リバーブとReverse Reverb、残響のダッキング、v1設定の復元をオフラインで扱う。examples/reverb-consumerの構成後にctest --test-dir check -Vを実行する。実ホストは未検証。

## 2026-12-20 · Instrument DSP 0.25.0-rc.1

[独立した C++17 ソース](../../../../sdk/instrument-dsp/README.md) では INSTRUMENT_KEYS_FAST_SINE と次の例を追加しました。 [最小ホスト例](../../../../sdk/instrument-dsp/minimal_host.cpp). [Windows の検証結果](../sdk/instrument-dsp/FAST_SINE.ja.md) は連続再生12条件と消音 WASAPI 共有出力で確認。期限超過が残り、他 OS・DAW は未確認。内部発振器だけの変更で既存 API と図は同じです。

Portable DSP 2026.12.20-rc.1のReverbPlan.spaceでRoomとPlateを通常と逆方向に選択できる。C++アプリの再ビルドが必要。reverb-consumerで反射時刻とv1設定の復元を確認した。オフライン専用で実ホスト試験は未実施。

## 2026-12-20 · Instrument DSP KeysState 1

[状態交換と再生の検証記録](../sdk/instrument-dsp/STATE_TRANSFER.ja.md) の対象はC++17のスタンドアロンKeys 0.26.0-rc.1のソースです。有効化の前に識別情報と状態の読み戻しを照合します。 [独立コンシューマー](../../../../sdk/instrument-dsp/restore_consumer.cpp) そして、 [writer](../../../../sdk/instrument-dsp/save_host.cpp) には別々のローカルアダプターを使います。この試験はオフライン出力を検証します。任意のネイティブ状態とDAW対応は対象外です。Windowsの共有音声では処理期限超過が残っています。OSTFスキーマとTypeScript・Python APIに変更はなく、既存図は同じ公開範囲を示します。

[Keys 0.26.0-rc.1の公開検証](../../../releases/receipts/Keys-0.26.0-rc.1.json) は、Windows x64の独立ソースコンシューマー、オフライン音声の一致、拒否対照を検証しています。リアルタイム期限の保証と商用DAWでの確認は今後の課題です。

Portable DSP C ABI 1のoffline-reverb-v1で641dae018の48 kHzプラン6件を再現した。別途検証したC++ゲインとメーターは処理期限を保証しない。固定区間とライブ履歴はportable-dsp.loudness/1の44100 Hzと48000 Hzで検証した。

Portable DSP rc.5で8秒の無音後のラウドネス検出を44100 Hzと48000 Hzで確認した。C++利用側は再ビルドが必要。DAWの処理期限は未保証。

[キーの回復参照](../examples/sdk/keys-recovery/README.md#en) 公開鍵を消費します。 0.26.0-rc.1 アーカイブ, 明示的なフレームの位置と完全なイベント履歴を持ちます. すべての 36 オフライン ケースは、Windows x64 で渡しました。 SDKのエクスポートやパッケージの変更はありません。 SDK の既存の図は適用されません。 デバイスクロックの回復と期限の遵守が統一されています。

[エフェクトのホスト例](../examples/sdk/effects-host/README.md#ja)は導入済みのPortable DSP rc.5を使う。44.1 kHzと48 kHzでリセットとイベント欠落のオフライン試験を通過した。WASAPI共有出力は48 kHzで無音にした。実DAWと処理期限は未保証。

[キーデバイスクロック例](../../../../examples/sdk/keys-recovery/clock_recovery.cpp) Windows 11 x64 の独立した 0.26.0-rc.1 ホストを拡張します。 サイレント WASAPI は 48 kHz で、480 の DSP ブロックと 1440 のフレーム キューが、測定されたデバイス間隔の後にインメモリー参照にマッチした状態で再起動します。 既存の図は、固定されたオフラインケースを示しています。 完全な停電の持続期間、可聴出力および期限の承諾は統一され続けます。 SDK APIや配布変更はありません。

[エフェクト用ホストの時計](../examples/sdk/effects-host/README.md#ja)でPortable DSP rc.5利用時のIAudioClock位置とQPCを比較した。Windows共有出力のみ。SDK APIの変更はなく、DAWは未検証。

[キーはタイミングを再起動します](../examples/sdk/keys-recovery/README.md#restart-timing--windows-11-x64) キー0.26.0-rc.1に対する30個のサイレントウィンドウの試用版を着実に時計の観察を追加します。 ポーリング遅延は含まれます。 SDKのエクスポート、パッケージ変更、可聴性レイテンシー、期限の資格はありません。

[キーイベントの比較](../examples/sdk/keys-recovery/README.md#event-comparison) 同じキー0.26.0-rc.1の据え付け品に対して30の交互にサイレントWASAPIの組を測定して下さい。 既存のタイムライン図は、両方のウェイト戦略に適用されます。 SDKのエクスポートやパッケージの変更はありません。 再起動と可聴性のレイテンシーが統一された後、連続で補充されます。

[ステレオエコーの再開試験](../examples/sdk/effects-host/README.md#ja)でPortable DSP rc.5のゲイン、ディレイ、ラウドネスを組み合わせた。記録の検査5件が通過した。原音の連続性のみを確認し、実DAWと聴感は未検証。

[曲の時間を進めるエコー再開例](../examples/sdk/effects-host/README.md#ja)は導入済みのPortable DSP rc.5と明示した再開位置を使う。44.1 kHzと48 kHzで各8件の境界を検証した。SDK APIの変更はなく、DAWは未検証。

[キーの連続的な詰め物](../examples/sdk/keys-recovery/README.md#continuous-refill) 独立した 0.26.0-rc.1 ホストを拡張します。 再起動後、24 個のサイレント WASAPI の試用版がストリームエンドに達し、インメモリー出力が正確です。 48kHzで、通常のゼロパディング観測は1440フレームで2/566、2880で0/551であった。 SDKのエクスポート、パッケージ変更、可聴ドロップアウト、期限の資格はありません。

[フィードバックディレイ](../examples/sdk/effects-host/README.md#ja)は導入済みrc.5のDelayを使い、125 msで50%を戻す。末尾4周期を測定。PCM24試聴音はオフライン生成。実DAWの処理期限は未検証。

[キーはプロファイリングを補充します](../examples/sdk/keys-recovery/README.md#refill-cpu) イベントの待ち時間、注入された眠り、送信時間、サイクルおよび実行レベルの CPU をサイレント 0.26.0-rc.1 利用側に分離します。 1440-frame コントロールの 2 つの追加の空の観測では、キュー容量よりも長い待機が続きます。 スケジューラのみのアトリビューションと可聴性のレイテンシは未確認です。 SDKやパッケージの変更はありません。

[反復音のブロック処理](../examples/sdk/effects-host/README.md#ja)で512フレーム未満の端数を次回に引き継ぐ。再開時3回のピークは旧記録と一致。実DAWでの処理期限は未保証。

[キー待機位置](../examples/sdk/keys-recovery/README.md#wait-position) 1 枚のデバイスを追加し、クロックとキューの読み込みを独立したキー 0.26.0-rc.1 のコンシューマーにストリームします。 1つの空のキューはまだストリームの進捗を保留していた。 SDKのエクスポート、パッケージ変更、または無効なドロップアウト資格はありません。

[連続再生試験](../examples/sdk/effects-host/README.md#ja)で通知待ち、取得、DSP、返却を分けて計測。容量ごとに無音で1回ずつ実施。実DAWと聴感上の音切れは未検証。

[キーは観察を再起動します](../examples/sdk/keys-recovery/README.md#startup) ブラケットの開始および独立した0.26.0-rc.1の利用側の最初のでき事の待ち。 1 つのポスト スタートの読書は 1440 のストリーム フレームの 662 が付いている 0 のパディングを elapsed 示しました。 無声タイミングの証拠だけ。 SDK API やパッケージの変更はありません。

[フィードバックディレイの交互試験](../examples/sdk/effects-host/README.md#ja)で6件の実容量と測定順序を照合。実DAWの処理期限は未保証。

[キーの早期補充](../examples/sdk/keys-recovery/README.md#early-refill) 通知を待ち受けるオプションの事前リクエストの送信を比較します。 8つの通常の充填試験の1つは、スペースを持っていた。 遅延チェックで5つの空の最初の投稿が既に空になりました。 サイレントホストの例のみ。 デフォルト、SDK のエクスポート、またはパッケージの変更はありません。

[反復音のCPU診断](../examples/sdk/effects-host/README.md#ja)は計測付きの記録を通常の交互試験と分離。OS待機時間は未特定で実DAW未検証。

[キー デバイスフレーム ペア](../examples/sdk/keys-recovery/README.md#frame-pairs) 独立した0.26.0-rc.1ホストにサイレントウィンドウのタイミングの比較を追加します。 32 組の 4 組の一致させた装置先立って、列のパディングおよび再開フレーム。 1つの不完全な操業は除外されました。 SDK、パッケージ、デフォルト変更はありません。

[反復音の処理別測定](../examples/sdk/effects-host/README.md#ja)でゲイン適用後の波形、反復音、メーター履歴を5回の順序変更で照合。実機の処理期限は判定しない。

[キー オフライン キュー リプレイ](../examples/sdk/keys-recovery/README.md#queue-replay) キー0.26.0-rc.1に対する2つの独立したホストポリシーの同一の記録された取り外しを使用します。 両者は、参照波形を30の履歴に合わせた。 追加の需要はモデル化されます。 SDK、デフォルト、または配布変更はありません。

[メーター入力と読み出し](../examples/sdk/effects-host/README.md#ja)は44.1 kHzの合成分割と48 kHzの実測分割を使用。状態コピーはオフライン限定。実DAW未検証。

[鍵がタイムリーにリプレイを補充](../examples/sdk/keys-recovery/README.md#timed-replay) バッファ取得直前のキューを、エラーの推定値からすぐにチェックします。 6つのdeliberateの屋台の5つは肯定的なパディングを枯渇しました。 普通の575本に変遷が見られなかった。 無声参照のホストだけ。 SDKや配布変更はありません。

[Ping Pong Delay](../examples/sdk/effects-host/README.md#ja)はオフラインでPCM24比較音を生成し、無音、出力停止、残響のメーター負荷を測定。実DAW未検証。

[Keys WASAPIハンドオフ](../examples/sdk/keys-recovery/README.md#handoff) 独立した0.26.0-rc.1の利用側に別々に緩衝獲得、ステレオの絡み、無声解放を測定して下さい。 全111111ハンドオフは、パケットの有効期間を満たします。 ソースメモリーのみチェックします。 SDKやパッケージの変更はありません。

[Ping Pong Delayのシーク](../examples/sdk/effects-host/README.md#ja)は停止中に原音とゲイン変更を再処理し、後退時は曲頭から復元する。実DAWの処理期限は未検証。

[キーは、ハンドオフを維持しました](../examples/sdk/keys-recovery/README.md#sustained) エンジンをリセットすることなく、0.26.0-rc.1参照コンシューマーを11 MIDIフレーズに拡張します。 全 12732 個のサイレントリリースが 1 ms 未満となりました。 通常の480フレームのレンダリング間隔は、取得前にゼロパディングで28.5481 msに達しました。 CPUアトリビューション、不正なドロップアウト資格、SDK、パッケージ変更はありません。

[Ping Pong Delayのループ](../examples/sdk/effects-host/README.md#ja)は原音だけを折り返す。PCM24のオフライン比較用。クロスフェードなし、実DAW未検証。

<a id="2026-12-21--keys-render-interval-replayexamplessdkkeys-recoveryreadmemdrender-cycles"></a>
### 2026-12-21 · [キー レンダー インターバル リプレイ](../examples/sdk/keys-recovery/README.md#render-cycles)

参照ホストのみ、器械-dsp-v0.26.0-rc.1。 Windows 11 x64フィクスチャーは、127フレームのオフラインコントロールから48 kHzで480フレームのレンダリングを比較します。 2025 個の繰り返しブロックは 10 ms を満たしています。 8 サイレント WASAPI は 3 つのレイト レンダーを他の場所で示しました。 2 つは通常のキューを排出します。 スレッドサイクルは、各対応のp99以下にとどまります。 スケジューラアトリビューションと可聴出力は未検証のままです。 SDKのエクスポート、音声変更、ホスト認証は行いません。

[ループ中のゲイン変更](../examples/sdk/effects-host/README.md#ja)は入力にのみ適用し、既存の反復音は元のゲインを保持する。オフライン比較限定。

<a id="2026-12-21--keys-scheduler-windowsexamplessdkkeys-recoveryreadmemdscheduler"></a>
### 2026-12-21 · [キースケジューラウィンドウ](../examples/sdk/keys-recovery/README.md#scheduler)

ウィンドウズ 11 x64 参照だけ、器械dsp-v0.26.0-rc.1。 ホストは48 kHzのQPCのレンダリングの窓を記録しました。 6 480 のフレームの詰め物は 10 ms を超過しました。 ETWアクセスが拒否された(5)なので、スイッチの相関は合成カバレッジのみです。 SDKのエクスポート、CPUアトリビューション、DAWの資格はありません。

[ゲイン変更の中断](../examples/sdk/effects-host/README.md#ja)は直前のゲインから次の変化を開始し、既存の反復音を保持する。オフライン比較限定。

<a id="keys-thread-cpu-accountingexamplessdkkeys-recoveryreadmemdcpu-batch"></a>
### [キースレッド CPU 会計](../examples/sdk/keys-recovery/README.md#cpu-batch)

Windows 11 x64参照のホスト、器械dsp-v0.26.0-rc.1。 6 遅い 48 kHz の位置はオフラインで再生しました。 GetThreadTimes は、すべての 240 個体 480 フレームのレンダーに対してゼロを返します。 15.625 ms の複数の CPU のデルタを観察しました。 CPU とスケジューラが独立した証拠を必要としているのを待ちます。 SDK のエクスポートや DAW の資格はありません。

<a id="keys-consecutive-restartsexamplessdkkeys-recoveryreadmemdrestarts"></a>
### [Keys の連続した再起動](../examples/sdk/keys-recovery/README.md#restarts)

ウィンドウズ 11 x64 · 機器-dsp-v0.26.0-rc.1 ・ 48 kHz ステレオ ・ 480 フレーム. 4つの空のキューの回復ごとの1つのプレーヤー。 サイレントWASAPIは、全138240フレームのソース比較を通過した。 64の回復から開始までの間隔の7つは検証を含む10のmsを超過しました。 可聴出力または外部DAW証拠はありません。

<a id="keys-restart-stage-timingexamplessdkkeys-recoveryreadmemdrestart-stages"></a>
### [キーはステージのタイミングを再起動します](../examples/sdk/keys-recovery/README.md#restart-stages)

Windows 11 x64の器械dsp-v0.26.0-rc.1、48のkHzのステレオ、480フレーム。 8つのサイレントWASAPIキャプチャ。 スタートは10ms以上の256の回復のすべての35で10の測定段階の最長でした。 経過した時間は、スケジューラの待ち時間や可聴な遅延を識別しません。 成功した再試行の前に1つの別々のレガシーギャップチェックが失敗しました。

<a id="keys-running-refillexamplessdkkeys-recoveryreadmemdrefill-pairs"></a>
### [鍵の実行の詰め替え](../examples/sdk/keys-recovery/README.md#refill-pairs)

ウィンドウズ 11 x64, instrument-dsp-v0.26.0-rc.1, 48 kHz ステレオ, 480 フレーム. 3つの完全な無声比較、4つは、 8192-frame ギャップガードガード. 連続した詰め物は超過しました 10 ms の 8/96 ケース対症 56/96 停止を含む再起動で. 初めての観察された進歩が上回る 10 確認から ms. 可聴性または third-party ホスト資格。

<a id="keys-stopped-long-gap-recoveryexamplessdkkeys-recoveryreadmemdlong-gap"></a>
### [キーは長ギャップの回復を停止しました](../examples/sdk/keys-recovery/README.md#long-gap)

ウィンドウズ 11 x64 参照のホスト、器械 Dsp-v0.26.0-rc.1、48 kHz のステレオ、480 フレーム。 中断された制御スレッドは、プライベートプレーヤーで最大4つのバインドされたチャンクを再生します。 オフラインケースとロールバックチェックが渡されます。 全24個のサイレントWASAPIの試用版が保存されたステレオソースにマッチしました。 8ミリの回復は10ミリ秒を超えました。 SDK および実行完了制限は変更されません。

<a id="keys-c-abi-1sdkinstrument-dspc-apireadmemd"></a>
### [キーC ABI 1](../sdk/instrument-dsp/c-api/README.md)

独立したソース候補 0.27.0-rc.1, 既存の KeysState アイデンティティ 0.26.0-rc.1. 6つの輸出されたC機能、ステレオの平面の出力、 block-relative MIDI. MSVC 2022 ウィンドウズ 11 x64 絶縁 C11 ホスト. オフラインの正確な再生と2つのサイレント WASAPI 渡されたサンプル比較を実行して下さい. の 1 つ 300 480-frame 投稿が上回る 10 ミリ秒. 外部リンク DAWs ほかのプラットフォームは未確認のままです。

<a id="keys-continuous-c11-consumerexamplessdkkeys-c-hostreadmemd"></a>
### [キーの連続的なC11の利用側](../examples/sdk/keys-c-host/README.md)

Windows 11 x64の器械dsp 0.27.0-rc.1 C ABI 1. 参照ホストは、変数リクエストを最大512フレームにスライスし、処理前に無効なイベント密度を拒否します。 18秒のサイレントWASAPIは、48kHzでオフライン制御と一致しました。 1794 の 1 つの 480 フレームのレンダリングは 10 ms を超過しました。 897 のライブ 960 フレームのレンダーが 20 ms を超えることはありません。 インストールした DLL と ABI のエクスポートは変更されません。

<a id="keys-0270-stable-scopesdkinstrument-dspc-apistabilitymd"></a>
### [キー 0.27.0 の安定した規模](../sdk/instrument-dsp/c-api/STABILITY.md)

Windows x64 C ABI 1 は、6 つのコール、ブロック、MIDI のセマンティック、エラー値、KeysState 1 の復元を既存の ID に保存します。 再構築された DLL で渡される C の前で実行可能。 主要なSDKのエクスポートは変更されません。 サイレント WASAPI の 2 つの空の観測は、継続保証を除外します。 デバイスのタイミング、C++ オブジェクトのレイアウトと DAW の統合は、この契約の外にあります。

[メロディの表記](../examples/sdk/notation-melody/stable.md#melody) ・8面の格子に4/4の1つの声。 関係および残りと作成し、取り替え、そして再開して下さい。 TypeScript と Python、Windows x64、159 の場合。

[延長表記](../examples/sdk/notation-melody/voices.md#voices) ・1人1人2人まで、声2人まで8本ずつ。 メーターの変更、ピックアップ、ドットされたリズム、トリプレットおよびキヌプレット。 TypeScript と Python、Windows x64、72 の場合。

[安定したオフラインシリアルDSP](../examples/sdk/serial-dsp/stable.md#serial) · TypeScript と Python · ポータブル DSP 1.0.0 をリセット、モノ/ステレオ オフラインから。 Windows x64、SDK 1.1.27、開発ビルド、各50件。 ネイティブ ABI およびリアルタイム ホストは除外されます。

<a id="managed-project-sync"></a>
### マネージド・プロジェクト・シンク

Python開発プレビュー [ostf_sdk.project_sync](../sdk/python/README.md#managed-project-sync-preview) スコープされた背景のリフレッシュと1つのメモリ内Undo/RedoレベルのためのProjectSession、ProjectViewおよびサブスクリプションを公開します。 [インストールされたホストとJSの再生](../examples/sdk/tools-editing/README.md#managed-project-sync). 持続性および独立した DAWs 別のまま。

<a id="stored-project-sync"></a>
### ストアド・プロジェクト・シンク

Python開発プレビュー [StoredProjectSession](../sdk/python/README.md#stored-project-sync-preview) 条件付き SQLite は、ProjectSession にリロードを保存し、確認したリロードを追加します。 [2つの接続と失われた応答](../examples/sdk/tools-editing/README.md#stored-project-sync). 自動マージ、未保存の編集または独立したDAW検証のプロセスクラッシュの回復はありません。

[Chord and scale analysis / コード・スケール解析](../sdk/theory/planning.md) ・独立系 0.3.0-rc.1. Windows x64 C++17 スコープフィット、Node 24.19.0 シーケンス計画、JCE 9.0.5 JavaScript ホストチェック。 Python SDK 1.1.28 は、リビジョン 1 の追加を受け付け、ストール入力を拒否します。 集合重量は主催者から供給されます。 変更を追跡することは提案を残します。 完全なエディタの交換、保存およびundoは開きます。


[息の層](../examples/sdk/offline-singing/breath-layer.md) · 6fa7fc501 +ローカル編集、Windows x64 CPython 3.12.14を開発します。 sdk/python/src/ostf_sdk /_breath.py内部と例/sdk・offline-sing/inhale_preview.py。 check_inhale _preview.ピーと check_breast_layer.py が渡しました。 193 ms は-40 dBFS、エネルギーセントロイド 1.96msにマッチしました。 オフラインのみ。 次に、ネイティブで用意された呼吸再生を検証します。 リリースなし。


[オフラインワーカー入力](../examples/sdk/offline-singing/clap/worker-input.md) ・6fa7fc501 + ローカルソース、Windows x64 CPython 3.12.14 を開発します。例/sdk/offline-singing/clap/render_voice.py を check_render_breaths.py 経由して、分離されたインタープリターを使用して拡張およびコンパクトなワイドを渡しました。 48 kHz OSTFPCM1 フレーム [6000,84000)、inhale/exhale, mute, ドライボイス保存, 第二の音声変更, 探す, 重複拒否, 不定時IPA/カナの等価と3つのノートホールド. リファレンスワーカーのみ。 商用ホスト、ネイティブ MIDI、リスニング、タイミング保証はありません。 次に、ホストニュートラルの準備済みの再生とリアルタイムイベントハンドオフを検証します。


[準備されたボーカル MIDI](../examples/sdk/offline-singing/clap/vocal-player.md) · 6fa7fc501 +ローカル編集を開発します。 Windows x64 LLVM-MinGW クラング 23.1.6 C++17. 44100/48000/96000 Hz 同一ブロック 1/257/512. オフセット、焼戻し空気抑制、MIDI 1.0 ノートオン/オフピッチ、曲げ、CC11/120/123 を参照してください。 参照再生のみ。 ネイティブDAW、リアルタイムの期限、リスニング、またはライブ合成テストはありません。 次は、保存されたオンセットとリリースで持続したボイスループを検証します。


[ヴォーウェル・サステイナブルとCC64](../examples/sdk/offline-singing/clap/vocal-player.md) ・6fa7fc501+ローカル変更を開発 Windowsのx64チャン23.1.6 C++17例/sdk/offline-sing/clap/vocal_player.hppのVocalSample:::check_vocal_ player.cppによってテストされたサスペンド44100/48000/96000 Hzの延長Futt.ostfの鉛。 ブロック1/257/512およびペダル解放は一致しました。 48 kHz のソース攻撃と後傷終了マッチ。480 フレームオーバーラップ RMS 差 0.309139 から 0.078342、選択したフレーム 16138。 1つのWAVのオーディションはまだ循環的および合成物。 ホストは、母音の境界を選択します。 ライブホスト、コールバック期限、または定式保証はありません。 次回は、チェックされたホストのphonemeのタイミングから、安全なサステイナ地域を導き出します。


[自動溶接ホールド](../examples/sdk/offline-singing/clap/vocal-player.md) · 6fa7fc501 +ローカルの変更を開発します。例/sdk/offline-sing/clap/render_voice.py --stain-plan to vocal_player.hpp は、check_sustain_worker.py と check_vocal_player。cpp を通じて、Vowel を持続させます。 Windows x64 CPython 3.12.14 と LLVM-MinGW のクランング 23.1.6. のデュエット.ostf の拡張/コンパクトワイド, 44100/48000/96000 Hz, 1/257/512 と CC64. プロファイルごとの6つのストールインプットチェック。 単一の完全なノートだけ、ライブホスト無し。 1つの延長WAVのオーディションはまだ循環的です。 次は、自動サステナブルによるプレロールとリリースの呼吸の配置を検証します。


[オプションの事前ロール](../examples/sdk/offline-singing/clap/vocal-player.md) · 6fa7fc501 +ローカルの変更を開発します。例/sdk/offline-sing/clap/render_voice.py ボーカルサステーパー/ボイススタートフレームと check_sustain_worker.py check_vocal_player.cpp への check_attack. ウィンドウズx64 CPython 3.12.14 チャン 23.1.6 拡張/コンパクトワイド 44100/48000/96000 Hz. 15000 ソースフレーム スキップ, 2 s ドライ 違い <1e-6、CC64 の取消しおよび取り替えのキー、exhale を含む正確な 48 kHz 解放。 DAW、リスニング、期限テストはありません。 次に、同じキーイベントをオーバーラップします。


[繰り返しキー](../examples/sdk/offline-singing/clap/vocal-player.md) ・6fa7fc501+ローカルの変更を開発します。例/sdk/offline-sing/clap/vocal_player.hpp VocalEvent.noteId、check_vocal_ player.cpp checkNoteIds via check_sustain_worker.py. x64 のクランング 23.1.6 CPython 3.12.14 拡張/コンパクト全体で息なし、44100/48000/96000 Hz、1/257/512 フレーム。 ペダルで同じキーをオフにし、ゼロレベルは、制御するために同じPCMを与えます。 1つの声/チャネル、不安定なMIDIのあいまい。 DAWや期限テストはありません。 次は、異なる攻撃でサイラブルの隣接していることを確認します。


[シラブル参加](../examples/sdk/offline-singing/clap/vocal-player.md) ・6fa7fc501+ローカルの変更を開発します。例/sdk/offline-sing/clap/vocal_player.hpp VocalEvent.join、check_vocal_ player.cpp checkJoin、check_sustain_worker.py。 Windowsのx64は23.1.6 Cpython 3.12.14延長/compact-wide、saを別に準備しました。 44100/48000/96000のHz、132/144/288の出力フレームの線形重複、間違い <1e-6、同一の分裂1/257/512。 聴くこと、DAWか期限テスト無し。 次のテストはピッチおよび積み込みのスケジューリングを変えます。


[攻撃配置](../examples/sdk/offline-singing/clap/vocal-player.md) ・6fa7fc501+ローカルの変更を開発します。例/sdk/offline-sing/clap/vocal_player.hpp VocalPlayer.planAttack、check_vocal_ player.cpp checkPlacement via check_sustain_worker.py. Windows x64 は 23.1.6 CPython 3.12.14 拡張/compact-wide sa を se に、MIDI 57/64/72/81 は 0/+0.5 を一定に曲げます。 最高の配置の間違い 0.5/0.481336/0.404177 のフレーム 44100/48000/96000 Hz の同じ 257 フレームは分けます。 ライブホストやリスニングだけをスケジューリングする。 ピックアップ時のベンドの変更を処理します。


[段付きベンド](../examples/sdk/offline-singing/clap/vocal-player.md) ・6fa7fc501+ローカルの変更を開発します。例/sdk/offline-sing/clap/vocal_player.hpp planBentAttackとcheck_vocal_ player.cpp checkBentPickup via check_sustain_worker.py. Windowsのx64は23.1.6 Cpython 3.12.14延長/compact-wide、saをseの主72ステップされたくま、半分フレーム内の44100/48000/96000のHz、同じ1/257/512 PCMの内の。 継続的な補間やライブホストはありません。 次のテスト句のスケジューリング。


[フレーズ再生](../examples/sdk/offline-singing/clap/vocal-player.md) ・6fa7fc501 + ローカルの変更を開発します。例/sdk/offline-sing/clap/vocal_phrase.hpp VocalPhrase、check_vocal_player.cpp checkPhrase via check_sustain_worker.py. Windowsのx64は23.1.6 CPython 3.12.14の延長/compact-wideのsa/se/sa、ホスト120から60 bpm、残り、44100/48000/96000のHz。 マニュアルイベントPCM、257/512の分割と6の検索結果。 単一チャネルは60sまでのサンプル、労働者の再生準備しました。 DAW やリスニングなし。 次に、複数の同期レーンを確認します。


[同期ステム](../examples/sdk/offline-singing/clap/vocal-player.md) ・6fa7fc501+ローカルの変更を開発します。例/sdk/offline-sing/clap/vocal_phrase.hpp VocalEnsemble と check_vocal_player.cpp checkCheck_sustain_worker.py を経由してアンサンブルします。 Windowsのx64クランング23.1.6 CPython 3.12.14デュエット.ostfリード/ローワー拡張およびコンパクトなワイドスワップ。 44100/48000/96000 Hz 257 / 512フレームと3は、分離PCMと一致します。 準備された2つの茎だけ。 パブリックライブエンジン、DAW、期限テストはありません。 次回は、不当なテキストと音声素材の互換性をカバーします。


[混合されたphonemeのタイミング](../examples/sdk/offline-singing/clap/worker-input.md) ・6fa7fc501+ローカルの変更を開発します。例/sdk/offline-sing/clap/render_voice.py --fill-untimed、check_mixed_timing.py、check_render_breaths.py。 ウィンドウズ x64 C.Python 3.12.14 拡張/コンパクトワイド。 マニュアルsaプラス劣ったseは、明示的にOSTFPCM1と一致します。 全欠席ユニットのみ。 ライブMIDIやリスニングは不要。 次に、音声素材の互換性を比較します。


[WAV登録](../examples/sdk/offline-singing/clap/vocal-player.md) · 6fa7fc501 +ローカルの変更を開発して下さい。例/sdk/offline-sing/clap/recorded_voice.py prepare_recording、check_recorded/voice.piおよびcheck_vocal_player.cpp checkRecording。 Windowsのx64 CPython 3.12.14は23.1.6モノラルPCM16 44100/48000 Hzへの44100/48000/96000 Hzを運びます。 合成フィクスチャのみ、ソースレート、ホールド、リリースごとに11の拒否。 エイリアスは、インポート、ピッチ検出、シンガー等価またはDAW検証を行わない。 次に、ホスト認証されたサンプルマーカーを検証します。


[登録されたエイリアス](../examples/sdk/offline-singing/clap/vocal-player.md) ・6fa7fc501 + ローカルの変更を開発します。例/sdk/offline-sing/clap/recorded_alias.py prepare_alias を check_recorded\_voice.py と check_vocal_player.cpp 経由で作成します。 Windows x64 C.Python 3.12.14 チャング 23.1.6. 単一カナサ、UTF-8 BOMおよびCP932の肯定的な/負の締切り、総合的な44100/48000への44100/48,000/96000のHz。 正確な直接PCM、入力率ごとの11のaliasの拒否。 実質の銀行、非ゼロ プレタランスか重複無し、ピッチの検出かDAWテスト無し。 次に、明示的なオンセットと重複マーカーを確認します。


[記録されたタイミング](../examples/sdk/offline-singing/clap/vocal-player.md) · 6fa7fc501 + ローカルの変更を開発します。例/sdk/offline-sing/clap/recorded_alias.py prepare_timed_alias、vocal_player.hpp VocalEvent.overlap via check_recorded/voice.py and check_vocal_ player.cpp checkMarker. Windows x64 C.Python 3.12.14 チャング 23.1.6. 総合的なWAV 44100/48000への44100/48000/96000のHzのキー69/81のプレタランス40のmsおよび重複10のmsのPCMの間違いと12の結合します <1e-6 と真のミッドジョイントのシーク。 check_sustain_worker.py が渡しました。 負の重複、実際の銀行、ライブホスト、またはリスニングはありません。 ピッチの推定値を検証します。


[記録されたピッチ](../examples/sdk/offline-singing/clap/vocal-player.md) · 6fa7fc501 +ローカルの変更を開発します。例/sdk/offline-sing/clap/recorded_voice.py オプションのroot=None、ボーカル_player.hpp prepareTuned、check_recorded\_voices.py、check_vocal_player。cpp checkTuning。 Windowsのx64 CPython 3.12.14は23.1.6. 20の安定した合成信号44100/48000 Hzの82.41から659.25 Hzの上で、円形にされた最悪の0.656のcents。 432 HzへのMIDI 69は44100/48,000/96000 Hzの440.005 Hzを測定しました。 check_sustain_worker.pyは渡しました。 録音された歌手、定形保存、ライブホストテストはありません。 次は、定形保存を検証します。


[ステディ・ヴォーウェルの転写](../examples/sdk/offline-singing/clap/vocal-player.md) ・6fa7fc501+ローカルの変更を開発します。例/sdk/offline-sing/clap/recorded_voice.py retune_vowel、check_retune.py、check_vocal_player.cpp checkRetuned。 Windows x64 C.Python 3.12.14 チャング 23.1.6. 2つの総合的な調和的な封筒、44100/48000のHzの源、MIDI 52から47/57。 2バンドピークエラーの合計が8の場合のレート変更よりも低い。 44100/48000/96000 Hzは、ホールド、リリース、および厳密に検索します。 check_recorded_voice.pyが渡しました。 実際の歌手、リスニング、ダイナミックピッチ、ライブホストの検証はありません。 次に記録された母音の遷移を検証します。


[記録されたピッチ](../examples/sdk/offline-singing/clap/vocal-player.md) ・6fa7fc501+ローカルの変更を開発します。例/sdk/offline-sing/clap/recorded_voice.py prepare_score_note、check_recorded\_curve.py、check_vocal_player.cpp checkCurve。 ウィンドウズx64 CPython 3.12.14 チャン 23.1.6. デュエット.ostf バリアント 120～60 bpm, 44100/48000 ソース, リニア/ステップ ケースあたり 5 サンプル <安定した合成の入力の0.2セントの間違い。 44100/48000/96000のプレーバック、2は攻撃の後で捜します <1e-6. check_recorded_voice.py と check_retune.py が渡されました。 正確な適合だけ。 歌手やライブDAWテストはありません。 次は時間を調整します。


[航海期間](../examples/sdk/offline-singing/clap/vocal-player.md) ・6fa7fc501+ローカルの変更を開発します。例/sdk/offline-sing/clap/recorded_voice.py prepare_score_note fit_vowel、vocal_player.hpp check_recorded/curve.py と check_vocal_ player.cpp checkCurve を経由してPacket を検索します。 Windows x64 C.Python 3.12.14 チャング 23.1.6. 総合的なCV 44100/48000の入力、テンポ120への240/80/40/24の線形/ステップ/カーブ無し、24は0.5-2xに合います。 4つのピッチはそれぞれ、最悪の調査します <1.36 cents。 44100/48000/96000 のプレーバック、2 はランプの後で捜します <1e-6. check_retune.py, check_recorded_voice.py と check_sustain_worker.py が渡されました。 実際の歌手やライブホストはありません。 次回は、付属のメモにご参加ください。


[記録された句の労働者](../examples/sdk/offline-singing/clap/vocal-player.md) · 6fa7fc501 +ローカルの変更を開発します。例/sdk/offline-sing/clap/recorded_voice.py prepare_score_phrase、render_voice。py --recording、check_recorded/phrase.py、check_vocal_player.cpp checkCurve。 Windows x64 C.Python 3.12.14 チャング 23.1.6. 総合的なsa/se/so 44100/48000 Hzの入力、144フレームの結合、無声残り、CLIの十分におよび320フレームの窓のマッチ、階段スコアおよび地図は拒絶しました。44100/48000/96000のプレーバック、5はランプの後で捜します <1e-6. check_recorded_curve.py が渡されました。 有効期限のみ。 録音された歌手かDAWテスト無し。 呼吸と表情を繋いでいきます。


[記録されたフレーズの呼吸](../examples/sdk/offline-singing/clap/vocal-player.md) ・6fa7fc501+ローカルの変更を開発します。例/sdk/offline-sing/clap/breath_placement.py は render_voice.py と record_voices.py prepare_score_phrase によって共有されます。 Windows x64 CPython 3.12.14. check_recorded_phrase.py 合成WAV 44100/48000 Hz, explicit 2 の吸入と 1 の呼出し, 変更されていない歌バイト範囲, 162000 フレームから 6000, CLI 2400-frame crop 正確, 3 件の衝突率で拒否. 実際の歌手、聴いたり、DAW をしたりしません。 次は式制御を検証します。


[記録されたピッチの意図](../examples/sdk/offline-singing/clap/vocal-player.md) · 6fa7fc501 +ローカルの変更を開発して下さい。例/sdk/offline-sing/clap/recorded_delivery.py は記録された_voice.py および render_voices.py --recordings を通しました。 Windowsのx64 CPython 3.12.14 check_recorded_delivery.py 48 kHz合成WAV、44プローブ、スクープ/フォール、テンポ変更、CLIパリティ、ネイティブがランプ、7つの入力拒否と2つのマスク効果チェックの後を探します。 リファレンスワーカーのみ。 DAWやリスニングテストはありません。 次のカバーアクセントと式カーブ。


[録音された声のアクセント](../examples/sdk/offline-singing/clap/vocal-player.md) ・6fa7fc501 + ローカルの変更を生成します。例/sdk/offline-sing/clap/recorded_delivery.py は、記録_voice.py -- render_voices.py --recordings を経由して_accents を適用します。 Windows x64 CPython 3.12.14 check_recorded_delivery.py 48 kHzの合成WAV、ピッチとCLIのparity、限られたヘッドルーム、変更されていない呼吸およびconsonant、5-15 ms 1.167/1.334のRMSの比率のアクセント。 DAW、ライブ合成、リスニングテストはありません。 次の式カーブ。


[記録された動的](../examples/sdk/offline-singing/clap/vocal-player.md) ・6fa7fc501+ローカルの変更を開発します。例/sdk/offline-sing/clap/recorded_dynamics.py via render_voice.py --recordings. Windows x64 CPython 3.12.14 チェック_recorded_delivery.py 合成 48 kHz WAV、3 x 39000 ノートオーバーライド、フォールバック、テンポ分割、変更されていない別の息、CLI のparity および 8 個の rejection の正確なサンプル。 ダイナミックスのみ。 ライブ合成、DAW、リスニングテストはありません。 次は、他の式パラメータ。


[請求書の配達深さ](../examples/sdk/offline-singing/clap/vocal-player.md) ・6fa7fc501 +ローカルの変更を開発します。例/sdk/offline-sing/clap/render_voice.py 録画フレーズ/2 配信記録_voices.py と record_delivery.py を経由して。 Windows x64 CPython 3.12.14 チェック_recorded_delivery.py 合成 48 kHz WAV. オフライン 0/0.5/1, /1 PCM の並み, 6 個のマップ拒否. DAW、ライブパラメーターのランプやリスニングテストはありません。 次に、ライブ配信の変更を検証します。


[準備されたボーカルの取り替え](../examples/sdk/offline-singing/clap/vocal-player.md) ・6fa7fc501+ローカルの変更を開発します。例/sdk/offline-sing/clap/vocal_player.hpp VocalPlayer::replacePacket。 Windowsのx64 C++17クラン++とCPythonチェック_recorded_delivery.py + check_vocal_player.cpp --replace. 準備された合成WAV配達Depth 0か0.5から1、44.1/48/96 kHzの15 ms、1/257/512フレーム ブロック、フェードの後の一致の行先。 ライブ合成、DAW負荷、リスニングテストはありません。 次に、ホストの出版物とパケットの寿命を検証します。


[オーディオハンドオフへのワーカー](../examples/sdk/offline-singing/clap/vocal-player.md) ・6fa7fc501+ローカルの変更を開発します。例/sdk/offline-sing/clap/vocal_handoff.hpp VocalHandoff via check_vocal_player.cpp checkHandoff and check_recorded_delivery.py. ウィンドウズ x64 クラン++ C++17 合成 PCM 48 kHz, 15 同時作業者のアップデート, スタレ/フル, 720 フレームフェード と 144 フレーム参加寿命. カーブテストとフレーズテストが渡されました。 DAW、期限のプロファイリング、レースの探知器または生きている統合無し。 次のホスト生成は、輸送のリセットを渡って結合します。


[探した後の再生の生成](../examples/sdk/offline-singing/clap/vocal-player.md) ・6fa7fc501+ローカル変更を開発。例/sdk/offline-sing/clap/vocal_player.hpp攻撃生成とボーカル_handoff.hpp publishFor。 Windowsのx64クラン++ C++17チェック_vocal_player.cpp checkSeekHandoff check_recorded_delivery.py、合成PCMミッドフェード、リビジョン再起動、同じIDリトリガー、44.1/48/96 kHzで停止します。 DAW、ライブ合成、リスニングテストはありません。 次に、マルチチャネルトランスポートの変更を確認します。


[同時ボーカル交換](../examples/sdk/offline-singing/clap/vocal-player.md) ・6fa7fc501+ローカルの変更を開発する。例/sdk/offline-sing/clap/vocal_handoff.hpp pollGroup、ボーカル_player.hpp。 Windowsのx64クラン++ C++17チェック_vocal_player.cpp checkGroupHandoff via check_recorded_delivery.py. 2つの合成チャネル遅延, 忙しい, 監督, 求めると停止 44.1/48/96 kHz x 1/257/512 フレーム, 正確なポストフェードPCM. カーブテストとフレーズテストが渡されました。 DAW、ライブ合成、リスニングテストはありません。 次に、より大きなグループと非等しいフレーズの長さを検証します。


[ボーカルパーツを固定](../examples/sdk/offline-singing/clap/vocal-player.md) ・6fa7fc501 + ローカルの変更を開発します。例/sdk/offline-sing/clap/vocal_handoff.hpp pollGroup 必須マスク。 Windowsのx64クラン++ C++17 check_vocal_player.cpp checkStaggered via check_recorded_delivery.py. 4つの合成PCMの部品、比類のない長さおよび起源、3/4/3/1/0の参加者、解放および階段の監視、44.1/48/96 kHzの厳密なポスト フェードPCM。 カーブとフレーズの回帰が経過しました。 DAWやライブ合成はありません。 次に、ホストスケジューリングを残りの部分で検証します。


[自動ボーカルスケジュール](../examples/sdk/offline-singing/clap/vocal-player.md) ・6fa7fc501+ローカル変更を開発。例/sdk/offline-sing/clap/vocal_schedule.hpp VocalSchedule。 Windowsのx64クラン++ C++17 check_vocal_player.cpp checkSchedule via check_recorded_delivery.py. 総合的なPCM 2車線、直接でき事のparity 44.1/48/96 kHz x 1/257/512フレーム;同じID隣接し、分けられたcuesは、仕事主拒絶を捜します。 カーブとフレーズの回帰が経過しました。 DAWやライブ合成はありません。 次に、外部ホストテンポの編集と計画の変更を確認します。


[Tempoの編集の再生](../examples/sdk/offline-singing/clap/vocal-player.md) · 6fa7fc501 +ローカルの変更を開発して下さい。例/sdk/offline-sing/clap/vocal_schedule.hppのVocalTransportおよびrender_voice.pyの記録フレーズ/3はadmined_voices.pyによって録音しました。 Windowsのx64クラン++ C++17とCPythonチェック_recorded_delivery.py + check_vocal_player.cpp checkTempo. 合成 /s/ 3000 から 3750 フレーム、120/60 から 96/80 BPM のホスト供給されたダニ 1680 のアンカー、テスト PCM の二重プレーバック、44.1/48/96 kHz x 1/257/512 フレームの 15 ms のフェードそして厳密なポスト フェードのサンプル。 カーブとフレーズの回帰が経過しました。 DAW、ライブ合成、リスニングテストはありません。 次はテンポアンカーマッピングを自動化します。


[キューイングテンポ変更](../examples/sdk/offline-singing/clap/vocal-player.md) ・6fa7fc501+ローカルの変更を開発します。例/sdk/offline-sing/clap/tempo_anchor.py ボーカルテンポ-anchor/1とボーカル_schedule.hpp VocalTransport キュー/カンセル。 Windows x64 CPython と clang ++17 check_recorded_delivery.py と check_vocal_player.cpp checkTempo. 労働者は120/60に96/80 BPMに、44.1/48/96 kHz x 1/257/512フレーム、PPQの転換および5つのRefusalsの厳密な予定/direct PCMのparityを渡る1680を刻みます。 カーブとフレーズの回帰が経過しました。 DAWやライブ合成はありません。 ホストは、移行前後のキャンセルを求めます。 ホストバインディングをチェックします。


[確認された記録された茎](../examples/sdk/offline-singing/clap/vocal-player.md) · 6fa7fc501 +ローカルの変更を開発して下さい。例/sdk/offline-sing/clap/render_voice.py --recording-receipt および receive_recordings.py 録画レンダリング/1 は、完全なパケットだけと信頼できる労働者のstdout。 Windows x64 CPython と clang ++17 チェック_recorded_delivery.py と check_vocal_player.cpp --tempo-pair. 2つのスコア、8つの結合の拒否、44.1/48/96 kHz x 1/257/512フレームの厳密なスイッチ点検上の440/220 Hz信号を分けて下さい。 カーブとフレーズの回帰が経過しました。 DAW、ライブ合成、リスニングテストはありません。 次のネイティブホスト結合。


[ネイティブ録画受信機](../examples/sdk/offline-singing/clap/vocal-player.md) ・6fa7fc501+ローカルの変更を開発します。例/sdk/offline-sing/clap/recorded_host.hpp と check_recorded\_host.cpp を sdk / cpp/src/byte_identity_win.cpp. Windows x64 は、信頼できる Python ワーカーの stdout で check_recorded_delivery.py を経由して C++17 を clang++ します。 2つの合成声440 / 220 Hz、44.1/48 / 96 kHzでネイティブ257フレーム再生、リリースによる正確なポストフェードPCM、9つの無効な入力プラスルートとスコアピンの不一致チェック。 カーブとフレーズの回帰が経過しました。 DAW、ネイティブ合成、リスニングテストはありません。 次に、ホスト側ワーカーディスパッチを統合します。


[ネイティブ vowel MIDI 例](../examples/sdk/offline-singing/clap/formant-instrument.md) · 6fa7fc501 +ローカルの変更を開発して下さい。例/sdk/offline-sing/clap/formant_instrument.hpp、check_formant_Instrument。cpp Windows x64のclaang ++17/20、549のvowel/keyテーブルおよびMIDIのブロックのparity 1/257/512 44.1/48/96 kHzで。check_formANT_spectrum.py C++17とSDK_sm_max エラー8.454.544.458/64 例のみ。 実際のDAW、期限、聴覚、または共鳴者はありません。 次回のコンソニアンピックアップ。


[ネイティブタイム IPA syllables](../examples/sdk/offline-singing/clap/formant-instrument.md) · 6fa7fc501 +ローカルの変更を開発して下さい。例/sdk/offline-sing/clap/formant_syllable.hpp および check_formant_instrument.cpp の Windows x64 の clang ++17/20、MIDI 69、44.1/48/96 kHz の 90 の CV 組、最高の計画されたオンセットの間違い <0.482 ホストフレーム、境界 PCM エラー <3e-8 対サンプル補。 Phrase は、ベンド、レスト、シーク、およびブロック 1/257/512 に参加します。 check_formant_spectrum.py vowel の回帰が渡されます。 DAW、リスニング、音声オンセットのバリデーションはありません。 次の鼻の共鳴者。


[ネイティブボイスオンセット](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカルの変更を開発します。例/sdk/offline-sing/clap/formant_syllable.hpp, check_formant_instrument.cpp と check_formANT_spectrum.py. Windowsのx64 C++17/20、17はMIDI 69、44.1/48/96 kHz、プレースメントエラーで9の母音を発音します <0.495フレーム。 2つの銀行, 5306 は、サンプル対 Python, 最大 s16 エラー 1 (破裂前のストップ) をボイス. 例のみ。 DAW、リスニング、パブリックABI検証はありません。 次のテストスタンドアローンモラックナサルとフレーズトランジション。


[ネイティブ モザイク nasal](../examples/sdk/offline-singing/clap/formant-instrument.md) · 6fa7fc501 +ローカルの変更を開発して下さい。例/sdk/offline-sing/clap/formant_instrument.hpp およびボーカル_player.hpp、explicit IPA U+0274 およびフレームゼロ ループ アンカー。 Windows x64 C++17/20 check_formant_instrument.cpp、44.1/48/96 kHz 接続および分離、曲がり、休息、1/257/512、参照。 check_formANT_spectrum.py 976 表、27584 調和とPython、最大エラー <0.000004290. C++17 check_vocal_player.cpp を led.ostfpcm が渡しました。 録画選択、DAW、リスニングテストのみの例です。 次に、コンテキストナサルターゲットを比較します。


[ネイティブな鼻のコンテキスト](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカルの変更を開発します。例/sdk/offline-sing/clap/formant_syllable.hpp linkNasalとボーカル_player.hpp遅延ループブレンド。 Windowsのx64 C++17/20 check_formant_instrument.cpp 44.1/48/96 kHz、5つのコンテキスト、固定IPA、休息/チャンネル分離、曲がり、1/257/512、そして求める。 check_formANT_spectrum.py 1220テーブル、34480調和とPython、エラー <0.000004290. C++17 check_vocal_player.cpp が渡されました。 例えば消費者を再構築する。 DAWやリスニングテストはありません。 次のカバーは鼻のノートを結びました。


[ネイティブな鼻のネクタイ](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカルの変更を開発します。例/sdk/offline-sing/clap/formant_syllable.hppはNasalTiesとボーカル_phrase.hpp preparePitchOffsetsを準備します。 Windows x64 C++17/20 check_formant_instrument.cpp checkTies 2 run, 44.1/48/96 kHz, ブロック 1/257/512, 求める, 拒絶および僅かなピックアップ. C++17 check_vocal_player.cpp と led.ostfpcm. 例のみ。 ホストはタイを宣言します。 トランスポジションはフォームを移動します。 DAWやリスニングテストはありません。 次に、ピッチ固有のフォーマントテーブルを比較します。


[ネイティブ鼻のピッチテーブル](../examples/sdk/offline-singing/clap/formant-instrument.md) · 6fa7fc501 +ローカルの変更を開発して下さい。例/sdk/offline-sing/clap/formant_syllable.hpp NasalRun.useKeyTablesおよびボーカル_player.hpp、Windows x64 C++17/20 check_formant_instrument.cpp checkKeyTableds 2銀行、44.1/48/96 kHz、段階、鼻の転移、1/257/512および調査。 MIDI 69 から 81 対 81 のピークの絶対的な調和の広さの相違 (1-10) <0.0000562. C++17 check_vocal_player.cpp が渡されました。 クライアントを再構築します。 ベンドは依然、フォームパンツをシフトします。 DAWやリスニングテストはありません。 銀行振り返った発音ルーティングをチェックします。


[ネイティブの歌詞選択](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカル変更を開発。例/sdk/offline-sing/clap/formant_lyric.hpp prepareLyric. Windows x64 C++17/20 check_formant_instrument.cpp checkLyrics and check_formANT_spectrum.py. 118 kana, 354 ピックアップは、同じテキスト/reading/IPA、22 の 2 番目の銀行で U+026F の診断を欠落させるための Python と一致します。 シングルプレコンポーズのかなのみ、ホストはIPAのバリアントを選択します。 DAWやリスニングテストはありません。 次に、マルチユニットホスト句のルーティングをチェックします。


[ネイティブホストフレーズ](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカル変更を開発。例/sdk/offline-sing/clap/formant_phrase.hpp FormantPhrase ワーカープラン。 Windows x64 C++17/20 check_formant_instrument.cpp checkHostPhrase 6つのノート4ユニット、44.1/48/96 kHz、ブロック1/257/512、残り、失敗した銀行スイッチは再生を保存します。 PCM はマニュアル IPA にマッチします。 C++17 フォームアント・インストラメント.md prepareHost と prepareAligned ビルドとレンダリング。 シングルレーン、サポートされたカナまたはホストレゾリュード読み取りのみ。 DAWやリスニングテストはありません。 次に、同時独立車線を確認します。


[ネイティブホストアンサンブル](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカル変更を開発。例/sdk/offline-sing/clap/formant_ensemble.hpp FormantEnsembleとボーカル_phrase.hpp共有ピックアップアライメント。 Windows x64 C++17/20 check_formant_instrument.cpp checkHostEnsemble 2 ステム対ソロ, 44.1/48/96 kHz, 1/257/512, ホストマッピング 120 宛先 60 BPM, 範囲, 分離された銀行スイッチとロールバック. 16 同じステム x 257 フレームのみ. C++17 ガイドと check_sustain_worker.py が渡されました。 DAW、リスニング、期限テストはありません。 次に、準備されたボイスのホストハンドオフを確認します。


[ネイティブホストハンドオフ](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカル変更を開発。例/sdk/offline-sing/clap/formant_handoff.hpp FormantHandoff、formant_ensemble.hppsampleRate。 Windowsのx64 C++17/20チェック_formant_instrument.cppチェックスイッチで44.1/48 / 96 kHz、1/257 / 512とフルブロック、2つのステム、変更されていないリードPCM、ピックアップ編集、221/240 / 480フレームフェード、レイト、ワーカーの返還と12のキャンセルレース速度。 C++17スイッチコーラスガイドが渡しました。 1つの生産者と消費者、連続輸送のみ。 DAW、期限、リスニングテストはありません。 次のカバー連続輸送。


[ネイティブホストの輸送](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカル変更を開発。例/sdk/offline-sing/clap/formant_transport.hpp FormantTransport. Windows x64 C++17/20 check_formant_instrument.cpp checkTransport で 44.1/48/96 kHz: 2 つの茎、1/257/512 と PCM の全体ブロック、 1/7/113/257 フレーム ループ、後方 探査、階段および逃された操業、1 レートあたりの 12 のキャンセルレース。 C++17 ループデュオ ガイドが渡しました。 1つの生産者と消費者。 正確なカットをクリックすることができます。 DAW、期限、リスニングテストはありません。 録音された声材料が付いている次のテスト輸送。


[記録されたおよび原産の茎](../examples/sdk/offline-singing/clap/vocal-player.md) ・6fa7fc501+ローカルの変更を開発する。例/sdk/offline-sing/clap/recorded_ensemble.hpp RecordedEnsemble:prepare。 Windows x64 C++17/20 check_recorded_host.cpp checkMixed via check_recodeed_delivery.py, 合成フィクスチャー, 混合されたネイティブと録音レンダリング/1レーン, 44.1/48/96 kHz (49613/54000/108000 フレーム), 48 kHz ユニリー PCM 正確, 257-フレームブロック, レンジ, 313-フレーム ループ, 分離されたスイッチと7つのリフューザー. C++17 の定形回帰およびガイドの拒否は渡しました。 生の声銀行の輸入、DAWまたはリスニングテスト無し。 次に、記録されたモラの選択とピッチマークを確認します。


[登録銀行のメモ](../examples/sdk/offline-singing/clap/vocal-player.md) ・6fa7fc501+ローカルの変更を開発します。例/sdk/offline-sing/clap/recorded_alias.py prepare_bank_note, record_voice.py ローカルピッチマーク, bank_note.hpp. Windows x64 CPython と C++17/20 check_bank_note.py の合成 PCM16 44.1/48 kHz, C++17 プライベート CP932 エイリアス 11/11 MIDI 65 推定エラー <=1.73 cents、44.1/48/96 kHz 257-frame と parity を探します。チェック_recorded_voice.py、check_retune.py と check_recorde_phrase.py が渡されます。 プライベートオーディオバンドル、DAW、リスニングテストはありません。 次は、ホストステム輸送と銀行のメモを統合します。


[銀行幹事登録](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカルの変更を開発。例/sdk/offline-sing/clap/formant_ensemble.hpp prepareVoices 参照のみ。 Windowsのx64 C++17/20 + CPythonチェック_bank_note.pyの合成校正、C++17 11 MIDI 65のプライベートな日本語メモ、合成調和。 44.1/48/96 kHz、正確なカナ/IPAおよび257フレームの解析、範囲およびハンドオフ、拒絶は状態を維持します。 C++17 check_formant_instrument.cpp, check_formANT_spectrum.py, check_recorded_delivery.py, guide が渡されました。 DAW、リスニング、パブリックABIクレームはありません。 次の表は、記録されたトランジションを横断したマルチノートユニットと式を支持した。


[銀行のsyllablesを握って下さい](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカルの変更を開発する。例/sdk/offline-sing/clap/formant_ensemble.hpp BankGate:継続参照。 Windows x64 CPython + C++17/20 check_bank_note.py 校正、C++17 ローカル /sa/ MIDI 65、44.1/48/96 kHz。 ベンドとリリースの3つのノートは、1つの連続サンプルにマッチし、次々のピックアップを探し、残りなしで8つの拒否します。 C++17 ガイドが渡しました。 一定した速度、速度の変更の材木。 パブリックAPI、DAW、リスニングクレームはありません。 次回は、録画中に連続したダイナミクスをサポートします。


[開催ノートダイナミクス](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカルの変更を開発。例/sdk/offline-sing/clap/vocal_player.hpp NoteLevel、vocal_phrase.hpp、formant_ensemble.hppは速度を保持しました。 Windows x64 CPython + C++17/20 check_bank_note.py 校正、C++17 ローカル /sa/、44.1/48/96 kHz。 速度 100/32/127 対の独立した封筒、ピークの絶対間違い <リリース前の4e-7。 ミッドランプは、急速リターゲ、ステープルID /キー、CC11が渡しました。 C++17ガイド、フォーマントスペクトラム、録画配信回帰が経過しました。 パブリックAPI、DAW、リスニングクレームのみを獲得できます。 次のテスト 外部連続式は、記録された句の上にカーブします。


[茎の利益のカーブ](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカルの変更を開発する。例/sdk/offline-sing/clap/formant_ensemble.hpp FormantEnsemble:setGainCurve。 Windows x64 CPython と C++17/20 check_bank_note.py の校正、C++17 日本語銀行 11/11、44.1/48/96 kHz。 独立した茎は257フレームブロック、512フレームの範囲および1291フレームのループのための参照PCM、7の無効な編集の拒絶に一致しました。 C++17 ガイド、check_formant_spectrum.py、check_recorded_delivery.py は check_recorde_host.cpp 検証済みの再生ゲインが渡しました。 労働者準備された広さだけ。 パブリックAPI、DAW、リスニングクレームはありません。 次に、歌手スイッチを渡るライブホスト式イベントをカバーします。


[ライブステム式](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカルの変更を開発する。例/sdk/offline-sing/clap/formant_handoff.hpp FormantHandoff::renderWithExpression。 Windows x64 CPython と C++17/20 check_bank_note.py の校正、C++17 日本語銀行 11/11、44.1/48/96 kHz。 銀行ハンドオフマッチした113フレームとフルPCMの合成中に2面のゲインが変化します。 8 は、保存されたキュー、位置、出力のバッチを拒絶しました。 C++17ガイド、フォーマントスペクトラム、録画配信回帰が経過しました。 連続走行のみ、固定平面。 パブリックAPI、DAW期限、またはリスニングクレームはありません。 次に、連続輸送とループ変更を横断してライブ式を確認します。


[トランスポート式](../examples/sdk/offline-singing/clap/formant-instrument.md) · 6fa7fc501 +ローカルの変更を開発して下さい。例/sdk/offline-sing/clap/formant_transport.hpp publishWithLevels/renderAtWithExpression、formant_handoff.hppと共有される茎_expression.hpp。 Windows x64 CPython + C++17/20 check_bank_note.py 校正と C++17 日本語サンプル 11/11 MIDI 65, 44.1/48/96 kHz. ループ1/7/113、正確な37フレームのパーソナリティ、無効なレベル、階段ID、リセットを求める。 C++17ガイド、フォーマントスペクトラム、録画配信回帰が経過しました。 ハンドオフとトランスポートテストを分離します。 パブリックAPI、DAW期限、またはリスニングクレームはありません。 次に、ループ再生中に歌手が変化する単一のホストパスを確認します。


[ループ歌手スイッチ](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカル変更を開発。例/sdk/offline-sing/clap/formant_transport.hpp 公開スイッチ。 Windows x64 CPython + C++17/20 check_bank_note.py 校正と C++17 MIDI 65、44.1/48/96 kHz の日本語サンプル 11/11 。 checkLoopSwitch は、登録された音声、 113-frame ループとゲイン ランプ、 正確な 37-frame の解析、 カーソルを逃し、フェードを中断しました。 C++17ガイド、フォーマントスペクトラム、録画配信回帰が経過しました。 シングルペンディングトランジション。 パブリックAPI、DAW期限、またはリスニングクレームはありません。 次に、ホストコールバック予算と統合を独立したプラグインコンシューマーで検証します。


[ライブCLAPフォーム](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカル変更を開発。例/sdk/offline-sing/clap/live_formants.cppとlive_formant.h、実験CLAP 1.2.7例0.1.0。 Windows x64 LLVM-MinGW C++17 チェック_live_formants.cpp は live.clap、MIDI 2 チャンネル、IPA と歌手の選択を非アクティブに、113/257 のパーティー対 9216 フレーム、リセットおよび拒絶チェックをロードしました。 44.1/48/96 kHz p99 56.9/73.1/51.6 256 フレームの場合は、2000 呼び出し/rate を 2 つのノートで処理します。 DAW、音声デバイス、リスニング、パブリックSDK ABIクレームはありません。 次に、歌詞とCVシーケンシングを動的ホストに接続します。


[ライブCLAPの歌詞](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカルの変更を開発します。例/sdk/offline-sing/clap/live_formants.cppとlive_formant.h、実験CLAP 1.2.7例0.2.0 live-lyrics/1。 Windows x64 LLVM-MinGW C++17/20 チェック_live_formants.cpp 2 MIDI ライン、カナ/reading 対 IPA、歌手再建、113/257 対 9216 パーティー 44.1/48/96 kHz. vowelのベンチマークC++17 256フレームは、96 kHzで2/2000をオーバーランし、44.1、C++20で5/2000以前の不完全なビルド。 DAW、リスニング、期限保証はありません。 次に、記録された銀行を動的ホストに接続します。


[ライブCLAPの録画](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカル変更を開発。例/sdk/offline-sing/clap/live_formants.cppとlive_formant.h実験CLAP 1.2.7例 0.3.0 ライブ録画/1. Windows x64 C++17/20 独立した check_live_formants.cpp + check_bank_note.py --clap 校正と C++17 ローカル日本語録音 11/11 を MIDI 65 で行います。 記録されたメロディー、合成調和、非アクティブな歌手の変更、10の拒絶、10 / 257 vs 8192ブロック44.1/48 / 96のkHzで。 実際のDAW、録音されたコールバック期限またはリスニングクレームはありません。 次に、CLAP内部でアクティブな歌手トランジションを処理します。


[ライブCLAPプログラム](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカル変更を開発。例/sdk/offline-sing/clap/live_formants.cppとlive_formant.h実験CLAP 1.2.7例0.4.0ライブプログラム/1。 Windows x64 C++17/20 独立した check_live_formants.cpp + check_bank_note.py --clap 校正、C++17 ローカル日本語の録音 11/11. 44.1/48/96 kHz, 次のノート選択, プログラムのリターン, チャンネルの分離, ロールバック. C++17 1000は、調和、256フレーム、オーバーランなしのレートごとのブロックを切り替えます。 44.1および96 kHzで各自の母音テスト1/2000がオーバーランしました。 DAWやリスニングテストはありません。 次に、ホストの検索と歌詞のカーソルの復元を接続します。


[ライブCLAP を求める](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカルの変更を開発します。例/sdk/offline-sing/clap/live_formants.cppとlive_formant.h実験 CLAP 1.2.7例 0.5.0 ライブセック/1. Windows x64 C++17/20 check_live_formants.cpp + check_bank_note.py --clap, C++17 ローカル 日本語 11/11. 44.1/48/96 kHz 位置, チェックポイントは、コントローラとプログラム 1, 正確な 4096 サンプルで 113/257 ブロック, スタレ拒絶. C++17 は 44.1 で vowel 3/2000 のオーバーランを握り、96 kHz で 1/1000 を転換します。 DAWやリスニングテストはありません。 次に、独立したホストに自動輸送マッピングを統合します。


[CLAPタイムラインホスト](../examples/sdk/offline-singing/clap/formant-instrument.md) · 6fa7fc501 +ローカルの変更を開発して下さい。例/sdk/offline-sing/clap/live_timeline.hpp は変更されていない live-seek/1 CLAP の例 0.5.0 のためのアダプターをホストします。 Windows x64 C++17/20 check_live_formants.cpp + check_bank_note.py --clap, C++17 ローカル 日本語 11/11. 44.1/48/96 kHz, 6 は, 1/7/113-frame ループと 37-frame の分割と 直接 MIDI, 停止, ストールとリプレイの制限チェック. 96 kHzでC++17 vowelのベンチマーク1/2000オーバーランを保有。 ホストインテグレーションとテンポマップの MIDI が必要です。 DAW、リスニング、タイムラインの期限請求はありません。 ホストテンポの編集で次のテストリビジョンの変更。


[CLAPテンポホスト](../examples/sdk/offline-singing/clap/formant-instrument.md) · 6fa7fc501 +ローカルの変更を開発します。例/sdk/offline-sing/clap/live_tempo.hpp は変更されていない CLAP の例 0.5.0 のホスト アダプターをホストします。 Windows x64 C++17/20 check_live_formants.cpp + check_bank_note.py --clap, C++17 日本語の録音 11/11. 44.1/48/96 kHz, 120 から 80 BPM ステップ編集, 正確な合成および記録されたシーク/ループPCM対直接フレームスケジューリング, 負のピックアップ, リビジョン/オーダー/オーバーフローチェック. Python _clock 15 ポジションでの比較。 オフラインのリプライムのみ。 実際のDAW、リスニング、期限請求はありません。 次は、準備された交換タイムラインで継続的なホストテンポの変更を処理します。


[CLAPライブテンポスイッチ](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501 + ローカルの変更を開発します。例/sdk/offline-sing/clap/live_timeline.hppと変更されていないCLAP 0.5.0のlive_tempo.hppホスト例。 Windows x64 C++17/20 check_live_formants.cpp + check_bank_note.py --clap, C++17 日本語の録音 11/11. 44.1/48/96 kHz, 120 から 80 BPM のスケジュールされたスイッチ, 正確な合成および録画された PCM 対直接スケジューリング. 過去の MIDI が拒否されました。 シリアル化されたハンドオフのみ。 DAW、リスニング、期限請求はありません。 次は、同時ホストキューと連続テンポラプスを検証します。


[CLAPテンポキュー](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカルの変更を開発します。例/sdk/offline-sing/clap/live_tempo.hpp LiveTempoQueue、CLAP例0.5.0。 Windows x64 独立した C++17/20 check_live_formants.cpp + check_bank_note.py --clap, C++17 日本語の録音 11/11. 44.1/48/96 kHz. 固定された割れ目、1000の取消された/取消された要求および1操業ごとの1つの加えられた2つの糸。 別の 257-frame オンタイム/レート PCM チェック. Steadyの再生期限が欠落します。 DAW、リスニング、期限請求はありません。 次のアドレスは、検索とループを渡る編集を終了します。


[CLAP トランスポートパス](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501 + ローカルの変更を開発します。例/sdk/offline-sing/clap/live_timeline.hpp と live_tempo.hpp postCLAP の場合 0.5.0 Windowsのx64独立したC++17/20 check_live_formants.cpp + check_bank_note.py --clap、C++17日本語の録画11/11。 44.1/48/96 kHz、古いジョブは、検索、停止、再起動、ループ、113/339/350フレームは、直接スケジューリングと一致しました。 レガシーポストアンバウンド。 デッドラインオーバーラン、DAWやリスニングテストはありません。 次は、同時再生下での輸送作業を測定します。


[CLAP の息のパケット](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカルの変更を開発します。例/sdk/offline-sing/clap/live_formants.hとlive_formant.cpp CLAP例 0.6.0 ライブブレス/1 + ボーカル_player.hpp airStop. Windows x64 独立した C++17/20 check_live_breaths.py、check_live_formants.cpp および check_bank_note.py --clap、C++17 check_vocal_player.cpp、日本語の録音 11/11. 44.1/48/96 kHz、explicit SDK inhale/exhale、CC20/21 レベル、空気のみ停止、検索およびループ。 チャネルの結合はプログラムを渡る主張します。 別々の再生期限オーバーラン。 DAWやリスニングテストはありません。 次に、呼吸アセットをシンガープログラムにバインドします。


[CLAPプログラムの呼吸](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカルの変更を開発します。例/sdk/offline-sing/clap/live_formants.hとlive_formant.cpp CLAP例 0.7.0 ライブプログラム/breaths/1. Windowsのx64独立したC++17/20 check_live_breaths.py、check_live_formants.cpp、check_bank_note.py --clap、C++17日本語の録音11/11。 44.1/48/96 kHz、per-program inhale/exhale、欠落しているフラグ、開催された音声、同じフレームの注文、検索および記録された攻撃。 主催者は、各歌手の準備をした後、パケットを検証しました。 DAWやリスニングテストは、事前のオーバーラン。 次に、テンポを変化させるためのタイムドな呼吸の配置を検証します。


[CLAP は息をのむ](../examples/sdk/offline-singing/clap/formant-instrument.md) · 6fa7fc501 +ローカルの変更を開発します。例/sdk/offline-sing/clap/live_tempo.hpp LiveTempo::breathFramesとCLAP例0.7.0のCC20/21をタイマーしました。 独立したWindows x64 C++17/20 check_live_breaths.py、check_live_formants.cpp、check_bank_note.py --clap。 C++17 日本語の録音 11/11. 44.1/48/96 kHz は、インハレとエクスハレを横断して 120 から 80 BPM のステップに住んでおり、直接 CC を探し、ループを合わせました。 ホストは、境界パケットの長さを供給します。 伸張、DAW またはリスニングテストはありません。 Steady 再生オーバーラン。 次に、アクティブなプログラムバインディングからパケットの長さを検証します。


[CLAPの息の在庫](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501 + ローカルの変更を開発します。例/sdk/offline-sing/clap/live_formants.h と live_formants。cpp の例 0.8.0 ライブブレアinfo/1、live_timeline.hpp とlive_tempo.hpp. Windows x64 C++17/20 独立した check_live_breaths.py、check_live_formants.cpp および check_bank_note.py --clap. 44.1/48/96 kHz. アクティブなプログラムの長さを確認し、PCM を予約する 120 から 40 BPM の変更を拒否しました。 C++17 は 48 kHz の 0.7.0 に対して、日本語の録音 11/11 に対して明示的な長さです。 デッドラインオーバーラン。 DAWやリスニングテストはありません。 次に、プログラムのバインディングで歌手と銀行のアイデンティティを検証します。


[CLAP 音声選択](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカルの変更を開発します。例/sdk/offline-sing/clap/live_formants.hとlive_formant.cpp例 0.9.0 ライブボイスマッチ/1. Windows x64 C11ヘッダー、独立したC++17/20 check_live_formants.cpp、check_live_breaths.py、check_bank_note.py --clap、44.1/48/96 kHz。 C++17 日本語録音 11/11. 銀行版変更および欠落した記録されたプログラムで活動を拒否しました。 ホストはアセットコンテンツを検証します。 事前の期限はオーバーランします。 DAWやリスニングテストはありません。 ホスト・プロジェクト・リロードによる保存されたボイス・ルーティングの確認


[CLAPボイス状態](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカルの変更を開発します。例/sdk/offline-sing/clap/live_formants.hとlive_formant.cpp例 0.10.0 clap.state と live-voice-requirements/1. Windowsのx64 C11ヘッダー、独立したC++17/20 check_live_formants.cpp、check_live_breaths.py、check_bank_note.py --clap。 メモリ内のピンリロード、同期/記録されたプログラムごとの8192サンプル44.1/48/96 kHzで同一。 C++17 日本語録音 11/11. 腐敗および欠落したリソースが拒否されました。 ホストはスコアとアセットを復元しなければなりません。 デッドラインオーバーラン、DAWやリスニングテストはありません。 次に、プログラムの変更と呼吸で完全なホストイベントシーケンスの復元を確認します。


[CLAPホストリコール](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501 +ローカルの変更を開発します。例/sdk/offline-sing/clap/live_recall.hpp ホストアダプター CLAP 例 0.10.0. Windows x64 独立したチェック_live_formants.cpp と check_bank_note.py --clap. 44.1/48/96 kHz, 257 対 113 フレーム ブロック, フル PCM と 3 は、プログラム スイッチでリロードした後、一致する検索, タイム ド アウト, テンポ ステップ, ベンドと式. C++17 ローカル 日本語 11 単位、C++20 2 単位。 ホストはスコアおよび資産を供給します。 デッドラインオーバーラン。 DAWやリスニングテストはありません。 次に、独立したリリックカーソルでマルチチャネルリコールを確認します。


[CLAP デュエットリコール](../examples/sdk/offline-singing/clap/formant-instrument.md) · 6fa7fc501 +ローカルの変更を開発して下さい。例/sdk/offline-sing/clap/live_tempo.hpp LiveTempo::Order:::CLAPのためのperChannel 例0.10.0。 Windows x64 独立した check_live_formants.cpp と check_bank_note.py --clap. 44.1/48/96 kHz のフル モノ PCM および 3 つはスイッチ、積み込み、刻まれた吸入およびテンポの編集との 2 つのチャネルのリコールの後で一致しました。 C++17 日本語11+2単位、C++17/20テスト2+2。 ホストはスコアおよび資産を供給します。 デッドラインオーバーラン。 DAWやリスニングテストはありません。 次に、イントラ・ノート・アーティキュレーションとピッチのトランジションを検証します。


[CLAP は、アーティキュレーションを開催](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501 + ローカルの変更を開発します。例/sdk/offline-sing/clap/live_formants.h と live_formants。cpp は 0.11.0 のライブアルトレーション/1、live_recall.hpp とボーカル_player.hpp。 Windowsのx64 C11ヘッダー、独立したC++17/20 check_live_formants.cpp、check_bank_note.py --clap、Check_live_breaths.py 44.1/48/96 kHzで。 C++17 check_vocal_player.cpp 所有物と日本製 11 単位のノート、3 組は一致しました。 例のみ CC22. 別々の期限はオーバーランします。 DAWやリスニングテストはありません。 次に、ピッチトランジションを検証し、イントラノート電話をタイムアウトします。


[CLAPピッチグライド](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501 + ローカルの変更を開発します。例/sdk/offline-sing/clap/live_formants.h と live_formants。cpp 0.12.0 ライブ グライド/1、ボーカル_player.hpp. Windows x64 C11 ヘッダー、C++17/20 check_live_formants.cpp はキー、曲がり、CC22、ピックアップの除外と 2 つは 44.1/48/96 kHz で厳密に調べます。 C++17 check_vocal_player.cpp ramp エラーは、crossfade の後の 0.001 ソース フレームの下です。 check_bank_note.py --clap と check_live_breaths.py は渡しました。 Steadyの再生期限がオーバーランします。 DAWやリスニングテストはありません。 次のカバー ショートリリースギャップとゲート固有の曲線。


[CLAPリリースウィンドウ](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカルの変更を開発します。例/sdk/offline-sing/clap/live_formants.hとlive_formant.cpp 0.13.0 ライブフレーズ/1、ボーカル_player.hpp。 Windows x64 C11 ヘッダー、C++17/20 check_live_formants.cpp 3/12 ms リリース境界、ゲートキャップ、ギャップは 44.1/48/96 kHz で探します。 C++17 check_vocal_player.cpp ペダル/リセットとサイレントギャップ。 check_bank_note.py --clap と check_live_breaths.py が渡されました。 96 kHz の期限が過ぎました。 DAWやリスニングテストはありません。 次に、パーノートジェスチャーの除外とタイムドイントラノート電話を確認します。


[CLAP ノート エントリー](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカルの変更を開発します。例/sdk/offline-sing/clap/live_formants.h と live_formants。cpp 0.14.0 のライブエントリー/1、live_recall.hpp とボーカル_player.hpp. Windowsのx64 C11ヘッダー、C++17/20 check_live_formants.cpp 2つのプログラム、曲がり、CC22および正確に44.1/48/96 kHzで見ます。 C++17 check_vocal_player.cpp エントリーランプと check_bank_note.py --clap 11+2 リコール、check_live_breaths.py の回帰。 デッドラインオーバーラン。 DAWやリスニングテストはありません。 次に、遅延式とphonemeのスケジューリングを確認します。


[CLAP の腸の記入項目](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501 + ローカルの変更を開発します。例/sdk/offline-sing/clap/live_formants.h と live_formants。cpp 0.15.0 ライブエントリー/2、live_recall.hpp とボーカル_player.hpp. Windows x64 C11 ヘッダー、C++17/20 check_live_formants.cpp 合成腸エントリと 2 は 44.1/48/96 kHz で探します。 C++17 check_vocal_player.cpp のベンドとマーカーのバインド、check_bank_note.py --clap 日本語プレフィックスと11+2 のデュエットリコール。 C++20 2+2 リコール、check_live_breaths.py 回帰が経過しました。 DAW、リスニング、期限保証はありません。 次に、イントラノートタイムの変更を確認します。


[CLAP タイム フレーズ](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカルの変更を開発します。例/sdk/offline-sing/clap/live_phrase.hpp、live_tempo.hpp, live_recall.hpp. CLAP 0.15.0 のホスト例 Windows x64 C++17/20 check_live_formants.cpp 5 は 3 つのノート、テンポ ステップ、階段の地図および 3 の上の総合的な IPA の単位を 3 回しました 44.1/48/96 kHz で捜します。 C++17 ガイドスニペットと 6000 の僅かなテンポポジション, check_bank_note.py --clap と check_live_breaths.py 回帰. 96 kHz の期限がオーバーラン. DAW やリスニングなし。 次に、スコア ID と録音マーカーのバインディングを確認します。


[CLAPスコアバインディング](../examples/sdk/offline-singing/clap/formant-instrument.md) · 6fa7fc501 +ローカルの変更を開発して下さい。例/sdk/offline-sing/clap/live_score.pyおよびCLAPのためのlive_sコア.hppのホストのアダプター例0.15.0。 Windows x64 CPython、C++17/20 check_live_formants.cpp --score は 44.1/48/96 kHz でチェック_live_score.py を経由します。 一つひとつのノートに、pert.ostf のボイスは別々に 2 個ずつ表示されます。 正確なノート・スタートが求める。 ピッチカーブは除外されます。 DAWやリスニング、期限保証はありません。 次のマップの作者のピッチ曲線。


[CLAPピッチカーブ](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501 + ローカルの変更を開発します。例/sdk/offline-sing/clap/live_score.py、live_sコア.hpp、live_formants.h、live_FORMants.cpp、およびボーカル_player.hpp。 CLAP例 0.16.0 ライブピッチ/1. Windows x64 CPython、C11 ヘッダー、C++17/20 check_live_formants.cpp --score を経由して 44.1/48/96 kHz でチェックします。 線形およびステップ cents、テンポの変更、CC22 および 2 の厳密な一見。 C++17 check_vocal_player.cpp ramp, check_bank_note.py --clap 11+2, check_live_breaths.py.py. デッドラインは3つの料金でオーバーランします。 DAWやリスニングテストはありません。 次に、内部の共鳴タイミングでピッチを検証します。


[歌うDSP C++17](../sdk/singing-dsp/README.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing.hppおよび例/main.cpp。 Windowsのx64 LLVM-MinGW 23.1.6、CMake 4.5.1、独立した再配置されたC++17/20コンシューマー44.1/48/96 kHz、2つのボイス、正確な1/257 PCM。例/sdk/offline-singing/clap/live_formants.cpp 0.17.0はSDK、check_live_score.py内部共鳴およびカーブ、C++17 check_vocal_player.cpp ソースとチェックボックス11.py_live_ther.cpen.py_bre_live_consonant.cpp.cppは、11.bre_sp&nbsp&bsp&n&nbnbspbsp&gbsp&pnbspecpbsp&debsp&vnbsp; デッドラインオーバーラン。 実際のDAW、リスニング、または安定したABIはありません。 ローカルソースのスナップショットのみ。 次に、ホストに依存しないサンプルと式パティを検証します。


[歌うDSP配達](../sdk/singing-dsp/README.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing/pitch_gesture.hpp およびボーカル_player.hpp、例/sdk /オフラインの歌うこと/clap/live_score.py、live_sコア.hpp, live_formants.cpp 0.18.0. Windows x64 LLVM-MinGW C++17/20、44.1/48/96 kHz、check_live_score.py LSP1/2/3、バイブレーター、スクープ、落下、作者されたピッチとアクセントをつけ、PCMを厳密に調べます。 C++17 check_vocal_player.cpp は別々の空、check_bank_note.py 11+2、check_live_breaths.py です。 C++消費者を再構築します。 ノートに1つのアクセントをつけて下さい。 実際のDAW、リスニング、期限保証はありません。 次に、記録された表現とライブ表現のパティを検証します。


[DSPレイヤーピッチを歌う](../sdk/singing-dsp/README.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing/pitch_gesture.hppおよび例/main.cpp。 Windowsのx64 C++17/20、44.1/48/96 kHz。例/sdk/offline-sing/clap/live_score.pyとlive_sコア.hpp、0.18.0 CLAPのcheck_live_s Core.py、レイヤピッチバック、0.001セント、アクセント、テンポステップ、シーク。記録された_delivery.py、check_recorded_delively。py: 440Hzで、PC7セントで推定値。 同じ種類の重複は拒否されました。 DAW、リスニング、期限保証はありません。 次は、ボイスバンクの等価およびノート相対的な妊娠のタイミングを検証します。


[歌うDSPはvowelを記録しました](../sdk/singing-dsp/README.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing/recorded_vowel.hppおよび例/main.cpp。 Windows x64 C++17/20 のワーカー、880 Hz のピークおよび接頭辞、7 の refusals を予約する 220 から 440 Hz まで。例/sdk/offline-sing/clap/check_bank_note.cpp および check_bank_Note.py --spectral --clap、 recordd_voice.py のフルレート測定。 CLAP 0.18.0独立した受信機。 C++17 11 MIDI 65、48 kHz ピッチの中央値が 0.05 cent、C++20 の 2 つの口径測定率は 54/60 です。 44.1/48/96 kHz は 2 つの声 PCM のマッチを捜します。 DAW、リスニング、コールバック保証はありません。 次に、ユニット間のフェーズアライメントを検証し、ライブピッチを変更します。


[歌うDSPの溶接段階](../sdk/singing-dsp/README.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing/vocal_player.hppおよび例/main.cpp PhaseJoin。 Windowsのx64 C++17/20 44.1/48/96 kHz、ループ、キーの変更および曲がるの間に0.001の下の正常化されたピークの間違い。例/sdk/offline-singing/clap/live_formants.hおよびlive_formants.cpp 0.19.0、check_live_formans.cpp --phase:inverted 440 Hz、接頭辞なしのvowel行、攻撃およびCC22、11257 同じ。 C++17 check_bank_note.py --spectral --clap 11+2 をデフォルトでオフにします。 予算C ++17 1/0/0およびC ++20 0/2/2/2の上の保持チャネルの負荷 2000 x 256 同時チェックの間に。 DAW、リスニング、期限保証はありません。 次に、記録されたスペクトルの封筒をシフトすることなくピッチを変更します。


[歌うDSPの生きているスペクトル](../sdk/singing-dsp/README.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing/vowel_spectrum.hpp、vocal_sample.hppの、corded_vowel.hpp のボーカル_player.hppおよび例/main.cpp。 Windows x64 C++17/20 44.1/48/96 kHz, 220 から 440 Hz の校正は 880 Hz を保持します。例/sdk/offline-sing/clap/live_formants.h と live_formants。cpp 0.20.0, check_live_formants.cpp --spectrum と --phase, 113/257 は同じです。 C++17 check_bank_note.py --spectral --clap 11 日本語ユニット、正式なベンドチェックポイント 512 対 113+399. 尾が0/0/0の逃し、C++20の同時0/0/2は44.1/48/96 kHzで欠落し、C ++20の並列口径測定の音声。 DAW、リスニング、期限保証はありません。 次に、 dense の記録されたスペクトルの phrases およびコールバックの負荷を確かめて下さい。


[DSPサイクルキャッシュを歌う](../sdk/singing-dsp/README.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing/vowel_spectrum.hpp およびボーカル_player.hpp、例/main.cpp。 Windowsのx64 LLVM-MinGW 23.1.6 C++17/20。例/sdk/offline-sing/clap/live_formants.hとlive_formant.cpp 0.21.0、check_live_formans.cpp --spectrumと--recordings-spectrum。 C++17 check_bank_note.py --spectral --clap 11 プライベート日本語の録音、11 s 2 音声のベンド、キャッシュされた 113/256 同一、44.1/48/96 kHz 相対 RMS と 0.000015 以下を指示します。 96 kHz 256 median 351.3 から 69.8 まで、キャッシュされた 113 は 6/9345 の期限を逃しました。 分離された同時口径測定はまた期限を逃しました。 C++20 2つの口径測定の単位。 プレイヤー 79376 バイト。 DAWやリスニングテストはありません。 次に、ポリフォニーの下で持続的な密なピッチ曲線とメモリを確認します。


[歌うDSPピッチの追跡](../sdk/singing-dsp/README.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing/vowel_spectrum.hpp およびボーカル_player.hpp、例/main.cpp。 Windowsのx64 LLVM-MinGW 23.1.6 C++17/20。例/sdk/offline-sing/clap/live_formants.hとlive_formant.cpp 0.22.0、live_recall.hpp配信、check_live_formans.cpp --spectrumとcheck_bank_note.py --tracking --clap。 C++17 2つの音声、11個のプライベートな日本語ユニット、バイブレーター、ベンド、44.1/48/96 kHz、11 / 256の正確、相対的なRMSと直接0.000205、独立したリコール257 / 113以下を調べます。 96 kHz 256 median 387から100 私たち、1/4125のミス、113は6/9345を見逃しました。 C++20の口径測定。 プレイヤー 79888 バイト。 DAWやリスニングテストはありません。 LiveRecall::Slot:::expression のピッチおよびアクセントは3つのレートで一致しました、重複するピッチ フレームおよび混合された率は拒絶しました。 次に、ポリフォニーの下で同時ピッチとフェーズの修復とメモリを検証します。


[歌うジェスチャーの深さ](../sdk/singing-dsp/README.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing/vocal_player.hppおよび例/main.cpp。 VocalAction::gestureDepth、オプトインピッチ、アクセントスケーリング、ランプ反転、チャネル分離。 Windows x64 LLVM-MinGW 23.1.6 C++17/20. 例/sdk/offline-sing/clap/live_formants.h と live_formants .cpp 0.23.0, live_recall.hpp, check_live_formant.cpp による check_bank_note.py --tracking --clap. CC23 新鮮なリコール正確な 257/113 を含む 3 44.1/48/96 kHz で探す. C++17 11 日本語単位、C++20 校正。 プレイヤー80144バイト。 DAW、リスニング、期限保証はありません。 次に、テンポの変更時に電話のリミットをチェックします。


[開催時期の歌唱](../sdk/singing-dsp/README.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing/held_timing.hppおよび例/main.cpp。 Host-frame retimeHeldTargets, ピン留めされたサウンドピックアップ, コリジョンロールバック. 例/sdk/offline-singing/clap/live_tempo.hpp StageHeld and check_live_formants.cpp via check_bank_note.py --tracking --clap. Windows x64 LLVM-MinGW 23.1.6 C++17 11 日本語の録画、1つのテストトーンのC++20 3つの異なるエイリアス。 CLAP例 0.23.0、120～60/240 BPM 内腔またはピックアップ、独立したステップマップ正確なPCMと44.1/48/96 kHzで探す。 MIDIノートを1つ保持し、他の制御は固定しました。 DAW、リスニング、期限保証はありません。 次は、テンポリビジョンを横断した合成行を処理します。


[歌うリビジョンフェード](../sdk/singing-dsp/README.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing/revision_fade.hpp、formant_transport.hppの、例/main.cpp。例/sdk /offline-sing/clap/live_timeline.hppおよびcheck_live_formants.cpp、CLAP例0.23.0。 Windows x64 LLVM-MinGW 23.1.6 C++17/20、44.1/48/96 kHzの2つの別々のタイムド合成インスタンス。 共鳴、声および残りの間のHandoff。 1e-6内のスムーズなステップに対してチェックされた221/240/480フレームの転移、厳密なプレフィックス、suffix、調査および事前の編集の再生。 実際のDAW、移行期限、またはリスニングテストはありません。 次は、小さなブロックと繰り返し編集のための境界のハンドオフ作業をチェックします。


[シンギング調製スイッチ](../sdk/singing-dsp/README.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing/revision_fade.hpp のチェーンおよび例/main.cpp。例/sdk /オフラインの歌うこと/clap/live_timeline.hpp prepareHandoffs および handoffPrepared、check_liveformants.cpp、CLAP 例 0.23.0。 Windows x64 LLVM-MinGW 23.1.6 C++17/20、44.1/48/96 kHz、32/64/128 フレーム。 1e-6内のフェードの1分の1で普通のスイッチ、重複へのIdenticalは、厳密な見ます。 C++17 1 は 0/288 スイッチと最初のブロックのミスを隔離し、準備を除外する最大 32.5 を実行します。 C++20 0/288 max 25.7 私たち、同時チェック。 C++20 96 kHz 2 スペクトルループ/ベンドテストは 1/2000 期限を逃しました。 DAW、期限、リスニング保証はありません。 次に、外部プラグインホストのボイスアイデンティティと準備の寿命を確認します。


[リソースチェックを歌う](../examples/sdk/offline-singing/clap/formant-instrument.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing/vowel_spectrum.hppモード()および例/main.cpp。例/sdk-offline-sing/clap/live_formants.h、live_formant.cpp、live_resources.hpp、live/timeline.hppおよびcheck_live_timeline.mpp。 CLAP例 0.24.0、Windows x64 LLVM-MinGW 23.1.6 C++17/20。 44.1/48/96 kHz でテンポリビジョン間で共有するオプションの正確な参照。 バージョン、定形スケール、予算、保護されていないスイッチは拒否されました。 check_bank_note.py -- を 48 kHz で追跡する --clap: 元の破壊後に 1 ビットの変更とモードの誤検出されたマッチを吸入します。 C++17 11 日本語単位、C++20 校正。 ホストはオリジンを認証します。 DAWやリスニングテストはありません。 次は、ガードされたリビジョンを横断して、歌手の変更と保持ノートの所有権を審議することを確認します。


[交互な選択を歌う](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカルの変更を開発します。例/sdk/offline-sing/clap/live_resources.hpp prepareAlternate, live_timeline.hpp handoffAlternate and check_live_formants.cpp. CLAP例 0.24.0。 ウィンドウズ x64 LLVM-MinGW 23.1.6 C++17/20 で 44.1/48/96 kHz. 第1回プログラム1選をガードし、CC22の所有物と3名がマッチング遅延選択を求めます。 同じフレーム CC22 と合成銀行でテストされたノート攻撃。 check_bank_note.py -----tracking -- 合成からテンポステップ、C++17 11 日本語単位、C++20 3 校正エイリアスで録音する。 DAWやリスニングテストは行いません。 次に、選択したスロットを切り替えて再利用するチェックを行います。


[繰り返し選択を歌う](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501 + ローカルの変更を開発します。例/sdk/offline-sing/clap/live_formants.h と live_formants。cpp のライブルーティング/1、live_timeline.hpp ルーティング()、live_tempo.hpp StageSelection と check_live_formant.cpp. CLAP例 0.25.0、Windows x64 LLVM-MinGW 23.1.6 C++17/20、44.1/48/96 kHzで。 CC22 の B/A/B を繰り返して、選択が遅れます。 check_bank_note.py --tracking --clap は、新しいリコールと 3 を求める、C++17 11 日本語ユニットとC++20 3 校正エイリアスとマッチします。 階段のルート、不在の呼吸および間違ったアイデンティティを注入しました。 すでに2つの声が読み込まれています。 DAWやリスニングテストは行いません。 次に、両方のプログラムが鳴った後、3番目の歌手のための歴史を保持します。


[フレーズの歴史を歌う](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカル変更を開発 CLAP例 0.26.0例/sdk/offline-sing/clap/live_history.hppとlive_timeline.hppおよびcheck_live_formants.cpp。 Windowsのx64 LLVM-MinGW 23.1.6 C++17/20。 テンポとCC22の3つの独立した合成声、113フレームブロック、3つは、44.1/48/96 kHzで別々にレンダリングされた合計と同一に見えるとループします。 斜面および不十分な preroll ミュート。 最大 16 個の専用のインスタンス、ミッドノートの置換なし、プロダクション DAW やリスニングテストなし。 次のテストは、重複したリリースを渡るフレーズを記録しました。


[シンギング開催のセレクション](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカル変更を開発 CLAP例 0.27.0例/sdk/offline-sing/clap/live_history.hppとcheck_live_formants.cpp. Windowsのx64 LLVM-MinGW 23.1.6 check_bank_note.py --ClapとC++17のプライベートな日本語の録音を追跡します (11) とC++20の校正エイリアス (3). 44.1/48/96 kHz、127 フレーム ブロックの2つの中ノート スイッチ。 最高の絶対的な違い 2.98023e-08 独立したスムーステップ ミックスに対して、フェードの間に厳密な探求し、ループ。 プリロードされたインスタンスのみを一元化しました。 DAW、リスニング、期限テストはありません。 次に、CV銀行の明示的なクロス言語の電話分割を確認します。


[歌う vowel glides](../examples/sdk/offline-singing/clap/formant-instrument.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing/vowel_glide.hppの計画VowelGlideおよび例/main.cpp。 CLAP例 0.28.0例/sdk/offline-sing/clap/live_phrase.hpp と check_live_formants.cpp. Windowsのx64 LLVM-MinGW 23.1.6 C++17/20。 5つのエキスプリシットIPAまたはARPAbetヌクライ、オプトイン5-vowel近似。 合成PCMは手動で分裂単位に一致し、44.1/48/96 kHzでテンポの変更の後で見ます。 自動読書、生産DAWか聞くテスト無し。 次は、ソースの実証と記録されたCVのルックアップを確認します。


[歌う記録されたグライド](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカル変更を開発 CLAP例 0.29.0例/sdk/offline-sing/clap/recorded_glide.hpp, check_live_formants.cpp と check_bank_note.py --tracking --clap. Windows x64 LLVM-MinGW 23.1.6 C++17 日本語録音、C++20 校正エイリアス。 S AY と IPA を 1 つのノート、120 から 80 BPM、113 フレーム ブロック、正確な直接 MIDI と 2 で 44.1/48/96 kHz で探します。 自動読書、生産DAWか聞くテスト無し。 続いて、記録されたルーティングをミックスしたフレーズに拡張します。


[歌う記録されたフレーズ](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカル変更を開発 CLAP例 0.30.0例/sdk/offline-sing/clap/recorded_glide.hpp RecordedPhrase, live_tempo.hpp attackFrame, check_live_formants.cpp via check_bank_note.py --tracking --clap. Windowsのx64 LLVM-MinGW 23.1.6 C++17の私的な日本語の録音およびC++20の口径測定のaliases。 3つのノート、4つの単位、日本の読書/explicit S AY/kana、テンポ ステップ、レガトおよび残り。 127フレームのプレーバックは直接MIDIに一致しました、4つは44.1/48/96 kHzで厳密な見ます。 1つのキー、辞書無し、DAWまたはリスニングテスト。 次は、ピッチ変更と音声を再選択して混合フレーズをチェックします。


[記録されたピッチを歌うこと](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカル変更を開発 CLAP例 0.31.0例/sdk/offline-sing/clap/recorded_pitch_bank.hpp, record_glide.hppとcheck_live_formants.cpp via check_bank_note.py --tracking --clap. Windowsのx64 LLVM-MinGW 23.1.6 C++17の私的な日本語の録音およびC++20の口径測定のaliases。 3つのキー、4つのノート、5つの単位。 演算/合成/中盤選択で録音、44.1/48/96 kHzの4つの位置を正確に調べます。 DAWやリスニングテストは行いません。 別の記録された銀行を渡るconsonantのルーティングを次点検して下さい。


[歌う記録キャスト](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカル変更を開発 CLAP例 0.32.0例/sdk/offline-sing/clap/recorded_cast.hpp と check_live_formants.cpp は check_bank_note.py --tracking --clap を経由します。 Windows x64 LLVM-MinGW 23.1.6 C++17 1つのプライベートな日本のコレクションは、2つの部分的な銀行、C++20の口径測定のエイリアスに分割します。 チャンネル1と3、3つのキー、4つのノート、5つのユニット、変更されたピックアップ。 97フレームの再生と5は、44.1/48 / 96 kHzで一致する直接MIDIを求める。 実際の歌手、DAW、リスニングテストは別々にありません。 次は、明示的な診断処理でクロス言語の共鳴マッピングを確認します。


[英語のCVを歌う](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカルの変更を開発します。 sdk/sing-dsp/include/ostf/singing/japanese_cv.hppプラン日本語CVと例/main.cpp、CLAP例 0.33.0例/sdk /オフラインシンギング/clap/recorded_glide.hpp、check_live_formants.cppとcheck_bank_note.py --tracking --clap.clap.hpp. Windowsのx64 LLVM-MinGW 23.1.6は、AAの前にC++17/20コンシューマー23 IPA/ARPAbetのオンセットをインストールしました。 C++17日本語の録音とC++20の校正エイリアスTH AA、SH IY、N AA、M AAはカナPCMと一致し、44.1/48/96 kHzで2つの検索を行います。 辞書、DAW、リスニングテストはありません。 次に、マルチホンのオンセットとコダのタイミングを確認します。


[歌う英語グループ](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501 +ローカルの変更を開発します。 sdk/singing-dsp/include/ostf/sing/japanese_cv.hppプラン日本語Syllableと例/main.cpp、CLAP例 0.34.0例/sdk /オフラインスイング/clap/recorded_glide.hpp、録画_cast.hppとcheck_live_formants.cpp via check_bank_notes-noteclap-set --clap Windowsのx64 LLVM-MinGW 23.1.6はC++17/20の消費者を取付けました。 S K AY N 2つのexplicit AAサポート母音、録音されたカナターゲット300/600/1027/1200のダニが付いている。 C++17 日本語録画、C++20校正、113フレームブロック、4 は 44.1/48/96 kHz で直接 MIDI と同一です。 自動セグメンテーション、DAW、リスニングテストはありません。 次に、許可されたグループが存在しない場合、ホストのタイミングを検証します。


[自動タイミングを歌う](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501 +ローカルの変更を開発します。 sdk/sing-dsp/include/ostf/sing/japanese_cv.hpp timeJapaneseSyllable と example/main.cpp、CLAP の例 0.35.0 例/sdk / オフライン歌う/clap/recorded_glide.hpp、live_tempo.hpp と check_live_formants.cpp を check_bank_lapnoteset --clap Windowsのx64 LLVM-MinGW 23.1.6はC++17/20の消費者を取付けました。 Explicit S K AY N、AA サポートおよび自動タイミング。 日本語の録音 C++17 および校正エイリアス C++20 を 44.1/48/96 kHz、79-frame 再生、4 でマッチした直接 MIDI を求める。 単語のルックアップ、リスニング、またはDAWテストはありません。 次に、複数のsyllables と host lexicon 入力を検証します。


[ホスト辞書を歌う](../examples/sdk/offline-singing/clap/formant-instrument.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing/word_pronunciation.hppの解決方法発音および例/main.cpp。 CLAP例 0.36.0 例/sdk/offline-sing/clap/recorded_words.hpp と check_live_formants.cpp は check_bank_note.py --tracking --clap を経由します。 Windows x64 LLVM-MinGW 23.1.6 は C++17/20 をインストールしました。 2つのホストエントリ、 3つのノートの4つのsyllable、日本語の録音C++17および校正エイリアスC++20 44.1/48/96 kHzで。 97フレームの再生と3は、一致した直接MIDIを求めています。 一般的な辞書、リスニング、DAWテストはありません。 次に、手動のsyllable編集と明示的なタイミングを検証します。


[単語の修正を歌う](../examples/sdk/offline-singing/clap/formant-instrument.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing/word_pronunciation.hpp reviseWordPronunciationおよび例/main.cpp。 CLAP例 0.37.0 例/sdk/offline-sing/clap/recorded_words.hpp と check_live_formants.cpp を check_bank_note.py --tracking --clap. Windowsのx64 LLVM-MinGW 23.1.6はC++17/20を再配置しました。 2秒目のシラブルとターゲットティック810〜930を840でテンポ全体に変更しました。 日本語の録音 C++17 および校正エイリアス C++20 で 44.1/48/96 kHz. 変更されていない接頭辞、97フレームの再生は直接MIDIに一致しました、準備は995一致した連続的なPCMを捜します。 ゼロリプレイの予算はチェックポイントが必要です。 ステープル編集は拒否されました。 DAWやリスニングテストはありません。 次に、未指定の辞書トークン入力を確認します。


[歌う英語のsyllableの境界](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカルの変更を開発します。 sdk/sing-dsp/include/ostf/sing/word_pronunciation.hpp splitEnglishWord と example/main.cpp. CLAP例 0.38.0例/sdk/offline-sing/clap/check_live_formants.cpp を check_bank_note.py --tracking --clap 経由で出力します。 Windowsのx64 LLVM-MinGW 23.1.6はC++17/20を再配置しました。 フラット M AA1 M AH0 は、プリスプリットユニットにマッチし、ストール応力を拒絶しました。 直接MIDIにマッチした3つのノートの4つのsyllablesは日本語の録音C++17および口径測定のaliases C++20を44.1/48/96 kHzで捜します。 ストレスメタデータのみ。 DAWやリスニングテストはありません。 次は、持続的な動脈硬化時にオプトイン応力を検証します。


[静電気ストレスの対処](../examples/sdk/offline-singing/clap/formant-instrument.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing/vocal_player.hppのVocalStressおよび例/main.cpp。 CLAP例 0.39.0例/sdk/offline-sing/clap/recorded_words.hpp live_recall.hpp ライブ_formants.h/.cpp check_live_formants。cpp は check_bank_note.py --tracking --clap を経由します。 Windowsのx64 LLVM-MinGW 23.1.6はC++17/20を再配置しました。 任意 syllable ごとの最初の非サポート パケット。 日本語の録音 C++17 および校正エイリアス C++20 で 44.1/48/96 kHz. RMS と 1024 以上のフレームをティックス 420 と 1050 約 1.06 と 0.94. 995 と 97 のフレーム ブロックをマッチさせた準備ができました。 手動アクセントの衝突は拒絶しました。 ピッチコントロールは、ストレスなく比較し、制御します。 DAWやリスニングテストはありません。 次に、作者のカナアライメントを英語のsyllablesで扱います。


[カタカナのアライメントを歌う](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカル変更を開発。 sdk/sing-dsp/include/ostf/sing/katakana_word.hpp alignKatakanaWord と example/main.cpp. CLAP例 0.40.0例/sdk/offline-sing/clap/recorded_words.hpp check_live_formants.cpp via check_bank_note.py --tracking --clap. Windowsのx64 LLVM-MinGW 23.1.6はC++17/20を再配置しました。 ない、通り、ライト、手および少しのための直線テスト。 作者のママは、テンポ、113フレームブロック全体で直接MIDIと一致し、日本語の録音C++17と校正エイリアスC++20を44.1/48/96 kHzで995を求める準備をしました。 間違ったバージョンと部分的なマッチは、事前の計画を維持しました。 限定カナ、ホストのタイミング、DAWやリスニングテストなし。 次に、整列したカナの重みのあるタイミングを検証します。


[カタカナのタイミングを歌う](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカル変更を開発。 sdk/sing-dsp/include/ostf/sing/katakana_word.hpp timeKatakanaWord と example/main.cpp. CLAP例 0.41.0例/sdk/offline-sing/clap/recorded_words.hpp check_live_formants.cpp via check_bank_note.py --tracking --clap. Windowsのx64 LLVM-MinGW 23.1.6はC++17/20を再配置しました。 ロングマークとプライマリストレスは、810から995に2番目のターゲットを、840でテンポの変化を移動させ、明示的なターゲット930を保持しました。 直接MIDI、113フレームブロック、準備は、C++17の録音とC++20を44.1/48/96 kHzで校正したエイリアスC++20と合わせた1050を求める。 限定アライメント カナ、DAW、リスニングテストなし。 次に、辞書なしでリテラル読書のタイミングを検証します。


[歌うリテラルカナ](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカルの変更を開発する。 sdk/sing-dsp/include/ostf/sing/kana_word.hpp readKanaWord, timeKanaWord と example/main.cpp. CLAP例 0.42.0例/sdk/offline-sing/clap/recorded_words.hpp check_live_formants.cpp via check_bank_note.py --tracking --clap. Windowsのx64 LLVM-MinGW 23.1.6はC++17/20を再配置しました。 辞書なしで読み、表示から文字のかな。 2番目のターゲットは、840でテンポ全体で947をチェックします。 直接MIDI、113フレームブロック、準備は、C++17の録音とC++20を44.1/48/96 kHzで校正したエイリアスC++20と合わせた1050を求める。 銀行の行と小津の保存先の計画を欠くこと。 限定カナ、DAW、リスニングテストなし。 次に明示的な閉鎖間隔を扱います。


[歌うかなクロージャ](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカルの変更を開発します。 sdk/sing-dsp/include/ostf/sing/kana_word.hpp とボーカル_player.hpp closeVowel、例/main.cpp。 CLAP例 0.43.0例/sdk/offline-sing/clap/recorded_words.hpp live_formants.cpp live_recall.hpp check_live_formants。cpp via check_bank_note.py --tracking --clap. Windows x64 LLVM-MinGW 23.1.6 は C++17/20 を再配置しました。 840 のテンポ全体で 894 のためのピックアップまでダニ 700 からの 3 つの ms のランプおよび沈黙。 直接MIDI、113フレームブロックと準備は、日本語の録音C++17と校正エイリアスC++20と44.1/48/96 kHzで760と1050のマッチングを求めています。 最初か繰り返された閉鎖、隔離されたfricative、DAWまたは聞くテスト無し。 次回のチェックは、fricative材料とタッチゲートを保持しました。


[ビングのfricativeのホールド](../examples/sdk/offline-singing/clap/formant-instrument.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing/vocal_player.hppのVocalFricativeおよび例/main.cpp。 CLAP例 0.44.0例/sdk/offline-sing/clap/recorded_words.hpp live_formants.cpp live_recall.hpp check_live_formants。cpp via check_bank_note.py --tracking --clap. Windowsのx64 LLVM-MinGW 23.1.6はC++17/20を再配置しました。 ガードされたループ境界、1つの保持されたゲートおよび2つの接触ゲートは、残りを拒絶します。 直接MIDI、113フレームブロック、準備は、C++17と校正エイリアスC++20を44.1/48/96 kHzで、740と1050を合わせます。 ピックアップの中央半分だけをテストします。 音質、DAW、リスニングテストはありません。 次に、歌手の交互とルーティングの編集を検証して、fricative を保持します。


[ビングのfricativeルーティング](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカル変更を開発 CLAP例 0.45.0例/sdk/offline-sing/clap/live_formants.h live_formants。cpp live_timeline.hpp live_tempo.hpp check_live_formant.cpp via check_bank_note.py --tracking --clap. Windowsのx64 LLVM-MinGW 23.1.6。 C++17 日本語銀行とC++20校正エイリアス44.1/48/96 kHz、1つのソースと2つのテスト識別子のハーフ振幅代替ピックアップ。 初期のスイッチと準備は、マッチした新鮮な復元を求めます。 CC22保持所有者、不当なタッチ攻撃を拒否しました。 検出される1フレームの窓の変更。 独立した2人の歌手、DAWまたはリスニングテストはありません。 次に、テンポの編集とプログラム固有のピックアップの変更後の閉鎖時刻を確認します。


[歌う閉鎖のタイミング](../examples/sdk/offline-singing/clap/formant-instrument.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing/held_timing.hppの有効なClosureWindow、例/main.cpp。 CLAP例 0.46.0例/sdk/offline-sing/clap/live_tempo.hpp live_recall.hpp record_words.hpp check_live_formants.cpp via check_bank_note.py --tracking --clap. Windowsのx64 LLVM-MinGW 23.1.6 C++17の日本銀行およびC++20口径測定のaliases、44.1/48/96のkHz。 代替ピックアップ+480ソースフレーム。 テンポリビジョンは、新鮮なリコールと直接MIDIにマッチしました。 ショートクロージャは、保持ノートの長さの編集を拒否しました。 2つの独立した録音された歌手、DAWまたはリスニングテストはありません。 次に、チャンネルの編集をオーバーラップし、クロージャ中にリセットします。


[ポリフォニーを歌う](../examples/sdk/offline-singing/clap/formant-instrument.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing/vocal_polyphony.hpp およびボーカル_player.hpp、例/main.cpp。 CLAP 0.47.0例/sdk/offline-sing/clap/live_formants.cpp live_formants。h check_live_formant.cpp. Windowsのx64 LLVM-MinGW 23.1.6 C++17およびC++20 44.1/48/96 kHzで。 タグ付き unison, 持続, 16 SDK のメモとオーバーフロー拒否. 同じチャンネルの2キーフォーマントPCMは、CC11、ベンド、クロージャ、チェックポイントと別々のレンダリングの合計を等しい。 check_bank_note.py --tracking --clap を使って、デフォルトの単一行の日本語の録音と校正の回帰。 ホストは各負荷で選ぶ必要があります。 DAW、期限、リスニングテストはありません。 次に、リコールと編集でポリフォニックな歌詞ルーティングをアドレスします。


[ポリフォニックリコールを歌う](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカル変更を開発 CLAP 0.48.0例/sdk/offline-sing/clap/live_formants.cpp live_formants。hpp live_recall.hpp live/timeline.hpp ライブ_tempo.hpp and check_live_formant.cpp. Windowsのx64 LLVM-MinGW 23.1.6 C++17およびC++20 44.1/48/96 kHzで。 2つの合成プログラム、MIDIキー60と67、4列、テンポ120〜80。 オーバーラップ閉鎖中にプログラムの編集とチェックポイントは、復元されたPCMと一致しました。 44.1 kHz の丸みを補正した後、キー 60 だけをティック 256 マッチした新鮮なレンダリングにストレッチします。 C++17/20 check_live_keys.cpp は、プールの制限をサステナブルでカバーします。 check_bank_note.py --tracking --clap によるデフォルトの日本の銀行と校正の回帰。 チャネルごとの1つの順序の叙事詩のリスト。 市販のDAW、期限、リスニングテストは不要。 次のテストは、同時録音歌手と一キーの歌詞を驚かせたピックアップで同時録音します。


[レコーディングアンサンブルを歌う](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカル変更を開発 CLAP例 0.49.0例/sdk/offline-sing/clap/recorded_cast.hpp RecordedCast::prepareEnsemble、live_formants.cpp、check_bank_note.py --tracking --clap。 Windowsのx64 LLVM-MinGW 23.1.6のC++17は2セットに割れる日本銀行、C++20口径測定のaliases。 チャンネル1と3、独立した歌詞、120〜80 BPM、同時ボイスターゲットと別々のピックアップ。 48 kHz では、別々の信号は 46180 のフレームの非ゼロでした。 録音と 50578 のキャリブレーションで。 PCM を 127 フレームブロックの 44.1/48/96 kHz のマニュアル MIDI レンダーの合計と 5 個のシークで組み合わせました。 1行以内に重なり、近似が拒否されました。 独立して録音された歌手、外部DAW、またはリスニングテストはありません。 次に、リンクされたノートオフが変数ピックアップに従うときに歌手の変更を処理します。


[シンギングリンク解除](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカル変更を開発 CLAP例:0.50.0例/sdk/offline-sing/clap/recorded_cast.hpp live_recall.hpp ライブ_tempo.hpplive_formants.cpp check_live_keys.cpp チェック_live_formant.cpp via check_bank_note.py --tracking --clap. Windows x64 LLVM-MinGW 23.1.6、C++17 1日本語録音セットとC++20校正エイリアス、44.1/48/96 kHz。 リンクされたリリースと攻撃は、テンポステップでプログラムの選択に従います。 ライブスイッチ、準備されたスコアの回復、直接MIDIは作り出された同じ作り出されたサンプルを捜します。 ホストの丸めが1つのフレームを加えても、オーファン、間違ったキー/チャネル、階段積み込みおよびゼロギャップを注入して下さい。 独立した録音された歌手、DAW、またはリスニングテストはありません。 次に、インターチャネルプログラムの編集をオーバーラップする呼吸を検証します。


[呼吸の継続を歌う](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカル変更を開発 CLAP例 0.51.0例/sdk/offline-sing/clap/live_formants.cpp live_formants。hpp live_recall.hpp live/tempo.hpp ライブ_timeline.hpp check_live_formant.cpp を check_live/breaths.py 経由で実行します。 Windows x64 LLVM-MinGW 23.1.6 C++17/20、44.1/48/96 kHz 3840-frame Python SDK は息を吹きます。 チャンネル 1 チェックボックスでプログラムスイッチを渡るインハレやエクスハレー, 同時チャンネル 2 エクスハレード, 120 宛先 80 BPM ティック 36. ライブチェンジ、準備された修復、42と72で探して、ティック60のサンプル識別子でスイッチを遅延させました。 チャネルごとの1つの呼吸。 デフォルトはスコープされたスイッチで停止します。 また0.50.0 C++17ホスト---breathsを0.51.0プラグインで渡しました。 実際のDAW、リスニング、期限テストはありません。 次は、同時呼吸ゲートとホストの編集で録音ノートピックアップを検証します。


[息をのむようなピックアップ](../examples/sdk/offline-singing/clap/formant-instrument.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing/held_timing.hppの計画BreathGateおよび例/main.cpp。 CLAP 0.52.0例/sdk/offline-sing/clap/live_tempo.hpp live_recall.hpp ライブ_formants.cpp check_live_keys.cpp チェック_live_formants。cpp による check_bank_note.py --tracking --clap と check_live.breaths.py. Windowsのx64 LLVM-MinGW 23.1.6 C++17の日本語録音セットおよびC++20の口径測定の調子44.1/48/96 kHz。 選択されたピックアップ、ライブセレクション、復元されたイベント、マニュアル MIDI の初期呼吸フェード、マッチした検索を行います。 保存されている明示的な重複制御。 CC22 ワーカーテストには、別のチャネルが含まれます。 独立した録音された歌手、DAW、期限またはリスニングテストはありません。 次のサポートは、保持ノートを編集するときに、依存したCC22と呼吸ゲートを一緒に移動します。


[Singinging は呼吸の編集を握りました](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカル変更を開発 CLAP例0.53.0例/sdk/offline-sing/clap/live_tempo.hppステージヘルド、live_formants.cpp、check_live_keys.cpp, check_live_formant.cpp via check_live\breaths.py. ウィンドウズ x64 LLVM-MinGW 23.1.6 C++17/20 で 44.1/48/96 kHz. CC20/21と合成2チャンネルの編集とプログラムスイッチは、新鮮なMIDIスコアPCMと一致し、取得をカットします。 不十分なパケットと古い古いオーディオを保持した過去の変更。 回帰チェック_bank_note.py --C++17 1つの日本銀行とC++20校正で --clapを追跡します。 DAW、リスニング、期限の検証は行いません。 次に、タイムド合成の行を式ウィンドウで編集する時間を確認します。


[IPA編集時間を短縮](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカル変更を開発 CLAP例 0.54.0例/sdk/offline-sing/clap/live_phrase.hpp LivePhrase::resizeHeld, live_formants.cpp, check_live_formant.cpp. Windows x64 LLVM-MinGW 23.1.6 C++17/20 最小ホスト 44.1/48/96 kHz. 合成タイムドIPAは、テンポステップを横断し、ピックアップ内の拡張を短縮しました。 手動ダニの参照、5つのmsの手引き、32/64/128フレームは切口を準備し、確認された見ます。 オフグリッドのオンセット、過去の攻撃境界、重なり、固定ゲートの競合は拒否されました。 実際のDAW、リスニング、録音ボイスのサイズ変更、期限の検証はありません。 次に、外部ジェスチャーを調整し、タイムド編集でウィンドウをアクセントにします。


[シンギング式編集](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカル変更を開発 CLAP例 0.55.0例/sdk/offline-sing/clap/live_score.hpp LiveScore::resizeHeld、live_formants.cpp、check_live_formant.cpp および check_live_sコア.py. Windows x64 LLVM-MinGW 23.1.6 C++17/20 最小ホスト 44.1/48/96 kHz. ステップまたはリニアピッチまたはスクープ/ビブラト/フォールでテンポ変化する合成IPA、プラスアクセント。 PCMは独立したティック割り当てと古いプレフィックスに一致し、マッチした、ショートウィンドウは拒否しました。 実際のDAW、リスニング、アクティブジェスチャーエンベロープの継続性、録音されたボイスリサイズまたは期限の検証はありません。 次のチェックは、アクティブな式ウィンドウとライブハンドオフの内側にカットします。


[歌うジェスチャー参加](../examples/sdk/offline-singing/clap/formant-instrument.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing/pitch_gesture.hppのjoinPitchGesturesおよび例/main.cpp。 CLAP例 0.56.0例/sdk/offline-sing/clap/live_score.hpp LiveScore::resizeHeld, live_formants.cpp, check_live_formants。cpp と check_live'score.py.py. Windowsのx64 LLVM-MinGW 23.1.6 CMake 4.5.1は44.1/48/96 kHzでC++17/20の消費者およびCLAPのホストを取付けました。 総合的な重複の振動、落下およびアクセント。 PCMプレフィックスは、拡張機能にマッチし、ハンドオフの短縮、準備、マッチド、ステープルカーブ、レートの拒否にマッチしました。 実際のDAW、リスニング、録音音声のサイズ変更、期限の検証はありません。 次のハンドルはアクセントの解放の中の編集を得ます。


[Singingingのアクセント解放](../examples/sdk/offline-singing/clap/formant-instrument.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing/vocal_player.hppのVocalAccent:resizeHeldおよび例/main.cpp。 CLAP例0.57.0例/sdk/offline-sing/clap/live_score.hpp、live_formants.h/.cpp OSTF_LIVE_ACCENT_EDITS_V1、check_live_formant.cppとcheck_live.score.py。 Windows x64 LLVM-MinGW 23.1.6 C++17/20、44.1/48/96 kHz。 オーバーラップ編集、振動/フォールハンドオフの合成ゲインプレフィックスをobsoleteのノートを横断し、検索し、無効な履歴。 Recompile C++ プレビュー 消費者、アクセントごとの8つの編集。 実際のDAW、リスニング、録音音声のサイズ変更、期限の検証はありません。 続いて、全16台のライブ MIDI レーンを占有する際の音声交換を行います。


[ライブボイス交換を歌う](../examples/sdk/offline-singing/clap/formant-instrument.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing/vocal_polyphony.hppのディスパッチReplacingFirst、vocal_player.hppおよび例/main.cpp。 CLAP例 0.58.0例/sdk/offline-sing/clap/live_formants.h/.cpp OSTF_LIVE_REPLACEMENT_V1、check_live_formant.cpp、check_ive_score.py。 Windows x64 LLVM-MinGW 23.1.6 C++17/20、44.1/48/96 kHz。 合成ライブ MIDI, 第17回攻撃デフォルト拒否または明示的な置換, per-channel control, stale Note-off, mislyric カーソル, resourcematch と 参照. 実際のDAW、リスニング、期限の検証はありません。 次のアドレス 保存スコア検証と明示的に要求された置換のためのキーの所有権。


[保存されたボイス交換の歌うこと](../examples/sdk/offline-singing/clap/formant-instrument.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing/vocal_polyphony.hppのdeterministic車線再使用。 CLAP例 0.59.0例/sdk/offline-sing/clap/live_formants.h/.cpp OSTF_LIVE_REPLACEMENT_MODE_V1、live_recall.hpp、live_timeline.hpp, check_live_keys.cpp, check@live_formants.cPP, checklive_concore.py.py. Windows x64 LLVM-MinGW 23.1.6 C++17/20、44.1/48/96 kHz。 合成保存されたイベントは、直接MIDIと3を組み合わせ、テンポ変化、CC22、ストールオフを乗り越えます。 ピックアップの注文を拒絶し、不変の継続。 実際のDAW、リスニング、期限の検証はありません。 次に、録音された歌手の割り当てとプログラムの変更を交換中に確認します。


[歌う買収プログラム](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカル変更を開発 CLAP例0.60.0例/sdk/offline-sing/clap/live_formants.cpp, live_recall.hpp, live/timeline.hpp., live_tempo.hpp , check_live_keys.cpp , Check_live_formant.cpp via check_bank_note.py --tracking --clap. Windowsのx64 LLVM-MinGW 23.1.6 C++17 1つの日本のソース銀行およびC++20の口径測定の調子、44.1/48/96 kHz。 ペダルとCC22でチェックしたオリジナルプログラム。 ライブセレクションマッチしたマニュアルのMIDIと4つにマッチした16本コードの2つの置換。 同じソースからの異なるピックアップ。 独立した録音された歌手、DAW、リスニングまたは期限の検証はありません。 次に、CV 録画が欠落しているときに録画した声で、明示的な合成共鳴者を調査します。


[合成のオンセットが付いている録音されたvowelを歌うこと](../examples/sdk/offline-singing/clap/formant-instrument.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing/recorded_cv.hpp RecordedCV::prepareおよび例/main.cpp。 CLAP例0.61.0例/sdk/offline-sing/clap/recorded_onset.hpp、live_formants.cpp、check_bank_note.py --tracking --clap. Windows x64 LLVM-MinGW 23.1.6 C++17 1つの日本語の録音セットとC++20の口径測定の調子、44.1/48/96 kHz。 /i / を録音する前に合成 /k/ と 50 ms のピックアップをテンポステップ、マニュアル MIDI と 3 でマッチします。 正確な録音優先順位付け, 提案, 間違ったバージョン, 重複し、未サポートのオンセットチェック. 144フレーム直後のVowelバイト。 実際のDAW、リスニング、期限の検証はありません。 次回は、マルチユニット録画フレーズでCVを欠落させるサポートを実施しました。


[記録されたフレーズを1単位の同意で歌う](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカル変更を開発 CLAP例0.62.0例/sdk/offline-sing/clap/recorded_onset.hpp RecordedOnsetLine::prepare、live_formants.cpp、check_bank_note.py --tracking --clap。 Windows x64 LLVM-MinGW 23.1.6 C++17 1つの日本語の録音セットとC++20の口径測定の調子、44.1/48/96 kHz。 厳密に生成された攻撃、リンクオフ/オン、レスト、テンポステップと6つの2つのCC22の変更は、一致するマニュアルMIDIを探します。 一貫性、パケットの予算、オーバーラップ、未サポートのオンセットチェック。 実際のDAW、リスニング、期限の検証はありません。 次に、記録された鼻の攻撃と持続的な鼻の体を比較します。


[記録された鼻の持続の歌うこと](../examples/sdk/offline-singing/clap/formant-instrument.md) · 6fa7fc501 +ローカルの変更を開発します。 sdk/sing-dsp/include/ostf/sing/recorded_nasal.hpp RecordedNasal:prepare、例/main.cppと例/sdk /オフラインセーリング/clap/recorde_alias.py allow_nasAL=True、check_bank_note.py --nasal、check_pensal、recorded-clap_alias。 Windowsのx64 LLVM-MinGW 23.1.6 C++17/20は消費者CTestおよびCLAP例0.62.0を取付けました。 MIDI 65でモザイク鼻に1つのプライベートな日本の銀行のma, トリムドリード, CC22を開催, プラス別の220 Hzの校正接頭辞. 113/257フレームPCMは、44.1/48/96 kHzで一致しました. DAWやリスニングテストはありません。 別のスペクトルの応力は期限を逃しました。 次に、録音した鼻の接頭辞をピッチとテンポの変更で独立して確認します。


[鼻接接接頭調整](../examples/sdk/offline-singing/clap/formant-instrument.md) · 6fa7fc501 +ローカルの変更を開発します。 sdk/sing-dsp/include/ostf/sing/recorded_nasal.hpp RecordedNasalAttack:prepare と example/main.cpp、例/sdk /offline-sing/clap/recorde_nasAL_link.hpp、check_bank_note.py --nasal-m/al-m-nassal-n-clap/check.hpp.hpp と check_bank_press.py --anasal-nasal_nas-m/main.n-main.clap-nas と checkn-nasn-sal-main.hpp Windowsのx64 LLVM-MinGW 23.1.6はC++17/20の消費者CTest、口径測定のMIDI 55に57の最高の絶対PCMの間違い4.24389e-5をフレーム96.1199で取付けました。 CLAP例0.62.0、プライベートな日本の銀行。 測定された鼻接頭辞 m 62.8637 と n 62.5244 に MIDI 65 に 48 kHz で記録されたモザイク鼻に結合する前に。 CC22、テンポステップ120〜80 BPM 26 ms接尾辞、曲がり、6 は 44.1/48/96 kHz で一致したマニュアル MIDI を求めています。 出典範囲 ホスト検証、帳票移動。 実際のDAW、リスニング、期限保証はありません。 次に、録音されたボイスストップをホスト承認境界と比較します。


[孤立したボイスストップを歌う](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501 +ローカルの変更を開発します。 sdk/sing-dsp/include/ostf/sing/vocal_stop.hppと例/main.cpp、例/sdk /オフラインの歌/clap/live_formants.hと.cpp OSTF_LIVE_STOP_V1、live_recall.hpp、live_tempo.hpp, check_live_preformants.clap.clap_pretant.hp_app.cpp.cppおよび.cpp_pret_app_sets.hp.hp Windows x64 LLVM-MinGW 23.1.6 は C++17/20 CTest をインストールしました。 CLAP例0.63.0、1つのプライベート・ジャパン・バンク、b d g (IPA U+0261)、MIDI 65。 ピックアップまでの96のソース・フレーム、3120合計。 ループなし、80 ms からチェックされたサイレンスがオフに注意してください。 テンポ120〜80 BPMと6は、44.1/48/96 kHzで一致したマニュアルMIDIを求める。 DAWやリスニングテストはありません。 期限保証はありません。 次のサポートは、録画バーストが利用できない場合は、明示的に選択された合成リリースをサポートしています。


[生成されたボイスストップを歌う](../examples/sdk/offline-singing/clap/formant-instrument.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing/vocal_stop::synthesize、formant_syllable.hppおよび例/main.cpp、例/sdk-offline-sing/clap/live_formants.h および.cpp OSTF_LIVE_SYNTH_TOP_vresh_v_v_resh_react_vreactus.hpp および live_clap_formantss.hpp.clap/clap_live_formants.h と live_v.hpp_v.clap_v_live_live_vclap_premend_v_sp_v=react_sp&v_v=v=v_vnbsp&v=vclap=v=clap_sp=vcpp.html Windows x64 LLVM-MinGW 23.1.6 は C++17/20 CTest をインストールしました。 CLAP例0.64.0。 Explicit b d g (U+0261)、2つの合成プログラム、65 ms、テンポの変更、6 は 44.1/48/96 kHz で一致したマニュアル MIDI を求める。 再選択、スケール、シード編集後のリソースチェック。 記録された --stops は再実行します。 DAW、リスニング、期限保証はありません。 次は、ホスト選択された録音ウィンドウで独立した無声共鳴者をチェックします。


[孤立した無声共鳴剤を歌うこと](../examples/sdk/offline-singing/clap/formant-instrument.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing/vocal_stop.hpp は、Unvoiced および合成Unvoicated、例/main.cpp、例/sdk-offline-sing/clap/live_formants.h および .cpp OSTF_LIVE_UNVOICED_V1、live_recallback.cpp を生成します。 Windowsのx64 LLVM-MinGW 23.1.6はC++17/20 CTest、10の生成されたオンセット、記録された口径測定の圧縮および重複を取付けました。 CLAP例0.65.0。 1つのプライベート・ジャパン・バンクと2つのシンセ・プログラム、s k h、65 ms、テンポ・チェンジ、6 つは 44.1/48/96 kHz で一致させたマニュアル MIDI を捜します。 録音と生成された音声は再実行を停止します。 DAW、リスニング、期限保証はありません。 次に、ホスト承認されたクロス言語の分離された共鳴マッピングを検査します。


[孤立した英語のコンサルタントを歌う](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501 +ローカルの変更を開発します。 sdk/sing-dsp/include/ostf/sing/japanese_cv.hppプランJapaneseConsonantと例/main.cpp、例/sdk-offline-sing/clap/isolated_line.hpp、live_formants.cppとcheck_live_formant.cpp --generated-stop-stop/-generated--stop-unic-unic.go-unic_unic-to-unic/v.n-unicon/ Windows x64 LLVM-MinGW 23.1.6 は C++17/20 CTest をインストールしました。 24 IPA と ARPAbet は 9 をサポートしていない、3 つの鼻のルートを含むペアをペアリングします。 CLAP 0.66.0、1つのプライベート・ジャパン・バンクおよび2つのシンセ・プログラム。 TH k HH と B d G は、44.1/48/96 kHz で直接日本語 MIDI にマッチし、テンポの変更と 6 個の検索結果が取得しました。 s への TH は承認を必要とします。 保持される源。 DAW、リスニング、期限保証はありません。 次は、英語の携帯電話用の分離した鼻のルートを接続します。


[歌う英語は鼻線を記録しました](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501 + ローカルの変更を開発します。例/sdk/offline-sing/clap/isolated_line.hpp 隔離ライン:::prepareRecorded、live_formants.cpp 0.67.0、check_live_formants.cpp および check_bank_note.py -- 英語版nasals. Windows x64 LLVM-MinGW 23.1.6 C++17/20、1つのプライベートな日本語の録音セット、MIDI 65。 検証済みのプレフィックスと承認されたベラー近似のM k n NG、n時120〜80 BPM、7は44.1/48/96 kHzで手動で組み立てられたSDKパケットにマッチした。 ミスまたは間違った接頭辞、階段の承認、アイデンティティ、バイト予算の拒否。 実際のDAW、リスニング、期限の検証はありません。 次のサポートは、合成プログラムで隔離された英語の鼻のターゲットをサポートします。


[孤立した合成鼻を歌う](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501 +ローカルの変更を開発します。 sdk/singing-dsp/include/ostf/sing/formant_syllable.hpp FormantSyllable:prepareNasalと例/main.cpp。 例/sdk /オフラインスイング/clap/live_formants.h と.cpp OSTF_LIVE_NASAL_V1、孤立した_vip_sintre_hidesintreshre_sint-sintre-sint-insintre_resh.hides.hrace_sintressintreinsintresh.html Windowsのx64 LLVM-MinGW 23.1.6はC++17/20 CTest、3つの異なる鼻の波形とMIDI 36.96のニュートラル制御をインストールしました。 CLAP例 0.68.0、MIDI 65、M k n NG。 nと7の間の2つの合成プログラム、曲げ、120〜80 BPMは、44.1/48 / 96 kHzで一致するマニュアルMIDIを求める。 記録された鼻、声をかけられたおよび無声回帰の箱は再走します。 実際のDAW、リスニング、期限の検証はありません。 次は、分離された声のfricativesとaffricatesを比較します。


[孤立した声優を歌う](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501 +ローカルの変更を開発します。 sdk/singing-dsp/include/ostf/sing/formant_syllable.hpp prepareVoiced、japanese_cv.hpp planSyntheticConsonant、例/main.cpp。 例/sdk /オフラインスイング/clap/live_formants.h と.cpp OSTF_LIVE_VODICE_VICE_Vice_v1, ライブ_v.hPP は、ライブ&n.cpp. Windows x64 LLVM-MinGW 23.1.6 C++17/20 は、MIDI 36.96 で CTest を 9 つの異なるボイスコゾナートにインストールしました。 CLAP 0.69.0、MIDI 65、DH JH L R V W Y Z ZH、k、2つのプログラム、曲げ、テンポ120〜80、7は、44.1/48 / 96 kHzでマニュアルMIDIに一致して求める。 合成のみ。 DAW、リスニング、期限の検証はありません。 次に、接続された英語の単語と、隔離されたルーティングに対するタイミングをチェックします。


[接続された合成言葉を歌う](../examples/sdk/offline-singing/clap/formant-instrument.md) · 6fa7fc501 + ローカルの変更を開発します。例/sdk/offline-sing/clap/synthetic_words.hpp の合成語::prepare、live_formants.cpp 0.70.0、check_live_formants.cpp --synthtics-words。 Windowsのx64 LLVM-MinGW 23.1.6 C++17/20。 読書、表示、直接IPAによる3つの英語の単語。 明示的なカット、自動割り当て、11単位、120〜80 BPM、残り、7は44.1/48/96 kHzで一致したマニュアルMIDIを求める。 準備でチェックされている2つの注射可能な辞書の割り当て。 合成のみ。 ストレスは保持されず、適用されません。 実際のDAW、リスニング、期限の検証はありません。 次に、接続されたユニットを介した注射可能な応力と式をルート化します。


[接続された腸の圧力を歌うこと](../examples/sdk/offline-singing/clap/formant-instrument.md) · 6fa7fc501 +ローカルの変更を開発します。 sdk/singing-dsp/include/ostf/sing/vocal_player.hpp とボーカル_polyphony.hpp articulateStressed、例/main.cpp。 例/sdk /offline-singing/clap/live_formants.h と.cpp OSTF_LIVE_STRESS_JOIN_V1, live_thresh_id は、ライブ&nbsp&n&nbnbsp_vnbsp/snbspbsp&gbsp&bsp&msp&nbdk&nbt&nbpnbspvnbnvnbt=nbspclap&nbmsp&bnbn&n&vnbdpnbnhpnbmnbsp=bsp&pnb=nbnpnb Windowsのx64 LLVM-MinGW 23.1.6 C++17/20はCTestを取付けました。 CLAP例 0.71.0、ボイス/レイン/this、ディクショナリ、ホストセカンダリと無stressed、120から80 BPM、7は44.1/48/96 kHzで一致したマニュアルMIDIを探します。 最大サンプルの絶対PCMエラー8.95e-8または乾燥時間VocalStressに対して以下:vowelインテリアで(オンセットから10msまで)、absは乾いた >=0.01). DAW、リスニング、期限の検証はありません。 次に、接続されたピッチのジェスチャーを、有限の共鳴攻撃でチェックします。


[接続された単語のピッチを歌う](../examples/sdk/offline-singing/clap/formant-instrument.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing/pitch_gesture.hppの切れPitchCurveおよび例/main.cpp。例/sdk-offline-sing/clap/synthetic_words.hpp、live_score.hpp 、live_tempo.hppおよび check_live_formants.cpp -- thetic-thetic-words.hipp. Windowsのx64 LLVM-MinGW 23.1.6 C++17/20はCTest、フレームワイズ 線形およびステップ比較を取付けました。 CLAP例 0.72.0 音声/レイン/シング、ステップ、振動、リニア、ストレス、120〜80 BPM、7 は、44.1/48/96 kHz で一致したマニュアル MIDI とピッチバインディングを求めています。 有限共鳴者はピッチの転置なしで時間を消費します。 DAW、リスニング、期限の検証はありません。 次に、接続された携帯電話を介したダイナミックスと攻撃のアクセントをチェックします。


[レイヤードノートのアクセントを歌う](../examples/sdk/offline-singing/clap/formant-instrument.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing/vocal_player.hpp およびボーカル_polyphony.hpp setNoteAccent および articulateLayered、例/main.cpp。例/sdk /offline-singing/clap/live_formants.h および .cpp OSTF_LIVE_NOTE_NOTE.acent_vid は、sym.cpp をライブ_thetic_id します。 Windowsのx64 LLVM-MinGW 23.1.6 C++17/20はCTest、半分の深さおよびノートのアイデンティティを取付けました。 CLAP 0.73.0 は、ストレス、ピッチ、有限の共鳴剤および 120 から 80 BPM に合成声/rain/sing を合成します。 最大絶対誤差 4.12e-8 以下 versus 事前アクセント PCM 回 電圧: 繰り返し 44.1/48/96 kHz. セブンは、マッチングシーケンシャルPCMを求めています。 DAW、リスニング、期限の検証はありません。 次に、finite 攻撃全体で接続された単語レベルの自動化をチェックします。


[パーノートの広さのカーブを歌うこと](../examples/sdk/offline-singing/clap/formant-instrument.md) · 6fa7fc501 +ローカルの変更を開発します。 sdk/sing-dsp/include/ostf/sing/vocal_player.hpp とボーカル_polyphony.hpp VocalLevelCurve:prepare と setNoteLevelCurves、例/main.cpp。 例/sdk / オフラインスイング/clap/live_formants.h と .cpp OSTF_NOPP_LIVE_LIVE_VORDREVEL_Live_VEL_VOR_NOWORD_VORWORDREW_VORVORD_LIVE_SVEL_SVORVEL_NOPE_VORDE_VORFORD_SWORD は、例えば、sy_VELL_VORGEL_VELD_VAL_VORBEL_VIDEOSTREVAL_NOWEL_V_VORM_VEL、例えば、s Windows x64 LLVM-MinGW 23.1.6 C++17/20 は、CTest をインストールし、同じキーノート ID と別のチャネルをオーバーラップします。 CLAP 0.74.0 の総合的な声/圧力、ピッチ、finite の consonants および 120 から 80 BPM へのrain/sing。 ピーク絶対PCMのエラーは、44.1/48/96 kHzで5.07e-8対線形振幅下。 サイレントインターバルと7人が検証を求めています。 DAW、リスニング、期限の検証はありません。 次に、未準備の MIDI 歌詞の攻撃と準備された再生に対するメモのアイデンティティを保持していることを確認します。


[歌う自動 MIDI の連結](../examples/sdk/offline-singing/clap/formant-instrument.md) · 6fa7fc501 +ローカルの変更を開発します。 sdk/sing-dsp/include/ostf/sing/vocal_player.hpp VocalMidiRunとVocalWheel、例/main.cpp。 例/sdk /オフラインで歌う/clap / live_formants.hと.cpp OSTF_LIVE_MIDI_RUN_V1、合成剣_mithetic_pp。 腕のチェック Windows x64 LLVM-MinGW 23.1.6 C++17/20 は、0, 2, 12, 24 の両エンドポイントポリシーで CTest, 16384 のホイール値をインストールしました。 CLAP 0.75.0 の合成声/rain/sing と 3 の MIDI ゲートマッチした 11 個の展開された行を 44.1/48/96 kHz で 7 件の検索結果を含む。 最初の変更、次の単語の回復および対称的な車輪で丁度テストされた解放。 チャンネルごとにキーを保持し、キーオーダーを準備し、テンポの変更は再準備が必要です。 DAW、リスニング、期限の検証はありません。 次に、独立したリリースで保持キーをオーバーラップする自動行ルーティングを拡張します。


[MIDI の芸術を重くする歌うこと](../examples/sdk/offline-singing/clap/formant-instrument.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing/vocal_polyphony.hppのプレビュー配置、例/main.cpp。例/sdk-offline-sing/clap/live_formants.cppの独立した実行カーソル、syndetic_words.hppはPolyMidiおよびmidiGates、check_liveformants.wを準備します。 Windowsのx64 LLVM-MinGW 23.1.6 C++17/20はCTestを取付けました。 CLAP 0.76.0 MIDI 65 と 67 の合成ボイス/レインオーバーラップは、44.1/48/96 kHz で相応しいソロと一致しました。 トランジションで独立したリリース、4 つは、16 の保留期間の変更と、17 番目の鍵の拒否または置換を試みます。 共有された16の音声、ラインごとの準備されたチャネル、同時同じキーのスコアの入力無し。 DAW、リスニング、期限の検証はありません。 次のチェックは、シンガースイッチを渡る同時自動シラブルの間にプログラムの所有権を保持しました。


[パーノートプログラムの選択を歌う](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカルの変更を開発します。例/sdk/offline-sing/clap/synthetic_words.hpp Gate::program、check_live_formants.cpp --synthtics-words。 Windowsのx64 LLVM-MinGW 23.1.6 C++17/20 CLAP 0.77.0。 2つのチャネルで合成シンガーを重ねると、2つのプログラムの変更で独立したレンダーの合計と4人が44.1/48/96 kHzで探している。 同時イベントの注文、欠落スロット、無効な選択をチェックしました。 DAW、リスニング、期限テストはありません。 次に、事前に割り当てられたピッチなしで、未計画のMIDIキー選択を検証します。


[歌うキーボードの範囲](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカルの変更を開発します。例/sdk/offline-sing/clap/live_formants.h と live_formants。cpp OSTF_LIVE_KEYBOARD_V1、check_live_formants.cpp --synthetic-words. Windows x64 LLVM-MinGW 23.1.6 C++17/20 CLAP例 0.78.0. MIDI 65 と 67 の 2 つのオーバーラップ合成シンガーは、4 人で正確な PCM にマッチしました。 鍵36と96の和紙も44.1/48/96 kHzでマッチ。 チェックされた容量、外側の範囲のスキップおよび厳密な回復。 合成のみ、1024行/キーペア。 C++17 デフォルトホストと check_live_score.py が渡されます。 DAW、リスニング、コールバックの期限テストはありません。 次に、リリックカーソルを独立して、リピート可能なパーキーアーティキュレーションをチェックします。


[パーキーの関節を歌う](../examples/sdk/offline-singing/clap/formant-instrument.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing/vocal_player.hppのVocalKeyMap、例/main.cpp。例/sdk-offline-sing/clap/live_formants.hおよびlive_formants.cpp OSTF_LIVE_KEY_MAP_V1、check_live_formans.cpp --inserts-thetic-words.hおよびre-phase-thetic_ Windowsのx64 LLVM-MinGW 23.1.6はCTest C++17/20 CLAP例0.79.0を取付けました。 プログラムスイッチでソロにマッチした合成シンガーを2回繰り返し、求める。 OSTFPCM1の口径測定の調子は44.1/48/96 kHzで57の69 57の一致させた順次PCMをしました。 重複し、欠落したキーテスト。 プログラムごとのキーごとの1つのグループ。 C++17 デフォルトホストと check_live_score.py が渡されます。 隔離された API インデックスの再生と関連のないアーカイブ/ツール ガイドの相違が残されていないと渡されたチェック。 DAW、リスニング、期限テストはありません。 次に、インスタンスを再構築することなく、MIDIイベントオフセットでアーティキュレーションの変更を確認します。


[再生中の動脈硬化の変化を歌う](../examples/sdk/offline-singing/clap/formant-instrument.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing/vocal_player.hppのVocalKeyChoices、例/main.cpp。例/sdk-offline-sing/clap/live_formants.hおよびlive_formants.cpp OSTF_LIVE_KEY_CHOICES_V1、check_live_formaries.pp --int-thetic-thic-thetics.html Windowsのx64 LLVM-MinGW 23.1.6はCTest C++17/20 CLAP例0.80.0をインストールしました。 フレーム307でOSTFPCM1テストトーンが変更されました。CC22は、44.1/48/96 kHzでテストされた所定の信号、チェックポイント、無効な変更を保存しました。 合成行128、保留と内部行の拒否。 C++17 デフォルトホストと check_live_score.py が渡されます。 隔離された API の再生および渡された、無関係のアーカイブ/ツール ガイドの相違は無接触残しました。 単一の行をプレーする限られた更新を開催。 DAW、リスニング、期限テストはありません。 次に、保留中のノート境界線で自動電話グループを置換することを確認します。


[歌うことはグループの取り替えを握りました](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカルの変更を開発します。例/sdk/offline-sing/clap/live_formants.hとlive_formant.cpp OSTF_LIVE_KEY_CHOICES_V2、check_live_formans.cpp --synthetic-wordsと-phase。 Windowsのx64 LLVM-MinGW 23.1.6 C++17/20 CLAP例0.81.0。 フレーム256で保持された合成グループを置き換えることは、プログラムの変更、リトリガー速度、早期リリース、4が11 / 256フレームとV1の拒絶で、モノとポリの44.1/48 / 96 kHzでスケジュールされたPCMに一致しました。 保留中のグループをキャンセルする1行で置き換えます。 C++17 デフォルトホストと check_live_score.py が渡されます。 シンプルな着心地のヘッドのみ。 DAW、リスニング、期限テストはありません。 次のチェック録画と有限共鳴グループの変更。


[シンギングが共鳴した変化](../examples/sdk/offline-singing/clap/formant-instrument.md) · 6fa7fc501 +ローカルの変更を開発します。 sdk/singing-dsp/include/ostf/sing/vocal_player.hpp とボーカル_polyphony.hpp リトリッガーヘルド、例/main.cpp。 例/sdk /オフラインスイング/clap/live_formants.h と live_formants。cpp OSTF_LIVE_KEY_CHOSICE_CHOSICV3 - 生成 - チェック - 生成されたチェックを生成します。 Windowsのx64 LLVM-MinGW 23.1.6はCTestおよびCLAP例0.82.0 C++17/20を取付けました。 合成およびプライベート CP932 d/k を、単モードおよび多モードの 44.1/48/96 kHz で一致させたスケジュールされた PCM に。 早期リリース、キーアップ拒否、3つの試み、V2の拒絶。 SDK のペダルとノート ID のチェックを分離します。 DAW、リスニング、期限テストはありません。 次回は、開催されたエントリーとエクスプレス・オートメーションの変更を検証します。


[開催された式の変更を歌う](../examples/sdk/offline-singing/clap/formant-instrument.md) · 6fa7fc501 +ローカルの変更を開発します。 sdk/sing-dsp/include/ostf/sing/vocal_player.hpp とボーカル_polyphony.hpp VocalAttackControls と retriggerExpressive、例/main.cpp.例/sdk /オフラインシング/clap/live_formants.h と live_formants。cpp OSTF_LIVE_KEY_KEY_LIVE_Schoice_位相続人 - 位相続人のチェック Windowsのx64 LLVM-MinGW 23.1.6はCTestおよびCLAP例0.83.0 C++17/20を取付けました。 単一モードおよび多モードの 44.1/48/96 kHz でスケジュールされた PCM に合わせられた総合的な記入項目、ピッチ、アクセントおよびレベルは合わせました。 個々のオミッションはPCMを変更しました。 4 つは、V3 の refusal、SDK の無効なオフセット ロールバックを捜します。 C++17 デフォルトホストと check_live_score.py が渡されます。 隔離された API の索引の再生および渡された、無関係のアーカイブ/ツールは左の無接触の相違を導きます。 C++17 プライベート CP932 V3 録画ストップと不正な回帰が渡されました。 DAW、リスニング、期限テストはありません。 次に、記録された表現的な変更を確認し、残りのボイスバンクの制約を特定します。


[記録された式の変更を歌う](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカルの変更を開発します。例/sdk/offline-sing/clap/live_formants.h と live_formants。cpp OSTF_LIVE_NOTE_ACCENT_V2、live_recall.hpp はレイヤー式、check_live_formant.cpp を check_bank_note.py --stop-unvoiced で記録しました。 Windowsのx64 LLVM-MinGW 23.1.6 CLAP例0.84.0 C++17/20。 プライベートCP932 daとkaは、ノートのアクセント、レクチャーの応力、エントリー、ピッチ、およびレベルが予定されているPCMを44.1/48/96 kHzで単モードおよび多モードで保持しました。 個々のオミッションはPCMを変更しました。 エントリーとピッチは、完全なプレフィックスフレームに影響を与えませんでした。 4 つは、V1 の拒絶、無効なオフセット、C++17 の総合的な単語および相退を捜します。 DAW、リスニング、期限テストはありません。 次の調査は、ピッチの独立した持続期間を記録しました。


[歌う記録された声の持続期間](../examples/sdk/offline-singing/clap/formant-instrument.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing/vowel_spectrum.hppのゲート48のコンストラクタ、sourceFrameおよびSend48のボーカル_player.hppの最初のパスのタイミング。例/sdk /オフライン歌うこと/clap/live_formants.hおよびlive_formant.cpp OSTF_LIVE_SUSTAIN_V1、ライブ_HPPは、ライブを呼び出します。 Windowsのx64 LLVM-MinGW 23.1.6 C++17/20はCTestの追跡と直接相対的なRMSを取付けました <=0.000068 ベンドとバイブレーションで。 CLAP例 0.85.0 check_live_formants.cpp --spectrum 220 Hzの広さ 0.152205 と 300-400ms のネイティブ 0.216803 。 check_bank_note.py --stop --unvoiced プライベート da/ka 接頭辞、式と 4 は、両方のモードの 44.1/48/96 kHz で一致している。 最初のスペクトルパスストレッチのみ。 DAW、リスニング、期限テストはありません。 次にテンポマップに期間をバインドし、テンポの編集を確認します。


[歌うテンポ-boundの母音の持続期間](../examples/sdk/offline-singing/clap/formant-instrument.md) · 6fa7fc501 +ローカルの変更を開発します。例/sdk/offline-sing/clap/live_recall.hpp LiveRecall::restoreTimedとlive_tempo.hppイベント:sustain48、CLAP例0.86.0。 Windows x64 LLVM-MinGW 23.1.6 C++17/20 check_live_formants.cpp --spectrum 220 Hz 44.1/48/96 kHzで。 ピックアップ付き120〜80 BPM マニュアル62400ソースフレームと4つの検索、リンクされたリリース分割24000 + 38400、階段マップと欠落したリリースを拒否しました。 並列スペクトルのベンチマークは、96 kHzでオーバーランを見た。 単独C ++17 2 ループのベンド 2000 x 256 レート、オーバーランなし、96 kHz max 2227.9 私達。 C++17 一般的なホスト、check_live_score.py と check_bank_note.py --stops と --unvoiced が渡されます。 DAWやリスニングテストはありません。 次に、オープンエンドのキーボードの持続性を比較します。


[開いたキーボードを歌うことは持続します](../examples/sdk/offline-singing/clap/formant-instrument.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing/vowel_spectrum.hpp ホールドおよびホールドHalf48、vocal_player.hppは維持します。例/sdk-offline-sing/clap/live_formants.hpp OSTF_LIVE_HOLD_V1、live_recallhpp 配達:48 Windowsのx64 LLVM-MinGW 23.1.6 C++17/20はCTestを渡しました取付けました。 C ++17 トラッキングと直接相対 RMS 0.000068 未満の振動と曲がります。 CLAP例 0.87.0 check_live_formants.cpp --spectrum 220 Hz, リリースと4は 44.1/48/96 kHzで探しています。 check_bank_note.py --stop --unvoiced プライベート da/ka と保持された制御とプレフィックス。 DAW、リスニング、期限、フルマイグレーションクレームなし。 次に、ショートゲートの記録されたオンセットタイミングを比較します。


[音声移行を歌う](../examples/sdk/offline-singing/clap/formant-instrument.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing/vowel_spectrum.hpp の開始および stableFrame48/arrivalFrame48、vocal_player.hpp interpolation の境界。例/sdk /offline-singing/clap/live_formants.h およびlive_formant.cpp OSTF_LIVE_OPENING_V1、live_callhpp は、ライブチャット可能。 Windowsのx64 LLVM-MinGW 23.1.6 C++17/20はCTestを渡しました取付けました。 C ++17 トラッキングと直接相対 RMS 0.000068 未満の振動と曲がります。 CLAP例 0.88.0 check_live_formants.cpp --spectrum 220 Hz 振幅 0.149281 対 0.121696 100 ms ボイスゲート、マニュアルおよびテンポ由来の PCM と 4 つは 44.1/48/96 kHz で探しています。 check_bank_note.py --stop --unvoiced プライベート da/ka をテストマーカー、保持制御、プレフィックスでチェックします。 アノテーション不当、DAW、リスニング、期限、フルマイグレーションクレームはありません。 次に、明示的な安定したエンド対ループブレンドを比較します。


[安定した母音エンドポイントの歌うこと](../examples/sdk/offline-singing/clap/formant-instrument.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing/vowel_spectrum.hpp の開始::last48 および lastFrame48 のボーカル_player.hppのループ独立的な持続し、解放。例/sdk /オフライン歌うこと/clap/live_formants.h および live_formants。cpp OSTF_LIVE_OPENING_V2、ライブ_v2:hpp ライブ:hpp Windowsのx64 LLVM-MinGW 23.1.6 C++17/20はCTestを渡しました取付けました。 C++17トラッキングと直接相対RMS 0.000067未満の振動と曲げ。 CLAP例 0.89.0 check_live_formants.cpp --spectrum 220 Hz の finite と open gates, release と 4 は 44.1/48/96 kHz で探しています。 check_bank_note.py --stops --unvoiced の専用 da/ka はテストマーカーで、制御とプレフィックスを保持しました。 アノテーション不当、DAW、リスニング、期限、フルマイグレーションクレームはありません。 次に、ホスト認証された記録銀行のオンセットアライメントを比較します。


[レコーディングされたピックアップ予算を歌う](../examples/sdk/offline-singing/clap/formant-instrument.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing/bank_note.hpp銀行ノート::fitPickupおよびvocal_player.hppはオフセットの時計を償しました。例/sdk /オフラインで歌う/clap/live_recall:::ホストのオートメーションの前にfitPickUp。 Windowsのx64 LLVM-MinGW 23.1.6 C++17/20はCTestを渡しました取付けました。 CLAP例 0.90.0 check_live_formants.cpp --spectrum 2400 から 960 フレーム, 整列トーン相対 RMS エラー 0 から 20 ms から 1 s まで修正後 44.1 kHz 段階のドリフト, マニュアル対テンポと 4 は 44.1/48/96 kHz で探します. check_bank_note.py --stops --unvoiced プライベート da/ka と保持された制御. 圧縮は任意、ピッチおよび材木を変えるかもしれません。 自動アノテーション、DAW、リスニング、期限、フルマイグレーションクレームはありません。 次は、隣接するノートを渡るピックアップ計画を検証します。


[歌うフレーズピックアップ計画](../examples/sdk/offline-singing/clap/formant-instrument.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing/bank_note.hpp銀行ノート::planPickupsおよび例/sdk /オフライン歌うこと/clap/live_recall.hppライブRecall::fitPhrase。 Windowsのx64 LLVM-MinGW 23.1.6 C++17/20はvowelのラグおよびuint64の時計の限界を含む渡されたCTestを取付けました。 CLAP例 0.91.0 check_live_formants.cpp --spectrum 3つのテストノート、PPQ 480、120から80 BPMまでティック24。 ピックアップ 960 とレストピックアップ 900 フレーム 48 kHz, マニュアル PCM と 4 は 44.1/48/96 kHz でマッチします。 注入された圧縮の葉は変更されないスロットを置きます。 通話あたりの1つの記録されたモノラルチャンネル, 自動化の前に準備, ペダルなし, DAW, リスニング, 期限または完全な移行要求. 次に、歌手の変更とマルチチャネル計画を検証します。


[シンギングアンサンブルピックアップ計画](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカルの変更を開発します。例/sdk/offline-sing/clap/live_recall.hpp LiveRecall::fitEnsemble、CLAP例 0.92.0。 Windowsのx64 LLVM-MinGW 23.1.6 C++17/20 check_live_formants.cpp --spectrum 2モノフォニックテストチャンネル, 連動リリース, チャネル上のプログラムスイッチ 1, 120 宛先 80 BPM. 計画された600および1200フレームはそれから残りの後で900を組み立てます。 マニュアルPCMと4は、44.1/48/96 kHzでマッチする。 代替の母音を変更すると、2番目のノートを変更しました。, 保存されたPCM. チャネル2の拒否保存されたチャネル1およびでき事の発注。 チャネルクロック、ノート、プログラムのみ、自動化前に準備します。 DAW、リスニング、期限、フルマイグレーションクレームなし。 ピックアップを計画するときにコントローラーのタイミングを次のハンドルします。


[ピックアップ制御タイミングを歌う](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカルの変更を開発します。例/sdk/offline-sing/clap/live_recall.hpp LiveRecall::fitEnsemble、CLAP例 0.93.0。 Windowsのx64 LLVM-MinGW 23.1.6 C++17/20 check_live_formants.cpp --spectrum 2モノラルテストチャンネル、連動リリース、プログラムスイッチ、120〜80 BPM。 曲がり、表現CC11、ジェスチャー深さCC23、CC64を持続させます。 左前の PCM を同一に省略し、後で出力を変更します。 マニュアルスケジューリングと4は、44.1/48/96 kHzでマッチする。 チャンネルごとの時計は、制御元のダニの順序を要求します。 実際のDAW、リスニング、期限、フルマイグレーションクレームはありません。 次に、ピックアップ計画中に明示的な呼吸イベントを統合します。


[爽快な息の生成とピックアップのタイミングを歌う](../examples/sdk/offline-singing/clap/formant-instrument.md) ・6fa7fc501+ローカルの変更を開発します。sdk/sing-dsp/include/ostf/sing/vocal_breath.hpp VocalBreath、sing.hpp、例/main.cpp。 Windowsのx64 LLVM-MinGW 23.1.6 C++17/20はCTestの固定および外的な進歩、明示的な沈黙および州のコピーを取付けました。 ストリーミングゲインはオフラインの正規化とは異なる。 別々のCLAPパケットパス例/sdk/offline-sing/clap/live_recall.hpp 0.94.0 FitPhraseとfitEnsemble。 check_live_formants.cpp --spectrum CC20/21 はプログラム変更と4つの検索でゲートを回しました。 口径測定パケットは、ゲート内のみの乾式で、固定式前299/300/300で、前方600フレームを44.1/48/96 kHzで捕捉しました。 C++17 check_live_breaths.py が渡されました。 DAW、リスニング、期限、フルマイグレーションクレームなし。 次に、内部電話のタイミングを評価し、エンジン交換の動作をスプライスします。


[内部の循環のタイミングを歌う](../sdk/singing-dsp/README.md) · 6fa7fc501 +ローカルの変更を開発します。 sdk/sing-dsp/include/ostf/sing/vocal_phone_timing.hppとボーカル_player.hpp、例/main.cpp内部電話。 Windowsのx64 LLVM-MinGW 23.1.6 C++17/20はCTest、VocalNoteEnvelope 36および44 msはリリースを表明し、1/36秒は無声解放、m jに42/32/126 msは26/16/63 ms、境界サンプルの継続、前回のパケットの退職、44.1/48/96 kHzのスプライスの間に新しいキーおよび解放を再開しました。 ホストは、パケットを準備し、クロックを駆動します。 聴くこと、実質DAW、期限か完全な移行の要求無し。sdk/sing-dsp/include/ostf/singing/vocal_sample.hppのVocalSample::packet48のモノラルPCM16LE 16/24/48のkHzの源の格子C++17/20。 ローカルC++17は、16kHzと120kHzの16kHzで39のドライランで、3つのホストレートで、すべての元のフレームは正確で非サイレントなフィニト出力です。 中立ルートとキー 60, チューニングや木材のパリシティクレームなし. sdk/sing-dsp/include/ostf/sing/recorded_vowel.hpp と vowel_spectrum.hpp opt-in 変数期間. C++17/20 合成 248-272 Hz のわずかな 220 Hz で、沈黙は拒絶しました。 プライベートC ++17 15 英語と5つの日本語の母音、ラウンド推定MIDI +/-3。 オフライン 40 は、52 ms を超える 1/4 オフセットでの正規化相関による 8.3 cents 以内に出力されます(整数ラグ、銀行固有の下限、精度保証ではありません)。 追跡モード 44.1/48/96 kHz の 128 フレーム ブロック、120 の箱の半分秒以上出力されるfinite のnonzero。 木材や期限の請求はありません。 次は、共鳴境界を検証し、ライブジェスチャーで記録されたフレーズを完了します。


[記録された共鳴者および声の境界](../sdk/singing-dsp/README.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing/recorded_articulation.hpp、vowel_spectrum.hpp および例/main.cpp はArticulation を記録しました。 Windows x64 LLVM-MinGW 23.1.6 は C++17/20 をインストールしました。 保護されたピックアップ, リリース保持付き可変期間の証拠間隔, 1対128フレームで2つのジェスブルゲート, 沈黙とDCの拒否. ローカル C++17 シングルレーン 120 推定境界線を持つ日本のパケット, MIDI キーを交互に 65/66, scoop/vibrato/fall, 44.1/48/96 kHzの128フレームブロック, 119 レートとパケットの退職ごとの正確な境界サンプル. 独立した調整/マーカーの真実、リスニング、DAW、期限または完全な移行要求はありません。 次 録画した腸とソノラントの軌跡をチェックします。


[記録された電話のtraversalおよびタイミング](../sdk/singing-dsp/README.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing/vowel_spectrum.hpp Traversalおよびボーカル_player.hpp spliceTimedPhone。 Windowsのx64 LLVM-MinGW 23.1.6はC++17/20例/main.cppの線形および緩和された位置を、保持された進歩の帽子、1/128フレームの等価、+/-2のセミトーンの曲がりで55のmsのunpitched音同一取付けました。 プライベートC++17 4ピッチのソノラントと20時間のコンゾナートを15の英語の母音に、50ミリ秒 + 250ミリ秒それぞれ。 360は、各44.1/48 / 96kHzで、正確な最初のサンプル、有限出力、以前のパケットの退職と鍵60を報告しました。 ローカル診断推定器は最終的な操業の前に短い録音を縛るために訂正しました。 音響のピッチ、言語正確さ、DAWか期限の要求無し。 次に、ノートのリミットとライブ電話がフルスコアで変化するのを比較します。


[ショートゲートフィッティングとライブタイム編集](../sdk/singing-dsp/README.md) · 6fa7fc501 +ローカルの変更を開発して下さい。 sdk/sing-dsp/include/ostf/sing/recorded_articulation.hpp は合い、ボーカル_player.hpp retimePhone に合います。 Windowsのx64 LLVM-MinGW 23.1.6はC++17/20例/main.cpp 4 72のmsのゲートおよび8つのmsのギャップ、圧縮の同意、suffixの同一性、finiteのrescanおよびtraversalの継続を取付けました。 ローカルC++17 120 圧縮許可された72 msの日本語サンプル、36 msの音声マーカーおよび変更されていないサフィックス。 44.1/48/96 kHzで各携帯電話内で24 x 15の英語の組み合わせを再入力。 聴くこと、DAWか期限の要求無し。 次に、注文されたIDと最終グライドで、メリヅマを検証します。


[Melisma とノートの相対的な電話のタイミング](../sdk/singing-dsp/README.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing/melisma.hpp、sing.hppおよび例/main.cpp unsplitWords。 Windows x64 LLVM-MinGW 23.1.6 は C++17/20 をインストールしました。 安定したノートID、5つの欠陥のあるdiphthongs、explicit IPAの核、固定および重くされた持続期間および厳密なauthoredフレームの端を発注しました。 ローカルC++17 英語は、注文から入力IDで1/2、1/4、1/3秒の3つのゲートの時間のための録音を録音します。 5つの音、4つの厳密な境界サンプル、解放および44.1/48/96 kHzの47775/52000/104000のゲート フレーム。 ホストは辞書、タイムマップ、シンガーを供給します。 聴くこと、DAW、自動言語または完全なマイグレーションの要求無し。 次に、スコアルーティング、ライブMIDI、ソースフォールバックを組み合わせたパスと比較します。


[ボーカルライン再生とライブアーティキュレーション](../sdk/singing-dsp/README.md) · 6fa7fc501 +ローカルの変更を開発します。 sdk/sing-dsp/include/ostf/sing/vocal_line.hpp、ボーカル_phrase.hpp, ボーカル_player.hpp 、ボーカル\_polyphony.hppと例/main.cpp ボーカルLineChecks. Windowsのx64 LLVM-MinGW 23.1.6はC++17/20ゲートを、ピッチおよびアクセント、表現およびexplicitの息と時折consonant取付けました、全ライン保存された置換、階段ID/範囲の拒否および44.1/48/96 kHzの同じキーのノートIDを捜します。 C++17 ローカル 120 スコプ/ビブラト/フォール付き日本語クリップ 257 対 128 フレーム, 3 つの門の上に 1 つの英語の単語 5 で探します。 157 対 128 のフレーム, 直接 SDK のディスパッチに対する正確な比較. 前の CLAP の例 --spectrum は、タイムド・カーブの変更後に渡しました。 ホストは、辞書、テンポ変換、バインディング検証、およびピン化された銀行を供給します。 ボーカルライン、DAW、リスニング、フルマイグレーションクレーム内のパッケージ認証はありません。 次に、スコアに接続されたクロス言語の音声選択と合成されたフォールバックを比較します。


[1つの記録された銀行の混合された読書](../sdk/singing-dsp/README.md) ・6fa7fc501 +ローカルの変更を開発します。 sdk/sing-dsp/include/ostf/sing/arpabet_bank.hpp、word_pronunciation.hpp 、ボーカル_line.hpp,sing.hppと例/main.cpp は、BankChecks を混合しました。 Windowsのx64 LLVM-MinGW 23.1.6 C++17/20は消費者を取付けました。 承認とトークンの診断、タイミング、VowelのストレスでKanaとexplicit IPAの投影はノートのアクセント、不足している歌手のロールバックと層化しました。 C++17 ローカル 39 付属の根本的な推定値、120 個の承認された日本語の kana ユニット、121 門、有限無ゼロ出力、120 の正確な結合、44.1/48/96 kHz で英語の門内を検索します。 聴くこと、完全な日本の適用範囲、DAWか完全な取り替えの要求無し。 次に、共焦点CV-bankパスと欠損オンセット合成を確認します。


[記録されたCVの外観とオンセットの置換](../sdk/singing-dsp/README.md) ・6fa7fc501 + ローカルの変更を開発します。 sdk/sing-dsp/include/ostf/sing/recorded_mora.hpp、ボーカル_line.hpp 、sing.hppと例/main.cpp 録画Articulation。 Windows x64 LLVM-MinGW 23.1.6 は C++17/20 をインストールしました。 CVルックアップ、マッピング承認、圧縮ポリシー、生成されたオンセットのみ、ドライサフィックスバイトの比較、ロールバック、ゲートレート、検索。 ローカルC ++17 120 日本語 kana + 15 英語 vowel トークン + 1 K AY 強制欠落 CV、135 の厳密な境界サンプルおよび最後のゲートが付いている 136 の非ゼロ 有限ゲートは 44.1/48/96 kHz で捜します。 1つの合成攻撃のみ。 ホストは、選択した銀行と承認されたマーカーを供給しなければなりません。 単一のCVの投影、聞く、実質DAWか完全な移行の要求のコダ無し。 次に、独立した英語のコダと選択した銀行の鼻のネクタイを同じラインに接続します。


[隔離された英語の共鳴者とコダ](../sdk/singing-dsp/README.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing/recorded_english.hpp および記録_nasal.hpp、例/main.cpp の記録の連結。 Windowsのx64 LLVM-MinGW 23.1.6は口径測定の可聴周波、解放の境界、鼻の頭部、拒絶ロールバックを使用してC++17/20ライト/時間を取付けました。 ローカル C++17 で 44.1/48/96 kHz の日本語記録された母音、6 枚の閉鼻体、残りの子音が生成されます。 AY の前後に 24 の子音、48 個の有限の非ゼロ門率、47 は等しく結合し、最終的なゲートは同じ率を捜します。 実際のDAW、リスニング、または完全な交換クレームはありません。 C++17/20 時間、220 Hz の口径測定の攻撃は、48 kHz で 182-185 フレームを横切る上昇のキー 60 にシフトしました、前の準備が保持されてキー 63 は拒絶しました。 次に、ライブオシレータトランジションを比較します。


[ライブソースと共鳴の動脈硬化](../sdk/singing-dsp/README.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing/live_formant_voice.hpp、vocal_phone_timing.hppの例えば/main.cppのliveResonanceChecks。 Windowsのx64 LLVM-MinGW 23.1.6はC++17/20およびC++17ガイドexcerptを取付けました。30は、ブロックの割れ目、州のコピー、閉鎖、接続された攻撃、解放、4つのジェスチャー、無効出口の保持始まります。 44.1/48/96 kHz でローカル C++17 ソース式比較を分離します。22 のオンセット x 5 の vowels x 3 のグライド設定、160 ms + 160 ms はキー 57 で vowel を接続しました、最高の絶対 PCM の delta 1.50e-8 かより少ない乾燥したそして simultaneous gestures との 7.46e-9 またはより少し。 ホストの期限、実際のDAW、リスニング、または完全な交換要求はありません。 次は、記録されたと共振器レーンと共有ノートの所有権のソースの変更を確認します。


[1つのノートに記録され、合成ソース](../sdk/singing-dsp/README.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing/live_formant_voice.hpp、vocal_player.hppのvowel_spectrum.hppは、例えば/main.cppによって記録されるArticulationを記録しました。 Windowsのx64 LLVM-MinGW 23.1.6はC++17/20およびC++17の使用例を取付けました。 同じノートの乾燥した録音および生きている共鳴スイッチ、配達、ピッチのカーブ、retrigger/resetの後の階段解放、タイム・ド・リタイム、短いノート0/10/20のmsのギャップはexplicitの曲に対して点検しました。 ローカルC++17 120 ソースが44.1/48/96 kHzでそれぞれ変化する2つの日本語の録音、240は、レートごとに正確な結合、127フレームブロックで再再生します。 1.50e-8内で保持される乾式および式的な源のequationの比較。 ホストピンの音と曲線、チェックポイントの復元時にストールイベントを無効化します。 実際のDAW、期限、またはリスニングクレームはありません。 次に、ポリフォニックチャンネルのディスパッチと混合ソースの式を統一します。


[Polyphonic MIDI および自動電話の変更](../sdk/singing-dsp/README.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/singing/live_vocal_mixer.hpp、sdk-sing-Dsp/example/main.cppの混合MidiChecks、mixedBankChecksの記録された連結。 Windowsのx64 LLVM-MinGW 23.1.6はC++17/20およびC++17ガイドのスニペットを取付けました。 MIDIオーダー、ロールバック、16スロット、オーバーフロー、ストールリリース、CC11、ベンド、独立した呼吸、乾燥および合成ソース交換。 自動KY AAのテンポは44.1/48/96 kHzの手動境界およびPCMに一致させました。 ローカルC++17 120 8のグループ全体で日本のクリップ + 8 レートあたりの合成音声, 127-フレームの再生同一, ゼロカウントスカラー演算子リセット中に新しい呼び出し, ディスパッチ, 再生およびスイッチ. 1 回のレートで 3 秒の音声が 0.785/0.777/1.612 s の 1 回の実行で、連続したレンダリングコールのみが実行されます。 このビルドで16816バイトのプールを修正しました。 DAW、ホストの期限、リスニング、または完全な取り替えの要求無し。 次に、記録された攻撃を比較して、持続的なフェーズに参加して、欠損したオンセットのフォールバックを接続します。


[記録されたオンセットおよびvowel段階](../sdk/singing-dsp/README.md) · 6fa7fc501 +ローカルの変更を開発して下さい。 sdk/sing-dsp/include/ostf/sing/recorded_mora.hpp、live_formant_voice.hpp 、vowel_spectrum.hppのボーカル_player.hppおよび例/main.cppArticulationおよびmixedBankChecks。 Windowsのx64 LLVM-MinGW 23.1.6はC++17/20、C++17ガイドのスニペットを取付けました。 44.1/48/96 kHz, ローカル C++17 と 120 日本語 クリップ, 112 は、非ゼロ ピックアップを測定しました。. 48 kHz ピーク境界ステップ 0.104133 宛先 0.00000948, 周囲 5 ms 差 RMS 0.01705 に 0.01752. 114 意図的に同じ銀行の溶接でレンダリング, 32 ソフト, 40 停止, 42 fricative. 25 ms 後の 220 Hz 相テスト, 相対的には 0.092. 変速 0.020 に分割されたバッファから 0.092. DAW、リスニング、または完全な取り替えの要求無し。 次に、記録されたサイクルトランジションを比較し、残りの銀行選択行動を検証します。


[録音された歌手の選択と接続されたサイクル](../sdk/singing-dsp/README.md) · 6fa7fc501 +ローカルの変更を開発して下さい。 sdk/sing-dsp/include/ostf/sing/recorded_cv_bank.hpp、 record_mora.hppの、kana_word.hppは、_articulation.hpp の live_formant_voice.hpp, live_vocal_mixer.hpp.、例/main.cppは、BankChecks および mixChecks を選択しました。 Windowsのx64 LLVM-MinGW 23.1.6はC++17/20、C++17ガイドexcerptを取付けました。 ミキサー50608バイト+トランザクションコピー。 ローカルホストは44.1 kHzで154のエイリアスをデコードし、 137はMIDI 60/48 kHz、7つの重複、10の未サポートの読み込みで非ゼロを追加しました。 相対的な拒絶の前にピッチの候補者を精製しました。 ローカル 120 接続された腸、114 強制欠乏 CV、113 の非ゼロ攻撃マーカー 44.1/48/96 kHz。 チャネル選択、古いトークン拒絶、保持されたピア、中断された10のms周期の転移。 自動ファイル読み込み、DAW、リスニング、フルマイグレーションの要求はありません。 次の監査は、現在のエンジンに対する残りのスコアとMIDIハンドリングを残します。


[輸送およびタイム フォンの再生](../sdk/singing-dsp/README.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing/live_vocal_score.hppおよび例/main.cpp liveScoreChecksおよびmixBankChecks。 Windowsのx64 LLVM-MinGW 23.1.6はC++17/20、C++17 README excerptをインストールしました。 44.1/48/96 kHz 7 は、ミッドノートのテンポの変化に一致する直接ティック PCM を録音した携帯電話を録音しました。配達は、手動の音声、呼吸にマッチしたサンプラーアット、不足しているソース、および無効なクロックが拒否されました。 C++17 ローカル 120 CV 録画と 15 個のマップされた英語の母音と 1 つの生成されたオンセット ケースは、各レートで 136 ゲートを果たしました。 モノレーン、風邪は、電話を再起動し、カーソルをコピーして、正確な継続を求めます。 DAW やリスニングなし。 次に、作者のピックアップスケジューリングと辞書の取り扱いを比較します。


[スコアドのconsonantの位置](../sdk/singing-dsp/README.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing/live_vocal_score.hppのプランOnsetおよび例/main.cppのliveScoreChecks。 Windowsのx64 LLVM-MinGW 23.1.6はC++17/20、C++17 READMEのexcerptsおよび136のローカル ゲートを44.1/48/96 kHzで取付けました。 検証された65 msは、120から60 BPM、44 msのリリーススペース、短いギャップ、明示的なインノートおよび事前ビートの位置、ブロックされた重複、同時開始および不一致につながります。 ホストは一致の記号を分類し、隔離されたconsonantを供給します。 DAW やリスニングなし。 次に、既存の SDK ワードと mora API で混合された lyric 解像度を比較します。


[混合歌詞ユニットと分割単語](../sdk/singing-dsp/README.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing/lyric_phrase.hpp alignLyricPhrase および例/main.cpp lyricPhroseChecks。 Windowsのx64 LLVM-MinGW 23.1.6はC++17/20およびC++17 README excerptをインストールしました。 日本語のかな、英語のスペルを分割、ストレス、カタカナ、マニュアル保護、全単語の拒絶にマッチ。 C++17 ローカル 126052-entry lexicon は、外部のデコードと合成のスペル スプリットを使用して、 125921 は、利用可能な境界と保持された電話とストレス、109615 多重合体と一致しました。 114 以外のスペルフィルタと 17 を核や十分な文字なしで除外しました。 ホスト用品は、注文されたユニットとバージョンアップされた候補を供給します。 DAW やリスニングなし。 次のマップユニットIDは、melismaと欠落の開始を含むIDに注意します。


[歌詞IDの割り当てとノートリリース](../sdk/singing-dsp/README.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing/lyric_assignment.hpp、melisma.hppの、例/main.cppの代入ChecksおよびmixedBankChecks。 Windows x64 LLVM-MinGW 23.1.6 はそれぞれ C++17/20 3 つは、C++17 README のスニペットを動かします。 安定した、不完全な時計、一対一の、グループ化し、ペアリングされたID、explicit IPAの核、日本の長い声、閉鎖、鼻および最終的な停止、nonzeroの口径測定された銀行PCMとの英語の2ノートの据え付け品44.1/48/96 kHz。 呼吸ゲート後のC++20テストクラッシュは、再実行時に再現されていないことを確認し、ポリフォニーテストスタックの使用を削減し、アドレスSanitizerの下でテストを検査します。 自信がない原因。 手動IPAはホストのタイミングを必要とします。 DAW やリスニングなし。 次は、隣接するノートを渡るシビルトの前にスタンドアローンの継続マークと閉鎖を処理します。


[日本語長のマークとリンク閉鎖](../sdk/singing-dsp/README.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing/connected_lyrics.hpp、lyric_assignment.hppのlyric_phrase.hppおよび例/main.cpp connectChecks。 Windows x64 LLVM-MinGW 23.1.6 はそれぞれ C++17/20 3 を実行します。 日本の母音と鼻の継続、接頭辞とスタンドアロンのマーク、ギャップ、コード、重なり、欠けている材料の閉鎖抑制。 ローカルC++17 S / SH、CVおよび持続型ボイス録画、圧縮機能、44.1/48 / 96 kHzでの6つの3つのノートシーケンス。 すべてのスロットのnonzero、全出力は257フレームのブロックを等しくします。 事前テスト スイート スタック オーバーフローは、アドレスSanitizer で再現されています。 メインの独立チェックを分離し、録画したボイステストコピーをヒープに移動しました。 C++17 アドレスSanitizer のフル例が 1 個の MiB スタックで 3 つの実行を渡しました。 記録された溶接の据え付け品の積み重ねフレーム943512への119672バイト。 DAWやリスニングは、自動英語から日本語までの長さのマッピングは行いません。 次は、ローマライズモラ入力と辞書の優先順位を比較します。


[翻訳された読書と辞書の優先順位](../sdk/singing-dsp/README.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing/connected_lyrics.hppの計画SungTokens、lyric_phrase.hpp、kana_word.hppは、_cv_bank.hppを記録しました_mora.hppを、arpabet_bank.Hppおよび例/main.cppのroopmanは、BankCheck、選択した。 Windows x64 LLVM-MinGW 23.1.6 は C++17/20 をインストールしました。 170 の合成の単一モレは 48 kHz で出力される非ゼロを作り出しました。 ローカルC++17 174日本語の形態と、付属のエントリの未処理:103辞書と71日本語。 HI は同じ IPA を kana にマッピングしました。 圧縮許可のキー 65 のローカル CV クリップを 120 個、360 の同一の非ゼロ カナ対ロマン PCM の比較は 44.1/48/96 kHz です。 マニュアル、あいまいでバージョンテスト、C++17ガイドの抜粋。 ホストは辞書を供給します。 制限なしの自動言語の検出、未知のスペルは拒否されません。 DAW やリスニングなし。 次の監査は、必要なエンジンの動作に対して、ホストアダプタとソースパスを残します。


[MIDI のアーティキュレーションとスコアのジェスチャーウィンドウを分離](../sdk/singing-dsp/README.md) · 6fa7fc501 +ローカルの変更を開発して下さい。sdk/sing-dsp/include/ostf/sing/live_vocal_keyboard.hpp、live_vocar_mixer.hppのlive_formant_voice.hppおよびlive_vocals_score.hpp。 Windowsのx64 LLVM-MinGW 23.1.6はC++17/20例/main.cppのキーボードチェックとスコアGestureChecksをインストールしました。 44.1/48/96 kHz は、保持されたシーケンス変更のための手動 PCM に一致しました。1 回は、オフセット、呼吸、同時リリースおよびテンポ-aware 式ウィンドウを探します。 チェックされたストール選択、ロールバック、ハーフミリ秒のラウンド。 C++17ガイドの抜粋と2048キープローブ、134496バイト、ゼロ観察された通常の新しい/新しい[] ディスパッチ/レンダーの間の呼び出し。 ホストは不変な結合を供給し、パケットをデコードします。 DAW、期限、またはリスニングクレームはありません。 次は、既存の再生に対して、ソース切り替えを含む、完全な録音と合成フレーズパスを比較します。


[混合された源のプレーバック](../sdk/singing-dsp/README.md) · 6fa7fc501 + ワークツリーを開発します。 sdk/sing-dsp/include/ostf/singing/live_vocal_part.hpp と live_vocal\_score.hpp. Windowsのx64 LLVM-MinGW 23.1.6はC++17/20例/main.cpp livePartChecksをインストールしました。 注文された車線、明示的な読書、CV、定形母線、定形および長さの印。 44.1/48/96 kHz 120 から 150 BPM フルテンポブロックマッチ 257 フレームロールバック、探し、銀行の保持。 合成JA～ARPAbet、AA～CV 48kHzのみ C++17 README とローカル 120 日本語の録音は 3 つのレートで、ノート ID と正のピークのみです。 DAW、リスニング、または古いエンジンのパシティクレームはありません。 次は、ソースの変更を介した閉鎖リリースと共鳴ピックアップをチェックします。


[安定的なタイミングおよび閉鎖のプレーバック](../sdk/singing-dsp/README.md) ・6fa7fc501+ワークツリーを開発。 sdk/sing-dsp/include/ostf/sing/live_vocal_part.hpp. Windowsのx64 LLVM-MinGW 23.1.6はC++17/20例/main.cpp sibilantPartChecksをインストールしました。 合成S / SH閉鎖、沈黙、初期アクセント除外、マルチモラピックアップ、内部タイミング、不一致および競合エッジ 44.1/48 / 96 kHzで。 ローカル C++17 S と SH の録音は、CV または vowel、3 つのプレースメント x 3 レートで録音します。 すべての 18 出力で 257 フレームマッチダイレクト LiveVocalScore 全バッファ PCM. レガシーエンジンPCM、DAW、またはリスニングクレームはありません。 次に、選択した部分のソースを MIDI パッチに duplicating シンガーマッピングなしで接続します。


[共有MIDIとスコアの携帯電話のシーケンス](../sdk/singing-dsp/README.md) ・6fa7fc501 + ワークツリーを開発します。 sdk/sing-dsp/include/ostf/singing/live_vocal_part.hpp、live_vocar_keyboard.hppとlive_vocals_mixer.hpp。 Windowsのx64 LLVM-MinGW 23.1.6はC++17/20例/main.cpppartKeyboardChecksをインストールしました。 MIDIキーを5つの録画ステージと定形ステージに切り替えました。 44.1/48/96 kHz で 257-frame MIDI 対 スコアをマッチさせました。 部分の処分、tempoの更新およびキーの不一致の後の点検された寿命。 ローカルC++17は、S / SHとCVを閉鎖、初期および内部配置、18マッチングMIDI対スコアPCMと絶対フレーム間隔で記録しました。 ガイドの調査はゼロの普通新しく/新しい観察しました[] bind、render、Note-off 時のみ。 Recompile プレビューヘッダー。 DAW、期限または古いエンジンPCMの主張はありません。 次は、直接キーボード入力で欠落した歌詞とデフォルトのアーティキュレーションカバレッジを確認します。


[MIDI チャンネルの母音と不署名ノート](../sdk/singing-dsp/README.md) · 6fa7fc501 + ワークツリーを開発します。 sdk/sing-dsp/include/ostf/singing/live_vocal_part.hpp と live_vocal\_keyboard.hpp. Windows x64 LLVM-MinGW 23.1.6 は C++17/20 の例/main.cpp defaultKeyboardChecks と livePartChecks をインストールしました。 検証済みの128キー、一キーオーバーライド、ステープル選択拒否、誤字読取および重複ID拒絶、無割り当てノートと呼吸のみ再生。 48kHzの合成CVおよび英語AA。 C++17 ガイドとローカルの記録された日本語 a/i、195 ms、速度 100、128 キー x 3 レート(44.1/48/96 kHz)、768 の有限非ゼロ MIDI 出力は 257 フレーム ブロックの explicit スコア PCM に一致しました。 従来のバイナリ、オーディオの期限、DAW、またはリスニングクレームはありません。 次の監査は、既存のエンジンに対する直接的動脈硬化およびソースバンクパスを残します。


[ダイレクト・アーティキュレーションと正確な録音選択](../sdk/singing-dsp/README.md) ・6fa7fc501 + ワークツリーを開発します。 sdk/sing-dsp/include/ostf/sing/connected_lyrics.hpp、lyric_assignment.hpp, formant_lyric.hpp , live_formant_voice.hpp Windowsのx64 LLVM-MinGW 23.1.6はC++17/20例/main.cpp直接PartChecksとlivePartChecksをインストールしました。 手動IPAのタイミングは、vowel、無効な単位および厳密なaliasの診断を握りました。 48 kHz の 24 の隔離された英語の consonants のための総合的なモデル。 C++17 ガイド例と、120 から 150 BPM、44.1/48/96 kHz のローカル 120 レコードの日本語レーン。 全360 カナ出力にマッチした、明示的なローンワード録画によるダイレクトIPA。 その結合なし w o は通常のエイリアスを使用します。. 任意のIPAのセグメンテーション、レガシーエンジンPCM、DAW、またはリスニングクレームはありません。 別の輝きおよび配達制御の次の監査の生きている入力処理。


[独立したグライドとノート式](../sdk/singing-dsp/README.md) ・6fa7fc501+ワークツリーを開発。 sdk/sing-dsp/include/ostf/sing/live_vocal_part.hpp. Windowsのx64 LLVM-MinGW 23.1.6はC++17/20例/main.cppのdirectExpressionChecksおよびlivePartChecksをインストールしました。 明示的な palatal と labial glides, offset, 4 同時式と 1 種類のオーバーライド. 257フレームのフォーマントMIDIは、スコア、合成ARPAbetのグライドと48 kHzのストレスプローブと一致しました。 C++17 ガイドと、25 個の別個のグライド制御、120 から 150 BPM、44.1/48/96 kHz を含む 120 のローカル日本語の録音。 ミリ秒のウィンドウと直接IPAは、すべての360カナと絶対ティックPCM出力に一致しました。 レガシーエンジンPCM、DAW、期限またはリスニングクレームはありません。 次に、元のボイスバンクと発音経路を監視し、残りのエンジン依存関係を監視します。


[インメモリー 日本語 CV 録画 インポート](../sdk/singing-dsp/README.md) ・6fa7fc501 + ワークツリーを開発。 sdk/sing-dsp/include/ostf/sing/cv_bank_import.hpp と record_cv_ bank.hpp. Windowsのx64 LLVM-MinGW 23.1.6はC++17/20例/main.cpp bankImportChecksをインストールしました。 総合的なステレオPCM 8/16/24/32およびfloat32最初のチャネル、肯定的なおよび否定的な締切り、CP932 kanaの失敗および部分的な負荷診断。 C++17 ガイドと 120 ローカル WAV を filename と UTF-8 のテーブルでインポートして、直接モノパケットにマッチしました。 120でスコア再生すると、150 BPMは257フレームブロックの44.1/48/96 kHzで360の比較に一致しました。 ホストはファイルバイトを供給し、非カナのレガシー名をトランスコードします。 従来のバイナリ、DAW、またはリスニングクレームはありません。 次 監査英語銀行のチューニングと記録されたソースの選択.


[測定された英語の電話調整](../sdk/singing-dsp/README.md) ・6fa7fc501+ワークツリーを開発。 sdk/sing-dsp/include/ostf/sing/arpabet_bank.hpp。 Windowsのx64 LLVM-MinGW 23.1.6は16/24/48 kHzの入力でC++17/20例/main.cpp測定BankChecksを取付けました。 C++17 ガイドと 39 ローカル 16 kHz クリップ。 デフォルト 36 受け入れられる、AO/UH/UW は検討を要求します。 明示的な四半期の見積もりは、19の参照ルートに一致しました, 20 調整されていない. SDK の再生と explicit のルートは 117 フル/257 フレームのレンダリングに 44.1/48/96 kHz で一致しました。 DAW、レガシーバイナリまたはリスニングテストはありません。 live_vocal_part.hpp releaseRegionChecks と vowelOnlyEntryChecks (maximum オープニングエラー 2.98e-8)、 MIDI キー 0/35/97/127 をマッピングしました。 C++17は3つのレートで5つの記録されたリリースを記録しました。 ローカルlexicon 126044のsyllable割れ目および8つの直接consonantの記入項目。 3つの料金で、インハル、ジェスチャー、120から150のBPMと混合された日本語/英語は、127/509フレームブロックにマッチしました。 録音されたEnglishSyllable via live_vocal_part.hpp, recorded_english.hpp、 recorded_nasal.hpp と vocal_stop.hpp. MIDI 35/57/97 で体を使わずに、M/N を合成可能とする。 48 kHz でローカル C++17 は 2/8 で測定された M/N の窓を受け入れられ、明示的な CV の根と 8/8 を演じました。 これは、ピッチの認識を検証しません。 ホストは辞書および承認されたフレームを供給します。 次に、このSDKの外部の消費ホストを統合します。
