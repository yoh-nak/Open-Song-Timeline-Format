# そらから、su casa · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/short-lyrics.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/short-lyrics.md) [![Español](../../../../../images/nav/lang-es.svg)](short-lyrics.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/short-lyrics.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/short-lyrics.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Score and check](../../../../../../examples/sdk/offline-singing/check_short_lyrics.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Pitch curves](s-curve-tract.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_short_lyrics.py short-lyrics
python examples/sdk/offline-singing/check_short_u.py short-u
python examples/sdk/offline-singing/check_short_u_balance.py short-u-balance
python examples/sdk/offline-singing/check_linked_s.py linked-s
python examples/sdk/offline-singing/linked_nasal.py linked-nasal
python examples/sdk/offline-singing/check_linked_nasal.py linked-nasal
python examples/sdk/offline-singing/check_low_no.py low-no
python examples/sdk/offline-singing/check_no_length.py no-length
python examples/sdk/offline-singing/check_upper_o.py upper-o
python examples/sdk/offline-singing/check_upper_no.py upper-no
python examples/sdk/offline-singing/check_wind_path.py wind-path
python examples/sdk/offline-singing/check_mi_gap.py mi-gap
python examples/sdk/offline-singing/check_mi_glide.py mi-glide
python examples/sdk/offline-singing/check_ni_rise.py ni-rise
python examples/sdk/offline-singing/check_ni_onset.py ni-onset
python examples/sdk/offline-singing/check_crossing.py crossing
python examples/sdk/offline-singing/check_swap_balance.py swap-balance
python examples/sdk/offline-singing/check_low_i.py low-i
python examples/sdk/offline-singing/check_bent_i.py bent-i
python examples/sdk/offline-singing/check_repeat_mi.py repeat-mi
python examples/sdk/offline-singing/check_repeat_mi.py slow-mi --slow
python examples/sdk/offline-singing/check_repeat_mi.py slide-mi-down --step -4
python examples/sdk/offline-singing/check_repeat_mi.py slide-mi-up --step 4
python examples/sdk/offline-singing/check_checkpoint_excerpt.py slide-mi-down excerpt-down
python examples/sdk/offline-singing/check_checkpoint_excerpt.py slide-mi-up excerpt-up
python examples/sdk/offline-singing/check_long_falling_no.py long-no
python examples/sdk/offline-singing/check_long_falling_no.py settle-no --arrival
python examples/sdk/offline-singing/check_medium_breath_tail.py medium-tail
python examples/sdk/offline-singing/check_rest_close_tail.py close-rest
python examples/sdk/offline-singing/check_unrounded_switch.py switch-ja
python examples/sdk/offline-singing/check_nu_onset.py nu-entry
python examples/sdk/offline-singing/check_nasal_edit.py nasal-edit
python examples/sdk/offline-singing/check_mu_pole.py mu-pole
python examples/sdk/offline-singing/check_mu_release.py mu-release
python examples/sdk/offline-singing/check_mu_release.py nu-release --nasal n
python examples/sdk/offline-singing/check_wide_n_descent.py wide-n
python examples/sdk/offline-singing/check_wide_n_descent.py bend-n --curves
python examples/sdk/offline-singing/check_unrounded_join.py back-join
python examples/sdk/offline-singing/check_back_crossing.py back-crossing
python examples/sdk/offline-singing/check_nasal_rate.py nasal-rate
python examples/sdk/offline-singing/check_short_descent.py short-slide
python examples/sdk/offline-singing/check_nasal_interval.py nasal-interval
python examples/sdk/offline-singing/check_duet_clock.py duet-clock
python examples/sdk/offline-singing/check_slow_clock.py slow-clock
python examples/sdk/offline-singing/check_vowel_turn.py vowel-turn
python examples/sdk/offline-singing/check_vowel_crest.py vowel-crest
python examples/sdk/offline-singing/check_turn_balance.py turn-balance
python examples/sdk/offline-singing/check_vowel_link.py vowel-link
python examples/sdk/offline-singing/check_vowel_pair.py vowel-pair
python examples/sdk/offline-singing/check_short_entry.py short-entry
python examples/sdk/offline-singing/check_sibilant_entry.py sibilant-entry
python examples/sdk/offline-singing/check_brief_s_join.py brief-s-join
python examples/sdk/offline-singing/check_s_voicing.py s-voicing
python examples/sdk/offline-singing/check_s_cycle.py s-cycle
python examples/sdk/offline-singing/check_s_bend.py s-bend
python examples/sdk/offline-singing/check_s_turn.py s-turn
python examples/sdk/offline-singing/check_friction_length.py friction-length
python examples/sdk/offline-singing/check_s_envelope.py s-envelope
python examples/sdk/offline-singing/check_nasal_link.py nasal-link
python examples/sdk/offline-singing/check_upper_nasal.py upper-nasal
python examples/sdk/offline-singing/check_nasal_release.py nasal-release
python examples/sdk/offline-singing/check_i_resonance.py i-resonance
python examples/sdk/offline-singing/check_brief_i_resonance.py brief-i
python examples/sdk/offline-singing/check_i_nasal_link.py i-nasal
python examples/sdk/offline-singing/check_nasal_period.py nasal-period
python examples/sdk/offline-singing/check_wide_nasal_period.py wide-period
python examples/sdk/offline-singing/check_nasal_phase.py wide-period
python examples/sdk/offline-singing/check_nasal_phase_lead.py phase-lead
python examples/sdk/offline-singing/check_linked_i_body.py phrase-balance
python examples/sdk/offline-singing/check_velocity_host.py soft-notes
python examples/sdk/offline-singing/check_gap_i_body.py soft-notes gap-rest
python examples/sdk/offline-singing/check_step_i_entry.py step-entry
python examples/sdk/offline-singing/check_falling_vowel_entry.py vowel-lines
python examples/sdk/offline-singing/check_restart_host.py restart-match
python examples/sdk/offline-singing/check_restart_contour.py vowel-contour
python examples/sdk/offline-singing/check_restart_batch.py duet-restarts
python examples/sdk/offline-singing/check_restart_recovery.py duet-restarts vowel-recovery
python examples/sdk/offline-singing/morning_sea.py morning-sea
python examples/sdk/offline-singing/check_settled_release.py morning-sea phrase-release
python examples/sdk/offline-singing/check_pickup_mi.py phrase-release nasal-pickup
python examples/sdk/offline-singing/check_pickup_ramp.py nasal-pickup pickup-ramp
python examples/sdk/offline-singing/check_upper_mi.py high-mi
python examples/sdk/offline-singing/check_tap_opening.py high-mi tap-opening
python examples/sdk/offline-singing/check_short_tap_opening.py tap-opening short-tap
python examples/sdk/offline-singing/restart_host.py batch morning-sea/morning-sea.ostf morning-sea/extended-dry sea-output --recover --velocity --target voice.lead lead.7.0 morning-sea/lead.7.0.ostf morning-sea/extended-lead.7.0 --target voice.lower lower.12.0 morning-sea/lower.12.0.ostf morning-sea/extended-lower.12.0
python examples/sdk/offline-singing/restart_host.py apply --recover duet-restarts/duet.ostf duet-restarts/lead.14.p1.ostf duet-restarts/extended-base duet-restarts/extended-lead.14.p1 recovered voice.lead lead.14.p1
python examples/sdk/offline-singing/restart_host.py batch duet-restarts/duet.ostf duet-restarts/extended-base duet-output --contour --target voice.lead lead.12.p1 duet-restarts/lead.12.p1.ostf duet-restarts/extended-lead.12.p1 --target voice.lower lower.14.p1 duet-restarts/lower.14.p1.ostf duet-restarts/extended-lower.14.p1
python examples/sdk/offline-singing/restart_host.py apply --contour vowel-contour/extended-68-dry.ostf vowel-contour/extended-68-joined.ostf vowel-contour/extended-68-dry vowel-contour/extended-68-joined contour-output voice.lower lower.12.p1
python examples/sdk/offline-singing/restart_host.py prepare restart-match/extended-ea-base.ostf comparison.ostf voice.lower lower.12.p1
python examples/sdk/offline-singing/restart_host.py apply restart-match/extended-ea-base.ostf restart-match/extended-ea-joined.ostf restart-match/extended-ea-base restart-match/extended-ea-joined matched voice.lower lower.12.p1
python examples/sdk/offline-singing/velocity_host.py soft-notes/extended-16.ostf soft-notes/extended-16-base soft-output
~~~

`--short-s-curve` · requires `--s-curve-ease` · engineId suffix `-shortscurve/1` · `shortSCurve=true`

| 48 kHz · 180 → 200 BPM | /so/ | /su/ | /sa/ |
|---|---:|---:|---:|
| Vowel start frame | 16000 | 36800 | 46400 |
| Vowel length (ms) | 33.33 | 25 | 100 |
| Extended lead Δ dB | 9.50 → 6.21 | 9.71 → 6.67 | = |
| Extended lower Δ dB | 10.75 → 6.04 | 11.69 → 7.74 | = |
| Compact lead Δ dB | 9.82 → 6.50 | 8.84 → 7.29 | = |
| Compact lower Δ dB | 11.32 → 6.21 | 11.77 → 7.81 | = |

[short-u](../../../../../../examples/sdk/offline-singing/check_short_u.py) · `--short-u-resonance` · requires `--short-s-curve` · `shortUResonance=true` · engineId suffix `-shortures/1`

| /su/ +14 ms · cents | Source | Sine estimate | PCM before | PCM after | Onset Δ dB |
|---|---:|---:|---:|---:|---:|
| Extended lead | 0 | −4.14 | −9.76 | −8.65 | 6.67 → 6.92 |
| Compact lead | 0 | −4.14 | −20.19 | −11.15 | 7.29 → 7.10 |
| Extended lower | 0 | +3.14 | +1.61 | +1.61 | = |
| Compact lower | 0 | +3.14 | −6.37 | −6.37 | = |

[short-u-balance](../../../../../../examples/sdk/offline-singing/check_short_u_balance.py) · `--short-u-balance` · requires `--short-u-resonance` · `shortUBalance=true` · engineId suffix `-shortubalance/1`

| /su/ · 25 ms | MIDI | RMS dBFS · resonance off | resonance on | + balance | Onset Δ dB (on → balanced) |
|---|---:|---:|---:|---:|---:|
| extended-lead.wav | 64 | −11.48 | −12.82 | −11.64 | 8.10 → 8.10 |
| compact-lead.wav | 65 | −12.25 | −13.52 | −12.34 | 6.02 → 6.02 |

| /suk/, /sut/ · MIDI 60, 62, 64, 65, 67, 69 · 22.5, 25, 30, 35 ms | Mean absolute Δ dB | Max absolute Δ dB |
|---|---:|---:|
| Extended · 48 | 0.388 → 0.054 | 1.387 → 0.169 |
| Compact · 48 | 0.349 → 0.060 | 1.343 → 0.205 |

[linked-s · ささのは、su casa](../../../../../../examples/sdk/offline-singing/check_linked_s.py) · `--linked-s-release` · requires `--soft-s` · `linkedSRelease=true` · engineId suffix `-linkedsrelease2/1`

| 48 kHz · Δ RMS (dB) · 3 ms | さ→さ · frame 17600 | ca→sa · frame 55280 |
|---|---:|---:|
| extended-0.wav | +5.41 → +0.57 | −1.71 → −1.71 |
| extended-1.wav | +3.58 → +0.36 | −1.00 → −1.00 |
| compact-0.wav | +2.19 → +0.17 | −0.71 → −0.71 |
| compact-1.wav | −2.60 → −2.60 | −1.91 → −1.91 |

[linked-nasal](../../../../../../examples/sdk/offline-singing/linked_nasal.py) · [PCM / HTML](../../../../../../examples/sdk/offline-singing/check_linked_nasal.py) · `--nasal-n-support --nasal-curve --linked-no --falling-no`

| /n/ → /o/ · lead | /n/ RMS − /o/ RMS (dB) | PCM peak (Hz) · 14 ms × 3 |
|---|---:|---:|
| Extended ↑ | −13.29 → −4.26 | 406 → 476 → 502 |
| Compact ↑ | −13.00 → −4.39 | 406 → 479 → 508 |
| Extended ↓ | −4.67 → −3.15 | 506 → 475 → 416 |
| Compact ↓ | −3.95 → −2.64 | 506 → 475 → 416 |

[low-no · ささのは、se nota](../../../../../../examples/sdk/offline-singing/check_low_no.py) · `--low-no-balance` · requires `--linked-no` · `lowNoBalance=true` · engineId suffix `-lownobalance/1`

| /n/ · last 10 ms − 5–20 ms · lower voice | の · frame 20600 | no · frame 52400 |
|---|---:|---:|
| Extended | 3.91 → 2.46 dB | 2.78 → 1.19 dB |
| Compact | 3.65 → 2.69 dB | 2.94 → 1.58 dB |

[no-length · se nota](../../../../../../examples/sdk/offline-singing/check_no_length.py) · /o/ RMS · dBFS · 48 kHz

| /o/ | 15 ms | 25 ms | 25.3125 ms | 50 ms | 100 ms |
|---|---:|---:|---:|---:|---:|
| Extended | −13.89 | −14.35 | −14.36 | −14.32 | −14.35 |
| Compact | −13.27 | −13.72 | −13.73 | −13.80 | −14.00 |

[upper-o · se nota](../../../../../../examples/sdk/offline-singing/check_upper_o.py) · `--upper-o` · requires `--glottal` · `upperO=true` · engineId suffix `-uppero/1`

| F5 · /o/ · 30 ms | RMS dBFS | mean of /e/, /a/ levels (dBFS) | peak Hz |
|---|---:|---:|---:|
| Extended | −24.33 → −17.74 | −15.10 | 696 |
| Compact | −22.68 → −17.00 | −14.77 | 696 |

[upper-no · se nota](../../../../../../examples/sdk/offline-singing/check_upper_no.py) · `--upper-no` · requires `--upper-o --linked-no` · `upperNo=true` · engineId suffix `-upperno/1`

| F4 → F5 · /n/ · RMS drop from −12…−6 to −6…0 ms | 0 cents | +60 → 0 cents |
|---|---:|---:|
| Extended | 7.49 → 3.31 dB | 6.57 → 2.40 dB |
| Compact | 6.30 → 2.34 dB | 7.37 → 3.33 dB |

[wind-path · かぜのね、なみのね、mi camino, tu camino](../../../../../../examples/sdk/offline-singing/check_wind_path.py) · 100 → 125 BPM · 48 kHz · 170400 frames

| /i/ · Δ RMS dB | み · C5 | mi · A4 | camino · D5 | camino · D5 |
|---|---:|---:|---:|---:|
| Extended | +1.95 | +0.67 | +2.06 | +2.10 |
| Compact | +2.01 | +0.05 | +1.54 | +1.57 |

[mi-gap · ね、mi](../../../../../../examples/sdk/offline-singing/check_mi_gap.py) · `--gap-nasal-power` · requires `--glottal --rest-dynamics` and either `--nasal-m` or `--nasal-n` · `gapNasalPower=true` · engineId suffix `-gapnasalpower/1`

| A4 · 125 BPM · 1 tick = 24 frames | /m/ · Δ dB | /i/ · Δ dB |
|---|---:|---:|
| Extended | 2.00 → 0.33 | 0.48 → 0.04 |
| Compact | 3.64 → 0.26 | 1.31 → 0.00 |

[mi-glide · こ、mi](../../../../../../examples/sdk/offline-singing/check_mi_glide.py) · `--gap-nasal-glide` · requires `--gap-nasal-power --rest-nasal-slide` · `gapNasalGlide=true` · engineId suffix `-gapnasalglide/1`

| F5 → A4 · 125 BPM · 1 tick | /m/ · Δ dB | PCM · Hz · before | PCM · Hz · after |
|---|---:|---:|---:|
| Extended | 2.02 → 0.16 | 452 → 451 → 437 | 666 → 556 → 447 |
| Compact | 1.96 → 0.16 | 452 → 452 → 438 | 666 → 555 → 447 |

[ni-rise · こ、ni](../../../../../../examples/sdk/offline-singing/check_ni_rise.py) · `--gap-nasal-rise` · requires `--gap-nasal-power --rest-nasal-slide --nasal-n` · `gapNasalRise=true` · engineId suffix `-gapnasalrise/1`

| C4 → A4 · 125 BPM · 1 tick | /n/ · Δ dB | PCM · Hz · before | PCM · Hz · after |
|---|---:|---:|---:|
| Extended | 3.66 → 0.80 | 405 → 429 → 438 | 269 → 327 → 429 |
| Compact | 4.19 → 0.78 | 405 → 429 → 438 | 269 → 328 → 429 |

[ni-onset · こ、ni](../../../../../../examples/sdk/offline-singing/check_ni_onset.py) · `--gap-nasal-onset` · requires `--gap-nasal-rise` · `gapNasalOnset=true` · engineId suffix `-gapnasalonset/1`

| C4 → A4 · 125 BPM · 5 ms gap | /n/ · 0–8 ms · dBFS | 8–16 ms · dBFS | Δ dB |
|---|---:|---:|---:|
| Extended | -22.91 → -20.34 | -15.63 | 7.29 → 4.72 |
| Compact | -23.84 → -21.27 | -16.49 | 7.34 → 4.78 |

[crossing · かぜのね、なみのね、mi camino, tu camino, ni me mira ni me nota](../../../../../../examples/sdk/offline-singing/check_crossing.py) · 100 → 125 → 120 BPM · 48 kHz · 306720 frames

| Extended · lead | gap (frames) | consonant → vowel (frames) | PCM · Hz · before | PCM · Hz · after |
|---|---:|---:|---:|---:|
| 9 · /m/ | 240 | 141120 → 144000 | 453 → 452 → 437 | 637 → 540 → 443 |
| 17 · /n/ | 240 | 233856 → 236160 | 405 → 429 → 438 | 286 → 342 → 430 |
| 19 · /m/ | 100 | 257760 → 260160 | 452 → 452 → 437 | 631 → 540 → 445 |
| 21 · /n/ | 300 | 281760 → 284160 | 405 → 429 → 438 | 316 → 370 → 433 |
| 23 · /n/ | 150 | 305760 → 308160 | 376 → 382 → 376 | 549 → 460 → 382 |

[swap-balance · み /mi/](../../../../../../examples/sdk/offline-singing/check_swap_balance.py) · `voice.lead` / `voice.lower` · 48 kHz · frames [100800, 112320)

| Lead | Lower | /i/ · lower − lead · RMS dB | Adjusted vowels / 24 |
|---|---|---:|---:|
| Extended | Extended | 2.46 → 0.94 | 6 |
| Compact | Extended | 3.09 → 1.02 | 5 |
| Compact | Compact | 2.88 → 1.00 | 5 |
| Extended | Compact | 2.25 → 0.92 | 6 |

[low-i · み /mi/](../../../../../../examples/sdk/offline-singing/check_low_i.py) · `--low-i-body` · requires `--glottal` · `lowIBody=true` · engineId suffix `-lowibody/1`

| C4 · /i/ | RMS dBFS | 1.9–3.3 kHz harmonics / F0 · dB | peak Hz |
|---|---:|---:|---:|
| Extended | -11.14 → -12.51 | -23.03 → -16.49 | 262 → 262 |
| Compact | -11.35 → -12.35 | -22.69 → -17.59 | 262 → 262 |

[bent-i · み /mi/](../../../../../../examples/sdk/offline-singing/check_bent_i.py) · `--bend-i-body` · requires `--low-i-body` · `bendIBody=true` · engineId suffix `-bendibody/1`

| /i/ · dip (dB) | C4 +500 → 0 cents | C4 +300 → 0 cents | F4 −500 → 0 cents |
|---|---:|---:|---:|
| Extended | 0.68 → 0.22 | 0.38 → 0.29 | 0.90 → 0.25 |
| Compact | 0.02 → 0.02 | -0.24 → -0.24 | 0.97 → 0.28 |

[repeat-mi · み /mi/](../../../../../../examples/sdk/offline-singing/check_repeat_mi.py) · `--brief-mi-closure` · `--glottal --legato --nasal-m --nasal-blend` · `briefMiClosure=true` · engineId + `-briefmi/1` · ≥ 7440 frames @ 48 kHz

| 200 BPM · RMS /i/ − /m/ (dB) | mi 2 | mi 3 |
|---|---:|---:|
| Extended | -0.28 → 2.64 | -0.02 → 2.90 |
| Compact | -1.31 → 1.61 | -1.32 → 1.60 |

[slow-mi · み /mi/](../../../../../../examples/sdk/offline-singing/check_repeat_mi.py) · `--brief-mi-closure --extend-mi-closure` · `extendMiClosure=true` · engineId + `-extendmi/1` · ≥ 9840 frames @ 48 kHz

| 100 BPM · RMS /i/ − /m/ (dB) | mi 2 | mi 3 |
|---|---:|---:|
| Extended | 0.59 → 2.17 | 0.60 → 2.19 |
| Compact | -0.61 → 0.98 | -0.56 → 1.03 |

[slide-mi · み /mi/](../../../../../../examples/sdk/offline-singing/check_repeat_mi.py) · `--slide-mi-closure` + `--extend-mi-closure --nasal-slide` · `slideMiClosure=true` · engineId + `-slidemi/1`

| 100 → 200 → 100 BPM · RMS /i/ − /m/ (dB) | mi 2 | mi 3 |
|---|---:|---:|
| Extended 72→68→72 | -0.27 → 1.68 | -0.15 → 1.44 |
| Compact 72→68→72 | 0.93 → 2.87 | -1.20 → 0.38 |
| Extended 72→76→72 | 7.10 → 5.61 | 4.95 → 3.72 |
| Compact 72→76→72 | 6.80 → 5.31 | 4.23 → 3.01 |

[checkpoint_excerpt.py](../../../../../../examples/sdk/offline-singing/checkpoint_excerpt.py) · [check_checkpoint_excerpt.py](../../../../../../examples/sdk/offline-singing/check_checkpoint_excerpt.py) · `bounded-lookahead/1`

~~~text
python examples/sdk/offline-singing/checkpoint_excerpt.py FOLDER INDEX START STOP NEW_DIR ENGINE [ARG ...]
~~~

| 48 kHz · [start, stop) | contextPcm | excerpt.wav |
|---|---|---:|
| 139000–149040 | 129600–185040 | 10040 |
| 149040–153000 | 147600–185040 | 3960 |
| 153000–160200 | 151560–192240 | 7200 |

[long-no · /i n o/](../../../../../../examples/sdk/offline-singing/check_long_falling_no.py) · `--long-falling-no` + `--falling-no` · `longFallingNo=true` · engineId + `-longfallingno/1`

| /n/ · MIDI 72 → 67 · Δ RMS (dB) | 5 ms | 8 ms | 10 ms |
|---|---:|---:|---:|
| Extended | 2.90 → 1.99 | 3.34 → 2.43 | 3.63 → 2.57 |
| Compact | 2.24 → 1.78 | 2.55 → 2.26 | 2.79 → 2.33 |

[settle-no · /i n o/](../../../../../../examples/sdk/offline-singing/check_long_falling_no.py) · `--long-falling-no --no-arrival` · `+no-arrival/1` · 30480 → 34704 frames @ 48 kHz

| /o/ · RMS 0–20 ms − 60–80 ms (dB) | MIDI 67 | MIDI 55 |
|---|---:|---:|
| Extended | 1.31 → 0.78 | 0.61 → 0.61 |
| Compact | 1.18 → 0.73 | 0.76 → 0.76 |

[medium-tail · /o/](../../../../../../examples/sdk/offline-singing/check_medium_breath_tail.py) · `--breath-tail --medium-breath-tail` · `mediumBreathTail=true` · `-mediumtail/1`

| 292.5 ms → 75 ms · RMS | −20…−10 ms − (−10…0 ms) (dB) | Δ air (dB) |
|---|---:|---:|
| Extended · MIDI 67 | 8.92 → 7.56 | +4.22 |
| Extended · MIDI 55 | 9.52 → 8.24 | +4.02 |
| Compact · MIDI 67 | 9.03 → 7.72 | +4.27 |
| Compact · MIDI 55 | 8.49 → 7.34 | +3.85 |

[close-rest · MIDI 76](../../../../../../examples/sdk/offline-singing/check_rest_close_tail.py) · `--breath-tail --medium-breath-tail --close-support --rest-close-tail` · `restCloseTail=true` · `-restclosetail/1`

| 242.5 ms → 125 ms | RMS −20…−10 ms − (−10…0 ms) (dB) | RMS air / total (dB) |
|---|---:|---:|
| Extended · /i/ | 11.20 → 8.73 | -4.83 → -9.95 |
| Extended · /u/ | 11.40 → 8.75 | -11.07 → -15.87 |
| Compact · /i/ | 10.04 → 8.25 | -4.95 → -9.17 |
| Compact · /u/ | 11.47 → 8.79 | -8.30 → -13.23 |

[switch-ja · ぬ · ja · IPA /nɯ/](../../../../../../examples/sdk/offline-singing/check_unrounded_switch.py) · 48 kHz · [160200, 171840) · MIDI 76

| offline-singing/0.2 | IPA | RMS −20…−10 ms − (−10…0 ms) (dB) |
|---|---|---:|
| compact · strict | ɯ | no-compatible-variant |
| compact · ipa-map/1 · ja | ɯ → u | — |
| compact-unrounded | ɯ | 8.24 → 7.39 |
| extended | ɯ | 7.92 → 7.30 |

