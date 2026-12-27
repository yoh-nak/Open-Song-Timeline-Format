<a id="sdk-coverage-plan--sdk対応範囲計画"></a>
# SDK coverage by operation

[![English](../../../images/nav/lang-en.svg)](SDK_COVERAGE_PLAN.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/SDK_COVERAGE_PLAN.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/SDK_COVERAGE_PLAN.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/SDK_COVERAGE_PLAN.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../SDK_COVERAGE_PLAN.md)


[SDK 1.1.28](releases/SDK-1.1.28.md) · OSTF 6.0.0

> Measurements retain their original wording. Follow each entry’s link for the localized procedure and test conditions.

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

[Stable scope and report fields](../../../../sdk/SCOPE.json) · [C API and consumer](../../../../sdk/abi/README.md) · [SDK 1.1.27 evidence](../../../releases/receipts/SDK-1.1.27.json)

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

2026-12-21 · [Format matrix](../../../../sdk/features/README.md) · [対応一覧](../../../../sdk/features/README.md) · Track each direction separately. Check external bytes against independent fixtures and compare musical fields after reimport. Record defaults, rounding, omissions and refusals.

| Format | Import to Core | Export from Core | Remaining work |
|---|---|---|---|
| [SMF 1](../examples/sdk/singing/import-smf.md) | Monophonic vocal tracks, automatic running status, lyrics, attack and release velocities, tempo and meter maps, clicks and channels in report, optional clip layout from matching report | Nonoverlapping vocal clips, optional running status, channels by order, ID or matching MIDI, opt-in sharing with conflict checks, fixed or matching MIDI clicks | Broader event support and public SDK integration |
| [MusicXML](../examples/sdk/musicxml-playback/README.md) | Opening tempo and bounded repeats | No general writer | Define and test a common note, rest, lyric and tempo subset in both directions |
| SVP, VSQ/VSQX, VPR, UST/USTX | No direct reader | No direct writer | Document common timing, lyric, pronunciation and curve semantics with independent fixtures. Product adapters stay outside this repository. |

[singing-smf/0.11](../../../../examples/sdk/singing/check_import_smf.py) · Windows Python 3.12.14 reference CLIs. Independent bytes, separate 4096-event tempo and meter tests, simultaneous changes at tick 720 (750 ms), 24 vocal events, 24/12/36 MIDI clocks per click after lyric and pitch edits, channels 3 and 16 restored after splitting clips, reordering same-name tracks and editing lyrics, two clips restored at ticks 120 and 810, all 128 release velocities and omission, 3 status bytes omitted and restored, 126 MIDI and 9 clip report refusals, 64 export refusals plus 5 channel CLI refusals. Shared channel 3 accepted different pitches and a one-tick gap, rejected touching and overlapping equal pitches in both orders. No SDK export or external DAW test.

2026-12-21 · [singing-smf/0.2](../examples/sdk/singing/import-smf.md) · Python reference import now accepts 1–4096 SMF 1 tempo events at fixed meter. Windows Python 3.12.14 verified exact source timing, lyric boundaries, 24 constant-tempo events, 107 rejections and CLI output. Export and preview remain constant-tempo only. No SDK API change.

[Mac plug-in matrix](MAC_PLUGINS.md#en) · Four ad hoc signed Universal 2 reference bundles ran on macOS 15 natively and through Rosetta. VST3 discovery and proposals, CLAP native notes and both gain sessions were checked. No external DAW or Intel hardware claim. Existing SDK figures still apply because the changes concern loading and controller input.

2026-12-21 · [singing-smf/0.1](../examples/sdk/singing/import-smf.md) · Python reference CLI only. SMF 1 to Core 6.0.0 candidate, constant tempo and meter, 1–8 monophonic vocal tracks. Windows Python 3.12.14 matched 24 note and lyric events and rejected 98 invalid or unsupported inputs. No SDK export, native project conversion or external host evidence. Next cover tempo changes.

[SDK feature reference](../../../../sdk/features/README.md) · [SDK機能一覧](../../../../sdk/features/README.md) · [Español](../../../../sdk/features/README.md) · [简体中文](../../../../sdk/features/README.md) · 2026-12-21. The seven tables separate SDK exports, native libraries, reference hosts and offline examples. [Studio integration by operation](../../../STUDIO_INTEGRATION.md) · [Studio結合状況](../../../STUDIO_INTEGRATION.md) · [Español](../../../STUDIO_INTEGRATION.md) · [简体中文](../../../STUDIO_INTEGRATION.md). Source-level findings are separate from SDK conformance.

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

[C ABI usage and outcomes](../../../../sdk/abi/README.md) · [使う場面と得られる結果](../../../../sdk/abi/README.md) · Four languages cover 83 functions. Portable DSP has seven task groups. No export changes.

[C ABI reference](../../../../sdk/abi/README.md) · [C ABIリファレンス](../../../../sdk/abi/README.md) · 83 public declarations across OSTFP, Portable DSP, HPSS and separation. Header coverage only. 各配布版の対応機能は個別に確認してください。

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



The C, Python and TypeScript opening reports expose verifiedExternalAssets when authorized asset bytes match the Manifest. Retained playback still requires the selected render and decoder checks.

The Plugin API native restore preview binds an observed renderer to a reviewed OSTFP, selected active device and saved state identity. If the project records a namespace, the observation must match it. A separate host check establishes version compatibility and actual state restoration. [Native restore preflight](SDK_ADOPTION.md#check-native-restore-before-loading-a-plug-in)

The SDK 1.1.27 acceptance replay checks operation status and diagnostic locations across Python, JavaScript and Package C. Receiver matching, native state application, static output verification and retained-WAV replay have separate evidence.

Portable DSP provides a C++17 streaming spectrum analyzer for one channel with 1024 samples per window and a 256-sample hop. Host timing and multichannel synchronization remain unverified.

The C++17 spectral profile tracks mean and maximum power per bin and compares bands across selected passages. Noise removal and automatic classification remain outside this measurement.

The Python WAV example maps speech candidates to source frames using an optional local Windows provider. Speaker separation, singing transcription and score adoption are outside this preview.

The WAV lyric preview accepts speech estimates or supplied lines aligned to separated regions. JSON retains source frames. Basic LRC omits word timing and ends. Singing recognition and Core adoption remain unverified.

The offline Python PCM16 activity example measures regions and rapid level rises independently. Supplied lyric lines can share the release threshold and minimum active duration. Classification and repair are outside scope.

The C++17 stereo analyzer accepts synchronous pairs and reports zero-lag correlation, Mid and Side RMS, bin powers and phase differences. Host deadlines and synchronization of independent devices remain untested.

The C++17 band meter sums consecutive spectral bins for mono, Mid, Side or stereo, with independent attack, release and RMS peak hold. It uses the 256-frame hop clock.

Portable DSP 2026.12.20-rc.2 adds a Python PCM16 reference for loudness v1 and a standalone C++ timing probe for 32 to 512 frames. These examples do not qualify DAW scheduling.

The audio-analysis example compares RMS and spectral attacks against four MusicNet solos. The experimental detector produces benchmark results only.

The audio-analysis timing study reports signed frame errors and tracks fixed pairs separately from re-matched detections. It does not adjust guides.

The audio-analysis reference compares individual waveform and spectral attack estimates with raw peaks and a fixed advance. It returns source frames and evidence per attack, with no automatic edit.

The audio-analysis example records threshold and spacing decisions per peak, classifies missed and extra attacks and compares two offline selection rules. Guides are unchanged.

The audio-analysis example measures sustained spectral increases and tracks low-level annotation matches by source frame. This offline study does not change guides.

The audio-analysis example measures first differences near spectral peaks and tracks short annotated starts lost or recovered after filtering. This offline comparison leaves guides unchanged.

The audio-analysis example measures dominant peak spread, shared harmonics and level dips around transient candidates. It tracks repeated starts without changing guides.

The audio-analysis example traces missed repeats to source-frame candidates and compares level-dip timing and weaker peaks without changing guides.

The audio-analysis phase example compares weak peaks by harmonic phase change or relative height at equal counts. It tracks repeated starts with shallow level dips without changing guides.

The audio-analysis example checks phase changes in distinct bins over the same time interval and compares equal numbers of candidates. Guides remain unchanged.

The audio-analysis example compares six unused piano takes with four annotated repeats each. It reports per-performer counts, mean take F1 and sensitivity to dropping each recording.

The audio-analysis example measures local level and first differences, then checks phase candidates against active notes without changing guides.

The audio-analysis example measures partial growth in fixed bands and compares matched and unmatched candidates within each recording.

The audio-analysis example measures emerging peaks on base detections and weak phase additions using the same source windows.

The audio-analysis example compares short transient contrast and rise at proposed onsets and flux peaks without moving events.

The audio-analysis example compares attack timing against constant shifts, reporting both rematched starts and original pair errors.

The audio-analysis example tracks gained, lost and reassigned matches after shifting piano detections, including repeated starts.

The audio-analysis example compares selective and uniform delays using pre-onset RMS and reports late and early detections separately.

The audio-analysis example compares onset timing for piano, flute, violin and cello by recording and interval, with fixed-pair errors.

The audio-analysis example tracks repeated string starts and signed errors before and after a 10 ms advance on separate excerpts.

The audio-analysis example traces repeated string starts and compares rejected peak classes at 20 and 50 ms.

The audio-analysis example compares four weak peak rankings on string passages with equal numbers of additions.

The audio-analysis example compares equal counts of weak peaks at three minimum distances from retained string onsets.

The audio-analysis example compares optional weak peak filtering with no additions and five fixed additions on separate string excerpts.

The offline onset-pitch-ceiling/1 example compared four ceilings on 519 flute and cello centers. At 1400 Hz, 66 labels gained matches and one lost its match versus 700 Hz. The harmonic guard lost another high match. Defaults unchanged.

The offline onset-ceiling-context/1 comparison found 104 octave conflicts in 643 centers. Choosing the lower pitch when neighbors were inconclusive recovered two label matches but lost 29 high matches. No automatic change.

The offline onset-adjacent-period/1 example checked six centers. Requiring lower residuals on both sides retained one correction and reduced false drops from four to two. This gave 427 matches versus 428 at baseline.

The offline onset-period-transfer/1 example replayed 544 flute and 99 cello centers. No eligible miss had a matching lower minimum. Five bilateral residual comparisons lost the same flute match. Two correct lower estimates were outside the agreement gate.

The offline onset-shared-drift/1 example preserved the center frequency ratio under three shared shifts in 12 windows. All matched independent decisions, recovering one match and losing three with the bilateral residual check.

The offline onset-period-drift/1 example found both local candidates in all 12 adjacent windows. Requiring smaller residuals on both sides retained one correction but lost three matches versus two with fixed periods.

The offline onset-double-period/1 example found 545 nearby minima among 596 matching estimates across ceilings. With harmonic support, one octave error was corrected and four matches lost on the same passages. No automatic correction.

The offline onset-band-validation/1 example tested 1087 centers in separate passages. The fixed vote preserved 96 high matches. None of 135 conflicts had a correct replacement. Both searches missed the same octave on violin 2659.

The offline onset-octave-bands/1 example measured 2184 spectral columns on 104 conflicts. Voting across 21 windows lost five high matches. A post hoc outer-window check recovered one match without losses on these same passages.

The offline onset-half-period/1 diagnostic found two flute minima just over 700 Hz. Combined residual and harmonic checks recovered five low octaves across two groups without losing any of 135 eligible matches. Three flagged estimates still missed. Defaults unchanged.

The offline onset-signed-offsets/1 study estimated 153 of 345 flute and cello centers. Among 151 with outer context the change-only check removed two false flags and missed 41 of 42 deviations. No automatic use.

The offline onset-boundary-validation/1 example checked 571 centers in disjoint passages of the same four recordings. The frozen adjacent-note rule missed both label deviations and flagged one match. No automatic use.

The offline onset-period-harmonics/1 example replayed 12 cello retries. A post hoc check using adjacent labels and peaks flagged two of three misses and none of nine matches. No automatic edits.

The offline onset-period-context/1 example tests two-sided agreement on 476 missing estimates among 786 string centers. Adding a peak check retained 12 retries. Nine matched nominal labels within 25 cents and three missed by over 100 cents.

The offline onset-period-limits/1 example compares period thresholds on 786 raw violin and cello centers. A 0.3 retry recovered 133 label matches but added 15 octave errors. Defaults unchanged.

The offline onset-search-transfer/1 example compares peak search limits against 458 isolated annotations from six flute, violin and cello takes. Neither piano take qualified. Labels are nominal pitches.

The offline onset-octave-boundary/1 comparison kept the noise regression above 5 kHz. With synthetic 294 Hz and interference starting at 4704 Hz, extending peak search to 4.5 kHz recovered all 72 deferred decisions within 25 cents. Defaults unchanged.

The offline onset-octave-probe/1 diagnostic tested explicit peak and suboctave candidates. It deferred 176 incorrect lower choices on brief high notes and all transitions. This is separate from native pitch estimation.

The offline onset-octave-context/1 example reused 19 flagged synthetic centers. With a central spectral check, 27 of 38 steady trials fell within 25 cents and all 114 transitions were deferred.

In the offline onset-noise-phase/1 study, varying amplitude and phase yielded 833 of 1152 synthetic windows within 25 cents versus 599 sequentially. Review flags covered 17 gains and two losses.

In the offline onset-noise-joint/1 study, joint fitting increased synthetic close pairs within 25 cents from 16 to 183 of 216. Both components had equal amplitude and initial phase.

The offline onset-noise-multi/1 study reached 25-cent accuracy in 285 of 324 synthetic windows with two or three added harmonics and 16 of 216 close pairs. The 216 controls reproduced the single-peak results.

The offline onset-noise-peaks/1 study reduced median absolute noise power error from 9.37 to 0.16 dB. Repeating pitch analysis on a private copy raised synthetic windows within 25 cents from 96 to 288 of 324.

In the offline onset-noise-covariance/1 study, conditional correction increased synthetic estimates within 25 cents from 477 to 585 of 648. The same conditions used two sets of noise seeds.

The offline onset-noise-shapes/1 trial placed 237 of 324 synthetic windows within 25 cents. Adjacent-sum noise showed no improvement. Device and LLM access is planned only.

In the offline onset-noise-grid/1 experiment, white noise compensation raised pitch estimates within 25 cents from 108 to 129 of 285 synthetic cases. All 45 cases at −6 dB lacked an initial period.

In the offline onset-tone-controls/1 example, checking twice the period raised synthetic pitch shifts within 25 cents from 62 to 75 of 75. A separate weak fundamental still produced an octave error.

The offline onset-string-ranks/1 example compared 130 of 154 window pairs. Three of seven shifts above 50 cents reversed peak ranks on one recording. Four stayed within one bin.

The offline onset-string-boundary/1 example retained 39 candidates with shared harmonic orders when masking 142 frames across the boundary and 35 after shifting windows. All three modes kept the same 58 complete peak sets.

The offline onset-string-windows/1 example retained 32 complete sets of dominant peaks and recovered 27 of 45 with a 60 Hz floor and a longer fallback window. This measures coverage only.

The offline onset-string-harmonics/1 example found incomplete dominant peaks for 45 of 77 additions and no shared harmonic order for 12 more. Two of three continuous candidates matched annotated starts. No veto was applied.

The offline onset-string-audit/1 example traced 44 of 61 extra false positives at 20 ms to sustained notes over 50 ms from a scored start in 24 mono string excerpts. No automatic edits.

The offline audio-analysis/2 example accepts up to 1920000 frames per request. Pitch windows and onset history span reads. Separate requests reset state.

The audio-analysis/1 repository example binds pitch, onset, tempo and integrated loudness to original PCM frames, evidence and uncovered intervals. A score and explicit placement enable rational Source Ticks. Reviewed guides are separate from WAV rendering and score edits.

The portable-dsp.loudness/1 SDK contract covers 44.1 and 48 kHz mono and stereo, selection and processed frames, units and missing values. Playback exposes peaks, M, S and maxima. Integrated loudness and LRA use offline queries. WAV reports bind the selected PCM by SHA-256.

The offline Python examples optionally reuse pitch windows by decoded PCM digest and analysis settings. The bounded cache lives in memory and makes no claim about the identity of the entire file.

The Python Audio Analysis preview measures peak, RMS and dominant pitch in one PCM window. WAV pitch analysis and offline transposition share the estimator. The installed SDK API and file format are unchanged.

One treble staff, 1–64 bars (default 4/4), 120 BPM, 480 PPQ. Each voice accepts up to 512 MIDI notes (0–127) on a 240-tick grid. Enable chords on creation and reopening for 2–8 distinct pitches with identical endpoints within a voice. Supply a lower voice to overlap independent rhythms on two tracks. Submit both complete lists on every edit. Omitting an existing lower voice is rejected. An empty lower list writes rests. In-place OSTFP editing is unsupported.

Write a piano grand staff with one voice per hand. Supply both complete note lists and the full list of note IDs to display on the opposite staff. An empty list restores the default staves. Moving a note moves all tied segments and preserves its hand, track, pitch and timing. Each hand supports chords on the same grid as melody editing. Only exact SDK melody and piano outputs can be reopened. The result is a standalone score. Rendering and in-place OSTFP edits are outside this operation.

Both melody and piano editing accept a dotted option. Set it to true for 120-tick steps. Within each bar the remaining note length must match a dotted value exactly. Dotted eighths start on eighth boundaries. Dotted and double-dotted quarters and halves start on beats. Rests stay plain. On reopening, dots or sixteenths select this mode unless overridden. Otherwise the default is 240 ticks. Set false to restore tied spelling for notes on the original grid. Off-grid input is rejected.

Each selected beat spans 480 ticks on one track. Divide it into three eighths in the time of two or five sixteenths in the time of four. Use 160 or 96 ticks per slot respectively. Gaps become rests. Chord tones share a slot. Sustained notes tie across slots without new attacks. Omit the group list to keep existing groups or supply the complete replacement list. An empty list removes all groups. Replacements must fit the resulting grid. Duplicate beats, nested groups and other ratios are rejected.

Replace printed signatures and note names in an exact SDK notation score. Start at measure zero and list changes in increasing order. Positive fifths add sharps and negative fifths add flats. Give a letter only for notes that need a specific spelling. MIDI pitch determines the octave and alteration. One accidental per letter, octave and staff carries through the measure across voices. A tie keeps its spelling without repeating the accidental. Later note edits retain names for unchanged IDs and pitches. Pass two empty lists to restore the original spelling rules.

For melody and piano, pass ordered triples of measure index, numerator and denominator starting at measure zero. Omit meters to create in 4/4 or retain the previous map. Notes keep their absolute ticks. Shortening the score past a note fails. Tuplets require a quarter beat in 3/4 or 4/4. Run automatic beaming again after changing meter.

Replace all repeats in an exact SDK melody or piano score. Use zero-based measure indices and exclusive stops. List disjoint ranges in order, with two to eight total passes. For two endings, pass one plays through the first ending. Pass two skips from the common section to the second ending.

Use the finite plan to hear repeats. The source notes stay in written order. Continuous bars share a Visit. A jump cuts held notes without replaying an earlier attack. Nested repeats are unsupported.

Group at least two complete measures with full-measure rests in every voice. Use ordered, disjoint ranges with a zero-based start and an exclusive end. Split the range at key, meter and navigation changes. Exclude pickups and shortened final measures. Clear the group before adding notes or manual rests inside it.

The development SDK can propose additional multi-measure rests. By default the reader returns only saved groups. Pass true to include the longest available runs of at least two complete silent measures. Saved groups keep their boundaries. Review the combined list before staging it. Reading never changes the score.

OSTF 6.0.0 does not guarantee grouped rest display. Released SDK 1.1.25 reads development amendment D6-113 and migrates legacy groups on edit. The SDK 1.1.26 working tree preserves legacy encoding until explicit migration. Export to published semantics restores individual rests only with consent to display loss.

~~~text
examples/sdk/notation-melody/compatibility.py
PPQ 480    | 4/4 × 5 (twice) | 3/4 × 3 |
written      0 480 9600 12480
performed    0 480 9600 10080 19200 22080     end 23520
~~~

Select a voice and a zero-based measure, then give the start within that measure and the length in ticks. Each row writes one rest. Use adjacent rows to divide a silence or one longer row to combine rests. In eighth-note meters each rest must fit inside one beat group.

Replace all manual rests together. An empty list restores automatic grouping and full-measure rests. Clear affected rows before inserting notes or tuplets into their space. Existing scores need no conversion. Older SDK editors may reject manual rest groups.

Use a Core note ID and an offset from its onset at 480 ticks per quarter. Choose a position inside the note on the sixteenth-note grid or an existing tuplet subdivision. A split affects the whole chord in that voice. The SDK may add ties to fit the meter.

Replace all manual splits together. An empty list restores automatic grouping. Clear dependent courtesy signs before removing their positions. Existing scores need no conversion. Older SDK editors may reject scores with manual splits.

Select a Core note ID for the first tied segment or a grace ID for an individual grace note. Show the written accidental alone, in parentheses or in square brackets. The sign follows respelling and transposition without changing playback.

For a tie crossing a barline, specify the Core note ID and the zero-based index of the receiving measure. The pickup counts as measure zero. The sign stays at the start of that measure even if earlier segments change. Clear the sign before an edit that removes the continuation. The original three-field rows still work.

To mark a tied continuation inside a measure, add its offset in ticks from the measure start. A quarter note is 480 ticks. Omitting the offset selects the barline. The position must already be a tied continuation of that note. If regrouping removes the position, clear its sign first.

Replace all courtesy signs together. An empty list restores automatic display. Clear a sign before removing its target. Existing scores need no conversion.

Use Core note IDs to place grace notes before the first or after the last tied segment. Input order sets the order on each side of each note. Each grace note inherits the staff, voice and offset of its anchor.

Replace the entire grace list or clear it with an empty list. The displayed value and slash do not consume beats. Core playback notes remain unchanged. The host decides how to time grace notes.

In scores with grace notes, accidentals follow written pitch on each staff and octave, starting from the key at each barline. At a shared tick, read after-graces of the departing note, then before-graces of the next note, then its attack. Tied continuations do not restart the accidental. Earlier SDK grace scores remain readable and gain the new display on the next edit.

Use Core note IDs in an exact SDK melody or piano score. Each named slur runs from the first attack to the release of a later note in the same voice. Slurs may be nested or cross staves. Ties remain separate. Choose automatic placement or place each slur above or below.

Ornaments attach to the attack. Fermatas, breaths and caesuras follow the last tied segment. Replace both lists together. Two empty lists clear only phrasing. Dynamics, hairpins and playback notes remain intact. The host determines ornament playback and pause length.

Replace both lists in an exact SDK melody or piano score using Core note IDs. Dynamics and articulations attach to the first written attack. A hairpin runs to the next specified attack in the same voice. Repeat the same ID to reach the release of a single note, including all tied segments.

Use one dynamic per voice at each onset. Hairpins in the same voice may meet but cannot overlap. Remove affected marks before deleting their notes. Two empty lists clear only dynamics, articulations and hairpins. The SDK preserves playback velocity and timing. The host chooses how to interpret the notation.

Set one return at a barline in an exact SDK melody or piano score. Count measures from zero, including a pickup. The jump and return stop are exclusive boundaries. Segno and Coda are destination indices. Without a Segno, return to the beginning. Without a stop, continue to the end. A stop alone means Fine. With a Coda it means To Coda.

Finish all repeats before the jump. On return, skip first endings and do not repeat again. Fine and To Coda apply only on return. Clearing a jump keeps the repeats. Clearing repeats keeps the jump.

Shorten the final measure of an exact SDK melody or piano score from its first beat. Enter a positive multiple of 240 ticks below the full measure length, or zero for the full meter. The pickup and closing measure must be separate. The default draws a final barline. Both clips and the timeline follow the new end. Notes keep their original ticks.

Use a complete simple beat for each tuplet. A note or tuplet extending beyond the new end rejects the edit. Later edits retain the closing length and barline. Existing scores require no migration.

In melody and piano scores, 5/8 defaults to 3+2 and 7/8 to 2+2+3. For 5/8, 6/8, 7/8, 9/8 or 12/8, append groups of two or three eighths that sum to the numerator. These groups appear in the printed meter and guide automatic beams.

Count the pickup as measure zero. Its length in ticks must be a positive multiple of 240 shorter than the opening bar. It uses the last beats of that bar. The first full measure is labeled 1. Omit the length to retain it, or pass zero to remove it. Tuplets are unavailable in the pickup.

Group eighths and sixteenths by quarter beat in 3/4 and 4/4 or dotted-quarter beat in 6/8, 9/8 and 12/8. Rests and voice changes end a group. Chords share one stem position. Supply unique notation event IDs to split before those positions. An empty list restores automatic grouping. Core notes stay unchanged.

Set the interval from written to sounding pitch for the whole part. The new interval replaces the previous one. Add diatonic steps and semitones separately from octaves. Existing signatures and tied notes follow the new spelling. No signature is inferred. Core playback stays fixed. Subsequent spelling edits use written names and keys. Zero resets concert pitch. Explicit spellings support double sharps and double flats. Reject keys beyond seven sharps or flats and pitches requiring more than two alterations.

The standalone C ABI preview ostf_hpss_v1 splits offline mono or stereo PCM into two estimates. A Windows x64 C test measured peak reconstruction error 2.98e-8 for a 440 Hz tone with eight impulses. Music quality, streaming and other platforms remain unverified.

The offline Python example shifts a steady mono PCM16 selection by up to ±600 cents at 16–48 kHz. Select 50 ms to one second with a stable 80–1000 Hz fundamental. It rejects unreliable windows and variation above 15 cents from the median. It preserves frame count and unselected PCM samples. It does not copy ancillary chunks, preserve formants or execute Audio Model plans. [WAV](../sdk/portable-dsp/README.md#shift-a-steady-note-in-a-wav)

The offline Python example estimates a pitch contour for one selected channel in bounded PCM WAV windows. It retains unvoiced windows and groups consecutive windows into MIDI note candidates with source-frame bounds. TypeScript, JavaScript and the C ABI have no equivalent analysis entry point yet. [WAV pitch contour example](../sdk/portable-dsp/README.md#estimate-a-pitch-contour-from-a-pcm-wav)

The Python alignment example maps note-candidate frame bounds to exact Source Ticks using the authored tempo map and an explicit WAV origin. Its optional grid preview reports rounding errors and collapsed candidates. The CLI was checked against the published Python 1.0.0 wheel. [WAV note alignment example](../sdk/portable-dsp/README.md#align-wav-note-candidates-to-the-score)

The Python example stages reviewed WAV note candidates in one enabled empty melodic Clip. Staging rechecks the score and analysis, preserves bytes outside the Note array and rejects collisions or collapsed candidates. The published Python 1.0.0 wheel verified the example. [WAV-to-Core staging example](../sdk/portable-dsp/README.md#stage-wav-note-candidates-in-an-empty-clip)

JavaScript and Python reference examples exchange reviewed WAV-to-Core alignment reports and stage identical Core bytes. The released SDK 1.0.0 packages verified decimal-tempo alignment, review freshness and refusal of collapsed candidates on Windows. [JavaScript WAV-to-Core example](../sdk/portable-dsp/README.md#stage-wav-note-candidates-in-javascript)

The Core source-tick API maps ordered audio frame offsets from an explicit origin tick and sample rate to exact fractional Source Ticks. TypeScript, JavaScript and Python use the authored tempo map. The WAV note examples now call this public clock API. [Audio source-tick example](../sdk/portable-dsp/README.md#align-wav-note-candidates-to-the-score)

The Core Note placement API stages up to 64 ordered, disjoint pitched Notes into an enabled empty melodic Clip of a reviewed Core 6.0 score. The caller supplies the Clip and Track IDs, exact score SHA-256, integer Source Tick boundaries and Note IDs. The SDK preserves bytes outside that Note array and rejects saved-note overlaps on the target Track. [WAV-to-Core example](../sdk/portable-dsp/README.md#stage-wav-note-candidates-in-an-empty-clip)

Run the product-neutral adoption checks to compare capability findings, exact offline DSP output and the independent Tools host boundary. [SDK adoption and acceptance](SDK_ADOPTION.md)

Run the reference acceptance matrix to retain per-check results, environment and artifact digests. Native capabilities require the corresponding local binaries. [Reference acceptance matrix](SDK_ADOPTION.md#run-and-share-the-reference-acceptance-matrix)

The optional Windows CLAP gain example adds calibrated callback resource measurements to the saved-state playback check. It verifies the insertion PCM separately and leaves blocking waits and hardware-device processing unverified. [Restored gain playback](SDK_ADOPTION.md#verify-the-restored-gain-during-playback)

The Tools startup checker can audit a host transaction log against the preview, save, reopen and Undo artifacts for Core and OSTFP. [Independent host transaction audit](SDK_ADOPTION.md#match-an-independent-host-transaction-log)

The draft archive-edit acceptance check exercises both OSTFP save modes with reference storage, a local framed Tool and the Python and JavaScript SDKs. It compares the saved Score, checks retained media bytes and rejects stale profiles and revisions. [Archive-edit reference run](SDK_ADOPTION.md#hand-off-a-draft-tool-reference-in-ostfp)

The distribution workflow is configured to capture and compare portable results on Linux, macOS and Windows. [Cross-platform comparison](SDK_ADOPTION.md#compare-portable-captures-across-operating-systems)

The optional Windows endpoint probe records event-driven shared render and checks prepared native gain, filter and delay against a sample oracle before silent submission. [Windows audio endpoint observation](SDK_ADOPTION.md#observe-a-windows-audio-endpoint)

The optional Windows endpoint probe also checks a separate mono detector, linked stereo reduction and unchanged detector samples before silent submission.

Independent CLAP validation can be bound to the sidechain replay module and retained alongside the reference OSTFP and PCM evidence. [Independent CLAP validation](SDK_ADOPTION.md#retain-independent-clap-validation-with-sidechain-replay)

The sidechain distribution example can export checked program and detector WAV inputs and validate another host's stereo WAV sample by sample. [DAW WAV export check](SDK_ADOPTION.md#check-sidechain-wav-exports-from-another-host)

A separate OSTFP example shares one detector across three native bindings and checks that scoped gain edits preserve the other routes and saved device states. The report distinguishes fresh native captures from reference results. [Three-format sidechain acceptance](SDK_ADOPTION.md#share-one-detector-between-clap-vst3-and-au)

The retained-preset acceptance fixture contains two Windows x64 master captures from different hosts, along with a separate offline export for the second host. Its callback replay checks restoration, withdrawal, fresh-process reopen, the actual enabling event and an intentionally late enable against the recovered audio. It also retains the direct OSTFP refusal observed in the second host. Direct native import, physical output and callback resource verification remain open. [Retained-preset playback acceptance](SDK_ADOPTION.md#check-recovered-preset-playback-at-the-host-master)

The instrument handoff example verifies bound native state and optional external preset digests and distinguishes an unavailable instrument from a refused state. [Instrument handoff acceptance](SDK_ADOPTION.md#transfer-instrument-state-between-hosts)

A reference receiver maps an exact Bank and Program selection to a pinned local state and reports unmapped or ambiguous selections before audition. [MIDI patch map acceptance](SDK_ADOPTION.md#resolve-a-midi-patch-in-the-receiving-host)

The Instrument Preset Map draft has a Python reference preflight and a JavaScript receipt check using SDK 1.0. The reproducible fixture covers a fixed Visit's Program Change and two receiving bindings. The Windows x64 CLAP and FluidSynth reference audition checks apply the bound state or select the authorized sound bank preset after a fresh preflight. Live DAW integration remains a separate capability. [Preset map draft](SDK_ADOPTION.md#instrument-preset-map-draft-v1)

The native acceptance example checks exact seek reconstruction, cleared-state seeks, latency-matched bypass and delay tail at two rates with existing ABI 1 processors. [Seek acceptance](SDK_ADOPTION.md#seek-latency-matched-bypass-and-tail)

Development builds expose the version 1 OSTFP opening preflight in TypeScript and Python. The evaluation separates captured original bytes from successful edition validation and reports additional checks for saved preview, offline render and real-time host execution. [OSTFP opening preflight](SDK_ADOPTION.md#ostfp-opening-preflight)

Edition inspection, validation and preflight accept optional, host-authorized external bytes in both bindings. A required asset can be resolved by its declared SHA-256. The SDK keeps source bytes and ZIP bindings intact. Host access, resource use and rendering are separate integration checks. [External asset input](SDK_ADOPTION.md#open-a-project-with-authorized-external-bytes)

A host can pass the SHA-256 recorded when it reviewed the OSTFP as expectedArchiveSha256 in JavaScript or expected_archive_sha256 in Python. The SDK hashes its captured archive before parsing the ZIP or consulting supplied assets. If the archive differs, the report preserves the observed identity and returns SDK.STALE_ARTIFACT at /originalIdentity/sha256. Opening stays blocked until the host reviews the new archive.

The JavaScript and Python reference host commands can reassess the same archive after receiving authorized local files. Both verify the selected archive identity and return the current decision for each operation. [Recovery and reassessment](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

## 2026-12-18 Independent distributions

[Release checklist](../../../releases/APPROVAL.txt) · FEATURES.tsv · Keys 0.24.0 · Windows x64 MSVC · 48000 samples · energy 113.58265251 · 2/2 ZIP.

<a id="sdk-1-0-stability-scope"></a>

## SDK 1.0 proposed stable operations

Each row describes the input and behavior tested for the proposed stability scope. The links open the reference for the corresponding public API. TypeScript entry points also run in JavaScript.

| Operation ID | Covered input and behavior | TypeScript / JavaScript | Python |
| --- | --- | --- | --- |
| `project-byte-preservation` | Open bounded Core 5.4.0 or 6.0.0 and OSTFP 1.4 or 2.0, preserving original bytes. Package a standalone Score with the matching Manifest edition. | [openProject](../sdk/reference/typescript/archive.md#openproject) · [packageScore](../sdk/reference/typescript/archive.md#packagescore) | [open_project](../sdk/reference/python/archive.md#open_project) · [package_score](../sdk/reference/python/archive.md#package_score) |
| `bounded-lite-conversion` | Expand Lite 1.0.0 and project supported Core or OSTFP inputs to Lite. The result APIs report complete, partial or rejected conversion with the applicable losses. | [convertLiteToCore](../sdk/reference/typescript/migrate.md#convertlitetocore) · [convertCoreToLiteResult](../sdk/reference/typescript/migrate.md#convertcoretoliteresult) · [convertOstfpToLiteResult](../sdk/reference/typescript/migrate.md#convertostfptoliteresult) | [convert_lite_to_core](../sdk/reference/python/migrate.md#convert_lite_to_core) · [convert_core_to_lite_result](../sdk/reference/python/migrate.md#convert_core_to_lite_result) · [convert_ostfp_to_lite_result](../sdk/reference/python/migrate.md#convert_ostfp_to_lite_result) |
| `core-resource-migration` | Migrate a standalone Core 5.4.0 Score to 6.0.0 with all referenced resource bytes supplied by the caller. Preserve saved URIs. | [migrateCoreWithSuppliedResources](../sdk/reference/typescript/migrate.md#migratecorewithsuppliedresources) | [migrate_core_with_supplied_resources](../sdk/reference/python/migrate.md#migrate_core_with_supplied_resources) |
| `musicxml-opening-tempo` | Preview and stage the opening tempo from uncompressed MusicXML 4.0 against an existing standalone Core 6.0.0 Score. | [previewMusicXmlInitialTempo](../sdk/reference/typescript/migrate.md#previewmusicxmlinitialtempo) · [stageMusicXmlInitialTempo](../sdk/reference/typescript/migrate.md#stagemusicxmlinitialtempo) | [preview_musicxml_initial_tempo](../sdk/reference/python/migrate.md#preview_musicxml_initial_tempo) · [stage_musicxml_initial_tempo](../sdk/reference/python/migrate.md#stage_musicxml_initial_tempo) |
| `musicxml-repeat` | Preview and stage the supported finite repeat with an explicit measure map in Core 6.0.0 or OSTFP 2.0. | [previewMusicXmlRepeat](../sdk/reference/typescript/migrate.md#previewmusicxmlrepeat) · [stageMusicXmlRepeat](../sdk/reference/typescript/migrate.md#stagemusicxmlrepeat) · [previewMusicXmlOstfpRepeat](../sdk/reference/typescript/migrate.md#previewmusicxmlostfprepeat) · [stageMusicXmlOstfpRepeat](../sdk/reference/typescript/migrate.md#stagemusicxmlostfprepeat) | [preview_musicxml_repeat](../sdk/reference/python/migrate.md#preview_musicxml_repeat) · [stage_musicxml_repeat](../sdk/reference/python/migrate.md#stage_musicxml_repeat) · [preview_musicxml_ostfp_repeat](../sdk/reference/python/migrate.md#preview_musicxml_ostfp_repeat) · [stage_musicxml_ostfp_repeat](../sdk/reference/python/migrate.md#stage_musicxml_ostfp_repeat) |
| `ostfp-diagnostics` | Check supported OSTFP structures and references with caller-supplied limits. Preserve documented diagnostic codes and locations. | [validateOstfp](../sdk/reference/typescript/archive.md#validateostfp) · [validateEditionOstfp](../sdk/reference/typescript/archive.md#validateeditionostfp) | [validate_ostfp](../sdk/reference/python/archive.md#validate_ostfp) · [validate_edition_ostfp](../sdk/reference/python/archive.md#validate_edition_ostfp) |
| `serial-dsp-hard-clip` | Render a bounded standalone serial DSP graph with hard clipping from explicit PCM input. | [renderPortableDspSerial](../sdk/reference/typescript/audio.md#renderportabledspserial) | [render_portable_dsp_serial](../sdk/reference/python/audio.md#render_portable_dsp_serial) |
| `wave-pcm-comparison` | Recompute comparison measurements for supported PCM16 and PCM24 RIFF/WAVE recordings with explicit thresholds. | [recomputeImplementationObservationPcm](../sdk/reference/typescript/evidence.md#recomputeimplementationobservationpcm) | [recompute_implementation_observation_pcm](../sdk/reference/python/evidence.md#recompute_implementation_observation_pcm) |
| `offline-phrase` | Generate a built-in offline phrase for one bar and adopt the tested lead, bass and drum candidates through an explicit call. | [generatePhrase](../sdk/reference/typescript/generation.md#generatephrase) · [materializePhraseCandidate](../sdk/reference/typescript/generation.md#materializephrasecandidate) | [generate_phrase](../sdk/reference/python/generation.md#generate_phrase) · [materialize_phrase_candidate](../sdk/reference/python/generation.md#materialize_phrase_candidate) |

Serial DSP preflight is a development preview for Python and JavaScript. It checks a proposed raw offline invocation using channel counts and frame limits before the host reads PCM.

The development build accepts the optional standard MusicXML 4.0 Partwise `PUBLIC` declaration for these operations. The XML bytes used for review and source hashes include the declaration. See the [MusicXML example and input limits](../examples/sdk/musicxml-playback/README.md).

The reference DAWproject exporter uses the published Python SDK to hand off beat-timed MIDI clips from a reviewed finite Visit plan. Its supported input is a score-only OSTFP with fixed playback. The optional adoption check replays two independent hosts' observations of notes and the project clock. [DAWproject handoff example](../examples/sdk/musicxml-playback/README.md#notation-dawproject-handoff)

Published SDK 0.15.0 passed the nine operation checks on Windows, Ubuntu and macOS with Node.js 22.0.0 and Python 3.11.0. A 1.0 release candidate needs its own isolated packages checked against the public baseline, with the same operation and runtime evidence tied to its commit. SQLite storage has a separate runtime requirement. Native format readers, draft Tools and plug-in integrations retain their preview status. Portable DSP C ABI coverage is checked per platform and library build. [Machine-readable scope](../../../../sdk/SCOPE.json) · [Published verification](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v0.15.0/SDK-0.15.0-verification.json) · [Compatibility review](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

The two TypeScript and JavaScript OSTFP repeat APIs are proposed additions to the stability scope. Their declarations are verified in the candidate package. At the minimum runtime, the shared example checks static routing and native PCM recording windows and compares the staged ZIP with Python. [OSTFP example](../examples/sdk/musicxml-playback/README.md#repeat-order-ostfp-stage)

## Global Mix Control development plan

The existing Parameter Catalog describes one authorized instance, Project Sync supplies the project revision, and Production Session describes saved routing. Phase 1 adds a host-supplied live snapshot at one project revision. The Python reference projects the granted tracks, plug-ins and connections and validates the existing catalogs. A live host still needs to capture tracks, routing and chain order on its control path and supply catalog snapshots using the same authorization. The next step is a live reference adapter and an optional read RPC, followed by parity checks for TypeScript, native hosts and MCP. The snapshot schema and host capability names remain draft decisions.

The Python reference now offers a read-only inventory method on the local parameter pipe. It captures layout and scoped live catalogs on the same serialized control path as parameter edits. The reference subprocess uses in-memory effects. Native DAW layout capture and other transports remain on the Phase 1 plan.

Phase 2 adds selection by host track type and musical role, then proposes a batch against explicit instance and catalog revisions. The proposal carries before and after values, the reason, evidence and per-target diagnostics. Preview is read-only. The host revalidates on Apply and reports full success, rejection, or a partial outcome with any failed restoration. A committed batch gets one host Undo entry. Shared semantic IDs require compatible type, unit and conversion. Host-declared roles take precedence over separately recorded inference with source and confidence.

The Windows Phase 2 reference verifies native VST3 and CLAP batch Apply and Undo over the JSON pipe and MCP with or without OSTFP saving. The in-process tests recover lost save replies from SQLite. The saved transport replay verifies that a competing writer's archive stays intact, the losing batch restores both live devices, and the losing request has no receipt. The trusted host can reload the next saved checkpoint and distribute its projected views at one Project Sync revision.

Phase 3 negotiates chain insertion, removal, ordering, bypass, preset and state restoration as capabilities separate from parameter writes. Portable DSP can supply a processor through a host adapter when the corresponding capability exists. Phase 4 adds evidence from Score, MIDI, audio and routing for role suggestions and mix proposals. Studio and independent DAWs own enumeration, routing, processing, approvals, playback and Undo. The common SDK holds the interchange and validation contracts. VST3, CLAP and AU identity in the fixture establishes no native host capabilities. AAX stays outside this adapter scope.

The Phase 3 reference offers a revision-bound read of the visible effects on a track. The pipe and MCP share its reply schema. The read returns ordered effect IDs and bypass flags. Its supportedOperations list is empty while chain editing is unimplemented.

The reorder preview compares an explicit before and after order with the complete authorized effect chain at one revision. It rejects an incomplete grant, stale order or changed membership. An opt-in layout adapter now verifies Apply, readback, rollback and Undo. The pipe and MCP expose the edit when the host provides the adapter and grants access. The reference verifies connection-scoped receipts against in-memory layout. Saved topology and audio processing remain separate milestones.

The saved reference adapter reorders effect slots in one bound Production channel, reopens the resulting device order and restores the exact archive on Undo. The Windows fixture uses native VST3 and CLAP state assets and observes SQLite storage. Audio processing through the reordered chain is pending.

A fresh MCP host can now load the saved Production order and bound native states before serving a new live project. It uses new session grants, receipts and Undo. The Windows replay verifies the reopened order and a new Apply and Undo.

The insertion preview uses a host-offered catalog filtered by track grants. It matches an exact format and plug-in ID at the catalog revision and verifies the full chain order at the project revision. The pipe and MCP support confirmed insertion and Undo with a live reference adapter and connection-scoped receipts. The Windows reference test saves a native CLAP beside a VST3 in one bound OSTFP channel. A fresh MCP host restores its order and gain using a local identity allowlist. The original session restores the exact archive on Undo. General plug-in recovery and independent DAW support remain open.

The Windows saved-insertion replay covers independent MCP cancellation immediately before and after both insertion and Undo commit. Before commit the project and archive stay at their current revision. After commit the originating connection can recover the receipt. The replay runs in SQLite DELETE and WAL modes.

The Windows fixture processes four Float32 samples in the published effect order. The VST3 output becomes the left and right channel input of the inserted CLAP. The replay compares the samples before insertion, after the save, in a fresh MCP host and after Undo. This evidence covers one mono-to-stereo gain chain.

The Python reference host and its pipe and MCP adapters can preview native effect removal at the current revision of one bound Production channel. The preview reports automation and sidechain dependencies. Apply removes a dependency-free slot and updates the live catalogue and Project Sync. Undo by the originating connection reattaches the instance and restores the exact archive. Pipe and MCP repeat the original result for the same request ID and proposal or Undo revision. Independent DAW support remains open.

The Phrase audition client can return MCP effect measurements without saving an audition WAV or invoking the separate inspector. Both low-pass and saved gain previews support optional frame windows.

Saved gain-lane auditions use the same checked MCP preview and WAV export flow as cutoff auditions. The client returns the measured peak and RMS alongside the saved gain plan.

The generated Phrase audition client discovers low-pass preview support and binds the filtered WAV export to the audition, mapped cutoff plan and effective frame range.

SDK distribution jobs retain the low-pass cutoff input WAV, plan and comparison report for replay. The independent Linux build checks all three platform reports against re-rendered PCM and recomputed levels.

The standalone low-pass excerpt comparison recomputes preview levels from WAV samples and verifies that the selected PCM matches a separate full render. An alternate C ABI build can supply the full render.

Low-pass and gain previews report a 32-bit input container when it carries 24 valid bits. Windows verified the cutoff plan levels and packed PCM24 exports against both input encodings, and rejected invalid padding after the selection.

A low-pass cutoff plan render can verify the WAV, normalized cutoff plan and effective frame range from a preview. Windows verified matching CLI and local MCP exports and cleanup when the WAV changed during a checked render.

Low-pass cutoff plan preview measures per-channel peak and RMS over an optional source-frame range and windows without writing a WAV. On Windows the CLI and local MCP results matched the source and rendered PCM16.

A WAV low-pass cutoff plan can render an absolute source-frame selection. The filter history and cutoff changes preserve the original source timeline. Windows verified matching PCM against a slice of the full render.

The gain excerpt verifier checks manifest hashes, PCM slices and measured levels. It can independently replay the saved gain plan. The distribution comparison runs it on Linux, macOS and Windows captures using an independent Linux build.

Distribution jobs retain the saved OSTFP gain excerpt as a standalone replay archive with the exported plan, WAVs, measured preview, render result and per-file SHA-256 identities.

Gain preview can bind a subsequent render to the same WAV, gain plan and effective frame range. The renderer checks the identities and checks the file again before publishing. Windows verified stale-input rejection and staged-output cleanup.

The saved OSTFP gain-lane exercise passes its exported 268-frame plan to a standalone WAV MCP adapter. Windows verified the excerpt and three peak/RMS windows across the tempo change against a full PCM24 render.

WAV gain-plan rendering can save an absolute source-frame range while preserving gain state from earlier frames. Clipping is checked on the emitted samples. Windows validated PCM24 excerpts against a full render and rejected an input truncated after the selected range.

Gain-plan preview supports an optional absolute source-frame range. It preserves ramp state from before the range. Windows compared a PCM24 preview beginning inside a ramp against the rendered WAV and rejected an out-of-range selection.

The hosted strict sidechain comparison passed for Linux, macOS and Windows in run 48075718493. The downloaded captures reproduced all 87 renders using an independent Windows C ABI build and matched the hosted comparison results. [Hosted comparison](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48075718493/job/147527494471)

Gain-plan rendering can reject samples that would clip during PCM quantization. The optional check aborts before WAV publication. Windows verified late clipping and successful rendering of in-range full-scale PCM16 and PCM24.

Gain preview optionally counts rounded output samples that require clamping to signed PCM bounds. Counts are per channel for the whole file and each requested window. Windows verified full-scale samples and actual clipping for PCM16 and PCM24.

Gain-plan preview can report up to 256 consecutive source-frame windows in addition to whole-file levels. Windows compared PCM16 and PCM24 windows, including a short final window, against rendered samples.

Gain-plan preview runs native processing without producing a file. Its per-channel peak and RMS reflect the WAV writer's PCM rounding and clipping. Windows tests matched the preview against rendered PCM16 and PCM24 samples.

The gain-plan preflight validates PCM and the schedule against the input frame count. It reports the final event's exclusive end frame. Windows verified matching CLI and MCP summaries and rejection of a ramp beyond the source.

The standalone WAV MCP adapter exposes frame-addressed gain steps and ramps when the gain smoother is available. Windows verified matching CLI and MCP output and rejection of invalid frame dimensions or schedules.

Distribution jobs require curve digests for all automated sidechain measurement reports, including nested bit-depth, detector handoff and gain captures. The default comparator still accepts historical reports without the digest.

New automated sidechain measurements include the SHA-256 of the ordered curve plan. Verification rejects a curve changed independently of that checksum. Legacy reports still verify and replay against their saved WAVs.

New sidechain CI captures retain the exact producer library and WAV inspector. Cross-platform comparison checks each binary against the producer record and re-renders the WAVs with a separate local C ABI library.

The sidechain measurement client passes the original WAV identities to the renderer for both fixed and curve measurements. In a Windows MCP test, replacing the detector before rendering prevented output publication.

The fixed sidechain preflight validates both PCM streams, requires matching sample rates and frame counts, and returns input WAV identities without rendering. The Windows CLI and MCP agreed, and the render accepted the returned identities.

Fixed and automated sidechain renders can both check recorded input WAV identities. Fixed rendering accepts the program and detector records. Curves additionally require the plan digest. Windows CLI and MCP agreed, and all 58 retained Linux and Windows renders replayed successfully.

The sidechain curve replay passes the recorded program and detector WAV identities to the renderer and derives the curve identity from the saved report. It rejects an input changed after verification. All 58 re-renders of the retained Linux and Windows captures matched on Windows using an independent build.

The native Windows same-product VST3 reference uses two instances on one saved Production channel. It passed live and offline verification of eight OSTFP exports. The offline checker rejected exchanged saved bindings even when the report used that exchanged mapping consistently across restarts.

The native AUv3 same-product workflow requests all eight OSTFPs for state-isolation verification. A local synthetic package test placed both devices on one channel and rejected an exchanged instance-to-device mapping even though both devices had the same product ID.

The macOS mixed AUv3 and CLAP workflow is configured to export all eight OSTFPs and require per-device native-state isolation in both the live and Linux offline checks. The hosted run records the result.

The native checkpoint checker can verify that each Apply changes only its target's bound state bytes across two saved devices. Windows VST3 and CLAP passed the SQLite replay and offline verification with the two intermediate OSTFP exports.

The external checkpoint checker can retain the six saved OSTFP exports from an opaque store and verify their bytes and device bindings offline. Windows VST3 and CLAP SQLite replay passed, and the checker rejected a missing export and a valid OSTFP from the wrong stage.

The external checker independently opens direct OSTFP checkpoints when saved archive and device binding checks are both required. It resolves both devices within their saved Production channels and verifies product identity and bound plug-in state. The Windows VST3 and CLAP direct-file replay passed.

The external checkpoint checker validates catalog replies from both a live host and recorded evidence. An invalid live reply stops the sequence before the next request. Windows VST3 and CLAP passed live and offline replay.

The native checkpoint checker validates both saved gain catalogs and a fresh project identity before retrying a proposal against the same unchanged OSTFP. Windows VST3 and CLAP passed the live sequence and offline verification.

The checkpoint checker validates both saved gain catalogs after reopening and after Undo before it requests a receipt or dispatches another edit. Windows VST3 and CLAP passed live OSTFP checkpoint replay and offline evidence verification.

The OSTF Tools checkpoint checker verifies both opening parameter catalogs before dispatching the first edit in a fresh host process. The Windows VST3 and CLAP reference passed saved OSTFP and offline replay. Independent DAW execution remains pending.

The standalone Windows test hands a trimmed PCM24 WAV from the CLI to MCP DC correction, gain and inspection. The independent client validates the published input and output schemas, tracks the returned file names and measures the final peak, RMS and offset against independently authored samples. [Standalone WAV tools](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)

The Python and JavaScript immediate-edit reference hosts use one set of output schemas. On Windows, an independent Python client validated the Node host's advertised contracts and actual replies for editable devices and a read-only peer. Hosted macOS verified the native AUv3 saved MCP consumer against the five immediate reply schemas. [Catalog and edit replies](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md)

The reference pipe and MCP advertise a reply schema for instance discovery. The list contains each visible instance ID, native format and plug-in ID. An empty list is a successful reply. The external checker also accepts earlier hosts that omit this schema.

Before the reference replay asks for an edit, it checks each catalog against the discovered instance ID, native format and plug-in ID. For the two-device fixture, both opening catalogs must describe the same project and project revision.

The reference pipe and optional MCP adapter publish output schemas for the authorized parameter catalog, immediate Preview, Apply, receipt lookup and Undo. Independent Windows clients validated live VST3 and CLAP replies, including read-only and unavailable instances, and saved OSTFP results with both SQLite journal modes. macOS CI verified AUv3 catalog discovery. The SDK catalog parser still validates constraints that depend on multiple fields. [Reply discovery](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md)

[HTTP edit recovery](../examples/sdk/network/README.md) uses SDK 1.1.27 on Windows. Python and Node.js clients alternate two preapproved 5.4 title proposals over loopback HTTP. The host starts with the base and approved identities only. It requests missing Score and Manifest ranges, accepts reordered duplicates, rejects mismatched inventories and verifies complete members before commit. Python prepares messages for both clients. The Python host atomically saves the project, previous bytes and EfficientCommitHost checkpoint in SQLite. Both orders recovered the receipt after forced exit and rejected a stale base. This covers local HTTP and a temporary grant per proposal. The [WAV restart test](../../../../examples/sdk/network/test_wav_resume.py) reuses a backing resource and sends a complete replacement WAV plus two documents. Six verified ranges survive host termination. Node.js sends the other six after a fresh grant. The committed project and Undo bytes match the fixture. Corrupt and revoked staging cannot resume. The [60-second WAV check](../../../../examples/sdk/network/test_long_take.py) uses Python on Windows to recover from SQLite capacity limits mid-transfer and during commit. The 46 ranges are persisted in the SQLite file and reread individually. Final validation materializes the complete project. ZIP and expanded limits are 32 MiB each. The [mutual TLS example](../examples/sdk/network/README.md#mtls) adds Windows loopback HTTPS with TLS 1.3. Python sent six ranges and Node.js sent the remaining six after the trusted participant certificate changed at restart. The clients recovered a lost commit reply for the 200 ms WAV. The [Python recovery client](../examples/sdk/network/README.md#delivery) checks request IDs and saved progress before retry. Windows loopback mTLS tests dropped application requests and replies and replayed a stale range response. Only the missing range was resent for a short WAV. A 60 s WAV committed once despite losing the first commit request and the next reply. The [standalone review CLI](../examples/sdk/network/README.md#standalone) uses independent Windows processes on 127.0.0.2. The approved offer and public certificate are exchanged separately. Only the sender needs the proposed OSTFP. The host verifies the restored receipt and exports the committed project to a new file. The stored fixture matched exactly. The [session status CLI](../examples/sdk/network/README.md#status) verifies progress and receipt identity without issuing a grant or sending edits. Windows loopback checks preserved all four SQLite tables across queries. Local suspension survived restart, blocked commit and invalidated prior grants. The [optional restart recovery](../examples/sdk/network/README.md#restart) checks the stored database ID and access generation across one host restart. A Windows loopback sender delivered four WAV review ranges before restart and the remaining eight afterward. A separate lost commit response required only a receipt lookup after reauthorization. Database copies retain their ID, so rollback detection is out of scope. Identity enrollment, certificate revocation, two-device testing and synchronized playback remain open. [Network maturity](../../../../sdk/features/maturity.md#area-network)

The installed SDK checkpoint checks for fixed Distributed Session 0.7 include recovery after a lost SQLite acknowledgement. An equivalent JSON retry replays, and changed assignment content with the same event ID is rejected. Two processes race with different valid checkpoints at the same storage revision, and the saved bytes match the winner. The npm and wheel built by macOS CI were verified and installed offline on Windows. Both produced the original checkpoint identities and passed exact replay, handoff, competing writes, lost acknowledgement, and reordered lifecycle delivery. [Save recovery](../../../guides/en/sessions.md#session-save-recovery) · [macOS candidate packages](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47623951466/artifacts/15976218749)

The optional Windows MinGW CLAP modules link the compiler runtime statically. The gain and limiter effects, single- and eight-voice instruments, and three test plug-ins passed clap-validator 0.4.1 with only Windows system directories on `PATH`. [Build and distribution](../sdk/portable-dsp/README.md#build-the-optional-clap-gain-effect)

The Windows MinGW reference host also links the compiler runtime statically. Its four host tests ran with only Windows system directories on the executable search path.

The in-process OSTF Tools reference host rechecks local client authorization after native capture. Windows VST3 and CLAP fixture tests verify disconnect during catalog read, preview, Apply, receipt recovery and Undo. While Project Sync publication is pending, an authorized replay recovers its committed result and reports the pending publication; new writes and confirmed Undo wait for publication. Standalone DAW integration and external transport remain unverified. [Native replay](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

The four reader editions connect the simulated first parameter edit to the native Windows VST3 and CLAP replay. The walkthrough includes stale catalog changes, separate caller receipts and Project Sync publication recovery. [Shared client walkthrough](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

Standalone Portable DSP WAV inspection and aligned comparison also accept mono or stereo packed PCM24 RIFF WAVE. Windows CLI and MCP checks cover signed sample decoding, normalized range and window measurements, and PCM16-to-PCM24 comparison. PCM16 endpoint counts require PCM16. [WAV inspection](../sdk/portable-dsp/README.md#measure-peak-and-rms-in-a-wav-file)

Standalone WAV gain applies the same Portable DSP Float32 stage before rounding and saturation. It accepts packed PCM24 and WAVE_FORMAT_EXTENSIBLE with 24 valid bits in a 32-bit container and zero low padding. Both produce packed PCM24. Windows CLI and MCP tests checked width metadata, unity, ties, clipping and block boundaries. [WAV gain](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)

Standalone peak normalization accepts packed PCM24 and 24 valid bits in a 32-bit container and writes packed PCM24. Windows CLI and MCP verify requested versus measured peaks, including a quiet two-step PCM24 peak below the PCM16 step size. CLI also covers asymmetric endpoints, silence, empty WAVs and peaks in a later stereo block. [WAV normalization](../sdk/portable-dsp/README.md#normalize-a-wav-to-a-target-peak)

Standalone fades accept packed PCM24 and 24 valid bits in a 32-bit container. Both write packed PCM24 using the same fade schedule. Windows CLI checks both ramp endpoints and every sample of a stereo fade across block boundaries. MCP validates the reported peak and the input container width. [WAV fades](../sdk/portable-dsp/README.md#fade-the-beginning-and-end-of-a-wav)

Standalone edge trimming accepts packed PCM24 and 24 valid bits in a 32-bit container. Both write packed PCM24 and report the source start and frame count. Windows CLI verifies strict threshold comparison and preserved quiet frames inside the range, while MCP verifies the resulting packed output in a trim-to-fade chain. [WAV trimming](../sdk/portable-dsp/README.md#trim-quiet-audio-from-the-ends-of-a-wav)

Standalone downmix and channel selection read packed PCM24 stereo or 24 valid bits in a 32-bit container and write packed PCM24 mono. Windows CLI checks signed ties in the downmix, exact selected samples, endpoints, block boundaries and empty audio. MCP checks mono samples, peak and the source container width. [WAV downmix](../sdk/portable-dsp/README.md#convert-a-stereo-wav-to-mono) · [Channel selection](../sdk/portable-dsp/README.md#export-one-channel-of-a-stereo-wav)

Standalone polarity inversion reads packed PCM24 or 24 valid bits in a 32-bit container, applies to all or one stereo channel and writes packed PCM24. Windows CLI checks minimum-value saturation, reversible unsaturated samples and rejection of padding on either channel. MCP verifies the one-step residual after right-channel inversion and downmix. [WAV polarity](../sdk/portable-dsp/README.md#invert-the-polarity-of-a-wav)

Standalone DC offset removal reads packed PCM24 or 24 valid bits in a 32-bit container, subtracts exact channel means before rounding and clipping, and writes packed PCM24. Windows CLI verifies both endpoints, half ties and multi-block stereo. MCP verifies the input offset and independently inspects the corrected WAV. [DC offset removal](../sdk/portable-dsp/README.md#center-a-wav-around-zero)

Standalone WAV discovery publishes accepted WAVE_FORMAT_EXTENSIBLE channel masks by channel count in CLI and MCP input metadata.

For extensible integer PCM, the standalone WAV CLI and MCP also advertise valid-bit counts by container width: 16 in 16, 24 in 24 and 24 in 32.

WAV write descriptors expose the output format tag, the input-to-output encoding map and possible channel counts through the CLI, local JSON tool and MCP.

C ABI WAV file effects expose output format tags and encoding maps in CLI and MCP, and publish extensible valid-bit counts on Python 3.12 or later.

The sine voice, sine delay send and sine voice pool WAV descriptors expose the classic PCM tag and the encoding selected by the requested sample width.

Stereo join and concatenation expose their input-pair equality requirements through the CLI, local JSON tool and MCP.

The local WAV adapter offers `compare` and `describe-comparison` subcommands for aligned peak and RMS comparisons and capability discovery. Both reuse the local JSON request and result contracts.

The standalone comparison CLI splits long ranges at the advertised native window limit and merges the windows with absolute frame positions. Range RMS uses a native inspection over the full selection.

The batched CLI comparison checks both inputs’ local file identity, size and timestamps after the full-range inspection and after each batch. It reports `input_changed` on a detected change.

The standalone WAV comparison CLI can produce a versioned range summary with per-channel peak and RMS differences using unwindowed native inspections.

The standalone WAV range summary is available through the local JSON adapter and as a discoverable read-only MCP tool. Both return the same versioned comparison as the CLI.

The planar comparison client prefers the advertised WAV summary tool in summary-only mode and uses an aligned single-window comparison with older inspectors. It checks measured output peaks against the renderer receipt on both paths.

Standalone WAV tools also read WAVE_FORMAT_EXTENSIBLE PCM16 and packed PCM24 when valid bits match container width and the mask specifies front-center mono or front-left/right stereo. Windows CLI verifies both widths and layouts; MCP processes an extensible mono PCM24 source. WAV writes use classic PCM headers. [WAV input formats](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)

Standalone inspection and extraction also support 24 valid bits in a 32-bit extensible PCM container. Extraction preserves the valid samples in packed PCM24. Windows CLI and MCP checks cover metadata, signed endpoints, ranges and byte equality. CLI rejects nonzero low bytes and removes an interrupted output. [PCM24 import](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)

Ubuntu 24.04 also passed the CLI and MCP WAV suites from the standalone source distribution at 3ea4320c, including packed and 32-bit-container PCM24. [Ubuntu standalone job](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47543538585/job/145746952747)

The standalone WAV extractor preserves packed PCM24 sample bytes and source format in the selected frame range. Windows CLI checks cover odd mono data padding, empty extracts, and a stereo range spanning multiple copy blocks. The MCP response validates and the written WAV matches the CLI byte for byte. [WAV extraction](../sdk/portable-dsp/README.md#extract-a-pcm-frame-range-to-a-new-wav)

Standalone reversal reorders frames from packed PCM24 or 24 valid bits in a 32-bit container and writes packed PCM24. Windows CLI checks mono, empty and multi-block stereo files, including a padding error found after staged output. CLI and MCP verify exact recovery of the packed samples after two reversals. [WAV reversal](../sdk/portable-dsp/README.md#reverse-a-wav-in-time)

Standalone silence padding accepts packed PCM24 and 24 valid bits in a 32-bit container and writes packed PCM24. Windows CLI checks the RIFF size limit including its alignment byte. CLI and MCP verify the silent frames, source container width and exact sample recovery through extraction. [WAV silence padding](../sdk/portable-dsp/README.md#add-silence-to-the-ends-of-a-wav)

The standalone WAV tool concatenates compatible PCM24 files across packed and 32-bit container layouts. Windows CLI and MCP verify sample order, source frame counts, PCM16/PCM24 mismatch rejection, late padding rejection and exact extraction at the split. [WAV concatenation](../sdk/portable-dsp/README.md#append-one-wav-after-another)

Standalone stereo joining accepts compatible mono inputs with packed PCM24 or 24 valid bits in a 32-bit container. Each PCM24 side can use a different container width and the output uses packed PCM24. Windows CLI and MCP verified exact sample interleaving and reported the container width per padded input. CLI also checked odd-byte mono input, byte-rate limits, mismatched frame counts and PCM16 versus PCM24 rejection. [Stereo join](../sdk/portable-dsp/README.md#join-two-mono-wav-files-as-stereo)

Standalone Portable DSP WAV inspection reports optional per-channel crest factors for a selected range and successive windows. The Windows CLI and MCP reports match. Silent and empty channels use null. [Crest factor inspection](../sdk/portable-dsp/README.md#measure-per-channel-crest-factor)

Aligned Portable DSP WAV comparisons can include before, after and difference crest factors for the full range and individual windows. Windows CLI and MCP checks covered gain scaling, clipping and undefined deltas for silence. [Crest factor comparison](../sdk/portable-dsp/README.md#compare-crest-factor-before-and-after-processing)


[Read the MIDI messages under a held note](../../../guides/en/score.md#midi-messages) · [Read the consonant before a note](../../../guides/en/score.md#phoneme-window) · [Read the lyrics for a selected vocal passage](../../../guides/en/score.md#lyric-window)

The optional standalone Portable DSP CLAP sine examples support volume expression for an explicitly addressed held MIDI note. Windows reference hosts verify per-note isolation, whole and split block equality, and unchanged output and receiver state after a rejected event. [CLAP note volume](../sdk/portable-dsp/README.md#clap-sine-note-volume)

The same CLAP sine examples support relative tuning of a held MIDI note on an explicit channel and key. Windows tests check tuning alongside channel pitch bend, same-key isolation across channels, reset at note-on, and block rejection without applying an invalid edit. [CLAP note tuning](../sdk/portable-dsp/README.md#clap-sine-note-tuning)

The separate CLAP native note example supports eight simultaneous voices and addresses overlapping notes by their host note IDs. Its reference host checks independent tuning and gain, release and choke, and delivery of the original note address in deferred end notifications. [Native CLAP note IDs](../sdk/portable-dsp/README.md#clap-native-note-id)

The native note example initializes pitch and attack level from matching expression values on the note-on frame. The reference host compares rendering the same events before and after note-on, including a block split at that frame and two note ends at the same later frame.

The CLAP reference host replays a 640-frame native note stream in three block layouts, comparing both audio channels against five independent voices and matching five note-end addresses and sample positions. A fourth run refuses one of two simultaneous notifications and verifies that only the refused notification is delivered late.

The native CLAP reference host and the installed C ABI WAV renderer replay the same 640-frame performance using different block sizes. On Windows both channels matched at every sample in PCM16 and packed PCM24. The comparison runs in the Linux and Windows CLAP workflows.

The comparison also has a 1.408-second audition with stretched note timings. On Windows the 67,584-frame CLAP and C ABI WAVs matched in both PCM widths, including silence before the last note and after its choke.

The CLAP comparison writes a note timeline from the same program it sends to the C ABI renderer. The diagram places pitch and gain events on the source frame axis and distinguishes release tails from chokes. The Linux and Windows CLAP jobs compare the regenerated audition timeline with the figure in the manual.

The audition timeline also displays the measured CLAP PCM24 peak on that axis. The comparison keeps the exact maximum absolute PCM code across both channels per 384-frame window. The Windows audition's 176 windows matched the independent WAV inspector.

The CLAP audition can be processed with the existing C ABI high-pass and the standalone WAV gain tool. The Windows example verified identical filter output at two block sizes, exact half-gain PCM rounding, and aligned input and output measurements. [Audition effect chain](../sdk/portable-dsp/README.md#clap-audition-effects)

An OSTFP comparison example saves the audition WAV and the same filter and gain graph. On Windows, both SDKs produced identical Float64 audio and both package checks reported no diagnostics. The graph output rounded to PCM24 stayed within one sample code of the standalone two-file processing chain. [Saved audition graph](../sdk/portable-dsp/README.md#clap-audition-ostfp)

Both SDKs independently decode the bound PCM24 WAV before running the graph. The comparison rejects changed intermediate PCM, a bound PCM16 WAV and a missing Core binding. [Audition comparison](../sdk/portable-dsp/README.md#clap-audition-ostfp)

The audition comparison exports the saved-graph render as `output.wav`. JavaScript checks every PCM24 sample against its render and the standalone WAV inspector checks peaks. [Audition output](../sdk/portable-dsp/README.md#clap-audition-ostfp)

The saved-project preview compares the bound source and rendered WAV on aligned 384-frame windows. Windows cross-checked per-channel peak and RMS values for both recordings over all 176 windows. [Saved-project level comparison](../sdk/portable-dsp/README.md#clap-audition-ostfp-levels)

The optional eight-voice timing probe verifies identical direct and CLAP samples over 128 consecutive stereo blocks with 128 addressed volume events per block. The documented Windows timings include OS scheduling. [Dense note-volume benchmark](../sdk/portable-dsp/README.md#measure-polyphonic-clap-note-volume)

The Node.js OSTF Tools reference host checks one plug-in parameter edit and Undo on a simulated backend. This example reuses the SDK proposal envelope. Native adapters and saved project interoperability remain open. [Scope and example](../examples/sdk/tools-editing/README.md#try-one-plug-in-parameter-edit)

The JavaScript and Python reference hosts replay the same 19 steps and match the request bytes and observed results for a simulated reverb edit. [Shared cases](../../../../examples/sdk/tools-editing/plugin-parameter-vectors.json)

The Windows VST3 fixture verifies a public gain parameter with the native controller and audio processor. A block-start write affects four mono Float32 samples. The native fixture and the JavaScript and Python reference hosts are separate test runs. [Native probe](../sdk/cpp/README.md#windows-native-module-smoke-test)

The Python reference host can also drive the native VST3 gain fixture with the identical proposal produced by the JavaScript and Python encoders. The Windows test checks Apply, Undo and preservation of a later manual edit in a single live instance. [Native bridge](../examples/sdk/tools-editing/README.md#apply-the-same-request-to-a-live-vst3)

The same host drives the VST3 fixture and the independently built Portable DSP CLAP gain. On Windows, the matched request and outcomes cover an immediate block-start value, native readback, audio and Undo. The exact-readback session rejects a percentage that the CLAP Float32 gain cannot round-trip. [VST3 and CLAP comparison](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

One Python reference project session now exposes both Windows fixtures to a JavaScript proposal client. It enumerates permitted instances and shares the project revision across them. Preview, native Apply, readback and Undo use the same typed proposal contract for both targets. This is an in-process reference for immediate numeric edits. [Two-instance example](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

Multiple local clients of the same reference session receive scoped discovery and request receipts. The Windows replay rejects other clients' Undo, read-only writes, stale edits and operations after disconnect. The remaining client can still edit, read and Undo. [Multi-client replay](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

The two-device reference binds discovery, edit and Undo access to Project Sync subscriptions and checks replacement, reconnect, explicit disconnection and project close. Apply or Undo publishes once on the host's serialized control path. A failed capture leaves one pending revision that the host may publish without a second native write. [Attached clients and recovery](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

The JSON-pipe adapter checks connection liveness before dispatch and at the write guard, including for callers that supply liveness to the pipe without attaching it to the client grant. Buffered requests and disconnect during confirmation leave the value and revision unchanged. A write committed before disconnect is still visible to a fresh client, while the old receipt and Undo entry remain scoped to the closed connection. [Pipe replay](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

The Windows saved-project reference opens one VST3 and one CLAP device on a common OSTFP checkpoint. Both SDKs resolve the same bindings after interleaved edits. The latest Undo restores the exact earlier ZIP, including the other device's saved state, and reopening restores both devices. [Shared checkpoint](../examples/sdk/tools-editing/README.md#save-both-devices-in-one-ostfp)

The shared checkpoint also covers two instances of the same VST3 product on one Production channel. The reference routes by channel and device IDs, rejects aliased bindings, and preserves the other instance through save, Undo and reopen. [Same-product test](../examples/sdk/tools-editing/README.md#save-both-devices-in-one-ostfp)

The external checkpoint checker accepts two host-issued instance IDs and records their role mapping for offline replay. On Windows, the separate JavaScript host verified custom IDs across Apply, restart and Undo and the verifier rejected a swapped mapping. Independent DAW evidence remains pending. [External checkpoint replay](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

The optional `--require-instance-scope` checks that the host lists only the two authorized fixture instances. The JavaScript checkpoint replay passed. Offline verification rejected an extra instance at initial discovery and after an Undo restart. Independent DAW evidence remains pending.

Revision 6 checkpoint trials on Windows VST3 and CLAP and macOS AUv3 and CLAP passed their native save, reopen and Undo checks in CI. The independent host recipe documents the routing, fixture and evidence inputs. Independent DAW evidence remains pending.

Revision 2 evidence includes the authorized instance listing when opening and after each restart. The checker compares format and product identity with the parameter catalog before dispatch. Windows JavaScript evidence replay rejects duplicated IDs, catalog mismatches and product substitution across restarts. Revision 1 reports retain their original replay path. [Evidence replay](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

The rebuilt Windows native VST3 and CLAP reference passes revision 2 discovery, PCM and OSTFP replay with `--require-saved-ostfp`. This mode requires observations in every stage and checks the first Apply changes archive identity and advances the storage revision once. The previous macOS AUv3 run passed revision 2 replay. Independent DAWs remain pending. [Evidence replay](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [macOS result](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47585811976/job/145880439336)

Windows distribution CI builds the native modules using pinned Steinberg VST3 and CLAP interfaces, verifies the strict checkpoint profile and retains `windows-tools-checkpoint`. The same Visual Studio Release configuration passed locally with both PCM streams, saved OSTFP replay and all four binary identities. macOS passed the strict AUv3 checkpoint profile. [Windows replay](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [macOS test](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47586323707/job/145882077366)

Hosted Linux replay checks the Windows VST3/CLAP and macOS AUv3 artifacts, their reported source commit and the checker identity. Both hosted traces passed with `--require-device-bindings`. The Windows test rejected missing, aliased or swapped saved devices after restart with unchanged product IDs. Independent DAW evidence remains pending. [Hosted binding check](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47587740191/job/145887014969) · [Evidence verification](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

The shared session reloads the next external checkpoint into both devices before publishing the new view. The native test forces a failure on the second device, observes rollback with no notice, and retries successfully. [Multi-device reload](../examples/sdk/tools-editing/README.md#reload-an-external-multi-device-save)

A competing process saves a newer ZIP between the two native restores in the Windows VST3/CLAP and VST3/VST3 replays. The live states roll back without publication, and a reopened session continues editing from the winning durable revision. [Competing save during reload](../examples/sdk/tools-editing/README.md#reload-an-external-multi-device-save)

If one device rejects the saved state and the first device rejects rollback, the reference closes the session. Windows tests verify revocation of subscriptions, direct local reads, proposals, Undo and past receipts. A fresh instance restores the durable ZIP and resumes editing. [Failed rollback](../examples/sdk/tools-editing/README.md#reload-an-external-multi-device-save)

Both native gain fixtures restore their own captured state in fresh Windows instances. The reference checks native readback, rendered samples, original bytes and rejection of malformed or foreign state. This test uses separate temporary files. [State recall](../examples/sdk/tools-editing/README.md#restore-state-in-fresh-instances)

The two-format reference authors one OSTFP with both native states. JavaScript and Python reopen its device chains and resolve the declared state bindings before Windows restores fresh instances. Swapped bindings, a missing binding and a modified member are checked before any native restore. [OSTFP state replay](../examples/sdk/tools-editing/README.md#restore-state-in-fresh-instances)

TypeScript and Python stage replacement of one exclusively bound VST3, CLAP or AU state in OSTFP 2.0.0 with a single Production companion. The Windows native reference replaces VST3 state, preserves CLAP state and the unrelated WAV, and restores both in fresh instances. The macOS reference obtains identical OSTFP output from both SDKs after replacing one of two same-product AUv3 states and verifies both the selected parameters and PCM in a fresh process. [Parameters and error codes](../sdk/API_REFERENCE.md#replace-saved-plug-in-state) · [macOS native replay](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47562233292/job/145805911324)

The Windows reference also exercises the existing SQLite checkpoint storage with a prepared Undo, a durable save receipt and a competing writer. Rollback journal and WAL produce identical reopened bytes. A separate process can Undo a confirmed edit; stale saves and stale Undo preserve later checkpoints. [Save and Undo diagram](../examples/sdk/tools-editing/README.md#save-and-undo-with-a-competing-writer)

JavaScript and Python Project Sync reference hosts replay eight native-state checkpoints. The editor refreshes a permitted VST3 value while CLAP remains selected. Scope narrowing and rejection of stale delivery are verified in-process. [Plug-in projection replay](../examples/sdk/tools-editing/README.md#refresh-authorized-plug-in-views-in-another-tool)

The score-editing comparison verifies standalone OSTF and OSTFP through stdio and the native VST3 proposal interface. Separate JavaScript and Python Project Sync examples preserve the selected Note while publishing the new harmony at revision 2 and undoing it at revision 3. [Score edit and background harmony examples](../examples/sdk/tools-editing/README.md#compare-score-edits)

The Windows VST3 ABI probe also replays each SDK's exported parameter views in two live fixture Tool instances. Old revision replies and pre-narrowing notices are refused. Duplicate notices and rejected writes consume no extra snapshot. [Native replay](../examples/sdk/tools-editing/README.md#replay-the-parameter-views-through-vst3)

TypeScript and Python decode the draft typed parameter catalog. Shared cases cover numeric, boolean and choice values, effective grants, revisions and malformed catalogs. The Windows reference reads VST3 and CLAP gain in both SDKs before Apply, after Apply and after Undo. Immediate Boolean and choice writes have their own native fixture replays. The macOS reference verifies immediate gain editing and OSTFP opening-value replay with the Apple Multichannel Mixer. A scheduled change at sample 375 was accepted, but its PCM output changed gradually from sample 376. Sample-exact AU step playback, third-party AU and modulation remain open. [Parameter catalog](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) · [macOS measurement](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47559121591/job/145796031956)

The shared Python reference host can apply and undo Boolean and choice edits. The native adapter translates values, so the client sends a JSON Boolean or the catalog choice ID without a unit. Windows VST3 and CLAP fixtures exercise both types through the JSON pipe dispatcher, including readback, receipt retries and Undo.

The AUv3 reference can exercise the same two discrete edit types by mapping known gain values in its adapter. Run the AU parameter-tree checker with `--discrete` and the compiled probe. The replay measures both instances, verifies Undo, and restores the edited state into a fresh instance.

The saved reference replays Boolean and choice edits with two instances of the same plug-in product. The host saves the edited device state in OSTFP, publishes the typed values through Project Sync, and reopens both devices on fresh instances. Undo restores the original OSTFP bytes. The second device, Score and source WAV retain their original bytes throughout the edit.

The saved reference also commits a peer-device edit from a second host while the first host is awaiting confirmation. The first proposal becomes stale and leaves no receipt or native write. After explicit reconciliation, the winning OSTFP and typed Project Sync view agree. An Undo with an old revision leaves the winning archive intact.

The reference also checks a conflict after a typed write reaches the live plug-in. If a second host saves first, the original host restores the exact prior plug-in state and keeps its current Project Sync view. The losing edit has no Apply receipt or usable Undo. Explicit reconciliation then loads the saved winner.

The reference simulates a plug-in adapter reporting failure after loading the saved state. The host restores the previous live state and keeps its published revision. A successful retry loads the saved state and publishes one new revision.

If a second save overtakes a typed checkpoint during native restore, the reference host restores its previous live state and keeps the current Project Sync revision. Reopen loads the latest saved archive and publishes the restored typed values in a fresh session.

If both native restore and its rollback fail, the reference closes the affected project session. Existing catalog and edit clients lose access, and existing Project Sync subscriptions can no longer read it. A new session can load the last committed OSTFP.

After the session closes, a previously attached JSON-pipe client receives an empty instance list, a null catalog, and denied replies for preview, Apply, receipt lookup and Undo. These replies use the existing published output schemas.

A failed saved Apply or Undo can leave a staged native change. If the native device cannot be rolled back, the reference host returns reopen-required, closes client and Project Sync access, and lets a new session load the last committed OSTFP.

Revoking a client's write grant after native staging can also require rollback. The same session closure and reopen-required reply apply if that rollback fails.

The saved MCP replay restarts the host process after an interrupted Apply that cannot roll back. The reopened session reads the last committed OSTFP, finds no success receipt for the interrupted write, and rejects proposals addressed to the closed session. A proposal created for the reopened session can save and Undo against the same committed archive.

An interrupted Undo has its own durable receipt identity. When Undo never commits, the reopened host retains the preceding Apply and its saved checkpoint. The Apply receipt remains in storage, while both request IDs from the closed MCP session are absent from the new connection.

A saved Apply can be overtaken before its reply arrives. The MCP reference preserves the exact durable receipts for both saves. If rollback of the stale live device also fails, the client must reopen. The older Apply cannot Undo over the newer checkpoint.

When recovery requires reopening the project and native rollback succeeds, the reference retains the last published catalog and refuses new writes and previews on every instance in that project. The client can reopen to read the latest checkpoint and build proposals against its current revision.

An offline verifier checks an external host's MCP reopen trace and the exported OSTFP from both phases. Windows reference evidence covers SQLite rollback journal and WAL.

The same offline verifier can check a closed MCP session after unrecoverable native rollback, including revoked requests and the winning archive after reopen.

The external MCP verifier distinguishes a saved winner from an interrupted save that never commits. The latter compares the blocked and reopened OSTFP to a separate pre-edit export.

Optional MCP retry evidence verifies Apply and Undo receipts in the reopened session, an isolated change to the target's saved device state, and exact restoration of the reopened OSTFP.

The external retry checker also verifies byte identity of all unrelated OSTFP members across Apply.

The native-state retry check also verifies that Manifest and Production Session changes are confined to the selected state checksum and byte length and the updated document checksum.

Both SDKs expose the typed proposal check before native dispatch. Shared callers compare 23 immediate and 26 block-scoped decisions, including access precedence, stale catalog data, typed values and the frame boundary. [SDK API](../sdk/API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal) · [Reference test](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

When a host constructs the request directly, the revision must be numeric 1. A boolean revision returns `invalid-proposal` in both SDKs.

The macOS reference also registers an in-process AUv3 subclass with a grouped parameter tree. The TypeScript SDK in Node.js and Python generated equivalent immediate edit proposals using two distinct parameter addresses with the same low 32 bits. Applying and undoing the Node.js edit on address `9007199254740993` left address `1` unchanged. The reference covers immediate parameter control for the registered fixture. [macOS test](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47560386833/job/145800053616)

Two native instances of the AUv3 fixture expose the same product, IDs and opening values. The reference host rejects an immediate proposal addressed to the other instance and isolates both the edit receipt and Undo. Offline 48 kHz mono Float32 output followed Apply and Undo on the addressed instance. Preview and the other instance preserved their original PCM. [Two-instance replay](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47561031584/job/145802106374)

Two device-targeted Production opening points use the same full AUv3 address in one OSTFP. The reference fixture updates one point, reopens the package and explicitly replays the 25% value after Undo. Only the bound instance's offline output changes. [OSTFP AUv3 replay](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47561401633/job/145803270777)

A separate macOS fixture path captures the registered AUv3 unit's binary document state and reads the exact bytes from its bound OSTFP member. Restoration into a fresh process reproduced both saved parameters and the selected instance's PCM. External AUv3 plug-ins and state migration remain unverified. [Native AUv3 state replay](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47561739861/job/145804337211)

The shared saved host applies and undoes AUv3 edits with SQLite DELETE and WAL. An independent SQLite connection verifies the updated project and exact original archive after Undo. Project Sync's view preparation checks both native PCM outputs. Interrupting before commit preserves the last committed bytes and audio. Losing the storage return after a successful commit recovers via the durable receipt, and same-request replay leaves the committed revision and PCM intact. [AUv3 SQLite replay](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47563320967/job/145809342418)

The saved AUv3 MCP test also exercises a writable mix and a readable, non-writable copy on the same connection. It checks the denied edit and absent receipt, verifies the copy across checkpoints, and checks PCM at both host confirmations. The local simulated-gain run and hosted macOS native run passed, including exact OSTFP restoration, PCM, scoped receipt recovery and reopen. [Native AUv3 MCP evidence](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47630174612/job/146020665501) [AUv3 MCP fixture](../../../../examples/sdk/tools-editing/check_saved_au_mcp.py)

A separate MCP stdio client cancels the AUv3 Apply and Undo responses after SQLite commit and recovers both results on the same connection. Device revocation blocks its old receipts while the other device remains visible. A newly opened live project does not inherit the closed connection's receipts or Undo. The replay verifies archive identity and native PCM. [AUv3 MCP replay](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47564082507/job/145811765690)

The authored AUv3 gain fixture renders two saved step points at frames 188 and 375, matching all 512 samples of the negotiated block. A Node.js client builds the proposal with the TypeScript SDK. The offline host allows the block to render once, rechecks the grant after confirmation and refuses invalid step lists. The Apple Multichannel Mixer exhibits smoothing for a scheduled gain event. [AUv3 negotiated offline steps](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47565610749/job/145816567105) · [Apple mixer measurement](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47559121591/job/145796031956)

The next AUv3 offline block uses the native parameter tree's 50% readback as the proposal baseline and refuses the stale 75% input. Two TypeScript proposals match all 1024 samples, including four step positions across the blocks. A separate tempo-change fixture verifies adjacent steps at samples 511 and 512 and refuses source ticks that collapse to the same sample after rounding. [Consecutive AUv3 blocks](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47566064106/job/145817965317) · [Boundary replay](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47566815528/job/145820330487)

The authored AUv3 fixture also processes a native gain ramp from frame 508 to 516 across two offline blocks. All 1024 PCM samples and final parameter-tree readback matched after refreshing the fixture cache on the offline owner thread. The common typed automation proposal still carries discrete points. [Native AUv3 ramp](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47567459244/job/145822365727)

The AUv3 fixture reads a saved linear Production lane and converts it to offline native ramps. Tempo changes at the block boundary and inside the same block are both verified across 1024 samples and both device outputs. The probe validates both entries before scheduling and refuses overlapping ramps or out-of-block starts. Fractional endpoints remain outside the verified scope. [Boundary tempo split](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47568344087/job/145825181873) · [Intra-block tempo split](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47568799687/job/145826598408)

TypeScript and Python check the separately negotiated draft ramp operation for an issued block. Shared cases cover explicit numeric permission, duration and overlap checks, and compatibility with step proposals. The reference host checks the request again after confirmation and uses the offer once. Windows replayed the three saved gain plans with a simulated processor. The macOS AUv3 fixture accepted the common proposals and matched all 1024 samples per plan. Separate native replays refused dispatch after confirmation-time revocation and refused both steps and ramps before an active ramp's endpoint in the next block. Timed render offers are still internal to the offline reference host. [Draft ramp operation](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#linear-ramps-in-an-issued-block) · [Native common proposal replay](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47569769465/job/145829663450) · [Revocation replay](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47569976619/job/145830331465) · [Cross-block reservation](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47570284976/job/145831312430)

The optional local pipe and MCP route offers a scoped clocked block, then previews and renders it after host confirmation. The macOS AUv3 replay verified discovery and expiration over stdio. A subsequent native replay matched 512 PCM samples over MCP and refused the wrong instance and replay. Windows native VST3 and CLAP step replays through the local pipe protocol matched the frame 1 and 3 changes and final 25% gain, with unauthorized connection and replay refusal. This evidence covers the reference plug-ins and offline processing. [Timed discovery and rendering](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#reference-timed-offer-discovery) · [Native AUv3 discovery](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47571099333/job/145833858263) · [Native AUv3 rendering](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47571709281/job/145835811385) · [VST3 and CLAP replay](../../../../examples/sdk/tools-editing/check_native_automation.py)

Separate MCP stdio subprocesses verify the native Windows VST3 and CLAP step fixtures. Both audition four frames at 48 kHz, return the held gain and refuse reuse. VST3 checks one channel and CLAP checks both channels. [MCP step replay](../../../../examples/sdk/tools-editing/check_timed_step_mcp.py)

The reference offer and render result carry the PCM sample rate, frame count, channel count and layout. Windows native MCP tests checked mono and stereo planar results. macOS verified the AUv3 mono result. Local tests also checked interleaved stereo and rejection of malformed PCM. The timed pipe descriptor and MCP registry publish identical output schemas, and Windows VST3 and CLAP clients validated the actual native replies against them. [PCM contract](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#reference-timed-offer-discovery) · [Native AUv3 metadata and PCM](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47572640777/job/145838740860)

The reference also returns oversized timed PCM as a bounded connection-local snapshot. Windows and macOS MCP reassembled all 768000 bytes of a synthetic stereo result and verified SHA-256. Both cancelled the completed render reply and recovered the original audio descriptor by instance and block ID without a second render. Local cases cover peer refusal, rights revocation, expiry and repeated range reads. Native AUv3 on macOS rendered 49152 mono frames across 96 blocks, then recovered all 393216 bytes after cancelling the reply. The second instance stayed at its original gain. [Chunked PCM contract](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#pcm-that-exceeds-the-inline-limit) · [Native long-audio replay](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47574272185/job/145843937062)

The external MCP reference also exercises an installed Portable DSP C ABI without a plug-in host. Windows and Linux recovered all 768000 bytes of interleaved stereo after two fixed-gain step changes in a 48000-frame audition, checked the digest and refused replay. [Portable DSP audition replay](../../../../examples/sdk/tools-editing/check_timed_audio_mcp.py) · [Linux verification](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47574815923/job/145845614831)

The host-side ramp replay uses the standalone C++ GainTimeline example. Windows and Linux checked adjacent ramps at processing block sizes of 511 and 512 and verified all stereo PCM bytes after MCP reply cancellation. The standalone test also compares 1, 257, 1024 and 48000 frames. The adapter maps the held start frame in OSTF to the first interpolated frame in Portable DSP. [Standalone ramp example](../../../../sdk/portable-dsp/examples/standalone/render_gain_timeline.cpp) · [Linux block-size verification](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47575605533/job/145848084822)

The optional Portable DSP ABI 1 exposes stateful interleaved gain ramps. Windows and Linux installed C consumers verified an across-block ramp, rejection without mutating audio or state, empty input and reset. The Windows Python binding detects the four optional symbols, and the new C ABI rendered a 511-frame-partition MCP audition that recovered all 768000 stereo PCM bytes after cancellation. Dynamic fixed-gain tests still pass against both the previous and new shared libraries. [C gain ramp](../sdk/portable-dsp/README.md#carry-a-gain-ramp-across-c-audio-blocks) · [Python gain ramp](../sdk/portable-dsp/README.md#carry-a-gain-ramp-across-python-audio-blocks)

Windows also replayed the same historical stateful C executable with the original and replacement ABI 1 libraries. Its assertions covered stateful gain, delay, planar filters, compressor sidechain, limiter lookahead and sine voice processing. [ABI replacement procedure](../sdk/portable-dsp/README.md#call-fixed-gain-through-the-c-abi-preview)

The optional planar C entry point accepts one input and output buffer per channel. Windows and Linux verified mixed in-place and separate writes and a ramp that continued from interleaved input. Invalid overlap and wrong channel counts preserved both samples and ramp history. The Windows Python wrapper borrowed writable Float32 planes, handled an unavailable planar symbol and rendered 768000 planar PCM bytes through the reference MCP route after cancellation. [C consumer](../../../../sdk/portable-dsp/examples/c-api/main.c) · [Python consumer](../../../../sdk/portable-dsp/examples/c-api/test_portable_dsp_gain_smoother.py)

The timed MCP reference also accepts a host-supplied stereo signal in the C ABI renderer. The `--dsp-vary-input` fixture gives each channel a different repeating signal, including silence and signed amplitudes. Windows and Linux checked the full 768000-byte recovered result against sample-wise expected gain for both layouts. [Timed MCP reference](../../../../examples/sdk/tools-editing/check_timed_audio_mcp.py)

The four reader editions also describe the Windows VST3 and CLAP catalog replay before Apply, after Apply and after Undo, including caller-scoped receipts and the native Project Sync views. [Typed catalog replay](../examples/sdk/tools-editing/README.md#read-a-typed-parameter-catalog)

The Python reference host receives identical typed proposal bytes from both SDKs and routes one confirmed numeric proposal to either Windows VST3 or CLAP gain. The adapters provide the same current snapshot and compare-and-set interface. An undisclosed ID, a wrong unit, a revoked grant, and a stale replay are rejected. The reference checks live audio and Undo. [Native replay](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

The Windows VST3 and CLAP reference adapters also publish an explicit, provenance-tagged gain meaning and a percent unit. The scoped client discovers that entry in the authorized catalog, then proposes an edit for the returned ID. Both SDKs agree on the catalog before Apply, after read-back, and after Undo. This is a fixture mapping. [Semantic discovery example](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

The same replay finds two writable semantic matches in one project. The reference client produces no proposal until an instance is selected and preserves both native states and the revision. A read-only client and a client without access to the chosen device produce no proposal. [Multi-device example](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

The reference replay simulates catalog revision changes after preview and at adapter dispatch, while addressing both live plug-ins. An older revision is rejected, as is an identifier removed from the authorized catalog. After reading the refreshed catalog, the client can apply and undo the edit. [Catalog refresh replay](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

After a confirmed edit, a simulated remap also blocks the old Undo without a native write or project revision change. A fresh edit has its own Undo and restores the exact native state before that edit in both formats. [Undo after a remap](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

The Windows CLAP reference observes actual value-only rescan callbacks on state recall. Its authorized catalog reread preserves the catalog revision and rejects a proposal based on the earlier value. A fresh Apply and Undo restores the recalled state bytes. [CLAP rescan replay](../examples/sdk/tools-editing/README.md#clap-value-rescan)

The dedicated Windows CLAP metadata fixture emits combined info and value notifications when the label changes. Re-reading the descriptor advances the authorized catalog revision while retaining the project revision and value. The old proposal is refused, and the next value-only notification leaves the catalog revision intact. [CLAP metadata replay](../examples/sdk/tools-editing/README.md#clap-metadata-rescan)

A dedicated Windows VST3 fixture uses the native title-change callback to drive the same shared catalog path. The reference validates the new title, refuses an old proposal and confirms exact native state recovery after a fresh edit and Undo. [VST3 metadata replay](../examples/sdk/tools-editing/README.md#vst3-metadata-rescan)

The two native metadata fixtures also share one reference project. Each title callback invalidates only its own catalog, leaving an already-previewed peer proposal applicable. A committed edit advances the shared project revision. [Multi-device metadata replay](../examples/sdk/tools-editing/README.md#multi-metadata-rescan)

The project reference exposes a subscription-scoped catalog poll. Real VST3 and CLAP title changes reached only clients with readable catalogs and did not publish a Project Sync revision. Replacing an attachment closes the old poll, and reconnecting starts with a new authorized baseline. [Catalog poll replay](../examples/sdk/tools-editing/README.md#multi-metadata-rescan)

If a device read becomes unavailable midway through a catalog poll, the reference retains the previous successful baseline and returns the pending change after recovery. Revocation wins even when the in-flight read fails. [Catalog poll recovery](../examples/sdk/tools-editing/README.md#multi-metadata-rescan)

The reader walkthrough distinguishes CLAP value-only recall, which keeps both revisions, from a metadata or title callback, which advances only the notifying device's catalog revision. [Native notification checks](../examples/sdk/tools-editing/README.md#clap-value-rescan)

The CLAP fixture rejects a confirmed 25.5% typed proposal when exact native readback is unavailable. The preview accepts the exposed in-range value. The native refusal preserves the committed 25% gain, revision, state bytes and pending Undo. [Native precision case](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

The typed reference host retains confirmed Apply receipts for one session. On Windows both plug-in formats return the original receipt for an authorized, byte-identical retry, including after Undo. Reusing an ID with different proposal bytes conflicts. Revoked access prevents recovery. The Windows replay holds the first native write open while two additional requests arrive. Both adapters commit one Apply and retain one Undo. [Receipt example](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

The reference host isolates receipts by local caller scope. Windows VST3 and CLAP both verify independent use of the same request ID, denial for a read-only or revoked caller, and exact Undo after both scoped edits. Scope handles are process-local. [Caller scope example](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

The Python parameter attachment links caller access to a Project Sync subscription. Windows VST3 and CLAP tests verify that detach, subscription replacement and project closure revoke access through the old parameter route. When the first client detaches, the second client's subscription and receipt remain available. [Attachment example](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

The VST3, CLAP and AUv3 reference clients share an immediate numeric replay for discovery, wrong-target rejection, preview, Apply, receipt recovery and Undo. Windows verified native readback, unchanged peer state and exactly two native writes per target, including from a separate JSON pipe process. On macOS both the in-process and the separate JSON pipe AUv3 replays matched the target and peer PCM before Apply, after Apply and after Undo. [Shared client replay](../../../../examples/sdk/tools-editing/immediate_parameter_replay.py) · [macOS AUv3 verification](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47579210436/job/145859536667)

The local JSON pipe client validates the returned catalogs and the shared replay compares both instances' project revisions and readable values throughout Apply, recovery and Undo. Windows VST3/CLAP and JavaScript reference replays passed. The JavaScript replay accepted an additional unreadable descriptor and rejected injected replies that exposed its value or reported a stale peer revision. The macOS job passed the native AUv3 and MCP replays with the catalog and revision checks. [External host checker](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [macOS results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47623283800/job/145998982667)

Before discovery, the immediate-edit pipe checker uses the SDK to negotiate revision 1 and the typed edit operation in the host's advertised proposal capabilities. Local reference tests reject unsupported revisions, an absent operation, a different target and an unavailable prerequisite before any catalog read. The JavaScript and native Windows fixtures passed the same discovery check. The hosted macOS job passed the updated external fixture and native AUv3 cases. [Operation negotiation and replay](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [macOS results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47623560697/job/145999834785)

The optional cross-format immediate edit draft defines the host-side contract and requires native evidence for a plug-in-format claim. The reference evidence covers VST3, CLAP and AUv3 in the stated fixture scope. The external pipe checker can also exercise a connection with two readable gains and only one writable gain. On Windows the CLAP peer refused Preview and Apply without a receipt or revision change, made no native writes or approval requests, and retained exact state while the VST3 edit and Undo completed. Hosted macOS CI also passed the native AUv3 replay of two instances with one read-only peer and matched both PCM streams before and after Undo. The external checker validates the host's capability declaration with the SDK parser before negotiation, and rejects incomplete or oversized replies, duplicate JSON keys and non-JSON numeric constants. [Native AUv3 evidence](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47629092352/job/146017228033) Independent DAW execution remains open. [Cross-format immediate edit profile](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#cross-format-immediate-edit-profile) · [Mixed-grant replay](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

One reference session can route an immediate edit to either of two different native plug-in formats. The Windows VST3 and CLAP replay and the macOS AUv3 and CLAP replay compared each device's PCM against its own reference samples and verified exact peer state across Preview, Apply, retry and Undo. The Windows pair also passed across a local JSON pipe with native PCM sampled at approval and after the separate client exited. The macOS JSON pipe run is wired into CI. [Mixed-format native replay](../../../../examples/sdk/tools-editing/check_mixed_native_parameter.py) · [macOS in-process results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47651053669/job/146086954271)

The Windows MCP stdio replay also exercised one connection with writable VST3 and visible read-only CLAP. The read-only Preview and Apply returned denial without a receipt. Its catalog values and native state remained intact across the VST3 Apply and Undo. [MCP fixture](../../../../examples/sdk/tools-editing/check_parameter_mcp.py)

The macOS AUv3 and CLAP pair passed the immediate JSON pipe replay and the separate saved OSTFP checkpoint fixture. The saved test verified each device's PCM and stable saved device bindings after process restart and Undo. The job revalidated the recorded checkpoint and fixture identities before publishing the evidence. [macOS saved replay](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47651632199/job/146088777144) · [Saved reference adapter](../../../../examples/sdk/tools-editing/au_clap_checkpoint_adapter.py)

The native Windows MCP replay also narrows write grants while the host is confirming Apply on VST3 and Undo on CLAP. Both operations are denied and retries do not prompt again. The CLAP edit already committed before the denied Undo retains its exact native state, and both catalogs remain readable. [MCP fixture](../../../../examples/sdk/tools-editing/check_parameter_mcp.py)

The saved reference host rechecks the effective read and write grant after native staging and before the checkpoint commit. On Windows with real VST3 and CLAP, MCP replay under SQLite rollback journal and WAL verified denial, native rollback and an exact unchanged OSTFP after revocation during staging. Undo still completed after write access was restored. [Saved MCP replay](../../../../examples/sdk/tools-editing/check_parameter_mcp_saved.py)

The Windows native saved replay also revokes write access after a durable Undo plan exists and before the matching save receipt. An independent SQLite reader verifies the plan cannot perform Undo. The same request can commit under a restored grant when the project revision is unchanged, and its receipt matches the prepared operation. [Saved MCP replay](../../../../examples/sdk/tools-editing/check_parameter_mcp_saved.py) · [Windows DELETE and WAL evidence](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47631180097/job/146023848553)

Windows VST3 and CLAP replays over JSON pipes and MCP recover and retry a completed Undo with its original project revision and request ID. The response and project revision match the first Undo, and the host records no second approval or write. The same Undo retry passed in the macOS AUv3 JSON pipe replay. [MCP client replay](../../../../examples/sdk/tools-editing/check_parameter_mcp.py) · [macOS AUv3 verification](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47579490334/job/145860427208)

The external pipe checker accepts a caller-supplied host executable and arguments. Windows verified automatic gain discovery by semantic ID and explicit public ID selection against its launched native VST3/CLAP fixture. A separate JavaScript host uses the TypeScript SDK and an in-memory gain renderer. It matched both Float32 PCM streams after each write and recorded two writes per device while the Python client checked receipts and Undo. An independent DAW's native audio and persistence remain separate verification. [External host instructions](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

The JavaScript host checkpoint witness saves a private JSON snapshot before publishing each edit. Windows and macOS verified fresh-process gain and PCM after Apply and after Undo, a rejected save before any mutation, stale proposal rejection and session-scoped receipt expiry. The checker also accepts an external adapter command and discovers its project and parameter identity. Windows verified this entry point with a different project ID, two different gain IDs and a different starting revision. [Checkpoint replay](../../../../examples/sdk/tools-editing/check_parameter_checkpoint.py) · [macOS verification](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47580689410/job/145864194431)

The AUv3 checkpoint adapter binds the external checker to SQLite-backed OSTFP, reopens into a fresh Project Sync session, and reports PCM after each successful save and on reopen. macOS verified two native AUv3 instances, stale-session rejection and byte-exact OSTFP Undo. Windows verified the storage and protocol checks with a substitute DSP, including direct PCM comparison immediately after a failed save. [AUv3 adapter](../../../../examples/sdk/tools-editing/au_parameter_checkpoint_adapter.py) · [macOS native AUv3 verification](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47581791624/job/145867670213)

Windows also verified SQLite-backed OSTFP with live VST3 and CLAP. The native probes expose four rendered Float32 frames for mono VST3 and both CLAP channels. The external checker matched PCM on reopen, after Apply and Undo, and the adapter checked unchanged PCM immediately after a rejected save and byte-exact OSTFP after Undo. [VST3 and CLAP checkpoint adapter](../../../../examples/sdk/tools-editing/vst3_clap_checkpoint_adapter.py)

The checkpoint checker can write a JSON evidence file after all checks pass. Windows verified recorded protocol replies, PCM, file identities and native-adapter OSTFP identities for VST3/CLAP, plus checkpoint-file identity for the JavaScript fixture. A failed run produced no report and an existing report was preserved. [Checkpoint evidence checker](../../../../examples/sdk/tools-editing/check_parameter_checkpoint.py)

Offline evidence replay runs the same fixture expectations without launching a host. Windows verified the VST3/CLAP and JavaScript reports and rejected changed requests, replies, PCM, checkpoint identities, stage order and mismatched supplied input files. macOS verified native AUv3 evidence generation. [macOS evidence generation](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47582947717/job/145871365846)

Strict checkpoint evidence requires a nonempty saved file after each durable stage and no checkpoint at the failed save destination. For direct OSTFP output it compares the saved file identity with the last reported archive identity. Windows verified live SQLite-backed VST3/CLAP evidence and offline direct-file verification with a modeled report. [Checkpoint replay](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

The Windows native VST3/CLAP adapter also completed the live direct-file replay. It restores plug-in state from the raw OSTFP after checking it against an adjacent SQLite journal, and rejected a changed archive or missing journal. This single-writer fixture leaves independent DAW capture pending. [Direct-file replay](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

The direct-file fixture can explicitly resume interrupted publication when the file is the exact recorded predecessor and the journal has a receipt for the current saved revision. Windows VST3/CLAP verified recovery after interruption following an Apply commit, with target readback and unchanged peer PCM. The focused tests also verify an interruption before commit and refusal to replace unrelated bytes. [Recovery option](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

The Windows native Undo replay also interrupts file replacement after the journal commits Undo. On explicit recovery, both PCM streams and the exact pre-edit OSTFP return. The new session rejects old proposals and exposes a fresh receipt scope and Undo history. [Undo interruption replay](../../../../examples/sdk/tools-editing/test_direct_checkpoint_publication.py)

The AUv3 reference adapter exposes the same direct-file and recovery operations. macOS CI passed the AUv3 direct-file and Undo interruption replay, and Linux CI rechecked both platforms' direct-file reports alongside their SQLite reports. [Checkpoint results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47605368621)

The single-writer fixture also recovers interrupted first publication when the committed receipt matches the unconsumed staging file. Windows and macOS CI recovered the original plug-in PCM. Recovery refused an unmatched stage, an uncommitted stage, and deletion after a successful first publication. [Initial publication CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47605665560)

External checkpoint replay can select a readable and writable percentage gain by its public parameter ID for each host instance. Windows verified live and offline replay against the untagged JavaScript fixture and explicit IDs on the native VST3/CLAP fixture. The verifier rejected swapped values and IDs outside the configured instances. [External checkpoint replay](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

The saved typed parameter reference applies one live numeric device value, saves its native state to an OSTFP checkpoint, and only then publishes the Project Sync view. Windows VST3 and CLAP both verify the observer's saved gains, exact ZIP Undo, and no new notices for preview, rejection or receipt retries. [Saved edit example](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

The four Tools editing guides document the reference edit and the nine-stage procedure for an external DAW. The reader generator preserves the trace field names and example commands in all four editions. The checker tests cover trace scope and saved project evidence with a test adapter. Independent DAW results require an actual host run. [External DAW procedure](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

The Windows SQLite reference run can retain and check the native VST3 descriptor, request and proposal against the committed edit. The same procedure can check a stateful VST3 and a single selected note. [External DAW procedure](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

Project Sync evidence can also be imported from an existing DAW export directory. The checker validates the trace, saved OSTFPs and captured wire data using the same fixture. The import report records its capture mode. [External DAW procedure](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

The Editing Profile checker can retain requests, proposals, saved projects, reopened Scores and final exports. Offline verification compares the recorded bytes to the fingerprints and rechecks the edit and final state from those files. [External adapter evidence](../examples/sdk/tools-editing/README.md#run-a-third-party-host-adapter)

The Editing Profile checker also verifies the expected request and proposal for each fixture case in both live and offline modes. It checks note order and selection, absolute Source Ticks, harmony bounds and the intentionally invalid proposal cases.

The opt-in Editing Profile preview cases compare a valid candidate with the expected edit and check that the persisted project and reported Tool Undo depth stay unchanged through cancellation. They cover both Core and OSTFP.

The opt-in Editing Profile preview-to-Apply cases record the candidate and working project before Apply, then check the saved and reopened Score and Undo. They compare the preview-stage Undo depth with the opening depth, independently of the later Apply and Undo counts.

SDK distribution CI includes Linux, Windows and macOS standard-I/O Editing Profile runs with both preview checks enabled. A separate Linux job rechecks all three reports and exports offline.

In the optional advertised-offer reference test, both hosts reject a runtime description that adds an unadvertised operation before requesting a proposal. A separate control verifies that legitimate narrowing still permits Apply and Undo.

The optional Editing Profile preflight subset check evaluates a proposed narrowing rule. It detects added revisions, added operation-target pairs, relaxed host requirements and duplicate pairs without starting the Tool.

The Editing Profile standard-I/O harness records a prelaunch offer that supports revision 1 and a live description that withdraws it. Both reference hosts withhold the request and preserve Core and OSTFP projects and Undo.

The optional Editing Profile preflight example reads saved host and Tool capability JSON without launching either process. It evaluates the selected operation at revision 1 and can compare the result with a captured runtime description.

Editing Profile standard-I/O evidence can retain each actual describe reply. Offline replay checks the preserved bytes and recomputes whether the requested operation was eligible.

Standard-I/O Editing Profile checks reject a structurally invalid Tool descriptor before editing standalone Core or OSTFP. Both reference hosts return the same structured diagnostic and preserve project bytes and Undo.

The Editing Profile comparer verifies two retained standard-I/O captures and compares their JSON requests, proposals, saved musical content and Undo observations across both reference hosts.

The Editing Profile checker can run a caller-provided local Tool script against both reference hosts. Evidence identifies the script and interpreter independently of the reference hosts and supports offline replay.

The Editing Profile checker can run a Python Tool as well as the JavaScript Tool. The same JavaScript and Python reference hosts verify negotiation, preview, Apply, save and Undo for both Tool implementations.

The standard-I/O Editing Profile check tests a Tool with no shared revision and a Tool with a mismatched operation target. Both reference hosts must retain project bytes and Undo and send no proposal request on Core and OSTFP.

Editing Profile standard-I/O evidence can identify the launched adapter script as well as the interpreter executable. Distribution replay checks the Python reference adapter script against the captured digest.

The standard-I/O Editing Profile runner also accepts an external host adapter and gives it the fixture Tool entry point. SDK distribution CI uses this entry point to launch the Python reference adapter and retains its saved project and Undo observations for offline replay.

An optional standard-I/O case publishes a competing project after the Tool edit is saved and reopened. The checker verifies that stale Undo preserves the newer project and the reported Undo depth. Both Core and OSTFP are covered in the portable CI matrix.

The standard-I/O Python reference adapter can store its project in SQLite. The test observes the stored revision during preview and uses revision-checked replacement for Apply and Undo. It exports the final checkpoint to the two-host comparison.

The portable SQLite reference accepts an optional evidence check for the closed database. Live and offline replay verify its final revision, exact project bytes and the unchanged second namespace. Each CI runner verifies its retained files before upload.

The editing evidence checker also accepts the Node.js reference host as an adapter. Windows verified the 30 native VST3 cases, their three Undo depths and the expected exports. The resulting report identifies the reference build. [Reference adapter command](../examples/sdk/tools-editing/README.md#check-the-adapter-command-with-the-reference-host)

A separate SQLite writer wins a checkpoint race in both Windows formats. The losing typed edit restores its live state and produces no notice or active Undo. The reference host reloads the winning successor, publishes its saved values once, and accepts a fresh edit and exact ZIP Undo. When several revisions were missed, it requires reopening. [Conflicting save and reload example](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

The saved typed Apply recovers a deliberately dropped SQLite response using the exact checkpoint receipt. Windows VST3 and CLAP each verify one write and one published revision for the committed attempt. An interruption before commit restores the native state without creating an Undo or notice. [Save recovery example](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

The saved typed Undo uses the same exact receipt recovery. Windows VST3 and CLAP each verify one published restoration after loss of the Undo save response, with the original Apply and the persisted Undo receipts both still available. A separate process recovers the Undo revision without writing another checkpoint. [Undo recovery example](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

Both Windows formats also verify a recovered historical Apply superseded by a separate SQLite process. The newer ZIP remains in storage, the old notice is suppressed, and the reference requires reopening before previewing or applying another edit. [Superseded save example](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

Fresh VST3 and CLAP processes reopen SQLite revision 8, start new Project Sync instances at view revision 1, and continue saving at SQLite revisions 9 and 10. The reopened host rejects old-instance proposals and Undo restores the reopened archive byte for byte. [Reopen example](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

The saved typed verifier replays the VST3 and CLAP checkpoint archives in JavaScript. For each device, 17 live Python stages match the JavaScript archive identities, parameter values, view revisions and notice results, including a fresh attachment after reopening. [Cross-language replay](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

The Windows native VST3 Project Sync probe replays both languages' view bytes for each 17-stage typed history. Two live Tool fixtures replace their subscriptions on reopen and reject retired notices and replies below the requested revision. Duplicate and rejected requests cause no extra snapshot reads. [Native saved typed replay](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

The saved score and audio-bearing project examples use the native VST3 Project Sync probe and compare recorded views from the JavaScript and Python reference hosts. Windows verified independent reopen with fresh subscriptions, archive and WAV preservation, and rejection of retired grants. [Native Project Sync build and replays](../examples/sdk/tools-editing/README.md#verify-the-native-project-sync-binding)

The saved audio-bearing replay documents delayed replies after Undo, a failed scope projection followed by a successful retry, and the velocity edit branch reopened across both SDKs. The reference verifies exact restored checkpoints and one capture per new subscription when a project is reopened. [Recovery and reopen](../examples/sdk/tools-editing/README.md#handle-delayed-notifications-and-retry-undo)

The Windows CLAP switch fixture checks both SDKs' decisions for a live Boolean parameter. Confirmed edits mute stereo output. Undo restores the original bytes and samples, and a fresh instance reopens the saved mute. [Boolean replay](../examples/sdk/tools-editing/README.md#apply-and-undo-a-boolean-clap-switch)

The Windows VST3 switch fixture uses the same Boolean proposal and checks mono audio. Its class identity and binary state are specific to VST3. [Two-format Boolean replay](../examples/sdk/tools-editing/README.md#apply-and-undo-a-boolean-clap-switch)

The Windows CLAP and VST3 choice fixtures map the same three stable IDs to their native enumeration values. Both SDKs check decisions. The native probes verify stereo output on CLAP and mono output on VST3, Undo and saved-state recall. [Choice replay](../examples/sdk/tools-editing/README.md#apply-and-undo-a-clap-choice)

The four reader editions carry the same invocation, VST3 build flags, and stable proposal IDs for these Boolean and choice replays. The Windows reference verified zero gain after restoring the saved switch and 200% after restoring the saved choice. [Localized replay](../examples/sdk/tools-editing/README.md#apply-and-undo-a-boolean-clap-switch)

Both SDKs validate typed step automation for a host-issued render block. The 26 shared cases cover offsets, revision and block identity, and an automation grant independent of write access. This check runs before native dispatch. [Automation proposal](../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

The CLAP gain replay dispatches a confirmed two-point plan to a four-frame stereo block. It verifies the sample offsets and final gain. A revoked grant, reused block and stale native gain are checked in the reference. [Native automation replay](../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

The VST3 automation fixture reads the same checked plan into a native parameter queue and matches the CLAP left channel. The probe verifies carried gain and rejects a late invalid point before modifying its output. Native behavior in independent plug-ins and hosts remains open. [Two-format automation replay](../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

The saved-lane replay reopens one OSTFP in both SDKs, evaluates normalized step values for its native device IDs, and computes exact frame positions across a tempo change. The adapters produce the same gain plan in their native fixtures. A point at the end frame stays out of that block, and rounded-frame collisions are rejected. [Saved-lane replay](../examples/sdk/tools-editing/README.md#render-a-saved-device-automation-lane)

Both SDKs insert one normalized point at an unoccupied Source Tick while preserving existing points and unrelated member bytes. Windows verifies the inserted value at sample frame 2, the unchanged CLAP lane, and exact Undo before and after a competing save. [Insertion example](../examples/sdk/tools-editing/README.md#insert-a-saved-device-automation-point)

Both SDKs remove an existing numeric device step point while preserving neighboring tokens. Windows VST3 and CLAP hold the preceding gain after removal, and Undo restores the original ZIP and VST3 sound. The writer rejects deletion of a lane's final point. [Removal example](../examples/sdk/tools-editing/README.md#remove-a-saved-device-automation-point)

The Windows VST3 Tool fixture negotiates saved-point removal and returns the same scoped offer as both SDKs. A concurrent point modification wins over the previously reviewed removal. A fresh removal can commit, and Undo restores the winning ZIP exactly. [Removal proposal replay](../examples/sdk/tools-editing/README.md#request-removal-of-a-saved-device-point)

Both SDKs and two Windows VST3 Tool fixtures reproduced the scoped point views over 12 durable removal checkpoints. Preview and rejected proposals caused no additional snapshot reads. [Removal synchronization replay](../examples/sdk/tools-editing/README.md#sync-removal-of-a-saved-device-point)

The Windows saved-automation verifier uses the automation-capable VST3 gain fixture, the CLAP gain module and optional native VST3 proposal and Project Sync probes. The four reader editions retain the exact command and distinguish live audio, saved ZIP and subscriber views. [Saved automation reader guide](../examples/sdk/tools-editing/README.md#edit-and-undo-a-saved-device-automation-point)

The saved insertion reference negotiates a distinct host capability and requires an empty tick in the pinned ZIP. TypeScript and Python produce identical proposal bytes. A same-tick SQLite competitor wins without enabling Undo for the losing insertion, and a fresh request for the occupied tick is rejected. [Insertion proposal replay](../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)

The Windows VST3 Tool fixture advertises insertion and returns the same scoped proposal bytes as both SDKs. The reference host uses that native offer for SQLite commit, conflict and Undo. The Tool declines an unrelated lane or a replacement-shaped context. [Native insertion offer](../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)

Both SDKs replay 13 committed and unchanged stages for saved insertion. Two Windows VST3 Tools read the same scoped views, including an explicit empty position after Undo and the winning value after a same-tick save. Rejected proposals and duplicate notifications cause no additional reads. [Insertion synchronization](../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)

The same replay compares five block origins in both SDKs, covering carried gain, left-boundary changes and an empty window. The first window is rendered in the native fixtures. [Block comparison](../examples/sdk/tools-editing/README.md#render-a-saved-device-automation-lane)

The adjacent-window replay renders three blocks in the same native instance for each format and checks the actual carried processor value. It includes a boundary event, an event-free block and rejection of a stale gain on the second block. [Adjacent windows](../examples/sdk/tools-editing/README.md#render-a-saved-device-automation-lane)

The Windows saved-lane replay also starts at sample 2 in a fresh instance after restoring a prepared 50% state. Both formats check audio and reject unprepared, stale and foreign state before rendering. This covers the stateless test gain. [Seek replay](../examples/sdk/tools-editing/README.md#render-a-saved-device-automation-lane)

The four reader editions document the distinct proposal and native sample timelines, the tempo change at Source Tick 2, and the saved-lane seek. [Automation walkthrough](../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

TypeScript and Python can stage a change to an existing numeric device step point. The reference verifies exact other member bytes, revised native audio, committed readback and original-byte Undo from a separate process. [Saved point API and example](../sdk/API_REFERENCE.md#replace-a-saved-device-automation-point)

The saved point reference negotiates a separate persisted operation, compares encoder bytes, checks live grants and revisions, and tests a competing checkpoint save. The Python host owns the conditional commit and Undo. [Persisted edit negotiation](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#negotiating-a-persisted-edit)

Both SDK Project Sync references replay the authorized saved-point views of committed SQLite checkpoints. The editor can retain a CLAP selection, refresh a VST3 point in the background and revoke that view. Commit and Undo notify, and a losing edit issues no extra notice. [Saved-point synchronization](../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

The Windows reference command runs native VST3 proposal and Project Sync probes together. The four reader editions show the saved revisions and gains separately from the observed Project Sync notices. [Combined verification command](../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

The Windows VST3 ABI probe replays each SDK's seven-stage saved-point trace in two Tool instances. It verifies exact view bytes, scope revocation, delayed replies and the number of snapshot reads. [Native saved-point synchronization](../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

The Windows profile fixture produces a saved edit proposal over the shared VST3 Tool ABI. Its response matches both SDK encoders and is used in the host's save, audio and Undo tests. [VST3 proposal replay](../examples/sdk/tools-editing/README.md#request-a-saved-point-edit-from-vst3)

The saved-point replay refreshes native proposals after a competing CLAP save and byte-exact Undo. Both SDKs compare the seven committed and rejected states, with native audio confirming that the other lane survives. [Revision and audio comparison](../examples/sdk/tools-editing/README.md#request-a-saved-point-edit-from-vst3)

The Windows VST3 probe replays the separate seven-stage refresh trace from each SDK. Conflict and stale retry cause no extra snapshot reads. Committed revisions 2 through 5 update the two Tool instances. [Native conflict and refresh replay](../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

SDK 0.5.0 extends Core 6.0.0 finite playback order queries to fixed playback and explicit silence per track. The documentation covers diagnostics for unresolved open Parts, unspecified tracks, and queries with Clip Choices, along with supported languages and versions. [API contract](../sdk/API_REFERENCE.md#read-a-finite-visit-note-window) · [Score and diagrams](../../../guides/en/score.md#visit-parts)

SDK 0.4.0 for TypeScript/JavaScript and Python maps notes overlapping playback positions to their source notes in fixed finite Core 6.0.0 plans. It covers per-Visit Comp, explicit silence, adjoining Sections and cuts. Part-specific realization, Clip Choices, live playback, external engines and equivalent C++ and Rust APIs remain open. [Scope and diagnostics](../sdk/API_REFERENCE.md#read-a-finite-visit-note-window)

Use the task index for each language to find public APIs. The diagrams explain selected ranges, sounding notes, velocity, chords, tempo, and PCM changes. [SDK 0.3.0 API reference by task](../../../../sdk/reference/README.md)

SDK 0.3.0 for TypeScript and Python extracts saved notes from a standalone Core 6.0.0 score by Source Tick. Twenty-four cases use the common score. The C++ and Rust previews each have their own coverage. [APIs by language](../../../../sdk/reference/README.md) · [Contract](../sdk/API_REFERENCE.md#read-a-core-note-window)

Both SDK 0.2.0 languages return notes overlapping a selected range in standalone Lite 1.0.0. They expand the song within a bound and return start and end Source Ticks, clip and note IDs, MIDI pitch, and optional velocity. Core multitrack reading, Comp selection, and playback order are outside this scope. [Diagrams](../../../guides/en/score.md#note-window) · [API](../sdk/API_REFERENCE.md#read-a-lite-note-window)

Reading 6.0 Distributed Session 0.8, Generation 1.2.0 and Reproducibility 1.1.0 checks roles, versions and Score linkage, active generation IDs and asset declarations, Snapshot authority and explicit asset bindings. Both validators use `--auto` and `--candidate` to open the new role combinations and check the musical state and reproducibility reference graph of a generation ZIP without history. These reading checks leave a full event-applying session engine, model execution and measurement of all claims outside their scope. [Standalone authoring example](../../../../examples/sdk/full_companions.py)

If a Generation Context declaration or snapshot check fails, the validator returns the member name and JSON Pointer when it can identify them. [Generation snapshot diagnostic examples](../examples/sdk/validator-diagnostics.ja.md#generation-context-validation)

Standalone Core 5.4.0 and 6.0.0 resource identification is available in the C++ and Rust development previews. A host can compare a user-selected recording with a saved digest or retain its measured identity when the digest is absent. [C++](../sdk/cpp/README.md) · [Rust](../sdk/rust/README.md)

The development builds of the JavaScript and Python SDKs render static tanh saturation in Portable DSP 1.0.0 and 1.1.0. Eleven reference cases cover both editions, including the transfer curve, separate stereo channels, dry/wet mixing and partial frames. Automation and oversampling remain outside this operation. [PCM](../../../guides/en/audio.md#soft-saturation) · [JSON](../../../../sdk/fixtures/serial-tanh.json)

The TypeScript/JavaScript and Python development SDKs render static normalized biquads in serial Portable DSP 1.0.0 and 1.1.0 graphs. The shared impulse, stereo, subnormal and numerical-failure checks compare exact float64 output in both editions. [Impulse response](../../../guides/en/audio.md#biquad) · [API](../sdk/API_REFERENCE.md#render-a-serial-portable-dsp-graph)

The Rendering import in each SDK exposes the existing serial PCM renderer. The FIR example uses both grouped imports and reproduces the same impulse response from the isolated npm and wheel installations. [Rendering entry points](../sdk/API_ARCHITECTURE.ja.md#rendering-entry-points)

The same serial renderers support FIR convolution with a shared inline kernel in both profiles. Shared fixtures check exact float64 output, ordered taps, interleaved channel histories and exact budget boundaries. [FIR impulse response](../../../guides/en/audio.md#inline-fir) · [Test vectors](../../../../sdk/fixtures/serial-inline-fir.json)

The serial renderers also support finite binary64 FIR resources bound through OSTFP in both profiles. They check the declared kind, coefficient count and actual bytes before rendering. [Resource binding](../../../guides/en/audio.md#resource-fir) · [Test vectors](../../../../sdk/fixtures/serial-resource-fir.json)

Both profiles also support PCM16 WAV windows bound to audioSource assets in a pinned Production Session. The renderer checks the rate, channel mapping and available frames before convolution. [WAV window diagram](../../../guides/en/audio.md#wav-fir) · [Test vectors](../../../../sdk/fixtures/serial-wav-fir.json)

The WAV-backed FIR examples can read a 6.0 candidate OSTFP explicitly with `--candidate`. On Windows both installed SDKs produced the same tail-inclusive Float64 samples for the original 5.4 OSTFP, the candidate and its 5.4 projection. The same installed renderers reported `SDK.UNSUPPORTED_FORMAT` for the separate parameterized feedback graph. [Projection and replay](../../../guides/en/audio.md#wav-fir-projection)

Both profiles read packed PCM24 WAV windows, including full-width extensible PCM. Tests compare equivalent PCM16 and PCM24 responses, signed extrema, and unsupported valid widths. [PCM24 example](../../../guides/en/audio.md#wav24-fir) · [Test vectors](../../../../sdk/fixtures/serial-wav24-fir.json)

Both profiles read signed integer PCM32 WAV windows. The new example compares equivalent PCM16, PCM24 and PCM32 windows and shows the signed PCM32 endpoints. [PCM32 example](../../../guides/en/audio.md#wav32-fir) · [Test vectors](../../../../sdk/fixtures/serial-wav32-fir.json)

Both FIR renderers also read finite IEEE Float32 WAV windows with classic or extensible metadata. Checks cover amplitudes above one and non-finite values at the chosen offsets. [Float32 example](../../../guides/en/audio.md#float32-fir) · [Test vectors](../../../../sdk/fixtures/serial-wav-float-fir.json)

The FIR audio-asset path also reads unsigned PCM8 WAV. The sample verifies unsigned bias, a shared mono kernel on two channels and the distinction between an odd data chunk and its RIFF pad byte. [PCM8 example](../../../guides/en/audio.md#pcm8-fir) · [Test vectors](../../../../sdk/fixtures/serial-wav8-fir.json)

The serial renderer applies one sample-peak limiter gain per frame across all channels. The shared vectors exercise zero lookahead, release, mixed gain and delay, and complete-frame output after a numerical failure. [Portable DSP](../../../guides/en/audio.md#sample-peak-limiter)

Render linked sample-peak limiting with bounded positive lookahead.

Render a static linked compressor with its input as detector. [Portable DSP](../../../guides/en/audio.md#linked-compressor)

Design a first-order high-pass for streaming DC removal and process through the installed C++ Biquad. [Standalone Portable DSP](../sdk/portable-dsp/README.md#streaming-dc-block)

The standalone C++ heap test observes allocation and deallocation during Delay preparation, then checks prepared gain, Delay, biquad, FIR, compressor, lookahead limiter and sine voice pool calls on the processing thread. [Standalone build and tests](../sdk/portable-dsp/README.md#build-and-run)

The independent Portable DSP C++ library and shared C ABI preview can also design a bell EQ from center frequency, Q and signed dB gain. The standalone Python example applies the returned coefficients through the installed C library. Windows verified the center response, exact zero-dB bypass coefficients, invalid design handling and block-invariant Float32 output. [Peaking EQ example](../sdk/portable-dsp/README.md#boost-or-cut-one-frequency-band)

The standalone library also designs a notch from center frequency and Q in C++ and the shared C preview. Windows verified the Python consumer against synthetic 60 Hz and 120 Hz tones, with gains of −153.6281 dB and −0.0765 dB respectively after settling. Float32 output agreed across processing block sizes. [Notch example](../sdk/portable-dsp/README.md#remove-a-narrow-tone-with-a-notch-filter)

The standalone PCM16 WAV CLI and optional local MCP adapter also expose this notch. The Windows stereo 48 kHz replay found over 75 dB reduction in settled 60 Hz channel RMS and −0.076 dB on the 120 Hz channel. The CLI and MCP produced identical WAV bytes across block sizes. MCP omitted the tool when the installed DLL lacked the notch entry point. [WAV and MCP example](../sdk/portable-dsp/README.md#apply-the-notch-to-a-wav-or-over-local-mcp)

The OSTFP comparison can store standalone notch coefficients in the existing Serial Biquad. On Windows both SDKs rendered identical Float64 and agreed with the standalone C ABI after Float32 rounding. Both Validators returned zero diagnostics. [OSTFP comparison](../sdk/portable-dsp/README.md#peaking-eq-biquad-project)

The standalone C++ library and C ABI preview can also design a unity-peak band-pass from center and Q. Windows native tests verified zero response at DC and Nyquist, and the Python consumer verified the 1200 Hz passband, 6000 Hz attenuation and block-size invariance. The PCM16 WAV CLI and local MCP output matched byte for byte on Windows, with 0.000 dB at 1200 Hz and −28.099 dB at 6000 Hz. MCP omits the operation when the library lacks the new designer. [Band-pass example](../sdk/portable-dsp/README.md#isolate-a-frequency-band) · [WAV and MCP](../sdk/portable-dsp/README.md#apply-the-band-pass-to-a-wav-or-over-local-mcp)

The OSTFP comparison also stores a 1200 Hz, Q 5 design in Serial Biquad. On Windows both SDKs produced identical Float64 output and matched the standalone C ABI after Float32 rounding. Both Validators reported zero diagnostics. [Band-pass OSTFP example](../sdk/portable-dsp/README.md#band-pass-biquad-project)

The bell EQ, notch and band-pass WAV commands and local MCP operations also accept packed PCM24 and retain the input sample width, reporting `sampleBits: 24`. Windows mono replay verified matching CLI/MCP band-pass bytes, sub-PCM16 input levels, odd RIFF padding, zero-gain bypass, notch attenuation and refusal to publish truncated output. [WAV usage](../sdk/portable-dsp/README.md#apply-the-band-pass-to-a-wav-or-over-local-mcp)

The WAV high-pass and low-pass CLI and MCP operations also preserve packed PCM24. Windows stereo replay verified identical output across block sizes, including signed sub-PCM16 DC retained by the low-pass and removed by the high-pass. [Cutoff filter WAV usage](../sdk/portable-dsp/README.md#apply-a-low-pass-to-a-pcm16-or-pcm24-wav)

With Python 3.12 or later, the five standalone WAV filters accept extensible PCM with 24 valid bits in a 32-bit container and write packed PCM24. Windows band-pass replay matched the output from an equivalent packed source across CLI and MCP. Full-width PCM32, nonzero unused bits and truncated input were rejected without publishing an output. [24-in-32 WAV input](../sdk/portable-dsp/README.md#filter-24-bit-recordings-stored-in-a-32-bit-wav)

The filter and standalone WAV MCP adapters expose input and output encoding information in optional tool metadata. Windows protocol checks verified the packed formats, 24-in-32 input-only encoding and read-only inspection metadata. [WAV format discovery](../sdk/portable-dsp/README.md#discover-input-and-output-wav-formats)

Standalone PCM16 WAV and local MCP can apply that same design and report the requested center, Q and gain. Windows measured +6.000 dB at 1,200 Hz and +0.241 dB at 6,000 Hz and verified byte-identical CLI and MCP output across different block sizes. The adapter discovers the EQ only when the installed C library exports its designer and processing functions. [WAV EQ and MCP](../sdk/portable-dsp/README.md#apply-a-bell-eq-to-a-pcm16-wav)

Reuse the normalized native coefficient record in an existing OSTF `biquad` document node. Windows verified equal Float64 bytes across the two SDKs and equal Float32 bytes after rounding against the independent runtime on the same finite input. [Project Biquad comparison](../sdk/portable-dsp/README.md#high-pass-biquad-project)

The same project comparison stores a native bell EQ in an existing `biquad` node and reopens it with both SDKs. Windows verified zero Validator diagnostics, matching Float64 serial output and matching Float32 bytes against the independent native runtime. The fixture measured +6.000 dB at its 1,200 Hz center and +0.241 dB at 6,000 Hz. [Peaking EQ project](../sdk/portable-dsp/README.md#peaking-eq-biquad-project)

The four reader editions include the C ABI setup, Python processing, WAV command, local MCP request, and measured PCM16 windows for the same high-pass. [Reader guide](../sdk/portable-dsp/README.md#streaming-dc-block)

The approved first SDK slice implements offline four-bar Harmony on standalone Core 6.0.0 in TypeScript/JavaScript and Python. The same candidate check accepts a caller-supplied Provider and can produce a separate Score to review. A bounded existing OSTFP edit checks both input identities, updates compatible Production Session references and retains attachments. Live AI transport is a separate follow-up. [Offline Harmony API and examples](../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

Four-bar Harmony generation uses the selected 3/4, 4/4 or 6/8 meter span. It supports a different meter before or after the selection and preserves the tempo and meter declarations when materializing Core and OSTFP.

Both SDKs resolve the Source Tick bar grid from the active meter change for Harmony, Melody, Bass, Rhythm and Phrase. A saved `timeline.barOrigin` affects displayed numbering and is preserved on materialization. The three-part example at 480 PPQ uses a 6/8 bar from Tick 1920 to 3360 after a 4/4 intro.

The `offline-harmony-3-4` offer uses one fixed 3/4 meter declaration at Source Tick 0 and places one chord per bar. Both example programs accept `--waltz` and reopen the generated project.

The `offline-rhythm-6-8` offer covers one compound bar. The default pattern places kick and snare at eighth-note steps 0 and 3, with hats at steps 0 through 5. Custom Providers receive the explicit 6/8 meter and the same six-step grid.

The `offline-harmony-6-8` offer covers four bar-length chords with fixed 6/8. Providers receive three quarter notes worth of Source Ticks for each bar. The saved meter remains 6/8.

The `offline-harmony-ending` offer covers a tonic, fifth-degree or plagal ending in the four-bar scope. Both SDKs pass the requested ending to a custom Provider and verify the required chord degrees at generation and materialization.

The `offline-harmony-seed` offer selects a repeatable recipe from an unsigned 32-bit seed. The seed is available in the Provider context and checked on materialization. The built-in recipes return engine version `2` for seeded requests.

The `offline-harmony-minor` offer covers a spelled tonic in natural minor. The SDK derives diatonic chord intervals and checks the requested mode against the authored Key and intersecting Harmony Scale. The fifth-degree chord is minor under this offer.

The `offline-harmony-harmonic-minor` offer uses a raised seventh and a major fifth-degree chord. It shares the four-bar Core materialization and Provider contract. The written Key remains minor, and intersecting Harmony Scale declarations must match the requested pitch collection.

The `offline-melody` offer covers one empty existing melodic Clip over a fixed 4/4 bar with a structured triad. The TypeScript and Python SDKs can use local or caller-supplied pitch choices. They verify the exact Core and keep all data outside the selected Note array byte-identical. [Melody API and runnable examples](../sdk/API_REFERENCE.md#generate-a-melody-in-an-existing-clip)

The `offline-melody-3-4` offer applies the same Clip and Chord checks over one fixed 3/4 bar and returns three quarter Notes. The optional Provider beat count is 3.

The `offline-melody-6-8` offer returns two dotted-quarter Notes, with a structured triad covering the bar and even PPQ. A custom Provider receives the meter and exact beat duration. The 960 PPQ fixture preserves the authored 6/8 meter and yields byte-identical output in both SDKs, including the Score reopened from a score-only OSTFP. [Melody API](../sdk/API_REFERENCE.md#generate-a-melody-in-an-existing-clip)

Both SDKs can materialize the same candidate in an existing OSTFP 2.0 with routing-only Production. Windows verified both artifact checks, exact cross-SDK archive bytes, scoped routing and attachment preservation, and rejection when Audio Model requires review. [Existing project example](../../../../examples/sdk/melody-routing.ostfp)

The `offline-bass` offer generates and materializes three Notes in one empty melodic Clip of standalone Core 6.0. Both SDKs verify the written root and fifth and share the 480 PPQ output fixture. A caller-supplied provider can choose from those pitches across the same three slots. [Bass API and runnable examples](../sdk/API_REFERENCE.md#generate-a-bass-phrase-in-an-existing-clip)

The `offline-bass-3-4` offer generates two Notes over fixed 3/4. The built-in Provider uses two beats on the root and one on the fifth. A custom Provider can choose two pitches within those slots.

The `offline-bass-6-8` offer places the root and written fifth in two dotted-quarter slots. Both SDKs accept an injected Provider for those slots. PPQ must be even.

The `offline-rhythm` offer generates and materializes hits for three declared Sound Slot IDs in one existing Drum Track and empty Clip. Both SDKs verify kit membership, uniqueness and candidate freshness. The shared example has 12 events, including simultaneous hits on different slots. [Rhythm API and runnable examples](../sdk/API_REFERENCE.md#generate-a-drum-pattern-in-an-existing-clip)

The `offline-rhythm-3-4` offer uses six eighth-note steps and up to 18 distinct hits. The built-in provider places nine hits across the three slots.

The JavaScript and Python Harmony examples call the same independent worker with a bounded local JSON exchange. Both keep the original Core inside the host and verify the worker’s degrees through the existing Provider path. Windows verified identical output Core hashes and the same four failure conditions. [Local Harmony Provider example](../../../MUSIC_GENERATION_ENGINE.md#local-harmony-provider)

The local example optionally sends the fixed meter in wire version 2. Both hosts retain version 1 by default. An independent worker distinguished 3/4 from 6/8 at the same bar length, and the bundled worker produced the same Score identity using either wire version. [Meter-aware exchange](../../../MUSIC_GENERATION_ENGINE.md#local-harmony-provider)

The audition example maps approved Core chords to absolute-frame note events in an application script and uses the independent polyphonic renderer. Windows confirmed exact frame starts, release boundaries and WAV identity across processing blocks, with both constant tempo and a mid-bar change. [Harmony audition example](../../../MUSIC_GENERATION_ENGINE.md#audition-generated-harmony)

The `offline-phrase` offer generates and jointly materializes three Melody, Bass and Rhythm candidates across distinct Tracks in one authored bar. Both SDKs verify each candidate against the same original Core and return one combined result. A failed check or byte bound leaves the original intact. [Phrase API and runnable examples](../sdk/API_REFERENCE.md#generate-and-apply-one-three-part-phrase)

The `offline-phrase-3-4` offer coordinates the fixed 3/4 recipes in one bar. The standalone example rereads 14 notes across the three parts.

The `offline-phrase-6-8` offer coordinates two melody notes, two bass notes and eight drum hits at PPQ divisible by four. Both SDKs produced identical standalone Core bytes and reopened the same Score from a score-only OSTFP.

The two-bar sequence and independent Portable DSP audition also cover fixed 6/8. Both SDKs produce identical Core bytes for four lead notes, four bass notes and 16 drum hits. Rendering pitched and drum cue events produced identical stereo WAV files at two block lengths. [6/8 audition](../../../MUSIC_GENERATION_ENGINE.md)

The four-bar composer also accepts a fixed 6/8 Core template. Both SDKs generate and arrange the same four seeded chords. The independent audition renders 288000 stereo frames at 48 kHz, and its WAV bytes match across two block lengths. [Four-bar 6/8 example](../../../MUSIC_GENERATION_ENGINE.md#audition-four-bars-in-68)

With a 4/4 intro and a following 3/4 section, the composer writes four complete 6/8 bars between Source Ticks 1920 and 7680. The Windows comparison reopened identical Core bytes from both OSTFP outputs and matched their preserved Production routing, attachment and updated digests. [Mixed-meter example](../../../../examples/sdk/composition-mixed-meter.ostf)

The in-process Harmony Provider context includes the fixed source meter in both SDKs. A missing meter in an earlier candidate remains compatible. A declared mismatch is rejected when applying the candidate. [Harmony API](../sdk/API_REFERENCE.md)

The four-bar application example feeds each generated Harmony Chord into the existing one-bar Phrase operation. Tests using both installed SDKs cover default and seeded composition, byte parity and failure on the last bar. It also accepts a nonzero Source Tick at a prepared bar boundary. The installed bindings produced the same four chords and parts after the fixture's intro, preserved the intro chord and note, and rejected overlap and mid-bar requests. An eligible prepared clip may have a custom ID and start before its bar. Both bindings preserved its clip-local timing and produced no score for an ambiguous target. The composer also accepts caller-selected track and drum slot IDs, retaining the selected Track's assigned kit. Both bindings passed the custom routing test and rejected a slot outside the kit or a repeated Track ID. The standalone audition CLI and MCP example accept the same mapping. Windows verified the note program and the exact WAV bytes with both rendering paths after renaming every Track and drum slot. [Offline composition](../../../MUSIC_GENERATION_ENGINE.md#compose-four-bars-offline) · [Compose after an intro](../../../MUSIC_GENERATION_ENGINE.md#compose-after-an-intro)

The offline composer applies the same enabled, empty and full-bar checks to preferred and alternative Clips. A valid alternate is used only when unique, and the SDK rejects an occupied bar on the selected Track.

The four-bar composer accepts explicit per-bar target Clip IDs for lead, bass and drums through `--clip-map`. Unspecified bars use the regular selection rules. The examples validate explicit targets against the approved Track and bar scope.

The four-bar composer reports duplicate explicit Clip IDs within a part before generation and names both affected bars.

Automatic Clip selection reserves targets explicitly assigned to later bars of the same part.

The Portable DSP audition regression reopens an OSTFP whose lead Clip spans two bars and is reserved for the second. Its second-bar event program and PCM24 WAV match the regular Clip layout. The test also checks the saved routing, Score digest and attachment.

The phrase audition client checks the WAV receipt against the requested artifact name, frame count, sample rate, channel count and PCM depth before reporting success. An omitted bit depth denotes PCM16, as with the legacy receipt.

The phrase audition client also opens the saved WAV, matches its header against the same request and reads its final PCM frame to detect truncation. This check runs on the regular render path without the optional WAV inspector.

The direct and MCP phrase auditions accept a half-open Source Tick interval on Core and OSTFP. This selection uses the tempo map to place notes and supports scores with meter changes.

Numbered audition bars follow the meter map when changes land on whole-bar boundaries. Mid-bar meter changes require explicit Source Tick selection.

The optional audition score clock reports authored meter changes inside the excerpt with exact frame positions. Measurement SVGs label the new time signature and combine coincident tempo and meter marks.

Both examples accept `--list-clips` for a read-only list of eligible Clip IDs on the selected Tracks and their per-bar Source Tick ranges. The list is computed from the input, before any generation is applied.

The four-bar offline composer can also adopt Harmony and Phrase into an existing OSTFP. Both examples use the SDK's scoped package operations, reopen each stage and emit the final archive after the four bars succeed.

Both offline composition examples can write the final Core or OSTFP to a new path with `--output`. The composed package can be used directly by the Phrase audition client.

The 6/8 composition regression reopens the generated routing-only OSTFP, verifies its attachment and Production routing, and matches the second-bar audition events and PCM24 WAV against the standalone Score.

For the mixed-meter composition, Source Bars 2–5 of the standalone Core and Source Ticks 1920–7680 of the OSTFP yield the same 96 events. Windows compared direct and MCP output at block sizes 4096 and 257, with identical 308571-frame stereo PCM24 WAV bytes. The plot marker input places 6/8 at frame 0 and omits the meter at the exclusive end.

The native WAV inspector and SVG renderer verified the same mixed-meter excerpt in 13 measurement windows. The resulting plot shows 6/8 at frame 0 and the excerpt boundary at frame 308571 on two channel panels.

The audition client can measure the same temporary mix before and after a low-pass plan scheduled by Source Tick. The mixed-meter example marks the 6/8 entrance and first cutoff at frame 102857. [Compare a filter scheduled in Score time](../../../MUSIC_GENERATION_ENGINE.md#compare-a-filter-scheduled-in-score-time)

A 120 to 90 BPM audition test compares all 90 windows against the same cutoffs addressed by sample frame. A deliberately one-frame-late plan changes the measured RMS at the tempo boundary.

The same Score-tick plan can save a filtered PCM16 or PCM24 WAV to a new path. The saved PCM16 matches the explicit frame plan byte for byte. A saved PCM24 excerpt matches the filtered measurement. [Save the filtered audition](../../../MUSIC_GENERATION_ENGINE.md#save-the-filtered-audition-as-a-wav)

The client checks the installed library for cutoff-plan support during capability discovery. On Windows, the historical library refused filtered export and description while a normal audition saved 102857 PCM16 frames.

A Score-tick export regression creates a competing WAV after the low-pass render and before publishing its output. The client reports a failure, preserves the competing WAV byte for byte and removes its temporary files.

An exact half-sample in the audition clock rounds to the nearest even frame. The reference test compares explicit even-frame output and checks diagnostics for two changes on the same frame and for a change that rounds to the exclusive WAV end.

For an excerpt starting at an exact position of 5/8 frame, the reference test matches explicit local frames 0, 2 and 8 byte for byte. Rounding the absolute positions before subtracting the start produces different PCM.

The saved Portable DSP gain example resolves one Production step lane, maps normalized values through the bound graph and emits excerpt-relative frame events. Windows matched all 482 stereo frames in the standalone C gain smoother at three block sizes. [Saved gain plan](../../../MUSIC_GENERATION_ENGINE.md#prepare-portable-gain-events)

The same planner compiles a linear gain lane into sample-frame ramps split at tempo changes. Windows matched the 514-frame tempo-change fixture to an independent Source Tick calculation with maximum Float32 sample error below 1e-7.

Starting inside that ramp at Source Tick 3 preserves its gain and sample phase at the fractional origin. Windows matched 268 frames to an independent calculation and detected the change when the comparison rounded the origin first.

The standalone WAV gain-plan tool applies frame steps and ramps with the installed Portable DSP C library. Windows verified PCM16 and PCM24 across block sizes and rendered the 268-frame plan from the saved Score to PCM24. [Apply a frame gain plan](../sdk/portable-dsp/README.md#apply-a-frame-gain-plan-to-a-wav)

The standalone high-pass WAV example accepts a source-frame range through Python, CLI and local MCP. The filter runs through the preceding samples to preserve history. Windows matched the selected PCM with the same frame from a full render. [WAV filters](../sdk/portable-dsp/README.md#apply-a-low-pass-to-a-pcm16-or-pcm24-wav)

Fixed-cutoff low-pass now accepts the same range. Windows checks compare both filters across block sizes and across packed PCM24 and 24 valid bits in a 32-bit WAV container. The output is packed PCM24 and matches the selected frames of a full render. [WAV filters](../sdk/portable-dsp/README.md#apply-a-low-pass-to-a-pcm16-or-pcm24-wav)

Fixed low-pass and high-pass previews measure before and after peak and RMS with optional frame windows and clipping counts. Python, CLI and local MCP can request a preview without specifying a destination. [Measure a fixed filter before export](../sdk/portable-dsp/README.md#measure-a-fixed-filter-before-export)

An export can require the source WAV identity, filter, cutoff and frame range from a fixed-filter preview. The CLI, Python and local MCP apply the same checks. The writer also checks the source again before publishing the output.

A separate command checks saved fixed-filter preview levels against the source and output PCM. An optional replay renders with an installed C library and compares the complete WAV bytes, including changes that leave peak and RMS intact.

The distribution workflow captures a source WAV, both fixed-filter previews and both rendered excerpts on Linux, Windows and macOS. The replay job uses an independently built library to verify and compare the captures. Windows local replay matched two installed libraries. Hosted results are pending.

Portable DSP WAV low-pass and high-pass exports can refuse clipping through CLI, Python and local MCP. The check covers only the frames written to the destination, while the filter still processes the earlier samples to maintain its history.

The same exports can report how many samples were clamped on each channel. The count is measured after rounding and applies only to the frames actually written. It can be requested independently of clipping refusal.

The standalone notch, band-pass and peaking EQ now accept source-frame ranges and both clipping options through the CLI, Python and local MCP. Filter history is retained over the preceding source frames.

Read-only previews for these three filters measure quantized peak and RMS over a selected range or its windows. Optional clipping counts predict how many samples the corresponding export would clamp.

The three previews can also return input identities for a checked export. The export verifies the WAV, filter, center frequency, Q, applicable gain and source-frame range before processing. It rechecks the WAV before publishing the output.

The gain-plan preview measures peak and RMS before and after processing and marks steps and completed ramps at their exact frame positions. Windows verified the measured SVG across different render block sizes. [Gain plan audio and measurements](../sdk/portable-dsp/README.md#listen-to-and-measure-a-gain-plan)

The phrase audition example can render one selected track with its saved Portable DSP gain lane. It checks Production Session channel ownership and leaves dry audition available. [Audition a track with its saved gain lane](../../../MUSIC_GENERATION_ENGINE.md#audition-a-track-with-its-saved-gain-lane)

The same track audition can compare peak and RMS before and after applying its saved gain lane. A shared source snapshot keeps the two measurements aligned. The SVG marks Score time above and gain events below. [Compare levels before and after saved gain](../../../MUSIC_GENERATION_ENGINE.md#compare-a-tracks-saved-gain-levels)

The gain example also processes one bound native Audio Region from its saved source crop. It checks the Audio Track owner, matches the graph clock and channel width to the clip, and returns both the WAV crop and its Score timeline bounds. [Apply saved gain to a recorded audio clip](../../../MUSIC_GENERATION_ENGINE.md#apply-saved-gain-to-an-audio-region)

Fractional native clip placement uses the first integer frame inside the clip, interpolates within the saved crop, and samples gain on that same grid. The receipt includes the exact boundaries and the interpolation phase.

The tempo-change fixture verifies that one linear gain lane has different slopes per sample when the tempo changes inside a fractional native clip. An independent rational calculation matched all 375 stereo PCM16 frames within half a PCM unit.

A selected Audio Region can be exported over an explicit Source Tick subrange. It retains the whole clip's source interpolation phase and returns the actual read offset. [Export part of the clip](../../../MUSIC_GENERATION_ENGINE.md#export-part-of-a-native-audio-region)

The Audio Region example applies the saved clip gain before its device gain lane. Intermediate samples remain floating point through both stages. [Apply saved clip gain before the device](../../../MUSIC_GENERATION_ENGINE.md#apply-the-recorded-clip-level-before-the-device)

Saved clip fades use a linear amplitude envelope on the original clip's Source Tick clock. A selected export retains the same fade levels, including when the original fade crosses a tempo change. [Keep the original fades when exporting a selection](../../../MUSIC_GENERATION_ENGINE.md#keep-clip-fades-when-exporting-a-selection)

The native clip export ends at the earlier of the timeline boundary and the end of the saved source crop. The receipt reports both boundaries and the actual exported end. [Stop at the earlier clip or source endpoint](../../../MUSIC_GENERATION_ENGINE.md#stop-at-the-earlier-native-clip-endpoint)

The Audio Track preview sums ordinary native clips with their individual source phases, gains and fades in floating point. A single saved device gain stage processes the sum, including the silent gaps, before PCM24 export. [Mix native clips before the track device](../../../MUSIC_GENERATION_ENGINE.md#mix-native-clips-before-the-track-device)

An optional post-fader preview applies channel gain, pan and mute after device gain and before PCM24 conversion. Stereo uses linear balance and mono requires centered pan. [Listen after the saved fader and pan](../../../MUSIC_GENERATION_ENGINE.md#listen-after-the-saved-fader-and-pan)

Saved track automation uses the original Score clock for gain in dB, pan and stepped mute. The pre-fader preview retains the saved device output through the same range. [Follow saved track automation](../../../MUSIC_GENERATION_ENGINE.md#follow-saved-track-automation)

A saved Send can be previewed at the target Bus input, using its pre- or post-fader tap, saved gain and enable automation, and source channel mute. The selected Send remains separate from the direct track output. [Preview a saved Send at the Bus input](../../../MUSIC_GENERATION_ENGINE.md#preview-a-saved-send-at-the-bus-input)

Several Sends from one Audio Track into the same Bus can be previewed together. The preview sums their enabled contributions before converting to PCM24. [Combine the track's Sends at one Bus input](../../../MUSIC_GENERATION_ENGINE.md#combine-sends-at-one-bus-input)

The Bus input preview can also combine explicitly selected Audio Tracks. Each source runs its own saved gain device and Send controls on the common Score frame grid. The aligned signals are summed before the single PCM24 conversion. [Mix Sends from multiple Audio Tracks](../../../MUSIC_GENERATION_ENGINE.md#mix-sends-from-multiple-audio-tracks)

The same example can export the selected Sends after the Bus gain, stereo balance and mute with `--post-fader`. It applies saved Bus automation to the sum on the common Source Tick clock. The preview stops before the destination channel. [Mix Sends from multiple Audio Tracks](../../../MUSIC_GENERATION_ENGINE.md#mix-sends-from-multiple-audio-tracks)

Use `--bus-gain-lane` to process the sum with a single saved Portable DSP gain device before the Bus fader. The project must bind the selected lane to the only device on that Bus, with the same frame grid and channel width as the selected Sends. [Bus device fixture](../../../../examples/sdk/portable-gain-bus-device.ostfp)

Use `--bus-direct-source` to include a saved post-fader Audio Track output routed to the selected Bus. When one track is selected for both output and Sends, both paths share its gain processor. [Direct route example](../../../../examples/sdk/portable-gain-bus-direct.ostfp)

Use `--master-output` to follow the selected Bus's direct route to a device-free master of matching width. The preview applies both sets of saved channel controls and exports the selected Bus contribution at the master output. [Master output example](../../../../examples/sdk/portable-gain-bus-master.ostfp)

The master preview can also combine multiple selected Buses that route directly to the same master. Each Bus keeps its own device and fader processing. The aligned Bus outputs are summed before the shared master controls and PCM conversion. [Two-Bus example](../../../../examples/sdk/portable-gain-master-two-buses.ostfp)

The grouped master preview can follow saved Bus-to-Bus outputs. The parent sums the child output with any selected local routes, then processes the sum through its own device and mixer. Only explicitly selected Audio Track routes contribute. [Nested Bus example](../../../../examples/sdk/portable-gain-nested-buses.ostfp)

Use `--master-gain-lane` to apply a single saved Portable DSP gain device after summing selected Bus outputs and before applying the master mixer controls. The gain lane must belong to the master and share the mix frame grid and channel width. [Master device example](../../../../examples/sdk/portable-gain-master-device.ostfp)

Use `--master-track-source` to include the saved post-fader direct output of an Audio Track to the master. It can be heard on its own or alongside selected Bus routes from the same or different tracks. [Master routing example](../../../../examples/sdk/portable-gain-master-device.ostfp)

Select a device-free mono or stereo Audio Track with `-` in place of a gain lane and supply `--native-sample-rate` for the source WAV rate. The preview preserves saved clip and mixer controls and can mix native and processed tracks on the same frame grid. [Device-free track example](../../../../examples/sdk/portable-gain-master-native-track.ostfp)

Device-free routes can also be previewed from a Production Session and audio assets without a Portable DSP document or shared library. A selected gain device requires a library before any output is opened. [Production-only example](../../../../examples/sdk/portable-gain-production-only.ostfp)

Use `--list-mixer-routes` to inspect saved outputs, Sends, native source rates and candidate master routes without rendering. For each candidate path the report gives the source selection and saved mixer lane arguments. Time bounds and audio data are checked at render time. [Mixer preview guide](../../../MUSIC_GENERATION_ENGINE.md#mix-sends-from-multiple-audio-tracks)

Use `--check-mix` in place of a WAV destination to prepare a selected interval with the same clip, PCM crop and mixer checks used for rendering and initialize the selected gain devices. The report lists planned output frames and format before processing audio. [Mixer preview guide](../../../MUSIC_GENERATION_ENGINE.md#mix-sends-from-multiple-audio-tracks)

The mix preflight reports per-clip timeline and source WAV frame ranges, including exact fractional start positions. It also marks clips excluded by mute and shows gaps in track clip placement before the mixer. [Mixer preview guide](../../../MUSIC_GENERATION_ENGINE.md#mix-sends-from-multiple-audio-tracks)

For selected mixer stages the same preflight reports frame ranges where channel mute applies and where a Send is disabled. Both reports use the render's step automation and share the timeline frame grid with the clip spans. [Mixer preview guide](../../../MUSIC_GENERATION_ENGINE.md#mix-sends-from-multiple-audio-tracks)

Mix preflight combines clip coverage and route controls into possible source ranges at the selected Track, Bus or Master tap. Each row retains the selected channel path and any Send ID. Signal level still depends on the PCM and gain. [Mixer preview guide](../../../MUSIC_GENERATION_ENGINE.md#mix-sends-from-multiple-audio-tracks)

Use `--measure-output` while exporting a Track, Bus or Master WAV to count all-channel zero frames and report per-channel absolute PCM peaks and the first-to-last nonzero frame extent. Measurements use the quantized samples written to the WAV. [Mixer preview guide](../../../MUSIC_GENERATION_ENGINE.md#mix-sends-from-multiple-audio-tracks)

The measured output also compares nonzero PCM frames with the union of possible source ranges at the same tap. The comparison identifies observed nonzero frames inside and outside the derived ranges, plus zero frames inside. [Mixer preview guide](../../../MUSIC_GENERATION_ENGINE.md#mix-sends-from-multiple-audio-tracks)

Measured exports record the SHA-256 and byte count of the finalized WAV, including the header and padding, so a copied file can be compared with its report.

The standalone checker can verify WAV identity, metadata and PCM measurements against an exported mixer report using only the WAV and JSON.

The verifier's read-only CLI description lists both file inputs, their argument order and the success-result schema without opening either file.

The optional local MCP adapter reuses the verifier's success schema and reads the report and WAV selected at startup. It accepts an empty tool argument object.

With multiple mixer export pairs registered at startup, MCP discovery lists the approved pair identifiers and a tool call selects one by ID.

The MCP verifier includes a machine-readable reason with verification failures, distinguishing invalid reports, file or WAV metadata mismatches, and separate PCM and source-range measurement mismatches.

Phrase auditions accept a one-based Source Bar from the beginning of the Core. The app rebases the rational tempo clock at that bar before rounding to sample frames and refuses notes crossing the selected interval. Windows verified a 6/8 bar containing a tempo change, with the same 90000-frame stereo WAV at 257 and 4096 frames per block. [Audition instructions](../../../MUSIC_GENERATION_ENGINE.md#audition-four-composed-bars)

The application can submit the same selected-bar program to the local Portable DSP MCP sine voice pool. Windows verified exact WAV equality between MCP and the direct renderer, original Score and existing WAV preservation, and absence of output for an empty selection. [MCP audition example](../../../../examples/sdk/render-phrase-excerpt-mcp.py)

The direct audition and MCP client also resolve an explicit `--display-bar` against the saved `timeline.barOrigin`. Windows verified displayed bar zero and nonzero origins. The native MCP WAV selected by displayed bar matched the direct renderer's Source Bar output. [Phrase audition tests](../../../../examples/sdk/test_preview_generated_phrase.py)

Both audition paths accept `--note-velocity` for the saved note velocity, scaling each existing gain by `velocity / 127`. Windows tested velocity 1, 64, 127 and omitted values. The local MCP and direct C ABI produced the same changed 90000-frame WAV and preserved the default WAV identity. [Velocity audition](../../../MUSIC_GENERATION_ENGINE.md#audition-four-composed-bars)

Both audition paths accept repeated `--part` selections for lead, bass or drum cues. Windows matched all 90000 frames of the bass-only excerpt between the direct C ABI and local MCP with note velocities enabled. The full-mix hashes were preserved. [Part audition](../../../MUSIC_GENERATION_ENGINE.md#audition-four-composed-bars)

The MCP excerpt client accepts `--sample-bits 24` when its voice pool advertises PCM24. Windows matched the direct C ABI WAV for all 90000 frames of a velocity-scaled bass-only excerpt, retaining samples below one PCM16 step and the same excerpt coordinates. The default remains PCM16. [PCM24 audition](../../../MUSIC_GENERATION_ENGINE.md#audition-four-composed-bars)

The MCP Phrase audition can describe the selected excerpt and output WAV profile without rendering. The client supports older adapters that only advertise the sampleBits schema.

The MCP Phrase example can measure a temporary audition with the standalone WAV inspector and return duration, peak and RMS without saving an audition file.

Temporary Phrase audition measurements can report per-window peak, peak frame and RMS with the native inspector's window-count limit.

The Phrase measurement can save an SVG through the standalone waveform preview, with peak bars and per-window RMS lines.

Windowed Phrase measurement can compare two Core or OSTFP inputs with matching sample rates, channels and frame counts. It reports peak and RMS differences and can plot both auditions on the same scales.

The MCP Phrase example can compare range-level peak and RMS for two temporary auditions through the local WAV summary adapter. It reports both render receipts and the versioned comparison summary.

The MCP Phrase comparison submits both auditions through one negotiated voice-pool session, with separate programs and output WAV names.

Phrase audition can expose exact excerpt-relative frames at Source Tick boundaries without modifying its DSP program. Each compared Score carries its own clock.

Phrase measurement SVGs can mark Source Tick boundaries separately for each score on a shared WAV frame scale.

Phrase window reports can include the exact fractional Source Tick of each measured peak, using each score's own tempo map.

The example can open a bounded OSTFP 2.0 to audition its declared Core Score. Windows verified a nondefault Manifest Score path, refused altered Score bytes, and matched the standalone Core's PCM24 WAV exactly through MCP. [OSTFP Score audition](../../../MUSIC_GENERATION_ENGINE.md#audition-four-composed-bars)

Both offline Phrase examples can save the verified routed OSTFP when given a new output path. Windows matched the JavaScript and Python archive bytes, retained production routes and an attachment, and matched the generated project's PCM24 audition to the extracted Score. [Routed Phrase example](../../../MUSIC_GENERATION_ENGINE.md) · [Generation imports and Phrase example](../sdk/API_ARCHITECTURE.ja.md#generation-entry-points)

For shorter selected notes, the audition fits its shared attack and release within the shortest note's projected frames. Windows verified the 200-frame bass note and silence after its end, with identical direct and MCP PCM16. A sub-three-frame note is rejected. The original WAV identities were preserved for excerpts that fit the usual envelope. [Envelope in audition](../../../MUSIC_GENERATION_ENGINE.md#audition-four-composed-bars)

Both SDKs also materialize all three parts in one existing OSTFP release-format project with optional routing-only Production. The archive and embedded Core pins are checked independently. The SDK updates the affected Score and Production bindings and preserves mixer settings and attachments. [Routed Phrase fixture](../../../../examples/sdk/phrase-routing.ostfp)

The two-bar example chains the one-bar API using separate destination Clips. Each new candidate is bound to the previous verified Core. The app emits one complete result after both bars pass. [Two-bar Core example](../../../MUSIC_GENERATION_ENGINE.md#sequence-two-phrase-bars)

The independently installable C++ Portable DSP library also provides a linked compressor for Float32 buffers. It keeps the detector envelope across blocks and publishes the output only after a complete block succeeds. [C++ Portable DSP](../sdk/portable-dsp/README.md#stereo-compression)

The standalone C++ compressor can use a separate mono or stereo sidechain to duck interleaved program audio. The same envelope continues across detector layout changes and a rejected block preserves program samples and detector state. [Standalone sidechain](../sdk/portable-dsp/README.md#standalone-sidechain)

The C++ compressor also accepts planar program and detector buffers. Windows verified a layout switch within one stream and checked that invalid or overlapping detector routes leave the program and envelope intact. [Planar sidechain](../sdk/portable-dsp/README.md#standalone-planar-sidechain)

The optional C ABI 1 offers interleaved and planar sidechain calls with capability IDs. Windows verified the installed C example, shared envelope, invalid routing and numerical errors. [C sidechain](../sdk/portable-dsp/README.md#c-abi-compressor-sidechain)

The standalone Python compressor uses the same optional entry points and reports support per layout. Windows verified both layouts, buffer validation and continued ordinary compression with an older ABI 1 library. [Python sidechain](../sdk/portable-dsp/README.md#python-compressor-sidechain)

The standalone WAV compressor can follow a separate detector WAV with the same sample rate and frame count. Windows verified mixed PCM16 and PCM24 inputs, exact block-size parity and rejection without publishing a partial output. [File-based sidechain](../sdk/portable-dsp/README.md#compress-wav-with-sidechain)

An optional CLAP example exposes a stereo main input and dedicated mono detector port. The reference host checks port metadata, in-place processing, block partitioning and failed routing against the standalone C++ compressor. [CLAP sidechain](../sdk/portable-dsp/README.md#clap-sidechain-compressor)

The CLAP sidechain also exposes threshold and ratio in physical units. The reference host verifies sample-offset changes, shared envelope, parameter state recall and rejection of a truncated state or failed audio block. [CLAP sidechain controls](../sdk/portable-dsp/README.md#clap-sidechain-controls)

The Windows reference host also loads saved sidechain controls before activating a fresh instance. Both instances match direct C++ processing sample for sample with the same stereo main input and mono key, across whole and split blocks.

In the Windows reference host, reloading the same saved curve while a block is in flight preserves the recalled settings against that block's automation. The host checks the 3 dB and 6 dB gain reductions in the two consecutive blocks and the value rescan.

The OSTF Tools reference exercise exposes the loaded CLAP compressor threshold and ratio in a typed catalog. The Windows host checks Preview, Apply and Undo against both stereo samples with a silent or active detector. It rejects a stale proposal and an off-grid ratio without changing settings.

The CLAP sidechain checkpoint exercise saves one of two instances of the same plug-in on one mixer channel. It restores each instance by its saved device ID in a fresh process, verifies the stereo output, preserves the score, WAV and peer state byte for byte, and restores the original OSTFP bytes on Undo. The fixture supplies the detector signal after reopen.

After reopening the routed fixture, the Windows host follows the saved Production sidechain connection from its source channel to one frame of a bound mono WAV. It validates the live CLAP detector port identity, rejects a mismatch, and sends silence to the unconnected instance. The measured output covers a unity pre-fader tap.

Six additional saved fixtures compare a pre-fader sample of minus one half, a post-fader sample at half that level, and restoration with the route gain. Both channels of the native CLAP output agree with the expected processing. A muted source passes its detector signal when mute following is off, and a disabled route sends silence.

A separate release fixture reopens a 4500-frame detector region, excludes the WAV frames outside the saved slice, and compares both stereo outputs across one block and across 127-frame recovery blocks. The Windows output agrees with an independent envelope calculation and returns to the dry level.

The Python CLAP reference also mixes overlapping, unmuted mono PCM16 regions in native playback mode. It maps Source Tick boundaries through the SDK tempo integrator, stops each crop at its saved source or timeline end, and sends the sum to the live detector. The reference exercise uses 48 kHz audio, unity Region gain and zero fades. [Native detector Region exercise](../../../../examples/sdk/tools-editing/check_clap_sidechain_parameter.py)

The JavaScript reference reopens the same multi-Region OSTFP with the TypeScript SDK and sends its independently mixed detector signal to a separate CLAP process. The test compares each crop hash and timeline placement, the mixed detector hash and all 3000 stereo output frames. The export includes the OSTFP, observed Float32 audio and a separate multi-Region observation. [JavaScript CLAP replay](../../../../examples/sdk/tools-editing/replay-clap-sidechain.mjs)

Verify the exported observation offline by pointing the checker at the multi-Region directory. The checker resolves the saved route and bound native state, reconstructs both input crops, and checks the saved stereo audio against the reference compressor response. The distribution exercise rejects a changed crop offset, a changed detector hash, a repackaged project with an unmuted Region and altered output even when the stereo hash is updated.

```sh
python -B examples/sdk/tools-editing/check_clap_sidechain_evidence.py REPLAY_DIR/native-detector-regions --verify-native-regions
```

The cross-platform comparison now requires a multi-Region export from Linux, macOS and Windows. It checks each export offline, then compares the saved project members, crop identities and positions, mixed detector identity, and stereo PCM. The report keeps the original single-Region results and adds the verified multi-Region inputs and maximum output difference for each platform. [Cross-platform comparison](../../../../examples/sdk/tools-editing/compare_clap_sidechain_platforms.py)

The tempo-change fixture uses the same detector Region from Source Tick 32 to 96 and changes tempo from 128 to 96 BPM at Tick 64. At 48 kHz the Region starts at frame 750 in both fixtures and ends at frame 2500 with the tempo change, compared with frame 2250 at constant tempo. The native source crop continues at its saved sample rate. The two reference hosts and offline verifier check all 3000 frames, and the cross-platform job requires both exports.

For fractional positions, the reference host renders on integer frames inside the exact half-open timeline and source intervals. It starts at the ceiling of the exact onset and interpolates linearly at the original fractional source position. If the next sample is outside the saved crop, it holds the last available sample until the crop ends. The receipt records exact boundary fractions and rendered frame count alongside the crop hash. This interpolation policy belongs to the reference host.

Both SDKs expose saved native Audio Region placements, including exact timeline boundaries at the bound source sample rate and the saved crop. The CLAP references consume these queries for the constant-tempo, tempo-change and fractional cases. [Native Audio Region placement](../sdk/API_REFERENCE.md#read-a-saved-native-audio-region-placement)

The batch placement query serves the same records in caller order. The CLAP reference reads all detector placements with one bounded lookup and groups exact endpoint calculations by source sample rate.

The fractional fixture also places the stereo program input using native Region placement. At 48 kHz it renders frames 399 through 1898 from the saved crop, with silence outside the Region. The detector starts later. Both input records identify their crops and mixed Float32 signals, and the offline verifier checks the program placement before validating the compressor output.

The native observation now identifies the sample rate and ordered channel layout for both inputs and the output. A separate reference adapter reopens the verified fractional OSTFP using a request with a stereo left-right program input and a mono detector at 48 kHz. The runner verifies the saved archive, unchanged request, captured PCM and returned input observations. The adapter rejects reversed stereo order before rendering. [Native reopen runner](../../../../examples/sdk/tools-editing/run_clap_sidechain_host.py)

```sh
python -B examples/sdk/tools-editing/run_clap_sidechain_host.py REPLAY_DIR/native-detector-fractional HOST_RUN --native-regions --host-name "CLAP reference" --host-build BUILD_ID --host-adapter node examples/sdk/tools-editing/clap-sidechain-reference-adapter.mjs CLAP_PROBE CLAP_MODULE
python -B examples/sdk/tools-editing/check_clap_sidechain_evidence.py HOST_RUN --verify-native-regions
```

The cross-platform job also verifies the native adapter capture from each platform. It reconstructs the expected reopen request from the verified fractional export, checks the saved request hash and input observations, and compares the adapter's stereo PCM. The report retains each platform's request hash and records the maximum sample difference. [Cross-platform comparison](../../../../examples/sdk/tools-editing/compare_clap_sidechain_platforms.py)

The CLAP distribution fixture retains the native probe and module under `sidechain-replay/reference-binaries`. Use `--require-reference-binaries` to check their lengths and hashes against the replay receipt. The comparison reports this check separately from the host adapter's request and PCM results.

The 44.1 kHz fixture uses native WAV sources and activates the reference CLAP compressor at the same rate. The program Region starts at exact frame 367.5, the later detector Region starts at frame 735, and the compressor's 50 ms release spans 2205 frames. Both reference hosts and the separate reopen adapter check the stereo output. The offline verifier rejects an observation that claims 48 kHz for this archive. The platform comparison requires the 44.1 kHz reopen evidence and checks the request, package members, and stereo PCM across Linux, macOS, and Windows.

The native Region gain fixture halves the stereo program and the later mono detector Region before mixing. The earlier detector Region retains its original level. The capture records the saved gain and the original crop hash separately. Offline verification reconstructs the input and verifies the compressor output, including the output from the separate reopen adapter.

The native tap fixtures use the same audio Regions and compare the pre-fader and post-fader captures. The observation hashes the Region mix and the routed detector separately. The offline verifier rebuilds both signals from the saved OSTFP, rejects a changed tap point in the observation, and checks the reopened stereo output.

The native mute fixtures reopen the post-fader route with a muted source channel. With followMute enabled, the routed detector is silent and the compressor passes the program through. With followMute disabled, the output matches the unmuted source case. Both cases retain the original Region mix in the observation and verify the routed detector separately.

The disabled native route fixture uses an unmuted source channel. The host restores the effect and checks the saved route against the live port before supplying a silent detector. The observation preserves the original Region mix and identifies the disabled route separately. Offline verification rejects an observation that marks the route as enabled.

A disabled native detector can reopen with an unbound saved source asset. Its observation identifies the unbound asset and hashes the silent routed input without claiming an audio crop was read. The original package and saved route are retained. The test enables the same route and verifies that no capture is written.

The gain edit fixture stages a change on a disabled native route with an unbound WAV source. TypeScript and Python produce the same package members. The commit changes the route gain and the Production digest, while retaining the unbound source reference. Reopening after save and Undo preserves the stereo output. Undo restores the original archive byte for byte.

The reference rebind exercise supplies the original detector WAV to an OSTFP with an unbound Production asset. It checks the reviewed archive identity and the saved WAV digest, length and audio layout. The candidate adds the WAV and its Manifest binding, preserving the original Production and Score bytes. Windows verifies both saved route states and rejects stale projects, different WAV bytes and already-bound sources.

TypeScript, JavaScript and Python bind the original WAV to an explicitly selected unbound Production audio resource in OSTFP 2.0.0. Optional Musical Expression and Portable DSP documents retain their bytes, Production and Score pins, and existing resource bindings. Embedded history preserves exact project and evidence bytes. The CLAP and distribution fixtures compare candidate members from both SDK implementations. [API contract](../sdk/API_REFERENCE.md#bind-the-original-production-wav)

The distribution exercise also binds a stereo recording in an OSTFP without plug-ins. It verifies the selected Audio Region placement, the other unbound resource, and member equality in both SDKs. A different project, wrong audio or declared layout, duplicate binding or output path, and an exceeded archive limit are rejected.

The explicit review option stores the pre-edit OSTFP and reissues the embedded package evidence against the Manifest with the new WAV binding. The tests restore the original evidence ZIP and check that the new reproducibility assertion is unknown. The SDKs produce equivalent evidence documents even if their JSON number formatting differs.

On Windows the reference example read a separate WAV, saved the bound OSTFP to a new file and recovered the original ZIP to a second new file. Both the existing-output and unknown-history cases were refused. This verifies file export and recovery. Native DAW Save and Undo still require validation with the host's revision-checked transaction.

The installed TypeScript and Python SDK checks also exercise revision-checked Save and Undo with SQLite. Both reopen the saved archive, restore the exact original bytes, and preserve a competing revision when Save or Undo arrives late.

Both SDKs also bind two WAV sources to the same OSTFP in two reviewed edits. The final evidence refers to both WAV bindings. Each historical archive can be restored byte for byte by its own ID.

The reopened project exposes both native Audio Region placements in a single read. The fixture verifies the channel, source crop and timeline position at each WAV's sample rate. Before the second binding, a read requesting both regions reports an unresolved source.

The device-free fixture renders the reopened crops to signed 16-bit stereo PCM at 48 kHz. Its reference policy holds the preceding source sample during rate conversion and sends the mono crop to both channels. The two SDK runs agree byte for byte, including the silence between regions. The policy is specific to this fixture.

A host-authored fixture then shortens only the mono source crop. Both SDKs reopen the changed package, and the reference PCM confirms that the stereo part and preceding silence stay exact. The fixture retains both WAV members and the original package in history. The Python host verifies revision-checked Save and Undo for this crop.

The same crop now runs through internal TypeScript and Python staging functions for device-free Production with a bound native PCM WAVE. The writers change only the two source frame fields, refresh the Production digest, and reissue reviewed package evidence against the new subject. The distribution test checks byte preservation, exact recovery, unchanged requests, stale identity, missing evidence review, zero length and an out-of-range crop.

The TypeScript and Python package entry points now expose native Audio Region crop staging. The same verified fixture exercises both reviewed evidence and a plain package with no history entry. The host controls preview, conditional Save and Undo.

The SQLite reference hosts stage the crop from the checkpoint bytes and revision read for preview. Preview leaves the current revision and save receipts unchanged. If another crop of the same project wins, confirming the earlier preview fails and produces no receipt. A retry after a committed Save returns its original receipt without overwriting a later edit or Undo.

Both SDKs now update the Production digest pins and Manifest entries for resource-only Expression and DSP companions during a native crop. Reopening verifies the same shared resource and original WAV bytes. An authored Expression lane requires a broader review and is refused.

The combined review fixture places the companion declarations before Production in the Manifest. In one crop, both SDKs refresh the Expression pin, retain the DSP document without a Production pin byte for byte, reissue evidence against the updated declarations and restore the exact pre-crop archive by history ID.

Both SDKs also stage a native Audio Region move in Source Ticks with the same dependency and evidence policy. The reference PCM verifies that the mono crop shifts from output frame 11250 to 5625 at 48 kHz while the stereo crop remains exact. The test rejects a negative start and a move whose end would exceed the safe Tick range.

A second move fixture spans a change from 128 BPM to 96 BPM. Both SDKs compute the same exact frame fractions and nearest-even indices at 48 kHz, retaining the native source crop. The two SQLite reference hosts verify preview, Save, stale confirmation, Undo and recovery of the original save receipt.

The overlap fixture moves two ordinary regions to the same Tick interval and preserves both WAVs and authored fade fields. Both SDKs return the same packaged bytes. The shared Production region validator rejects a saved fade total beyond the region duration, and a move in a project with a managed Audio Take Group is refused.

The device-free overlap fixture renders both reopened regions at 48 kHz with their saved linear Tick fades. It adds the two contributions and rounds the sum once to signed 16-bit PCM. The JavaScript and Python references match all 47 stereo frames, including hand-checked samples at the fade boundaries. Its source resampling holds the preceding sample.

A variable-tempo variant changes from 128 BPM to 96 BPM midway through the stereo fade-in. Both references use the exact frame position of each Tick boundary to evaluate the fade at every output sample. The resulting 86 stereo PCM frames match byte for byte, including the samples on both sides of the tempo change.

The finite Visit selects source intervals [0, 1) and [2, 3), leaving a hard cut between them. Both references use the original region offsets and the fractional playback time at the cut. The resulting 55 PCM frames match byte for byte, including entry into the saved fade-out.

A second Visit repeats both source intervals at the next Performance Tick. Both SDKs report the same local source slices and native phase for each Visit. The reference hosts keep one output sample clock through both Visits, so the repeated part begins at a different fractional frame phase. The full 110 stereo PCM frames match byte for byte.

A saved Audio Take Group override selects explicit silence for the room Comp only on the second Visit. Both reference hosts use the active Audio Region slices from the SDK. The first 55 PCM frames match the ordinary repeat and the second Visit retains only the stereo source. The original room WAV stays bound and byte-exact.

Another fixture selects a different room Comp only on the second Visit. Both SDKs report its bound output as audible there and retain the saved default at the same Source Tick outside the Visit. The reference hosts match all 110 PCM frames, including the original first Visit, and preserve both room WAVs.

The Windows fixture also stages the second Visit selection from the exact reviewed OSTFP and keeps that archive in package history. Python verifies SQLite preview, Save, stale Save, Undo, stale Undo and receipt replay. JavaScript reopens the candidate and restores its history entry, then compares every restored member with its own original WAV bindings. The fixture authors the Production selection. A general SDK writer and independent DAW acceptance remain open.

The public TypeScript and Python APIs stage a Comp ID or explicit silence for one finite Visit. The clear API removes the matching override so playback follows the saved Audio Take Group selection. Clearing an absent override returns the exact original archive, and clearing one Visit preserves other Visit entries. Supported device-free packages may include resource-only Expression and Portable DSP documents. The SDK refreshes existing Production digest pins and preserves unpinned documents and shared resources. The example CLI writes each result to a new file.

The JavaScript and Python reference hosts preview clearing explicit silence on the second Visit, then save with a revision check in SQLite. Undo restores the exact host-held OSTFP snapshot. If a competing alternate Comp edit has already been saved, stale Save and Undo leave that edit in place. Both hosts reopen the stored project for each outcome, verify the first Visit's explicit choice, and match all 110 stereo PCM frames against the expected default, silent or alternate playback. Independent DAW verification remains open.

The Visit Comp writers also accept explicit package evidence review. They refresh supported companion pins, archive the exact input and issue new evidence for the updated Manifest. The reference hosts exercise two reviewed edits and revision-checked Save and Undo. Each host restores both of its original archives exactly. Across languages, preserved members match byte for byte and the reissued evidence describes equivalent contents. The history identities are specific to each host's archive bytes.

Visit Comp edits preserve authored Expression lanes that use inline basic dimensions, Source Ticks, and song or Core Track targets. Both SDKs verify the same lane targets and interpolated sample values after setting and clearing a Comp. Production entity targets still need a separate editing contract.

Visit Comp edits also preserve detached gain and FIR effects or utilities with one required main input and no graph parameters. The fixture uses an immutable Production WAV as a fixed FIR kernel and changes whether that asset's related Comp output plays in the repeated Visit. Explicit graph invocations produce identical results before and after both edits. The writer checks bound kernel dependencies and leaves the graph unchanged apart from its existing Production digest pin. Sidechains and render alternatives remain outside this scope.

Visit Comp edits accept enabled Portable DSP effects on uniquely mapped Audio Track slots for the same fixed graph subset. A reference host resolves the saved track, device, graph and master route. It reads one input frame from the selected native Audio Region at the Visit entry and invokes the graph explicitly. The default Comp, alternate Comp, silence and cleared override produce the expected samples in both SDKs. A slot with incompatible channel width is refused. A full mixer render and native plug-in paths remain open.

The routed fixture also feeds the complete two-Visit room signal to a two-tap FIR in one invocation on the continuous 48 kHz clock. A direct convolution check verifies the previous sample contribution at the hard cut and repeat boundary. Both reference hosts mix the filtered room with the dry stereo track before PCM16 quantization and match all 110 stereo frames for default, alternate, silent and cleared selections. The first Visit is unchanged in all four renders. This fixture covers the saved audio track effect with one fixed input and leaves general mixer routing open.

A four-slot Audio Track fixture uses saved device order to process gain, hard clip and FIR, with a second gain device bypassed. Both SDKs reproduce the same 110-frame PCM after changing the Comp on the second Visit. Reversing gain and hard clip changes the output, and enabling the bypassed zero-gain effect changes it again. The unchanged first Visit and differing controls verify saved order and bypass in the reference hosts.

The reviewed four-slot fixture also previews and saves clearing the override, restores the exact alternate-Comp archive on Undo, and retains an explicit silence override when the competing edit wins. Both SQLite reference hosts reopen and render the complete 110-frame output for each result. The reissued evidence pins the updated DSP document, and the preserved chain uses the same slot order, bypass flag and kernel WAV. This fixture uses one explicit main input.

An authored sidechain fixture routes the repeated room track to a compressor detector port on another Audio Track. The reference hosts combine saved port binding, the Visit playback gate and bound Audio Region slices to produce the input signal. Both match all 110 detector frames. The post-fader tap halves the signal, following the muted channel or disabling the connection gives zero input, and an explicit silence override zeroes only the second Visit. An ignored source mute blocks the master output route while the detector signal remains available.

The serial Portable DSP renderer accepts one explicit sidechain stream named by its graph port ID. Both SDKs use the 110-frame Visit fixture to verify the compressor output and test optional silence, a missing required stream, port and length mismatches, tail zeros, work limits and a nonfinite detector frame. The host assembles and supplies the sidechain stream.

Visit Comp editing supports saved direct mono and stereo Audio Track routes into a single-compressor Portable DSP graph. The stereo fixture changes the detector peak from left to right on the second Visit and verifies the shared gain on both output channels. Both SDKs clear the override, compare all 110 reopened frames at 48 kHz, verify revision-guarded Save and Undo, and reject a mono source connected to the stereo detector. Independent DAW conformance remains to be verified.

The reference hosts also replay a detector source with a saved fixed-gain insert. Its 4× gain reaches both taps, and the post-fader tap adds the saved 0.5× channel gain. Bypassing the insert restores the original detector level. The fixture checks all 110 mono frames and preserves the insert, tap and routing through a Visit edit, Save and Undo.

A second source fixture applies the saved gain and hard clip in order before its post-fader tap. Reversing the device order or applying the fader first changes the detector signal. Both SDKs check all 110 mono frames and preserve the two-slot chain through a second-Visit override clear, Save and Undo.

A two-tap inline FIR at the detector source runs continuously across the hard cut and the repeated Visit boundary. For a silent second Visit, only its first frame retains a contribution from the preceding Visit. Both SDKs compare detector and compressor output against direct calculation, preserve the kernel through the edit and reject coefficients beyond the dependency check budget.

The same two-tap FIR can read a coefficient file through its explicit Manifest binding. Both SDKs verify the same 110 detector and compressor frames as the inline fixture, with the second Visit selected, silenced or cleared. Save preserves the coefficient bytes. Missing bindings, coefficient count mismatches and nonfinite coefficients are refused.

Both SDKs also verify a FIR source window of two frames from a bound Float32 WAV against the same inline reference. The window begins after the first WAV frame, and the saved edit preserves the entire asset. Tests reject out-of-range windows, a mismatched WAV sample rate and a mismatched WAV channel count.

The stereo WAV fixture uses different coefficients on the left and right with parallel mapping, then confirms that the compressor applies one gain to both output channels. An otherwise equivalent mono-shared fixture changes the right detector channel while preserving the left. Both SDKs preserve the WAV and routing through the Visit edit, Save and Undo, and reject a mono WAV used as a parallel stereo kernel.

The sidechain inspection APIs return the saved source pan. The reference hosts use linear stereo balance to compare a centered source with pan at +0.5. The panned pre-fader signal excludes both channel fader and pan. For the post-fader signal, the left side is half the centered left level and the right matches the centered right level. The tests preserve pan through the Visit edit, Save and Undo. The reference balance policy belongs to these hosts.

The step-pan fixture reads the held value from the original Source Ticks of each Visit after a hard cut. It starts at the saved +0.5 and takes the held −0.5 at Source Tick 2, after a step at skipped Tick 1. The same transition repeats on the second pass. Both reference hosts verify the post-fader detector change, pre-fader parity and preservation of the lane after a Visit edit, Save and Undo.

With step fader and pan lanes on the same detector source, the post-fader detector signal has twice the amplitude of the pan-only control after the fader changes from half gain to unity. Both hosts verify this change for each Visit and confirm pre-fader parity. Save and Undo preserve both lanes.

The linear gain and pan fixture derives fractional Source Ticks for all 110 output frames using the tempo and Visit segments. The reference hosts interpolate between integer Tick evaluations on a continuous authored ramp and check the result against the direct formula. Both retain the ramps through the hard cut, the repeated pass and the saved Comp edit. The fixture's sampling policy belongs to the reference hosts.

A second linear fixture holds the saved pan before its first point and holds the last fader point after the source jump. Both hosts verify all 110 frames against the piecewise curve and preserve the two lanes through Save and Undo. On each repeated Visit the original Source Tick controls which part of the curve applies.

A saved OSTFP fixture routes two effect-free stereo Audio Tracks directly to one effect-free Bus and sends its post-fader mix to the compressor detector. Windows JavaScript and Python reference hosts match 110 frames and stage identical archives when clearing the repeat override and setting explicit silence. The other track still contributes when one is silent. Revision-checked Save and exact Undo preserve the route and WAV assets. Nested Bus inputs are rejected. [Fixture](../../../../tools/check_production_wave_binding.py)

The same Bus can now supply the pre-fader tap. Windows JavaScript and Python hosts match 110 frames with saved Bus attenuation, rightward balance and both mute policies. A muted Bus drops the master path. Its detector mix remains available when the connection ignores source mute. Clearing the repeat override preserves the tap and mute policy through Save and exact Undo.

The Visit writers preserve step and linear gain and pan on the detector Bus and its two direct input Audio Tracks. Windows JavaScript and Python hosts match 110 stereo frames at their original Source Ticks. A track's automation affects its own contribution before summing and reaches both Bus taps. The Bus controls affect only its post-fader tap. Save and exact Undo preserve the input lanes and WAVs. A lane targeting the compressor's owning channel is rejected in this fixture. [Fixture](../../../../tools/check_production_wave_binding.py)

The Windows single-effect fixture clips one input before its automated fader and the Bus sum. Both hosts compare 110 stereo detector frames and compressor outputs, distinguish reversed processing order, and match the no-effect control on bypass. Clearing the repeat override preserves the graph and exact Undo restores the original archive. The same slot rejects a tanh saturator.

A second fixture binds a two-tap WAV kernel with separate left and right coefficients to one Audio Track that feeds the Bus. Both hosts verify continuous FIR history across the source jump and repeat. When that track selects explicit silence on the repeat, its previous sample contributes for one more frame and the other track keeps playing. Save and exact Undo preserve the WAV bytes and their binding. A missing binding and a stereo kernel exceeding the DSP check budget are rejected.

A direct Bus input can now use a serial chain of supported source effects. Both Windows hosts verify that gain followed by hard clipping differs from the reversed order before the sum. Bypassing the gain matches the single-clip control. The repeat override edit preserves both graphs and the authored slot order through Save and exact Undo.

The detector Bus itself can use the same source effects. Both Windows references apply a hard clip to the stereo sum before either detector tap and distinguish this from clipping the inputs separately. The Bus fader and pan affect only the post-fader tap. Bypass restores the unprocessed sum, and clearing the repeat override preserves the graph and route through Save and exact Undo. Effects on an unrelated Bus remain unsupported by this writer.

The Visit writers accept more than two direct stereo input tracks on a detector Bus. In the three-input fixture, the third track contributes only to the right channel, and its mute restores the two-input reference. Both taps and an explicit silent repeat retain the other tracks' contributions. Two compressors can read different taps on the same Bus. Routing beyond the check budget is rejected before staging.

The Visit writers also preserve nested stereo Bus outputs on the detector path. In the Windows fixture, an inner Bus clips the first two tracks and applies its own mute, gain and pan before the detector Bus adds the third track. Both SDKs check both taps, step automation on the inner Bus, explicit repeat silence, revision-checked Save and exact Undo. They reject a cycle and an inner Bus with only one input in this routing subset.

The detector path can also receive an enabled stereo Send. Both Windows reference hosts verify the saved Send gain and pre- or post-fader position against a track with a separate master output. Disabling the Send or muting the source removes only its contribution to the detector. The repeat override edit preserves the Send and its separate output through Save and exact Undo.

The Visit writers preserve step mute automation on detector-path Buses. In the Windows fixture the Bus stops feeding its ordinary output after a source jump. The detector follows that mute when requested, and resumes at the start of the repeated Visit. JavaScript and Python compare 110 frames, then check revision-guarded Save and exact Undo.

The nested Bus fixture also verifies step mute on the upstream Bus while the detector Bus is muted with `followMute` off. The detector retains the independent third track during each upstream mute and restores the upstream contribution at the start of the repeated Visit. The same comparison runs after clearing the saved Visit override and checks revision-guarded Save and exact Undo.

Visit editing also preserves step mute on source Audio Tracks in the validated detector path. The Windows reference hosts compare direct detector input with both mute policies, plus mixer output and pre-fader Send contributions across a source jump and repeat. Clearing the override preserves the lane through Save and Undo. A mute lane on an unrelated track is rejected.

A continuous Visit fixture puts a step mute point inside the source segment. The 48 kHz direct detector and Bus inputs switch at zero-based frames 24 and 79, with the unmuted source state restored at frame 55. The Windows reference hosts compare against unmuted and muted controls and verify that clearing the Visit override preserves the transition and supports exact Undo.

The Windows reference hosts also check a pre-fader Send that enables at the same Source Tick that its Track mutes. The Send contributes only after a later Track unmute. The remaining Bus feeds are present throughout. The 110-frame comparison includes the first Visit, its repeat, and the cleared override with revision-guarded Save and exact Undo.

The Visit writer also preserves gain and mute automation on ordinary native Audio Regions with bound sources on detector-path Audio Tracks. Windows reference hosts compare 110 frames with one independently automated Region and two unaffected feeds. They verify that an endpoint value does not extend the Region, Save and Undo retain the lanes, and managed or unrelated targets are rejected.

For a direct detector feed with a source FIR effect, the Windows references also compare linear Region gain on 110 stereo frames at fractional Source Ticks. They check that applying the gain after the FIR produces different samples, that the Region gain ends at the exclusive boundary, and that clearing a different Track's Visit override preserves the rendered detector input.

The same Visit edit supports bound ordinary Regions in fit mode with followRate pitch policy. The Windows references map fractional Source Ticks to a 63-frame crop at a nonzero offset, compare linear Region gain on a direct detector feed over 110 stereo frames, and verify that clearing the Visit override preserves the crop and policy. Pitch-preserving fit and a crop exceeding the source are rejected within this edit subset.

The cross-language detector check compares samples within an absolute tolerance of 1e-14 when the two hosts independently convert interpolated Region gain from dB to amplitude. Each host verifies its own exact sidechain input digest. The other detector fixtures retain their existing comparison rules, and the saved project, bound WAVs and Undo bytes are still compared exactly.

The Windows references also mix an overlapping native Region and a fit Region on a single detector source Track before a shared FIR. Muting the fit Region stops its new input to the FIR while retaining the previous frame in the filter state. The native Region remains active. The comparison covers the repeated Visit, a cleared override, Save and Undo.

The TypeScript and Python package readers expose a fit Audio Region frame query for bound media. It returns an exact rational source position and the authored pitch policy at an in-range integer Source Tick. The Windows fixture checks a nonzero crop and Region offset, the exclusive end, both pitch policies, and lookup refusals.

The fit frame batch query maps integer and rational Source Ticks using one Region lookup. Windows reference hosts use it for 110 detector frames and compare selected PCM positions to the fixture mapping. Unsorted and repeated values preserve input order. Invalid rational pairs, out-of-range positions and an exhausted check budget fail the whole query.

The Plan source Tick query maps output frames through ordered finite Visits and the saved tempo map. The Windows fixtures verify exact and fractional tempo and Visit boundaries, repeated and unsorted frame requests, and 110 frames passed into the fit Region batch query.

A score-only OSTFP fixture checks the exact decimal tempo tokens 96.100000000000001 and 96.1. Windows hosts distinguish the rational results even when the tokens round to the same floating-point number. Reversing the saved Visit array leaves the result unchanged while the Visit ordinals stay the same. Duplicate ordinals are rejected.

The TypeScript and Python fit Region batch queries accept exact Source Tick fractions from the Plan output-frame query. Each input part and each part of the reduced result is bounded at 4096 bits.

The native Region batch query integrates elapsed Score time from the saved Region start at the asset rate. It reports an exact asset frame for positions inside the selected crop and an empty position outside the Region or after crop exhaustion.

The native Region reference exercise reads 110 actual stereo PCM16 frames using a 48 kHz Plan and a bound 44.1 kHz WAV. JavaScript and Python compare the continuous read with separately requested blocks across crop exhaustion and the repeated Visit.

A Send into the detector source path can start disabled and be enabled by step automation. Both Windows reference hosts verify step and linear Send gain across the source jump and repeat. The writer includes the potentially enabled Send and its source in the dependency checks, preserves the lanes through Save and exact Undo, and refuses Send automation outside the detector path.

A mono detector Bus can receive matching mono inputs. The Windows JavaScript and Python fixtures use two mono WAV sources, compare the Bus sum against each input independently, and verify both taps with a Bus hard clip and its bypass. Explicit silence on the repeat retains the other track. Save and exact Undo preserve the WAVs and routing.

The Visit writers preserve a mono Track feeding a stereo detector Bus along with a separate stereo Track. The Windows references compare 110 frames with unity duplication and equal-power center pan on the same saved project. The detector receives different samples under the two host policies. Both SDKs preserve the layout and assets through Save and exact Undo, and reject a direct mono connection to the stereo detector port.

The reverse mixer route is also preserved. A stereo Track and a mono Track feed a mono detector Bus. The Windows references verify 110 frames for both averaged and equal-power downmix on the same saved project. Clear and exact Undo restore the route and WAV bytes, and a direct stereo connection to the mono detector port is rejected.

The reviewed Save and Undo fixture also includes that pinned FIR graph. Both reference hosts reopen the saved change, exact Undo snapshot, and competing edit, then run the FIR with the same explicit input. They check that the new evidence references the updated DSP document and that a stale DSP Production pin prevents reopen even with matching Manifest and evidence digests.

The release fixture now resolves the stereo program and mono detector through separate WAV bindings with distinct saved source offsets. The Windows host checks their crops, the output sample by sample across block sizes, and exact recovery to the saved stereo program.

The JavaScript and Python SDKs independently reopen the same saved route and WAV slices. The Windows exercise verifies the crop identities and compares all 4500 frames of stereo Float32 output from two native CLAP processes byte for byte.

The Windows reference host also checks the saved bypass policy when its plug-in inventory lacks the matching CLAP effect. It reports the missing effect and previews the dry program. An offline Score title edit preserves both WAVs and opaque device states byte for byte, as well as the sidechain route. A fresh CLAP process reproduces the original processed output from the edited OSTFP.

The exercise extends the same offline edit and replay check to silence and report-only previews. It uses inventory entries with the same display name and a different ID or format. The reference host selects a renderer by exact format and ID and reports the unavailable effect under all three authored policies.

The CLAP replay evidence export contains the saved OSTFP, observed Float32 PCM and a receipt. A separate checker verifies the saved state and route, the two bound WAV slices and the response calculated from the detector samples. It can also check stereo PCM supplied by an external host without loading a plug-in.

The capture checker can record a supplied host name, build, input archive identity and PCM identity in a new receipt. It verifies the PCM comparison against the original fixture, with project routing restoration recorded as unverified. The Windows exercise checks a real reference-host capture and rejects a different archive or a changed routing claim.

The optional host routing observation binds the live detector port, source channel, device state and both WAV slices to the archive and captured PCM. The Windows reference exercise checks the observation independently and rejects a different port, source, crop, device or capture identity. The receipt reports agreement with the fixture and retains the separate DAW restoration status.

The saved-reopen pair covers an OSTF Tools threshold and ratio edit persisted to a bound CLAP state. A fresh process reopens the edited archive. The checker verifies both stereo captures and the preservation of the route, input crops, peer state and other archive members. It rejects the original capture presented as the saved result.

Host capture receipts can verify a supplied saved OSTFP and PCM from reopening that file. The checker compares the intended state transition and preserved contents independently of ZIP member order, and binds an optional routing observation to the submitted archive. The Windows reference test rejects old PCM and an unrelated mixer edit.

The reference runner calls a host adapter in separate Save and Reopen processes. The Windows JavaScript adapter uses the actual CLAP fixture and TypeScript SDK to write the edited OSTFP, then reads it in a fresh invocation and exports the stereo PCM and route observation. The runner verifies these outputs and rejects changes to the supplied input file.

The Linux, macOS and Windows jobs use one distribution checker for the paired OSTFP replay, external capture checks and separate adapter Save and Reopen. The macOS and Windows artifacts include the same evidence categories as Linux. The shared checker has been run locally on Windows.

An offline comparison job rechecks each platform export, compares the saved project members and input bindings, and measures stereo PCM differences in all three captures. The GitHub Linux export and the local Windows export both produced byte-identical PCM for 4500 frames per capture. The report retains each platform's native binary identities.

TypeScript and Python can stage a saved detector gain edit in a bounded Production Session. The Windows replay compares the edited members in both SDKs. The native CLAP replay verifies that a reduction of about 6.02 dB halves the detector amplitude and that the stereo output matches an independent calculation. The edit preserves Score, WAV and native state bytes and rejects a stale archive, the wrong target and an out-of-range gain. [API contract](../sdk/API_REFERENCE.md#edit-a-saved-sidechain-connection-gain)

The gain edit fixture stores two detector connections to separate instances of the same CLAP effect. Editing the second connection preserves the first connection's fields and disabled state. Reopening both instances verifies that the first detector stays silent and its stereo output matches the dry input.

The Windows reference rejects a stereo source declaration for a live mono detector before submitting audio. The bound mono WAV and matching port ID are insufficient to satisfy the channel-count check. Python, JavaScript and the offline evidence verifier all reject the same saved fixture.

TypeScript and Python compare a saved sidechain with host-supplied native input metadata. The Windows references verified CLAP and VST3. The macOS AUv3 reference reopened the saved state, matched the mono auxiliary input and rejected stereo and main-input bindings. Its native render matched four expected samples. [Native input check](../sdk/API_REFERENCE.md#check-a-saved-sidechain-against-a-live-native-input) · [macOS result](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47809251715/job/146595111651)

The Windows x64 VST3 reference processor preserved exact sidechain PCM across two block partitions at each of 44.1 and 48 kHz after reprepare. The shared Debug CRT and process I/O probes recorded no activity during those calls. The result covers the reference processor, with DAW scheduling and device output measured separately.

The macOS AU replay passed with distinct saved WAV start frames for the program and detector. The reference verifier can now reconstruct the input crops from a supplied OSTFP and recheck a saved route observation and PCM capture offline. [Saved WAV result](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47810291366/job/146598630208)

The AU reference capture from macOS was downloaded and rechecked on Windows. The separate host checker uses the same reopen argument order as the CLAP adapter. It checks the unmodified input OSTFP, device, port, source crops and PCM, and can recheck the recorded result offline. [AU capture artifact](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47811280069/artifacts/16056556104)

The separate native AU host-run receipt also passed offline verification on Windows. A saved-gain comparison now exercises the same TypeScript and Python writer used by the CLAP reference, preserving the AU state and source crops. [Native host-run artifact](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47812604346/artifacts/16055952336)

The saved-gain verifier checks the edit and original reopen together offline. With a simulated AU probe on Windows, it rejected a different TypeScript candidate and an edited capture substituted for the original reopen. [AU saved-gain verification](../examples/sdk/tools-editing/README.md#check-an-au-auxiliary-input)

TypeScript and Python expose the saved sidechain controls by connection ID. The CLAP reference uses the shared result for tap, gain and mute-follow. The AU evidence checker uses it for the saved detector feed. [Saved sidechain controls](../sdk/API_REFERENCE.md#read-saved-sidechain-controls)

Hosts can also list the saved routes by device ID in Production order, including disabled rows. The CLAP replay and AU reopen adapter use this query to find the detector connection on the selected device. [Find sidechains on a device](../sdk/API_REFERENCE.md#read-saved-sidechain-controls)

The native macOS AU gain edit and both reopen captures passed the standalone Windows verification. The TypeScript and Python candidates had the same member bytes and only the selected gain and its Production digest changed. [Native AU saved-gain artifact](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47814767167/artifacts/16057582836)

The optional local PCM16 MCP server exposes the installed standalone compressor and returns the new WAV name and processing metadata. Windows stdio verification matched the complete output of the direct CLI across different block sizes and verified that older libraries omit the operation. [Local PCM16 compressor tool](../sdk/portable-dsp/README.md#compress-wav-over-mcp)

The standalone Portable DSP sidechain WAV tools accept detector gain before linked peak detection. CLI, MCP and saved-measurement replay share the setting. Windows tests cover attenuation, unclipped packed PCM24 detector boost, and replay with threshold and ratio automation.

[Shared detector acceptance](SDK_ADOPTION.md#share-a-saved-detector-between-vst3-and-clap)

Standalone WAV sidechain events may share a frame when they change different controls. The WAV adapter merges them before calling the native compressor. It rejects repeated changes to the same control in one frame and preserves the number of input events in the measurement report.

The standalone sidechain curve check validates synchronized WAV inputs and the automation schedule without rendering. The CLI needs no native library. The read-only MCP operation returns the same frame range and original versus distinct event counts.

The read-only CLI and MCP curve checker can return a merged curve plan with one entry per changed frame. It preserves the declared dB values and omitted parameters. The Windows reference passed the returned plan back to the renderer and verified byte-identical output.

The read-only sidechain curve checker can report SHA-256 for both source WAVs and for the original curve plan serialized as compact UTF-8 JSON with sorted object keys. The Windows tests check independent digest calculation, changes to either input and rejection of a WAV modified during inspection.

Standalone sidechain curve rendering can require the inputIdentities from the read-only check. CLI and MCP verify the checked WAVs and original curve before rendering and check the WAV file stamps before publishing a new output. Windows tests cover stale inputs and a detector modified before publication.

The standalone WAV sidechain curve can change detector gain at an absolute frame alongside threshold and ratio. Old events keep the previous detector gain. Windows checks cover a packed PCM24 stereo detector, gain replacement and hold, and exact CLI, MCP and saved-measurement replay.

Standalone WAV sidechain automation accepts events that update only the controls that change. Each absolute frame requires at least one of threshold, ratio or detector gain. Existing explicit events and sparse events produce identical WAVs when the effective values are the same.

The workflow client can pass the compressed artifact to the independent local inspector. It aligns the original and processed windows and returns per-channel peak and RMS values. Windows verification independently checked the values against decoded PCM and covered a short last window and empty output. [Measured comparison](../sdk/portable-dsp/README.md#measure-wav-compression)

The standalone C++ library also applies zero-lookahead sample-peak limiting to interleaved or planar Float32 buffers. Its shared gain and release carry across valid blocks. Windows native and installed-consumer tests cover the sample ceiling, different block layouts, reset and rejected blocks. [Standalone limiter and settings](../sdk/portable-dsp/README.md#sample-peak-limiter)

Both SDKs map nondecreasing Core 5.4.0 or 6.0.0 Source Ticks to reduced exact frame fractions and nearest-even sample indices. They use saved step-tempo BPM tokens and the same integration as native audio phase. Windows verified fractional BPM, half-frame ties, and identical Portable DSP audition output across language bindings. [Source-frame API](../sdk/API_REFERENCE.md#map-core-source-ticks-to-sample-frames)

The distribution runner selects the installed SDK Source Frame contract in both languages. The cases include nonzero positions in Core 5.4, exact decimal BPM across a tempo change in Core 6.0, ties, and invalid clocks or limits.

The shared source-frame cases exercise all four bindings with the same Core bytes. The tests compare exact fractions in the common range, refusal when a native fraction component exceeds 64 bits, and refusal when a rounded position exceeds the safe-integer range in TypeScript and Python. [Shared cases](../../../../sdk/fixtures/core-source-frame-interop.json)

The standalone C++ hard clip applies drive, a symmetric wet ceiling and a dry/wet blend to Float32 buffers. The operation accepts interleaved and planar buffers, keeps no stream state and rejects non-finite samples before writing. Windows tests cover exact thresholds, partitioning and an installed consumer. [Standalone hard clip](../sdk/portable-dsp/README.md#standalone-hard-clip)

The standalone C++ tanh saturator uses the same controls and buffer contract with an independent soft transfer. Windows tests cover the transfer values, exact same-build block partition behavior and installed C++ use. [Standalone tanh saturation](../sdk/portable-dsp/README.md#standalone-tanh-saturation)

The standalone C++ library supports positive lookahead with a caller-supplied memory budget and bounded end-of-stream draining. Windows tests cover the delayed prefix, the tail, block partitions, invalid inputs and reset. Plugin latency reporting is unverified. [Lookahead example](../sdk/portable-dsp/README.md#standalone-limiter-lookahead)

The optional C ABI exposes the independent limiter for interleaved buffers. An installed C consumer checks the zero-lookahead configuration, latency for positive lookahead, draining and reset. Windows DLL verification confirmed three additional exports and all 26 previous ABI version 1 exports. [Limiter through C](../sdk/portable-dsp/README.md#c-abi-sample-peak-limiter)

The standalone Python example uses the same installed library via ctypes. Windows tests check release across successive buffers, reset, late numerical errors, and an older version-1 library without the limiter functions. [Python limiter example](../sdk/portable-dsp/README.md#python-sample-peak-limiter)

The standalone Python example can also report startup latency and drain the tail through caller-owned Float32 buffers. Windows tests cover the partial tail, reset, invalid capacities, and a previous ABI 1 library that still supports zero lookahead. [Python lookahead example](../sdk/portable-dsp/README.md#python-limiter-lookahead)

The WAV limiter applies the ceiling after PCM16 quantization as well. Windows verified a fractional PCM16 ceiling at −1 dBFS, identical outputs across block sizes, empty and truncated inputs, and existing file protection. [WAV command and descriptor](../sdk/portable-dsp/README.md#limit-peak-in-pcm16-wav)

The optional WAV lookahead command removes the native startup delay and uses the drained samples to keep the original duration. Windows verified exact equality across block sizes, short inputs and a selected ceiling that survives PCM16 quantization. Its JSON descriptor lists the positive frame count and required history byte budget. [Compensated WAV command](../sdk/portable-dsp/README.md#limit-wav-lookahead)

The optional local MCP server discovers the WAV limiter on libraries exporting its C ABI. Windows verified identical output bytes with the direct CLI and absence of the tool with older libraries. [MCP arguments and result](../sdk/portable-dsp/README.md#limit-wav-over-mcp)

The local MCP server discovers the compensated WAV lookahead tool separately. Windows verified CLI and MCP artifact byte equality, invalid memory-budget and destination handling, and discovery differences on libraries with and without lookahead. [MCP lookahead call and result](../sdk/portable-dsp/README.md#limit-wav-lookahead-over-mcp)

The optional independent CLAP limiter reports its configured lookahead through the CLAP latency extension. The Windows host test checked 48 and 45 frames at the two sample rates, audio alignment, and reactivation. The independent validator passed all applicable checks for this fixed-settings preview. Production DAW latency compensation remains unverified. [CLAP latency and source](../sdk/portable-dsp/README.md#clap-lookahead-limiter)

The CLAP host regression compares the lookahead limiter's exact stereo output across regular and irregular block lengths, including in-place buffers and both activation sample rates.

The x86-64 adapter scopes subnormal flushing to audio processing. The Windows host verifies the original thread state after successful and rejected blocks. The underlying independently usable Portable DSP limiter retains its existing numerical contract.

The standalone C++ instrument primitive renders one sine voice from block-relative note events into interleaved or planar Float32. Windows verified event ordering, attack and release across blocks, independent note IDs and matching outputs when switching layouts. [SineVoice API and runnable example](../sdk/portable-dsp/README.md#standalone-sine-voice)

The installed-library C++ consumer demonstrates a stereo instrument sent to direct and delayed paths with independent gains. The application sums the paths and verifies equal Float32 output across block partitions. [Instrument and effect routing](../sdk/portable-dsp/README.md#mix-a-voice-with-delay)

The independent sine voice and voice pool can retune a held note at a sample frame while continuing the oscillator phase and envelope. Windows verified independent voice routing, block-partition equality, and samples from an installed C++ consumer. [Sine note frequency](../sdk/portable-dsp/README.md#standalone-sine-note-frequency)

The Portable DSP source ZIP can be staged by itself from committed sources. The archive carries its source commit, member checksums, build instructions, MIT license and optional adapters. Windows extracted it outside the checkout and built the library and independent C++ and C consumers. [Standalone build and packaging instructions](../sdk/portable-dsp/README.md)

The installed Portable DSP CMake package exposes Core and optional C ABI components and diagnoses missing required components at configuration time.

The Portable DSP C ABI install provides pkg-config metadata for non-CMake clients. The module reports the C ABI version and can locate headers and link libraries from prefix-relative install layouts.

The loaded Portable DSP C ABI can enumerate processor, layout, designer and event capability IDs through `portable_dsp_c_capability_id`. A dynamic client keeps symbol checks for older ABI 1 libraries and treats support for newer event kinds as unknown when discovery is unavailable.

The sine WAV CLI and local MCP examples read the instrument family and event IDs to advertise per-note choke, gain and frequency. Older ABI 1 libraries without enumeration use their existing isolated audio probes.

On Apple platforms the Portable DSP shared library derives its exported C symbols from the public header at CMake configuration time. The installed-library checks still resolve every public declaration against the built binary.

The Portable DSP C ABI can render the single sine voice and voice pool directly to separate Float32 channel buffers. Both entry points retain the same handle state and event timing as interleaved rendering and advertise distinct layout capability IDs.

The Portable DSP C ABI fixed delay accepts separate Float32 input and output channels through the `delay-planar` capability. A channel may share its exact input and output buffer. Planar and interleaved calls share the same delay history.

The standalone Python `FixedDelay` example exposes `supports_planar` and borrows per-channel Float32 buffers through `process_planar`. Its interleaved path also runs on older ABI 1 libraries.

The Portable DSP C ABI compressor accepts separate Float32 channel buffers through `compressor-planar`. Planar and interleaved calls share the linked detector state, and both layouts preserve output and the envelope on invalid audio.

The standalone Python `Compressor` example borrows separate Float32 channel buffers through `process_planar` and reports their availability through `supports_planar`. Older compressor libraries can still process interleaved audio through `process`.

Portable DSP can process the C sample-peak limiter with separate Float32 channels and drain its lookahead tail into channel planes in both C and C++. The interleaved and planar layouts share pending output, latency and the reset requirement after a drain writes frames.

The standalone Python limiter examples borrow Float32 channel buffers through `process_planar`. `LookaheadSamplePeakLimiter.drain_planar` reports frames written, and older ABI 1 lookahead libraries retain the existing interleaved `process` and `drain` methods.

Portable DSP C ABI low-pass, biquad and FIR filters accept separate Float32 channels and retain their channel histories across layouts. The biquad and FIR distinguish invalid routing from numerical failure for planar calls.

The standalone Python `OnePoleLowPass`, `Biquad` and `Fir` wrappers borrow separate Float32 channel buffers through `process_planar` and report whether the installed library supports it. Older ABI 1 libraries retain interleaved `process`.

The standalone Python planar chain runs low-pass and lookahead limiting on shared left and right buffers. It compensates startup latency and writes the pending tail to produce the input frame count, including clips shorter than the lookahead.

The standalone C++ low-pass can change cutoff between processing calls without reallocating or losing channel history. Its test matches interleaved and planar processing with different block partitions, checks rejection of invalid cutoffs, and confirms that reset keeps the new cutoff. [Cutoff change example](../sdk/portable-dsp/README.md#change-the-low-pass-cutoff-while-processing-a-stream)

C and Python consumers can retune the same prepared low-pass stream when ABI 1 advertises the optional capability. The Python test also exercises an older library that retains fixed-cutoff filtering. [C and Python cutoff change](../sdk/portable-dsp/README.md#change-the-cutoff-through-c-and-python)

The standalone WAV tool changes the cutoff at an exact input frame and keeps filter history through the boundary. The Windows comparison checks PCM16 across block sizes and CLI/MCP, plus packed PCM24 at frame zero. The local MCP server advertises retuning only when the native entry point is present. [WAV cutoff change](../sdk/portable-dsp/README.md#change-the-low-pass-cutoff-at-a-wav-frame)

A JSON cutoff plan can carry multiple changes in strictly increasing source frame order. Windows verified history across three changes even when they share one input block, and byte-identical CLI and MCP output from the same plan. Duplicate or out-of-range frames prevent publication. [Schedule WAV cutoff changes](../sdk/portable-dsp/README.md#schedule-cutoff-changes-in-a-wav)

The standalone cutoff plan example plots measured peak and RMS levels on both sides of the processing step and marks the exact change frames. On Windows, different rendering block lengths produced the same SVG. [Measure a cutoff plan](../sdk/portable-dsp/README.md#measure-a-cutoff-plan-and-plot-the-result)

The installed C++ example also composes planar low-pass and lookahead limiting. It uses host-owned buffers, drains the limiter’s pending output, and matches the frame-aligned interleaved reference across block sizes.

The standalone C++ API exposes typed preparation descriptors for low-pass cutoff and sample-peak limiter ceiling, release and lookahead. The preparation code uses those numeric bounds and also checks the stream configuration and memory limits.

The installed C++ planar chain example also displays those typed range descriptors for a host-selected sample rate before preparing any audio processors.

The C++ limiter can query its budget-constrained maximum lookahead for a selected stream without allocating. The same bound is used when preparing the processor.

The optional C ABI 1 capability `sample-peak-limiter-lookahead-budget` exposes the same allocation-free limit query to C hosts.

Standalone Python exposes the same lookahead budget query. A missing optional ABI 1 symbol produces `None`; a present query can return zero if positive lookahead is unavailable.

The planar WAV chain supports a caller-selected lookahead and history budget, with latency compensation and native-budget validation before publishing the output file.

The independent comparison client can forward the selected lookahead and history budget before measuring the resulting WAV, using either windowed comparison or a whole-file summary.

The standalone planar WAV CLI and Python example can validate a source and report its lookahead limit under a selected history budget without rendering. The result distinguishes an unavailable native query from a zero-frame limit.

The optional local MCP adapter lists the WAV budget preflight as a read-only tool when the planar renderer is available. It accepts a source name from the configured audio directory and returns the same structured report as the CLI.

With explicit lookahead or history settings, the comparison client calls the MCP budget preflight before requesting a render. If the native query is unavailable, renderer preparation still checks the budget.

The WAV budget preflight validates the raw PCM payload in bounded blocks. The renderer shares frame-length and 24-in-32 zero-padding checks before converting frames to floating point.

The planar WAV comparison checks local file identity, size and timestamps before rendering, after rendering and after inspection. An observed source change causes the client to discard the comparison result.

The standalone planar WAV example feeds mono or stereo PCM through the low-pass and limiter in blocks. It preserves the input sample rate, channel count and duration. Its sample ceiling is configurable from −120 to 0 dBFS and defaults to −6 dBFS.

The planar WAV example reports the actual written peak for each channel as a linear fraction of integer PCM full scale. Empty inputs yield zero for every channel.

The optional local MCP adapter uses the same planar WAV descriptor and renderer as the CLI. Discovery requires the planar low-pass, planar lookahead limiter and planar drain functions. The result names the new WAV and includes its written sample peaks in channel order.

The example MCP client compares the planar chain's saved WAV with its input through a separate analysis server and checks measured channel peaks against the processing receipt.

The comparison client divides large ranges using the window limit advertised by the inspection server. It validates that the returned windows cover the requested frames in order and combines them into a single report.

The planar comparison client can optionally return whole-file peak and RMS for each channel without including a table of windows.

The installed-library C++ chord example gives three monophonic voices distinct note IDs and release times. The application sums their stereo outputs, checks silence after the last release, and verifies equal output across block partitions. [Independent voice composition](../sdk/portable-dsp/README.md#mix-three-instrument-voices)

The same C++ chord example feeds ordered note events to the voice pool in one block and in 8- and 17-frame blocks. It compares each result with the separate-voice mix.

The installed C++ chord example can also write a playable stereo PCM16 WAV to an unused path. The test reads it independently, checks note and envelope positions, verifies silence after the release, and checks that a repeat request preserves the file.

The same chord example accepts packed PCM24. The regression confirms the same event timing and frame count at both widths and verifies a nonzero PCM24 sample that rounds to zero in PCM16.

The independent C++ and C ABI chord renderers agreed within one PCM code at every stereo frame in both PCM16 and PCM24 on Windows. The Linux, macOS and Windows source ZIP jobs include this comparison.

The expressive chord example halves the middle note's linear gain at frame 8192 and retunes it from E4 to F4 at frame 8224. The Windows comparison checked both PCM widths across different block boundaries and tested continuous phase at the retune against an independent calculation.

The source ZIP jobs require both the chord WAV and the WAV tool regression to be registered in the separate installed-library consumer on Linux, macOS and Windows.

The C++ `SineVoicePool` allocates notes into a prepared capacity. The app chooses event and storage budgets. Slots remain occupied during release. The caller can keep strict block rejection or drop only unadmitted note-ons and read their count. Windows verified both policies, reuse, retrigger, planar output and exact equality with independent voice composition. [Voice allocation API](../sdk/portable-dsp/README.md#sine-voice-pool)

The C ABI 1 pool uses the existing sine event layout for interleaved Float32. The installed C example checks voice exhaustion, release-boundary reuse, budget refusal and reset. The Windows DLL preserves all prior ABI 1 exports. [C voice pool](../sdk/portable-dsp/README.md#c-abi-sine-voice-pool)

The optional Python ctypes example exposes the same pool using the existing sine event type. Windows checked the older single-voice DLL feature boundary, parallel notes, release-boundary reuse and atomic rejection. [Python voice pool](../sdk/portable-dsp/README.md#python-sine-voice-pool)

The standalone renderer accepts overlapping note events in the same absolute-frame JSON program. Windows verified exact PCM across block sizes and atomic publication even when a later block exceeds capacity. [Polyphonic WAV example](../sdk/portable-dsp/README.md#render-sine-voice-pool-wav)

The optional local MCP adapter advertises the pool as its own tool based on the installed C library. Windows verified byte equality with the CLI and omitted discovery with an earlier single-voice DLL. [Polyphonic WAV over MCP](../sdk/portable-dsp/README.md#render-sine-voice-pool-over-mcp)

The Python WAV example also composes the optional sine voice and fixed delay from the C ABI. It sums the two paths before a single PCM16 quantization, reports the routing parameters and keeps the declared program duration. [Standalone instrument send to PCM16](../sdk/portable-dsp/README.md#render-sine-delay-send-wav)

The local stdio adapter exposes the combined renderer as a distinct tool with one inline program and bounded send settings. The Windows probe confirmed descriptor validation, CLI byte identity, and absence on older libraries without voice exports. [Composed rendering over MCP](../sdk/portable-dsp/README.md#mix-sine-delay-send-over-mcp)

The optional C ABI exposes the same instrument for interleaved Float32. The installed C consumer verified preallocated event capacity, note timing, reset and whole-block rejection. Windows retained all 29 previous ABI 1 exports and added four voice functions. [Instrument C ABI](../sdk/portable-dsp/README.md#c-abi-sine-voice)

The optional standalone Python example renders the installed instrument through ctypes. Windows verified split-note playback, invalid-event rollback, parameter bounds and detection of an earlier ABI 1 library without voice exports. [Python instrument example](../sdk/portable-dsp/README.md#python-sine-voice)

A standalone PCM16 WAV command reads a JSON program with absolute sample-frame note events and exposes its input and output description without loading a library. Windows verified byte equality across block partitions, strict program validation and no partial output. [JSON program and WAV command](../sdk/portable-dsp/README.md#sine-voice-program-wav)

The optional local MCP adapter accepts the same program inline when the library exports the instrument API. Windows verified byte equality with direct rendering and that two earlier ABI 1 libraries do not advertise the tool. [Note programs over MCP](../sdk/portable-dsp/README.md#sine-voice-program-over-mcp)

The standalone MCP client can hand the rendered basename to an independent WAV inspector, returning measured per-channel peak, peak position and RMS windows alongside instrument metadata. [Render and inspect a note program](../sdk/portable-dsp/README.md#inspect-sine-voice-over-mcp)

The optional independent CLAP sine module accepts MIDI 1.0 Note On and Note Off and uses the planar Portable DSP output. The Windows host and independent validator checked sample-rate handling, MIDI event timing and stereo rendering. Production DAW integration remains unverified. [CLAP sine instrument](../sdk/portable-dsp/README.md#clap-sine-instrument)

The instrument exposes a global linear output gain. The host can automate at sample offsets or set the next block's value through parameter flush. Windows verified gain ordering and a separate CLAP state record, including short reads/writes, fresh instance recall, rejection of malformed input and recall during audio automation. Production-host integration remains open.

The separate eight-voice CLAP instrument uses the installed pool and drops only new notes beyond capacity. Windows verified sounding overlap, individual releases, the ninth-note limit and gain-state recall. [Polyphonic CLAP preview](../sdk/portable-dsp/README.md#clap-polyphonic-sine-instrument)

The optional timing probe compares the installed DSP directly with the CLAP module using 256-frame buffers. It reports elapsed-time percentiles and counts over the buffer period. Occasional calls in the Windows reference host exceeded that period. [Recorded workload and timing probe](../sdk/portable-dsp/README.md#measure-polyphonic-clap)

## AI connection for OSTF clients

The [candidate validation contract](../examples/sdk/generation-validation/README.md#validation) stabilizes seven local diagnostic categories for inspected Generation Exchange 1.1.0 evidence. Cross-language replay covers source tag sdk-v1.1.27 and develop. Inspection completeness, adoption and generator behavior remain separate.

The [AI connection draft](../spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md) defines authorization, scoped submission, disconnection, cancellation and reconnection for DAWs and extensions. TypeScript/JavaScript and Python provide the manager and a Generation Exchange 1.1 adapter for an inspected Submit. A write-ahead journal and a read-only provider lookup support recovery after restarting the client. Both bindings check authorization before reading and again before returning the receipt. The JavaScript SQLite example verifies a fresh grant, revocation, and provider, score scope and requester isolation over loopback HTTP. Live provider authentication and native DAW integration remain open. [API and example](../sdk/API_REFERENCE.md#resume-an-ai-job-after-restarting-the-client)

The JavaScript reference transport also carries status and cancellation. It rechecks the grant at the synchronous SQLite write boundary, and verifies that only a worker update confirms a requested cancellation. This milestone adds integration evidence for the existing public SDK calls. [Reference transport sequence](../../../../examples/sdk/daw-extensions/README.md#check-and-cancel-the-recovered-job)

The TypeScript/JavaScript and Python job snapshots expose the recorded cancellation flag. Both restart examples drop the reply after the SQLite commit and recover the flag through status without a second cancellation. [Recovery sequence](../../../../examples/sdk/daw-extensions/README.md#recover-after-losing-the-cancellation-reply)

## OSTF interoperability for DAW extensions

The [external file and shared session draft](../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md#external-session) is implemented as an in-process manager in TypeScript/JavaScript and Python. [Reference examples](../../../../examples/sdk/daw-extensions/README.md#manage-an-external-session) exercise separate grants, scoped synchronization, stale proposals, Undo/Redo, a conflicting write from another SQLite connection and export to a standalone Core file. The JavaScript IPC example connects two independent participants and verifies channel-bound subscriptions, rejection of stale replies and explicit reconnect to a fresh session. The caller supplies format-aware projectors, operation handlers, authenticated transport and a conditional writer. Cross-product transport, native DAW bindings and safe replacement of ordinary OSTF files are open. [Process diagram](../../../../examples/sdk/daw-extensions/README.md#connect-independent-participants)

In the JavaScript restart example an independent manager process opens the exact SQLite score saved by its predecessor. The new session excludes unsaved edits and rejects the old subscriptions. The reference checks recovery of the score bytes and starts a new session revision sequence. [Restart diagram](../../../../examples/sdk/daw-extensions/README.md#reopen-a-saved-score-after-restarting-the-manager)

The same example verifies that a stale manager cannot overwrite a SQLite checkpoint updated by independent managers, including when the competing writes restore the original bytes. The local working edit and the newer durable revision are retained. [Save conflict diagram](../../../../examples/sdk/daw-extensions/README.md#detect-a-save-conflict-between-managers)

The JavaScript and Python SQLite adapters can store an operation receipt atomically with a conditional save. Tests in both bindings check exact replay, rejection of mismatched input under the same committed operation ID, and rollback when receipt creation fails. The JavaScript example drops a committed write response and recovers the original revision with a read-only receipt lookup. [Save receipt diagram](../../../../examples/sdk/daw-extensions/README.md#confirm-a-save-when-the-reply-is-lost)

The cross-language sample reads receipts created by each binding from the same SQLite file and verifies exact replay in both directions without moving the current storage revision. [Cross-language diagram](../../../../examples/sdk/daw-extensions/README.md#read-receipts-across-javascript-and-python)

Both SQLite bindings accept a retained exact byte identity for receipt lookup. The JavaScript experiment terminates the manager before and after a standalone Core or an audio-bearing OSTFP Save commits. An independent process reads the original receipt, distinguishes its absence from another writer saving identical bytes, and reopens the current package with the original WAV. [Interrupted save diagram](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-after-the-ostfp-manager-stops)

With `--python`, each SDK writes the audio-bearing OSTFP journal and stops in a separate run. Independent JavaScript and Python readers agree on all eight recovery reports, including the original receipt and current archive and WAV identities. [Recovery exercise](../../../../examples/sdk/daw-extensions/README.md#recover-a-save-after-the-manager-stops)

Both bindings explicitly replay the separately retained OSTFP proposal. The examples cover a conditional commit, an existing receipt, a conflict, a missing ZIP and a different valid ZIP. Both bindings preserve the checkpoint on missing or mismatched bytes. All five reports agree on the current archive and WAV identities. [Replay diagram](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#retry-with-the-retained-ostfp)

Two separately journaled saves can propose identical ZIP bytes from one revision. Both replay orders confirm only the operation that commits, leaving the second operation in conflict. The Python option exercises it as both the successful and conflicting replayer. [Replay diagram](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#retry-with-the-retained-ostfp)

The [DAW extension draft](../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md) specifies optional file import, project read, committed revision sync and edit proposals for instruments, effects and other extensions. The [read and sync reference example](../../../../examples/sdk/daw-extensions/README.md) uses existing TypeScript Project Sync and lyric-window APIs to verify separate authorized views, commit/Undo, stale replies and revocation in one process. Dedicated bindings for VST3 and M4L and host edit transactions remain open.

## OSTF Tools Project Sync

The [Project Sync specification](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md) defines automatic snapshot refresh outside a Tool window. TypeScript and Python provide in-process scoped subscriptions, revision checks and a Tool client that rejects delayed replies and hides an invalidated view. Two native Windows fixture instances verified notification, snapshot capture and Undo over the draft ABI. Independent DAW integration remains open.

The Windows fixture also verifies replacement of a read grant while the host has a queued notice for the previous attachment. The old source rejects capture and the new Tool view follows the new project's section revisions. [Native sequence and test](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#verify-a-queued-notice-across-a-subscription-change)

TypeScript/JavaScript and Python provide a host operation to replace an active Project Sync subscription. External session managers can replace the authorized edit handlers in the same operation. The SQLite examples verify replacement and rejection of old reads, notices and edit proposals across save, reopen and Undo. [Grant replacement example](../../../../examples/sdk/daw-extensions/README.md#replace-the-read-and-edit-grant)

The JavaScript IPC reference also reassigns the subscription while the participant's process remains connected. It verifies that other channels cannot use the replacement and that the client rejects a delayed old-scope reply after Undo. [Independent participant example](../../../../examples/sdk/daw-extensions/README.md#connect-independent-participants)

The Windows reference obtains a scale edit from the shared VST3 proposal interface and rejects a stale reapplication. Two live fixture components read the views derived from the Core edit saved to SQLite and its saved Undo. One Tool keeps the selected note after its grant is narrowed, while the other follows the saved harmony and its restoration. [Saved edit and Undo diagram](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-views-from-a-saved-edit-and-undo)

The same Windows exercise runs against an OSTFP containing a bound WAV and Production Session. It verifies the saved Score and Production hashes, preserves the audio member and production settings, and restores the original ZIP on Undo. With the optional Python reference host, both hosts obtain the same native proposal, produce identical saved member bytes and undo their separate SQLite saves. [OSTFP run](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-views-from-a-saved-edit-and-undo)

With a competing SQLite write, the OSTFP reference checks that failed Save, retry and an attempted save of local Undo preserve the newer checkpoint. Only the local Redo and Undo operations advance the Project Sync revision. The conflict and notice assertions exercise the JavaScript host-side SDK.

The JavaScript and Python external session managers can explicitly load a verified stored artifact at a clean session revision. Their SQLite examples verify refusal while unsaved, no-op reload of identical bytes, unchanged subscribers on a failed projection, and the next conditional save against the new baseline. [Reload example](../../../../examples/sdk/daw-extensions/README.md#reload-an-externally-saved-score)

The TypeScript/JavaScript session checks exact artifact equality without copying either complete archive. It compares owned snapshots in chunks of up to 64 KiB for reloads and for edits that would leave the artifact unchanged. Python compares its immutable bytes directly.

The JavaScript and Python audio-bearing OSTFP references carry the SQLite storage revision forward from the accepted reload. Both exercise a successful Save, a byte-identical reload at a newer storage revision, and a later competing write. ZIP member names and contents match across bindings for the saved, local unsaved and competing packages. [OSTFP storage revision test](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#reload-an-ostfp-and-carry-its-storage-revision-forward)

Both references recover the first post-reload Save receipt through an independent SQLite connection after a later commit stores a different title. Receipt recovery preserves the newer stored package, and subscribers see its title after an explicit reload. [Save receipt sequence](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-a-save-response-after-reload)

Both references exercise retry after view projection fails. The project revision, subscribed view and conditional-save token stay at the prior baseline until a reload succeeds. [OSTFP storage revision test](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#reload-an-ostfp-and-carry-its-storage-revision-forward)

Both references verify that identical bytes saved under a different operation ID do not confirm an operation that never reached SQLite. Replay reports a conflict, and Undo publishes a new project revision subject to the existing reload guard. [Save receipt sequence](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-a-save-response-after-reload)

An explicit manager-confirmed discard and reload can replace the reviewed unsaved revision in both bindings. The audio-bearing OSTFP reference verifies retained subscriptions, cleared history and conditional Save from the resulting storage token. [Discard and reload example](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

The Windows VST3 fixture uses scoped OSTFP snapshots before and after discard and reload. Both instances reject stale replies. When the note grant is replaced with sections, the reference host drops a notice queued on the old attachment and the SDK client rejects the old snapshot. The title subscription stays active. The next edit refreshes both Tools once, and saving causes no new view capture. [Native VST3 verification](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

After reopening the saved OSTFP, the reference reattaches the section Tool to a fresh session at revision 1. The queued revision-9 notice from the old session is discarded and the first Tool stays on its original connection. [Native VST3 verification](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

The C++ reference host uses one notice router per Tool. It rejects another Tool's token, preserves the earlier attachment token after a refused change, and drops notices from retired attachments. [Reference host helper](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

The Windows fixture attaches a third Tool to a separate OSTFP session. Both sessions reject notices from the other project. Each Tool captures again only on a notice for its own attachment. [Separate-project test](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

Both OSTFP sessions produce two edit revisions. The Windows fixture delivers mixed newer, older, duplicate, foreign and retired notices and verifies one capture of each Tool's latest revision. The JavaScript client rejects stale or foreign snapshots while waiting for that revision. [Mixed-notice test](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

One Windows source is held at revision 2 while its Tool requests revision 3. The unrelated Tool can refresh, and when the delayed source catches up, its Tool reads revision 3 without a second revision-3 notice. [Lagging source test](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

The native probe then detaches while awaiting revision 4 and binds the same Tool to a new title subscription at revision 1. Its previous source cannot deliver a new capture, and the SDK client rejects the retired session's delayed view. [Pending-read reconnect test](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

The native Tool also receives the replacement subscription's first edit and captures its revision 2 once. A delayed notice from the previous session and a duplicate notice for the new revision do not cause extra captures. [First edit after reconnect](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

The Windows probe collects identical scale proposals from the same Tool before and after a grant replacement at project revision 1. A rejected proposal from the revoked subscription leaves storage and notices intact. The host accepts and saves the replacement proposal, preserving the WAV and the original checkpoint. [Proposal after reconnect](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

Both host bindings process identical proposals from retired, read-only and writable native attachments. The read-only proposal cannot apply before or after grant replacement. Only the proposal acquired on the writable subscription is saved. Both bindings reject replay, agree on every saved OSTFP member and restore the original ZIP on saved Undo. [Undo and replay check](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

Both bindings also reject a pending proposal after a host title edit advances the revision under the same writable subscription. A new VST3 request against the current score yields identical proposal bytes. Applying that fresh reply preserves the saved title. Two saved Undos restore the title-only ZIP and the original ZIP in order.

After restoring the exact original ZIP, the never-applied revision-1 proposal stays stale. Both bindings restore the two checkpoints with Redo and verify their scoped title and harmony views and exact saved bytes.

An independent SQLite writer then wins a Save while a redone scale remains unsaved. Both hosts reject Save and retry, keep the local bytes and views, and match every member of the winning OSTFP. [Redo conflict diagram](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

The confirmed discard and reload adopts the winning storage token, preserves subscriptions and clears prior history. A fresh native proposal saves in both bindings, and saved Undo restores the winning ZIP byte for byte.

Two Windows VST3 fixture instances replay the JavaScript and Python hosts' notifications and scoped views separately. The forty-four stages agree across SDKs. Each instance captures once per committed edit, reload, Undo or Redo. Rejected operations and Saves require no capture.

A second replay delivers the scale-edit notice before the queued reload notice and repeats both. Each instance obtains its own revision-11 view once and skips the intermediate revision.

When only the harmony view is behind, the title Tool still obtains revision 11. The harmony Tool keeps revision 11 pending despite an older notice, then captures once when its source catches up without another notice.

The native replay also revokes the pending harmony attachment. Both SDK hosts issue a replacement sections grant at the same revision and reject reads under the retired grant. The native Tool reads the recorded sections view at attachment and after Undo. The existing title Tool keeps following the project on its original grant.

During conflict recovery, both SDK examples reject an uncommitted VST3 scale proposal after its edit grant is replaced by a read-only sections grant at the same revision. The old handler is never called. The hosts retain their working and saved artifacts and emit no notice.

If an unknown read scope causes replacement to fail, both examples keep the original grant. The pending VST3 edit saves once through that grant, a duplicate is rejected, and Undo restores the stored OSTFP exactly.

The native replay retains the Tool attachments after the rejected scope replacement. They capture one view for the next committed edit and one for Undo, with no capture for the rejected switch or either Save.

When Undo at revision 14 is delivered before the revision-13 edit notice, the Tools capture revision 14 once even though its view matches revision 12. Delayed revision-13 notices cause no further capture.

The Windows Tools also refuse a delayed revision-13 snapshot and a revision-13 response containing the restored payload. The minimum stays at 14 until a correctly labeled authorized snapshot arrives.

The JavaScript and Python SDK clients run the same stale-reply checks directly for title, harmony and sections. A revision-14 reply from another subscription is also refused. The pending refresh clears when the client accepts its own revision-14 view.

Both hosts reject a never-applied revision-12 VST3 proposal after Undo restores the exact same OSTFP at revision 14. A fresh proposal on the unchanged grant saves at revision 15 and a subsequent Undo restores the external ZIP exactly.

If preparing that edit omits a required view, both hosts preserve the project, stored package and all current views. Retrying the same proposal ID at the same base revision commits once when every view is available.

The native replay captures no view on the failed projection or on either Save. Both fixture Tools capture once at the successful edit at revision 15 and once at Undo revision 16.

Before publishing the prepared retry candidate, the JavaScript example checks an asynchronous in-flight edit and Python checks reentry into its synchronous handler. Read returns only the committed revision, while another edit, Save, grant replacement and Undo are refused until publication completes.

Both hosts also fail view projection during Undo and Redo. The failed operation preserves history, views and storage, and each retry saves the exact earlier package. [View publication and retry](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#retry-when-an-authorized-view-cannot-be-generated)

The Windows replay verifies no capture on either failed restoration or on its Save. Each Tool captures one view on the successful Undo and Redo retries and the subsequent Undo.

Both hosts preserve the pending scale Redo after a failed VST3 velocity edit. A successful velocity edit from the same restored ZIP clears the old Redo history. The velocity change saves in both hosts, preserves the WAV and can be undone.

In the nine-stage replay of the new history branch, one native Tool reads the title and one reads the selected note. Failed edit, rejected Redo and Save cause no reads. The note view shows velocity 90 at revision 21 and 100 after Undo at revision 22.

An independent Node host opens the saved velocity edit directly from SQLite. It verifies the package and resolved WAV identities, starts both views at revision 1, and rejects read requests and notices from the saving host's subscriptions.

The two SDKs also reopen each other's saved velocity edit in independent processes. Title, selected note, ZIP and WAV identities and the saved SQLite revision agree across both handoffs.

The Windows probe replays the two independent reader views at revision 1. It drops a queued revision-21 notice before and after the first capture on each new attachment.

Each reopened host then makes a local title edit at revision 2. The title view changes, the note stays at velocity 90, and the WAV and saved SQLite checkpoint stay unchanged. The native tools capture revision 2 once each on the new attachment.

In a separate save path, the reopened host conditionally saves the title edit against the velocity checkpoint. Both original hosts reject a stale Save after a local Undo. An independent reader confirms the saved title, note and unchanged WAV.

The original hosts then explicitly discard the unsaved Undo, retain both scoped subscriptions, and adopt the new storage revision. A later title edit saves against that revision in both SDKs. Independent reads and member comparisons confirm the resumed title, velocity and WAV.

The Windows replay covers the original host's recovery. The Tools retain their local views through the rejected Save and reload attempts. They capture the adopted title and note at revision 25 and the later edit at revision 26 once per Tool.

The reopened host records its Save receipt in SQLite. After a later Save, an independent reader uses the original expected revision, operation ID and exact package identity to recover the earlier receipt. The latest OSTFP and a query using its bytes are checked separately.

The handoff also records the proposed identity before the write. Both writers commit and exit without returning the Save response. The original host recovers the receipt by the prepared identity without another Save request and can then resume editing.

If the same writers instead exit before the SQLite write, receipt lookup returns no record and the original checkpoint bytes and revision are preserved. An explicit retry can commit against that revision. Both SDKs also verify that an independent writer can save the same OSTFP under a different operation ID. The interrupted operation still has no receipt and retrying it with the previous storage revision conflicts.

The Windows OSTFP reference also holds a read transaction while each SDK writer reaches the SQLite commit lock. The existing reader sees the previous OSTFP and no receipt. Fresh reads confirm either the new package and its receipt after commit or the original package and no new receipt after the timeout and rollback.

With a separate SQLite database in WAL mode, both SDK writers commit while an existing read transaction is open. A fresh SDK connection sees the exact committed OSTFP and matching receipt. The existing reader sees both after ending its previous read transaction.

The Windows native Project Sync fixture also passed from independently installed Ubuntu CI npm and wheel packages. The isolated consumer replayed scoped VST3 reads, stale notices and proposals, reconnect, receipt recovery, and exact saved Undo/Redo for standalone Core and audio-bearing OSTFP. Both bindings reopened the WAL checkpoints and retained the audio asset. A separate downloaded Windows CI report passed nine stages and export verification on a Windows consumer. It rejected a substituted source commit and a one-byte change to the reopened export. [Installed packages](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47619899099/artifacts/15975421026) · [Native replay report](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47627017220/artifacts/15978450141)

A fixture-induced receipt insertion failure in WAL mode rolls the checkpoint update back too. Existing and fresh readers both see the earlier exact OSTFP and no new receipt. Removing the fault and retrying the same Save advances the revision once in each SDK.

The four reader editions document read-only recovery by operation ID and the verified differences in reader visibility between the default rollback journal and WAL. [Save receipts and SQLite isolation](../examples/sdk/tools-editing/README.md#recover-a-lost-save-response-by-operation-id) · [Reopened Project Sync host and competing saves](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#verify-which-save-committed-after-reopening)

The four reader editions also cover restoration in fresh VST3 and CLAP instances, replacing only the VST3 state in a shared OSTFP, and preserving the winning checkpoint when an old Undo conflicts with a concurrent save. [Native state walkthrough](../examples/sdk/tools-editing/README.md#restore-state-in-fresh-instances)

An in-process Python reference client discovers and edits Windows VST3 and CLAP gain through the same scoped methods. The host confirms the proposal and checks the reviewed project revision on Undo. The originating live client can recover the Apply result without another write or prompt. External transport and recovery after restart remain open. [Host-confirmed reference client](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

A host-managed child process can use the same operations over bounded local binary pipes. Windows tests run Python and Node.js against the same native VST3 and CLAP session. The TypeScript SDK prepares the Node.js proposals and parses its catalogs. The tests cover exact Undo, receipt isolation, rejection of caller-supplied confirmation and process exit during approval. Network transport and independent DAW adoption remain open. [Local pipe replay](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

The reference pipe's `describe` method advertises the framing limit, request JSON Schemas and proposal negotiation independently of a client's grants. The Windows read-only client can discover Apply but the host denies its edit before prompting. [Protocol discovery](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

An optional MCP stdio adapter uses the same input schemas and validation for the host-granted client. An independent JSON-RPC client verified both native Windows fixtures, host confirmation, structured receipts, Undo and read-only denial. Production DAWs and hosted agent integrations remain open. [MCP reference replay](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

The Windows MCP lifecycle replay checks cancellation and disconnect before a native write, receipt recovery after a committed edit is cancelled, and overlapping same-ID/same-bytes Apply requests. The reference prevents duplicate native writes and duplicate MCP responses. [Cancellation replay](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

A consuming host can supply a control-thread runner for the MCP reference. Windows fixtures assert that native reads and writes, confirmation and connection closure run on that thread. The same lifecycle cases also pass on the default worker. [Scheduled lifecycle replay](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

The Windows saved MCP replay exercises this runner with the OSTFP checkpoint backend. Cancellation observed before the conditional save restores staged native changes, and cancellation after commit preserves a recoverable Apply result. Both SQLite journal modes reopen the same native state and support exact-archive Undo. [Saved MCP replay](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

The local and MCP clients can also attach an operation ID and expected project revision to Undo. After a cancelled response on a committed Undo, receipt lookup and an identical retry recover the prior result while leaving a later saved edit intact. This result is scoped to the originating live connection. [Undo receipt replay](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

The macOS `tools-au-reference` job verified catalog discovery, a 25% output volume edit, explicit replay of that scoped value in a fresh Apple Multichannel Mixer and Undo through the common reference host. Offline mono Float32 at 48 kHz confirmed that the edited and replayed output matched and Undo restored the original samples. Loading the native property list alone left that mixer at 100%. Third-party AU and timed automation remain open. [AU reference procedure](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) · [macOS audio job](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47557949853/job/145792404162)

The AU reference also stores the 25% gain as a normalized Production device step point at Source Tick 0. The macOS replay restores the expected samples using the reopened OSTFP and refuses product or scoped parameter mismatches. This covers the opening point and leaves timed AU automation open. [macOS OSTFP job](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47558519598/job/145794180770)

The original reader stays open across a second committed title edit. A fresh SDK connection verifies both receipts with their exact identities and reads the latest OSTFP. It rejects each receipt lookup with the other package's identity.

In the separate WAL Undo case, each reopened host restores its title and note views and saves an OSTFP byte-identical to the earlier checkpoint. The first Save and the saved Undo have separate operation IDs and storage revisions. A conditional write against the earlier storage revision conflicts even when its original OSTFP bytes match the current file.

The reopened hosts then Redo the title edit, refresh the SDK title and note views and save an exact copy of the second ZIP under a fourth operation ID. All four receipts remain readable. A conditional write using the second revision still conflicts after Redo.

The Windows VST3 fixture replays the seven recorded stages from each SDK's WAL run on title and note Tool instances. Each Tool captures once on opening, edit, Undo and Redo. The three Saves cause no additional captures. [WAL saves and Tool notification diagrams](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-wal-saves-and-follow-undo-and-redo)

The late-notice replay holds the Undo notice while the sources advance. Both Tools keep their revision-2 views until Redo arrives, capture revision 4 once, then retain it when the delayed Undo and duplicate Redo are delivered.

Another WAL replay holds only the note source at revision 3 after Redo. The title Tool reads revision 4 immediately. The note Tool keeps its revision-4 request pending and captures once when its source catches up, without another notice.

The replay also returns a note view labeled revision 3 with the exact bytes expected at revision 4. The Tool rejects the view, retains the pending revision-4 request, and accepts only the correctly labeled reply. The title Tool does not capture again.

Both SDKs replace the note subscription with a pitch-only scope at revision 4. In the Windows replay the wider note read is still pending when the host attaches the pitch source. The retired source receives no further requests, and the title Tool keeps its revision-4 view without capturing again.

The existing title grant can then publish and save a new title at revision 5. The native title and pitch-only Tools each read once at the new revision. Save produces a matching receipt and no further captures or requests to the retired source.

Both SDK hosts first refuse the identical title proposal under the retired full-note grant and pitch-only read grant. The edit handler, project revision, views, checkpoint and receipt stay unchanged. The later submission under the existing title grant commits once.

The four reader editions cover the WAL replay's delayed Undo notifications, replacement of a pending note read with a pitch-only subscription, and rejection of a retired grant after reopen. [WAL notification and grant replay](../examples/sdk/tools-editing/README.md#refresh-wal-views-after-delayed-notifications) · [Scope replacement and save conflict diagram](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#narrow-a-subscription-and-keep-editing-after-reopening)

The four Project Sync readers include the saved edit commands, the note and pitch-only handoff, and all 36 source diagrams. Windows replay verified the standalone Core path, then the OSTFP path with both SDKs through the post-Redo velocity edit. [Note editing and pitch-only views](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#keep-note-editing-separate-from-pitch-only-views)

After saving, both hosts replay that proposal through the authorized title grant at the current project revision. They return `SDK.IDEMPOTENCY_CONFLICT` and keep the newer receipt, exact OSTFP and scoped views. The VST3 replay captures no additional view.

The same title grant can still apply a different title under a fresh proposal ID. Both SDKs save project revision 6, preserve the earlier receipt, and return a new receipt for the exact OSTFP. Both active VST3 views refresh once on the edit and stay cached through Save.

An independent process using the other SDK reopens the WAL checkpoint, checks the OSTFP, WAV and both title-edit receipts, then starts new title and pitch-only subscriptions at project revision 1. The previous notices and read IDs are refused. The native replay drops the previous attachment notices before and after one capture per new Tool.

The reopened host refuses the previous title grant even when a proposal names the current project revision. The same proposal through the new grant is applied once at revision 2 and saved against the reopened storage revision. The two fresh native views capture once on the edit. Refusal and Save cause no additional capture.

An independent process then wins a competing WAL Save while the reopened host holds an unsaved title edit. Both SDK hosts preserve the local edit and the pitch-only grant on conflict. The native Tools capture the local edit and the explicit discard-and-reload, with no extra capture on the refused Save.

The hosts then publish a fresh title edit using the existing grant and save against the storage revision adopted on reload. The exact WAV and pitch-only view remain intact. The resumed and competing receipts are both readable, and there is no receipt for the refused Save.

The reference also rolls back the first resumed write by failing receipt insertion. The live edit and adopted checkpoint stay intact. An explicit retry with the same operation ID saves once, and neither attempt triggers a native capture.

On a separate WAL checkpoint, an independent Save advances the storage revision between rollback and retry. Both SDKs refuse the stale retry, keep their live title and pitch-only views, and leave the competing OSTFP and its receipt intact. The original operation has no receipt.

Both hosts then discard the stale draft explicitly, reload the intervening OSTFP and save a fresh edit against its storage revision. The native Tools read each authorized view once per reload and edit, without an extra capture on Save.

Undo of that fresh edit restores the intervening OSTFP byte for byte and saves it under a new receipt. Lookup of the original receipt still succeeds, and a write based on the older matching storage revision conflicts. The native Tools read once on Undo and stay cached through Save.

Saving Redo restores the post-recovery edit's ZIP at a new storage revision. Both receipts for that same ZIP remain valid. A conditional write against the original edit's matching-but-older revision conflicts. The Windows replay sees one capture per Tool on Redo and no additional capture on Save.

Both reference SDK hosts use a new note-editing grant after that Redo. They verify the changed velocity in the full note view, the same pitch alone in the pitch-only view, and identical saved OSTFP bytes across the two hosts. The exact WAV and valid Score bindings are preserved. The Windows replay checks one refresh at the edit and none on Save.

Submitting the identical proposal first through the pitch-only grant leaves the editor handler uncalled, preserves the checkpoint and creates no receipt. The Windows replay sees no additional capture on refusal. The authorized editor can still apply and save that proposal.

Each SDK independently opens the other's saved velocity checkpoint. New title, pitch-only and note subscriptions start at revision 1 and reject notices and read IDs from the writer's session. The reader verifies the saved note, exact WAV and both Redo and velocity Save receipts.

The Windows VST3 reference probe also replays the reopened note and pitch-only views. Both instances capture once at revision 1 and reject delayed revision-10 notices from the previous attachments.

The fresh pitch-only Tool captures while the note snapshot is unavailable. The note Tool keeps requesting revision 1 and captures once on refresh after its snapshot becomes available.

The reopened host then saves a title edit using its fresh grant. The two SDKs produce identical OSTFP bytes and retain the velocity and audio. The reopened VST3 Tools each capture revision 2 once despite a duplicate notice, and both the new Save receipt and the previous velocity receipt are readable.

The same hosts save Undo of that edit and restore the velocity OSTFP byte for byte. The original velocity and Undo receipts point to identical bytes at different storage revisions. Each VST3 Tool captures once at project revision 3 and stays cached on Save.

Saving Redo restores the title-edited ZIP under a distinct receipt. A conditional write using the earlier matching title revision conflicts and creates no receipt. Both Windows VST3 Tools read revision 4 once and stay cached on Save.

The Windows VST3 returns a new velocity proposal after Redo, both when loaded directly and in the connected replay. Node and Python refuse it through the pitch-only grant and save the identical edited OSTFP through the note grant. Only the note view exposes velocity 65. The original WAV and earlier receipts are retained.

The external Project Sync checker validates the observed DAW trace separately from the Editing Profile checker. Its adapter interface covers two active subscriptions, scope replacement, old-attachment replay, Save, Undo, Redo and reopen. It verifies the Score, the bound WAV and the Manifest and Production hashes in both exports. The checker has regression coverage with a mock adapter. Execution in an independent DAW remains pending. [External checker](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

The checker also retains the exact checked exports and revalidates them offline against the report and reference fixture. Windows mock-adapter tests reject a changed export hash, a changed bound WAV even when its report hash is updated, and a trace that differs from the embedded copy. An offline pass checks the supplied artifacts; a third-party DAW claim still needs the original run and host records. [Offline verification procedure](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

The Windows SDK reference evidence host ran the complete external checker scenario with an actual Editing Profile VST3 velocity proposal, two TypeScript Project Sync clients and SQLite persistence. The checker passed the nine observed stages and reverified both real OSTFP exports offline. This is reference evidence; independent DAW execution remains pending. [Reference evidence host](../../../../examples/sdk/tools-editing/project-sync-evidence-host.mjs)

Windows CI builds the Editing Profile fixture and publishes the Project Sync report and exports for offline verification on Linux. The reference adapter reopens SQLite in a fresh process after the editing process exits. Hosted capture and replay verified fresh subscriptions, byte-identical saved and reopened OSTFP exports, and the source-commit and checker identities. [GitHub Actions replay](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47610218587/job/145958325014)

Project Sync trace version 4 checks that an editor subscription from the closed instance cannot edit the reopened instance. Both sessions start at revision 1. The Windows reference host rejected a proposal with the current saved note value and a fresh proposal ID, left the SQLite checkpoint and visible Score intact, and produced no new notifications or reads. Capture and offline replay passed locally. Execution in an independent DAW remains pending. [Reopen isolation procedure](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

Trace version 5 pairs each OSTFP export's digest with a storage revision read by the adapter. It verifies distinct Save, Undo and Redo checkpoints and detects changes in storage revision after stale, unauthorized or retired-subscription proposals even when the archive bytes are identical. The Windows reference host measured SQLite revisions. The checker also accepts opaque nonnumeric tokens from other storage adapters. [Storage revision procedure](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

Two independent writers also submit the same operation ID, expected storage revision and OSTFP bytes after both announce readiness. The revision advances once and the writers receive the same saved revision. Reusing that ID for different valid OSTFP bytes returns `SDK.IDEMPOTENCY_CONFLICT` in both SDKs and preserves the checkpoint and its receipt.

When the prepared writers instead submit different OSTFP bytes under a new shared operation ID, exactly one save advances the revision. The other fails with the same diagnostic. A receipt lookup with the rejected bytes also fails, and the stored ZIP matches the winning request byte for byte.

The four reader editions cover the WAL retry after rollback, exact saved Undo and Redo, and the two concurrent operation-ID cases. [Concurrent save walkthrough](../examples/sdk/tools-editing/README.md#resolve-concurrent-saves-using-the-same-operation-id)

The local Node.js IPC example verifies that independent editor and effect clients reject old views while retaining their read scopes. After a conditional Save, a new manager reopens the exact audio-bearing OSTFP and issues fresh subscriptions. [Independent participant example](../../../../examples/sdk/daw-extensions/README.md#recover-an-ostfp-with-independent-participants)

The optional cross-language exercise opens the JavaScript checkpoint in Python. A competing JavaScript save blocks Python's stale attempt. Python discards and reloads with manager approval, then saves against the newer storage revision. A new JavaScript manager verifies the three committed Save receipts, the absent receipt for the rejected Save, title and timing views, and the archive and resolved WAV identities. [Cross-language handoff](../../../../examples/sdk/daw-extensions/README.md#recover-an-ostfp-with-independent-participants)

## OSTF Tools editing profile

The development SDK exposes the same package dependency review for velocity, scale and split requests. The reference hosts check the captured OSTFP before contacting a Tool. They also check split source eligibility with an empty proposal in memory. These are reference-host checks, with independent DAW verification tracked separately.

The [editing interoperability specification](../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md) defines required DAW operations and saved musical equivalence. The reference exercise runs the same tool against JavaScript and Python hosts with standalone Core and Score-only OSTFP. The Windows exercise additionally runs a native VST3 and tests revision-checked SQLite commit, reopen and Undo in the Python host. The external adapter exercise verifies the acceptance interface with a reference loopback. A third-party DAW must run the same cases through its actual Save and Undo operations.

The VST3-independent discovery draft has reference tests for search roots, descriptors, installation staging and local approval. The framed adapter exercise covers startup refusals and editing, including Save and Undo conflicts and restarting a host with the same SQLite store. An independent DAW still needs to exercise its actual scanner, launcher and project transactions. [DAW integration evidence](../examples/sdk/tools-editing/README.md#verify-a-daw-integration-against-a-recorded-source-revision)

The JavaScript and Python one-proposal framed adapters require a clean Tool exit before using its reply. A Tool may opt into an explicit shutdown acknowledgement during initialization. Earlier Tools continue to close on end of input. The Windows tests cover interrupted proposal frames, child exit failures, a rejected shutdown, a mismatched shutdown response ID and a shutdown deadline. The failure cases preserve the standalone project or the existing OSTFP checkpoint and produce no preview, save or Undo artifacts. [Framed adapter example](../examples/sdk/tools-editing/README.md#verify-a-daw-integration-against-a-recorded-source-revision)

The external startup checker can retain and verify the Tool-side shutdown exchange for both file formats. The successful case checks the saved edit and Undo. The wrong-ID and rejection cases check preservation of the original state, including the checkpoint when SQLite checks are requested. [Capture and replay procedure](../examples/sdk/tools-editing/README.md#check-a-local-approval-before-starting-the-tool)

## Track freeze

The [track freeze draft](../spec/6.0/TRACK_FREEZE_DRAFT.md) defines state inspection, freeze, unfreeze and render playback. TypeScript/JavaScript and Python inspect declarations, verify the bound PCM WAVE and stage complete ZIPs. Both reference hosts exercise conditional SQLite Save, reopen and Undo, including a competing mixer Save. A single-region fixture verifies the chosen pre-fader PCM sample. The MIDI signal exercise checks the instrument and insert switch and measures pre- and post-fader sends. Both SDKs report the saved tap for each send through playback inspection. Native rendering and audio-device playback remain host responsibilities. [MIDI signal exercise](../examples/sdk/track-freeze/README.md#follow-a-midi-freeze-through-two-sends)

The offline DAW capture checker verifies six saved archive checkpoints and 24 WAVs for either MIDI or a single native audio region. The audio profile resolves the original bound WAV and checks source-frame offset, placement and silence outside the region independently of the host's live capture. Synthetic tests cover successful evidence, changed stale archives, wrong send taps, double playback, incorrect source offsets and region edits on unfreeze. Independent DAW captures remain pending. [DAW capture procedure](../examples/sdk/track-freeze/README.md#check-a-daw-capture)

Before staging freeze or unfreeze, both SDKs check the original regions' declared frame windows and fades as well as their media bindings. For recognized integer PCM WAVE sources, the actual frame count, sample rate and channel count are checked against the saved metadata. The shared WAV inspector accepts standard PCM and WAVE_FORMAT_EXTENSIBLE with the integer PCM subtype, equal valid and container bit depths, and one or two channels. [Staging constraints](../examples/sdk/track-freeze/README.md#stage-a-render-for-conditional-save)

Active Portable DSP slots on the target channel are checked for graph mapping and required media bindings. Boolean device automation contributes to both this check and the native state check across the render interval for freeze or the live timeline for unfreeze. Staging updates the Portable DSP Production pin and its Manifest digest, preserving the graph and resource bytes. [Portable DSP dependency example](../examples/sdk/track-freeze/README.md#portable-dsp-dependencies)

The four localized editions cover declarations, bound render inspection, staging, replacement, unfreeze, reference Save and Undo, MIDI signal routing and all four DAW capture profiles. All 28 diagram and code blocks match the source. Local verification covered 360,000 PCM frames and 29 synthetic capture regressions. [Japanese reader guide](../examples/sdk/track-freeze/README.md)

The JavaScript and Python reference hosts reject source device automation edits while frozen and demonstrate combining unfreeze and source editing in one saved revision with Undo and Redo. The host's operation handlers enforce this edit policy. [Frozen edit reference test](../examples/sdk/track-freeze/README.md#edit-a-frozen-track)

The optional offline capture profile verifies the same edits across 11 OSTFP checkpoints, 44 PCM WAVs and a reported revision trace. The base six-checkpoint profile remains available. Independent DAW capture is pending. [Extended DAW capture](../examples/sdk/track-freeze/README.md#capture-device-edits-while-frozen)

The capture checker can run a DAW adapter with a machine-readable case for either capture version, then verify the output. The subprocess tests use simulated files. [Adapter execution and case fields](../examples/sdk/track-freeze/README.md#run-a-daw-capture-adapter)

Both SDKs stage an explicit replacement for one saved freeze using a new host-rendered WAVE. The candidate retains the old WAVE, other freezes and mixer edits. [Replacement staging](../examples/sdk/track-freeze/README.md#replace-a-saved-freeze-render)

The Node.js and Python reference hosts compare competing rerender Saves and reject an old render digest after reload. They verify the selected WAV after Save, then verify exact Undo and Redo. [Reference replacement round trip](../examples/sdk/track-freeze/README.md#save-a-replacement-and-undo-it)

The optional rerender capture profile verifies the same sequence from 12 OSTFP checkpoints, 48 WAVs and reported revisions. Existing capture profiles remain available. [Rerender capture procedure](../examples/sdk/track-freeze/README.md#capture-a-replacement-freeze-render)

Both SDKs can validate and clear every saved freeze record in one candidate. The operation preserves render assets, bindings and mixer settings and fails as a unit if live inputs are unavailable. [All-track unfreeze](../examples/sdk/track-freeze/README.md#unfreeze-all-tracks-in-one-save)

Both reference hosts verify one conditional Save and one Undo for a project with frozen MIDI and audio tracks. A competing mixer Save retains both freezes, and a successful retry reopens through the published package reader. [All-track Save and Undo](../examples/sdk/track-freeze/README.md#save-all-track-unfreeze-and-undo-it)

The optional all-track capture profile checks 13 OSTFP checkpoints, 59 WAVs and reported revisions for that sequence. It compares the isolated audio sends and master and the separate MIDI pre-fader input. Independent DAW capture is pending. [All-track capture procedure](../examples/sdk/track-freeze/README.md#capture-all-track-unfreeze)

## Match an audio boundary to the tempo saved in the score

When aligning a waveform with the saved score, pass the original Core bytes to ostfElapsedSourceSampleFrames. At 480 ticks per quarter note, 120.1 BPM and 44,100 Hz, the first tick lasts exactly 55125/1201 sample frames. Rust returns the same fraction from elapsed_sample_frames. If your C++ editor has already changed the tempo in memory, use ostfElapsedSampleFrames on that overview to measure the edited value.

## Place a selection on the audio sample grid

At 44,100 Hz the first beat in this file spans 42,336 frames and the second spans 21,168. Together they occupy 63,504 frames. Selecting only the first tick yields 441/10 frames (44.1). A host can keep the fraction until it needs an integer boundary for a waveform or buffer.

<a id="liteの曲を-ostfl-で保存する"></a>
## Save a Lite song as .ostfl

The 6.0 develop branch uses `.ostfl` for new Lite songs. Files from the 5.4 examples (`.ostfl.json`) still open. The extension changes the filename only.

[D6-112](../spec/6.0/SPECIFICATION.md#lite-filename) · [practice.ostfl](../../../../examples/sdk/practice.ostfl)

## Show the duration of a selection in a Rust editor

The example file has 960 ticks per quarter note. The first beat at 62.5 BPM lasts 0.96 seconds. The next beat at 125 BPM lasts 0.48 seconds. The Rust preview reports 1.44 seconds when you select both beats. The calculation follows source score ticks. A repeated passage in a performance plan has its own playback positions.

`elapsed_score_seconds(&score, start_tick, end_tick)`

Pass a parsed ScoreOverview and a start and end tick. A tempo change at the start applies immediately. A change at the end belongs to the following selection. An empty range yields zero. A nonempty range needs an active tempo at its start. Reversed ranges, invalid tempo maps and results outside finite floating-point seconds return diagnostics.

[selection_time.rs](../../../../sdk/rust/examples/selection_time.rs)

## Try a two-bar song in 3/4

Both installed SDKs expanded the illustrated 3/4 practice chart and recovered the same musical values. The Python CLI report matched the actual input and output bytes. Nine additional checks in each binding covered duplicate input keys, rounded numbers, edited IDs, timing beyond a section, and the distinction between song and lyric language.

[practice.ostfl](../../../../examples/sdk/practice.ostfl)

## Keep the source URI when the musician switches songs

In a JavaScript editor the musician can open another song while a Lite conversion is running. Its report keeps the input and output URIs supplied when that export started, including when the host exposes them through getters. Match the completed chart to the source fingerprint in that report.

## Choose an export by its input file

Before showing an export action, read the local SDK capability profile. Choose the Core offer for a standalone score and the OSTFP offer for a project. Both offers are bounded. Inspect the selected input and the converter report before treating a chart as shareable.

| | `offer.id` | `module / action` |
| --- | --- | --- |
| `.ostf` | `core-song-metadata-to-lite` | `lite / convert` |
| `.ostfp` | `project-song-metadata-to-lite` | `lite / convert` |

## Export four chords from a score-only project

`projectOstfpToLite` · `project_ostfp_to_lite`

The band needs the four chords stored in the project. Open the example and authorize omission of the song subtitle and language list. The SDK returns the Lite chart and records both omissions inside the score member. The source fingerprint identifies the whole project. If a recording or production document is present, keep the project and review the refusal report.

## Keep the original song when a Lite export is refused

When projection is refused, catch LiteCollapseError and read its report. The source identity covers the complete original Core, including fields the caller allowed the projection to omit. The losses identify remaining nonrepresentable content. No output artifact is declared. Invalid omission requests and byte or event limits retain their own diagnostics.

[Core → Lite](../../../guides/en/score.md#lite-projection)

The Core-to-Lite result API returns complete, partial or rejected outcomes with the existing report. The installed-package check compares all outcomes and loss locations, confirms equal Lite data and verifies each output digest against the exact bytes returned by its SDK. [Result API and examples](../sdk/API_REFERENCE.md#core-to-lite-result)

The same result API contract covers OSTFP-to-Lite. The checks match each refusal to its actual Manifest or Score member and compare the source identity with the exact input archive. [OSTFP result API](../sdk/API_REFERENCE.md#ostfp-to-lite-result)

<a id="2つの録音の振幅差を照合"></a>
## Check amplitude differences between two recordings

Pass the binding verification arguments and a positive frame budget. Supply each complete format-1 RIFF/WAVE file and declare its signed 16- or packed 24-bit little-endian decoder. Both operands may use different bit depths. Compare equal numbers of frames at matching sample rates and channel counts. A shared criterion window or two explicit frame selectors can limit the comparison.

[PCM](../../../guides/en/audio.md#pcm-depth) · [JSON](../../../../sdk/fixtures/pcm-depth-comparison.json) · [Audio Analysis imports and PCM comparison](../sdk/API_ARCHITECTURE.ja.md#audio-analysis-entry-points)

<a id="sdk-090のハードクリップ"></a>
## Hard clipping in SDK 0.9.0

JavaScript and Python rendered the same expected PCM bytes in both DSP editions. Each passed eight signal cases and seventeen parameter or signal-chain cases, including mono, stereo and a delay after the clip. Numerical failures retain only complete frames. The new offer covers fixed hard clipping. Automation and tanh remain outside its scope.

[PCM](../../../guides/en/audio.md#hard-clip) · [API](../sdk/API_REFERENCE.md#render-a-serial-portable-dsp-graph)

<a id="ハードクリップの適合試験を準備"></a>
## Hard-clip conformance baseline

Both installed SDK 0.8.0 bindings opened the stereo example and reported the graph as unsupported in both DSP editions across eight signal cases. The fixture specifies expected output bytes and the first numerical failure for the next implementation.

[PCM](../../../guides/en/audio.md#hard-clip) · [JSON](../../../../sdk/fixtures/serial-hard-clip.json)

<a id="javascriptとpythonでプロジェクトを受け渡す"></a>
## Transfer a project between JavaScript and Python

The installed public and development SDKs restored the same 7,116-byte project in both directions in all four version pairings. Each receiver accepted reverse order and an exact retry. Missing, miscorrelated and altered replies returned errors. The local pipe exercises wire interoperability. The cloud service and live transport have separate responsibilities.

[Daybreak](../../../guides/en/workshop.md#exchange)

<a id="daybreakのスコアと録音を一緒に移行する"></a>
## Migrate the Daybreak score with its WAV

In the development SDK, JavaScript, TypeScript and Python can migrate a standalone Core 5.4 file to Core 6.0 with complete resource bytes supplied by ID. The resource URI remains available to the host after conversion.

[API](../sdk/API_REFERENCE.md#migrate-a-standalone-score-with-its-recordings) · [Daybreak](../../../OVERVIEW.md#standalone-media)

## Check a supplied Core resource by ID

A DAW can check a replacement recording before attaching it to a song. Select one resource by its saved ID and supply the complete bytes the user chose. The operation supports standalone Core 5.4.0 and 6.0.0 and reads all four resource kinds. The URI is returned as written. The host controls access to files and the network.

[API](../sdk/API_REFERENCE.md#check-a-supplied-core-resource-by-id) · [JSON](../../../../sdk/fixtures/core-supplied-resource.json)

<a id="読み込み時の版の識別"></a>
## Identify the version of the reading.

General OSTFP readings were added by third parties. `supplement` and `metadata` List it as an uninterpreted document and report the mandatory appointment separately. You can check the hash and former ZIP of additional documents. Make sure that the corresponding editing operation keeps the document dependency.[Additional documents.](../spec/6.0/NATIVE_MIGRATION_DRAFT.md#任意補足文書)

Creating a new package. `packageScore` / `package_score` to use. Fixed 5.4 and 6.0 single scores are stored in the same byte and check the new Manifest Score Digest, ZIP upper limit, and reopen.[Preservation of new projects.](../sdk/DEVELOPER_GUIDE.ja.md#自作スコアを新規プロジェクトとして保存する)

Open a fixed version and 6.0 Score OSTFP on both SDK's common entrance. The user will specify the input size, number of members, and the upper limit of the deployment job. The distinction from the entry changes after the preservation of the previous job and calling, the unknown version and the diagnosis of the initial draft were tested in common cases.[Use of SDK.](../sdk/DEVELOPER_GUIDE.ja.md)

<a id="portable-dspの単体c実行"></a>
## Run Portable DSP from standalone C++

The standalone `portable_dsp_wav_gain` example applies linear gain to mono or stereo 16-bit integer PCM WAV and produces a new WAV and a machine-readable result. Windows checks verified the output PCM, JSON result, clipping and refusal to overwrite the input. [Standalone WAV example](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)

`--describe` reports the processing capability, audio formats, gain unit and range, and result version in JSON. Windows checks verified the WAV outputs at both declared gain limits and the result version.

An optional Python client discovers the WAV CLI capabilities, runs processing in a separate process and receives the result. Windows checks compared the generated PCM and JSON result, error codes on failure, and preservation of existing files. [Python client usage](../sdk/portable-dsp/README.md#call-the-wav-tool-from-python)

The local JSON adapter reports an input schema based on supported formats and gain range. It processes WAV files in the audio directory selected at startup. Windows checks verified Japanese filenames, processed PCM, and refusal of paths outside the directory and overwrites. [Local JSON adapter usage](../sdk/portable-dsp/README.md#use-the-local-json-tool)

An optional MCP stdio adapter exposes the same gain operation. An independent JSON-RPC client on Windows checked tool discovery, PCM output, structured results and errors. [MCP adapter usage](../sdk/portable-dsp/README.md#connect-a-local-mcp-client)

Read-only WAV analysis returns per-channel linear peak and RMS for mono or stereo PCM16. Windows checks used the CLI and an independent MCP client to verify the values and that the input file was preserved. [WAV analysis usage](../sdk/portable-dsp/README.md#measure-peak-and-rms-in-a-wav-file)

WAV inspection through the CLI, local JSON or MCP stdio can count occurrences of the positive and negative PCM16 limits per channel in a selected range. Windows checks covered full, partial and empty ranges and combining these counts with other measurements. [PCM16 limit sample counts](../sdk/portable-dsp/README.md#count-pcm16-limit-samples-in-a-wav)

WAV inspection through the CLI, local JSON or MCP stdio can report the normalized dot product of left and right PCM16 samples in a selected range. Windows checks covered identical waveforms, reversed polarity, zero dot product, one silent channel, mono and empty ranges. [Compare left and right WAV channels](../sdk/portable-dsp/README.md#compare-the-left-and-right-channels-of-a-wav)

Standalone comparison JSON, local JSON and MCP stdio report before and after stereo similarity and their signed difference for each aligned window. Windows checks covered a difference of −2, zero dot product, null for one silent channel or mono, and a short final window. [Compare stereo similarity by window](../sdk/portable-dsp/README.md#compare-stereo-similarity-across-aligned-windows)

The same comparison routes report before and after Mid/Side RMS and their signed differences for each aligned window. Windows checks compared polarity, silence, mono and PCM16 values before rounding to integers. [Compare Mid/Side RMS by window](../sdk/portable-dsp/README.md#compare-midside-rms-across-aligned-windows)

The optional C ABI preview reports the ABI version and applies fixed gain to caller-owned Float32 buffers. Windows checks used a standalone C consumer after installation and verified exported symbols and unchanged buffers after invalid arguments. [Fixed gain through the C ABI](../sdk/portable-dsp/README.md#call-fixed-gain-through-the-c-abi-preview)

The same C ABI preview prepares, processes, resets and releases a fixed delay through an opaque handle. The standalone C example on Windows checked history across blocks, refusal of invalid sizes and silence after reset. [Fixed delay through the C ABI](../sdk/portable-dsp/README.md#process-a-fixed-delay-across-c-audio-blocks)

The standalone C++ runtime's one-pole low-pass filter keeps per-channel history for interleaved and planar Float32 buffers. Windows checks covered impulse responses across blocks, frequency responses at 48 kHz and 96 kHz, and refusal of overlapping buffers. [One-pole low-pass for Float32 streams](../sdk/portable-dsp/README.md#filter-a-float32-stream-with-a-one-pole-low-pass)

The standalone C++ biquad processes Float32 with normalized coefficients and binary64 history. Windows checks covered an impulse, split blocks and state preservation when rejecting a block with out-of-range values. [Normalized biquad](../sdk/portable-dsp/README.md#apply-a-normalized-biquad-to-a-float32-stream)

The standalone C++ FIR filter copies application-supplied coefficients and processes interleaved and planar Float32. A separate Windows C++ project linked against the installed library verified a three-tap impulse response. [Fixed impulse response](../sdk/portable-dsp/README.md#standalone-fir)

The optional C ABI applies the same biquad to interleaved Float32. Windows standalone C tests verified distinct status codes for invalid sizes and numeric errors and confirmed that both samples and history are preserved after failure. [Biquad through the C ABI](../sdk/portable-dsp/README.md#process-a-normalized-biquad-through-the-c-abi)

The standalone Python example passes normalized coefficients to the same C ABI biquad. Windows checks covered an impulse across blocks, distinct numeric errors, and preservation of input and history. [Normalized biquad from Python](../sdk/portable-dsp/README.md#process-normalized-biquad-coefficients-from-python)

The optional C ABI prepares the same one-pole low-pass filter and processes interleaved Float32, with reset and release. Windows checks ran a C example against the installed library and checked the existing Python gain and delay paths for regressions. [One-pole low-pass through the C ABI](../sdk/portable-dsp/README.md#process-a-one-pole-low-pass-through-the-c-abi)

The standalone Python example applies the C ABI one-pole low-pass filter to consecutive blocks. Windows checks verified the impulse response, preservation of invalid blocks, cutoff validation and release. [One-pole low-pass from Python](../sdk/portable-dsp/README.md#filter-consecutive-float32-blocks-from-python)

The PCM16 WAV low-pass example uses the installed filter to process mono and stereo audio. Windows checks verified matching output across block sizes, rounding and protection of existing files. [Low-pass a WAV file](../sdk/portable-dsp/README.md#apply-a-low-pass-to-a-pcm16-wav)

When the library provides the required C functions, local MCP can discover and run WAV low-pass processing. Windows checks confirmed discovery with older and newer DLLs and verified that an older delay-only DLL still supports delay. [WAV low-pass over MCP](../sdk/portable-dsp/README.md#discover-and-apply-the-wav-low-pass-over-mcp)

A separate MCP connection can compare a low-pass output with its original WAV. Windows checks compared the output's peak and RMS in each window against values calculated from PCM16. [Peak and RMS before and after low-pass](../sdk/portable-dsp/README.md#measure-peak-and-rms-changes-after-a-low-pass)

The standalone Python example uses only the standard library to call fixed gain through the installed C ABI. Windows checks covered ABI version matching, buffer layout validation and in-place processing. [Fixed gain from Python](../sdk/portable-dsp/README.md#call-the-installed-c-library-from-python)

The same Python example owns a fixed-delay handle, processes blocks, resets and releases it. Windows checks covered rejection of invalid blocks, history across blocks and release after exceptions. [Fixed delay from Python](../sdk/portable-dsp/README.md#keep-delay-state-across-python-blocks)

The standalone Python WAV example applies fixed delay to PCM16 in blocks and can preserve the original duration or include the tail. Windows checks covered the PCM16 limits, short mono inputs, empty input and preservation of existing output. [Apply fixed delay to WAV from Python](../sdk/portable-dsp/README.md#delay-a-pcm16-wav-from-python)

External clients can read the required ABI, input units and defaults, and result frame counts from the WAV delay capability description. Windows checks verified discovery without the library and the actual generated output. [WAV delay capability description](../sdk/portable-dsp/README.md#discover-the-wav-delay-parameters)

The optional MCP stdio adapter applies PCM16 WAV delay with the installed C library to files under a selected audio directory. An independent Windows client verified tool discovery, structured output, the delay tail and protection of existing outputs. [Local MCP WAV delay](../sdk/portable-dsp/README.md#run-the-wav-delay-as-a-local-mcp-tool)

The client example can inspect a file returned by the delay tool using a second MCP tool. Windows checks verified the shift of peak positions on both channels and a null result for empty input. [Measure peak shifts after delay](../sdk/portable-dsp/README.md#measure-the-peak-shift-after-a-delay)

The maximum absolute Mid/Side amplitudes can also be compared by window. An independent MCP test on Windows and the four-language example obtained RMS and peak in the same request and confirmed that the values differ in a window that includes silence. [Compare Mid/Side peak and RMS](../sdk/portable-dsp/README.md#compare-midside-peaks-and-rms-together)

WAV inspection through the CLI, local JSON or MCP stdio returns Mid/Side RMS using half the sum and half the difference of the left and right channels. Windows checks covered half steps before rounding, near-full-scale values, silence, empty ranges, mono and explicit ranges. [Mid/Side RMS](../sdk/portable-dsp/README.md#measure-mid-and-side-rms-in-a-wav)

The CLI, local JSON and MCP stdio can also return the maximum absolute Mid/Side amplitudes. Windows checks used independent reference values for isolated peaks, full scale, half steps, silence and empty ranges. [Mid/Side peaks](../sdk/portable-dsp/README.md#measure-mid-and-side-peaks-in-a-wav)

With a specified window length, inspection also reports Mid/Side peaks for successive windows. Windows checks covered a nonzero starting position, a short final window, empty ranges and mono windows. [Mid/Side peaks per window](../sdk/portable-dsp/README.md#measure-mid-and-side-peaks-across-successive-windows)

The same windows can report Mid/Side RMS before rounding for comparison with the peaks. Windows checks covered RMS in a short final window and windows that have the same peak but different RMS. [Mid/Side RMS per window](../sdk/portable-dsp/README.md#measure-mid-and-side-rms-across-successive-windows)

The CLI, local JSON and MCP stdio report stereo similarity by window. Windows checks covered a file mixing identical and opposite-polarity waveforms, zero dot product, one silent channel, a short final window and an empty range. [Stereo similarity per window](../sdk/portable-dsp/README.md#compare-stereo-similarity-across-successive-windows)

The MCP example extracts a window with negative similarity and downmixes it to mono. Windows checks verified the output PCM and preservation of the input. [Preview an opposite-polarity window in mono](../sdk/portable-dsp/README.md#preview-an-opposite-polarity-window-in-mono)

The CLI, local JSON and MCP stdio report DC offset for each window. Windows checks covered cancellation of positive and negative samples, a nonzero start, a short window, mono and an empty range. [DC offset per window](../sdk/portable-dsp/README.md#measure-dc-offset-across-successive-windows)

The MCP example extracts only a biased window, removes its DC offset and inspects it again. Windows checks verified the corrected PCM and preservation of the original. [Correct DC offset in an excerpt](../sdk/portable-dsp/README.md#center-an-excerpt-with-a-local-dc-offset)

The CLI, local JSON and MCP stdio report RMS for each channel in each window. Windows checks covered mono, changes in left and right levels, a short final window and an empty range. [Channel RMS per window](../sdk/portable-dsp/README.md#measure-per-channel-rms-across-successive-windows)

The MCP example compares the window with the highest peak to the window with the highest RMS and extracts audio based on RMS. An independent MCP test on Windows and the four-language example checked the PCM output. [Extract the window with the highest channel RMS](../sdk/portable-dsp/README.md#extract-the-window-with-the-highest-channel-rms)

The CLI, local JSON and MCP stdio count samples at the PCM16 limits in each window. Windows checks excluded values adjacent to the endpoints and verified results for short windows, empty ranges and mono. [PCM16 limit counts per window](../sdk/portable-dsp/README.md#count-pcm16-endpoint-samples-across-successive-windows)

Standalone comparison JSON, local JSON and MCP stdio report per-channel endpoint counts before and after processing and their signed differences for aligned windows. Windows checks covered a nonzero start, a one-frame final window, an empty range and exclusion of values next to the endpoints. [Compare limit counts across windows](../sdk/portable-dsp/README.md#compare-pcm16-limit-counts-across-aligned-windows)

The MCP example passes the output filename from gain processing to a windowed endpoint comparison. An independent Windows MCP test and the four-language example verified two clips during processing and three output samples at the limits. [Compare PCM16 limits after applying gain](../sdk/portable-dsp/README.md#compare-pcm16-endpoints-by-window-after-applying-gain)

The CLI, local JSON and MCP stdio report each channel's peak frame in each window. Windows checks verified the earliest match when positive and negative values tie, nonzero starts, silence, empty ranges and PCM16 full scale. [Channel peak frames per window](../sdk/portable-dsp/README.md#find-each-channels-peak-frame-within-a-window)

Standalone comparison JSON, local JSON and MCP stdio report before and after peak positions and their signed differences for each aligned window. Windows checked nonzero starts, earliest ties, null when one side is silent and a short final window. [Compare peak frame positions](../sdk/portable-dsp/README.md#compare-peak-frame-positions-across-aligned-windows)

The MCP extraction example takes three stereo frames centered on each of the left-channel peaks found before and after processing. An independent Windows MCP test and the four-language example verified the output PCM. [Extract excerpts centered on both peaks](../sdk/portable-dsp/README.md#extract-excerpts-centered-on-both-peaks)

The MCP example extracts stereo audio around a single channel's peak, then exports that channel as mono. Windows checks verified the output PCM and preservation of the original. [Export audio around one channel's peak](../sdk/portable-dsp/README.md#export-the-audio-around-one-channels-peak)

An MCP example selects the window with the strongest Side peak and uses peak location inspection to extract it. Windows checks covered a short final window and the output PCM, and ran the examples for all four languages. [Extract the strongest Side peak](../sdk/portable-dsp/README.md#open-an-excerpt-around-the-strongest-side-peak)

The same inspection reports the first frame of each peak, measured from the start of the file. Windows checks verified the selected range and absolute position, ties, and `null` for silence. [Peak positions](../sdk/portable-dsp/README.md#find-the-first-frame-of-each-mid-and-side-peak)

The MCP example extracts audio around the reported peak position while staying within the file boundaries. Windows ran an independent MCP test with peaks at the start and end of a file and ran the examples for all four languages. [Extract audio around a peak](../sdk/portable-dsp/README.md#extract-audio-around-a-mid-or-side-peak)

The linked MCP example compares Mid RMS, including half-step values, with the RMS of exported mono audio. Windows checks verified PCM rounding and RMS and ran the examples for all four languages. [Compare before and after export](../sdk/portable-dsp/README.md#compare-mid-with-the-written-mono-wav)

MCP can invert a selected channel and compare stereo similarity and mono outputs over the same windows before and after the change. An independent Windows MCP test and the four-language example checked a difference of 2 in the first window, silence at the end, and PCM for both mono outputs. [Polarity correction example](../sdk/portable-dsp/README.md#verify-a-polarity-correction-before-mixing-to-mono)

The MCP example inspects WAV before and after applying gain and compares the three output samples at the PCM16 limits with the two samples that clipped during gain processing. Windows ran the examples for all four languages. [Inspect before and after applying gain](../sdk/portable-dsp/README.md#inspect-before-and-after-applying-gain)

The inspection range is specified by a starting frame and a frame count. Windows checks verified reference values across processing block boundaries, an empty range at the end, and rejection of out-of-range requests.

The same inspection can add per-channel peaks for each window. The Windows CLI and an independent MCP client verified the partial final window, window and channel ordering, and upper limits. [Waveform preview data](../sdk/portable-dsp/README.md#get-peaks-for-a-waveform-preview)

The standalone Python example draws the window peaks in SVG. Windows checks verified bar widths proportional to frame counts, per-channel bar heights and regeneration of the published figure. [Drawing example](../sdk/portable-dsp/README.md#draw-the-waveform-preview)

The same example draws two inspection results on a common frame axis and amplitude scale. Windows checks compared the PCM after applying 0.5 gain with the bar heights and verified rejection when comparison settings differed. [Compare original and processed waveforms](../sdk/portable-dsp/README.md#compare-original-and-processed-waveforms)

Two inspection JSON results can be compared and exported as JSON with the before and after linear peaks and their signed difference for each window. Windows checks used independent PCM references, swapped inputs and silent windows. [Peak differences as JSON](../sdk/portable-dsp/README.md#export-the-peak-differences-as-json)

The local JSON and MCP adapters obtain the same comparison directly from two WAV files. Windows checks verified read-only behavior, signed differences, the MCP output schema and rejection of mismatched inputs.

With RMS enabled, comparison returns per-channel RMS before and after processing and the difference over the entire selected range. Windows checks compared the values with independent PCM and verified empty ranges and the MCP output schema. [RMS comparison](../sdk/portable-dsp/README.md#include-the-change-in-rms-for-the-selected-range)

Comparison can also return the before and after RMS and difference for each window. Windows checks compared the standalone JSON results, the local JSON and MCP outputs, and the result for a short final window. [RMS comparison by window](../sdk/portable-dsp/README.md#compare-the-change-in-rms-across-successive-windows)

Aligned before and after comparisons can report per-channel DC offset and signed differences by window. Windows checks covered differences between endpoint values, short windows and requesting RMS alongside DC offset. [DC offset comparison by window](../sdk/portable-dsp/README.md#compare-dc-offset-across-aligned-windows)

An MCP example removes the DC offset of an entire WAV and then compares windows to show that local bias can remain after the overall mean reaches zero. The independent Windows MCP test and the examples in four languages passed. [Compare windows after whole-file DC removal](../sdk/portable-dsp/README.md#check-local-bias-after-removing-the-whole-file-offset)

The MCP example chains gain processing and windowed RMS comparison for windows of 2, 2 and 1 frames starting partway through the file. Windows passed the four-language examples and an independent test that checked the output PCM and preserved files. [Compare a selected range after applying gain](../sdk/portable-dsp/README.md#compare-a-selected-range-after-applying-gain)

The standalone CLI extracts a selected PCM16 frame range to a new WAV. Windows checks verified byte equality with an independent reference WAV, empty ranges and refusal to overwrite. [PCM16 frame extraction](../sdk/portable-dsp/README.md#extract-a-pcm-frame-range-to-a-new-wav)

The local JSON and MCP adapters also extract ranges within the selected directory. Windows checks verified the output PCM, MCP output schema, and refusal of out-of-range requests and overwrites.

The standalone CLI normalizes mono or stereo PCM16 WAV to a target peak and reports measured input and output peaks and the clip count. Windows and Ubuntu checks covered reference PCM, silence and both PCM16 limits. Local JSON and MCP can create a normalized WAV within the configured audio directory. Windows checked requests and results for both adapters, output PCM and refusal to overwrite. [Peak normalization](../sdk/portable-dsp/README.md#normalize-a-wav-to-a-target-peak)

An independent MCP client used the filename returned by normalization to compare the original and output WAV files. It verified peaks for each window and RMS over the entire file. [Compare levels after normalization](../sdk/portable-dsp/README.md#compare-levels-after-normalization)

The standalone CLI applies linear fades at the start and end of mono or stereo PCM16 WAV. Windows and Ubuntu checks verified PCM across a 4,096-frame processing boundary, fade endpoints and preservation of files. Local JSON and MCP also write a new faded WAV within the configured audio folder. Windows verified both adapters' output PCM and refusal to overwrite. [WAV fades](../sdk/portable-dsp/README.md#fade-the-beginning-and-end-of-a-wav)

An independent MCP client passed the filename returned by extraction to the fade tool. The output matched the expected PCM and preserved both the original WAV and the extracted file. [Extract and fade a clip](../sdk/portable-dsp/README.md#extract-a-clip-and-fade-its-edges)

The standalone CLI converts stereo PCM16 WAV to mono PCM16 WAV by averaging the left and right channels. Windows and Ubuntu checks verified PCM including cancellation, rounding and processing boundaries, as well as sample rate and frame count. Local JSON and MCP also convert WAV. Windows checks verified channel count, output PCM and refusal to overwrite. [Convert stereo to mono](../sdk/portable-dsp/README.md#convert-a-stereo-wav-to-mono)

An independent MCP client sent the converted file for inspection and verified mono peaks by window and RMS over the entire file. [Measure after conversion](../sdk/portable-dsp/README.md#measure-the-mono-wav-after-conversion)

Standalone CLI inspection can optionally measure DC offset for each channel. Windows and Ubuntu checks verified positive and negative values across the full file and selected ranges, empty ranges and PCM16 limits. Local JSON and MCP can request DC offset with `includeDcOffset`. Windows and Ubuntu checks covered schemas, ordinary inspection and peak comparison. [Measure DC offset](../sdk/portable-dsp/README.md#measure-dc-offset-in-a-wav)

The standalone CLI corrects DC offset in a PCM16 WAV and writes a separate WAV. Windows and Ubuntu checks verified reference PCM for mono and stereo, measured offsets before and after, clip counts and preservation of the input. Local JSON and MCP also correct DC offset. Both systems verified output PCM, remeasurement and refusal to overwrite. [Correct DC offset](../sdk/portable-dsp/README.md#center-a-wav-around-zero)

The standalone CLI trims leading and trailing frames at or below an explicit peak threshold and reports the retained PCM and its original starting frame. Windows and Ubuntu checks covered processing boundaries, frames equal to the threshold, zero-frame output and refusal to overwrite. Local JSON and MCP also trim audio. Both systems verified frame metadata and inspection of zero-frame WAV. [Trim quiet audio from a WAV](../sdk/portable-dsp/README.md#trim-quiet-audio-from-the-ends-of-a-wav)

A client can pass the filename returned by trimming to the fade tool and retain the original starting frame and output frame count. Independent MCP clients on Windows and Ubuntu verified final PCM and rejection of an invalid fade range. [Fade a trimmed clip](../sdk/portable-dsp/README.md#fade-a-trimmed-clip-and-keep-its-source-position)

The standalone CLI can export either channel of a stereo PCM16 WAV to a mono WAV. Windows and Ubuntu checks verified reference PCM, empty input and refusal to overwrite. Local JSON and MCP also export individual channels, and both systems verified left and right output. [Export a single channel](../sdk/portable-dsp/README.md#export-one-channel-of-a-stereo-wav)

The standalone CLI joins mono PCM16 WAVs of matching sample rate and length into stereo. Windows and Ubuntu checks verified left-right order, reference PCM, refusal of mismatches and refusal to overwrite. Local JSON and MCP also join them. Both systems verified identical PCM after splitting and rejoining the two channels. [Join mono WAVs as stereo](../sdk/portable-dsp/README.md#join-two-mono-wav-files-as-stereo)

An independent MCP client matched the extracted left and right files using their names and channel metadata. Rejoining reproduced the original PCM, and swapping the inputs swapped the output channels. [Split and rejoin stereo](../sdk/portable-dsp/README.md#split-and-rejoin-a-stereo-wav-with-mcp)

The standalone CLI concatenates PCM16 WAVs with matching sample rates and channel counts in playback order. Windows and Ubuntu checks covered PCM, the join, empty inputs and refusal of mismatches. Local JSON and MCP also concatenate WAVs. Both systems verified concatenation of extracted files, input order and empty inputs. [Append WAV files](../sdk/portable-dsp/README.md#append-one-wav-after-another)

The standalone CLI reverses PCM16 WAV frame order. Windows and Ubuntu checks verified processing boundaries, channel order and empty input. Local JSON and MCP also reverse WAVs. Both systems verified two reversals and file preservation for mono, stereo and empty inputs. [Reverse a WAV in time](../sdk/portable-dsp/README.md#reverse-a-wav-in-time)

The standalone CLI can add a specified number of silent frames before and after a PCM16 WAV. Windows and Ubuntu checks verified PCM, the starting position of the original frames, empty input and refusal of over-limit requests. Local JSON and MCP also add silence. Both systems used the returned frame metadata to extract the original PCM. [Add silence to a WAV](../sdk/portable-dsp/README.md#add-silence-to-the-ends-of-a-wav)

The start and length returned by silence padding let a client extract the original audio with its original silence intact. Independent MCP tests on Windows and Ubuntu verified frame metadata and equality with the original PCM. [Recover original frames with MCP](../sdk/portable-dsp/README.md#recover-the-original-frames-after-adding-silence)

The standalone CLI inverts the polarity of all channels in a PCM16 WAV, or one channel of a stereo WAV. Windows checks verified left and right output PCM separately, processing boundaries and saturation counts. [Invert WAV polarity](../sdk/portable-dsp/README.md#invert-the-polarity-of-a-wav)

Local JSON and MCP stdio expose the same polarity inversion. An independent Windows MCP test verified input and output schemas, generated PCM, saturation counts and preservation of the input WAV. [Invert WAV polarity](../sdk/portable-dsp/README.md#invert-the-polarity-of-a-wav)

MCP can invert one channel and then downmix to mono. Windows checks verified cancellation of identical waveforms and the residual at the PCM16 limit. [Cancellation after inversion](../sdk/portable-dsp/README.md#check-cancellation-after-a-polarity-inversion)

MCP provides output schemas for successful WAV inspection and gain results. An independent Windows client verified that the schemas match the actual results.

The optional CLAP example uses an installed Portable DSP library and the official CLAP 1.2.7 headers to change stereo Float32 gain at specific frames. On Windows the test host loaded the `.clap`, verified separate and in-place output, and restored gain saved through the CLAP state extension in a fresh instance. Independent DAW testing and VST3 and AU integration were follow-up work for this example. [CLAP example](../sdk/portable-dsp/README.md#build-the-optional-clap-gain-effect) · [Save and restore state](../sdk/portable-dsp/README.md#save-and-restore-the-clap-gain)

On Windows the independent `clap-validator` 0.4.1 passed 32 checks and skipped 12 inapplicable checks. It covered byte-identical state, short processing blocks, automation and input/output buffers. [Independent validation command](../sdk/portable-dsp/README.md#run-independent-clap-validation)

In the Windows test host, the automation in an active block did not overwrite a gain restored concurrently for the next block. Reopening an actual DAW project remains unverified. [State restoration check](../sdk/portable-dsp/README.md#save-and-restore-the-clap-gain)

`process_planar` on `GainSmoother` and `Delay` can keep the input arrays intact and write to separate output. Exact input and output aliasing for one channel is handled in place. The processors reject partial overlaps and overlaps across channels before processing. Windows checks matched in-place and separate-output samples. [Input and output buffers](../sdk/portable-dsp/README.md#write-to-separate-output-buffers)

`GainSmoother::process_planar` and `Delay::process_planar` process per-channel Float32 arrays directly. Windows checks compared split blocks, midstream buffer layout changes and state after rejected null channels or invalid layouts with interleaved processing. [Per-channel buffers](../sdk/portable-dsp/README.md#process-separate-channel-buffers)

`portable_dsp::GainTimeline` maps the host's schedule in absolute frames to `GainRampEvent` entries for each block. The caller specifies the output array capacity. A capacity error reports the required count and preserves the array. `restore_before` restores `GainSmoother` state immediately before a frame without reprocessing audio. Windows verified that output after seeking matched continuous playback. Restoring delay history and integration with plug-in formats were follow-up work. [Map schedules to audio blocks](../sdk/portable-dsp/README.md#map-scheduled-gain-to-audio-blocks) · [Restore gain after a seek](../sdk/portable-dsp/README.md#restore-gain-after-a-seek)

`portable_dsp::process_gain_events` switches fixed gain at frame offsets and carries the last value into the next block. `portable_dsp::GainSmoother` applies the same offset convention to linear amplitude ramps with specified frame durations that can cross blocks. Standalone C++ applications can call both. Event bridging for specific host formats was follow-up work. [Change gain at a frame](../sdk/portable-dsp/README.md#change-gain-at-a-frame-within-a-block) · [Ramp gain across blocks](../sdk/portable-dsp/README.md#ramp-gain-across-block-boundaries)

`sdk/portable-dsp` began as a C++17 source preview for applying fixed linear gain and fixed-length delay in place to Float32 buffers independently of OSTF document loading. The public entry points were `portable_dsp::process_gain` and `portable_dsp::Delay`. On Windows a copy of this directory was built and installed in isolation, and another CMake project linked to `PortableDSP::portable_dsp`. Split stereo blocks matched the output and delay tail, and reset restored silence. Graph execution, instruments and host format adapters were follow-up work at that checkpoint. [Standalone build and API](../sdk/portable-dsp/README.md)

<a id="portable-dspの音声出力"></a>
## Portable DSP audio output.

In both SDKs, the fixed and candidate straight line gene and delay graph can be executed from the initial state. Comparing the sample units by known stereo signals, check the output range when interrupted with two-frame tells and correction quantities, non-limited input and overflow. Fixed case 04 instrument and complex effects, production whole pronunciation mix, and the realization of the parameter stream are left work.[Conditions of SDK.](../sdk/API_REFERENCE.md#render-a-serial-portable-dsp-graph)

<a id="再現性の観測記録"></a>
## Register of Reproduction.

The observation creation in fixed Reproducibility 1.0.0 corresponds to the comparison of local asset storage byts and JSON values. Conditional claims, process re-execution, and observation re-publishment to the candidate Package Evidence are traced as a different path.[Create an API.](../sdk/API_REFERENCE.md#record-a-packaged-equality-observation)

<a id="expressionの数値処理"></a>
## Number of Expression Processing.

For fixed and candidate Core note, both SDKs can create a run report from one interpretation maping. Treatment of the imperative rains, competition of the highest priority, weight-based average, matching round and host limit judgment. Multiple maping, play-on Visit, Production and singing destinations, the adoption of editing continues to be traced individually.[The API.](../sdk/API_REFERENCE.md#interpret-a-source-tick-note-velocity)

If you read individual trains, you can handle both the fixed version and the 6.0 candidate Source Tick in both SDKs. Fixed case 03 lineary subsidies, stage subsidies, range ends, point upgrades, wrong basic vocabulary and point lines are tested by common input.[Fire and limitations.](../sdk/API_REFERENCE.md#sample-an-expression-source-lane)

<a id="固定版交換形式と60候補の境界"></a>
## Fixed version exchange format and limit of 6.0 candidates

The SDK Contract 17 operations. `sdk/SCOPE.json` and `STATUS.json` and track them. Partly implementation has a process that can actually be called. For example, the recipient side of distributed editing can use original accumulation, preparation, accumulation, confirmation, and destruction, and the host is responsible for approval and sustainability. The processing of creating a complete editing proposal on the sending side is traced independently from the receiver’s check. The scope of each operation. [The SDK Contract](../sdk/API_REFERENCE.md#sdk-contract-coverage) to see.

The second limit comparison of the candidate version is covered by the Source Tick, the Performance Tick of Limited Visit, and the Source Frame of the PCM asset. Source Frame solves Production’s asset ID and package bonds and verifies that WAVE’s frame number, channel number and rate are consistent. The corresponding symbolization is a 8/16/24/32-bit full PCM monoral stereo.[Examples of assets.](../sdk/DEVELOPER_GUIDE.ja.md#音声素材の末尾から03秒を選ぶ)

The production input test is targeted to the candidate OSTFP’s active Package Evidence 0.1.0. Both SDKs return the context ID, original byte and complete ZIP ID and return the diagnosis when the dependent resources are unresolved or not the same as the recorded ZIP.[Use of example.](../sdk/DEVELOPER_GUIDE.ja.md#生成入力を選び同じファイルで再開する)

The candidate Expression/DSP will inherit a fixed version of the structure on the basis of the interpretation report and the relationship and basis of alternative sound sources. When a fixed 5.4 stored alternative sound source is opened, both SDKs return the author's statement and the Production choice individually. The re-publishing and sound comparison of the implementation reports will require proof of implementation for each subject.[The Rules of Heritage](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md#54の各系列を60候補と併用する場合)

TypeScript and Python can be obtained from the fixed, first project and candidate OSTFP, with a single-intentionally declared Score or matched document by SHA-256 by matching. If there is an unknown name space extension in the candidateExpression and Portable DSP, this operation requires an original document and a change in score requires separate dependence confirmation.[Obtaining the API.](../sdk/API_REFERENCE.md#read-a-declared-ostfp-document)

Distributed Report Format 2 preserves the declarations obtained from npm and wheel as a separate JSON. How to find an audit that responds to this statement.[Procedure of verification of the distribution version.](RELEASE_POLICY.ja.md)to see.

TypeScript and Python returns the SDK’s own Implementation Profile 1.0.0. The initial declaration deals with single Lite 1.0.0 and Core 5.4.0 dual-direction conversions, which can get the range of responsibility and function IDs.[API and target range.](../sdk/API_REFERENCE.md#describe-this-implementation)

The candidate catalog v3 allows the host to identify the original code required for verification of each fixed version from the same-packed booklet and locks. Windows compatibility tests download the required schemes directly from the stage 5.4.0 ZIP.[Composition of Distribution.](../spec/6.0/DRAFT_SCHEMA_BUNDLE.md)

The fixed version of the scheme applied for seven types of documents. The test tool of the candidate scheme verifies the performance reports of the fixed Lite Conversion API in the definition of the Conversion Report. It also tests the structure and version for fixed version generating requests, exchange messages, inventories, implementation profiles, and Plugin Context. SDK operations can be performed according to the range of each API.[Identification and Standards.](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md#独立して交換する固定版文書の識別)

<a id="候補midi-take-groupの検査"></a>
## The MIDI Take Group.

Both SDKs use the same diagnosis when transitioning from a fixed version. The scores selected by the no-sound Comp will return to their original job with the candidate → fixed → draft → candidate, and the reference end will remain positioned in the transition plan of the single/OSTFP. I confirmed the refusal to this journey and writing in the source test of Windows.

TypeScript and Python’s candidate Core testing share the fixed version of Take Group and Clip Choice testing. Validator applies the same rules to single Score and Manifest’s Score members. The preserved candidate clip and the no-sound comp in the selection used to verify unresolved comp references, the test limit, and the handling of the input version with both SDKs.[The API Reference](../sdk/API_REFERENCE.md#candidate-midi-take-group-validation) · [Diagnostic examples.](../examples/sdk/validator-diagnostics.ja.md#midiテイクの選択を確認する)

<a id="候補ostfpのc同梱文書照合"></a>
## C++ of the OSTFP candidate document.

The C++ clear verification API combines the candidate OSTFP’s Production Session, Musical Expression, Portable DSP version and Score references, and also tests the declared Production dependency. While accepted the normal example of typecrypt generating in Windows and updated the Manifest hash, the Expression reference modification rejected the old example. Portable DSP's version disconnection and Production dependency disconnection will be examined in the rejection case of the shared candidate. In CI 46263010073, Ubuntu-macOS native jobs, Python obtained the full byte of the binding factor and rejected length disconnection, while C++ obtained the same factor SHA-256 from the Deflate re-save version. In the unclear-binding input, it was confirmed that Windows's TypeScript, Python and C++ do not solve the document reference. CI 46263123489 also passed the Ubuntu-macOS native job, and Rust returned the bonded asset without confirming the asset. The longitude and media types of the same different asset erroneously linked confirmed refusal in Windows's TypeScript, Python, C++.

<a id="cの和声読み取り検査"></a>
## C++ Harmony Testing

In the candidate OSTFP test of Ubuntu and macOS, we confirmed the rejection of the Chord ID (46243278644), the acceptance of the Scale object that identified the same ID as Chord and the rejection of the case that identified as Notes (46243354963), the rejection of the absence of pitch 0 in the harmony Scale (46243414264) and the normal case of the Scale of the entire song, the identification collision and the rejection of pitch judgment (46243474208). The harmony summary returns the described pitch, written sound name and explicit reference between the ID of the Chord Scale and the Tick area. In both OS, the target output (46243741183), the main sound and root sound and pitch (46243805162), the Chord vocation (46243873243) including repeated sound and zero speed, and the entire song’s Scale output (46243959419) were matched with the original candidate score. Multi-object order and speed sequence disregard have been confirmed in both OSs (46244373067). Scale, which was derived from the key in the same CI, confirmed the recovery by the change of time, unconformity, unknown mode, unresolved competition at the same time, and subsequent change. 7 Mode all pitch output is combined in both OSs (46244442985) Improvisation Direction’s harmony Scale reference, repeat refusal within range and repeat acceptance outside range (46244669035) and the entire song and explanation Scale reference (46244741717) have been confirmed in both OS. Effective Key's all-zone examination (46244803566) also passed on both OSs, end-to-end changes were accepted and refused to enter the area. The automatic choice of the general harmony Scale is not implemented.

<a id="cのtrack-direction読み取り検査"></a>
## C++ Track Direction Reading and Testing

The candidate OSTFP’s Ubuntu macOS Native Test confirmed the length range of phrasing (46245115825), vocalFreedom’s Voice Reference (46245173810), and alternative lyrics Phrase’s documentary membership (46245224766). The listing value of phrasing is also confirmed on both OSs (46245289218). The public summary points and areas, play-roll and sound fields and Improvisation parameters are output-fitted in both OSs (46245508808, 46245577466). Phrasing, including small number onset density, and vocalFreedom output, including alternative phrase columns, are also combined with Ubuntu macOS (46245654255, 46245732533) . The test of vendor identification is confirmed. Frases generated from Direction, the choice of lyrics, and rendering are outside of this reading.

<a id="cのmidi読み取り検査"></a>
## C++ MIDI Reading and Testing

The OSTFP was tested on Ubuntu and macOS. The logical bus and mode MPE zone range (46242525094) , event absolute Tick (46242582254) , Pitch Bend value (46242641234) , Note reference (46242707208) and clear Note channel (46242779192) passed. On the top MPE zone, members accepted the Note channel and rejected the master (46242855732; both OS). Physical port allocation and MIDI playback are not included in this range.

<a id="候補scoreproduction編集の検証範囲"></a>
## Score and Production Editing Certificate

The target version is Core 6.0.0 candidate, Manifest 2.0.0 candidate, and Production 0.8.0 candidate if matched. Showing the operations carried out on the development version SDK of TypeScript and Python.

| Operations | The OSTF | OSTFP | The test performed. |
|---|---|---|---|
| speed change. | Direct Notes, Multi-Clip, Output Notes of the specified Comp | the same object. Pre-examination requires package review and ZIP ID. | Respect the values of time and time storage and refuse to compete with Notes outside the range. Keep the asset, production reference, and tool status in compatible configuration. |
| Added scale. | Read the host created code and add to the specified range. | Keep the same proposal. Refusal to compete in reference hosts | Anonymous VST3 offers are confirmed and re-readed in both distribution SDKs. Restore the original ZIP. |
| Notes Divided | Directly divide the Note and add the Harmony Scale reference to adding pieces. | Keep Production, Asset and Limited Performance Plan. | Both distributed SDKs re-read output of each other and score bytes are consistent. Keep the three Visit Comp choices and no-sound designs and refuse unresolved Direction replacement. |
| Production host expansion | Production is packed in the package. | Read, register, replace, delete, and transfer of reviewed data | Connect the original ZIP and transition ZIP ID and keep the score. Dependent document with Production reference refuses to update. |

The committee 0c7b444, which removed the product-indicated audit scores, passed the isolated npm wheel distribution audits and distribution results of Ubuntu and macOS. Windows's previous scale proposal test by anonymous VST3 was recorded in sdk-distribution-P8Oao1, and the additional test for limitedVisit was recorded in sdk-distribution-THIOzk. Dependency from each operation. [The API Reference](../sdk/API_REFERENCE.md) to see. [Distribution Audit 46239525070](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46239525070)

**Planning document · Starter 0.1.0 · 2026-11-26**

<a id="固定54から継承する系列と候補検査"></a>
### Serious and candidate trials from fixed 5.4

| The Compatible Book Series. | Form and scope of the candidate. |
|---|---|
| The OSTFP Manifest | The Core `6.0.0` and Manifest. `2.0.0`and The candidate Reader will match the actual member version, SHA-256 and clear asset binding. |
| Production Audio Model Plugin Context | Production `0.8.0` The Audio Model Scheme. Check the stored reference and local status. Plugin execution and sound reproduction requires another test on the product side. |
| Music Expression and Portable DSP | The candidate `1.1.0` In the same package document, score references and asset bonds are checked. Sound processing and expression performance is another appropriate item. |
| Distributed Session | Ready for a Snipshot. `0.1.0` Test the scores and boundaries to the plan. The fixed 0.7 event series has different versions of connection. |
| Generative Music and Reproducibility | Proof of the candidate. `0.1.0` Check the record of fixed documents. Not to show all the activity of the fixed profile in the candidate's proof readings. |
| Common, Musical Model, Notation, Interchange and Special Tracks | Fixed 5.4 dependency scheme is packed with the candidate's public scheduled layout. Relationship testing varies by series. The candidate single score, including Interchange 1.0, complies with the Source resource ID and SHA-256 declaration. In both SDK’s source compliance tests, reference establishment, lack and digest disconnect was confirmed. The candidate Reader will test the references on the Lyrics of Special Tracks, the Vocal Coral Reference, the Musical Model’s Clock End Point, and the Notation score. The Clock End Point and the Span Anker confirmed the acceptance and rejection of single Score and OSTFP in both SDK isolated distribution Validator. Clear designation and automatic judgment diagnosis JSON and end code. |
| Generation Exchange, Efficient Exchange, Implementation Profile | Track the fixed standard schemes and implementation proofs for each series in the conformity book. The candidate Core/OSTFP Validator approval does not determine the correspondence of the exchange protocol or Lite conversion as a whole. |

[19 Series of Compatibility Books.](../../../../registry/conformance-inventory.json) · [Candidate scheme and fixed dependence.](../spec/6.0/DRAFT_SCHEMA_BUNDLE.md)

Independent history verification of Fixed Distributed Session 0.7 includes the input of reliable prepared documents and arranged events. In both isolated distribution SDKs, the same state, Visit and modification was introduced, and the full bit received the same re-sending only once. Common checkpoint savings work was matched in both source tests. Prepared documents in the candidate package and fixed 0.7 history verification and storage are treated by another API contract.

In the local SQLite distribution test, TypeScript reopened the closed DB in Python and re-readed the events identified by Python in TypeScript. The participant ID and the watch anchor provided by the host are entered in SDK verification. Participant certification, clock synchronization, communication delivery, and product-indicated failure recovery require individual appropriate testing.

Rust SDK’s asset references, Score Summary, Prepared Session, and Package Evidence’s run read range are in the correspondence book. `rustReaderEvidence` see.A ledger inspection is used to verify the presence of tests.Current status [SDK feature catalog](../../../../sdk/features/README.md) to see.

This table maps the seventeen conceptual entry points in the adopted OSTF 5.4 SDK Contract to implementation work. It is not an Implementation Profile and is not evidence that those APIs execute. Method names are conceptual; Python, TypeScript and later bindings may use their language conventions while preserving observable semantics.

The [SDK scope](../../../../sdk/SCOPE.json) records observed Windows x64 runtimes, Core and Manifest versions, and the bounded operations covered by the installed-package audit. The scope lists no native module conformance claims. The [development status](../../../../STATUS.json) records work beyond those audit cases.

## 1. Seventeen entry points

The 2026-11-28 local verification ran the formal TypeScript 5.9.3 build and 45 built-output tests, plus 36 Python 3.13.9 tests. Locally installed npm and wheel builds both passed the Validator and Converter smoke tests, including the successful PCM audit case and six shared CLI diagnostic cases. These results cover the exercised actions and are recorded in `STATUS.json`.

Both SDKs read Implementation Profile 1.0, match a single offer and resolve native Reproducibility 1.0 claims and observations. They check resource bytes, byte or JSON equality, and peak or RMS error for signed 16-bit and packed 24-bit PCM WAVE within compatible frame windows. Reported status is checked separately from measurement values and domains. Optional checks cover reachable dependency bytes and edges, Process and environment references, environment artifacts and external method or protocol bytes. Other PCM decoders and runtime negotiation remain open.

Baseline Special Tracks 1.0 reference inspection is authored in both SDKs, sharing vocal ownership checks with draft Core and wired into staged OSTFP and standalone Core CLI validation. TypeScript checks lyrics/voice/chorus references, collisions with Note and alternate-title IDs, an unresolved performance Note, and exact Score preservation in an OSTFP round trip. C++ candidate Score overview also rejects Special Tracks ID collisions with selected Core declarations. Ubuntu and macOS CI 46239525070 verified rejection when a song alternate title reused the profile ID. Follow-up CI 46239773895 also verified that the same ID in an opaque Score field does not change the overview on either OS. CI 46240003804 verified that a colliding Clip Choice candidate ID is rejected and a distinct ID permits reading the same overview on both platforms. C++ native candidate CI 46240211757 also verified rejection of duplicate Note IDs across clips on Ubuntu and macOS. Follow-up runs 46240352954, 46240419559 and 46240480301 verified duplicate Clip IDs across tracks, Clip–Track collisions and Section–Track collisions on both platforms. C++ CI 46240620609 verified rejection of Voice–Track ID collisions on both platforms in the Special Tracks read path. CI 46240737614 verified rejection of an unresolved explicit Vocal Performance Note reference in a candidate with Special Tracks on both platforms. On Ubuntu and macOS, CI 46241157184 verified lyric parent and alignment references and a positive no-profile score; CI 46241230316 and 46241314997 verified explicit vocal ownership and phoneme note rejection. Ubuntu and macOS native CI 46241702278 verified both pitch gate endpoints and normalized breath intensity. Ubuntu and macOS CI 46241791277 verified rejection of an unresolved Vocal Performance Voice when the lyrics block is absent. Ubuntu and macOS CI 46241991617 verified acceptance at the maximum safe Clip end tick and rejection one tick beyond it. Exhaustive coverage of the inherited Core ID namespace remains open.

The staged 5.4 OSTFP Validator now invokes the bounded active Generation Context comparison after Interchange checks. It compares exact musical documents and resolved dependencies under the existing package limits. This coverage applies to parent/snapshot freshness and leaves full Generation Exchange conformance open.

| Conceptual entry point | Planned stage | First bounded implementation | Evidence/behavior needed before advertising the corresponding action |
|---|---|---|---|
| `openProject` | M1 | Partial: Core 5.4.0 metadata and original bytes; bounded ZIP32 and ZIP64 with data descriptors, Manifest 1.4.0 member hashes and explicit local resource bindings. Manifest closed shapes, recognized supplement identities and pinned Unicode 15 ZIP path collision checking are authored. Resource declarations, explicit binding omissions and the Reproducibility resource dependency graph are authored. Selected Expression and DSP reference sites report local binding status. DSP references also report declared coefficient length and sample-window metadata issues for direct graph inspection. Static portable device selection, typed ports, instantaneous cycles, authored output ancestry and loop ranges are covered by bounded reports. Production slot ownership, effect/utility width and required sidechain inputs are inspected statically. The declared Production route graph reports unresolved links and combined cycles. Saved Audio Region selection reports direct source prerequisites and separates candidates and inactive Comp outputs. Native state and retained render association checks preserve their independent availability and selection. Finite audio Visits have scoped Comp selection, source and Visit-relative Tick slices, boundary markers and ideal fit and native frame coordinates, and native declared-window exhaustion. Free live audio launches support caller-supplied selection inputs and explicit saved fallback. Production automation can be queried at original source Ticks and combined with saved Audio Region and device selection for local playback prerequisite inspection, including bounded output/send/sidechain gates, master reachability and Solo/SoloSafe source selection. A bounded finite Visit query combines the Comp choice, original phase and Production state at the mapped Tick, with separate Core Track eligibility. Full payload schemas, combined temporal playback state and broader semantic reading remain open. | Retains originals, diagnoses unsupported family combinations and missing resources, prevents caller mutation of frozen state; no implicit playback. |
| `describeCapabilities` | M1 | Both SDKs declare bounded offers for standalone Lite conversion, source-clock Expression sampling, velocity proposals, serial gain/delay rendering and packaged equality observations. | Compare the family, version, action and limitations of the chosen offer against actual input. |
| `selectOffer` | M1 → M4 | Selects one declared match and reports examined offers, exact module and family versions, fixed Lite directions, declared limits and dependency availability. | Resolve additional feature vocabularies and live external dependencies within the host's actual supported scope. |
| `makeInventory` | M4 and Efficient Exchange 1.0.0 | Fixed 5.4 all projects and music snapshots to create a directory and BoundInventory original. Except for familiar history from parents, projections are also provided in both SDKs. | All members are binding. Projects maintain assets belonging to Score, Production, Expression and DSP. Extensions that may depend on other roles and history must be reviewed. |
| `readBlobRange` | M4 and Efficient Exchange 1.0.0 | Connect TypeScript/Python receipt requests and host’s authorized byte supply to meet requests `blobChunk` to create. | Identification of the full asset, area, responsive length and area hash. Access rights and storage are managed by the host. |
| `readFragment` | M4 | Explicit JSON selections from a pinned inventory. | Exact selected values and honest omission/dependency coverage; fragments never masquerade as complete projects. |
| `makeProposal` | M4 and Efficient Exchange 1.0.0 | Create a proposal original that can be re-tested on the recipient side from two closed music snapshots. Changes in documents and assets, permits and protection points. | Catalogs are transferred separately and the necessary assets are transferred in full job. The distinctive reception of the sending side is not implemented. |
| `stageProposal` | M4 | Local bounded staging under host authority. | Reconstructs the complete proposed state, distinguishes waiting/ready/rejected, retains transaction identity and leaves active music unchanged. |
| `queryTransaction` | M4 | Retained local transaction/outcome store. | Monotonic state, exact proposal identity, explicit expiry/unknown outcome; a query never creates a new edit. |
| `commitProposal` | M4 | Atomic commit of a completely staged local proposal. | Rechecks current base, scope and bindings; applies once with a durable outcome; old base and duplicate/conflicting idempotency are explicit. |
| `discardProposal` | M4 | Cancel/release uncommitted staging. | Does not undo an applied state or delete shared live assets; handles commit/discard race and unknown outcome according to the protocol. |
| `expandLite` | M3 | Exact Lite 1.0 to adopted Core 5.4 mapping. | Prescribed IDs, defaults, tick conversion, array order, sections/chords and omissions; no invented note voicing or phoneme timing. A future 6.0 target needs its own defined mapping. |
| `collapseToLite` | M3 | Strict representable subset plus explicit projection/loss mode. | Direction and loss report cover unsupported music/project data; retaining the original attachment does not make the projection lossless. |
| `interpretExpression` | M4 after M2 | One explicitly identified vocabulary/mapping and its numeric proposal. | Units, scopes, performance visits and equal-priority conflicts resolved as specified; no hidden canonical-music rewrite or universal emotional scale. |
| `renderPortableDsp` | M6 or a separately selected later milestone | Start with named primitive/domain support and an explicit numeric/time contract. | Actual supported processing, inputs/state, latency/tail and selected renderer; reading a graph or returning a stored WAV is not a rendering implementation. |
| `submitGeneration` | M4 | Job/candidate exchange client for one exact supported protocol/offer. | Frozen Request/capability/project identities, state and cancellation rules, candidate closure and clear separation from host adoption. A client is not a local AI engine. |
| `recordObservation` | M2 record handling; M4/M6 actual run integration | Preserve/read records and provide an authoring path receiving real observed data. | Origin, artifacts, environment and actual outcome are explicit. Expected fixtures stay `not-run`; callers cannot silently relabel them as measured observations. |

The original SDK Contract does not require all these entry points in one library or all at once. Additional idiomatic helpers such as save/export may be introduced with documented behavior; they must not change the native contract or imply unsupported operations.

## 2. Module/action matrix

The following is a development priority map, not a supported-capability report. The native actions remain independent: `read`, `preserve`, `write`, `edit`, `render`, `generate`, `convert`, `exchange`.

| Module | First useful development target | Later work that remains independent |
|---|---|---|
| `basic` | M1 bounded inspection and original-byte export; M2 scoped song-reference validation started. | Full-module interpretation, exact supported versions and larger input limits. |
| `midi` | M2 explicit note/event/time interpretation and scoped edits. | MIDI import/export direction, performance realization and sound-engine selection. |
| `notation` | Preserve unmodified data and references early; interpret as required by edits. The [MusicXML reference hosts](../examples/sdk/musicxml-playback/README.md#tempo-import-ostfp-save) agree on competing saves, exact Undo and Redo, and SQLite receipts for standalone Core and OSTFP with static routing. The [multi-region Save examples](../examples/sdk/musicxml-playback/README.md#multiple-recordings-save) verify re-review after a Manifest-only save, a replacement WAV or a region move. The [offline DAW capture check](../examples/sdk/musicxml-playback/README.md#daw-tempo-capture) verifies five OSTFP states and ten pre-fader WAVs at 12 kHz or 48 kHz, checking both PCM samples and RIFF structure. Its [diagnostic fixtures and four-language guide](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md#diagnostic-fixture) run at both 12 kHz and 48 kHz in the Ubuntu develop check, with one report per rate. The local adapter runner can require the save trace and both timing approvals with `--require-evidence`. | Independent DAW capture and audio output, other time-dependent Production state, automatic MusicXML conversion, notation presentation and layout implementation. |

[Worker v1](../../../../examples/sdk/conversion-host/README.md#en) · DAWproject 1.0 ↔ Core · Core → SVP 100 / VSQX 4 / USTX 0.6 · Independent C++20 sample only. Studio integration has not been verified.

[DAWproject Python CLI preview](../examples/sdk/dawproject-cli.md#en) · Develop Python CLI, 1–8 tracks. Reopens 24 notes and velocities, checks both XML schemas and refuses stale approvals. Windows x64, local wheel only. No DAW verification.

[Vocal exchange preview](../examples/sdk/vocal-cli.md#guide) · Python CLI preview, LibreSVIP 2.9.3. Rechecked timing, pitch and lyrics on 3 tracks and 24 notes, including direct exchange between four formats. Python CLI preview, Shift_JIS kana. VSQ 3 tracks/24 notes, UST 1 track/8 notes. Checked all 30 directions between six formats on a solo voice. Trusted inputs only. No tuning or editor playback verification.

[Stable MusicXML import](../examples/sdk/musicxml-playback/stable-import.md) covers opening tempo into Core and one mapped finite repeat into Core or supported OSTFP. Windows x64 replay matched 13 SDK 1.1.27 outcomes. Development adds 10 playback tempo boundary and malformed-input cases. MXL and full notation round trips remain outside the contract.

[MusicXML interchange](../examples/sdk/musicxml-playback/roundtrip.md) has a stable develop profile for uncompressed XML and single-score MXL. The [stable develop Python CLI export contract](../examples/sdk/musicxml-playback/export.md) checks the candidate before writing. Seven installed CLI outputs match the pre-check baseline byte for byte. The writer and experimental standalone reader cover 1–8 aligned parts with one staff or two piano staves per part. Re-export compares normalized XML before writing Core. Windows x64 tests cover note gates, cross-staff chords and ties, pickups, meter changes, tuplets and tempo. The flute and piano example combines 12 and 4 divisions per quarter. The eight-part test covers tuplets, ties and meter changes. [Choir input](../../../../examples/sdk/musicxml-playback/choir-input.musicxml) exercises two verses, five text components, three vocal voices, Unicode and a half note on beat two of 3/4. Export spells it as tied quarters. The [double-dotted example](../../../../examples/sdk/musicxml-playback/dotted-input.musicxml) keeps one lyric and one 1680-tick gate across an eighth tied to a dotted half. Tests cover five dotted values and reject inconsistent or styled dots. The [triad](../../../../examples/sdk/musicxml-playback/chord-input.musicxml) retains the middle pitch lyric across three segments. Two and eight simultaneous double-dotted notes also round-trip. Nine pitches or unequal releases are refused. The [rests example](../../../../examples/sdk/musicxml-playback/rests-input.musicxml) keeps separate eighth rests, a dotted quarter rest and two half rests in a silent bar. A second voice is checked independently. [External conversion requests](../examples/sdk/external-conversion.md#plan) from devices or LLM tools are planned only. Lyric extensions, phonemes, layout, general repeats, multi-resource MXL and host playback remain open.

The Conversion API in TypeScript, JavaScript and Python previews and stages the opening tempo from uncompressed MusicXML 4.0 against an existing standalone Core 6.0.0 score. The distribution fixture compares the result reports, exact candidate bytes, and omission locations. [Opening tempo API](../sdk/API_REFERENCE.md#import-an-opening-tempo-from-musicxml)

The installed packages compare strict refusal for playback dynamics and a partial tempo candidate for an allowed pedal omission in the selected sound element. [Conversion walkthrough](../examples/sdk/musicxml-playback/README.md#inspect-the-initial-tempo-before-importing)

TypeScript, JavaScript and Python preview and stage one finite MusicXML repeat in standalone Core or a bounded OSTFP using an explicit measure map. For both static routing and the native PCM recording fixture, the isolated bindings match the previews and candidate ZIP bytes. [Repeat API](../sdk/API_REFERENCE.md#import-one-finite-repeat-into-ostfp)

The MusicXML repeat reader derives a bounded playback order for one explicit repeat and optional first and second endings. The fixture replay checks that the derived order agrees with actual Core Visit note gates. Multiple or nested repeats, jumps and partial agreement between parts need further conversion work. [Repeat order reader](../examples/sdk/musicxml-playback/README.md#repeat-order-reader)

The MusicXML reader also builds an exact-tick Core Visit plan when supplied with the target PPQ. The reference checks chord and grace note cursor behavior, backup and forward across voices, divisions changes between measures, cross-part agreement and rejection of fractional measure ticks. [Core Visit source ranges](../examples/sdk/musicxml-playback/README.md#repeat-order-core-visits)

The standalone Core reference stages an approved repeat plan using explicit Notation measure and timeline section IDs. It verifies the source ranges and all three input digests, preserves other score bytes and checks the candidate with the Core Visit reader. [Preview and stage a repeat](../examples/sdk/musicxml-playback/README.md#repeat-order-core-stage)
| `vocal` | Preserve Core lyrics, Voices and Special Track references. | Aligned lyric/phoneme edits, external singing engines and actual resynthesis. |
| `audio` | Preserve source bytes and descriptors without decoding or executing them. | Region/edit-plan execution, pitch operations, source isolation and explicit executable domains. |
| `production` | Preserve channels, devices, routes, automation and inactive alternatives. | Routing-aware edits, Take/Comp selection, actual processors and playback. |
| `generative` | M4 request/candidate read/write/exchange client. | Provider execution, actual generation, result assessments and authorized host adoption. |
| `expression` | Preserve exact companion and vocabulary dependencies. | M4 bounded interpretation and accepted concrete edits. |
| `portable-dsp` | Preserve graph/resources and explicit selection. | M6 real execution per primitive/domain, numerical conditions and retained-render alternatives. |
| `reproducibility` | Preserve claim/observation distinction and exact evidence identities. | Record actual runs or comparisons only when they occur. |
| `lite` | M3 expansion, then independently bounded collapse. The independent Score-only projection is already authored. | Additional native target versions only after their mapping is defined. |
| `efficient-exchange` | M4 local resource/inventory/transaction implementation. | Network transport adapters, deployment and real multi-party interoperability. |

Preserving an opaque companion does not establish semantic `read` of that module. Editing a Core reference may require understanding a companion even if the UI only changes one note. Where that relationship is unsupported, a bounded SDK rejects or narrows the operation with explicit loss handling instead of silently deleting data.

<a id="候補coreの曲名副題編集と54互換投影"></a>
### Core's song name and subtitle editing and 5.4 compatible projections

| entrance | TypeScript and Python. | Conditions of Response |
|---|---|---|
| Single candidates of OSTF | Replace the song name, add, replace and remove the subtitles, and respond to a projection to the 5.4 single core. | The SDK editing requires the original SHA-256 and the job manager. Converter returns the input and output IDs and refuses to write up to the existing output. Projections require a full consistency of fixed 5.4 response range and re-transition. |
| Candidate for OTP | Replace the song name of Score in the package and add, replace or remove subtitles. Updates the bonds of dependent documents and project the corresponding assets and documents to 5.4. | For the conditions of each operation dependency document, see API reference. Save Render, evidence, and prepared session have individual conditions. |

In the candidate conformity exam, the Manifest declaration and full job of the Fixed Portable DSP Example 04 arbitrary supplementary document were matched after the candidate editing and after the projection to 5.4. In Windows, both SDK projections ZIP SHA-256 were consistent. The return test was also successful with the isolated distribution CI 46255458309 for Ubuntu 24.04 and macOS 15. The way to eliminate the unresponded arbitrary supplements in history and to fully restore the former ZIP from the candidate was also confirmed by both OS’s isolated distribution CI 46256197194. Removing the evacuation document from the 5.4 output of the current state and returning history ID counteract was verified in both Windows SDKs. JSON adds only modifications and declares the old SHA-256 entries, both SDKs `SDK.INVALID_MANIFEST` and refused it. The rejection case also passed by the isolated distribution of Ubuntu 24.04 and macOS 15 CI 46255726775 .

In the distribution CLI test using fixed Portable DSP Example 04 compares the 5.4 score projected from single OSTF and OSTFP for the same candidate Score editing and adding, replacing and deleting subtitles.

## 3. Capability record requirements

When an operation is implemented, record at least the following in implementation documentation and, when authored, the native Implementation Profile:

| Field or fact | Required treatment |
|---|---|
| Implementation identity/version | Name the actual code release/build being described. Starter version, specification version and SDK version remain separate. |
| Exact document families | List exact supported versions, not `latest`, a wildcard, or an assumed future 6.0 family. |
| Actions | List only the actions implemented within that scope. `read` does not entail `edit`, `render` or `generate`. |
| Complete/bounded scope | State missing constructs, conversion directions, primitives and domains. A helper type or parser skeleton is not complete module support. |
| Limits | Declare operational bounds in the relevant units; return a limit error rather than a truncated success. |
| Dependencies | Identify current available/unavailable/unknown processors, assets or permissions without granting authority. |
| Coherent offers | State combinations actually supported together. A consumer must not combine unrelated offers. |
| Evidence basis | Use `self-declared`, `authored-fixture` or `reported-observation` according to the actual basis. A source file alone supplies no runtime observation. |

The SDK coverage plan itself uses milestones, not the normative `claims`/`offers` shape. Do not serialize this roadmap as an Implementation Profile. A standard module-conformance claim needs the complete corresponding native structure and semantics.

## 4. Test/fixture design for later work

Cases should distinguish behavior that implementations might otherwise confuse:

1. Original bytes versus a JSON value reserialized with different whitespace/order.
2. A retained original archive versus a new ZIP containing equal member payloads.
3. A mutable caller buffer versus an immutable project/request handle.
4. An understood field versus an opaque preserved extension.
5. A full project versus a fragment missing protected or required dependencies.
6. One coherent offer versus a union of incompatible capabilities.
7. A current base versus an old base after Expression or DSP changed.
8. A received candidate versus a candidate adopted into the host project.
9. A planned/expected observation versus an actual captured result.
10. A mixed waveform with note labels versus independently editable source components.

Use the exact authored 5.4 fixtures as source material, but do not import their expected outcomes as newly measured passes. During later authorized checks, record language/runtime, code revision, fixture identities, command and result. Under a no-verification instruction, preserve the same cases and mark execution `not-run` without blocking authorized implementation.

## 5. Sources and version boundary

- [Adopted SDK Contract, sections 2–10](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/SDK_CONTRACT.md)
- [Adopted Implementation Profile, sections 3–10](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/IMPLEMENTATION_PROFILES.md)
- [Current staged development plan](DEVELOPMENT_PLAN.ja.md)

Both SDKs implement unverified preview and replacement of an existing standalone Core 5.4.0 subtitle value, sharing the byte preparation path. Subtitle insertion and explicit removal have unverified previews and writes for standalone Core and the same bounded OSTFP scope. Both SDKs also implement unverified OSTFP subtitle preview and replacement for the same bounded companion set as the title writer, and standalone title replacement pinned to the original SHA-256 and byte length. This operation preserves all source bytes outside the title value token and returns a separate byte artifact. Preview shares the replacement path and reports original and resulting identities, prior and proposed titles, and changed pointers. Package title previews inventory affected Score and Production digests and Manifest document descriptors, and share writer member preparation to predict target digests when review is unnecessary. Both SDKs also share stored ZIP32 sizing and output limit checks between preview and writing. Opaque and history-bearing documents require review before package edits. Both SDKs implement unverified minimal OSTFP title replacement that updates the Score digest in Manifest and emits stored ZIP32. The asset-aware variant preserves original local asset member bytes and binding descriptors. Both SDKs implement unverified title rebinding for current Production 0.7, Expression 1.0 and Portable DSP 1.0 companions. They update supported Score pins, any declared Expression or DSP Production pin, and the affected Manifest digests. Opaque extensions, Expression reports, DSP render alternatives and Production Audio Model data remain review-only.

The references become available after `python tools/bootstrap_baseline.py`. All future 6.0 changes must be traced to an actual draft decision and supported version binding. The existence of this plan does not define a new wire format.

Both SDKs implement unverified fixed-track event inspection with materialized Core MIDI Comp selection. Current Clip Choices with single-group membership are implemented and unverified. Both SDKs report unverified external MIDI entry warnings for eligible authored CC, Program Change and Pitch Bend before a continuous source run, with saved logical Bus lookup and bounded channel resolution. Entry-Tick order-key diagnostics cover untargeted Control Change, Program Change and Pitch Bend, with ties and unresolved routes reported. Both SDKs expose the final explicitly written value for each supported entry parameter on a resolved logical route, with tied final keys left unresolved. Both SDKs report unverified entry-local Bank Select and Program Change associations. Full device state remains deferred. Both SDKs implement unverified Core MIDI Comp map partition and source reference checks for fixed tracks. Both SDKs check Core Take Group Section anchor intersection and group-local acyclic parent Take references. The fixed-track event pass checks saved Core Visit selection references, including overrides outside the queried Plan or Visit. Production Audio Visit inspection shares the same saved-override pair and source-interval checks and validates group-local Audio Comp IDs. Core MIDI and Production Audio Visit inspection share Section anchor and parent Take validation. Both SDKs inspect Production Audio Comp coverage, Region references, and materialized output presence. Both SDKs check Audio Comp transition junctions, authored candidate Tick coverage, window overlap, and output-mode compatibility. For regions output, both SDKs check that every output overlap matches a declared linear transition and its saved fade-out and fade-in durations. Both SDKs check candidate and output fade totals and frame windows against declared audioSource metadata, including rendered outputs. Both SDKs report bounded crop-phase correspondence for transition-free regions-mode outputs with a single candidate assignment. Crop reports distinguish stored gain and fade-envelope equality, expose exact rational frame endpoints, and identify partial fades that the Region fields cannot represent. Both SDKs check overlapping candidates within an Audio Take, overlapping Audio Take Groups on one Production channel, and unmanaged Regions crossing a group range. Both SDKs validate saved live policies and selection-history sequence in Core MIDI and Production Audio Visit inspection, with the Audio live resolver sharing the same validation. Core Visit inspection checks group identities, owner Track IDs and saved active selections even outside fixed replay. Audio playback inventory reports invalid Take Group channel owners and retains missing-active diagnostics. Both SDKs expose a bounded Core Take Group Validator for group and Comp IDs, owning Track, saved active selection, and saved finite Visit overrides. Core and Production Validators share the finite Visit and source-range checks. The standalone Core Validator reports Clip Choice selection, candidate references, Take ownership conflicts, and bounded dependency diagnostics. The standalone Validator resolves current dependencies for all pinned Core 5.4 ref types. Non-current dependencies are preserved without requiring live reference resolution. Fixed Visit inspection uses the same dependency checks and reports affected fixed Tracks as unsupported when the shared Clip Choice dependencies are unresolved. The package Validator reports saved Production Audio selection issues with member paths and JSON Pointers, including saved Audio Visit override references and source-selector diagnostics. Core and package Validators attach pointers to saved live policy, history, Section anchor and parent Take diagnostics. Both Validators also report group and candidate interval conflicts, missing or out-of-range candidates, and unmanaged material intersecting a group. Both Validators also report Comp map gaps, overlaps, out-of-group intervals, and invalid source or silence references. They check materialized output presence and local ownership, managed membership reuse, saved flags, and overlapping MIDI output Clips. The Core Validator checks Note link endpoints and duplicate pairs, independent output Note IDs, and eligible output gates against explicit Comp silence. The package Validator shares Audio Comp transition-window, materialized overlap, and fade checks with Audio Visit inspection. Managed Region fade and source-window diagnostics point to the individual Region or declared asset field. Package crop diagnostics point to the corresponding output Region and include the bounded comparison evidence. Actual decoded-source coverage and transition crop correspondence remain pending. They also check Clip overlap within each Take or Comp, overlapping groups on a fixed Track and unmanaged Clips intersecting group ranges. They also check Core MIDI Comp Note links and enabled nonzero-probability gates against explicit silence. Full Comp output correspondence and external MIDI state restoration remain deferred.

M3 begins with unverified Lite 1.0.0 logical-value expansion in both SDKs. It emits Core 5.4.0 timeline, harmony, melody and untimed lyrics per the pinned rules. Both SDKs also decode bounded UTF-8 input, retain the original artifact, reject duplicate keys, and reject numeric rounding onto a valid timing grid. Opt-in serialization returns bounded Core bytes and source/output identities. Strict standalone logical-value collapse is implemented and unverified. Strict standalone byte conversion returns preserved source bytes, bounded output and both identities. Both SDKs expose bounded structural findings with reason codes and source JSON Pointers. Strict collapse now accepts a bounded Score-only OSTFP with an explicitly identified wrapper-only project ID and redundant title. Successful strict byte conversions can emit implementation reports tied to actual artifacts. Bounded rejected reports and explicitly authorized Song metadata projection are authored and unverified. Exhaustive loss analysis for general projection remains pending.

Strict byte-collapse structural refusals can carry a rejected implementation report covering detected findings only. Parse and limit failures and an exhaustive loss inventory remain outside this path.

OSTFP strict collapse now combines Manifest and Score structural refusal findings in a single bounded report, with each issue assigned to its source document. Candidate validation failures can produce a coarse refusal at the Score root. Precise source-local preparation diagnostics and lossy conversion remain pending.

Strict candidate construction now points to source fields for meter, tempo, Section timing, chord position/label, and note timing/pitch/velocity. Other early failures can still point to the parent or root. The allow-loss projection is limited to the explicitly enumerated metadata below.

Both SDKs implement unverified allow-loss projection for explicitly named standalone Song subtitle and description strings and the song-level languages array. It records every removed field and requires exact re-expansion of the remaining document. General musical and OSTFP lossy projection remain pending.

Lite byte expansion and collapse share the round-trip decimal guard, including tempo. Serialization now emits UTF-8 Unicode in both bindings, with byte limits applied to encoded output. Numeric spelling can still differ. These corrections are unverified.

The shared Lite development vectors cover exact exponents and rational timing, numeric rounding refusal, off-grid timing, duplicate decoded keys, Unicode output, and limits at the emitted UTF-8 byte length and one byte below it. Both existing SDK test entry points consume them. The authored expectations have not been executed.

The Python CLI exposes local standalone Lite expansion and strict Core collapse, optional implementation-report files, and configured input/output/event limits. The TypeScript SDK remains available as a library. The CLI is authored and unverified.

The shared strict-collapse development vectors record canonical Lite output, actual source and output identities in completed reports, source-only rejected reports, and the 64-finding evidence cap. The pinned Lite profile distinguishes expand from collapse. These vectors are unexecuted and cover standalone Core; package wrappers and authorized omissions still need shared vectors.

Shared development cases now cover minimal OSTFP archive identity, combined Manifest and Score findings, and explicit metadata omissions with refusal when an undeclared omission would be required. TypeScript covers the SDK stored ZIP32 output and Python authors its input with the standard library ZIP writer. Execution is pending.

M4 has unverified Efficient Exchange 1.0.0 inventoryRequest inspection in both SDKs. It validates the request envelope and payload, retains original bytes, and does not fulfill the request. Standalone BoundInventory binding and declared member coverage inspection are authored and unverified. Optional local member bytes are checked against the declared identities, with a separate Manifest view comparison. Binding endpoints and key uniqueness are checked at the Manifest level. The SDKs now inspect resource-side declarations in locally identity-checked documents and report per-binding evidence. Full native dependency validation and transaction operations remain pending.

For local M3 verification when permitted, check Lite expansion and strict collapse independently against the shared fixtures, then check successful/rejected report identities and the Python CLI for preservation of existing files. The authored vectors do not establish direction-wide conformance.

The Efficient Exchange inventory response envelope is now inspected in both SDKs. Shared authored vectors cover envelope and decoded bytes, local availability and binding evidence, and rejection of a mismatched readable value. Execution is pending.

Both SDKs have unverified Efficient Exchange blob request and response inspection for explicit byte ranges. A single full-range chunk also checks the whole digest. Batch assembly checks overlap consistency, complete coverage and the final whole-blob digest. Persistent transfer state and bounded range serving are pending.

Efficient Exchange local range response authoring is implemented and unverified. Shared authored blob vectors capture out-of-order overlap, conflicting overlap, gaps, empty blobs and whole-digest failures. Integration of these vectors with the SDK test entry points remains pending.

Shared blob assembly fixtures now feed both SDK test entry points. Both SDKs also inspect bounded fragmentRequest syntax, including exact path and plain pointer syntax and the optional Common entity reference. Resolution and dependency coverage remain pending. These paths are unverified.

Local Fragment payload construction now supports plain pointers into identity-checked Score and companion documents. Node 24.19.0 ran 13 source-runtime tests, including selection, omission, incomplete dependency coverage and payload bounds. Type checking, compiled-package verification and Python execution are pending.

Fragment response envelope inspection and bounded Core Track/Section ID corroboration are authored in both bindings. Node 24.19.0 source-runtime tests passed 13 cases including a valid response and duplicate-entry refusal. The receiver can compare returned values with exact local documents and reports per-entry evidence. Local generation lists direct bound asset dependencies for supported Core Resource selectors. Transitive dependency closure remains unverified.

Both SDKs implement standalone Efficient Exchange BlobRecipe reconstruction from explicit immutable local inputs. TypeScript source execution covered successful reconstruction and missing, mismatched or oversized inputs. Bound proposal envelope and byte binding inspection are implemented, including snapshot identity and result recipe-output membership when supplied. Document and asset descriptor shape, pointer syntax and changed-member accounting are inspected. Supplied exact documents are checked against value-level pointer scopes, and Manifest binding changes are checked for attribution to declared changes. Native binding semantics and staging remain pending.

Local proposal resource preflight now inspects both complete native member sets via the existing OSTFP reader, including declared resource bindings and exact Manifest equality. It reports missing identities or local checks passed. Host ready state, durable record retention, recipe-driven staging and atomic commit remain pending.

Local proposal preflight now reconstructs missing result blobs from caller-supplied complete copy sources and literals. It reports missing copy identities and enforces an aggregate reconstruction byte budget. Host acceptance, durable retention and atomic application remain pending.

Efficient Exchange has an in-memory per-caller/service transaction store in both SDKs. It supports idempotent retain, local preflight refresh, explicit host acceptance and terminal record retention. Wire statusRequest/discard parsing and ProposalStatus serialization are implemented. Status reception now validates monotonic updates and conflicting retransmissions. Namespace-bound checkpoint export and validated restoration are implemented. Host-managed durable writes, rollback protection and atomic apply remain pending.

Both SDKs have an in-memory Efficient Exchange reference commit host with native musical-snapshot freshness, explicit synchronous host approval, terminal applied state and idempotent receipts. Bounded commit request and correlated commitResult inspection and serialization are implemented. Joint checkpoint export/restore and explicit unknown receipt recovery are implemented. SQLite adapters provide conditional atomic checkpoint replacement and uncertain acknowledgement reconciliation. Host integration must publish from the trusted checkpoint and protect its storage; full durable application integration remains pending.

<a id="generation-exchange-11-の成果物照合"></a>
### Generation Exchange 1.1

Both SDKs test the full compatibility of the fixed 5.4.0 requirements and candidate ProjectArtifact descriptors with ZIP and transfer to the existing OSTFP readings. The request of members may be carried out individually. It is confirmed by a fixed example of Node. Python running, submit whole, candidate document and dependence relationship integrity, job migration, recruitment are not confirmed or not implemented.

For fixed 5.4.0 Submit, both SDKs implemented the Basic 64, byte identificator, inline value, and selected members' combination. Fixed examples in Node. The automatic selection of the storage pass, the verification of the meaning of the entire requirement, and the association with the candidate remain.

Fixed 5.4.0 candidate notification requirements, job matching, result partner and standard and output direct resource solution implemented in both SDKs. Dependency, state transfer, and recruitment remain.

For fixed 5.4.0 Candidate OSTFP, check the Score and Production ID and known direct references in both SDKs. I tested the standard and output group of fixed examples 12 in Node. The output choice, the identity of the music state and the entire dependence relationship will remain verified.

In both SDKs, fixed 5.4.0 candidate output requires ID and solves JSON Pointer in the output context. The identity of entities, time range, coverage, and music status remains subject to response.

Comparing the identity of active context and candidate ZIP main music documents and direct binding in both SDKs. Submit's equal testing, the entire flow dependency and output coverage remain.

In both SDKs Submit's storage requests, option Capability and Offer, and standard context solutions were added. Complete Capability compatibility and progress dependence remain.

In the full coverage declaration, the whole project or fully consistent pure JSON Pointer collections are combined with both SDKs. EntityRef, time range, partial collection and inclusion are not supported.

Candidate choice Owner without Core Track Section reference to both SDKs. Additional entity type, reference with Owner, time range remains.

The candidate's source-ticks and orderedFinite's performance-ticks are tested in both SDKs. De-number frame, point, and real sound are not responding.

From the source-frames, check the frame limit of the full number PCM WAV binding with both SDKs. Compressed sound source and other forms, point treatment remains.

In the standard context, the input/continue tick points are combined with both SDKs. Frame point and editing range verification during application remains.

The candidate’s Core and Production EntityRef response tables were added to both SDKs. Model, Notation, and Audio reference types and covered execution confirmations remain.

It added the EntityRef correspondence table for the Model, Notation and Audio of the candidate selection to both SDKs. Examination of dependence and comprehensive implementation confirmation remains.

In both SDKs, the full number of in-continue PCM WAV frame points are matched. Other audio formats, editing range verification at the time of application, and entityreef's track dependency remain.

Requirements for condition input and reproductivity designation and candidate output, assessment and editing possibility explicit resource shall be combined in both SDKs. The remaining direct reference and continued dependence are in response.

The limitation, continuity and selective engine's explicit resource is combined with both SDKs. The trend dependency from the Model, Notation and Audio entities remains.

We added a track dependency test to both SDKs following the main direct fields from the Audio Model’s selection routes. Transition to the input field, operation, and Model Notation remains.

The Audio Model's Edit Plan operations and the main input reference's rotating dependence are combined with both SDKs. The Model Notation crosses, the remaining evidence testing of the Audio is in response.

The main references of the Model and Notation are transmitted in both SDKs. The remaining input reference and audio crossings are not completed.

In both SDKs, Notation’s input anchor instrument, harmony and performance plan references were added. Audio crossings are in response.

It combines the background dependency as a starting point for Audio Object and Model Notation with both SDKs. The pathway and digest evidence from Score to Audio again remains.

Audio Model’s asset, setting, render input and score pins are combined with both SDKs. If the Render re-publishing conditions not specified in fixed 5.4 are confirmed that both SDK and Converter in Windows can extract the reviewed Production document with full byte. The extraction follows the upper limit, and the Converter protects the existing output. Full-bit extract and rejection passed by the isolated distribution CI 46258573400 of Ubuntu and macOS. If the same ZIP review is not subject to a score, the additional counterfeit that refuses to create output is confirmed in Windows. If the Save Render re-release is specified, unknown Production extension remains, the transition plan will be reserved. This contrast passed on the isolated distribution of Ubuntu and macOS CI 46258978642. It is confirmed in both Windows Converter that the bookings at the time of reservation will return the same JSON diagnosis as planned, if the output point does not exist, it will not create a new one and keep the content if it already exists.

In Windows, both the draft and candidate OSTFP, integrated STFT window and asset ID combination, and ready editing plan and unresolved ID combination. `SDK.INVALID_MANIFEST` I checked both SDKs. The unusual declaration was successful in the isolated distribution of Ubuntu macOS CI 46257331232. In Windows, the normal candidate OSTFP was loaded in both SDKs and confirmed that the original ZIP and the clearly bounded mask asset were fully matched by byte. The asset window's clear bond and factor length test passed on the Ubuntu macOS isolated distribution CI 46258004416. Save Render's window input failure and rejecting SHA-256 incompatibility follow-up counterfeit was confirmed in both Windows SDKs. In CI 46267371324's Ubuntu and macOS isolation distribution, Audio Model's CLI automatically identified 5.4 and 6.0 candidates and rejected the Manifest draft. Short STFT window diagnosis and Render test reserves were also confirmed by isolated npm wheel. The dependency of the profile crossover and the re-configuration after audio processing is tested.

In the reading routes of native trials, the analysis zone, the hypothesis selection, the estimated Object, the operational ready planning, and the pre-channel replacement Render references are tested in both SDKs. TypeScript confirmed the acceptance of analysis and planning and the rejection of the old ScorePins. Full Render receipt and operation in Python is not verified.

In the subsequent TypeScript verification, we confirmed the acceptance of the stored Render with the WAV and Production region, the restoration of the output byte, the lack of input and settings of the pin and the rejection of the old SHA-256 settings. Configuration of the asset. `dataInputs` The test is implemented on both SDKs and Python is not running.

The analytical proxy test the input pin of asset, frame coordinates, line size and save Render in both SDKs. It is read by TypeScript. The conversion of Python and audio signals has not been verified.

The non-destruction editing plan gain, pitch-shift, formant-shift, reverse, time-warp, and replace to check both SDK declarations. I have checked the gain time-warp replace in TypeScript. Python, processing results and playback are not verified.

Test the units, coordinates, and asset bonds of the editing operations that correspond to the curve and STFT mask with both SDKs. I have verified the reading pathways of picch-curve and spectral-mask in TypeScript. Python and processing results are not verified.

The composition wave shape of sound source disintegration, selective channel lines, residues, re-configuration evidence and nonlinear processing asset bonds are tested in both SDKs. I checked the reading path in TypeScript. Reconfiguration by Python and PCM has not been verified.

Engine operations, capacity requirements, processor self-determination, settings and parameters asset pin are tested in both SDKs. I checked the reading path in TypeScript. Python, engine running and alternative playback are not verified.

Check the opaque asset, unresolved plan, and replacement Render storage options with both SDKs. TypeScript confirmed the retention of the original byte, the refusal to simultaneously choose, and the retention of the mutated unresolved Render. Python, Visit and other playings and Delta are not verified.

Delta's original and output region one-on-one response, declaration grid and storage options are checked in both SDKs. Checked the delta check in the specified normal location and Visit location with TypeScript. The entire domain and the add-on of signals, including Python, Visit's Comp switch, is not verified.

Added the automatic transition of the Audio Model with no Save Render to both SDKs. TypeScript confirmed the disintegration and asset transition, the full byte of the former OSTFP, and the refusal to compete in replacement by Visit's Comp switch. Python and Save Render's new Score re-publishing have not been verified.

Added the re-release of the Save Render by explicit designation to both SDKs. TypeScript confirmed the new ID, Score pin, references to history and the retention of asset. The independent authentication of Python and the imported history references is not verified.

Both SDKs later can match the upper-limited history, Score Production at the time of transition, and asset bonds specified by the calling party. TypeScript confirmed success and refusal to modify. The link between Python and language is not verified.

Save Render transition added Validator to both SDKs. TypeScript has verified history, production and Manifest asset binding diagnostics. Python is not running.

The original Audio Model read test is available from both SDK Validator. Returns the first error in asset, range and save Render to the Production Pass and JSON Pointer. Check the location in TypeScript. Python is not running.

In subsequent implementation, both SDK Validator compiles and reports the diagnosis of independent proxy, decomposition, and editing operations. The dependency not verified Render is removed from the subject of the test. We have verified multiple diagnoses and warp anchor locations with TypeScript. Python is not running.

Both SDK testing Validator tracks in-ID units unvalid sources, analysis, objects, representation and plans, and continues to test the independent save Render. I checked multiple branches and regular readings in TypeScript. Python is not running.

Render ID and document pass JSON Pointer and the first influenced diagnosis are included in both SDK Validator results. TypeScript has confirmed transmission from parent source missing, cycling, and inactivated source Object/Representation. Python is not running.

Audio Model Object's model-related and parent- replacement spacecraft are tested by both SDKs. TypeScript confirmed operations ownership planning, mixed cycles, missing ancestors, and the retention transition from 5.4. Python is not running.

The analysis and editing plans are also tested by both SDKs. TypeScript confirmed the cycle, predecessor failure, reserve Render's cause position, and normal reserve spacecraft's preservation. Python is not running.

You can edit the score title and subtitles of the OSTFP with a Save Render-free Audio Model with both SDKs. In TypeScript, you have verified reference updates, asset and history preservation, and stored with Render for Manifest title editing. Python is not running.

Specification of Save Render re-publishing and editing before testing OSTFP history kept, adding APIs to both SDKs that open history at a separate top limit. TypeScript has confirmed the new old Score Pin and byte retention. The independent combination of Python and re-publishing evidence has not been implemented.

In both subsequent SDKs, the Render re-publishing evidence accompanied by Score metadata editing can be combined individually and in a single line. TypeScript has confirmed the diagnosis of stages and changes. Python and multiple phases are not automated.

Multi-stage Render proof was added to both SDKs with APIs matching the maximum of paragraphs and accumulated byte. TypeScript confirmed two editions and 5.4 transition chains, each upper limit, and changes in the path diagnosis. Python is not running.

In both SDKs, you will return to the audio from the Score side. The connection to the Validator diagnosis of dependency test results and the necessary output is the next project.

Both SDKs provide an obligatory output, dependence, asset and context diagnosis of the candidate. Status, cancellation and recruitment remain.

Both SDKs combine Submission and the immediate Job State's relationship and migration. Compliance with the candidate notification, past history, polling and cancellation remains.

Both SDKs keep Job State and candidate publication in line. The previous order storage, polling and cancellation response links remain.

Both SDKs combine Status Request and Job State response and the progress of the same phase in recent times. Cancellation and past history remain.

Both SDKs agree with the cancellation approved, ended and rejected response. The competition with the past snapshots remains.

He added both the retained Generation Exchange history and the list of candidates to both SDKs. Capability negotiations, diagnostic messages, customer integration remain.

Both SDKs meet the Generation Exchange Capability Questions and Answers and Basic Conditions of Offers. Required functional cover check and diagnosis client integration remains.

In both SDKs, the Generation Exchange diagnostics notifications and history are linked locally. Offer’s mandatory functional testing and customer storage coordination are in response.

Choice Offer's Conditional Input, Output, Editing and Restriction Declaration shall be complied with both SDKs. The asset declaration closure, language, length, and individual functions assessment remains.

Both SDKs match advertising settings, environmental asset and frozen Submit declaration and binding. Language, time limit and functional compatibility are in response.

Both SDKs deal with the language of the Offer, a fixed rate and full number maximum time match, and lack of evidence of custom limitations. Time change will remain.

The variable pace range of the offer is combined with both SDKs. Limit Visit and frame top limits remain.

Both SDKs match the single range of limited Visit and binding full number PCM WAV to the Offer upper limit. Connection to the diagnosis corresponding table and common verification examples are the next project.

Fixed cases 10–13 for Discovery, Submit, candidate, history, diagnosis and cancellation competition, both SDK returning tests were added. The source of Node has been verified. Python runs, TypeScript formally builds, and the provider’s permanentity remains.

Both SDKs implemented the local Submit equality of the provider. Permanent employment status, candidate publication, invalidity and loss of status remain.

Both SDKs handle the checkpoint of the supplier side equality register and the failure and status loss markers. Jobsnapshot and candidate job's nuclear co-conservation remains.

The supplier’s bookbook, snapshot and ZIP candidate joint preservation was added to both SDKs. I checked the node to open SQLite again. Migration restrictions and Python running with the previous version remain.

The transfer test with the previous version of the joint checkpoint was added to both SDKs. The nuclear renewal and submission and public response provider co-operation remains.

Generation Exchange 1.1 providers implemented the confirmed storage and re-send response of Submit. Candidate-Job State's joint publication, the provider's status request and cancellation processing, real transport and interoperation, TypeScript-like testing and Python running will remain.

The subsidy's candidate notification and results added the joint publication of ZIP and Job State to both SDKs. The status of the supplier’s check-in, cancellation and real transport remains.

On both sides of the SDK provider, the status check and permanent cancellation receipt are available. Workers' manifest state migration, real transport and interoperability remain.

The start, progress and end committees of the supplier side workers have been added to both SDKs. The Node SQLite is running. Python type testing and real transport interoperability remains.

Generation exchange operations. `spec/6.0/CONFORMANCE_AND_VERSIONING.md` to see. Record the binding intensity when missing the response ID in Status Reply. The M5 transition test is the next project.

The M5 OSTFP Pre-Transition Test was added to both SDKs. Fixed 5.4.0 current package and the old version of the declaration created in Node. The single core and formal transition remain.

The pre-transition testing of both SDKs was expanded to single core, adding the old version of Core and OSTFP and adding the return of dependency. The native form of transition is under construction.

The M5 Native Transition Contract Proposal and History Part Schema were created. The test identification list. `registry/native-migration-draft-1.json` is the reference. Both SDKs convert standalone Core documents with no asset declarations and packages containing supported Production, Expression and DSP documents. They retain the DSP example document’s association with its stored audio and the Expression example report that references no evidence asset. Evidence for other renders, extension and implementation reports, other companion documents and Python runtime checks remain outstanding.

Both SDKs will open 5.4 packages within the history at an independent upper limit and receive the Declaration of Generative Music and Reproducibility. Treat the creation and coating of external bonds and the production contexts and uncertain reproductive claims in the package storage linked to the Manifest shadow. Active transfer of old evidence, candidate and observation package storage is not implemented.

Test Manifest or Score's title change will respond to the re-publishing of generating and reproductive documents by the explanation of a new ID. The Score editing rebounds the product, expression and DSP range. Returns the old ZIP and the old documents and keeps the members outside of the subject full job. The editing of a Score with a partner including active sessions and evidence requires a different contract.

Prove a local scheme. `tools/build_native_draft_schemas.mjs` and we make up. Difference between the structure and SDK operating range. `spec/6.0/DRAFT_SCHEMA_BUNDLE.md` I recorded it. The SDK is not incorporated with an external Schema verifier.

Added a separate script that fits the scheme to generate the transition output of fixed case 03-05. The current environment is unable to obtain AJV and the full verification of the draft 2020-12 is not carried out. The version of the document and the limited profile conditions were matched on Node.js.

Create and verify test generation requirements for both SDKs verified external contexts. The result is to identify the document with a simple Note difference, change in the Manifest, re-calculate the partner pin, and verify the identity of the remaining members. The examined candidate will be recruited in the local conditioned store and re-signed by the recruitment ID. Reports render validity re-confirmation, Python execution confirmation is not implemented or not verified.

`examples/sdk/draft-adoption.md` There are examples of recruitment between languages. Create and re-send in Node.js. Interoperability verification that opens the same SQLite from Python is not performed.

Both SDKs create, verify and store the ready-made snapshots of the Distributed Session in the draft package. Check all Visit IDs and source range, switching in starting location and scheduled order, the order of the same hour and UTC time, and start and stop with certified IDs. Re-binding to the candidate compares all areas for each Visit. Visit’s starting position and the play length were retained by the rejection of moving only between the background areas, confirmed on both SDKs at the Ubuntu-macOS candidate job at CI 46247998990. Certification itself, network transfer, clock synchronization, and event package storage are not implemented.

The OSTFP 5.4 Audio Model Validator is implemented in both SDKs. The TypeScript source suite exercises Render pins and scoped diagnostics. Python runtime verification, whole-Visit fallback validation and acoustic verification remain pending.

Both SDKs implement finite draft Visit Audio Model selection checks at segment and participant region boundaries. Step mute points for participating regions are supported in the selection check. Acoustic validation and Python runtime verification remain pending.

Both SDKs report saved Visit selection conflicts with Render and Edit Plan identity, source Tick and a half-open Visit interval. TypeScript also exercises an unresolved plan selected by a Visit override. The verification scope is saved selection.

Standalone draft Core to baseline 5.4 projection is implemented in both SDKs for inputs reproducible by forward migration. Both SDKs implement bounded current-state draft OSTFP projection for Production, Expression, Portable DSP and the authored DSP supplement. Eligible stored Audio Model Renders can be reissued with baseline pins. Independent selected-Render projection verification uses the exact draft ZIP and compares the resulting baseline member identities. Batch diagnostics share a single replay for the supplied draft ZIP. Draft session and evidence projection and full profile conformance remain incomplete.

The shared draft schema check exercises both SDKs on optional, required, unknown and malformed supplement declarations. The known optional example stays byte-identical through both migration and projection. The other three cases retain the original source and return path-scoped migration blockers.

Both SDKs use one ordinal check within each language for draft session preparation, fixed 0.7 event positions and Generation Exchange Performance Tick ranges. This coverage concerns ordered finite Visit traversal and scope resolution. The source clauses and remaining clock-conversion work are mapped under D6-104 in `spec/6.0/DECISIONS.md`.

The decimal duration APIs support one finite Visit in OSTF 5.4.0, 6.0.0-draft.1 and candidate 6.0.0, and a Source Tick selection on a candidate Score with an explicit timeline duration. Both use original Score and Offer bytes. The Source Tick and reversed Visit example covers different clocks, an exact equality, a lower decimal rounding to the same binary64 value, a tempo change and the 128-interval boundary. Multi-Visit comparisons remain outside this scope.

Both SDKs report independent baseline projection blockers for draft generation, reproducibility and Distributed Session companions. Archival extraction preserves blocked members and their ZIP identity in both SDKs. Active legacy reissuance remains pending.

Both SDKs author standalone Distributed 0.7 prepared snapshots with an explicit participant roster and projected Score pin. Explicit prepared session reissuance during baseline package projection is implemented. Both SDKs verify prepared-session projection against a supplied source ZIP and roster. Active lifecycle projection remains pending.

Both SDKs author an external Reproducibility 1.0 resource-only report after replaying and verifying a baseline projection. Standalone active Generation 1.1 context authoring is implemented for the closed musical snapshot subset. Both SDKs support attaching a new Generation 1.1 context with a separate bound snapshot. Both SDKs independently validate the active context of existing companions. Claim reissuance remains pending.

Both SDKs support opt-in archival of draft generation and reproducibility members during baseline projection. External projection provenance supports the same option. The retained draft evidence remains bound to its original subject.

Explicit evidence archival is supported across projection, Render and prepared-session verification, and external provenance authoring. The TypeScript source suite covers reissuing a new baseline Generation context from the verified projected musical snapshot.

The generated draft Manifest schema enforces the supported binding kinds, singleton active roles and the presence of corresponding owners. SDK readers continue to enforce exact document-path and resource bindings. Independent AJV checks for these added rejection examples are authored but not run in the current environment.

The draft package-evidence subject schema references the generated Manifest and excludes package-evidence descriptors. The reader compares the actual projected Manifest. TypeScript source tests exercised recursive evidence and nonzero prepared revision refusals.

Draft Manifest, history, session and evidence schemas share exact identity constraints. Generated draft paths enforce lexical restrictions while the readers enforce Unicode normalization and archive membership. TypeScript exercises ID length boundaries.

Draft external evidence and Generation request/outcome schemas share artifact-binding structure. Request text excludes isolated surrogates in both readers and the schema. Authored schema witnesses are included in the AJV checker.

TypeScript and Python consume shared draft Generation request boundary and outcome freshness vectors. TypeScript execution passed. Python execution is pending.

The shared generation fixture exercises Note boundary containment and exact Production Score rebinding. It includes a substituted asset with self-consistent pins and verifies that this still falls outside the Note-only package scope. TypeScript ran these cases. Python remains unverified.

Both SDKs implement scoped candidate packaging from a proposed Score, returning the candidate ZIP, output context, outcome and package-scope verification. TypeScript covers dependent Production, Expression and DSP pins. Python runtime coverage remains pending.

TypeScript verifies adoption of an SDK-authored candidate through SQLite, idempotent receipt replay and stale-base refusal. Candidate authoring reports unsupported dependent evidence and render reissuance. The corresponding Python adoption test is authored and unexecuted.

Prepared session rebinding is supported during scoped Note updates in both SDKs. TypeScript verifies the new Score pin and rejects a changed authority; Python runtime coverage remains pending.

Note candidate authoring supports explicit reissuance of embedded draft Generation and Reproducibility evidence in both SDKs. TypeScript tests both roles and independent candidate verification. Python execution is pending.

Both SDKs inspect saved Render dependencies of proposed Scores and report the affected Render and previous output identity. Candidate authoring rejects unsupported Render replacement. TypeScript tests the preflight and refusal; Python remains unverified.

Both SDKs verify the bounded binding of an independently supplied replacement Render. Both SDKs verify the single-replacement package subset with a pinned generation outcome and exact retention of other members. Exact Expression and Portable DSP pin updates are supported in the replacement package verifier. Explicit adoption of the verified single-Render replacement uses the existing conditional checkpoint contract. Report reissuance, Python runtime verification and acoustic checks remain pending.

A repository-local Node 24 source runner exercises both TypeScript test files. It does not establish compiler, declaration, Python or schema conformance. See the current release-readiness audit in docs/RELEASE_POLICY.ja.md.

Shared interop vectors pin fixed migration archives and a complete single-Render replacement adoption transaction. TypeScript ran the vectors under Node 24; Python consumes the same bytes but remains unverified.

Shared interop tests additionally cover baseline reverse projection, fixed asset bytes and saved Render reissue replay. TypeScript passed these cases under Node 24. Python cross-runtime confirmation remains pending.

<a id="efficient-exchange-の再開ケース"></a>
### The Efficient Exchange.

[The common vector.](../../../../sdk/fixtures/efficient-blob-cases.json) The resume-with-retained-pieces addresses the path to add deficiencies while keeping the tested range. It was verified by the TypeScript source test in Node 24.19.0. The same input and expectations are included on the Python side, but Python runtime is unavailable and not running. Repair of storage is not verified.

Added a re-test API for both SDKs stored requests and answers. TypeScript confirmed the rejection of error in response and the full hash. Python has been implemented and it remains running confirmation.

In fixed case 04 and its verification derivatives, we verified TypeScript’s review document detection, the score, production, DSP, Manifest’s digest chain after title editing, ZIP’s prediction and asset byte retention. Add the same verification to Python and leave the execution confirmation.

The same asset shared, duplicated and uncompatible asset tests were added to both SDKs based on fixed example 04. Check the source running of TypeScript and leave a running confirmation of Python.

Core 5.4 Resource Line Structure Validator has been added to both SDKs. TypeScript confirmed the unreklamed items, pointers' scape, required items, and the preservation of the original bit. There will be a set with Python running and OSTFP membership pass.

OSTFP has added API to both SDKs to obtaining structural diagnosis of the Score resource line. Checked the location of the Score members noted with TypeScript and the complete byte retention of ZIP Score. Python will be validated.

A portative DSP 1.0.0 was added to the OSTFP’s resource structure diagnosis. TypeScript has a fixed case 04 and its derivative case. Python verification and other accompanying documents will be supported.

OSTFP added Musical Expression 1.0.0 to the structural diagnosis of the resource line. If the TypeScript verification is executed by fixed case 03 and derivative case, the Python execution verification remains.

Reproducibility and Generative Music resource diagnosis based on fixed examples 09 and 10 was verified in TypeScript. Python is running and the structure diagnosis of the intruder remains.

In fixed cases 09 and 10, the derivative case, decodedAudio and extensions injector diagnosis, pointers’ scape, and former ZIP retention confirmed in TypeScript. Python is confirmed.

In the fixed case 04 derivative example, we verified the terms of use and additional fields in the Production asset line with TypeScript. Python adds parallel implementation and test definitions and leaves execution confirmation.

Manifest’s special structural diagnosis of asset-binding has been added to both SDKs. TypeScript has confirmed the aggregation of multiple violations and the full-bit retention of the former ZIP and Manifest. Python is confirmed.

The Manifest’s routes, the score, the basic structure of the associate documents and the Sessions corresponding to the Score version were added. TypeScript has verified the aggregate of mixed structures. Python is confirmed.

Manifest structural diagnosis reports the conditions of accompanying documents and the necessary documents without binding. TypeScript confirmed the difference and duplication of the Generation version, and DSP's accompanying documents were missing. Python is not implemented.

Fixed 5.4.0 OSTFP step-by-step Validator has been released for both SDKs. TypeScript check all four stages of the diagnosis pathways and leaves Python running.

The CLI of both SDKs can be used for a fixed 5.4.0 OSTFP stage testing. Node source CLI's normal output, ZIP diagnosis, input errors, and arguments have been confirmed. Python CLI and distribution operations are not verified.

The Validator CLI of both SDKs added a single Core 5.4.0 resource structure and Song reference mode. Node source CLI for fixed case 02 and derivative case is executed. Python CLI and distribution are not verified.

Core Take Group test connected to CLI and OSTFP Validator. It has been verified the unresolved track of the Score set in TypeScript. Additional diagnoses for Python and fixed versions with references are left.

Fixed 5.4.0 Interchange resource reference connected to single Core API, CLI and OSTFP Validator. TypeScript has executed the declaration confirmation, real job binding and refusal in the absence. The Python and the Type Converter verification remains.

TypeScript confirmed the discontinuity of the shrinking of the original material, the lack of binding, and the interchange declaration hash. Python is confirmed.

Interchange's maped and estimated converter type and own scope was verified with TypeScript. It delays the references required for the Production context in Single Core and returns the error if it is not solved by OSTFP. Python is running.

We have added both SDK Interchange rocket tests. TypeScript has verified the boundaries of the byteRange and stale retention. Python is not verified.

In both SDKs, the Interchange conversion record added characteristics range and loss and output resources diagnosis. Checks failures and incompatibilities with TypeScript and leaves a Python run confirmation.

The original extract that specified the Fixed Version of Interchange’s Source ID was added to both SDKs. TypeScript confirmed the accurate byte-identifier and missing source, mapped-omitted reference diagnostics. Python is running.

The Converter CLI has added original output to the CLI. Node's source CLI confirmed the full byte and output non-signature. Python and Package Command are running.

Added the Smook verification of the installed results. Node's experimental transpillar through the npm tgz was introduced locally and validator Converter confirmed output competition. The official TypeScript build and Python wheel are not verified.

Fixed case 02's single core travel and evidence re-release diagnosis and extraction of examples 09/10/12 were added to the common verification. TypeScript is running and Python is not verified.

We added resource bonds to the evidence extract of Generation Reproducibility and confirmed the full byte of the asset in fixed cases 09/10/12 from TypeScript. Python is running and re-publishing.

Fixed example 10 and 12 Generation Context re-publishing preparations were implemented in both SDKs. TypeScript combines the original snapshots and the independent upper limits. Python is running and creating new contexts.

Fixed case 10 and 12 requests, candidates, response between the Contexte and snapshots diagnosis transmission were conducted in TypeScript. Python will run and create a new Context.

Added the operation to create an external trial Context of a different ID from the history of Generation Context. TypeScript confirmed the creation and verification from fixed example 12, the bi-consistency of ZIP history, and the refusal to reuse ID. Python is running.

In fixed example 12, I conducted a history test of SDKs linking new contexts to past candidates from TypeScript. Python is not verified.

For new requests based on the transferred Context, TypeScript confirmed the rejection of fixed example 12 history, Context ID, new instructions, and history requests ID. Python is running.

The creation of a candidate using the transferred request of fixed example 12 requires the re-publishment of the Expression report. TypeScript confirmed structuring errors and no changes in the reception store. Python will run and report re-publish.

Fixed example 12 candidates were created and adopted in TypeScript while keeping the ZIP's Expression report. Additional tests for Python running and history failures remain.

In fixed case 12 derivative cases confirmed history report lack and refusal to change. After recruiting the first candidate, the next candidate will also keep the former ZIP full-time. TypeScript source route is running. Python verification remains.

Fixed example09 Reproducibility history and new unknown evidence verified with TypeScript. Additional cases of shared asset with Python remain.

The original ZIP recovery from the derivative with fixed example09 and shared asset was executed in TypeScript. Running through Python and Converter CLI remains.

I added restore-source to both SDKs. The installed NPM package with experimental transpills confirmed the original ZIP recovery and non-script. The official build and Python are not verified.

Fixed case 09’s planning, explicit history and restoration was confirmed by Node Source CLI. In the installed path of npm, normally transfer, default refusal, and restoration were confirmed. The official build and Python are not verified.

In the fixed case 05 Audio Model derivative case, the Node source's Converter clearly re-published and the SDK output consistent. Python running and official building are not verified.

In the derivative case of fixed case 05, the Node source's Converter matched the transition Render and verified the difference between the consistency with the SDK result and the absence of transition record. Python and official distribution are not performed.

With the installed npm CLI using experimental transpills, Render's history ID was configured, no transition records, and diagnosis of version differences. Python and the official build are not verified.

In the fixed case 05 derivative case, three stages of Render history were combined from Node source CLI, differentiating the upper number limit and the unconnected result. Python and distributing are not verified.

With the installed npm CLI using experimental transpillar, tested the full bit recovery of the trial history, history ID missing, existing output refusal, and broken Render history. Python and the official build are not verified.

<a id="ノート分割の保存"></a>
### Save the note division.

The independent test host confirmed the editing proposal of the candidate OSTFP to SQLite, confirming the complete restoration of the ZIP original by refusal to competition, ⁇ ining separate projects, and re-connecting after Undo.

The proposal for the division of independent test tools with public VST3 IID was saved to 5.4 and 6.0 candidates in a isolated TypeScript and Python SDK. Scores that both SDKs re-download were byte-consistent and ⁇ ined the unselected Note and candidate plugin status. Independent hosts also confirmed the rejection of competition and original consensus after Undo.

TypeScript and Python’s trial API is aimed at the Core 5.4.0 single-clip Direct Note. The Limited Performance Plan will check and keep Visit Section Track references. The playingRole replacement for Visit Part is limited to references to the intersection of the same Track. pitchRange tests the sound field and range, the improvisation explicitScale and songScale test the main sound and range, and the effective KeyScale solves and ⁇ ins the effective sound within the range. HarmonyScales solves timely references and refuses to repeat reference points within the area. The attachment to the divided Note adds an additional piece ID in pronunciation order. In OSTFP 1.4, there is no Companion, or no Production 0.7.0 device, Track Audio Track Bus Master routing and non-circular sends that can be solved by reference, and the score and production hash references are updated. Channel Send certified mixer automation and clear local bonds with Production `other` or asset. `audioSource` Asset keeps the content. The normal audio area is stored in line with the frame range and layout. Comp and no choice of simple sound Take Group will check and maintain the Muth and candidate’s ownership/zone. Non-Migration Regions Method Comp verifies the selected state and output frame, gene, feed. If there is a linear migration, the consistency between the output and the assembly and the source area will be tested by Validator and the output that does not cross the migration window and the migration output that can unintentionally identify the candidate from the direction of the feed will also match the frame-gein feed. Linear Migration Comps are saved if all output is successful. Rendered output is verified by Validator that the former candidate and asset declaration are not shared. If the asset’s binding and reproduction choice is reasonable, the original bit will also be retained during storage. The test to prove the rendering history is a different project. In Score Editing, which can keep the Performance Plan, you will check the limit Visit solution and intersection crossings, and keep the Visit different Voice Comp specified. Live selection candidates and weight, check the sequence of selection history and keep the deleted Comp ID on history. Section bindings and the solution and non-circularity of Parent Take, and maintain the origin and assessment of the candidate. The specified release velocity is transferred to all divisions. The exposed probability 0 and 1 and the relative velocity deviation within the range in all pronunciations are also inherited. Intermediate probability, fixed trigger and other Companion dependencies are separate projects. [API](../sdk/API_REFERENCE.md) · [Common samples.](../../../../sdk/fixtures/tool-note-split-cases.json) Core 5.4.0's Chord tests and ⁇ ins unilaterally identified ID, Tick range, labels, and specified root, half-sound interval, and base voice. The object ID of the scale that indicates Chord is ⁇ ined. Core 5.4.0 extensionDirection tests and ⁇ ins the point at or start and duration area, and parameters with name space. Individual references within data do not interpret or convert and determine the application after division on the individual tool side.


Read the context of harmony "readDraftScaleContext" / "read_draft_scale_context". The readings in the harmony context include the original, PPQ, demand zone and the Chord Scale that crosses the half-open interval. Keep the original order and all fields of each item. Refuse the same type of ID repeat and unlawful times, including outside the area. Identification testing is aimed at the whole score.


Production Session 0.7.0, regardless of the valid, inactivated or bypass state, can keep a line of devices without Portable DSP or dedicated automation in the utility or instrument of the native VST3, where each ID has a single-owned channel and passes the route test. The order, enabled bypass, and plug-in descriptions and designated onUnavailable are ⁇ ined. No recovery of the tools associated with Score editing or render reproduction. If you have stateAssetId, keep the explicitly bound local pluginState in the original byte. If the status reference is not resolved, report production-plugin-state-unresolved. SDK does not load the plugins and discoveries are done by the IID view on the host side.


When reopened, the stored device column is obtained in order to channel.deviceIds. Enabled, bypass, plugins, onUnavailable, and state asset can return the solution status and only solved local asset can be obtained with the original bit. This is the value of the time of storage, and the condition after automation application is assessed separately. TypeScript uses project.inspectProductionDeviceChain (channelId), and Python uses project.inspect_production_device_chain (channel_id).

Both SDKs expose a read-only host inventory for inspected OSTFPs. It reports declared versions and scoped local asset bindings with original ZIP identity. The baseline fallback projection witness compares both reports on the same ZIP. Both SDK suites also check that external declarations and unbound resources are reported independently.

Both SDKs verify the extension check in standalone Core 5.4 Comp output velocity editing. A dependency on the edited output Note requires review. An extension referencing only the linked and unchanged source Take Note is preserved byte-for-byte.

The OSTFP Note split witness covers Core 5.4.0 with Manifest 1.4.0 and a local asset. Both SDKs reject a current extension dependency on the split source Note and reopen the package with an independent extension and unchanged asset bytes. The combined Production 0.7.0 fixture verifies that the companion changes only its Score digest, the Manifest digests match both output members, and the Production asset binding still resolves the same bytes.

The shared Core velocity witness verifies byte preservation of an unknown unverified extension with dependency scope none across draft migration, edit and baseline projection in both SDKs.

The baseline fallback projection witness emits a fixed baseline project, its migrated native draft, the projected baseline, and a report of each selected fallback. Both SDKs were checked against these three archives. Playback remains unverified.

The draft conformance checker runs baseline examples 09, 10 and 12 through both SDK preflight APIs and checks the exact blocked member path and source bytes. Example 09 also verifies explicit Reproducibility archival migration and exact history restoration. Examples 10 and 12 also verify explicit archival migration of Generation and exact restoration. Both SDK suites use the exact restored example 12 archive to verify fresh request authoring against a migrated historical candidate snapshot. Active Generation outcome evidence reissue remains outside this verified path.

<a id="core歌詞歌唱参照"></a>
## Core Lyrics - singing

Core reference inspection in TypeScript and Python covers local lyric, Voice and VocalPerformance references in 5.4.0, 6.0.0-draft.1 and candidate 6.0.0. It returns document and Voice IDs in declaration order and the original even without Special Tracks. Lyric conversion and singing synthesis are separate operations. [The API Reference](../sdk/API_REFERENCE.md)

The existing Audio Comp choices for the candidate OSTFP can be saved in TypeScript and Python. Options dismantling, existing output mute, and production hash updates have been confirmed with source SDK. Editing and rendering of packages with accompanying documents are not supported.

[Offline parametric EQ](../sdk/portable-dsp/README.md#parametric-eq-wav) · Mono or stereo PCM16 and PCM24. The 24-in-32 input becomes packed PCM24. No metadata copy or real-time automation.

The standalone C++ EQ example crossfades two fixed eight-band settings at 48 kHz. The public SDK and C ABI are unchanged.

The standalone C++ delay example uses fixed stereo or ping-pong feedback at 48 kHz. It does not implement tempo automation or a plug-in.

The C++ echo example accepts a constant tempo and straight, dotted or triplet note values. No host clock or tempo map is read.

The standalone tape delay combines shared wow and flutter, saturation, low-pass filtering and adjustable feedback and mix. It is a fixed-tempo demonstration without a hardware emulation claim.

The standalone stereo chorus renders generated chords at 48 kHz with adjustable modulation speed, depth, channel phase offset and wet mix. It has no external audio input or host automation.

The C++ flanger example renders generated chords with signed feedback and a modulated 2.5 ms delay. No external WAV input or host automation.

The standalone C++ phaser processes generated chords through two, four, six or eight all-pass stages with signed feedback. External WAV input and host automation are unavailable.

Tremolo and auto-pan render generated chords with sine or triangle modulation at a fixed rate or tempo. No host clock or external WAV input.

The 48 kHz C++ room and hall examples render a generated phrase or impulse with adjustable early timing and feedback decay. No external WAV input or host integration.

The 48 kHz C++ plate example uses stereo all-pass diffusion on a generated phrase or impulse. External input and physical plate matching are outside this example.

The offline Python drive example uses C ABI 1 for soft, hard and asymmetric clipping on PCM WAV files. No real-time host integration.

The offline Python bit crusher combines signed quantization and sample holding without changing WAV timing. No native ABI or real-time host integration.

The Python dynamic EQ example provides one downward band with linked stereo RMS detection using C ABI 1. No host automation or lookahead.

The Python WAV example uses C ABI 1 for three independent linked peak compressors and latency-compensated FIR crossovers. No host automation.

The offline Python PCM16/24 WAV example supports a linked noise gate and downward expander. No C ABI change or host automation.

The offline Python De-esser uses C ABI 1 FIR and delay for stereo-linked band reduction and isolated monitoring of the removed signal.

The offline Python Transient Shaper adjusts attack and decay with linked stereo gain and rejects clipping. No C ABI change.

The offline Python Ducker reuses synchronized sidechain WAV input for fixed-depth attenuation with retriggerable hold. No C ABI change.

The offline Python Stereo Imager uses C ABI 1 FIR and delay for two-band width control with latency compensation.

Offline Python Auto Pan renders mono or stereo WAV to stereo at fixed Hz or BPM. Stereo crossfeed can move a one-sided source across the field.

The offline Python Auto Wah uses linked envelope detection to sweep a band-pass filter in either direction without changing the C ABI.

Offline Python Ring Modulator supports a sine or synchronized WAV carrier with dry/wet mixing. No oversampling or C ABI change.

The offline Python Frequency Shifter uses C ABI 1 FIR and delay to translate mono or stereo WAV components by a fixed Hz offset.

Offline Python Vocoder transfers 18 linked band envelopes between synchronized WAVs using C ABI 1 biquads.

Offline Python Granular Delay overlaps forward or reversed grains with stereo-linked random delays and a bounded tail. No C ABI change.

Offline Spectral Freeze combines a C++17 SpectrumAnalyzer helper and Python WAV handling for a hold of up to 30 seconds. No ABI change.

Offline Spectral Delay uses a C++17 helper and Python WAV handling for three independently delayed FFT bands. No ABI change.

Offline Shimmer Reverb uses the existing 48 kHz stereo hall with a single octave-up send, C++17 and Python WAV handling. No ABI change.

Offline Reverse Reverb reuses the 48 kHz hall and shimmer send. It reports the added lead or preserves the original timeline. No ABI change.

## 2026-12-18 Keys 0.24.0

[Instrument DSP](../../../../sdk/instrument-dsp/README.md) · C++17 · sdk-v1.1.25 + 0ccdf7d · codex/keys-024 → develop. Windows x64 MSVC tests passed. All 30 WAVs matched the original. In 18 benchmark cases, some buffers missed deadlines. Other platforms unverified. SDK API and reader diagrams unchanged. Next, separate CPU and elapsed time using `cl /EHsc /std:c++17 /O2 benchmark.cpp && benchmark.exe`.

Portable DSP offline_reverb.hpp supports offline 48 kHz Hall and Reverse Reverb, optional wet ducking and v1 plan replay. After configuring examples/reverb-consumer into check, run ctest --test-dir check -V. Live host coverage remains open.

## 2026-12-20 · Instrument DSP 0.25.0-rc.1

[Standalone C++17 source](../../../../sdk/instrument-dsp/README.md) adds optional INSTRUMENT_KEYS_FAST_SINE and a [minimal host example](../../../../sdk/instrument-dsp/minimal_host.cpp). [Windows evidence](../sdk/instrument-dsp/FAST_SINE.ja.md) covers 12 continuous render comparisons and muted WASAPI shared output. Deadline misses remain. No DAW or other OS qualification. The SDK export surface and format diagrams are unchanged because the switch only changes internal oscillator arithmetic.

Portable DSP 2026.12.20-rc.1 adds offline Room and Plate in both directions through ReverbPlan.space. Rebuild C++ clients. The installed reverb-consumer checks reflection timing and v1 replay. No real-time host tests.

## 2026-12-20 · Instrument DSP KeysState 1

[State exchange and playback evidence](../sdk/instrument-dsp/STATE_TRANSFER.ja.md) covers the standalone C++17 Keys 0.26.0-rc.1 source only. Identity and state readback precede activation. [Independent consumer](../../../../sdk/instrument-dsp/restore_consumer.cpp) and [writer](../../../../sdk/instrument-dsp/save_host.cpp) use distinct local adapters. The fixture validates offline output, not arbitrary native plug-in state or DAW support. Windows shared audio overruns remain. No OSTF schema or TypeScript/Python API change. Existing SDK diagrams still describe the same exported surfaces.

[Keys 0.26.0-rc.1 public verification](../../../releases/receipts/Keys-0.26.0-rc.1.json) covers the independent Windows x64 source consumer, offline audio equivalence and rejection controls. Real-time deadline guarantees and commercial DAW coverage remain open.

Portable DSP C ABI 1 offline-reverb-v1 replays six 48 kHz plans from 641dae018. The separate C++ gain and meter probes do not guarantee deadlines. Fixed selection and live history use portable-dsp.loudness/1 at 44100 and 48000 Hz.

Portable DSP rc.5 verifies loudness recovery after eight seconds of silence at 44100 and 48000 Hz. Rebuild C++ clients. No DAW timing guarantee.

[Keys recovery reference](../examples/sdk/keys-recovery/README.md#en) consumes the public Keys 0.26.0-rc.1 archive, with explicit frame positions and complete event history. All 36 offline cases passed on Windows x64. No SDK export or package change. Existing SDK diagrams remain applicable. Device-clock recovery and deadline compliance are unverified.

[Effects host](../examples/sdk/effects-host/README.md#en) uses installed Portable DSP rc.5. Offline 44.1 and 48 kHz reset and omitted-event checks passed. Shared WASAPI at 48 kHz used muted output. No DAW or deadline qualification.

[Keys device clock example](../../../../examples/sdk/keys-recovery/clock_recovery.cpp) extends the independent 0.26.0-rc.1 host on Windows 11 x64. Twelve silent WASAPI restarts at 48 kHz with 480-frame DSP blocks and a 1440-frame queue matched the in-memory reference after measured device intervals. The existing diagram illustrates the fixed offline case. Full outage duration, audible output and deadline compliance remain unverified. No SDK API or distribution change.

[Effects host clock](../examples/sdk/effects-host/README.md#en) compares IAudioClock position with QPC for Portable DSP rc.5. Windows shared render only. No SDK API change or DAW qualification.

[Keys restart timing](../examples/sdk/keys-recovery/README.md#restart-timing--windows-11-x64) adds steady-clock observations for 30 silent Windows trials against Keys 0.26.0-rc.1. Polling delay is included. No SDK export, package change, audible latency or deadline qualification.

[Keys event comparison](../examples/sdk/keys-recovery/README.md#event-comparison) measures 30 alternating silent WASAPI pairs against the same Keys 0.26.0-rc.1 fixture. The existing timeline diagram still applies to both wait strategies. No SDK export or package change. Continuous refill after restart and audible latency remain unverified.

[Stereo echo replay](../examples/sdk/effects-host/README.md#en) combines gain, delay and loudness from Portable DSP rc.5. Five trace tests passed. Source continuity only, no DAW or audible recovery claim.

[Advancing echo replay](../examples/sdk/effects-host/README.md#en) uses installed Portable DSP rc.5 and explicit resume frames. Eight offline boundaries per rate at 44.1 and 48 kHz. No SDK API change or DAW qualification.

[Keys continuous refill](../examples/sdk/keys-recovery/README.md#continuous-refill) extends the independent 0.26.0-rc.1 host. After restart, 24 silent WASAPI trials reached stream end with exact in-memory output. At 48 kHz, normal zero-padding observations were 2/566 at 1440 frames and 0/551 at 2880. No SDK export, package change, audible dropout or deadline qualification.

[Feedback delay](../examples/sdk/effects-host/README.md#en) combines installed rc.5 Delay with 50% feedback at 125 ms. Four tail periods measured. Offline PCM24 comparisons only. DAW deadlines unverified.

[Keys refill profiling](../examples/sdk/keys-recovery/README.md#refill-cpu) separates event waits, injected sleep, submission time, cycles and run-level CPU in a silent 0.26.0-rc.1 consumer. Two additional empty observations in 1440-frame controls followed waits longer than queue capacity. Scheduler-only attribution and audible latency remain unverified. No SDK or package change.

[Batched feedback](../examples/sdk/effects-host/README.md#en) retains partial 512-frame batches across callbacks. Three resume peaks matched the earlier recording. No DAW deadline guarantee.

[Keys wait positions](../examples/sdk/keys-recovery/README.md#wait-position) adds per-wake device and stream clocks and queue readings to the independent Keys 0.26.0-rc.1 consumer. One empty queue still had stream progress pending. No SDK export, package change or audible dropout qualification.

[Continuous feedback](../examples/sdk/effects-host/README.md#en) separates waits, acquisition, DSP and release. One silent run per capacity, no DAW or audible dropout assessment.

[Keys restart observations](../examples/sdk/keys-recovery/README.md#startup) bracket Start and the first event wait in the independent 0.26.0-rc.1 consumer. One post-Start reading showed zero padding with 662 of 1440 stream frames elapsed. Silent timing evidence only. No SDK API or package change.

[Alternating feedback runs](../examples/sdk/effects-host/README.md#en) check actual capacity and chronological order across six traces. No DAW deadline guarantee.

[Keys early refill](../examples/sdk/keys-recovery/README.md#early-refill) compares an optional pre-wait submission with waiting for notification. One of eight ordinary fill trials had space. All five empty first submissions were already empty at the delayed check. Silent host example only. No default, SDK export or package change.

[Feedback CPU diagnostics](../examples/sdk/effects-host/README.md#en) isolate instrumented runs from alternating trials. No OS wait estimate or DAW guarantee.

[Keys device-frame pairs](../examples/sdk/keys-recovery/README.md#frame-pairs) adds a silent Windows timing comparison to the independent 0.26.0-rc.1 host. Four of 32 complete pairs matched device advance, queue padding and resume frame. One incomplete run was excluded. No SDK, package or default change.

[Feedback stage replay](../examples/sdk/effects-host/README.md#en) checks gained samples, feedback and meter history over five rotations. Offline results do not establish device deadlines.

[Keys offline queue replay](../examples/sdk/keys-recovery/README.md#queue-replay) uses identical recorded removals for two independent host policies against Keys 0.26.0-rc.1. Both matched the reference waveform across 30 histories. Additional demand is modeled only. No SDK, default or distribution change.

[Meter input and reads](../examples/sdk/effects-host/README.md#en) uses synthetic 44.1 kHz and recorded 48 kHz packet sizes. Prefix copies are offline only. No DAW timing evidence.

[Keys timed refill replay](../examples/sdk/keys-recovery/README.md#timed-replay) checks the queue immediately before buffer acquisition against an elapsed-time estimate. Five of six deliberate stalls depleted positive padding. No transitions were seen in 575 ordinary refills. Silent reference host only. No SDK or distribution change.

[Ping Pong Delay](../examples/sdk/effects-host/README.md#en) renders offline PCM24 comparisons and measures meter input with silence, cut and tail. No DAW guarantee.

[Keys WASAPI handoff](../examples/sdk/keys-recovery/README.md#handoff) measures buffer acquisition, stereo interleaving and silent release separately in the independent 0.26.0-rc.1 consumer. All 1111 handoffs fit their packet duration. Source-memory checks only. No SDK or package change.

[Ping Pong Delay seeks](../examples/sdk/effects-host/README.md#en) replay retained input and automation with transport stopped. Rewinds restart at zero. No DAW timing claim.

[Keys sustained handoff](../examples/sdk/keys-recovery/README.md#sustained) extends the 0.26.0-rc.1 reference consumer to eleven MIDI phrases without resetting the engine. All 12732 silent releases took less than 1 ms. A normal 480-frame render interval reached 28.5481 ms with zero padding before acquisition. No CPU attribution, audible dropout qualification, SDK or package change.

[Looping Ping Pong Delay](../examples/sdk/effects-host/README.md#en) wraps source frames only. Offline PCM24 comparison, no crossfade or DAW guarantee.

### 2026-12-21 · [Keys render interval replay](../examples/sdk/keys-recovery/README.md#render-cycles)

Reference host only, instrument-dsp-v0.26.0-rc.1. The Windows 11 x64 fixture compares 480-frame rendering at 48 kHz against a 127-frame offline control. All 2025 repeated blocks met 10 ms. Eight silent WASAPI runs showed three late renders elsewhere, two draining the normal queue. Thread cycles stayed below each corresponding p99. Scheduler attribution and audible output remain unverified. No SDK export, sound change or host certification.

[Loop gain](../examples/sdk/effects-host/README.md#en) changes the input before feedback. Offline comparisons only. Existing echoes retain their input gain.

### 2026-12-21 · [Keys scheduler windows](../examples/sdk/keys-recovery/README.md#scheduler)

Windows 11 x64 reference only, instrument-dsp-v0.26.0-rc.1. The host recorded QPC render windows at 48 kHz. Six 480-frame refills exceeded 10 ms. ETW access was denied (5), so switch correlation has synthetic coverage only. No SDK export, CPU attribution or DAW qualification.

[Interrupted gain ramps](../examples/sdk/effects-host/README.md#en) start from the last applied gain and preserve prior echoes. Offline comparison only.

### [Keys thread CPU accounting](../examples/sdk/keys-recovery/README.md#cpu-batch)

Windows 11 x64 reference host, instrument-dsp-v0.26.0-rc.1. Six late 48 kHz positions replayed offline. GetThreadTimes returned zero for all 240 individual 480-frame renders. Observed batch CPU deltas were multiples of 15.625 ms. Per-block CPU and scheduler waits still require independent evidence. No SDK export or DAW qualification.

### [Keys consecutive restarts](../examples/sdk/keys-recovery/README.md#restarts)

Windows 11 x64 · instrument-dsp-v0.26.0-rc.1 · 48 kHz stereo · 480 frames. One player per four empty-queue recoveries. Both silent WASAPI captures passed source comparison for all 138240 resumed frames. Seven of 64 recovery-to-Start intervals exceeded 10 ms including validation. No audible output or external DAW evidence.

### [Keys restart stage timing](../examples/sdk/keys-recovery/README.md#restart-stages)

Windows 11 x64, instrument-dsp-v0.26.0-rc.1, 48 kHz stereo, 480 frames. Eight silent WASAPI captures. Start was the longest of ten measured stages in all 35 of 256 recoveries above 10 ms. Elapsed time does not identify scheduler waits or audible latency. One separate legacy gap check failed before a successful retry.

### [Keys running refill](../examples/sdk/keys-recovery/README.md#refill-pairs)

Windows 11 x64, instrument-dsp-v0.26.0-rc.1, 48 kHz stereo, 480 frames. Three complete silent comparisons, four stopped by the 8192-frame gap guard. Running refill exceeded 10 ms in 8/96 cases versus 56/96 with restart including Stop. All first observed advances exceeded 10 ms from confirmation. No audible or third-party host qualification.

### [Keys stopped long-gap recovery](../examples/sdk/keys-recovery/README.md#long-gap)

Windows 11 x64 reference host, instrument-dsp-v0.26.0-rc.1, 48 kHz stereo, 480 frames. The suspended control thread replays up to four bounded chunks on a private player. Ten offline cases and rollback checks passed. All 24 silent WASAPI trials matched the saved stereo source. Eight recoveries exceeded 10 ms. The SDK and running refill limit remain unchanged.

### [Keys C ABI 1](../sdk/instrument-dsp/c-api/README.md)

Independent source candidate 0.27.0-rc.1, existing KeysState identity 0.26.0-rc.1. Six exported C functions, stereo planar output, block-relative MIDI. MSVC 2022 Windows 11 x64 isolated C11 host. Offline exact replay and two silent WASAPI runs passed sample comparison. One of 300 480-frame submissions exceeded 10 ms. External DAWs and other platforms remain unverified.

### [Keys continuous C11 consumer](../examples/sdk/keys-c-host/README.md)

Windows 11 x64, instrument-dsp 0.27.0-rc.1 C ABI 1. The reference host slices variable requests into at most 512 frames and rejects invalid event density before processing. Two 18-second silent WASAPI runs matched an offline control at 48 kHz. One of 1794 live 480-frame renders exceeded 10 ms. None of 897 live 960-frame renders exceeded 20 ms. The installed DLL and exported ABI are unchanged.

### [Keys 0.27.0 stable scope](../sdk/instrument-dsp/c-api/STABILITY.md)

Windows x64 C ABI 1 preserves the six calls, block and MIDI semantics, error values and KeysState 1 restoration for the existing identity. Prior C executables passed with the rebuilt DLL. No main SDK exports changed. Two empty observations in silent WASAPI preclude a continuity guarantee. Device timing, C++ object layout and DAW integration are outside this contract.

[Melody notation](../examples/sdk/notation-melody/stable.md#melody) · One voice in 4/4 on an eighth-note grid. Create, replace and reopen with ties and rests. TypeScript and Python, Windows x64, 159 cases.

[Extended notation](../examples/sdk/notation-melody/voices.md#voices) · One staff, up to two voices and eight notes per chord. Meter changes, pickups, dotted rhythm, triplets and quintuplets. TypeScript and Python, Windows x64, 72 cases.

[Stable offline serial DSP](../examples/sdk/serial-dsp/stable.md#serial) · TypeScript and Python · Portable DSP 1.0.0 from reset, mono/stereo offline. Windows x64, SDK 1.1.27 and development builds, 50 cases each. Native ABI and real-time hosts excluded.

### Managed Project Sync

Python development preview [ostf_sdk.project_sync](../sdk/python/README.md#managed-project-sync-preview) exposes ProjectSession, ProjectView and Subscription for scoped background refresh and one in-memory Undo/Redo level. [Installed host and JS replay](../examples/sdk/tools-editing/README.md#managed-project-sync). Persistence and independent DAWs remain separate.

### Stored Project Sync

Python development preview [StoredProjectSession](../sdk/python/README.md#stored-project-sync-preview) adds conditional SQLite saves and confirmed reload to ProjectSession. [Two connections and lost responses](../examples/sdk/tools-editing/README.md#stored-project-sync). No automatic merge, process crash recovery of unsaved edits or independent DAW verification.
