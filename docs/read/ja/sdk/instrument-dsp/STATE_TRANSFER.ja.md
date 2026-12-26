# Keys 0.26.0-rc.1 · ホスト間の設定引き継ぎ

[![English](../../../../images/nav/lang-en.svg)](../../../en/sdk/instrument-dsp/STATE_TRANSFER.ja.md) [![日本語](../../../../images/nav/lang-ja.svg)](STATE_TRANSFER.ja.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/sdk/instrument-dsp/STATE_TRANSFER.ja.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/sdk/instrument-dsp/STATE_TRANSFER.ja.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../sdk/instrument-dsp/STATE_TRANSFER.ja.md)


[日本語 API](../../../../../sdk/instrument-dsp/README.md) · [English](../../../../../sdk/instrument-dsp/START.en.md) · [Español](../../../../../sdk/instrument-dsp/START.es.md) · [简体中文](../../../../../sdk/instrument-dsp/START.zh.md)

## 契約の範囲

[StateTransfer](../../../../../sdk/instrument-dsp/state_transfer.hpp) は C++17 ソース組み込み版の 2 パート鍵盤音源を、保存時の設定で曲頭から演奏するための独立した契約です。OSTF スコアの仕様、VST3、CLAP、AU のバイナリ状態には変更を加えません。フォーマットの異なる実装や同名のプラグインを同一視しません。

|識別項目|この版が受理する値|
|---|---|
|交換形式|KeysState 1のキー|
|実装形式 format|cpp17 ソース|
|名前空間 nameSpace|org.open-song-timeline-format の使い方|
|プラグイン ID pluginId|楽器。キー|
|実装版 version|0.26.0-rc.1の特長|
|保存設定|SharedKeys 1～4 の正規出力と 2 パートの再利用フラグ|

上記の名前空間はこのライブラリ内の論理名です。文字列は大文字小文字を区別して完全一致で照合します。パッチ版、正式版、別の RC への暗黙の移行は行いません。通常版と高速版は同じ保存表現を使います。計算の丸めまで一致する保証はありません。

保存側のスロット 17 は [WriterAdapter](../../../../../sdk/instrument-dsp/save_host.cpp)、受信側のセッション名 session/B は [ConsumerAdapter](../../../../../sdk/instrument-dsp/restore_consumer.cpp) だけが解決します。登録済みの実装から Identity を得ます。ファイル内の文字列をそのままインストール済みの証拠として渡したり、パスとしてロードしたりしないでください。受信側は未知の原本をそのまま保持し、代替音源を自動選択しません。

## バイト表現と互換条件

[状態例](../../../../../sdk/instrument-dsp/handoff/keys.state) は最大 2304 バイト、ASCII、LF、BOM なしです。先頭行は残り全バイトの CRC-32/ISO-HDLC を小文字 8 桁の 16 進数で表します。続く 5 行は上表の交換形式から実装版までを順番に記録します。次の 1 行はパート 0、1 の順に 0 または 1 を連結し、1 が発音枠再利用オンを意味します。残りは [SharedSetup](../../../../../sdk/instrument-dsp/shared_setup.hpp) の出力そのもので末尾 LF を含みます。CRC は偶発的な変更を検出するためのもので、送信者の認証には使えません。

経路、ADSR、フィルター、ベンド幅、ビブラート、受信チャンネル、ポルタメント、再利用設定を保存します。発音途中の位相、ペダルと押鍵、保留中のバンク、現在の CC 値、外部プリセットバンク、フィルターの履歴、再生位置は保存しません。演奏状態は初期化し、MIDI を先頭から送ります。レートとバッファ長は受信側が指定します。旧版の生の .setup は従来の API で読み、由来を確認したうえで明示的に再保存する必要があります。

## API と失敗時の扱い

```cpp
static Result StateTransfer::save(const SharedKeys& source, std::string& out);
static Result StateTransfer::restore(SharedKeys& live, double rate, std::string_view bytes,
                                     const Identity* installed, Confirm confirm = nullptr);
using Confirm = bool (*)(const SharedKeys&) noexcept;
```

prepare 済みの音源を停止または排他した制御スレッドで使用します。保存・復元は文字列を割り当て、メモリー不足時には例外が発生し得ます。オーディオコールバックでは実行しません。確認関数は一時インスタンスを読み取るだけにし、参照を保持しないでください。

```mermaid
flowchart LR
  A[原本とローカル登録情報] --> B[CRC・識別情報・版を照合]
  B --> C[別インスタンスに適用]
  C --> D[再保存した全バイトとホスト条件を照合]
  D -->|成功| E[切り替え]
  B -->|失敗| F[原本と現行音源を維持]
  C -->|失敗| F
  D -->|失敗| F
```

|結果|判断と処置|
|---|---|
|ツイート|保存成功、または確認後の切り替え成功|
|未準備|未準備の保存要求。出力先を維持|
|pluginMissing|ローカルの解決結果が nullptr|
|identityMismatch|形式、名前空間、ID のいずれかが異なる|
|versionMismatch|交換形式、実装版、SharedKeys 版が非対応|
|corruptState|サイズ、CRC、構造、フラグ、設定値などが不正|
|無効レート/無効ブロック|レートが 32000～192000 Hz 外、またはホスト例の長さが 1～512 外|
|applyFailed|有効な設定を対象レートで適用できない等|
|verificationFailed|適用後の再保存が原本と異なる、または追加のホスト確認が拒否|

原本のサイズと CRC を先に検査します。複数の原因があれば先に検出したものを返します。設定に変換可能でもバイト表現が変わる場合は切り替えません。失敗時は使用中の音源と再生中の音を維持します。