[nu-entry · MIDI 76](../../../../../../examples/sdk/offline-singing/check_nu_onset.py) · `--nasal-core --nasal-n-support --nu-onset` · `+nasal-core/2`

| IPA | max Δ RMS · −10…30 ms · 10 ms (dB) |
|---|---:|
| Compact · ja · /nɯ/ → /nu/ | 3.94 → 2.93 |
| Extended · es · /nu/ | 3.54 → 3.19 |

[nasal-edit · ぬ ↔ む](../../../../../../examples/sdk/offline-singing/check_nasal_edit.py) · 48 kHz · /n, m/ 157320 · /ɯ, u/ 160200 · [first, end)

| Δ PCM | MIDI 76 | MIDI 64 |
|---|---:|---:|
| compact | [156183, 171365) | [156174, 171796) |
| compact-unrounded | [156183, 171664) | [156174, 171649) |

`nasal-edit/compare.html` → `responses.json` → `python examples/sdk/offline-singing/check_nasal_edit.py nasal-edit --responses responses.json`

[mu-pole · む](../../../../../../examples/sdk/offline-singing/check_mu_pole.py) · `--m-closure --mu-pole` · `muPole=true` · MIDI 64

| /m/ · 10…30 ms | F0 (Hz) | H4/F0 (dB) | 800…1350 Hz / 50…4000 Hz (dB) | Δ RMS · 60 ms (dB) |
|---|---:|---:|---:|---:|
| compact | 275 → 275 | -19.60 → -17.08 | -18.88 → -16.47 | -0.0007 |
| compact-unrounded | 275 → 275 | -19.60 → -17.08 | -18.88 → -16.47 | -0.0008 |

[mu-release · む](../../../../../../examples/sdk/offline-singing/check_mu_release.py) · `--m-closure --mu-pole --mu-release` · `muRelease=true`

| MIDI 68 → 64 | max Δ RMS · −50…+10 ms · 10 ms (dB) | Δ RMS · /m/ (dB) |
|---|---:|---:|
| compact | 5.83 → 4.29 | +0.12 |
| compact-unrounded | 5.40 → 3.78 | +0.09 |

[nu-release · ぬ](../../../../../../examples/sdk/offline-singing/check_mu_release.py) · `--nasal-n-support --nu-release` · `nuRelease=true`

| MIDI 71 → 64 | max Δ RMS · −50…+10 ms · 10 ms (dB) | Δ RMS · /n/ (dB) |
|---|---:|---:|
| compact | 6.17 → 4.45 | +0.07 |
| compact-unrounded | 5.92 → 3.99 | -0.01 |

[wide-n · /i/ → /n/](../../../../../../examples/sdk/offline-singing/check_wide_n_descent.py) · `--nasal-register --nasal-n-support --nasal-slide --wide-n-descent` · `wideNDescent=true`

| MIDI 87 → 76 | /n/ · 0…10 ms RMS (dBFS) | max Δ RMS · −20…+40 ms · 10 ms (dB) |
|---|---:|---:|
| compact | -36.16 → -21.48 | 11.14 → 6.08 |
| compact-unrounded | -36.16 → -21.48 | 11.14 → 6.08 |

[bend-n · MIDI 82 → 78](../../../../../../examples/sdk/offline-singing/check_wide_n_descent.py) · `--curves` · 48 kHz

| /n/ · [157320, 160200) | lead.10 · cents | lead.11 · cents | MIDI · 0 / 30 / 60 ms |
|---|---:|---:|---|
| linear | −500 | +200 | 77 → 78.5 → 80 |
| linear | +500 | −200 | 87 → 81.5 → 76 |
| step | 0 → −500 | +200 | 82 → 81 → 80 |
| step | 0 → +500 | −200 | 82 → 79 → 76 |

![MIDI 82 → 78 · /i/ → /n/ → /ɯ/ · +300 / −1100 cents](../../../../../../examples/sdk/offline-singing/bend-n.svg)

[back-join · /nɯ/](../../../../../../examples/sdk/offline-singing/check_unrounded_join.py) · `--nu-onset --unrounded-join` · `+nasal-core/3` · `pcm-pitch.json`

| Compact-unrounded | N / 49 | ±1200 ±100 cents (N) | median / max abs Δ (cents) | H2/F0 (dB) |
|---|---:|---:|---:|---:|
| base | 46 | 3 | 2.65 / 56.75 | 16.77 |
| revised | 49 | 0 | 2.73 / 56.72 | 6.94 |
| rise-base | 49 | 0 | 0.98 / 14.26 | 3.12 |
| rise-revised | 49 | 0 | 0.98 / 14.26 | 3.12 |

[back-crossing · /nɯ/](../../../../../../examples/sdk/offline-singing/check_back_crossing.py) · `--unrounded-join --wide-n-descent --nasal-curve --back-crossing` · `crossing.json`

| 159120 @ 48 kHz | Δ cents · control | Δ cents · base | Δ cents · revised |
|---|---:|---:|---:|
| 9 ms | -0.26 | +47.75 | +4.75 |
| 12 ms | -1.08 | +56.72 | -0.98 |
| 16 ms | +8.72 | +70.12 | +0.59 |
| 20 ms | +13.55 | weak | weak |

[nasal-rate · /nɯ/](../../../../../../examples/sdk/offline-singing/check_nasal_rate.py) · `--back-crossing` · `-backcrossing2/1` · `rates.json`

| /n/ ms | max abs Δ (cents) | median abs Δ (cents) | Δ RMS /n/ (dB) |
|---:|---:|---:|---:|
| 90 | 33.17 → 16.45 | 3.75 → 3.15 | -0.10 |
| 90.625 | 33.38 → 13.94 | 3.77 → 3.50 | -0.10 |
| 100 | 32.43 → 17.56 | 2.89 → 2.35 | -0.08 |

[short-slide · /nɯ/](../../../../../../examples/sdk/offline-singing/check_short_descent.py) · `--back-crossing` · `-backcrossing3` · `slides.json`

| /n/ ms | aligned max abs Δ (cents) | raw 9 ms estimated | raw 12 ms estimated | Δ RMS /n/ (dB) |
|---:|---:|---:|---:|---:|
| 30 | 31.05 → 23.44 | 4 → 4 / 5 | 2 → 1 / 5 | -0.06 |
| 32.5 | 33.88 → 19.76 | 4 → 5 / 6 | 3 → 2 / 6 | -0.08 |
| 35 | 29.38 → 15.77 | 6 → 7 / 7 | 4 → 4 / 7 | -0.10 |

[nasal-interval · /nɯ/ 35 ms](../../../../../../examples/sdk/offline-singing/check_nasal_interval.py) · `--back-crossing` · `-backcrossing4` · `intervals.json`

| MIDI + bend | raw 9 ms max abs Δ (cents), off → on | Δ RMS /n/ (dB) |
|---:|---:|---:|
| 80 → 74 | 18.56 → 18.56 | 0 |
| 81.5 → 76 | 37.51 → 27.15 | -0.17 |
| 82 → 76 | 43.13 → 20.81 | -0.23 |
| 87 → 81 | 10.65 → 10.65 | 0 |

[duet-clock · /nɯ/](../../../../../../examples/sdk/offline-singing/check_duet_clock.py) · 960 PPQ · 48 kHz · `clock.json` · `comparison/compare.html`

| tick | frame | ms vs /ɯ/ | lead | lower |
|---:|---:|---:|---|---|
| 5352 | 157320 | −52.5 | /i/ | /n/ |
| 5392 | 158520 | −27.5 | /n/ | /n/ |
| 5424 | 159480 | −7.5 | 100 → 200 BPM | 100 → 200 BPM |
| 5448 | 159840 | 0 | /ɯ/ | /ɯ/ |
| 5472 | 160200 | +7.5 | /ɯ/ | /ɯ/ |

[slow-clock · /nɯ/](../../../../../../examples/sdk/offline-singing/check_slow_clock.py) · 960 PPQ · 48 kHz · `slow.json` · `slow-clock/compare.html`

| tick | frame | event |
|---:|---:|---|
| 5352 | 155959 | lower /n/ |
| 5392 | 156835 | lead /n/ |
| 5424 | 157535 | 137 → 89 BPM |
| 5448 | 158344 | /ɯ/ × 2 |
| 5551 | 161816 | 89 → 200 BPM |

| lead @ 157535 | 9 ms | 12 ms | 16 ms | 20 ms |
|---|---:|---:|---:|---:|
| off Δ cents | +45.48 | +62.02 | weak | weak |
| on Δ cents | +15.28 | +25.24 | weak | weak |

[vowel-turn · /nɯ/](../../../../../../examples/sdk/offline-singing/check_vowel_turn.py) · `--vowel-turn` + `--unrounded-join` · `-vowelturn3` · `turn.json` · `vowel-turn/compare.html`

| bend (cents) | turn abs Δ | mean abs Δ, 20–140 ms | max abs Δ, 20–140 ms | Δ RMS, 0–140 ms (dB) |
|---:|---:|---:|---:|---:|
| +200 | 29.36 → 23.74 | 2.34 → 1.44 | 5.74 → 3.82 | −0.01 |
| +300 | 41.95 → 25.15 | 3.54 → 2.20 | 8.96 → 6.21 | +0.21 |
| +400 | 51.32 → 31.26 | 4.46 → 2.79 | 8.08 → 7.96 | +0.29 |

[vowel-crest · +400 cents](../../../../../../examples/sdk/offline-singing/check_vowel_crest.py) · `crest.json` · `vowel-crest/compare.html`

| ticks | frames to crest | sine Δ | PCM Δ off → on | PCM Δ +151 frames, off → on |
|---:|---:|---:|---:|---:|
| 18 | 607 | −21.39 | −72.11 → −48.08 | −13.69 → −6.04 |
| 24 | 809 | −16.95 | −51.32 → −31.26 | −8.08 → −3.55 |
| 32 | 1079 | −13.76 | −38.07 → −27.11 | −5.40 → −3.09 |
| 40 | 1349 | −11.79 | −26.83 → −21.63 | −3.87 → −2.96 |

[turn-balance · /nɯ/](../../../../../../examples/sdk/offline-singing/check_turn_balance.py) · `--turn-balance` + `--vowel-turn` · `balance.json` · `turn-balance/compare.html`

| MIDI | Δ RMS, 10–50 ms (dB) | Δ (H2–H6 / H1), 20 ms (dB) | crest abs Δ (cents) |
|---:|---:|---:|---:|
| 60 | -0.55 → +0.01 | +1.38 → +0.02 | 28.10 → 28.76 |
| 62 | -0.24 → +0.12 | +0.81 → -0.18 | 50.55 → 49.44 |
| 64 | +1.11 → +0.45 | -2.39 → -0.26 | 48.08 → 44.79 |
| 65 | +0.96 → +0.13 | -2.75 → -0.51 | 56.92 → 50.30 |

[vowel-link · ぬ → tu](../../../../../../examples/sdk/offline-singing/check_vowel_link.py) · `-turnbalance2` · `joins.json` · `vowel-link/compare.html`

| gap (ticks) | ms | /ɯ/ end frame | /t/ start frame | Δ RMS last 10 ms (dB) | max abs Δ PCM from /t/ |
|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 177911 | 177911 | +0.030 | 0 |
| 1 | 0.3125 | 177896 | 177911 | +0.036 | 0 |
| 80 | 25 | 176711 | 177911 | +0.036 | 0 |
| 400 | 125 | 171911 | 177911 | +0.037 | 0 |

[vowel-pair · ぬ → y](../../../../../../examples/sdk/offline-singing/check_vowel_pair.py) · `--linked-i` + `--unrounded-join` + `--front-i` · `pairs.json` · `vowel-pair/compare.html`

| MIDI | /i/ 10–30 ms (dBFS) | 65–85 ms minus 10–30 ms (dB) |
|---:|---:|---:|
| 67 | -15.56 → -14.77 | 1.61 → 0.91 |
| 69 | -19.34 → -17.64 | 2.50 → 0.99 |
| 72 | -20.46 → -18.77 | 2.49 → 0.99 |
| 76 | -18.84 → -16.28 | 3.42 → 1.15 |

[short-entry · /ɯ i k a/](../../../../../../examples/sdk/offline-singing/check_short_entry.py) · `--linked-i` · `-linkedi2` · `lengths.json` · `short-entry/compare.html`

| /i/ ms | reference − 10–30 ms (dB), off → on | Δ 10–30 ms (dB) |
|---:|---:|---:|
| 70 | 1.009 → 1.009 | +0.000 |
| 80 | 1.494 → 1.424 | +0.091 |
| 90 | 1.886 → 1.437 | +0.544 |
| 99.6875 | 2.263 → 1.203 | +1.222 |
| 100 | 2.271 → 1.191 | +1.242 |
| 100.3125 | 2.313 → 1.191 | +1.289 |
| 110 | 2.487 → 0.994 | +1.687 |
| 120 | 2.487 → 0.994 | +1.687 |

[sibilant-entry · y Sami no](../../../../../../examples/sdk/offline-singing/check_sibilant_entry.py) · `--linked-i` + `--linked-s-release` · `release.json` · `sibilant-entry/compare.html`

| /i/ ms | /s/ − /i/ (3 ms RMS, dB), off → on |
|---:|---:|
| 80 | 6.612 → 1.850 |
| 90 | 2.473 → 0.199 |
| 100 | 6.877 → 2.292 |
| 110 | 1.709 → 0.158 |
| 150 | 3.484 → 0.384 |

[brief-s-join · /i s a/](../../../../../../examples/sdk/offline-singing/check_brief_s_join.py) · `--brief-s-join` + `--linked-i` + `--linked-s-release` · `briefSJoin=true` · `-briefsjoin/1` · `anticipation.json` · `brief-s-join/compare.html`

| BPM (ticks 17–32) | /s/ frames (lead / lower) | lower /s/ − /i/ (3 ms RMS, dB), off → on |
|---:|---:|---:|
| 200 | 480 / 480 | 8.006 → 4.453 |
| 250 | 432 / 432 | 10.136 → 5.352 |
| 260 | 425 / 425 | 10.268 → 5.518 |
| 225 | 453 / 454 | 9.424 → 4.939 |
| 175 | 514 / 515 | 5.666 → 3.808 |
| 143 | 576 / 576 | 2.713 → 2.713 |

[s-voicing · /s a/](../../../../../../examples/sdk/offline-singing/check_s_voicing.py) · `--s-voicing-ease` + `--s-rise-control` · `sVoicingEase=true` · `-svoicing/1` · `voicing.json` · `s-voicing/compare.html`

| BPM / voice | /a/ − /s/ (3 ms RMS, dB) | /a/ 3–6 ms − 0–3 ms (dB) |
|---|---:|---:|
| 200 lower | -5.329 → -1.498 | 16.414 → 11.769 |
| 250 lower | -3.590 → -1.012 | 16.584 → 13.299 |
| 260 lower | -3.181 → -1.174 | 16.118 → 13.607 |
| 225 lead | -5.152 → -1.788 | 15.493 → 11.362 |
| 225 lower | -2.855 → -2.021 | 15.721 → 14.578 |
| 175 lead | -3.505 → -1.351 | 14.218 → 11.623 |
| 200 extended lower | -5.546 → -1.658 | 17.332 → 12.642 |

[s-cycle · /s a/](../../../../../../examples/sdk/offline-singing/check_s_cycle.py) · `--s-cycle-rise` + `--s-voicing-ease` · `sCycleRise=true` · `-scyclerise/1` · `cycles.json` · `s-cycle/compare.html`

| MIDI | period / lag (frames) | second − first (dB) | 3–6 ms − 0–3 ms (dB) |
|---:|---:|---:|---:|
| 53 | 275 / 275 | 3.898 → 3.365 | 13.801 → 13.028 |
| 54 | 259 / 260 | 4.637 → 3.940 | 13.823 → 13.781 |
| 55 | 245 / 245 | 6.508 → 5.052 | 11.769 → 11.697 |
| 56 | 231 / 231 | 9.560 → 8.270 | 3.210 → 2.246 |
| 57 | 218 / 218 | 13.223 → 10.996 | 5.324 → 2.506 |

[s-bend · /s a/](../../../../../../examples/sdk/offline-singing/check_s_bend.py) · `--s-cycle-bend` + `--s-cycle-rise` · `sCycleBend=true` · `-scyclebend3/1` · `bends.json` · `s-bend/compare.html`

| cents → 0 (15 ms) | periods (frames) | second − first (dB) | 3–6 ms − 0–3 ms (dB) |
|---:|---:|---:|---:|
| -300 | 282 / 263 | 4.903 → 4.093 | 13.729 → 13.632 |
| -100 | 257 / 251 | 6.083 → 4.669 | 12.168 → 12.092 |
| -1 | 245 / 245 | 6.555 → 5.104 | 11.783 → 11.708 |
| 0 | 245 / 245 | 6.558 → 5.109 | 11.786 → 11.710 |
| 1 | 245 / 245 | 6.561 → 5.114 | 11.788 → 11.711 |
| 100 | 233 / 238 | 6.478 → 5.174 | 12.049 → 11.792 |
| 300 | 211 / 223 | 7.421 → 7.112 | 12.282 → 12.160 |

[s-turn · /s a/](../../../../../../examples/sdk/offline-singing/check_s_turn.py) · `--s-cycle-bend` v2 · `turns.json` · `s-turn/compare.html` (14) · `s-turn/revision/compare.html` (6)

| −300 cents (tick) | peak frame | 0–3 ms RMS (dBFS), v1 → v2 |
|---:|---:|---:|
| 14 | 192 | -29.524 → -29.524 |
| 15 | 191 | -32.349 → -29.537 |
| 16 | 191 | -32.375 → -29.562 |
| 20 | 187 | -32.454 → -29.557 |

| cents | 60–100 ms (Hz) | Δ cents |
|---:|---:|---:|
| +500 | 262.30 | +4.42 |
| -500 | 146.79 | -0.51 |

[friction-length · さ / は / ざ](../../../../../../examples/sdk/offline-singing/check_friction_length.py) · `--s-cycle-bend` v3 · `lengths.json` · `friction-length/compare.html` (v2/v3)

| /s/ ticks | frames | /a/ 0–3 ms (dBFS) v2 → v3 | 0–10 ms (dBFS) v2 → v3 |
|---:|---:|---:|---:|
| 37 | 555 | -29.548 → -29.437 | -16.355 → -18.159 |
| 38 | 570 | -26.487 → -25.596 | -16.176 → -18.544 |
| 39 | 585 | -21.341 → -23.919 | -19.859 → -19.203 |
| 40 | 600 | -19.292 → -21.190 | -16.656 → -17.911 |

[s-envelope · /s a/](../../../../../../examples/sdk/offline-singing/check_s_envelope.py) · `--s-entry-envelope` + `--s-cycle-bend` · `sEntryEnvelope=true` · `-sentryenvelope/1` · `envelope.json` · `s-envelope/compare.html`

| MIDI | 0–3 ms | 0–10 ms | 0–15 ms | 0–20 ms |
|---:|---:|---:|---:|---:|
| 53 | 2.436 → 0.786 | 3.233 → 0.093 | 3.036 → 0.423 | 1.879 → 0.149 |
| 54 | 1.209 → 0.062 | 1.767 → 0.861 | 0.300 → 0.534 | 0.277 → 0.153 |
| 55 | 9.486 → 1.544 | 0.464 → 0.482 | 0.420 → 0.084 | 0.248 → 0.001 |
| 56 | 3.523 → 0.920 | 0.991 → 0.025 | 0.734 → 0.120 | 0.429 → 0.053 |
| 57 | 2.038 → 0.230 | 0.520 → 0.158 | 0.348 → 0.121 | 0.393 → 0.037 |

[nasal-link · さ mi](../../../../../../examples/sdk/offline-singing/check_nasal_link.py) · `--nasal-link-level` + `--nasal-m` + `--nasal-slide` · `nasalLinkLevel=true` · `-nasallink/1` · `closure.json` · `nasal-link/compare.html`

| MIDI → 53 | compact-unrounded (dB) | extended (dB) |
|---:|---:|---:|
| 48 | -0.127 → -0.127 | 0.584 → 0.584 |
| 54 | 0.806 → 0.806 | 2.017 → 2.017 |
| 55 | 1.241 → 1.241 | 1.747 → 1.747 |
| 60 | 0.325 → 0.325 | 0.569 → 0.569 |
| 65 | 3.717 → 2.600 | 4.871 → 2.917 |
| 67 | 5.530 → 3.211 | 6.000 → 3.431 |
| 69 | 3.020 → 2.459 | 1.094 → 1.094 |
| 72 | 1.745 → 1.745 | 2.988 → 2.427 |
| 76 | 8.551 → 5.874 | 8.904 → 6.252 |

[upper-nasal · さ mi / さ ni](../../../../../../examples/sdk/offline-singing/check_upper_nasal.py) · `--upper-nasal-link` + `--nasal-link-level` + `--nasal-n` · `upperNasalLink=true` · `-uppernasal/1` · `upper.json` · `upper-nasal/compare.html`

| IPA | MIDI | compact-unrounded (dB) | extended (dB) |
|---|---:|---:|---:|
| /a m i/ | 76 → 53 | 5.874 → 4.687 | 6.252 → 5.045 |
| /a m i/ | 76 → 64 | 5.874 → 4.687 | 6.252 → 5.045 |
| /a m i/ | 76 → 76 | 8.774 → 4.992 | 8.767 → 4.990 |
| /a n i/ | 76 → 53 | 7.599 → 3.764 | 8.164 → 4.343 |
| /a n i/ | 76 → 64 | 7.599 → 3.764 | 8.164 → 4.343 |
| /a n i/ | 76 → 76 | 7.599 → 3.764 | 8.164 → 4.343 |
| /a m i/ | 67 → 53 | 3.211 → 3.211 | 3.431 → 3.431 |
| /a n i/ | 67 → 53 | 6.414 → 6.414 | 6.789 → 6.789 |

[nasal-release · さ mi / さ ni](../../../../../../examples/sdk/offline-singing/check_nasal_release.py) · `--nasal-release` + `--upper-nasal-link` · `nasalRelease=true` · `-nasalrelease/1` · `release.json` · `nasal-release/compare.html`

| IPA | MIDI | compact-unrounded (dB) | extended (dB) |
|---|---:|---:|---:|
| /a m i/ | 76 → 76 | 2.396 → 1.082 | 2.593 → 1.093 |
| /a m i/ | 76 → 77 | 2.280 → 1.077 | 2.195 → 1.073 |
| /a m i/ | 76 → 78 | 1.390 → 1.024 | 0.999 → 0.999 |
| /a m i/ | 76 → 80 | 0.382 → 0.382 | -1.217 → -1.217 |
| /a m i/ | 76 → 64 | -3.337 → -3.337 | -3.183 → -3.183 |
| /a n i/ | 76 → 76 | 3.981 → 1.174 | 4.105 → 1.280 |
| /a n i/ | 76 → 77 | 3.727 → 1.349 | 3.682 → 1.306 |
| /a n i/ | 76 → 78 | 2.762 → 1.348 | 2.525 → 1.111 |
| /a n i/ | 76 → 80 | 1.671 → 1.671 | 0.440 → 0.440 |
| /a n i/ | 76 → 64 | 0.070 → 0.070 | 0.295 → 0.295 |

[i-resonance · さ ni](../../../../../../examples/sdk/offline-singing/check_i_resonance.py) · `--i-resonance` + `--front-i` · `iResonance=true` · `-iresonance/1` · `harmonics.json` · `i-resonance/compare.html`

| /ni/ MIDI | compact-unrounded H1 (dBFS) | extended H1 (dBFS) |
|---:|---:|---:|
| 76 | -29.99 → -20.67 | -31.22 → -20.45 |
| 77 | -31.51 → -20.68 | -31.69 → -20.51 |
| 78 | -32.24 → -20.65 | -31.79 → -31.79 |
| 80 | -32.53 → -32.53 | -30.52 → -20.88 |
| 64 | -7.08 → -7.08 | -7.94 → -7.94 |

[brief-i · ni no](../../../../../../examples/sdk/offline-singing/check_brief_i_resonance.py) · `--brief-i-resonance` + `--i-resonance` + `--short-close-support` · `briefIResonance=true` · `-briefiresonance/1` · `duration.json` · `brief-i/compare.html`

| /i/ ms | MIDI | compact-unrounded H1 (dBFS) | extended H1 (dBFS) |
|---:|---:|---:|---:|
| 30 | 77 | -18.33 → -18.33 | -18.18 → -18.18 |
| 45 | 77 | -22.81 → -20.56 | -22.54 → -20.36 |
| 60 | 77 | -26.33 → -20.62 | -26.00 → -20.44 |
| 75 | 77 | -28.87 → -20.65 | -28.63 → -20.47 |
| 90 | 77 | -26.37 → -20.67 | -26.11 → -20.50 |
| 105 | 77 | -21.17 → -20.68 | -20.99 → -20.51 |
| 120 | 77 | -20.68 → -20.68 | -20.51 → -20.51 |
| 75 | 78 | -29.06 → -20.62 | -28.81 → -28.81 |
| 75 | 80 | -29.53 → -29.53 | -28.13 → -20.85 |

[i-nasal · ni no](../../../../../../examples/sdk/offline-singing/check_i_nasal_link.py) · `--i-nasal-link` + `--nasal-release` · `iNasalLink=true` · `-inasallink/1` · `link.json` · `i-nasal/compare.html`

