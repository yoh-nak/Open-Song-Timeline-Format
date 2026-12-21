<a id="入力検査と変換の境界ostf-60-開発草案"></a>
# 6.0草案の入力検査と変換の境界

[![English](../../../../images/nav/lang-en.svg)](../../../en/spec/6.0/INSPECTION_AND_CONVERSION.md) [![日本語](../../../../images/nav/lang-ja.svg)](INSPECTION_AND_CONVERSION.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/spec/6.0/INSPECTION_AND_CONVERSION.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/spec/6.0/INSPECTION_AND_CONVERSION.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../spec/6.0/INSPECTION_AND_CONVERSION.md)


## D6-110 · 6.0採用

単体ScoreとOSTFPを共通のSDK入口で受け取る実装では、元バイトを保持し、入力の宣言に基づいて処理対象の版を選ぶ。Core 5.4.0と6.0.0、Manifest 1.4.0と2.0.0の選択に作成元アプリや拡張子は必要ない。個別の版に対する検査範囲、上限および診断は、その版を指定して開く場合にも適用する。[共通読込API](../../sdk/API_REFERENCE.md)

5.4 の `docs/SDK_CONTRACT.md` §2–4・§8–9 と `docs/IMPLEMENTATION_PROFILES.md` §3・§7・§9 は、原本と解析値、能力と根拠、変換と損失を区別する。M1では、曲名を表示するだけのクライアントから同じ SDK を使う Validator／Converter／DAW まで、どの段階の結果を受け取ったか判別できるようにする。

| 処理 | 結果の意味 |
|---|---|
| 入力検査 | 読み取った範囲と原本を返す。Core の曲情報、ZIP の物理構造など、検査対象に応じて範囲を示す。入力上限、構造不正、未対応形式を診断で区別する。 |
| Validator | 完了した構造・参照・意味検査の範囲を付ける。パッケージの検証では物理 ZIP、Manifest と実メンバーの対応、ダイジェスト、文書間参照を扱う。必要な段階を調べられなければ適合判定を保留する。 |
| 原本の保存 | 元の完全バイト列を返す。ハッシュと長さは元のバイト列に対応する。 |
| Converter | 入力・出力の形式と版、変換方向、表現できた項目と近似・不透明保持・損失を示す。実際に変換した出力に新しいバイト識別を与える。 |

5.4 の構造、必須意味、移行規則は維持する。この規則によるスキーマ変更、6.0 の形式識別子、ネイティブ損失報告の追加は現時点でゼロ。将来の変換では対象方向の規則を個別に定義し、5.4の Interchange または Lite の既定報告を適用できる場合は再利用する。

基準の `examples/02-expanded-song.ostf` を対象とする例では、Core 5.4.0、曲名、PPQ を取得し、`original` を別ファイルに保存する。M1 のソースはこの経路と OSTFP の先頭ローカルヘッダーの検査を両言語で実装した。検査の限界は SDK API に記載する。この段落はM1当初の例である。現在の対応状況は[SDK機能カタログ](../../../../../sdk/features/README.ja.md)を参照。

[SDK API](../../sdk/API_REFERENCE.md) · [互換性と移行](COMPATIBILITY_AND_MIGRATION.md)

## MusicXML冒頭テンポの読み取り案

MusicXMLの冒頭テンポを取り込む前に、記譜の拍単位と付点、四分音符換算値、明示の再生値、採用値とその出所を取得する。例えば、付点四分音符＝90と `sound tempo="108"` が同じ冒頭の指示にあれば、表示内容を保持して再生値に108 BPMを採用する。明示の再生値が無ければ換算値135 BPMを候補とする。途中の変化、複数の指示、再生パス限定、記譜形式の違いを検出した場合は診断を返す。

