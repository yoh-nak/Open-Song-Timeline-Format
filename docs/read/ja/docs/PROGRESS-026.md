<a id="開発引き継ぎ記録"></a>
# 開発・検証の引き継ぎ記録

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-026.md) [![日本語](../../../images/nav/lang-ja.svg)](PROGRESS-026.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-026.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-026.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../PROGRESS.md)

[記録一覧](PROGRESS.md) · 2501–2519

## OSTF Toolsの編集要求と提案を元のスコアから照合する

実行時と再検証時に、元のスコア、選択範囲、試験ケースから期待する編集要求と提案を求めて照合する。両ホストで同じ誤りがあり、レポートのハッシュも一致する場合に検出できるようにした。

## OSTF Toolsの編集プロファイル試験を保存後に再検証する

2ホストの試験で、実際の編集要求・提案、保存済みのプロジェクト、再読込したスコア、Undo後の最終出力を任意で保持できる。保存したファイルと証跡レポートから、編集内容や最終状態をホストの再起動なしで照合する。

## nativeリージョンの波形を途中から読み出す

48 kHzのPlanと44.1 kHzのWAVを使い、実際のステレオPCM16を110フレーム読み出す試験を追加した。連続読み出しと順不同の区間読み出しを照合し、素材の切り出し終了後の無音とVisit反復での読み出し再開を確認する。

## Planの出力フレームからnativeリージョンの素材位置を求める

nativeリージョンでもPlanが返す分数のSource Tickを直接使える。48 kHzの出力と44.1 kHzの素材を使い、テンポ変更、Visitの反復、素材の切り出し終了を含む試験を両SDKに追加した。

## Planの正確なSource Tickをfitリージョンへ渡す

Planが返す分数を、数値に変換せずfitリージョンの素材フレーム計算へ渡せる。小数BPMから得た分数と、反復を含む110フレームの素材読み出しを両ホストの試験で照合する。分数の形式と精度上限はAPIリファレンスに記載した。

## 小数BPMとVisitの保存順を検証する

BPMに96.100000000000001と96.1を保存した2つのスコアで、出力フレームに対応する分数のSource Tickが異なることを照合した。VisitのJSON配列を逆順にしても、順序番号が同じなら結果は一致する。WindowsのJavaScript・PythonでProductionを含まないOSTFPを使って検証した。

## 有限Planの出力フレームから元のSource Tickを取得する

テンポ変更とVisitのジャンプを含む有限Planで、出力のサンプル位置を元のSource Tickへ分数で戻すAPIを追加した。48 kHzの試験では、反復直後のフレーム55がSource Tick 1/75に対応する。WindowsのJavaScript・Pythonで境界と110フレームの素材読み出しを照合した。

## 小数のSource Tickをまとめて素材フレームに変換する

fitリージョンの素材位置を、整数と分数のSource Tickを混ぜてまとめて取得できる。リージョンの探索は1回で、結果は入力順の既約分数。WindowsのJavaScript・Pythonで同値の分数、範囲外と検査上限の診断、実際の110フレームの素材読み出しを照合した。

## fitリージョンの素材フレーム位置を分数で取得する

指定したSource Tickに対応する素材フレームを丸めずに読むAPIを追加した。素材フレーム5から62フレームを3 Tickに割り当てた例では、開始から1 Tick後は77/3フレームになる。WindowsのJavaScript・Pythonで両方の音程方針、開始と終端の範囲、対象外の再生方式、参照先と検査予算の診断を照合した。

## 重なったAudio Regionの片方だけをミュートする

同じ検出元トラックでnativeとfitのリージョンを重ね、fitだけをミュートした。nativeは検出器に届き続け、共通のFIRには前のフレームのfit信号が1フレームだけ残る。WindowsのJavaScript・Pythonで110ステレオフレーム、反復、Visit上書き解除、保存とUndoを照合した。

## 検出経路のfit Audio Regionでゲインを保持する

曲の尺に合わせて再生するAudio Regionを、元の曲位置から素材の選択範囲へ割り当てた。再生速度に応じて音程が変わるfollowRateで線形ゲインを適用し、WindowsのJavaScript・Pythonで48 kHzの110フレーム、Visit上書き解除、保存とUndoを照合した。

## 検出ポートへ直結するAudio Regionの線形ゲインを検証する

Audio Regionのゲインを元の曲位置からフレームごとに求め、トラックのFIRエフェクトの入力に適用した。エフェクトの後に同じゲインを適用した場合と信号が異なることを確認した。WindowsのJavaScript・Pythonで48 kHzの110フレーム、反復とリージョン終端、別トラックのVisit上書き解除、保存とUndoを照合した。

## 検出経路にある通常Audio Regionのオートメーションを保持する

別トラックのVisit選択を変更しても、Compに属さないAudio Regionのゲインとミュートが同じ素材とSource Tickに適用される。WindowsのJavaScript・Pythonで48 kHzの110フレームを照合し、反復、リージョン終端、保存とUndoを検証した。

## Sendの有効化と送信元のミュートが同時に起きる場合を検証する

同じSource TickでSendを有効にして送信元をミュートすると、そのSendはミュート解除まで検出用Busへ信号を送らない。別経路からの信号は残る。WindowsのJavaScript・Pythonで48 kHzの110フレーム、Visit上書きの解除、保存とUndoを確認した。

## 連続したVisit内でミュートが効くフレームを照合する

1つの連続区間内にあるミュート点を、48 kHzの直接検出入力とBus経由で照合した。0始まりの24フレーム目でミュートになり、反復を開始する55フレーム目で解除され、79フレーム目で再びミュートになる。WindowsのJavaScript・Pythonで110フレームと保存・Undoを確認した。

## 検出経路のAudio TrackミュートをVisit編集で保持する

Audio Trackがステップ式ミュートに入ると、通常出力とSendから検出用Busへの信号が止まる。検出ポートに直接送る信号は側鎖のミュート設定に従う。WindowsのJavaScript・Pythonで110フレーム、Visitの上書き解除、保存とUndoを照合した。

## 上流Busのミュートと別トラックの検出信号を照合する

検出用Busが自身のミュートを検出信号へ適用しない設定でも、上流Busをミュートするとその経路の信号だけが止まる。別トラックの信号は残り、反復の冒頭で上流Busの信号が戻る。WindowsのJavaScript・Pythonで110フレーム、保存とUndoを照合した。

## 検出用BusのミュートをVisit編集で保持する

ステップ式のミュートを元の曲位置から評価する。Busの出力はミュートに従い、検出信号は `followMute: true` のときに止まる。同じ区間を繰り返すと、冒頭の保存値から再評価する。WindowsのJavaScript・Python参照ホストで110フレーム、保存とUndoを照合した。

## ステレオトラックからモノラルBusへの経路をVisit編集で保持する

ステレオとモノラルのトラックをモノラルの検出用Busへ送った。同じOSTFPで、左右の平均を使う場合と等電力の係数で合成する場合を、WindowsのJavaScript・Pythonで110フレーム照合した。保存とUndoで各トラックのチャンネル数と配線を保持し、ステレオ信号をモノラルの検出ポートへ直接つなぐ経路は拒否した。
