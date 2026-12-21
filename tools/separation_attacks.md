# Pitch-comb at the beginning of a recording

Replay the installed 2026.12.21-rc.3 library with Python 3.12.14 on Windows x64.
Use the four original mono WAV files from [Human Voice Dataset](../sdk/source-separation/tests/other-voices.json)
(Martin, MIT, Copyright (c) 2014 vocobox). The manifest gives the pinned source
directory, license and SHA-256 values. Put the named files directly in takes/.
No recordings are redistributed.

~~~sh
python tools/check_separation_attacks.py install/bin/libostf_separation.dll takes --dll-dir LLVM_BIN --check
~~~

Replace LLVM_BIN with the runtime directory or omit the option if unnecessary.
[Runner](check_separation_attacks.py) · [All 36 measurements](separation_attacks.json)

The test takes 80, 120 and 200 ms from frame zero at 44.1 kHz. These files
already contain sound at the start. The windows do not establish the exact
onset time. Normalize each 200 ms prefix to 0.35 peak before trimming. Add a
277 Hz cosine at 0.2 peak. Use 110 Hz and offsets of ±25 cents as requests.
The optional partial-consensus/3 example estimates one frequency on the mix.
Hold that frequency fixed for separate renders of the voice and cosine.

- Attack RMS and absolute peak compare the first 40 ms of the isolated voice
  output with the same input interval in dB. Zero means unchanged level.
- Leakage compares each isolated source in the unwanted output with its input
  over the entire excerpt. Target error compares the extracted mixture output
  minus the clean voice with the clean voice. More negative is better.
- Deltas subtract the unrefined measurement from the refined one. Reconstruction
  is the larger maximum absolute sample error of the two mixed renders.
  The regression tolerances are 0.01 dB, 0.001 Hz and 1e-6 reconstruction error.
  These check repeatability, not perceptual quality.

Only five requests changed, all at 200 ms. Target error fell by 0.687–4.703 dB
on those five. Backing leakage increased by up to 0.760 dB. The shortest
windows contain fewer than the 16 cycles required for refinement at these pitches.
Across all cases the extracted voice lost 2.180–10.326 dB RMS and 3.890–14.911 dB
peak in the first 40 ms. This is a limitation even with accurate reconstruction.
One singer and a synthetic backing tone cannot establish performance on rapid
singing, instrument stems or a DAW.

## 日本語

同じ歌手の4テイクについて、録音先頭の80、120、200ミリ秒を使い、
110 Hzと上下25セントの指定で計36条件を比較しました。発声開始時刻は未確定です。
混合音で決めた音高を声と伴奏の単独入力にも適用し、それぞれ反対側の出力に
漏れる量を測ります。冒頭40ミリ秒の声の実効値は2.180〜10.326 dB低下しました。
補正が働いたのは200ミリ秒の5条件で、抽出誤差は0.687〜4.703 dB減り、
伴奏の漏れは最大0.760 dB増えました。高速歌唱や楽器別分離の評価は含みません。
