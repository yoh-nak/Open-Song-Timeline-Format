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

<a id="filter"></a>
## Short attack filter experiment / 発音直後の短い周期平均

[Filter](separation_attack_filter.py) · [Replay](check_separation_filter.py) · [Measurements](separation_filter.json)

~~~sh
python tools/check_separation_filter.py install/bin/libostf_separation.dll takes --dll-dir LLVM_BIN
~~~

Use the same recordings and runtime as above. This offline Python experiment
runs after a complete pitch-comb/1 render. It changes no installed method,
ABI or release. The first 80 ms of each note (or the whole shorter note)
supply a shared decision across channels. For residual samples a and delayed
samples b, require 2Σab / Σ(a²+b²) below −0.7 at one period and −0.3 at
three periods. Silence keeps the original. The test reuses the mixture's
decision and pitch for each isolated source.

The short filter averages three same-phase samples with weights 1:2:1.
Between the first and second periods the forward window moves to a centered
one. It retains the 3 ms edge fade and blends back to pitch-comb over
30–40 ms, earlier when the note ends. Recompute the residual by subtraction.

| 36 paired changes in dB / 36条件の平均変化 | Filter minus original / 試作 − 元の処理 |
|---|---:|
| First 40 ms RMS / 冒頭の実効値 | +0.323 |
| First 40 ms peak / 冒頭のピーク | +2.514 |
| Voice into residual / 残差への声の漏れ | −1.114 |
| Backing into target / 抽出側への伴奏の漏れ | −1.922 |
| Target error / 抽出誤差 | −1.175 |

Both leakages and target error fell in 29 cases. Seven retained the original.
RMS fell in 11 cases. At a fixed 110 Hz guide, 220 separate 200 ms cosine
probes (111–330 Hz in 1 Hz steps, zero phase, 44.1 kHz) exposed up to
11.562 dB more leakage with the short filter forced on. With the decision
enabled, 30 improved and 190 were unchanged. These development fixtures
informed the filter design. They do not establish generalization to music.
Forced stereo renders matched separate mono notes at 44.1 and 48 kHz.
Both outputs retained length, gaps and samples after 40 ms. Reconstruction
error stayed within 1e-6.

録音の先頭最大80ミリ秒で、残差が1周期後と3周期後にどちらも強く逆相に
なるときだけ、冒頭40ミリ秒に短い周期平均を適用します。混合音で決めた
音高と適用条件を、声と伴奏の単独入力でも固定して比較しました。
29条件で両方向の漏れと抽出誤差が減り、7条件は元の出力を維持しました。
声の実効値が下がった条件も11件あります。110 Hzを指定した単音220条件では、
常時適用時に最大11.562 dB増えた漏れが、条件付きでは30件で減り、190件で
変化しませんでした。設計に使った素材での測定です。SDKの既定処理は変更せず、
別の歌手や複数の伴奏音での検証を残しています。
