<a id="開発引き継ぎ記録"></a>
# 開発・検証の引き継ぎ記録

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-027.md) [![日本語](../../../images/nav/lang-ja.svg)](PROGRESS-027.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-027.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-027.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../PROGRESS.md)

[記録一覧](PROGRESS.md) · 2601–2606

## Pythonでサイドチェインの設定を変更する

サンプル位置付きのイベントでしきい値とレシオを変更する。従来のDLLでイベントなしのサイドチェイン処理も試せる。

## C APIからサイドチェインの設定を変更する

作成時にイベント用のメモリを確保し、サンプル位置を指定してしきい値とレシオを変更する。処理が失敗した場合は、直前の設定と出力を保持する。

## 単体C++でサイドチェインの設定を変更する

最初のブロックの2サンプル目でしきい値とレシオを変え、次のブロックでも変更後の設定が使われる例を追加した。

## macOSで他のOSのサイドチェインを再生する

LinuxとWindowsが保存したOSTFPを、配布検証のmacOS版CLAPホストで開き直す。3つのOSをそれぞれ再生先にして両サンプルレートを照合する。

同じGitHub Actions実行で、3つのOS間の全6方向を44.1 kHzと48 kHzで照合した。12通りすべてで保存済み変更点8件とステレオPCMが一致した。 [3つのOSの再生結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48022516862)

## Windowsで他のOSのサイドチェインを再生する

LinuxとmacOSが保存したOSTFPを、配布検証のWindows版CLAPホストで開き直す。両サンプルレートの照合結果を保存する。

## サイドチェインの再生証跡で変更位置を厳密に確認する

変更フレームの型・順序・範囲を確認し、真偽値が数値として扱われる証跡を拒否する。
