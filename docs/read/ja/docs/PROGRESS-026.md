<a id="開発引き継ぎ記録"></a>
# 開発・検証の引き継ぎ記録

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-026.md) [![日本語](../../../images/nav/lang-ja.svg)](PROGRESS-026.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-026.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-026.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../PROGRESS.md)

[記録一覧](PROGRESS.md) · 2501–2501

## ステレオトラックからモノラルBusへの経路をVisit編集で保持する

ステレオとモノラルのトラックをモノラルの検出用Busへ送った。同じOSTFPで、左右の平均を使う場合と等電力の係数で合成する場合を、WindowsのJavaScript・Pythonで110フレーム照合した。保存とUndoで各トラックのチャンネル数と配線を保持し、ステレオ信号をモノラルの検出ポートへ直接つなぐ経路は拒否した。
