<a id="codex-setup-notes-and-sources"></a>
# Codexの設定メモと出典

[![English](../../../images/nav/lang-en.svg)](../../en/docs/CODEX_SETUP_NOTES.md) [![日本語](../../../images/nav/lang-ja.svg)](CODEX_SETUP_NOTES.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/CODEX_SETUP_NOTES.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/CODEX_SETUP_NOTES.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../CODEX_SETUP_NOTES.md)



このリポジトリは根を使用しています。 `AGENTS.md` 持続可能なプロジェクトガイドと明確な課題は、最初の作業と再生を促進します。詳細な決定は、バージョン制御の仕様および開発文書に残ります。エージェントをインストールしたり、モデルを選択したり、認証を設定したり、プラグインを有効にしたり、サンドボックスを変更したり、外部の許可を与えたりしない。

地元のフォルダーを開く `AGENTS.md` 利用する `prompts/START_CODEX.ja.txt`」デスクトップボタンラベルは、表面が異なるため、正確に処方されていません。フォルダーそのものには、最初の作業に必要なすべてのベースライン音楽形式のソースが含まれています; SDK構築依存症は別々にあり、結合されていません。

<a id="primary-codex-guidance-consulted"></a>
## 初期コデックスガイドライン

- [OpenAI — 最良の実践](https://learn.chatgpt.com/guides/best-practices.md): 持続可能なリポジトリの指示、具体的なタスクの文脈、範囲および完成基準を使用します。現在の公式文書マニュアルを通じて2026年11月26日～26日に調べられています。
- [OpenAI — メディアガイド](https://learn.chatgpt.com/docs/agent-configuration/agents-md): リポジトリの指示とより具体的なディレクトリガイドのための最良の実践ガイドに参照。

これらのソースは、リポジトリの指示ファイルの選択をサポートし、アカウント特定の可用性、現在のスクリーンレイアウト、またはGitHubの許可を設定していません。プロジェクト指示はオリジナルのSTFガイドラインであり、OpenAIマニュアルのコピーではありません。

<a id="intentionally-absent-configuration"></a>
## 意図的に欠けている構成

存在しない `.codex/config.toml` モデル、実施政策、または信頼設定を強制する。既存の環境における個人/クライアント設定を維持します。具体的な後期の作業がプロジェクト構成を必要とする場合は、ユーザーの指示とホストの許可されたコントロールに最小の関連設定を追加します。

ワークフローは自動的にテストを実行したり、アップロード中のパッケージを公開したりしません。SDKには、後の使用のためのコマンドとケースが含まれています。現在の検証は、アクティブ開発作業の指示に従い、著作権者の期待から別々に記録されます。