| MIDI /i/ → /no/ | compact-unrounded Δ dB | extended Δ dB |
|---|---:|---:|
| 77 → 48, 70, 77, 79 | 3.78 → 3.78 | 5.03 → 5.03 |
| 78 → 48, 71, 78, 80 | 4.50 → 4.50 | 7.65 → 4.79 |
| 80 → 48, 73, 80, 82 | 7.52 → 4.66 | 4.94 → 4.94 / 4.95 → 4.95 |

[nasal-period · ni no](../../../../../../examples/sdk/offline-singing/check_nasal_period.py) · `--nasal-period` + `--nasal-slide` + `--nasal-n` · `nasalPeriod=true` · `-nasalperiod/1` · `period.json` · `nasal-period/compare.html`

![MIDI 78 → 48 · /n/ · cent, r · OFF → ON](../../../../../../examples/sdk/offline-singing/nasal-period.svg)

| MIDI | compact-unrounded · cent | extended · cent |
|---|---:|---:|
| 77 → 48 | 140.9 → 115.9 | 133.5 → 109.3 |
| 77 → 70 | 24.3 → 22.4 | 20.1 → 17.7 |
| 78 → 48 | 134.3 → 122.5 | 133.3 → 120.1 |
| 78 → 71 | 16.1 → 15.3 | 13.7 → 12.1 |
| 80 → 48 | 130.0 → 111.3 | 130.5 → 102.6 |
| 80 → 73 | 12.9 → 11.0 | 8.8 → 7.7 |

[wide-period · ni no](../../../../../../examples/sdk/offline-singing/check_wide_nasal_period.py) · `--wide-nasal-period` + `--nasal-period` · `wideNasalPeriod=true` · `-widenasalperiod/1` · `period.json` · `controls.json` · `wide-period/compare.html` · `wide-period/focus/compare.html`

| MIDI | H1 + H2 · cent | compact-unrounded · cent | extended · cent |
|---|---:|---:|---:|
| 78 → 48 | 23.5–42.0 | 122.5 → 105.4 | 120.1 → 100.1 |
| 78 → 71 | 1.8–3.7 | 15.3 → 15.3 | 12.1 → 12.1 |
| 78 → 78 | 0.0–0.0 | 3.5 → 3.5 | 7.5 → 7.5 |
| 78 → 50 | 18.7–47.8 | 107.5 → 80.1 | 104.0 → 80.0 |
| 78 → 52 | 12.5–33.0 | 71.7 → 48.4 | 73.5 → 53.5 |
| 78 → 55 | 12.6–23.5 | 57.3 → 46.7 | 52.8 → 54.5 |
| 78 → 59 | 4.8–20.0 | 41.3 → 29.6 | 49.1 → 39.2 |
| 77 → 48 | 12.8–44.5 | 115.9 → 101.9 | 109.3 → 76.9 |
| 79 → 48 | 24.1–59.3 | 115.5 → 101.9 | 98.5 → 83.1 |
| 80 → 48 | 16.5–59.2 | 111.3 → 90.0 | 102.6 → 100.2 |
| 81 → 48 | 15.9–58.1 | 110.5 → 104.7 | 104.8 → 107.2 |
| 82 → 48 | 21.8–58.6 | 122.1 → 107.3 | 117.5 → 111.0 |

[Phase · ni no](../../../../../../examples/sdk/offline-singing/check_nasal_phase.py) · `wide-period/phase-windows.json` · `wide-period/phase-controls.json` · `wide-period/phase-windows.svg`

![MIDI 78 → 55, 81 → 48 · /n/ · Δ cent · 2–6 ms · 8 φ](../../../../../../examples/sdk/offline-singing/nasal-phase.svg)

[phase-lead · ni no](../../../../../../examples/sdk/offline-singing/check_nasal_phase_lead.py) · `--nasal-phase-lead` + `--wide-nasal-period` · `nasalPhaseLead=true` · `-nasalphaselead/1` · `period.json` · `launch.json` · `harmonics.json` · `phase-lead/compare.html` · `phase-lead/focus/compare.html`

| 81 → 48 · 8 φ | compact-unrounded · cent | extended · cent |
|---|---:|---:|
| φ | 40.52 → 36.30 | 39.86 → 36.30 |
| 2 ms | 64.84 → 62.58 | 67.21 → 61.76 |
| 3 ms | 82.71 → 81.82 | 78.56 → 78.99 |
| 4 ms | 100.20 → 97.48 | 94.66 → 93.03 |
| 5 ms | 111.93 → 107.87 | 109.92 → 107.18 |
| 6 ms | 120.20 → 117.45 | 111.46 → 111.17 |

[ぬ → y · /ɯ/ → /i/](../../../../../../examples/sdk/offline-singing/check_linked_i_body.py) · `--linked-i-body` + `--linked-i` · `linkedIBody=true` · `-linkedibody/1` · `balance.json` · `phrase-balance/compare.html`

| MIDI | compact-unrounded · Δ RMS (dB) | extended · Δ RMS (dB) |
|---|---:|---:|
| 65 → 65 | 1.07 → 1.07 | -0.35 → -0.35 |
| 65 → 67 | 2.16 → 2.16 | 1.63 → 1.63 |
| 65 → 69 | 5.01 → 2.49 | 1.66 → 1.66 |
| 65 → 70 | 4.75 → 2.49 | 3.07 → 2.55 |
| 65 → 72 | 6.20 → 2.70 | 2.76 → 2.55 |
| 65 → 74 | 3.81 → 2.49 | 2.32 → 2.32 |
| 65 → 76 | 3.54 → 2.49 | 1.91 → 1.91 |

[velocity_host.py](../../../../../../examples/sdk/offline-singing/velocity_host.py) · [check_velocity_host.py](../../../../../../examples/sdk/offline-singing/check_velocity_host.py) · `velocity_host.py SCORE.ostf DRY_DIR NEW_DIR` · `velocity.json` · `soft-notes/compare.html`

`velocity=48` · /i/ · 48 kHz · [177911, 183551) · RMS [178391, 183071)

| ms | compact-unrounded · dBFS | extended · dBFS |
|---:|---:|---:|
| 0 | -14.97 → -20.97 | -15.89 → -21.89 |
| 5 | -15.98 → -21.98 | -14.90 → -20.90 |
| 20 | -15.98 → -21.98 | -14.90 → -20.90 |
| 40 | -16.08 → -22.08 | -15.01 → -21.01 |

[ɯ → i · 65 → 72](../../../../../../examples/sdk/offline-singing/check_gap_i_body.py) · `--gap-i-body` + `--linked-i-body` + `--rest-dynamics` · `gapIBody=true` · `-gapibody/1` · `gap-rest/levels.json` · `gap-rest/compare.html`

| ms | compact-unrounded · Δ RMS (dB) | extended · Δ RMS (dB) |
|---:|---:|---:|
| 0 | +0.000 → +0.000 | +0.000 → +0.000 |
| 5 | -1.007 → +0.079 | +0.991 → -0.081 |
| 20 | -1.007 → -0.759 | +0.991 → +0.719 |
| 40 | -1.113 → -1.113 | +0.884 → +0.884 |

[ɯ → i · +2](../../../../../../examples/sdk/offline-singing/check_step_i_entry.py) · `--step-i-entry` + `--gap-i-body` · `stepIEntry=true` · `-stepientry/1` · `step-entry/levels.json` · `step-entry/scan.json` · `step-entry/{120,160}/compare.html` · `step-entry/{120,160}/focus/compare.html`

| ms | 120 / 160 BPM · n=4 · dB | 144 BPM · n=14 · dB |
|---|---:|---:|
| 10–25 | 2.007 → 0.508 | 1.261 → 0.384 |
| 25–50 | 1.454 → 0.214 | 0.819 → 0.433 |
| 50–90 | 0.646 → 0.189 | 0.381 → 0.219 |
| 15–75 | 1.268 → 0.185 | 0.744 → 0.319 |

[ɯ → a / o · −2](../../../../../../examples/sdk/offline-singing/check_falling_vowel_entry.py) · `--falling-vowel-entry` + `--step-i-entry` · `fallingVowelEntry=true` · `-fallingvowel/1` · `vowel-lines/levels.json` · `vowel-lines/scan.json` · `vowel-lines/{a,o}/compare.html` · `vowel-lines/{a,o}/focus/compare.html`

| ms | /a/ 160 · /o/ 120 BPM · n=4 · dB | 13 × 2 · n=26 · dB |
|---|---:|---:|
| 10–25 | 1.950 → 0.757 | 1.443 → 0.695 |
| 25–50 | 1.361 → 0.388 | 1.011 → 0.299 |
| 50–90 | 0.797 → 0.347 | 0.496 → 0.223 |
| 15–75 | 1.317 → 0.357 | 0.945 → 0.307 |

[ね → a · /e/ → /a/](../../../../../../examples/sdk/offline-singing/restart_host.py) · [check_restart_host.py](../../../../../../examples/sdk/offline-singing/check_restart_host.py) · `prepare SCORE REFERENCE VOICE EVENT` · `apply SCORE REFERENCE DRY_DIR JOINED_DIR OUTPUT VOICE EVENT` · `restart.json` · `restart-match/compare.html` · `restart-match/focus/compare.html`

| 160 BPM · 10–25 ms | Δ RMS (dB) |
|---|---:|
| compact-unrounded | -0.179 → -0.009 |
| extended | +0.292 → +0.015 |

[ね → a · 70 → 68](../../../../../../examples/sdk/offline-singing/check_restart_contour.py) · [restart_host.py](../../../../../../examples/sdk/offline-singing/restart_host.py) `apply --contour` · `vowel-contour/levels.json` · `vowel-contour/scan.json` · `vowel-contour/compare.html` · `vowel-contour/focus/compare.html`

| ms | compact-unrounded · Δ RMS (dB) | extended · Δ RMS (dB) |
|---|---:|---:|
| 10–25 | +0.814 → +0.061 | +1.482 → +0.103 |
| 25–50 | +1.249 → +0.073 | +1.730 → +0.050 |
| 50–90 | +0.262 → +0.039 | +0.588 → +0.152 |

[ね a · さ y](../../../../../../examples/sdk/offline-singing/check_restart_batch.py) · [restart_host.py](../../../../../../examples/sdk/offline-singing/restart_host.py) `batch SCORE DRY_DIR OUTPUT [--contour] --target VOICE EVENT REFERENCE JOINED_DIR …` · `duet-restarts/levels.json` · `duet-restarts/compare.html` · `duet-restarts/focus/compare.html`

| IPA · 48 kHz | frame | compact-unrounded · Δ RMS (dB) | extended · Δ RMS (dB) |
|---|---:|---:|---:|
| lead.12.p1 | 183735 | +2.037 → +0.176 | +2.037 → +0.176 |
| lead.14.p1 | 201735 | -1.753 → -1.343 | -1.753 → -1.343 |
| lower.12.p1 | 181935 | +1.223 → +0.061 | +1.889 → +0.103 |
| lower.14.p1 | 201735 | +0.808 → +0.275 | +2.200 → +0.244 |

[さ y · /a/ → /i/](../../../../../../examples/sdk/offline-singing/check_restart_recovery.py) · [restart_host.py](../../../../../../examples/sdk/offline-singing/restart_host.py) `apply --recover` · `batch --recover` · `vowel-recovery/levels.json` · `vowel-recovery/scan.json` · `vowel-recovery/compare.html` · `vowel-recovery/focus/compare.html`

| MIDI · 10–25 ms | Δ RMS · dB |
|---|---:|
| 72 · n=4 | 1.288 → 0.006 |
| 74 · n=4 | 0.854 → 0.289 |

[朝の海 · Mira esa arena](../../../../../../examples/sdk/offline-singing/morning_sea.py) · [restart_host.py](../../../../../../examples/sdk/offline-singing/restart_host.py) `apply --velocity` · `batch --velocity` · `morning-sea/morning-sea.ostf` · `morning-sea/compare.html` · `morning-sea/focus/compare.html`

| 10–25 ms | compact-unrounded · Δ RMS (dB) | extended · Δ RMS (dB) | velocity |
|---|---:|---:|---:|
| lead.7.0 | +2.537 → +0.410 | +2.537 → +0.410 | 64 · −4 dB |
| lower.12.0 | +1.288 → +0.044 | +0.968 → +0.120 | 72 · −3 dB |

[朝の海 · /i/](../../../../../../examples/sdk/offline-singing/check_settled_release.py) · `--settled-release` + `--breath-tail` · `settledRelease=true` · `-settledrelease/1` · `phrase-release/release.json` · `phrase-release/compare.html` · `phrase-release/focus/compare.html`

| 48 kHz | −20…−10 ms · withoutAir · dBFS | −10…0 ms · airDelta · dBFS | −10…0 ms · total · dBFS |
|---|---:|---:|---:|
| voice.lead · compact-unrounded | -24.26 → -27.90 | -51.16 → -44.15 | -31.20 → -32.43 |
| voice.lower · compact-unrounded | -24.93 → -28.58 | -50.35 → -42.12 | -34.82 → -35.00 |
| voice.lower · extended | -24.62 → -28.25 | -50.23 → -42.09 | -34.09 → -34.71 |

[Mira · /m/](../../../../../../examples/sdk/offline-singing/check_pickup_mi.py) · `--pickup-mi` + `--rest-entry --nasal-m --nasal-blend` · `pickupMi=true` · `-pickupmi/1` · `nasal-pickup/pickup.json` · `nasal-pickup/compare.html` · `nasal-pickup/focus/compare.html`

| 48 kHz | 10–25 ms · dBFS | 40–55 ms · dBFS | Δ dB |
|---|---:|---:|---:|
| voice.lead · compact-unrounded | -18.85 → -16.99 | -12.25 → -12.24 | 6.60 → 4.75 |
| voice.lower · compact-unrounded | -15.65 → -15.65 | -13.84 → -13.84 | 1.81 → 1.81 |
| voice.lower · extended | -15.65 → -15.65 | -13.30 → -13.30 | 2.36 → 2.36 |

[Mira · 75–100 ms](../../../../../../examples/sdk/offline-singing/check_pickup_ramp.py) · `--pickup-mi --smooth-pickup-mi` · `smoothPickupMi=true` · `-smoothpickupmi/1` · `pickup-ramp/sweep.json` · `pickup-ramp/compare.html` · `pickup-ramp/focus/compare.html`

| 48 kHz · compact-unrounded · MIDI 65 | /m/ 10–25 ms · RMS dBFS |
|---|---:|
| 3600 frames | -18.8516 → -18.8516 |
| 3900 frames | -18.8516 → -18.5606 |
| 4200 frames | -18.8516 → -17.9200 |
| 4500 frames | -18.8516 → -17.2788 |
| 4752 frames | -18.8516 → -16.9959 |
| 4799 frames | -18.8516 → -16.9871 |
| 4800 frames | -16.9871 → -16.9871 |

[Mira · /mi/](../../../../../../examples/sdk/offline-singing/check_upper_mi.py) · `--upper-mi-body` + `--smooth-pickup-mi` · `upperMiBody=true` · `-uppermibody/1` · `high-mi/register.json` · `high-mi/compare.html` · `high-mi/focus/compare.html`

| 48 kHz · MIDI | /m/ 10–25 ms · dBFS | /i/ 105–135 ms · dBFS | Δ dB |
|---|---:|---:|---:|
| compact-unrounded · 69 | -16.81 → -16.81 | -16.49 → -16.49 | 0.32 → 0.32 |
| compact-unrounded · 76 | -24.36 → -21.38 | -15.30 → -15.30 | 9.06 → 6.07 |
| compact-unrounded · 77 | -26.18 → -23.20 | -15.58 → -15.58 | 10.60 → 7.62 |
| extended · 69 | -16.81 → -16.81 | -15.54 → -15.54 | 1.26 → 1.26 |
| extended · 76 | -25.47 → -22.49 | -15.40 → -15.40 | 10.08 → 7.09 |
| extended · 77 | -24.34 → -21.36 | -14.93 → -14.93 | 9.41 → 6.43 |

[Mira · arena](../../../../../../examples/sdk/offline-singing/check_tap_opening.py) · `--tap-opening` + `--tap-smooth` · `+tap-opening/1` · `lookaheadFrames +2832` · `tap-opening/taps.json` · `tap-opening/compare.html` · `tap-opening/focus/compare.html`

| 48 kHz · frame · MIDI | /ɾ/ −6…0 ms · dBFS | 0–6 ms · dBFS | 20–50 ms · dBFS |
|---|---:|---:|---:|
| voice.lead · 186031 · 67 · /a/ | -11.83 → -11.83 | -11.66 → -11.66 | -12.09 → -12.09 |
| voice.lead · 245111 · 79 · /a/ | -8.84 → -10.24 | -8.38 → -10.07 | -10.89 → -10.89 |
| voice.lead · 295662 · 76 · /e/ | -14.86 → -14.86 | -15.92 → -15.92 | -14.85 → -14.85 |
| voice.lower · 186031 · 60 · /a/ | -12.08 → -12.08 | -11.94 → -11.94 | -12.07 → -12.07 |
| voice.lower · 245111 · 72 · /a/ | -14.75 → -14.75 | -14.92 → -14.92 | -14.08 → -14.08 |
| voice.lower · 295662 · 67 · /e/ | -11.08 → -11.20 | -10.68 → -10.82 | -11.63 → -11.63 |

[Mira · /ɾa/](../../../../../../examples/sdk/offline-singing/check_short_tap_opening.py) · `--short-tap-opening` + `--tap-opening` · `shortTapOpening=true` · `-shorttapopening/1` · `short-tap/gates.json` · `short-tap/short.json` · `short-tap/compare.html` · `short-tap/focus/compare.html`

| 48 kHz · /ɾ/ 1810 · /a/ 2483 frames | 0–6 ms · dBFS | 20–26 ms · dBFS | 42–50 ms · dBFS |
|---|---:|---:|---:|
| voice.lead | -8.68 → -9.66 | -10.54 → -10.54 | -24.68 → -24.68 |
| voice.lower | -15.24 → -15.23 | -14.46 → -14.46 | -30.40 → -30.40 |

## ja

「Mira」の弾き音を70 tick、母音を96 tickに短縮。母音開始からのRMS（オフ→オン）。短い母音では語尾の減衰を避けるため20〜30 msを参照し、母音長65〜100 msで従来の20〜50 msに徐々に戻す。弾き音長28〜42 msで補正を増やす。内部試験で弾き音を52 msに固定し母音長を50〜100 msの9通りに変えたとき、主旋律の冒頭レベルの幅は2.13→0.18 dB。全体と抜粋各2組未聴。

弾き音 /ɾ/ に続く母音の冒頭が安定部より0.8 dBを超えて強い場合、境界の前9 msから後20 msまで最大2.5 dB抑える。表は母音開始基準のRMS（オフ→オン）。再開用に弾き音の長さを2バイト追加し、旧状態は再利用しない。主旋律「Mira」と下声「arena」で4分割一致。全体は主旋律・二声、抜粋は各声部。未聴。

休符後の高い /mi/ で、弱い /m/ を最大3 dB補う。表は子音開始を基準とした内部試験のRMSと母音との差（オフ→オン）。2設定×11音高。試聴用スコアはスペイン語部分を二声とも1オクターブ上げた。主旋律のMIDI 77で差は10.60→7.62 dB。下声と後続母音は不変。全体と抜粋は未聴。

休符75〜100 msで /mi/ の補正上限を滑らかに増やす。表はエンジン内部で休符を変えた測定（オフ→オン）。2設定×7音高で4799→4800フレーム間の最大差は1.8662 dB未満から0.000006 dB未満に縮小。試聴用スコアでは直前の /a/ とノートを213 tick延ばし、休符を4750フレームにした。主旋律と二声の全体・抜粋は未聴。

曲頭または100 ms以上の休符後、同じ音節の /i/ に先行する /m/ の急な立ち上がりを最大2 dB補う。表は子音開始からのRMSと後半−前半の差（オフ→オン）。「Mira」では主旋律の3〜45 ms内だけ変化。下声2設定と母音は不変。4分割一致。音量を揃えた主旋律と二声の全体・抜粋は未聴。

「あさのうみ」の /i/ で線形ピッチカーブが0セントに戻り、60〜120 ms経過する間に従来の息の処理を段階的に戻す。表は休符開始を0 msとしたオフ→オンの実測値。withoutAir は語尾のノイズ源を止めた再合成、airDelta は通常合成との差分、total は出力全体。差分は実際の呼気の測定ではない。両側に同じ弱音を適用し、休符後の /a/ まで4分割で一致。全体4組と抜粋4組未聴。

「あさのうみ、あおいそら。Mira esa arena」の二声。表は弱音適用前の連続音との差。下声のみ設定を切り替える。--velocity は発音補正の後で全声部の明示された弱音を反映し、velocityStems に記録する。非対応の弱音や velocityDeviation は出力前に拒否。試聴の両側に同じ弱音を適用。各声部10子音と5休符のPCM、32セントのカーブ、母音単位の再開を確認した。息遣いと明瞭度は未評価。全体4組と抜粋4組。

表は4種類の休符後の /i/ と連続音の平均絶対差（--contour → --recover）。延長処理を含み、100 msを超える母音で10〜25 msと25〜50 msがともに弱いとき、最大2.4 dBまで補う。従来音声と比較音声の大きい方のピークを上限とし、余裕がなければ従来処理に戻す。36条件中8条件で補正、28条件はPCM不変。二声で共通の主旋律は−1.343→−0.101 dB。主旋律と二声の2組と抜粋2組は未聴。

主旋律と下声で各2箇所を指定した例。表は発音開始フレームと連続音との差（10〜25 ms、処理前→後）。列は下声の設定で、主旋律は共通。各 --target に、元スコアのその休符だけを詰めた比較スコアと同一エンジンの合成結果を渡す。上の短いコマンド例は2箇所を選択。重複・不一致は出力前に拒否。restart.json の changes に声部別の処理範囲と参照情報を記録する。全体4組と同時発音の抜粋4組は未聴。

表は18.75 ms休符後と連続音の差（従来→延長あり）。100 msを超える母音で、10〜25 msと25〜50 msの両方が強い場合に最大2.4 dB減衰。3区間のどれかで差が拡大するときは調整を弱めるか従来処理に戻す。途中再開には母音冒頭90 msの両音声と元の母音長を使う。54条件中19条件で延長、35条件はPCM不変。10〜25 msの平均絶対差0.396→0.108 dB。二声と下声の計4組と抜粋4組未聴。

表は二声の下声と連続音の差（ホスト処理前→後）。prepare は前のノートと末尾母音を伸ばして30 ms未満の休符を埋める比較用スコアを新規作成。原本と比較用を同じエンジンで別々に合成し、apply には各音声に対応する実ファイルと信頼済みの結果を渡す。上の apply 例は試験で合成済みの組を使う。同じフレーズ内でピッチカーブのないIPA母音が対象。10〜25 msのエネルギー差の95%を目標に最大±0.6 dB調整。短区間36条件の平均絶対差0.589→0.301 dB、最大残差1.608 dB。全体4組と抜粋4組未聴。

表は6.25 msの休符後と連続音の平均絶対音量差（オフ→オン）。全音下行で異なるIPA母音 a e i o u ɯ の間を移るときに、10〜98 msの範囲で膨らみを抑える。MIDI 69以上は変更しない。二声の下声4条件で相関から推定した音程の変化は最大0.12セント以内。独立区間26条件の10〜25 msで25条件は差が縮小、compact-unrounded の /e/ → /a/ は0.040→0.338 dBに拡大。対照10条件はPCM不変。nasal-core/7 で再開状態を再生成する。全体8組と抜粋8組は未聴。

表は連続音と短い休符後の /i/ の平均絶対音量差（補正前→後）。120・160 BPMは二声の下声で6.25 ms休止、144 BPMは独立した短区間。全音上行で冒頭10 msを保ち、10〜25 msが50〜90 msより1.5 dB以上弱ければ補正しない。それ以外は最大1.85 dB抑え、98 msまでに戻す。nasal-core/6 で再開状態を再生成。ホストの弱音処理前。全体8組と600 msの抜粋8組は未聴。

休符なしの /i/ との音量差（先頭と末尾10 msを除く、弱音処理前、オフ→オン）。同一フレーズの30 ms未満の休符で、3半音を超える上行を最大±1.25 dB調整。前の母音の10〜45 msを基準にする。後続音にピッチ指定がある場合や前の音程が戻らない場合は対象外。再開状態は nasal-core/5 で作り直す。5 msの音高別区間試験は12条件中10条件で差が縮小、2条件は不変。弱音適用後の8組は未聴。

弱音を付けるホスト例。表は直前の休符長と母音の実測値（処理前→後）。元スコアと一致する標準の合成結果を使い、ノート頭から始まる30 ms以上の単一IPA母音に、両端10 msの移行を付ける。velocity 1〜95は (値−96)/8 dB、未指定と96以上は変更なし。この換算は例独自のもの。velocityDeviation、不一致、対象外の弱音は拒否する。出力は声部別WAV、mix.wav、処理記録。16組未聴。

表は連続する上行で前の /ɯ/（境界の60〜20 ms前）から /i/（15〜75 ms後）への音量低下量。左が補正前、右が補正後。90 ms超260 ms未満の /i/ で2.5 dBを超える低下を最大3.5 dB補う。再開用に直前の音量を保存するため、設定変更時は nasal-core/3 の状態を破棄して /4 で再合成する。下声と二声の比較は未聴。

2オクターブを超えて下降する短い /n/ で、発振周期に沿って推定した基音の一部を90度進めて混ぜる（最大10%）。表は8開始位相の平均絶対偏差（オフ→オン）。φは等位相、msは中心合わせの固定窓。固定窓80通りのうち51通りで減少。音量も変わるため、音程の聴感評価は別に行う。32組と短縮版6組は未聴。

