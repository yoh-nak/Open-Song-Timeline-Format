<a id="開発引き継ぎ記録"></a>
# 開発・検証の引き継ぎ記録

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-019.md) [![日本語](../../../images/nav/lang-ja.svg)](PROGRESS-019.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-019.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-019.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../PROGRESS.md)


[五線・小節位置検出 0.1.0-rc.1 プレビュー](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[記録一覧](PROGRESS.md) · 1801–1900

## 24ビットWAVのDCオフセットを除去する

developの275e9e49から、独立WAVツールがPCM24のチャンネルごとの平均を分数として保持して差し引く。Windows CLIで正負の中間値、両端点のクリップ、奇数バイトのモノラル、複数ブロックのステレオ、空入力、既存出力の保護を確認。MCPで補正後の平均が0になる入力を実行し、出力と実測値がCLIと一致した。次はWAVE_FORMAT_EXTENSIBLEのPCM入力を調べ、コンテナ幅と有効ビット数を区別できる読み取り条件を定める。正式リリースは保留。 [DCオフセット補正](../sdk/portable-dsp/README.md#center-a-wav-around-zero)

## 24ビットWAVの極性を反転して飽和数を報告する

developの3ccae5b1から、独立WAVツールがPCM24の全チャンネルまたは指定した片側の極性を反転する。Windows CLIで負側端点の飽和と件数、未選択チャンネルの保持、複数ブロック、飽和しない2回反転、空入力を照合した。MCPで右だけ反転し、モノラル変換後に飽和由来の1刻みの残差と通常サンプルの相殺を確認した。次はPCM24のDCオフセット除去で有理数の平均、丸め、飽和を検証する。正式リリースは保留。 [極性反転の手順](../sdk/portable-dsp/README.md#invert-the-polarity-of-a-wav)

## 24ビットの左右を平均してモノラルにする

developの4ddbb716から、独立WAVツールのモノラル変換がPCM24のビット深度を維持する。Windows CLIで左右の相殺、正負の中間値、フルスケール、空入力、処理ブロック境界とモノラル入力の拒否を確認した。MCPで3フレームの出力と実測ピークを照合し、既存試験も通過。次はPCM24の極性反転を実装し、片側だけの反転と負側端点の飽和を検証する。正式リリースは保留。 [モノラル変換の手順](../sdk/portable-dsp/README.md#convert-a-stereo-wav-to-mono)

## 24ビットWAVの前後をトリムして元の位置を記録する

developのc161949aから、独立WAVツールでPCM24の前後をトリムし、元ファイルでの開始位置と総フレーム数を返せる。Windows CLIでしきい値と同じ±1のフレームの除外、モノラルの奇数長、ステレオのブロック境界、区間内の無音、無音・空入力を照合。MCPで切り出し前の開始フレーム1を記録し、ビット深度を保ったまま後続フェードに渡せることを確認した。次は左右を平均するモノラル変換をPCM24に対応させ、半端値の丸めと左右相殺を照合する。正式リリースは保留。 [トリムの手順](../sdk/portable-dsp/README.md#trim-quiet-audio-from-the-ends-of-a-wav)

## 24ビットWAVにフェードをかける

developの8e012b8cから、独立WAVツールの線形フェードがPCM24のビット深度を保つ。Windows CLIで奇数長のモノラル、空入力、フェードなしのバイト一致、8,194フレームのステレオを検証した。ステレオは入出の両方が処理ブロックをまたぎ、全サンプルを別の計算結果と照合した。MCPで実測ピーク、スキーマとCLI出力の全バイト一致を確認。次はPCM24の先頭・末尾トリムを追加し、元ファイル上の位置が後続フェードに引き継げることを確認する。正式リリースは保留。 [フェードの手順](../sdk/portable-dsp/README.md#fade-the-beginning-and-end-of-a-wav)

## 24ビットWAVのピークを指定値にそろえる

developのde68e80fから、独立WAVツールでPCM24のビット深度を保ったまま指定ピークへ正規化できる。Windows CLIで正側の上限と負側のフルスケール、無音・空入力、ピークが処理ブロックをまたぐステレオを検証した。MCPで実測ピークとクリップ数を確認し、CLI出力のWAVと全バイト一致した。次は同じPCM24書き出し経路をフェードに接続し、区間の開始・終了とブロック境界を確認する。正式リリースは保留。 [正規化の手順](../sdk/portable-dsp/README.md#normalize-a-wav-to-a-target-peak)

## 24ビットWAVのゲインを調整する

developのc207b509から、独立WAVツールがPCM24のビット深度を保って固定ゲインを適用する。Windows CLIで等倍のバイト一致、半分にしたときの正負の丸め、2倍時の3サンプルのクリップ、ミュート、最大float32ゲイン、複数ブロックのステレオを検証した。MCPではCLIと結果・WAVの全バイトが一致し、PCM16を含む既存試験も通過。次はPCM24の目標ピークを指定する正規化を同じゲイン処理に接続する。正式リリースは保留。 [ゲイン処理の手順](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)

## 24ビットステレオWAVを左右に分けて再結合する

developの0eb0bac0から、独立WAVツールのチャンネル選択とステレオ結合が3バイトPCM24に対応。Windows CLIでは4,103フレームと空入力、MCPでは奇数長の3フレームで、左右を分離して再結合すると元WAVと全バイト一致した。CLIで出力バイトレート上限とビット深度の混在を検査し、既存のPCM16解析・加工もCLIとMCPで回帰確認した。次はゲイン処理でPCM24幅を維持するため、丸めと飽和および処理結果の報告範囲を確認する。正式リリースは保留。 [左右の分離と結合](../sdk/portable-dsp/README.md#split-and-rejoin-a-stereo-wav-with-mcp)

## 24ビットWAVをサンプル値を保って連結する

developのb8c58313から、独立WAVツールが同じ形式のPCM24同士を再生順に連結する。Windows CLIでモノラルの奇数・偶数バイト、複数ブロックのステレオ、空入力を確認し、連結後の2区間を切り出して両入力と全バイト一致した。ビット深度が異なる入力はどちらの順でも出力前に拒否した。MCPで出力スキーマとバイト列を照合。次は左右チャンネルの分離と結合をPCM24で検証する。正式リリースは保留。 [WAV連結の手順](../sdk/portable-dsp/README.md#append-one-wav-after-another)

## 24ビットWAVの前後に無音を追加する

developのea1a79e0から、独立WAVツールでPCM24の前後に任意の長さの無音を追加できる。Windows CLIで奇数長のモノラル、複数ブロックの無音を含むステレオ、空入力、追加0フレームを照合し、再抽出で元のWAVを復元した。データだけが上限内でRIFFのパディングを含めると超える要求も拒否した。MCPで無音付き出力と再抽出のバイト列を確認し、CLI・MCPの回帰試験も通過。次は同じサンプル幅のPCM24を連結し、両入力の各区間が元ファイルと一致することを検証する。正式リリースは保留。 [無音追加の手順](../sdk/portable-dsp/README.md#add-silence-to-the-ends-of-a-wav)

## 24ビットWAVを逆再生用に書き出す

developのe866b1d8から、独立WAVツールでPCM24の再生フレームを逆順にできる。Windows CLIでモノラル3フレーム、ステレオ8,201フレーム、空入力の書き出しを独立したWAVと照合し、2回の反転で元のバイト列に戻ることを確認した。MCPでは3フレームの往復と出力スキーマを検証。CLIとMCPの既存試験も通過。次はPCM24の前後に無音を挿入できるよう、フレーム幅とRIFFサイズ上限にパディングを反映する。正式リリースは保留。 [逆再生用の書き出し手順](../sdk/portable-dsp/README.md#reverse-a-wav-in-time)

## 24ビットWAVの指定区間を切り出す

developの547da118から、独立WAVツールの区間抽出が1サンプル3バイトのPCM24に対応。CLI・ローカルJSON・MCPでサンプル値、ビット深度、サンプルレート、チャンネル順を保持する。WindowsのCLI試験でモノラルの奇数バイト、空区間、複数ブロックにまたがるステレオ、範囲外、既存ファイルの保護を検証。MCPでは出力スキーマとCLIとのWAV全バイト一致を確認。既存のPCM16試験も通過。次は同じ出力ヘッダーを使い、フレーム順の反転でPCM24の境界とパディングを検証する。正式リリースは保留。 [区間抽出の手順](../sdk/portable-dsp/README.md#extract-a-pcm-frame-range-to-a-new-wav)

## 独立WAVツールで24ビットPCMを解析する

developの914d31dbから、モノラル・ステレオの3バイト整数PCMをCLI、ローカルJSON、MCPで解析できる。ピーク、RMS、DCオフセット、クレストファクター、ステレオとMid/Sideの各測定はフルスケールを8,388,608として報告する。Windowsで奇数バイトのモノラルデータ、4,096フレームをまたぐ読み取り、左右1刻みの差、PCM16とのDCオフセット比較、PCM24への出力操作の拒否を検証した。PCM16の既存試験も通過。次はWAV区間の抜き出しでPCM24のバイト列を保持するため、出力ヘッダーと奇数バイトのパディングをレビューする。正式リリースは保留。 [解析の手順](../sdk/portable-dsp/README.md#measure-peak-and-rms-in-a-wav-file)

## 通知待ちでも適用済みの結果を再取得する

developの9fc65854から、Project Syncの更新通知が保留中でも、認可済みクライアントは同一要求の確定結果を `sync: pending` 付きで再取得できる。WindowsのVST3・CLAP参照試験で、二重書き込みなし、同じIDで内容が異なる再送の拒否、旧接続からの再取得拒否、新規編集・Undoの保留、通知回復後の結果を照合した。OSTFP、SQLite、Project Syncの回帰も通過。次は独立Portable DSPのWAV解析でPCM24の読み取りと正規化を確認する。外部トランスポートは未検証。正式リリースは保留。 [再現手順](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

## プラグインの読み取り中に切断された操作を止める

developの668784a3から、共通の参照ホストがプラグイン状態の取得後に接続と権限を再確認する。WindowsのVST3とCLAPで読み取り直後の切断を再現し、カタログ、変更の確認・確定、結果の再取得、Undoを拒否した。拒否時のネイティブ状態とプロジェクト改訂、ホストのUndoを照合した。既存のOSTFP、SQLite、Project Sync試験も通過。次は共通操作入口から確定結果を取得するときに同期通知の保留と適用結果を区別する経路を確認する。独立DAWとリモート接続は未検証。正式リリースは保留。 [再現手順](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

## 処理前後のクレストファクターを比較する

developのdf4faf1aから、同じ範囲・ウィンドウのクレストファクターを比較できる。実ファイルで半分のゲインは比を維持し、2倍のゲインで1サンプルがクリップすると約1.8974から1.7888へ下がった。片方が無音の差分はnull。CLIとローカルJSONの結果は一致し、MCPのスキーマ検証を含む既存試験も通過。次は独立WAV読込のPCM24対応範囲を調べる。正式リリースは保留。 [比較手順](../sdk/portable-dsp/README.md#compare-crest-factor-before-and-after-processing)

## 独立Portable DSPでWAVのクレストファクターを測る

developのd921f7f7から、PCM16 WAVのチャンネルごとのピークとRMSの比を、選択範囲と区間ごとに取得できる。5フレームのステレオで左√5、右√(5/2)を確認。無音、空範囲、短い最終区間を照合し、CLIとMCPのJSONが一致した。既存のCLI・ローカルJSON・MCP試験も通過。次は処理前後の同じ区間で比の変化を取得する。正式リリースは保留。 [Portable DSPの解析ガイド](../sdk/portable-dsp/README.md#measure-per-channel-crest-factor)

## カタログ差分の読込失敗から再取得する

developの5088a122から、実VST3・CLAPのうち先に変更を読めた側と、後から読込に失敗した側を組み合わせた。unavailableは途中の結果を返さず、再取得で未取得の更新を1回だけ返した。2つ目の読込中に購読を切り替えると、読込の成否にかかわらずclosedを返した。両形式のOSTFP・SQLite・Undo・Project Syncの回帰試験が通過。次は独立Portable DSPのWAV解析でピークとRMSからクレストファクターを計測する。正式リリースは保留。 [再現手順](../examples/sdk/tools-editing/README.md#multi-metadata-rescan)

## 閲覧権限のあるカタログだけ差分を取得する

developの918873a2から、参照ホストの購読クライアントがカタログ差分を照会できる。VST3とCLAPの名称変更を、Project Syncの改訂を進めず検知した。権限外の項目は返さず、同じ更新の再取得、購読の置き換え、再接続、閲覧対象の削除、切断を両方向で検証した。両形式のOSTFP・SQLite・Project Syncの回帰試験も通過。次は差分取得中の読込失敗や購読失効と、その後の再取得を検証する。正式リリースは保留。 [差分照会の再現手順](../examples/sdk/tools-editing/README.md#multi-metadata-rescan)

## 1つのプロジェクトで各デバイスのカタログ改訂を独立に扱う

developのce5457caから、専用のVST3とCLAPを同時に開き、どちらから通知した場合も発行元だけカタログが更新されることを確認した。発行元の旧案は拒否され、もう片方のプレビュー済みの案は適用できた。編集確定後は共通のプロジェクト改訂が進み、古い案を拒否した。Undoで両デバイスの状態バイト列を復元し、別々のカタログ改訂を維持した。OSTFP・SQLite・Project Syncの既存試験も通過。次はプロジェクト改訂と独立に、権限内のカタログ更新をクライアントから検知できるようにする。正式リリースは保留。 [実機の再現手順](../examples/sdk/tools-editing/README.md#multi-metadata-rescan)

## VST3のパラメーター名変更を共通カタログへ反映する

developの2cf5de8eから、専用のVST3試験モジュールが状態復元時にkParamTitlesChangedを通知する。ホストはRecalled gainを読み直し、値とプロジェクト改訂を維持したままカタログ改訂を1つ進めた。古い案を拒否し、新しい編集のUndoで状態バイト列を復元した。CLAPの同じ再現試験、通常VST3の音声、両形式のOSTFP・SQLite・Project Syncが通過。次は同じプロジェクトの2デバイスで、片方の通知がもう片方のカタログ改訂に波及しないことを確認する。正式リリースは保留。 [VST3の再現手順](../examples/sdk/tools-editing/README.md#vst3-metadata-rescan)

## CLAPのメタデータ通知でカタログ改訂を進める

developのe37949f5から、専用のCLAP試験プラグインが状態復元で表示名をGainからRecalled gainへ変更し、メタデータと値の通知を同時に返す。参照ホストは改訂を1つ進め、変わった名前を両SDKで照合した。ゲインとプロジェクト改訂は維持し、旧案を拒否した。再度の値通知ではカタログ改訂を維持し、新しい編集とUndoで元の状態バイト列を確認した。CLAPの試験11件とVST3・CLAPの保存・同期の回帰試験が通過。次はVST3のタイトル変更通知も同じカタログ経路に接続する。正式リリースは保留。 [実機の再現手順](../examples/sdk/tools-editing/README.md#clap-metadata-rescan)

## CLAPの状態復元で実機の値更新通知を受け取る

developの560c7e79から、CLAPの試験ホストが実機の値更新通知回数を参照クライアントに返す。有効な復元でCLAP_PARAM_RESCAN_VALUESを1回ずつ受け、壊れた状態では通知も書き込みもなかった。25%への復元後、カタログとプロジェクトの改訂を維持し、古い提案を拒否して新しい50%の編集を適用した。Undoは25%の状態バイト列を復元した。CLAP 10件とVST3・CLAPの保存、SQLite、Project Syncが通過。次はメタデータ変更の通知とカタログ改訂を同じ経路で検証する。正式リリースは保留。 [実機の再現手順](../examples/sdk/tools-editing/README.md#clap-value-rescan)

## ローカルHarmonyワーカーへ固定拍子を渡す

developのf933dbf3から、両SDKのローカルワーカー例で明示的に通信形式2を選べるようにした。同じ2880 tickの3/4と6/8を別ワーカーが区別して進行を選ぶことを確認。旧応答の版、拍子と小節長の不一致を拒否した。同梱ワーカーでは新旧の通信形式で6/8のCoreのハッシュが一致し、既存の通信形式1を含む7件の試験が通過した。次はCLAP実機からのカタログ更新通知を参照ホストで確認する。正式リリースは保留。 [ローカルワーカー例](../../../MUSIC_GENERATION_ENGINE.ja.md#local-harmony-provider)

## Harmony Providerへ固定拍子を渡す

developのaec96133から、両SDKがHarmonyGenerationContextのmeterに固定拍子を渡すようにした。小節長が同じ3/4と6/8を区別できる。拍子を省略した旧候補は元スコアと再照合して適用でき、異なる拍子を指定した候補は拒否した。JavaScript 145件、Python 116件、既存のローカルワーカー例5件が通過した。固定6/8の4小節を再生成すると、両SDKのCoreは従来の5622バイトと完全一致した。次はローカルワーカーにも明示的に拍子を渡せる経路を追加する。正式リリースは保留。 [APIリファレンス](../sdk/API_REFERENCE.md)

## 固定6/8の4小節をコード生成から試聴までつなぐ

developの4a5ecddcから、既存の両SDKの作曲例に固定6/8のテンプレートを接続した。シード4のC・Dm・F・Cは各1440 Source Tick。リード8音・ベース8音・ドラム32打を含む5622バイトのCoreが両SDKで一致し、Validatorの診断は0件。独立Portable DSPで96イベントを48 kHzのステレオ288000フレームに変換し、257・4096フレームのWAVが全バイト一致した。生成・作曲7件、試聴6件の試験が通過。次は同じ長さの3/4と6/8をHarmony Providerが区別できるように拍子を受け渡す。正式リリースは保留。 [図と試聴手順](../../../MUSIC_GENERATION_ENGINE.ja.md)

## 固定6/8の2小節を独立Portable DSPで試聴する

developのe6b1798fから、両SDKの2小節生成例と試聴例が固定6/8に対応した。リード4音・ベース4音・ドラム16打を持つ3397バイトのCoreが一致し、両Validatorの診断は0件。48 kHzで144000フレームのステレオWAVを独立C ABIで生成し、257・4096フレームの処理単位で全バイト一致した。生成例6件、試聴例5件の試験が通過。次は4小節のcompose-offlineでコード生成から固定6/8の試聴まで接続する。正式リリースは保留。 [生成と試聴のガイド](../../../MUSIC_GENERATION_ENGINE.ja.md)

## カタログ更新後に旧Undoの実機書き込みを止める

developの9884d42eから、WindowsのVST3・CLAPが62.5%のゲインを確定したあとで、試験用の割り当てを変更した。旧Undoはcatalog-changedを返し、実機の状態とプロジェクトの改訂を維持した。最新カタログによる12.5%の編集は実行でき、そのUndoで62.5%時点の状態バイト列を完全に復元した。OSTFP・SQLite・Project Syncの既存試験も通過。次は固定6/8の2小節Phraseを両SDKで作り、独立Portable DSPで試聴する。正式リリースは保留。 [参照試験](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

## カタログ更新後の古いゲイン編集案を止める

developのec01949eから、VST3・CLAPの試験用アダプターで、プレビュー後とホスト検証後のカタログ更新を再現した。古い改訂はcatalog-changed、許可済みカタログから消えたIDはdeniedを返した。どちらも実機の状態・プロジェクトの改訂・Undoを維持し、同じ要求IDで新しい案を適用してUndoできた。実機音声、OSTFP、SQLiteとProject Syncの8工程が通過。次は適用後にカタログが変わった場合、古いUndoと新しい編集を照合する。正式リリースは保留。 [参照試験](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

## 意味IDが同じ複数デバイスから操作先を選ぶ

developの670dafc6から、VST3とCLAPの両方で同じ意味IDのゲインが見つかると、対象を指定するまで参照クライアントが編集案を作らないことを確認した。両デバイスの状態バイト列とプロジェクト改訂1を保持。読取専用と、対象デバイスへの権限がない接続からも提案は作らなかった。対象指定後の実機編集、Undo、OSTFP、SQLite、Project Syncの既存試験が通過した。次は対象選択後にカタログ改訂が変わった場合の再照会と拒否を検証する。正式リリースは保留。 [参照試験](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

## VST3とCLAPのゲインを意味IDで見つける

developの9eb0cbe8から、両形式の参照ホストが試験用の線形ゲインを説明・意味ID・来歴付きで公開する。クライアントは許可済みカタログで意味と単位を照合し、その項目IDで提案する。WindowsのVST3 ID 17、CLAP ID 0で同じ要求、25%の音声、読み戻しとUndoを確認した。JavaScript・Pythonのカタログ判定、OSTFP保存・復元、SQLiteとProject Syncの既存試験も通過。共通語彙、外部接続、独立DAW、AUとAAXは未検証。次は同じ意味IDの候補が複数あるときに、対象を選ぶまで書き込まないことを検証する。正式リリースは保留。 [参照試験](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

## 固定6/8のBassとPhraseを生成する

developの733912f9から、Bassがルート音と第5音を付点四分音符で1音ずつ生成するようにした。480 PPQの例で開始はSource Tick 1440・2160、長さは各720 tick。独自Providerへの6/8の拍情報、他トラックの保持、メロディー2音・ベース2音・ドラム8打を組み合わせたPhraseの再読込を確認した。両SDKのCoreはバイト単位で一致し、Validatorの診断は各0件。JavaScript 145件とPython 116件が通過。正式リリースは保留。次はマルチプラグイン設計に沿って、参照ホストの形式共通の操作境界を検証する。 [生成ガイド](../../../MUSIC_GENERATION_ENGINE.ja.md) · [OSTF Toolsの設計](OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md)

## 固定6/8のメロディーを付点四分音符2つで生成する

developの6cb56992から、固定6/8の空クリップにルート音と第5音を1拍ずつ置けるようにした。960 PPQの例はSource Tick 2880・4320に始まり、各1440 tick続く。両SDKが独自Providerに6/8と2拍分の間隔を渡し、980バイトのCoreが一致した。スコアのみのOSTFPを開き直しても同じCoreが得られ、両Validatorの診断は0件。奇数PPQ、保護範囲、不正な音数や拍間隔を拒否した。次は固定6/8のBassを同じクロックで検証する。正式リリースは保留。 [Melody API](../sdk/API_REFERENCE.md#generate-a-melody-in-an-existing-clip)

## CLAP音源で1ブロックに128件の音量変更を処理する

developの45804d58から、独立DSPと8音のCLAP音源に同じ音量イベントを渡し、48 kHz・256フレームの連続128ブロックで出力が一致することを確認した。Windowsの参照ホストで3回測り、各経路1回あたり2万コールバックを記録した。CLAPの中央値は30.4〜31.8 µs、P99は108.7〜157.2 µs。5.33 msを超えた回数は4・4・1回だった。既存のピッチベンド測定とCLAP全10試験も通過。次はオフラインMelody Generatorで固定6/8を扱う。正式リリースは保留。 [測定条件と再現方法](../sdk/portable-dsp/README.md#measure-polyphonic-clap-note-volume)

## 独立CLAP音源で発音中のノートの音量を変える

developのea4a1c59から、単音・8音のCLAP参照音源で、MIDIのチャンネルとキーを明示したノート音量イベントを既存の `note_gain` に接続した。ベロシティーから求めたゲインに0.5倍・2倍・0.5倍を順に適用し、別チャンネルの同じキーは音量を維持した。128フレーム一括と64フレームずつの出力が、独立DSPとサンプル単位で一致した。不正値を含むブロックでは出力と発音状態を保持した。Windowsの10件のCLAP試験が通過。次は多数のノート音量イベントを渡す場合の処理時間と出力を測る。正式リリースは保留。 [実機試験](../sdk/portable-dsp/README.md#clap-sine-note-volume)

## 実機を元に戻せないときは旧セッションを終了する

developのe2985587から、2つ目の復元に失敗し、1つ目も元に戻せない状況をVST3・CLAPと同一VST3 2個で再現した。同期通知を発行せず、旧購読だけでなくローカルの参照・編集・確定結果の取得を失効させた。保存改訂14のZIPはそのまま保持し、開き直して両方の状態を復元した。新規セッションで改訂15に編集を保存し、16のUndoで元のZIPを復元した。次は独立Portable DSPのCLAP音源でノート単位の音量表現を検証する。正式リリースは保留。 [実機の再現手順](../examples/sdk/tools-editing/README.md#reload-an-external-multi-device-save)

## 再読込中に確定した新しい保存を保持する

developのa32da9d8から、保存改訂10を復元中に別のNodeプロセスが改訂11を確定する競合を実機で再現した。VST3・CLAP構成とVST3 2個の両方で、ライブ状態を復元前に戻し、改訂11のZIPと以前の同期ビューを保持した。開き直したセッションは改訂11から始め、改訂12の編集と13のUndoで競合に勝ったZIPを完全に復元した。次は、実機のロールバック自体が失敗したときに購読と権限が失効することを検証する。正式リリースは保留。 [再現手順](../examples/sdk/tools-editing/README.md#reload-an-external-multi-device-save)

## 別プロセスが保存したOSTFPを複数デバイスに反映する

developの2433eb44から、別のNodeプロセスが保存した次のOSTFPを複数デバイスで再読込できるようにした。実VST3・CLAPと、同じ製品のVST3 2個の両構成で、2つ目の復元を失敗させると1つ目も元に戻り、保存済みZIPと同期改訂が保たれた。再試行で両方の復元に成功したあと、改訂を一度だけ発行した。新しい編集のUndoで別プロセスのZIPを復元した。次は復元中にさらに新しい保存が確定する競合を検証する。正式リリースは保留。 [実機の再現手順](../examples/sdk/tools-editing/README.md#reload-an-external-multi-device-save)

## 同じVST3製品を2つ挿したときの状態を区別する

developのd01ba45dから、保存先をチャンネルIDとデバイスIDで指定できるようにした。同じ製品を同じProductionチャンネルに2つ開き、片方ずつの保存、2つ目のUndo、再オープンを実機で照合した。両SDKが同じ個別参照を解決し、Undoでは1つ目の保存値と元のZIPを保持した。同じ保存先を2つのインスタンスに割り当てる構成は、状態を復元する前に拒否した。既存のVST3・CLAPの保存とオートメーション試験も通過。次は別プロセスが保存した共通チェックポイントを開いている実機すべてに反映する。正式リリースは保留。 [再現手順](../examples/sdk/tools-editing/README.md#save-both-devices-in-one-ostfp)

## VST3とCLAPを同じOSTFPに保存する

developの203a1f10から、実VST3とCLAPを同じSQLiteのOSTFPチェックポイントに接続した。VST3を50%、CLAPを37.5%に順に保存し、CLAPのUndoでVST3が50%の直前のZIPを完全に復元した。スコア・WAV・別デバイスの状態を保持し、保存状態の参照先は両SDKで一致した。未保存の別デバイスの値がある場合は同期ビューの発行を止め、確定済みZIPと未保存の値を保持した。再オープン後にも編集とUndoを確認。次は同じ製品を複数挿した場合に、保存先のデバイスIDで状態を識別する。正式リリースは保留。 [2デバイスの実機手順](../examples/sdk/tools-editing/README.md#save-both-devices-in-one-ostfp)

## 複数デバイスの編集確定と同期ビュー発行をまとめる

developの7a329955から、実VST3・CLAPを扱う参照ホストで適用・Undoと同期ビューの発行を同じ処理経路にした。プレビュー、古い提案、切断後の操作、再送で新しい改訂が出ないことを照合した。ビュー取得を失敗させた試験では、実機の値と最終公開済みのビューを保持し、同期だけを再試行して新しい改訂を届けた。両形式の既存OSTFP試験も17段階ずつ通過。現在の共通経路はメモリ内の即時数値変更を扱う。次は両形式を1つのOSTFPチェックポイントに結び、別デバイスを保持したまま保存・Undoできることを検証する。正式リリースは保留。 [実機の再現手順](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

## 複数デバイスの操作権限をProject Sync購読に結ぶ

developの393da969から、VST3とCLAPの参照ホストでクライアントの操作権限を購読に結んだ。VST3を扱う購読を曲名だけに置き換えると、旧接続からの列挙・読み取り・編集・確定結果の再取得・Undoが失効した。再接続しても旧結果は取得できず、接続中のクライアントは確定結果を読み、CLAPを編集してUndoできた。従来のOSTFP保存・Undoも両形式で17段階ずつ照合した。今回の例では確定後にホストが明示的にビューを発行する。次は確定とビュー発行を同じ制御経路にまとめ、失敗や再送のときに余分な改訂が出ないことを検証する。正式リリースは保留。 [実機の再現手順](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

## 接続ごとにデバイスの表示と編集結果を制限する

developのb7e8ad77から、同じVST3・CLAPプロジェクトに編集者2人と読取専用クライアントを接続した。クライアントごとに表示対象を制限し、同じVST3に同じ要求IDで確定した2件の結果を別々に取得できた。他人のUndo、古い改訂、読取専用の編集を拒否し、切断した側からの列挙・読取・再送・Undoも拒否した。残ったクライアントはVST3の変更をUndoし、CLAPの編集と元の状態への復元を続けられた。従来の単体・OSTFP・SQLite・Project Syncの試験も通過。正式リリースは保留。次は複数デバイスのクライアントをProject Syncの購読に結び、購読範囲の変更と失効を照合する。 [実機の再現手順](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

## 1つのプロジェクトからVST3とCLAPのゲインを操作する

developの1974b343から、1つの参照ホストに実VST3とCLAPを同時に開き、JavaScriptクライアントが同じ手順で列挙・プレビュー・確定・読取・Undoを行った。両形式で25%の音声を確認し、Undoで元の状態バイト列に戻った。別デバイスの状態を保持し、非公開の対象、対象IDが異なる提案、古い改訂、書き込み権限の取消後のUndoを拒否した。既存のOSTFP・SQLite・Project Sync試験も通過。公開SDKのAPI・正式リリースの扱いは前工程と同じ。次は同一プロジェクトで利用者ごとの許可と編集結果を分ける。 [再現手順](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

## 保存済みの点の削除とUndoを別Toolに同期する

developの7ab2392aから、同じ点の削除、Undo、競合した値への更新、再確認した削除を含む12段階を、Python・JavaScriptと実VST3 Tool 2個で照合した。プレビュー、権限の取消、競合で負けた提案、古い値、最後の点を削除する提案では追加の読み取りが発生しなかった。CLAPの選択を維持し、VST3とCLAPの音声および既存の挿入・置換の同期も検証した。独立DAW・AU・AAXは未検証で、正式リリースは保留。次はVST3・CLAPの参照ホストを調べ、同じ入口から対象の列挙・照会・編集・Undoを実行する。 [同期の再現手順](../examples/sdk/tools-editing/README.md#sync-removal-of-a-saved-device-point)

## 実VST3 Toolから保存済みの点を削除する

developの71aead03から、確認した値を `before`、削除を `after: null` にした実VST3の提案を受け取り、両SDKと同じバイト列で保存できるようにした。別接続が同じ点を0.75に先に保存すると古い削除案は拒否され、最新値を確認した提案のUndoでは勝ったZIPを完全に復元した。権限解除、最後の1点の削除、音声と既存の挿入・置換同期の回帰も確認した。正式リリースは保留。次は削除・Undo・競合の確定結果を別Toolが受け取ることを検証する。 [実機の再現手順](../examples/sdk/tools-editing/README.md#request-removal-of-a-saved-device-point)

## 保存済みオートメーションの点を削除する

developの3ad7636bから、数値のデバイス・ステップレーンの既存点を1つ削除するAPIを両SDKに追加した。Source Tick 1の削除では同じZIPを生成し、実VST3・CLAPがフレーム1・2で直前の値を保持することを確認した。先頭点を削除したときは新しい先頭点まで基準値が未解決で、最後に残った1点の削除は拒否した。別プロセスのUndoで元のZIPとVST3の音声を復元し、既存の挿入・置換・同期も通過。次は削除をToolから提案し、確認した値と元のZIPを照合する。正式リリースは保留。 [APIの契約](../sdk/API_REFERENCE.md#remove-a-saved-device-automation-point)

## 挿入・Undo・競合で確定した点を別Toolに同期する

developのf42987acから、挿入前の空き位置、挿入、Undo、他レーンの保存、同じ位置への競合を含む13段階を、Python・JavaScriptと実VST3 Tool 2個で照合した。VST3を監視するToolは `null → 0.125 → null` を読み、同じ位置に先に保存された値 `0.375` も取得した。プレビュー・拒否・古い提案の再送では読み込みは増えなかった。既存の置換・再提案の同期試験も通過。正式リリースは保留。次は既存点の削除と、削除後に保持される値・Undoを両SDKで確かめる。 [同期の実機例](../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)

## 実VST3 Toolの挿入案で保存とUndoを検証する

developの02d50f5bから、Windowsの実VST3 Toolが空きSource Tickへの挿入を宣言し、共有提案インターフェースで案を返すようにした。戻り値は両SDKとバイト単位で一致し、別レーンと数値の `before` を持つ要求はToolが拒否した。返された案をホストが照合し、SQLiteへの保存、同じTickの競合拒否、ZIPを完全に復元するUndoまで確認した。正式リリースは保留。次は挿入、先に保存された競合、Undoの確定結果を別ToolのProject Syncビューで確かめる。 [実機の再現手順](../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)

## 空き位置への挿入をToolから提案する

developの423a5845から、`insert-saved-device-automation-point` と `before: null` で空いている位置への追加を提案できるようにした。両SDKの提案バイト列は一致し、置換専用の権限だけでは挿入をネゴシエートできなかった。既存のSQLite参照ホストでプレビュー・権限解除・確定・Undoを検証し、同じTickを別接続が先に保存した場合は古い提案を拒否した。最新のZIPを指定し直してもその位置は `occupied-point` を返す。実VST3・CLAPの音声と既存の置換・同期試験も通過。次は実VST3 Toolが挿入提案を返す経路に接続する。正式リリースは保留。 [提案の再現手順](../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)

## 保存済みの空いているSource Tickに点を挿入する

developのdd8bd82dから、両SDKで数値のデバイス・ステップレーンを指定し、空いている位置へ1点を挿入できるようにした。Source Tick 2の挿入では同じZIPが生成され、Windows実VST3のサンプルフレーム2だけが0.5から0.125に変化した。CLAPの音声、既存点、他のメンバーを保持し、Undoで元のZIPと音声を復元した。競合保存のあとに挿入し直した場合のUndoも、先に保存されたCLAP編集を保持した。従来の置換と同期、音楽生成の配列追加の回帰も通過。次は空き位置と元のZIPを照合するTool提案へ接続する。正式リリースは保留。 [API](../sdk/API_REFERENCE.md#insert-a-saved-device-automation-point)

## 型付きパラメーター提案の検証を両SDKで公開する

developのa9f9e054から、参照サンプルにあった型付き提案の検査をTypeScript・JavaScriptとPythonの開発SDKで直接使えるようにした。即時変更23件、オートメーション26件について、拒否理由の順序、値・単位、ブロックとフレーム上限の判定が一致した。実VST3の真偽値・オートメーション、実CLAPの選択肢、両形式の保存・Undo・再オープン17段階も通過。API一覧と4言語の資料を更新した。正式リリースは保留。次は保存済みオートメーションの空いているSource Tickへ点を挿入し、タイミングとUndoを検証する。 [APIの契約](../sdk/API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal)

## 保存履歴17段階を実VST3 Toolで読み直す

developの070ab42cから、実VST3・CLAPの保存履歴それぞれについて、PythonとJavaScriptが出力した表示データを実VST3 Tool 2個に渡し、17段階をバイト単位で照合した。再オープンで両方の購読を差し替え、古い接続の通知と要求改訂を下回る応答を拒否した。重複通知と拒否済みの編集による追加読込もなかった。再ビルドしたプローブで従来のパラメーター同期と保存済みオートメーションの回帰も通過。次は型付き提案の検証を両SDKの公開APIとしてまとめる。正式リリースは保留。 [実機の再現手順](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

## 型付き編集の保存と再オープンをJavaScriptでも照合する

developのfb73cc7cから、実VST3・CLAPのPython参照ホストが記録した各17段階のOSTFPをJavaScriptでも読み、ZIPの同一性・表示ゲイン・同期改訂・通知を照合した。編集、Undo、保存競合、再オープン後の編集が一致し、旧インスタンスのスナップショットは拒否された。従来の8段階の実VST3 ABI試験も通過した。次は新しい17段階の履歴を実VST3同期ABIで再生し、再オープン時の購読の差し替えまで確かめる。正式リリースは保留。 [実機の再現手順](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

## 最新の保存から新しい実プラグインを開き直す

developのb48cfdd3から、保存済みOSTFPをサウンド処理の新しいインスタンスに読み込み、保存の改訂を保ったまま別のProject Syncセッションを開始できるようにした。Windowsの新しい実VST3・CLAPプロセスはSQLiteの改訂8を復元し、古いセッションの提案を拒否した。新規編集とUndoはSQLiteの改訂9・10に保存され、同期側には新しいインスタンスの改訂2・3を通知した。Undoは開き直した時点のZIPと実機状態をそのまま復元した。次はこの保存・再オープンの同期履歴をJavaScript側でも再生して照合する。正式リリースは保留。 [実機の再現手順](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

## 応答の回収より後続の保存が先だった場合に最新のZIPを保つ

developの7ab4bc7aから、実VST3・CLAPのApplyで改訂7を保存したあと、元の応答を返す前に別Nodeプロセスで改訂8を保存した。改訂7の記録はSQLiteから照合できたが、古い通知を出さず、最新のZIPと直前の音声を保った。プレビューと適用は再オープンを求め、以前の確定結果は引き続き取得できた。次は実際に最新の保存から新しいセッションを開き、古い要求を拒否して新しい編集とUndoを確かめる。正式リリースは保留。 [実機の再現手順](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

## Undoの保存応答が途切れたときに復元結果を回収する

developの2b928789から、Undoにも同じSQLiteの保存記録の照合を使うようにした。実VST3・CLAPで確定前の中断が直前の編集とUndoの再試行を保つこと、確定後の応答消失では元のZIPに戻った改訂3を一度だけ通知することを確認した。別プロセスでも同じUndo記録を取得でき、最初の適用結果も残った。次は応答を回収する前に別プロセスが後続の保存を行い、古い状態を公開せずに再オープンを求めることを検証する。正式リリースは保留。 [実機の再現手順](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

## 型付き編集の保存応答が途切れたときに結果を回収する

developの73f4c0bdから、保存の応答が途切れたときに元の改訂・保存候補のバイト列・操作IDでSQLiteの記録を照合するようにした。実VST3・CLAPでは、保存確定前の中断で状態を戻し、別の提案を確定した後の応答消失では、保存済みの改訂2を返して一度だけ通知した。確定結果の回収と再送でプラグインやSQLiteを書き直さず、Undo、競合、再読込の試験も通過した。次はUndo確定後の応答消失を起こし、復元したZIPと改訂を一度だけ通知する経路を確認する。正式リリースは保留。 [実機の再現手順](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

## 競合に勝った保存を再読込して編集を再開する

developのbef6c84bから、保存の競合後に参照ホストが確定済みの次の改訂を読み直せるようにした。実VST3・CLAPで対象を37.5%、もう一方を50%とする改訂4を一度だけ通知し、負けた古い提案は拒否した。新しい提案を62.5%で改訂5に保存し、Undoで勝ったZIPとネイティブ状態をそのまま復元して改訂6を通知した。複数改訂を見逃した場合は再オープンを要求し、表示と音声を更新しなかった。次は保存確定後に応答が失われる事例を起こし、SQLiteの適用結果から改訂を一度だけ反映する経路を検証する。正式リリースは保留。 [再読込の手順](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

## 型付き編集が保存競合に負けたときの音声を復元する

developのa6584c7fから、型付き編集が実プラグインで50%に変わった後、OSTFP保存の直前に別Nodeプロセスで反対側のデバイスをSQLiteへ保存した。実VST3・CLAPの両方で、負けた編集は `stale` を返し、25%の音声とネイティブ状態バイト列を復元した。先に確定した改訂4のZIPが保持され、負けた編集の通知や有効なUndoはなかった。次は、勝った保存を参照ホストに再読込し、旧提案を拒否して新しい改訂から編集できることを検証する。正式リリースは保留。 [競合保存の再現手順](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

## 型付きパラメーターの適用とUndoを保存・同期する

developのc4b31e7bから、実プラグインで確定した値をOSTFPのデバイス状態として保存してからProject Syncに通知する参照経路を追加した。WindowsのVST3・CLAPで対象のゲインを25%から50%に変えて改訂2を保存し、別クライアントが50%を取得した。もう一方のデバイスは25%を維持し、Undoでは元のZIPと25%を復元して改訂3を通知した。プレビュー、単位違い、古い要求、確定済みの再送では新しい通知なし。次はSQLiteの競合保存を実際に起こし、負けた編集が音声を戻し、通知とUndoを作らないことを確認する。正式リリースは保留。 [実機の再現手順](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

## 接続解除と同時にパラメーター操作の権限を閉じる

developのb36ded60から、参照ホストのパラメーター操作をProject Syncの購読に関連付けた。Windowsの実VST3・CLAPで、一方を切断するとそのクライアントだけがカタログ・結果・編集と同期購読にアクセスできなくなった。購読をスコア専用に差し替えた場合とプロジェクトを閉じた場合にも、古い操作経路は失効した。再接続時は新しい範囲を使う。既存の保存・再読込・SQLiteと実VST3同期8工程も通過。正式リリースは保留。次は、型付きApply・Undoを保存済みデバイス状態のチェックポイントへつなぎ、別接続が確定した値だけを受け取ることを確認する。 [参照ホストの再現手順](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

## クライアントごとに適用結果を分ける

developのe3d4b91aから、参照ホストがクライアントごとの範囲を発行し、ホストとクライアントの両方が許した操作だけを受け付けるようにした。Windowsの実VST3・CLAPで、2つのクライアントが同じ要求IDを独立に使い、互いの結果を取得できないことを確認した。読み取り専用、解除済み、再発行された範囲も照合し、Undoは元の状態バイト列を復元した。既存の同時再送、保存、SQLite、実VST3同期も通過。正式リリースは保留。次はホストとの切断時に、そのクライアントのパラメーター照会と結果取得の権限を失効させる。 [再現手順](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

## 適用中の同時再送を一つの変更にまとめる

developの0c03ba9cから、参照ホストが照会・適用・Undoを直列に扱うようにした。Windowsの実VST3とCLAPを使い、最初の書き込み後に適用結果を記録する手前で停止し、同じIDの再送と異なる提案を同時に送った。どちらも最初の確定を待ち、同一要求は元の結果を受け取り、異なる提案は競合で拒否された。ネイティブ書き込みは一度で、Undo一回で音声と状態バイト列が元に戻った。SQLiteと実VST3同期8工程も通過。正式リリースは保留。次はホストが発行する呼び出し元の範囲に要求IDを結び付け、別クライアントの結果を回収できないことを照合する。 [再現手順](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

## 適用応答を失ったときに同じ結果を回収する

developのb582505cから、型付き即時編集の参照ホストに要求IDを追加した。Windowsの実VST3・CLAPで、同じIDと提案バイト列の再送が、Undo後も元の適用結果だけを返すことを確認した。提案を差し替えた要求は競合、権限を取り消した要求は拒否となり、プラグインへの書き込み回数は増えなかった。保存、再読込、SQLite、実VST3同期8工程も通過。現在の参照実装は逐次呼び出しとセッション内のメモリ保持が対象。正式リリースは保留。次は `plugin_parameter_host.py` で並行呼び出しを直列化し、同時再送で一度だけ適用されることを確認する。 [再現手順](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

## ネイティブ値の精度エラーでも直前のUndoを保つ

developのdd1aea41から、実CLAPの型付き操作で25%から25.5%への変更を試した。公開範囲内のためプレビューは通るが、Float32の値から正確に読み戻せないため、確定時に `invalid-value` を返した。音声は25%、改訂と状態バイト列は直前の確定時のままで、既存のUndoは37.5%へ戻せた。実VST3・CLAPの保存・再読込・SQLite・Project Sync回帰も通過。正式リリースは保留。次は共通の入口で、応答を失ったときの同一要求の再送とUndoの維持を検証する。 [実機の再現手順](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

## 同じ型付き提案でVST3とCLAPのゲインを編集する

developの6e8e4000から、Python参照ホストが型付き提案を直接受け取り、両形式に共通する許可済みカタログと照合して確定・Undoする入口を追加した。Windowsで両SDKの要求バイト列、実プラグインの音声37.5%→25%→37.5%、未公開ID・単位・権限・古い提案の拒否を確認した。状態の再読込、SQLiteと実VST3の同期8工程も通過した。対象は即時の数値変更。AU・AAXと独立DAWは未検証で、正式リリースは保留。次は `check_native_parameter.py` でCLAPの表現精度による拒否をホストの入口から再現し、改訂と既存Undoを照合する。 [実機の再現手順](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

## プラグイン形式を横断するOSTF Tools操作を設計する

developの18614e30を基準に、既存のParameter Catalog、実VST3・CLAP試験と供給元の公開資料を確認した。提案は、ホストが公開パラメーターの照会、適用、読み戻し、Undoを管理する共通入口から始める。AUの実機照合と、AAXの独立ホストへの組み込み条件は未確認。この工程では資料を更新した。次は `examples/sdk/tools-editing/typed_parameter_gate.py` とライブ参照例で、即時数値書き込みの共通境界を確かめる。 [調査・設計報告](OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md)

## 保存競合と提案の再取得を実VST3 Toolへ同期する

developの3221eae9から、競合保存・提案の再取得・Undoを含む7工程を、両SDKの履歴からWindowsの実VST3 Tool2個へ渡した。閲覧データのバイト列と取得回数が一致し、確定した改訂2〜5は再読込、競合で負けた提案とUndo後の古い再送では取得0回を確認した。既存の閲覧範囲を狭める7工程、パラメーター状態の8工程の実同期も通過した。正式リリースは保留。次は、空いているSource Tickに数値ステップポイントを挿入し、タイミングと元のZIPへのUndoを検証する。 [実Toolでの同期手順](../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

## 競合保存とUndoの後に実VST3 Toolから提案を取得し直す

developの93d69869から、先に確定したCLAP保存の改訂2に対し、古いVST3提案を拒否し、実Toolに新しい提案を取得して改訂3へ保存した。Undoの改訂4は改訂2と同じZIPで、先に確定したCLAPレーンと12.5%の出力を維持した。同じハッシュでも改訂2の提案を拒否し、取得し直した提案は改訂5で保存できた。両SDKの7工程の競合・再取得同期、ネイティブ状態素材の一致、既存の実VST3 ABI同期も確認した。正式リリースは保留。次はこの競合と再取得の7工程を `sdk/cpp/tests/tools_project_sync_vst3.cpp` の実Toolに渡す。 [改訂別の比較表](../examples/sdk/tools-editing/README.md#request-a-saved-point-edit-from-vst3)

## 実VST3 Toolから保存ポイントの編集提案を受け取る

developの5afc7680から、Windowsの実VST3フィクスチャーが保存ポイント編集を宣言し、共通提案ABIで6項目の選択情報を受けて変更値を返すようにした。返却バイト列は両SDKの提案と一致した。別のCLAPレーンはToolが拒否し、改訂が差し替えられた応答はホストが拒否した。実Toolの提案から権限・競合・保存・音声・Undo・Project Syncまで通過。既存の2ホスト比較30組、60結果も通過した。正式リリースは保留。次は外部保存とUndo後に古い提案を拒否し、新しい改訂で取得した提案だけを保存する。 [実Toolからの提案の再現手順](../examples/sdk/tools-editing/README.md#request-a-saved-point-edit-from-vst3)

## 保存済みポイントの同期を実VST3 Toolに届ける

developの39fd196fから、両SDKの7工程の保存ポイント履歴をWindowsのVST3 Project Sync ABIで再生した。各履歴に対して実Toolインスタンス2個を使い、保存・Undo時の閲覧データのバイト列、古い応答と解除済み購読の拒否、再読込回数を照合した。既存の8工程のネイティブ同期とSQLite・実音声の回帰試験も通過した。競合試験はSDK参照ホスト内で確認。正式リリースは保留。次は `sdk/cpp/tests/tools_vst3_profile_fixture.hpp` から保存ポイントの編集提案自体をVST3のTool要求ABIへつなぐ。 [実Toolでの再現手順](../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

## 保存とUndoを購読中のToolへ同期する

developのc33613a3から、保存済みオートメーション点の確定済みチェックポイントを両SDKのProject Syncへ渡した。7工程と競合試験の3工程で閲覧内容と通知が一致した。保存の改訂2でVST3の値が0.125、Undoの改訂3で0.25に戻った。閲覧範囲を曲名だけに狭めると以前の購読からの応答と通知を拒否した。プレビュー、拒否、古い提案、競合で負けた提案は追加通知を発行せず、競合で確定したCLAP側だけ通知した。既存の8工程のVST3 ABI同期試験も通過した。保存ポイントの同期はSDK参照ホスト内で検証した。正式リリースは保留。次は `sdk/cpp/tests/tools_project_sync_vst3.cpp` でこの7工程を実VST3 Toolに渡す。 [通知と閲覧範囲の再現手順](../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

## Toolの保存編集提案を権限・改訂・保存競合で照合する

developの86e35638から、保存済みのオートメーション点を編集するTool提案を追加した。TypeScriptとPythonで同じ提案バイト列を生成し、再生用の権限だけの場合は合意しない。Python参照ホストが対象・範囲・改訂・ZIPのハッシュ・現在値を照合し、確定直前に権限を再確認した。SQLiteで競合相手の保存が先行すると対象ZIPを上書きせず、拒否された提案にUndoの記録はなかった。承認された編集だけが実音声を12.5%へ変え、別プロセスのUndoで元のZIPと25%出力へ戻った。正式リリースは保留。次は `examples/sdk/tools-editing/native_parameter_sync.py` を使い、保存とUndoを許可済みのToolへ伝え、拒否時に更新を発行しないことを照合する。 [提案の契約と再現手順](../examples/sdk/tools-editing/README.md#edit-and-undo-a-saved-device-automation-point)

## 保存済みのデバイスオートメーションを編集してUndoする

developのdf07b393から、TypeScriptとPythonに既存の数値ステップ1点をSource Tickで更新する保存候補APIを追加した。両SDKの候補ZIPが一致し、対象のProduction値とManifestハッシュ以外のScore・WAV・ネイティブ状態を原本のまま維持した。VST3は25%から12.5%へ変化し、CLAPは25%を維持した。SQLiteの改訂2を再読込し、別プロセスのUndoで改訂3に元のZIPと25%出力を復元した。古いZIP、存在しない点、無効な値と線形レーンも拒否した。正式リリースは保留。次は `examples/sdk/tools-editing/typed_parameter_gate.py` と保存例をつなぎ、Toolの保存済み編集提案を現在の権限と改訂で照合する。 [APIと再現手順](../examples/sdk/tools-editing/README.md#edit-and-undo-a-saved-device-automation-point)

## シーク先の保持ゲインを復元してから再生する

developの3f4d14d4から、VST3とCLAPの検証用モジュールでサンプル2へのシークを確認した。保存レーンの50%を専用のネイティブ状態として準備し、再生前に復元すると、モノラルまたは左チャンネルで0.5・0.25・0・0になった。未準備のインスタンス、元の100%の状態、別形式の状態ではレンダーを開始しなかった。連続ブロックの再検証とCLAP CTest 10件も通過した。音声履歴が必要な処理は継続課題。正式リリースは保留。次は既存の保存とUndoの経路を用い、保存済みのステップレーン1本をSource Tickで編集し、Scoreとネイティブ状態の原本を維持する。 [シークの再現手順](../examples/sdk/tools-editing/README.md#render-a-saved-device-automation-lane)

## 同じ実プラグインで隣接ブロックの値を引き継ぐ

developのcf97c90aから、同じVST3・CLAPインスタンスで絶対サンプル0・4・8のブロックを連続再生した。最初の出力は1・0.5・0.5・0.25、2番目は25%で受け渡し、オフセット0で無音化した。イベントなしの3番目も無音を維持した。2番目の開始値を誤って100%とする試験は、最初のブロック完了後に両形式で拒否された。両SDKの6つの計画と、既存のVST3ゲイン・Tool検出・CLAP CTest 10件も通過した。正式リリースは保留。次はシーク開始時に保持値を明示的に復元する経路と、未準備の再生を拒否する経路を比較する。 [連続ブロックの音声表](../examples/sdk/tools-editing/README.md#render-a-saved-device-automation-lane)

## 保存レーンを途中から始まるブロックに割り当てる

developのf3db23d1から、サンプル0・1・2・4・5で始まる4フレームの計画を両SDKで照合した。開始より前の値を引き継ぎ、左境界と一致する変更はオフセット0として保持した。右境界の変更は次のブロックに回り、変更がない区間は開始値だけを持つ。丸めによる衝突拒否と先頭ブロックの実音声も再検証した。途中のブロックは計画の照合まで。正式リリースは保留。次は既存のCLAPとVST3のプローブで、サンプル0と4の隣接ブロックを同じ実インスタンスで再生する。 [5つのブロックの比較表](../examples/sdk/tools-editing/README.md#render-a-saved-device-automation-lane)

## 保存したデバイスレーンを実プラグインで再生する

developの643dedb8から、OSTFPにVST3とCLAPのデバイスレーンを保存し、両SDKで再読込した。48 kHzでテンポ変更をまたぐSource Tick 0・1・4・6が、厳密なサンプル位置0・1・3・4になることを確認した。各アダプターで正規化値を共通のゲイン値へ変換し、VST3とCLAPの出力が一致した。フレーム4は次のブロックに残し、丸めによる同一フレームへの衝突は適用前に拒否した。元のネイティブ状態素材のバイト列を確認し、共通提案の回帰試験も通過。正式リリースは保留。次は `examples/sdk/tools-editing/check_saved_automation.py` と `read-saved-automation.mjs` に、途中から始まるブロックの継続値と境界の検証を加える。 [保存レーンの再現手順](../examples/sdk/tools-editing/README.md#render-a-saved-device-automation-lane)

## VST3とCLAPのオートメーション出力を照合する

developの692890e8から、VST3用の複数ポイント検証モードを追加した。Windowsで、同じ提案をVST3のパラメーターキューとCLAPのイベント列へ渡し、モノラルと左チャンネルの4サンプル（1、0.5、0.5、0.25）と次のブロックへ持ち越す25%を照合した。VST3は後半に無効なオフセットがあるキューを適用前に拒否し、出力とゲインを維持した。既存のVST3即時ゲイン・選択式・Tool検出とCLAP CTest 10件も通過。正式リリースは保留。次はProductionのデバイスオートメーション評価と `readCoreSourceFramePositions` を使い、保存済みSource Tickレーンをブロック提案へ変換する。 [2形式の再現手順](../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

## CLAPで指定フレームにオートメーションを適用する

developの81aa6b63から、承認済みの提案をCLAP Gainの実モジュールへ渡した。Windowsの4フレームでは、左右とも100%・50%・50%・25%のゲインになり、最後のゲイン25%を読み取れた。両SDKの判定が一致し、プレビュー・権限取り消し・同じブロックIDの再送では追加レンダーなし。ネイティブの現在値が提案の期待値と異なる場合も拒否した。CLAP CTest 10件通過。正式リリースは保留。次は `sdk/cpp/tests/tools_vst3_parameter_fixture.hpp` に複数ポイント用の検証モードを設け、同じ提案のモノラル出力を照合する。 [音声サンプルと再現手順](../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

## オートメーション提案をブロック単位で検証する

developの3a250357から、ホストが発行するブロックIDとサンプルフレーム位置を含むオートメーション提案を追加した。両SDKで24件の判定が一致し、既存の即時編集20件も通過。読み取りとオートメーションの権限を照合し、通常の書き込み権限だけでの操作、期限切れのブロック、重複・範囲外・逆順のフレーム位置を拒否する。今回の検証は適用前の判定まで。正式リリースは保留。次は `sdk/portable-dsp/examples/clap/host_test.cpp` に検証済み提案を渡し、ステレオ出力を照合する。 [オートメーション提案の再現手順](../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

## VST3とCLAPで3択の提案を照合する

developのef478285から、別クラスIDを持つVST3用の3択モジュールを追加した。VST3の正規化値0・0.5・1とCLAPの整数値0・1・2を同じ提案IDに対応付けた。WindowsのVST3はモノラル、CLAPはステレオで無音・等倍・2倍を検証した。両SDKの判定、Undo後の元のサンプルと状態バイト列、別インスタンスでの2倍の再現が一致した。VST3の真偽値・数値ゲイン・Tool検出も通過した。正式リリースは保留。次は `sdk/portable-dsp/examples/clap/host_test.cpp` を起点に、サンプルフレーム単位のオートメーション提案と明示的な権限を検証する。 [2形式の再現手順](../examples/sdk/tools-editing/README.md#apply-and-undo-a-clap-choice)

## CLAPの3択をIDで適用する

developの1325873bから、CLAPに専用IDを持つ3択の検証用モジュールを追加した。表示順とネイティブ値の順を変え、両SDKで安定した選択肢IDを照合した。Windowsでは等倍、2倍、無音のステレオ出力を確認し、Undoで元のサンプルと状態バイト列に戻った。別インスタンスでは保存した2倍のゲインを再現した。表示ラベル、数値、未知のID、失効した権限、古い改訂の提案は拒否した。CLAPのCTest 10件とCLAP・VST3の真偽値の再検証が通過した。正式リリースは保留。次は `sdk/cpp/tests/tools_vst3_parameter_fixture.hpp` に3択の検証モードを追加する。 [選択式の再現手順](../examples/sdk/tools-editing/README.md#apply-and-undo-a-clap-choice)

## VST3とCLAPで同じ真偽値の提案を照合する

developの4c40265fから、専用のクラスIDを持つVST3スイッチの検証モードを追加した。Windowsで、CLAPと同じ真偽値提案をVST3にも送り、型違い・権限失効・古い改訂を拒否した。VST3のモノラル4サンプルとCLAPの両チャンネル各4サンプルで、無音化、Undoによる元の状態と出力の復元、別インスタンスでの無音の再現が通過した。既存のVST3のゲインとTool検出も通過。正式リリースは保留。次は `sdk/portable-dsp/examples/clap/gain_plugin.cpp` を起点に、選択肢IDを3つのネイティブ値へ対応付ける。 [VST3とCLAPの再現手順](../examples/sdk/tools-editing/README.md#apply-and-undo-a-boolean-clap-switch)

## CLAPの真偽値で無音化・Undo・再読込を照合する

developのb627ebb0から、Portable DSPのCLAP例に独立した検証用スイッチを追加した。ネイティブの0/1をJSONの真偽値に対応付け、両SDKが同じ提案に同じ判定を返した。Windowsでステレオ各4サンプルを照合し、承認後の無音化、Undo後の元のサンプルと状態バイト列、別インスタンスで無音を再現することを確認した。数値の0、失効した権限、古い改訂は拒否した。CLAP CTest 9件と既存の数値編集・保存・同期試験が通過した。正式リリースは保留。次は `sdk/cpp/tests/tools_vst3_parameter_fixture.hpp` に別IDのVST3検証用スイッチを追加し、同じ提案を両形式の実モジュールで照合する。 [真偽値の図解と再現手順](../examples/sdk/tools-editing/README.md#apply-and-undo-a-boolean-clap-switch)

## 型付き提案を実プラグインのゲインに適用する

developのaf304fe3から、Python参照ホストの型付き照合をWindowsのVST3とCLAPのゲイン経路につないだ。単位の不一致と権限の取り消しを拒否し、ネイティブ書き込みなしで元の状態バイト列と音声出力を維持した。承認後の適用とUndoは両モジュールで37.5%→25%→37.5%。OSTFPの再読込、SQLiteの競合検証とVST3 Project Syncも通過した。正式リリースは保留。次は `sdk/portable-dsp/examples/clap/gain_plugin.cpp` と `sdk/cpp/tests/tools_vst3_parameter_fixture.hpp` を確認し、真偽値をネイティブの値と音声出力で検証する。 [実プラグインでの再現](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

## 型付きの編集提案を適用前に照合する

developのbdec4d78から、JavaScriptとPythonの参照例に型付き提案の事前照合を追加した。対象ID、両改訂、現在の読み書き権限、変更前の値と変更後の型・範囲を検証し、共通20件で両実装の判定が一致した。既存の数値編集試験も両実装で通過した。今回の参照例は適用前の照合まで。正式リリースは保留。次は `examples/sdk/tools-editing/check_native_parameter.py` の実ゲイン経路を型付き照合につなぎ、拒否時に状態と音声が変化しないことを確認する。 [照合の再現手順](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

## プラグインのパラメーターを共通の型で照会する

developの79f7abaeから、TypeScriptとPythonにパラメーターカタログの読み取りを追加した。数値・真偽値・選択式、範囲・単位、現在値と読み書き・オートメーション・モジュレーションの権限を両SDKで検証した。共通の拒否ケース17件が通過。WindowsではVST3とCLAPのゲインを両SDKで読み取り、37.5%から25%への適用と37.5%へのUndoを確認した。保存競合とVST3 Project Syncの既存試験も通過した。実プラグインでの真偽値・選択式の書き込み、オートメーション、モジュレーション、AU、AAX、独立DAWは未検証。正式リリースは保留。 [カタログの図解](../examples/sdk/tools-editing/README.md#read-a-typed-parameter-catalog)

次は `sdk/fixtures/tool-parameter-catalog.json` と `examples/sdk/tools-editing/plugin-parameter-host.mjs` を起点に、提案の対象ID、改訂、現在の書き込み権限と値の型をホストで照合する。

## プラグイン状態ビューをVST3の同期インターフェースで届ける

developの27360adeから、JavaScriptとPythonが別々に記録した8工程のビューを、Windowsの実VST3 Toolインスタンス2個でそれぞれ再生した。取得したバイト列、古い改訂の応答の拒否、権限を絞る前にキューへ入った通知の拒否、重複や保存競合時に追加読込がないことを確認した。通常のVST3同期試験も通過。独立DAWでの動作は未検証。正式リリースは保留。 [VST3再現手順](../examples/sdk/tools-editing/README.md#replay-the-parameter-views-through-vst3)

次はプラグインが公開するパラメーターの型、範囲、単位、変換と操作可否を、ホスト形式に依存しないカタログとして定義し、両SDKで検証する。

## 別のToolへ許可範囲内でプラグイン状態を同期する

developのb040f67fから、実プラグインの状態を保存したSQLiteの8工程を両SDKのProject Syncへ接続した。CLAPを選択中のToolは選択を維持しながらVST3の25%→62.5%とUndoを背景で読み直し、もう一方のToolはVST3だけを取得した。通知は購読IDと改訂だけを渡す。権限を曲名だけに絞った後の旧購読の読み取りと遅延応答、重複通知、競合で拒否された保存を検証した。現在の確認範囲はプロセス内の参照実装。正式リリースは保留。 [同期の図解](../examples/sdk/tools-editing/README.md#refresh-authorized-plug-in-views-in-another-tool)

次は既存のVST3 Project Sync搬送でこのビューをネイティブToolインスタンスへ届け、権限を絞った後も旧ビューが復活しないことを確認する。

## 状態の保存とUndoをSQLiteで競合させる

developの3f4972baから、ネイティブ状態差し替えをSQLiteの条件付き保存に接続した。準備した元ZIPと編集後の識別子を別のチェックポイントに保持し、別プロセスは確定レシートを照会してUndoを行う。WindowsのロールバックジャーナルとWALで、改訂3のUndoは元のOSTFPに完全一致した。別プロセスのCLAP保存が先行した場合は古いVST3保存を拒否し、未確定の編集にUndoを発行しなかった。改訂6へ保存が進んだ後の古いUndoも拒否した。両モードで再読込したZIPが一致し、実モジュールで改訂3の25%・25%と改訂6の62.5%・25%を照合した。独立DAWへの組み込みは未検証。正式リリースは保留。 [保存とUndoの図解](../examples/sdk/tools-editing/README.md#save-and-undo-with-a-competing-writer)

次は確定後のプラグイン状態をProject Syncの許可されたビューへ反映し、古い改訂と権限の失効を検証する。

## 既存OSTFPのVST3状態だけを差し替える

developの1f30a9b2から、TypeScriptとPythonにOSTFP 2.0.0のネイティブ状態を条件付きで差し替えるAPIを追加した。Windowsで両SDKの更新済みZIPは完全一致し、新規インスタンスはVST3を62.5%、CLAPを25%で復元した。Core・関係のないWAV・CLAP状態をバイト単位で保持した。古いZIP識別子と別のプラグインIDは拒否し、同一状態は元のZIPを返し、長さ変更は両宣言へ反映した。正式リリースは保留。 [API契約](../sdk/API_REFERENCE.md#replace-saved-vst3-or-clap-state) · [実モジュールの再現手順](../examples/sdk/tools-editing/README.md#replace-one-saved-device-state)

次は永続化済みのプロジェクトで、状態差し替えを他の編集と競合させ、確定・Undo・再読込の結果を照合する。

## OSTFPからプラグイン状態と音声を復元する

developのed10fb12から、実VST3とCLAPの状態を同じOSTFPに保存し、Productionの各デバイスからManifest経由で解決した。JavaScriptとPythonの読込でプラグインID、バイト数、SHA-256が一致した。新規インスタンスへ読み込んだ後は両方とも25%となり、音声と再取得したバイト列も一致した。束縛の入れ替え、欠落、ZIP内のバイト改変は復元前に拒否した。現行の6.0スキーマでManifest・Production・Coreはエラー0件。WindowsのCLAPホストとvalidator計8件も通過した。独立DAW間でのプロジェクト復元は未検証。正式リリースは保留。 [保存と再読込の図解](../examples/sdk/tools-editing/README.md#restore-state-in-fresh-instances)

次は既存OSTFPのプラグイン状態を編集後のバイト列へ条件付きで差し替え、別スロットとその他の素材が維持されることを確認する。

## 保存したプラグイン状態を新規インスタンスで復元する

developの348a4b47から、確定後のネイティブ状態を形式別の一時ファイルへ保存し、新しく開いたWindows VST3とCLAPに読み込んだ。両形式で25%と音声が復元し、再取得した状態は原本と一致した。切り詰め、ヘッダー改変、余分なデータ、相手形式を拒否し、復元済みの値、音声、状態を維持した。VST3単独の25.5%とCLAPの既存試験8件も通過した。OSTFPへの保存と独立DAWでの動作は未検証。正式リリースは保留。 [状態復元の図解](../examples/sdk/tools-editing/README.md#restore-state-in-fresh-instances)

次はネイティブ状態をOSTFPのpluginState素材に束縛し、再読込で取り出した原本から新規インスタンスを復元する。

## 同じ操作でVST3とCLAPの音声を照合する

developの996930ecから、独立版Portable DSPのCLAPゲインを共通の参照ホストへ接続した。Windowsで、VST3のID 17とCLAPのID 0を共通のGainに対応付け、同じ要求と結果で37.5%→25%→37.5%を確認した。別操作の50%は古いUndoで変わらない。CLAPのFloat32で正確に戻せない25.5%は変更前に拒否した。LLVM-MinGWで実行時ライブラリを解決できなかった初回ビルドを静的リンクでやり直し、CLAPのホスト・validator計8件と両形式のブリッジ試験が通過した。独立DAWとOSTFPへの状態保存は未検証。正式リリースは保留。 [比較の再現手順](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

次は変更後のプラグイン状態を取得し、同じモジュールの新規インスタンスで値と音声を復元する経路を検証する。

## 共通の編集要求とUndoを実VST3に接続する

developの4e2c1aa2から、両SDKが同じバイト列で生成した要求をPython参照ホストで検証し、開いたままのWindows VST3に反映した。適用とUndoで35%→25.5%→35%を読み戻し、各処理でモノラルの4サンプルを照合した。権限取り消しと別インスタンスを拒否した。別経路から50%に変更すると古いUndoとネイティブの古い値による書き込みを拒否し、50%を維持した。保存・再読込、タイムラインのオートメーション、独立DAWは今後の工程。正式リリースは保留。 [図解と再現手順](../examples/sdk/tools-editing/README.md#apply-the-same-request-to-a-live-vst3)

次は独立Portable DSPのCLAPゲインを同じ要求で操作し、CLAPのパラメーターと音声の読み戻しをVST3の結果と照合する。

## VST3の設定変更が音声に届くことを確認する

developの88eff80fから、VST3試験モジュールの通常のエフェクトにGainを公開した。Windowsでコントローラー値の変更だけでは処理が変わらず、ブロック先頭のキューに値を渡すと4サンプルが35%→25.5%→35%と変わることを確認した。オフセット1は出力と処理値を維持したまま拒否した。既存Toolの発見とベロシティ提案も通過した。両SDKの提案との接続、保存・再読込、独立DAWでの検証は残る。正式リリースは保留。 [Windows再現手順](../sdk/cpp/README.md#windows-native-module-smoke-test)

次は共通パラメーター要求をネイティブホストへ渡し、許可した値変更とUndoを同じインスタンスで照合する。

## 2つの参照ホストでプラグインの操作結果を照合する

developの62b298f5から、Python参照ホストを追加した。JavaScriptとPythonで同じ19工程を再生し、照会・確定・拒否・Undoの結果と要求バイト列のSHA-256が一致した。確定したミックス値は25.5%、Undo後は35%。WindowsでJavaScriptは18試験、Pythonは既存12試験に加え共通19工程の試験を通過した。検証対象は模擬バックエンド。正式リリースは保留。 [共通試験](../examples/sdk/tools-editing/README.md#try-one-plug-in-parameter-edit)

次はVST3試験用モジュールに公開パラメーターを加え、ホストの操作を実際の処理ブロックで照合する。

## 模擬プラグインの公開パラメーターを操作する

developの78a30599から、既存のOSTF Tools提案を使い、Node.js参照ホストでリバーブのミックスを35%から25%に変更してUndoで35%へ戻した。Windowsで参照試験3件と既存の交渉・編集試験14件が通過した。ネイティブ接続と保存・再読込は未検証。正式リリースは保留。 [再現手順](../examples/sdk/tools-editing/README.md#try-one-plug-in-parameter-edit)

次は同じ操作をPython参照ホストに接続し、同じ要求と結果を照合する。
