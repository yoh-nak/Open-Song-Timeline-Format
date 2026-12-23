# Keys · 倍音の切り替えノイズ

## 2026-12-23 · ベンド更新間隔とビブラート

第2〜第6倍音の減衰を引き続きレートの46～48%に限定。前回版 f62b6fb1cf62ac6536093ca9e6e0a39850781f04 の3次曲線から、両端各20%で傾きを滑らかに変え、中央60%を直線にした曲線へ変更。正規化した振幅の最大傾斜が1.5から1.25に下がる。ピッチイベントの時刻、基音、位相、減衰、状態形式は変わらない。上限付近の音色は変わる。減衰帯を飛び越える単発の大きなベンドには効果を保証しない。

[追加試験](keys_motion.cpp) は各8,192フレーム。32 / 44.1 / 48 kHz、MIDI 119 / 124 / 125 の第2倍音をレートの45～49.5%で上下させ、16 / 64 / 128フレームごとにベンドを送信。別に中心47%、深さ100セントの6 Hzと10 Hzのビブラートを測る。明るさ0の基音を引き、隣接2点平均を8回かけた後、両端512点を除外。ピークと実効値をそれぞれ20 log10(比較元 / 現行)で比較する。正値は低減を表す。

| 通常版・高速版の測定 | 初期の急な遮断に対するピーク低減 | 前回の3次曲線に対するピーク低減 |
|---|---:|---:|
| ベンド18条件 | 20.11～41.69 dB | 0.56～1.56 dB |
| ビブラート6条件 | 96.14～103.24 dB | 0.00 dB |

ビブラートの残差は非常に小さく、丸め誤差を含む。前回版からの改善は主張しない。ベンドの実効値は前回比で最大0.028 dB増加、最大0.223 dB低減。下記の毎フレーム更新試験では初期比49.60～63.69 dB低減、前回比で最大1.16 dB悪化。今回は粗いベンドのピーク低減を優先した。基音とA4は新旧でサンプル一致。聴感、実機ホスト、処理時間は未確認。

下記の再現手順で取得した初期版に加え、前回版も別フォルダーに展開する。各版の sdk/instrument-dsp をインクルード先に指定して keys_motion.cpp をビルドし、順に hard.f32、cubic.f32、current.f32 を出力する。次のコマンドで照合する。

```sh
python tools/audio_quality/compare_motion.py hard.f32 cubic.f32 current.f32
```

EN · Sparse bends reduced filtered peaks by another 0.56–1.56 dB. Vibrato peaks were unchanged. Per-frame sweeps worsened by up to 1.16 dB.

ES · Con cambios de tono espaciados, los picos filtrados bajaron otros 0,56–1,56 dB. El vibrato no cambió. Los barridos por muestra empeoraron hasta 1,16 dB.

中文 · 低频率更新弯音时，滤波峰值进一步降低了 0.56–1.56 dB。颤音峰值未变。逐帧扫频最多恶化了 1.16 dB。

## 2026-12-22 · 前回の3次曲線の記録（以下は f62b6fb1c の結果）


2026-12-22 · 比較元 develop 9516632969e97e61dabaae1b4d8e82f57172509e。Windows x64、MSVC 2022 /O2、C++17、Python 3.12.14。Keys 0.27.0 公開後のソース変更。公開済み DLL、別音源の C11 synth、CLAP、実機ホストは対象外。

ピッチベンドで第2〜第6倍音が上限を横切ると、従来は振幅が突然ゼロになった。現在は周波数をサンプルレートで割った値 r が 0.46 以下なら従来のまま、0.48 以上なら無音。その間は x = (0.48 − r) / 0.02 として振幅に x²(3 − 2x) を掛ける。両端で傾きはゼロ。48 kHz なら 22,080～23,040 Hz。位相、自然減衰、基音、ブロック境界の扱い、公開シグネチャと状態形式は維持。帯域内の高音の音色とレンダー結果は変わる。以前の出力を厳密に再現する場合は従来版を使う。既存図の信号経路は変わらない。

## 測定

各レートで MIDI 119、124、125 をそれぞれ強さ 1、明るさ 1 と 0 で同時に別々のインスタンスへ入力。第2倍音がレートの 45～49.5% を 2,048 フレームで通るよう毎フレーム14ビットのベンド値を更新。上昇と下降は個別に打鍵。明るさ 0 の基音を引き、隣接2点平均を8回適用して高域を抑える。両端256点を除いた絶対ピークを比較する。判定は全条件で20 dB以上低下、基音と別のA4全倍音のサンプル一致、両端440フレームの出力一致。これは低域に漏れた過渡成分の指標であり、総エイリアシング電力ではない。

| Hz | 方向 | 変更前 | 変更後 | 低下量 |
|---:|---|---:|---:|---:|
| 32000 | ↑ | 0.00997532 | 0.000005890 | 64.58 dB |
| 32000 | ↓ | 0.00175558 | 0.000006045 | 49.26 dB |
| 44100 | ↑ | 0.01026321 | 0.000006897 | 63.45 dB |
| 44100 | ↓ | 0.00178165 | 0.000005234 | 50.64 dB |
| 48000 | ↑ | 0.01032571 | 0.000006768 | 63.67 dB |
| 48000 | ↓ | 0.00178619 | 0.000005235 | 50.66 dB |

通常版と INSTRUMENT_KEYS_FAST_SINE で表の精度まで一致。両方で [既存試験](../../sdk/instrument-dsp/tests.cpp) も32/44.1/48/96/192 kHzで成功。急な大幅ベンドで減衰帯全体を飛び越す場合、極端なベンドで基音が上限を越える場合、聴感、CPU負荷は未評価。次は実演に近い粗いベンド間隔とビブラートを比較する。

## 再現手順

リポジトリ直下から MSVC x64 の開発者コマンドプロンプトで実行する。未使用の作業フォルダーを使い、高速版では両方の cl に /DINSTRUMENT_KEYS_FAST_SINE を加える。

```bat
set "ROOT=%CD%"
set "OUT=%TEMP%\keys-eval-%RANDOM%"
mkdir "%OUT%"
git archive --format=tar -o "%OUT%\old.tar" 9516632969e97e61dabaae1b4d8e82f57172509e sdk/instrument-dsp
pushd "%OUT%"
tar -xf old.tar
cl /O2 /EHsc /std:c++17 /Isdk\instrument-dsp "%ROOT%\tools\audio_quality\keys_sweep.cpp"
keys_sweep.exe before.bin
cl /O2 /EHsc /std:c++17 /I"%ROOT%\sdk\instrument-dsp" "%ROOT%\tools\audio_quality\keys_sweep.cpp"
keys_sweep.exe after.bin
python "%ROOT%\tools\audio_quality\compare_keys.py" before.bin after.bin
popd
```

## Machine-assisted notes

EN · The upper partials fade between 46% and 48% of the sample rate. Filtered transient peaks fell by 49.26–64.58 dB on six offline sweeps. Listening and real-time cost remain untested.

ES · Los armónicos superiores se atenúan entre el 46 % y el 48 % de la frecuencia de muestreo. Los picos filtrados bajaron 49,26–64,58 dB en seis barridos sin conexión. Faltan pruebas auditivas y de coste en tiempo real.

中文 · 高次谐波在采样率的 46% 至 48% 之间逐渐衰减。六次离线扫频中，滤波后的瞬态峰值降低了 49.26–64.58 dB。尚未评估听感和实时开销。