上図は --wide-nasal-period のオンとオフで平均絶対偏差がどう変わったかを示す。青緑の負値は減少、橙の正値は増加。行は直前の /i/ の開始位相に加えた周期の割合、列は測定窓の幅。左右の窓の中心を半サンプル単位でそろえ、両方で推定できた9点（*は8点）を比較した。前の表の4 ms列とは窓の置き方が異なる。先に wide-period を生成し、同じディレクトリを指定する。位相を変えた内部試験の状態はホスト用に保存しない。

短い /n/ が1オクターブを超えて下降するとき、前後2周期まで混ぜる。表は4 ms窓の平均絶対偏差。左の範囲は指定どおりに発振した既知波形（初期位相4通り、第2倍音の振幅比0・0.4・1）、右の2列は追加補正オフ→オン。既知波形の偏りは差し引かない。数値が増えた条件も含む。40組と、そのうち下声のみ6組を0.6秒に切り出した短縮版は未聴。

短い下降の /n/ 内で発振器の位相に合わせて前後1周期の音を混ぜ、両端の1周期は残す。図は指定した下降に沿って波形を等位相間隔に並べたときの周期のずれと相関 r。窓が収まる区間のみ表示。表は別途、元のPCMを4 ms窓で測った平均絶対偏差（オフ→オン）。どちらも指定音程付近の推定値で、聴感上の音程を保証しない。24組未聴。

直上の表は /i/ 末尾の50〜30 ms前と最後の10 msの音量差（追加補正オフ→オン）。指定基音の第3倍音が第2フォルマントから155 Hz未満で、先行する /n/ に向けて4.5 dBを超えて弱まる場合に最大3 dB補う。カーブ付きの /i/ は対象外。既存の鼻音用の1バイトで補正量を引き継ぐ。16組未聴。

直上の表は /ni no/ の /i/ 冒頭10 msの基音振幅（Hann窓、追加補正オフ→オン）。後続の /n/ は次の音符より30 ms先行。母音長30〜45 msで補正を徐々に有効にし、低い共鳴の立ち上がりを標準11.1 msにそろえ、音高別の調整を残す。元の立ち上がりがそれより短い場合は維持する。24組未聴。

直上の表は /ni/ の /i/ 冒頭10 msで指定基音を測った値（オフ→オン、Hann窓）。JSONの各配列はRMSと第1〜6倍音の順。持続部は50〜60 ms。600〜920 Hzの範囲で第2フォルマントから最寄りの倍音が70 Hzを超えて離れると低い共鳴を早める。ピッチカーブ付きの音には適用せず、`--upper-i` と併用不可。24組未聴。

直上の表は鼻音の冒頭（0〜6 ms）と中央（12〜18 ms）の音量差（オフ→オン）。負値は音量の上昇。20 msを超える補正済みの鼻音で1 dBを超えて弱まるときだけ、4〜30 msの範囲で最大3 dB補い、既存補正と合わせて4 dB以内に収める。後続の /i/ は変更しない。試聴評価は未実施。

上の表は既存の鼻音補正から高音補正を加えたときの /a/ 持続部と末尾の差。MIDI 70〜76で徐々に効かせ、4半音以上の上行では追加補正なし。先行する /m/ と /n/ に向けて最大4 dBの補正を最大9 ms早く立ち上げる。再開形式は同じでもエンジン識別子を分ける。24組は未聴。

表は /a/ の末尾60〜30 ms前と最後の12 msの音量差（オフ→オン）。7半音を超える下降で、先行する /m/ に向けて母音が2.25 dBを超えて弱まるとき、母音末尾20 msと鼻音冒頭16 msに最大4 dBを加える。先読みを44 ms追加。再開形式 `+nasal-link/1` は滑音の音程差の直前に補正量1バイト（0〜255で0〜4 dB）を保持。旧状態は再利用しない。16組は未聴。

表は /s/ を40→41 tickに延ばしたときの低声部 /a/ の音量差（dB、補正オフ→オン）。ピッチカーブのある低音で25〜45 msを基準に冒頭24 ms以内を調整。先読みは45 ms追加、合計は最低65 ms。MIDI 55の10 ms、54の15 msでは差が少し増えた。主声部・子音・24 ms以降は同一。20組は未聴。

ピッチカーブを持つ /a/ の立ち上がり補正を、先行する /s/ の長さ10〜14 msで徐々に強める。12 msをまたぐ38→39 tickの編集で低声部の冒頭10 msの差が3.68→0.66 dB。/h/ と /z/ の対照例は同一。位相固定の試験は別に記録。旧版比較8組を作るには出力先の後に信頼できる `continuous.py`（123f1dcf6）のパスを渡す。聞き取りやすさは未評価。

折り返しでピークが補正区間に入ると、従来は母音冒頭の補正全体が消える場合があった。v2はピーク付近だけで増幅を抑える。長いベンドは60 msで到達、40 ms保持、60 msで復帰。表の周波数は保持部の整数フレーム相関による推定。オン・オフ14組に加え、信頼できる旧版 `continuous.py`（d6c8e55ff）を出力先に続く第2引数に指定すると旧版比較6組も生成する。未聴。

低声部の MIDI 55 で /a/ の開始から15 msかけて指定のセント値から0へ戻す。発振器と同じ位相の進み方で2周期を測り、長さが異なる区間の平均パワーを比べる。補正は冒頭6 ms以内。カーブなしと水平カーブの冒頭3 msの音量差は1.359→0.013 dB。後続の波形は同一とは限らない。±300セントで区間再開と差分合成を確認。10組は未聴。

ピッチカーブのない /a/ で、ノートの音高から求めた周期が3 ms超7 ms未満なら、冒頭2周期分の音量も比較して最初の6 ms以内を調整する。表は旧補正→併用時。周期の右は30〜70 msの波形から測った繰り返し間隔。MIDI 53・54のピークは旧補正より1 dB未満上昇し、未補正時以下。人工的な開始位相8通り×5音高は別試験。試聴は通常合成の10組で未評価。

短い /s/（6 ms超16 ms未満）の後でIPA /a/ が急に強くなる場合に、最初の6 msだけを調整する。冒頭3 msより次の3 msとその次の3 msがともに12 dBを超えて強い場合が対象。表は変化した声部のみ。200 BPMで低声部を extended に切り替えても発音時刻は同一。compact は /ɯ/ が未対応で厳格モードでは出力前に停止。12組は未聴。

`--brief-s-join` は50 msを超えるIPA /i/ の末尾が急に弱まるとき、次の /s/ の長さが6〜9 msで補正を徐々に強める。通常は9〜12 ms。子音の前半16 tickは200 BPM、後半は表のテンポ。開始と終了を別々に丸めるため、同じ32 tickでも声部間で1フレーム差が出る。/s/ のPCMは不変。時刻編集では対象声部を全体合成し、その後の音高編集では差分合成。10組は未聴。

表は低声部の /s/ 開始前後3 msの音量差。短母音の処理に加えて、両オプション併用時はIPA /i/ が50〜75 msの間で補正を徐々に強め、それ以上でも急に弱まる末尾6 msだけを最大5 dB補う。主声部120 msでは2.237→0.121 dB。低声部180 msと両声部の /m/・/n/ の例は変更なし。10組は未聴。

短い /i/ の補正を70〜110 msで徐々に強める。基準は開始85 ms後と終了20 ms前のうち早い方までの20 ms。最後の15 msと続く /k/ 以降は低声部もミックスも一致。100 msの前後1 tickを含む8条件を検証し、80 msと100 msで分割再開も照合。試聴8組は未評価。

日本語の「ぬ」からスペイン語の「y」へ上がる例。150 msの /i/ で冒頭と後半の音量差が0.75 dBを超えた場合に、最初の90 msだけ最大3.5 dB補う。表は補正オフ→オン。同音、1 tickの隙間、/a/ はPCMと保存状態が一致。MIDI 72は母音境界から再開した音声も一致。低声部と二声の8組は未聴。

日本語の「ぬ」からスペイン語の「tu」へ。80 msの母音にだけ基音の音量補正をかけ、最後の28 msで元の音量追跡に戻す。共鳴追従は両条件とも有効。補正の有無で母音後の低声部とミックス、保存状態が一致した。連続発音と1 tickの隙間では区間再開も確認。低声部と二声の8組は未聴。

「みぬ」を移調し、共鳴追従のみ→基音の増幅率も補正、の順で比較。dBは追従なしとの差。第2〜第6倍音の合計パワーと基音の比を、振動位相に合わせた16 msのハン窓で測った。頂点は9 ms窓でPCM推定音高と振動位相を比較。MIDI 60では頂点の差が少し増えた。68は3条件のPCMが一致。低声部と二声の8組は未聴で、歌詞の聞き取りやすさは未評価。

「ぬ」の低声部で母音の−65セントから上昇する速さを変える。基本周波数が第1フォルマントを上回るとき、共鳴の上昇を最長3 ms延ばす。補正幅は最大42 Hz、復帰は最長110 ms。次のピッチ点と母音終端の12 ms前までに戻し、戻り時間が8 ms以下なら補正しない。上表は16.85 msで折り返した場合の絶対差、下表は頂点と151フレーム後の符号付きの差。9 ms窓の推定音高から振動位相の音高を引いた値をセントで示す。同位相の正弦波は測定の参考。＋25の対照はPCM一致。音程幅6組と時刻8組は未聴。

減速する「ぬ」で、スコア先頭からの経過時間を分数で足し、各位置で一度だけ丸める。子音を減速点の前後で分けて長さを丸めると両声部で1フレーム長くなる。表は減速点のPCM推定音高と振動位相との差。weak は周期を特定できない窓。再加速時の母音内のピッチ補間も確認した。同じスコアで鼻音補正の有無を比較した主旋律と二声の2組は未聴。

二声の「ぬ」で、子音の途中でテンポを倍にする。主旋律はテンポ変更前のピッチを50セント上げ、低声部は母音開始から7.5 msで−65から＋25セントへ動かす。同時編集と各声部から始める順次編集で、一括合成と同じミックスになった。試聴は各声部の単独編集、二声同時編集、主旋律編集後に低声部を加えた変更の計4組。歌い方の指定が異なり、エンジンの優劣は評価しない。比較名を明示した場合は低声部でもその名前を保存する。

「み」から「ぬ」へ下がるときのピッチカーブだけを編集。第2倍音が1740 Hzを横切る2例では、出発側の補正が最大になる幅を300 Hzから110 Hzに縮めた。表は補正オフ→オンで、元のPCMの7点と声帯振動位相を比較。横切らない2例では主旋律全体のPCMが一致した。81.5→76では差分合成と一括合成のミックスも一致。nasal-interval/compare.html の4組は未聴。

短い「ぬ」の下降を補正オフ→オンで比較。raw は元の音声で周期が検出できた点数。aligned はスコアの下降に合わせて時間軸を伸縮した12 ms窓での最大差で、独立した音程評価には使えない。正弦波でも手順を照合。35 msで子音の途中から再開したPCMも一致。short-slide/compare.html の主旋律と二声の計6組は未聴。

「ぬ」の子音が90 msを超えても、音程が下がる最初の90 msに補正をかける。短い子音では25〜40 msで徐々に有効になる。表は補正オフ→オンで、下降中の18窓におけるPCM推定音高と振動位相の音高の絶対差。旧版の保存状態は新しいエンジンIDで再利用しない。1 tick延長後は主旋律全体を再合成し低声部を再利用。nasal-rate/compare.html の4組は未聴。

「ぬ」の下降中に第2倍音が鼻音の第2フォルマントを通過するとき、共鳴が残る時間を短くする。表は鼻音開始37.5 ms後のPCM推定音高と振動位相から求めた音高の差。control は基音と第2倍音の比を固定した同じ下降、weak は周期が弱く推定を保留した窓。back-crossing/compare.html の主旋律と二重唱は聴感未評価。

「ぬ」の第2倍音が第2フォルマントに近づくとき、基音を補う。下降時（base → revised）と上行時（rise）を比較。主旋律のPCMを12 msずつ5 ms間隔で調べ、目標音高を使わずに周期を推定してから、振動位相と照合する。無音・弱い周期・約1オクターブの差を別扱いとし、残りの絶対差を集計。H2/F0 は母音開始前後7.5 ms以内の4窓で位相を使って求めた第2倍音と基音の比の中央値。下降時の共通46窓の絶対差中央値は2.65→2.71セント。back-join/compare.html の4組は聴感未評価。

ノートを変えず、ピッチカーブだけで「み」から「ぬ」への進行を変える。図の実線は振動位相から測った音高、破線は先行子音の間も前のノートに残る直線カーブ。0 msで /n/ が始まり、60 msで次の母音に届く。step が0 msで切り替わるときは直前の音からつなぐ。この補間は参照エンジンの例。bend-n/compare.html の下行4組は聴感未評価。

高い「み」から「ぬ」へ大きく下がるとき、直前の母音から /n/ の低い共鳴を基音に近づける。表は鼻音冒頭の10 msと、鼻音開始20 ms前から40 ms後までの隣接10 msの最大音量差。低声部と上行の波形は不変。鼻音開始、10 ms後、母音開始で分割しても一括合成と一致した。wide-n/compare.html の4組は未聴。

「ぬ」の /n/ が同じノートの /u/ または /ɯ/ へ急に開く場合にも、下表の「む」と同じ方法で音量の段差を抑える。上行（MIDI 60→64）は波形不変。下行では母音開始の20 ms前で分割しても一括合成と一致。nu-release/compare.html の4組は未聴。

「む」の /m/ から /u/ または /ɯ/ に移る直前、音量が急に上がる場合だけ鼻音の強さを整える。表は母音開始の50 ms前から10 ms後までを10 msずつ区切った最大音量差と鼻音全体の音量変化。今回の上行（MIDI 60→64）と主旋律は波形不変。低声部の直前の音を変更すると主旋律を再利用し、低声部の差分合成は新規合成と一致した。mu-release/compare.html の4組は聴感未評価。

「む」の /m/ の響きが弱いときに、同じノートの /u/ または /ɯ/ に入る前に1,040 Hz付近の成分を補う。表は低声部の鼻音が始まって10〜30 msの基音と第4倍音、帯域別のエネルギー比、鼻音全体の音量変化。主旋律、鼻音の最後の24 msと母音は変わらない。mu-pole/compare.html の低声部と二重唱4組は聴感未評価。

「ぬ」と「む」を入れ替えると、子音の約24 ms前から波形が変わる。表は最初と最後の差を含む範囲。編集と取り消しの差分合成は新規合成と一致した。試聴4組では最後の音節だけを「ぬ」「む」または nu、mu で記録し、回答を別の場所に保存する。集計は正答、取り違え、その他、空欄を区別する。自然さは独立した5段階評価。実回答なし。

同じノートの /n/ から高い /u/ に移るとき、基音を少し早く立ち上げる。/ɯ/ 自体には適用しない。表は母音の開始10 ms前から30 ms後までを10 msずつ区切った際の、隣り合う区間の最大音量差。MIDI 64の低声部は不変。再開用の状態は直前の鼻音を区別するため旧版と共有しない。nu-entry/compare.html の4組は聴感未評価。

日本語とスペイン語の2声で「ぬ」を歌う。Compact は /ɯ/ に未対応で、厳格モードでは音声を出力しない。例の map.json はこのエンジンの日本語に限り /u/ で近似する。対応するシンガーに替えると元の /ɯ/ に戻り、スコアは変わらない。switch-ja/compare.html の6組は主旋律と二重唱。答え合わせでは key.json の mapping が近似と元の発音、残りは語尾補正の有無。聴感未評価。

休符前の高い「ni」「nu」で母音の響きを残す。表は最後の10 msと直前の10 msの音量差、末尾10 msの息成分（息を切った波形との差分）の全体に対する相対レベル。MIDI 64の低声部は変化なし。歌詞と発音を ni から nu に替えた差分合成は全体合成と一致。試聴用の `close-rest/compare.html` は音量をそろえた8組で、聴感は未評価。

休符前で160 msを超える母音の声を少し早めに弱め、息を終端まで残す。700 ms以上は従来の処理。表は最後の10 msとその直前の10 msの音量差。Δ air は息の生成だけを止めた場合との差分波形について、最後の10 msの実効値が補正でどう変わったかを示す。休符は無音のまま。母音を45 ms短くするとホストは主旋律を全体合成し、低声部を再利用する。比較用の `medium-tail/compare.html` の4組は聴感未評価。

「の」の母音が飛び出すとき、従来の `--no-arrival` を長い鼻音の補正と併用できる。表は「み→の」の母音の冒頭と60 ms後の音量差。2声部・2設定の全20か所中11か所で差が縮まり、冒頭の第2倍音と基音の比の変化は最大0.001 dB未満。設定変更後は再開状態を作り直す。比較用の `settle-no/compare.html` の4組は聴感未評価。

「み」から「の」へ音程が下がるとき、母音の直前に /n/ が急に強くなるのを抑える。48 ms超90 ms未満の /n/ で、最初の40%と末尾2 msは保つ。表は隣り合う同じ長さの窓を0.5 msずつずらした音量差の絶対値の最大。3種類とも差が減り、ピークが増えないときだけ補正する。主旋律と二声の4組を `long-no/compare.html` で比較できる。聴感未評価。

編集前の保存済み声部を区間試聴する。FOLDER はホストの出力、INDEX は0始まりの声部番号。信頼できる同じエンジンのコマンドを指定する。START 以上 STOP 未満の絶対フレームで、残響尾は含めない。開始位置以前の直近の状態から再開し、終点の先30,480フレームと境界をまたぐ音素の残りまで合成する。保存済み波形と一致した部分を新規フォルダの `excerpt.wav` に、位置と合成範囲を `excerpt.json` に保存する。範囲外、状態不足、能力・波形の不一致はエラー。表は8声部の実測。/n/ の次の /o/ 以降を省くと末尾約30 msが変わる。

高音域の「み」は移行前後の音程の中間を基に /m/ の減衰量を変える。表は音素の中央1/3の差。2回の /m/ の途中でテンポを変更し、低声部は逆方向へ動く。最初の変更を24 tick遅らせると両声部とも360フレーム伸びる。ホストは全曲を再合成し、別の検査ではフレーム115200から再開して一致を確認。比較用の `slide-mi-down/compare.html` と `slide-mi-up/compare.html` の計8組は聴感未評価。

遅めの「み」の反復では、上の声部の /m/ が35 ms超90 ms未満、続く /i/ が115 ms未満なら最大1.65 dBの補正も試せる。従来の短音用の補正と強い方だけを使う。表は各音素の中央1/3の差。100 msの休符後の最初の「み」と低声部は同じ波形。試聴用の4組は `slow-mi/compare.html`。聴感未評価。

高い音域で「み」を続けて歌うとき、母音を聞き取りやすくするため、つながった /m/ の中央を最大3.1 dB下げる。MIDI 64超、/m/ が12 ms超65 ms未満、直後の /i/ が90 ms未満の場合が対象。前後2 msは保つ。表は各音素の中央1/3の音量差。主旋律と二声の4組を `repeat-mi/compare.html` で比較できる。聴感未評価。

母音 /i/ の両端と折り返しを結ぶ3点の線形ピッチカーブが対象。折り返しの前後がそれぞれ70 msを超えるとき、母音の両端から35 ms内側で測った音量を直線で結び、折り返しの音量を引く。測定窓は各30 ms。正値が落ち込みで、補正は最大0.75 dB。60 msの母音を3回繰り返した部分は同一。`bent-i/compare.html` は低声部と二声の4組。聴感未評価。

第1フォルマントに基音が近づくときに /i/ の低い共鳴を弱め、高い共鳴を補う。歌手のフォルマントと発音中の音高に応じて両声部で働く。65 ms以下の母音と両端4 msは保つ。表は6音節目の低声部。母音全体のRMSと、中央100 msで基音に対する倍音の強さを測った。`low-i/compare.html` は低声部と二声の4組。標準ミックスを使用し、聴感は未評価。

24音節の二声で歌手を片方ずつ替え、元の組み合わせに戻す。4回とも変更した声部だけを合成し、新規合成と一致した。表は6音節目「み」の低声部と主旋律の差。別出力の `preview.wav` では、同じ母音で低声部が0.75 dBを超えて強いときだけ低声部を最大3 dB下げる。両端の移行は各24 ms。調整値は試聴用で、声部別WAVと標準の `mix.wav` は保存する。`swap-balance/compare.html` の4組は聴感未評価。

同じ24音節の二声で、短い休符を挟む声量、下行、上行、鼻音の立ち上がりの4補正をまとめて比較する。表はスコア先頭からの位置と、鼻音の冒頭・中央・末尾の12 ms窓の周波数ピーク。9音節目と17音節目は母音でテンポが変わり、子音は変更前のテンポで先行する。両歌手で後半の主旋律だけを編集し、低声部を再利用したミックスは新規合成と一致。`crossing/compare.html` の4組は聴感未評価。

短い休符から上行する /n/ を歌い出すとき、最初の8 msが次の8 msより3 dBを超えて弱い場合に、冒頭の1 msを残して最大4 dB補う。表のΔは後半から前半のRMSレベルを引いた値。無音240サンプル、母音、低声部、再開状態は同一。最初の16 msのピークは増えなかった。`ni-onset/compare.html` の4組は聴感未評価。

「はなのこ、ni me mira, ni me nota」の /n/ で、直前の母音から目標音まで上がる動きを残す。同じフレーズで休符が20 ms未満、上行幅が2半音超12半音以内のときに適用する。ピッチカーブ指定時は対象外。表は連続歌唱とのRMS差の絶対値と、鼻音内の12 ms窓3か所で測った周波数ピーク。無音24サンプルを維持した。`ni-rise/compare.html` に音量を合わせた4組を収録。聴感は未評価。

「はなのこ、mi camino」で1 tickの無音を保ち、/m/ の中で音程を下げる。同じフレーズで母音から /m/・/n/ に移り、休符が20 ms未満、下行幅が4半音超12半音以内の場合に従来の移行を拡張する。ピッチカーブ指定時は対象外。表は連続歌唱とのRMS差の絶対値と、鼻音内の12 ms窓3か所で測った周波数ピーク。`mi-glide/compare.html` に音量を合わせた4組を収録。聴感は未評価。

「ね」から「mi」へ移る主旋律に1 tickの隙間を入れた。表は連続歌唱とのRMS差の絶対値（小数第2位まで）。同じフレーズ内で母音から /m/ または /n/ に移るとき、40 ms未満の休符では直前の声量をゲイン調整に使う。隙間の24サンプルは無音のまま。`mi-gap/compare.html` は隙間ありの同一スコアで補正前後を比べる4組。聴感は未評価。

同じ4音の旋律を4回繰り返し、日本語からスペイン語に移る。既存の `--close-support --short-close-support --front-i` を組み合わせたときの主旋律の変化を示す。表は歌唱順。休符直後の A4 は変化が小さい。低声部は同一。後半の音程編集と歌手切り替えを新規合成と照合した。`wind-path/compare.html` に音量を合わせた匿名比較4組を収録。聞き取りと自然さは未評価。

主旋律の「se nota」が1オクターブ上がるとき、/n/ の末尾で音が急に弱まる場合に、最後の18 ms内で強弱を調整する。対象は上行幅が100セント超、到達音がMIDI 73〜81、鼻音が18 ms超60 ms未満。表は /o/ の直前に続く6 msずつの音量差。鼻音全体のRMS差は0.001 dB未満。母音と低声部は同一。`upper-no/compare.html` の4組はベンドなしで音量を合わせた匿名比較。聴感は未評価。

「se nota」の主旋律を上げ、短い /o/ の基音が第1・第2フォルマントの間で弱まるときに音高に追従する共鳴を加えた。対象は6 ms超80 ms未満。表の比較基準は前後の母音のdB値の平均。補正前後で鼻音、後続の /t/ と低声部は同一。`upper-o/compare.html` で主旋律と二声の4組を音量を合わせて比較できる。聴感は未評価。

「nota」の低声部で /o/ の長さを変え、後続の /t/ と /a/、ピッチカーブを移動した。時刻変更時は低声部を全体合成し、続く音程変更だけでは途中から再開した。全10条件で主旋律を再利用し、二声とミックスのWAVが新規合成と一致した。表は聴感評価を含まない。

`low-no/compare.html` は「ささのは、se nota」の低声部と二声の匿名比較4組。上行する /no/ で鼻音の後半に声量が集中した場合、冒頭と末尾の各1 msを残し、エネルギーの一部を前半へ移す。対象は到達音がMIDI 53〜64、鼻音が24 ms超55 ms未満の区間。表は鼻音内の強弱。鼻音全体のRMS差は0.001 dB未満で、母音と主旋律は同一。聞こえた歌詞と自然さの回答は未収集。

`linked-nasal/compare.html` で「ささのは、su casa」の独唱と二声を聴く。変更版は既存の4つの処理を組み合わせ、/n/ の1,600フレームで完全4度を移行する。表は鼻音開始後5〜20 msと母音開始後25〜50 msの音量差、および基音付近のピークの推移。上行の低声部では鼻音が母音に対して約1.7〜1.8 dB弱くなった。8組の順序は無作為で、変更版が先の組と後の組が同数。聞こえた歌詞と自然さを回答JSONに保存し、採点前は対応表 `key.json` を開かない。聴感未評価。

