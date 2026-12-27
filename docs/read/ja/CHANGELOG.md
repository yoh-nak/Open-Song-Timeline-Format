<a id="changelog"></a>
# 変更履歴

[![English](../../images/nav/lang-en.svg)](../en/CHANGELOG.md) [![日本語](../../images/nav/lang-ja.svg)](CHANGELOG.md) [![Español](../../images/nav/lang-es.svg)](../es/CHANGELOG.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/CHANGELOG.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../CHANGELOG.md)


[SDK 1.1.29](docs/releases/SDK-1.1.29.md) · OSTF 6.0.0

[SDK 1.1.28](docs/releases/SDK-1.1.28.md) · OSTF 6.0.0

[ostf_separation_planar_v1](sdk/source-separation/README.md#planar) · [2026.12.21-rc.4(木)](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.21-rc.4) ·Windows x64のオフラインCのホストおよび共有されたおよび静的な図書館が付いている動的に荷を積まれたモジュール。 Mono/stereo HPSSとピッチコンブ、進行状況とキャンセル。 DAW や VST3 のテストはありません。

[ピッチガイド抽出](sdk/source-separation/README.md#pitch-guided) · [2026.12.21-rc.3 プレリリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.21-rc.3) ・Python --refine-harmonics の例では、偽の変更は 16 から 64 の合成混合物の 16 から 0 まで 80–200 ms を持続させます。 全 16 個の単独の腐食制御は ±25 の cent のオフセットを訂正しました。

[ピッチガイド抽出](sdk/source-separation/README.md#pitch-guided) · [2026.12.21-rc.2 プレリリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.21-rc.2) ・Python --refine-harmonics の例では、16から0までの虚偽のガイド変更を 32 の合成混合物で削減しました。 別の歌手によって4を渡って、ターゲット誤ったガイドと比較して、8の解読されたケースの7で落ちた。

[ピッチガイド抽出](sdk/source-separation/README.md#pitch-guided) · [2026.12.21-rc.1 プレリリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.21-rc.1) ・Pythonの例は --refine-harmonics を追加します。 ターゲットエラーは、VocalSet の 4 つに全 24 個の減衰症例で落ちました。 2.49 dB までのバックアップ漏れが増加しました。

[ピッチガイド抽出](sdk/source-separation/README.md#pitch-guided) · [2026.12.20-rc.6 プレリリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.20-rc.6) ・ Python の例は、安定したフェーズ/3 は、指数関数の decay で安定したピッチを受け入れます。 合成 220 Hz トーンの +25 センチメートルオフセットの補正は、6 から 12 の場合の 12 まで上昇します。 隣接する96個の検査では、誤った補正が発生しません。

[ピッチガイド抽出](sdk/source-separation/README.md#pitch-guided) · [2026.12.20-rc.5 プレリリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.20-rc.5) ・ Python の例では、偽の修正を減らすために、安定したフェーズ/2 を使用します。 220 Hz の目標と 218 または 222 Hz 隣接して、正しいガイドの変更は 30 から 0 に 48 のケースで落ちました。

[ピッチガイド抽出](sdk/source-separation/README.md#pitch-guided) · [2026.12.20-rc.4 プレリリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.20-rc.4) · Python の例のオプションガイドの改良。 277 Hz の伴奏との 220 Hz 調子のために、目標誤差は ±25 および ±50 の cents で落ちました。 残留ストライキは、フレーム72000に95.83%のピーク振幅で滞在しました。 +25セントのVocalSetの4個のVocalsetのVowelsは変更されませんでした。 連続的な追跡か器械の同一証明無し。

[ピッチガイド抽出](sdk/source-separation/README.md#pitch-guided) · [ソース分離 2026.12.20-rc.3 プレリリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.20-rc.3). 共有および静的なWindows x64 Cのホストで一致させる3つの仕切り。 測定された4つのVocalSetのexcerpts。 ユニソンとハーモニックスパス。 楽器の分離、他のOSまたはDAWの資格はありません。

[五線・小節位置検出 0.1.0-rc.1 プレビュー](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) ・Windows 10.0.22621・Python 3.12.14・ [3 + 5](../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](docs/releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)


## SDK 1.1.26

SDK実装間で、OSTFPの保存済み代替音声と補足文書への紐付けの診断を揃えました。 [リリースノート](docs/releases/SDK-1.1.26.md)

## SDK 1.1.25

OSTFPの開封診断を改善し、記譜プレビューと独立ホストでのCLAPシークの検証結果を追加します。 [リリースノート](docs/releases/SDK-1.1.25.md)

## SDK 1.1.24

照合済みのOSTFP再梱包と移動後の音声検査、2ホストのCLAPコールバック照合、記譜編集プレビューを追加します。 [リリースノート](docs/releases/SDK-1.1.24.md)

## SDK 1.1.23

OSTFPの復旧診断と受入試験、Notation編集のプレビュー、CLAPサイドチェインの再生検証を追加した。 [リリースノート](docs/releases/SDK-1.1.23.md)

## SDK 1.1.22

OSTFPの外部素材照合、保存済み試聴の再検査例、独立したPortable DSPのエフェクトと解析プレビューを追加します。 [リリースノート](docs/releases/SDK-1.1.22.md)

## SDK 1.1.21

OSTFPプリセット復旧の独立ホスト間試験、Windowsの待機診断、単体のPortable DSPエフェクトのプレビューを追加します。 [リリースノート](docs/releases/SDK-1.1.21.md)

## SDK 1.1.20

必須外部プリセットの複数OSでの復旧試験、実ホストでのCLAP再生の記録、単体のパラメトリックEQ WAVサンプルを追加します。 [リリースノート](docs/releases/SDK-1.1.20.md)

## SDK 1.1.19

OSTFPのネイティブ状態・代替音声の受け渡し例、CLAPゲインの保存順とプリセットの照合、圧縮器の極小信号域の計算削減を追加しました。 [リリースノート](docs/releases/SDK-1.1.19.md)

## SDK 1.1.18

OSTFPの開封時に不正な承認宣言、ID衝突、ハッシュの形式違反を特定し、複数の問題が混在する素材の復旧を検証しました。 [リリースノート](docs/releases/SDK-1.1.18.md)

## SDK 1.1.17

開封プレビューでは保存済みCompの診断を改善し、C・Python・JavaScriptで任意プリセットの復旧を検証します。 [リリースノート](docs/releases/SDK-1.1.17.md)

## SDK 1.1.16

Package Cの開封プレビューに保存済み音声の候補IDを追加し、Converterの出力診断を改善。単体の旋律編集とオフライン音声分離のプレビューを収録。 [候補ノート](docs/releases/SDK-1.1.16.md)

## SDK 1.1.15

Package CにOSTFPの開封照合を追加し、C、Python、JavaScriptの開封診断を揃えます。 [リリースノート](docs/releases/SDK-1.1.15.md)

## SDK 1.1.14

復旧音声とネイティブ状態の承認付き受け渡し、改訂付きの再生とUndo、独立DAWでの適用・再読込・Undoの収録を追加します。 [リリースノート](docs/releases/SDK-1.1.14.md)

## SDK 1.1.13

必須OSTFPプリセットの再生を2つのホストで再現できる受入素材、意図的な遅延適用の対照、範囲を明示したコールバック資源計測を追加しました。 [リリースノート](docs/releases/SDK-1.1.13.md)

## SDK 1.1.12

OSTFPの必須プリセット復旧と取り消しの参照試験、確認済み素材と結び付けたオフラインDSP事前診断、保存済みの二社DAWセッションを再検証する受入ZIPを追加します。 [リリースノート](docs/releases/SDK-1.1.12.md)

## SDK 1.1.11

確認済みOSTFPの原本照合、スクリプトSDKのPCMなしの事前診断、Portable DSP C ABI 1のコンプレッサー設定の事前診断を追加しました。 [リリースノート](docs/releases/SDK-1.1.11.md)

## SDK 1.1.10

Package C、Python、JavaScriptで照合済みスコアの概要を取得できます。保存済みレンダーの検査と音源復元の診断も追加しました。 [リリースノート](docs/releases/SDK-1.1.10.md).


## SDK 1.1.9

OSTFPの開封診断と保存済みレンダーの診断を改善します。ホスト間の編集、再開封、Undoの証跡を配布レポートに追加します。 [リリースノート](docs/releases/SDK-1.1.9.md).

## SDK 1.1.8

OSTFPの開封レポートに宣言版を追加し、復旧時の診断位置を明確にしました。独立ホストで保存済みWAVを再現し、Portable DSPでは準備済みステレオ処理の検査を追加しました。 [リリースノート](docs/releases/SDK-1.1.8.md).

## SDK 1.1.7

Package Cのプレビューでは、外部素材の復旧中も検査済みのスコア概要を参照でき、制作セッションやスコアへの古い参照を付随文書ごとに診断できます。JavaScript参照ホストはレビュー済みのプリセットを照合し、Python参照ホストと同じ保存済みWAVを書き出します。 [リリースノート](docs/releases/SDK-1.1.7.md).

## SDK 1.1.6

Package Cの開封プレビューは、OSTFPの宣言版、原本の識別情報、操作別の可否を返します。参照試験には、必須・任意プリセットの復旧、同梱ファイルのハッシュ不一致、不正なスコア、Production Sessionのチャンネル診断が含まれます。 [リリースノート](docs/releases/SDK-1.1.6.md).

## SDK 1.1.5

JavaScriptのTools参照ホストは素材復旧後に承認済みのベロシティをOSTFPに適用できます。参照ホストをまたいで保存・再読込・Undoを検証します。インストラメントのサンプルでは再読込後の音声を確認し、CLAPのタイミング検証で拒否された場合も証跡を保持します。 [リリースノート](docs/releases/SDK-1.1.5.md).

## SDK 1.1.4

Toolsのプレビュー機能で、OSTFPの素材復旧後にレビューしたベロシティ編集を保存候補にできます。Pythonホストの例で承認、保存、再読込、Undoを確認できます。Gain CLAPはサブノーマル値の処理後にホストの浮動小数点設定を復元します。 [リリースノート](docs/releases/SDK-1.1.4.md).

## SDK 1.1.3

Toolsの編集範囲リーダーが、規格版パッケージで許可された外部素材を受け取り、復旧後に必要なパッケージと依存文書のレビューを報告します。

JavaScriptとPythonのTools参照ホストは、呼び出し元が選んだファイルを照合し、提案を要求する前に残っているレビューを報告します。

## SDK 1.1.2

代替音声の受入ツールは、必須プリセットの復旧結果を2つの保存済みDAWセッションと照合し、古いアーカイブやレシートのハッシュを報告できます。 [リリースノート](docs/releases/SDK-1.1.2.md).

## SDK 1.1.1

JavaScriptとPythonの参照ホストは、利用者が必須の外部ファイルを指定した後に、同じOSTFPを再検査できます。原本のハッシュを照合し、操作ごとの判定を更新します。 [リリースノート](docs/releases/SDK-1.1.1.md).

## SDK 1.1.0

SDK 1.1.0は安定操作を引き継ぎ、能力照会、草案のToolトランザクション、素材とプリセットの引き継ぎ、Portable DSPの照合を行うホスト向け採用例を追加しました。 [リリースノート](docs/releases/SDK-1.1.0.md).

## SDK 1.0.0

SDK 1.0.0ではTypeScript、JavaScript、Pythonの9操作を安定化対象とし、TypeScriptとJavaScriptに対応範囲内のMusicXML有限反復のOSTFP取り込みを追加しました。詳細は次の資料を参照してください。 [リリースノート](docs/releases/SDK-1.0.0.md).

## SDK 0.15.0

SDK 0.15.0ではTypeScriptとJavaScriptにMusicXMLの有限反復取り込みを追加し、独立したPortable DSPのWAV使用例を拡充しました。詳細は [リリースノート](docs/releases/SDK-0.15.0.md).

## SDK 0.14.0

SDK 0.14.0では低域・高域シェルフの設計を追加し、配布互換性検査を拡張します。詳細は [リリースノート](docs/releases/SDK-0.14.0.md).

## SDK 0.13.2

SDK 0.13.2ではTypeScriptの型宣言、Pythonメソッドの既定値、OSTF Toolsの取引ログを検査する。参照先は [リリースノート](docs/releases/SDK-0.13.2.md).

## SDK 0.13.1

SDK 0.13.1では既存の公開インターフェースの配布と互換性の検証を強化した。参照先は [リリースノート](docs/releases/SDK-0.13.1.md).

## SDK 0.13.0

機能別API、限定したMusicXML取り込み、Project Sync、編集処理の復旧、Portable DSPの相互運用検証を対象とします。詳しくは [SDK 0.13.0リリースノート](docs/releases/SDK-0.13.0.md).

<a id="match-an-audio-boundary-to-the-tempo-saved-in-the-score"></a>
## スコアに保存したテンポでオーディオの境界を求める

波形を保存済みのスコアに合わせるときは、Coreの元のバイト列を ostfElapsedSourceSampleFrames に渡します。四分音符が480 tick、120.1 BPM、44,100 Hzなら、最初の1 tickは正確に55125/1201フレームです。Rustの elapsed_sample_frames でも同じ分数になります。C++エディターでテンポを編集中なら、編集後の概要を ostfElapsedSampleFrames に渡すと、画面上のテンポで計算できます。

<a id="place-a-selection-on-the-audio-sample-grid"></a>
## 選択区間の長さをオーディオのフレーム数で読む

この曲を44,100 Hzで扱うと、最初の1拍は42,336フレーム、次の1拍は21,168フレーム、合わせて63,504フレームです。最初の1 tickだけなら441/10フレーム（44.1）です。波形上の位置やバッファーの長さを整数で決める時点まで、ホストは端数を保持できます。

<a id="save-a-lite-song-as-ostfl"></a>
## Liteの曲を .ostfl で保存する

6.0系のdevelopでは、新規Liteの曲を `.ostfl` で保存します。5.4の例で使われた `.ostfl.json` も引き続き開けます。変わるのはファイル名だけです。

[D6-112](spec/6.0/SPECIFICATION.md#lite-filename)

<a id="show-the-duration-of-a-selection-in-a-rust-editor"></a>
## Rustエディターで選択区間の秒数を表示する

この例は4分音符あたり960 tickです。最初の1拍は62.5 BPMで0.96秒、次の1拍は125 BPMで0.48秒です。Rustプレビューで2拍を選択すると1.44秒と表示できます。この計算で使う位置は元のスコアのtickです。演奏プランで同じ小節を繰り返した場合、各回の再生位置は別に扱います。

`elapsed_score_seconds(&score, start_tick, end_tick)`

読み込んだScoreOverviewと開始・終了tickを渡します。開始位置のテンポ変更は選択範囲に含まれ、終了位置の変更は次の範囲に適用されます。空の範囲は0秒です。長さがある範囲では開始位置に有効なテンポが必要です。開始と終了の逆転、テンポ列の不正、秒数が有限値に収まらない場合はエラーを返します。

[selection_time.rs](../../../sdk/rust/examples/selection_time.rs)

<a id="keep-the-source-uri-when-the-musician-switches-songs"></a>
## 曲を切り替えても変換元を特定する

JavaScriptのエディターで書き出し中に別の曲を開いても、レポートには書き出し開始時の入出力URIが残ります。ホストがgetterでURIを返す場合も同じです。返ってきたコード進行がどの曲のものかは、レポートの元ファイルのSHA-256で確認できます。

<a id="choose-an-export-by-its-input-file"></a>
## 開いたファイルから書き出し操作を選ぶ

書き出し操作を表示する前に、導入済みSDKの対応宣言を読みます。単体スコアを開いたときはCore用、プロジェクトを開いたときはOSTFP用の宣言を選びます。どちらも入力条件があります。実際のファイルを変換して、レポートを確認してからコード進行を共有できます。

| | `offer.id` | `module / action` |
| --- | --- | --- |
| `.ostf` | `core-song-metadata-to-lite` | `lite / convert` |
| `.ostfp` | `project-song-metadata-to-lite` | `lite / convert` |

<a id="keep-the-original-song-when-a-lite-export-is-refused"></a>
## Liteに書き出せないときに元の曲を残す

JavaScriptとPythonで music/rehearsal.ostf に置いたスコアから4つのコードを書き出し、許可した省略項目を1件ずつ記録した。言語一覧の省略が未許可の場合、プロジェクトIDが違う場合、付随文書がある場合の拒否を確認した。出力のSHA-256は各SDKが実際に生成したバイトから求める。TypeScriptの厳密な型検査でも成功レポートの省略項目を読めるようにした。

`0.12.0-dev.0` · `0.12.0.dev0`

変換が拒否されたらLiteCollapseErrorのreportを読みます。sourceは、省略が許可された項目も含む元のCore全体を識別します。lossesの各位置は変換できなかった残りの内容を示し、出力は記録されません。省略指定の誤りやバイト数・イベント数の上限超過は、それぞれの診断で区別できます。

[CoreからLiteへ](../../guides/ja/score.md#lite-projection)

<a id="sdk-0110-release-candidate"></a>
## SDK 0.11.0リリース候補

[SDK 0.11.0](docs/releases/SDK-0.11.0.md)

結果は正規化振幅での最大絶対誤差またはRMS、比較したフレーム数・チャンネル数、サンプルレートです。測定記録の整合性検査では、記録済みの値・単位・比較範囲も照合します。

[PCM](../../guides/ja/audio.md#pcm-depth) · [API](sdk/API_REFERENCE.md)

<a id="sdk-0100-release-candidate"></a>
## SDK 0.10.0 リリース候補

[SDK 0.10.0](docs/releases/SDK-0.10.0.md)

TypeScript／JavaScriptとPythonのホストでserial-dsp-tanhを選び、モノラル・ステレオ信号を処理できます。drive・ceiling・mixを1にした場合、左右の+1と−1から約+0.761594と−0.761594が得られます。既存の呼び出し方とPortable DSP文書形式を引き継ぎます。

[PCM](../../guides/ja/audio.md#soft-saturation) · [API](sdk/API_REFERENCE.md#render-a-serial-portable-dsp-graph)

<a id="sdk-090-in-development"></a>
## SDK 0.9.0 開発中

直列DSPレンダラーでデコード済み音声にハードクリップをかけられる。既存のゲイン・ディレイは同じ呼び出し方で利用できる。ホストは対応宣言を確認してこのエフェクトを選択できる。

[SDK 0.9.0](docs/releases/SDK-0.9.0.md) · [PCM](../../guides/ja/audio.md#hard-clip) · [API](sdk/API_REFERENCE.md#render-a-serial-portable-dsp-graph)

<a id="sdk-080-in-development"></a>
## SDK 0.8.0 開発中

開発版SDKでは、指定した時間区間のMIDIイベントを読み取り、ホストが選んだファイルをCoreの素材IDで照合できます。移行条件を満たす単体Core 5.4は素材と一緒にCore 6.0へ移行できます。スコアのサイズ上限は入力と最終出力に適用されます。Daybreakでは上限ぴったりのスコアと元のWAVを保持できました。既存アプリは従来の呼び出しとファイルを引き続き使えます。

[SDK 0.8.0](docs/releases/SDK-0.8.0.md) · [Core](sdk/API_REFERENCE.md#check-a-supplied-core-resource-by-id) · [Core 5.4 → 6.0](sdk/API_REFERENCE.md#migrate-a-standalone-score-with-its-recordings) · [効率的な交換](../../guides/ja/workshop.md#exchange)

`readCoreMidiEventWindow` · `read_core_midi_event_window` · `CoreWindowMidiEvent` · [API](sdk/API_REFERENCE.md#read-the-midi-messages-under-a-held-note)

## OSTF SDK 0.7.0

SDK 0.7.0は両言語に音素の読み取り操作1件とイベント型1件を追加します。既存の呼び出しとファイルに移行作業はありません。規格はOSTF 6.0.0、C++・Rustは既刊のプレビュー範囲です。

[ノートより先に始まる子音を読む](docs/releases/SDK-0.7.0.md)

## OSTF SDK 0.6.0

SDK 0.6.0は両言語に読み取り操作1件と結果型2件を追加します。既存の呼び出しはそのまま使えます。OSTF 6.0.0の公開済みフィールドとC++・Rustプレビューの対応範囲は従来どおりです。

[選んだ区間のノートと歌詞を読む](docs/releases/SDK-0.6.0.md)

## SDK 0.5.0

TypeScript/JavaScriptおよびPythonの既存のパフォーマンスウィンドウのリクエストは、現在、固定および静かなトラックごとに訪問部品に従っています。以前の通話者は、同じ6つのパラメーターと結果タイプを保持します。サポートされていないように沈黙のデフォルトを扱う通話者は、今、成功した空きリストを受け取ることができます。利用する `core-visit-part-note-window` こうした行動を検出するための提案です。公共のシンボルセットは変わらない。 [リリースノート](docs/releases/SDK-0.5.0.md)

## SDK 0.4.0

追加項目 `readCoreVisitNoteWindow` / `read_core_visit_note_window` そして、The `CoreVisitNote` 結果タイプ繰り返しのバーや、パフォーマンス時計の Visit-specific materialized Comp ノートを読み取る。既存のCore と Lite ソースウィンドウ API は、その元の行動を維持します。既存の通話者は移民を必要としない。公共のAPIは削除または改名されていません。OSTF は 6.0.0 に残ります。 [リリースノート](docs/releases/SDK-0.4.0.md)

## SDK 0.3.0

Core 6.0.0 トラックを介して限定ソースタックノートの選択と JavaScript/TypeScript および Python でアクティブな材料化された Comps が追加されました。すべての5言語ビューのためのイラストされた公開API参照が追加され、先住民のプレビュー範囲が含まれています。 [リリースノート](docs/releases/SDK-0.3.0.md)

<a id="sdk-020--2026-11-30-japan"></a>
## SDK 0.2.0 · 2026-11-30 (日本)

- standalone Lite 1.0.0 メロディーノートを読み、曲タックの間隔を超える `readLiteNoteWindow` あるいは `read_lite_note_window`」例とピアノロールのグラフは、同じ2バー入力を使用します。
- OSTF 6.0.0 とすべての交換スケジュールは、公開されたバージョンを保有します。 [SDK リリースノート](docs/releases/SDK-0.2.0.md)

<a id="ostf-600-and-sdk-010--2026-11-30-japan"></a>
## OSTF 6.0.0 および SDK 0.1.0 · 2026-11-30 (日本)

- コア 6.0.0 は OSTFP Manifest 2.0.0 を搭載しています。このエディションには、ピンバック 5.4.0 の書面リリース、文書 19 ファミリーが含まれ、6 つの役割で 9 つのアクティブな同伴の組み合わせが定義されています。オフラインカタログには18のスケジュールとフィールド参照が含まれています。
- TypeScript と Python パッケージは、独自のスコアとプロジェクトを開き、オリジナルのバイトを保存し、宣言された資産を解決し、スコアだけのプロジェクトを作成し、制限された編集、認証および移行を実施します。操作参照および実施プロファイルは、サポートされた範囲を特定します。C++ と Rust は別々のプレビューバンドを持っています。
- Generative Music 1.2.0 は、歴史のない音楽のスナップショットをターゲットにしています。再生可能性 1.1.0 と分散セッション 0.8 は、新しい 6.0 データのために相続レポート、権威およびイベント構造を保存します。古い観察やイベントは、そのオリジナルの主題を保存します。
- ソースアーカイブには、ピンクベースライン、ソースコミット、エディションおよび独立したSDKバージョン、メンバーリストおよびチェックサムが含まれています。npm アーカイブとPython Wheel は GitHub リリースから利用できます。C++とRust船は、ソース予報として。

[リリースダウンロード](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/ostf-v6.0.0) · [リリースノート](docs/releases/OSTF-6.0.0-SDK-0.1.0.md)

[Specification](spec/6.0/SPECIFICATION.md) · [SDKのサポート](sdk/API_REFERENCE.md) · [移住と損失](spec/6.0/COMPATIBILITY_AND_MIGRATION.md)

<a id="development-history"></a>
## 開発史

- 地元の OSTF 5.4.0 レファレンスツリーを準備し、ハッシュに合わせる。
- 両 SDK に限定された Core 5.4.0 メタデータ/オリジナル ビット インスペクション、 OSTFP ローカル プレフィックス インスペクション、および Core 保存の例を追加します。
- 承認と変換の結果の限界を計画し、M1の実施格差を記録します。

- OSTFP Manifest 1.4.0 インベンチャー、チェックスムによる認証メンバービット、および両方の SDK のローカルバンダー解像度を追加します。
- 削除されたコア曲参照認証とメンバーの無効リストでスコアのみプロジェクションを追加します。
<a id="starter-010--2026-11-26"></a>
## スターター 0.1.0 — 2026-11-26

- 正確な OSTF 5.4.0 リリースアーカイブを保存し、そのソース/メンバーのアイデンティティを記録します。
- OSTF 6.0 範囲、遺産、建築、移住およびバージョン化の決定を提案する。
- 簡潔なCodexプロジェクト指示、日本語のスタート/リズムプロモット、段階的な実施計画を追加します。
- 独立したバージョンのTypeScript/Python開発のスケールを追加して、限られたバイトアイデンティティと診断を提供します。
- 17 コンセプト SDK のすべての操作を、明示的にサポートされていない範囲で実施作業にステージ化する。
- OSTF Studioの段階的な統合、ドキュメンタリーの維持、別々の仕様/SDKリリースレポートを定義します。
- 地元のベースライン抽出ツールとソースアーカイブパッケージツールを提供します。
- SDKのインストール、構築、タップチェック、スケジュール認証、テスト、レダリング、AI実行、または準備中にリモート出版を記録しない。

この投稿では、開発スタートを説明し、完了したOSTF 6.0リリースではありません。
