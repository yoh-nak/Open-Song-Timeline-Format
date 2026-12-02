<a id="開発引き継ぎ記録"></a>
# 開発・検証の引き継ぎ記録

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-014.md) [![日本語](../../../images/nav/lang-ja.svg)](PROGRESS-014.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-014.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-014.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../PROGRESS.md)

[記録一覧](PROGRESS.md) · 1301–1331

## OSTF Toolsの仕組みを5枚の図で解説

発見と合意、編集の確定、別Toolへの同期、VST3の搬送、保存先を4言語で図解した。

[OSTF Toolsの仕組み](../../../OVERVIEW.ja.md#tools)

## OSTF Toolsの同期クライアントをSDKに実装

TypeScriptとPythonのTool側に、最新改訂に基づく再取得、古い応答の破棄、切断時のビュー無効化を追加した。両言語で同じ和声編集とUndoを実行し、古い応答や別の購読の応答が表示用ビューに入らないことを確認した。実VST3でも古い応答の拒否、重複通知、読み取り権限を変更した再接続を確認した。正式リリースは保留。

[Tool側の同期手順](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#using-the-sdk-in-the-tool)

## OSTF Toolsの同期ホストをSDKに実装

TypeScriptとPythonに読み取り範囲付きの購読・改訂通知・スナップショットを追加した。和声を編集しても、ノート側の選択を維持しながら内部の和声が更新され、Undoも新しい改訂として届くことを両言語で確認した。正式リリースは保留。Windowsで同じVST3を2インスタンス開き、編集とUndoで両方のビューが更新されることを確認した。独立したDAWでの確認は残る。

[プロジェクト同期仕様](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md)

## 開いているOSTF Toolsのプロジェクト同期を策定

同じプロジェクトの変更を、画面の表示範囲にかかわらず購読中の全Toolに通知する仕様を追加した。各Toolは許可済みの背景データを自動更新し、古い提案は確定できない。SDKの購読処理とVST3への接続は未実装。

[プロジェクト同期仕様](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md)

## 第三者DAW向けの受け入れ手順を公開

実VST3の共通試験に外部ホストを接続し、DAWの保存・再読込・Undoを照合できるようにした。参照ホストを外部入口に接続して試験器を確認した。第三者DAWの適合結果は、そのDAWのアダプターで同じ試験を実行して取得する。

[第三者DAWの試験手順](../examples/sdk/tools-editing/README.md#run-a-third-party-host-adapter)

## 実VST3の共通提案とSQLiteのUndoを検証

匿名のWindows VST3から共通IIDで3操作の提案を受け取り、単体CoreとOSTFPで比較した。Python参照ホストではSQLiteを再接続し、古い改訂の拒否、Undo後の原本一致と別プロジェクトの維持を確認した。第三者DAWでは、同じ試験入力を実際の編集とUndoに接続して検証する工程が残る。

[実VST3試験の再現手順](../examples/sdk/tools-editing/README.md#run-the-windows-vst3-comparison)

## 共通のOSTF Toolで2つの参照ホストを照合

同じ試験用ToolをJavaScriptとPythonの参照ホストに接続し、単体スコアとOSTFPで編集・再読込・Undoを比較した。次は共通提案の実プラグイン搬送と、独立DAWの保存・Undoへの接続を検証する。

[2ホストの再現手順](../examples/sdk/tools-editing/README.md)

## OSTF Tools編集プロファイルを策定

2つのDAWで同じToolのノート操作と音階追加を確定・保存・再読込するための共通契約を定義した。次は参照ホストに共通経路を接続し、同じToolと入力を使って2ホストの結果を比較する。

[編集プロファイル](../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)

## フリーズと解除の保存仕様

Production Sessionのフリーズ状態、レンダーの参照、元トラックを維持する切替、解除と失敗時の扱いを定義した。構造検査はJSONスキーマ断片で行う。SDK実装と実音声の往復試験は次工程。

[フリーズ仕様](../spec/6.0/TRACK_FREEZE_DRAFT.md)

## JSON構造図を4言語化し形式一覧と照合

英語・日本語・スペイン語・簡体字中国語の全項目図を生成した。規格の19系統と固定JSON入口7件を索引に載せ、既存の57スキーマに開発草案13件とOSTF Toolsの実行時メッセージ図を追加した。

4言語で同じ項目番号と参照先を確認した。SDKの実行試験は対象外。次にスキーマを更新する際は、追加・変更した説明文の翻訳と全項目図を一緒に更新する。

[JSON全項目図への入口](../../../OVERVIEW.ja.md#schema-trees)

## 全JSONパラメーターを仕様書の画像として図示

全階層、スキーマの説明、参照先の番号を画像内に配置した。索引から形式別の全項目図とファイル間の参照図を開ける。

[JSON仕様の全項目図](../../../images/schema-diagrams/README.md)

## 全JSONパラメーターの参照ツリーを生成

スキーマから現行版の項目ツリーを生成するようにした。追加のオフライン版には、OSTF Liteなど5.4で固定した全スキーマも収録する。

[JSONパラメーターのツリー](../../../OVERVIEW.ja.md#schema-trees)

## MIDI・楽譜の変換とプラグイン状態を図解

MIDI 2.0、表現制御、DAWproject、MusicXML、楽譜記号、プラグイン状態を6枚で図示した。楽譜記号を保持し、再生値の生成過程を記録する変換設計を追加した。

[変換と再生の設計](../../../guides/ja/score.md#format-exchange)

## 歌唱データと歌唱ソフトへの受け渡しを図解

声部と歌詞の時間関係、歌唱表現の保存、Synthesizer VとVOCALOIDへの受け渡し設計を3枚の図で説明した。製品別のプロジェクト変換と実機での往復は未検証。

[DAW](../../../guides/ja/score.md#vocal-arrangement)

## 曲とDAWの保存項目を図示

実際のデモを使って、曲のtick、クリップ内のノート位置、原音のフレーム、ZIP内の素材参照を図示した。再生中のトランスポートと、反復演奏・テイク・オートメーションの保存項目も追加した。

[DAW](../../../OVERVIEW.ja.md#song-storage)

## トラックからミキサーへの接続を図示

トラック、MIDIイベント、歌唱情報、音源、録音入力、ミキサー設定、バスのつながりを4言語で図示した。配布例で同じチャンネルの通常出力とセンドを確認できる。

[DAW](../../../OVERVIEW.ja.md#track-connections)

## 2つのチャンネルから同じバスへ送る

メロディーと録音から同じパラレルバスへ送れます。センドIDは、無効なセンドも含めてミキサー全体で一意にします。同じIDが現れると、後から現れたセンドの位置を duplicate-send-id で示します。

[two-sends.ostfp](../../../../examples/sdk/mixer-sends/two-sends.ostfp)

## 歌唱レーンとサーバーでの呼び出しを図示

全体像の図にメロディー・コーラス・表示歌詞・発音歌詞と保存先を追加した。C++でOSTFP、RustでCoreを開き、どちらも曲名とトラック名をブラウザーに返す流れを示した。

[DAWのトラック](../../../OVERVIEW.ja.md#daw-tracks) · [サーバーの経路](../../../OVERVIEW.ja.md#choose-sdk)

## DAWのトラックとマスターの保存先

DAWの5つのレーンをLite・Core・Production Sessionの保存項目と対応させた。制作文書付きの例ではメロディーと録音が同じmasterへ送られ、スコアだけの例には制作文書がない。Windowsの画面を使わないC++・Rustの使用例で同じ曲名とトラック名を読み取った。Webの窓口はアプリ側が用意する。

2枚の図を4言語で描画し、文字が枠内に収まることを確認した。Core原本の時計を読む実装は、Windows、Linux、macOSでCI全5ジョブが合格した。

[DAW](../../../OVERVIEW.ja.md#daw-tracks) · [SDK](../../../OVERVIEW.ja.md#choose-sdk) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46472468393)

## スコアに保存したテンポでオーディオの境界を求める

Windows上で、元の十進数から独立に計算した分数との比較と不正入力の拒否を含む65件に、C++とRustの使用例がそれぞれ合格した。ファイル読み込みを共通化したC++の録音素材の照合例も54件すべて合格した。

`develop` · `e4a6a75c3bdd380332c337fc57b7b6444ac57fe6` · [selection_frames.cpp](../../../../examples/sdk/selection_frames.cpp) · [check_native_sample_frames.py](../../../../tools/check_native_sample_frames.py)

## オーディオの選択境界で端数フレームを保持する

Rustで原本の十進テンポを読み、44100 Hzで最初の1 tickが441/10フレーム、2拍全体が63504/1フレームになることを確認した。Windowsのライブラリ試験は22件合格し、外部フィクスチャ用の10件をスキップした。実行例はC++用の参照ベクトル112件と、独立に分数計算した72件に一致した。

Lite拡張子改訂のCIはWindows・Linux・macOSで全5ジョブが合格した。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46464967447)

`sdk/rust/src/score_frames.rs` · [selection_time.rs](../../../../sdk/rust/examples/selection_time.rs)

C++の概要APIはBPMをdoubleで保持し、その格納値に対する正確なフレーム数を返します。480 PPQ・44100 Hz・120.1 BPMの1 tickでは、C++の概要からは64651283713228800/1408547695956241、Rustで原本を読むと55125/1201です。120 BPMならどちらも735/16です。

## Liteの曲を .ostfl で保存する

6.0系のdevelopでは、新規Liteの曲を `.ostfl` で保存します。5.4の例で使われた `.ostfl.json` も引き続き開けます。変わるのはファイル名だけです。

改名した5曲と5.4の原典例1曲を両SDKで展開し、曲の内容が一致した。6曲ともPython CLIでLiteに書き戻して再展開し、同じ内容を確認した。改名した5ファイルのSHA-256は元の値と一致した。

[D6-112](../spec/6.0/SPECIFICATION.md#lite-filename) · [practice.ostfl](../../../../examples/sdk/practice.ostfl)

## Rustで選択区間の秒数を読む

Rustプレビューで、62.5 BPMと125 BPMにまたがる2拍を1.44秒と計測した。Windowsのライブラリ試験は20件合格し、別途フィクスチャを要する10件はスキップした。

`sdk/rust/examples/selection_time.rs` · `examples/sdk/decimal-clocks.candidate.ostf`

## 3拍子の2小節を試す

3拍子の2小節を図示し、導入済みの両SDKで展開と逆変換を実行した。復元した演奏データが一致し、Python CLIのレポートは入出力の実バイトに一致した。重複キー、丸められる数値、変更されたID、セクション外のノート長、曲の言語一覧と歌詞の言語の区別を含む追加の9ケースも各SDKで確認した。

`develop` · `cd759baa2ef54e38246f9b3a2e241b51262030c1` · [practice.ostfl.json](../../../../examples/sdk/practice.ostfl) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46456710895)

## 曲を切り替えても変換元を特定する

JavaScriptの公開変換API 5種と、プロジェクトの書き出しを拒否する場合を試験した。ホストの選択ファイルを呼び出し直後に切り替えても、継承したgetterで渡したURI、エラー時の元ファイル、プロジェクト内のスコアの位置が書き出し開始時の値に一致した。

`develop` · `a7fa0b1357a765890fa2a7adc82e9144454a4bf3` · [CoreからLiteへ](../../../guides/ja/score.md#lite-projection)

## 開いたファイルから書き出し操作を選ぶ

単体スコアとスコアだけのプロジェクトを区別する対応宣言を両SDKに追加した。宣言と選択を確認する試験は各言語2件とも合格した。前工程で時間切れになったCLI試験は同じ配布物を使った再実行で合格した。別のJavaScript試験で、書き出し中にファイル選択を変えると、元のスコアの識別情報に変更後のURIが付くことを確認した。次は呼び出した時点の入出力URIを保持する。

`develop` · `b536d10f874b7bba55a964ae67b3ff1cef4998c7` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46454156801)

## スコアだけのプロジェクトから4つのコードを渡す

JavaScriptとPythonで music/rehearsal.ostf に置いたスコアから4つのコードを書き出し、許可した省略項目を1件ずつ記録した。言語一覧の省略が未許可の場合、プロジェクトIDが違う場合、付随文書がある場合の拒否を確認した。出力のSHA-256は各SDKが実際に生成したバイトから求める。TypeScriptの厳密な型検査でも成功レポートの省略項目を読めるようにした。

`develop` · `2729f05d02fe1c08832d94bfa01b1fd300c4d8b7` · [rehearsal.ostfp](../../../../examples/sdk/lite-projection/rehearsal.ostfp) · [TypeScript](../../../../examples/sdk/lite-projection/list-omissions.mts)

## Liteに書き出せないときに元の曲を残す

副題だけを省略する設定では、以前の両SDKは言語一覧の位置だけを返し、拒否レポートがなかった。開発版は元データ全体の識別情報、指定された方針、残った拒否理由を記録する。JavaScript・Pythonで既存の厳密変換を含む対象試験各3件が通った。4言語の手順は同じコード進行の図を共用する。次はスコアだけを収録したOSTFPで明示的に省略項目を選べるようにし、元のパッケージの識別情報とスコアのメンバーパスを検証する。

Windowsで導入したnpmパッケージとwheelは同じ拒否レポートを返した。サンプルのスコアとレポートはそれぞれのスキーマに適合した。スコアだけを収録したプロジェクトでも両方の厳密変換はアーカイブを識別し、サブフォルダにあるスコアの副題と言語一覧を指した。

`develop` · `50329c68d0b4109ec9e783446480d2a85db77d4f` · [CoreからLiteへ](../../../guides/ja/score.md#lite-projection) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46446500277)

## 候補版の回帰試験でインストール先のValidatorを使う

混在PCMの例と監査記録の交換はd15fae7cで全5ジョブに合格した。9b6edad0では候補版に追加した隔離試験がソース側のValidatorを呼び出し、ソースをビルドしていないLinux環境で停止した。グラフと監査記録の両方を、検証対象のnpmパッケージが提供するValidatorで調べるように修正した。

修正後のWindows配布試験では、npmとwheelの隔離インストールから回帰試験まで完了した。今回は所有者の指定によりdevelopでの開発を継続し、正式公開は保留する。

次のLite工程に向け、曲の副題と言語一覧を両方持つスコアで、副題だけを省略するよう指定した。言語一覧の位置は返ったが、入力を識別する拒否レポートは得られなかった。次は入力の識別情報、省略方針、拒否理由、Lite出力がないことを両SDKで検証する。

`develop` · `9b6edad0e4ed9ebae31e96e31db6348b0e4b2523` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46442330128) · [SDK 0.11.0](releases/SDK-0.11.0.md)

## RMSで小さな差を保持し、候補版の配布範囲を確定

d15fae7cでは、最大振幅差33個の後に最小差34個を並べると、RMSが1.4036199695327995に丸められた。許容値1.4036199695328では、サンプル対を逆順にするだけで合否が変わった。修正後の両SDKはどちらの順序でも1.4036199695328022を返し、整数とDecimalによる独立計算と一致した。観測の回帰試験をパッケージ導入後にも実行するようにした。

候補版SDK 0.11.0はクリーンなコミットに対して検証する。3つのCI環境でインストール後の版・対応宣言、単体とプロジェクトのPCM例、監査記録の双方向交換を確認し、配布用ソースZIPの収録内容とチェックサムを照合する。候補版の収録内容を固定した後は、残っている共通操作の開発に進む。

`develop` · `d15fae7cbd2784ecee85140c40f5e756a5c8617b` · [SDK 0.11.0](releases/SDK-0.11.0.md) · [JSON](../../../../sdk/fixtures/pcm-depth-comparison.json)

## チャンネル数が違う録音の監査記録をSDK間で交換

WindowsにインストールしたJavaScript・Python SDKで、24ビットのステレオと16ビットのモノラルを使うテスト用プロジェクトからそれぞれ監査記録を出力した。各Validatorは相手が保存した記録を読み、プロジェクトと両録音の識別情報を照合し、入力に問題のある6ケースも正しく拒否した。ピーク差・RMSの計算結果は生成していない。4言語のガイドに、2フレームの値から比較を中止する理由を読み取れる図を追加した。

dedc7a76の配布CIでは、新しい実行例を追加した3つの言語別APIページが以前のテストを指していたため、生成物の一致確認で停止した。APIページと各言語版を再生成した。次は修正後の配布CIを確認し、録音比較の範囲で候補版を固定する。

`develop` · `dedc7a76b634dabfc701859163acb0b722b08ff0` · [PCM](../../../guides/ja/audio.md#pcm-depth) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46440432406)
