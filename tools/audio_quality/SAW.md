# C11 synth · 高音の鋸歯状波と Keys の混合音域

2026-12-23 · Windows x64、MSVC 2022 /O2、Python 3.12。比較元 c97e47834856ce02d97ad48d00c867c1ce533143。開発ソースの測定。配布済みの0.28.0-rc.6やCLAP、実機DAW、聴感についての結果ではない。

## 鋸歯状波の変更

[合成処理](../../sdk/instrument-dsp/plugin/synth.c) で、ベンドを反映した基音周波数をサンプルレートで割った値を d とする。従来は全域で2次の PolyBLEP を使用。d ≤ 0.125 は従来どおり。0.125～0.16 で滑らかに混合し、0.16 以上ではナイキスト周波数未満の倍音だけを合成する。48 kHz なら6,000～7,680 Hzが移行域。

第 k 倍音の正弦係数は従来の波形に合わせて −2 sinc(kd)² / (πk) とした。sinc(x) = sin(πx)/(πx)。k は1～3。上の倍音は kd が0.465から0.5に近づくと減衰させる。正弦波は既存テーブルを線形補間する。係数を声ごとに保持し、音程が変わったサンプルで更新する。[公開ヘッダー](../../sdk/instrument-dsp/plugin/synth.h)、MIDI、フィルター、エンベロープ、プリセットの形式に変更はない。旧版の高音のPCMを再現するには旧版を使う。FM、波表、撥弦モデルの折り返しは対象外。

## 測定と限界

[比較スクリプト](compare_saw.py) は既定の鋸歯状波を左に振り、CC74とベロシティを127にして、冒頭2,048フレームを除く16,384フレームを比較する。[全測定値](saw_results.txt) の先頭の折り返し成分は、ナイキスト周波数を初めて越える倍音をハン窓で周波数投影した基本波比。極小値は測定の数値精度に影響される。

別に基音と帯域内の倍音ごとに係数 [1, −2 cos(2πkd), 1] のFIRを同じ順で適用し、残差の実効値を比較した。これは周波数によって重みの違う指標で、無補正の総雑音や聴感上の改善量ではない。

| 区間 | 入力 | 測定結果 |
|---|---|---|
| 高音域 | 32 / 44.1 / 48 kHz の13条件 | 残差 63.57～107.09 dB 低下 |
| 移行域 | 32 / 44.1 / 48 / 96 kHz の4条件 | 残差 0.63～15.14 dB 低下 |
| 通常音域の対照 | 同4レートのA4 | PCM一致 |

17条件の基音レベル変化は表示精度で最大0.00011 dB。ベンドの63フレーム分割と一括描画が一致。Cホストの10分割比較、automation.py、bend.py が成功。listen.py の576,000ステレオフレームのWAVは新旧で SHA-256 が一致した。既存図の信号経路は変わらない。

[32声の負荷試験](saw_load.c) は48 kHz、128フレーム。20回準備し、501回の中央値を3組測定。その中央値はMIDI 48～63で45.1 → 48.9 µs、112～127で64.3 → 111.5 µs。高音域は約73%増加。既存ホスト試験でも64 / 128 / 480フレームで各4,096回中28 / 39 / 24回の期限超過を観測した。次は頻繁なベンドと高音の負荷を調べる。

## 再現手順

空の作業フォルダーで before と after に新旧それぞれの sdk/instrument-dsp/plugin のファイルを置く。直下に compare_saw.py と saw_load.c をコピーし、MSVC x64 開発者コマンドプロンプトから次の .cmd を実行する。既存のデモと試験音声を上書きしないよう専用の作業フォルダーを使う。

```bat
for %%v in (before after) do (
  pushd %%v
  call build.cmd || exit /b 1
  python automation.py || exit /b 1
  python bend.py || exit /b 1
  python listen.py || exit /b 1
  popd
  cl /nologo /O2 /std:c11 /I%%v saw_load.c %%v\ostf_synth.lib /Fe:%%v\load.exe || exit /b 1
)
python compare_saw.py || exit /b 1
for /L %%i in (1,1,3) do (
  before\load.exe
  after\load.exe
)
```

## Keys C++ · 混合音域の追試

別音源の[前回の最適化](LOAD.md)を追試した。比較元は 1f8aba93c6b13a3616fcc150aa10e8951015c5d0、変更後は 8f8a2c94c84875449fc4a3b4cbba6ca6531ae849 と同じ keys.hpp。LOAD.md の手順で keys_load.cpp を [keys_mixed.cpp](keys_mixed.cpp) に替えて2回測定。48 kHz、16声、1,024フレームの中央値（µs）。

| MIDI鍵番号 | 版 | 1回目 前→後 | 2回目 前→後 |
|---|---|---:|---:|
| 36～126、6半音間隔 | 通常 | 1523.3 → 1439.6 | 1611.6 → 1559.5 |
| 同上 | 高速 | 695.3 → 708.2 | 721.7 → 695.2 |
| 48～108、4半音間隔 | 通常 | 1617.6 → 1584.2 | 1657.9 → 1639.8 |
| 同上 | 高速 | 685.0 → 699.2 | 686.4 → 726.8 |

通常版は両条件で短縮。高速版の混合音域で一貫した短縮は確認できなかった。

### Machine-assisted notes

EN · The development C11 saw blends from PolyBLEP to at most three harmonics between 12.5% and 16% of the sample rate. Weighted residual fell in 17 cases. High-register 32-voice median time rose about 73%.

ES · La onda de sierra de desarrollo pasa de PolyBLEP a un máximo de tres armónicos entre el 12,5 % y el 16 % de la frecuencia de muestreo. El residuo ponderado bajó en 17 casos. El tiempo mediano de 32 voces agudas aumentó cerca del 73 %.

中文 · 开发版 C11 锯齿波在采样率的 12.5% 至 16% 之间从 PolyBLEP 过渡到最多三个谐波。17 组加权残差均降低。32 声部高音区的处理时间中位数增加约 73%。
