# Keys · 急な下向きベンドで戻る倍音

2026-12-23 · 比較元 165d58b7923ad2566cdaf6e30dc73c0a471f26fb。Windows x64、MSVC 2022、C++17 /O2、Python 3.12。Keys C++ 開発ソース。既存の配布物は変更していない。

## 動作と互換性

[Keys](../../sdk/instrument-dsp/keys.hpp) の第2～第6倍音がサンプルレートの48%以上で無音になり、次のフレームで46%以下へ飛ぶと、以前は直ちに元の振幅に戻った。現在は各倍音について復帰フレームを0として、位置 n = 0～15 で x = n/16、振幅係数を x²(3−2x) とする。16フレーム後に元の値に達する。48 kHzで約0.33 ms。途中で再び48%以上になると直ちに止める。46%超～48%未満を経由して戻る場合は従来の周波数による減衰を使う。

基音やイベントを遅延させず、位相と自然減衰を進める。上向きベンドの遮断音は今回の対象外。公開宣言と保存形式は変更なし。MSVC x64で sizeof(instrument::Keys) は両版とも6,360バイト。内部状態が変わるため、C++利用側は全翻訳単位を同じヘッダーで再ビルドする。以前の音声との厳密一致が必要なら比較元を使う。既存図の信号経路は同じ。C ABIバイナリ、実機DAW、聴感は未評価。

## 測定

[入力の生成](keys_jump.cpp) では各倍音の周波数をレートの約49%から45%へ移し、64フレーム後に49%へ戻す。各レートで5倍音×16開始位置。最大ベンド幅は上下48半音。開始位置は5 ms経過後の連続16フレーム。[評価器](compare_jump.py) は14ビットのベンド値と減衰から下位倍音を独立に再計算し、出力から差し引く。復帰直前の無音8点を補い、隣接2点平均を8回適用し、残差の最大絶対値の比を20 log10で示す。総雑音量や聴感上の差ではない。

| Hz | 通常版・高速版のピーク低減幅 |
|---:|---:|
| 32,000 | 46.56～53.73 dB |
| 44,100 | 52.10～53.68 dB |
| 48,000 | 25.98～50.73 dB |
| 96,000 | 43.34～53.07 dB |
| 192,000 | 44.75～53.71 dB |

各版400条件。3＋5＋56フレームの分割描画と一括描画が一致し、位置16以降と上向きの戻しは比較元と一致。通常版・高速版の tests.cpp と従来のベンド・ビブラート30条件も確認。複数の倍音が同時に戻るケースの低減幅は未測定。

## 負荷測定

[計測プログラム](keys_load.cpp) は48 kHz、16声、256フレーム×4ブロック、ベンドを最大値と中央で交互に変更。各プロセスで10回のウォームアップ後に101回測定し、[比較スクリプト](timing.py) で新旧の順番を交互にして7回ずつ実行。単位は1,024フレームの経過時間（µs）。各列は7回の中央値。並行処理を含むため、リアルタイム期限や性能向上を保証しない。

| 版 | MIDI 60～67 中央値 | 同 p95 | MIDI 120～127 中央値 | 同 p95 |
|---|---:|---:|---:|---:|
| 通常・前 | 2107.4 | 28562.4 | 1181.7 | 11192.3 |
| 通常・後 | 2153.8 | 50942.3 | 1595.7 | 28147.7 |
| 高速・前 | 815.0 | 8232.3 | 902.8 | 12304.6 |
| 高速・後 | 766.1 | 10760.5 | 1090.1 | 10546.5 |

高音域で中央値が通常版は約35%、高速版は約21%増加した。上限をまたぐ高音の負荷削減と、他のプロセスによる変動の小さい条件での再測定が残る。

## 再現

MSVC x64開発者コマンドプロンプトで、比較元の sdk/instrument-dsp を before、現行版を after として別々のフォルダーに展開する。空の作業フォルダーにこのページと同じ場所の試験ファイルをコピーし、以下を .cmd として実行する。高速版は /DINSTRUMENT_KEYS_FAST_SINE を追加する。

```bat
for %%v in (before after) do (
  cl /nologo /std:c++17 /O2 /EHsc /I%%v keys_jump.cpp /Fe:jump.exe
  jump.exe %%v-normal.bin
  cl /nologo /std:c++17 /O2 /EHsc /I%%v keys_load.cpp /Fe:%%v-normal.exe
  cl /nologo /std:c++17 /O2 /EHsc /DINSTRUMENT_KEYS_FAST_SINE /I%%v keys_jump.cpp /Fe:jump.exe
  jump.exe %%v-fast.bin
  cl /nologo /std:c++17 /O2 /EHsc /DINSTRUMENT_KEYS_FAST_SINE /I%%v keys_load.cpp /Fe:%%v-fast.exe
)
python compare_jump.py before-normal.bin after-normal.bin
python compare_jump.py before-fast.bin after-fast.bin
python timing.py normal fast
```

### Machine-assisted notes

EN · Overtones jumping from silence at ≥48% of the sample rate to ≤46% fade in over 16 frames. Filtered re-entry peaks fell by 25.98–53.73 dB. Upward cutoff remains immediate.

ES · Los armónicos que saltan del silencio a ≥48 % de la frecuencia de muestreo hasta ≤46 % vuelven en 16 muestras. Los picos filtrados bajaron 25,98–53,73 dB. El corte ascendente sigue siendo inmediato.

中文 · 当高次谐波从采样率的 48% 以上直接降到 46% 或以下时，用 16 帧恢复振幅。滤波后的瞬态峰值降低 25.98–53.73 dB。向上越界时仍立即静音。
