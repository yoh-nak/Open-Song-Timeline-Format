# OSTF Toolsの仕組み

[![English](../../images/nav/lang-en.svg)](../en/tools.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/tools.md) [![Español](../../images/nav/lang-es.svg)](../es/tools.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/tools.md)

和声を扱うTool AでAマイナーのスケールを追加し、別ウィンドウのTool Bは選択ノートを表示したまま背景で和声を読み直す例です。DAWでの発見から、保存・Undo・同期までを順に追います。

[OSTF非対応DAWでの開く・共有する・保存する流れ](external-ostf.md)

<a id="discovery"></a>

## DAWが使える操作を見つける

![DAWが使える操作を見つける](../../images/tools/ja/discovery.svg)

VST3を読み込んだDAWは、実インスタンスにOSTF Toolsの共通IIDを照会します。Toolの記述子には対応する改訂・操作・対象・必要なホスト機能が含まれます。例えばスケール編集を有効にするには、和声範囲を渡せて、編集の確定とUndoを受け持つホスト機能が必要です。スコアの読み書きと、このホスト機能への対応は個別に確認します。

<a id="transaction"></a>

## DAWが提案を検証して曲に反映する

![DAWが提案を検証して曲に反映する](../../images/tools/ja/transaction.svg)

範囲 `[480, 960)` にスケールを追加する場合、DAWは元のスコアのPPQ、指定範囲、その範囲と交差する既存コードとスケールをToolへ渡します。Toolは追加案を返します。DAWは選択時のプロジェクト・改訂と、対象範囲・参照を検証し、一件の操作として確定します。選択外への変更や古い提案は拒否します。通常の保存とUndoはDAWが扱います。

<a id="sync"></a>

## 別ウィンドウのToolが内部データを読み直す

![別ウィンドウのToolが内部データを読み直す](../../images/tools/ja/sync.svg)

Project Sync対応のDAWは、メモリ上で編集を確定した時点で、同じプロジェクトの購読中のToolすべてに改訂を通知します。Tool Bが和声を表示していなくても、読み取りを許可された背景データを再取得します。通知には改訂番号が入り、データは後から取得します。Undoで改訂43になった後、改訂42の応答が届いても破棄します。

切断中や新しいビューの取得前は、古い背景データを前提とした編集を確定できません。

<a id="transport"></a>

## VST3で何をやり取りするか

![VST3で何をやり取りするか](../../images/tools/ja/transport.svg)

編集提案の共通JSONは改訂、操作、対象、入力を運びます。VST3は共通の提案インターフェースでサイズ照会とコピーを行い、Toolが返した提案をDAWが検証します。同期は別の試作インターフェースを使います。通知の呼び出しが戻ってから、Toolは許可された不変ビューを取得します。音源に渡すリアルタイム演奏イベントは別経路です。

図の編集要求をJSONにすると、次のようになります。

```json
{
  "revision": 1,
  "operation": "edit-scale",
  "target": "harmony-range",
  "input": {
    "ppq": 960,
    "startTick": 480,
    "endTick": 960,
    "chords": [
      {
        "id": "chord.1",
        "start": 0,
        "duration": 3840,
        "label": "Am"
      }
    ],
    "scales": []
  }
}
```

同期では、DAWが `IProjectSyncTool.projectChanged` で改訂を知らせ、Toolが `IProjectSyncSource.capture` でその改訂以上のビューを取得します。大きなビューは `IProjectSyncView.copy` で分割して読めます。同じスナップショットを使うため、途中で改訂が混ざりません。

<a id="storage"></a>

## ファイルに何が残り、何を再読込できるか

![ファイルに何が残り、何を再読込できるか](../../images/tools/ja/storage.svg)

確定したスケールはCoreの `harmony.scales[]`、ノートの強さは対象ノートの `velocity` に保存します。OSTFPへ保存する場合、DAWはScoreの変更に合わせてManifestと影響する束縛を更新します。対応するツールの構成や状態はProduction Sessionで保持できます。確定済みの曲を別のDAWで読む場合、元のToolを入れなくても、そのDAWが対応するCoreの項目を読めます。

## 対応範囲と実装資料

編集プロファイルの必須操作はベロシティ変更、ノート分割、スケール追加です。参照ホストでは3操作の保存・再読込・Undoを、Windowsの試験用VST3では発見・提案と複数インスタンスの同期を検証済みです。第三者DAWへの組み込み、プラグインのバンドル検索と汎用のリアルタイム演奏処理は別の検証範囲です。

[編集プロファイル](../../read/ja/spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md) · [Project Sync仕様](../../read/ja/spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md) · [実VST3の再現手順](../../read/ja/examples/sdk/tools-editing/README.md#run-the-windows-vst3-comparison) · [C++の提案インターフェース](../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp) · [C++の同期インターフェース](../../../sdk/cpp/include/ostf/tools_project_sync_vst3_draft.hpp)
