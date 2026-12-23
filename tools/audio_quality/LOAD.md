# Keys · 高音域の処理時間と出力比較

2026-12-23 · Windows x64、MSVC 2022 /O2、C++17。比較元は develop の 1f8aba93c6b13a3616fcc150aa10e8951015c5d0。公開配布物、ホスト動作、聴感は未評価。

## なぜ処理を省けるか

[Keys](../../sdk/instrument-dsp/keys.hpp) は整数倍の周波数で発音する。第3倍音がサンプルレートの48%以上なら、第4～第6倍音も無音になる。そこで基音と第2倍音だけを合成し、他の倍音は自然減衰と復帰の準備を続ける。通常版は個々の位相、高速版は基音の位相を進める。位相の剰余が1回の減算で求まる範囲ではその減算を使う。大きなベンドには従来どおり fmod を残した。

[16フレームの復帰処理](JUMP.md)、[減衰曲線](KEYS.md)、イベント時刻、公開宣言、保存形式、既存図の信号経路は同じ。追加の遅延やメモリ確保はない。MSVC x64 の sizeof(instrument::Keys) は新旧とも6,360バイト。

## 出力比較

通常版と INSTRUMENT_KEYS_FAST_SINE それぞれについて、新旧の float32 記録を[比較](compare_crossing.py)した。各550条件ですべてのバイトが一致。[既存試験](../../sdk/instrument-dsp/tests.cpp) も両版で成功。

| 入力 | 条件数 | 確認対象 |
|---|---:|---|
| [下向きの跳躍](keys_jump.cpp) | 400 | 5レート、第2～第6倍音、16開始位置 |
| [ベンドとビブラート](keys_motion.cpp) | 24 | 16・64・128フレーム間隔、6・10 Hz |
| [連続ベンド](keys_sweep.cpp) | 6 | 毎フレームの更新、上昇と下降 |
| [複数倍音の復帰](keys_crossing.cpp) | 120 | 32～192 kHzの5レート、6鍵、4種類のベンド幅。7フレームでの再操作と最大127半音の幅を含む |

## 16声の経過時間

[計測](keys_load.cpp) と[集計](timing.py) は前回と同じ。48 kHz、16声、256フレーム×4、ベンドを最大と中央で交互に切り替え。各プロセスで10回の準備後に101回測り、順番を交互にした7組の中央値を集計。表は1,024フレームあたりの µs。p95も各プロセスのp95の中央値。独立に2回実行した。

| 回 | 版 | MIDI 60～67 中央値 前→後 | 同 p95 | MIDI 120～127 中央値 前→後 | 同 p95 |
|---|---|---:|---:|---:|---:|
| 1 | 通常 | 1511.6 → 1393.8 | 6741.1 → 6890.8 | 1127.1 → 937.5 | 6755.6 → 5086.9 |
| 1 | 高速 | 640.7 → 630.6 | 3844.0 → 3706.8 | 948.2 → 663.9 | 5806.0 → 3520.8 |
| 2 | 通常 | 1626.6 → 1484.5 | 10102.1 → 6106.5 | 1329.8 → 938.5 | 10136.8 → 5767.2 |
| 2 | 高速 | 635.9 → 625.6 | 3583.4 → 2730.7 | 917.8 → 695.8 | 6045.8 → 5350.6 |

高音域の中央値は通常版で16.8%と29.4%、高速版で30.0%と24.2%短縮。通常音域の通常版では1回目のp95が約2.2%延びた。

並行作業のある環境で測った経過時間には待機時間も入る。静かな環境での再測定と、異なる音域を混ぜた長時間の計測が残る。リアルタイム処理の期限は保証しない。

## 再現

MSVC x64 開発者コマンドプロンプトを使う。空の作業フォルダーに比較元の sdk/instrument-dsp を before、変更後の同フォルダーを after としてコピーする。現行の tools/audio_quality の .cpp と .py を作業フォルダー直下に置き、次を .cmd ファイルとして実行する。

```bat
@echo off
setlocal EnableDelayedExpansion
for %%m in (normal fast) do (
  if %%m==fast (set "flags=/DINSTRUMENT_KEYS_FAST_SINE") else (set "flags=")
  for %%v in (before after) do (
    cl /nologo /O2 /EHsc /std:c++17 !flags! /I%%v keys_load.cpp /Fe:%%v-%%m.exe || exit /b 1
    for %%x in (keys_jump keys_motion keys_sweep keys_crossing) do (
      cl /nologo /O2 /EHsc /std:c++17 !flags! /I%%v %%x.cpp /Fe:probe.exe || exit /b 1
      probe.exe %%x-%%v-%%m.bin || exit /b 1
    )
  )
  cl /nologo /O2 /EHsc /std:c++17 !flags! after\tests.cpp /Fe:tests.exe || exit /b 1
  tests.exe || exit /b 1
)
python compare_crossing.py || exit /b 1
python timing.py normal fast
python timing.py normal fast
```

### Machine-assisted notes

EN · With the third partial above the cutoff, Keys skips synthesis of the muted upper partials. All 550 captures per build matched the previous PCM. Timing is local to the Windows x64 test host.

ES · Cuando el tercer armónico alcanza el límite, Keys omite la síntesis de los armónicos superiores silenciados. Las 550 pruebas por versión conservaron el PCM anterior. Los tiempos corresponden al equipo Windows x64 de prueba.

中文 · 第三谐波达到截止频率时，Keys 跳过已静音的高次谐波合成。每个版本的 550 组 PCM 均与改动前逐字节一致。耗时仅代表本次 Windows x64 测试环境。