`linked-s` の `extended-mix.wav` と `compact-mix.wav` は従来版、無音0.5秒、変更版の順。各テイクの約0.067秒と0.852秒にある /s/ の直後3 msと直前3 msの音量差を示す。20 ms超50 ms未満の母音が急に弱まり、次の音節の /s/ が強い場合だけ、母音の末尾6 ms以内を補う。子音が9 ms以下なら変更しない。子音のPCMと時刻は同一。先読みは既存値に9 msを加え、最低18 ms。歌詞を「su cosa」に替えた差分合成を全体と照合した。聴感未評価。

第3の比較 `short-u-balance` は、基音に対する2つの共鳴器の応答差から、/u/ の中ほどの音量を補う。最初の10 msは変更しない。各シンガー内で同じスコアの共鳴調整版と音量補正版を順に聴ける。2人の主旋律の音高は表の通り異なる。下表はエンジン単体で共鳴調整なしを基準に母音全体のRMSを比較した値。96件中58件は基準に近づき、24件は同じ、14件は最大0.057 dB遠ざかった。対照の /tuk/ 48件はPCM一致。聴感は未評価。

第2の比較 `short-u` では、/s/ に続く20 ms超40 ms未満の /u/ に線形ピッチカーブがあり、基音が第1フォルマントに近い場合に、同じ声門パルスで帯域幅260 Hzの共鳴を重ねる。比較は `compact-lead.wav` などで補正前、無音0.5秒、補正後の順。声門の位相差から求めた音程は指定通り。15 ms窓の相関推定は同じ位相の正弦波でも音程移行の影響を受ける。表のPCM値は知覚音程を示すものではない。Extendedの起音の音量差は約0.26 dB増えた。試聴評価は未実施。

新しい出力先の `extended-mix.wav` と `compact-mix.wav` は、同じスコアの従来版、無音0.5秒、変更版の順で音量を揃えた。/s/ 後のカーブ付き母音が20 ms超40 ms未満のとき、冒頭15 msの強弱を調整する。表は開始5 ms前から15 ms後までの隣接5 ms区間の最大音量差。語尾と次の子音は同一。14 ms時点の音程推定は指定から最大20.2セントずれた。短い窓には音程移行も含まれる。聞き取りやすさと自然さは未評価。

## en

Mira uses a 70-tick tap and 96-tick vowel. RMS from vowel onset, off → on. To avoid the final fade, use 20–30 ms on short vowels and blend back to 20–50 ms over 65–100 ms of vowel duration. Tap weighting rises over 28–42 ms. Internal probe with a 52 ms tap and nine vowel durations from 50 to 100 ms reduced lead attack spread from 2.13 to 0.18 dB. Two full and two excerpt pairs unrated.

When a vowel after /ɾ/ starts over 0.8 dB above its body, ease the boundary by up to 2.5 dB from −9 to +20 ms. RMS relative to vowel onset, off → on. Two extra checkpoint bytes hold the tap duration. Rebuild old states. Four-part parity for Mira lead and arena lower. Full lead and duet pairs and individual excerpts unrated.

Support weak high /m/ before /i/ after rests by up to 3 dB. Internal RMS probes relative to consonant onset and vowel minus nasal levels, off → on. Two profiles, eleven pitches. Both Spanish parts rise an octave in the listening score. Lead MIDI 77 gap 10.60 → 7.62 dB. Lower part and vowel unchanged. Full pairs and excerpts unrated.

Ramp the /mi/ gain limit over 75–100 ms of silence. Internal rest probes, off → on. Across two profiles and seven pitches the largest 4799→4800 frame step fell from 1.8661 dB to under 0.000006 dB. Listening score extends the preceding /a/ and note by 213 ticks for a 4750-frame rest. Full and excerpt lead and duet pairs unrated.

At song start or after at least 100 ms of rest, support steep /m/ attacks before same-syllable /i/ by up to 2 dB. RMS from consonant onset and late minus early levels, off → on. Only 3–45 ms of the Mira lead changed. Both lower settings and vowel unchanged. Four-piece parity. Matched lead and duet pairs, full and excerpt, unrated.

After the linear bend on /i/ returns to zero cents, restore the existing breath treatment over 60–120 ms. Off → on levels relative to rest onset. withoutAir disables the release noise source, airDelta measures the PCM difference from that rerender, and total is the full output. The difference does not measure human airflow. Both takes use the same velocities. Four-part parity through the next /a/. Four full pairs and four excerpts unrated.

A Japanese and Spanish duet. The table shows differences from joined takes before velocity, varying the lower profile only. --velocity applies authored soft notes across all voices after matching and records velocityStems. Unsupported soft notes and velocityDeviation fail before output. Both listening versions include identical velocity instructions. Verified ten consonants and five gaps per voice, a 32-cent arc and vowel resumes. Breathing and intelligibility remain unrated. Four full pairs and four excerpts.

Mean absolute difference from joined /i/ across four rests, --contour → --recover. Includes contour matching. For vowels over 100 ms with a deficit in both 10–25 and 25–50 ms, restore up to 2.4 dB. Use the louder peak of the previous and joined windows as a ceiling. Retain previous output without headroom. Eight of 36 probes changed, 28 identical PCM. The common lead changed from −1.343 to −0.101 dB. Lead and duet pairs plus two excerpts unrated.

Two events per voice. The table gives start frames and signed 10–25 ms differences from joined takes, before → after. Columns vary the lower voice only. Repeat --target with a separate comparison score closing only that gap and its matching same-engine render. The shorter CLI example selects two events. Duplicate or mismatched inputs fail before output. restart.json records windows and reference bindings in changes. Four full pairs and four simultaneous excerpts unrated.

Signed difference from a joined take after an 18.75 ms gap, standard → extended. For vowels over 100 ms with excess in both 10–25 and 25–50 ms, attenuate by up to 2.4 dB. Reduce the adjustment or revert if any measured window worsens. Resume with both 90 ms onsets and the original vowel duration. Extended in 19 of 54 probes, 35 identical PCM. Mean absolute 10–25 ms difference 0.396 → 0.108 dB. Four full pairs and four excerpts unrated.

Signed lower-stem difference from a joined take, before → after. prepare writes a new comparison score extending the preceding note and final vowel across a gap under 30 ms. Render both files with the same engine. Pass their exact files and trusted receipts to apply. The example uses the pre-rendered test pair. For unbent IPA vowels in one phrase, target 95% of the 10–25 ms energy difference, capped at ±0.6 dB. In 36 isolated probes mean absolute difference fell from 0.589 to 0.301 dB, maximum residual 1.608 dB. Four full pairs and four excerpts unrated.

Mean absolute level difference from connected vowels after a 6.25 ms rest, off → on. On a descending whole tone between distinct IPA vowels a e i o u ɯ, ease the swell within 10–98 ms below MIDI 69. Across four lower stems the correlation-based pitch estimate changed by at most 0.12 cents. At 10–25 ms, 25 of 26 isolated probes moved closer. Compact-unrounded /e/ → /a/ worsened from 0.040 to 0.338 dB. Ten controls retained identical PCM. Rebuild nasal-core/7 checkpoints. Eight full pairs and eight excerpts unrated.

Mean absolute level difference between connected and restarted /i/, off → on. Lower voice with a 6.25 ms rest at 120 and 160 BPM, isolated probes at 144 BPM. A whole-tone rise preserves 10 ms and skips attenuation when 10–25 ms is at least 1.5 dB below 50–90 ms. Otherwise cut up to 1.85 dB, releasing by 98 ms. Rebuild nasal-core/6 checkpoints. Before host dynamics. Eight full pairs and eight 600 ms excerpts are unrated.

Difference from connected /i/ before host attenuation, excluding 10 ms at both ends, off → on. For same-phrase gaps below 30 ms and rises over three semitones, use 10–45 ms of the first vowel to adjust by up to ±1.25 dB. Skip unsettled bends and targets with curves. Rebuild nasal-core/5 checkpoints. At 5 ms, 10 of 12 interval probes moved closer, two unchanged. Eight unrated pairs include host attenuation.

Host example for soft notes. Rows show preceding rest duration and measured vowel levels before → after. Use matching standard dry receipts. For a single IPA vowel starting at the gate and lasting ≥30 ms, taper both ends over 10 ms. Local policy only: velocities 1–95 give (v−96)/8 dB. Missing or ≥96 stays dry. Reject velocityDeviation, mismatches and unsupported soft targets. Outputs are stem WAVs, mix.wav and an audit. 16 unrated pairs.

The table shows level loss from /ɯ/ (60–20 ms before the boundary) to /i/ (15–75 ms after), off → on. On a connected rise, lift losses beyond 2.5 dB by up to 3.5 dB for /i/ longer than 90 and shorter than 260 ms. Rebuild nasal-core/3 checkpoints as /4 to store the previous level. Lower voice and duet comparisons are unrated.

On short /n/ drops over two octaves, blend up to 10% of the estimated fundamental with a quarter-cycle lead. The table averages absolute deviations over eight launch phases, off → on. φ uses phase resampling and ms denotes centered time windows. Deviation decreased in 51 of 80 time-window comparisons. Level also changes. 32 unrated pairs and six focused excerpts.

The plot shows the change in mean absolute deviation with --wide-nasal-period. Negative teal values indicate a reduction, positive orange an increase. Rows add a fraction of a cycle at the preceding /i/ onset. Columns vary the window width. Matching the window centers on a half-sample grid changes the previous 4 ms method. Nine shared lag peaks per cell, eight with *. Run wide-period first and pass that same directory. The internal phase probes never export modified host checkpoints.

On short /n/ drops over an octave, blend up to two cycles either side. Mean absolute deviations use 4 ms windows. H1 + H2 gives the range for exact glides at four starting phases and second harmonic ratios 0, 0.4 and 1. Singer columns show the added option off → on, including increases. No bias subtraction. 40 unrated pairs and six 0.6 s lower-voice excerpts from that set.

Blend adjacent oscillator cycles within short descending /n/, retaining one cycle at both ends. The plot shows local deviation and correlation r after resampling along the nominal glide, only where complete windows fit. The table separately reports mean absolute deviation from 4 ms windows of original PCM, off → on. Both estimates search near the intended period. Neither measures perceived pitch. 24 unrated pairs.

The last table compares /i/ RMS 50–30 ms before its end with the last 10 ms, extra option off → on. If H3 is within 155 Hz of F2 and the loss exceeds 4.5 dB before anticipated /n/, add up to 3 dB. Skip curved /i/. Reuse the existing nasal gain byte. 16 unrated pairs.

The last table compares the first 10 ms of /i/ in /ni no/ (H1, Hann window, extra option off → on). The next /n/ leads its note by 30 ms. Fade in the correction over vowel lengths of 30–45 ms. Target an 11.1 ms low-resonance attack before pitch adjustment and retain faster attacks. 24 unrated pairs.

The last table shows the nominal fundamental over the first 10 ms of /i/ in /ni/ (off → on, Hann window). JSON arrays hold RMS then H1–H6. Sustain uses 50–60 ms. Advance low resonance at 600–920 Hz when the nearest harmonic is over 70 Hz from F2. Skip pitch curves. Incompatible with `--upper-i`. 24 unrated pairs.

The last table compares nasal RMS at 0–6 and 12–18 ms, off → on. Negative means rising. For linked nasals longer than 20 ms with a drop over 1 dB, add up to 3 dB within 4–30 ms, capped at 4 dB including the link. Following /i/ unchanged. Unrated.

The table above shows the /a/ body-to-tail drop with nasal link alone and with upper support. The extra effect ramps in from MIDI 70 to 76 and fades out across rises of four semitones. Reach up to 4 dB up to 9 ms earlier before anticipated /m/ or /n/. Same checkpoint layout, distinct engine ID. 24 unrated pairs.

The table compares /a/ at 60–30 ms before its end with the last 12 ms, off → on. On descents over seven semitones into anticipated /m/, support fades deeper than 2.25 dB by up to 4 dB over the last 20 ms and first 16 ms of /m/. Add 44 ms lookahead. State suffix `+nasal-link/1` adds one byte (0–255 for 0–4 dB) before the slide offset. Do not reuse older checkpoints. Sixteen unrated pairs.

Absolute lower /a/ level differences in dB for a 40→41 tick /s/ edit, off → on. For low bent entries, use 25–45 ms to shape the first 24 ms. Add 45 ms of lookahead, with a 65 ms total minimum. Differences grew slightly at MIDI 55 over 10 ms and 54 over 15 ms. Lead, consonant and audio from 24 ms matched. Twenty unrated pairs.

Ramp the entry controls for curved /a/ over 10–14 ms of preceding /s/. Across the 12 ms threshold (38 to 39 ticks), the lower voice’s first 10 ms level difference fell from 3.68 to 0.66 dB. The /h/ and /z/ controls were unchanged. Fixed-phase tests are separate. Pass trusted `continuous.py` from 123f1dcf6 after the output directory for eight revision pairs. Intelligibility unrated.

A peak moving into the lift could cancel the entire onset adjustment. Version 2 limits gain locally. Long bends rise or fall for 60 ms, hold for 40 ms and return over 60 ms. Frequencies use integer-lag correlation on the hold. The default 14 pairs compare off/on. Pass trusted `continuous.py` from d6c8e55ff after the output directory for six additional v1/v2 pairs. Unrated.

On lower MIDI 55, /a/ returns to zero cents over 15 ms. Accumulate oscillator phase to locate two periods and compare mean power over unequal lengths. Only the first 6 ms can change. The initial 3 ms level difference between absent and flat curves fell from 1.359 to 0.013 dB. Later waveforms can differ. Split and partial renders checked at ±300 cents. Ten unrated pairs.

For /a/ without a pitch curve and a nominal period between 3 and 7 ms, compare two period-length windows and adjust only the first 6 ms. The table compares the prior envelope with both options enabled. Lag is estimated from the waveform at 30–70 ms. Peaks at MIDI 53 and 54 rose by less than 1 dB within the untreated peak. Eight synthetic starting phases per pitch were tested separately. Ten ordinary render pairs await listening.

After /s/ longer than 6 ms and shorter than 16 ms, adjust only the first 6 ms of IPA /a/ if both following 3 ms blocks exceed the initial 3 ms by more than 12 dB. Only changed stems appear. Switching the lower voice to extended at 200 BPM preserved timing. Strict mode blocked compact before output for missing /ɯ/. Twelve pairs await listening.

`--brief-s-join` ramps release support over 6–9 ms of /s/ instead of 9–12 ms for a steeply fading IPA /i/ longer than 50 ms. The first 16 ticks use 200 BPM. Rounding absolute endpoints separately can give the two voices different frame counts for 32 ticks. Hiss PCM stays intact. Retiming rebuilds that voice, then a pitch edit resumes it. Ten pairs await listening.

The table compares 3 ms RMS on either side of /s/ in the lower voice. Alongside short vowels, enabling both options ramps support for IPA /i/ from 50 to 75 ms and retains it above that duration. Only the final 6 ms of a steep fade qualify, capped at 5 dB. Lead at 120 ms: 2.237 → 0.121 dB. The 180 ms lower voice and both nasal controls stayed identical. Ten unrated pairs.

Scale the lift in over /i/ durations of 70–110 ms. Use a 20 ms reference ending 85 ms after onset or 20 ms before release, whichever comes first. The last 15 ms and subsequent /k/ onward matched in the lower stem and mix across eight durations, including one tick on either side of 100 ms. Split renders matched at 80 and 100 ms. Eight pairs are unrated.

Japanese ぬ rises into Spanish y. For this 150 ms /i/ with an early deficit above 0.75 dB, lift only the first 90 ms by up to 3.5 dB. Off → on. Equal pitches, a one-tick gap and /a/ retained identical PCM and states. MIDI 72 also matched on resume at the vowel boundary. Eight lower and duet pairs are unrated.

Japanese ぬ to Spanish tu. Keep gain compensation local to the 80 ms vowel and return to the original gain envelope over its last 28 ms. Resonance tracking stays on in both versions. With and without compensation, checkpoints matched and lower and mixed PCM were identical after the vowel. Resumed slices matched at zero and one tick gaps. Eight lower and duet pairs are unrated.

Transpose /mi nɯ/. Compare resonance tracking alone → tracking with gain compensation. dB changes are relative to tracking off. A phase-referenced 16 ms Hann window compares summed H2–H6 power to H1. Crest errors compare 9 ms PCM estimates with glottal phase. MIDI 60 shows a small increase at the crest. All three PCM versions match at 68. Eight lower and duet pairs remain unrated, with lyric intelligibility untested.

Vary the ascent from −65 cents on the lower /ɯ/. When F0 exceeds F1, extend the resonance rise by up to 3 ms. Lift is bounded at 42 Hz. Return within 110 ms, by the next pitch target and at least 12 ms before vowel end. No lift with 8 ms or less available. The first table gives absolute differences for a 16.85 ms ascent. The second gives signed deviations at the crest and 151 frames later. Values are 9 ms pitch estimates minus phase pitch in cents. The same-phase sine is a separate control. PCM matched at +25. Six depth and eight timing pairs are unrated.

Sum rational time from the score origin and round once per endpoint. Rounding each half of the slowing nasal separately adds one frame to each voice. The table shows PCM pitch minus glottal phase pitch at the slowdown. Weak windows have no estimate. The check also covers pitch interpolation on the accelerating vowel. Two level-matched pairs compare nasal correction off and on for the same score, lead and duet, still unrated.

Tempo doubles during both consonants. Raise the lead bend by 50 cents before the change and bend the lower voice from −65 to +25 cents over the first 7.5 ms of the vowel. Simultaneous edits and both edit orders matched a fresh mix. Four unrated pairs compare each solo edit, both together and the added lower edit after the lead. They compare phrasing choices, not engines. Explicit trial names now survive lower-stem export.

Only pitch curves change. When H2 falls through 1740 Hz, departure weighting reaches full strength at 110 Hz above resonance instead of 300 Hz. The table compares seven raw PCM estimates against glottal phase, off → on. Both non-crossing lead stems were byte-identical across settings. The 81.5 → 76 incremental mix matched a fresh render. Four pairs in nasal-interval/compare.html remain unrated.

Short descents, off → on. Raw counts detections on unmodified audio. Aligned reports the maximum residual after resampling 12 ms windows along the score glide, checked against a sine sweep. It cannot independently verify pitch. Resuming within the 35 ms nasal matched full PCM. Six lead and duet pairs in short-slide/compare.html remain unrated.

For /n/ longer than 90 ms, retain correction during the first 90 ms of descent. Fade in the effect over durations of 25–40 ms. The table compares off to on for absolute PCM versus phase pitch differences in 18 windows. The new engine ID excludes older states. A one-tick extension renders the full lead and reuses the low stem. Four pairs in nasal-rate/compare.html await listening.

Shorten the decay as the falling second harmonic crosses the second nasal formant before /ɯ/. At 37.5 ms into /n/, compare the PCM estimate with pitch from glottal phase. The control follows the same glide with a fixed harmonic ratio. Weak periodicity yields no estimate. Lead and duet pairs in back-crossing/compare.html await listening.

Support the fundamental when H2 approaches F2 in /nɯ/. Compare descent (base to revised) and ascent (rise). Estimate period from lead PCM in 12 ms windows every 5 ms without a pitch target, then compare with glottal phase. Separate quiet, weak and near-octave disagreements before summarizing absolute differences. H2/F0 is the median phase-based ratio in four windows centered within 7.5 ms of vowel onset. Median absolute difference on 46 shared descending windows was 2.65 to 2.71 cents. Four pairs in back-join/compare.html await listening.

Only the pitch curves change between mi and nu. Solid lines show pitch from glottal phase. Dashes continue the outgoing linear note curve during /n/ from 0 to 60 ms. For a step exactly at 0 ms the reference engine starts from the preceding pitch. This interpolation is example behavior. Four descending pairs in bend-n/compare.html await listening.

On a wide descent from high mi into nu, move the low /n/ resonance toward the fundamental during the preceding vowel blend and nasal. Compare the first 10 ms of /n/ and the largest step between adjacent 10 ms windows from −20 to +40 ms. The lower voice and rising control stay identical. Splits at onset, 10 ms later and at the next vowel match the full render. Four pairs in wide-n/compare.html await listening.

For /n/ opening steeply into /u/ or /ɯ/ on the same note, use the same level measure as for /m/. The rise from MIDI 60 to 64 stays identical. On the descent, splitting 20 ms before vowel onset matches the full render. Four pairs in nu-release/compare.html await listening.

Ease steep rises in /m/ just before /u/ or /ɯ/. The table shows the largest adjacent 10 ms RMS step from 50 ms before to 10 ms after vowel onset and the total nasal level change. The tested rise (MIDI 60 to 64) and lead are unchanged. Editing the preceding low note reuses the lead and the partial low stem matches fresh synthesis. Four pairs in mu-release/compare.html await listening.

Support weak resonance near 1040 Hz during /m/ before /u/ or /ɯ/ on the same note. The table gives the lower voice fundamental, fourth harmonic and band energy ratios at 10–30 ms, plus the level change over the full nasal. The lead, last 24 ms of /m/ and vowel stay unchanged. Four lower voice and duet pairs in mu-pole/compare.html await listening.

Changing the nasal affects audio about 24 ms before its onset. The table bounds the first and last differing samples. Edits and undo match fresh renders. For each of four pairs enter only the final syllable as nu or mu and save responses separately. Counts distinguish correct, confused, other and blank. Naturalness is rated independently from 1 to 5. No listener responses yet.

Bring in the fundamental earlier for high /u/ following /n/ on the same note. Native /ɯ/ stays unchanged. Compare the largest adjacent RMS step across four 10 ms windows starting 10 ms before the vowel. MIDI 64 stays identical. The new checkpoint distinguishes the preceding nasal. Do not reuse older states. Four pairs in nu-entry/compare.html await listening.

The Japanese and Spanish duet includes ぬ. Compact lacks /ɯ/ and strict mode produces no audio. The example map.json approximates it with /u/ only for Japanese on that engine. Switching to a supporting singer restores /ɯ/ without editing the score. Six unrated pairs in switch-ja/compare.html cover lead and duet. In key.json, mapping compares approximation with native pronunciation. The other trials compare the release setting.

Retain resonance in high ni and nu before silence. Compare the drop across the last two 10 ms windows and the final 10 ms level of the air residual (subtract the noise-disabled render) relative to total output. MIDI 64 stays identical. Incremental synthesis after editing ni to nu matches a fresh render. Eight level-matched pairs in `close-rest/compare.html` await listening.

Ease the periodic source earlier and retain air inside vowels over 160 ms before a rest. At 700 ms and above the existing envelope remains unchanged. Compare the last two 10 ms windows. Δ air measures the change in final 10 ms RMS of the residual obtained by disabling only release noise. The rest stays silent. Shortening the vowel by 45 ms triggers full lead synthesis and lower stem reuse. Four pairs in `medium-tail/compare.html` await listening.

Combine the existing `--no-arrival` with long nasal smoothing for prominent /o/ onsets. The table compares the opening of /o/ with its level 60 ms later in /i n o/. Across both voices and profiles, the difference decreased in 11 of 20 cases. The opening H2/H1 ratio changed by less than 0.001 dB. Regenerate checkpoints after switching. Four pairs in `settle-no/compare.html` await listening.

On a descent into /no/, smooth a steep rise before the vowel for /n/ longer than 48 and shorter than 90 ms. Preserve the first 40% and last 2 ms. Each column shows the maximum absolute RMS level difference between adjacent windows stepped by 0.5 ms. Apply only if all three maxima decrease without raising peak amplitude. Four lead and duet pairs in `long-no/compare.html` await listening.

Audition an unchanged saved stem. Supply the host output folder, zero-based stem index and same trusted engine command. Absolute frames exclude STOP and the tail. Resume at the last checkpoint at or before START. In these runs, include 30,480 lookahead frames past STOP and finish the crossing phone. A new directory receives `excerpt.wav` and its placement and render context in `excerpt.json`. Reject invalid bounds, missing state, changed capabilities or PCM differing from the saved stem. The table covers eight stems. Omitting /o/ and later phones after /n/ changed the last ~30 ms.

For upper mi, vary /m/ attenuation using the midpoint of the pitch glide. The table compares the middle thirds. Tempo changes inside both consonants while the lower voice moves in contrary motion. Delaying the first change by 24 ticks adds 360 frames to each part. The host renders in full. A separate engine check resumes at frame 115200 and matches. Eight pairs in `slide-mi-down/compare.html` and `slide-mi-up/compare.html` await listening.

For slower repeats in the upper register, try up to 1.65 dB of attenuation when /m/ lasts over 35 and under 90 ms and /i/ lasts under 115 ms. Only the stronger of the two envelopes applies. Compare the middle thirds. The first mi after a 100 ms rest and the lower voice stayed identical. Four pairs in `slow-mi/compare.html` await listening.

To separate short upper syllables, attenuate the center of connected /m/ by up to 3.1 dB above MIDI 64 when /m/ lasts over 12 and under 65 ms and the next /i/ lasts under 90 ms. Keep 2 ms at both ends. The table compares the middle thirds of each phone. Four lead and duet pairs in `repeat-mi/compare.html` await listening.

For a three-point linear pitch reversal spanning /i/, each side must exceed 70 ms. Interpolate the levels 35 ms inside each end and subtract the level at the turn, using 30 ms RMS windows. Positive values indicate a dip. Lift is capped at 0.75 dB. The three repeated 60 ms vowels were unchanged. The four lower-stem and duet pairs in `bent-i/compare.html` are unrated.

