# OSTF非対応DAWでOSTFを使う

[![English](../../images/nav/lang-en.svg)](../en/external-ostf.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/external-ostf.md) [![Español](../../images/nav/lang-es.svg)](../es/external-ostf.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/external-ostf.md)

OSTFを開ける歌唱音源と、同じ曲を参照できる別のプラグインを例に、ファイルを開くところから共有と保存までを追います。

<a id="open"></a>

## プラグインがOSTFを開き、DAWのミキサーへ音を返す

![外部OSTFをプラグインで開き、DAWには歌声を返す図](../../images/external-ostf/ja/open.svg)

歌唱音源の画面で外部の `.ostf` や `.ostfp` を選びます。プラグインが対応する形式からメロディーや歌詞を取得して歌声を作り、DAWは通常の音声入力としてその歌声を受け取ります。同じファイルを別のプラグインで開いた場合は、それぞれの作業状態が作られます。

<a id="share"></a>

## 同じ曲に参加したプラグインが変更を受け取る

![共通の管理役を通じて歌詞の変更とUndoを受け取る図](../../images/external-ostf/ja/share.svg)

両プラグインがユーザーの選んだ同じ管理役へ接続すると、一つの曲を共有できます。Aが歌詞を変えたら、管理役が改訂を確定し、Bは許可された範囲を取り直します。古い改訂に対する提案は拒否されます。Undoも新しい改訂として届きます。

<a id="save"></a>

## 共有する曲の保存とDAWプロジェクトの保存

![保存競合で元ファイルの上書きを止める図](../../images/external-ostf/ja/save.svg)

プラグイン内の「OSTFを保存」と、DAWの「プロジェクトを保存」は別の操作です。共有中は管理役がOSTFを保存します。保存先が外部で更新されたら上書きを止め、作業中の内容を保ったまま別の場所へ書き出せます。

図は仕様上の振る舞いを示しています。共有管理役とSQLiteでの保存競合はSDKの同一プロセス内の参照例で検証済みです。実際のVST3／M4L接続、異なる製品間の通信、通常ファイルの条件付き上書きは今後の検証対象です。

[相互運用仕様草案](../../../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md#external-session) · [SDKの再現手順](../../../examples/sdk/daw-extensions/README.md#manage-an-external-session) · [OSTFの全体像](../../OVERVIEW.ja.md)
