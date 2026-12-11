# OSTFの全体像

[![English](images/nav/lang-en.svg)](OVERVIEW.md) [![日本語](images/nav/lang-ja.svg)](OVERVIEW.ja.md) [![Español](images/nav/lang-es.svg)](OVERVIEW.es.md) [![简体中文](images/nav/lang-zh.svg)](OVERVIEW.zh.md)

バンドに4小節のコード進行を渡すなら **OSTF Lite**、音符や歌詞の正確な位置を渡すなら **Core** を使います。単体の **Core（.ostf）** と録音フォルダを一緒に渡せます。Coreには録音への相対パスを記録します。制作文書も含めて1ファイルにまとめる方法が **OSTFP** です。 **OSTF Tools** は、ホストが外部エディターを発見し、選択範囲の編集を提案・確定するための任意の契約です。

![楽曲文書・制作情報・アプリ間契約の関係](images/ostf-overview-ja.svg)

[音楽を生成し、プラグインの設定を編集する](#generation-and-plugin-control)

[DAW・プラグインからAIに接続する方法を図で見る](../spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md#ai-connection-diagram)

[OSTF非対応DAWで使うOSTFプラグイン](#daw-extensions)

[DAWのトラックはどこに保存される？](#daw-tracks) · [トラックのインプットからアウトプットまで](#track-connections) · [曲とDAWの情報はJSONのどこに入る？](#song-storage) · [JSON仕様を全パラメーターの図で見る](#schema-trees) · [MIDI 2.0・DAWproject・MusicXMLとの受け渡し](guides/ja/score.md#format-exchange) · [メロディー・コーラス・歌詞・歌唱表現を一緒に見る](guides/ja/score.md#vocal-arrangement) · [Lite／Coreで保存できるもの](#lite-or-core) · [制作・共同作業の保存先](#storage-owners) · [Web・デスクトップ・サーバーのSDK選び](#choose-sdk)

## 現在のSDKと仕様

SDKは公開済みのOSTF 6.0.0規格に対応します。SDK 0.15.0では、TypeScriptとJavaScriptからMusicXMLの反復を単体Coreに取り込めます。Portable DSPの使用例では、WAV処理をプレビューし、書き出し時に入力と設定を照合できます。 [リリースノート](read/ja/docs/releases/SDK-0.15.0.md) · [MusicXMLの使用例](read/ja/examples/sdk/musicxml-playback/README.md#repeat-order-core-stage) · [Portable DSPの使用例](read/ja/sdk/portable-dsp/README.md#run-the-planar-chain-on-a-wav-file)

<a id="generation-and-plugin-control"></a>

## 音楽を生成し、プラグインの設定を編集する

![音楽を生成し、プラグインの設定を編集する](images/overview-generation-tools-ja.svg)

TypeScriptとPythonのSDKで、曲のデータからオフラインで候補を作れます。採用するかどうかは呼び出し元のアプリが決めます。固定3/4拍子の例では、メロディー・ベース・ドラムのノートをCoreに反映し、必要に応じてWAVで試聴できます。 [Music Generationの実行例](MUSIC_GENERATION_ENGINE.ja.md#first-phrase-generator)

DAWが各形式のプラグインを読み込み、アダプターが選択中のインスタンスを共通カタログで公開します。カタログから、対象インスタンスと改訂番号、各設定の型、読み取れる値、範囲や選択肢、変更権限を確認できます。クライアントは変更案をプレビューでき、ホストが権限と改訂を確認して適用し、保存とUndoを管理します。 [型付きカタログの例](../examples/sdk/tools-editing/README.md#read-a-typed-parameter-catalog)

参照試験ではWindowsでVST3・CLAP、macOSでAUv3・CLAPを使い、対象を限定した読み取り、適用、保存、再読込、Undoを検証しています。各DAWで利用できる操作は、ホスト側の実装と公開する機能によって決まります。 [ネイティブホストでの検証手順](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="daw-tracks"></a>

## DAWのトラックはどこに保存される？

下図は2小節のアレンジ例です。コード欄の **Am** と、ボイシング欄の **ラ・ド・ミ** は、Coreでは同じコードの情報です。ピアノがその3音を実際に弾いた演奏は、別に3つのノートとして記録します。DAWで行が分かれていても、ファイルの中で同じ数のトラックが作られるとは限りません。

![メロディー / コーラス / 表示歌詞 / 発音歌詞](images/structure/ja/daw-lanes-and-storage.svg)

図の上段は説明用の2小節です。「グローバル」は曲全体の設定を、「アレンジ」はMIDIと録音のレーンをまとめた画面上の見出しです。CoreのJSONでは `timeline`・`harmony`・`tracks` はルート直下に並びます。演奏の階層は「トラック → クリップ → ノート」です。下段では、ダウンロードできるプロジェクト内の実際のIDをたどっています。

| DAWの表示 | Lite（.ostfl） | Core（.ostf） | Production Session・ホスト |
|---|---|---|---|
| グローバルトラック | 曲全体のテンポ・拍子・キー。セクションごとの名前、小節数、コード名。 | `timeline` に構成とテンポ・拍子・キーの変化、`harmony.chords[]` と `harmony.scales[]` にコードとスケールの位置を保存します。 | DAWはこれらを曲の上部に複数のレーンとして表示できます。 |
| ボイシングトラック | コード名まで。 | コードごとに `voicing.pitches` に音の並び、任意の `voicing.velocities` に各音の強さを記録できます。押さえ方の記録で、自動演奏の指定はありません。鳴らすには演奏ノートかアプリ側の解釈が必要です。 | DAWは各コードの押さえ方を専用レーンに表示できます。 |
| アレンジのMIDIトラック | 任意のメロディー1本を `sections[].notes[]` に保存します。 | 複数のパートを `tracks[] → clips[] → notes[]` で記録します。クリップ内の `midiEvents[]` にCCやピッチベンドも置けます。 | ミキサー側の `kind: track` から `trackId` で元のCoreトラックを指せます。 |
| メロディー | `sections[].notes[]` に任意のメロディー1本。 | 主旋律は通常のCoreトラックです。`song.primaryMelodyTrackId` で指定できます。 | DAWでは主旋律を目立たせて表示できます。 |
| コーラス | — | パートごとにノートとVoiceを持てます。`specialTracks` の `kind: chorus` は `memberTrackIds` でVocalトラックのIDをまとめます。 | グループ表示や折りたたみに使えます。音声の送り先は別に保存します。 |
| 表示歌詞 | 音に割り当てる前の歌詞テキストを `lyrics` に保存できます。 | `lyrics.units[].text` に表示する文字を置き、`lyrics.alignments[]` でノートと結びます。 | 再生位置に合わせて歌詞を表示できます。 |
| 発音歌詞 | — | `lyrics.units[].pronunciation` や `phonetics` で読みを指定できます。子音や母音を鳴らす時刻は `clips[].vocalPerformances[].phonemeEvents[]` に記録できます。 | 歌唱エンジンが発音の組み立てに使えます。 |
| アレンジのオーディオトラック | 録音素材の欄はありません。 | `resources[].uri` でスコアの隣のWAVを相対パスで参照できます。ここで分かるのは素材の場所です。 | `audioRegions[]` が `channelId` で録音のレーン、`sourceAssetId` で素材を選び、曲のどこで素材のどの範囲を鳴らすかを記録します。録音用の `audioTrack` はCoreのtrackIdを持ちません。 |
| 出力・マスター | ミキサーの欄はありません。 | MIDIのバスやチャンネルを記録できます。音声のミキサー出力はProduction Sessionが扱います。 | `channels[].outputChannelId` は次に音を送る論理チャンネルのIDです。`bus` を経由する構成も、直接 `master` へ送る構成も表せます。マスターを手元のスピーカー・機器の端子・書き出し先につなぐのはホストです。 |

**曲全体のスケール。** Coreの `harmony.scales[]` に、開始位置・長さ・主音・音程の並びを保存できます。`targets` を省略すると、その区間で曲全体が共有するスケールになります。たとえばAナチュラルマイナーを曲の先頭から末尾まで指定できます。Liteには曲のキー（`Am` など）とコード名を保存できます。

**複数トラックを持てるか。** Liteのメロディーは最大1本です。CoreにはMIDIやメロディーのトラックを複数置けます。そのうち1本を主旋律に指定できます。コーラスは複数のVocalトラックをまとめられ、表示歌詞と発音歌詞は声部ごとに表示できます。グローバルレーンは曲で共有する情報を示し、ボイシングはコードごとに保存します。Production Sessionには複数のオーディオトラックとバスを置けます。論理マスターは1つです。

**録音に音程を関連付けて編集する。** オーディオトラックのクリップが参照する録音素材に、Audio Modelで解析情報をひも付けられます。たとえば録音内のある区間を歌の1音として扱い、推定音高を保存し、その音だけを100セント上げる `pitch-shift` の編集計画を記録できます。現行SDKではこの音の検出とピッチ変更のレンダリングは未実装です。実際の処理には対応するエンジンが必要です。

[Audio Modelの音程編集例](guides/ja/audio.md#pitch)

[ノートに対応する表示歌詞](guides/ja/score.md#lyric-window) · [子音と母音の時刻](guides/ja/score.md#phoneme-window)

**OSTFPにすれば出力トラックは必ず入る？** Production Sessionを保存する場合、`kind: "master"` のチャンネルはちょうど1つです。論理的な出力の終点なので、マスター自身には `outputChannelId` を付けません。Manifestを見れば、制作文書が入っているか分かります。制作文書付きの実例では、ミキサーの `melody` がCoreの `lite.melody` を指し、録音用の `source` と `melody` がどちらも `master` に音を送ります。スコアだけの実例にはProduction Sessionも出力チャンネルも入っていません。その場合もDAW自身のミキサーを使って再生できます。

[マスターを保存したプロジェクト](../examples/5.4/10-generative-portable-project.ostfp) · [スコアだけのプロジェクト](../examples/6.0/a-path-into-the-chorus.ostfp) · [OSTF規格本文](read/ja/spec/6.0/SPECIFICATION.md)

<a id="track-connections"></a>

### トラックのインプットからアウトプットまで

![トラックのインプットからアウトプットまで](images/structure/ja/track-connections.svg)

図ではメロディートラックのIDを `lead` としています。Production Sessionのチャンネルは `trackId` でこのパートを参照します。Coreの `instrument` と `soundSource` には想定する楽器や音源を記録でき、Production Sessionの `deviceIds[]` には実際に使う音源プラグインやエフェクトの順序を保存できます。MIDIキーボードやマイクなど、演奏・録音時の入力機器はホストで選びます。

Program Changeはタイムライン上で音源の音色を切り替えます。CC7はMIDIチャンネルの音量、CC11は演奏の表現量を音源に伝えます。アフタータッチは鍵盤ごと、またはMIDIチャンネル全体の圧力です。ミキサーのフェーダー音量は別に `gainDb` で保存し、左右の位置は `pan` で指定します。どちらもオートメーションで時間に沿って変更できます。

配布例では、Coreの `lite.melody` がミキサーの `melody` に対応します。通常出力は直接 `master` へ、フェーダー後のセンドは −12 dB で `parallel` バスへ送られ、そのバスも `master` に出力します。録音チャンネル `source` にも同じバスへのセンドがあり、こちらは無効として保存されています。

[MIDIイベントの例](guides/ja/score.md#midi-messages) · [発音タイミングの例](guides/ja/score.md#phoneme-window) · [接続を確認できるOSTFP](../examples/sdk/mixer-sends/two-sends.ostfp)

<a id="song-storage"></a>

### 曲とDAWの情報はJSONのどこに入る？

![曲とDAWの情報はJSONのどこに入る？](images/structure/ja/song-storage.svg)

**トランスポートと演奏順。** Coreの `ppq` が四分音符あたりのtick数を定め、`timeline.tempoChanges[]` と `timeline.meterChanges[]` がテンポ・拍子の変化を記録します。セクションを繰り返すなどの演奏順は `performancePlans[].visits[]` に保存できます。再生中の再生／停止、再生カーソル、現在のBPM、ループの有効状態は、ホストからプラグインに Plug-in Context の `transport` で通知できます。再生ボタンやカーソルはホストが管理します。

**MIDIトラック・クリップ・ノート。** MIDIパートはCoreの `tracks[]` に入り、各 `clips[]` が `notes[]` と任意の `midiEvents[]` を持ちます。クリップの `start` は曲の先頭から、ノートの `start` はクリップの先頭からのtick数です。図のノートは曲の 30,720 + 1,920 = 32,640 tick に始まります。`duration` はノートを押さえるtick数、`pitch` は音程のあるノートのMIDI番号、`velocity` は発音時の強さを表す任意項目です。トラックの `midi` にはMIDIバスとチャンネルも指定できます。

**オーディオトラックと録音クリップ。** Production Sessionでは、クリップを `audioRegions[]` の1項目として保存します。`channelId` が配置先のオーディオトラック、`sourceAssetId` が録音素材を指します。`startTick`・`durationTicks` は曲上の位置と長さ、`sourceStartFrame`・`sourceFrameCount` は原音から使う範囲です。OSTFPではManifestがこの素材IDをZIPに収録したWAVに結び付けます。

**テイクと時間で変わる設定。** MIDIの候補テイクと採用コンプはCore、録音の候補テイクと採用コンプはProduction Sessionに保存します。フェーダー音量やパンのオートメーションもProduction Sessionに入り、上の接続図のように対象チャンネルのIDを指定します。

[図で使ったOSTFPを開く](../examples/sdk/mixer-sends/two-sends.ostfp) · [反復演奏の実例](guides/ja/score.md#visit-note-window)

<a id="schema-trees"></a>

### JSON仕様を全パラメーターの図で見る

Coreの例では、トラックからクリップ、ノートまでを同じ図でたどれます。各形式の全項目図には、項目名とJSON Pointer、型・制約、スキーマの説明を掲載しています。別ファイルへの参照には、参照先の図名と項目番号が付いています。

![JSON仕様を全パラメーターの図で見る](images/schema-diagrams/ja/core-notes-preview.svg)

[全JSON形式の図を開く](images/schema-diagrams/ja/README.md) · [全ファイルの参照関係を見る](images/schema-diagrams/ja/schema-map.md) · [Coreの全項目図を見る](images/schema-diagrams/ja/core.md)

<a id="lite-or-core"></a>

## LiteとCoreで保存できるもの

同じ曲を例にします。イントロは1小節、サビも1小節。サビではDmの上でレ（D4）を4拍伸ばし、「Ah」と歌います。**構成・コード・メロディーを渡すならLite。鍵盤を押した後の動きや、どの音でどう歌うかまで渡すならCore**を使います。

6.0系のdevelopでは、新規Liteの曲を `.ostfl` で保存します。5.4の例で使われた `.ostfl.json` も引き続き開けます。変わるのはファイル名だけです。

| 保存したいこと | OSTF Lite（.ostfl） | OSTF Core（.ostf） |
|---|---|---|
| 曲の構成と拍 | Aメロ・サビなどの名前、並び順、小節数。テンポ・拍子は曲全体で各1つ | セクションの開始位置と長さ、途中のテンポ・拍子の変更、演奏順 |
| コード、キー、スケール | 1小節に1つのコード名。曲全体のキーは `Dm` のように長調・短調を指定。区間ごとのスケールや構成音を記す欄はありません | 小節の途中からコードを置けます。`harmony.scales[]` に開始位置・長さ・主音・音程を記録できるので、「サビだけDドリアン」が伝わります |
| ノート | メロディー1トラック。音高・開始・長さ・任意のベロシティを保存。例ではD4を強さ80で弾き始めます | 複数トラック・クリップにノートを置き、各ノートの強さと、弾き始めた後の操作を別々に保存できます |
| MIDIの演奏操作 | CC・アフタータッチ・ピッチベンドを記録する欄はありません | クリップの `midiEvents[]` に時刻と値を保存。例ではCC11（エクスプレッション）を48から96に上げ、AT（押した後の圧力）をチャンネル全体またはD4だけに加えます。ベンドは中央8192から10240へ上げて中央に戻します。音程が何音分動くかは音源の設定によります |
| 歌詞と歌い方 | 「Ah」のような歌詞テキストとその言語。音符への割り当てや発音時刻は指定できません | 歌詞とノートを結び、`vocalPerformances[]` に母音の開始・長さ、語尾のビブラート、息継ぎなどを記録できます。実際の歌声は対応する歌唱音源が作ります |
| 録音素材 | 素材の参照欄はありません | `resources[].uri` にWAVへの相対パスを保存します。渡すときはWAVも同じフォルダ構成でコピーします |

同じフレーズの2ファイルを開いて比較できます。[Lite](../examples/sdk/score-expression/hold-the-d.ostfl) · [Core](../examples/sdk/score-expression/hold-the-d.ostf)

テンポが途中で変わる曲で、保存した14ビットのPitch Bendが1音の音程をどう変えるか試聴できます。 [Pitch Bendの試聴例](read/ja/sdk/portable-dsp/README.md#score-pitch-bend-audition) · [Core](../examples/sdk/pitch-bend-audition.ostf)

<a id="storage-owners"></a>

### 図の各項目はどこに保存する？

**Coreは曲の内容、付随文書は制作や共同作業の情報、OSTFPはそれらと素材をまとめて渡す入れ物**です。スコアとWAVフォルダだけで済む例は [単体のスコアと素材フォルダ](#standalone-media) にあります。

| 図の項目 | 保存先と、開き直したときに取り出せるもの |
|---|---|
| Production Session／Audio Model | ミキサー、ルーティング、録音テイク、音声クリップの配置と編集計画はProduction文書に保存します。CoreのWAV参照だけでは、再生する位置や採用テイクは決まりません |
| Musical Expression／Portable DSP | ノートに対する歌唱ピッチやブレスはCoreに書けます。独立した表現レーンや解釈はExpression文書、信号処理のつなぎ方はDSP文書に保存します。レンダリングした音声は別の素材です |
| OSTF Tools（草案） | 編集ツールを発見して操作を合意するのは実行時です。確定したノートの強さやスケールはCoreに保存します。再現できるツールの順序・バイパス・設定はProduction文書に保存します |
| Session／Exchange | 合流・同期に使うセッション状態は専用の文書やメッセージで交換します。届いた編集を確定したら、その結果をCoreや対象の制作文書に保存します |
| Generation | 生成依頼・候補・採用の記録はGenerative Music文書、採用したノートはCore、採用した録音は音声素材です。Coreの任意の `generation` はスコア内の生成過程を記述できます |

制作文書を個別に扱うアプリは文書が参照するスコアや素材も管理します。一式を1ファイルで別のDAWに渡すときは、OSTFPのManifestに文書と素材を登録します。

<a id="一つの曲で選ぶ--follow-one-song"></a>

## 一つの曲で選ぶ

| やりたいこと | 使うもの |
|---|---|
| [Am・F・C・Gを渡す](guides/ja/score.md#lite) | Liteでコード名と位置を渡します。 |
| [反復の2回目に別テイクを選ぶ](guides/ja/score.md#visit-note-window) | Coreでは同じ小節への各Visitに演奏位置と採用テイクが対応します。 |
| [スコアを録音と一緒に渡す](#standalone-media) | Coreと録音フォルダを相対パスで結び付け、同じ配置でコピーします。 |
| [サビのアクセントを変える](read/ja/spec/6.0/OSTF_TOOLS_DRAFT.ja.md) | ツールが変更を提案し、ホストが対象と現在状態を確認して確定し、編集済みのScoreを保存します。 |
| [サビのベースだけAIに編曲してもらう](guides/ja/sessions.md#arrange) | 編集を許す範囲を送信し、生成エンジンが返した候補を比較して採用します。 |

[旧版の .ostf や素材フォルダを使う場合](#edition-and-file-versions)

<a id="file-structure"></a>

## ファイル構造・実行時の処理・SDK

### 2種類のJSON文書

![2種類のJSON文書](images/structure/ja/song-json.svg)

OSTF Liteのスコア（.ostfl）とCoreのスコア（.ostf）は、それぞれ単独で保存できるJSONファイルです。Liteの例では1小節目のコードを `sections[0].chords[0]`（`"Am"`）で読めます。Coreの例では `harmony.chords[0]` にコードの開始位置と長さがtickで入り、メロディーの最初の音は `tracks[0].clips[0].notes[0]` にあります。

[four-bars.ostfl](../examples/sdk/four-bars.ostfl) · [a-path-into-the-chorus.ostf](../examples/6.0/a-path-into-the-chorus.ostf)

<a id="standalone-media"></a>

### 単体の .ostf と素材フォルダを渡す

この例では、Coreの `resources[0].uri` に `"song/base.wav"` が入っています。アプリが `.ostf` のあるフォルダを起点にこのパスをたどると、Daybreakの試聴用WAVを開けます。別のPCに渡すときは、次の配置のまま両方をコピーします。

```text
workshop/
├── daybreak-with-audio.ostf
└── song/
    └── base.wav
```

WAV本体はフォルダに残ります。参照が示すのはファイルの場所で、再生タイミングは別に指定します。

[単体のCore](../examples/sdk/workshop/daybreak-with-audio.ostf) · [参照先のWAV](../examples/sdk/workshop/song/base.wav)

**受け取ったWAVが指定のテイクか確かめる**

Daybreakの2つの録音は、どちらも15秒・360,044バイトです。8.326秒から10.000秒の間でPCMサンプルが異なります。スコアには元テイクのWAV全体のSHA-256が記録されています。次の例では、自分で選んだWAVを照合します。

![同じ長さの2つのWAV。第4小節の音が変わり、ファイル全体のハッシュが異なる。](images/workshop/ja/recording-identity.svg)

SDKを導入したプロジェクトにworkshopフォルダをコピーし、その中でどちらかの例を実行します。別テイクを試すには、最後の引数を `song/variation.wav` に替えます。

```sh
node check-recording.mjs daybreak-with-audio.ostf daybreak.preview song/base.wav
python check-recording.py daybreak-with-audio.ostf daybreak.preview song/base.wav
```

元テイクなら `match`、別テイクなら `mismatch` と終了コード1を返します。スコアで任意のハッシュを省いた場合は `unpinned` になります。この場合もWAVのハッシュは計算できますが、作者が指定したテイクと一致するかは判定できません。ファイルが見つからない場合は読み込みエラーになります。

[JavaScript](../examples/sdk/workshop/check-recording.mjs) · [Python](../examples/sdk/workshop/check-recording.py) · [C++](read/ja/sdk/cpp/README.md) · [Rust](read/ja/sdk/rust/README.md)

曲名を変えて同じ録音を使うには、元のスコアと同じフォルダに別名で保存します。次のどちらかを実行し、先ほどの照合コマンドの入力を `night.ostf` に替えると、引き続き `match` になります。書き換わるのは曲名だけです。同名の出力が既にある場合、サンプルはエラーを返します。

```sh
node rename-score.mjs daybreak-with-audio.ostf "Night take" night.ostf
python rename-score.py daybreak-with-audio.ostf "Night take" night.ostf
```

[JavaScript](../examples/sdk/workshop/rename-score.mjs) · [Python](../examples/sdk/workshop/rename-score.py)

開発版SDKでは、素材IDによる選択と受け取ったWAVの照合を1回の呼び出しで行えます。元テイクで実行すると、保存先のURI、サイズ、一致を示す結果が得られます。

`song/base.wav 360044 match` · [JavaScript](../examples/sdk/workshop/inspect-resource.mjs) · [Python](../examples/sdk/workshop/inspect-resource.py)

### OSTFPの中のファイルとフォルダ

![OSTFPの中のファイルとフォルダ](images/structure/ja/project-members.svg)

この2例で素材の有無が違うのは、梱包した内容が異なるためです。単体の .ostf でも外部素材を参照できます。

左の例では、スコア（.ostf）をプロジェクトに収めています。 `manifest.json` の `score.path` が `score.ostf` を指し、`score.sha256` で中身を照合できます。右の音声素材入りの例では `documents[]` に制作・DSP文書、`assets[]` にWAVとフィルター係数が載ります。`bindings[]` は文書内の資源IDを素材のIDに結び付けます。別のプロジェクトを開くときも、ファイル名を決め打ちせずManifestの宣言をたどります。

[a-path-into-the-chorus.ostfp](../examples/6.0/a-path-into-the-chorus.ostfp) · [04-portable-dsp.ostfp](../examples/5.4/04-portable-dsp.ostfp)

### ノートの編集と音声レンダリングを追う

![ノートの編集と音声レンダリングを追う](images/structure/ja/host-and-storage.svg)

ツールでノートの強さを80から96にする例です。試聴では再生イベントだけが変わります。保存するには、ホストがプロジェクト・選択範囲・改訂を照合し、提案をUndo可能な編集として確定して、Coreのノートに96を書き込みます。受け手は同じツールを持っていなくても、保存済みの強さで演奏できます。

*ツール構成を再現する*場合は、任意のOSTF Tools草案に従い、Production Sessionで表せるデバイスの順序、インスタンスID、バイパス、設定を保存します。ホストは未設置の機器の状態を保持し、実行できない段を知らせます。音源より前の追加ノート処理チェーンには、表現方法が引き続き検討中の部分があります。DSPの例では `devices[0].portableDspGraphId` が `dsp.json` のグラフを指定します。ここに保存するのは処理手順です。対応レンダラーにPCMを入力するとサンプルが得られ、必要なら音声素材として保存できます。

[Toolsの契約（草案）](read/ja/spec/6.0/OSTF_TOOLS_DRAFT.ja.md) · [renderPortableDspSerial](read/ja/sdk/reference/typescript/audio.md#renderportabledspserial) · [render_portable_dsp_serial](read/ja/sdk/reference/python/audio.md#render_portable_dsp_serial)

<a id="choose-sdk"></a>

### 作りたいアプリからSDKを選ぶ

**同じ小節を選べば、TypeScript／JavaScript版でもPython版でも同じノートが得られます。** ノートを画面に描くか、一覧にするかはアプリが決めます。選ぶ基準は、ファイルを開くプログラムの実行環境と、そこに必要な操作です。

![作りたいアプリからSDKを選ぶ](images/structure/ja/sdk-operations.svg)

| 作るもの | どこで何を呼ぶか |
|---|---|
| Webクライアント（ブラウザー画面） | TypeScript／JSでピアノロールやボタンを作ります。たとえば「サビを表示」を押したら自作のHTTP APIでノートを受け取り、開始位置・長さ・音高を描きます。配布中のJS SDKの対応環境はNode.jsです。ブラウザーに直接組み込む対応は別途確認が必要です |
| Webサーバー（Node.js／Python） | 既存のNode.jsアプリなら `readCoreNoteWindow`、Pythonアプリなら `read_core_note_window` を呼びます。どちらも返ったノートを同じ画面に送れます。ファイル保管、HTTPのURL、ログインはアプリが用意します |
| C++／Rustのサーバー・バックグラウンド処理 | C++のサーバーはC++プレビューをリンクし、受け取ったプロジェクトを `ostf::inspectOstfpReadOnly` で開けます。Rustのサーバーなら `inspect_score_overview` でスコアを読みます。どちらも曲名とトラック名をブラウザーに返したり、画面なしで夜間に曲目索引を作ったりできます。HTTP・認証・ストレージはアプリ側で用意します。 |
| デスクトップアプリ／手元のスクリプト | Node.jsを使うデスクトップエディターなら、そのローカルプロセスでJS SDKを呼べます。Pythonで多数の曲を分析するなら、Python SDKの結果をそのまま集計します。どちらもサーバー接続は任意です |
| ネイティブのDAW／プラグイン／ツール | C++製のホストに組み込むならC++プレビュー。VST3でOSTF Toolsを発見する公開インターフェースがあります。Rust製のCLI・アプリ・サービスに組み込むならRustプレビュー。Cargoから曲名・トラックの読み取りやプロジェクト内のファイル検査を呼べます。両方で曲名を読めますが、対応APIは操作ごとに異なります |

**サビのノートを編集して保存する**なら、まずTypeScript／JS版かPython版の対応する編集APIを確認します。C++／Rustは必要な操作がプレビューにある場合に選べます。C++はこのリポジトリが提供するネイティブSDKの言語名です。

[区間の音を読む・JavaScript](../examples/sdk/core-note-window/read.mjs) · [同じ処理・Python](../examples/sdk/core-note-window/read.py)

#### C++とRustで同じ曲を開いてみる

デモ曲のフォルダーには、単体のCoreファイル `.ostf` と、それを梱包したプロジェクト `.ostfp` があります。今回は、この2つの入口から曲名とトラック名を取り出します。両プレビューにはOSTFP内のファイルをManifestの宣言と照合するAPIもあります。 以下は、このリポジトリの最新版を取得して、ルートフォルダーで実行します。

**C++でプロジェクト選択画面に使う情報を読む**

C++17、CMake 3.20以上、zlib、jsonconsのヘッダーを用意します。WindowsはOSの暗号機能を使い、macOS／LinuxはOpenSSL 3のCryptoライブラリも使います。下の `PATH_TO_JSONCONS_INCLUDE` は `jsoncons/json.hpp` の入ったインクルードディレクトリに置き換えてください。

```sh
cmake -S sdk/cpp -B artifacts/cpp-host -DOSTF_CPP_BUILD_READ_ONLY_EXAMPLE=ON -DOSTF_CPP_JSONCONS_INCLUDE_DIR="PATH_TO_JSONCONS_INCLUDE"
cmake --build artifacts/cpp-host --config Release --target inspect_ostfp_read_only
```

ビルドした実行ファイルに `.ostfp` を渡します。Visual Studioのように構成別のディレクトリを作る環境では、実行ファイルは `artifacts/cpp-host/Release/inspect_ostfp_read_only.exe` にあります。

```sh
./artifacts/cpp-host/inspect_ostfp_read_only examples/6.0/a-path-into-the-chorus.ostfp
```

出力JSONでは `status` が `read-only-overview`、`title` が `A path into the chorus`、`tracks[0].name` が `Lead melody` になります。自分のC++アプリでは `ostf::inspectOstfpReadOnly` の `overview` から同じ情報を取れます。 [C++サンプル](../examples/sdk/inspect_ostfp_read_only.cpp)

**Rustで曲目一覧の1行を作る**

RustとCargoを用意し、次のコマンドを実行します。サンプルは `inspect_score_overview` で `.ostf` を読み、曲名と各トラック名を表示します。

```sh
cargo run --manifest-path sdk/rust/Cargo.toml --example song_summary -- examples/6.0/a-path-into-the-chorus.ostf
```

```text
A path into the chorus
  Lead melody
```

[Rustサンプル](../sdk/rust/examples/song_summary.rs) · [inspect_score_overview](read/ja/sdk/reference/rust/score.md#inspect_score_overview)

#### 機能の有無で選ぶ場面

サビのノートの強さを変更して保存するなら、TypeScript／JavaScript版かPython版の対応する編集・保存APIを使います。C++とRustの上の例で取得できるのは表示や確認に使う情報です。外部ツールを探す段階では、C++版のVST3発見草案により、ホストがコンポーネントに対応操作の説明を照会できます。編集を採用して保存するのはホストです。 [VST3発見草案](read/ja/spec/6.0/OSTF_TOOLS_DRAFT.ja.md)

<details>
<summary>操作別の対応表を見る（Lite・Core・OSTFP・Tools・DSP）</summary>

![操作別のSDK対応例](images/structure/ja/sdk-operations-matrix.svg)

[TypeScript · expandLite](read/ja/sdk/reference/typescript/migrate.md#expandlite) · [JavaScript · openProject](read/ja/sdk/reference/javascript/archive.md#openproject) · [Python · negotiate_draft_tool](read/ja/sdk/reference/python/tools.md#negotiate_draft_tool) · [C++ · IToolDiscovery](read/ja/sdk/reference/cpp/tools.md#itooldiscovery) · [Rust · inspect_score_overview](read/ja/sdk/reference/rust/score.md#inspect_score_overview)

</details>

<a id="apiを仕様分野から引く--find-apis-by-area"></a>

## APIを仕様分野から引く

各言語の索引では、APIを扱うデータ別に探せます。複数の形式を扱う操作は各分野に掲載します。C++とRustはプレビューです。適合性は形式系列・版・操作ごとに確認します。

[TypeScript](read/ja/sdk/reference/typescript/README.md#by-area) · [JavaScript](read/ja/sdk/reference/javascript/README.md#by-area) · [Python](read/ja/sdk/reference/python/README.md#by-area) · [C++](read/ja/sdk/reference/cpp/README.md#by-area) · [Rust](read/ja/sdk/reference/rust/README.md#by-area)

<a id="lite"></a>

### コード進行とメロディー（OSTF Lite）

セクション名、小節数、コード進行、メロディーをJSONで交換します。コード進行を表示するだけならLiteを直接読めます。 [詳しく読む](read/ja/sdk/reference/python/migrate.md#read_lite_note_window)

<a id="core"></a>

### Core

ノート、和声、テンポ、記譜、歌詞・歌唱・コーラスのトラック、演奏順をScoreに記録します。曲中の位置（演奏順に展開する前の位置）と、各回の演奏位置を区別できます。 [詳しく読む](read/ja/sdk/reference/python/score.md#read_core_visit_note_window)

<a id="project"></a>

### OSTFP

ZIPを開き、ManifestでScore、付随文書、素材を特定します。Scoreだけを抽出すると、他のメンバーは抽出結果に含まれません。 [詳しく読む](read/ja/sdk/reference/python/archive.md#open_project)

<a id="production"></a>

### Production Session · Audio Model

機器、ルーティング、テイク、オーディオの配置を記述します。Audio Modelは素材と非破壊編集の計画を結びます。レンダー前にエンジンの対応操作を確認します。 [詳しく読む](guides/ja/audio.md)

[トラックのフリーズと解除](read/ja/spec/6.0/TRACK_FREEZE_DRAFT.md)

<a id="sound"></a>

### Musical Expression · Portable DSP

曲中の位置（演奏順に展開する前の位置）で表情カーブを読んだり、対応するDSPグラフをデコード済みPCMに適用したりします。グラフは処理内容を記述し、レンダラーがサンプルを生成します。 [詳しく読む](read/ja/sdk/reference/python/audio.md#render_portable_dsp_serial)

<a id="session"></a>

### Distributed Session

共有する曲・位置・状態と参加者ごとの操作権限を扱います。通信や音声配信にはホストが選んだ方法を使います。 [詳しく読む](guides/ja/sessions.md#session)

<a id="exchange"></a>

### Efficient Exchange

不足する素材の部分取得、編集提案と確定結果の交換を行います。更新のたびにプロジェクト全体を再送する必要がありません。 [詳しく読む](read/ja/sdk/reference/python/exchange.md)

<a id="generation"></a>

### Generation

[AI接続・切断の仕様と図解](../spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md)

入力素材、編集可能範囲、返された候補を関連付けます。採用記録から、どの候補が曲に組み込まれたかをたどれます。 [詳しく読む](read/ja/sdk/reference/python/generation.md)

TypeScriptとPythonのSDKは、コード進行とフレーズの候補をオフラインで生成できます。ホストで候補を確認し、採用した変更をプロジェクトに反映します。 [構成図と実装計画](MUSIC_GENERATION_ENGINE.ja.md)

承認された最初のSDK実装では、TypeScript／JavaScriptとPythonで単体Core 6.0.0に対する4小節のコード進行をオフライン生成できます。呼び出し側のProviderにも同じ候補検証を使い、確認用の別Coreを作れます。既存OSTFPでは、ZIPとCore両方の同一性を確認し、対応するProduction Sessionの参照を更新して添付素材を保持できます。実AI接続は後続の開発対象です。 [オフライン和声のAPIと実行例](read/ja/sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

<a id="tools"></a>

### OSTF Tools

任意の草案で、ツールの発見、対応操作の合意、編集提案を扱います。確定した編集は通常のScoreに保存できます。Plugin ContextとVST3の発見手順にはそれぞれの契約があります。 [詳しく読む](read/ja/sdk/reference/python/tools.md#negotiate_draft_tool)

[DAW間の編集互換プロファイル](read/ja/spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)

[OSTF Toolsの仕組み](guides/ja/tools.md)

<a id="daw-extensions"></a>

### DAW拡張機能のOSTF連携

**OSTF非対応DAWでも、プラグイン自身が対応するCoreやOSTFPを開き、外部ファイルとして保存できます。** たとえば歌唱音源は、OSTFのメロディーと歌詞を読み、歌声をDAWのミキサーに返します。複数のプラグインで同じ曲を編集するときは、互換性のある共通の管理役へ明示的に参加します。管理役が編集の確定、Undo、外部OSTFの保存を担当し、DAWプロジェクトは別に保存します。

| 動作する環境 | 曲の管理と編集の確定 |
| --- | --- |
| 対応ホストで動くOSTF Tools | DAWが開いている曲を管理し、Toolの提案を確定して保存・Undoを扱う。 |
| OSTF非対応DAWで動くOSTFプラグイン | 単独ならプラグインが取込データを管理し、共有時は管理役が共通のOSTFを管理する。DAWはプラグインを起動して音声を受け取る。 |

位置づけは実行時の相互運用仕様案です。SDKは同一プロセス内の管理役に対応しており、独立したプラグイン間の通信や実DAWとの接続は検証課題です。

[インストラメント・エフェクト・M4LなどのOSTF相互運用仕様案](../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md)

[OSTF非対応DAWでのファイル保存とプラグイン間共有](../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md#external-session)

[OSTF非対応DAWでOSTFを使う図解](guides/ja/external-ostf.md)

<a id="assurance"></a>

### Implementation Profile · Reproducibility

実装が宣言した文書の版と対応操作を調べます。Evidenceで、特定の入力に対する観測結果を参照できます。 [詳しく読む](read/ja/sdk/reference/python/evidence.md)

<a id="sdk"></a>

### SDK

原本のバイトを保持し、ハッシュや診断を取得します。対象バージョン、上限、エラー条件は操作別のリファレンスを参照してください。 [詳しく読む](read/ja/sdk/reference/python/bytes.md)

[OSTF 6.0.0](read/ja/spec/6.0/SPECIFICATION.md) · [形式系列と移行](read/ja/spec/6.0/COMPATIBILITY_AND_MIGRATION.md)

<a id="edition-and-file-versions"></a>

## 旧版ファイルとの互換性

**OSTF 6.0は規格一式の名前です。** 楽曲を作る人は、渡したい内容に合わせてLite、Core、OSTFPを選べます。版番号を意識するのは、主に読み書きするソフトを実装するときや、古いソフトと交換するときです。

- **OSTF 6.0で追加・拡張** — たとえば、プロジェクト内のファイル名を照合し、同じパスとして衝突する組み合わせを検出する規則を定めました（D6-111）。6.0で採用した変更はこの区分に掲載します。
- **OSTF 5.4から継承** — たとえば、Liteでコード進行を渡す方法は6.0でも使えます。旧版で定めた意味を保つ項目です。これだけで5.4のアプリが6.0のプロジェクト全体を開ける保証にはなりません。

OSTF Toolsのように正式採用前の提案には「草案」と表示します。

5.4で追加されたLiteは6.0にも継承されています。Coreは5.3の正式規格にも登場する、従来の .ostf です。

5.3・5.4・6.0の各Coreスキーマに、この参照を記録する欄があります。Python SDKの単体Core移行では、5.3は入力版が対応外、5.4も外部素材が未検証なら変換を保留します。いずれの場合も、元ファイルと素材フォルダはそのまま利用できます。

WAVの照合とスコアの移行は別の操作です。録音を参照する5.4の単体CoreでWAVの一致を確かめても、スコアだけを受け取る既存の移行APIでは `/resources/0` に `standalone-resource-unverified` が残ります。元のスコアと録音フォルダは引き続き一緒に開けます。素材宣言のないスコアは、対応範囲内で既存の移行経路を使えます。

開発版SDKでは、旧版の単体スコアと録音を一緒に渡して移行することもできます。Daybreakなら、5.4のスコアと、素材ID `daybreak.preview` に対応するWAVを渡します。変換後のCore 6.0も同じ `song/base.wav` を参照します。新しいスコアを元と同じフォルダに保存するか、別の場所に渡すときは録音フォルダも一緒にコピーします。サンプルは結果をメモリ上で確認します。

[Daybreak · Core 5.4](../examples/sdk/workshop/daybreak-legacy.ostf) · [JavaScript](../examples/sdk/workshop/upgrade-with-media.mjs) · [Python](../examples/sdk/workshop/upgrade-with-media.py)

<details>
<summary>ファイルを読み書きする人向け：実ファイルに入る番号と移行手順</summary>

| ファイル／用途 | 実ファイルで照合する値 | 何を判断するか |
|---|---|---|
| OSTF Lite（.ostfl） | `format: "OSTF-Lite"`, `version: "1.0.0"` | Liteの読み取り規則を選ぶ |
| 単体のOSTF Coreファイル | `format: "OSTF"`, `version: "6.0.0"` | Coreの構造と意味を選ぶ |
| 6.0のOSTFPプロジェクト | `packageVersion: "2.0.0"`, `score.version: "6.0.0"` | 梱包目録と、中に入るCoreファイルの読み取り規則をそれぞれ選ぶ |
| 旧5.4のOSTFPを開く場合 | `packageVersion: "1.4.0"`, `score.version: "5.4.0"` | 既存プロジェクトを従来の規則で読む |

番号を分けているのは、たとえば梱包目録だけが変わったときにも、ノートやコードの解釈や以前のファイルとの交換を保つためです。6.0のプロジェクトへ書き出す場合は、SDKでLite 1.0.0を展開してCore 5.4.0を得たあと、Core 6.0.0へ明示的に移行します。JSONの数字だけを変えると、内容と読み取り規則が食い違います。SDKのリリース番号はライブラリの配布版を表します。 [正式規格](read/ja/spec/6.0/SPECIFICATION.md) · [文書ごとの対応表](read/ja/spec/6.0/CONFORMANCE_AND_VERSIONING.md)

</details>

<details>
<summary>サンプルの版を確認する</summary>

`a-path-into-the-chorus.ostfp` はCore 6.0.0／Manifest 2.0.0、`04-portable-dsp.ostfp` はCore 5.4.0／Manifest 1.4.0を使っています。

</details>
