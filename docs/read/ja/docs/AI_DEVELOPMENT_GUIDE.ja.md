# AI開発ツールでOSTF対応DAW・OSTF Toolsを作る

[![English](../../../images/nav/lang-en.svg)](../../en/docs/AI_DEVELOPMENT_GUIDE.ja.md) [![日本語](../../../images/nav/lang-ja.svg)](AI_DEVELOPMENT_GUIDE.ja.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/AI_DEVELOPMENT_GUIDE.ja.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/AI_DEVELOPMENT_GUIDE.ja.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../AI_DEVELOPMENT_GUIDE.ja.md)



CodexやClaude Codeなどと一緒に開発するための入口です。DAWとツールの開発例は同じOSTFリポジトリの仕様、SDK、サンプル、適合テストを参照します。OSTF Toolsのホスト向け・プラグイン向けのコードも、このリポジトリのSDKで管理します。

**OSTF 6.0.0／SDK 0.1.0** はGitHub Releasesから導入できます。まず4小節の譜面を開き、使うAPIと出力を確かめてください。 [画像付きインストール手順](../../../guides/ja/start.md) · [Codex・Claude Codeの実習](../../../guides/ja/build.md)

## 1. 作りたいものを選ぶ

| 目的 | 最初に作るもの | 最初の検証 |
|---|---|---|
| OSTF対応DAW・エディター | Coreを開いてPPQ、Track、Noteを表示する。続いてOSTFPのScoreとローカル素材を読む。 | 固定5.4.0例を開く。未編集時の保存で原本バイトが一致することを確認する。 |
| OSTF Tools対応ホスト | 試験用VST3の共通IIDを照会し、選択Note向けのベロシティ操作を交渉する。 | 対応ツールの発見、必要機能不足時の除外、受け取った変更の検査を確認する。 |
| OSTF Toolsプラグイン | SDKのC++試験例を出発点に、選択Noteのベロシティ提案を返す。 | 最小Windowsホストで発見・提案取得を試し、保存後に選択外のNoteが変わらないことを確認する。 |

DAWの音声エンジン、再生、画面、Undoなどはアプリ側で実装します。OSTF SDKを使う範囲は、ファイルの読み書きと検査、編集候補の準備、ホストとツールの契約です。 [SDK対応範囲](SDK_COVERAGE_PLAN.md) · [OSTF Tools草案](../spec/6.0/OSTF_TOOLS_DRAFT.ja.md)

## 2. ソースから始める

1. 作業対象のリポジトリをAI開発ツールで開き、そのプロジェクトの指示書と使用するOSTFのリビジョンを確認します。
2. SDK開発者マニュアルの手順でTypeScriptまたはPythonを準備し、Coreの読み取り例を実行します。VST3を作る場合はC++の手順で匿名モジュールと最小ホストをビルドします。
3. 実行したコマンド、SDKの版、対象のファイル形式、確認した結果を作業記録に残します。

[SDK開発者マニュアル](../sdk/DEVELOPER_GUIDE.ja.md) · [SDKサンプル](../../../../examples/sdk) · [C++ VST3のビルドと試験](../sdk/cpp/README.md)

## 3. AI開発ツールに渡す作業依頼の例

最初に目標、入力ファイル、合否の条件を渡すと、実装と検証の範囲を合わせやすくなります。以下の文面は、対象プロジェクトに合わせて調整してください。

### DAW・エディターの場合

> 使用するOSTFの版とSDKのコミットを確認し、対象プロジェクトの指示書、OSTFの対応範囲、SDK APIリファレンスを読んでください。まず固定5.4.0のCoreを開いて、PPQ、Track、Noteを表示してください。次にOSTFPからScoreを表示し、ローカル素材への参照を検査してください。読み取りと未編集保存について、使ったサンプルとSHA-256照合結果を記録してください。

### OSTF Toolsの場合

> OSTF Tools草案とC++ SDKの匿名VST3例を読んでください。選択ノートのベロシティに10を加え、127で上限をかけるツールを作ってください。ベロシティが未設定のNoteは保持し、値が変わるNoteだけを明示的な提案に含めてください。最小ホストでIID発見と提案取得を確認し、ホスト側で元値と選択を検証してから保存してください。再読み込み後に選択外Noteの値が同じことを確認してください。

上のベロシティ処理は教材用の振る舞いです。改訂の照合、永続化とUndoはホストが担当します。 [SDK APIリファレンス](../sdk/API_REFERENCE.md)

## 実装を試す

CodexまたはClaude Codeで、同じLiteファイルから和音の開始・終了Tickを表示するツールを作れます。実習には依頼文、元のLiteファイル・変更したコピー・不正入力の3ケースと期待結果があります。 [AI開発の図解実習](../../../guides/ja/build.md) · [目的別の実装と検証](../../../guides/ja/start.md#choose)