## 独立したオフライン試験

[保存ホスト](../../../../../sdk/instrument-dsp/save_host.cpp) はイベント時刻を絶対フレームで書き出し、通常版の renderStereo で 512 フレームずつ再生します。[別プロセス](../../../../../sdk/instrument-dsp/restore_consumer.cpp) は状態と [MIDI イベント列](../../../../../sdk/instrument-dsp/handoff/keys.events) だけを読み、高速版の renderCombined で 127 フレームずつ再生します。同じ DSP ソースを組み込んだ独立コンシューマーです。出力の比較は [Python スクリプト](../../../../../sdk/instrument-dsp/verify_handoff.py) が後で行います。

- KeysEvents 1 の先頭行は版、48000 Hz、72000 フレーム。続く 20 行は絶対フレーム、ゼロ始まりのトラック、MIDI 1.0 のステータスとデータ 2 バイトを十進で記した専用試験素材です。SMF ではありません。同位置ではトラック番号、同じトラックでは記載順です。
- 48 kHz、1.5 秒、左右交互 float32 little-endian、ヘッダーなし。長さは 576000 バイト。時間補正、音量補正なし。両側とも有限値、ピーク 0.01～1、各チャンネル最大絶対誤差 1e-6 以下かつ RMS 誤差 1e-7 以下を要求します。単位はフルスケール 1 です。
- Windows 11 x64 22621.4317、MSVC 2022 /O2、2026-12-20 の結果は両側とも最大誤差・RMS 誤差 0。ピーク 0.272948623。両ファイルの SHA-256 は `9afeb79270d927d68b0524fab4fab2f539535a566d970174e3c38dde79a2f376`。試聴用 WAV は比較後に PCM16 へ変換しています。

新しい作業コピーのルートで Visual Studio 2022 x64 開発者プロンプトと Python 3.10 以上を使います。出力は上書きされます。

```bat
mkdir producer
mkdir consumer
cl /nologo /EHsc /std:c++17 /W4 /O2 /Fe:producer\save_host.exe save_host.cpp
cl /nologo /EHsc /std:c++17 /W4 /O2 /DINSTRUMENT_KEYS_FAST_SINE /Fe:consumer\restore_consumer.exe restore_consumer.cpp
cd producer
save_host.exe
cd ..
copy /b producer\keys.state consumer\keys.state
copy /b producer\keys.events consumer\keys.events
cd consumer
restore_consumer.exe
cd ..
python verify_handoff.py
python check_rejections.py consumer\restore_consumer.exe
cl /nologo /EHsc /std:c++17 /W4 /O2 state_tests.cpp && state_tests.exe
```

保存側を実行せずに再生する場合は handoff の 2 ファイルを consumer にコピーします。[拒否試験](../../../../../sdk/instrument-dsp/check_rejections.py) は CRC を再計算した異常例も調べます。[状態試験](../../../../../sdk/instrument-dsp/state_tests.cpp) は失敗後の継続波形も照合します。

## リアルタイム試験は別判定

[KeysHost](../../../../../sdk/instrument-dsp/host_example.hpp) の Transfer::Result prepareState(int rate, std::size_t block, std::string_view bytes, const Transfer::Identity* installed, Transfer::Confirm confirm=nullptr) と Transfer::Result capture(std::string& bytes) const は制御スレッドで呼びます。start は準備時の状態に戻り、stop は即時消音します。停止中の演奏イベントは破棄し、停止中の capture は準備時の状態を返します。再生中に設定を変更した場合は停止前に排他して保存します。途中の再生位置には復帰しません。

```bat
cl /nologo /EHsc /std:c++17 /W4 /O2 host_controls.cpp && host_controls.exe
cl /nologo /EHsc /std:c++17 /W4 /O2 wasapi_host.cpp && wasapi_host.exe
wasapi_host.exe --starve
```

- [制御試験](../../../../../sdk/instrument-dsp/host_controls.cpp) で 48 / 96 / 192 kHz × 64 / 127 / 480 / 512 フレームの 12 条件が成功。押鍵、ペダル、再打鍵、停止中の無音、再開を確認しました。状態試験では未準備、不正な長さ、ブロック内の 63 番目、終端の拒否と無音、リセット後の設定復元を確認しました。
- [WASAPI](../../../../../sdk/instrument-dsp/wasapi_host.cpp) は専用の 4 トラック設定を保存・復元してから開始します。オフライン用の 3 トラック素材とは別です。上記 Windows 環境で 48 kHz・480 フレーム・容量 1440、共有モード、通常版、各 300 回。生成波形をメモリー上で検査し、機器への送出は消音。時間はイベント生成からインターリーブまでの経過時間、期限 10 ms、p99 は昇順 297 番目です。

|音数|試験|中央値 µs|p99 µs|最大 µs|超過|通知時キュー空|追加補充|
|---:|---|---:|---:|---:|---:|---:|---:|
|8|通常|837.90|6584.30|27609.70|1|0|1|
|32|通常|1307.20|5720.60|11274.80|1|0|0|
|8|意図的な供給停止|531.25|1898.70|7221.90|0|1|2|
|32|意図的な供給停止|1541.45|10469.10|16239.00|4|1|5|

--starve は 100 ブロック供給後の通知待ち直前に約 90 ms 供給を休みます。この待機は処理時間に含めません。両条件でキュー空を検出し、再補充後に残量が正に戻りました。欠落した音声の復元、聴感上の音切れの有無、商用 DAW・他 OS での適合は未確認です。通常処理でも期限超過が残っています。
