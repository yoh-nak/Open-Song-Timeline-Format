<a id="開発引き継ぎ記録"></a>
# 開発・検証の引き継ぎ記録

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-030.md) [![日本語](../../../images/nav/lang-ja.svg)](PROGRESS-030.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-030.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-030.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../PROGRESS.md)

[記録一覧](PROGRESS.md) · 2901–2945

## SDK 0.13.0の正式公開

Windows・Ubuntu・macOSでnpmとwheelをビルドし、隔離環境で導入した。公開した5ファイルを再取得し、サイズとSHA-256を照合した。規格はOSTF 6.0.0を維持した。 [公開結果](../../../releases/receipts/SDK-0.13.0.json) · [GitHub Actions](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48688019471)

## SDK 0.13.0の正式公開に向けた候補を整理

公開済みOSTF 6.0を基準に、機能別API、限定したMusicXML変換、Project Sync、Portable DSPの現行範囲をSDK 0.13.0の対象にする。互換性と同一コミットの配布を確認してから公開する。 [SDK 0.13.0リリースノート](releases/SDK-0.13.0.md)

## MusicXMLの下限試験を配布アーカイブと照合

MusicXMLの試験前に、インストール済みSDKのファイルをnpmとwheelの元の内容に照合する。変換結果に影響しないファイルを差し替えた場合も拒否する。 [SDK配布の検証手順](RELEASE_POLICY.ja.md)

## 不正な通知を拒否してProject Syncの更新を続ける

