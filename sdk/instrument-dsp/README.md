# Instrument DSP · Keys 0.27.0

[0.28.0-rc.7 · CC66 · CLAP and C11 synth preview · Pitch Bend · CC72/74 · C11 / 16 MIDI channels / saw, FM, wavetable, plucked string](plugin/README.md)

[C ABI 1 · Windows DLL / C11 ホスト](c-api/README.md) · [ostf_keys.h](c-api/ostf_keys.h) · [host.c](c-api/host.c)

[Windows x64 の C ABI 1 と保存状態の互換保証](c-api/STABILITY.md#ja)を定めました。既存のC++17音源とKeysStateの識別版は0.26.0-rc.1のままです。

[English](START.en.md) · [日本語](START.ja.md) · [Español](START.es.md) · [简体中文](START.zh.md)

[ホスト間の状態引き継ぎ契約と再現手順](STATE_TRANSFER.ja.md) · [状態](handoff/keys.state) · [MIDI イベント](handoff/keys.events)

独立した C++17 の鍵盤音源。標準ライブラリだけで動作し、OSTF 文書やホストを必要としません。
[デモ](demo.cpp) は Cmaj7 → Am7 → Fmaj7 → G7 に旋律を重ねます。
最後の音の後に余韻と無音を含みます。

```mermaid
flowchart LR
    A[鍵番号・強さ・明るさ] --> B[最大6本の正弦波]
    B --> C[倍音ごとに異なる減衰]
    C --> D[既定の音量変化または ADSR]
    D --> E[最大16音の加算]
    E --> F[パート用フィルター]
```

## 再現手順

Visual Studio 2022 x64 開発者コマンドプロンプトで、soft-keys.setup があるフォルダーのコピーから実行します。デモは ensemble.generated.setup、pitch.generated.setup、channels.generated.setup、glide.generated.setup と WAV を上書きします。

```bat
cl /nologo /EHsc /std:c++17 /W4 /O2 tests.cpp && tests.exe
cl /nologo /EHsc /std:c++17 /W4 /O2 demo.cpp && demo.exe
```

keys.wav（ペダルなし）と sustain.wav（各小節の終わりで踏み替え）はともに 48 kHz、モノラル、PCM16、10 秒です。

## 組み込み例

```cpp
#include "keys.hpp"

bool play_a(float* mono) { // 48,000 samples
    instrument::Keys keys;
    return keys.prepare(48000) && keys.start(0, 69, .8, .9)
        && keys.render(mono, 12000) && keys.stop(0)
        && keys.render(mono + 12000, 36000);
}
```

[Keys](keys.hpp) は同一スレッドから操作します。イベントの位置で render を分割します。

| 操作 | 意味と失敗条件 |
|---|---|
| bool prepare(double hz) | 32000～192000 Hz で初期化。範囲外は状態を保持して false |
| bool start(size_t slot, int key, double velocity, double brightness) | 空き枠 0～15 に MIDI 鍵番号 0～127 を指定。強さは (0,1]、明るさは [0,1]。未初期化、使用中、無効値は false |
| bool stop(size_t slot) | 離鍵し、ペダルが上がっていれば既定では時定数 55 ms で減衰。範囲外・空き枠は false。余韻中は再利用不可 |
| bool render(float* out, size_t frames) | 指定サンプル数を上書き。未初期化・null は false。混合値は ±1 を超え得るため出力先でゲインを調整 |
| void reset() | 全音を直ちに消音し、ペダルを解除。サンプルレートを維持 |

A4 = 440 Hz の十二平均律。倍音次数 n の減衰時定数は 1.65/n² 秒。
基本波は強さに比例し、上の倍音は強さの二乗と明るさに比例します。
サンプルレートの 48% 以上の成分を省きます。ハーフペダル、共鳴モデル、プラグイン出力は未実装です。

## ペダルを使った演奏

[デモ](demo.cpp) では和音に ID 0～3、旋律に ID 4 を使います。最初の小節の最後（1.875～2 秒）で旋律から指を離した後の響きを聴き比べてください。

| 操作 | 動作 |
|---|---|
| bool noteOn(std::uint32_t id, int key, double velocity, double brightness) | 番号の小さい空き枠から発音。start と同じ入力条件に加え、押鍵中の ID 重複と満席は false。既存音は維持 |
| bool noteOff(std::uint32_t id) | 対応する鍵を離す。押鍵中でない ID は false。離鍵後は同じ ID を次の打鍵に使用可能 |
| void setSustain(bool down) | true の間に離した音は自然減衰を続ける。false で保留音だけリリース。すでにリリース中の音には影響しない |

同じ高さを同時に弾く場合は別の ID を使います。16 枠は手動指定と自動割り当てで共有し、ペダル保持中とリリース中も消音まで占有します。手動の stop にもペダルが効きます。自然減衰で消音した音の ID は失効します。prepare 成功時と reset で全 ID が失効します。

## 音の立ち上がりと余韻を変える

[デモ](demo.cpp) は同じ演奏をペダルなしでさらに2通り出力します。単位は持続レベル以外すべて ms です。

| WAV | Attack | Decay | Sustain | Release |
|---|---:|---:|---:|---:|
| pluck.wav（短く弾む音） | 2 | 140 | 0.13 | 75 |
| swell.wav（徐々に膨らむ音） | 240 | 320 | 0.80 | 780 |

```cpp
instrument::Keys keys;
keys.prepare(48000);
keys.setAdsr({240, 320, .8, 780});
keys.noteOn(1, 69, .8, .9);
// render で押鍵中の音を出力した後に noteOff(1) を呼び、余韻も出力する。
```

- bool setAdsr(instrument::Adsr value) noexcept は次の打鍵から適用します。[Adsr](envelope.hpp) の attackMs、decayMs、releaseMs は各 0～30000、sustain は 0～1。範囲外や非有限値なら false を返し、設定を維持します。
- void useDefaultEnvelope() noexcept で次の打鍵から従来の音に戻ります。prepare と reset は音色設定を維持します。既存コードに変更は不要です。
- 各時間は最も近いサンプル数に丸めます。音量は直線的に 0 → 1 → 持続レベルと移り、離鍵時点の値から 0 に戻ります。ペダル保持中は離鍵を保留します。倍音自体の自然減衰は続きます。
- 0 サンプルの区間は即時に終わります。Release が 0 の場合はクリックが生じ得ます。持続レベルが 0 なら減衰完了時に枠を解放します。Attack、Decay、Sustain がすべて 0 の場合は無音で直ちに終了します。

## 音域を選んで響きを調整する

[フィルター](filter.hpp) は Keys ごとに 1 個あり、全発音を加算した後のモノラル信号に適用します。既定はバイパスです。[デモ](demo.cpp) の keys.wav と同じ演奏を、音量補正なしで比較できます。

| 出力 | FilterMode | 周波数 | Q | 用途 |
|---|---|---:|---:|---|
| warm.wav | lowPass | 600 Hz | 0.8 | 高い倍音を抑える |
| focus.wav | bandPass | 850 Hz | 1.5 | 中域を残す |
| bright.wav | highPass | 550 Hz | 0.8 | 低域を抜く |

```cpp
instrument::Keys keys;
keys.prepare(48000);
keys.setFilter({instrument::FilterMode::lowPass, 600, .8});
// ここで noteOn、render、noteOff と余韻の render を実行
keys.setFilter({}); // バイパスに戻す
```

bool setFilter(instrument::FilterSettings settings) noexcept は prepare 成功後に呼びます。frequencyHz は 20 Hz～サンプルレートの 45%、q は 0.25～12。既定値は 1000 Hz、Q ≈ 0.7071。bypass では数値を無視します。未準備・無効なモード・範囲外は false を返し、直前の設定と処理状態を維持します。

設定成功時と reset でフィルターの残響を消去します。切り替え時の補間はないため、無音時に設定してください。prepare は設定を維持し、新レートで周波数が上限を超えると状態を保って失敗します。その場合は先にバイパスへ戻します。共振で振幅が 1 を超える場合があるため、出力ゲインに余裕を持たせてください。

## 1 台の音源で右手・左手・ベースを鳴らす

[SharedKeys](shared_keys.hpp) は 2 個の Keys を持ちます。[デモ](demo.cpp) の ensemble() は右手と左手を同じ鍵盤に送り、別のパートに短い ADSR と 340 Hz のローパスを設定して低音を作ります。3 ファイルは同時に書き出す同一演奏のモノラル信号です。

```mermaid
flowchart LR
    R[0 右手] --> P[パート 0 鍵盤]
    L[1 左手] --> P
    B[2 ベース] --> Q[パート 1 低音]
    P --> K[piano-part.wav]
    Q --> V[bass-part.wav]
    P --> M[ensemble.wav]
    Q --> M
```

```cpp
#include "shared_keys.hpp"
bool firstBlock(instrument::SharedKeys& synth, instrument::SharedKeys::Block& out) {
    using S = instrument::SharedKeys;
    const std::size_t routes[] = {0, 0, 1};
    if (!synth.prepare(48000, routes, 3)) return false;
    const S::Event notes[] = {
        {0, 0, S::Action::on, 0, 72, .7, .9},
        {0, 1, S::Action::on, 0, 60, .5, .6},
        {0, 2, S::Action::on, 0, 36, .8, .5}
    };
    return synth.render(out, 512, notes, 3) == S::Result::ok;
}
```

次のブロックでは prepare を繰り返さず render を呼びます。全操作を同一スレッドで直列に実行します。

| 操作 | 契約 |
|---|---|
| bool prepare(double rate, const std::size_t* routes, std::size_t count) | 1～16 トラック。配列の添字がトラック番号、値は 0 または 1。経路をコピーして両パートを初期化。無効な経路・レート・フィルター条件では false で現状維持 |
| bool setAdsr(std::size_t part, Adsr value) | 指定パートの次の打鍵から適用。対象外・不正値は false |
| bool setFilter(std::size_t part, FilterSettings value) | 指定パートだけを設定。prepare 前、対象外、不正値は false |
| void reset() | 全消音。経路・音色設定を保持 |
| Result render(Block& out, std::size_t frames, const Event* events = nullptr, std::size_t count = 0) | 1～512 フレーム、最大 64 イベント。成功時に mix と part[0]、part[1] の先頭 frames サンプルを使用。mix は単純和で、個別出力との二重加算に注意 |

Event の順序は frame、track、action、id、key、velocity、brightness。frame はブロック先頭を 0 とし、終端のイベントは次ブロックの 0 に送ります。同じ位置ではトラック番号順、同一トラックでは入力順です。on と off はトラック内の 16 ビット ID を共有します。消音後などに対応する鍵がない off は無視します。pedalDown と pedalUp は同じパートの全トラックに効きます。

Result は ok、invalidBlock（未準備・容量・配列指定）、invalidEvent（位置・経路・操作）、noteRejected（打鍵値・ID 重複・各パート 16 音の枠不足）。失敗時は出力も音源状態も更新しません。固定長の一時領域に状態と音声を複製するため、小さいブロックでの負荷は要測定です。

既存の Keys はそのまま利用できます。[共有音源の計画](MULTITIMBRAL_PLAN.ja.md) にある GM・GM2は未実装です。

## トラックの接続と音色を保存する

[SharedSetup](shared_setup.hpp) を使うと、鍵盤の両手とベースを別々に設定した状態でセッションを開き直せます。[デモ](demo.cpp) は ensemble.generated.setup に保存し、新しい音源で読み戻した結果を ensemble.wav、piano-part.wav、bass-part.wav に出力します。[soft-keys.setup](soft-keys.setup) では鍵盤の立ち上がりを 65 ms に延ばし、同じ演奏を soft-ensemble.wav に出力します。

```cpp
#include "shared_setup.hpp"
bool reopen(const instrument::SharedKeys& source, instrument::SharedKeys& target) {
    using Setup = instrument::SharedSetup;
    std::string text;
    if (Setup::encode(source, text) != Setup::Status::ok) return false;
    return Setup::restore(target, 48000, text) == Setup::Status::ok;
}
```

- static Status encode(const SharedKeys& rack, std::string& out) は準備済みの音源から設定を取り出します。未準備なら unprepared で out を保持します。文字列の確保に伴う例外は呼び出し側で扱います。
- static Status restore(SharedKeys& rack, double rate, std::string_view text) noexcept は呼び出し側が指定したレートで両パートを初期化します。成功時は ok で無音から開始します。演奏イベント、押鍵、ペダル、フィルターの残響、再生位置は含みません。演奏の再現には同じイベント列が必要です。
- 失敗時は経路も再生中の音も変更しません。tooLarge は 2048 バイト超過、unsupportedVersion は未知の版、malformed は不正構文や余分な入力、invalidRoute、invalidRate、invalidEnvelope、invalidFilter は各設定の不備です。高いカットオフを低いレートで再現できない場合も invalidFilter になります。
- 保存と復元は音声処理を停止した状態で実行します。ファイル入出力はアプリ側で行います。既存の Keys と SharedKeys の利用に移行作業はありません。

### SharedKeys 1 の形式

```text
SharedKeys 1
routes 3 0 0 1
part default bypass
part adsr 4 160 0.55 90 lowPass 340 0.85
```

ASCII の空白、タブ、CR、LF で区切ります。routes の直後はトラック数とその数だけのパート番号で、トラック順が ID になります。part は 0、1 の順に必ず 2 件。default または adsr と A・D・S・R の 4 値に続けて、bypass または lowPass、bandPass、highPass のいずれかと周波数・Q を記します。各値の単位と範囲は上記の音源設定に従います。小数点はピリオドです。独自の設定形式で、OSTF 文書や GM 音色バンクとの互換性はありません。

## 共有パートの音色を小節ごとに切り替える

[デモ](demo.cpp) の programs.wav と ensemble.wav は同じ打鍵を使います。右手トラックが選んだ音色は左手にも適用され、ベースは別のパートで鳴り続けます。8 秒以降は余韻と無音です。

| 開始 | バンク / 音色 | 鍵盤の設定 |
|---|---|---|
| 0 秒 | 0 / 0 | 既定の鍵盤 |
| 2 秒 | 0 / 1 | 短い減衰と 360 Hz ハイパス |
| 4 秒 | 1 / 0 | 190 ms の立ち上がりと 950 Hz ローパス |
| 6 秒 | 1 / 1 | 1100 Hz バンドパス |

```cpp
#include "shared_keys.hpp"
bool phrase(instrument::SharedKeys& rack, instrument::SharedKeys::Block& block) {
    using S = instrument::SharedKeys;
    using Bank = instrument::PresetBank;
    Bank bank;
    const std::size_t routes[] = {0,0,1};
    if (!rack.prepare(48000,routes,3)) return false;
    const instrument::Preset patch{instrument::Adsr{2,110,.12,60},
                                   {instrument::FilterMode::highPass,360,.8}};
    if (bank.store({0,1},patch) != Bank::Status::ok) return false;
    const S::Event events[] = {
        S::Event::select(73,0,{0,1}),
        {73,1,S::Action::on,0,60},
        {73,2,S::Action::on,0,36}
    };
    return rack.renderWithBank(block,512,bank,events,3) == S::Result::ok;
}
```

### 登録と選択の契約

[PresetBank](preset_bank.hpp) は全バンク合計で最大 128 件。Program は bank（0～16383）と number（0～127）の組で、いずれも 0 始まりです。Preset は任意の ADSR、フィルター設定、任意のポルタメント設定を持ちます。空の Preset は既定の音量変化とバイパスを選びます。

- Status store(Program address, Preset preset) は同じ番号を上書きします。ok、invalidAddress、invalidPreset、full のいずれかを返します。満杯でも登録済みの番号は更新できます。失敗時は既存の登録を維持します。フィルターは 192 kHz で登録可否を判定し、選択時に再生レートで再検証します。
- const Preset* find(Program address) const は登録を参照し、該当なしなら nullptr を返します。参照先はバンクが所有します。バンクは演奏処理前に用意し、参照中の変更は避けます。
- SharedKeys の Result selectProgram(std::size_t part, const PresetBank& bank, Program program) は直接パート番号で即時選択します。未準備と対象外のパートは invalidBlock です。
- static Event Event::select(std::size_t frame, std::size_t track, Program program) はトラック経由の選択イベントを作ります。Result renderWithBank(Block& out, std::size_t frames, const PresetBank& bank, const Event* events, std::size_t count) に渡します。時刻、トラック番号、入力順で処理するため、同じトラックの同時打鍵に反映する場合は選択を先に置きます。
- 番号の範囲外は invalidEvent、未登録または通常の render に選択を渡した場合は missingProgram、現在のレートで使えない設定は incompatibleProgram です。失敗したブロックの音源状態と出力は更新されません。

ADSR は次の打鍵から有効です。フィルターは選択時に内部状態を初期化し、発音中の音も含むパート全体に直ちに作用します。補間はなくクリックが生じ得ます。音の切れ目での変更を推奨します。ルーティング、押鍵、ペダルは維持します。

既存の render と SharedKeys 1 のファイルは引き続き利用できます。SharedSetup は選択結果の設定値を保存します。バンク一覧、番号、切り替え履歴は保存しません。演奏を再現するにはバンクとイベント列を別途保持します。Event の構造が変わったので利用側は再ビルドしてください。GM 音色の割り当ては未実装です。

## MIDI 1.0 で音色を選ぶ

[デモ](demo.cpp) の midi-duet.wav は programs.wav と同じ鍵盤を使います。2 秒でベースにバンク 128 を指定し、4 秒でプログラム 7 を選んで短い音に変えます。冒頭 4 秒は両ファイルで共通です。番号はこのデモ独自のものです。

[SharedKeys](shared_keys.hpp) にはステータス付きの完全なメッセージを 1 件ずつ渡します。下の例はあらかじめバンク 128 に登録したベース音色を選びます。トラック 2 がパート 1 に接続済みで、既定チャンネルを使う場合です。

```cpp
using S = instrument::SharedKeys;
const S::Event events[] = {
    S::Event::midi(0, 2, {0xb1, 0, 1}),
    S::Event::midi(0, 2, {0xb1, 32, 0}),
    S::Event::midi(73, 2, {0xc1, 7}),
    {73, 2, S::Action::on, 0, 36}
};
auto result = rack.renderWithBank(block, 512, bank, events, 4);
```

- bool setMidiChannels(int first, int second) noexcept はパート 0 と 1 に異なる受信チャンネルを割り当てます。0～15 が表示上の 1～16 に対応し、既定は 0 と 1。範囲外・重複なら false で現状維持。トラックの接続先は prepare の経路表で決まり、同じパートのトラックはチャンネルとバンク指定を共有します。
- static Event Event::midi(std::size_t frame, std::size_t track, std::initializer_list<std::uint8_t> message) noexcept はバイト列をコピーし、処理時に検証します。[Control Change 表](https://midi.org/midi-1-0-control-change-messages) の CC0 を上位、CC32 を下位として保持し、[Program Change](https://midi.org/summary-of-midi-1-0-messages) でバンク番号 128 × 上位 + 下位とプログラム番号を使います。両方の初期値は 0。片方だけ届いた場合は他方を保持し、選択後も次の変更まで値を維持する設計です。
- CC のみなら render でも処理できます。Program Change には renderWithBank が必要です。同時刻の順序は従来どおりトラック番号、入力順です。CC の受信だけでは音色は変わりません。
- メッセージの長さやデータ範囲の不正は invalidEvent、対象外の操作は unsupportedMidi、経路と受信チャンネルの不一致は channelMismatch です。バンクがない場合や未登録番号は missingProgram。失敗時はブロック全体の出力、音源、保留中のバンク指定を維持します。
- reset、prepare 成功、setMidiChannels 成功で両パートのバンク指定を 0 に戻します。reset と prepare は受信チャンネルを保持します。SharedSetup は選択後の音色値と受信チャンネルを記録します。復元時は保存したチャンネルとバンク 0 で開始します。

打鍵・離鍵とペダルには下記の MIDI メッセージも使えます。MIDI ファイル、機器接続、ランニングステータス、SysEx、GM・GM2 の音色割り当ては対象外です。

## MIDI 1.0 の打鍵とペダルで演奏する

[デモ](demo.cpp) の midiPerformance() は右手、左手、ベースの演奏を MIDI イベントで組み立てます。midi-dry.wav と midi-pedal.wav の違いは鍵盤の CC64 だけです。左手の分散和音が重なる様子を比較できます。両方で鍵盤のリリースを 200 ms に設定しています。

```cpp
#include "shared_keys.hpp"
bool playNotes(instrument::SharedKeys& rack, instrument::SharedKeys::Block& out) {
    using E = instrument::SharedKeys::Event;
    const std::size_t routes[] = {0,0,1};
    if (!rack.prepare(48000,routes,3)) return false;
    const E notes[] = {
        E::midi(0,0,{0xb0,64,127}),
        E::midi(0,1,{0x90,60,96}),
        E::midi(120,1,{0x80,60,0}),
        E::midi(400,0,{0xb0,64,0})
    };
    return rack.render(out,512,notes,4) == instrument::SharedKeys::Result::ok;
}
```

後続のブロックは prepare を繰り返さず render で余韻を出力します。各メッセージは 3 バイトです。下表の n はチャンネル 0～15 を表します。

| ステータス | データ 1 | データ 2 | 動作 |
|---|---|---|---|
| 0x9n | 鍵番号 0～127 | 1～127 | 強さを 127 で割り、明るさ 1 で発音 |
| 0x9n | 鍵番号 | 0 | Note Off と同じ離鍵 |
| 0x8n | 鍵番号 | 0～127 | 離鍵。離鍵速度は音に反映しない |
| 0xBn | 64 | 0～63 / 64～127 | 同じパートのペダルを解除 / 保持 |

メッセージは [MIDI Association の一覧](https://midi.org/summary-of-midi-1-0-messages) と [CC64 の定義](https://midi.org/midi-1-0-control-change-messages) を参照してください。

- 同じパート内でも MIDI の押鍵はトラックと鍵番号ごとに区別します。同音が重なる場合はこの SDK の方針として先に押した鍵から離します。自然減衰後も離鍵まで順番を保持し、対応のない離鍵は無視します。SDK の ID 付き打鍵と MIDI 打鍵は別々に離鍵します。ペダル状態は共通です。
- 通常の発音枠は各パート 16 音まで（setReleaseReuse 有効時は別に最大 4 音のフェード）、離鍵待ちの MIDI 打鍵は各パート 64 件までです。超過は noteRejected となり、ブロック全体を元に戻します。離鍵が欠落したときは reset で全消音と押鍵記録のクリアができます。
- setMidiChannels は変更対象に MIDI 押鍵またはペダル保持が残る場合、false で現状を維持します。先に元のチャンネルで離鍵・ペダル解除してください。prepare 成功または reset で記録は消去されます。SharedSetup に演奏途中の押鍵は含めません。
- 従来 unsupportedMidi だった上記メッセージは処理対象になりました。アプリ側で同じ操作を SDK イベントにも変換している場合は二重入力を避けてください。クラスのサイズ変更に伴い利用側の再ビルドが必要です。

## パートの音量とフレーズの強弱を調整する

[デモ](demo.cpp) の midi-expression.wav と midi-pedal.wav は打鍵とペダルが共通です。前者では右手から鍵盤の基準音量を 112 に設定し、左手から 20 ms ごとに強弱を送ります。最初の 4 秒で 20 から 127 に上げ、次の 4 秒で 20 に戻します。左右の手は一緒に変化し、別パートのベースは一定の設定で演奏します。

```cpp
// 準備済みの rack で左右の手がトラック 0 と 1、受信チャンネルが 0 の場合
using E = instrument::SharedKeys::Event;
const E levels[] = {
    E::midi(0, 0, {0xb0, 7, 112}),
    E::midi(96, 1, {0xb0, 11, 64})
};
auto status = rack.render(block, 512, levels, 2);
```

[CC7 Channel Volume と CC11 Expression Controller](https://midi.org/midi-1-0-control-change-messages) は各 0～127 の 7 ビット入力に対応します。CC39・CC43 の下位ビットは未対応です。以下はこの SDK の音量設計です。

- 初期値は両方 127 です。目標振幅倍率は (CC7 × CC11) / 16129 で、どちらかが 0 なら音量はゼロになります。音量を下げても発音と離鍵処理は続きます。
- [SharedKeys](shared_keys.hpp) はフィルターの後、パートを混ぜる前に倍率を適用します。SDK の打鍵と MIDI の打鍵、ペダルの余韻を含む個別出力とミックスの両方に反映されます。
- イベント位置から 5 ms 分のサンプル数（四捨五入）で直線的に移行します。48 kHz なら最初のサンプルで 1/240 進み、240 番目で目標に達します。途中の変更は直前の倍率から開始し、同じ目標の再送では延長しません。
- 音色変更と受信チャンネル再設定ではパートの音量を保持します。reset、prepare 成功、SharedSetup 復元時は両方 127 に戻ります。設定ファイルには保存しないため再演奏時には CC も再送してください。
- 従来 unsupportedMidi だった CC7・CC11 を処理します。既存の呼び出しはそのまま利用できますが、クラスのサイズ変更に伴い再ビルドしてください。ホスト側との二重適用に注意してください。不正な値・経路でブロックが失敗した場合は移行途中の倍率も維持します。

## ステレオで鍵盤だけを左右に動かす

[デモ](demo.cpp) の midi-pan.wav は 48 kHz、ステレオ PCM16、10 秒です。鍵盤は冒頭で左へ移り、2～6 秒で右へ移動し、7 秒で中央に戻ります。ベースは中央です。同じ演奏のモノラル版は midi-pedal.wav です。

```cpp
#include "shared_keys.hpp"
bool stereoPhrase(instrument::SharedKeys& rack, instrument::SharedKeys::StereoBlock& out) {
    using S = instrument::SharedKeys;
    const std::size_t routes[] = {0,0,1};
    if (!rack.prepare(48000,routes,3)) return false;
    const S::Event events[] = {
        S::Event::midi(0,0,{0xb0,10,0}),
        S::Event::midi(0,1,{0x90,60,96}),
        S::Event::midi(0,2,{0x91,36,80})
    };
    return rack.renderStereo(out,512,events,3) == S::Result::ok;
}
```

[SharedKeys](shared_keys.hpp) は 1 回の呼び出しでミックスと 2 パート分を出力します。out.mix.left、out.mix.right、out.part[p].left、out.part[p].right の先頭 frames 個が各チャンネルの Float32 サンプルです。次のブロックは再初期化せずに処理します。

- Result renderStereo(StereoBlock& out, std::size_t frames, const Event* events = nullptr, std::size_t count = 0) noexcept
- Result renderStereoWithBank(StereoBlock& out, std::size_t frames, const PresetBank& bank, const Event* events, std::size_t count) noexcept

ブロック長、イベント順、エラーは render と renderWithBank に準じます。失敗時は定位の移行状態と出力を含めて更新しません。旧 API はモノラルのまま利用できます。各呼び出しで時間が進むため、同一区間を二度処理しないでください。クラスのサイズ変更に伴い再ビルドが必要です。

[CC10 Pan](https://midi.org/midi-1-0-control-change-messages) の 7 ビット値を受信します。CC42 は未対応です。以下は SDK の設計です。

- 0 は左端、64 は中央、127 は右端。各パートの CC7・CC11 適用後に左右へ配分します。中央では左右とも約 0.7071 倍、端では片側だけが 1 倍です。角度を 5 ms で直線補間し、左右のゲインの二乗和を 1 に保ちます。
- 同じパートの全トラックが定位を共有します。モノラルの render でも CC10 を処理し、音量は変えずに定位の時間を進めます。音色変更と受信チャンネルの再設定では維持し、reset、prepare 成功、SharedSetup 復元時には中央に戻ります。設定ファイルには保存しません。

## 発音中の音の高さを Pitch Bend で変える

[デモ](demo.cpp) の pitch-straight.wav と pitch-bend.wav は同じ旋律とベースを使います。後者では 1 秒ごとに打鍵し、打鍵の 0.2 秒後から 0.45 秒後にかけて旋律を 2 半音曲げ、0.7 秒後に元の高さに戻します。上向きと下向きを交互に試せます。ベースは別パートです。

```cpp
#include "shared_keys.hpp"
bool bendPhrase(instrument::SharedKeys& rack, instrument::SharedKeys::Block& out) {
    using E = instrument::SharedKeys::Event;
    const std::size_t routes[] = {0,0,1};
    if (!rack.prepare(48000,routes,3)) return false;
    const E events[] = {
        E::midi(0,1,{0x90,69,100}),
        E::midi(240,0,{0xe0,127,127})
    };
    return rack.render(out,512,events,2) == instrument::SharedKeys::Result::ok;
}
```

- [Keys](keys.hpp) の bool setPitchBend(int value) noexcept は 0～16383 を受け付け、範囲外は false で現状を維持します。prepare 成功後に指定してください。中央 8192 から下側は 8192 段階、上側は 8191 段階で両端が設定幅に対応します。既定は ±2 半音で、RPN 0 で変更できます。
- [SharedKeys](shared_keys.hpp) は [MIDI 1.0 Pitch Bend Change](https://midi.org/summary-of-midi-1-0-messages) の 0xEn、下位 7 ビット、上位 7 ビットを受け付けます。中央は 00 40、上限は 7F 7F、下限は 00 00（16 進）。不正な長さやデータは invalidEvent、異なるチャンネルは channelMismatch です。
- 同じパートの全トラック、SDK 打鍵、ペダル保持音、離鍵後の余韻と次の打鍵に適用します。指定したフレームから位相の進み方を変更します。音色変更時は維持し、reset、prepare 成功、SharedSetup 復元時には中央に戻ります。設定ファイルには記録しません。
- 値の補間は行いません。滑らかに動かすにはデモのように中間値を送ります。サンプルレートの 48% 以上になる倍音は位相と減衰を進めながら出力を止めます。開発版では第2～第6倍音をサンプルレートの46%から48%まで滑らかに減衰させます。減衰区間の中央60%は直線で、両端では傾きを滑らかに変えます。48%以上から46%以下へ直接戻った倍音は[16フレームかけて復帰](../../tools/audio_quality/JUMP.md)します。[ベンドとビブラートの測定](../../tools/audio_quality/KEYS.md)・[高音域の処理時間と出力比較](../../tools/audio_quality/LOAD.md)
- 以前 unsupportedMidi だった 0xEn を処理します。アプリ側で同じベンドを重ねて適用しないようにしてください。クラスのサイズ変更に伴い再ビルドが必要です。

## CC1 で旋律にビブラートを加える

[デモ](demo.cpp) の pitch-straight.wav、vibrato.wav、bend-vibrato.wav を聴き比べてください。各音の打鍵から約 0.2 秒後より CC1 を 0 から 120 まで上げ、0.5 秒後に約 ±52 セントに達します。速さは 5.5 Hz です。ベースは別パートで音程を保ちます。

```cpp
#include "shared_keys.hpp"
bool vibratoPhrase(instrument::SharedKeys& rack, instrument::SharedKeys::Block& out) {
    using E = instrument::SharedKeys::Event;
    const std::size_t routes[] = {0,0,1};
    if (!rack.prepare(48000,routes,3) || !rack.setVibrato(0,5.5,55)) return false;
    const E events[] = {E::midi(0,1,{0x90,69,104}), E::midi(0,0,{0xb0,1,120})};
    return rack.render(out,512,events,2) == instrument::SharedKeys::Result::ok;
}
```

続きは同じ音源で render を繰り返します。上の設定では約 8700 フレームで 1 周期です。音を止めるときはトラック 1 に Note Off を送ります。

- [Keys](keys.hpp) の bool setVibrato(double hz, double depthCents) noexcept と [SharedKeys](shared_keys.hpp) の bool setVibrato(std::size_t part, double hz, double depthCents) noexcept で正弦波 LFO の速さ（0.1～12 Hz）と最大の片振幅（0～100 セント）を指定します。既定は 5 Hz と 50 セントです。prepare 前にも設定できます。無効な値や対象外のパートは false で状態を維持します。
- Keys の bool setModulation(int value) noexcept は prepare 後に 0～127 を指定します。未準備または範囲外なら false。SharedKeys では [CC1 Modulation Wheel](https://midi.org/midi-1-0-control-change-messages) を送ります。CC33 の下位ビットは未対応です。
- 本 SDK では最大深さ × CC1 / 127 を片振幅とし、変化を 5 ms で線形補間します。100 セントが 1 半音です。初期値 0 ではビブラートはかかりません。Pitch Bend で変えた音高を中心に揺れます。
- パートごとに LFO が 1 個あり、同じパート内の押鍵、ペダル保持音、余韻は同じ位相で揺れます。無音時も render で位相が進み、打鍵や速さの変更では初期化しません。reset と prepare 成功時に速さ・最大深さを保持して位相と CC1 をゼロに戻します。
- SharedSetup は速さと最大深さを保存します。PresetBank には含みません。復元後は演奏イベントとして CC1 を再送してください。旧版で unsupportedMidi だった CC1 を処理するため外部での二重適用を避け、クラスサイズの変更に合わせて再ビルドしてください。

## RPN 0 でパート別にベンド幅を設定する

[デモ](demo.cpp) の bend-range.wav は bend-vibrato.wav と同じ旋律、ベンド操作、ビブラートを使います。旋律の幅だけを 0、2、4、6 秒で順に ±2、±5、±7、±12 半音に変更します。最後の 2 秒は余韻と無音です。

```cpp
// 準備済みの SharedKeys でトラック 0 の受信チャンネルが 0 の場合
using E = instrument::SharedKeys::Event;
const E range[] = {
    E::midi(0,0,{0xb0,101,0}), E::midi(0,0,{0xb0,100,0}),
    E::midi(0,0,{0xb0,6,12}), E::midi(0,0,{0xb0,38,50}),
    E::midi(0,0,{0xb0,101,127}), E::midi(0,0,{0xb0,100,127})
};
auto status = rack.render(block,512,range,6);
```

- [Keys](keys.hpp) の bool setPitchBendRange(int semitones, int fineCents = 0) noexcept は prepare 後に使用します。半音は 0～127、セントは本 SDK では 0～99 です。範囲外なら false で現状維持。進行中のベンドにも直ちに反映し、位相を保ちます。
- [SharedKeys](shared_keys.hpp) は [MIDI Association の RPN 表](https://midi.org/midi-1-0-control-change-messages) に沿って CC101 と CC100 で 0、0 を選び、CC6 で半音、CC38 でセントを設定します。各変更はもう一方の値を維持します。整数幅に戻すときは CC38 にも 0 を送ってください。CC38 の 100～127 は invalidEvent です。
- RPN 選択はパート内で共有し、ブロックをまたいで維持します。初期状態と CC101、CC100 が両方 127 のときは Data Entry を無視します。CC99 または CC98 は RPN を解除します。NRPN や他の RPN への Data Entry、CC96・97 は unsupportedMidi です。失敗時はブロック開始時点の状態を維持します。
- 受信チャンネルの再設定で RPN 選択は解除され、幅は維持されます。reset、prepare 成功で幅は ±2 半音、ホイールは中央に戻ります。SharedSetup の復元時は保存した幅と中央のホイールで始まります。音色変更では維持します。
- 大きな上昇で基本波まで出力上限に達すると無音になります。ビブラートは設定したベンド幅とは別に加算されます。従来の直接指定と二重に変更しないようにし、クラスサイズ変更に合わせて再ビルドしてください。

## パート別のベンド幅とビブラートを保存する

[デモ](demo.cpp) では旋律に ±3 半音 50 セント、6.25 Hz、最大 35 セントのビブラートを設定します。pitch.generated.setup を別の音源に読み込み、元と同じ打鍵、Pitch Bend、CC1 を送って pitch-recalled.wav を生成します。

```cpp
#include "shared_setup.hpp"
bool saveLead(instrument::SharedKeys& rack, std::string& text) {
    using Setup = instrument::SharedSetup;
    return rack.setPitchBendRange(0,3,50) && rack.setVibrato(0,6.25,35)
        && Setup::encode(rack,text) == Setup::Status::ok;
}
```

[SharedKeys](shared_keys.hpp) の bool setPitchBendRange(std::size_t part, int semitones, int fineCents = 0) noexcept は準備済みの音源のパート 0 または 1 に適用します。未準備、対象外、半音 0～127 またはセント 0～99 の範囲外では false を返し、状態を維持します。演奏中のベンドにも即時反映します。

### SharedKeys 2 の形式と移行

```text
SharedKeys 2
routes 3 0 0 1
part adsr 12 180 0.8 150 bypass
part default lowPass 320 0.8
bend 3 50 vibrato 6.25 35
bend 2 0 vibrato 5 50
```

[SharedSetup](shared_setup.hpp) は 2 件の part の後に、パート 0、1 の順で bend（半音、セント）と vibrato（0.1～12 Hz、最大深さ 0～100 セント）を読みます。RPN 0 で変更した幅も保存対象です。復元時はホイール中央、CC1 は 0、LFO 位相は 0 です。押鍵・選択中の RPN・演奏履歴は含みません。

- ポルタメントと受信チャンネルが既定で、両パートとも ±2 半音、5 Hz、最大 50 セントなら従来の SharedKeys 1 を出力します。1 を読むとこれらの既定値が適用されます。2 を読み込んでも全項目が既定なら再保存は 1 になります。
- ポルタメントと受信チャンネルが既定で音程関連の設定が 1 項目でも異なると 2 を出力します。旧版の読み手は 2 を扱えません。旧版へ渡す場合は元の設定を別に保持し、両パートを既定値に戻して保存します。この場合は独自のベンド幅とビブラート設定が失われます。
- 2 では両パートの追加項目が必須です。欠落や無効値は invalidBendRange または invalidVibrato、未知の版は unsupportedVersion です。復元失敗時は演奏状態も保持します。

## 共有トラックの受信チャンネルを復元する

[デモ](demo.cpp) の channelReplay は鍵盤の右手と左手をチャンネル 4、ベースをチャンネル 12 に割り当て、channels.generated.setup に保存します。別の音源で設定を開き、各トラックの受信チャンネルを取得して MIDI メッセージを送り、channels-recalled.wav を出力します。鍵盤を左寄り、ベースを右寄りにする CC10 は演奏時に送ります。

| トラック | パート番号 | ファイルと API の値 | MIDI 機器の表示 |
|---|---|---|---|
| 0 右手、1 左手 | 0 | 3 | 4 |
| 2 ベース | 1 | 11 | 12 |

[SharedKeys](shared_keys.hpp) の std::optional<int> midiChannelForTrack(std::size_t track) const noexcept は経路をたどり、送信先の 0～15 を返します。未準備またはトラック番号が範囲外の場合は std::nullopt です。入力のチャンネルを自動で書き換える機能はありません。

```cpp
#include "shared_setup.hpp"
bool checkRouting(std::string_view text) {
    instrument::SharedKeys rack;
    using Setup = instrument::SharedSetup;
    if (Setup::restore(rack,48000,text) != Setup::Status::ok) return false;
    return rack.midiChannelForTrack(0) == 3 && rack.midiChannelForTrack(1) == 3
        && rack.midiChannelForTrack(2) == 11;
}
```

### SharedKeys 3 の形式と互換性

```text
SharedKeys 3
routes 3 0 0 1
part adsr 4 230 0.76 200 bypass
part adsr 5 140 0.6 85 lowPass 420 0.8
bend 2 0 vibrato 5 50
bend 2 0 vibrato 5 50
channels 3 11
```

- [SharedSetup](shared_setup.hpp) はポルタメントが既定で、いずれかの受信チャンネルが既定の 0、1 と異なるときに 3 を出力します。2 の全項目に続けて channels とパート 0、1 の受信番号を記録します。2 件は異なる整数で、各 0～15 です。欠落・範囲外・重複は invalidChannels で、現在の経路と演奏状態は維持されます。
- 1、2 の復元時は以前の設定にかかわらず受信番号が 0、1 になります。3 でも受信番号が 0、1 なら再保存時は音程設定に応じて 1 または 2 になります。旧版へ渡すには元の設定を保管し、コピーの受信番号を 0、1 に戻して保存し、送信側も合わせます。旧版は 3 を読めません。
- バンクの保留値、押鍵、コントローラーの操作履歴は含みません。保存するパート数は引き続き 2 です。

## レガートで音程を滑らせる

[デモ](demo.cpp) の legato.wav と portamento.wav は打鍵と離鍵が同じです。旋律を 15 ms ずつ重ね、フレーズ間は 100 ms 空けます。portamento.wav では前半 4 秒は 120 ms、後半 4 秒は 300 ms かけて音程が移ります。ベースには適用しません。

```cpp
#include "shared_keys.hpp"
bool glideStart(instrument::SharedKeys& rack, instrument::SharedKeys::Block& out) {
    using S = instrument::SharedKeys;
    const std::size_t routes[] = {0,0,1};
    if (!rack.prepare(48000,routes,3) || !rack.setPortamento(0,true,200)) return false;
    const S::Event events[] = {
        S::Event::midi(0,1,{0x90,60,95}),
        S::Event::midi(240,1,{0x90,67,95}),
        S::Event::midi(480,1,{0x80,60,0})
    };
    return rack.render(out,512,events,3) == S::Result::ok;
}
```

後続ブロックは同じ rack で render を続けます。例では 240 フレーム目から 9600 フレームかけて C4 から G4 に移ります。最後にトラック 1 で鍵番号 67 を離してください。

- [Keys](keys.hpp) の bool setPortamento(bool enabled, double milliseconds) noexcept と [SharedKeys](shared_keys.hpp) の bool setPortamento(std::size_t part, bool enabled, double milliseconds) noexcept は準備後に呼びます。未準備、パート範囲外、時間が 0～5000 ms の範囲外なら false で状態を維持します。時間はサンプル数に四捨五入します。0 サンプルなら瞬時に新しい音程で鳴ります。
- [MIDI CC5 と CC65](https://midi.org/midi-1-0-control-change-messages) でも操作できます。CC65 は 0～63 でオフ、64～127 でオン。CC5 はこの SDK では値 × 10 ms（0～1270 ms）です。CC37 と CC84 は未対応です。
- 設定はパート内で共有します。出発点は同じトラックで 1 サンプル以上発音し、まだ鍵を離していない音が 1 つある場合だけです。Keys 単体は 1 トラック扱いです。同時打鍵、離鍵済みのペダル保持音、リリース中の音は候補に含めません。候補が複数なら滑らせません。
- 新しい音は独立した発音枠と音量包絡で始まり、前の音の現在位置から半音単位で等速に移ります。前の音は通常の離鍵処理に従います。Pitch Bend とビブラートは各音の移動に重ねます。進行中の移動時間は後続の設定変更で変わりません。
- prepare 成功、reset、SharedKeys 1～3 の復元時はオフ・100 ms です。SharedKeys 4 では保存した値を復元します。旧版で unsupportedMidi だった CC5・CC65 を処理します。クラスサイズが変わったため利用側を再ビルドしてください。

## 音色と一緒にポルタメントを切り替える

[デモ](demo.cpp) の glide-presets.wav は同じ鍵盤パートで MIDI Program Change を送り、ベースを維持します。0 秒でオフ、2 秒で 120 ms、4 秒で 300 ms、6 秒でオフを選び、8 秒以降は余韻と無音です。glide.generated.setup は 300 ms を選んだ直後の設定です。

```cpp
#include "shared_keys.hpp"
bool selectLead(instrument::SharedKeys& rack, instrument::PresetBank& bank) {
    using Bank = instrument::PresetBank;
    const instrument::Preset lead{instrument::Adsr{8,180,.8,65}, {},
                                  instrument::Portamento{true,300}};
    if (bank.store({0,2},lead) != Bank::Status::ok) return false;
    return rack.selectProgram(0,bank,{0,2}) == instrument::SharedKeys::Result::ok;
}
```

準備済みの rack に対し、[Preset](preset_bank.hpp) の第 3 フィールド std::optional<Portamento> portamento で動作を指定します。[Portamento](keys.hpp) の bool valid() const noexcept は milliseconds が 0～5000 の場合に true を返します。オフでも範囲外や非有限値は invalidPreset となり既存の登録は維持されます。

| 指定 | 選択後の動作 |
|---|---|
| 省略または std::nullopt | 直前のオン・オフと時間を維持。従来の 2 フィールドの初期化も利用可能 |
| Portamento{true,300} | 次の対象打鍵から 300 ms で移動 |
| Portamento{false,120} | 移動をオフにし、次に CC65 でオンにすると 120 ms を使用 |

直接選択、Event::select、MIDI Program Change で共通です。移動途中の音は元の時間で移動を続けます。選択後の CC5・CC65 も有効です。Preset のサイズ変更に伴い利用側を再ビルドしてください。

### SharedKeys 4 の保存と移行

[SharedSetup](shared_setup.hpp) は一方でもオン、または時間が 100 ms 以外なら形式 4 を出力します。形式 3 の全項目の後にパート順で 2 件の設定を追加します。

```text
glide on 300
glide off 100
```

保存するのは現在の各パートの値です。音色バンク一覧、移動中の位置、操作履歴は含みません。欠落、不明なモード、無効な時間は invalidPortamento となり、復元前の状態を維持します。旧版で開くには元の設定を残し、コピーの両パートをオフ・100 ms に戻して保存してください。独自のポルタメント設定は失われ、ほかの設定に応じて形式 1～3 が選ばれます。

## 音色ごとにビブラートの速さと最大深さを変える

旋律のトラックと音色操作のトラックを同じパートに割り当てると、ホイールを動かさずに、演奏中の音の揺れ方を切り替えられます。[デモ](demo.cpp) の vibratoPresets は CC1 を冒頭で一度だけ 127 にします。2 音目以降は打鍵の 100 ms 前に次の音色を選択します。

| vibrato-presets.wav の開始時刻 | 速さ | 最大深さ（片振幅） |
|---|---|---|
| 0 秒 | 5 Hz | 0 セント |
| 2 秒 | 4 Hz | 25 セント |
| 4 秒 | 7 Hz | 75 セント |
| 6 秒 | 5 Hz | 0 セント |

```cpp
#include "shared_keys.hpp"

bool selectLead(instrument::SharedKeys& rack, instrument::PresetBank& bank) {
    instrument::Preset lead;
    lead.vibrato = instrument::Vibrato{7,75};
    return bank.store({0,2},lead) == instrument::PresetBank::Status::ok &&
           rack.selectProgram(0,bank,{0,2}) == instrument::SharedKeys::Result::ok;
}
```

準備済みの音源で、再生開始前に呼びます。[Preset](preset_bank.hpp) の第 4 フィールドは std::optional<Vibrato> vibrato です。[Vibrato](keys.hpp) の bool valid() const noexcept は hz が 0.1～12 Hz、maxCents が 0～100 セントなら true を返します。既定の Vibrato{} は 5 Hz、50 セントです。範囲外や非有限値の登録は invalidPreset となり、以前の登録を維持します。

- 省略時は現在の設定を維持します。深さ 0 は CC1 の位置を保ったまま揺れを止めます。既存の集成体初期化はそのまま使えます。サイズ変更に伴い利用側も再ビルドしてください。
- selectProgram、Event::select、MIDI Program Change は位相を維持して速さを変更し、現在の CC1 に応じた目標深さまで 5 ms で移行します。次の打鍵を待たず、鳴っている音にも反映されます。
- [SharedSetup](shared_setup.hpp) は選択後の速さと最大深さを従来の形式で保存します。復元時は CC1 が 0 に戻るため、演奏データから改めて送ります。

### 同じフレームで CC1 と音色を切り替える

同じパートに割り当てた 2 トラックで、片方が CC1、もう片方が Program Change を送る例です。速さは 5 Hz のままです。

| フレーム | CC1 | 最大深さ | 目標の片振幅 |
|---|---:|---:|---:|
| 448 | 100 | 50 セント | 約 39.37 セント |
| 512 | 50 | 100 セント | 約 39.37 セント |
| 2032 | 127 | 100 セント | 100 セント |

0.20.0-dev から、[Keys](keys.hpp) は次のサンプルを生成する直前に目標を確定します。512 フレーム目では移行をやり直さず、448 フレーム目からの 5 ms で目標に到達します。2032 フレーム目では新たに 5 ms かけて深くなります。イベント自体は従来どおりトラック番号順、同一トラック内は入力順です。API と保存形式の変更はありません。

[tests.cpp](tests.cpp) の simultaneousVibratoTests で、トラックを入れ替えた演奏と 512 フレーム目の操作を省いた対照を比較できます。対照では次の CC1 と同時に音色を選びます。

### 共有パートの音量と定位を同じフレームで操作する

0.21.0-dev から [SharedKeys](shared_keys.hpp) は同一フレームの操作をトラック番号順、同じトラックでは入力順に受け取り、次のサンプルを生成する前に各パートの目標値を確定します。

| 操作 | 進行中の 5 ms の移行 |
|---|---|
| CC7 と CC11 を 100・64 から 80・80 に同時変更 | 積は 6400 のままなので、最初の予定どおりに到達 |
| その後 CC11 だけを 127 に変更 | 更新済みの CC7 を使い、現在位置から 80/127 へ移行 |
| 左端へ移動中、同じフレームで CC10 を 127、0 の順に受信 | 最終目標は左端のままなので、移行を継続 |

[tests.cpp](tests.cpp) の levelTests と panTests で音量と左右の出力をサンプルごとに検証できます。操作が別フレームならそれぞれの変更が反映されます。公開 API と保存形式に変更はありません。内部状態の追加に伴い、利用側も再ビルドしてください。

## 同じ演奏からモノラル素材とステレオミックスを同時に取り出す

[SharedKeys](shared_keys.hpp) の CombinedBlock を使うと、定位を後で調整するためのパート別素材と、演奏時の定位を反映した試聴用ミックスを一度に取得できます。1 回の呼び出しで指定フレーム数だけ時間が進みます。

```mermaid
flowchart LR
    A[パートごとの発音] --> B[フィルターと CC7・CC11]
    B --> C[mono.part]
    C --> D[mono.mix]
    B --> E[CC10 で左右に配分]
    E --> F[stereo.part]
    F --> G[stereo.mix]
```

- Result renderCombined(CombinedBlock& out, std::size_t frames, const Event* events = nullptr, std::size_t count = 0) noexcept
- Result renderCombinedWithBank(CombinedBlock& out, std::size_t frames, const PresetBank& bank, const Event* events, std::size_t count) noexcept

準備済みの rack で次のように使います。

```cpp
using S = instrument::SharedKeys;
S::CombinedBlock out;
const S::Event events[] = {S::Event::midi(0,0,{0xb0,10,0}),
                           S::Event::midi(0,0,{0x90,69,100})};
const auto result = rack.renderCombined(out,256,events,2);
```

成功時は out.mono（Block）と out.stereo（StereoBlock）の先頭 256 フレームを使います。out.mono.part[0] は定位を適用する前の信号です。左右を足し合わせる処理は行いません。out.stereo.mix.left と out.stereo.mix.right には定位が反映されます。

- frames は 1～512、イベント数は 0～64。範囲外や未準備は invalidBlock。音色変更を含む場合は登録済みの PresetBank を渡します。未登録の音色は missingProgram です。失敗時は演奏状態と両出力を維持します。
- 従来の render と renderStereo は引き続き使えます。ブロック境界で形式を変えても補間は継続します。ホストで異なるチャンネル構成を切り替える際のクロスフェードは含みません。
- [デモ](demo.cpp) の midiPerformance は同じ呼び出しから midi-pedal.wav と midi-pan.wav を生成します。[テスト](tests.cpp) の combinedTests では音色変更を含む例も確認できます。

## 共有パートの旋律だけを止める

[SharedKeys](shared_keys.hpp) の static Event Event::releaseTrack(std::size_t frame, std::size_t track) noexcept は Action::releaseTrack のイベントを作ります。旋律と伴奏が同じパートを共有し、伴奏のペダルを踏んだまま旋律を止める場合に使います。

```cpp
using S = instrument::SharedKeys;
S::Block out;
const auto stop = S::Event::releaseTrack(73,0);
const auto result = rack.render(out,256,&stop,1);
```

準備済みの rack で、ブロック先頭を 0 としたフレーム 73 からトラック 0 の押鍵中の音とペダル保持音をリリースします。既に減衰中の音はそのまま続きます。共有ペダル、フィルターの残響、音色、他トラックの発音は維持します。既定では発音枠を音が消えるまで使用します。満席時の再利用は下記の setReleaseReuse で選択できます。

- 全 render 系で利用できます。登録外のトラックとブロック範囲外の位置は invalidEvent です。ブロックが失敗した場合は打鍵の記録と出力も維持します。
- 対象トラックの MIDI 押鍵記録は消去します。同一フレームの同一トラックでは入力順に処理するため、停止の後に送った打鍵は鳴ります。継続的なミュートにはホスト側で後続の打鍵を止めます。再開時は停止前の予約済み Note Off を取り消してください。同じ鍵や ID を再利用すると、古い離鍵が新しい音に作用する可能性があります。
- 既存の Action 値と保存形式は維持します。Action を列挙して分岐する利用側は releaseTrack を追加してください。

[デモ](demo.cpp) の track-release.wav は 48 kHz の 8 秒間です。

| 時間 | 聴きどころ |
|---|---|
| 0～4 秒 | 高音と伴奏をペダルで伸ばす |
| 4～5.25 秒 | 同じフレーズを再演 |
| 5.25～5.37 秒 | 高音だけが 120 ms で減衰 |
| 5.37～8 秒 | 伴奏とベースが残り、最後に消える |

## 16 音を使っているパートで和音を弾き直す

[SharedKeys](shared_keys.hpp) の bool setReleaseReuse(std::size_t part, bool enabled) noexcept で、リリース中の発音枠を再利用するかパートごとに選べます。準備済みのパート 0、1 で true、未準備または範囲外では状態を変えず false を返します。

```cpp
using S = instrument::SharedKeys;
S::Block out;
if (rack.setReleaseReuse(0,true)) {
    const S::Event notes[] = {S::Event::releaseTrack(0,0),
                              S::Event::midi(0,0,{0x90,72,90})};
    const auto result = rack.render(out,256,notes,2);
    // result が S::Result::ok のときだけ out を使用する。
}
```

この例はトラック 0 がパート 0、受信チャンネルが 0 の場合です。停止を先に送り、同じフレームで次の音を鳴らします。SDK の打鍵と MIDI の両方に対応します。

| 発音枠の状態 | 動作 |
|---|---|
| 空きあり | 空き枠を使用。余韻を短縮しない |
| 満席、再利用オン | 同じトラックでリリース中の最小番号の枠を使う。元の音は通常の減衰に加えて 5 ms で直線的にフェード |
| 候補なし、またはフェード 4 音が使用中 | noteRejected。停止を含むブロック全体を取り消し、出力を維持 |

押鍵中、ペダルで保持中、他トラックの音は再利用対象外です。releaseTrack を明示すると、そのトラックのペダル保持音もリリースに入ります。フェード中の音は途中で設定をオフにしても最後まで処理します。各パートの MIDI 押鍵記録は従来どおり最大 64 件です。

既定はオフ。reset、prepare 成功、SharedSetup 復元でオフに戻ります。ホストの再生方針として扱い、保存しません。クラスサイズ変更のため利用側も再ビルドしてください。

[デモ](demo.cpp) の releaseReuseDemo は同じパートで伴奏 12 音を保持し、別トラックの 4 音の和音を 0.5 秒ごとに弾き直します。release-reuse.wav は 48 kHz、4.5 秒です。

## 最大発音時の処理時間を測る

Visual Studio 2022 x64 開発者コマンドプロンプトで実行します。

```bat
cl /nologo /EHsc /std:c++17 /W4 /O2 benchmark.cpp && benchmark.exe
```

[benchmark.cpp](benchmark.cpp) は 2 パートを各 16 音で鳴らし、発音開始から 4 ms 後の状態を毎回複製します。両パートで ADSR、ビブラート、ローパスを使い、ブロック先頭で音量と定位を変更します。held は 32 音を維持し、retrigger は各パートで 4 音ずつを弾き直します。後者では最初の最大 5 ms に計 8 音のフェードが重なります。再利用オフで再打鍵が拒否されることも事前に確認します。

各条件で 20 回予熱後、300 回の renderCombined を steady_clock で個別に計測します。音源の複製と、両パートの信号、左右の配分、ミックスの検査は計測外です。固定の発音直後の区間を繰り返すため、連続再生の平均負荷や音切れの回数は求められません。

budget_us はフレーム数 ÷ サンプルレートをマイクロ秒に直した値です。p99_us は昇順の 297 番目、p99_pct はその値を予算で割った百分率、over_budget は予算を超えた回数です。OS の待ち時間を含む経過時間であり、CPU 使用率とは異なります。出力の検査失敗は終了コード 1、時間超過は測定値として報告します。

[実測結果と制約](BENCHMARK.ja.md)

## Keys 0.25.0-rc.1 · 連続再生と倍音の計算

ホストに組み込む最小例は [minimal_host.cpp](minimal_host.cpp) と [host_example.hpp](host_example.hpp) です。初期化は再生前に一度行い、各ブロックを同じインスタンスに渡します。音量やペダル、再打鍵の状態はブロックをまたいで維持されます。

- bool KeysHost::prepare(Config c) noexcept は整数レート 32000～192000 Hz、最大 1～512 フレーム、リリース枠再利用の有無を受け取ります。トラック 0・1 はパート 0、2・3 はパート 1 です。成功時に再生を開始します。
- bool KeysHost::process(float* left, float* right, std::size_t n, const Event* events, std::size_t count) noexcept に別々の左右出力を渡します。位置は 0～n−1、イベントは最大 64 件。未準備、空ポインターの出力、範囲外の長さは false で書き込みません。演奏の失敗は false と無音を返します。
- void KeysHost::stop() noexcept は即時リセットし、停止中のイベントを破棄します。bool KeysHost::start() noexcept は設定を再適用して再開します。呼び出しは直列に行ってください。

[Keys](keys.hpp) の既定動作は 0.24.0 と同じです。最大発音時の処理を軽くするには、全翻訳単位で INSTRUMENT_KEYS_FAST_SINE を定義して再ビルドします。異なる定義を同じプログラムに混在させないでください。保存形式は変わりません。

```mermaid
flowchart LR
    P[各音の位相 x] --> A[sin x と cos x]
    A --> B[漸化式で第2～第6倍音を生成]
    B --> C[帯域制限と個別減衰]
    C --> D[音量包絡と合算]
```

基音から第 6 倍音までの周波数が整数倍であることを使い、sin((k+1)x) = 2 cos(x) sin(kx) − sin((k−1)x) で計算します。丸めの順序が変わるため、すべての演奏でのビット一致は保証しません。厳密に従来の位相計算を使う場合は定義を省略します。

[通常版と高速版の測定](FAST_SINE.ja.md) · [以前のホスト試験と再現コマンド](HOST_REALTIME.ja.md) · [連続再生の検査](host_controls.cpp)
