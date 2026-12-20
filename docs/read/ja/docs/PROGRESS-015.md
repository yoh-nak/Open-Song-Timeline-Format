<a id="開発引き継ぎ記録"></a>
# 開発・検証の引き継ぎ記録

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-015.md) [![日本語](../../../images/nav/lang-ja.svg)](PROGRESS-015.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-015.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-015.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../PROGRESS.md)


[五線・小節位置検出 0.1.0-rc.1 プレビュー](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[記録一覧](PROGRESS.md) · 1401–1500

## 録音リージョンのテンポ変更を確認した記録を検証

developの345386d1から、秒位置と無音区間を含むレビュー全体のSHA-256を表示し、利用側が指定したレビューと現時点の結果が一致する場合にだけ受け入れ記録を作る参照操作を追加した。MusicXMLが空白だけ変化した場合、Coreが同じでもManifestが変化した場合、WAV識別子の差を含む10テストが通過した。元ファイルへの変更と候補の生成は行わない。次は受け入れ済みの単一リージョンを、参照を更新したOSTFP候補へ変換する。正式リリースは保留。 [受け入れ記録の作成と検証](../examples/sdk/musicxml-playback/README.md#native-region-tempo-acceptance)

## 録音を含むOSTFPのテンポ変更を事前に比較

developのeaeef902から、単一のネイティブ録音について、変更前後の秒位置、読み出し終端と無音区間を比較する読み取り専用の参照ツールを追加した。後続テンポを含む場合と120.1 BPMの分数計算、CompやWAVの不一致を拒否する例を含む6テストが通過。CLIでも元のOSTFPが変化しないことを確認した。次はレビュー結果を明示的に承認するときの識別子と更新条件を定義する。保存への適用と正式リリースは保留。 [録音リージョンの事前確認](../examples/sdk/musicxml-playback/README.md#native-region-tempo-review)

## ネイティブ録音のフレーム位置を元Coreの十進BPMで計算

developのecce90beから、PythonとJavaScriptのVisit再生位置およびAudio Compの切り出しを、元のJSONのBPMを使って計算するよう修正した。120.1 BPMの例で理想の終端フレームは12002000/1201となり、9,608 Hzの別例では切り出しがフレーム[4400, 5600)と完全に一致した。両言語の参照照合、TypeScriptビルド、JavaScript 84テスト、Python 72テストが通過。次は録音の位置が変わることを確認したうえで適用できる条件を定義する。実DAWでの確認と正式リリースは保留。 [再現手順](../examples/sdk/musicxml-playback/README.md#native-region-tempo)

## 録音リージョンの秒位置と素材フレームを別々に照合

developの5f079eadから、同じWAVのフレーム範囲を参照するネイティブ録音を、120 BPMと108.125 BPMで比較した。再生開始は1/2秒から96/173秒に移り、遅い方では選択フレームが先に尽きた。Python・JavaScriptのVisit検査が一致し、既存のOSTFP取り込みが録音リージョンのあるProductionを要確認として拒否することも検証した。別途120.1 BPMでは、Pythonのフレーム分数がJSONの十進値から求めた結果とわずかに異なることを観測した。次は両SDKのテンポの取得経路を調べる。音声レンダーと正式リリースは保留。 [録音リージョンとテンポの図解](../examples/sdk/musicxml-playback/README.md#native-region-tempo)

## OSTFPのテンポ保存と復元をJavaScriptとPythonで照合

developの2fa66c63から、Pythonで作ったOSTFP候補をJavaScriptの参照ホストにも渡し、独立したSQLiteデータベースで競合、保存、Undo・Redoを実行した。両ホストの改訂、ZIP・Core・Production・WAVのSHA-256と出力ルートが一致。JavaScriptが書いた保存記録4件と競合による記録なしをPythonから確認した。次はネイティブ録音リージョンを含むProductionで、ソースフレームを保持した場合の秒位置の変化を検証する。実DAWは未検証で、正式リリースは保留。 [両ホストの再現手順](../examples/sdk/musicxml-playback/README.md#tempo-import-ostfp-save)

## OSTFPのテンポ取り込みを条件付き保存とUndoに接続

developのcd2e5733から、Python参照ホストで、同梱Coreが同じまま別接続がManifestのタイトルを保存する競合を再現した。古いZIPの候補は拒否し、再読込後は新しいタイトルを保持してテンポと記譜記号を保存できた。Undo・Redoで各ZIPをバイト単位で復元し、WAV、素材の束縛、ルーティングと参照ハッシュを再読込後も照合した。次はJavaScript参照ホストでも同じ検証を行う。実DAWと正式リリースは保留。 [保存と復元の図解](../examples/sdk/musicxml-playback/README.md#tempo-import-ostfp-save)

## MusicXMLの冒頭テンポをOSTFP候補に反映

developの09921092から、OSTFP・同梱Core・MusicXMLの識別子と変更対象メンバーをプレビューし、照合後にOSTFP候補を生成する参照例を追加した。静的ルーティングのProductionとManifestの参照を更新し、WAVと素材束縛を保持した。処理範囲外のオートメーション、Coreの改訂情報、Manifestメタデータは診断する。7テスト、6.0スキーマ検証、JavaScriptでの再読込とWAV解決が通過。既存OSTFPへの保存とUndoは未実装。正式リリースは保留。 [OSTFP候補生成の図解](../examples/sdk/musicxml-playback/README.md#tempo-import-ostfp)

## 単体Coreのテンポ保存をJavaScriptとPythonで照合

developの4a3e6f24から、Pythonで生成した候補をJavaScript参照ホストでも保存した。独立したSQLiteデータベースで競合、再読込、保存、Undo・Redoを実行し、改訂とCoreのSHA-256が一致した。JavaScriptの保存受領記録4件と拒否時の記録なしをPythonから確認した。次はOSTFPのManifestと付随文書への影響範囲を調べる。実DAWとOSTFPでの保存は未検証。正式リリースは保留。 [両ホストの再現手順](../examples/sdk/musicxml-playback/README.md#tempo-import-save)

## MusicXMLのテンポ取り込みを条件付き保存とUndoに接続

developの58ecd776から、Python参照ホストとSQLiteの2接続で、保存直前に曲名の更新が割り込むケースを検証した。古い候補の保存は拒否され、受付記録も残らない。再読込後に候補を作り直すと、先に保存された曲名と後続テンポを保持しながら、冒頭テンポと記譜記号を同時に保存できた。UndoとRedoで各スコアのバイト列を完全に復元し、再接続でも最後の結果を確認した。次はJavaScript参照ホストで同じ保存とUndoを照合する。OSTFPと正式リリースは保留。 [保存競合の図解と実行手順](../examples/sdk/musicxml-playback/README.md#tempo-import-save)

## MusicXML冒頭テンポのCore候補を生成

developの15af8b9cから、プレビューの両SHA-256を照合して冒頭テンポと記譜記号の不足分を追加するCore候補生成を実装した。7テストで、他のJSONの完全保持、追加不要時の原本一致、小数の保持、入力変更・競合時の拒否を確認した。CLIで生成した候補は6.0スキーマ検証とPython・JavaScript SDKでの再読込を通過。元ファイルへの保存、Undo、OSTFPは未実装。次は参照ホストの条件付き保存へ接続する。正式リリースは保留。 [候補生成と再読込](../examples/sdk/musicxml-playback/README.md#tempo-import-staging)

## MusicXML冒頭テンポの適用プレビューを追加

developのfa86f58dから、MusicXMLと既存Coreを読み、冒頭テンポと指定したNotation小節への記号の追加・再利用・競合を判定するPythonの参照例を追加した。元ファイルのSHA-256と採用根拠を結果に記録する。小数の微差、同値の数値表記、IDの衝突、イベントに紐付いた既存の記号を含む10テストが通過。次は元のバイト列を照合したうえで、関係しないJSONを保持したCore候補を生成する。ファイル書き込み、SDK公開API、正式リリースは保留。 [適用プレビュー](../examples/sdk/musicxml-playback/README.md#tempo-import-preview)

## MusicXMLの冒頭テンポの保存先をCoreサンプルで確認

developのf50aae5dから、再生値108.125 BPMをCoreのtick 0、付点四分音符＝90をNotationの小節先頭へ置いたサンプルを用意した。MusicXML読み取り結果と分数で照合し、6.0のスキーマ検証と、Python・JavaScript SDKでのノート読み取りが通過した。既存プロジェクトの競合判定と書き込みは未実装。次は既存のテンポと小節IDを確認する適用候補を検証する。正式リリースは保留。 [Coreの保存例と照合方法](../examples/sdk/musicxml-playback/README.md#tempo-placement)

## MusicXMLの冒頭テンポを読み取る参照ツールを追加

developの7b133ad3から、MusicXML 4.0の冒頭の指示を読み取り、元の位置、記譜の表示値、四分音符換算値、明示再生値と採用元をJSONで返す参照ツールを追加した。23件の診断例を含む4テスト、既存3ケースとの比較、Coreの4回のVisitが通過した。次は既存CoreとNotationへの対応を、書き込みから独立した候補として照合する。SDK公開API、Coreの書き込み、再生は未実装。正式リリースは保留。 [参照ツールと診断](../examples/sdk/musicxml-playback/README.md#initial-tempo-reader)

## MusicXMLの表示テンポと明示再生テンポを別々に照合

developのdacbf78cから、再生テンポが135 BPM、108 BPM、指定なしの3ケースを照合した。付点四分音符＝90の表示を保存し、108 BPMを明示した場合の最初の2/4小節は10/9秒、表示から135 BPMを採用した場合は8/9秒と分数で確認した。公式4.0 XSDと専用チェッカーは全3ケースで通過。次は限定したテンポ取り込みの入力範囲と診断を定義する。変換器と音声出力は未検証。正式リリースは保留。 [期待値と検証コード](../examples/sdk/musicxml-playback/README.md)

## MusicXMLの記譜と再生を照合するサンプルを追加

developの9a44e76fから、フルートだけのクレッシェンド、付点四分音符＝90と明示の再生テンポ135 BPM、1・2番括弧を持つMusicXMLを追加した。公式4.0 XSDと専用チェッカーが通過した。期待値から用意したCoreをPython SDKで読み、小節1→2→1→3のノート開始・終了位置を確認した。次は明示テンポと記譜の四分音符換算値が異なる例を追加する。変換器・実アプリでの再生は未検証。正式リリースは保留。 [図解と再現手順](../examples/sdk/musicxml-playback/README.md)

## 全トラックの一括解除を実DAW向けの採取検証に追加

developのdb56f2e8から、`--all-track-unfreeze` でMIDIとオーディオを含むOSTFP 13段階、WAV 59本、改訂記録を照合できるようにした。保存競合後の両フリーズとフェーダー値、解除後の両信号と残されたWAV、Undo・Redo後のZIPを確認する。模擬テスト29件が通過し、片方だけの解除、復元ZIPの変更、拒否時の改訂の進行、MIDI信号の誤りを検出した。実DAWでの採取は未実施で、次は対応アダプターで採取する。正式リリースは保留。 [一括解除の採取手順](../examples/sdk/track-freeze/README.md#capture-all-track-unfreeze)

## 一括解除の保存とUndoを参照ホストで検証

developの877a8616から、MIDIとオーディオの一括解除を1回の改訂として処理する参照例を追加した。保存が競合すると、保存済みZIPには両方のフリーズと先に確定したフェーダー値が残る。再読込後は古いZIPを元にした解除を拒否し、現在のZIPに基づく一括解除を1回で保存する。公開形式のリーダーで両WAVを解決し、Undo・Redoで直前と直後のZIPを完全に復元した。両参照ホストで保存16段階が一致した。実DAWの再生は未検証。正式リリースは保留。 [一括解除の保存とUndoの図解](../examples/sdk/track-freeze/README.md#save-all-track-unfreeze-and-undo-it)

## 全トラックのフリーズを一括解除するSDK APIを追加

developのa271b9feから、`stageDraftTrackUnfreezeAll` と `stage_draft_track_unfreeze_all` を追加した。フリーズ中の全トラックが再び元の入力を使えるか確認し、フリーズ記録をまとめて外したOSTFPの保存候補を返す。WAVとミキサー設定は保持する。入力不足では候補を返さない。MIDIとオーディオの一括解除、個別解除との比較、入力ZIPの競合やDSP文書の参照更新を含む9ケースが両SDKで通過した。次は一括解除を参照ホストの条件付き保存とUndoにつなぐ。実DAW検証は未実施。正式リリースは保留。 [全トラック解除の図解と例](../examples/sdk/track-freeze/README.md#unfreeze-all-tracks-in-one-save)

## 再レンダーを実DAW向けの採取検証に追加

developの69c1f849から、`--rerender` でOSTFP 12段階、WAV 48本、改訂記録を検証できるようにした。先に確定したフェーダー値、古い入力の拒否、両WAVの紐付けと選択ID、Undo・Redo後のZIPを照合する。既存の採取形式も使える。模擬テスト24件が通過し、MIDIとオーディオの正常系と、入力ハッシュ・マスター信号・選択ID・復元ZIPの誤りを検出した。実DAWの採取は未実施で、次は対応するDAWアダプターから出力を取得する。正式リリースは保留。 [再レンダーの採取手順と図解](../examples/sdk/track-freeze/README.md#capture-a-replacement-freeze-render)

## 再レンダーの条件付き保存とUndoを参照ホストで検証

developの726a4103から、差し替え候補を用意した後に別接続がフェーダーを保存するケースを追加した。競合した保存は記録を残さず、再読込後も古いZIPを元にした提案を拒否する。現在のZIPに基づく差し替えは1回の改訂で保存でき、再読込時に新しいWAVと競合で確定したフェーダー値を確認した。古いWAVも参照でき、UndoとRedoでそれぞれのZIPを完全に復元した。Node.jsとPythonの保存12段階が一致した。実DAWは未検証で、次は独立DAWの採取手順に同じ観測を追加する。正式リリースは保留。 [保存と再読込の図解](../examples/sdk/track-freeze/README.md#save-a-replacement-and-undo-it)

## 再レンダーでフリーズ音声を差し替えるAPIを追加

developのcf2dfaa3から、TypeScript/JavaScriptの `stageDraftTrackRerender` とPythonの `stage_draft_track_rerender` を追加した。フリーズ中のZIPを基準に、新しいWAVとManifestの参照を追加し、対象のフリーズ記録だけを同じ配列位置で更新する。古いWAV、ほかのフリーズとミキサー編集を維持する。再レンダー10ケースと既存のフリーズ74ケースが両SDKで通過した。次は参照ホストで差し替えの条件付き保存、再読込、Undoを照合する。実DAW検証には引き続き対応アダプターが必要。正式リリースは保留。 [図解とAPIの使い方](../examples/sdk/track-freeze/README.md#replace-a-saved-freeze-render)

## DAWアダプターの起動と出力の照合を接続

developのf5d6ee52から、`--host-adapter` で採取条件のJSONと出力先をDAWアダプターへ渡し、その出力を同じ実行で照合できるようにした。照合が通れば、アダプター、採取条件、各出力のSHA-256を記録する。採取済みのディレクトリーも従来どおり検証できる。模擬アダプターで基本版と拡張版を実行し、異常終了、タイムアウト、採取不足、出力先に既存ファイルがある場合の扱いを確認した。実DAWは未検証で、次は実DAWにつながるアダプターをこの入口に接続する。正式リリースは保留。 [実行方法とJSON項目](../examples/sdk/track-freeze/README.md#run-a-daw-capture-adapter)

## 実DAW向けの採取検証にフリーズ中の編集を追加

developの2838ec3bから、照合ツールに `--device-edit` を追加した。OSTFP 11段階、WAV 44本、改訂履歴を使い、拒否後に保存状態が変わらないこと、解除と編集が1回で保存されること、Undo・RedoでZIPと信号が復元されることを確認する。従来の6段階の検証も利用できる。MIDI・オーディオの正常系と、改訂・信号・復元ZIPの誤りの検出を含む模擬テスト12件が通過した。実DAWと実プラグインは未検証で、次は対応アダプターから実データを取得する。正式リリースは保留。 [拡張した採取と照合の手順](../examples/sdk/track-freeze/README.md#capture-device-edits-while-frozen)

## フリーズ中の編集と、解除を伴う編集の保存を照合

developの9dc1f9f5から、Node.jsとPythonの参照ホストで、フリーズ中のフェーダー変更と元のデバイス制御の編集を比較した。フェーダーの変更ではフリーズWAVを維持し、元のデバイス制御だけを変える操作は拒否した。解除と編集を組み合わせた場合は1回の改訂と条件付き保存で反映でき、編集段階で失敗すると保存ZIPと通知の状態が変化しなかった。1回のUndoとRedoで各ZIPを完全に復元した。9段階と拒否2件を両言語で照合した。実DAWは未検証。次は独立DAW用の採取手順に同じ操作を追加する。正式リリースは保留。 [編集と保存の図解](../examples/sdk/track-freeze/README.md#edit-a-frozen-track)

## 途中で有効になるデバイスのフリーズ依存関係を検査

developのb14149a0から、有効化とバイパスのステップオートメーションを同じtickで適用し、実際に有効となる区間に必要なDSP素材とネイティブ状態を検査するようにした。フリーズでは終了tickを含めず、解除ではライブのタイムライン全体を検査する。追加9ケースを含む両SDKの74ケースと参照ホスト、信号経路、模擬採取7件が通過した。DSP実行と実DAWは未検証。次はフリーズ中に元のデバイス制御を編集した場合と、フェーダー側を変更した場合の保存動作を照合する。正式リリースは保留。 [保存候補の依存関係](../examples/sdk/track-freeze/README.md#portable-dsp-dependencies)

## Portable DSPの依存素材を検査してフリーズ・解除を保存

developの5b45bed4から、保存時に有効なPortable DSPのグラフ、チャンネルへの割り当て、係数などの素材の参照を検査するようにした。ProductionへのSHA-256参照とManifestのハッシュを一緒に更新し、グラフの定義と係数ファイルを保持する。両SDKで65ケースが通過し、参照ホストと信号経路の検証、模擬採取7件も通過した。Portable DSPの実行や実DAWとの往復は未検証。次は有効化・バイパスのオートメーションで途中から必要になるDSP素材を検査する。正式リリースは保留。 [依存素材と保存の図解](../examples/sdk/track-freeze/README.md#portable-dsp-dependencies)

## 元のPCM WAVと素材の宣言値を照合

developの8ffbcba8から、SDKが読み取れる整数PCM WAVについて、実フレーム数・チャンネル数・サンプルレートがProductionの宣言と異なる場合、フリーズまたは解除の保存候補を作らないようにした。3ケースを追加し、両SDKで計58ケース、参照ホストと信号経路の検証、模擬採取7件が通過した。次のSDK作業は、Portable DSPが選択されたデバイスについて、保存済みの依存素材を再生経路の検査で確認すること。実DAW検証には対応アダプターが必要。正式リリースは保留。 [元の素材の検査条件](../examples/sdk/track-freeze/README.md#stage-a-render-for-conditional-save)

## フリーズと解除の保存前に元の音声範囲を検査

developの1e9416adから、TypeScript/JavaScriptとPythonで、素材の宣言フレーム数を超えるリージョンと、フェードの合計がリージョン長を超える指定を拒否するようにした。Coreトラックの参照切れも既存のパッケージ検査で拒否することを確認した。保存候補の16ケース、解除の10ケース、宣言とフリーズWAVの29ケース、参照ホストと模擬採取7件が通過した。元の音声のデコードと実DAW検証は未確認。次は `examples/sdk/track-freeze/check-stage.py` で元の整数PCM WAVEと素材の宣言値を照合する。正式リリースは保留。 [ステージングの図解と制約](../examples/sdk/track-freeze/README.md#stage-a-render-for-conditional-save)

## オーディオトラックのフリーズで元のWAVと配置を照合

developのfcc5fb8cから、実DAW向けの照合ツールに単一オーディオリージョンの検証を追加した。Manifestから元の録音WAVを解決し、素材内の開始フレームと曲上の開始tickを別々に反映した22,500フレームを、採取した信号とフリーズWAVに照合する。模擬データでは、素材フレーム1500からの音をタイムラインのフレーム3750へ配置し、前後が無音になることを確認した。誤った素材開始位置や解除時のリージョン変更を検出する。実DAWのMIDI・オーディオ両トラックの採取には対応アダプターが必要。正式リリースは保留。 [設定と再現手順](../examples/sdk/track-freeze/README.md#check-a-daw-capture)

## 実DAWのMIDIフリーズ計測を照合する手順を追加

developの4f6583f1から、外部ホストが出力したOSTFPの6段階とWAVの24本を比較するツールを追加した。元のスコアと素材、フリーズWAV、プリとポストのセンド、マスターの信号を照合する。古い改訂を使った解除の後と、現在の改訂で解除してUndoした後のZIPは、フェーダー変更を確定したZIPと完全一致することを確認する。模擬データ4件で、正常時の証拠記録と、ZIPの変更・センドの取り違え・二重再生の検出を確認した。実DAWと実プラグインは未検証で、次は対応アダプターで出力を採取し、同ツールを実データに適用する。正式リリースは保留。 [採取と照合の手順](../examples/sdk/track-freeze/README.md#check-a-daw-capture)

## MIDIフリーズと2種類のセンドの信号を検証

developの06b16bc6から、TypeScript/JavaScriptとPythonの再生経路検査が、保存されたプリ／ポストフェーダーのセンドを返すよう修正した。Pythonの参照ホストはテスト音源とインサートで作った36万PCMフレームとフリーズWAVを照合した。フリーズ中は2つの処理を通さず、フェーダーを半分にしてもプリのセンドは1920のまま、ポストは1920から960に下がった。解除後は両処理を復帰し、フェーダー値を保持した。JavaScriptでも各段階のセンド設定を照合した。既存のフリーズ50ケース、SQLite参照ホストの6段階、Pythonのバイト処理55件を再検証した。実DAWの信号・プラグイン処理は未検証。次は参照例を基準に実ホストの音声、保存、Undoを採取する。実ホストでの採取には対応アダプターが必要。正式リリースは保留。 [信号経路と再現手順](../examples/sdk/track-freeze/README.md#follow-a-midi-freeze-through-two-sends)

## 参照ホストでフリーズの条件付き保存・Undoと音声選択を検証

developの55f769fbから、`examples/sdk/track-freeze/check-host.py` とNode.js参照ホストを追加した。SQLiteの保存結果と操作記録を別接続で確認し、両SDKで6つの保存時点の内容が一致した。競合した解除の保存は既存ZIPを上書きせず、開き直した後の解除は先に確定したゲインを保持した。Undoで直前のZIPをバイト単位で復元した。単一オーディオリージョンの実行例では、フリーズ中だけレンダー音声のPCMサンプルをフェーダー前で取得した。既存の50ケースも通過した。実DAWの音声出力・プラグイン処理とMIDIの再生は未検証。次は音源・インサート・センドを含む再生経路を検証する。正式リリースは保留。 [参照ホストの実行例](../examples/sdk/track-freeze/README.md#save-and-undo-in-a-reference-host)

## フリーズ解除候補でミキサー設定と元の素材を保持

developの1a3b2a8bから、TypeScript/JavaScriptとPythonで対象チャンネルだけを解除する草案OSTFPを作れるようにした。両SDKの候補はバイト単位で一致し、後から変更したゲイン・パン・センド設定、別チャンネルのフリーズ、既存WAVとManifestの参照を保持した。既にライブなら入力ZIPをそのまま返し、元の音声を解決できない場合や確認後にZIPが変わった場合は拒否する。最後の記録を外した候補は通常のOSTFPリーダーで開けることも確認した。解除8ケースと既存のフリーズ42ケースが通過した。正式リリースは保留。次は参照ホストで条件付き保存とUndoに接続し、フリーズ中と解除後の信号経路を検証する。 [解除候補の例](../examples/sdk/track-freeze/README.md#stage-an-unfreeze)

## フリーズ音声を含む草案OSTFPの保存候補を作成

developの38e55655から、TypeScript/JavaScriptとPythonで、ホストが用意したPCM WAVEとフリーズ記録を保存候補のZIPにまとめる処理を追加した。レンダー元ZIPのSHA-256を照合し、スコア・既存のWAV・ミキサー設定を保持する。MIDIとオーディオの候補ZIPは両SDKでバイト単位に一致した。保存候補13ケース、音声付き検査11ケース、宣言検査18ケースが通過した。正式リリースは保留。条件付き保存・再生はホスト側で行う。次は `examples/sdk/track-freeze/check-stage.py` を使い、レンダーと他のチャンネルの記録を維持したまま対象のフリーズを解除する候補を検証する。 [図解と作成例](../examples/sdk/track-freeze/README.md#stage-a-render-for-conditional-save)

## 草案OSTFPのフリーズ音声とフレーム数を照合

developの8c571e2bから、TypeScript/JavaScriptとPythonに草案OSTFP専用のフリーズ検査APIを追加した。Manifestの明示的な束縛を通じて埋め込みWAVを読み、PCMのチャンネル数・サンプルレート・実フレーム数を照合した。保存済みの小数BPMや途中のテンポ変更から、必要なフレーム数を正確に切り上げて求められる。両SDKで宣言18ケースと音声付き11ケースが通過し、従来の公開リーダーは草案を引き続き拒否した。TypeScriptビルド、両SDKの既存の区間長試験、API索引の照合も通過した。再生やフリーズ・解除の確定は未実装。次は `examples/sdk/track-freeze/check-bound.py` の検査を使い、WAV・Manifestの束縛・フリーズ記録をまとめて保存する処理を検証する。正式リリースは保留。 [図解と検査例](../examples/sdk/track-freeze/README.md#check-an-embedded-render)

## 保存済みトラックフリーズの宣言を両SDKで検査

developの4b6910a3から、TypeScript/JavaScriptに `inspectDraftTrackFreezes`、Pythonに `inspect_draft_track_freezes` を追加した。Productionの保存レコードからチャンネル・素材ID・終了tickを取得し、古いスコア、欠落や重複した宣言、チャンネル数の不一致を報告する。原本のProduction JSONは保持した。TypeScriptビルドと両SDK共通の18ケースが通過し、実行例では既存OSTFPのスコアSHA-256と照合した。Manifestによる実素材の解決、PCMとフレーム数の検証、フリーズ・解除の書き込みは未実装。次は既存のManifestリゾルバーとPCM・テンポ処理を接続する。正式リリースは保留。 [読み取りの実行例](../examples/sdk/track-freeze/README.md)

## 音声付きOSTFPの同一性比較を小さな区間に分割

developの59c7aa0bから、TypeScript版の外部セッションが編集・再読込時に行うOSTFPのバイト比較を、最大64 KiBずつに分けた。別々に読み込んだ同一データでは再読込通知が出ず、末尾の1バイトだけ違う編集は確定でき、Undoで元の内容に戻ることを確認した。TypeScriptビルド、対象回帰試験、Windows VST3の音声付きOSTFPとCore単体の参照試験が通過した。公開APIと規格の変更はなく、正式リリースは保留。同期の第三者DAW試験は対応アダプター待ち。 [再読込の実行例](../../../../examples/sdk/daw-extensions/README.md#reload-an-externally-saved-score)

## 第三者DAWの同期記録を照合するチェッカーを追加

developの21fde66aから、`examples/sdk/tools-editing/check_project_sync.py` を追加した。二つのToolを開くところから、権限変更、旧通知・応答の破棄、保存、Undo/Redo、再読込までの9段階と、保存時・再読込時のOSTFPを照合できる。模擬アダプターを別プロセスで実行するケースを含む4テストが通過した。権限外の情報、旧購読での再取得、保存時の余分な通知、音声改変、Production Sessionの参照不整合を拒否した。第三者DAWでは未実施。対応アダプターが利用でき次第、`check_project_sync.py --vst3 … --host-adapter … --host-build … --evidence …` を使い、実DAWの記録を照合する。正式リリースは保留。 [外部DAWでの検証手順](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

## Redo後のVST3提案を両SDKで検証

developの0ce7661aから、WindowsのVST3参照プラグインをビルドし、Redo後にベロシティ75を65へ変更する提案を取得した。NodeとPythonは、音程のみの閲覧権限では編集処理前に拒否し、ノート編集権限で同じ提案を一度だけ適用・保存した。両Toolは改訂5を一度取得し、音程側には元の音程だけが届いた。保存したOSTFPは両SDKで一致し、元のWAVと既存の保存記録を保持した。Windowsの音声付きOSTFP・Core単体、API索引の照合が通過した。

既存のEditing Profile比較も、JSON経路の40ケースとWindows VST3経路の30ケースが、それぞれ両参照ホストで通過した。同期の参照検証はここまで完了。現時点で残るのは第三者DAWの実際の通知・保存・Undo/Redo経路を使う相互運用試験1セット。作業環境に対応アダプターがなく、未実施。実行時は `examples/sdk/tools-editing/check.py --vst3 … --host-adapter … --host-build … --evidence …` に加え、DAW側で二つの購読の通知と読み取りを記録する。正式リリースは保留。 [外部DAWでの検証手順](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

## 再接続後のRedo保存と古い保存改訂の拒否を検証

developの73958a21から、再接続後の曲名編集をUndoしたあと、NodeとPythonでRedoを保存した。曲名編集後のOSTFPがバイト単位で復元され、両VST3 Toolは改訂4を一度だけ取得した。保存時の再取得はなかった。曲名編集とRedoの保存記録は別々に照合でき、内容が一致する過去の保存改訂からの書き込みは拒否された。Windowsで音声付きOSTFPとCore単体の参照試験が通過した。第三者DAWは未検証。正式リリースは保留。次は `examples/sdk/tools-editing/project-sync-saved.mjs` のRedo後の経路に、新しいVST3ベロシティ提案と権限の検証を接続する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 再接続後の曲名編集をUndoし、保存内容を照合

developの20e16d95から、再接続後の曲名編集をNodeとPythonでUndoして保存した。ベロシティ保存時点のOSTFPがWAVを含めてバイト単位で復元され、ベロシティ編集・曲名編集・Undoの保存記録をそれぞれ照合できた。ノート用と音程用のVST3は改訂3を一度ずつ取得し、保存時の再取得はなかった。Windowsで音声付きOSTFPとCore単体の参照試験が通過した。第三者DAWは未検証。正式リリースは保留。次は `examples/sdk/tools-editing/project-sync-saved.mjs` でRedoを保存し、改訂4への追従と過去の改訂からの書き込み拒否を検証する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 再接続後の初回編集を両VST3インスタンスに反映

developのf0a862d4から、別プロセスで開き直したOSTFPの曲名を新しい権限で編集し、保存した。ノート用と音程用のVST3は改訂2を一度ずつ取得し、重複通知での再取得はなかった。ノート用はベロシティ75を維持し、音程用には同じ音程だけが届いた。NodeとPythonの保存結果が一致し、WAVとベロシティ編集時の保存記録を保持した。Windowsで音声付きOSTFPとCore単体の参照試験が通過した。第三者DAWは未検証。正式リリースは保留。次は `examples/sdk/tools-editing/project-sync-saved.mjs` で今回の曲名編集をUndoし、ベロシティ保存時のOSTFPを復元して別の保存記録で照合する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## VST3再接続時に音程側が先に表示できることを確認

developのe57d7bd3から、再接続後のノート側で改訂1がまだ取得できない状態を2回再現した。音程用Toolは先に一度だけ読み取り、ノート用Toolは取得を保留した。ノート側の応答を用意すると、追加の通知なしで保存済みベロシティを一度だけ読み取った。Windowsで音声付きOSTFPとCore単体の参照試験が通過した。第三者DAWは未検証。正式リリースは保留。次は `examples/sdk/tools-editing/project-sync-saved.mjs` で再読込後に新しい編集を行い、VST3の各購読が改訂2へ進むことを確認する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 再読込後のノートと音程をWindows VST3で照合

developの2222fbfdから、NodeとPythonが保存・再読込で取得した表示データを使って、ノート用と音程用のVST3インスタンスを再接続した。両方とも改訂1を一度だけ取得し、旧接続の改訂10の通知は取得の前後で拒否した。ノート用にはベロシティ75が含まれ、音程用は同じ音程だけを受け取った。Windowsで音声付きOSTFPとCore単体の参照試験が通過した。第三者DAWは未検証。正式リリースは保留。次は `sdk/cpp/tests/tools_project_sync_vst3.cpp` でノート側の初回応答を遅らせ、音程側の読み取りへの影響を確認する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 保存したベロシティを別プロセスで再読込

developのb769c7b6から、NodeとPythonが互いの保存したOSTFPを別プロセスで開き直す試験を追加した。曲名・音程のみ・ノートの各購読は改訂1から始まり、前のプロセスの通知と読み取りIDを拒否した。ノート表示でベロシティ75を確認し、音程のみの表示では同じ音程だけを取得した。OSTFPとWAVの識別情報、Redoとベロシティ編集の保存記録も照合した。Windowsで音声付きOSTFPとCore単体の参照試験が通過した。再読込直後のWindows VST3接続と第三者DAWは未検証。正式リリースは保留。次は `sdk/cpp/tests/tools_project_sync_vst3.cpp` で、この再読込の購読を新しいVST3接続として再生する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 音程のみの権限からのベロシティ編集を拒否

developの243fcd60から、同じベロシティ変更を先に音程のみの購読から送った。NodeとPythonの両ホストは編集処理を呼び出す前に拒否し、改訂9と保存済みOSTFPを保持した。新しい保存記録もWindows VST3の再取得も発生しなかった。同じ提案IDと内容をノート編集権限から送ると一度だけ適用・保存された。Windowsで音声付きOSTFPとCore単体の参照試験が通過した。第三者DAWは未検証。正式リリースは保留。次は `examples/sdk/tools-editing/project-sync-saved.mjs` の保存試験で、別プロセスが最終OSTFPを開き、権限別の情報と保存記録を照合する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 競合復旧後のベロシティ編集と音程のみの購読を照合

developの2e8fac95から、音声付きOSTFPの参照試験を進めた。NodeとPythonでRedo保存後に別のノート編集権限を追加し、選択したノートのベロシティを90から75に変更した。音程だけを購読するWindows VST3のToolは編集で一度だけ読み直し、同じ音程だけを受け取った。両SDKが保存したOSTFPのバイト列は一致し、WAVと文書の参照関係を保持した。Redoの保存改訂を基準に今回の保存記録を照合できた。Windowsで音声付きOSTFPとCore単体の参照試験が通過した。第三者DAWは未検証。正式リリースは保留。次は `examples/sdk/tools-editing/project-sync-reopen.mjs` と `project_sync_reload.py` で、同じ編集を音程のみの購読から送ると拒否され、編集権限からは適用できることを検証する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 競合復旧後のRedoを保存し、保存記録を個別に照合

developのe490dbb0から、復旧後の曲名編集をRedoしてプロジェクト改訂9を保存した。Node・Pythonの両ホストで、曲名編集後のOSTFPがWAVを含めてバイト単位で一致した。途中の別プロセスの保存、曲名編集、Undo、Redoの記録を個別に照合し、現在のOSTFPと内容が同じ古い編集改訂での書き込みは拒否された。Windows VST3の両ToolはRedoで一度取得し、保存では追加取得しなかった。音声付きOSTFPとCore単体が通過した。第三者DAWは未検証で、正式リリースは保留。次は別のノート編集権限でベロシティを変更し、音程だけの購読にベロシティが渡らず、保存したOSTFPに変更と音声が残ることを検証する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 再試行の競合から復旧した後のUndoを保存

developのdce97f98から、Node・Pythonの両ホストで復旧後の曲名編集をUndoして改訂8を保存した。途中で別プロセスが保存したOSTFPがWAVを含めてバイト単位で復元され、元の保存記録とUndo後の保存記録は、同じOSTFPの識別情報でもそれぞれの保存改訂と操作IDで照合できた。内容が一致する古い保存改訂での書き込みは拒否された。Windows VST3では両ToolがUndoで一度取得し、保存では追加取得しなかった。音声付きOSTFPとCore単体の試験が通過した。第三者DAWは未検証で、正式リリースは保留。次はRedoも保存し、曲名編集を復元したOSTFPとその保存記録を照合する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 再試行の競合から復旧し、新しい保存改訂で編集を継続

developのe703e783から、再試行が拒否されたあとに編集中の変更を明示的に破棄し、別プロセスが保存したOSTFPをプロジェクト改訂6として再読込した。Node・Pythonの両ホストで新しい曲名編集を改訂7に進め、取り込んだ保存改訂を条件に保存できた。別プロセスの保存と新しい保存の記録を個別に照合し、拒否された操作に保存記録がないことも確認した。Windows VST3の両Toolは再読込と編集で一度ずつ取得し、保存では追加取得しなかった。音声付きOSTFPとCore単体が通過した。第三者DAWは未検証で、正式リリースは保留。次は復旧後の編集をUndoして保存し、別プロセスのOSTFPをバイト単位で復元した記録と元の保存記録を区別できることを検証する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 保存失敗と再試行の間に別プロセスの保存が入る場合を検証

developのef9d00bfから、保存記録を意図的に失敗させたあと、再試行前に別プロセスで異なるOSTFPを保存した。Node・Pythonの両ホストで同じ操作IDによる再試行は古い保存改訂のため拒否され、編集中の曲名と音程の表示、先に確定したOSTFPと保存記録が維持された。拒否された操作には保存記録がなかった。Windows VST3で別経路の記録を再生し、拒否後の追加取得がないことを確認した。音声付きOSTFPとCore単体の試験が通過した。第三者DAWは未検証で、正式リリースは保留。次は再試行の競合後に明示的に再読込して先に保存された版を取り込み、その保存改訂から編集を続けられることを検証する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 競合復旧後の保存記録の書き込み失敗と再試行を検証

developのff243d08から、再読込後の最初の保存で保存記録の書き込みを意図的に失敗させた。Node・Pythonの両ホストで、改訂5の編集中の曲名と音程の表示、改訂4の保存版、先に確定したOSTFPと保存記録が維持された。障害を除いて同じ操作IDで再試行すると、再読込時に取り込んだ保存改訂を条件に一度だけ保存できた。Windows VST3は保存の失敗時も再試行の成功時も追加取得しなかった。C++プローブを再ビルドし、音声付きOSTFPとCore単体が通過した。第三者DAWは未検証で、正式リリースは保留。次は書き込み失敗と再試行の間に別のプロセスが保存した場合、古い改訂の再試行が拒否されることを確認する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 保存競合から復旧したあとに新しい編集を保存

developの27acdc07から、保存競合で先に確定したOSTFPを再読込したあと、既存の曲名購読で編集して改訂5を保存した。Node・Pythonの両ホストが取り込んだ保存改訂を条件に同じOSTFPを保存し、WAVのバイト列と音程だけの購読を維持した。先に確定した保存と復旧後の保存を別々の記録で照合でき、拒否された保存の記録は作られなかった。Windows VST3の各Toolは編集後に一度取得し、保存では追加取得しなかった。音声付きOSTFPとCore単体が通過した。第三者DAWは未検証で、正式リリースは保留。次は再読込後の最初の保存で記録の書き込みを失敗させ、編集内容を保持したまま同じ操作を再試行できることを検証する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 再読込後の保存競合と明示的な復旧を検証

developの30047d62から、開き直したホストが新しい曲名を編集中に、独立プロセスで別のOSTFPを先に保存した。Node・Pythonの両方で、古い保存改訂を指定した保存と通常の再読込を拒否し、編集中の曲名、音程だけの購読、先に保存されたOSTFPと記録を維持した。明示的に編集を破棄して再読込すると、先に保存された曲名が表示され、以前のUndo履歴は消去された。Windows VST3はローカル編集と明示的な再読込で各1回取得し、競合で追加取得しなかった。C++プローブを再ビルドし、音声付きOSTFPとCore単体が通過した。第三者DAWは未検証で、正式リリースは保留。次は再読込後の新しい曲名編集を保存し、取り込んだ保存改訂が次の書き込み条件になることを確認する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 開き直したホストで旧購読からの編集を拒否し、新しい購読で保存

developの3069b05fから、Node・Pythonで相手のSDKが保存したOSTFPを開き直し、新しいプロジェクト改訂1を指定した同じ曲名編集を旧購読と新しい購読から送った。旧購読の編集は処理の呼び出し前に拒否され、保存版と記録は変わらなかった。新しい曲名購読からの編集は改訂2で確定し、読み込んだ保存改訂を条件に保存できた。Windows VST3では曲名と音程の各Toolが編集後に一度だけ取得し、編集拒否や保存では追加取得しなかった。C++プローブを再ビルドし、音声付きOSTFPとCore単体が通過した。第三者DAWは未検証で、正式リリースは保留。次は再読込後に別プロセスの保存と競合した場合の編集・読み取りの保持と明示的な再読込を検証する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 別プロセスで開き直したときの曲名・音程の購読を検証

developのa6933068から、NodeとPythonの別プロセスが相手のSDKで保存したWAL内のOSTFPを開き、完全なバイト列、WAV、直近2件の保存記録を照合した。曲名と音程だけの購読は新しいIDとプロジェクト改訂1から始まり、前の接続に宛てた改訂6の通知と読み取りIDは拒否された。Windows VST3でも、以前の通知を読み取りの前後に渡しても無視し、新しい取得元から各Toolが一度だけ読み取った。C++プローブを再ビルドし、音声付きOSTFPとCore単体が通過した。第三者DAWは未検証で、正式リリースは保留。次は `project-sync-reopen.mjs` と `project_sync_reload.py` で前の購読からの編集を拒否したあと、開き直したホストの権限で新しい編集を保存できることを確かめる。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 再送拒否のあとに新しい曲名編集を保存

developの29926050から、同じ曲名権限で別の提案IDと曲名を送信し、Node・Pythonの参照ホストでプロジェクト改訂6を保存した。前回の保存記録と新しい保存記録を取得でき、新しいOSTFPは期待したバイト列と一致した。Windows VST3では曲名と音程のToolが改訂6を一度ずつ読み取り、保存だけでは追加取得しなかった。C++プローブの再ビルドと音声付きOSTFP・Core単体の試験が通過した。第三者DAWは未検証で、正式リリースは保留。次は `examples/sdk/tools-editing/project-sync-saved.mjs` のWAL試験で保存済みOSTFPを別プロセスから開き、曲名と音程の購読を発行し直して、以前の接続に宛てた通知が無視されることを確認する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 保存済みの曲名編集を再送しても再適用されないことを検証

developの223965ebから、改訂5を保存したあと、同じ提案IDと曲名を有効な曲名権限から最新の改訂を指定して再送した。Node・Pythonの両方で `SDK.IDEMPOTENCY_CONFLICT` になり、編集処理を呼び出さず、表示、作業改訂、保存済みOSTFPと5件目の保存記録を維持した。Windows VST3の再生でも拒否後の追加取得はなかった。C++プローブを再ビルドし、音声付きOSTFPとCore単体の試験が通過した。第三者DAWは未検証で、正式リリースは保留。次は `project-sync-reopen.mjs` と `project_sync_reload.py` で再送拒否のあとに別の提案IDで曲名を編集して保存し、両Toolが次の改訂を一度取得することを照合する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 旧購読と読み取り専用購読からの編集拒否を検証

developの47a83863から、同じ曲名編集の提案IDと内容を、旧ノート購読と新しい音程だけの読み取り購読で送信した。Node・Pythonの両方で編集処理の呼び出し前に拒否され、表示、プロジェクト改訂、OSTFPのバイト列、既存の保存記録が維持された。既存の曲名権限から同じ提案を送ると1回だけ確定し、Windows VST3で拒否された2段階に追加の読み取りがないことを再生して確認した。C++プローブを再ビルドし、音声付きOSTFPとCore単体の試験が通過した。第三者DAWは未検証で、正式リリースは保留。次は `project-sync-reopen.mjs` と `project_sync_reload.py` で改訂5の正しい編集権限を使って、確定済みの提案IDを再送した場合を照合する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 取得範囲の切り替え後も別のToolで編集・保存できることを検証

developの2e3b6b4fから、Node・Pythonの参照ホストでノートの取得範囲を音程だけに絞ったあと、既存の曲名の購読から編集して改訂5を保存した。両SDKの通知と取得データが一致し、別接続から保存済みOSTFPと5件目の保存記録を照合できた。Windows VST3で曲名と音程の各Toolが改訂5を1回取得し、保存時は追加取得せず、旧取得元にも読み取り要求が戻らないことを確認した。C++プローブの再ビルドとCore単体・音声付きOSTFPの試験が通過した。第三者DAWは未検証で、正式リリースは保留。次は `project-sync-reopen.mjs` と `project_sync_reload.py` で同じ編集を旧ノート購読と音程だけの読み取り購読から送信し、拒否された操作で改訂・表示・保存記録が変わらないことを照合する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 読み取りの保留中にノートの取得範囲を音程だけに切り替え

developのc6452f9dから、Node・Pythonの参照ホストで、改訂4のノート購読を音程だけの購読に切り替え、その取得結果を記録した。旧購読の読み取りは拒否され、旧通知は新しい購読に影響しなかった。Windows VST3では、ノートの読み取りが保留中に取得元を切り替え、旧取得元が追いついても追加の読み取り要求が届かず、音程だけの取得元を1回読み取ることを確認した。曲名のToolは改訂4の表示と取得回数を維持した。C++プローブを再ビルドし、音声付きOSTFPとCore単体の試験が通過した。第三者DAWは未検証で、正式リリースは保留。次は `examples/sdk/tools-editing/project-sync-reopen.mjs` と `project_sync_reload.py` で切り替え後に別の曲名編集を保存し、改訂5の両方の取得範囲をVST3で再生する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## ノート内容が同じでも古い改訂の応答をVST3で拒否

developの52ad3582から、WAL再生で改訂4を要求中のノートToolに、改訂4と同じバイト列を持つ改訂3の応答を返した。Toolは応答を採用せず、出力を変えずに改訂4を待ち続けた。正しい改訂番号の応答が返ると、新しい通知なしで1回だけ取得でき、曲名の取得回数も増えなかった。C++プローブを再ビルドし、Node・Pythonの記録によるWindows VST3の音声付きOSTFPとCore単体の試験が通過した。第三者DAWは未検証で、正式リリースは保留。次は `sdk/cpp/tests/tools_project_sync_vst3.cpp` の `--wal-sync` で、読み取りが保留中にノートの取得範囲を絞った取得元へ切り替え、古い取得元への読み取りと通知を隔離する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## VST3でノートの取得元だけがRedoに遅れる場合を検証

developの148c2968から、`sdk/cpp/tests/tools_project_sync_vst3.cpp` のWAL再生に、ノートの取得元だけが改訂3に留まるケースを追加した。曲名のToolはRedoの改訂4を先に取得した。ノートのToolは2回取得を試しても結果を返さず、改訂4を待ち続けた。ノートの取得元が改訂4に追いつくと、新しい通知がなくても1回だけ取得できた。C++の参照プローブを再ビルドし、Node・Pythonの記録によるWindows VST3の音声付きOSTFP試験とCore単体の試験が通過した。第三者DAWは未検証で、正式リリースは保留。次はノート内容が同じでも改訂番号が古い応答が返ったとき、改訂4の要求を維持できることを検証する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## VST3でUndoより先にRedoが届く場合を検証

developの93ca7156から、`sdk/cpp/tests/tools_project_sync_vst3.cpp` のWAL再生に通知順序を変えるケースを追加した。曲名・ノートのToolは、Undo通知を保留している間は編集後の改訂2を表示し続けた。Redo通知が先に届くと改訂4を1回取得し、後から届いたUndoと重複したRedoでは表示も取得回数も変わらなかった。C++の参照プローブを再ビルドし、Node・Pythonの記録によるWindows VST3の音声付きOSTFP試験とCore単体のスモーク試験が通過した。第三者DAWは未検証で、正式リリースは保留。次はノートの取得元だけを改訂3に留め、曲名が改訂4に進んでもノートの取得が保留され、追いついた時点で一度だけ取得できることを確認する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## WAL経路のUndo・Redo通知をWindows VST3で再生

developのf3e77f33から、Node・Pythonの参照ホストがWAL経路で出した曲名とノートの通知・取得データを7段階で記録し、Windows VST3の2インスタンスで各記録を再生した。記録は両SDKで一致し、曲名とノートの各Toolは接続時と編集・Undo・Redoで1回ずつ取得し、保存だけでは追加取得しなかった。曲名は編集とUndo・Redoに追従し、選択ノートは同じ状態を保った。C++の参照プローブを再ビルドし、音声付きOSTFPとCore単体の試験が通過した。第三者DAWは未検証で、正式リリースは保留。次は `sdk/cpp/tests/tools_project_sync_vst3.cpp` の `--wal-sync` でUndoの通知を保留してRedoを先に届け、遅れたUndoと重複したRedoで取得回数や表示が変わらないことを検証する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## WALモードでRedoまで保存し、4件の保存記録を照合

developの9d841e9eから、Node・Pythonの参照ホストでUndo後にRedoし、2回目の保存とバイト単位で同じOSTFPを4つ目の操作IDで保存した。曲名とノートの購読はプロジェクト改訂4に進み、4件の保存記録を別々に照合できた。2回目とRedoのOSTFPが同じでも、2回目の保存改訂での書き込みは拒否され、記録は作られなかった。WindowsのCore単体と音声付きOSTFPの参照試験が通過した。WAL経路の購読はSDKで確認済みで、専用のVST3再生と第三者DAWは未検証。正式リリースは保留。次は `examples/sdk/tools-editing/project-sync-saved.mjs` と `project_sync_reload.py` のWAL経路でUndo・Redoの通知と取得データを記録し、Windows VST3が操作ごとに1回取得し保存だけでは取得しないことを再生して確認する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 過去と同じOSTFPを保存したUndoの記録を照合

developのaec7676fから、`examples/sdk/tools-editing/project-sync-saved.mjs` のWAL参照試験にUndoの保存を追加した。Node・Pythonの別プロセスが曲名編集を保存し、SDKのUndoで曲名とノートの表示を元に戻したあと、最初のOSTFPと完全に同じバイト列を3つ目の操作IDで保存した。最初の保存とUndoの保存は、同じOSTFPの識別情報でも、それぞれ別の保存改訂と操作IDで照合できた。古い保存改訂での書き込みは拒否され、新しい記録は作られなかった。Windows VST3のCore単体と音声付きOSTFPの試験が通過した。第三者DAWは未検証で、正式リリースは保留。次は `project-sync-reopen.mjs` と `project_sync_reload.py` でRedoも保存し、戻した編集と4回分の保存記録を照合する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## WALモードで連続した2回の保存記録を照合

developのab9fa558から、`examples/sdk/tools-editing/project-sync-saved.mjs` の `verifyWalSaveSnapshot` で、読み取り中にNode・Pythonの各プロセスが2回の曲名編集を保存するケースを追加した。読み取り中の接続では元のOSTFPが見え、2回分の新しい記録はまだ見えなかった。新しい接続では最新のOSTFPと両方の保存記録を確認でき、それぞれのOSTFPの識別情報を入れ替えた照会は拒否された。Windows VST3の音声付きOSTFPとCore単体の試験が通過した。第三者DAWは未検証で、正式リリースは保留。次はUndoを保存して以前と同じバイト列に戻したとき、同じOSTFPに対応する2件の記録を保存改訂と操作IDで区別できるか検証する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## WALモードで保存記録の書き込み失敗と再試行を検証

developの5272bd9eから、WAL参照データベースに試験用トリガーを追加し、Node・Pythonの保存記録の書き込みを意図的に失敗させた。既存の読み取り接続と新規接続の両方で、元の保存改訂とOSTFPのバイト列が維持され、新しい記録がないことを確認した。障害を除いて同じ操作を再試行すると保存改訂が1回だけ進み、確定済みOSTFPと記録がそろった。Windows VST3のCore単体と音声付きOSTFPの試験が通過した。第三者DAWは未検証で、正式リリースは保留。次は `examples/sdk/tools-editing/project-sync-saved.mjs` の `verifyWalSaveSnapshot` で元の読み取りを継続したまま2回保存し、新規接続が両方の保存記録と最新のOSTFPを照合できるかを検証する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## WALモードで保存中の読み取りを検証

developのe17beee4から、`examples/sdk/tools-editing/project-sync-saved.mjs` にWALモード専用のSQLite参照試験を追加した。Node・Pythonの各プロセスが保存を確定したあとも、読み取りを継続中の接続には元のOSTFPが見え、新しい保存記録は現れなかった。その間に開いた新しい接続には保存済みのOSTFPと対応する記録が見え、元の接続も読み取りを終えてから両方を取得できた。Windows VST3の音声付きOSTFPとCore単体の試験が通過した。第三者DAWは未検証で、正式リリースは保留。次は `verifyWalSaveSnapshot` で保存記録の書き込みに失敗させ、新しい接続からも元のOSTFPだけが見えることと、障害を取り除いた再試行が一度だけ確定することを検証する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 未使用の保存操作IDに異なるOSTFPが届く場合を検証

developのe3dc42adから、同じ操作IDと保存改訂を使うNodeとPythonのプロセスに、それぞれ異なる有効なOSTFPを準備させ、同時に保存を開始した。片方だけが確定し、もう片方は `SDK.IDEMPOTENCY_CONFLICT` になった。保存改訂は1回だけ進み、確定したOSTFPのバイト列だけが保存記録と一致した。Windows VST3の音声付きOSTFPとCore単体が通過した。第三者DAWは未検証で、正式リリースは保留。次は `examples/sdk/tools-editing/project-sync-saved.mjs` にWALモード専用のSQLiteを用意し、読み取り中に保存が確定した場合の読み取り結果を比較する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 同じ保存操作が2つのプロセスから届く場合を検証

developの3a668487から、NodeとPythonの保存プロセスを両方準備してから、同じ操作ID、保存改訂、OSTFPで保存を開始する参照試験を追加した。両方に同じ保存改訂が返り、保存改訂は1回だけ進んだ。続いて、同じ操作IDで異なる有効なOSTFPを渡すと両SDKが `SDK.IDEMPOTENCY_CONFLICT` を返し、保存済みのZIPと記録は維持された。Windows VST3の音声付きOSTFPとCore単体の試験が通過した。WALモードと第三者DAWは未検証で、正式リリースは保留。次は `examples/sdk/tools-editing/project-sync-saved.mjs` の `verifyConcurrentSaveReplay` で、未使用の操作IDに対し異なる2つのOSTFPが同時に届いた場合を検証する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 保存の確定待ちとロールバックを別接続から検証

developの91053863から、`examples/sdk/tools-editing/project-sync-saved.mjs` にSQLiteの読み取りを開いたまま別プロセスで保存するケースを追加した。NodeとPythonの書き込みが確定を待つ間は、既存の読み取り接続に元のOSTFPが見え、新しい保存記録は現れなかった。確定後は新しいOSTFPと同じ改訂の保存記録がそろい、ロック待ちがタイムアウトしてロールバックした後は元のOSTFPと改訂が維持された。Windows VST3の音声付きOSTFPとCore単体の試験が通過した。WALモードと第三者DAWは未検証。正式リリースは保留。次は同じ操作IDと同じ提出データで独立した保存プロセスを同時に起動し、保存改訂が1回だけ進み、同じ保存記録が返ることを照合する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 同じOSTFPを別の保存操作が確定した場合を検証

developの176dd212を起点に、音声付きOSTFPの参照試験へ競合ケースを追加した。書き込み前に中断した操作と、同じバイト列を保存した別プロセスの操作を比較し、保存記録は後者だけに作られることを確認した。中断した操作を古い保存改訂で再試行すると競合になり、先に保存された改訂とZIPは維持された。Windows VST3のCore単体と音声付きOSTFPのJavaScript・Python併用試験が通過した。第三者DAWは未検証で、正式リリースは保留。次は `examples/sdk/tools-editing/project-sync-saved.mjs` と `project_sync_reload.py` で、別接続が書き込みトランザクションの確定前、確定後、ロールバック後に何を読み取れるかを照合する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 書き込み前と確定後の中断を保存記録で区別

developの30768536から、別プロセスをSQLiteへの書き込み前に終了させるケースを追加した。両SDKで、操作IDと提出予定ファイルの識別情報を使って照会しても保存記録はなく、保存改訂、OSTFPのバイト、購読側の通知は変化しなかった。同じ条件で明示的に再試行すると保存は1回確定し、応答を失った後も保存記録を照会して確認できた。Windows VST3のCore単体、音声付きOSTFPのPython併用試験が通過した。第三者DAWは未検証。正式リリースは保留。次は中断後に別の操作が同じ内容を保存した場合も、元の操作の成功と区別できることを検証する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 別プロセスの保存応答を失ったときの復旧を検証

developのc924928fから、ベロシティ編集を開き直した独立ホストの条件付き保存を、応答が届かない状態で検証した。保存前の読み取り専用処理で提出予定のOSTFPの識別情報を得た。JavaScriptとPythonの保存プロセスはパッケージと保存記録を確定してから、成功応答を返さず終了した。元のホストは同じ保存を再送せず、保持した識別情報で記録を照会して成功を確認した。その保存版を採用し、新しい曲名を保存でき、ベロシティ90とWAVは維持された。Windows VST3の音声付きOSTFPのPython併用試験が通過した。第三者DAWは未検証。正式リリースは保留。次は書き込み前に終了し、保存記録がない場合の扱いを検証する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 別プロセスの保存記録を後続の保存から独立して確認

developの34d49807から、開き直したホストが曲名を条件付き保存するとき、操作IDに対応する保存記録をSQLiteに残す経路を追加した。元のホストがその後に別の曲名を保存しても、独立プロセスは最初の保存改訂とOSTFPの識別情報から過去の保存結果を確認できた。過去の操作IDに最新OSTFPを組み合わせた照会は拒否され、最新ファイルはそのまま保持された。JavaScriptとPythonの照合、Windows VST3のCore単体と音声付きOSTFPの試験が通過した。第三者DAWは未検証。正式リリースは保留。次は別プロセスの保存応答が失われた場合に、同じ保存を送り直さず記録から復旧する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 保存競合と復旧をWindows VST3で再生

developのb8c06c91から、両SDKの通知記録に、別プロセスとの保存競合と復旧を含む9段階を追加した。Windows VST3で、別プロセスの保存、古い保存の拒否、再読込の拒否、保存の成功では取得回数が増えなかった。ローカルUndoと明示的な再読込、続く曲名編集では曲名とノートの各Toolが1回取得した。両SDKの全44段階が一致し、プローブ再ビルドと音声付きOSTFPのPython併用試験が通過した。第三者DAWは未検証。正式リリースは保留。次は別プロセスの保存記録を付け、後続の保存があってもその結果だけを確認できるか検証する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 保存競合後、元のホストで新しい保存版を採用

developのc4543fa7から、元のホストが改訂24で保存できなかったUndoを明示的に破棄し、別プロセスの保存版を改訂25として採用する試験を追加した。通常の再読込と古い改訂を使った破棄確認は両SDKで拒否された。採用後も曲名とノートの購読は継続し、以前のUndo・Redo履歴は消去された。取得したSQLiteの保存改訂を使い、次の曲名変更を改訂26として保存できた。別プロセスで新しい曲名、ベロシティ90、同じWAVを確認し、両SDKで全同梱ファイルが一致した。Windows VST3のCore単体と音声付きOSTFPのPython併用試験が通過した。第三者DAWは未検証。正式リリースは保留。次は競合から再開までをVST3で再生し、取得回数を確認する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 開き直したホストから条件付きで曲名を保存

developの5ac571d5から、保存済みのベロシティ編集を開き直した別プロセスが、曲名の改訂2を元のSQLite保存改訂に対する条件付き書き込みで保存する試験を追加した。元のホストはローカルのUndoを改訂24として保持し、古い保存改訂での上書きは拒否された。独立した読み取りプロセスで、保存先の新しい曲名、ベロシティ90、WAVの識別情報を確認した。JavaScriptとPythonを併用した音声付きOSTFP試験が通過した。第三者DAWは未検証。正式リリースは保留。次は元のホストが保存競合後に作業内容を明示的に破棄し、新しい保存版で編集・保存を再開する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 開き直したホストの最初の編集をWindows VST3で取得

developの23eac50cから、別プロセスで開き直したJavaScript・Pythonホストが曲名をローカルで編集し、各ホストの改訂2を通知する参照試験を追加した。VST3の曲名・選択ノートの各Toolは同じ新しい接続から改訂2を1回取得し、改訂21の旧通知を拒否した。新しい曲名を取得しつつノートのベロシティ90とWAVを保持し、SQLiteの保存済みOSTFPはバイト単位で変化しなかった。プローブ再ビルド、Core単体、音声付きOSTFPのPython併用試験が通過した。第三者DAWは未検証。正式リリースは保留。次は開き直したホストから条件付きで保存し、最初のホストとの保存競合を確認する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 独立ホストへの再接続をWindows VST3で照合

developの61c8e320から、JavaScriptとPythonの独立ホストが開き直したOSTFPの曲名・ノートのビューをWindows VST3で個別に再生した。旧接続の改訂21の通知を新しい接続での取得前後に渡しても拒否され、各Toolは改訂1を1回取得した。新しい接続のノートは保存時のベロシティ90を返し、旧接続の取得回数は増えなかった。プローブ再ビルドと音声付きOSTFPのPython併用試験が通過した。第三者DAWは未検証。正式リリースは保留。次は開き直したホストで行った最初の編集もVST3で取得する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 保存済みのベロシティ編集を別のSDKで開き直す

developの80e8425fから、JavaScriptで保存したOSTFPを独立したPythonプロセスで開き、Pythonで保存したOSTFPを独立したJavaScriptプロセスで開く検証を追加した。双方向で曲名、選択ノートのベロシティ90、ZIPとWAVの識別情報、SQLiteの保存改訂が一致した。開き直した各ホストはプロジェクト改訂1の購読を発行し、保存元の読み取り要求と改訂21の通知を拒否した。保存先への書き込みは発生しなかった。Windows VST3のCore単体と音声付きOSTFPのPython併用試験が通過した。第三者DAWは未検証。正式リリースは保留。次は独立ホストのビューをWindows VST3に渡し、新しい接続で旧通知による取得が発生しないことを確かめる。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## ベロシティ編集済みのOSTFPを独立ホストで開き直す

developの49b116c2から、新しいNode.jsホストが同じSQLiteの保存先を別プロセスで開く参照試験を追加した。元のホストが作業セッションを開いている間も、新しいホストは改訂1から曲名と選択ノートを購読し、改訂21の旧ホストの通知と読み取り要求を拒否した。ベロシティ90、OSTFPとWAVの識別情報、保存先の改訂が一致した。新しいホストにUndo・Redo履歴は引き継がれず、読み込みは保存先を更新しなかった。Windows VST3の音声付きOSTFP試験が通過した。第三者DAWは未検証。正式リリースは保留。次は保存と再読込を別々のSDKで行う。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 履歴の切り替えを選択ノートのVST3ビューで照合

developのd1c5387eから、曲名・選択ノートのビューを9段階記録し、JavaScriptとPythonの結果をWindows VST3で個別に再生した。失敗した編集、確定後に拒否された旧Redo、保存では追加取得がなかった。確定した改訂ごとに各Toolは1回取得し、選択ノートは改訂21で100から90、Undoの改訂22で100に戻った。ホスト記録の全35段階、プローブ再ビルド、Windows VST3のCore単体と音声付きOSTFPのPython併用試験が通過した。第三者DAWは未検証。正式リリースは保留。次は別プロセスで保存済みのベロシティ編集を開き直し、音源のバイトと新しい購読を照合する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## Undo後の新しい編集でRedo履歴が切り替わる条件を検証

developの5f65c3dbから、Undoでスケールを外した改訂18で、新しいVST3のベロシティ編集を試行した。表示生成の失敗後も両SDKで元のスケールをRedoできた。同じOSTFPに再び戻し、新たに取り直したベロシティ提案を適用すると、ノートの強さが100から90に変わり、以前のスケールをRedoできなくなった。両SDKの保存済みOSTFPはWAVを含む全同梱ファイルが一致し、新しい編集のUndoで元のZIPを復元した。Windows VST3のPython併用試験が通過した。第三者DAWは未検証。正式リリースは保留。次は選択ノートと曲名のビューをWindows VST3で再生し、失敗や拒否で追加取得が起きないことを確認する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## Undo・Redoの失敗と再試行をWindows VST3で再生

developのa3fcdc70から、両SDKの通知とビューの記録を26段階に拡張した。Windows VST3の各ToolはUndo・Redoの失敗と保存で追加取得せず、再試行が確定した改訂16・17とその後のUndoの改訂18で、それぞれの購読範囲を1回ずつ取得した。両SDKで改訂、通知の有無、JSONの値が一致した。プローブ再ビルド、Core単体、音声付きOSTFPのPython併用試験が通過した。第三者DAWは未検証。正式リリースは保留。次はUndo後に新しい編集を試み、確定の成否に応じてRedo履歴が正しく維持・破棄されることを確認する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## UndoとRedoの表示生成が失敗しても再試行できることを確認

developの872b0912から、UndoとRedoでセクション表示を生成できない場合を音声付きOSTFPの参照試験に追加した。両SDKは確定を拒否し、曲名・和声・セクションのビュー、作業中のOSTFP、保存済みのZIPと保存先の改訂を維持した。失敗時は通知がなかった。表示生成を復旧させて再試行すると、Undoは改訂16、Redoは改訂17となり、それぞれの保存時点をバイト単位で復元した。Redo後のUndoも成功した。Windows VST3のPython併用試験が通過した。第三者DAWは未検証。正式リリースは保留。次は失敗と再試行をVST3の取得回数で照合する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 編集候補を確定するまで既存の表示と保存済みの状態を保つ

developの95ee7cbdから、VST3提案を再試行してOSTFPの編集候補を作成した直後に、同じホストへ別の処理を要求するケースを追加した。JavaScriptは非同期ハンドラー、Pythonは同期ハンドラー内の再入呼び出しを使用した。どちらも既存の購読には改訂14を返し、別の編集・保存・購読切り替え・Undoは拒否した。保存済みのZIPと通知を維持したまま、元の編集は改訂15として1回だけ確定し、保存された。Windows VST3のCore単体と音声付きOSTFPのPython併用試験が通過した。第三者DAWは未検証。正式リリースは保留。次はUndoとRedoの表示生成が失敗した場合に再試行できることを確認する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 表示生成失敗からの再試行をWindows VST3で再生

developの9fc36565から、表示生成の失敗、再試行と保存、Undoと保存を両SDKの記録に追加した。Windows VST3の2インスタンスは、失敗と保存では追加取得せず、再試行の改訂15とUndoの改訂16でそれぞれ1回取得した。曲名・和声・セクションの記録を両SDKで照合し、Windowsプローブ再ビルドと音声付きOSTFPのPython併用試験が通過した。第三者DAWは未検証。正式リリースは保留。次は編集候補を公開前で止め、ホストが公開済みの表示だけを返すことを確認する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 購読ビューの生成に失敗した編集を安全に再試行

developのbd105766から、改訂14の新しいVST3提案を初めて適用する際、ホストがセクション表示を生成できない場合を再現した。両SDKは編集の確定を拒否し、曲名・和声・セクションの既存の表示、作業中のOSTFP、保存済みのOSTFPを維持した。通知も発生しなかった。完全な表示を生成できる状態で同じ提案IDと改訂を使って再試行すると、改訂15が1回確定し、保存できた。以後の再送は拒否され、Undo保存で外部のZIPを完全に復元した。Windows VST3のCore単体と音声付きOSTFPのPython併用試験が通過した。第三者DAWは未検証。正式リリースは保留。次は失敗・再試行・Undoの通知をVST3側の取得回数で照合する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## Undoで同じファイルに戻っても旧提案は失効したまま

developのae7dd9d7から、音声付きOSTFPの改訂12で取得した未適用のVST3提案を、同じZIPを復元したUndo改訂14で承認するケースを追加した。購読は有効なままだが、両SDKは旧改訂の提案を編集処理の呼び出し前に拒否し、保存先と通知を変えなかった。同じ購読で改訂14から取り直すと同じ提案バイトが返り、改訂15に保存できた。両SDKでWAVを含む全同梱ファイルが一致し、保存したUndoで外部のOSTFPを完全に復元した。Windows VST3のPython併用試験が通過した。第三者DAWは未検証。正式リリースは保留。次は新しい提案のビュー生成に失敗した場合の再試行を検証する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 両SDKの同期クライアントでUndo後の応答を検証

developの8ac2c393から、JavaScript・PythonのProjectSyncClientで曲名、和声、セクションを別々に購読し、改訂13の取得待ちをUndoの改訂14で更新した。各クライアントは旧改訂のビュー、復元後と同じ内容を持つ旧改訂の応答、他の購読から返った改訂14の応答を拒否した。待機中は取得済みとして表示に使えるビューを返さず、正しい購読の改訂14を受け取った時点で取得待ちを終了した。Windows VST3のCore単体と音声付きOSTFPのPython併用試験が通過した。第三者DAWは未検証。正式リリースは保留。次はUndoで同じ内容に戻った後も旧改訂の未確定提案を適用できないことを、この復旧経路で確認する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## Undo後に届く旧改訂の読み取り応答を拒否

developの9da4bc18から、Undoの改訂14を待つWindows VST3 Toolへ、まず実際の改訂13のビューを返し、次に復元済みの内容を改訂13として返した。曲名・和声またはセクションの各Toolは両方の応答を拒否して改訂14を要求し続け、正しい応答を受け取った時点で更新した。Windowsプローブの再ビルドと、JavaScript・Python併用の音声付きOSTFP試験が通過した。第三者DAWは未検証。正式リリースは保留。次は同じケースを両SDKのProjectSyncClientでも直接検証する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## Undoの通知が編集より先に届いたときの取得を確認

developの6f0fb532から、編集の改訂13を保留し、Undoの改訂14を先にVST3へ通知した。復元した表示内容は改訂12と同じだったが、各Toolは改訂14を1回取得した。取得の前後に改訂13の通知を渡しても追加取得はなかった。両SDKの記録を使用し、曲名・和声の購読を継続する場合と、和声をセクション購読に切り替えた場合の両方を検証した。Windowsプローブの再ビルド、Core単体、音声付きOSTFPのPython併用試験が通過した。第三者DAWは未検証。正式リリースは保留。次は通知に加え、遅れて返る旧改訂のビュー自体を拒否することを確認する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 購読切り替え失敗後の編集とUndoをVST3で再生

developの083354d9から、JavaScriptとPythonの通知記録を15段階に拡張した。未定義の購読範囲への切り替え拒否と保存では、Windows VST3 Toolの追加取得はなかった。既存の購読を通じて改訂13の編集と改訂14のUndoを知らせると、各Toolが対応するビューを1回ずつ取得した。曲名・和声と、切り替え済みのセクションの経路を確認した。Windowsプローブの再ビルドと音声付きOSTFPのPython併用試験が通過した。第三者DAWは未検証。正式リリースは保留。次は編集とUndoの通知を逆順で届け、内容が元に戻っていても新しい改訂を1回取得することを確認する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 購読の切り替え失敗時に既存の編集権限を維持

developの89b78ebaから、外部のOSTFPをUndoで復元した改訂12で、未定義の表示範囲への切り替えを試験した。両SDKは切り替えを拒否し、既存の購読で読み取りを続けられた。切り替え前に受け取ったVST3提案は、元の編集処理を1回だけ呼び出して改訂13として保存できた。再送は拒否され、Undoを保存すると外部のZIPを完全に復元した。保存したOSTFPは両SDKで全同梱ファイルが一致した。Windows VST3のCore単体・音声付きOSTFPのPython併用試験が通過した。第三者DAWは未検証。正式リリースは保留。次は切り替え失敗後の編集とUndoの通知をWindows VST3の取得回数で照合する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 旧購読のVST3編集提案を適用前に拒否する

developのb245fd6bから、音声付きOSTFPの復旧直後に、編集権限付きの和声購読でスケール提案を受け取り、その購読を同じ改訂10の読み取り専用セクション購読に切り替えた。両SDKは旧購読と切り替え先の両方からの適用を拒否し、編集処理の呼び出し、保存、通知はいずれも発生しなかった。編集権限のある別の購読で取り直した同じ内容の提案は保存できた。Windows VST3のJavaScript・Python併用試験が通過した。第三者DAWは未検証。正式リリースは保留。次は切り替え自体が拒否された場合に既存の編集権限と提案が有効であることを検証する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## SDKが発行したセクション購読をVST3で再生

developのf54b89b6から、JavaScriptとPythonのホストが改訂11で和声購読をセクション購読に切り替える経路を追加した。両ホストは旧購読の読み取りと通知の照会を拒否し、クライアントは待機中だった和声の応答と通知を受け付けなかった。両SDKが発行したセクションビューをWindows VST3で個別に再生し、改訂11で1回、Undoの改訂12で1回取得することを確認した。曲名側は既存の購読を継続した。Windows VST3のCore単体と、音声付きOSTFPのPython併用試験が通過した。第三者DAWは未検証。正式リリースは保留。次は旧購読にひも付いた未確定の編集提案も拒否されるかを同じ復旧経路で検証する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 和声の取得待ちで購読を解除する

developの33a4606bから、和声側が改訂11を待つ間に接続を解除するWindows VST3参照試験を追加した。解除された読み取り元は改訂11に追いついた後も取得を拒否した。旧通知は解除中と同じ改訂11の曲名への再接続後の両方で拒否され、元から曲名を購読していたToolの取得回数に影響しなかった。Undoでは両方の有効な曲名購読が新改訂を受け取った。Windowsプローブの再ビルドとJavaScript・Python併用の音声付きOSTFP試験が通過した。第三者DAWは未検証。正式リリースは保留。次はSDKホストが実際に発行したセクション購読のビューで同じ再接続を検証する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)
