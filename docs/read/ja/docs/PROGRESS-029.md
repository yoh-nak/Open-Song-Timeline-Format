<a id="開発引き継ぎ記録"></a>
# 開発・検証の引き継ぎ記録

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-029.md) [![日本語](../../../images/nav/lang-ja.svg)](PROGRESS-029.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-029.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-029.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../PROGRESS.md)


[五線・小節位置検出 0.1.0-rc.1 プレビュー](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[記録一覧](PROGRESS.md) · 2801–2900

## AAXを操作対象から外し、保存済みデータを保持することを検証

候補npmとwheelで、既存のAAXデバイス情報と状態を読み取れ、同じファイルのVST3状態を更新してもAAX側と素材を保持できることを確認した。AAXを直接更新する要求は両版で拒否した。 [プラグイン状態のAPI](../sdk/API_REFERENCE.md#replace-saved-plug-in-state)

## 候補npmとwheelで実VST3のProject SyncとUndoを確認

インストール済みの候補SDKを使い、実VST3の提案から編集・保存・Undo・Redo・再読込までの11段階と、書き出した7つのOSTFPを照合した。保存後に別プロセスで開き直し、古い提案や購読が影響しないことも確認した。 [Project Syncの検証手順](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

## 別リポジトリのDAWで実VST3から編集済みコピーを保存

Windowsの既存DAWビルドで、ノート分割・スケール提案と範囲指定のベロシティ編集を実行した。Core 5.4と6.0の単体スコアとOSTFPを使った16ケースで、保存済みコピーを開き直し、元ファイルと変更対象外の同梱ファイルを照合した。

## DAWの実行ファイルと操作ログを検証報告に記録

OSTF Toolsの起動検証で、DAWの実行ファイルと操作ログのSHA-256を一緒に保存し、後から照合できるようにした。 [外部ツールの検証手順](../examples/sdk/tools-editing/README.md#verify-a-daw-integration-against-a-recorded-source-revision)

## SQLite保存の応答前に終了した場合の復旧を検証

正式版と候補版のnpm・wheelを交差させた4通りで、保存確定後に書き込みプロセスを終了させた。別のSDKで保存済みOSTFPを開き、保持した識別情報から保存記録を確認できた。 [正式配布との照合](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

## npmとwheelの間でOSTFPとSQLiteの保存記録を引き継ぐ

正式版と候補版を交差させた4通りで、編集済みOSTFPを再読込し、保存記録を照合して元のバイト列に戻した。Python側は工程ごとに別プロセスで実行した。 [正式配布との照合](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

## 正式版と候補版の間でSQLiteの保存を引き継ぐ

編集済みOSTFPとその保存記録を、正式版と候補版の両方向で再接続して確認した。古い改訂への書き込みは拒否され、元のOSTFPを新しい改訂として復元できた。 [正式配布との照合](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

## 正式版と候補版でOSTFPの編集と再読込を検証

同じTypeScriptコードでOSTFPのノートのベロシティを80から96に変更し、開き直して確認した。元のアーカイブを保持し、変更前の識別情報やベロシティを使った再編集は両方のSDKが拒否した。 [正式配布との照合](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

## 正式版と候補版で既存のTypeScriptコードを検証

公開npmルートを使う同じコードを、正式版0.12.0とWindowsの候補版で型検査・実行した。CoreとOSTFPの読取で音高69を取得し、OSTFPにまとめたスコアのバイト列も一致した。 [正式配布との照合](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

## 正式版と候補版でPython APIの引数を照合する

公開名に加えて、位置引数の順序、キーワード名、引数の種類と省略可否を照合した。Windowsの候補wheelで正式版0.12.0の557件を確認し、試験用のコピーではキーワード名の変更と必須引数の追加を検出した。 [正式配布との照合](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

## Windowsの配布検査を通しで実行し成果物を照合

隔離したnpmとwheelで、機能別API、CLI、OSTF Tools、候補CoreとOSTFPの往復を確認した。公開用の18スキーマと規格本文の配置を再生成し、配布報告書・パッケージ・検証ログも照合した。実行元は変更を含むローカルの作業ツリー。 [配布検証の手順](RELEASE_POLICY.ja.md)

## WindowsでRustとPortable DSPの公開入口を検証

Rustの通常試験、機能別API、候補OSTFPの読取で計34件を確認した。Portable DSPをC ABI付きでビルドし、インストール先から独立したC++とCのサンプルを実行した。Cライブラリーの公開シンボル64件と機能ID35件も照合した。 [機能別API設計](../sdk/API_ARCHITECTURE.ja.md)

## 録音付きスコアの移行をConversion APIから呼ぶ

TypeScriptとPythonのConversionから、録音素材と単体Core 5.4を渡してCore 6.0へ移行できる。既存のルート入口と同じ関数を使い、録音の相対パスとバイト列を保持する。 [機能別API設計](../sdk/API_ARCHITECTURE.ja.md#conversion-entry-points)

## OSTF Toolsの起動記録に使用したSDKを残す

参照ホストが読み込んだSDKのモードと、配布物を使った場合の名前・版・内容のSHA-256を記録する。Windowsでnpmとwheelを使った26ケースを収録し、再照合した。 [外部ツールの検証手順](../examples/sdk/tools-editing/README.md#verify-a-daw-integration-against-a-recorded-source-revision)

## 配布SDKでOSTF Toolsの発見と外部起動を検証する

参照ホストから隔離インストールしたnpmとwheelを指定できるようにした。指定先が存在しない場合は起動前に失敗する。 [外部ツールの検証手順](../examples/sdk/tools-editing/README.md#verify-a-daw-integration-against-a-recorded-source-revision)

## 保存の読み直しで改訂番号と照合したバイト列を結び付ける

TypeScriptとJavaScriptのチェックポイント復旧で、保存後に読み直した改訂とバイト列を一組として保持する。読み直しの応答がバイト照合中に再利用されても、別の改訂番号を成功として返さない。 [保存の照合](../sdk/API_REFERENCE.md#sqlite-save-receipts)

## SQLiteの保存と保存記録を同時に確定する

JavaScriptとPythonのSQLiteアダプターで、保存記録が消失した場合にチェックポイントの変更も取り消すようにした。保存済みの改訂と元のバイト列はそのまま読み出せる。 [SQLiteの保存記録](../sdk/API_REFERENCE.md#sqlite-save-receipts)

## Project Syncの照合で曖昧な観測値を拒否する

保存・再読込の検証器が、トレースや報告の重複JSONキー、数値に丸め誤差が出る入力、ノート位置として記録された真偽値を拒否する。保存済みの参照ホストのVST3記録を再照合した。 [Project Syncの検証手順](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

## Windowsでnpmとwheelの配布検査を完了する

隔離インストールした両SDKでCLI、OSTF Tools、変換・往復、候補スキーマを確認した。公開用の18スキーマを再生成し、配置の一致と配布報告の照合も完了した。今回の記録はローカルの開発状態に対応する。 [配布検証の手順](RELEASE_POLICY.ja.md)

## ノート分割とスケール追加で呼び出し時の変更案を保持する

TypeScriptとJavaScriptのCore・OSTFP編集で、保存開始後に呼び出し元が変更案のバッファーを再利用できるようにした。ノート分割の選択と新規ノートID、OSTFPのZIP上限、Coreの元データ照合も開始時の指定を保つ。 [編集API](../sdk/API_REFERENCE.md)

## ベロシティの一括編集とComp出力編集で呼び出し時の入力を保持する

Core・OSTFPの一括編集とComp出力編集にも入力の保持を適用した。呼び出し後に選択や変更案が変わっても元の編集を保存し、呼び出し時点で古いCore識別情報は拒否する。 [一括編集とComp出力編集](../sdk/API_REFERENCE.md)

## OSTFPのベロシティ編集は呼び出し時の変更案を保存する

TypeScriptとJavaScriptの単一Clip編集で、非同期処理を始める時点に対象・選択・ベロシティの値・ZIP上限を取り込む。処理中に呼び出し元が次の編集案を作っても、先に頼んだ編集の結果は変わらない。 [保存するAPI](../sdk/API_REFERENCE.md)

## 正式公開されたSDKの公開名を照合する

SDK 0.12.0の正式配布物とWindowsの開発ビルドを比較した。ルートとSQLite入口、JavaScriptの公開名311件、TypeScriptの宣言名467件、Pythonの公開名568件を維持している。SQLite入口の宣言は別に照合した。 [照合手順](../sdk/API_ARCHITECTURE.ja.md#正式配布の公開名を照合する)

## SDKの機能別入口と互換性を照合する

機能別APIの設計に、Studioの変換・出力・解析の移行条件と、変換結果・長時間ジョブの契約案を記録した。npmとwheelの配布検査は8つの入口すべてで主要な公開名とルートからの呼び出しとの同一性を確認する。 [機能別APIの設計](../sdk/API_ARCHITECTURE.ja.md)

## Portable DSPのWAVを宣言どおりの長さで確定する

PythonのWAV書き出しで、PCMの実バイト数を宣言したフレーム数と照合する。書き込み不足や余分なデータがあれば一時ファイルのまま破棄し、途中で作られた保存先も上書きしない。 [WAV書き出しの例](../sdk/portable-dsp/README.md#run-the-planar-chain-on-a-wav-file)

## Pythonから読み取り専用のチャンネル別音声を処理する

Portable DSPのPythonサンプルで、書き込み可能な出力を明示すると、読み取り専用のFloat32入力も使える。準備時のフレーム上限を確認してから入力をコピーし、書き込み可能なバッファーは借用する。 [チャンネル別バッファー](../sdk/portable-dsp/README.md#process-separate-channel-buffers)

## MusicXMLの冒頭テンポ取り込みを機能照会に追加する

JavaScriptとPythonのImplementation Profileに同じofferを追加した。MusicXMLとCoreの対応版、Coreの上限、冒頭テンポだけを扱う範囲を照会できる。 [冒頭テンポのAPI](../sdk/API_REFERENCE.md#import-an-opening-tempo-from-musicxml)

## TypeScriptのConversion APIでMusicXMLの冒頭テンポを取り込む

プレビューと候補生成をルートとConversionグループに公開した。インストールしたnpmパッケージから型を読み込み、拒否と候補ありの結果を区別して扱えることを確認する。 [冒頭テンポのAPI](../sdk/API_REFERENCE.md#import-an-opening-tempo-from-musicxml)

## TypeScriptもMusicXMLの冒頭テンポをCore候補に反映する

同じXMLとCoreからTypeScriptとPythonが返すプレビュー、変換結果、候補バイトを照合する。既存BPMや速度記号の十進数がわずかに異なる場合は、競合として検出する。 [テンポ候補の照合手順](../examples/sdk/musicxml-playback/README.md#generate-and-reopen-a-core-candidate)

## TypeScriptがMusicXMLのバイト列から冒頭テンポを読む

Node.jsで元のXMLを読み、Python版とテンポ情報と省略箇所を照合する。不正なUTF-8、DTD、壊れたXML、上限を超えた入力を拒否する。 [冒頭テンポの照合手順](../examples/sdk/musicxml-playback/README.md#generate-and-reopen-a-core-candidate)

## TypeScriptでMusicXMLの冒頭テンポ情報を抽出する

解析済みXMLから、再生テンポ、表示用の速度記号、省略箇所を求める処理を追加した。付点の換算と長い十進数を整数の比で計算し、Pythonのプレビュー結果と照合する。 [冒頭テンポの照合手順](../examples/sdk/musicxml-playback/README.md#generate-and-reopen-a-core-candidate)

## PythonのConversion APIでMusicXMLの冒頭テンポを取り込む

プレビューで得た2つのSHA-256を使って、元XMLと編集前のCoreを照合する。候補と省略箇所を受け取ってから、アプリが保存するかを決める。 [冒頭テンポのAPI](../sdk/API_REFERENCE.md#import-an-opening-tempo-from-musicxml)

## MusicXMLの冒頭テンポ処理をPython SDK内で共有する

MusicXMLの解析、取り込みのプレビュー、Core候補の生成をPythonパッケージに組み込んだ。参照コマンドは同じ処理を呼び、従来の入出力と診断を維持する。 [テンポ候補の参照例](../examples/sdk/musicxml-playback/README.md#generate-and-reopen-a-core-candidate)

## MusicXMLのテンポ候補を別のSDKで開く

配布検査でPythonの参照例が作る4件の変換結果をJavaScriptから照合する。候補のバイト列、元ファイルの識別情報、省略した要素の位置と、長い十進数表記が保たれることを確認する。 [テンポ候補を開く例](../examples/sdk/musicxml-playback/README.md#generate-and-reopen-a-core-candidate)

## MusicXMLのテンポ候補と省略の報告を照合する

参照例の変換結果は入力のMusicXML、編集前のCore、出力候補の識別情報を持つ。既定では報告された省略があると候補を返さず、明示的に許可されたときは省略箇所を添えて候補を返す。 [テンポ候補の参照例](../examples/sdk/musicxml-playback/README.md#generate-and-reopen-a-core-candidate)

## MusicXMLの冒頭テンポを取り込むときの診断

プレビューで、冒頭テンポと同じ方向指示にあるテキストや強弱記号の位置を報告する。元のMusicXMLをSHA-256で確認してからCoreの候補を生成する。 [テンポ取り込みの参照例](../examples/sdk/musicxml-playback/README.md#preview-an-import-into-an-existing-score)

## 機能別APIの入口を配布物から照合する

npmとwheelを隔離インストールし、既存の8グループから公開ルートと同じ値や関数を取得できるかを配布検査で照合する。Audio Processingは独立したPortable DSPの配布検査を使う。 [機能別公開API設計](../sdk/API_ARCHITECTURE.ja.md)

## Portable DSPの移設先からCとC++をビルドする

CMakeの配布検証で、ヘッダー、静的ライブラリ、DLLとインポートライブラリの参照先が指定したインストール先に収まることを確認する。Windowsで空白を含む独自のディレクトリ構成にインストールして移設し、CとC++の利用例をビルドした。 [Portable DSPのビルド手順](../sdk/portable-dsp/README.md#build-and-run)

## Portable DSPのチャンネル別バッファーの重複を検出する

C++のGain SmootherとDelayで、チャンネルに同じバッファーや範囲が重なるバッファーを指定した場合、音声やランプ・ディレイの状態を更新する前に拒否する。従来のC ABIでリンクした利用側プログラムも新しいDLLで実行できた。 [チャンネル別バッファー](../sdk/portable-dsp/README.md#process-separate-channel-buffers)

## OSTFPの一覧取得と外部素材の照合をメタデータから独立させる

5.4系と6.0系のOSTFPで、一覧に使わないManifestメタデータに高精度の値があっても、保存済みの文書と素材の一覧を取得できる。外部素材は呼び出し元が渡したバイト列を宣言と照合し、元のOSTFPを保持する。 [ホスト向けAPI](../sdk/API_REFERENCE.md#ostfp-host-inventory)

## オーディオ範囲とVisitのCompを編集してもManifestの精度を保つ

Audio Regionのクロップ・移動とVisitごとのCompの指定・解除で、ProductionのSHA-256を更新し、Manifestのメタデータにある編集対象外の十進数を元の表記で保存する。TypeScriptとPythonが同じ候補OSTFPを生成することを照合する。 [オーディオ編集API](../sdk/API_REFERENCE.md#stage-a-native-audio-region-crop)

## OSTFPの曲名と副題を編集してもManifestの精度を保つ

TypeScriptとPythonで、候補OSTFPの曲名・副題を変更するとき、関係するSHA-256を更新し、Manifest中の編集対象外の十進数を元の表記のまま保存する。曲名の変更と副題の追加・削除を、隔離した配布SDKでも検証する。 [編集API](../sdk/API_REFERENCE.md#extract-baseline-companions-for-migration-review)

## MusicXMLの保存検証でJSONの値と型を照合する

保存したManifest、Core、Productionを比較するとき、数値の精度を保ち、真偽値が数値に置き換わった場合は拒否する。数値として等しい表記は引き続き受理する。 [再検証手順](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md#replay-capture-report)

## MusicXMLの再生報告にDAWのビルドと操作ログを記録する

MusicXMLから再生した結果の報告に、DAWの実行ファイルと操作ログのSHA-256、指定のソースコミットを記録できる。再検証では、採取時に指定した条件を照合してから、保存済みOSTFP、WAVと承認記録を確認する。 [再検証手順](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md#replay-capture-report)

## フリーズの受入報告にDAWのビルドと操作ログを記録する

DAWの実行ファイルと操作ログのSHA-256、指定のソースコミットを採取報告に記録できる。再検証で同じファイルとチェッカーを照合し、採取したOSTFPと音声も確認する。 [DAW出力の検証手順](../examples/sdk/track-freeze/README.md#check-a-daw-capture)

## C++とRustのネイティブ読取記録を再照合する

ログと6本の実行ファイルを成果物として保存し、別の環境で試験件数、ファイルのSHA-256と記録したコミットを照合できる。Windowsの既存記録を再検証し、ログ、件数、実行ファイルの変更と、未コミットの作業ツリーから作った報告の候補版への紐づけを拒否することを確認した。 [配布検証の手順](RELEASE_POLICY.ja.md)

## 配布候補のCLI記録で移行と検証の結果を照合する

Windows・macOS・Linuxの成果物の再検証で、npmとwheelの移行結果とValidatorの診断記録を確認する。記録の一部を除いたログは、SHA-256を付け直しても検証器が拒否する。 [配布検証の手順](RELEASE_POLICY.ja.md)

Windowsで配布の一括検証を再実行し、隔離インストール、候補スキーマ、単体ScoreとOSTFPの往復を確認した。同じ配布物のハッシュ、パッケージ情報、記録した診断も再照合した。 [実行記録](../../../../STATUS.json)

## 配布SDKでLite変換とOSTFP検証の境界を確かめる

5.4のスコアだけを入れたOSTFPと、6.0のOSTFPを作り、それぞれのValidatorで検査して原本バイトを照合する。Lite変換は5.4の例でノート位置と音程を保持し、6.0の入力や精度を保てないテンポ値にはSDKエラーを返す。これらの条件をnpmとwheelの配布検証に組み込んだ。 [機能別API設計](../sdk/API_ARCHITECTURE.ja.md)

## RustプレビューにCoreとValidationの入口を追加する

既存の公開宣言を機能別モジュールからも参照できる。Windowsで外部クレートとしてビルドし、時間計算、素材の照合、エラーが従来の公開型と互換であることを確認した。 [機能別API設計](../sdk/API_ARCHITECTURE.ja.md) · [RustのAPIと使用例](../sdk/reference/rust/README.md)

## フリーズ解除の保存検証で微小なセンドゲイン変更を検出する

Production SessionとManifestの数値を丸めずに比較する。数値として等しい表記を受理し、PCM比較では従来の許容差を使う。Windowsで採取チェッカー30件とProject Syncチェッカー13件を確認した。 [DAWの出力を検証する手順](../examples/sdk/track-freeze/README.md#check-a-daw-capture)

## Project Syncの保存検証で微小なテンポ変更を検出する

ベロシティ編集以外の変更を調べるとき、Score・Production Session・Manifestの数値を十進数のまま照合する。同じ値の表記違いは受理し、浮動小数点への丸めで隠れていたテンポの変更も検出する。 [DAW向け検証手順](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

## MusicXML再生の採取結果を保存済み報告と照合する

保存済みのDAW検証報告から、OSTFP、WAV、保存履歴、MusicXMLとタイミング承認の記録を再検証できる。保存内容や音声が等しくても、元の採取ファイルとバイト列が異なればJSON診断で対象を示す。 [MusicXMLの再検証手順](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md#replay-capture-report)

## トラックフリーズの採取ファイルを保存済み報告と照合する

保存済み報告を指定して、フリーズ時のOSTFPとWAVを再検証できる。音声サンプルが同じでも、WAVのバイト列が変わった場合はハッシュ照合で検出する。 [DAWの出力を再検証する手順](../examples/sdk/track-freeze/README.md#check-a-daw-capture)

## Project Syncの報告にDAWの実行ファイルとログを記録する

DAWから受け取った書き出しと同じ報告に、実行ファイルとトランザクションログのSHA-256を記録できる。WindowsのSDK参照ホストと実VST3で11段階と7件のOSTFPを採取し、書き出しの取り込みとオフライン照合を確認した。 [DAW向けの検証手順](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

## 公開済みValidatorの拒否結果を保つ

6.0 OSTFPの再現性リソースに循環や存在しない依存先がある場合、SDK 0.12.0と同じエラーコードと終了コードを返し、文書と参照の位置も報告する。インベントリーはパッケージを開けた後に出力する。 [診断例](../examples/sdk/validator-diagnostics.ja.md#edition-package-validation)

## 公開済みのOSTFP検査インターフェースを保つ

SDK 0.12.0の公開npmとwheelを照合し、OSTFP検査の既存型とコンストラクターに必須項目が増えていたことを確認した。TypeScriptでは読込結果の型に音声フレーム・サイドチェーンの操作を持たせ、Pythonでは読込時に操作を設定する。従来の型と位置引数は引き続き使える。 [公開API設計](../sdk/API_ARCHITECTURE.ja.md)

## 6.0 OSTFPのGeneration Contextで拒否の位置を返す

生成文書のアクティブID・Scoreの参照・スナップショットのリソースIDで中断した場合、TypeScriptとPythonのValidatorが同梱ファイル名とJSON Pointerを返す。束縛の欠落、破損したZIP、異なる音楽状態には参照位置付きの診断を返す。 [診断例](../examples/sdk/validator-diagnostics.ja.md#generation-context-validation)

## 6.0 OSTFPの依存関係の診断位置を返す

TypeScriptとPythonのValidation API・CLIが、Reproducibilityの循環を同梱文書のJSON Pointer付きで報告する。33件の循環を持つ入力で32件と上限通知が返ること、読込APIが従来どおり拒否すること、検査中断時の位置をCLIで取得できることをWindowsで確認した。 [診断例](../examples/sdk/validator-diagnostics.ja.md#edition-package-validation)

## C++・Rustのネイティブ試験結果を個別に記録

ネイティブCIに、共通ケース数、Rustの試験件数、実行ファイルとログのハッシュを保存する処理を追加した。配布パッケージと独立DAWの検証は、それぞれ既存の記録で追跡する。

## C++とRustで同じOSTF入力を検証

WindowsでC++とRustをビルドし、両方で素材参照54件と音声フレーム位置74件を照合した。RustのCIに、ZIP32とZIP64、Manifestの素材束縛、5.4のDeflate例などを使う10件の試験をまとめて組み込んだ。

## 機能別APIの隔離インストールを照合

Windowsでnpmとwheelを作り直し、8つの機能別入口が公開ルートと同じ実体を参照することを確認した。CI指定のNode.jsとPythonでも、インストール済みの生成テストが両方とも通過した。

## DAWが出力したProject Syncの記録を直接検証

DAW側の試験で保存したトレース、OSTFP、VST3の要求と応答を、アダプターを起動せず検証できるようにした。取り込み後の報告には出力ファイルのハッシュを記録し、同じファイルを再検証できる。 [DAW向けの再現手順](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

## OSTF Toolsのネイティブ提案を保存結果と照合

参照ホストが受信したVST3の記述子、編集要求、提案の原文を保存し、確定したノート編集と照合できるようにした。状態付きVST3を用いたWindowsの参照試験で、保存・再読込・Undoと拒否時の保存状態を検証した。 [DAW向けの再現手順](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

## CLAPの再生記録と実行バイナリを照合

CLAPサイドチェーンの参照試験が使ったホスト実行ファイルとプラグインを保存し、保存・再読込の記録にある長さとSHA-256を照合する。比較結果には、バイナリ照合、再読込の要求、PCMの差を個別に記録する。

## サイドチェーン計測に実行時のバイナリを保存

サイドチェーンの計測に使った共有ライブラリとWAV検査ツールを証拠に含め、記録済みの長さとSHA-256を照合するようにした。別のライブラリによる再レンダーは引き続き個別に記録する。

## Portable DSPの旧Cクライアントで状態付き処理を検証

サイドチェーンのカーブ処理が加わる前のCクライアントを再ビルドし、旧DLLと現在のDLLで同じ実行ファイルを動かした。Windowsでディレイ、フィルター、サイドチェーン、先読みリミッターなどのクライアント内の検査が通過した。 [差し替え検証の手順](../sdk/portable-dsp/README.md#call-fixed-gain-through-the-c-abi-preview)

## Audio Analysisの機能別入口

既存のWAV比較とPCM監査を、TypeScriptとPythonのAudio Analysis入口にまとめた。PCM16とPCM24の2フレームを比較し、両方の隔離インストールでPCM24の最小刻み1つ分の振幅差が一致した。 [機能別API設計](../sdk/API_ARCHITECTURE.ja.md#audio-analysis-entry-points)

## Generationの機能別入口

和声・メロディー・ベース・リズム・フレーズの既存APIを、TypeScriptとPythonのGeneration入口にまとめた。両方の隔離インストールで3拍子のフレーズを生成し、採用結果のノート数を照合した。 [機能別API設計](../sdk/API_ARCHITECTURE.ja.md#generation-entry-points)

## Renderingの機能別入口

直列DSPグラフをPCMへレンダーする既存関数を、TypeScriptとPythonのRendering入口から呼べるようにした。隔離インストールした両SDKのFIR例は3フレームの出力が一致した。 [機能別API設計](../sdk/API_ARCHITECTURE.ja.md#rendering-entry-points)

## ToolsとPluginの機能別入口

Toolsには操作の合意、編集のプレビュー、同期をまとめた。Pluginからは、ホストが提示したパラメーター情報を読み、型・権限・改訂に従って変更案を検査できる。隔離インストールしたnpm・wheelで既存の参照試験を実行した。 [各入口と実行例](../sdk/API_ARCHITECTURE.ja.md#tools-plugin-entry-points)

## WindowsのSDK配布とTools参照ホストを再検証

ローカルのnpm・wheelで配布検証とCore・OSTFPの往復試験が通過した。公開レイアウトの18スキーマをコンパイルし、再生成したカタログと配布物の識別情報も照合した。別の試験では、ToolsのPython・JavaScript参照ホストで発見からUndoまでの26ケースを実行し、保存した証拠を再検証した。

## Windowsで旧C ABIの実行ファイルを再検証

Portable DSPをインストールし、独立したCのサンプルとC++の25試験を実行した。旧ABI 1でリンクした同じ実行ファイルに現在のDLLを読み込ませ、旧DLLと出力が一致することを確認した。 [ABI差し替えの手順](../sdk/portable-dsp/README.md#call-fixed-gain-through-the-c-abi-preview)

## Coreの機能別入口

単体スコアとOSTFPを開き、同梱文書の元バイトやノートなどの区間を読む操作を、Coreのインポート先から呼べるようにした。5.4と6.0で使える操作の違いを示し、6.0のプロジェクトから最初のノートを読む例を追加した。 [Coreの対応範囲](../sdk/API_ARCHITECTURE.ja.md#core-entry-points)

## 6.0 OSTFPの検査をSDKから呼ぶ

6.0のパッケージ検査をValidation APIに追加し、CLIと共有した。テイク参照、Generation Context、Reproducibilityの検査結果から、同梱文書名とJSON Pointerを確認できる。 [診断の例](../examples/sdk/validator-diagnostics.ja.md)

## WindowsでC++パッケージ読取を照合

Windowsの候補CIにも共通のC++読取試験を組み込んだ。ローカルのMSVCビルドではStoredとDeflateの照合、参照やダイジェストの不一致の拒否、素材参照54件と音声フレーム位置74件を確認した。GitHub Actionsでは固定したzlibをソースからビルドする構成で、実行結果は未確認。 [zlib 1.3.2](https://github.com/madler/zlib/releases/tag/v1.3.2)

## CoreとOSTFPのValidation入口

TypeScriptとPythonの機能別入口から、既存の8つの検査を呼べるようにした。Coreのテイク選択では6.0の参照切れをJSON Pointerで確認できる。OSTFPの段階検査は5.4向けで、6.0のOSTFPは既存のCLIから検査できる。 [対応する版と検査範囲](../sdk/API_ARCHITECTURE.ja.md#validation-entry-points)

## Lite変換の機能別入口

[機能別API設計](../sdk/API_ARCHITECTURE.ja.md#conversion-entry-points)にLite変換の入口と結果の使い方を追加した。Windowsの隔離インストールで従来と同じ関数を参照することと、Core・OSTFPからLiteへの7ケースを確認した。次はValidationの候補操作について、検査の範囲と診断位置を照合する。

## 4言語で同じCoreの音声フレーム計算を照合

Core 5.4と6.0の共通ケースを、TypeScript、Python、C++、Rustの試験経路に追加した。テンポ変更をまたぐ分数、半フレームの丸め、64ビットの分子・分母の上限と安全な整数位置の上限を、それぞれのAPI契約に従って照合した。

## SDK 1.0候補の検証範囲を整理

公開APIの設計資料に、9グループの実行記録と安定化に必要な追加検証を記載した。CoreのSource Tickを音声フレームに変換する試験を配布ジョブへ追加し、Windowsで隔離インストール済みのnpmとwheelに対して、5.4の非ゼロ位置、6.0のテンポ変更をまたぐ分数と丸めを照合した。

## SDK候補の3環境の配布記録を一括で照合

Ubuntu、macOS、Windowsの候補配布を個別に再検証し、ソースコミット、SDKとランタイムの版、機能宣言、公開スキーマの識別を比較する集約ジョブを追加した。ローカルでは合成した環境記録を使い、不足や内容の不一致を拒否できることを確認した。

## Lite変換の実行記録を配布成果物に含める

隔離インストールしたnpmとwheelのLite変換7ケースを配布レポートに結び付けた。成果物検証器は、保存した2言語の結果とリポジトリ内の入力を照合し、候補の内容と識別情報、失敗時の診断位置を確認する。

## OSTFPからLiteへの変換を共通の結果で扱う

OSTFPからLiteへの変換も完全変換・部分変換・拒否を同じ結果型で扱えるようにした。拒否時の報告をManifestと内部スコアのパスで区別し、成功時と同じ入力アーカイブの識別情報を確認する検証を追加した。

## CoreからLiteへの変換を共通の結果で扱う

単体CoreからLiteへの変換で、完全変換・部分変換・拒否を既存報告付きで受け取るAPIをTypeScriptとPythonに追加した。部分変換で省略するSong項目は呼び出し側が明示する。出力の数値表記は言語間で異なり得るため、変換後のデータと診断を比較し、ダイジェストは各言語が返した出力バイト列と照合する。次はOSTFPからLiteへの変換で同じ結果契約を使えるかを確認する。

## SDK 1.0に向けた機能別API設計

公開SDKとStudio内の変換処理を照合し、機能別の責務、変換の損失報告、公開名を維持する移行順を整理した。SDKの図解リファレンスから設計を読める。次の工程は既存Lite変換を使って損失報告を両言語で比較する。変更はローカル。

## MusicXMLの繰り返し候補をOSTFPに追加

単体Core向けの反復候補をOSTFPにも適用した。Scoreとルーティング専用Productionのダイジェストを更新し、束縛済みWAVを原本のバイト列で保持する。承認後に別の保存が起きた場合、変更対象一覧の改変、未宣言メンバーを拒否する。WindowsでMusicXMLの102テストが通過した。変更はローカル。

## MusicXMLの繰り返しを既存Coreに追加する候補を作成

単体Coreを対象に、MusicXMLの各小節をNotation小節IDとCoreセクションIDで照合し、時間範囲が一致した場合にVisitの追加案を返す。承認したプレビューと3つの元入力を照合してから、既存スコアの内容を保った候補を生成する。Windowsで、前奏を含むスコアへの追加、既存プランの再利用、再生順とtick、入力の変更や小節範囲の不一致の拒否を検証した。変更はローカル。

## MusicXMLの小節をCore Visitのtick範囲に変換

MusicXMLの参照ツールにPPQを指定し、小節の開始tickと長さから順序付きCore Visit候補を作れるようにした。和音、装飾音、複数声部、途中の小節からのdivisions変更を検証した。パートごとに長さが異なる場合や整数tickで表せない小節は診断する。繰り返される小節が同じ元tickを指し、ノートの再生位置だけが進むことを既存SDKで照合した。変更はローカル。

## MusicXMLの繰り返しから小節の再生順を取得

MusicXML 4.0の参照ツールに、明示された繰り返し1組と第1・第2括弧から有限の小節順を取得する処理を追加した。複数小節の括弧と前後の小節を検証し、複数パートで指示が一致しない場合や未対応のジャンプを拒否した。公開済みのサンプルは原本を維持し、検証用のコピーから括弧内の再生回数指定を除いた。得られた小節順でCoreのVisitを組み、ノートの再生位置を照合した。変更はローカル。

## JSONパイプの切断後に残った編集要求を止める

OSTF ToolsのJSONパイプで、切断を検知していても受信済みの要求や承認中の要求でパラメーターが変わる問題を修正した。要求の処理前と書き込み直前に接続を確認する。確定後に切断した場合は変更が残り、新しい接続は旧接続の処理結果やUndoを利用できない。Windowsで模擬パラメーターと実VST3・CLAPの参考ホストを検証した。変更はローカル。

## 異常終了したOSTF Toolの提案を保存前に止める

Windowsで、ツールが完全な提案を返した後に異常終了すると、参考ホストが編集の適用とUndoを行った後で接続失敗を返すことを再現した。JavaScriptとPythonの参考ホストを修正し、ツールの正常終了を確認してから提案をプレビューに渡す。応答前、応答の途中、完全な応答の直後の異常終了を検証し、単体スコア、保存済みOSTFPの改訂、Undo履歴が変わらないことを確認した。変更はローカル。

## Project Syncで拒否後の保存改訂を照合

WindowsのVST3参考ホストで、保存、Undo後の保存、Redo後の保存が別の保存改訂になり、古い提案、権限外の提案、再読込前の接続からの提案を拒否した後は改訂もOSTFPも変わらないことを確認した。実行時とオフラインで11段階と7つのOSTFPを照合した。保存先が付けた改訂を文字列として扱うため、SQLite以外のアダプターでも検証できる。独立DAWでの実行は今後の検証。変更はローカル。

## Project Syncで再読込前の編集接続を拒否

WindowsのVST3参考ホストで、プロジェクトを別プロセスで開き直し、新しい改訂1に対して、閉じたセッションで編集権限のあった接続から提案を送った。編集処理は呼ばれず、通知、読み取り、保存済みOSTFPの変更もなかった。11段階と7つのOSTFPを実行時とオフラインで照合した。独立DAWでの実行は今後の検証。変更はローカル。

## WindowsでRustとC++の読取プレビューを検証

Windows x64でRustの標準テスト22件と、TypeScriptで生成したOSTFPを読む相互運用テスト1件が通過した。RustとC++の両方で、区間時刻65件と単体スコアの素材参照54件を検証した。C++ではOSTFP内のDSP素材のハッシュを確認し、古いExpression参照を拒否した。RustのWindows試験を配布CIに追加した。変更はローカル。

## 配布報告のOSとCPUアーキテクチャを照合

配布報告にNode.jsとPythonの実行環境を記録する処理を追加した。ローカルでWindows x64の実行環境を採取し、保存済みの配布成果物を使って新しい照合を確認した。OSやCPUアーキテクチャの不一致、32ビットPython、記録の欠落を拒否した。LinuxとmacOSでは記録例の照合を試し、実機での配布試験は今後の検証。変更はローカル。

## 配布アーカイブの名前と版を隔離インストールの記録と照合

WindowsでSDK 0.12.0のnpmとwheelを隔離インストールし、両方のパッケージ名・版とImplementation Profileを照合した。版だけを変えたnpmとwheelは、配布報告のハッシュを更新しても拒否された。メタデータが複数あるwheelも拒否した。変更はローカル。

Windowsの総合配布試験と独立した成果物検証が通過した。配布物から起動したCLI、OSTF Tools、オフライン生成、公開候補スキーマ18件の再生成、CoreとOSTFPの往復を確認した。未コミットの作業ツリーによるSDK 0.12.0の検証記録。

## 配布CIで候補スキーマの検証記録を必須にする

配布成果物の独立検証に、候補適合、公開スキーマ配置の再生成、公開スキーマを使った往復試験の記録を必須にするオプションを追加した。Windowsで保存済みのSDK 0.12.0の報告を受理し、3種類の証拠を個別に欠く報告を拒否することを確認した。GitHub上のCIは未実行。変更はローカル。

## 旧版CアプリでPortable DSPの共有ライブラリを入れ替える

旧版ABI 1のヘッダーとライブラリでリンクしたC実行ファイルをWindows x64で検証した。DLLがない状態で起動に失敗し、旧版と現行のDLLでは処理の検査を通過して同じ出力になった。LinuxとmacOSにも、実行ファイルの隣だけに共有ライブラリを配置して差し替える試験を配布CIに追加した。LinuxとmacOSでの実行は未確認。変更はローカル。

## Project Syncで古い改訂の提案を拒否

Undo後の改訂3に対し、編集権限のある接続から改訂1の提案を新しいIDで送った。WindowsのVST3参考ホストは編集処理を呼ばずに拒否し、追加通知・読み取り・保存の変更はなかった。10段階と6つのOSTFPを実行時とオフラインで照合し、従来のバージョン2の記録も再検証した。独立DAWでの動作は今後の検証。変更はローカル。

## Project SyncでUndoとRedoの保存結果を照合

独立DAW向けの検証ツールに、Undo・権限外の編集拒否・Redoの直後に保存されているOSTFPを照合するモードを追加した。WindowsのネイティブVST3参考ホストで9段階と5つのOSTFPを確認し、オフラインでも再検証した。拒否前後の保存内容は完全に一致し、別プロセスはRedo後の保存を開いた。独立DAWでの実行は今後の検証。変更はローカル。

## SDK 1.0に向けたWindowsの互換性確認

現行0.12.0のインストール済みSDKで、Node 22.0.0とPython 3.11.9のCoreノート読み取りと原本ハッシュを確認した。SQLiteの保存結果はNode 22.13.1とPython 3.11.9の別プロセス間で照合し、再適用で改訂が進まないことを確認した。MusicXML関連84件、Portable DSP本体15件、独立Cアプリ1件が通過した。公開APIのPythonソース行リンクを再生成し、4言語の参照を照合した。変更はローカル。

Windowsの隔離環境でnpmとwheelの配布試験も通過した。インストール済みCLI、オフライン生成、OSTF Tools、候補スキーマ、単体CoreとOSTFPの往復を確認し、別の検証ツールで成果物のハッシュと検証報告を照合した。今回の結果は未コミットのローカル作業ツリーでの基準記録で、SDK 1.0候補の配布検証は今後の工程。