固定5.4のMusicXML Mapping §6が区別する記譜と再生を、Pythonの参照ツールで検証した。規格本文やスキーマに変更を加えず、Coreへの書き込み、一般的な相互変換、原本のプロジェクト内保管は別工程とする。呼び出し側は元のMusicXMLを保持する。 [対応する入力、診断一覧と実行例](../../examples/sdk/musicxml-playback/README.md#initial-tempo-reader)

手作業で用意したCore例では、再生の108.125 BPMを `timeline.tempoChanges[0]` のtick 0に置き、付点四分音符＝90を `notation.marks[0].tempo` に置く。Notationのアンカーは対象小節の先頭を指す。参照プレビューは既存のtick 0と明示指定した記譜小節を照合して、同一値の再利用、未設定への追加、競合を区別する。候補の生成は、両入力のダイジェストを照合した後に再判定し、追加箇所以外のJSONをバイト単位で保持する。必要な値をすべて再利用できる場合は元のCoreバイトを返す。元のファイルへの保存は別工程とする。 [候補生成と診断](../../examples/sdk/musicxml-playback/README.md#tempo-import-staging)

条件付き保存の参照例では、ホストが提案時のプロジェクト改訂とCoreのバイト識別を確認し、SQLiteが保存済み改訂を照合して置き換える。再読込後は新しいCoreから候補を作り直す。Undoで元と同じバイト列に戻った場合も、古いプロジェクト改訂の提案は失効したままとする。PythonとJavaScriptの参照ホストで、各段階の改訂番号、保存バイトのSHA-256、両方のテンポ情報を照合した。 [保存競合とUndo・Redoの図解](../../examples/sdk/musicxml-playback/README.md#tempo-import-save)

OSTFPの試作では、同梱Coreとローカル素材、および静的ルーティングのみのProduction Sessionを対象とする。テンポ編集後のCoreのSHA-256をManifestとProductionに設定し、変更したProductionのSHA-256をManifestの文書宣言に反映する。素材のバイト列と束縛は保持する。テンポは再生時間に影響するため、オートメーション、録音の配置、レンダー、セッションなどを含む場合は、ハッシュ更新だけで対応済みと判断せず診断を返す。文書・改訂IDを持つCoreも、改訂の発行と付随文書への影響を別に扱う。固定5.4仕様の§26にあるScore改訂と文書の再束縛の区別を踏まえた参照例であり、採用規格やスキーマの変更はない。 [OSTFP候補生成と参照更新の図解](../../examples/sdk/musicxml-playback/README.md#tempo-import-ostfp)

OSTFPの条件付き保存では、同梱CoreのSHA-256が一致していても、提案元のZIPが現在のZIPと異なれば古い候補を拒否する。PythonとJavaScriptの参照ホストでManifestのタイトル変更との競合を実行し、再読込後の保存、Undo・Redoで各ZIPの完全一致、WAVの束縛、ルーティングと参照ハッシュを照合した。 [OSTFPの保存と復元の図解](../../examples/sdk/musicxml-playback/README.md#tempo-import-ostfp-save)

固定5.4のProduction Sessionが定義する `native` の比較例では、開始tickとWAVの選択フレーム範囲を両方保持する。120 BPMから108.125 BPMにすると、tick 480の開始時刻は1/2秒から96/173秒に移る。対応するWAVの先頭フレームはどちらも2000で、元の素材バイトは一致する。遅い方ではリージョン終端より前に選択フレームが尽きる。既存の取り込み試作はこの変更を自動適用せず、Productionの検討を要求する。 [録音リージョンの時間軸](../../examples/sdk/musicxml-playback/README.md#native-region-tempo)

SDKはネイティブ録音のVisit内フレーム位置とCompの切り出しを照合するとき、元Coreに書かれたBPMの十進値を分数として積分する。480 PPQ、120.1 BPM、9,608 Hzでは1 tickが正確に10フレーム進む。選択素材の範囲を超える場合の終了条件は継承仕様に従う。

録音を含むテンポ変更案では、既存のtickと素材フレームの範囲を保持した場合の秒位置、到達するフレーム境界、無音区間を適用前に比較する。試作の対象は静的ルーティング、正確に解決できるPCM WAVE素材、フェードなしの単一nativeリージョン。後続のテンポ変更は保持する。適用する場合は、報告した秒位置や無音区間への影響を利用側で明示確認する。試作は読み取りのみで、着手したときのOSTFP、Core、MusicXML、WAVをダイジェストで識別する。複数リージョン、Compなどの時間依存状態の再束縛は別扱いとする。 [適用前の比較例](../../examples/sdk/musicxml-playback/README.md#native-region-tempo-review)

明示確認の参照記録は `reviewSha256` と4つの入力のSHA-256を保持する。検証側は同じ入力から比較結果を再計算し、秒位置とフレーム範囲を含む全体の識別子を照合する。Manifestだけの編集やMusicXMLの再整形でも元の記録は失効する。利用者と権限の確認はホストの責務とする。この参照記録は受け入れた内容の確認に使い、OSTFP候補の生成や保存は別工程とする。 [受け入れ記録の作成と検証](../../examples/sdk/musicxml-playback/README.md#native-region-tempo-acceptance)

別入口の候補生成では、受け入れ記録を照合し、先頭の再生テンポの数値トークンと必要な参照ハッシュだけを更新する。WAV、リージョンのtickとフレーム、後続テンポ、記譜のテンポ記号は保持する。候補ZIPを開き直して、新しいテンポで求めた秒位置と無音区間が確認済みの計算結果と一致することを検査する。変更が不要な場合は元のZIPを返す。 [確認済みの録音テンポからOSTFP候補を生成](../../examples/sdk/musicxml-playback/README.md#native-region-tempo-candidate)

条件付き保存の参照例では、Manifestだけが変更された場合も既存の受け入れ記録を失効させる。新しいZIPから比較を作り直し、再確認を経た候補を保存する。Undoは競合相手が最後に保存したZIPと取り込み前の録音位置を復元し、Redoは取り込み後のZIPと確認済みの録音位置を復元する。 [受け入れ後の条件付き保存と復元](../../examples/sdk/musicxml-playback/README.md#native-region-tempo-save)

読み取り専用の参照例は複数のネイティブ録音をチャンネル別に比較できる。変更対象のテンポ区間より後に収まる録音は、曲中の秒位置が移動しても、再生時間と使用するソースフレームが変わらない。複数録音用の受け入れ記録は比較結果全体と、レポート順に並ぶWAVのダイジェストを照合する。候補として書き出したOSTFPを開き直し、全リージョンのチャンネル、ソースフレーム範囲、WAVと再生位置が確認済みの内容と一致することを検査する。 [複数録音の候補生成](../../examples/sdk/musicxml-playback/README.md#multiple-recordings-stage)

PythonとJavaScriptの参照ホストは、同じ元ZIPと候補から独立して保存手順を実行する。JavaScriptではネイティブVisitのフレーム位置から録音の秒位置と無音区間を求め、受け入れ記録の比較結果と照合する。保存したZIPの識別子と、相互に読み直したSQLiteの保存記録も照合する。

## 5.4 Audio Modelの検査範囲

固定5.4.0の COMPLETE_MANUAL §9 AUDIO-RENDER-01 は全依存元のピンを要求する。既知でダイジェストの合う追加のSourceピンも受理する。§9.1 AUDIO-PLAY-01 のdeltaに対しては、試作で明示された範囲・チャンネル・サンプル格子の1対1対応を検査する。例えば、一つの原本区間を複数の出力regionに分けた配置の照合は未対応として報告する。原本のバイト保存や移行の扱いは従来どおりで、スキーマ変更はない。

### Performance Visit全区間への拡張案

検査対象を有限のVisitとその半開区間で指定し、regionの開始・終了と保存選択が変化するTickで分割する。各部分区間で対象範囲と原本・出力の選択を照合する。例えば出力regionがTick 240から選択される場合、区間 [0, 480) の両側に同じ適合判定を適用しない。変化点を確定できない場合は検査を保留し、検査できた範囲を返す。基準となる5.4のAUDIO-PLAY-01と保存形式は維持する。両SDKの6.0試作は、参加regionのStepミュートオートメーションの変化点も境界に含める。区間数と境界比較回数は呼び出し側が制限する。区間検査の選択エラーにはVisit相対の半開区間、開始時点のScore Tick、RenderとEdit PlanのIDを付ける。未解決計画の出力は未選択Compに保持できる。Visit上でその出力が選択された区間は再生条件を満たさない。継承データの書き換えやスキーマ変更は不要。

保存Compの選択と通常regionのStepミュートを区別する。AUDIO-PLAY-01に従い、有効な保存Renderの参加regionにミュートレーンがあれば、有効区間に participant-mute-automation を報告する。例えば、出力がTick 1で解除されTick 2で再度ミュートされる場合の診断区間は [1, 2)。未選択区間は検査を継続する。管理対象regionへのオートメーションを拒否する継承規則も維持する。