読み取り待ちに不正な通知が届いた場合、両SDKが共通の診断を返す。保留中の購読IDと改訂は維持され、正しい応答でビューを更新できる。 [Project Syncの実行例](../examples/sdk/tools-editing/README.md#refresh-background-harmony-after-a-commit)

## 不正な読み取り範囲をOSTF Toolsの共通診断で拒否

購読の読み取り範囲にオブジェクトや配列を渡した場合、PythonでもJavaScriptと同じ診断を返す。既存の購読と編集権限を使ってスケールを追加し、Undoで原本に戻せることを確認した。 [Project Syncの実行例](../examples/sdk/tools-editing/README.md#refresh-background-harmony-after-a-commit)

## OSTF Toolsの初期接続を記録して再検証

参照ホストがToolに提示した操作と、Toolが応答したID・対応操作・設定スキーマを、単体CoreとOSTFPの編集試験に残す。再検証では記録のハッシュと接続内容を照合する。 [DAW相互運用の検証手順](../examples/sdk/tools-editing/README.md#verify-a-daw-integration-against-a-recorded-source-revision)

## JavaScriptの機能別APIを実行時に照合

インストールしたnpmをアプリと同じ入口から読み込み、ソースで公開している実行時APIがそろうことを確認する。8グループ66件が一致し、型宣言を保ったままCoreの実行時エクスポートだけを削除したコピーは拒否された。 [機能別APIの配布検査](../sdk/API_ARCHITECTURE.ja.md#installed-functional-api-groups)

## Pythonの機能別APIをソースとwheelで照合

Pythonの機能別入口について、wheelの全公開名をソースと照合する。正常なwheelで8グループ138件が一致し、Coreの公開名一覧から `package_score` を抜いたコピーは拒否された。 [機能別APIの配布検査](../sdk/API_ARCHITECTURE.ja.md#installed-functional-api-groups)

TypeScriptにも同じ照合を追加した。正常なnpmで130件が一致し、Renderingの型専用エクスポートを削除したコピーは拒否された。

## 機能別APIの型宣言を配布検査で照合

インストール済みnpmの機能別入口がルートと同じ宣言を参照することを、型専用エクスポートも含めて確認する。正常な配布物で8グループ130件を照合し、Renderingの型を別の定義に差し替えたコピーを拒否した。 [機能別APIの配布検査](../sdk/API_ARCHITECTURE.ja.md#installed-functional-api-groups)

## Portable DSPのC ABIで先読みより短い入力を検証

先読みが3フレームで入力が1フレームのとき、処理と残りの出力の先頭を合わせて3フレーム除くと、リミッターを通した1フレームが得られる。チャンネル別と交互配置のバッファーを切り替えながら、インストール済みのWindows向けライブラリで確認した。 [C ABIのリミッター](../sdk/portable-dsp/README.md)

## Reproducibilityの依存先IDの診断を統一

固定5.4 OSTFPの構造検査で、依存先の文字列IDが重複すれば配列の位置を、文字列以外の値があればその要素の位置を報告する。JavaScriptとPythonで同じ診断になるようにした。 [Validatorの契約](../sdk/API_REFERENCE.md)

## 6.0 OSTFPのスコア検証にメンバーパスを追加

6.0 OSTFPのスコアで声部参照などに問題がある場合、JSON Pointerに加えて、Manifestが指す実際のメンバーパスを返す。 [Validatorの契約](../sdk/API_REFERENCE.md)

## MusicXMLの反復記号と括弧の省略を報告

反復記号の装飾や1番・2番括弧の表示文字などを取り込めない場合は、元のパート・小節・小節線上の位置を報告する。単体CoreとOSTFPの両方で、明示的に省略を許可した場合だけ再生順を含む部分変換を返す。 [反復取り込みの使用例](../examples/sdk/musicxml-playback/README.md#repeat-order-core-stage)

## MusicXMLのテンポ記号で省略される書式を報告

冒頭テンポの取り込みで、テンポ記号の括弧や書体などを持ち込めない場合は記号の位置を報告する。既定では候補を返さず、省略を明示的に許可するとテンポ値と基本の記号を含む部分変換を返す。 [MusicXML取り込みの使用例](../examples/sdk/musicxml-playback/README.md)

## SQLiteの確定直後にプロセスが終了した場合を検証

インストール済みのnpmとwheelを使い、SQLiteでイベントを確定したプロセスが応答前に終了しても、もう一方の言語で再読込できることを確認した。同じイベントを再送しても、改訂番号と保存バイト列は変わらなかった。 [配布監査の手順](RELEASE_POLICY.ja.md)

## C++・Rustプレビューの試験記録を3環境で照合

ネイティブ読取の集約で、Linux・macOS・Windowsの成果物について、採取OSとコミット、ログとバイナリのSHA-256、試験件数を再照合する手順を追加した。 [ネイティブ読取の検証手順](RELEASE_POLICY.ja.md#native-reader-matrix)

## WindowsのMusicXML下限試験を配布報告と照合

配布CIの集約で、Windowsの下限試験が記録したNode.jsとPythonの版、2種類のMusicXML検証結果、元の配布報告のSHA-256を照合するようにした。 [配布監査の手順](RELEASE_POLICY.ja.md)

## 配布用C++とRustで単体スコアの読み取りを検証

Windowsで、SDKの外に分けたC++とRustの利用側プロジェクトから、単体スコアの分数サンプル位置と録音素材のSHA-256を確認した。C++はインストール済みCMakeパッケージ、Rustは新しく作成したcrateを使用した。配布CIにも同じ検査を追加した。 [C++の利用手順](../sdk/cpp/README.md#use-the-installed-c-reader) · [Rustの利用手順](../sdk/rust/README.md)

## SDKの対応下限でMusicXMLとSQLiteを検証

インストール済みSDKでNode.js 22.0.0とPython 3.11.9を使用し、MusicXMLの検証結果が配布試験と一致することを確認した。Windowsの配布CIに同じ比較を追加した。SQLiteの保存競合と再読込はNode.js 22.13.1で確認した。 [配布物の検証手順](../sdk/README.md#隔離した配布物の検証)

## MusicXMLの公開範囲と配布APIを照合

開発中のMusicXML取り込みを操作と言語ごとに対応範囲へ記録した。配布SDKのConversion入口から必要な関数を取得できることを確認し、SDK 0.12.0の公開済み配布物との互換性を再検証した。 [機能別API設計](../sdk/API_ARCHITECTURE.ja.md)

## 保存したCLAPサイドチェーンを配布SDKで再現

WindowsのMSVC版とLLVM-MinGW版で保存したサイドチェーンのカーブを互いに再読込し、LinuxとmacOSで保存した例もLLVM-MinGW版で照合した。ネイティブ状態の復元を確認してからレンダー要求を送り、状態が破損している場合はレンダーに進まない。 [保存・再読込の手順](../sdk/portable-dsp/README.md#clap-sidechain-compressor)

## インストール済みPortable DSPでCLAPを検証

WindowsのLLVM-MinGWで、インストール済みのPortable DSPを使ってCLAPをビルドした。テスト時の検索パスをWindowsのシステムディレクトリに限定して、参照ホストと独立バリデーターを実行した。CLAP音源とC ABIのステレオ出力はPCM16とPCM24の両方で一致した。 [CLAPのビルド手順](../sdk/portable-dsp/README.md#build-the-optional-clap-gain-effect)

## Windowsの異なるコンパイラ間でPortable DSPのC ABIを照合

MSVCでリンクした既存のCアプリと、LLVM-MinGWでリンクしたCアプリの両方で、異なるコンパイラで作ったDLLに交換しても同じ出力を得た。検証時だけ元のインポート名でDLLを配置し、両方のファイル名を記録する。 [C ABIの検証手順](../sdk/portable-dsp/README.md#call-fixed-gain-through-the-c-abi-preview)

## VST3とCLAPの状態を配布SDKで照合

配布版のwheelでVST3とCLAPのゲインを順に編集し、保存・再起動・Undo後のPCMを照合した。配布版npmでも8件のOSTFPを開き、操作対象でないプラグインの状態とUndoで戻した状態を確認した。 [チェックポイントの検証手順](../examples/sdk/tools-editing/README.md#verify-vst3-clap-checkpoints)

## 配布SDKでVST3の保存と再読込を検証

VST3の保存・再読込の比較試験で、親プロセスと書き込み・再読込ワーカーが同じ配布SDKを使うようにした。参照ホストのProject Syncでは11段階と7つのOSTFPを採取し、オフラインで再照合した。 [VST3の検証手順](../examples/sdk/tools-editing/README.md#verify-the-native-project-sync-binding)

## SDK配布報告でMusicXMLの反復試験を確認

現行の配布報告を照合するときは、MusicXMLの冒頭テンポと反復取り込みの試験記録を両方確認する。通常の照合では、過去の報告を当時の記録に従って検証できる。

## OSTFPの反復取り込みをPython Conversion APIで公開

小節の対応と変更するメンバーを確認してから、OSTFPの保存候補を作成できる。録音付きのOSTFPでは、各Visitで参照するWAVの範囲も確認できる。 [OSTFPの反復取り込みAPI](../sdk/API_REFERENCE.md#import-one-finite-repeat-into-ostfp)

## OSTFPの反復取り込みをPython SDKの内部に移設

パッケージの検証、録音の範囲確認、反復候補の生成をPythonパッケージに収録した。反復とテンポの参考CLIが同じ処理を使う。

## OSTFPの反復候補を承認済みの入力から作る

OSTFPの参考実装で、プレビュー後に変わったアーカイブを読み込む前に拒否し、承認内容にJSONで表せない値があれば診断を返す。再適用で変更がなければ元のアーカイブと同じバイト列を返す。

## MusicXMLの反復をPythonのConversion APIから取り込む

小節対応を明示して、MusicXMLの反復を既存の単体Coreに取り込むプレビューと候補生成をwheelに収録した。既存の公開APIと参考コマンドを維持し、別のアプリから呼べるPythonの入口を追加した。 [反復取り込みAPI](../sdk/API_REFERENCE.md#import-one-finite-repeat-from-musicxml)

## MusicXMLの反復を録音付きOSTFPでプレビュー

PCM WAVを持つプロジェクトで、反復の各Visitが参照する音声フレームと素材の終端を確認できる。保存候補の作成時に同じプレビューを要求し、WAVのバイト列を保持する。 [録音付きの反復取り込み](../examples/sdk/musicxml-playback/README.md#repeat-order-ostfp-stage)

## MusicXMLの反復候補をnpmとwheelで照合

Pythonのwheelから作ったCoreとOSTFPの候補をnpmのSDKで開き、8回のVisitで鳴るノートの順序とWAVの保持を確認する。プレビュー後に小節対応が変わると、単体CoreとOSTFPの両方で同じ診断を返す。 [MusicXMLの反復を取り込む手順](../examples/sdk/musicxml-playback/README.md#repeat-order-ostfp-stage)

## MusicXMLの冒頭テンポと同じ位置にある強弱・ペダルの省略を報告

冒頭テンポと同じsound要素にある再生の強弱やペダル指示を診断に記録する。厳密変換は候補を作らず、省略を許可した場合は元の位置を報告してテンポの候補を返す。 [MusicXMLの変換手順](../examples/sdk/musicxml-playback/README.md#inspect-the-initial-tempo-before-importing)

## RustのCargoアーカイブを外部アプリから利用

Cargoアーカイブだけでテストできるように、APIグループの試験用スコアをクレートに同梱した。外部のCargoプロジェクトから曲名とトラック名を読む手順を配布検証に追加した。 [Rust SDKの外部利用手順](../sdk/rust/README.md#use-the-crate-from-a-separate-application)

## インストールしたC++ SDKを外部プロジェクトから利用

Windowsで、別の場所に移したC++ SDKを外部のCMakeプロジェクトから使い、無圧縮とDeflateのOSTFPを読み込んだ。ZIP検査だけの構成も動作した。配布検証は外部サンプルの実行ログと実行ファイルを保存する。 [C++ SDKの導入手順](../sdk/cpp/README.md#use-the-installed-c-reader)

## OSTF Toolsの起動・編集記録を配布検証の集約ジョブで照合

3つのランナーから取り込む記録に採取OSを追加した。集約ジョブで終了応答、保存、Undo、競合後の再起動を再照合する。 [配布検証の手順](RELEASE_POLICY.ja.md)

## 外部ホスト検証にOSTF Toolsの終了応答を追加

単体CoreとOSTFPの両方で、正常応答後の編集とUndo、応答IDの不一致や拒否時の保存状態を検証できる。ツールが受け取った要求と用意した応答を保存し、ホストを起動せずに再照合する。 [起動・編集の検証手順](../examples/sdk/tools-editing/README.md#check-a-local-approval-before-starting-the-tool)

## OSTF Toolsの接続終了を2つの参考ホストで確認

JavaScriptとPythonの参考ホストは、ツールが終了応答への対応を宣言した場合、応答と正常終了を確認してから編集案をプレビューや適用に渡す。Windowsの14テストでは従来のEOFによる終了も通り、終了応答の不一致、拒否、期限切れではスコア、SQLiteの保存状態、Undoが変化しなかった。第三者DAWと他のOSでは未検証。 [参考ホストの動作](../examples/sdk/tools-editing/README.md#check-a-local-approval-before-starting-the-tool)

## Portable DSPのRelease DLLでブロック処理時間を測定

Windowsの独立したCプログラムから、FIR、オートメーション付きサイドチェーン圧縮、先読みリミッターを連続して呼び出した。48 kHzと256フレームの3回の測定では、20,000ブロックあたりの中央値が43.5〜44.9 µs、p99が138.0〜148.2 µsだった。5.333 msのブロック周期を超えた回数は各回で1、0、0回だった。 [C ABIの測定手順](../sdk/portable-dsp/README.md#call-fixed-gain-through-the-c-abi-preview)

## Portable DSPのDLLをまたぐメモリー確保を検証

WindowsのDebugビルドを使い、C APIから呼ぶディレイ、ゲインランプ、FIR、サイドチェーン圧縮、先読みリミッターの処理と末尾の取り出しを測定した。ディレイの準備と破棄でCRTの確保・解放を観測でき、準備済みの処理中は観測件数がゼロだった。 [C ABIの測定手順](../sdk/portable-dsp/README.md#call-fixed-gain-through-the-c-abi-preview)

## Portable DSPのCハンドルを並行処理で検証

Windowsに導入したC ABIから、長さの異なる3つのディレイを別スレッドで処理した。インターリーブとチャンネル別バッファーを交互に渡しても、各ハンドルは固有の履歴を維持した。以前のABI 1にリンクした2本のCプログラムでも、新しいDLLで出力が一致した。 [Portable DSPの使い方](../sdk/portable-dsp/README.md)

## MusicXML変換結果を配布監査に保存

冒頭テンポ変換の結果を配布物の検証記録に保存し、Windows、Ubuntu、macOSの3環境で同一の結果を照合できるようにした。ローカルで模擬した3環境では、結果の欠落と改変を検出した。 [配布の照合手順](RELEASE_POLICY.ja.md)

## 冒頭テンポ変更後の録音クリップの出力を検証

SDK参照ホストが保存した5段階のOSTFPから、各2本のWAVを読み出した。別リポジトリのDAWのオフライン再生処理で分離出力し、48 kHzの全10本を元のサンプルと照合した。100 BPMに変更すると、録音の開始は24,000から28,800フレーム、オーバーダブは36,000から43,200フレームに移った。素材の読み出し位置と末尾の無音も一致した。 [録音クリップの検証手順](../examples/sdk/musicxml-playback/README.md#daw-tempo-capture)

## 保存済みの再生テンポを使うMusicXML取り込みを検証

有効なCore 6.0の108.125 BPMをそのまま使い、付点四分音符90の速度記号を追加した。npmとwheelの出力はバイト単位で一致し、この入力と4件の出力が公開Coreスキーマに適合した。 [冒頭テンポの検証手順](../examples/sdk/musicxml-playback/README.md#initial-tempo-reader)

別リポジトリのWindows DAWで、単体CoreとOSTFPを開き、6つのノートのベロシティを変えて別ファイルに保存した。再読込すると両方のスコアは一致し、再生タイムラインと速度記号は編集前の内容を保持した。

同じDAWのオフライン再生エンジンで、ノートオンごとに短いパルスを出す試験音源を使った。48 kHzでは108.125 BPMの四分音符1拍後に26,636フレーム目で鳴り、速度記号を同じにして再生テンポだけを120 BPMに変えると24,000フレーム目で鳴った。速度記号の追加前後とDAWの再保存前後で、各組のPCMが一致した。実機の音声出力と通常の音源を使う再生は未検証。

## ConversionからOSTFPのスコアを取り出す

TypeScriptとPythonの機能別入口で既存のスコア抽出を公開した。素材を含むサンプルで、元のOSTFPと抽出したスコアのバイト列、除外した同梱ファイルの一覧を照合した。 [機能別API設計](../sdk/API_ARCHITECTURE.ja.md#conversion-entry-points)