As the fundamental approaches the first formant, reduce the low resonance of /i/ and reinforce the upper resonances. The control follows each singer’s formants and sounding pitch in either part. Vowels up to 65 ms and the outer 4 ms are untouched. The sixth lower vowel is shown with whole-vowel RMS and harmonic power relative to F0 over the middle 100 ms. The four unrated pairs in `low-i/compare.html` use the lower stem and standard mix.

Switch one singer at a time in the 24-syllable duet and return to the original pair. All four changes regenerated only the switched part and matched fresh renders. The table shows the sixth syllable. The separate `preview.wav` attenuates the lower voice by up to 3 dB with 24 ms ramps when its matching vowel exceeds the lead by more than 0.75 dB. These are audition settings. Stems and standard `mix.wav` are retained. The four pairs in `swap-balance/compare.html` have no ratings yet.

The same 24-syllable duet compares four existing controls together for gain, descending and rising pitch, and nasal attack across short gaps. The table uses absolute frames and 12 ms peak-frequency windows at the start, middle and end of each nasal. At syllables 9 and 17 the consonant precedes a tempo change at the vowel. For both singers the late lead edit reused the lower part and matched a fresh mix. The four pairs in `crossing/compare.html` have no listener ratings yet.

For a rising /n/ after a brief rest, support the first 8 ms by up to 4 dB if that window is more than 3 dB below the next. The first millisecond is untouched. Δ is the second RMS level minus the first. All 240 silent samples, the vowel, harmony and checkpoints matched. The peak over 16 ms did not increase. The four pairs in `ni-onset/compare.html` are unrated.

In “ni me mira, ni me nota”, /n/ rises from the preceding vowel toward the target. This applies within a phrase for rests under 20 ms and rises greater than two and at most twelve semitones, without authored pitch curves. The table shows absolute RMS differences from connected singing and spectral peaks in three 12 ms windows. All 24 silent samples remain. The four matched pairs in `ni-rise/compare.html` have no ratings yet.

The lead descends within /m/ after one silent tick. Within a phrase this extends the existing vowel-to-/m/ or /n/ glide for rests under 20 ms and descents greater than four and at most twelve semitones. Authored pitch curves are excluded. The table shows absolute RMS differences from connected singing and spectral peaks in three 12 ms windows. The four matched pairs in `mi-glide/compare.html` have no ratings yet.

A one-tick gap separates Japanese /e/ and Spanish /mi/ in the lead. The table gives absolute RMS differences from connected singing, rounded to two decimals. Within a phrase, rests shorter than 40 ms between a vowel and /m/ or /n/ retain a fading contribution from the previous gain follower. All 24 samples remain silent. The four unrated pairs in `mi-gap/compare.html` use the same gapped score on both sides.

A four-note pattern repeats four times, switching from Japanese to Spanish. The table follows the lead in order and measures the effect of adding the existing `--close-support --short-close-support --front-i` options. A4 after the rest changed less. The lower part was identical. A late pitch edit and singer switch matched fresh renders. The four level-matched pairs in `wind-path/compare.html` have no listener ratings yet.

For the octave rise in “se nota”, a steep drop in /n/ is softened within its last 18 ms. The option targets rises over 100 cents to MIDI 73–81 and nasals longer than 18 but shorter than 60 ms. Compare consecutive 6 ms windows before /o/. Whole-nasal RMS changed by less than 0.001 dB. The vowel and lower part were identical. The four matched blind pairs in `upper-no/compare.html` have no bend or ratings.

In the raised “se nota” lead, a pitch-following resonance supports /o/ between its first two formants for durations over 6 and under 80 ms. Compare against the mean of the surrounding vowel levels in dB. The nasal, following /t/ and lower voice were identical. Open `upper-o/compare.html` for four level-matched lead and duet pairs. No listening ratings yet.

In the lower part of “nota”, changing /o/ duration moves /t/, /a/ and the pitch curve. The host rendered that part in full after retiming and resumed for the subsequent pitch-only edit. All ten cases reused the lead and matched fresh stem and mix WAVs. The table measures level only.

`low-no/compare.html` contains four blinded lower-voice and duet comparisons. On ascending /no/ with a late nasal swell, move some energy earlier while preserving the first and last millisecond. Target MIDI notes 53–64 and nasal durations strictly between 24 and 55 ms are eligible. The table measures the level change within /n/. Whole-nasal RMS changed by less than 0.001 dB. Vowels and the lead were identical. No listening responses collected.

Open `linked-nasal/compare.html` for eight blind, level-matched pairs of solos and duets. Four existing controls carry a fourth through the 1,600 frames of /n/. The table gives relative levels at 5–20 ms into /n/ and 25–50 ms into /o/, plus peaks near the fundamental. In the rising lower voice the relative nasal level fell by about 1.7–1.8 dB. Order is randomized with the revised version first in half the pairs. Save transcriptions and ratings as JSON before reading `key.json`. Listening is pending.

In `linked-s`, each matched mix plays the old take, 0.5 s of silence and the new take. The table subtracts the 3 ms before /s/ from the 3 ms after its onset at 0.067 and 0.852 s per take. Support only the final 6 ms of a steeply fading vowel lasting strictly between 20 and 50 ms when the next syllable's /s/ is louder and exceeds 9 ms. Consonant PCM and timing stay fixed. Lookahead increases by 9 ms with an 18 ms minimum. Partial edits to “su cosa” matched fresh renders. Listening is pending.

In `short-u-balance`, the response ratio of the two resonators at the fundamental adjusts the vowel body after the first 10 ms. Each matched pair plays resonance alone then resonance with balance on the same score. Lead notes differ between singers as shown. The lower table compares whole-vowel RMS with resonance off in isolated engine probes. Of 96 cases, 58 moved closer, 24 were unchanged and 14 moved farther by at most 0.057 dB. All 48 /tuk/ controls retained identical PCM. Listening is pending.

The second comparison, `short-u`, mixes a parallel 260 Hz bandwidth resonance driven by the same glottal pulse when a linearly bent /u/ after /s/ lasts strictly between 20 and 40 ms and the fundamental approaches the first formant. Files such as `compact-lead.wav` play matched before and after takes with 0.5 s silence. Glottal phase increments followed the score. The 15 ms correlation window spans the glide even for a sine with identical phase. PCM estimates do not establish perceived pitch. Extended onset contrast rose by about 0.26 dB. Listening is pending.

In a new directory, `extended-mix.wav` and `compact-mix.wav` play matched old and new takes separated by 0.5 s. For curved vowels after /s/ lasting strictly between 20 and 40 ms, adjust the first 15 ms. The table shows maximum adjacent 5 ms level differences from −5 to +15 ms. Releases and following consonants were identical. Pitch estimates at 14 ms differed from the target by up to 20.2 cents. The short window includes the glide. Intelligibility and naturalness remain unassessed.

## es

Mira usa una vibrante de 70 ticks y una vocal de 96. RMS desde la vocal, sin y con ajuste. Para excluir la caída final se miden 20–30 ms y se vuelve gradualmente a 20–50 ms en vocales de 65–100 ms. El peso aumenta con vibrantes de 28–42 ms. Con vibrante de 52 ms y nueve duraciones vocálicas de 50 a 100 ms, la variación del ataque principal baja de 2,13 a 0,18 dB. Dos pares completos y dos extractos sin evaluar.

Si el inicio de la vocal tras /ɾ/ supera al cuerpo en más de 0,8 dB, se atenúa hasta 2,5 dB entre −9 y +20 ms. RMS desde el inicio vocálico, sin y con ajuste. Dos bytes nuevos guardan la duración de /ɾ/. Regenerar estados anteriores. Cuatro segmentos idénticos en Mira y arena. Voz principal y dúo completos y fragmentos individuales sin evaluar.

Se refuerza hasta 3 dB la /m/ débil de /mi/ aguda tras una pausa. RMS desde el inicio consonántico y diferencia vocal menos nasal, sin y con ajuste. Dos perfiles y once alturas. Ambas voces suben una octava en español. Diferencia en MIDI 77 de 10,60 a 7,62 dB. Voz grave y vocal idénticas. Pares y fragmentos sin evaluar.

El límite de refuerzo de /mi/ aumenta entre 75 y 100 ms de pausa. Pruebas internas sin y con ajuste. Dos perfiles y siete alturas, salto máximo de 4799 a 4800 muestras de 1,8661 a menos de 0,000006 dB. Se alargan /a/ y su nota 213 ticks para dejar 4750 muestras de pausa. Voz y dúo completos y breves sin evaluar.

Al inicio o tras una pausa de al menos 100 ms, se refuerza hasta 2 dB el ataque brusco de /m/ ante /i/ de la misma sílaba. RMS desde el inicio de /m/ y diferencia final menos inicial, sin y con ajuste. Solo cambió la voz principal de Mira entre 3 y 45 ms. Vocal y dos configuraciones graves idénticas. Cuatro segmentos coinciden. Comparaciones niveladas de voz y dúo completas y breves sin evaluar.

Al volver la curva lineal de /i/ a cero cents se recupera el tratamiento de aire entre 60 y 120 ms después. Niveles sin y con ajuste, relativos al inicio de la pausa. withoutAir desactiva el ruido final, airDelta mide la diferencia de PCM con esa síntesis y total es la salida completa. No se mide el flujo respiratorio humano. Misma dinámica y paridad en cuatro segmentos hasta /a/. Cuatro pares y cuatro extractos sin evaluar.

Dúo en japonés y español. La tabla compara con tomas ligadas antes de aplicar velocity. Solo cambia el perfil inferior. --velocity aplica las notas suaves de todas las voces tras el ajuste y registra velocityStems. Se rechazan notas suaves incompatibles y velocityDeviation antes de escribir. Ambas versiones tienen la misma dinámica indicada. Se verificaron diez consonantes y cinco pausas por voz, una curva de 32 cents y la reanudación por vocal. Cuatro pares y cuatro extractos sin evaluación de respiración ni de inteligibilidad.

Diferencia absoluta media respecto a /i/ ligada con cuatro pausas, --contour → --recover. Incluye el ajuste prolongado. En vocales de más de 100 ms con déficit en 10–25 y 25–50 ms, recupera hasta 2,4 dB. El límite es el mayor pico entre la ventana previa y la ligada. Sin margen se conserva la salida previa. Cambiaron 8 de 36 pruebas, 28 con PCM idéntico. La voz principal común pasó de −1,343 a −0,101 dB. Dos pares y dos extractos sin evaluar.

Dos entradas por voz. La tabla indica el inicio en muestras y la diferencia de 10 a 25 ms frente a la toma ligada, antes → después. Solo cambia la voz inferior entre columnas. Repite --target con una copia que cierre solo esa pausa y su síntesis con el mismo motor. El comando abreviado selecciona dos entradas. Se rechazan duplicados y discrepancias antes de escribir. changes en restart.json registra intervalos y referencias. Cuatro pares y cuatro extractos simultáneos sin evaluar.

Diferencia frente a la toma ligada tras 18,75 ms de pausa, normal → extendida. En vocales de más de 100 ms con exceso entre 10–25 y 25–50 ms se atenúan hasta 2,4 dB. Si empeora alguna ventana se reduce o se descarta el ajuste. Para reanudar se usan ambos inicios de 90 ms y la duración original. Se extendieron 19 de 54 pruebas y 35 conservaron el PCM. Diferencia absoluta media de 10–25 ms de 0,396 a 0,108 dB. Cuatro pares y cuatro extractos sin evaluar.

Diferencia de la voz inferior frente a la toma ligada, antes → después. prepare crea una copia que prolonga la nota y vocal anteriores sobre una pausa inferior a 30 ms. Sintetiza ambos archivos con el mismo motor y entrega los archivos exactos y resultados fiables a apply. El ejemplo usa el par de prueba ya sintetizado. Para vocales IPA sin curvas en una frase, se intenta compensar el 95 % de la diferencia de energía entre 10 y 25 ms con límite ±0,6 dB. En 36 pruebas la diferencia absoluta media pasó de 0,589 a 0,301 dB, máximo residual 1,608 dB. Cuatro pares y cuatro extractos sin evaluar.

Diferencia absoluta media respecto al canto ligado tras 6,25 ms de pausa, sin y con ajuste. Al bajar un tono entre vocales IPA distintas a e i o u ɯ se suaviza el aumento entre 10 y 98 ms por debajo de MIDI 69. El tono estimado por correlación cambió como máximo 0,12 cents en cuatro voces inferiores. Entre 10 y 25 ms mejoraron 25 de 26 pruebas aisladas. En compact-unrounded /e/ → /a/ pasó de 0,040 a 0,338 dB. Diez controles sin cambios de PCM. Regenera estados nasal-core/7. Ocho pares completos y ocho extractos sin evaluar.

Diferencia absoluta media de nivel entre /i/ ligada y reanudada, sin y con ajuste. Voz inferior con pausa de 6,25 ms a 120 y 160 BPM, pruebas aisladas a 144 BPM. Al subir un tono se conservan 10 ms. Si 10–25 ms queda al menos 1,5 dB por debajo de 50–90 ms no se atenúa. En los demás casos se reducen hasta 1,85 dB y se recupera el nivel antes de 98 ms. Regenera estados nasal-core/6. Antes de la dinámica del anfitrión. Ocho pares completos y ocho extractos de 600 ms sin evaluar.

Diferencia frente a /i/ ligada antes de atenuar, sin los 10 ms de cada extremo, sin y con ajuste. En la misma frase, pausas menores de 30 ms y ascensos de más de tres semitonos permiten ajustar hasta ±1,25 dB usando los 10–45 ms de la primera vocal. Se excluyen curvas sin resolver o en la nota de destino. Regenera estados nasal-core/5. A 5 ms se redujo la diferencia en 10 de 12 pruebas, dos sin cambios. Ocho pares atenuados sin evaluar.

Ejemplo de notas suaves en el anfitrión. La tabla muestra pausa previa y nivel antes → después. Se requieren resultados originales coincidentes. Una sola vocal IPA de al menos 30 ms desde el inicio de la nota lleva transiciones de 10 ms. Regla local para velocity de 1 a 95, (v−96)/8 dB. Sin valor o desde 96 no cambia. Se rechazan velocityDeviation, discrepancias y destinos suaves incompatibles. Se generan WAV por voz, mix.wav y registro. 16 pares sin evaluar.

La tabla muestra la caída de nivel de /ɯ/ (60–20 ms antes del cambio) a /i/ (15–75 ms después), sin y con ajuste. En ascensos ligados con /i/ de más de 90 y menos de 260 ms se compensan hasta 3,5 dB de la caída que excede 2,5 dB. Regenera los estados nasal-core/3 como /4 para guardar el nivel anterior. Voz inferior y dúo sin evaluar.

En descensos breves de /n/ de más de dos octavas se mezcla hasta un 10 % de la fundamental estimada adelantada un cuarto de ciclo. La tabla promedia desviaciones absolutas en ocho fases iniciales, sin y con ajuste. φ indica remuestreo por fase y ms ventanas centradas. La desviación disminuyó en 51 de 80 comparaciones temporales. El nivel también cambia. 32 pares y seis extractos sin evaluar.

El gráfico muestra el cambio de la desviación absoluta media con --wide-nasal-period. Verde azulado negativo indica reducción y naranja positivo aumento. Las filas añaden una fracción de ciclo al inicio de /i/ y las columnas varían la ventana. Los centros se alinean a media muestra, a diferencia del método anterior de 4 ms. Se comparan nueve puntos comunes u ocho con *. Genere primero wide-period y use el mismo directorio. No se exportan estados alterados al anfitrión.

En descensos breves de /n/ de más de una octava se mezclan hasta dos ciclos por lado. Desviación absoluta media con ventanas de 4 ms. H1 + H2 indica el rango de deslizamientos exactos con cuatro fases iniciales y proporciones del segundo armónico de 0, 0,4 y 1. Las voces muestran el ajuste adicional desactivado → activado, incluidos los aumentos, sin restar el sesgo. 40 pares sin evaluar y seis extractos de 0,6 s de la voz grave.

Se mezclan ciclos adyacentes dentro de /n/ descendente breve y se conserva un ciclo en cada extremo. El gráfico muestra desviación y correlación r tras remuestrear según el descenso previsto, solo con ventanas completas. La tabla usa ventanas de 4 ms del PCM original y muestra la desviación absoluta media sin y con ajuste. Ambas estimaciones buscan cerca del período previsto y no miden la percepción. 24 pares sin evaluar.

La última tabla compara el nivel RMS de /i/ entre 50 y 30 ms antes del final con los últimos 10 ms, sin y con ajuste. Si H3 dista menos de 155 Hz de F2 y se pierden más de 4,5 dB antes de /n/ anticipada, se añaden hasta 3 dB. Se omiten las curvas de tono y se reutiliza el byte de ganancia nasal. 16 pares sin evaluar.

La última tabla compara los primeros 10 ms de /i/ en /ni no/ (H1, ventana Hann, sin y con ajuste adicional). La siguiente /n/ se anticipa 30 ms. El ajuste aumenta entre 30 y 45 ms de duración vocálica. El ataque de la resonancia grave se acerca a 11,1 ms antes del ajuste por altura y se conservan los ataques más rápidos. 24 pares sin evaluar.

La última tabla muestra la fundamental nominal de /i/ en /ni/ durante los primeros 10 ms (sin → con ajuste, ventana Hann). Los datos JSON contienen RMS y H1–H6. Tramo estable de 50 a 60 ms. Se adelanta la resonancia grave entre 600 y 920 Hz si el armónico más próximo dista más de 70 Hz de F2. Se omiten las curvas de tono. Incompatible con `--upper-i`. 24 pares sin evaluar.

La última tabla compara el nivel RMS nasal a 0–6 y 12–18 ms, sin y con ajuste. Un valor negativo indica aumento. Si la nasal enlazada dura más de 20 ms y pierde más de 1 dB, se añaden hasta 3 dB entre 4 y 30 ms, con un máximo total de 4 dB. La /i/ siguiente no cambia. Sin evaluación auditiva.

La tabla anterior muestra la caída al final de /a/ antes y después del refuerzo agudo. Aumenta entre MIDI 70 y 76 y desaparece al subir cuatro semitonos. El refuerzo de hasta 4 dB alcanza su máximo hasta 9 ms antes al enlazar con /m/ o /n/ anticipadas. Mismo formato de estado, otro identificador de motor. 24 pares sin escuchar.

Se compara el nivel de /a/ entre 60 y 30 ms antes del final con los últimos 12 ms, sin y con ajuste. En descensos mayores de siete semitonos hacia /m/ anticipada, si la caída supera 2.25 dB se refuerzan hasta 4 dB los últimos 20 ms y los primeros 16 ms de /m/. Se añaden 44 ms de anticipación. El estado `+nasal-link/1` añade un byte (0–255 para 0–4 dB) antes del desplazamiento tonal. No reutilizar estados anteriores. Dieciséis pares sin evaluar.

Diferencias absolutas en dB de la /a/ grave al alargar /s/ de 40 a 41 ticks, sin y con ajuste. Para graves con curva se usan los 25–45 ms como referencia para los primeros 24 ms. Se añaden 45 ms de anticipación, mínimo total 65 ms. La diferencia creció en MIDI 55 a 10 ms y 54 a 15 ms. Voz principal, consonante y audio desde 24 ms idénticos. Veinte pares sin evaluar.

El ajuste del inicio de /a/ con curva crece al durar la /s/ anterior de 10 a 14 ms. Al pasar de 38 a 39 ticks, la diferencia de nivel en los primeros 10 ms de la voz grave bajó de 3.68 a 0.66 dB. Los controles /h/ y /z/ no cambiaron. La fase fija se probó aparte. Añada la ruta de confianza a `continuous.py` de 123f1dcf6 tras el directorio de salida para ocho pares. Sin evaluación auditiva.

Un pico al entrar en la ventana podía anular todo el ajuste. La versión 2 limita la ganancia localmente. Los deslizamientos duran 60 ms, mantienen la nota 40 ms y vuelven en 60 ms. Se estima la frecuencia por correlación con retardo entero durante la parte estable. Hay 14 pares sin y con ajuste. Añada el archivo de confianza `continuous.py` de d6c8e55ff tras el directorio de salida para seis pares entre versiones. Sin evaluar.

En la voz grave MIDI 55, /a/ vuelve a cero cents en 15 ms. Se acumula la fase del oscilador y se compara la potencia media de dos periodos de distinta duración. Solo se ajustan los primeros 6 ms. La diferencia en los primeros 3 ms entre curva ausente y plana bajó de 1.359 a 0.013 dB. Las ondas posteriores pueden diferir. Se verificó la reanudación y el cálculo parcial a ±300 cents. Diez pares sin evaluar.

Para /a/ sin curva de altura y con periodo nominal entre 3 y 7 ms, se comparan dos ventanas de un periodo y se ajustan solo los primeros 6 ms. La tabla compara el ajuste anterior con ambos activados. El retardo se estima entre 30 y 70 ms. En MIDI 53 y 54 el pico subió menos de 1 dB sin superar el original. Se probaron aparte ocho fases por altura. Diez pares normales sin evaluar.

Tras /s/ de más de 6 y menos de 16 ms, solo se ajustan los primeros 6 ms de /a/ en IPA si los dos bloques de 3 ms siguientes superan al primero en más de 12 dB. Solo se muestran voces modificadas. A 200 BPM, extended conservó los tiempos de la voz grave. El modo estricto bloqueó compact por falta de /ɯ/. Doce pares sin evaluar.

Con `--brief-s-join`, si /i/ en IPA supera 50 ms y cae bruscamente, el refuerzo crece entre 6 y 9 ms de /s/ en vez de 9 a 12 ms. Los primeros 16 ticks usan 200 BPM. Al redondear los extremos por separado, 32 ticks pueden diferir en una muestra entre voces. El PCM de /s/ se conserva. El cambio de tiempo regenera esa voz y el de altura permite reanudarla. Diez pares sin evaluar.

La tabla compara los 3 ms antes y después de /s/ en la voz grave. Con ambas opciones, además de las vocales breves, el refuerzo de /i/ en IPA aumenta de 50 a 75 ms y se mantiene después. Solo afecta a los últimos 6 ms de caídas bruscas, hasta 5 dB. Voz principal a 120 ms, 2.237 → 0.121 dB. Sin cambios a 180 ms en la voz grave ni en los controles nasales. Diez pares sin evaluar.

La compensación aumenta gradualmente entre 70 y 110 ms de duración. La referencia de 20 ms termina a los 85 ms o 20 ms antes del final, lo que ocurra primero. En ocho duraciones coinciden los últimos 15 ms y el audio desde /k/ en la voz grave y la mezcla. Reanudación verificada a 80 y 100 ms. Ocho pares sin evaluar.

De ぬ en japonés a la conjunción española y en ascenso. En esta /i/ de 150 ms, si el comienzo queda más de 0,75 dB por debajo del cuerpo se elevan hasta 3,5 dB los primeros 90 ms. Sin → con ajuste. PCM y estados idénticos al mantener la nota, dejar un tick o pasar a /a/. La reanudación en MIDI 72 coincidió. Ocho pares sin evaluar.

De ぬ en japonés a tu en español. Se compensa la ganancia solo en la vocal de 80 ms y se recupera la envolvente original durante los últimos 28 ms. El seguimiento de resonancia sigue activo. Con y sin compensación coinciden los estados y el PCM de la voz grave y la mezcla tras la vocal. Reanudación verificada con pausas de cero y un tick. Ocho pares sin evaluar.

Se transpone /mi nɯ/. Seguimiento de resonancia → seguimiento con compensación de ganancia. Cambios en dB respecto a la señal sin seguimiento. Se compara la potencia de H2–H6 con H1 usando la fase y una ventana Hann de 16 ms. En el giro se compara el PCM de 9 ms con la fase glótica. La diferencia aumenta un poco en MIDI 60. PCM idéntico en 68. Ocho pares sin evaluar. No se ha comprobado la inteligibilidad.

La /ɯ/ grave sube desde −65 cents. Si F0 supera F1, la resonancia sigue subiendo hasta 3 ms más. Ajuste máximo de 42 Hz, retorno en 110 ms como máximo, antes del siguiente objetivo y al menos 12 ms antes del final. No se aplica con 8 ms o menos. La primera tabla indica diferencias absolutas para 16,85 ms. La segunda muestra diferencias con signo en el giro y 151 muestras después. Se resta la altura de fase a la estimación de 9 ms en cents. La sinusoide de igual fase sirve de control. PCM idéntico a +25. Seis pares de amplitud y ocho de tiempo sin evaluar.

Se suma el tiempo en fracciones desde el inicio y se redondea una vez por posición. Redondear por separado los tramos de la nasal añade una muestra en cada voz. La tabla muestra la diferencia entre la altura del PCM y la fase glótica al bajar el tempo. Weak indica una ventana sin estimación. Se comprobó la interpolación al acelerar en la vocal. Dos pares de la misma canción, voz principal y dúo, con y sin ajuste nasal, aún sin evaluar.

El tempo se duplica durante ambas consonantes. Se sube 50 cents la curva principal antes del cambio. La voz grave pasa de −65 a +25 cents en los primeros 7,5 ms de la vocal. La edición simultánea y ambos órdenes de edición dieron la misma mezcla que la síntesis completa. Cuatro pares sin evaluar comparan cada voz, ambas y el cambio grave tras editar la principal. Se compara el fraseo. La voz grave conserva el nombre de prueba explícito.

Solo cambian las curvas de altura. Si H2 cruza 1740 Hz al bajar, el ajuste inicial alcanza el máximo a 110 Hz sobre la resonancia, antes a 300 Hz. Se comparan siete estimaciones del PCM con la fase glótica, sin y con ajuste. Sin cruce, el PCM de la voz principal fue idéntico. La mezcla incremental de 81.5 → 76 coincidió con la completa. Cuatro pares en nasal-interval/compare.html sin evaluar.

