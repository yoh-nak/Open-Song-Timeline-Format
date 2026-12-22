# Keys 0.27.0 · 2パートの鍵盤音源を鳴らす

[English](START.en.md) · [日本語](START.ja.md) · [Español](START.es.md) · [简体中文](START.zh.md)

[Windows x64 の安定範囲と移行手順](c-api/STABILITY.md#ja) · [C ABI 1 · DLLをビルドしてCからステレオブロックを処理する](c-api/README.md#ja) · [ostf_keys_process](c-api/ostf_keys.h)

Machine-assisted · [日本語 API](README.md) · [C++17](demo.cpp) · [MIT](LICENSE)

このフォルダーのコピーを作り、Visual Studio 2022 x64 開発者コマンドプロンプトで実行します。WAV と生成設定は上書きされます。keys.wav と sustain.wav でペダルによる余韻を聴き比べてください。

```bat
cl /nologo /EHsc /std:c++17 /W4 /O2 tests.cpp && tests.exe
cl /nologo /EHsc /std:c++17 /W4 /O2 demo.cpp && demo.exe
```

Cmaj7 → Am7 → Fmaj7 → G7 · 48 kHz · PCM16 · 10 s

3トラックを2パートに割り当て、各パートで最大16音を鳴らせます。設定の復元後に演奏イベントを再送してください。GM・GM2は未対応で、リアルタイム処理の期限は保証しません。

0.25.0-rc.1 では INSTRUMENT_KEYS_FAST_SINE を全翻訳単位で定義すると、各音の正弦と余弦から第 6 倍音までを計算します。既定は各倍音で std::sin を使います。丸め誤差が生じ得るため、実際のバッファ設定で出力と処理時間をご確認ください。DAW 対応や期限内の処理は保証しません。

[C++17](minimal_host.cpp) · [A/B](compare_render.cpp) · [Windows](HOST_REALTIME.ja.md)

```bat
cl /nologo /EHsc /std:c++17 /W4 /O2 /DINSTRUMENT_KEYS_FAST_SINE minimal_host.cpp && minimal_host.exe
```

## [StateTransfer](state_transfer.hpp) · KeysState 1

状態は形式、名前空間、ID、実装版を完全一致で照合し、一時音源から読み戻して確認します。ローカル識別子はアダプターで扱います。実時間の動作は別判定です。

48 kHz · 512 → 127 frames · max ≤ 1e-6 · RMS ≤ 1e-7

[API / 日本語](STATE_TRANSFER.ja.md) · [Save](save_host.cpp) · [Restore](restore_consumer.cpp) · [Verify](verify_handoff.py) · [KeysState](handoff/keys.state) · [MIDI](handoff/keys.events)