Descensos breves sin y con ajuste. Raw cuenta detecciones en la señal original. Aligned mide el residuo máximo en ventanas de 12 ms remuestreadas según el descenso escrito, con control sinusoidal. No verifica la afinación de forma independiente. El PCM coincidió al reanudar dentro de la nasal de 35 ms. Seis pares de voz y dúo en short-slide/compare.html sin evaluar.

Si /n/ supera 90 ms, se corrigen los primeros 90 ms de descenso. El efecto entra gradualmente entre 25 y 40 ms de duración. La tabla compara la diferencia absoluta entre altura del PCM y fase en 18 ventanas sin y con ajuste. El nuevo ID excluye estados anteriores. Al añadir un tick se sintetiza toda la voz principal y se reutiliza la grave. Quedan cuatro pares por escuchar en nasal-rate/compare.html.

Se acorta la resonancia cuando el segundo armónico desciende y cruza el segundo formante nasal antes de /ɯ/. A los 37,5 ms de /n/ se compara la altura del PCM con la de la fase glótica. El control mantiene fija la relación entre los dos armónicos. Si la periodicidad es débil (weak), no se estima la altura. Faltan por escuchar la voz principal y el dúo en back-crossing/compare.html.

Se refuerza la fundamental al acercarse H2 a F2 en /nɯ/. Se comparan descenso (base a revised) y ascenso (rise). Se estima el período de la voz principal sin altura objetivo en ventanas de 12 ms cada 5 ms y se compara con la fase glótica. Se separan silencio, periodicidad débil y discrepancias de una octava. H2/F0 es la mediana de cuatro ventanas centradas a ±7,5 ms del inicio vocálico, usando la fase. En las 46 ventanas comunes del descenso la mediana absoluta pasó de 2,65 a 2,71 cents. Cuatro pares sin evaluar en back-join/compare.html.

Solo cambian las curvas de altura entre mi y nu. Las líneas continuas muestran la altura medida a partir de la fase glótica. Las discontinuas prolongan la curva lineal de la nota anterior durante /n/, de 0 a 60 ms. Si hay un salto justo en 0 ms, el motor de ejemplo parte de la altura previa. Quedan cuatro pares descendentes por escuchar en bend-n/compare.html.

Al bajar de mi agudo a nu se acerca la resonancia grave de /n/ a la fundamental desde la transición de la vocal anterior. Se comparan los primeros 10 ms de /n/ y el salto máximo entre ventanas consecutivas de 10 ms de −20 a +40 ms. La voz grave y el ascenso no cambian. Los cortes al inicio de /n/, 10 ms después y al comenzar la vocal coinciden con la síntesis completa. Quedan cuatro pares por escuchar en wide-n/compare.html.

Se suaviza la apertura brusca de /n/ hacia /u/ o /ɯ/ en la misma nota con la misma medida que para /m/. El ascenso de MIDI 60 a 64 no cambia. En el descenso, dividir 20 ms antes de la vocal coincide con la síntesis completa. Quedan cuatro pares por escuchar en nu-release/compare.html.

Se suavizan subidas bruscas de nivel en /m/ antes de /u/ o /ɯ/. La tabla muestra el salto máximo entre ventanas contiguas de 10 ms desde 50 ms antes hasta 10 ms después del inicio de la vocal y el cambio de nivel total de la nasal. No cambian el ascenso probado (MIDI 60 a 64) ni la voz principal. Al editar la nota grave anterior se reutiliza la voz principal y la síntesis parcial coincide con la completa. Quedan cuatro pares por escuchar en mu-release/compare.html.

Se refuerza la resonancia débil cerca de 1040 Hz en /m/ antes de /u/ o /ɯ/ en la misma nota. La tabla muestra la fundamental de la voz grave, el cuarto armónico y la energía relativa por bandas entre 10 y 30 ms, y el cambio de nivel de toda la nasal. No cambian la voz principal, los últimos 24 ms de /m/ ni la vocal. Quedan cuatro pares por escuchar en mu-pole/compare.html.

Cambiar la nasal afecta al audio unos 24 ms antes de su inicio. La tabla delimita las diferencias. La edición y su reversión coinciden con síntesis completas. En cada uno de los cuatro pares escribe solo la última sílaba, nu o mu, y guarda las respuestas por separado. Se distinguen aciertos, confusiones, otras respuestas y blancos. La naturalidad se puntúa aparte de 1 a 5. Sin respuestas reales.

Se adelanta la fundamental de /u/ aguda tras /n/ en la misma nota. No se modifica /ɯ/. Se compara el mayor salto de nivel RMS entre cuatro ventanas consecutivas de 10 ms desde 10 ms antes de la vocal. MIDI 64 no cambia. El nuevo estado distingue la nasal anterior y no admite estados antiguos. Quedan cuatro pares por escuchar en nu-entry/compare.html.

El dúo en japonés y español incluye ぬ. Compact no admite /ɯ/ y el modo estricto no produce audio. El ejemplo map.json aproxima /ɯ/ con /u/ solo en japonés para ese motor. Una voz compatible recupera /ɯ/ sin editar la partitura. En switch-ja/compare.html quedan seis pares de voz principal y dúo por escuchar. En key.json, mapping compara la aproximación con la pronunciación original. Los demás comparan el ajuste del final.

Se conserva la resonancia de ni y nu agudos antes de la pausa. Se mide la caída entre las dos últimas ventanas de 10 ms y el nivel relativo del aire en la última, restando la señal sin ruido. MIDI 64 no cambia. Tras cambiar ni por nu, la síntesis parcial coincide con la completa. Quedan ocho pares con nivel igualado por escuchar en `close-rest/compare.html`.

En vocales de más de 160 ms antes de una pausa, se reduce antes la parte periódica y se conserva el aire dentro de la vocal. Desde 700 ms se mantiene la envolvente anterior. Se comparan los dos últimos intervalos de 10 ms. Δ air indica el cambio de nivel RMS en los últimos 10 ms de la diferencia al desactivar solo el ruido final. La pausa sigue en silencio. Al acortar la vocal 45 ms se sintetiza toda la voz principal y se reutiliza la grave. Quedan cuatro pares por escuchar en `medium-tail/compare.html`.

Combine `--no-arrival` con el ajuste de nasales largas si destaca el inicio de /o/. La tabla compara el inicio con el nivel 60 ms después en /i n o/. La diferencia disminuyó en 11 de 20 casos entre ambas voces y perfiles. La relación H2/H1 inicial varió menos de 0,001 dB. Regenere los estados al cambiar de configuración. Quedan cuatro pares por escuchar en `settle-no/compare.html`.

Al bajar hacia /no/, se suaviza el aumento brusco antes de la vocal si /n/ dura más de 48 y menos de 90 ms. Se conservan el 40 % inicial y los últimos 2 ms. Se mide la máxima diferencia absoluta de nivel RMS entre ventanas adyacentes cada 0,5 ms. Solo se aplica si bajan los tres máximos sin aumentar el pico. Faltan por escuchar cuatro pares de voz principal y dúo en `long-no/compare.html`.

Para escuchar una pista guardada sin cambios, indique la carpeta del anfitrión, el índice desde cero y el mismo comando de motor de confianza. Los fotogramas absolutos excluyen STOP y la cola. Se retoma el último estado hasta START inclusive. Aquí se anticipan 30 480 fotogramas tras STOP y se completa el fonema en curso. Se guardan `excerpt.wav` y la posición y el contexto en `excerpt.json` en una carpeta nueva. Se rechazan límites incorrectos, estado ausente o diferencias de capacidades o PCM. La tabla cubre ocho pistas. Al omitir /o/ y lo que sigue tras /n/ cambiaron los últimos 30 ms aproximadamente.

La atenuación de /m/ en el registro agudo depende del punto medio del cambio de altura. La tabla compara los tercios centrales. El tempo cambia dentro de ambas consonantes y la voz grave se mueve en sentido contrario. Retrasar el primer cambio 24 ticks añade 360 fotogramas de audio a cada voz. El anfitrión sintetiza todo. La prueba independiente desde el fotograma 115200 coincide. Faltan por escuchar ocho pares en `slide-mi-down/compare.html` y `slide-mi-up/compare.html`.

En repeticiones agudas más lentas, se atenúa hasta 1,65 dB si /m/ dura más de 35 y menos de 90 ms e /i/ dura menos de 115 ms. Solo se aplica la envolvente más intensa. La tabla compara los tercios centrales. La primera sílaba tras 100 ms de silencio y la voz grave no cambiaron. Quedan cuatro pares por escuchar en `slow-mi/compare.html`.

Para distinguir sílabas agudas breves, se atenúa hasta 3,1 dB el centro de /m/ enlazada por encima de MIDI 64 si dura más de 12 y menos de 65 ms y la /i/ siguiente dura menos de 90 ms. Se conservan 2 ms por extremo. La tabla compara los tercios centrales. Quedan por escuchar cuatro pares de voz principal y dúo en `repeat-mi/compare.html`.

Para una curva lineal de tres puntos que invierte la dirección durante /i/, cada tramo debe superar 70 ms. Se interpolan los niveles a 35 ms de cada extremo y se resta el nivel del giro, con ventanas RMS de 30 ms. Un valor positivo indica una caída. El realce se limita a 0,75 dB. Las tres vocales de 60 ms quedaron idénticas. Los cuatro pares de voz grave y dúo en `bent-i/compare.html` siguen sin valoraciones.

Cuando la fundamental se acerca al primer formante de /i/, se atenúa la resonancia baja y se refuerzan las superiores según los formantes y la altura de cada voz. Se conservan las vocales de hasta 65 ms y los 4 ms de cada extremo. La tabla muestra el RMS de la sexta vocal grave y la potencia de los armónicos respecto a la fundamental en los 100 ms centrales. Los cuatro pares de `low-i/compare.html` usan la voz grave y la mezcla estándar, aún sin valoraciones.

En el dúo de 24 sílabas se cambia una voz por vez hasta recuperar la pareja inicial. En los cuatro cambios solo se regeneró la parte modificada y el resultado coincidió con la síntesis nueva. La tabla muestra la sexta sílaba. En `preview.wav` se atenúa la voz grave hasta 3 dB con transiciones de 24 ms si su vocal supera a la principal en más de 0,75 dB. Son ajustes de escucha. Se conservan ambas pistas y la mezcla estándar `mix.wav`. Los cuatro pares de `swap-balance/compare.html` siguen sin valoraciones.

El mismo dúo de 24 sílabas combina cuatro ajustes de nivel, descenso, ascenso y ataque nasal tras pausas breves. La tabla muestra posiciones absolutas y picos de frecuencia en ventanas de 12 ms al principio, centro y final de la nasal. En las sílabas 9 y 17 el tempo cambia al llegar la vocal. Con ambos cantantes se reutilizó la voz grave tras editar la melodía y la mezcla coincidió con la síntesis nueva. Los cuatro pares de `crossing/compare.html` siguen sin valoraciones.

Al retomar una /n/ ascendente tras una pausa breve, se añaden hasta 4 dB si los primeros 8 ms quedan más de 3 dB por debajo de los siguientes. Se conserva el primer milisegundo. Δ es el segundo nivel RMS menos el primero. Las 240 muestras de silencio, la vocal, la voz grave y los estados coincidieron. El pico en 16 ms no aumentó. Los cuatro pares de `ni-onset/compare.html` siguen sin valoraciones.

En «ni me mira, ni me nota», la /n/ asciende desde la vocal anterior hacia la nota de destino. Se aplica dentro de una frase con pausas menores de 20 ms y ascensos de más de dos y hasta doce semitonos, sin curvas de tono escritas. La tabla muestra diferencias absolutas de RMS respecto al canto ligado y picos espectrales en tres ventanas de 12 ms. Las 24 muestras siguen en silencio. Los cuatro pares de `ni-rise/compare.html` tienen niveles igualados y siguen sin valoraciones.

La melodía desciende durante /m/ tras un tick de silencio. Dentro de la frase se amplía el deslizamiento de vocal a /m/ o /n/ con pausas menores de 20 ms y descensos de más de cuatro y hasta doce semitonos, sin curvas de tono escritas. La tabla muestra diferencias absolutas de RMS respecto al canto ligado y picos espectrales en tres ventanas de 12 ms. Los cuatro pares de `mi-glide/compare.html` tienen niveles igualados, aún sin valoraciones.

Se añadió un tick de silencio entre /e/ y /mi/ en la melodía. La tabla muestra diferencias absolutas de RMS respecto al canto ligado, con dos decimales. En una misma frase, si la pausa entre una vocal y /m/ o /n/ dura menos de 40 ms, se conserva parte del nivel previo para ajustar la ganancia. Las 24 muestras siguen en silencio. Los cuatro pares de `mi-gap/compare.html` usan la misma pausa, sin valoraciones auditivas.

El motivo de cuatro notas se repite cuatro veces y pasa del japonés al español. La tabla sigue la melodía en orden al activar las opciones existentes `--close-support --short-close-support --front-i`. El cambio fue menor en la4 después del silencio. La voz grave quedó idéntica. La edición de altura y el cambio de cantante coincidieron con las síntesis nuevas. Los cuatro pares de `wind-path/compare.html` tienen niveles igualados y aún no se han evaluado de oído.

En el salto de octava de «se nota» se suaviza la caída brusca de /n/ en los últimos 18 ms. Se aplica a ascensos de más de 100 cents hasta MIDI 73–81 con nasales de más de 18 y menos de 60 ms. La tabla compara dos ventanas consecutivas de 6 ms antes de /o/. El nivel RMS de /n/ varió menos de 0,001 dB. La vocal y la voz grave quedaron idénticas. Los cuatro pares anónimos de `upper-no/compare.html` tienen niveles igualados, sin inflexión ni valoraciones.

Al subir «se nota», una resonancia sigue la altura de /o/ entre sus dos primeros formantes para duraciones mayores de 6 y menores de 80 ms. La referencia es la media de los niveles en dB de las vocales vecinas. La nasal, la /t/ y la voz grave quedaron idénticas. En `upper-o/compare.html` hay cuatro pares de voz principal y dúo con niveles igualados, sin valoraciones auditivas.

Al variar la duración de /o/ en la voz grave de «nota», se desplazaron /t/, /a/ y la curva de tono. Se regeneró esa voz completa y se retomó desde un punto guardado al cambiar solo la altura. En los diez casos se reutilizó la voz principal y los WAV de ambas voces y de la mezcla coincidieron con los nuevos. La tabla solo mide el nivel.

`low-no/compare.html` contiene cuatro pares anónimos de voz grave y dúo. En /no/ ascendente con un aumento tardío de intensidad nasal, se adelanta parte de la energía conservando el primer y último milisegundo. Se aplica a notas de destino MIDI 53–64 y nasales de más de 24 y menos de 55 ms. La tabla mide la variación dentro de /n/. El RMS total de la nasal cambió menos de 0,001 dB. Las vocales y la voz principal se conservaron. Sin respuestas de escucha.

Abra `linked-nasal/compare.html` para escuchar ocho pares anónimos de solos y dúos con niveles igualados. Cuatro controles existentes enlazan una cuarta durante los 1600 fotogramas de /n/. La tabla compara los niveles de /n/ entre 5 y 20 ms y de /o/ entre 25 y 50 ms desde cada inicio, y muestra picos próximos a la fundamental. En la voz grave ascendente el nivel nasal relativo bajó unos 1,7–1,8 dB. La versión nueva aparece primero en la mitad de los pares aleatorios. Guarde la letra percibida y las valoraciones en JSON antes de abrir `key.json`. Falta la evaluación auditiva.

En `linked-s` se escucha la versión anterior, 0,5 s de silencio y la nueva con volumen igualado. La tabla resta el nivel de los 3 ms anteriores a /s/ del nivel de sus primeros 3 ms a los 0,067 y 0,852 s. Si la vocal dura más de 20 y menos de 50 ms y cae bruscamente, se refuerzan sus últimos 6 ms solo cuando la /s/ siguiente es más fuerte y dura más de 9 ms. Se conservan el PCM y los tiempos de las consonantes. La anticipación aumenta 9 ms con un mínimo de 18 ms. La edición parcial a «su cosa» coincidió con la síntesis completa. Falta la evaluación auditiva.

En `short-u-balance`, la relación de respuesta de ambos resonadores en la frecuencia fundamental ajusta el cuerpo de la vocal tras los primeros 10 ms. Cada par reproduce la misma canción primero con resonancia y luego con compensación. La nota principal varía entre cantantes. La tabla inferior compara el RMS de la vocal con la referencia sin ajuste de resonancia. De 96 pruebas aisladas, 58 se acercaron, 24 quedaron iguales y 14 se alejaron hasta 0,057 dB. Los 48 controles /tuk/ conservaron el PCM. Falta la evaluación auditiva.

En la segunda comparación, `short-u`, una /u/ con curva lineal tras /s/ de más de 20 y menos de 40 ms incorpora una resonancia paralela de 260 Hz de ancho de banda cuando la fundamental se acerca al primer formante. En `compact-lead.wav` se oye primero la versión previa y luego la nueva, con 0,5 s de silencio. La fase glótica sigue la curva. La ventana de correlación de 15 ms incluye la transición incluso en una sinusoide con la misma fase. Falta evaluar la percepción del tono. El salto inicial de Extended aumentó unos 0,26 dB.

En la carpeta nueva, `extended-mix.wav` y `compact-mix.wav` presentan la versión previa y la nueva con niveles igualados y 0,5 s de silencio. Para vocales con curva tras /s/ de más de 20 y menos de 40 ms, se ajustan los primeros 15 ms. La tabla muestra el máximo salto entre ventanas contiguas de 5 ms desde −5 hasta +15 ms. Los finales y las consonantes siguientes se conservaron. A los 14 ms la desviación estimada alcanzó 20,2 cents. La ventana incluye la transición tonal. Faltan pruebas de inteligibilidad y naturalidad.

## zh

Mira 的闪音缩至 70 tick，元音缩至 96 tick。表中为从元音起点计时的 RMS（关闭→开启）。为避开尾音衰减，短元音参考 20–30 ms，元音长 65–100 ms 时逐渐恢复至 20–50 ms。闪音长 28–42 ms 时逐渐加强处理。内部测试固定闪音 52 ms，元音取 50–100 ms 的九种长度，主声部起音电平极差从 2.13 降至 0.18 dB。全曲及片段各两组尚未听评。

若 /ɾ/ 后元音的起音比稳定段高出 0.8 dB 以上，在 −9 至 +20 ms 范围内最多衰减 2.5 dB。表中为相对元音起点的 RMS（关闭→开启）。检查点增加两字节记录闪音时长，需重新生成旧状态。Mira 主声部与 arena 低声部四段重合成一致。全曲主声部、二重唱及各声部片段尚未听评。

休止后的高音 /mi/ 中，较弱的 /m/ 最多增强 3 dB。表中为从辅音起点计时的内部测试 RMS 和元音减鼻音的差值（关闭→开启）。两种配置、十一个音高。试听曲西班牙语部分两声部均升高八度。主声部 MIDI 77 差值从 10.60 降至 7.62 dB。低声部和元音不变。全曲及片段尚未听评。

休止 75–100 ms 时逐渐提高 /mi/ 的增益上限。表为内部测试（关闭→开启）。两种配置、七个音高，4799→4800 帧的最大差值从 1.8661 dB 降至 0.000006 dB 以下。试听用曲将前一 /a/ 和音符延长 213 tick，留下 4750 帧休止。主声部及二重唱全曲与片段均未听评。

曲首或休止至少 100 ms 后，同音节 /i/ 前的 /m/ 若起音上升过快，最多补偿 2 dB。表中为从辅音起点计时的 RMS 和后段减前段的差值（关闭→开启）。仅 Mira 主声部 3–45 ms 内改变。两种低声部及元音不变。四段合成一致。主声部和二重唱的等响度全曲与片段尚未听评。

当 /i/ 的线性音高曲线回到零音分后，在第 60–120 ms 逐步恢复原有气声处理。表中以休止起点为零，显示关闭→开启的电平。withoutAir 关闭尾音噪声源，airDelta 为与该次重合成的 PCM 差值，total 为完整输出。差值不代表人体呼气流量。两版采用相同力度，至下一个 /a/ 的四段合成一致。4 组完整音频与 4 组片段尚未听评。

日语与西班牙语二重唱。表中为应用力度前相对连唱的差值，仅切换低声部。--velocity 在发音修正后处理所有声部明确指定的弱音，记录在 velocityStems 中。写入前拒绝不支持的弱音及 velocityDeviation。两版试听使用相同力度。已检查每声部十个辅音和五处休止、32 音分的曲线及元音恢复。4 组完整音频与 4 组片段的呼吸感和清晰度尚未听评。

表中为四种休止后 /i/ 相对连唱的平均绝对差，--contour → --recover。包含延长处理。元音长于 100 ms 且 10–25 与 25–50 ms 均偏弱时，最多提升 2.4 dB。以原处理和连唱窗口的较高峰值为上限，无余量则保持原处理。36 项中 8 项调整，28 项 PCM 不变。共同主声部由 −1.343 变为 −0.101 dB。主声部与二重唱共 2 组及 2 组片段尚未听评。

每个声部各选两处。表中为起始帧及相对连唱的电平差（10–25 ms，处理前→后）。两列仅更换低声部。每个 --target 分别使用只填补该处停顿的对照文件及同一引擎的合成结果。简短命令示例选两处。写入前拒绝重复或不匹配的输入。restart.json 的 changes 记录各声部的调整区间和参照信息。4 组完整音频和 4 组同时起音片段尚未听评。

表中为停顿 18.75 ms 后相对连唱的电平差，标准→延长。元音长于 100 ms 且 10–25 和 25–50 ms 均偏强时，最多衰减 2.4 dB。若任一时间窗差距扩大则减弱或放弃延长。恢复时需两份元音开头 90 ms 的音频及原始元音时长。54 项中 19 项延长，35 项 PCM 不变。10–25 ms 平均绝对差从 0.396 降至 0.108 dB。4 组完整音频与 4 组片段尚未听评。

表中为低声部相对连唱的有符号差值，处理前→后。prepare 新建对照文件，延长前一音符和末尾元音以填补短于 30 ms 的停顿。用同一引擎分别合成两个文件，再将实际使用的文件和可信合成结果交给 apply。示例使用已合成的测试对。仅处理同一乐句内无音高曲线的 IPA 元音，目标补偿 10–25 ms 能量差的 95%，上限 ±0.6 dB。36 项短片段平均绝对差从 0.589 降至 0.301 dB，最大剩余差 1.608 dB。4 组完整音频和 4 组片段尚未听评。

表中为休止 6.25 ms 后与连唱的平均绝对电平差，关闭→开启。不同 IPA 元音 a e i o u ɯ 间下行全音且目标音低于 MIDI 69 时，在 10–98 ms 内抑制音量突增。四个低声部样本的相关法估计音高变化不超过 0.12 音分。10–25 ms 窗内，26 项独立测试有 25 项差距缩小，compact-unrounded 的 /e/ → /a/ 从 0.040 增至 0.338 dB。10 项对照 PCM 不变。须重新生成 nasal-core/7 检查点。8 组完整音频和 8 组片段尚未听评。

表中为连唱与停顿后 /i/ 的平均绝对电平差，关闭→开启。120 和 160 BPM 为低声部停顿 6.25 ms，144 BPM 为独立短片段。上行全音保留前 10 ms，若 10–25 ms 比 50–90 ms 低至少 1.5 dB 则跳过。其余最多衰减 1.85 dB，至 98 ms 恢复。重新生成 nasal-core/6 检查点。测量在宿主强弱处理前进行。8 组完整音频及 8 组 600 ms 片段尚未听评。

相对连唱 /i/ 的电平差，宿主衰减前测量，去掉两端各 10 ms，关闭→开启。同一乐句内停顿短于 30 ms 且上行超过三个半音时，以前一元音的 10–45 ms 为基准，最多调整 ±1.25 dB。前音弯音未回零或后音有音高曲线时跳过。须重新生成 nasal-core/5 检查点。5 ms 停顿的 12 项音程测试中 10 项差距缩小，2 项不变。8 组弱音样本尚未听评。

宿主弱音示例。表中为前置休止时长与处理前后元音电平。使用与原始文件一致的标准合成结果。单个 IPA 元音须从音符起点开始且持续至少 30 ms，两端各过渡 10 ms。仅本例将 velocity 1–95 换算为 (v−96)/8 dB，未指定或 ≥96 则保持原样。拒绝 velocityDeviation、不匹配的文件及不支持的弱音目标。输出分声部 WAV、mix.wav 和处理记录。16 组尚未听评。

表中为 /ɯ/（交界前 60–20 ms）到 /i/（交界后 15–75 ms）的电平降幅，关闭→开启。连贯上行时，若 /i/ 长于 90 ms 且短于 260 ms，对超过 2.5 dB 的降幅最多补偿 3.5 dB。请重新合成，将 nasal-core/3 检查点更新为 /4 以保存前一元音的电平。低声部与二重唱尚未听评。

短 /n/ 下行超过两个八度时，将估计基频分量的一部分提前四分之一个周期后混入，比例最高 10%。表中为八种起始相位下的平均绝对偏差（关闭→开启）。φ 表示等相位重采样，ms 表示中心对齐的时间窗。80 次时间窗比较中 51 次偏差减小。电平也会变化。32 组和 6 组短片段尚未听评。

图中为启用 --wide-nasal-period 后平均绝对偏差的变化。青绿色负值表示减小，橙色正值表示增大。各行表示前一 /i/ 起始相位增加的周期比例，各列为测量窗宽。按半个采样点对齐窗口中心，与前表的 4 毫秒算法不同。每格比较 9 个共同有效点，* 表示 8 个。请先生成 wide-period，再指定同一目录。内部相位测试不会导出修改过的宿主检查点。

短 /n/ 下行超过一个八度时，向两侧各混合最多两个周期。表中用 4 毫秒窗口测量平均绝对偏差。H1 + H2 列为准确滑音在四种初始相位和三种第二谐波振幅比（0、0.4、1）下的范围。两种歌手设置列出附加补偿关闭→开启的结果，包含偏差增大的情况，不扣除测量偏差。40 组及其中 6 组低声部的 0.6 秒片段尚未听评。

在短下行 /n/ 内按振荡器相位混合相邻周期，两端各保留一个周期。图中沿预定滑音等相位重采样，仅在完整窗口内展示局部偏差与相关系数 r。表中另用原始 PCM 的 4 毫秒窗口计算平均绝对偏差（关闭→开启）。两者均在预定周期附近估计，不能代表听感音高。24 组尚未听评。

最后一表比较 /i/ 结束前 50–30 毫秒与最后 10 毫秒的均方根电平差（附加补偿关闭→开启）。若第三谐波距第二共振峰不足 155 Hz，且进入提前的 /n/ 前衰减超过 4.5 dB，最多补偿 3 dB。跳过带音高曲线的 /i/，复用鼻音增益字节。16 组尚未听评。

最后一表比较 /ni no/ 中 /i/ 起始 10 毫秒的基频幅度（Hann 窗，附加补偿关闭→开启）。后续 /n/ 提前 30 毫秒。元音时长从 30 增至 45 毫秒时逐渐启用补偿，将低频共鸣的起音时间基准调至 11.1 毫秒并保留音高调整，保留原本更快的起音。24 组尚未听评。

最后一表为 /ni/ 中 /i/ 前 10 毫秒的标称基频幅度（关闭→开启，Hann 窗）。JSON 数组依次为 RMS 和 H1–H6，持续段取 50–60 毫秒。基频在 600–920 Hz 且最近谐波与第二共振峰相距超过 70 Hz 时提前引入低频共鸣。跳过带音高曲线的音符。不能与 `--upper-i` 同用。24 组尚未听评。

最后一表比较鼻音 0–6 与 12–18 毫秒的均方根电平差（关闭→开启）。负值表示上升。已衔接的鼻音超过 20 毫秒且下降超过 1 dB 时，在 4–30 毫秒内最多补偿 3 dB，合计不超过 4 dB。后续 /i/ 不变。尚未听评。

上表比较加入高音补偿前后 /a/ 持续段与末尾的电平差。补偿在 MIDI 70 至 76 之间渐增，上行四个半音时消失。进入提前的 /m/ 或 /n/ 时，最多提前 9 毫秒达到最高 4 dB 的增益。状态布局相同，引擎标识不同。24 组尚未听评。

表中比较 /a/ 结束前 60 至 30 毫秒与最后 12 毫秒的电平差（关闭→开启）。下行超过七个半音且进入提前的 /m/ 前衰减超过 2.25 dB 时，元音末尾 20 毫秒和鼻音开头 16 毫秒最多补偿 4 dB。增加 44 毫秒前瞻。`+nasal-link/1` 在滑音偏移量之前增加一个字节（0–255 对应 0–4 dB）。不复用旧状态。十六组尚未听评。

表中为 /s/ 从 40 改为 41 tick 时低声部 /a/ 的绝对电平差（dB，关闭→开启）。带音高曲线的低音以 25 至 45 毫秒为参考，仅调整前 24 毫秒。额外前瞻 45 毫秒，总计至少 65 毫秒。MIDI 55 的前 10 毫秒与 54 的前 15 毫秒差异略增。主声部、辅音和 24 毫秒后的音频一致。二十组尚未听评。

当 /s/ 时长从 10 增至 14 毫秒时，逐渐加强带音高曲线的 /a/ 起音补偿。由 38 改至 39 tick 时，低声部前 10 毫秒的电平差从 3.68 降至 0.66 dB。/h/ 和 /z/ 对照未变。另测固定相位。输出目录后附加可信的 123f1dcf6 版 `continuous.py` 路径，可生成八组新旧对照。未评估清晰度。

峰值进入补偿区间时，旧版可能取消整个起音补偿。第二版只在峰值附近限制增益。长滑音用 60 毫秒到达目标，保持 40 毫秒，再用 60 毫秒返回。频率通过保持段的整数延迟相关性估算。默认生成 14 组开关对照。输出目录后可附加可信的 d6c8e55ff 版 `continuous.py`，另生成六组版本对照。尚未听评。

低声部 MIDI 55 的 /a/ 在 15 毫秒内回到零音分。按振荡器相位累计两个周期，比较不等长区间的平均功率。只调整开头 6 毫秒。无曲线与水平曲线的首 3 毫秒电平差从 1.359 降至 0.013 dB，后续波形仍可能不同。已验证正负 300 音分的分段恢复与局部合成。十组尚未听评。

对无音高曲线且标称周期在 3 至 7 毫秒之间的 /a/，比较前两个等长周期窗口，仅调整前 6 毫秒。表中为原补偿与两项同时启用时的结果。重复间隔通过 30 至 70 毫秒的波形估算。MIDI 53 和 54 峰值增加不到 1 dB，未超过未处理峰值。每个音高另测八种人工起始相位。十组常规合成尚未听评。

当 /s/ 长于 6 毫秒且短于 16 毫秒，IPA /a/ 的第二、第三个 3 毫秒段均比首段高出 12 dB 以上时，仅调整开头 6 毫秒。表中只列出有变化的声部。200 BPM 下低声部换成 extended 后发音时刻不变。compact 不支持 /ɯ/，严格模式在输出前停止。十二组尚未听评。

`--brief-s-join` 用于超过 50 毫秒且尾音骤弱的 IPA /i/。补偿随 /s/ 时长从 6 至 9 毫秒逐渐增强，默认区间为 9 至 12 毫秒。前 16 tick 为 200 BPM。起止位置分别取整，同样的 32 tick 在两声部间可相差一帧。/s/ 的 PCM 不变。调整时刻后重合成该声部，随后修改音高可局部合成。十组尚未听评。

表中比较低声部 /s/ 前后各 3 毫秒的均方根电平。除短元音外，同时启用两项时，IPA /i/ 的补偿随时长从 50 至 75 毫秒逐渐增强，之后保持。仅在尾音骤弱时补偿最后 6 毫秒，最多 5 dB。主声部 120 毫秒时为 2.237 → 0.121 dB。低声部 180 毫秒和两组鼻音对照均未改变。十组尚未听评。

/i/ 时长从 70 到 110 ms 时逐渐加大补偿。参考窗长 20 ms，终点取起音后 85 ms 和结束前 20 ms 中较早者。八种时长下，低声部与混音的最后 15 ms 和后续 /k/ 起的音频均一致。80 和 100 ms 分段恢复一致。八组尚未听评。

从日语「ぬ」上行至西班牙语「y」。在 150 ms 的 /i/ 中，当起始段比后段低 0.75 dB 以上时，仅在前 90 ms 最多提升 3.5 dB。表中为关→开。同音、间隔 1 tick 和转到 /a/ 时 PCM 和保存状态相同。MIDI 72 从元音边界恢复也一致。八组尚未听评。

从日语「ぬ」接到西班牙语「tu」。仅在 80 ms 的元音内补偿增益，最后 28 ms 恢复原增益包络。两种条件都启用共振峰跟随。补偿开关前后，保存状态及元音结束后的低声部与混音 PCM 相同。连续发音和间隔 1 tick 均验证了分段恢复。八组尚未听评。

将 /mi nɯ/ 移调。比较仅跟随共振峰→同时补偿增益。dB 以关闭跟随为基准。用相位同步的 16 ms Hann 窗比较第 2 至 6 次谐波总功率与基频功率。顶点采用 9 ms 窗估计与声门相位比较。MIDI 60 顶点偏差略增。68 的三种 PCM 相同。低声部与二重唱八组尚未听评，未验证歌词清晰度。

低声部 /ɯ/ 从 −65 音分开始上升。基频超过第一共振峰时，共振上升最多延长 3 ms，最大提升 42 Hz。恢复时间最长 110 ms，不晚于下一个音高目标和元音结束前 12 ms。可用时间不超过 8 ms 时不补偿。首表是上升 16.85 ms 的绝对差，次表是顶点及其后 151 帧的有符号差。用 9 ms 窗估计的音高减去相位音高，单位为音分。同相位正弦波单独作为对照。+25 的 PCM 一致。六组幅度和八组时刻样本尚未听评。

从起点累加有理数时间，每个端点只舍入一次。若分别舍入减速前后的鼻音时长，两个声部都会多出一帧。表中为减速点 PCM 估计音高减去声门相位音高。weak 表示无法估计周期。也核对了元音再加速时的音高插值。相同歌曲开关鼻音补偿的主唱和二重唱两组等音量样本尚未听评。

两声部的辅音中途速度翻倍。主唱在变速前提高 50 音分，低声部在元音开始后 7.5 ms 内从 −65 变至 +25 音分。同时修改和两种先后顺序都与完整合成的混音一致。四组未听评的样本比较两个独唱、双声部同时修改和修改主唱后再修改低声部的乐句处理。低声部保留显式指定的试验名称。

只改音高曲线。第二谐波下行穿过 1740 Hz 时，起点权重达到最大值所需的频差从 300 Hz 缩至 110 Hz。表中比较原始 PCM 七处估计与声门相位的差异，补偿关→开。未穿过的两例主声部 PCM 完全一致。81.5 → 76 的增量混音与完整合成一致。nasal-interval/compare.html 四组尚未听评。

短下行，补偿关→开。raw 为原音频检出周期的点数。aligned 按谱面下行曲线重采样，报告 12 ms 窗口内最大残差，并以正弦扫频核对，无法独立验证音准。在 35 ms 鼻音中间恢复合成，PCM 一致。short-slide/compare.html 中六组主唱和二重唱尚未听评。

当 /n/ 超过 90 ms 时，仍在前 90 ms 下行期间进行补偿。时长为 25 至 40 ms 时逐渐启用。表中比较关闭与开启补偿时 18 个窗口内 PCM 估计音高与相位音高的绝对差。新引擎 ID 不复用旧状态。延长一个 tick 后重新合成整个主声部并复用低声部。nasal-rate/compare.html 四组尚未听评。

第二谐波下行经过鼻音的第二共振峰时，缩短进入 /ɯ/ 前的共鸣衰减时间。表中比较 /n/ 开始后 37.5 ms 的 PCM 音高估计与声门相位音高。对照信号沿相同轨迹下行并保持谐波比例固定。周期性弱（weak）时不估计。back-crossing/compare.html 中主声部和二重唱尚未听评。

当 /nɯ/ 的第二谐波接近第二共振峰时补强基频。比较下行（base 到 revised）和上行（rise）。每隔 5 ms 从主声部 PCM 取 12 ms 窗口，不参考目标音高估计周期，再与声门相位比较。静音、弱周期和约一个八度的差异单列。H2/F0 是元音起点前后 7.5 ms 内四个窗口基于相位所得比值的中位数。下行共同的 46 个窗口绝对差中位数从 2.65 变为 2.71 音分。back-join/compare.html 四组尚未听评。

从 mi 到 nu 仅改变音高曲线。实线为根据声门振动相位测得的音高，虚线为前一音符在 /n/ 的 0 至 60 ms 内延续的线性曲线。若阶跃恰好发生在 0 ms，示例引擎从此前的音高开始过渡。bend-n/compare.html 中四组下行对比尚未听评。

从高音 mi 大幅下行到 nu 时，从前一元音的过渡段开始让 /n/ 的低共鸣峰靠近基频。表中比较鼻音最初 10 ms 的电平以及起音前 20 ms 至后 40 ms 内相邻 10 ms 窗口的最大电平差。低声部及上行波形不变。在鼻音起点、10 ms 后和元音起点分割后与整体合成一致。wide-n/compare.html 中四组尚未听评。

同一音符内 /n/ 进入 /u/ 或 /ɯ/ 时若电平陡升，采用与 /m/ 相同的测量方法进行平滑。MIDI 60 至 64 的上行波形不变。下行在元音前 20 ms 分割后与完整合成一致。nu-release/compare.html 中四组尚未听评。

仅在 /m/ 进入 /u/ 或 /ɯ/ 前电平陡升时平滑鼻音。表中比较元音开始前 50 ms 至开始后 10 ms 内相邻 10 ms 窗口的最大电平差及整个鼻音的电平变化。测试中的上行（MIDI 60 至 64）及主声部波形不变。修改低声部前一音后主声部复用，低声部增量合成与完整合成一致。mu-release/compare.html 中四组尚未听评。

同一音符内 /m/ 接 /u/ 或 /ɯ/ 时，补强偏弱的 1040 Hz 附近共鸣。表中列出低声部鼻音起始后 10 至 30 ms 的基频、第四谐波和频带能量比，以及整个鼻音的电平变化。主声部、鼻音末尾 24 ms 和元音不变。mu-pole/compare.html 中低声部和二重唱共四组尚未听评。

替换鼻音会影响起音前约 24 ms 的波形。表中范围包含首尾差异样本。编辑和撤销后的增量合成均与完整合成一致。听四组对比时只填写末音节 nu 或 mu，另存回答。统计分为正确、混淆、其他和空白。自然度单独按 1 至 5 分评价。暂无实际听评。

同一音符内从 /n/ 进入高音 /u/ 时提前引入基频，原生 /ɯ/ 保持不变。从元音前 10 ms 开始，比较四个连续 10 ms 窗口之间的最大相邻 RMS 电平差。MIDI 64 声部不变。新状态区分前面的鼻音，不复用旧状态。nu-entry/compare.html 中四组对比尚未听评。

日语和西班牙语二重唱包含「ぬ」。Compact 不支持 /ɯ/，严格模式不输出音频。示例 map.json 仅为该引擎的日语用 /u/ 近似。切换至支持该音素的歌手后恢复 /ɯ/，无需改动原文件。switch-ja/compare.html 有六组主声部及二重唱对比，尚未听评。key.json 中的 mapping 比较近似与原发音，其余比较收尾处理。

在休止前保留高音 ni 和 nu 的共鸣。表中比较最后两个 10 ms 窗口的电平降幅，以及末段 10 ms 气声差分（减去关闭气声的波形）相对于总输出的电平。MIDI 64 声部不变。将 ni 改为 nu 后，增量合成与完整合成一致。`close-rest/compare.html` 中八组等响度对比尚未听评。

休止前超过 160 ms 的元音可稍早减弱周期声源，气声保留在元音内。达到 700 ms 后保持原包络。表中比较末尾两个 10 ms 窗口。Δ air 为仅关闭收尾噪声所得差分波形在最后 10 ms 的 RMS 电平变化。休止仍为静音。元音缩短 45 ms 后，宿主重新合成整个主声部并复用低声部。`medium-tail/compare.html` 中四组对比尚未听评。

若 /o/ 起音过强，可将已有的 `--no-arrival` 与长鼻音修正合用。表中比较 /i n o/ 中 /o/ 的起音与 60 ms 后的电平。两声部和两种设置共 20 处，其中 11 处差距缩小，起音的第二谐波与基频之比变化小于 0.001 dB。切换后需重新生成检查点。`settle-no/compare.html` 中四组对比尚未听评。

降至 /no/ 时，若 /n/ 长于 48 ms 且短于 90 ms，则尝试平缓元音前的音量突升。保留开头 40% 和末尾 2 ms。表中为相邻等长窗口的 RMS 电平差绝对值最大值，步长 0.5 ms。仅在三项均降低且峰值不增加时应用。主唱和二声混音共四组，见 `long-no/compare.html`，尚未听评。

试听未编辑的已保存声部。指定宿主输出目录、从零开始的声部编号和同一可信引擎命令。使用绝对帧，不含 STOP 和尾音。从 START 或之前最近的检查点恢复。本例在 STOP 后预读 30,480 帧并保留跨界音素的剩余部分。新目录中 `excerpt.wav` 为音频，`excerpt.json` 记录位置和合成范围。越界、缺少状态、能力或波形不一致均报错。表中为八个声部的实测值。省略 /n/ 后的 /o/ 及后续音素会改变末尾约 30 ms。

高音区根据滑音的中间音高调整 /m/ 衰减。表中比较音素中间三分之一的电平。两次变速都在辅音内部，低声部反向移动。第一次变速推迟 24 tick 后，两声部各延长 360 帧。宿主完整合成，另从第 115200 帧恢复合成，结果一致。`slide-mi-down/compare.html` 和 `slide-mi-up/compare.html` 共八组，尚未听评。

高音区慢速重复时，若 /m/ 长于 35 ms 且短于 90 ms，后接的 /i/ 短于 115 ms，可选用最大 1.65 dB 的衰减。两种包络只取较强者。表中比较各音素的中间三分之一。休止 100 ms 后的首个 mi 及低声部波形均保持不变。`slow-mi/compare.html` 中的四组对比尚未听评。

为区分高音区的短音节，当 MIDI 音高大于 64、连唱的 /m/ 长于 12 ms 且短于 65 ms、紧接的 /i/ 短于 90 ms 时，将 /m/ 中部最多降低 3.1 dB。两端各保留 2 ms。表中比较各音素中间三分之一的电平。主唱与二声混音共四组，见 `repeat-mi/compare.html`，尚未听评。

适用于覆盖 /i/ 的三点线性音高折返曲线，两段都需超过 70 ms。以 30 ms 窗口测量距两端各 35 ms 处的 RMS 电平，线性插值后减去折返点电平。正值表示下降，最多提升 0.75 dB。三次重复的 60 ms 元音未改变。`bent-i/compare.html` 提供低声部和二声混音的四组对比，尚无听评结果。

当基频接近第一共振峰时，减弱 /i/ 的低频共鸣并补充高频共鸣。根据每位歌手的共振峰与实际音高调节两个声部。保留不超过 65 ms 的元音和两端各 4 ms。表中为低声部第六个元音的整体 RMS 和中央 100 ms 内相对于基频的谐波功率。`low-i/compare.html` 提供低声部及标准混音的四组对比，尚无听评结果。

在 24 音节二声演唱中逐一切换歌手，最后回到初始组合。四次都只重新合成变更的声部，结果与从头合成一致。表中为第六个音节。单独输出的 `preview.wav` 仅在相同元音的低声部比主旋律高出 0.75 dB 以上时，将低声部最多衰减 3 dB，两端各过渡 24 ms。参数仅供试听，保留分轨及标准 `mix.wav`。`swap-balance/compare.html` 中四组对比尚无听评结果。

同一段 24 音节的二声演唱组合比较短暂停顿后的音量、下行、上行和鼻音起音四项调整。表中为绝对帧位置，以及鼻音首、中、尾三个 12 ms 窗口的频谱峰值。第 9 和 17 个音节在元音开始时变速，辅音按原速度提前发音。两位歌手的后段主旋律编辑均复用低声部，混音与从头合成一致。`crossing/compare.html` 中四组对比尚无听评结果。

短暂停顿后的上行 /n/ 若前 8 ms 比后 8 ms 弱超过 3 dB，则在保留首毫秒的情况下最多提升 4 dB。Δ 为后段 RMS 电平减去前段电平。240 个静音采样点、元音、低声部和检查点均保持一致。前 16 ms 的峰值未增加。`ni-onset/compare.html` 中四组对比尚无听评结果。

在“ni me mira, ni me nota”中，/n/ 从前一元音的音高升向目标音。适用于同一乐句中停顿短于 20 ms、上行超过 2 个半音且不超过 12 个半音、未指定音高曲线的情况。表中为相对连唱的 RMS 差值绝对值及三个 12 ms 窗口的频谱峰值。保留了 24 个静音采样点。`ni-rise/compare.html` 提供四组音量匹配的对比，尚无听评结果。

主旋律在一个 tick 的静音后于 /m/ 内下行。同一乐句中，元音到 /m/ 或 /n/ 的停顿短于 20 ms、下行超过 4 个半音且不超过 12 个半音时，扩展原有滑音。指定音高曲线时不启用。表中为相对连唱的 RMS 差值绝对值和三个 12 ms 窗口的频谱峰值。`mi-glide/compare.html` 提供四组音量匹配的对比，尚无听评结果。

在主旋律的日语 /e/ 和西班牙语 /mi/ 之间加入 1 tick 的间隔。表中数字是相对连唱的 RMS 差值绝对值，保留两位小数。在同一乐句内，元音与 /m/ 或 /n/ 之间的停顿短于 40 ms 时，增益控制会部分沿用之前的电平。24 个采样点均保持静音。`mi-gap/compare.html` 中四组对比使用相同的停顿，尚无听评结果。

四音旋律重复四次，歌词从日语转为西班牙语。表中按演唱顺序列出启用现有选项 `--close-support --short-close-support --front-i` 后主旋律的变化。休止后的 A4 变化较小，低声部保持一致。后段音高编辑及切换歌手的结果均与从头合成一致。`wind-path/compare.html` 有四组音量匹配的盲听对比，尚无听评结果。

“se nota”上行八度时，在 /n/ 的最后 18 ms 内缓和音量骤降。适用于上行超过 100 音分、目标音为 MIDI 73–81、鼻音时长大于 18 ms 且小于 60 ms 的情况。表中比较 /o/ 前两个连续 6 ms 窗口。鼻音整体 RMS 变化小于 0.001 dB，元音和低声部保持一致。`upper-no/compare.html` 提供四组无弯音、音量匹配的盲听对比，尚无听评结果。

升高“se nota”的主旋律后，在前两个共振峰之间为时长大于 6 ms 且小于 80 ms 的 /o/ 加入随音高变化的共鸣。表中参考值为前后元音电平的分贝平均值。鼻音、后续 /t/ 和低声部均未改变。`upper-o/compare.html` 提供四组音量匹配的主旋律和二声对比，尚无听评结果。

改变低声部“nota”中 /o/ 的时长，同时移动 /t/、/a/ 和音高曲线。改变时刻后完整合成低声部，随后仅改变音高时从检查点恢复。十种情况均复用主旋律，两个声部及混音的 WAV 均与从头合成的结果一致。表格仅反映电平。

`low-no/compare.html` 包含四组低声部与二声部匿名对比。上行 /no/ 的鼻音后段明显增强时，将部分能量移至前段，保留首尾各 1 毫秒。适用范围为目标 MIDI 音高 53–64，鼻音时长大于 24 毫秒且小于 55 毫秒。表中为 /n/ 内部的电平变化。整个鼻音的 RMS 差小于 0.001 dB，元音和主唱保持不变。尚未收集听感反馈。

打开 `linked-nasal/compare.html` 试听八组匿名、音量匹配的独唱和二声部录音。组合四项已有处理，在 /n/ 的 1600 帧内完成纯四度过渡。表格比较 /n/ 起始后 5–20 毫秒与 /o/ 起始后 25–50 毫秒的电平，并列出基频附近的峰值。上行低声部的鼻音相对电平下降约 1.7–1.8 dB。顺序随机，一半先播放新版。先将听到的歌词和评分保存为 JSON，再打开 `key.json`。尚未评估听感。

`linked-s` 先播放旧版，静音 0.5 秒后播放电平匹配的新版。表中为每段约 0.067 秒和 0.852 秒处 /s/ 起始后 3 毫秒与之前 3 毫秒的电平差。元音持续超过 20 毫秒且不足 50 毫秒、尾音骤弱、下一音节的 /s/ 更响且长于 9 毫秒时，仅补偿元音最后 6 毫秒以内的音量。辅音 PCM 和时序不变。前瞻增加 9 毫秒，最少 18 毫秒。改成「su cosa」后的局部合成与完整合成一致。尚未评估听感。

`short-u-balance` 根据两个共振器在基频处的响应比，在前 10 毫秒之后调整元音主体的音量。每组先播放共振调整版，再播放同一歌曲的音量补偿版。两位歌手的主唱音高如表所示。下表以关闭共振调整时的元音整体 RMS 为基准。96 个独立测试中，58 个更接近基准，24 个不变，14 个偏差增加，增幅不超过 0.057 dB。48 个 /tuk/ 对照的 PCM 相同。尚未评估听感。

第二组比较 `short-u` 针对 /s/ 后持续超过 20 毫秒且不足 40 毫秒、带线性音高曲线的 /u/。基频靠近第一共振峰时，同一声门脉冲驱动带宽 260 Hz 的并联共振器。`compact-lead.wav` 先播放旧版，静音半秒后播放新版。声门相位增量符合曲线。即使使用同相位正弦波，15 毫秒的相关分析窗口也会覆盖音高过渡。感知音高尚未评估。Extended 的起音电平差增加约 0.26 dB。

新目录中的 `extended-mix.wav` 和 `compact-mix.wav` 先播放旧版，静音 0.5 秒后播放新版，电平已匹配。对 /s/ 后时长大于 20 毫秒且小于 40 毫秒、带音高曲线的元音调整前 15 毫秒。表格显示从 −5 到 +15 毫秒内相邻 5 毫秒窗口间的最大电平差。尾音和后续辅音不变。第 14 毫秒的音高估计偏差最大为 20.2 音分，短窗口包含音高过渡。尚未评估可懂度和自然度。
