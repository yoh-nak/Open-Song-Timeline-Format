<a id="開発引き継ぎ記録"></a>
# 開発・検証の引き継ぎ記録

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-036.md) [![日本語](../../../images/nav/lang-ja.svg)](PROGRESS-036.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-036.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-036.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../PROGRESS.md)


[五線・小節位置検出 0.1.0-rc.1 プレビュー](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[記録一覧](PROGRESS.md) · 3501–3600

> 開発時の計測記録は原文です。各項目のリンクから各言語の手順と測定条件を確認できます。

## 「かさ」と「かざ」の短い子音

develop 05b217944 の [比較例](../examples/sdk/offline-singing/fricative-z.md) で check_brief_s.py と check_sibilant.py が通過。任意の --brief-s で12.5 msの /s/ が Extended で−26.41→−24.71 dBFS。3音源で母音のPCM、途中再開、歌詞変更後の差分ミックスが一致。基本周波数成分の差を確認、聴感は未評価。次は PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_brief_s.py brief-s-next を基準に後続母音と休符を変えて検証する。

## 音域と /z/ の摩擦音

develop b90a972e2 で [日仏の比較](../examples/sdk/offline-singing/wind-song.md) に任意の --z-balance を追加。check_z_balance.py と check_fricative_z.py が通過。3音源48条件で高域比率の幅が各音源で縮小、区間の音量幅の変化は最大0.11 dB。両方の /z/ 以外のPCM、途中再開、編集後ミックスの一致を確認。聴感は未評価。次は PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_z_balance.py z-register-next を基準に同じ旋律の /s/ と /z/ の区別を検証する。

## 短い /z/ に入る前後の音量

develop 394629e0d の [比較例](../examples/sdk/offline-singing/wind-song.md) で check_wide_z.py が通過。Extended の46.875 msで全体の振れ幅は9.02→7.22 dB。試作でPCM情報を上書きした不具合を修正し、3音源63条件で音程とPCM情報を確認。補正あり15条件で幅が縮小、残り48条件はPCM一致。途中再開と編集後のミックスも一致。聴感未評価。次は PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_wide_z.py brief-z-next を基準に周辺音域で摩擦音と母音の強さを調べる。

## 短い /z/ での音程の飛び

develop ae3eb4c1b の [比較例](../examples/sdk/offline-singing/wind-song.md) で check_wide_z.py が通過。14半音下降で48 msの入りに残っていた7半音の飛びを修正。3音源、着地3音、先行7通りで声帯音源の最大変化は1サンプル0.013半音未満。途中再開も一致。聴感未評価。次は PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_wide_z.py short-z-next で46.875 msの区間全体の音量幅が7.98→9.02 dBになった原因を調べる。

## 下降中の /z/ の音量補正

develop 24a79693f の [比較例](../examples/sdk/offline-singing/wind-song.md) で check_wide_z.py が通過。声帯音と摩擦音を一緒に補い、MIDI 80→62 の Extended で区間の音量幅が11.91→9.38 dB。76→62 では幅は変わらず。音程、摩擦帯域、部分合成、コーラス再利用を確認。聴感未評価。次は PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_wide_z.py wide-z-next を基準に着地音高と先行時間を変える。

## 「musique」の /z/ での広い下降

develop の c494a0e4d で [日仏の比較](../examples/sdk/offline-singing/wind-song.md) に任意の --wide-z-slide を追加。check_wide_z.py と check_fricative_z.py が通過。13〜18半音下降の3音源全18条件で入りの音量段差が縮小。18音節の Extended で先行75 msの声帯音源は MIDI 76→69→62、途中再開と編集後のミックスは再合成と一致。聴感は未評価。次は PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_wide_z.py wide-z-demo を基準に、区間全体で広がった音量幅を抑える。

## 「musique」の高い円唇母音

develop の 96a4b9c9b で [円唇母音の比較](../examples/sdk/offline-singing/wind-song.md) を追加。OSTF 6.0.0 offline-singing/0.2 の continuous.py に任意の --rounded-level を追加。check_rounded_level.py が通過。Extended の「ma」と「mu」の差が8.770から5.140 dBに縮小。2設定各6音高で /y/ と /u/ の倍音構成の距離が補正前の95%超。Compact は /u/ の近似。50 msの対象外動作、--glottal 指定漏れの診断、再開と声部再利用、Extended の差分ミックスを確認。聴感、外部製品、リアルタイムは未評価。次は SDK の Python パスを設定して `python examples/sdk/offline-singing/check_rounded_level.py rounded-demo` を実行し、後続 /z/ への急な音量変化を調べる。

## 日仏の歌詞で長い「ma」から「mu」へ下がる移行

develop の cec7d5fbe で [18音の比較](../examples/sdk/offline-singing/wind-song.md) を追加。OSTF 6.0.0 offline-singing/0.2 の continuous.py で高い /a/ から /m/ への下降をデシベルで補正。check_wind_fall.py、check_falling_nasals.py が通過。2設定で先行15〜160 msの12組すべてで2 msごとの最大音量変化が縮小。途中再開、声部再利用、差分ミックス一致を確認。Extended の比較音声後半でスコアのフレーム175200と189240から30 msずつ測ると「mu」は「ma」より8.77 dB弱い。聴感、外部製品、リアルタイムは未評価。次は SDK の Python パスを設定して `python examples/sdk/offline-singing/check_wind_fall.py wind-fall-demo` を実行し、/u/ との響きの違いを保って /y/ の弱さを改善する。

## 「女 mais ね」の連続する下降

develop の 0f48ceeab で [下降中の鼻音の比較](../examples/sdk/offline-singing/mixed-nasal.md) を追加。OSTF 6.0.0 offline-singing/0.2 の continuous.py で先行する高い /m/ の最低共鳴を下降幅で補正。check_falling_nasals.py、check_bent_closure.py、check_nasal_support.py が通過。下降20組すべてで /m/ 全体の変動幅が縮小。入りは最大0.55 dB、例の後続 /n/ は最大0.05 dB増加。位相、先行2700フレーム、再開、コーラス再利用、カーブ編集後の差分ミックスを確認。聴感、外部製品、リアルタイムは未評価。次は SDK の Python パスを設定して `python examples/sdk/offline-singing/check_falling_nasals.py fall-demo` を実行し、長い歌詞で子音長を変えて /m/ の入りと後続母音を測る。

## ピッチカーブのある短母音と鼻音

develop の 39ecade8c で [「mais ね」の音程移行](../examples/sdk/offline-singing/mixed-nasal.md) を追加。OSTF 6.0.0 offline-singing/0.2 の continuous.py でカーブのある鼻音接続にも音量補正を適用。check_bent_closure.py、check_nasal_curve.py、check_upper_n.py が通過。32組すべてで入りの2 msごとの最大音量変化が縮小。鼻音全体の変動幅は最大0.037 dB増加。水平カーブの有無でPCMが一致。位相から音高を測定し、カーブ編集後の差分ミックスと再合成の一致を確認。聴感、外部製品、リアルタイムは未評価。次は SDK の Python パスを設定して `python examples/sdk/offline-singing/check_bent_closure.py bend-demo` を実行し、前の音節にカーブがある /m/ と /n/ の下降を調べる。

## 高い「ね」の鼻音と母音の音量差

develop の aaf30bc4b で [高音の /n/ の比較](../examples/sdk/offline-singing/mixed-nasal.md) を追加。OSTF 6.0.0 offline-singing/0.2 の continuous.py で鼻音の最低共鳴を補い、母音に移るときに戻す。check_upper_n.py、py_compile、check_brief_closure.py が通過。戻し方の最終調整前に check_nasal_n_support.py も通過。高音20組中19組で鼻音全体の変動幅が縮小。Compact の MIDI 80 の /e/ は0.34 dB増加。位相、先行時刻、途中再開、声部再利用と編集後のミックスを確認。聞き取り、外部製品、リアルタイムは未評価。次は SDK の Python パスを設定して `python examples/sdk/offline-singing/check_upper_n.py upper-demo` を実行し、音程差とピッチカーブのある高音の /n/ を調べる。

## 先行する鼻音と短い母音の音量

develop の b73cead45 で [4言語の比較](../examples/sdk/offline-singing/mixed-nasal.md) を追加。OSTF 6.0.0 offline-singing/0.2 の continuous.py で短母音と /m/、/n/ の相関を考慮。check_brief_closure.py が通過。対象を次の音符の先行子音に絞る前に check_mixed_nasal.py と check_nasal_entry.py も通過。24組中19組が改善し、最大増加0.179 dB。位相、先行2700フレーム、余韻480フレーム、コーラス再利用と差分ミックスを確認。聴感、外部製品、リアルタイムは未評価。次は SDK の Python パスを設定して `python examples/sdk/offline-singing/check_brief_closure.py closure-demo` を実行し、音域を変えて /e/ と開母音から鼻音への移行を調べる。

## 「ou」の響きと次の母音への移行

develop の 658e28ea4 で [異なる音程差を使った比較](../examples/sdk/offline-singing/rounded-line.md) を追加。OSTF 6.0.0 offline-singing/0.2 の continuous.py で短い /u/ の補強の移行時刻を調整。check_back_exit.py、check_back_arrival.py、check_back_step.py が通過。24組中19組で戻りの変動幅が減り、3組は同一、2組は最大0.035 dB増加。中央の倍音構成は全組で /i/ より /u/ に近い。途中再開と差分ミックスの一致を確認。聞き取り、外部製品、リアルタイムは未評価。次は SDK の Python パスを設定して `python examples/sdk/offline-singing/check_back_exit.py exit-demo` を実行し、混在歌詞で子音直前の短母音の響きを比較する。

## 「sí」から「ou」に下がるフレーズ

develop の d8aa35f35 で [先行歌詞を含む比較](../examples/sdk/offline-singing/rounded-line.md) を追加。OSTF 6.0.0 offline-singing/0.2 の continuous.py で1〜2半音下降するときに基音の補強を維持。check_back_arrival.py、check_back_step.py が通過。両設定で短母音補正を明示し、48組中12組の入りが改善、36組は同一。戻りは最大0.420 dB悪化。双方で途中再開と差分ミックスが一致。聴感、外部製品、リアルタイムは未検証。次は SDK の Python パスを設定して `python examples/sdk/offline-singing/check_back_arrival.py arrival-demo` を実行し、前後の音程差が異なるフレーズで戻り際と母音の区別を調べる。

## 短い「ou」で音程が動くときの移行

develop の ef730d2d8 で [比較音声の生成例](../examples/sdk/offline-singing/rounded-line.md) を追加。OSTF 6.0.0 offline-singing/0.2 の continuous.py で /i/ と /u/ の短い音程移行を補う。check_back_step.py、check_back_join.py、check_front_step.py が通過。2設定で計72組の両境界の変動幅合計が縮小。部分合成と全体再合成のミックスは一致。聴感、外部製品、リアルタイムは未評価。次は SDK の Python パスを設定して `python examples/sdk/offline-singing/check_back_step.py back-step-demo` を実行し、片側の揺れが増える例をフレーズ全体で調べる。

## 高い /i/ と /u/ の移行方向と基音

develop の 46dcf7075 で [高音の /i/ と /u/ の比較例](../examples/sdk/offline-singing/rounded-line.md) を追加。OSTF 6.0.0 offline-singing/0.2 の continuous.py backjoin は同音高の基音を移行方向と第2フォルマントに応じて補強する。check_back_join.py と check_rounded_line.py が通過。2音源の88境界中58か所で変動幅が縮小し、30か所は同じ。MIDI 81の /u/ から /i/ で9.843から3.681 dB。中心音程、カーブ・休符・音程差の対照、再開PCM、コーラスと編集後ミックスも確認。聴感、他社エンジン、リアルタイムは未評価。次は PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_back_join.py back-demo を基に音程差のある高音の /i/ と /u/ を測る。

## 短い高音の1〜3半音移行

develop の 54c19a25e で [短い高音の上昇と下降](../examples/sdk/offline-singing/rounded-line.md) を追加。OSTF 6.0.0 offline-singing/0.2 の continuous.py frontslide で高音の /i/ と /y/ の間に最大10 msの移行を補う。check_front_step.py で48フレーズの中心音程と境界の音量、62.5 ms対照、再開PCM、差分ミックスを確認。追加の bypass() は個別に実行し、低音、4半音差、指定ピッチカーブ、休符の対照はPCM一致。聴感、外部エンジン、リアルタイム未評価。次は PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_front_step.py step-demo を基に第2フォルマントが低い /u/ への移行を測る。

## 同音高の短い /i/ と /y/ のつながり

develop の 53148de04 で [高音の母音移行](../examples/sdk/offline-singing/rounded-line.md) を追加。OSTF 6.0.0 offline-singing/0.2 の continuous.py briefjoin でMIDI 73以上の同音高の /i/ と /y/ に基音の補強を引き継ぐ。check_front_join.py で2音源、5音高、2音長、前後の計40条件の変動幅が縮小。MIDI 72 と /u/ の対照、音程、再開PCM、差分ミックスを確認。容量不足で中断した check_rounded_line.py は検証用の重複コーラスをハードリンクでまとめて再実行し通過。聴感、他社エンジン、リアルタイムは未評価。次は PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_front_join.py front-demo の短い母音に音程差を付けて測る。

## 円唇母音の直接合成と短い高音

develop の 87a55d777 で [円唇母音の比較](../examples/sdk/offline-singing/rounded-line.md) を追加。OSTF 6.0.0 offline-singing/0.2 の mixed_entries.py --line compact-wide で /y/ を直接扱い、continuous.py の briefcore で短い高音の基音を早めに補強する。check_rounded_line.py とCLIを実行。25 msの /i y u/ をMIDI 74・76・79で測り、9条件で伸ばした母音との倍音振幅の距離が縮小した。再開PCM、コーラス、編集後ミックスの一致を確認。声調、聴感、他社エンジン、リアルタイム未評価。次は PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_rounded_line.py demo から高音の母音移行で音量と音程を測る。

## シンガー切り替えで同じ母音になる箇所

develop の ae02af6b6 で [8音の切り替え例](../examples/sdk/offline-singing/mixed-entries.md) を追加。OSTF 6.0.0 offline-singing/0.2 の mixed_entries.py --line compact は明示した近似で同音になる別の歌詞に歌い直しを指定する。check_mapped_line.py の切り替え、再開PCM、差分ミックス、追加の短音検証と境界条件を実行。両CLIのコーラスWAVハッシュは一致。check_mixed_entries.py も通過。compact は /y/ を /i/ に近似し、声調、聴感、他社エンジン、リアルタイムは未評価。次は PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_mapped_line.py demo を基に円唇母音を直接扱える音源と比較する。

## 多言語の8音をつなぐ音量

develop の f5037fb55 で [母音をつなぐ比較例](../examples/sdk/offline-singing/vowel-level.md) を追加。OSTF 6.0.0 offline-singing/0.2 の continuous.py で --vowel-level と --syllable-slide 併用時に音程移行中の声量も調整。check_vowel_line.py で7境界の音量の行き戻りの総和は extended で21.34から10.71 dB、compact で15.50から9.02 dB。再開PCM、音程、コーラス再利用と編集後ミックスの一致を確認。mixed.ostf の frame 204000 もメモリ内で再測定。聴感、他社エンジン、リアルタイム未評価。次は PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_vowel_line.py line-demo で compact が同じ母音に変換する箇所の音程を調べる。

## 息から声に移るときの音量

develop の ee8a7c6ec で [再発声の比較例](../examples/sdk/offline-singing/rest-entry.md) を追加。OSTF 6.0.0 offline-singing/0.2 の continuous.py に任意設定 --rest-entry-level を追加。先読みが105 ms増える。check_rest_entry_level.py の15条件と編集後のミックスを検証し、追加の check_curve も個別実行。休符100 ms、MIDI 64 の「ah」の突出は extended で1.553から0.493 dB、compact で0.981から0.512 dB。最初の14 msと70 ms以後は一致。聴感、他社エンジン、リアルタイム未評価。次は PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_rest_entry_level.py level-demo を基に長いフレーズで複数母音を比較する。

## 休符直前の母音波形

develop の 2b4bdb13b で [休符直前の波形](../examples/sdk/offline-singing/short-rest.md) を追加。OSTF 6.0.0 offline-singing/0.2 の continuous.py shortrest2 では母音の残響を休符前の最大3 msでゼロに戻す。check_rest_edge.py の2音源の測定と check_rest_fall.py の check_edit(240) を個別実行。休符あり12条件で終端ゼロ、次の発音と再開PCM、編集後ミックスの一致を確認。日本語4条件はメモリ内で測定。空き容量が約8 MBのため check_short_rest.py 全体のファイル出力は未実行。聴感、外部エンジン、リアルタイム未評価。次は PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_rest_edge.py edge-demo の発声直後の音量を測る。

## 休符前の短い下降音

develop の 86e80b760 で [休符前の下降例](../examples/sdk/offline-singing/reattack-core.md) を追加。OSTF 6.0.0 offline-singing/0.2 の continuous.py repeatcore6 では休符の長さが0から12 msになるにつれて着地の補正を強める。check_rest_fall.py で休符なしの一致と6種類の休符、次の母音のPCM一致を検証。時刻変更時はリード全体、音程変更時は一部を再合成し、コーラスを再利用したミックスが両方とも全曲合成と一致した。check_short_fall.py の声部末尾の測定も再実行。聴感、外部エンジン、リアルタイムは未評価。次は PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_rest_fall.py rest-demo の短い休符で減衰と再発声を測る。

## 短い下降の語尾

develop の bc70d3cd0 で [下降の比較例](../examples/sdk/offline-singing/reattack-core.md) を追加。OSTF 6.0.0 offline-singing/0.2 の continuous.py repeatcore5 は声部末尾の短い下降音で着地後の突出を最大1.5 dB抑える。check_short_fall.py で7半音下降する87.5 msの母音の突出が extended で1.070から0.333 dB、compact で1.109から0.476 dBに減少。開始6 msと減衰、差分合成、コーラス再利用と全曲ミックスの一致を確認。聴感、外部エンジン、リアルタイムは未評価。次は PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_short_fall.py fall-demo と休符前の同じ母音を比較する。

## 片側だけ音程が動く三音節

develop の d9b420039 で [片側の移行例](../examples/sdk/offline-singing/reattack-core.md) を追加。OSTF 6.0.0 の offline-singing/0.2 参照例 continuous.py の repeatcore4 で片側が同音の場合にも中央3分の1を確保。check_single_slide.py の8条件で中央付近の最大偏差が85から25セントに減少。check_reattack_core.py で両側移行の2シンガーの差分合成とミックスも確認。聴感、外部エンジン、リアルタイムは未評価。次は PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_single_slide.py slide-demo で生成する例の音量変化を測る。

## 同音で歌い直す三音節

develop の 41e3c8df4 で [同音の比較例](../examples/sdk/offline-singing/unison-core.md) を追加。OSTF 6.0.0 の offline-singing/0.2 参照例 continuous.py の repeatcore3 では、歌い直しの両境界を使って母音の移行時間を決める。check_unison_core.py で3音域×3音長を測定し、50 ms と62.5 ms で倍音比の変動幅が半分以下になった。100 ms と compact の対照は PCM 一致。check_reattack_core.py で両シンガーの差分合成とミックス一致を再確認。聴感、外部エンジン、リアルタイムは未評価。次は PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_unison_core.py unison-demo を基に片側だけ音程が変化する場合を測る。

## 三音節の中央母音の響き

develop の bc025cd6e で [中央母音の比較](../examples/sdk/offline-singing/reattack-core.md) を検証。repeatcore2 で /y/ から /i/ への移行を最後の3分の1に制限。音程処理を固定した extended の中央5点で第4・第6倍音比の変動幅は4.37→0.23 dB、RMS変動幅は1.04→0.40 dB。compact の比較WAVは前回と一致。両歌手で二境界の再開と半音編集が全合成と一致。比較3組のRMS差は0.001 dB未満。聴感、母音識別、自動読み付け、外部接続、変換、リアルタイムは未評価。次は PYTHONPATH=sdk/python/src で `python examples/sdk/offline-singing/check_reattack_core.py core-demo` を実行し、母音長と音域を変えて検証する。

## 三音節の中央音

develop の 1d8872b7f で [三音節の比較](../examples/sdk/offline-singing/reattack-core.md) を検証。「sí」「雨」「y」の中央62.5 msの母音を中心から±10 msの5点で測定し、最大偏差は extended 60→10、compact 55→5セント。二境界からの再開と三音目を半音下げた差分合成が両歌手で全合成と一致。比較WAVのRMS差0.001 dB未満。別途 extended の単一スライド二例はPCM不変。聴感、発音精度、自動読み付け、外部接続、変換、リアルタイムは未評価。次は PYTHONPATH=sdk/python/src で `python examples/sdk/offline-singing/check_reattack_core.py core-demo` を実行し、中央音の音量と母音の違いを比較する。

## 短い狭母音での再発音

develop の 76dc0a8a4 で [短い音節の比較](../examples/sdk/offline-singing/brief-reattack.md) を検証。5言語のIPA付きスコアで75 msの「sí」と62.5 msの「雨」を接続。境界は両歌手とも7130セント。音量の谷は extended 9.25 dB、compact 11.30 dB。二境界の再開と次音の半音編集は両歌手とも全合成に一致。比較WAVのRMS差0.001 dB未満。別途 extended の47、48、95、96、120 tickを検査。聴感、発音精度、自動読み付け、外部接続、変換、リアルタイムは未評価。次は PYTHONPATH=sdk/python/src で `python examples/sdk/offline-singing/check_brief_reattack.py brief-demo` を実行し、三音節で連続する再発音を検証する。

## シンガー切り替えと異なる狭母音の再発音

develop の 8cf42b97e で [歌手と狭母音](../examples/sdk/offline-singing/close-reattack.md) を検証。5言語のIPA付きスコア「sí」→「雨」で extended は /i/→/y/、compact は /i/→/i/。完全5度上昇で音程7点が一致、下降で最大10セント差。両歌手の上下4条件で再開PCMと状態が一致。比較4組のRMS差は0.001 dB未満。別途下降で同一単位、独自名前空間、compact の無変化を確認。聴感、発音精度、自動読み付け、外部接続、変換、リアルタイムは未評価。次は PYTHONPATH=sdk/python/src で `python examples/sdk/offline-singing/check_close_reattack.py singer-demo` を実行し、混在言語の短い音節をメモリ上で検証する。

## 音程移動後の母音の音量

develop の c66b2bdcd で [スライド後の音量](../examples/sdk/offline-singing/slide-landing.md) を検証。compact の「sí」→「雨」で20〜80 msの最大RMSと安定部の差はオクターブ下降1.856→0.707 dB、上昇0.957→0.686 dB。各7点の音程（10セント刻み）と途中再開のPCMが一致。上下の完全5度は波形不変。比較WAVのRMS差は0.001 dB未満。聴感、発音精度、他の歌手、外部接続、変換、リアルタイムは未評価。次は PYTHONPATH=sdk/python/src で `python examples/sdk/offline-singing/check_slide_landing.py landing-demo` を再現し、/y/ を直接扱う場合と /i/ に近似する場合の差をメモリ上で比較する。

## 広い音程移動と再発音

develop の bbbecf90a で [完全5度とオクターブ](../examples/sdk/offline-singing/wide-reentry.md) を検証。compact の「sí」→「雨」でスライドを72、96 msに延長。境目前後12 msの音程差は完全5度上行490→350、下行510→370、オクターブ上行690→460、下行790→420セント。4条件で境界再開のPCMと状態が一致。+1、−2、+13半音の波形は従来と一致。比較WAVのRMS差0.001 dB未満。聴感、発音精度、他の歌手、外部接続、変換、リアルタイムは未評価。次は PYTHONPATH=sdk/python/src で `python examples/sdk/offline-singing/check_wide_reentry.py wide-demo` を実行し、空き容量に配慮して広い下降時の音量をメモリ上で測る。

## 音程の異なる音節の再発音

develop の 6b7796d35 で [上下半音の比較](../examples/sdk/offline-singing/reattack-slide-support.md) を検証。compact の「sí」→「雨」で48 msのスライドを指定。基音の落ち込みは下降30.69→9.03 dB、上昇29.99→8.60 dB。両方向の境界再開、下降から上昇への主声差分と下声再利用は全合成と一致。比較WAVのRMS差0.001 dB未満。聴感、発音精度、他の音程幅、外部接続、変換、リアルタイムは未評価。次は PYTHONPATH=sdk/python/src で `python examples/sdk/offline-singing/check_reattack_slide_support.py slide-demo` を再現し、空き容量が約5 MBのため広い音程幅の測定にはメモリ上の合成を使う。

## 同じ母音に近似した音節の区切り

develop の b253a9650 で [混在言語の比較](../examples/sdk/offline-singing/reattack-support.md) を検証。5言語のIPA付きスコアで extended と compact を切り替え、歌詞とPCM配置を維持。compact の「sí」→「雨」で基音の落ち込みは30.18→8.31 dB。後続音節の冒頭240 msの最大偏差0.43セント。三境界の再開、半音編集の主声差分と下声再利用は全合成と一致。比較3組のRMS差0.001 dB未満。聴感、発音の正確さ、自動読み付け、外部接続、変換、リアルタイムは未評価。次は PYTHONPATH=sdk/python/src で `python examples/sdk/offline-singing/check_reattack_support.py mapped-demo` を実行し、音程が違う音節で明示的なしゃくりを指定した場合を測る。

## 短い保持音から曲線への移行

develop の c6492ab39 で [短い保持音](../examples/sdk/offline-singing/curve-vibrato-exit.md) を検証。日本語「み」の250 ms区間で compact と extended の最大偏差は10.07、10.15セント、240 ms地点は0.45、0.49セント。比較WAVのRMS差は0.001 dB未満。100＋150 ms分割と途中再開の波形が一致。末尾編集では主声全体を再合成、下声を再利用して全合成と一致。別途 compact で140 msの無変化、599/600/601 msの先頭480 ms一致、設定不足の拒否を確認。聴感、他言語、外部接続、変換、リアルタイムは未検証。次は PYTHONPATH=sdk/python/src で `python examples/sdk/offline-singing/check_curve_vibrato_exit.py exit-demo` を実行し、混在言語の歌唱でビブラート前後の発音を検証する。

## 曲線から自動ビブラートへの移行

develop の 7509dfc21 で [曲線後のビブラート](../examples/sdk/offline-singing/curve-vibrato-entry.md) を検証。「み」の曲線なし区間の最初の240 msで compact と extended の最大偏差は21.79、21.86セント。前後の曲線を各2点で測定。二境界からの再開、明示的な0セント曲線による揺れの抑制、再発音と1セント不一致での待ち時間のリセットを確認。中央の曲線追加は主声全体を再合成。別途 extended の最終点を50セント下げた場合は差分合成と全合成が一致。比較WAVのRMS差は0.001 dB未満。聴感、他言語、外部接続、変換、リアルタイムは未評価。次は PYTHONPATH=sdk/python/src で `python examples/sdk/offline-singing/check_curve_vibrato_entry.py vibrato-demo` を実行し、短い保持音から曲線に戻る際の揺れを調べる。

## ピッチカーブと保持音の強弱

develop の 043419f3f で [曲線付き保持音](../examples/sdk/offline-singing/curve-swell.md) を検証。120→60 BPM の「み」で compact と extended とも一本と三本の曲線の主声PCM、二境界からの再開、末音編集の差分合成と全合成が一致。5セント刻みの8点で指定音程に一致し、編集点の前後50 msは7805→7905セント。比較WAVのRMS差は0.001 dB未満。必須設定の欠落を拒否。聴感、他言語、外部接続、変換、リアルタイムは未評価。次は PYTHONPATH=sdk/python/src で `python examples/sdk/offline-singing/check_curve_swell.py curve-demo` を実行し、曲線なしの音との接続を比較する。

## 保持音の強弱と声門閉鎖

develop の 73cc626df で [保持音の比較](../examples/sdk/offline-singing/swell-voice.md) を検証。120→60 BPM の「み」で compact と extended とも一音と三音のPCM、二境界からの再開、末音編集の差分合成と全合成が一致。母音中央の倍音比は固定時より3.69、2.60 dB上昇。計10窓で推定音程差0.30セント未満。比較WAVのRMS差0.001 dB未満。必要な設定の欠落を拒否。聴感、他言語、外部接続、変換、リアルタイムは未評価。次は PYTHONPATH=sdk/python/src で `python examples/sdk/offline-singing/check_swell_voice.py swell-demo` を再現し、明示的なピッチカーブ付き保持音を調べる。

## 弱声の倍音

develop の 0b97c2a72 で [弱声の二声比較](../examples/sdk/offline-singing/soft-voice.md) を検証。日本語とスペイン語の母音24区間で設定0、0.5、1の順に第5〜12倍音と第1〜4倍音のパワー比が低下。最大設定時の平均変化は主声−6.21、下声−5.78 dB、推定音程差は最大0.24セント未満。範囲外、NaN、声門処理なしの非ゼロ値を拒否。設定変更時の再合成、主声編集時の差分・全合成一致、比較WAVの音量を確認。聴感、外部接続、変換、リアルタイムは未評価。次は PYTHONPATH=sdk/python/src で `python examples/sdk/offline-singing/check_soft_voice.py soft-demo` を再現し、保持音の途中で強弱を変える。

## 弱声時の吸気音量

develop の 78b1afa86 で [弱声の三声比較](../examples/sdk/offline-singing/inhale-level.md) を検証。ホストで18 dB下げると主声の母音平均は−34.90 dBFS、吸気は固定時−40.00、追従時−56.90 dBFS。通常音量の吸気、子音、無音、主声の後半だけの変更、逆順を検査。比較WAVのRMS差は0.001 dB未満。聴感、発声の力加減、外部接続、変換、リアルタイムは未評価。次は PYTHONPATH=sdk/python/src で `python examples/sdk/offline-singing/check_inhale_level.py quiet-demo` を再現し、同一音量で弱声時の母音の倍音を比較する。

## 三声の吸気と子音保護

develop の ffa4bfc0e で [三声の比較例](../examples/sdk/offline-singing/chorus-inhale.md) を検証。48 kHz で主声と中声の吸気の重なりは8064から2208フレームに減少。子音区間、声部の逆順、従来の二声出力は各比較で一致。中声の入りを15 ms遅らせた場合は下声の吸気を157800から再生成し、全合成と一致。各吸気のPCMハッシュを照合。聴感、外部接続、変換、リアルタイムは未評価。次は PYTHONPATH=sdk/python/src で `python examples/sdk/offline-singing/check_chorus_inhale.py chorus-demo` を再現し、弱声時の吸気音量を比較する。

## develop ee9e9f5c8 · 交互の息継ぎ

[二声の比較](../examples/sdk/offline-singing/staggered-inhale.md)で --protect-voices を検証。下声の吸気と主声の /kʲ/ の重なり35 msを解消。主声の発音時刻を25 ms遅らせた際、主声は全体合成、下声の原音は再利用。下声の吸気位置を再計算し、全体合成との一致を確認。単独コマンドと従来の単声出力を再現。聴感と三声以上は未評価。次は PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_staggered_inhale.py relay-demo を基に三声の子音の重なりを検証する。

## develop bd89d8864 · 吸気音の別トラック

[ホストの試聴例](../examples/sdk/offline-singing/inhale-preview.md)で無音区間の両端を音素IDで指定し、吸気用の合成ノイズを独立WAVとJSONに出力。48 kHz二声で120 msの休符は拒否。160、250、500 msで測定し、250 msの休符では193、194 msの吸気を生成。既存音、音素の介在、未対応音素を拒否し、原音保護、CLI再現性、カーブ差分編集後の一致を確認。聴感は未評価。次は PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_inhale_preview.py inhale-demo を基に他声部が歌い続ける間の息継ぎを検証。

## develop 74c725dc3 · 音程の折り返しと息継ぎ

[試聴例](../examples/sdk/offline-singing/bend-turn.md)で bentsustain2 を検証。日西混在の /o/ が±30セントから戻り、吐息は末尾60 ms以内、250 msの休符は無音。折り返しを255〜257ティックに移したときの補正量の差は0.001 dB未満。再開4件と差分ミックスは全体合成に一致。前回のスコアとWAV 3本を再現。吸気音の生成と聴感評価は未実施。次は PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_bend_turn.py reprise-demo を基に休符長ごとの吐息を比較する。

## develop 2312997bb · 語尾の上行と下行

[試聴例](../examples/sdk/offline-singing/bent-sustain.md)で --bent-sustain を検証。日西混在の語尾 /o/ で主声が半音上行、下声が半音下行。出だしと持続部の差は主声1.504→0.745 dB、下声1.663→0.766 dB。全50,400フレームの声帯音源を指定音高と照合。80 ms以降は不変。途中再開4件とカーブ差分編集は全体合成に一致。聴感は未評価。次は PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_bent_sustain.py ending-demo を基に折り返しと息継ぎを伴う持続母音を検証。

## develop 4cd1430bf · きみと、pasito a paso

[混在歌詞とピッチカーブ](../examples/sdk/offline-singing/pasito.md)で --bent-air-level を検証。48 kHz、最初の pa で120→100 BPM。6カーブ計46,320フレームをシンガー交換前後で照合し、声帯音源の音程誤差は0.001セント未満。母音5件の突出を軽減し1件は不変。再開6件とカーブのみの差分編集が全体合成に一致。主声・二声の比較WAVを再現。聴感は未評価。次は PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_pasito.py pasito-demo を基に持続母音で上行・下行するカーブを検証。

## develop 30f6c68e3 · きみとちいさなほし

[試聴例](../examples/sdk/offline-singing/little-star.md)で --short-air-level を検証。二声18音、120→100 BPM。「と・さ・ほ」の母音6件で前半と持続部の差は0.713〜0.788 dB。「ちい」の音程移行は主声−300、下声−400セント。再開6件と主声の差分ミックスは全体合成に一致。CLIでスコアと比較WAV 2本の同一バイトを確認。聴感は未評価。次は PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_little_star.py stars-demo を基にピッチカーブと混在言語の境界を検証する。

## develop 47cabf07d · 「き・ち・し」の長短と語尾

[試聴例](../examples/sdk/offline-singing/ki-chi-shi.md)で palatalilevel2 を検証。48 kHz、二声の固定音高で10音の母音前半と持続部の差は0.607〜0.652 dB、短い語尾2音は不変。母音開始からの再開12件と主声編集後の差分ミックスは全体合成に一致。前回の /çi/ 比較音声も再現。聴感は未評価。次は PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_ki_chi_shi.py ki-demo を基に音程変化のある歌詞で検証。

## develop 6989281ca · 「ひ」の出だし

[試聴例](../examples/sdk/offline-singing/palatal-i-level.md)で --palatal-i-level を検証。別スコアに /çi/ を明記し、元の /hi/ は保持。48 kHz、120→100→80 BPMの二声で下声の母音前半と持続部の差は1.882から0.639 dBに縮小し、主声は不変。部分合成8音高、再開2件、下声編集後の差分ミックス、全体版WAVの再生成を確認。聴感は未評価。次は PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_palatal_i_level.py sky-demo を基に他の口蓋音後の短い /i/ を調べる。

## develop 1b605ef08 · 二行の歌唱と短い「み」

[二行の歌唱例](../examples/sdk/offline-singing/phrase-v1.md)で --phrase-v1 と mirecovery2 を検証。日西混在、異なるシンガーの二声、120→100→80 BPM。28音の母音周期から測った最大誤差は0.227セント。途中再開6件と主声の差分ミックスは全体合成に一致。1行目の下声の /mi/ の音量上昇は比較元より0.186 dB増加。前回のスコアとWAV 3本を同一バイトで再生成。聴感は未評価。次は PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_phrase_v1.py phrase-demo を基に異なる子音を含む別の旋律を検証する。

## develop d53a0239d · 「み」と主声の切替

[比較試聴例](../examples/sdk/offline-singing/mi-recovery.md)で --mi-recovery を検証。日西混在、48 kHz、120→80 BPMの /mi/ 4件で鼻音内の音量上昇が0.88〜1.47 dB縮小。母音PCMと途中再開が一致。主声をcompactからextendedに切り替えて下声を再利用し、全体合成との一致を確認。CLIでWAV 3本とスコアを同一バイトで再生成。聴感は未評価。次は PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_mi_recovery.py mi-demo を基に長い歌唱で各調整の組み合わせを検証する。

## develop 69dbb369c · 言語とテンポの切替時の /me/

[比較試聴例](../examples/sdk/offline-singing/me-recovery.md)で --me-recovery を検証。「なみのね、me mece」の最初の /m/ 内で120から80 BPMに変更。二声×2設定の8件で子音開始10〜20 msから40〜50 msの実効値上昇が0.82〜1.54 dB縮小。母音PCMは不変。途中再開8件とcompactの差分ミックスは全体合成に一致。聴感は未評価。次は PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_me_recovery.py me-demo を基に短い休符後の /mi/ とシンガー切替を検証。

## develop 93da419a8 · 休符後の音程移行

[--rest-nasal-slide の比較試聴](../examples/sdk/offline-singing/rest-nasal-slide.md)で /na/ の上行と下行を合成。2設定×二声×7音の母音安定部でPCM推定誤差0.1セント未満。8か所の再開とcompactの差分ミックスが全体合成に一致。別途、主声のカーブ指定とフレーズ境界で補正が無効になることを確認。聴感と /m/ は未検証。次は PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_rest_nasal_slide.py rest-na-demo を基に言語・テンポ変更を伴う /m/ を調べる。

## develop 386daf953 · 短い休符の後の「な」

[naattack2](../examples/sdk/offline-singing/na-attack.md) の補正開始を休符80 msから40 msに変更。125 BPM、48 kHzで2設定×二声×7音を測定。休符80 msと90 msの母音・鼻音の音量差の変動は約0.4 dBから0.09 dB未満に縮小。母音PCMと途中再開8件が一致。前回の二行の測定値も再現。聴感は未評価。次は PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_short_na.py short-na-demo を基に音程の異なる再発声を調べる。

## develop edc6deb3a · 「な」の歌い出し

[比較試聴例](../examples/sdk/offline-singing/na-attack.md)の --na-attack で曲頭と240 ms休符後の /n/ を調整。日西混在2行で /a/ と /n/ のRMS差は8件で −0.164〜0.491 dB から 1.895〜2.528 dB に変化。対象外PCM、途中再開4件、差分合成が一致。聴感は未評価。次は PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_na_attack.py na-demo を基に短い休符と子音を検証。

## develop 1c7e34e1e · 二行の歌い終わり

[OSTF 6.0.0 の比較試聴例](../examples/sdk/offline-singing/wave-lines.md)で continuous.py の任意指定 --s-sustain を検証。日西混在の二声、2設定、48 kHzで語尾8件の母音前半と持続部の実効値差は 1.150–2.064 dB から 0.692–0.858 dB に縮小。途中再開8件と差分ミックスは全体合成に一致し、比較用WAV 4本の再生成も一致。聴感は未評価。次は PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_wave_lines.py lines-demo で240 ms休符後の発声を比較する。

## 2026-12-19 · 言語の切り替わりと短い休符

develop の 8ed199ab4 で OSTF 6.0.0 / offline-singing/0.2 の[日西混在の比較例](../examples/sdk/offline-singing/bilingual-gaps.md)を追加。PYTHONPATH=sdk/python/src で `python examples/sdk/offline-singing/check_bilingual_gaps.py gap-demo`。2声部と2プロファイルで休符0、2.5、10、20、40、80ミリ秒を測定。10ミリ秒の休符で直前10ミリ秒のRMSは2.75〜5.20 dB増加し、休符の無音と後続子音は不変。別フレーズ、カーブ、位相、16か所の再開、4本のWAV再現、引数とリンクを確認。聴感、他言語、外部製品、変換、リアルタイムは未検証。次はより長い混在言語のフレーズで連続する単語と区切りを比較する。

## 2026-12-19 · 休符を挟む「させ」の摩擦音

develop の 586c0097e で OSTF 6.0.0 / offline-singing/0.2 の[摩擦音の比較例](../examples/sdk/offline-singing/repeated-s.md)を追加。PYTHONPATH=sdk/python/src で `python examples/sdk/offline-singing/check_repeated_s.py repeated-demo`。既存の --friction-clock で波形の反復が解消し、--s-flow で中央部の5ミリ秒RMSの最大変動幅が主声1.76→1.31 dB、下声1.90→1.67 dBに縮小。2プロファイル、休符、短音、16か所の再開、8本のWAV再現、引数とリンクを確認。聴感、他言語、外部製品、変換、リアルタイムは未検証。次は短い隙間を含む混在言語のフレーズを検証する。

## 2026-12-19 · /s/ 直後の母音の立ち上がり

develop の 00d0c4645 で OSTF 6.0.0 / offline-singing/0.2 の[母音の比較例](../examples/sdk/offline-singing/s-onset-level.md)を追加。PYTHONPATH=sdk/python/src で `python examples/sdk/offline-singing/check_s_onset_level.py onset-demo`。日西混在スコアの2声部と2プロファイルで /s/ のPCMと冒頭ピークを維持し、4か所の再開、編集後の差分と全体合成、6本のWAV再現、従来の出力、引数とリンクを確認。5母音・4音高のエンジン試験では40条件中39条件で段差が縮小し1条件は不変。聴感、他言語、外部製品、変換、リアルタイムは未検証。次はフレーズ中と休符後で /s/ が繰り返される場合を確認する。

## 2026-12-19 · 日西混在の「なみのね、me mece」

develop の 8184902dc で OSTF 6.0.0 / offline-singing/0.2 の[混在言語の比較例](../examples/sdk/offline-singing/wave-release.md)を追加。PYTHONPATH=sdk/python/src で `python examples/sdk/offline-singing/check_wave_release.py wave-demo`。2プロファイルと2声部で12か所の再開、主声切り替え、下声再利用、差分と全体合成の一致、4つのWAV再現、引数とリンクを確認。48条件で隣接周期の段差は縮小したが、下声「ね」の5ミリ秒窓では増加。後続 /se/ 以降の16ビットPCM差は最大3。聴感、他言語、外部製品、変換、リアルタイムは未検証。次は /s/ の明瞭さを保ちながら /e/ の立ち上がりを調べる。

## 2026-12-19 · 低声部の「に」を声帯振動の周期で比較

develop の 409d955fd で OSTF 6.0.0 / offline-singing/0.2 の[低音の試聴例](../examples/sdk/offline-singing/low-ni.md)を追加。PYTHONPATH=sdk/python/src で `python examples/sdk/offline-singing/check_low_ni.py low-demo`。5音、2プロファイル、4位相で隣接周期の最大音量差は縮小したが、E3の固定5ミリ秒窓では約0.030/0.035 dB増加した。C3とC4、短音、カーブ、E3再開、WAV再現、check_linked_nasals.py の回帰、引数とリンクを確認。日本語の例のみ。聴感、他言語、外部製品、変換、リアルタイムは未検証。次は複数の母音を含む混在言語フレーズで位相と発音を検証する。

## 2026-12-19 · 連続する「み」「に」の上行と下行

develop の 148f5d757 で OSTF 6.0.0 / offline-singing/0.2 の[二声の鼻音比較](../examples/sdk/offline-singing/linked-nasals.md)を追加。PYTHONPATH=sdk/python/src で `python examples/sdk/offline-singing/check_linked_nasals.py linked-demo`。120→100 BPM、2プロファイル、2声部で位相、8か所の再開、37.5ミリ秒の鼻音と25セントのカーブ、4つの比較WAVの再現、引数とリンクを確認。最大音量差は6条件で縮小、C5の2条件は不変。日本語の例のみ。聴感、他言語、外部製品、変換、リアルタイムは未検証。次は下行E3で差が0.02 dB未満だった箇所を声帯振動の周期に合わせて測る。

## 2026-12-19 · 「み」の鼻音と声帯振動

develop の 665944c54 で OSTF 6.0.0 / offline-singing/0.2 の[鼻音の比較例](../examples/sdk/offline-singing/mi-opening.md)を追加。PYTHONPATH=sdk/python/src で `python examples/sdk/offline-singing/check_mi_opening.py mi-demo`。G4で出力の周期推定差39.06セントを再現し、声帯振動は一定と確認。鼻音を補強した処理に対して、隣接5ミリ秒の最大音量差は14条件で縮小、1条件は不変、1条件は約0.005 dB増加。2プロファイルの母音からの再開、短い鼻音と「ま」の対照、比較WAV再現、引数とリンクを確認。聴感、他言語、外部製品、変換、リアルタイムは未検証。次は連続歌唱の /m/ と /n/ から /i/ への移行をメモリ上で比較する。

## 2026-12-19 · テンポ変更をまたぐ再発音

develop の 181d288ce で OSTF 6.0.0 / offline-singing/0.2 の[二声の比較例](../examples/sdk/offline-singing/even-hold.md)を追加。PYTHONPATH=sdk/python/src で `python examples/sdk/offline-singing/check_even_hold.py even-demo`。120→60 BPM、主声9音と下声2音、2プロファイルで全16か所の途中再開、4つのWAVの再現、引数とリンクを確認。主声の再発音の強さの幅は4.13 dBから0.14/0.13 dBに縮小。日本語「み」のみ。聴感、他言語、外部製品、変換、リアルタイムは未検証。次は変更前からある鼻音の推定差最大39.06セントを声帯振動の位相と照合する。空き容量が少ないため中間音声はメモリ上で扱う。

## 2026-12-19 · 短い母音の再発音

develop の f1cca8c02 で OSTF 6.0.0 / offline-singing/0.2 の[短音の試聴例](../examples/sdk/offline-singing/short-hold.md)を追加。PYTHONPATH=sdk/python/src で `python examples/sdk/offline-singing/check_short_hold.py short-demo`。日本語「み」G4の主声、2プロファイル、6種類の音長で測定。99.48ミリ秒と100ミリ秒の境界直後の音量差は0.018 dB未満。75ミリ秒の両境界からの再開、従来の長音PCMと状態、比較WAVの再現、引数とリンクを確認。中間音声はメモリで処理。聴感、他言語、外部製品、変換、リアルタイムは未検証。次はテンポ変更をまたいで長さが交互に変わる短音を調べる。

## 2026-12-19 · 同一歌詞の軽い再発音

develop の 1d4fc718d で OSTF 6.0.0 / offline-singing/0.2 の[再発音例](../examples/sdk/offline-singing/hold-attack.md)を追加。examples/sdk/offline-singing/check_hold_attack.py の prepare と verify、check_reattack.py、引数の競合、リンクを確認。初回の容量不足後、重複出力を整理して再試験した。日西混在の主声で音高推定差は最大2.04セント。振動位相は完全一致し、境界からの再開と差分編集も全体合成に一致した。聴感、外部製品、変換、リアルタイムは未検証。次は中間WAVを減らし、短いノートで検証する。再現は空き容量のある出力先で PYTHONPATH=sdk/python/src を設定し `python examples/sdk/offline-singing/check_hold_attack.py attack-demo`。

## 2026-12-19 · 伸ばし音の分割位置が異なる二声

develop の 445b4b950 で OSTF 6.0.0 / offline-singing/0.2 の[試聴例](../examples/sdk/offline-singing/phrase-holds.md)を更新。examples/sdk/offline-singing/check_phrase_holds.py を新規出力先で2回実行し、両プロファイルの比較WAVが再現した。先行子音、テンポ変更、再発音指定の除外、下声末尾の差分合成、単音版の再検証、ガイドのリンクを確認。音高推定の最大変化は境界前後で8.32セント/10 ms。聴感、外部製品、変換、リアルタイムは未検証。次は PYTHONPATH=sdk/python/src で `python examples/sdk/offline-singing/check_phrase_holds.py hold-demo` を基準に同じ位置で歌い直した実音と比較する。

[フレーズ内のユニゾン](../examples/sdk/offline-singing/phrase-unison.md) を develop ba5d00257 で検証。日西混在の「み」「no」でテンポ変更をまたぐ二声の音量差が主声2設定で縮小。「no」の下声をF4からD4に変更後、差分と全体の出力が一致。先行子音と語尾、オクターブを保護。未試聴。次は PYTHONPATH に sdk/python/src を設定し python examples/sdk/offline-singing/check_phrase_unison.py phrase-demo を実行後、フレーズ内で複数ノートにまたがる母音を検証する。

[ユニゾンの候補比較](../examples/sdk/offline-singing/unison-mix.md) を develop 3f4941053 で検証。15条件のうち従来2方式の良いほうより音量差が0.1 dB超縮小したのは3条件。C4の mi の最大帯域偏差は位相先行より0.159 dB増えた。試聴用12組を出力、聴感は未評価。次は既存の vowel-demo と PYTHONPATH=sdk/python/src で python examples/sdk/offline-singing/check_unison_mix.py vowel-demo joint-demo を実行し、日西混在の連続歌唱での適用を検討する。

[持続母音の帯域補正](../examples/sdk/offline-singing/balanced-hold.md) を develop a2978cd41 で検証。前回見送った4条件の音量差が縮小。E5の mo は補正量を半分にして8.41→6.26 dB。主声の最終音をF♯5に変更すると補正が外れ、差分と全体の出力が一致。未試聴。次は PYTHONPATH に sdk/python/src を設定し python examples/sdk/offline-singing/check_balanced_hold.py hold-demo を実行後、位相と帯域補正の組み合わせを音域別に比較する。

[ユニゾンの5母音と3音域](../examples/sdk/offline-singing/unison-vowels.md) を develop c8a4e7b07 で検証。スペイン語の単音節15条件、位相4候補ずつを合成。3帯域の最大偏差を増やさずに11条件で音量差が縮小。4条件は元の音を維持。再解析結果が一致し、比較WAV24本の音量と長さを確認。連続歌唱と聴感は未評価。次は PYTHONPATH に sdk/python/src を設定し python examples/sdk/offline-singing/check_unison_vowels.py vowel-demo を実行後、E5の mi・mo・mu とG4の ma のうなりを調べる。

[持続ユニゾンの位相選択](../examples/sdk/offline-singing/unison-phase.md) を develop c489b85ff で検証。G4の /i/ でビブラート3設定、位相4候補を比較。下声5.75 Hzでは母音の音量差11.38→4.11 dB、母音試聴補正を加えると2.31 dB。短三度を除外。主声の最終音編集は全体合成と一致。未試聴。次は PYTHONPATH に sdk/python/src を設定し python examples/sdk/offline-singing/check_unison_phase.py unison-demo を実行後、ほかの母音と音域を検証する。

[二声の鼻音の干渉](../examples/sdk/offline-singing/nasal-motion.md) を develop 41efef77b で検証。9半音差の「の」で5 ms窓の最大上昇が5.59→3.25、6.64→4.11 dB。オクターブの「の」と編集後の「ma」は補正を見送り、差分と全体のプレビューが一致。未試聴。次は PYTHONPATH に sdk/python/src を設定し python examples/sdk/offline-singing/check_nasal_motion.py motion-demo を実行後、母音に移った後のうなりを測定する。

[鼻音から母音への移行](../examples/sdk/offline-singing/oral-opening.md) を develop a3222f12c で検証。「の」の主声は5 ms窓の最大上昇が4.15→2.33、3.09→2.12 dB。二声では20 ms窓で低下したが5 ms窓では増えたため選択式。声帯位相、6地点からの再開、スペイン語「ma」の音程編集を照合。未試聴。次は PYTHONPATH に sdk/python/src を設定し python examples/sdk/offline-singing/check_oral_opening.py opening-demo を実行後、音程差ごとに二声の短時間変動を調べる。

[二声の鼻音](../examples/sdk/offline-singing/duet-nasals.md) を develop b70b85247 で検証。日西混在の冒頭 /n/ は最大減衰5.62→2.62 dB。「Mi」の下声を2半音上げ、差分と全体の合成が一致。再生成した8 WAVも一致。未試聴。保存エラー後にガイドを復元。次は PYTHONPATH に sdk/python/src を設定し python examples/sdk/offline-singing/check_duet_nasals.py nasals-demo を実行後、鼻音から母音への音量変化を検証する。

[HPSSの持続音・打楽器成分](../sdk/source-separation/README.md) を Windows x64 の移設済み共有・静的ライブラリで検証。独立Cホストで16 kHzのステレオ2,880,037フレームを44分割し、両出力が一括処理とビット一致。3地点のキャンセル、読取不足、書込拒否を確認。合成打音から持続音側への漏れは−3.69 dB。実録音と他OSは未検証。 develop で次は Linux と macOS の ctest --test-dir build-client -C Release -V を実施する。

[単音歌唱の範囲編集](../sdk/portable-dsp/README.md#pitch-range-v1) を develop の a74088f09 で検証。Windows で編集6件と解析13件が通過。歌手1名の4テイクで平均絶対誤差0.792セント、最大3.489セント。境界8か所で段差の変化はなく、全長と区間外PCMが一致した。聴感と各DAWでの実機確認は未実施。次は複数歌手で境界のブラインド試聴を行う。

[PDF楽譜の確認と修正](../examples/sdk/score-recognition/README.md) を develop で実装。Windows で python examples/sdk/score-recognition/verify.py を実行し、ベクターと模擬スキャンで2小節の7音と1休符、臨時記号、未読・競合の拒否、修正後のCore候補のバイト一致を確認。実機スキャンと外部製エンジンは未検証。次は権利確認済みの実機画像で検証する。

[範囲指定生成の受入試験](../examples/sdk/scoped-generation/README.md) を develop 向けに 0a3cea3c0 で実施。SDK 1.1.26 の TypeScript ビルドと4試験が通過。Python と JavaScript で6種類の選択を各2案照合し、B案を一括適用、Undo で元のバイト列を復元した。3/4 から 6/8 への移行、保持した F、前後の旋律と範囲外の保持を確認。実DAWと全体試験は未実施。次は 5/4 の拍のまとまりを定義し、同じ試験を再実行する。

[二声の破裂音](../examples/sdk/offline-singing/duet-bursts.md) を develop abc5d7ab5 で検証。日本語とスペイン語の /k/・/t/ で主声ごとに6か所中3か所を補正。破裂後5 msの偏差は−1.529〜−0.562 dBから±0.001 dB以内。補正外のPCM、差分と全体の合成、再試行のWAVが一致。未試聴。次は PYTHONPATH に sdk/python/src を設定し python examples/sdk/offline-singing/check_duet_bursts.py bursts-demo を実行後、重なる鼻音の入りを確認する。

[和声が変わる二声](../examples/sdk/offline-singing/harmony-phase.md) を develop 98a71f474 で検証。日西混在の下声16候補を主声ごとに選び、無音の休符で接続。母音の偏差は extended 0.895→0.350 dB、compact 0.715→0.690 dB。残響と開始ずれを拒否。最終音の差分合成と全体合成、再試行の比較WAVが一致。未試聴。次は PYTHONPATH に sdk/python/src を設定し python examples/sdk/offline-singing/check_harmony_phase.py harmony-demo を実行後、二声で先行子音の強さを測定する。

[二声の位相](../examples/sdk/offline-singing/pulse-phase.md) を develop 138ecac4b で検証。日西混在の月の二声で下声の位相を8通り比較。5/8周期で主声2設定のうち大きい方の母音のRMS偏差は3.92→1.16 dB。4地点の再開と最終音編集でPCMと状態が一致。未試聴。次は PYTHONPATH に sdk/python/src を設定し python examples/sdk/offline-singing/check_pulse_phase.py pulse-demo を実行後、和音が変わる区間を比較する。

[ひびき聴く](../examples/sdk/offline-singing/hibiki.md) を develop 0ba543dfe で検証。「び・き・き」の音量差は主旋律4.10→1.29 / 4.75→0.65 dB、下声2.54→0.80 dB。音高12種、9地点の再開と両声の部分編集、従来C5の4例を確認。未試聴。次は PYTHONPATH に sdk/python/src を設定し python examples/sdk/offline-singing/check_hibiki.py hibiki-demo を実行後、長い旋律の抑揚と子音の明瞭さを比較する。

[C5の「び・み」](../examples/sdk/offline-singing/periodic-i.md) を develop 949656743 で検証。2曲で先行子音8種を調べ、compact の「び」は−19.43→−16.08 dBFS、「み」は−23.80→−16.03 dBFS。下声と区間外PCM、12地点の再開、差分合成を確認。未試聴。次は PYTHONPATH に sdk/python/src を設定し python examples/sdk/offline-singing/check_periodic_i.py periodic-demo を実行後、音高が連続して変化する旋律で音節間の強弱を比較する。

[ひびく vida](../examples/sdk/offline-singing/vida.md) を develop bda2a1b4f で検証。主旋律の短い「び」を3.04 / 4.54 dB補い、下声と後続PCMは一致。音高7種、歌手切替、代替母音、9地点の再開と部分編集を確認。未試聴。次は PYTHONPATH に sdk/python/src を設定し python examples/sdk/offline-singing/check_vida.py vida-demo を実行後、compact の MIDI 72 で残る /i/ の弱さを子音別に検証する。

[まなびばで](../examples/sdk/offline-singing/manabi.md) を develop 6f3be1cee で検証。二声の短い母音6箇所で同音高の延長音との倍音分布の距離が減少。音源位相、再開、最終音の部分編集、旧スコアを確認。未試聴。次は PYTHONPATH に sdk/python/src を設定して python examples/sdk/offline-singing/check_manabi.py manabi-demo を実行し、混在言語の短母音でシンガーと音程を変えて検証する。

[「ぶ」の母音](../examples/sdk/offline-singing/b-opening.md) を develop 459227fc5 で検証。/b/ の発音と母音開始22 ms以降を保ち、主旋律の冒頭と持続部の音量差は1.43→0.81 dB、1.56→0.85 dB。子音長4種、3声種の再開と差分編集、旧設定を確認。未試聴。次は PYTHONPATH に sdk/python/src を設定し python examples/sdk/offline-singing/check_b_opening.py opening-demo を実行後、速い有声音節で母音の識別に関わる共鳴を比較する。

[三日月と Mi mano](../examples/sdk/offline-singing/moon.md) を develop 0aa8b6763 で検証。日西の休符後4箇所で主旋律の /m/ と /i/ の差は絶対値0.05〜0.38 dB。シンガー切替、3箇所の発音候補、6地点の再開、最終音の差分編集、比較試聴4組を検証。聴取回答なし。次は PYTHONPATH に sdk/python/src を設定して python examples/sdk/offline-singing/check_moon.py moon-demo を実行し、シンガー切替時の短い有声子音と母音を比較する。

[なみのまに](../examples/sdk/offline-singing/waves.md) を develop 893ab4460 で検証。A4→E4の /m/ 冒頭20 msが2.62 dB上がり、下声のPCMと両声部の音源位相は不変。6地点の再開と最終音の部分編集が全体合成に一致。未試聴。次は PYTHONPATH に sdk/python/src を設定し python examples/sdk/offline-singing/check_waves.py waves-demo を実行後、長めの混在言語の旋律で連続する鼻音と休符後の鼻音を組み合わせて比較する。

[休符後の鼻音](../examples/sdk/offline-singing/nasal-reentry.md) を develop a285ab3ab で検証。62.5 ms休符後の /m/ の音量上昇は主旋律5.48→3.64 dB、下声6.10→4.04 dB。37.5 msへの時刻変更は全体合成、最終音の音高変更は部分合成と下声再利用。未試聴。次は PYTHONPATH に sdk/python/src を指定し python examples/sdk/offline-singing/check_nasal_reentry.py rest-demo を実行し、鼻音が連続する旋律と比較する。

[語末の強弱](../examples/sdk/offline-singing/tide.md) を develop 8daa09a89 で検証。check_tide.py で二声の語末60〜40 ms前を約2.5 dB減衰。275 msの休符、余韻480フレーム、母音と弾き音での再開、最終音編集の差分と全体の一致を確認。聴感は未評価。次は PYTHONPATH に sdk/python/src を指定し python examples/sdk/offline-singing/check_tide.py tide-demo を実行、短い休符後の再発声を比較する。

[瑠璃いろの mar](../examples/sdk/offline-singing/ruri.md) を develop の 0c8b1a8bb で検証。主旋律にだけ /ɯ/ の第2候補 /u/ を指定。compact で「りい」の音量差2.98→0.08 dB、弾き音の上昇4.96→1.96 dB。切り替え、復元、差分合成を検証。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_ruri.py ruri-demo を実行し、長めの混在言語の旋律で息遣いと強弱を検証。

[歌い出しの弾き音](../examples/sdk/offline-singing/tap-entry.md) を develop の 6b94180c2 で検証。曲頭と休符後の二声で閉鎖前の音量を4.33〜6.99 dB抑え、閉鎖中央と後続母音を保持。先行長20条件、再開8件、最終音の差分合成を検証。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_tap_entry.py entry-demo を実行し、異なる後続母音の歌詞とシンガー切り替えを検証。

[連続する弾き音](../examples/sdk/offline-singing/repeated-taps.md) を develop の f1f4e59bc で検証。120→60 BPM の二声で8か所中3か所に作用。主旋律の3音目直前は2.90→1.32 dB。指定ピッチカーブの対照、途中再開、4音目編集の差分合成と全体合成の一致を確認。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_repeated_taps.py repeated-demo を実行し、先行母音のない最初の弾き音を長さ別に検証。

[弾き音の開放](../examples/sdk/offline-singing/tap-release.md) を develop の e18e85807 で検証。Pira の開放音が後続母音を上回る幅は主旋律2.36→0.84 dB、下声1.49→0.63 dB。10条件中4件に作用。Piro への母音編集で両声部の部分合成、再開状態、ミックスが全体合成と一致。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_tap_release.py tap-demo を実行し、音高の変わる短い連続した弾き音を検証。

[休符前の語尾](../examples/sdk/offline-singing/staggered-preview.md) を develop の bd0326062 で検証。日西混在の二声で発音開始を+25、−30、−37.5 msずらし、90 msの空白前120 msと子音を保持。時刻編集では下声全体、母音編集では両声部の一部を再合成し、全体合成と一致。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_staggered_preview.py staggered-demo を実行し、下声の弾き音の閉鎖と開放を測定。

[子音と語尾の保護](../examples/sdk/offline-singing/vowel-preview.md) を develop の ad9134383 で検証。日西混在の和声とユニゾンで子音と末尾220 ms を保持。母音編集の差分と全体の試聴ミックスが一致。別の G4 の音量変動幅は7.56→4.18 dB。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_vowel_preview.py protected-demo を実行し、声部間でずれる音節と途中の語尾を検証。

[二声の揺れと音量](../examples/sdk/offline-singing/vibrato-duet.md) を develop の 5f37986af で検証。G4 ユニゾンの試聴ミックスで音量変動幅7.56→3.80 dB。下声5.75 Hzでは11.38→7.64 dB。短3度の測定区間は元ミックスと同一。部分合成と全体合成の試聴ミックスも一致。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_vibrato_duet.py duet-demo を実行し、混在言語の子音と語尾で影響を調べる。

[長母音の揺れ](../examples/sdk/offline-singing/evolving-vibrato.md) を develop の a1a40f944 で検証。G5 の「み」を120→60 BPM で合成し、2設定で揺れ幅31.57〜48.39セント。1音と3音、途中再開、差分ミックスが一致。[低音90条件](../examples/sdk/offline-singing/low-air-flow.md) の最初の2周期の音量差は58件で縮小、17件で拡大、15件で同一。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_evolving_vibrato.py evolving-demo を実行し、二声で揺れと音量を検証。

[低音の発声](../examples/sdk/offline-singing/low-air-flow.md) を develop の 9e0888f9a で検証。実験用 --low-air-flow により下声の最初の公称周期で B3 /ka/ +0.24 dB、G3 /pi/ +0.34 dB。主旋律不変。両声部の部分合成と全体合成が一致。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_low_air_flow.py low-demo を実行し、別母音とシンガーで過大な立ち上がりを調べる。

[母音編集と子音の再合成](../examples/sdk/offline-singing/vowel-context.md) を develop の 64db1e1c7 で検証。部分合成と全体合成の両声部、再開状態、ミックスが一致。旧 F4 /pa/ の状態による4.45 dBの谷は実際の A4 /pu/ では発生せず。75条件中15件で谷が縮小し60件は同一。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_vowel_context.py context-demo を実行し、G3 /pi/ を周期単位で検証。

[息から声への移行](../examples/sdk/offline-singing/air-handoff.md) を develop の 82e4f71f6 で検証。para の主旋律で冒頭の低下が2.885から0.873 dB、2.080から0.660 dB に縮小。下声と /p/ は一致し、二声には元から同じ低下なし。途中再開6か所と差分合成を確認。状態固定の75条件中30条件で低下が縮小、45条件で同一波形。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_air_handoff.py air-demo を実行し、A4 の /pu/ を子音から合成して確かめる。

[/k/ の破裂と息](../examples/sdk/offline-singing/k-burst.md) を develop の 593856baf で検証。Toca の破裂と息の差が3声部で9.83～11.20 dB から7.38～7.82 dB に縮小。開放全体は声部別で0.001 dB 未満の差、二声で約0.20 dB 低下。母音別15条件、再開6か所、差分合成、/t/ の回帰、4組の試聴ページを確認。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_k_burst.py velar-demo を実行し、para の /pa/ の開放から発声までを声部別に調べる。

[短い母音の出だし](../examples/sdk/offline-singing/brief-entry.md) を develop の c785e39f8 で検証。日西の /o/ 各90 ms で冒頭と後続部分の差が1.40～2.11 dB から1.10～1.21 dB に縮小。各声部の2か所の冒頭40 ms 以外は一致。途中再開6か所、差分合成、長い母音の回帰試験、4組の比較ページを確認。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_brief_entry.py brief-demo を実行し、Toca の /k/ の破裂音を調べる。

[A5 の倍音の絶対レベル](../examples/sdk/offline-singing/high-vowel-level.md) を develop の 081814721 で検証。第3倍音が前回より0.96、0.97 dB 上昇し、両設定の音量幅が縮小。compact-wide の最大5 ms 変化は0.31から0.42 dB に増加。前回版の保存音声と2組の比較を照合し、対象外10ミックスの一致を確認。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_high_vowel_level.py high-demo を実行し、日本語からスペイン語に切り替わる音節の強弱と発音時刻を調べる。

[高音の音量と響き](../examples/sdk/offline-singing/high-vowel-level.md) を develop の a47d609fa で検証。G5 と A5 の全6条件で5 ms ごとの最大音量変化が減少。G5 の2設定では音量幅が最大0.14 dB 増加。A5 の2設定では倍音比が約8～10 dB 低下。途中再開18か所、差分合成、12組の比較ページを確認。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_high_vowel_level.py high-demo を実行し、A5 の倍音ごとの絶対レベルを調べる。

[1オクターブの上行](../examples/sdk/offline-singing/rising-carry.md) を develop の 2c6ea3422 で検証。E4 → E5 の移行を48 ms から62.5 ms に延長。3設定で最大音程変化と音量幅が縮小。追加18条件中4条件では音量幅が最大0.27 dB 増加。72 ms 移行、途中再開、差分合成、6組の試聴ページを確認。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_rising_carry.py octave-demo を実行し、G4 → G5 の音量変化を調べる。

[歌声のブラインド試聴](../examples/sdk/offline-singing/blind-turn.md) を develop の 01f0a9848 で検証。3設定×4条件で出だしと下行の PCM 差分が独立。9か所からの再開、差分合成、従来の4組と新規6組の試験が通過。オフラインで再生と回答保存を確認。試聴評価なし。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_blind_turn.py turn-listening を実行し、E4 → E5 の上行速度と響きを調べる。

[「ひゅ」の立ち上がり](../examples/sdk/offline-singing/palatal-rise.md) を develop の a5ec2a0d1 で検証。C4 で母音冒頭の突出が 2.42～2.68 dB から 0.47～0.64 dB に縮小。音域別33条件、適用外12条件、途中再開、下声再利用と差分合成を確認。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_palatal_rise.py opening-demo を実行し、発音と音程移行を組み合わせたブラインド比較に進む。

[ピッチカーブへの連結](../examples/sdk/offline-singing/carry-arrival.md) を develop の ab1b716ec で検証。A4 → E5 → F4 の折り返しで3設定の音量幅が 0.85～1.66 dB に縮小。開始値変更では主旋律全体、後半のノート変更では一部を再合成し、下声を再利用。全体合成と一致。比較音源6本と測定結果の再現を確認。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_carry_arrival.py turn-demo を実行し、/ç/ 直後の母音の立ち上がりを音域別に調べる。

[高音からの下行](../examples/sdk/offline-singing/falling-carry.md) を develop の efcfb1317 で検証。3設定で E5 → F4 の音程変化と音量幅が縮小。追加12条件のうち5条件では音量幅が最大0.094 dB 増加。途中再開、差分合成、下声再利用が一致。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_falling_carry.py fall-demo を実行し、上行から下行に折り返す連結を調べる。

[E5の倍音](../examples/sdk/offline-singing/carry-focus.md) を develop の 7fa86d4ed で検証。check_carry_focus.py が通過。従来の共鳴補正に比べ30条件中10条件で音量の振れ幅が縮小し、20条件で PCM が一致。下声再利用、途中再開、差分ミックスを確認。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_carry_focus.py focus-demo を実行し、高音から中音域に下がる長母音のつながりを調べる。

[C5への上行](../examples/sdk/offline-singing/deep-carry.md) を develop の bb14d1581 で検証。check_deep_carry.py が通過。30組中7組の RMS の振れ幅が縮小、23組は PCM 不変。音程推定差は生波形で最大 21.53 セント、音量正規化後 0.299 セント。ゼロ交差と再開結果が一致。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_deep_carry.py high-demo を実行し、A4 → E5 の倍音と音量変化を調べる。

[高い長母音](../examples/sdk/offline-singing/upper-carry.md) を develop の 9fcf031cf で検証。check_upper_carry.py が通過。30組中21組で RMS の振れ幅が縮小、9組は PCM 不変。生波形の推定音程差は最大 4.23 セントで当初の目安 3 セントを超過。音量正規化後は最大 0.074 セント、位相とゼロ交差は一致。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_upper_carry.py upper-demo を実行し、F4 → C5 の落ち込みと倍音を調べる。

[日西混在の比較試聴](../examples/sdk/offline-singing/blind-phrase.md) を develop の 7cc41955e で検証。check_blind_phrase.py が通過。匿名4組の元波形と音量、両声部各30音素の時刻、再発音からの再開、差分ミックスの一致を確認。試聴回答は未収集。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_blind_phrase.py ana-demo を実行し、F4 → A4 で主旋律の「う」が 2.23 dB 下がる箇所を調べる。

[「と」の破裂音](../examples/sdk/offline-singing/t-burst.md) を develop の 4d911a845 で検証。check_t_burst.py、check_wind_sustain.py、check_wind_song.py、check_release_bridge.py が通過。「と」の破裂と息の差は二声で 8.71 → 7.23 dB。閉鎖、後続母音、下声、途中再開の PCM が一致。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_t_burst.py burst-demo を実行し、別の混在言語フレーズで累積変更のブラインド比較を準備する。

[「う」から「ひゅ」へ](../examples/sdk/offline-singing/linked-palatal.md) を develop の 74aad2f65 で検証。check_linked_palatal.py、check_wind_sustain.py、check_palatal_flow.py が通過。3種のシンガーで各4種のノイズを測定。二声で対象の15 ms 以外の PCM と再開用の状態が一致。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_linked_palatal.py linked-demo を実行し、続く「と」の閉鎖と破裂を確認する。

[低い長母音](../examples/sdk/offline-singing/low-carry.md) を develop の 51fb38128 で検証。check_low_carry.py と check_wind_sustain.py が通過。下声2か所の RMS の振れ幅が縮小。12組中10組の PCM は不変。両境界での再開と差分ミックスの一致を確認。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_low_carry.py low-demo を実行し、2回目の「ひゅ」の摩擦音を確認する。

[「ひゅう」の長母音](../examples/sdk/offline-singing/wind-sustain.md) を develop の f6127a5ec で検証。wind_song.py wind-held --sustain と check_wind_sustain.py held-ab が通過。主旋律3種、下声再利用、2境界での再開と差分ミックスを確認。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_wind_sustain.py held-ab を実行し、下声の共鳴と音量変化を比較する。

[母音の出だし](../examples/sdk/offline-singing/settle-entry.md) を develop の 0140c3fb9 で検証。check_settle_entry.py、check_wind_song.py、check_wind_breath.py、check_air_level.py が通過。冒頭の主旋律の差は 3.29 → 1.40 dB。二声の再開と差分ミックスが全体合成に一致。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_settle_entry.py entry-demo を実行し、連続する「ひゅう」の音程移行を調べる。

[風の歌の息継ぎ](../examples/sdk/offline-singing/wind-breath.md) を develop の d3bac95f2 で検証。check_wind_breath.py、check_wind_song.py、check_stop_ending.py、check_stop_air.py が通過。休符前後8点再開と差分ミックス一致。Oh の母音開始後20～40 ms は主旋律 +0.83 dB、下声 +0.81 dB。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_wind_breath.py breath-demo を実行し、短い休符後の「か」の母音冒頭を測定。

[語末の気流](../examples/sdk/offline-singing/stop-air.md) を develop の 00a5d6671 で検証。check_stop_air.py、check_stop_ending.py、長さ72条件が通過。二声の /k/ の冒頭10 ms は一致、末尾4 ms は通常6.26 dB、時刻連動7.68 dB減衰。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_stop_air.py air-demo を実行し、日仏フレーズ間の息の回復を確認。

[「musique」の語尾](../examples/sdk/offline-singing/stop-ending.md) を develop の 8121ea6a7 で検証。check_stop_ending.py、check_wind_song.py、check_soft_ending.py、check_breath_release.py が通過。音量合わせ後の二声で /i/ の末尾160 ms が 1.72 dB 減衰。時刻変更は主旋律全体を再合成し、その後の音程編集は差分ミックスが一致。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_stop_ending.py ending-demo を実行し、摩擦音の時刻処理を含めて語末を比較。

[破裂後の気流](../examples/sdk/offline-singing/voiced-stop-clock.md) を develop の 39c27d408 で検証。check_voiced_stop_clock.py と短い子音36条件が通過。冒頭4 ms と母音、再開状態は旧版と一致。反復後半の波形の相関は依然高く未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_wind_song.py wind-demo を実行し、時刻に合わせた摩擦音と全フレーズの強弱を比較。

[「が」の有声閉鎖](../examples/sdk/offline-singing/wind-song.md) を develop の a632107ae で検証。check_wind_song.py、check_velar_g.py、check_voiced_stop_clock.py、check_mora_stop.py が通過。破裂前後の差が 12.49 → 8.37 dB。反復時の波形の相関は上昇。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_voiced_stop_clock.py voiced-demo を実行し、破裂中の周期成分とノイズを分けて測定。

[「ぜ」の強弱](../examples/sdk/offline-singing/wind-song.md) を develop の bb61422bb で検証。check_wind_song.py、check_z_blend.py が通過。20条件で最大上昇幅が縮小し、対象外の PCM と再開状態は旧版と一致。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_wind_song.py wind-demo を実行し、「ぜが」の閉鎖中の有声音を確認。

[風の歌の /z/](../examples/sdk/offline-singing/wind-song.md) を develop の 1cd774005 で検証。下声の推定範囲修正後に check_wind_song.py が通過。check_z_slide.py、check_z_blend.py も通過。8点で最大音程差が縮小、36点再開と差分ミックス一致。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_wind_song.py wind-demo を実行し、下声の「ぜ」の音量上昇を窓位置を変えて確認。

[風の歌の音程移行](../examples/sdk/offline-singing/wind-song.md) を develop の 24c6d6039 で検証。check_wind_song.py、check_nasal_slide.py、check_nasal_curve.py が通過。主旋律3種の /m/ で10 ms ごとの最大音程差は 1.65–1.80 → 0.59–0.73 半音。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_wind_song.py wind-demo を実行し、両言語の /z/ を測定。

[風の歌の鼻音](../examples/sdk/offline-singing/wind-song.md) を develop の 91aaba9ee で検証。check_wind_song.py で主旋律3種の /m/ 入口6点の音量差が縮小。下声再利用、20点再開、差分ミックス一致。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_wind_song.py を実行し、鼻音前後の音程を測定。

[はじき音の強弱](../examples/sdk/offline-singing/tap-level.md) を develop の d46a9f208 で検証。「ひろ」の接触前の上昇は 5.46 → 3.11 dB。24条件、6点再開、差分ミックス一致。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_tap_level.py を実行し、wind_song.py の鼻音入口を測定。

[「ばだが」の反復](../examples/sdk/offline-singing/voiced-stop-clock.md) を develop の 70bbb2194 で検証。check_voiced_stop_clock.py、check_lip_stops.py、check_alveolar_d.py、check_velar_g.py、check_stop_clock.py が通過。破裂直後4 msのRMS差は0.41 dB未満。閉鎖・母音、54条件の境界、再開、差分ミックス一致。「おんがくを」の鼻音からの移行で位相由来の音程5地点が一致。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_voiced_stop_clock.py を実行し、長い歌詞での声の途切れと急な音量変化を測る。

[「ぱたか」の反復](../examples/sdk/offline-singing/stop-clock.md) を develop の 8a75b12f5 で検証。check_stop_clock.py、check_friction_clock.py、check_release_bridge.py、check_affricate_clock.py が通過。破裂と息の測定区間の音量差は0.91 dB未満。54条件で母音直前からPCM一致。再開と差分ミックス一致。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_stop_clock.py を実行し、/b d g/ の破裂と閉鎖区間の声帯振動を調べる。

[「ち」「つ」の反復](../examples/sdk/offline-singing/affricate-clock.md) を develop の 708d6b569 で検証。check_affricate_clock.py、check_friction_clock.py、check_affricate_ts.py、check_affricate_tch.py が通過。破裂・摩擦の反復間相関は絶対値で最大0.306、0.091未満。閉鎖・母音PCM、再開、差分ミックス一致。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_affricate_clock.py を実行し、/p t k/ の反復と息の接続を調べる。

[「し」の反復](../examples/sdk/offline-singing/sh-clock.md) を develop の 32a98ca33 で検証。check_sh_clock.py と check_friction_clock.py が通過。2種の歌声で摩擦音中央20 msの反復間相関は絶対値で最大0.07211。母音と再開データは一致。境界移動で主旋律全体を再合成し、音程編集では差分ミックス一致。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_sh_clock.py を実行し、/t͡ɕ/ と /t͡s/ の閉鎖・破裂・摩擦を調べる。

[子音長と歌い出し](../examples/sdk/offline-singing/fricative-level.md) を develop の 2aac8b21c で検証。check_fricative_level.py が通過。高音24組の最大差は1.07から0.16 dBに縮小。MIDI 69の12組はPCM一致。別位置の上昇音では1.00 dBを保持。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_fricative_level.py を実行し、休符後の /ɕ/ で同じ摩擦音が反復されるかを調べる。

[し と sí](../examples/sdk/offline-singing/shi-entry.md) を develop の 5a8637b2c で検証。check_shi_entry.py と check_fricative_sh.py が通過。子音入れ替え時の母音の冒頭対持続部の差は同じ位置で0.24 dB未満。別位置の上昇音では2.07 dB残った。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_shi_entry.py を実行し、同じ音高の「し」を繰り返して子音長と位置の影響を調べる。

[共鳴と音程変化](../examples/sdk/offline-singing/s-resonance.md) を develop の 0f7ad4165 で検証。check_s_entry.py と check_s_resonance.py が通過。要求の1600フレームで測り直した8カーブは推定偏差±2セント以内。固定音の Compact Wide MIDI 79 は前版より絶対差が0.02 dB増加。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_s_resonance.py を実行し、/ɕi/ と /si/ を比較する。

[摩擦音後の高音](../examples/sdk/offline-singing/s-entry.md) を develop の 0f0635594 で検証。check_s_entry.py と check_sibilant_support.py が通過。72条件で子音PCMが一致。15音×2種の声で冒頭と持続部の平均絶対差は縮小し、Extended の MIDI 78、85 は拡大。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_s_entry.py を実行し、共鳴付近の音量差とピッチ変化を調べる。

[高音の立ち上がり](../examples/sdk/offline-singing/voiced-entry.md) を develop の 69a21ad53 で検証。check_voiced_entry.py の72条件と check_breath_curve.py が通過。主旋律の差分合成と下声再利用で全体再合成と一致。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_voiced_entry.py を実行し、摩擦音後と比較する。

[母音の気流音](../examples/sdk/offline-singing/glottal-air.md) を develop の 1261b8c7d で検証。100 ms休符後の同音反復で、2声種の差分波形の相関が0.950以上から0.170未満に低下。修正前の保存音源から比較WAVを照合。途中再開と差分合成、check_glottal_air.py、check_breath_variation.py、check_long_breath.py が通過。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_glottal_air.py を実行し、音高・休符長・声種を変えて反復時の発声を調べる。

[長いフレーズの強弱](../examples/sdk/offline-singing/long-breath.md) を develop の 87a5e1355 で検証。Extendedの8.75秒の主旋律で、20、125、250 ms休符後の実効値差は−1.82、−1.03、0 dB。6地点の音程差は0.1セント未満。再開・差分合成、check_long_breath.py と check_rest_dynamics.py が通過。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_long_breath.py を実行し、複数声種と連続する短い休符での回復を比較する。

[息継ぎと音程](../examples/sdk/offline-singing/breath-curve.md) を develop の a74ce0171 で検証。次の音のセント値が息の長さを上書きし、正の補正で停止する問題を修正。125 ms休符後の3表記で主旋律PCMが一致。2声種の再開・差分合成、check_breath_curve.py、check_breath_variation.py、check_rounded_bend.py が通過。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_breath_curve.py を実行し、4秒以上歌った後の強弱と回復を測る。

[連続する s](../examples/sdk/offline-singing/s-chain.md) を develop の 4a2fa81c7 で検証。120 → 100 BPMの2声部で計8か所の音量の谷が2.52〜5.78 dB浅くなった。中央の母音編集で両声部が差分合成され、新規合成と一致。check_s_chain.py、check_sibilant.py、check_sibilant_support.py、check_s_balance.py が通過。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_s_chain.py を実行し、長いフレーズの強弱と息継ぎを検証する。

[弱い母音への移行](../examples/sdk/offline-singing/s-balance.md) を develop の 5288eaf7d で検証。check_s_balance.py から check_s_release.check も実行。192条件の境界の平均絶対差は3.94 dBから2.71 dBに低下。母音PCM、途中再開、差分合成を照合。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_s_balance.py を実行し、s が続く歌詞の母音編集を検証する。

[s の末尾](../examples/sdk/offline-singing/s-release.md) を develop の e2e523db4 で検証。2声種の実スコアで境界前後1 msの実効値差は最大18.42 dBから5.46 dBへ低下。12条件の切り出し、休符、再開、差分合成、check_sibilant.py、check_sibilant_support.py も通過。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_s_release.py を実行し、他の母音とノイズ系列で検証する。

[s と母音の共鳴](../examples/sdk/offline-singing/sibilant-support.md) を develop の 1e784f926 で検証。オプション併用時に s の処理が消える問題を修正。2声種で先頭3000サンプル、再開、差分合成を照合。check_sibilant.py、check_brief_slide.py、check_slide_close.py も通過。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_sibilant_support.py を実行し、母音の長さを変えて摩擦音末尾の音量を測る。

[短い音節のスライド](../examples/sdk/offline-singing/brief-slide.md) を develop の ef5b7d503 で検証。2声種で100 ms境界の1サンプル編集による基本波の変化は最大29.566 dBから0.002 dB未満へ低下。60 ms境界、途中再開、差分合成、check_slide_close.py と check_syllable_slide.py も通過。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_brief_slide.py を実行し、s と短い母音の接続を測る。

[下降と上昇](../examples/sdk/offline-singing/slide-close.md) を develop の e3e27c43e で検証。2声種で u → i の境界の10 ms実効値が4.72、3.77 dB上昇。計20地点で目標付近のピークの最大偏差は12セント。再開、差分合成、check_syllable_slide.py と check_graded_close.py も通過。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_slide_close.py を実行し、スライドの100 ms境界を調べる。

[短い i → u](../examples/sdk/offline-singing/graded-close.md) を develop の ddd0cde07 で検証。2声種・3音高・左右計12条件で1サンプル編集による基本波の変化が最大3.558 dBから0.009 dB未満に低下。再開、差分合成、check_brief_vowel_join.py も通過。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_graded_close.py を実行し、下降する u → i の強弱と音程を測る。

[短い母音の連結](../examples/sdk/offline-singing/brief-vowel-join.md) を develop の 6235c6b3f で検証。75 ms の i → y を2声種で合成。左右の片方を4799から4800フレームへ伸ばしたときの基本波の変化は0.001 dB未満。途中再開と差分合成が一致し、check_short_close.py と check_bend_hold.py も通過。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_brief_vowel_join.py を実行し、高音の i → u に試験を広げる。

[同じ高さで母音を変える](../examples/sdk/offline-singing/plain-vowel.md) を develop の e785be9f6 で検証。カーブなしの i→y で基本波が約15 / 18 dB回復。2地点からの再開と半音編集の差分合成が一致。近似した i→i の歌い直しで中央の実効値が8.68 dB低下。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_plain_vowel.py を実行し、100 ms前後で1サンプル編集の影響を調べる。

[母音を変えて音高を保つ](../examples/sdk/offline-singing/vowel-hold.md) を develop の a914e595c で検証。2声種で i→y の基本波が境界で約15 / 18 dB回復。0セント明記版、境界からの再開、1セント編集後の差分合成と全体合成が一致。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_vowel_hold.py を実行し、両側ともカーブのない同音高での狭母音変化を測る。

[一定音高とカーブ](../examples/sdk/offline-singing/bend-hold.md) を develop の cb6185407 で検証。2声種で750 msと93.75 msの「み」の1音版、3音版、中央0セント版が一致。8地点からの再開と3音目の開始を1セント変えた差分合成が一致。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_bend_hold.py を実行し、異なる狭母音をまたぐ一定音高とカーブを測る。

[短い高音の母音](../examples/sdk/offline-singing/short-close.md) を develop の 00ebd8dfe で検証。50 msの i と y（近似時は i）を2声種で測り、高音24区間で基本波の相対強度が上昇。8地点からの再開と音程変更の差分合成が一致。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_short_close.py を実行し、音程カーブと連結ノートでの変化を測る。

[4言語の鼻音](../examples/sdk/offline-singing/mixed-nasal.md) を develop の f159f8a19 で検証。指定IPAの3音を診断後、明示した近似で歌声を切替。mais の m 中央5 msは1.60/1.53 dB上昇。16地点の再開、切替復帰、音程変更の差分合成が一致。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_mixed_nasal.py を実行し、高く短い i と y を比較する。

[高音の n](../examples/sdk/offline-singing/nasal-n-support.md) を develop の 83483dda0 で検証。2声種9音高。MIDI 71の o→n の低下は15.51→8.96 dB、14.65→7.87 dB。440 Hzの第4倍音と基本波の振幅比は n と m で約29.6 dB差。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_nasal_n_support.py を実行し、混在言語と歌声切替での鼻音を検証する。

[高音の m](../examples/sdk/offline-singing/nasal-support.md) を develop の 15e6ee9e5 で検証。2声種9音高。A4の o→m の低下は13.05→6.49 dB、10.82→4.42 dB。声帯音源の位相、10地点からの再開と音程編集後の差分合成が一致。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_nasal_support.py を実行し、同じ音域と母音で n を比較する。

[母音から鼻音へ](../examples/sdk/offline-singing/nasal-entry.md) を develop の f8867816c で検証。母音959→960フレームで境界前後の実効値比の変化は最大2.680→0.028 dB。12地点からの再開と音程編集後の差分合成が一致。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_nasal_entry.py を実行し、o→m で残る13.05 / 10.82 dBの低下を音域別に調べる。

[そのままに](../examples/sdk/offline-singing/nasal-flow.md) を develop の c3cddc04f で検証。鼻音799→800フレームで母音開始前後の実効値比の変化は最大3.363→0.026 dB。16地点からの再開と音程編集後の差分合成が一致。音素時刻編集は主旋律全体を再合成。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_nasal_flow.py を実行し、母音から鼻音に入る区間も測る。

[短い鼻音](../examples/sdk/offline-singing/short-nasal.md) を develop の a599da480 で検証。extended で同じ音高の書き分けによる差が54,145サンプルから0に減少。長い鼻音は2声種とも旧版と一致。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_short_nasal.py を実行し、速い反復音節の母音への移行と音量を測る。

[鼻音の音程](../examples/sdk/offline-singing/nasal-curve.md) を develop の 769537940 で検証。「さめたなら」の2声種で m の上昇と n の下降を測定。4地点の再開、音高の等価表現、差分合成と全体合成の一致を確認。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_nasal_curve.py を実行し、短い鼻音の到達音高を検証。

[舌音の音程](../examples/sdk/offline-singing/tap-curve.md) を develop の 993457141 で検証。「さらさらと」の直線・段階カーブを2種類の歌声で測定。等価なノート・カーブのPCM、4地点の再開、50セント編集後の差分ミックスが一致。check_short_tap.py も通過。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_tap_curve.py を実行し、指定カーブに接する鼻音の音高を調べる。

[さらさらと](../examples/sdk/offline-singing/short-tap.md) を develop の 7467cd383 で検証。2種類の歌声で12.5 msと33.33 msのɾを測定。4地点の再開と差分ミックス、check_tap_smooth.py が通過。旧版b72136682と同じ設定でも比較。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_short_tap.py を実行し、指定ピッチカーブに接するɾを測る。

[高音の移行](../examples/sdk/offline-singing/high-round.md) を develop の cf8655558 で検証。MIDI 84の sí → où を旧版d04a96278と比較。31地点の基音の音量幅は11.28→2.77、6.26→1.01 dB。MIDI 83と逆方向は合成器試験。2地点の再開と差分ミックスが一致。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_high_round.py を実行し、短い音節が続く歌詞の有声区間を調べる。

[円唇母音への移行](../examples/sdk/offline-singing/rounded-bend.md) を develop の 4b4c1f3c3 で検証。MIDI 76の sí → où で基音の音量幅が7.14→3.92、9.60→3.46 dB。2地点の再開、差分ミックス、check_harmonic_blend.py も通過。高音の一部は最大約0.22 dB拡大。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_rounded_bend.py を実行し、MIDI 83・84の移行中の落ち込みを調べる。

[母音の倍音](../examples/sdk/offline-singing/harmonic-blend.md) を develop の 52a8275a7 で検証。i → y の同一設定で旧版640e8028eと比較し、境界の3階差分の最大絶対値が341→64、1946→250。逆向きの合成器試験、2地点の再開、差分合成も通過。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_harmonic_blend.py を実行し、第2共鳴の低い円唇母音への移行を調べる。

[異なる高音母音](../examples/sdk/offline-singing/native-curve.md) を develop の 39c198211 で検証。5言語スコアで i → y の基音の音量幅が2種類の歌声で15.29→1.56、18.24→1.03 dB。逆向きの合成器試験、2地点の再開、差分合成、check_mixed_curve.py も通過。発音・自然さは未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_native_curve.py を実行し、母音変化中の上位倍音を調べる。

[歌声切替と再発音](../examples/sdk/offline-singing/mixed-curve.md) を develop の bad298b89 で検証。5言語スコアで「sí」から「雨」への近似後の基音低下が30.08→8.25 dB。3地点の再開、コーラス、差分合成、歌声を戻したミックス、check_curve_join.py も通過。発音・自然さは未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_mixed_curve.py を実行し、近似しない i → y の高音移行を調べる。

[ピッチカーブの接続](../examples/sdk/offline-singing/curve-join.md) を develop の d0290666f で検証。日本語「み」の3音と等価な1音が2種類の歌声で一致。各8地点で音高を測定。1セントの段差、歌い直し、4地点の再開、差分ミックス、check_vowel_chain.py も通過。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_curve_join.py を実行し、混在言語と歌声切替での接続・再発音を調べる。

[連続する短音](../examples/sdk/offline-singing/vowel-chain.md) を develop の 5c2d7eff5 で検証。25 msの音を3つ挟んだ「み」の同音5分割と1音が2種類の歌声で一致。スコア8地点と合成器36地点で再開、差分ミックス、check_short_vibrato.py も通過。旧キャッシュは再生成。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_vowel_chain.py を実行し、指定ピッチカーブの境界を測る。

[短い経過音](../examples/sdk/offline-singing/short-vibrato.md) を develop の 5393a3dcc で検証。「み」の中央50 msで共鳴を維持し、2種類の歌声で同音3分割と1音が一致。末音のビブラート幅は44.50、44.62セント。4地点の再開、差分ミックス、check_close_join.py も通過。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_short_vibrato.py を実行し、50 ms未満の連続音を調べる。

[高音をつなぐ](../examples/sdk/offline-singing/close-join.md) を develop の 604ea3ae0 で検証。120→60 BPM の「み」を2種類の歌声で合成。同音3分割と1音が一致。上行・下行5地点の基音の音量幅は 7.36–8.94 → 0.44–1.13 dB。4地点の再開と差分ミックスが全合成と一致。check_high_join.py も通過。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_close_join.py を実行し、ビブラートとの併用を検証する。

[高音の母音](../examples/sdk/offline-singing/close-support.md) を develop の 5f5c8b615 で検証。日本語二声の i・ɯ 各14音高で音量幅が 5.90–8.65 → 2.97–3.46 dB。12地点の再開と差分ミックスが全合成と一致。check_syllable_balance.py も通過。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_close_support.py を実行し、高音の連続ノート境界を測る。

[子音と母音](../examples/sdk/offline-singing/syllable-balance.md) を develop の 50b66c48e で検証。日本語二声の反復間の音量比の差は 1.51–2.19 → 0.58–1.32 dB。12地点の再開と音程編集後の差分ミックスが全合成と一致。check_jet_balance.py も通過。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_syllable_balance.py を実行し、下声の「ひ」の音域差を調べる。

[息の音量](../examples/sdk/offline-singing/jet-balance.md) を develop の 2ca240b5e で検証。check_jet_balance.py と check_phrase_air.py が通過。12位置の変動幅は全6組で0.85 dB未満。曲中の下声の反復差は増加。母音PCM・再開・差分ミックスは一致。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_jet_balance.py を実行し、反復時の子音と母音の音量比を両声部で比較。

[はな、はな](../examples/sdk/offline-singing/phrase-air.md) を develop の a3cc0b9a8 で検証。check_phrase_air.py、check_breath_variation.py、check_rest_dynamics.py が通過。h・ç・ɸの反復波形相関の絶対値は0.14未満。12か所の再開と差分ミックスが一致。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_phrase_air.py を実行し、子音位置と音程別の音量差を確認。

[短母音の語尾](../examples/sdk/offline-singing/gradual-release.md) を develop の cc22f7a7c で検証。check_gradual_release.py と check_breath_release.py が通過。99.5→100 msの相対波形差は6.40～12.62%から0.95～1.66%。別の休符あり72件で縮小、休符なし12件は同一。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_gradual_release.py を実行し、繰り返す短い歌詞で休符に応じた強弱を確認。

[休符前の息](../examples/sdk/offline-singing/breath-release.md) を develop の 48a680eb2 で検証。check_breath_release.py、check_soft_ending.py、check_short_rest.py が通過。90・150 msの休符前で2声とも末尾0、後続波形は同一。音程編集は差分ミックス一致、休符削除は主旋律を全合成。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_breath_release.py を実行し、休符長と母音別の息の量を確認。

[長音の音量調整](../examples/sdk/offline-singing/carry-balance.md) を develop の 97274a6f3 で検証。check_carry_balance.py と check_carry_sweep.py が通過。G5のɯの変動幅は3.49→1.48、3.45→1.50 dB。移行外PCMと状態は同一。別の51条件で2件微増。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_carry_balance.py を実行し、日仏の歌い出し前の息と語尾を確認。

[高音母音の匿名試聴](../examples/sdk/offline-singing/blind-vowels.md) を develop の d89031326 で検証。check_blind_vowels.py と check_carry_resonance.py が通過。72音源と再開・差分ミックスを確認。前回補正より倍音の最小距離は拡大したが G5 の ɯ の音量変動も増加。聴取評価なし。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_blind_vowels.py を実行し、G5 の音量変動を抑える。

[高音の長音](../examples/sdk/offline-singing/carry-resonance.md) を develop の 593ec3a83 で検証。check_carry_resonance.py、既存の check_high_join.py と check_long_vowel.py が通過。39条件で音量変動幅が28件縮小、11件はPCM同一。冒頭編集は全合成、2回目の編集は差分ミックス一致。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_carry_resonance.py を実行し、高音母音の響きの差とブラインド試聴用音源を確認。

[長音の音程移行](../examples/sdk/offline-singing/long-vowel.md) を develop の 165fe9c94 で検証。check_long_vowel.py、check_legato.py、check_reentry_slide.py が通過。6か所の上行と編集後の下行、再開、差分ミックスを確認。音量変動幅は2か所で微増。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_long_vowel.py を実行し、他の音程の長音でも音量を確認。

[風の歌](../examples/sdk/offline-singing/wind-song.md) を develop の 318d8d3a7 で検証。check_wind_song.py が通過。日仏混在の各31音素で主旋律の代替発音9件を記録。下声再利用と差分ミックス一致。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_wind_song.py を実行し、ひゅうの長音をまたぐ音程変化を確認。

[拗音の息と声](../examples/sdk/offline-singing/palatal-flow.md) を develop の 25155ea73 で検証。check_palatal_flow.py と check_opening.py が通過。長いひょの谷は2.46→1.67 dB、ひゃは2.26→1.04 dB。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_palatal_flow.py を実行し、混在言語の旋律でシンガー切り替えを確認。

[ひゃ・ひゅ・ひょ](../examples/sdk/offline-singing/opening.md) を develop の c34eac5f4 で検証。check_opening.py、check_palatal_h.py、check_palatal_k.py が通過。12条件の平均の谷は0.64→0.49 dB。長い2例は悪化。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_opening.py を実行し、長いひょ・ひゃを複数音程で調整。

[ひの摩擦音](../examples/sdk/offline-singing/palatal-h.md) を develop の 6a63b3f42 で検証。check_palatal_h.py、check_fricative_sh.py、check_blue_sky.py が通過。両声部で60 ms先行し、母音は440.01、261.67 Hz。差分ミックス一致。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_palatal_h.py を実行し、ひゃ・ひゅ・ひょへの接続を確認。

[あおいそらへ](../examples/sdk/offline-singing/blue-sky.md) を develop の 8ea726b9d で検証。各声部18音・31音素。120→100→80 BPMの途中で指定した20セント上昇、休符、語尾のビブラート、6か所の途中再開、差分ミックスの一致を確認。実行例と試験の音声も一致。聴感は未評価。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_blue_sky.py を実行し、「ひ」の h i と ç i を比較する。

[破裂音から母音へ](../examples/sdk/offline-singing/release-bridge.md) を develop の 440d0f24b で検証。「ぱたぱたと」の10例で開放中の音量の谷が縮小。両端5 msと母音は波形不変。高域の違い、途中再開、差分ミックスと反復試聴音源を確認。聴感は未評価。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_release_bridge.py を実行し、発声と破裂音の補正をテンポ変化のある長い日本語フレーズで検証する。

[カ行の母音の音量](../examples/sdk/offline-singing/air-level.md) を develop の 808dce06c で検証。「かくすかげ」の4例で冒頭10 msの実効値が前回比2.75～2.78 dB低下し、周期性の指標を満たす時刻は維持。子音、す、途中再開、差分ミックスと反復試聴音源を確認。聴感は未評価。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_air_level.py を実行し、t と p の破裂音の違いと後続母音を比較する。

[子音後の短母音](../examples/sdk/offline-singing/quick-voicing.md) を develop の 433b7e6f4 で検証。「かくすかげ」の6例で周期性の指標を満たす窓が1～3 ms早まり、冒頭10 msの実効値も増加。二声の整列、途中再開、差分ミックスと反復試聴音源を確認。聴感は未評価。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_quick_voicing.py を実行し、k の後の音量上昇を抑えつつ周期性を維持できるか比較する。

[短母音の響き](../examples/sdk/offline-singing/vowel-core.md) を develop の 6b51fd70f で検証。25・35・40 ms の30条件で中央の倍音が合成した基準の y に近づき、50 ms の10条件は波形不変。休符、指定カーブ、短い後続音、途中再開、差分合成を確認。聞き取りは未評価。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_vowel_core.py を実行し、速い日本語フレーズで子音に続く短母音の立ち上がりを比較する。

[短母音の重なり](../examples/sdk/offline-singing/brief-overlap.md) を develop の dab113b18 で検証。50 ms の y → ɛ は休符後と連続発声の両歌手で音量変動が減少。短い試験片では20条件のうち15件減少、4件不変、1件増加。途中再開と音程編集後の差分ミックスが一致。聴感は未評価。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_brief_overlap.py を実行し、MIDI 65 を含め母音中央の倍音を前後の i と ɛ で比較する。

[母音の重なりと声量](../examples/sdk/offline-singing/vowel-level.md) を develop の c267cfc40 で検証。y → ɛ の音量の行き戻りは20条件中12件で減少、8件で変化なし。1フレーム編集、指定カーブと休符の保護、再開、差分合成を確認。聴感は未評価。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_vowel_level.py を実行し、50 msの母音で単独発声と前の音からつなげた場合を比較する。

[混在歌詞の母音](../examples/sdk/offline-singing/compact-wide.md) を develop の 81bf77d7f で検証。mixed.ostf の両声部で ɑ・y・ɛ を含む全指定音素を近似なしで合成。母音の接続3か所、下声のみの切り替え、途中再開、差分合成を確認。聴感は未評価。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_compact_wide.py を実行し、移調や音の長さによる y → ɛ の音量変化を比較する。

[「く」の母音 ɯ](../examples/sdk/offline-singing/unrounded-ku.md) を develop の 823f6e735 で検証。compact-unrounded は ɯ を直接合成。5言語の例で近似が4件から3件に減り、歌手復帰時の二声、途中再開、差分合成が一致。聴感は未評価。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_unrounded_ku.py を実行し、同じ混在スコアで ɑ・y・ɛ の直接合成と近似を比較する。

[撥音から有声破裂音へ](../examples/sdk/offline-singing/mora-stop.md) を develop の e7915a1dc で検証。「おんがくを」の ɴ → ɡ で隣接サンプルの差が 8155 → 521。二歌手、指定ピッチの保護、再開、差分ミックスの一致を確認。聴感は未評価。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_mora_stop.py を実行し、k ɯ 指定時の歌手切り替えを比較する。

[語中の撥音](../examples/sdk/offline-singing/mora-release.md) を develop の c96d5b67f で検証。「えいえんを」の ɴ → o の音量の行き戻りが extended で 7.50 → 3.48 dB、compact で 6.46 → 2.94 dB。下声の再利用、再開と差分ミックスの一致を確認。自然さは未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_mora_release.py を実行し、「おんがく」の撥音から有声破裂音への移行を比較する。

[撥音](../examples/sdk/offline-singing/mora-nasal.md) を develop の 5b53e0e90 で検証。「あおいほん」の ɴ は二声とも 48 kHz の [204000,252000) に収まり、主旋律は 329.63 Hz。未対応診断、再開、差分ミックスの一致を確認。自然さは未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_mora_nasal.py を実行し、語中の撥音から母音への移行を歌手別に比較する。

[半母音の声量](../examples/sdk/offline-singing/glide-balance.md) を develop の 0695c8881 で検証。声量の往復変動は「かや」で11.88→1.89 dB、「かわ」で11.20→4.19 dB。「よわいかぜ」の2歌手を含む6か所、倍音差、短い発音、休符、再開、下声部、差分ミックスと既存2試験を確認。揺れは残り未試聴。次は sdk/python/src を PYTHONPATH に設定し python examples/sdk/offline-singing/check_glide_balance.py を実行し、時刻付きIPAで日本語の「ん」を持続する際の音程と共鳴を測定する。

[半母音 j・w](../examples/sdk/offline-singing/semivowels.md) を develop の 93377c2ab で検証。「かや／かわ」の倍音比は13.68／−14.20 dBから後続母音で−23.16／−23.20 dBへ変化。母音は349.23 Hz。「よわいかぜ」の2歌手、個別診断、各200フレーム、4か所の再開、下声部、差分ミックスと既存2試験を確認。未試聴。次は sdk/python/src を PYTHONPATH に設定し python examples/sdk/offline-singing/check_semivowels.py を実行し、半母音の音色の違いを保ったまま移行中の声量変動を抑える。

[両唇破裂音 p・b](../examples/sdk/offline-singing/lip-stops.md) を develop の 34571c0cf で検証。「かぱ／かば」の閉鎖中の実効値は0／1800.06、後続母音は349.23 Hz。「パパとぼく」の2歌手と ɯ → u の代替、個別診断、各200フレームの発音、4か所の再開、下声部、差分ミックスと既存2試験を確認。未試聴。次は sdk/python/src を PYTHONPATH に設定し python examples/sdk/offline-singing/check_lip_stops.py を実行し、日本語の半母音 j・w から母音に移るときの共鳴を測定する。

[ガ行の破裂音 ɡ](../examples/sdk/offline-singing/velar-g.md) を develop の edfa4db72 で検証。「かか／かだ／かが」の開放直後5 msの高域比は22.83／23.35／7.86％。「かげのなか」の2歌手、未対応診断、200フレームの発音、再開、下声部、差分ミックスと既存2試験を確認。未試聴。次は sdk/python/src を PYTHONPATH に設定し python examples/sdk/offline-singing/check_velar_g.py を実行し、両唇の破裂音 p・b の閉鎖と開放を歌声で比較する。

[有声破裂音 d](../examples/sdk/offline-singing/alveolar-d.md) を develop の 60e4068b2 で検証。「かた／かだ」の閉鎖中の実効値は0／1948.72、後続母音は349.23 Hz。「まどのそと」の2歌手、未対応診断、200フレームの発音、再開、下声部、差分ミックスと既存2試験を確認。未試聴。次は sdk/python/src を PYTHONPATH に設定し python examples/sdk/offline-singing/check_alveolar_d.py を実行して、軟口蓋の有声破裂音 ɡ の開放音を d・k と比較する。

[短い母音の響き](../examples/sdk/offline-singing/short-vowels.md) を develop の f8e2e785f で検証。i → y で1フレームの編集によるPCM16差分の実効値は前の母音60 msで2217.90→2.51、後の母音30 msで2773.50→0.12。25 msの母音、休符、再開、下声部、差分ミックスと従来版を確認。未試聴。次は sdk/python/src を PYTHONPATH に設定し python examples/sdk/offline-singing/check_short_vowels.py を実行し、日本語の有声破裂音 d の閉鎖と開放を t と比較する。

[異なる母音の響き](../examples/sdk/offline-singing/vowel-blend.md) を develop の 06df5d51f で検証。i → y の声量変動のうち両端の差を除く部分は下行5.33→0.29 dB、上行3.74→0.00 dB。y → ɛ、音程、4か所の再開、下声部、差分ミックス、既存2試験も確認。未試聴。次は sdk/python/src を PYTHONPATH に設定し python examples/sdk/offline-singing/check_vowel_blend.py を実行して、短い母音での処理切り替えを1フレーム単位で調べる。

[歌い直しの音程](../examples/sdk/offline-singing/reentry-slide.md) を develop の a9d578381 で検証。「sí 雨」下行の境界前後9 msと中央は517.06、508.54、500.29 Hz。上行、両側のカーブ優先、再開、差分ミックス、従来2試験とCLI再生成のハッシュ一致を確認。未試聴。次は sdk/python/src を PYTHONPATH に設定し python examples/sdk/offline-singing/check_reentry_slide.py を実行して、代替なしの i → y で声量と共鳴の移行を調べる。

[混在言語と歌い直し](../examples/sdk/offline-singing/mixed-entries.md) を develop の 1064590ef で検証。5言語タグ、未対応4音の診断と明示代替、120→60 BPM、125 ms休符、下声部、再開と差分ミックスを確認。「sí 雨」の後の母音の冒頭4 msは−8.62 dB。CP932の表示を修正し元スコアでも実行。未試聴。次は sdk/python/src を PYTHONPATH に設定し python examples/sdk/offline-singing/check_mixed_entries.py を実行して歌い直し時の音程軌跡を調べる。

[繰り返す母音の息遣い](../examples/sdk/offline-singing/breath-variation.md) を develop の 0cfac96f6 で検証。「ああ、あまい」の2・3音目の冒頭5 msの正規化内積は1から0.436に変化。冒頭3音は329.63 Hz。200 msの母音でビブラートの影響を分離し、休符、再開、下声部、差分ミックスと既存2試験を確認。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_breath_variation.py を実行し、混在言語のフレーズで最近の発音と息の処理を組み合わせ、IPA代替と2歌手の切り替えを確認する。

[摩擦音と声帯の分離](../examples/sdk/offline-singing/friction-clock.md) を develop の 0d83c8350 で検証。一定音程で s・z を1フレーム延ばした際の母音開始後200〜300 msの波形差は実効値38.27・38.19からともにゼロに低下。高域比、負の開始位置の乱数、二声、再開、差分ミックス、既存2試験を確認。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_friction_clock.py を実行し、休符後に同じ息遣いが繰り返されるか測定する。

[有声子音の音程移行](../examples/sdk/offline-singing/voiced-smooth.md) を develop の ff4eac022 で検証。「かぜのむき」の36 ms境界で1フレームの編集による位相差は z・n・m とも0.0001周期未満。z 直前6 msの実効値の変化は1882.40から22.96に低下。二声、再開、差分ミックス、既存2試験を確認。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_voiced_smooth.py を実行し、z の長さを変えた際の摩擦音と声帯の乱数の干渉を測定する。

[ラ行の長さと音の変化](../examples/sdk/offline-singing/tap-smooth.md) を develop の c1891730f で検証。1フレームの編集で生じるPCM16差分の実効値は46 ms同音高で2296.84から3.04、36 ms上行で5254.59から10.24に低下。二声、再開、差分ミックスと従来版の回帰試験を確認。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_tap_smooth.py を実行し、m・n・z の先行音程も一つのフレーズで測定、調整する。

[ラ行の直前の母音](../examples/sdk/offline-singing/tap-carry.md) を develop の 97108c0b4 で検証。「そらのこえ」の同音高で、持続した o と最初に異なる位置は子音開始の854フレーム前から3132フレーム後に移動。二声、短い発音、再開、差分ミックスと従来版の回帰試験を確認。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_tap_carry.py を実行し、46 ms付近での音色の段差を調べる。

[ラ行のはじき音](../examples/sdk/offline-singing/tap-r.md) を develop の cdc54d055 で検証。「から」の接触中の実効値は2歌手で1964/1791、母音は349.23 Hz。「そらのこえ」の二声、子音と母音からの再開、差分ミックスと z・鼻音の回帰試験を確認。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_tap_r.py を実行し、長い子音区間で直前の母音を保つ処理を比較する。

[短い休符をまたぐ強弱](../examples/sdk/offline-singing/rest-dynamics.md) を develop の 1a472f6c7 で検証。check_rest_dynamics.py の「ああ、あまい」で25/125 ms休符後80〜120 msの音量が2.21/1.27 dB上昇。0/250 msと別フレーズは不変。連続する休符の再開、無音、下声部、差分ミックスと回帰試験2件を確認。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_rest_dynamics.py を実行し、日本語ラ行の IPA ɾ で短い閉鎖と有声部分を測る。

[休符後の母音](../examples/sdk/offline-singing/rest-entry.md) を develop の 221f99001 で検証。check_rest_entry.py で「ああ、あまい」の47→48ティックの休符後の冒頭10 msの差は17.48→0.20 dB。直接測定で休符2399→2400フレームは17.48→0.004 dB、母音4799→4800フレームは14.56→0.010 dB。2種類×5母音、無音、再開、下声部、差分ミックスと回帰試験3件を確認。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_rest_entry.py を実行し、短い休符を挟むときのフレーズ強弱のリセットを測る。

[短い休符前の減衰](../examples/sdk/offline-singing/short-rest.md) を develop の 2609758b6 で検証。check_short_rest.py の25/125 ms休符前で主旋律の実効値は約6.79/4.26 dB上昇。無音、後続PCM、下声部を保持。音素時刻の編集は主旋律を全体再合成、音程のみの編集は108000フレームから再開し全体合成と一致。回帰試験3件通過。未試聴。別測定で2399→2400フレームの休符後の母音冒頭10 msが約17.48 dB低下。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_short_rest.py を実行し、50 ms前後の母音の立ち上がりを滑らかにする。

[持続音の強弱](../examples/sdk/offline-singing/phrase-join.md) を develop の 3295b5acc で検証。check_phrase_join.py で2種類ともビブラート、強弱、柔らかい語尾を有効にし、最初の母音IDを合わせて単音と同音3分割のPCMが一致。200 msの最終ノートを含む4条件、途中再開、下声部、差分ミックスと回帰試験3件も通過。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_phrase_join.py を実行し、短い休符前の減衰と無音区間を測る。

[持続母音のビブラート](../examples/sdk/offline-singing/vibrato-join.md) を develop の 1da3c093a で検証。check_vibrato_join.py で2種類のシンガーの境界後10〜250 msの推定音程幅は0.19〜0.39から44.33〜44.58セント。最初の母音IDを合わせ、フレーズ強弱なしで単音と同音3分割のPCMが一致。短音、再開、下声部、差分ミックスと回帰試験3件も通過。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_vibrato_join.py を実行し、フレーズ強弱を有効にした持続音の音量変動を測る。

[高い母音の連続合成](../examples/sdk/offline-singing/high-join.md) を develop の dd3f968ed で検証。check_high_join.py でテンポ120→60の「み」をビブラートなしで3音に分割し、2種類とも単音と全サンプル一致。上行・下行の境界の基音は7.06〜22.98 dB増加。再開、下声部、差分ミックスも一致。check_high_vowels.py、check_legato.py、check_melisma.py 通過。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_high_join.py を実行し、持続音のビブラート位相と深さの引き継ぎを検証する。

[高音域の母音](../examples/sdk/offline-singing/high-vowels.md) を develop の 2c838d3f0 で検証。check_high_vowels.py で「ねえ、きみに」の MIDI 79 の /i/ の第3倍音と基音の差は extended +20.64→−2.09 dB、compact +25.79→+1.00 dB。単独の /a u e o/ と下声部、再開、差分ミックスの一致を確認。check_vibrato_level.py と check_palatal_k.py も通過。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_high_vowels.py を実行し、高い持続母音を複数ノートに分けたときの基音の落ち込みを測る。

[ビブラート中の音量補正](../examples/sdk/offline-singing/vibrato-level.md) を develop の 3cba2bc58 で検証。check_vibrato_level.py で「ねえ、きみに」の MIDI 79 の「い」の振れ幅が extended 2.52→1.29 dB、compact 2.22→1.14 dB。4音×2種類の推定音程の変化は最大0.21セント未満。下声部、再開状態、差分ミックスの一致を確認。check_vibrato.py と check_z_blend.py も通過。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_vibrato_level.py を実行し、高音域の母音の倍音バランスを比較する。

[母音と z の音量補間](../examples/sdk/offline-singing/z-blend.md) を develop の a6a94798d で検証。check_z_blend.py で「かぜのこえ」の隣接5 msの最大音量差は上行の入り5.41→2.55 dB、戻り2.40→1.99 dB、下行は5.41→2.57 dB、5.10→1.75 dB。中央71 msと後続母音、再開、下声部、差分ミックスの一致を確認。check_z_slide.py も通過。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_z_blend.py を実行し、複数の音域とシンガーで伸ばした母音の音量とビブラートを測る。

[IPA z をまたぐ音程移行](../examples/sdk/offline-singing/z-slide.md) を develop の 31f8932b1 で検証。check_z_slide.py で「かぜのこえ」の子音開始14〜96 msの推定音程は上行332.33→369.83 Hz、下行329.00→293.75 Hz。再開、下声部、差分ミックス、カーブ指定時の一致を確認。check_nasal_slide.py と check_fricative_z.py も通過。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_z_slide.py を実行し、母音と z の境界で音量の変動を測る。

[IPA z の有声摩擦音](../examples/sdk/offline-singing/fricative-z.md) を develop の 4da852fc4 で検証。check_fricative_z.py で「かさ・かざ」の後続母音はともに349.22 Hz。「かぜのこえ」の下声部、再開、差分ミックスの一致を確認。check_fricative_sh.py と check_sibilant.py も通過。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_fricative_z.py を実行し、有声子音をまたぐ上行と下行の音程変化を測る。

[IPA ɕ の摩擦音](../examples/sdk/offline-singing/fricative-sh.md) を develop の 99f181f90 で検証。check_fricative_sh.py で「さ・しゃ・ちゃ」の違い、短音、母音からの再開、差分ミックス、回帰試験3件を確認。5言語例の「し」と「sí」の高域比は extended 41.21/87.38%、compact 41.16/87.38%。3母音は明示的な近似。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_fricative_sh.py を実行し、IPA z の有声摩擦と s を比較する。

[IPA t͡ɕ の破擦音](../examples/sdk/offline-singing/affricate-tch.md) を develop の 242dba087 で検証。check_affricate_tch.py で「つぁ」「ちゃ」の高域比84.67/55.85%、母音開始78000フレーム。未対応診断、短音、母音からの再開、差分ミックス、5言語混在例の両声部とミックスの一致、回帰試験3件を確認。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_affricate_tch.py を実行し、IPA ɕ と t͡ɕ、s を比較する。

[IPA t͡s の破擦音](../examples/sdk/offline-singing/affricate-ts.md) を develop の a7e968123 で検証。check_affricate_ts.py で「かつ」の閉鎖と摩擦の実効値0/2701、母音開始78000フレーム。短音、未対応診断、明示的な ɯ → u 近似、母音からの再開、差分ミックス、「つきのこえ」の下声と回帰試験3件を確認。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_affricate_ts.py を実行し、IPA t͡ɕ と t͡s を比較する。

[IPA t の破裂音](../examples/sdk/offline-singing/alveolar-t.md) を develop の 5e3f37876 で検証。check_alveolar_t.py で「かか」「かた」の破裂直後5 msの高域比22.83/80.36%、母音開始78000フレーム。短い子音、未対応診断、再開、差分ミックス、「きみのうた」の下声と回帰試験3件を確認。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_alveolar_t.py を実行し、IPA t͡s と t、s を比較する。

[IPA kʲ の口蓋化](../examples/sdk/offline-singing/palatal-k.md) を develop の dfe74d9ee で検証。check_palatal_k.py で「かか」「かきゃ」の2音目の母音開始78000フレーム、安定部349.23 Hz。通常の k、シンガー切り替え、未対応診断、再開、差分ミックスと回帰試験2件を確認。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_palatal_k.py を実行し、IPA t と k の破裂音を比較する。

[IPA k の閉鎖と破裂](../examples/sdk/offline-singing/velar-k.md) を develop の fc5459441 で検証。check_velar_k.py で「きみのこえ」の破裂位置22500/154464、母音開始24000/156000フレーム。母音からの再開、未対応診断、短い子音、下声と差分ミックスの一致、h・ɸ・鼻音回帰試験を確認。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_velar_k.py を実行し、明示した口蓋化音 kʲ と k を比較する。

[母音から鼻音への移行](../examples/sdk/offline-singing/nasal-closure.md) を develop の d1ff2de71 で検証。check_nasal_closure.py で声帯音源と出力の推定音程の最大差が e→n で9.77→5.24 Hz、a→m で31.31→1.25 Hz。10通りの接続、共有歌詞を編集した両声部の差分合成と全合成の一致、鼻音の回帰試験2件を確認。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_nasal_closure.py を実行し、IPA k の閉鎖・破裂・母音への移行を追加する。

[鼻音から母音への共振の切り替え](../examples/sdk/offline-singing/nasal-blend.md) を develop の 7d29918bd で検証。check_nasal_blend.py で声帯周期と出力の推定音程の最大差が n→a で15.13→0.54 Hz、m→a で24.77→3.07 Hz。母音長を保って10通りの音量、下声、差分ミックスを確認。鼻音回帰試験2件が通過。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_nasal_blend.py を実行し、母音から鼻音への移行を測定する。

[先行鼻音の音程移行](../examples/sdk/offline-singing/nasal-slide.md) を develop の a39f9a737 で検証。check_nasal_slide.py で125 msの先行、90 msまでの上行・下行、鼻音からの再開、カーブ保護、下声と差分ミックスを確認。鼻音と母音間移行の回帰試験が通過。初回の100 msまでの下行判定は失敗。110 msで m の推定値が両版とも約387 Hzまで上がる。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_nasal_slide.py を再実行し、声帯周期と共振後の出力を比較する。

[異なる母音間の音程移行](../examples/sdk/offline-singing/syllable-slide.md) を develop の a6d56d528 で検証。check_syllable_slide.py で「あおい」の上行と下行を各5地点で測定。中央の音のカーブによる両境界の保護、歌い直し、下声と差分ミックスの一致を確認。歌い直しとレガートの回帰試験が通過。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_syllable_slide.py を実行し、先行鼻音への音程移行を改善する。

[母音の歌い直し](../examples/sdk/offline-singing/reattack.md) を develop の 8b6de7024 で検証。check_reattack.py で「ああ、あまい」の境界直後4 msが−8.28 dB。前24 ms・後32 msの範囲外、下声、伸ばし音、境界からの再開、差分ミックスの一致を確認。母音開始とレガートの回帰試験が通過。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_reattack.py を実行し、別の音節へ移るときの音程を滑らかにする。

[母音の歌い出し](../examples/sdk/offline-singing/vowel-entry.md) を develop の 75dc52e05 で検証。check_vowel_entry.py で冒頭と125 ms空白後の最初の10 msが−16.29/−17.48 dB。25 ms空白後、子音のある例、下声と差分ミックスの一致を確認。語尾と強弱の回帰試験が通過。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_vowel_entry.py を実行し、同じ母音を歌い直すときの明瞭度を改善する。

[語尾の声と息](../examples/sdk/offline-singing/soft-ending.md) を develop の 6570711e5 で検証。check_soft_ending.py で3母音6区間の音程差0.58セント未満、音量差0.64 dB未満。75 msの母音、下声と差分ミックスの一致を確認。声帯音源と強弱の回帰試験が通過。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_soft_ending.py を実行し、休符直後の母音の立ち上がりを改善する。

[歌唱の強弱と語尾](../examples/sdk/offline-singing/dynamics.md) を develop の a66e3a3f3 で検証。check_dynamics.py で「ふう、さむい」の最後の母音が終わる75〜35 ms前に−8.67 dB、5地点で音程差0.26セント未満。休符後のリセット、下声、差分ミックス、原点変更と既存WAVの一致を確認。両唇摩擦音、ビブラート、レガートの回帰試験が通過。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_dynamics.py を実行し、語尾の声帯波形と息の配分を調整する。

[「ふ」の摩擦音](../examples/sdk/offline-singing/bilabial.md) を develop の 43add5755 で検証。check_bilabial.py で「ふふ」の母音からの再開、差分ミックス、明示的な ɯ → u 近似、二声の「ふう、さむい」の下声一致を確認。h、s、ビブラートの回帰試験が通過。未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_bilabial.py を実行し、winter.ostf で強弱と語尾を比較する。

[IPA h から母音への移行](../examples/sdk/offline-singing/aspirate.md) を develop の ebed26b10 で検証。「はは」の母音開始2地点からの再合成、母音変更後の差分ミックスが全合成と一致。check_aspirate.py、ビブラート、鼻音、s の回帰試験が通過。「はな」の比較は未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_aspirate.py を再実行し、「ふ」の IPA ɸ を追加する。

[長い母音のビブラート](../examples/sdk/offline-singing/vibrato.md) を develop の 1ad1c651f で検証。48 kHz「ねえ、なまえ」の最後の e で開始100〜230 msの差は最大0.24セント、490〜880 msは−22.32〜＋22.11セント。check_vibrato.py と鼻音・レガート・声帯音源・ピッチ指定の回帰試験が通過。差分と全合成のミックス一致。自然さは未試聴。次は sdk/python/src を PYTHONPATH に設定して python examples/sdk/offline-singing/check_vibrato.py を再実行し、IPA h から母音への移行を追加する。

[鼻音 m と n の比較](../examples/sdk/offline-singing/nasal-n.md) を develop の 29a4e65be で検証。Windows で check_nasal_n.py と関連4件が通過。「まめ」「まね」の2音目は349.237、349.238 Hz。第5倍音と第3倍音の比は−22.33、＋15.70 dB。下声再利用・差分合成を確認。旧版の m とWAV一致。聴感・明瞭度・リアルタイムは未検証。次は長い母音の途中から緩やかに入るビブラートを検証する。

[鼻音 m と前後の母音](../examples/sdk/offline-singing/nasal.md) を develop の 322cee4da で検証。Windows で check_nasal.py と関連4件が通過。「さあ前へ」の m は中央60 msで391.99 Hz。2種類の歌声、短い先行音、休符、再開と差分合成を確認。音量を合わせた比較用WAVを生成。聴感・明瞭度・リアルタイムは未検証。次は歯茎鼻音 n と m の音色を分け、母音への接続を検証する。

[子音 s と母音の接続](../examples/sdk/offline-singing/sibilant.md) を develop の 6090b802e で検証。Windows で check_sibilant.py と関連4件が通過。「さ」「せ」の母音開始を保持し、子音の帯域分布、休符、母音先頭からの再合成と差分合成を確認。主旋律の実効音量をそろえた試聴例を生成。自然さ・明瞭度・リアルタイムは未検証。次は有声の鼻音 m と母音への接続を実装する。

[自然な歌声の目標と母音の音程移行](../examples/sdk/offline-singing/legato.md) を develop の 138f45965 で検証。歌詞の聞き取りやすさ、音程、息遣い、強弱を試聴と測定で別々に評価する。Windows で check_legato.py と関連3件が通過。上行・下行の2境界を測定。指定カーブと差分合成を維持。主旋律の実効音量をそろえた試聴例を生成。聴感・言語精度・実機DAW・リアルタイムは未検証。次は子音 s から母音への接続を改善する。

[声帯音源の比較](../examples/sdk/offline-singing/glottal.md) を develop の 32ca8f8a2 で検証。Windows で check_glottal.py と関連5件が通過。主旋律5母音の実効音量差が12.72から4.58 dBへ縮小。語尾の最後5 msのRMSが13340から1468へ低下。既定方式は旧版と同じWAV。聴感・言語精度・実機DAW・リアルタイムは未検証。次は明示されたピッチの指定を守りながら、同じ母音の音程のつながりを滑らかにする。

[母音の急な減衰](../examples/sdk/offline-singing/vowel-gaps.md#levels) を develop の c6c97aac5 で検証。Windows で check_level_dips.py と関連3件が通過。24、30 dBの減衰を22.97、29.87 dBと測定。12 dBと緩やかなフェードは対象外。完全無音との重複なし。聴感、実機DAW、リアルタイムは未検証。次は5ミリ秒の測定枠からずれた区間の検出精度を検証する。

[母音の無音区間](../examples/sdk/offline-singing/vowel-gaps.md) を develop の 41892d495 で検証。Windows で check_vowel_gaps.py と関連3件が通過。人工的な96、96、480フレームの無音を検出し、95フレームは除外。ノート境界をまたぐ1件を含む。音程推定2件を保留。微小音量、聴感、実機DAW・リアルタイムは未検証。次は微小音量と完全無音を分けて検証する。

[音程判定の保留](../examples/sdk/offline-singing/compare-pitch.md#confidence) を develop の 331f4e047 で検証。Windows で check_pitch_confidence.py と関連2件が通過。目標純音8件を測定し、2倍・3倍の周波数16件と雑音2件は判定保留。未対応母音3イベントの6か所で音程差を省略。任意の雑音、歌唱品質、実機DAW、リアルタイムは未検証。次は持続母音内の短い音切れを検証する。

[2エンジンの音程比較](../examples/sdk/offline-singing/compare-pitch.md) を develop の add9a96fe で検証。Windows で check_pitch_comparison.py と関連2件が通過。6か所の差は最大約0.38セント。開始位置の異なるWAVを照合し、Node.js の両声部は遅延補正後24,000フレーム目から発音。音質・多言語精度・実機DAW・リアルタイムは未検証。次は未対応母音と推定困難な波形の判定を追加検証する。

[ピッチ区間と実測](../examples/sdk/offline-singing/pitch-plan.md) を develop の df33a1b45 で検証。Windows で check_pitch_plan.py と関連4件が通過。120から60 BPMに変わる36,000フレームで100セント。母音の6か所で目標との差が0.1 Hz未満。カーブ編集後も差分合成と全体合成が一致。実機DAW・言語品質・リアルタイムは未検証。次は異なる実装で同じカーブを測る。

[複数ノートの母音再選択](../examples/sdk/offline-singing/melisma.md#reselect) を develop の e80bdb01d で検証。Windows で check_melisma_selection.py と関連5件が通過。3音は293.67、359.46、433.69 Hz、中央音の編集後は403.48 Hz。下声を再利用し、比較用全体合成とWAVが一致。実機DAW・発音品質・リアルタイムは未検証。次はノート内で変化するピッチカーブを検証する。

[代替候補がない場合の診断](../examples/sdk/offline-singing/preflight.md#timing-recovery) を develop の 28b69cc90 で検証。Windows で check_timing_recovery.py と関連4件が通過。分割境界を36,000から39,000フレームへ移し、結合開始21,000を保持。6イベントの未解決時に停止し、設定後は差分・全体・CLIのWAVが一致。実機DAW、発音品質、リアルタイムは未検証。次は複数ノートにまたがる明示的な分割を検証する。

[切り替え後の一括診断](../examples/sdk/offline-singing/selection.md#recovery) を develop の 9ba4af0d5 で検証。Windows で check_selection_routes.py と関連3件が通過。再利用1件、競合2件、未選択2件を一度に返し、再合成後に独立した診断と照合。全231,960フレームを確認。実機DAW・発音品質・リアルタイムは未検証。次は候補が空の歌詞と音素時刻の変更を組み合わせて確認する。

[声部別エンジンの切り替え](../examples/sdk/offline-singing/selection.md) を develop の 5c7593f09 で検証。Windows で check_selection_routes.py と関連3件が通過。Python 主旋律を再利用し、Node.js のコーラスだけを合成。48 kHz の全231,960フレームを照合。保存選択の競合2件と追加診断2件を確認。実機DAW・言語品質・リアルタイムは未検証。次は新規の問題と選択の競合を一度に返す。

[代替発音の適用](../examples/sdk/offline-singing/selection.md) を develop の ef79cc42c で検証。Windows で check_selection.py と関連6件が通過。2声部の3件の選択を5イベントに反映し、差分合成と全体合成のミックスがバイト単位で一致。古い選択は合成前に拒否。実機DAW・自然さ・一般的な言語対応・リアルタイム性能は未検証。次は声部ごとに異なるエンジンでの再照合を検証する。

[全声部の事前診断](../examples/sdk/offline-singing/preflight.md) を develop の ac0948612 で検証。Windows で check_preflight.py と関連7件が通過。二声の3歌詞単位・5音素イベントを一括報告。厳格モードは終了コード2、合成要求0件。明示した代替候補と近似規則のミックスが一致。実DAWと自然さは未評価。次はスコアやエンジンの変更後に古い選択結果を拒否する処理を検証する。

[声部別の発音設定](../examples/sdk/offline-singing/voice-choices.md) を develop の 8d3876a55 で検証。Windows で check_voice_choices.py と関連5件が通過。5言語のタグを含む二声で主旋律の歌手だけを変更し、下声のPCMと選択結果を保持。下声のみの発音変更は全体再合成と一致。自然さと言語ごとの精度は未評価。次は複数声部に未解決の候補がある場合の一括診断を検証する。

[歌手別の発音候補](../examples/sdk/offline-singing/ranked.md) を develop の 120b4be9f で検証。Windows で check_ranked.py と関連6件が通過。同じスコアから Extended は s ɯ、Compact は s u を選択。後続母音は共に349.23 Hz。歌手を戻すとミックスが一致し、母音だけの変更では先行子音を保持。多言語全般の精度と自然さは未評価。次は混在歌詞で声部ごとに候補順を変えて検証する。

[先行子音の後の母音の立ち上がり](../examples/sdk/offline-singing/onset.md) を develop の 53f9f5496 で検証。Windows で check_onset.py と関連5件が通過。3種類の長さの s で子音波形を保持。後続母音は349.23 Hz。78000フレームからの再開結果が一括合成と一致。自然さや他の子音は未評価。次はシンガーと後続母音を切り替え、子音前後の処理を併用して比較する。

[母音から先行子音への接続](../examples/sdk/offline-singing/join.md) を develop の d52d8f785 で検証。Windows で check_join.py と関連4件が通過。「さす」の主旋律で境界の振幅差が135から10に低下。子音中央の2000サンプルは一致し、母音の音高466.16 Hzを維持。自然さと他の子音は未評価。次は s の長さを変え、後続母音への接続を測定する。

[語尾の音高](../examples/sdk/offline-singing/coda.md) を develop の 728ec9181 で検証。Windows で check_coda.py と関連6件が通過。ノート終端を越えた母音で主旋律466.16 Hz、下声369.99 Hzを実測。語尾の s はPythonで6000フレームの発音区間を確認し、Nodeでは未対応診断と無音を確認。自然さと実時間動作は未評価。次は後続ノートの先行子音への接続を検証する。

[声部別の終端と余韻](../examples/sdk/offline-singing/voice-ends.md) を develop の faf60e951 で検証。Windows で check_voice_ends.py と関連5件が通過。四声の余韻を残し、1拍長い五声目だけを追加合成。全186480フレームが計算値と一致。別の試験では下声の余韻のみが残る最後の230フレームを確認。実DAWと実時間処理は未検証。次は最終ノートを越える音素のPCMを検証する。

[WAV開始位置の固定](../examples/sdk/offline-singing/origin.md) を develop の e026b9a4b で検証。Windows で check_origin.py と関連5件が通過。四声目の先行子音で自動開始が21000から18000フレームへ移動。18000に固定すると追加時の合成は1件、削除時は0件。四声の全138960フレームが一括合成と一致。実DAWと実時間動作は未検証。次は後から終わる声部を加え、共通終端と余韻を検証する。

[三声の並べ替え](../examples/sdk/offline-singing/trio.md) を develop の f58e52c2e で検証。Windows で check_trio.py と関連5件が通過。声部IDで照合し、追加した中声だけを合成。順序反転では合成要求0件。下声のエンジン切替と中声の差分編集がそれぞれ全体再合成と一致。4声以上と実DAWは未検証。次は声部追加で共通のPCM開始位置が動く場合を検証する。

[二声の同期とミックス](../examples/sdk/offline-singing/held-duet.md) を develop の f7bc32d03 で検証。Windows で check_duet.py と関連4件が通過。主旋律3音と下声2音を別エンジンで合成し、余韻を含む135960サンプルが計算値と一致。下声の差分編集も全体再合成と一致。実DAWと実時間動作は未検証。次は3声とルーティング順の変更を検証する。

[歌手切替と持続母音](../examples/sdk/offline-singing/switch.md) を develop の d022beb01 で検証。Windows で check_switch.py と関連5件が通過。5言語のタグを含む2声で主旋律の3音に同じ発音を選択。下声を再利用し、歌手を戻すと両WAVが元と一致。自然さと実時間処理は未評価。次は両声部の母音を同時に展開して確認する。

[長い母音の展開](../examples/sdk/offline-singing/sustain.md) を develop の 78d73d4c8 で検証。Windows で check_sustain.py と既存9件が通過。120→60 BPM、先行子音62.5 ms、3音の母音を含む2声で、各エンジンのWAVがノート別入力と一致。自然さと実時間処理は未評価。次は明示したIPA候補と歌手切替の併用を検証する。

[メリスマ](../examples/sdk/offline-singing/melisma.md) を develop の 3def8e1f9 で確認。Windows で check_melisma.py、check_timing.py、check_choices.py、check_mapping.py と厳格合成を実行。上声3音の実測は293.67、359.46、433.69 Hz。同音高の3音は単音のWAVに一致。自然さ・他社製品・実時間は未検証。次は1件の母音イベントが複数音符にまたがる場合の明示的な対応を検討する。

[音素の分割と統合](../examples/sdk/offline-singing/timing.md) を develop の 415018cf8 で確認。Windows で check_timing.py、既存の7試験、厳格合成とWAV比較を実行。2つの子音は各3,000フレーム。テンポ変更をまたぐ分割、先行子音を含む統合、元のミックスへの復帰を確認。自動配分・複数音符・聴感・実製品・実時間は未検証。次は複数音符にまたがる発音のノート対応を調べる。

[声部別の発音選択](../examples/sdk/offline-singing/choices.md) を develop の 2e6eeead7 で確認。Windows で check_choices.py、既存の6試験、CLI事前確認と厳格合成を実行。上声のみ部分合成し、下声を再利用。両WAVが一括合成と一致し、選択解除で元のミックスに復帰。自動読み・声調・自然さ・外部製品・実時間は未検証。次は音素数が異なる候補に発音時刻を明示する方法を検討する。

[シンガー切り替えと音素変換](../examples/sdk/offline-singing/mapping.md) を develop の fed0565bf で確認。Windows で check_mapping.py、既存の5試験、--inspect と --strict --ipa-map を実行。5言語タグの明示IPAを2声で処理し、各4音素を近似。切り戻し後のミックスはバイト一致。読み推定・声調・聴感・他社製品・実時間は未検証。次は複数の言語候補を明示選択する例を検討する。

[母音の先読み](../examples/sdk/offline-singing/lookahead.md) を develop の 76d655669 で確認。Windows で check_lookahead.py と既存の4試験および --strict --reuse を実行。2編集・4 WAVと保存状態が一括合成に一致し、照合区間の1バイトの差を拒否。自然さ・他言語・実製品・実時間は未検証。次は声の切替時の明示的な音素対応を検証する。

[状態を引き継ぐ歌声合成](../examples/sdk/offline-singing/continuous.md) を develop の 0cc3ca11f で確認。Windows で check_continuous.py、check_range.py、check_negotiation.py、check.py、--strict --reuse を実行。連続3編集、6 WAVと保存状態が一括合成と一致。実製品、聴感、多言語、実時間は未検証。次は先読みを伴う状態の扱いを検証する。

[歌声の部分合成](../examples/sdk/offline-singing/range.md) を develop の dcde75578 で確認。Windows の Python と Node.js の検査音で5編集・10 WAVが一括処理とバイト一致。check_range.py、check_negotiation.py、check.py と --reuse を実行。改変PCMを拒否。実製品・歌唱品質・実時間・処理時間短縮は未検証。次は音素間で状態を保持するエンジンの引き継ぎを調べる。

[歌声合成の能力照会と遅延補正](../examples/sdk/offline-singing/negotiation.md) を develop の e0c75f71e で確認。Windows の Python と Node.js を声部別に接続し、先読み64、模擬遅延256、余韻960フレームで両母音が24,000に整列。check_negotiation.py と check.py、照会・厳格モードの例を実行。実機・聴感・多言語・実時間は未検証。次は部分合成で前後の音素を確認する。

[オフライン歌声接続例](../examples/sdk/offline-singing/README.md) を Windows で検証。Python と Node.js の2系統で先行子音、テンポ変更、2声のPCM配置と音高変化を確認。検査音を使用し、歌唱品質・多言語の読み・実時間処理は未評価。次は遅延補正を検証する。



長休符の候補を保存済みの区切りを保って検出できるようにしました。Windowsで両SDKの楽譜テスト各39件と6小節の例を確認しました。

公開仕様 OSTF 6.0.0 と開発仕様 D6-113 を同じ8ファイルで検証しました。公開 SDK 1.1.25 と開発版で再オープンし、2声、8小節、拍子変更、反復後の発音位置を確認しました。開発版は旧拡張を保持し、明示的な移行と表示損失の診断に対応します。

長休符をSDK独自の拡張から標準の範囲記号へ移行し、両SDKで旧スコアの読み込みと新しいスコアの一致を確認しました。

両SDKで2音の間の4小節を長休符にまとめ、解除すると元の6小節のスコアとバイト単位で一致しました。

両SDKで6/8拍子の下声部を付点四分休符2つに分け、再生音符を維持しました。

両SDKで全音符をタイでつないだ四分音符4つに分割しました。発音は1回のままで、分割を解除すると元のスコアとバイト単位で一致しました。

両SDKでタイでつないだ3連符の2音目と3音目に臨時記号を付け、四分音符の3分の1と3分の2の位置を保ち、再生時の発音は1回のままでした。

両SDKで3小節にまたがるファ♯を再生上の1音に保ち、2か所の小節線の直後に丸括弧と角括弧の臨時記号を付けました。

両SDKで注意喚起の臨時記号を3つ付け、解除すると元のスコアとバイト単位で一致しました。

両SDKでソの直前にある2つ目の前打音にシャープを付け、7音の再生データを維持しました。

両SDKで7音の再生音符を保ったまま装飾音を4つ加え、同じスコアのバイト列を再現しました。

両SDKで強弱記号付きの7音の旋律にスラー2本と記号4個を付けた。解除するとヘアピンを含む元のスコアとバイト単位で一致した。

両SDKで7音の旋律に記号6個とヘアピン2本を付けた。すべて解除すると元のスコアとバイト単位で一致した。

両SDKで6小節のD.S. al Codaのスコアから1、2、3、4、5、2、3、6の順に発音を取得した。跳躍を解除すると元のバイト列に戻った。

両SDKで1番・2番括弧を含む5音のスコアから1、2、3、2、4、5の順に6回の発音を取得した。反復を解除すると元のバイト列に戻った。

両SDKで5/8拍子の弱起480 tickと終止小節720 tickを組み合わせた。終止小節を元に戻すとスコアのバイト列が一致した。

両SDKで8分音符2個の弱起と、2＋3、3＋2＋2の連桁を含む3360 tickのスコアを再現した。

両SDKで5種類の拍子を含む9840 tickのスコアを再現し、8分音符41個と連桁16組を確認した。

両SDKで16分音符4つを2つずつに分けた。アーカイブを開き、自動生成に戻してから再分割すると元のスコアとバイト単位で一致した。

実音、B♭管、E♭管の表記を両SDKで切り替えた。演奏ノート7音は変わらず、B♭管に戻すと元のバイト列に一致した。

調号変更をまたぐタイ付きのド♯をレ♭に書き換え、両SDKで演奏ノート9音が変わらないことを確認した。

大譜表の右手の三連符と左手の五連符が480 tickでそろうことを確認した。休符に音を入れ、取り消すと元のバイト列に戻った。

両SDKで演奏ノート10音とタイ3本を含む付点のピアノ例を再現した。タイと付点を切り替えても演奏ノートは変わらなかった。

ピアノ大譜表でタイ付きの中央のドを上段に移し、両SDKで演奏ノート12音が変わらないことを確認した。編集を戻して再適用すると保存バイト列が一致した。

同じ五線の2声を別トラックに保存し、OSTFPを両SDKで再読込した。下声の持続音を変更しても上声の7音は変わらなかった。

両SDKで小節線をまたぐ三和音を同じバイト列で保存し、各音のタイ、第三音の変更、新規OSTFPの再読込を確認した。既定では従来どおり重なる音を拒否する。

SDK 1.1.17を正式公開した。公開した配布物7点を再取得し、公開候補の検証結果と一致することを確認した。 [正式リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.17) · [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49853159393) · [公開証跡](../../../releases/receipts/SDK-1.1.17.json)

外部素材IDが重複する場合と同梱素材IDに衝突する場合を開封診断で区別した。WindowsのC・Python・JavaScriptで原因・対象ID・位置を照合し、元のOSTFPと検証済みスコアの保持を確認した。

3言語の受入試験に、外部素材5件の診断が一つのOSTFPに混在するケースを追加した。Windowsで原因・対象ID・位置の一致、旧ハッシュでの拒否、修正後の再開封、スコアのバイト列保持を確認した。

外部素材の authorizationRequired が欠落・false・数値のときに、開封時検査が対象素材IDとManifestの項目位置を返すようにした。WindowsのC・Python・JavaScriptで不正な宣言3件と従来の復旧4状態を照合した。1.1.17の公開候補とは別に管理し、統合後に3環境で検証する。

SDK 1.1.17の候補に開封診断と任意プリセット復旧の受入試験を収録した。元の実装コミットではWindowsとUbuntuで4状態と保存済みCompの24ケースを照合した。候補の配布と互換性はSDK 1.1.16を基準に3環境で再検証する。

公開後の配布CIで、付随文書の例外に互換性の問題が見つかった。従来の documentId を復元し、開封時検査では引き続き該当リージョンを特定する。

任意の外部プリセットについて、未指定・ハッシュ不一致・復旧・撤回をC・Python・JavaScriptで照合する。Windowsでは4ケースを通過し、OSTFP原本とスコアの同一性を確認した。

SDK 1.1.16の公開後、開封診断の変更で公開APIのソース参照行が移動した。全ファイルを展開した状態で索引と4言語版を再生成した。最初のUbuntuネイティブ受入は通過した。配布ジョブは古いAPIリンクで停止したため、修正コミットで再検証する。

SDK 1.1.16を正式公開した。公開した配布物7点を再取得し、公開候補の検証結果と一致することを確認した。 [正式リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.16) · [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49821492190) · [公開証跡](../../../releases/receipts/SDK-1.1.16.json)

Windowsの再現試験で、ミュート指定の不備2ケースについて3言語で編集とレンダーを拒否した。Cクライアントは検証済みのスコア概要とOSTFP原本を保持した。

Windowsの引き継ぎ試験で保持レンダー24ケースを確認した。不正なミュート指定2ケースではC・Python・JavaScript間で診断の位置と原因が一致した。

WindowsのPackage C引き継ぎ試験で保持レンダー24ケースを通過した。ミュート指定の欠落と文字列の誤指定は、どちらもProduction内の項目を特定し、OSTFP原本を保持した。3環境の統合検証は次回のdevelop統合後に行う。

保存済みCompのCI集約では、8ケースについて候補一覧の有無、試聴の可否、原本保持と診断の位置を照合する。Windowsの実測レポートを受理し、診断の項目を個別に変えた30ケースを拒否した。3 OSでの実測は次回の開発ブランチ統合時に記録する。

WindowsのMSVCビルドと既存のCクライアントで、保持レンダーの22ケースを確認した。チャンネルの不一致はコンプの参照箇所を示し、保存済み選択とミュート設定の矛盾はリージョンの該当項目を示す。どちらもOSTFP原本を保持する。検証証拠と統合手順はSTATUS.jsonに記録した。

保持レンダー候補を確定できない場合に、未登録のリージョン・採用コンプと、テイクグループの所属先になれないチャンネルを区別して表示する。WindowsのC・Python・JavaScript復旧確認では、保持レンダー20ケースと原本保全を照合した。

WindowsのexFATで参照ホストからOSTFPとWAVを新規保存できるようにした。保存・交換後の再読込、同時書き込みの片方だけが成功すること、既存出力の維持と一時出力の消去を確認した。WAV側は明示されたPythonリーダーで保存を確定する。

保持レンダー候補を省略する場合に、保存済みテイクやコンプへの重複所属を知らせる補足診断を追加した。未変更のCクライアントを使うWindows受入で、重複した参照の位置とリージョンID、元アーカイブの保全を確認した。
SDK 1.1.16候補のmacOSネイティブ試験は通過した。3環境の集約では、試験用OSTFPに追加したZIPメンバーの実行時刻と作成OSが変わり、4ケースの原本SHA-256が一致しなかった。試験素材のメタデータを固定し、候補の正確なコミットで再検証する。

SDK 1.1.16を公開候補として準備した。1.1.15の配布物を直近の互換性基準にし、候補自身の3環境で配布と受入を確認する。

公開済みSDK 1.1.15の配布物と現行SDKを照合し、Pythonの呼び出し形式592件と、旧版・開発版をまたぐチェックポイントの保存・復元を確認した。配布CIが検出したScore APIの翻訳不足を補い、4言語版を再生成した。

3環境の受入報告に保存済みコンプの候補IDの検証を加えた。実測したWindows報告を受理し、候補やケースの欠落、リージョンIDの差し替え、重複した原本ID、復号前の試聴許可など7種類の改変を拒否した。

GitHub ActionsのLinux・Windowsで、移設したPackage C SDKを使うOSTFP素材復旧試験と保存済みコンプの照合が通った。配布検証が検出したAPIリファレンスのずれを、現行のSDK宣言から再生成して修正した。macOSのネイティブ試験は実行待ち。

Package C ABIが、所属とミュートが整合する保存済みテイクグループについて、採用コンプの出力を保持レンダー候補の保存リージョンIDに含めるようになった。Windowsでは未変更のSDK 1.1.15 Cクライアントで採用・未採用をPythonとJavaScriptに照合し、重複所属のある入力では一覧を保留した。コンプ区間とVisitの評価はエディション対応リーダーで行う。

Package C ABIの開封レポートに、通常リージョンの保持レンダー候補を特定する情報を追加した。Windowsの未変更1.1.15 Cクライアントで16ケースを検証し、確認できた候補の情報がPython・JavaScriptと一致すること、テイクグループでは一覧の確定を保留することを照合した。

保存済みレンダーが未採用のミュートされたコンプだけを参照する場合は試聴候補なしと判定する。採用済みのコンプは追加確認が必要な候補に残る。Windowsで未変更のSDK 1.1.15 Cクライアントを使い、採用・未採用を含む16ケースをPython・JavaScriptと照合した。

保存済みレンダーがミュートされた通常リージョンだけを参照する場合に、Package C・Python・JavaScriptが同じ試聴不可の理由を返すことを確認した。Windowsの未変更1.1.15 Cクライアントから新DLLを呼び、14ケースとミュートしていない対照を照合した。

開発版JavaScript CLIは、新規出力をハードリンクで確定できない場合に、ハードリンク対応の書き込み可能な出力先を案内します。WindowsでexFATへの新規保存、入力欠落、NTFSの既存出力をそれぞれ試験し、入力の診断と上書き拒否を確認しました。

開発版のPython変換CLIでWindowsのexFATに新規保存できるようにした。出力と原本を照合し、既存出力の保持、同時保存の片方だけが成功すること、一時出力が残らないことを確認した。SDK 1.1.15の候補とJavaScript CLIの出力条件は従来どおり。

SDK 1.1.15のCI配布物を隔離したWindows x64環境で使い、Linux・macOS・Windowsが保存したCLAPサイドチェーンの試験入力を再生した。44.1 kHzと48 kHzの全6ケースで、各8点のカーブと8ステレオフレームのPCMが一致した。カーブを変更した対照入力は拒否した。

SDK 1.1.15のCI配布物をWindowsの隔離環境に導入した。JavaScript CLIの新規保存はexFATでハードリンク作成を拒否され、同じ操作はNTFSで成功した。出力先の条件を4言語のガイドに追記した。

必須付随文書付きのOSTFPを照合し、Windows Media Foundationで48 kHzの30,000フレームを読み取った。PCMはTransitの受入証拠と一致した。付随文書の識別情報が異なる証拠と古い照合値を拒否し、既存出力を保持した。

照合済みOSTFPと受入記録の2つのSHA-256を適合マトリクスに保存し、再検証時に同じ値を使うようにした。Windows x64でTransitの実収録をマトリクスに取り込み、48ファイルの照合と受入結果の再計算を確認した。

Transitの実収録を、事前に確認したOSTFPと受入記録のSHA-256を指定して再検証できるようにした。保存した素材、Undoと再読込の配置、左右の書き出しを照合した。この経路の検証結果には、ネイティブリーダーの観測に代わりOSTFPと受入記録から再計算した旨を記録する。

Transitへ渡したDAWprojectの元OSTFPを、Windows x64のC ABI 1、Python、JavaScriptで照合した。必須付随文書の位置、試聴に追加確認が必要な理由、古い承認の拒否、原本保持の判定が一致した。C ABIの文書読込には追加検証が必要で、PythonとJavaScriptでは検証範囲内の読込が可能だった。

別のWindows x64試験では、Transit 0.7.6のヌルオーディオ環境で今回のDAWprojectを直接開いた。クリップを12,000〜42,000フレームから0〜30,000フレームへ移動し、Undoで元の位置に戻した。保存したプロジェクトを別プロセスで再読込した。48 kHzの保存済みモノラル素材は参照PCMと一致し、ステレオ書き出しは想定の-3 dB適用後に左右とも最大誤差1.12e-8以内だった。

必須の受入記録付きの出力を、Windowsの独立DAW 2実装で過去に収録したDAWprojectと照合した。Applicationの版だけを比較から除くと、WAV、配置、ルーティングが一致した。既存の保存・再読込の証跡を再検証し、48 kHzの12,000〜42,000フレームを確認した。

DAWproject変換で必須の受入記録を照合し、変換レビューにその文書が原本に残ることを記録した。同じ音声を使う従来のDAWprojectとZIP全体がバイト一致し、48 kHzの12,000〜42,000フレームの配置を確認した。

SQLite参照ホストで必須付随文書の照合結果と復旧音声の選択を同じ改訂に保存した。別接続で30,000フレームのPCMを照合し、Undoで音声と照合結果が消えることを確認した。原本は保持し、未承認・古い承認・プリセットの欠落を拒否した。

同じ必須の受入記録付きOSTFPをPythonとJavaScriptの参照ホストで開き、保存済みWAV、PCM、Tickからフレームへの対応が一致した。JavaScript側で古いアーカイブ承認、異なる受入記録、未対応の文書種別、既存の出力先を拒否することも確認した。

参照ホストで必須の受入記録を解釈し、OSTFPと外部で確認した記録のSHA-256が揃った場合に保存済み音声を再評価できるようにした。承認範囲のWAVが一致し、古い承認、埋め込み文書との差異、範囲外のリクエストでは既存出力を保持した。

未知の付随文書とメタデータが必須の場合、C・Python・JavaScriptの開封診断が文書ID、ZIP内のパス、Manifestのrequired欄を返すようにした。任意と必須を3言語で照合した。意味を確認できない参照ホストは試聴を拒否し、入力OSTFPと既存WAVを維持した。

埋め込み素材のsizeBytesが実データ長と異なる場合に、C・Python・JavaScriptで素材ID、ZIP内のパス、Manifest内の欄を揃えた。長さとSHA-256が両方異なる場合は長さを先に報告する。原本は保持でき、検証済みスコアの概要も読み取れる。

同じOSTFPのスコア・付随文書・素材でSHA-256不一致を個別に作り、C・Python・JavaScriptで照合した。既存のZIPメンバーパスに加え、manifestPointerでManifestの宣言位置を返す。3言語で原本保持と読込拒否が一致し、スコアが正常なケースではスコア概要も照合した。

HPSSの共有・静的ライブラリをCMakeでインストールできるようにした。Windows x64のMSVC Releaseで、移動したインストール先から別のCプロジェクトを構成し、両構成でPCMの再構成を確認した。Linux・macOSでの導入試験は未実施。

両SDKで2小節にまたがる旋律の保存結果がバイト単位で一致し、再編集と対応外入力の拒否を確認した。

Pythonのオフライン例で単音の指定区間を移調できる。付属WAVの中央300 msを300セント上げ、出力を523.28 Hzと測定した。前後のPCMは原音と一致した。

SDK 1.1.15を正式公開した。Windows・Ubuntu・macOSで配布とネイティブ受入を検証し、再取得した配布物7点のサイズとSHA-256が一致した。 [正式リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.15) · [公開証跡](../../../releases/receipts/SDK-1.1.15.json) · [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49766046306)

埋め込みスコアのハッシュ照合後に、C・Python・JavaScriptでスコアの版と形式を検査する。3言語とも、版の不一致はスコア内の /version、形式の不一致は /format を指す。原本はそのまま保全できる。

未対応のOSTFPパッケージ版と、パッケージに適合しないスコア版の宣言を、C・Python・JavaScriptの参照ホストで照合した。診断の位置はそれぞれ `/packageVersion` と `/score/version`。どちらも保存済み原本の保全を許可し、読込と編集などの操作を止める。

同じOSTFPをC・Python・JavaScriptで照合した。必須プリセットの欠落、同じ長さでハッシュが異なるプリセット、評価後に差し替わったZIP、壊れたZIPで診断と原本保持が一致した。復旧後、Cは付随文書の追加検証を要求し、PythonとJavaScriptは読込可能を返す。

Package C ABI 1の同じ呼び出しで、評価済みのOSTFPのSHA-256と開封結果を照合できる入口を追加した。古い承認はアーカイブ展開前に診断し、正しい承認で従来と同じ開封結果になることをWindowsで確認した。参照クライアントの既存オプションから新しい入口を呼び、指定した素材がなくても古い承認を先に診断することを確認した。CIに3環境で診断と保全可否を照合する証跡を追加し、旧版の証跡は従来どおり検証できることを確認した。

SDK 1.1.14を正式公開した。Windows・Ubuntu・macOSで配布とネイティブ受入を検証し、再取得した配布物7点のサイズとSHA-256が一致した。 [正式リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.14) · [公開証跡](../../../releases/receipts/SDK-1.1.14.json) · [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49748253548)

承認済みの復旧音声をWindowsの独立DAWに配置し、適用・別プロセスでの再読込・DAWのUndoをマスター出力で照合した。適用と再読込の収録が一致し、Undo後は無音の許容差内だった。

復旧音声をホストの現在の改訂から読み取り、48 kHzと96 kHzのプロジェクトフレームに配置した。3種類のブロック分割でPCMが一致し、Undo後の改訂では無音になった。

SQLite参照ホストで復旧音声の承認とプロジェクト改訂を結び付けた。音声選択とUndoを一度の保存で確定し、別接続の同時適用やUndo前の承認を拒否する。

JavaScript参照ホストでPythonが承認した書き出し内容を照合し、素材や出力のバイト列が変わると適用前に拒否する。新しい出力だけを作るため、既存ファイルを保持する。

復旧した音声やネイティブ状態の書き出しに確認ハッシュを追加した。受信側一覧や認可した素材が評価後に変わった場合、既存出力とOSTFP原本を保持し、必要素材の欠落と古い評価を区別できる。

公開SDK 1.1.13で再生コールバックの待機照合を共通化した。Windowsの別プロセスから取得した44件は、89回のコールバックの内側に完全に収まらなかったため、観測範囲外として保存した。カーネルの独立収録はWindowsのプロファイル権限で拒否された。

SDK 1.1.13を正式公開した。Windows・Ubuntu・macOSで配布とネイティブ受入を検証し、GitHubから再取得した配布物6点のサイズとSHA-256が一致した。 [正式リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.13) · [公開証跡](../../../releases/receipts/SDK-1.1.13.json) · [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49734225156)

復旧音声を途中で有効化する同じ受入素材で、計測用CLAPを使った資源カウンターの証跡を追加した。Transitで97コールバック中88回の再生をPCMと照合し、再生中はDebug CRTの確保・解放とホストプロセスI/Oの増加が0件だった。未校正の対照を拒否し、活動がある対照は検出した。

第二のDAWでも同じOSTFPの必須プリセット復旧を再生中に適用し、取り消し、再オープン、遅延適用を独立したプロセスで収録した。Transitの無音デバイスを48 kHzで動作させ、4回とも43,000ステレオフレームを照合した。遅延適用ではフレーム18,432で音声が現れ、それ以降が別途取得したオフラインPCMと一致した。

必須プリセットの復旧、取り消し、再オープンを独立DAWのマスターで収録した。Windows x64、WASAPI 48 kHzで各43,000ステレオフレームを照合し、復旧と再読込では対象の30,000フレームの非ゼロPCMが完全に一致した。取り消し時は全区間で無音判定の上限内だった。

同じOSTFPを第二のDAWに直接渡すと拒否され、開いていたセッションは保持された。SDKで復旧しDAWprojectとして渡すと1トラックを取り込めた。Windows x64で43,000フレームを書き出し、−3 dBのセンターパンを適用した期待値と最大約1.09e-8の差で一致した。

必須プリセット復旧を再生へ適用するマスターPCM検証を追加した。公開SDK 1.1.12で同じ30,000フレームを再生成した。照合器は合成対照で検証し、実DAWの収録はまだ得られていない。

SDK 1.1.12を正式公開した。Windows・Ubuntu・macOSで配布とネイティブ受入を検証し、GitHubから再取得した配布物6点のサイズとSHA-256が一致した。 [正式リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.12) · [公開証跡](../../../releases/receipts/SDK-1.1.12.json) · [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49723141801)

Package CとREAPER・Transitの復旧証跡を公開SDK 1.1.11のwheelとともに受入ZIPへまとめた。別ディレクトリで展開してオフラインで44ファイルの照合と再検証を行い、証跡を1バイト変更した対照を拒否した。

Package Cの必須プリセット復旧証跡をWindows x64のREAPER 7.86とTransit 0.7.6の保存済み収録に結び付けた。両方の配置はフレーム12,000から42,000までで、復旧WAVのSHA-256が一致し、各DAWの再オープン前後のPCMも一致した。

同じ線形オートメーション付きOSTFPで、必須プリセットの指定、取り消し、再指定をPackage CとPython・JavaScriptで照合した。Windows x64では取り消し後に処理を拒否し、再指定後の30,000フレームのWAVが最初のWAVとバイト単位で一致した。

配布受入に、必須プリセットの復旧でオフラインDSP処理が可能になった後に、指定を取り消して同じ出力先へ再試行する対照を追加した。Windows x64の1.1.11でPythonとJavaScriptの診断が一致し、OSTFP原本と書き出し済みWAVを保持した。

OSTFPの代替WAVをオフラインで再現する参照例にDSP事前診断を追加した。Windows x64でPythonとJavaScriptが、遅延、途中からの切り出し、必須プリセットと線形オートメーション、任意外部素材の4例で事前診断とPCMの一致を確認した。グラフのサンプルレートが異なる入力を拒否し、既存WAVを保持した。

Windows x64のC ABI・Python・JavaScriptの参照ホストでOSTFPの必須プリセットを復旧し、代替WAVを照合した。指定を取り消した場合は再書き出しを拒否し、ZIPコメントだけが変わった場合は外部素材を開く前に拒否した。原本と保存済みWAVを保持した。

SDK 1.1.11を正式公開した。Windows・Ubuntu・macOSで配布とネイティブ受入を検証し、GitHubから再取得した配布物5点のサイズとSHA-256が一致した。 [正式リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.11) · [公開証跡](../../../releases/receipts/SDK-1.1.11.json) · [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49710334866)

Portable DSPのC ABIに、コンプレッサーの検出入力とブロック構成を事前に確認するAPIを追加した。PCMやハンドルを渡さず、設定不備の項目と必要な作業領域を調べられる。

PCMなしで直列Portable DSPのオフライン処理可否を調べる事前診断をPythonとJavaScriptに追加した。レンダーと同じ検証を使い、検出入力の幅とポートID、資源上限を確認する。

公開版SDK 1.1.10で独立2 DAWのサイドチェイン収録を再生し、44.1 kHzの8191フレームと48 kHzの131069フレームをPython・JavaScript・C ABIで照合した。PythonとJavaScriptのSDK版が異なる場合は再現結果を拒否する。

正式配布のSDK 1.0.0では、ステレオ主入力にモノラル検出入力を渡すと両言語でSDK.INVALID_ARGUMENTを返した。検出入力もステレオにした対照は1.0.0と1.1.10の両方で同じFloat32出力になった。

CLAPサイドチェインの入力を事前に用意し、コールバックだけを計測するx86-64参照試験を追加した。正規化数と非正規化数を順序を入れ替えて各2回計測し、PCMとホストの浮動小数点設定の復元を照合する。

WindowsのCLAPサイドチェイン性能警告を同じ公開版バイナリで再現した。外部バリデーターは全件試験6回中1回、単独試験6回中2回で警告を返した。拒否時にもバイナリとログのSHA-256、終了コード、拒否理由を記録する。

PythonとJavaScriptのOSTFP開封APIで確認済み原本のSHA-256を指定できるようにした。Windows x64でZIPコメントだけを変更した対照を使い、C ABIと同じ診断を返すこと、原本の保持は可能で開封と素材検査は停止することを確認した。

音源復元のJavaScript参照例に、実DAWの収録なしで繰り返せる配布試験を追加した。公開済みnpmとwheelで、2ホスト分の合成データと6件の拒否対照を照合した。

SDK 1.1.10を正式公開した。Windows・macOS・Ubuntuで配布とネイティブ受入を検証し、GitHubから再取得した配布物5点のサイズとSHA-256が一致した。 [正式リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.10) · [公開証跡](../../../releases/receipts/SDK-1.1.10.json) · [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49691627870) · [リリースノート](releases/SDK-1.1.10.md)

保存済みの音源復元をJavaScriptでも検証できる参照例を追加した。Windows x64の独立2ホストで、許可済みプリセットと再オープン後のPCMがPythonの結果と一致した。変更済みOSTFP、素材の欠落・不一致、別の保存状態、再オープン後に変わった音声、別プリセットで変わらない音声を拒否した。

SDK 1.1.10候補の旧ビルドはCIの28件を通過したが、同梱のインストール例が1.1.9を指していた。案内を修正し、CIに配布ファイル名との照合を追加した。

Package C ABI 1の開封プレビューでも、照合済みのスコアのパス・版・曲名・PPQ・識別情報をscoreOverviewに返す。Windows x64で既存のCコンシューマー、Python、JavaScriptを使い、必須素材の欠落・不一致・復旧を比較した。次はdevelopのLinux・macOSの受入試験で照合する。

PythonとJavaScriptの開封レポートで、外部素材が欠けても、照合済みスコアの概要を任意で取得できる。スコアのパス、曲名、版、PPQ、ハッシュを返し、プロジェクト全体の読込可否を別に示す。

代替レンダーが存在しないリージョンや別の音源を使うリージョンを指す場合、Package Cは対象の代替レンダーIDとregionIdsの位置を返す。照合済みスコア概要は読み取れる。 [復旧手順](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

代替レンダーのリージョン参照とProduction照合値の欠落について、PythonとJavaScriptでもCと同じ診断コード・原因・文書パス・JSON Pointer・対象IDを返す。

代替レンダーがProductionに未宣言の音源を指す場合、C・Python・JavaScriptの開封診断はaudioAssetIdの位置と代替レンダーIDを返し、試聴を止める。

代替レンダーの音源がProductionに存在しても、対応するManifestバインディングがなければ、C・Python・JavaScriptはaudioAssetIdの位置を示して試聴を止める。

代替レンダーが音声以外の素材や、存在しない機器・グラフ・入力チャンネルを指す場合、C・Python・JavaScriptは該当項目と代替レンダーIDを示し、試聴を止める。

代替レンダーでリージョンIDが重複する場合は2回目のregionIds要素を、終了Tickが上限を超える場合はcoverageを、C・Python・JavaScriptが開封診断で示す。

代替レンダーが近似または著者申告を宣言する場合、C・Python・JavaScriptは該当項目を示して追加確認を求める。保存リージョンが空の代替レンダーは読み取れるが、試聴候補にはならない。

音源復元結果の照会で、事前確認したOSTFPのSHA-256を指定できる。実測証跡の原本が異なる場合は、DAWのキャプチャを再検証する前にSDK.STALE_ARTIFACTを返す。

SDK 1.1.9を正式公開した。Windows・macOS・Ubuntuで配布とネイティブ受入を検証し、GitHubから再取得した配布物5点のサイズとSHA-256が一致した。 [正式リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.9) · [公開証跡](../../../releases/receipts/SDK-1.1.9.json) · [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49662079058) · [リリースノート](releases/SDK-1.1.9.md)

SDK 1.1.8を正式公開した。Windows・macOS・Ubuntuの配布とネイティブ受入を検証し、GitHubから再取得した配布物5点のサイズとSHA-256が一致した。次は、ZIP内メンバーの欠落や代替レンダーがない場合の診断を3環境で照合する。 [正式リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.8) · [公開証跡](../../../releases/receipts/SDK-1.1.8.json) · [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49628917916) · [リリースノート](releases/SDK-1.1.8.md)

SDK 1.1.7を正式公開した。Windows・macOS・Linuxの配布検証が成功し、公開された5点を再取得してサイズとSHA-256を照合した。規格はOSTF 6.0.0。公開候補の確定後に別ブランチで検証したOSTFP開封診断とPortable DSPの変更をdevelopに統合した。統合後の3環境の配布検証が次の確認項目となる。 [正式リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.7) · [公開証跡](../../../releases/receipts/SDK-1.1.7.json) · [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49589873266)

SDK 1.1.6を正式公開した。Windows・macOS・Linuxの配布CIが成功したコミットをタグに固定し、公開された5点を再取得してサイズとSHA-256を照合した。OSTF規格は6.0.0。Package C ABI 1の開封プレビューで、素材、スコア、制作文書の診断と原本の識別情報を確認できる。 [正式リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.6) · [公開証跡](../../../releases/receipts/SDK-1.1.6.json) · [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49563466075)

必須プリセット復旧後の双方向再開封で、初回保存、再保存、Undo後のアーカイブを配布CIの証跡に残す。Windowsでは両ホストの保存結果が一致し、2回目のUndoが初回保存をバイト単位で復元した。比較器は片方向の欠落、プリセットやUndoの差し替え、OSの誤記を拒否した。 [受入手順](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

保存済みレンダーを宣言するPortable DSP文書にProductionのSHA-256がない場合、Cの開封診断で対象文書と該当位置を示し、開封と試聴を止める。原本の識別情報と照合済みスコア概要は引き続き取得できる。 [再現手順](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

Ubuntuの配布CIが検出したAPIリファレンス6ファイルのサンプル行リンクを再生成した。ネイティブ集約ではZIP破損、Manifestと版宣言、通常の音源と試聴用レンダーの区別を必須にした。Windowsの実測報告を受理し、欠落・書き換えを加えた12件を拒否した。 [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49653001552/job/152930629792)

ネイティブ受入の集約レポートに、JavaScriptで再開封したWAVの照合を必須とした。WindowsとUbuntuのCI成果物をダウンロードし、両方でPythonのプレビューと同じ96,044バイトとSHA-256を確認した。JavaScriptの記録欠落、ハッシュ不一致、無効なバイト長は両環境のレポートで拒否した。 同梱ファイルの欠落3件と重複宣言1件についても、3環境の集約で診断位置と操作可否を確認する。Windowsの実測報告を受理し、欠落や書き換えを加えた10件の報告を拒否した。 Productionの素材参照がない場合に、Cの開封プレビューが保存済み音声の試聴を不可と判定するようにした。WindowsでPythonとJavaScriptと同じ理由が返り、試聴候補のあるプロジェクトでは引き続き再生前の確認が必要だった。 通常のWAVリージョンと保存済みの代替レンダーを区別した。WindowsでC・Python・JavaScriptが通常の入力を代替レンダーとして提示せず、明示した代替WAVは従来と同じバイト列で再開封できた。

公開済みSDK 1.1.7のwheelと現行開発版で作った2種類の受入報告を使い、同じOSTFPをPythonとJavaScriptで再開封した。必須のプリセットとWAVを照合し、保存済みWAVをバイト単位で再現した。宣言版を書き換えた報告はWAVを書き出す前に拒否した。C受入試験にも独立したJavaScript再開封を組み込んだ。 PythonとJavaScriptのTools参照ホストで、初回読込時にプロジェクトの上限を適用する。Windowsで、上限超過とファイル欠落を検出し、元のファイルと既存のSQLiteチェックポイントを保持した。 Tool応答中に作業ファイルが欠落または差し替わった場合も、両参照ホストがプレビューを拒否する。Windowsで競合した状態を保持し、Undoが増えないことを確認した。 復旧して保存したOSTFPをPythonとJavaScriptで相互に開き、2回目の編集をプレビュー・保存してUndoした。Windowsで両方の保存結果が一致し、初回保存を完全に復元できることを確認した。 2回編集したOSTFPの再読込を公開済みSDKでも照合した。1.0.0のJavaScriptは外部素材なしの保存結果を開けた。1.1.7のJavaScriptとPythonは、ホストから必須プリセットを渡した復旧後の保存結果も開き、アーカイブとスコア、添付ファイルの識別情報が一致した。 必須プリセットの復元前に、前回の検査と同じOSTFPかを確認する。WindowsのCLAP参照ホストでZIPコメントだけが異なる場合の起動前拒否を検証し、正しい組み合わせでは復元後のPCMが保存前と一致した。 TransitとREAPERの既存の音源復元記録を、採取時のOSTFPのSHA-256に固定して再検証した。両方で再開封後のPCMが記録と一致し、ZIPコメントだけを変更した入力はDAWのデータを読む前に拒否した。

素材が欠けているOSTFPや対応外の版を開く前に、Manifestのパッケージ版とスコア版をPythonとJavaScriptでも照会できるようにした。宣言版と検証済み版を分け、開封の判定は従来どおり行う。SDK 1.1.7で公開物の検証に使った重複コピー5点、45,763,296バイトをCドライブから削除した。正本と公開証跡を保持した。 未対応のパッケージ版と、対応するパッケージ版とのスコア版不一致をCが区別するようにした。WindowsでC・Python・JavaScriptが両方の原本を保持して開封を拒否し、スコア版不一致の診断が一致した。

統合版の配布CIで、Portable DSPのC例に必要なヘッダーの収録漏れと、移設したPackage Cの再現試験でPythonの相対パスが解決できない問題を修正した。Windows x64で再検証し、展開したDSP受入ZIPのCTest 2件、Python 75件、JavaScript 82件が通過した。統合版の3環境CIは次の確認項目。 [修正前のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49614888989)

Production文書のチャンネル配列にオブジェクト以外の値がある場合に、その位置を開封診断で返すようにした。Windows x64のC・Python・JavaScript参照ホストは、同一のOSTFPに対してproduction.jsonの/channels/1とSDK.INVALID_MANIFESTを返した。原本の識別情報は一致し、Cでは検証済みスコア概要を読めた。 同梱のスコア・付随文書・素材がZIP内にない場合に、Cの開封プレビューでManifestの宣言位置と対象IDを返すようにした。Windows x64の参照ホストでC・Python・JavaScriptの診断と原本の識別情報が一致した。Cの従来の素材検査は引き続き開封を拒否する。LinuxとmacOSでの検証は今後行う。 ManifestのJSON破損とパッケージ版・スコア版の欠落を、WindowsのC・Python・JavaScript参照ホストで検証した。元の識別情報を保持し、開封と後続操作を止めた。Cの開封結果は版宣言の位置を示し、従来の素材検査のエラーも維持した。 WindowsでZIP末尾を欠いたOSTFPを確認し、C・Python・JavaScriptが同じ原本識別情報を返して開封を拒否することを確認した。従来の素材検査用C APIのエラーステータスも照合した。 [再現手順](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

同梱の制作文書や音声の照合に失敗しても、SHA-256と構造を照合済みのスコア概要をC開封プレビューから読めるようにした。スコア自体のハッシュ不一致や構造不正では概要も拒否し、プロジェクト全体の開封と再生は止めた。 [再現手順](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

C参照ホストで指定素材が読めない場合と読込上限を超えた場合に、素材IDと入力内の位置を返すようにした。Windows x64で先頭・2番目の未読込と上限超過を検証し、C・Python・JavaScriptの診断が一致した。 [再現手順](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

Windows x64でC SDKをインストール後に移設し、ソースツリー外のCコンシューマーから原本照合を確認した。再コンパイルしていない旧Cコンシューマーを新旧DLLで実行し、必須素材の欠落時と照合成功時に返るレポートがバイト単位で一致した。 [再現手順](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

C参照ホストに原本OSTFPのSHA-256照合を追加した。前回と同じバイト列では従来の開封レポートが返り、ZIPコメントだけを変更した原本では素材ファイルの読込前にPythonと同じ診断が返った。 [再現手順](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

CTestにCLAP収録の波形照合と第三者バリデーターを追加した。Windows x64の関連5件が通過した。バリデーターのDebug計測ではデノーマル（非正規化数）入力の処理時間について警告が1件出た。 [再現手順](../sdk/portable-dsp/README.md#check-a-traced-planar-chain-in-a-host)

収録用CLAPに共通DSPチェーンをつなぎ、48 kHzの参照ホストでタイムラインのフレーム0から96,000ステレオフレームを照合した。フレーム位置と波形の検証コマンドを追加した。独立DAWの隔離起動は収録開始に至らなかった。 [再現手順](../sdk/portable-dsp/README.md#check-a-traced-planar-chain-in-a-host)

CLAP参照ホストが既存ゲインプラグインのパラメーターIDを取得し、フレーム位置を指定したイベントを渡した。ホスト側のローパスとディレイをつなぎ、Windows x64で3種類のサンプルレートと4種類のブロック分割の波形、およびリセット後の無音を同じ期待値で照合した。 [再現手順](../sdk/portable-dsp/README.md#build-the-optional-clap-gain-effect)

Windows 11 x64のWASAPI参照ホストで、インストール済みDebug DLL（Portable DSP C ABI 1）のステレオ平面DSPチェーンを動かした。44.1・48・96 kHzで各64ブロックの波形が計算値と一致した。各レートでDebug CRTの確保・解放、プロセスの読み取り・書き込み・その他のI/Oは0件だった。出力は無音を送信し、波形は送信前に比較した。実ホストでの長時間処理と物理出力の照合は別途確認する。 [再現手順](../sdk/portable-dsp/README.md#run-the-planar-chain-in-wasapi)

インストール済みDebug DLLを外部Cプログラムから呼び、ゲイン・ローパス・ディレイの共有素材を12通りの構成で検証した。波形とリセット結果を照合し、処理ブロックごとにDebug CRTのメモリー確保・解放とプロセスのI/O操作を観測した。 [再現手順](../sdk/portable-dsp/README.md#build-and-run)

Cサンプルを別プロジェクトとしてビルドし、インストール済みの共有ライブラリを公開C ABI経由で検証した。CとC++で同じ入力・期待値を使い、3種類のサンプルレートと4種類のブロック分割で、ゲインイベントの位置、ステレオ出力、リセット後の無音を照合した。 [再現手順](../sdk/portable-dsp/README.md#build-and-run)

ゲイン、1ポール・ローパス、固定ディレイの準備済み処理を連結し、3種類のサンプルレートと4種類のブロック分割で計算上の出力と照合した。ゲインの適用フレーム、3フレームの遅延、リセット後の無音が一致し、処理中のC++メモリー確保・解放は観測されなかった。 [再現手順](../sdk/portable-dsp/README.md#build-and-run)

OSTFPの付随文書参照診断、素材復旧中のスコア概要、独立ホストでの保存済みWAV再現をSDK 1.1.7候補にまとめた。検証用ZIPの作成元情報を固定し、API資料のサンプル行リンクを再生成する。 [リリースノート](releases/SDK-1.1.7.md)

必須素材の欠落やハッシュ不一致でOSTFP全体を開けない場合も、内蔵スコアの検査に通ればC APIで概要を参照できる。必須プリセットの欠落とスコアの破損が重なった場合は両方を報告し、原本を保持した。 [再現手順](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

必須プリセットを照合後、JavaScript参照ホストがPython参照ホストと同じOSTFPを独立して開き直し、保存済みWAVを別ファイルに書き出した。WAVはバイト単位で一致し、改変した試聴レシートと差し替えた証跡を拒否した。 [再現手順](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

付随文書に保存されたスコアの文書IDと改訂IDを、OSTFP内のスコアと照合する診断をC・Python・JavaScriptで揃えた。IDが異なる場合はそれぞれのフィールドを示し、IDと指定素材が合う場合は開封前の確認を通過した。 [再現手順](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

Portable DSPとMusical Expressionのスコア参照について、版とSHA-256の不一致をC・Python・JavaScriptで照合した。診断は付随文書のID、格納先、該当フィールドを返す。原本は保持され、C APIからスコア概要を確認できる。 [再現手順](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

Musical Expression文書の制作セッション参照について、一致する場合と、古いSHA-256を参照する場合をC・Python・JavaScriptで照合した。不一致の診断に文書ID・パス・JSON Pointerが含まれ、スコア概要を参照でき、原本が保持されることを確認した。 [再現手順](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

ZIPの時刻だけを変更したコピーで、インストール済みPython SDKが同じ試聴レシートを再照合し、同じWAVを書き出せることを確認した。 [再現手順](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

DSP参照の修復後に、旧レシートでの試聴を拒否してWAVを作成しないことを確認した。更新したDSPを明示的に確認したレシートでは、保存済みWAVが修復前の試聴結果とバイト単位で一致した。 [再現手順](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

DSPの古い制作文書参照を別のOSTFPで修復し、指定済みプリセットを渡して再読込できることをC・Python・JavaScriptで確認した。拒否した原本と無関係な同梱ファイルはバイト単位で保持した。 [再現手順](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

Portable DSP文書が古い制作文書のSHA-256を参照している場合、C・Python・JavaScriptでDSP文書のID、パス、JSON Pointerを返すようにした。 [再現手順](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

1.1.6候補から分けた開発ブランチで、制作文書が参照するスコアの版とSHA-256の不一致を検出した。C・Python・JavaScriptで文書ID、パス、JSON Pointerが一致した。 [再現手順](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

OSTFP開封の診断改善をSDK 1.1.6候補にまとめた。C ABI 1の既存呼び出しを維持し、素材照合、スコアと制作文書の診断、復旧後の試聴を候補コミットの配布CIで確認する。 [リリースノート](releases/SDK-1.1.6.md)

Package C ABI 1に、パッケージとスコアの宣言版、原本保持と操作別の可否を返すプレビューを追加した。Windows x64で、必須プリセットの欠落・ハッシュ不一致・照合成功をPythonの診断と比較した。旧形式のスコア概要と未対応版の原本保持も確認した。任意プリセットの欠落・ハッシュ不一致・復旧成功で、C・Python・JavaScriptの診断コード、素材ID、JSON Pointerが一致した。欠落時もスコア概要を読める。Windows x64で旧C APIの出力がバイト単位で一致することを確認し、今回のコンパイル中間物10,376,080バイトを削除した。 次は3 OSのCIで照合する。不正なスコアを含むOSTFPの開封プレビューで、素材照合後にスコアの実際の格納先と診断を返すようにした。原本のSHA-256を返し、保存や実行に進める成功とは区別する。同梱スコア・付随文書・素材のハッシュがManifestと一致しない場合も、C APIが該当パスと原本の識別情報を返すようにした。さらに、制作文書のチャンネル一覧が不正な場合に3言語で格納先とJSON Pointerを確認した。C APIはスコア概要の可否を独立して返す。 [再現手順](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

同じOSTFPの必須プリセットについて、Package CとPythonが欠落・不一致・照合成功で一致することを確認した。照合後の試聴WAVはレビュー済みハッシュに一致し、古いレシートでは原本と既存のWAVを保持した。この試験を公開の受入コマンドと3 OSのネイティブCIに追加した。 [再現手順](SDK_ADOPTION.md#replay-the-detached-adoption-bundle)

JavaScript参照ホストの復旧後編集、実DAWでのプリセット再読込検証、CLAPサイドチェインの回帰試験と失敗時の証跡保持をSDK 1.1.5候補にまとめた。規格はOSTF 6.0.0。候補コミットの配布CIでWindows・macOS・Linuxを検証する。 [リリースノート](releases/SDK-1.1.5.md)

SDK 1.1.5を正式公開した。3 OSの配布CIが成功したコミットをタグに固定し、公開された5点を再取得してサイズとSHA-256を照合した。規格はOSTF 6.0.0。復旧後の編集案を受け渡す参照ホストと、プリセット再読込・CLAPサイドチェインの受入試験を公開した。 [正式リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.5) · [公開証跡](../../../releases/receipts/SDK-1.1.5.json) · [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49543040130)

素材復旧後のレビュー済みベロシティ編集とGain CLAPの浮動小数点設定復元をSDK 1.1.4候補にまとめた。OSTF規格の版は6.0.0。正式公開に向けて候補コミットを3 OSで配布検証する。 [リリースノート](releases/SDK-1.1.4.md)

SDK 1.1.4を正式公開した。3 OSの配布CIが成功したコミットをタグに固定し、公開された5点を再取得してサイズとSHA-256を照合した。規格はOSTF 6.0.0。素材復旧後のレビュー済み編集をプレビューとして公開した。公開済みSDK 1.1.3の照合済み中間ZIP3点を削除し、約58 MBを確保した。 [正式リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.4) · [公開証跡](../../../releases/receipts/SDK-1.1.4.json) · [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49530585634)

CLAPサイドチェインで非正規化数を16ブロック連続処理し、出力、入力バイト列、成功時と拒否時の浮動小数点設定の復元をWindowsで検証した。同一バイナリの独立validatorは全体で32件に合格し、タイミング試験だけの再実行4回は成功2回と警告2回だった。警告時もJSONと標準エラーをCIに残すようにした。 [検証手順](SDK_ADOPTION.md#retain-independent-clap-validation-with-sidechain-replay)

マップ済みプリセットを使った単音をWindowsの実DAWで保存し、別プロセスで再読込して再レンダーした。48 kHzのステレオ10,240フレームが完全に一致し、基準波形との差はPCM24の1量子以内だった。ホストの保存前後で12バイトのプリセット状態も一致した。2つのWAVだけで再読込を判定できる試験を追加した。 [再現手順](SDK_ADOPTION.md#instrument-preset-map-draft)

JavaScriptとPythonの参照ホストで、同じOSTFPを素材復旧から編集案の相互利用、保存、再読込、Undoまで検証した。保存したOSTFPがバイト単位で一致し、異なる編集案や競合する保存・Undoを拒否した。実DAWでJavaScript側の直接保存は未検証。次はこの試験を3 OSの配布CIで確認する。 [再現手順](SDK_ADOPTION.md#replay-the-detached-adoption-bundle)

Windowsの実DAWで、素材復旧後に承認したベロシティをMIDIテイクへ適用した。編集後とUndo後のプロジェクトを保存し、別プロセスで再読込してそれぞれのMIDIバイト列が一致した。競合後の古いUndoは検査で拒否した。 [再現手順](SDK_ADOPTION.md#replay-the-detached-adoption-bundle)

Python参照ホストで素材復旧後にプレビューを承認し、ベロシティ編集をSQLiteへ保存して再読込とUndoまで実行した。プレビューと異なるスコアや、競合する保存は拒否する。 [再現手順](SDK_ADOPTION.md#replay-the-detached-adoption-bundle)

必須素材の復旧後、レビュー済みスコアと一致するベロシティ編集をOSTFPの保存候補として生成できるようにした。TypeScriptとPythonで生成結果が一致し、Productionの参照更新、外部素材宣言と同梱素材の保持、再読込を確認した。 [利用手順](SDK_ADOPTION.md#replay-the-detached-adoption-bundle)

Windowsの実DAWからPython参照ホストを呼び出し、素材復旧後の編集前検査5件を実行した。原本、MIDIイベント、改訂、UndoとRedoの表示が保たれた。既存のUndoとRedoを実行でき、DAW固有のプロジェクトを別プロセスで再読込した後もMIDIイベントは一致した。 [再現手順](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

Package C ABIとToolsの素材復旧検査を再現コマンドにした。Windowsで必須プリセットの欠落、不一致、照合成功を比較し、原本の維持と編集提案前の停止を確認した。配布CIでは3 OSで判定が一致した。 [再現手順](SDK_ADOPTION.md#replay-the-detached-adoption-bundle) · [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49522587381)

素材復旧後の編集範囲検査をSDK 1.1.3候補にまとめ、3 OSの配布CIへ再判定の試験を追加した。Windowsの実DAW試験はプラグインの起動時スキャンで停止し、編集や再読込の結果は未確認。 [リリースノート](releases/SDK-1.1.3.md)

SDK 1.1.3を正式公開した。3 OSの配布CIが成功したコミットをタグに固定し、公開された5点を再取得してサイズとSHA-256を照合した。規格はOSTF 6.0.0。復旧後の編集範囲検査はプレビューとして公開した。旧版の照合済み重複コピー10点を削除し、約90 MBを確保した。 [正式リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.3) · [公開証跡](../../../releases/receipts/SDK-1.1.3.json) · [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49517167980)

素材復旧後の検査をJavaScriptとPythonのTools参照ホストに接続した。共通のOSTFPで、プリセットの欠落、不一致、照合成功、古い原本ハッシュ、読み込めないファイルを比較した。照合成功後は読み込みが可能になり、編集は依存関係のレビュー待ちとなった。全ケースで原本、Undo、出力先を保持した。次はこの再判定を独立した実ホストで確認する。 [再現手順](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

代替音声の受け取りで、読み込み時に確認したOSTFPのハッシュを指定できるようにした。古いハッシュは、素材やレシートを開く前に拒否する。SDK 1.1.1のPython配布版で試聴と復旧の回帰試験29件が成功した。正式公開後に重複したCIアーカイブ3点を削除し、約58 MBを確保した。

SDK 1.1.2候補とは別に、必須素材を復旧したOSTFPの編集範囲を検査できるようにした。TypeScriptとPythonの共通素材で、原本の同一性、欠落とハッシュ不一致の拒否、素材を照合した後も残るパッケージと依存文書のレビューを比較した。

REAPERとTransitの保存・再読込時の収録に対し、必須プリセットの復旧で得た代替WAVを照合した。対象区間は48 kHzのフレーム12000から42000までで、WAVのハッシュとレンダーの元データが両方で一致した。プリセットの欠落・内容不一致、古いOSTFP・レシートの指定は位置付き診断で拒否した。今回は保存済みの実ホスト収録を再利用した。

SDK 1.1.2を正式公開した。3 OSの配布CI全28件が成功したコミットをタグに固定し、公開された5点を再取得してサイズとSHA-256を照合した。規格はOSTF 6.0.0。次の編集範囲検査は別ブランチで記録した。 [正式リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.2) · [公開証跡](../../../releases/receipts/SDK-1.1.2.json) · [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49505370261)

JavaScriptとPythonの参照ホストで、利用者が指定した必須プリセットとWAVを検証し、同じOSTFPを再判定できるようにした。原本のハッシュは素材を開く前に照合する。共通素材で欠落、内容不一致、復旧、素材指定の取り消し、古い原本指定、開けないローカルファイルを検証した。復旧後も試聴、編集、レンダー、リアルタイム処理は個別の検査を必要とする。公開済みSDK 1.1.0のnpmとwheelでも再現し、SDK 1.0の呼び出し形式とネイティブDSP事前検査の9件を確認した。次はネイティブ参照ホストの素材判定を同じ受入素材で照合する。 [復旧手順](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

既存のWindows x64向けPackage C ABI参照ホストでも、同じOSTFPの素材判定5件、任意素材と重複指定の対照、原本のハッシュを照合した。配布CIが指摘したAPI参照ページの生成差分を修正し、次の候補で再検証する。

素材の復旧手順をSDK 1.1.1のパッチ候補にまとめた。OSTF 6.0.0を使用し、公開済みSDK 1.0の安定操作を継承する。配布検証は候補コミットに対して行い、正式公開は別途承認を受ける。 [リリースノート](releases/SDK-1.1.1.md)

SDK 1.1.1を正式公開した。3 OSの配布CI全28件が成功したコミットをタグに固定し、公開された5点を再取得してサイズとSHA-256を照合した。規格はOSTF 6.0.0。次のマイルストーンは別ブランチの代替音声の引き継ぎ。 [正式リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.1) · [公開証跡](../../../releases/receipts/SDK-1.1.1.json) · [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49496462261)

SDK 1.1.0を途中版の正式公開候補として準備する。規格の参照版はOSTF 6.0.0、公開互換性の基準はSDK 1.0.0。今回の検証済み範囲を候補に含め、各OSの配布検証とハッシュ照合後に正式公開する。

SDK 1.1.0を正式公開した。採用した規格はOSTF 6.0.0。Windows・macOS・Linuxの配布CIを通過した 55fd568e7f1d をタグに固定し、公開された5ファイルを再取得してサイズとSHA-256を照合した。MIDI 2.0の独立DAWでの保存・再読込、AU実ホストの適合範囲、リアルタイム安全性の追加検証は次期作業に残る。 [正式リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.0) · [公開証跡](../../../releases/receipts/SDK-1.1.0.json) · [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49470716425)

前候補 `5415c1543f20` のCIでは、Toolsの両参照ホストにおける同一ケースの照合が成功した。WindowsのDSP WAV検証は成果物をアップロードした後、8分の制限でキャンセルされたため、ジョブの上限を15分に調整した。SDK安定性ゲートが検出した6件のAPI署名差分について、追加引数や検査結果の変更を確認し、正確なダイジェストと互換性の根拠を `sdk/SCOPE.json` に記録した。ゲートの単体試験は5件成功。次はこの変更を含むコミットで配布CIを実行する。

WindowsのCLAP参照実装に、観測スレッドから待機チェーンを照会するオプションを追加した。Transitではミューテックス待ちの校正に成功し、48 kHzの201コールバックと96,000ステレオフレームを照合した。コールバックに対応付けられた待機サンプルは0件で、待機の有無は未判定。REAPERの試行では有効な収録を取得できなかった。

長時間サイドチェインの実測を、開くOSTFPの保存グラフに結び付ける受信前判定をPythonとJavaScriptに追加した。標準・厳格の両条件、旧方式、グラフIDの不一致、DSP文書の欠落、圧縮比の変更の6ケースで全JSON結果が一致した。圧縮比の変更ではDSP文書内の位置を返し、読み取りは可能な状態を維持した。

保存したPortable DSP圧縮グラフを、2つの独立DAWで実測済みの検出入力と照合した。Windows x64・48 kHzで各96,000ステレオフレームが、保存グラフとC ABIの両方で実測PCMに完全一致した。C ABIは488回と950回の実測処理分割を連続再生した。移設先でも再現し、DSP文書がない対照は拒否した。元の実測における厳格な活動条件は引き続き一方のホストで未達。

MIDI 2.0の保存・再読込収録をSDK受入マトリクスに追加した。参照ホストの実測記録を使う移設対照で、保存Clip File、順序付きUMP、8,000ステレオフレームのPCMが移設前後で一致した。再読込PCMの1バイト改変を位置付きで拒否し、別途指定したバイナリの照合も確認した。独立DAWでの配信成功は引き続き未確認。

MIDI 2.0の実機受入例に、保存プロジェクト、ホスト実行ファイル、CLAPバイナリと再読込前後の収録を同じレシートで照合するオプションを追加した。19件の回帰試験で差し替えとセッションの重複を拒否した。既存の参照ホストの配信成功と独立DAWの未配信も再現した。独立DAWでの保存・再読込をまたぐ配信成功は引き続き未確認。

SDKで同じOSTFPから入力を再構築し、保存済みPortable DSPグラフをREAPER 7.86のCLAPサイドチェインと比較した。Windows x64・48 kHzの3,000ステレオフレームは、接続時、切断時、Undo後、再読込後の各段階で完全一致した。対象は端末出力前の音声。途中版は検証済みの保存状態と素材の引き継ぎを候補とし、確定コミットに対する3 OSの配布試験を公開判定に残す。

保存したPortable DSPグラフで、DAWprojectに渡すサイドチェインの検出入力ありと無音の波形を計算できるようにした。既存のTransit取り込みと完全に同じDAWprojectを生成し、取り込み直後、動作中、検出解除、Undo、再読込の5記録がすべて保存グラフの波形と一致した。コンプレッサー比率の不一致は書き出し前にフィールド位置を返して拒否した。

TransitとREAPERで96,000フレームを新たに実測した。両ホストで検出入力とPCMが許容差内に収まり、観測したコールバックは期限内だった。今回の厳格な活動条件はTransitのプロセス活動の記録により拒否され、受信側のPythonとJavaScriptは最初のコールバック位置とカウンター値まで一致した。

保存グラフの起動前判定に、CLAPの端末観測を照合する入口を追加した。Windows x64の無音出力で48 kHz・480フレームを各300ブロック測定した。両経路で観測範囲内のヒープ確保とI/Oはゼロだった。CLAPは全ブロックが期限内で、C ABIは1ブロックが期限を超えた。別のCLAPモジュールを指定した観測記録は拒否した。

起動前判定で、読めないOSTFPまたは未対応のDSPグラフをライブラリ読み込み前に拒否するようにした。同一のC ABI 1バイナリに結び付いた端末記録では48 kHzがレート保持条件を満たし、96 kHzは端末の48 kHzへの変換で拒否された。独立2ホストの96,000フレームの音声比較は再現したが、コールバック中の活動を許さない条件は記録に基づいて拒否された。

検出入力の係数と幅を真偽値で指定する2ケースを、PythonとTypeScriptの両方で拒否した。Windows x64のC ABI 1を読み込む起動前判定で、正常な保存構成は一致し、異常な構成は元のノード順の詳細位置を返してエンドポイントの確認を省略した。

Portable DSPのオフラインレンダーで、不正な入力IDやノード、接続端点の位置を返すようにした。保存文書内の2番目のグラフを使った追加8件でTypeScriptとPythonのJSON Pointerが一致した。全43ケースで以前のローカル配布物とコード・メッセージ・正常時のPCMが一致した。

独立DAWのネイティブ保存・再読込の証拠を、同じスコアに基づく受信試験に結び付けた。MultitrackStudio Lite 11.4.2の2つの書き出しの演奏内容は一致したが、元のUMPに対してグループ、音高属性、イベント時刻の差があり、厳格モードは拒否した。埋め込みClip Fileの不一致には、メンバーパスとパケット位置を返す。

参照CLAPホストでMIDI 2.0の処理を実行し、ブロック分割と再読込の前後でPCMが完全一致した。同じスコアのREAPER保存記録を再検証し、MPEのノートとPCMが再読込前後で一致した。MIDI 2.0の対照記録では機能の未宣言とUMPの未配信を検出した。対象だけを変更したUMPの対照にはパケット位置とフレームをJSONで返した。

同じOSTFPを開き直し、MPEをFluidSynth 2.6.3、MIDI 2.0を参照受信器に渡した。Windows x64・48 kHzで両経路のPCMがそれぞれ再読込前後で完全一致した。MPEでは対象外の声部が完全一致し、MIDI 2.0では誤ったNote Indexを検出した。

同音高の2ノートが重なる同じスコアで、MIDI 1.0、MPE、MIDI 2.0の書き出し前判定を比較する参照例を追加した。インストール済みPython SDKで3.11.0と3.13.9のJSONが一致した。発音や実ポートへの配信は今回の判定範囲外。

受入ZIPを別の場所に展開し、同梱のwheelで同じMIDI診断を再現した。展開先で目録の822ファイルを照合した。

Windowsのローカル開発ツリーで、npmとwheelの総合配布検証が完了した。公開用に配置した18スキーマと規格本文の再生成、パッケージのSHA-256照合を確認した。正式版の判定には、公開候補として確定したコミットでWindows、Ubuntu、macOSの配布試験をそろえる。

複数トラックのネイティブ復元に失敗した場合、トラックごとに検証済みの代替WAVへ切り替えられるようにした。2種類の保存状態をCLAP参照ホストから非互換の対照プラグインに渡し、両方の拒否を確認した。SDK 1.0.0で両方のWAVをバイト単位で再現し、片方だけ拒否した場合は残りのネイティブ経路を選んだ。拒否記録の重複と別トラックの状態の差し替えは該当レシートの位置を返し、元のOSTFPと既存の出力を保持した。移設した受入ZIPから同じ出力を再現した。

試聴音声の不一致と保存状態の復元拒否を同じ2トラックの案件で照合した。前者の記録を引き継ぐ際は、元のアーカイブとレシート、プリセット、承認済みWAV、ノート、時間軸を確認した。REAPERとTransitで各DAWの形式に保存し、別プロセスで再読込した。48 kHz・PCM24の書き出し4件がレビュー済みの合計10,240ステレオフレームと完全一致した。26ファイルの受入ZIPを移設して結果を再現し、ハッシュを付け直したメディア参照、PCM、元の試聴レシートの改変を拒否した。

同じ混合ケースをREAPERのマスター直結経路で再生した。保存済み状態が現在の世代と経路に合い、切り替え境界に間に合った場合だけ、リードをネイティブ音源へ切り替えた。別プロセスで再読込しても同じ結果となった。遅延、未準備、旧世代、別経路の4対照ではリードの代替WAVを維持した。もう一方の代替WAVは全ケースで継続し、48 kHzで各30,720ステレオフレームを照合した。代替のみの区間は完全一致し、ネイティブに切り替えた区間の最大差はPCM24の1コードだった。73ファイルのZIPを移設して結果を再現した。

同じ混合ケースをTransit 0.7.6でも検証した。Windows x64のヌル音声バックエンドで48 kHz・512フレームのコールバックを使い、6ケースで各36,864ステレオフレームを照合した。遅延、未準備、旧世代、別経路では両方の代替WAVが完全一致した。初回と準備済みセッションの再読込後はネイティブ音源が1フレーム早く鳴り、未補正の最大差はPCM24の19,019コードだった。実測した時差を比較時に反映すると、リードとマスターの最大差は1コードで、もう一方のWAVの時刻は一致した。69ファイルのZIPを移設し、再検証した。サンプル単位で時刻が一致する切り替えと実機出力は未確認。

TransitのCLAP音源に届くMIDIイベントを、初回・再読込・遅延の3ケースで計測した。スコアの発音・消音はフレーム25,576・28,651で、音源への到着は3ケースとも25,575・28,650だった。差はセレクターに入る前に生じ、代替WAVを維持した対照でも音源の出力自体は同一だった。48ファイルのZIPを移設し、発音位置だけを1フレーム変えた記録の拒否も確認した。

サンプル単位の一致を求めるホスト向けに、復元の参照判定へ時刻を検証するオプションを追加した。同じ経路・保存状態・世代の証拠が境界までにそろわない場合は代替WAVを維持する。時刻が違う場合は最初の不一致の位置、期待フレーム、観測フレームを返す。Transitでは音源状態が一致していても時刻の証拠が間に合わない条件で、診断 source-timing-unavailable と、両方の代替WAVの完全一致を確認した。次は別のサンプルレートとブロックサイズで時刻を比較し、時刻が一致するネイティブ経路を実ホストで確認する。

WASAPIの実デバイスでも同じ時刻判定を確認した。128フレームを要求したが、実測のコールバックは480フレームだった。48 kHzのステレオ36,864フレームで両方の代替WAVが完全一致し、音源への発音・消音イベントは512フレームのヌル音声バックエンドと同じく1フレーム早かった。測定点はホストのコールバックで、出力端子の時刻は未計測。

44.1 kHzではデバイスとプロジェクトの両方にレートを設定し、実測441フレームのWASAPIコールバックを確認した。クリップ先頭から発音・消音までのスコア上の時間を換算した期待フレームは25,495・28,320で、初回も別プロセスでの再読込後も一致した。切り替え境界の前に時刻の証拠を取得できる条件ではなかったため、両方の代替WAVを維持した。セレクターとマスターの各PCMは再読込前後でビット一致し、33ファイルのZIPを移設して再現した。レートの改変と発音位置の1フレームの改変を拒否した。

44.1 kHzのTransitで事前試聴の時刻を利用し、初回と別プロセスでの再読込後の両方で、境界前にネイティブ音源への切り替えを確定した。参照アダプターは、保存先に由来するタイトルを除いて事前試聴と現在のプロジェクトが一致することを確認し、観測済みの発音・消音フレームを現在の経路に結び付ける。各36,864ステレオフレームを照合し、切り替え後はセレクターと音源の直接出力がビット一致した。もう一方の音声経路の最大差はPCM24換算で0.0625コードだった。音源・セレクター・マスターのPCMは再読込後もそれぞれビット一致し、66ファイルのZIPを移設して再現した。時刻証拠の世代、事前試聴のテンポ、代替WAVをそれぞれ改変した記録は拒否した。出力端子の時刻は未計測。

ネイティブ音源への切り替え前後の2区間を、WASAPIのプロセスループバックで照合した。準備通知後に再生し、44.1 kHzと48 kHzを別々に収録した。初回・再読込後の計4録音で、各録音内の2区間の時刻オフセットが一致した。最大振幅差は44.1 kHzで0.000424、48 kHzでは線形レート変換した参照との比較で0.003155だった。WASAPIが不連続を報告しなかった並行収録でも、区間間隔が変わった記録を検証器が拒否した。109ファイルのZIPを移設して結果を再現した。測定範囲はプロセスループバックで、物理出力の時刻は未計測。

同じ厳密時刻の条件を48 kHzのREAPERで確認した。事前試聴と本番のCLAP入力では発音・消音がフレーム25,576・28,651で一致した。有効な時刻証拠を使うと、初回・別プロセスでの再読込後ともフレーム24,576でネイティブ音源を選択した。発音を1フレームずらした証拠と証拠なしの対照では、両方の代替WAVが完全一致した。全ケースで各30,720ステレオフレームを照合し、54ファイルのZIPを移設して結果を再現した。時刻と試聴プロジェクトの改変を拒否した。測定範囲は音源とホストのコールバック。

REAPERのマスター測定用エフェクトは既定で出力を消音するため、実出力を調べる収録だけ通過モードを明示した。48 kHzのWASAPIで、初回と別プロセスでの再読込後の両方について、3つの再生区間とその間の無音を含む24,289ステレオフレームを照合した。プロセス単独の収録はホストとビット一致し、分離した出力デバイスの収録はWindowsの実測音量を適用すると最大絶対差8.36×10⁻¹⁰で、デバイス時計も連続していた。71ファイルのZIPの移設後に結果を再現し、無音区間のPCM改変を両方の収録で拒否した。測定範囲はデジタル出力で、物理端子は未計測。

凍結トラックの元ZIP4点から、REAPERの時刻条件、REAPERのWASAPI出力、Transitのプロセスループバックの各結果をSDK 1.0.0で一括再検証できるようにした。受入プロファイルでアーカイブのSHA-256とサイズ、記録時のホスト・アダプター・測定範囲を固定した。収録ZIPは一つずつ一時展開し、終了時に削除する。Windows x64で照合が通り、ZIPの取り違えと同サイズの1バイト改変を拒否した。収録元のローカルパスを含む可能性があるため、この原本はローカルの検証資料として扱う。

外部の開発者が再検証できるよう、保存済みの22プロジェクトを相対メディアパスへ変換し、RPPの収録機固有の書き出し先を除いた。相対位置にWAVを配置し、OSTFPとPCMの原本は維持した。移設前後のプロジェクトとスイートのSHA-256を記録し、時刻・音声・切り替えの3検証結果が一致することを確認した。56ファイルのZIPを独立したディレクトリーに展開し、インストール済みSDK 1.0.0でDAWを起動せずに再検証した。RPP、Transit、内包OSTFPのテキストに絶対パスを注入した対照も拒否した。

読み取り、未知データの保持、編集、オフラインレンダーを同じオファーに要求する受入例を追加した。読み取り専用オファーを選べる場合と、保持・編集を別のオファーに求める場合を確認した。範囲を限定した48 kHzステレオのレンダーは追加確認が必要となり、44.1 kHzモノラルはレートとチャンネル数の両方の位置を返して拒否した。チェックアウトとインストール済みSDK 1.0.0のPython・JavaScriptで4件の結果が一致した。仕様や公開APIの変更はない。

インストール済みのWindows C ABI DLLで、ゲイン・バイクワッド・ディレイの直列処理を確認した。48と96 kHzの各4・7フレーム分割でステレオ17フレームが参照PCMと一致した。計16回の処理区間で共有Debug CRTの確保・解放とプロセスI/Oの増分は0件だった。同期読み取りとヒープ操作の検出対照も確認した。

同じWindows C ABIの直列処理を別スレッドから観測した。各回48 kHz・128フレームで32,768ブロックを処理し、反復5回の観測115点で待機や不明状態は検出されなかった。既知のミューテックス待機と所有者は全回で検出し、処理区間に待機を挿入した対照は拒否した。観測点の間に起きる短い待機、Windowsの観測APIが扱わない待機、実DAWでの締切は未検証。

Windowsの待機チェーン試験を受入ZIPに同梱できるようにした。元ログと使用DLLのハッシュを照合してから、端末固有のパスを除いた観測行を保存する。オフラインで反復5回と待機を入れた対照を再計算でき、ログ、サンプルレート、反復回数、対照の待機件数を変えた4件を拒否した。

WASAPIの実機記録から、DSP処理時間と送出時の推定キュー余裕を別々に再計算できるようにした。48 kHzの出力に対してクライアントを44.1・48・96 kHzに設定し、各300ブロックを採取した。計900ブロックでDSPの予算超過、空キュー、推定キュー余裕の超過はなかった。無音として送出したため、実際の音切れはこの試験の対象外。

Windows x64の48 kHz WASAPIで音声を送出し、通常と送出遅延の対照を各250ブロック採取した。通常はループバックのステレオ96,000フレームと前後のガードが完全に一致し、DSP超過とキュー警告は0件だった。対照ではブロック80でキューが空になり、DSP超過が0件でも、想定したパルスの位置で両チャンネルがゼロになった。パケット時刻から推定したその位置は送出停止区間内だった。レポートをPCMのハッシュとともに再検証できる。次は移設可能な受入素材にまとめる。物理出力は未計測。

通常と送出遅延のWASAPI記録を受入ZIPに同梱した。別のディレクトリーに展開し、実行ファイルを起動せずに両方の照合結果を再現した。通常と対照を逆の順序で梱包する要求は、ZIPを書き出す前に拒否した。

モノラルのサイドチェイン入力を持つコンプレッサーでも、48 kHzのWASAPI出力に対し、48 kHzと96 kHzのクライアントで各300ブロックの時間を照合した。両方でDSP超過、空キュー、推定キュー余裕の超過は0件だった。PCMは無音送出前に照合した。次はサイドチェインを反映したステレオPCMをループバックで採取する。

48 kHzのWASAPIでモノラルのサイドチェインを持つコンプレッサーを動かし、検出入力で減衰するパルスと元の振幅を保つパルスを含むステレオ96,000フレームが完全に一致した。送出遅延の対照ではブロック80でキューが空になり、相対フレーム33,120でパルスが欠落した。通常と対照は受入ZIPから再検証できる。計測範囲はプロセスループバックまで。

同じサイドチェイン試験を44.1 kHzのクライアントと48 kHzのミックスで実行すると、レート変換が有効になり、最初のパルスの振幅が完全一致の条件を満たさなかった。受入ZIPに不一致記録とFloat32収録を同梱し、別のディレクトリーから最初の差を再現した。差の位置を改変した報告書は拒否した。

44.1 kHzで2つのDAWが採取したCLAPコールバックに対し、C ABIに各ホストと同じブロック境界を与えて出力を直接照合した。いずれもステレオ8,191フレームがビット単位で一致した。左右の入れ替えはフレーム0、検出入力の切断と1フレームの遅延はフレーム1,025で検出した。比較は受入ZIPとローカルのC ABIライブラリーで再現できる。

WindowsのVST3参照ホストで、48 kHzのモノラルと44.1 kHzのステレオを別プロセスで再読込した。元のOSTFPと検出入力のゲインを編集したOSTFPの計4件で、有効な主入力と補助入力、主出力、処理後の状態バイト、720フレームのPCMが再読込前後で一致した。ステレオの実測では、左右の入れ替え、検出入力の切断、1フレームの遅延をいずれも検出した。保存した証拠の補助入力幅、状態バイト、プロセスIDを改変した3件は再検証時に拒否した。

独立したVST3対応DAWに44.1 kHzのステレオ主入力、モノラル検出入力、保存状態を取り込んだ。検出入力のプリフェーダー接続を切断し、Undoで復元して保存済みプロジェクトを別プロセスで開いた。有効・Undo・再読込の720フレームは参照ホストの実測PCMと左右とも完全に一致した。切断時は出力が変化し、保存したコンポーネントとコントローラーの状態は4件とも元のバイト列を保持した。受入証拠の再検証では、プロセスID、タップ位置、モジュール、コントローラー状態の改変をそれぞれ拒否した。

同じOSTFPを2つの独立したVST3対応DAWで検証した。一方はモノラルの補助入力を使い、もう一方はステレオ幅の補助入力を要求した。後者の試験用モジュールでは補助入力の2番目を未接続とし、そこに信号が入った場合は処理を拒否した。44.1 kHzの有効・切断・Undo・別プロセスでの再読込の4段階で、両ホストのステレオ720フレームがバイト単位で一致した。各ホストが使ったモジュールの識別情報とバス交渉記録を保持し、異なるモジュールを同一バイナリーとして比較する要求を拒否した。

同一のVST3モジュールで2つのDAWの補助入力を収録した。一方は720フレーム中360フレームでモノラル検出信号を2番目にも複製し、もう一方は2番目を全区間で無音にした。無音または同一信号だけを受け入れる試験用ビルドで、両ホストの有効・切断・Undo・別プロセスでの再読込の4段階がそれぞれ720ステレオフレームでバイト単位に一致した。独立した補助入力信号と、ハッシュを更新した改変済み入力収録は拒否した。

入力収録を無効にしたWindows x64の参照ホスト試験も実施した。44.1 kHzは32,765フレームを各配線258回、48 kHzは131,069フレームを各配線1,033回のコールバックに分割した。無音と複製の両配線でモノラル検出時のPCMにバイト一致し、処理中のDebug CRTの確保・解放とプロセスI/Oのカウンター増加はいずれも0だった。校正では両レートで確保・解放・同期読み込みを各1回検出した。CTestは7件、受入リプレイのPythonテストは11件通過した。ブロッキング待機、実DAWでの処理期限、物理出力は未検証。

共通VST3バイナリーを使い、Windows x64で2つのDAWのソフトウェア連続再生を44.1 kHzで測定した。REAPERはフレーム4,096から112回、Transitは先頭から70回の処理を照合した。共通の28,669フレームで左出力のPCMが参照とバイト一致した。処理本体の最長時間はそれぞれ3.3と10.0マイクロ秒で、ブロックの再生時間を超えた処理は0件だった。受入ZIPを別フォルダーへ展開して結果を再現し、検出入力、再生位置、入出力のブロック境界を個別に改変した対照例3件を拒否した。

左右出力を同じコールバック境界で採取できるようにした。48 kHzのデバイス再生では、REAPERとTransitで先頭から32,765フレームの左右PCMが参照にバイト一致した。処理本体の最長時間はREAPERが4.4マイクロ秒、Transitが3.7マイクロ秒だった。44.1 kHzのソフトウェア再生でも共通28,669フレームの左右が一致した。49ファイルの受入ZIPを別の場所で再検証し、右出力の改変・切り詰めとデバイス記録欠落を拒否した。今回の測定地点はプラグイン出力で、物理出力とDAW全体の処理期限は未検証。

48 kHzで同じ再生のVST3出力とWASAPIプロセスループバックを照合した。Transitでは32,765フレームの左右のサンプル値が一致し、右のバイト差はゼロの符号だけだった。REAPERではマスター出力の左右のサンプル値がVST3出力に一致したが、ループバックは先行の測定で信号範囲が928フレーム短く、マスターも収録した再測定では先頭512フレームの線形ゲインに一致した。どちらも照合区間にパケット異常フラグはなかった。45ファイルのZIPを別の場所へ展開して照合結果を再現し、厳格な照合ではREAPERを不合格とした。プロセスIDと収録準備時刻の改変も拒否した。

## 2026-12-18 SDK 1.1.26を正式公開

配布物6点のSHA-256が一致しました。公開済みnpmとwheelを使い、受入ZIPで再オープンとUndo後のWAV一致を確認しました。

<a id="2026-12-18-independent-distributions"></a>
## 2026-12-18 独立配布

[公開チェックリスト](../../../releases/APPROVAL.txt) · FEATURES.tsv · Keys 0.24.0 · Windows x64 MSVC · 48000 samples · energy 113.58265251 · 2/2 ZIP.

[HPSS + Portable DSP 2026.12.18-rc.1](../../../releases/receipts/Independent-2026.12.18-rc.1.json) · GitHubプレリリース · 5c1cc1f30 · Windows x64 · C 1/1 · C++ 6/6 · SHA-256一致 · 1,460ファイルを整理し、318,184,008バイトを確保。

## 2026-12-18 Keys 0.24.0

[Instrument DSP](../../../../sdk/instrument-dsp/README.md) · C++17 · Windows x64 · テスト合格。WAV 30件が一致。負荷計測18条件の一部で処理期限を超過。次はCPU時間を分けて測定します。

## 2026-12-18 受入ZIPで復元判定からUndoまで検証

隔離インストールした開発版で復元前判定14条件を再実行しました。同じ受入ZIPでPython・JavaScript・Package Cの異常入力7件、プリセット再指定、再オープン、Undoを照合しました。原本と既存の保存先を保持し、復旧後のWAVが一致しました。

## 2026-12-18 ネイティブ状態の復元を事前判定

PythonとJavaScriptのPlugin APIで、プラグインの不在、形式やID・版の違い、有効状態、状態素材の欠落、古いZIP、名前空間など14条件の結果が一致しました。元のOSTFPと保存状態の識別情報を維持しました。

## 2026-12-18 配布ZIPからOSTFP試験を再現

1.1.26の配布候補と同じnpm・wheelを使い、7件の保存済み代替音声の診断をPackage Cと照合しました。プリセット復旧後のWAVは再読込とUndo後に一致し、ZIPの誤ったハッシュと改変したOSTFPを拒否しました。

## 2026-12-18 SDK 1.1.26 配布候補

SDK 1.1.26の候補は、保存済み代替音声と補足文書への紐付けの診断を揃えます。候補コミットで3 OSの配布物と互換性を検証します。

## 2026-12-18 代替音声一覧の型違いを診断

Windows x64のC ABI、Python、JavaScriptで、代替音声一覧の型違いと不正な項目の位置を照合しました。保存済み音声に関する31ケースと、プリセット復旧後に同じWAVを再現する試験が通過しました。

## 2026-12-18 保存済み音声の範囲オブジェクトを検証

試聴範囲が欠落または文字列の場合、Windows x64のC ABI、Python、JavaScriptで代替音声IDと範囲のJSON Pointerが一致しました。保存済み音声に関する28ケースと、プリセットの復旧後に同じWAVを得る試験が通過しました。

## 2026-12-18 保存済み音声の試聴範囲を検証

開始Tickが欠ける場合と、長さが文字列の場合に、Windows x64のC ABI、Python、JavaScriptが同じ代替音声の範囲を示して試聴を拒否しました。保存済み音声に関する26ケースと、プリセットの取り消し・再指定後に同じWAVを得る試験が通過しました。

## 2026-12-18 付随文書の素材紐付けを診断

Windows x64のC ABI、Python、JavaScriptで、必須と任意の supplement および metadata を対象にした4件の誤った紐付けを拒否しました。Manifestの行、素材ID、原本とスコア概要の参照可否が一致し、紐付けを持たない付随文書の既存動作も試験しました。

## 2026-12-18 SDK 1.1.25 正式公開

SDK 1.1.25を正式公開した。Windows、Ubuntu、macOSの配布とネイティブ受入が通過し、公開URLから再取得した6ファイルの長さとSHA-256が一致した。OSTFP受入素材、期待する診断結果、再現手順も配布した。

## 2026-12-18 SDK 1.1.25 配布候補

SDK 1.1.25の配布候補を準備した。OSTFPの診断、記譜プレビュー、独立ホストのCLAPシーク検証を収録する。公開済みの規格は6.0.0のままとし、同じ候補コミットで三環境の配布とネイティブ受入を検証する。

## 2026-12-18 OSTFP紐付けの欠落と重複を診断

Windows x64のC ABI、Python、JavaScriptで、未宣言の素材ID、参照先文書の欠落、同じ素材の紐付けの重複を識別できました。3経路で該当するManifestの行、素材ID、拒否理由が一致し、原本とスコア概要を参照できました。従来の厳格なC ABIは3件とも拒否し、出力を変更しませんでした。

## 2026-12-18 OSTFP素材種別の診断

DSP文書の素材にExpression用の種別を指定した場合、Windows x64のC ABI、Python、JavaScriptでManifestの紐付け位置、素材ID、拒否理由が一致しました。修正前のDLLでは誤った種別を見落としていました。原本とスコア概要を保持し、対象操作を拒否することを確認しました。既存の外部素材の再検査と保存済み音声の試聴も通過しました。

## 2026-12-18 歌声合成の内部プレビュー

develop の e5995aea7 を基に [Python 歌声合成例](../examples/sdk/singing/README.md) を追加。OSTF 6.0.0 の3声を Windows で check.py と preview.py により確認。各5秒、24 kHz、16 bit。先頭の単声 D4 は両音色で推定292.68 Hz。聴感と外部エディターへの取り込みは未確認。次は明示された子音の先行発音を扱う。規格・公開APIは変更なし。

## 2026-12-18 — 保存した音声の再読込

素材のハッシュ、メディア形式、バイト長がManifestの紐付け先と食い違う3ケースで、C ABI 1・Python・JavaScriptが同じ診断コード、素材ID、紐付け位置を返した。原本の保持と検証済みスコア概要は利用でき、版全体の読込・編集・試聴・レンダーは拒否された。

ネイティブ読取のOS間照合で、移設後の復旧診断と三言語の開封診断が同じ原本・外部素材を指すこと、同じ素材IDを使う文書間で紐付けが混同されていないことを必須にした。以前の配布記録は従来の条件で再検証できる。Ubuntuの資料検査で古いと報告された公開API索引を4言語で再生成した。

移設したPackage Cの受入試験で、外部素材の復旧後に残る紐付け診断もスクリプト版と比較するよう修正した。Windows x64で5ケース、入力の対照2件、出力バッファ重複の対照2件、ローカルファイルの再検査が通った。

Package Cの素材診断をCore・Portable DSP・Musical Expressionにも広げた。3文書が同じ素材IDを使う場合、どれも未紐付けなら3件、DSPだけを紐付けるとCoreとExpressionの2件を報告した。C ABI 1、Python、JavaScriptで一致し、旧DLLはこの受入試験で拒否された。

Package Cの開封評価で、外部プリセットと音声を照合したあとに、Productionの未紐付け素材を報告するようにした。同じOSTFPを使い、Windows x64のC ABI 1、Python、JavaScriptで診断コード、メンバーパス、素材IDが一致した。原本ハッシュと照合済み素材の識別情報を維持し、再読込とUndoの回帰も通過した。

同じTransitプロセスのリハーサルで特定した音声スレッドを対象に、再生中シークの待機を59件サンプリングした。最短の問い合わせは28.9852 ms、最長の計測済みコールバックは0.2952 msで、対象区間に収まるサンプルは0件だった。シーク後のPCMは参照と一致した。より細かく観測するWPRは、この環境ではアクセス拒否で開始できなかった。

再生中シークの検証器にWindowsの独立待機観測を追加した。Null Audio実測ではシーク後のPCMが参照と一致した。採取した35サンプルのうち、対象スレッドのコールバック内に完全に収まるものは0件だった。待機なしとは判定せず、観測範囲と対象外の理由を出力する。

両ホストのシーク前後を校正済みのカウンターで再計測した。境界の2コールバックでは対象のメモリー確保・解放とI/Oの増加は両ホストで0件。Transitではシーク後の別のコールバック中にホストプロセスのその他I/Oが1件あった。DSP出力は両ホストで参照と一致し、QPCでコールバック間の時間を記録した。待機の原因と機器出力は未確認。

第2のWindows x64ホストでも再生中に先頭へ戻り、同じ復旧プリセットで48,000フレームが参照とバイト一致した。Null Audio構成で素材開始位置は4096フレーム。ホスト表示とプラグイン側のプロジェクト時刻を別々に扱い、明示リセットは観測されなかった。

再生を続けたまま先頭にシークし、Windows x64のWASAPIホストでシーク前の28,800フレームと、シーク後の48,000フレームを参照PCMとバイト単位で照合した。プロセッサーの明示リセットは記録されなかった。メモリー確保、ブロッキング、機器出力は今回の計測外。停止後の再開と再生中のシークを区別する検証器と再現手順を追加した。

Windows x64のCLAP参照ホストで、復旧プリセットを読んだ後の明示的なリセットを検証した。リセットなしでは冒頭の出力に履歴の影響が残った。リセット後は256・509フレーム分割で全48,000フレームのPCMと保存済みプリセットが検査前とバイト一致した。実DAWの再生中シークと、Linux・macOSでの今回の試験は未確認。

SDK 1.1.24を正式公開した。Windows・Ubuntu・macOSの配布検証が通過し、GitHub Releasesから取得した6点すべてのハッシュとバイト長が一致した。

WASAPIを使う別ホストでも再開後の48,000フレームが参照PCMと一致した。検証ツールは素材がプロジェクトの先頭にある場合も扱えるようにした。

復旧プリセットを使う独立ホストで、演奏途中に停止して先頭から再開した。再開後のステレオ48,000フレームは参照PCMと一致した。CLAPのリセット呼び出しは観測されず、誤った開始位置、再開なし、変更音声、期限超過は検査で拒否した。

検証用ZIPを展開して手作業で照合する代わりに、外部で照合済みのZIPハッシュを渡して一括検証できるようにした。初回と再読込後の4記録が参照音声と一致し、改変WAV、重複メンバー、誤った開始フレーム、OSTFPで宣言されていないプリセットを拒否した。

Windows x64で、同じ再梱包済みOSTFPと照合済みCLAPプリセットをREAPER 7.86のWASAPIとTransit 0.7.6のNull Audioで検証した。初回と別プロセスでの再読込後に、48 kHzのステレオFloat32全48,000フレームが参照PCMとバイト単位で一致した。各回のコールバックはREAPERが334回・144フレーム、Transitが94回・512フレームで、期限超過は0件だった。Transitのホストプロセスでは初回に1件、再読込後に12件のその他I/Oを観測した。ブロッキングの有無とTransitの物理出力は未計測。

SDK 1.1.24の配布候補を準備した。基準コミットのローカル検証では、TypeScriptビルドと両SDKの記譜試験各26件が通過した。候補コミットの3環境の配布検証と公開は未実施。

再梱包後のOSTFPを新しいハッシュで検査し、必要なCLAPプリセットを復旧した。256・509フレームの参照処理と、REAPER 7.86の初回・別プロセス再読込後の各334コールバックで、48 kHzの48,000フレームが参照PCMと一致した。DAWの実測ブロックは144フレームで、期限超過は0件だった。初回にホストのI/Oを観測し、ブロッキングの有無は測っていない。

Transitの保存セッションと素材を別フォルダーに移し、元フォルダーのWAVを一時退避して再読込した。48 kHzのFloat32出力は全36,000フレームが移動前と一致した。参照ツールは保存用WAVの欠落と1サンプル差を拒否し、32件の回帰試験が通過した。過去の検証ファイルとRust展開物5点はハッシュを照合してEドライブへ退避し、Cドライブの空きが89,710,592バイト増えた。

同じDAWprojectをTransit 0.7.6でも直接開いた。移動とUndoでフレーム12,000から24,000の配置が戻り、保存後の別プロセスでも復元した。前後のFloat32出力は全36,000フレームが一致し、パン則を考慮した参照との差は左右とも最大2.5e-8だった。

再梱包したOSTFPの外部音声をDAWprojectに書き出し、REAPER 7.86で保存・別プロセスで再読込した。48 kHzのモノラルPCM16全36,000フレームが両方の書き出しで一致し、フレーム12,000から24,000の音声と前後の無音を確認した。参照試験31件が通過した。

参照保存ツールにPackage Cの検査を組み合わせた。外部音声とプリセットの両方を必須とするOSTFPで、新しいZIPのハッシュと2素材の識別情報がPythonとPackage Cで一致した。音声が欠けた再試行は以前の保存を保持した。Cドライブの旧Rustライブラリ6点をEドライブへハッシュ照合付きで退避し、空き容量が49,319,936バイト増えた。

外部プリセットを照合してOSTFPを再梱包する参照例を追加した。公開SDK 1.1.23のPythonで保存した10メンバーの内容が原本と一致し、JavaScriptは新しいハッシュを指定すると同じ読込診断を返した。旧ハッシュ、素材欠落、不一致、既存保存先の拒否を確認した。Cドライブでは過去のRust中間ファイル4点（69,233,450バイト）を削除し、空きが51,748,864バイト増えた。

開発をSDK 1.1.23から再開した。Web受け取り例ではPCM報告書、元のOSTFP、サンプルレート、配置範囲をブラウザー起動前に照合する。公開済みPython wheelを隔離インストールし、試験30件とEdgeの44.1 kHz・48 kHzの実測照合が通過した。

## 2026-12-17 — 外部プリセットの復旧・再検査

> SDK 1.1.23を正式公開した。Windows・Ubuntu・macOSの配布・ネイティブ検証が通過し、GitHub Releasesから再取得した10点のサイズとSHA-256が一致した。公開照合の完了を区切りに、ユーザーの指示どおり自動開発を一時停止する。 [正式リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.23) · [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50043687368) · [公開証跡](../../../releases/receipts/SDK-1.1.23.json)

Cドライブの空きを確保するため、過去の native-media-check と overview-proof のRust増分コンパイルキャッシュ656件を削除した。削除対象は合計98,404,036バイトで、ビルド済みの実行ファイルと検証記録は保持した。

保存したDAWprojectを別々の場所からEdgeの個別プロセスで再読込し、WAVのバイト一致を確認した。44.1 kHzのモノラルPCM16は全88,200フレームが確認済みウィンドウと一致した。参照試験29件が通過した。

受け取り側のPCM比較にウィンドウ報告書のSHA-256指定を追加した。報告書自体を固定し、埋め込みPCMとそのハッシュを同時に差し替えた場合にも、出力音声を開く前に拒否した。同じ報告書で48 kHzの独立DAWと44.1 kHzのWeb受け取り側の保存済み出力を再照合した。

SDK 1.1.23の配布候補に外部素材の復旧、譜面編集、CLAPサイドチェイン再生の検証を収録する。規格は6.0.0のまま、SDK 1.0の安定9操作と既存ABIを互換性の検査対象にする。

配布CIでずれが見つかったJavaScriptとTypeScriptのアーカイブAPIリファレンスを再生成した。OSTFP引き継ぎ例の行が変わった箇所を修正し、4言語の参照リンクも更新した。過去のビルドのデバッグシンボル9件をEドライブへ退避し、コピーのSHA-256を照合してからCドライブ側の重複を削除した。76,001,280バイトを確保した。

配布CIのUbuntuで外部素材2点の復旧試験は通過した。その後、試聴引き継ぎ試験が追加診断を想定しておらず失敗したため、ローカル素材なしの初回診断と一致することも検査するよう修正した。配布結果の集約では、3環境の素材・原本の照合と、操作ごとの判定が揃うことを必須にした。

配布用のPackage C受入試験に、必須の音声とプリセットを別フォルダで指定し直して復旧する手順を追加した。Windowsでソースツリーから切り離して再現し、原本とスコアの識別情報を保持したまま、素材依存の操作が拒否から個別検査待ちに進むことを確認した。配布CIにも同じ試験を追加した。

Package Cの参照ホストでも、ローカル素材の読込に失敗したときに、原本の識別情報・スコア概要・操作別の可否を返すようにした。WindowsのC・Python・JavaScriptで、未配置のファイルが先頭・2番目の場合と容量上限を超えた場合を照合した。原本のハッシュが変わった場合は素材を開く前に拒否した。

外部素材を指定したファイルが見つからない場合と容量上限を超えた場合に、Python・JavaScriptの参照ホストが素材IDと入力位置に加え、原本の識別情報と操作別の判定を返すようにした。公開済みSDK 1.1.22で、同じOSTFPのスコア概要を保持し、正しい場所を指定して読み取りを再開できることを確認した。

同じ実行で収録したWindowsカーネルの生イベントを、サイドチェイン検証へ直接渡せるようにした。プロセス・QPC周波数・収録範囲を照合し、コールバックと対照試験のスレッドを自動選択する。このPCのWPRは採取開始をアクセス拒否（0x80070005）で終了した。生イベントの試験データで変換経路を検証し、独立ホストの実収録は未確認とした。

サイドチェイン再生の検証例で、Windowsカーネルの待ちとファイル読み取りを、PCMで照合したコールバックの小区間に突き合わせられるようにした。選択外のイベントを除外し、イベント欠落・スレッド範囲不足・対照マーカーだけの記録を拒否した。実ホストの連続再生でのカーネル採取は未確認。

8秒のサイドチェーン再生をWindowsの独立した待ち観測と照合した。待ちの対照試験は成功したが、185件のうちコールバック中に対象スレッドへ帰属できたサンプルは0件だった。この結果はコールバックの待ちの有無を判定できない。停止後にPCMの収録上限に達した場合は再生区間を照合でき、再生中の欠落や別プロセスの記録は拒否した。

別プロセスで開き直した独立DAWの48 kHz・8秒の連続再生で、全8回のしきい値変更と384,000ステレオフレームを照合した。各回750コールバックはすべてブロック周期内だった。コールバックスレッドのDebug CRT確保・解放は0件で、ホスト全体ではその他のI/Oを19件と45件観測した。スレッド別のI/Oと待ち時間は未測定。

96 kHzの2ホスト比較を、コールバック収録5件とFloat32書き出し4件のZIPにまとめた。別フォルダーへ展開して、イベント位置とPCMを元のホストやプラグインを起動せずに再照合した。ZIPのハッシュ不一致、余分なファイル、PCMと測定記録の改変をそれぞれ拒否した。

第2のDAWに96 kHzの試験素材とdBFSのしきい値を渡し、保存と別プロセスでの再読込を確認した。オフラインの1024フレームと144フレームのコールバックは、どちらもフレーム21120で変更し、比較区間の14,400フレームが一致した。第2のDAWで無音デバイスを使った実時間再生も、512フレーム単位で同じPCMを再現した。

同じしきい値とリリースの試験を44.1 kHzと96 kHzの独立DAWのオフライン書き出しに広げた。両レートで220 msのイベント位置と、保存後に別プロセスで開き直したコールバックのPCMが一致した。各書き出しの比較区間のFloat32 WAVもコールバックと一致した。音声デバイスでの再生は48 kHzだったため、別レートとしての受理を拒否した。

独立DAWの48 kHz再生で、フレーム10560のしきい値変更が144フレームのコールバック内のオフセット48に届いた。保存して別プロセスで再読込しても、位置と7,200フレームのPCMが一致した。検出入力はフレーム11040で無音になり、解析解との最大誤差は約1.49e-8だった。イベントを1フレーム遅らせた資料と、PCMを改変した資料をそれぞれ拒否した。

Windows x64のCLAP参照ホストでは、44.1、48、96 kHzで20 msのしきい値変更と30 msの検出入力の停止を照合した。各レートで一括処理と不均等なコールバックのPCMはバイト単位で一致し、解析解との最大誤差は約1.42e-8だった。別のDebug計測では各レート512回のコールバック中にCRTの確保・解放および同期I/Oは観測されず、計測用の対照操作は検出された。

公開済みSDK 1.1.22のWindows x64 C ABIで、44.1、48、96 kHzのサイドチェーン圧縮を検証した。アタック10 ms、リリース20 msの時間定数を各レートのフレーム数に換算し、20 msの設定変更を分割処理ではブロック先頭に置いた。各レートで分割前後のPCMバイトが一致し、全フレームが解析解と許容差内で一致した。

同じ素材をWindows x64のWeb Audioでも44.1 kHzで書き出した。終点の切り下げで [11025,38587) に配置され、末尾は無音だった。切り上げと41フレームの末尾があった前回のDAWとは別に、受信側の境界と88,200フレームのPCMを照合した。

受信ホストの44.1 kHz書き出しを照合した。48 kHzの配置 [12000,42000) は切り上げ後に [11025,38588) となり、末尾未宣言ではフレーム38588で拒否した。別書き出しの41フレームの末尾を明示した場合、88,200フレームの全PCMが一致した。

保存済みWAVを独立した受信ホストで再読込してレンダーし、JavaScriptのチェックポイント区間と48 kHz・96,000フレームをバイト照合した。無音区間の1サンプルを変更した対照では、不一致の絶対フレームを返した。

Pythonの試聴設定の読取をSQLiteの読み取り専用接続に切り替えた。存在しないパス、別のSQLite、SQLiteではないデータ、試聴行のないDB、不正なUTF-8についてPythonとJavaScriptの診断を比較し、ファイル作成も元のバイトの変更も起きないことを確認した。

JavaScriptの参照リーダーに、保存した試聴音声から絶対フレーム区間のPCM16を読み出す手順を追加した。先頭と末尾の境界、無音区間、0フレームをUndo前後でPythonとバイト照合した。

SDK 1.1.22を正式公開した。公開した配布物10点を再取得し、公開候補の検証結果と一致することを確認した。 [正式リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.22) · [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50003029927) · [公開証跡](../../../releases/receipts/SDK-1.1.22.json) · [外部素材の受入証跡](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.22/OSTFP-external-asset-acceptance.json) · [オフラインのプリセット復旧素材](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.22/OSTFP-offline-preset-acceptance.zip) · [独立ホスト間のネイティブ復旧素材](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.22/OSTFP-cross-host-native-recall.zip)

保存済み試聴設定の再検査で、PythonとJavaScriptがPCM16のサンプルレート、フレーム数、SHA-256を照合した。配置範囲だけを1フレーム伸ばし、ルートのSHA-256を作り直した保存を両ホストが拒否し、SQLiteとWAVを保持した。

SDK 1.1.22の配布候補を準備した。OSTF規格は6.0.0を維持する。候補のコミットに対する3環境の検証後に配布物を照合する。

同じ改訂番号で素材とWAVが一致する再梱包OSTFPを用意し、JavaScript参照リーダーが元のチェックポイントのSHA-256で差し替えを検出することを確認した。拒否は素材の読込前に発生し、両方の保存とWAVを保持した。

必須プリセットとWAVがある同一OSTFPで、両方欠落、片方のみ供給2通り、WAV不一致、両方復旧の5ケースをC ABI・Python・JavaScriptで照合した。部分復旧では元のバイトを保持しつつ試聴・オフラインレンダーを保留し、両方復旧後は操作別の追加検査に進む。

GitHub ActionsのWindows・Linuxの配布検証が、TypeScriptの公開API索引で古い宣言行を検出した。索引を再生成し、4言語の宣言リンクを更新した。

同じOSTFPとプリセットで、C ABI 1の開封診断をPythonの試聴設定の再読込とUndo後に照合した。必須素材の欠落・不一致の診断と復旧後の試聴判定が一致し、保存済みWAVを保持した。

Pythonで保存した試聴設定をJavaScriptからSQLiteの読み取り専用接続で再検査した。正常なプリセット、欠落、不一致、古い改訂、Undo後の再読込を比較し、検査によってSQLiteと保存済みWAVが変わらないことを確認した。

Cドライブでは再生成可能な古いCLAP検証のPDB 4件を削除し、36,986,880バイトを確保した。今回の検証はEドライブで実施した。

SQLiteの試聴設定に開封時の外部素材の識別情報を保存した。再読込とUndo後に同じ素材を照合でき、欠落または不一致を拒否しても試聴設定・PCM・改訂番号が保持されることを確認した。

Pythonで確認した保存済み音声やネイティブ状態をJavaScriptで受け渡す際、保存直前に同じOSTFPと素材をSDKで再照合するようにした。必須プリセットの欠落・不一致をManifest上の位置付きで返し、正常時のWAVと従来の照合記録が一致することを確認した。

C ABI・Python・JavaScriptの開封結果に、SHA-256が一致した外部素材のID・Manifest上の位置・ハッシュ・バイト数を追加した。Windowsで同一OSTFPのプリセット欠落、不一致、復旧、古い原本、破損を照合し、復旧後も操作ごとの判定を維持した。

DAWなしで再現できる受入試験を配布CIに追加した。必須プリセットの欠落と不一致を区別し、正しい素材による復旧、クリップ移動後の拒否、Undo後に保存した記録とPCMの再照合を確認した。

REAPER 7.86でDAWprojectから取り出した同じWAVを読み込み、クリップ移動後とUndo後を保存して別プロセスで開いた。移動した保存は拒否し、Undo後は48 kHzのモノラルPCM 96,000フレームが当初の書き出しと一致した。取り込んだWAVのSHA-256も照合するようにした。

Transitでクリップを12,000から24,000フレームへ移動した保存を再検証し、位置の違いを拒否した。位置の記録だけを元に戻した場合も、ミックスダウンの12,005フレーム目の不一致を検出した。Undo後の再保存は48 kHzの96,000ステレオフレームが一致し、別プロセスで照合できた。

Transit 0.7.6で無音のMIDIトラックを追加して別ファイルに保存し、別プロセスで再読込した。追加トラックが残り、48 kHzのステレオPCM 96,000フレームとクリップ位置が一致した。前の保存とその照合記録が揃う場合に新しい記録を書き出し、親保存の不一致を拒否した。

別のDAW保存へ照合を引き継ぐとき、前後の保存と旧記録を再検証してから新しい記録を書き出すようにした。実DAWの保存記録2件で引き継ぎを確認し、別の保存に対応する旧記録や原本が異なる場合は拒否した。

DAWprojectの受信側で、元のOSTFPと保存済みプロジェクトの対応を別ファイルに保存し、新しいプロセスで再照合できるようにした。確認済みの原本なしでの保存、既存記録の上書き、別のDAW保存への流用を拒否した。

DAWprojectの受け渡し記録に、元のOSTFPのスコア、制作文書、DSP、入力、設定、保存済みWAVの識別情報を追加した。Windowsで2つの実DAWの保存済み記録を再検証し、PCMとプロジェクトを保持したままDSPの不一致を拒否した。

OSTFPの試聴と受け渡しで保存失敗の診断を揃えた。Windowsでは明示指定したPythonでexFATにも上書きせず保存できる。NTFSの従来経路とexFATの保存・拒否・競合を照合した。

保存済み音声の選択に、元のOSTFPと承認済みの素材・DSP・設定の識別情報を保存するようにした。再読込で同じPCMを持つ別アーカイブへの流用を拒否し、旧チェックポイントの再生を確認した。

OSTF Toolsの一括編集で状態バイトを取得できない場合に、Apply・Undo・再読込を変更前に拒否するようにした。Undoとロールバックの最後に全対象の状態を再照合し、不完全な復元を検出する。

実DAWのコールバックJSONとPCMを検証済みOSTFPへ直接照合できるようにした。2ホストの48 kHz再生3件で挿入PCMが一致し、変更したPCMと別の再生回の記録を拒否した。自動QPC区間は試験用イベントで確認した。

Windowsの共通記録手順がGitHub Actionsの対照試験を通過した。実DAWでは48 kHz・256フレームで211回のコールバックと両方のQPC対照を収録し、挿入PCMが以前の検証結果と一致した。同じ実行回のカーネル記録は引き続き未取得。 [Windowsカーネルのコールバック検証](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49971580154)

Windowsカーネルの帰属を、ハッシュを固定したネイティブゲイン再生レポートと元のOSTFPに結び付けた。独立した2つのDAWで保存した48 kHzの再生4件は同じ検証済み挿入PCMに一致した。試験用イベントで待機とバックグラウンド読み込みを区別し、古いレポート、記録不足、別プロセスのスレッドを拒否した。

Windowsの対照試験で5,913件のネイティブカーネル情報を欠損なく取得した。コールバックと別スレッドの待機・読み込みを区別し、保存したJSONを既存の検証器で再現できるようにした。実DAWでの帰属は引き続き試験が必要。

Windowsの独立したカーネル記録で、対照用の待機・読み込みとコールバック範囲の突合せを実行できる検証ジョブを追加した。Windows実行環境での検証結果は確認中。

WindowsのETLから生のQPCを読み、選択したスレッドの記録をコールバック照合へ渡せるようにした。MSVCビルドで公開ETLのスレッド情報1,342件を読み取り、必要な種別がない記録を拒否した。Pythonの37件を確認した。この環境ではWindowsのシステム記録を開始できなかった。

SDK 1.1.21を正式公開した。公開した配布物10点を再取得し、公開候補の検証結果と一致することを確認した。 [正式リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.21) · [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49956295107) · [公開証跡](../../../releases/receipts/SDK-1.1.21.json) · [外部素材の受入証跡](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.21/OSTFP-external-asset-acceptance.json) · [オフラインのプリセット復旧素材](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.21/OSTFP-offline-preset-acceptance.zip) · [独立ホスト間のネイティブ復旧素材](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.21/OSTFP-cross-host-native-recall.zip)

SDK 1.1.21公開候補を準備した。必須プリセット復旧後の独立した2ホストでの再読込・オフラインPCM比較、Windowsの待機診断、単体Portable DSPのエフェクト例を収録する。公開済みの1.1.20を直近の互換性基準とし、候補コミットの配布CIで3環境を検証する。

必須プリセットを復旧した同じ編集済みOSTFPを別の独立DAWでも保存・再読込し、48 kHzで照合した。30,000点のゲインと適用後の状態が一致した。各ホストは再読込前後のPCMがバイト一致し、PCM24とFloat32の全42,128フレームを比べた差は最大1 PCM24コードだった。同一ホストの再利用と、プリセット・ゲイン・波形の改変を拒否した。

編集済みOSTFPで必須プリセットを復旧し、独立DAWの48 kHzオフライン出力を確認した。初回読込直後の状態は承認済みバイト列と一致した。ゲイン適用後と別プロセスでの再読込後で30,000点、状態、ステレオPCM24が一致し、基準との差は最大1コードだった。古い代替WAV、誤ったプリセット、改変した状態とPCMを拒否した。以前の記録の再検査も通過した。

OSTFPの受信例で、ネイティブ状態の準備と代替WAVの波形照合を独立させた。必須プリセットを復旧し、更新後のゲイン計画で状態を準備できる一方、古い代替WAVは拒否することを確認した。47件の回帰試験は、JavaScriptの公開処理をNTFSで、ネイティブ復元を新しくビルドしたCLAP参照ホストで確認して通過した。別のDAWでの状態読込と実再生は次の検証とする。

Windowsのデコード済みカーネルイベントをコールバック照合へ渡す正規化処理を追加した。読込は開始スレッドに関連付け、待機はスレッドが実行可能になった時点までとする。欠落、未対応の開始・終了、ID再利用、コールバック全体を覆わない収集を拒否する。回帰試験35件が通過した。実DAWのカーネルETL取得とデコードは未検証。

Windowsの試験プロセスで待機とファイル読込のETWイベントを記録し、生のQPC時刻で照合した。コールバック内の待機と読込が各1件、同時に動く別スレッドの読込が1件だった。イベントとバッファの欠落は0件。MSVCの警告をエラーとするビルドと回帰試験32件が通過した。実DAWのカーネルイベントでの検証は残る。

Windowsの独立観測ツールに対象スレッドの指定を追加した。MSVCの警告をエラーとしてビルドし、専用プロセスの待機検出、従来の全スレッド観測、別プロセスと終了済みスレッドの拒否を確認した。回帰試験30件が通過した。保存済み実ホストの対象スレッドへの問い合わせは初回41.2 ms、再読込38.4 msで、コールバックの最長はそれぞれ133.1 µsと155.2 µsだった。次は短いコールバックに適したイベント計測を別途検証する。

Windowsの独立待機観測に、問い合わせをコールバックへ関連付けられなかった理由を追加した。保存済み素材の89コールバックに対する44件は、別スレッド43件、再生範囲外1件だった。時計・待機観測の回帰試験29件が通過した。次は実ホストのコールバックを担当するスレッドを絞って独立観測を行う。

SDK 1.1.20を正式公開した。公開した配布物9点を再取得し、公開候補の検証結果と一致することを確認した。 [正式リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.20) · [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49936672818) · [公開証跡](../../../releases/receipts/SDK-1.1.20.json) · [外部素材の受入証跡](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.20/OSTFP-external-asset-acceptance.json) · [オフラインのプリセット復旧素材](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.20/OSTFP-offline-preset-acceptance.zip)

SDK 1.1.20の最初の候補CIで、1.1.19の収録済みサイドチェイン試験を版番号の違いで拒否した。記録の版は保持し、互換範囲であれば原本、プリセット、素材、PCMを照合するよう修正した。隔離した1.1.20のwheelで公開済みのCLAPとVST3素材の再検証を通過した。

SDK 1.1.20候補を準備した。ローカルのwheelとnpmアーカイブを隔離して読み込み、版番号を照合した。候補wheelで受信の回帰試験7件が通過。macOSのAU復旧試験も通過した。公開判定は候補コミットの3 OS配布・互換性結果を使う。

必須外部AUプリセットの受入試験を追加した。保存したmacOS収録を使い、Windowsで5件の参照入力を再構成した。プリセット未指定と不一致の診断に素材IDとManifestの位置があり、許可後に44.1／48 kHzの算出PCMが参照と一致した。許可なしの再検証も拒否した。macOS CIで実際のAU状態読み戻しとPCMを確認する。CLAPの3 OSでの復旧は完了し、API参照の修正後は3 OSのAPIチェックも通過した。

配布CI [49929734176](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49929734176) で、Linuxで生成した同一OSTFPのプリセット復旧と再レンダーがLinux・macOS・Windowsの参照ホストですべて通過した。素材と3 OS分の結果は同じ実行に保存した。Python API参照リンクの修正を含む再実行は [49931019004](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49931019004)。API索引を生成したEドライブの一時アーカイブとコピーのみを削除し、計76,506,647バイトを整理した。

3 OSの配布CIでLinuxの復旧試験が通過した。共通の配布検証は既存のPython API参照リンクの行番号がずれていたため停止した。API索引を再生成して差分が該当リンク1か所だけであることを確認し、生成チェックを通過した。

必須外部CLAPプリセットのOSTFPを別環境で再検査する試験を追加した。Windows x64のSDK 1.1.19で、未指定・ハッシュ不一致・古い原本ハッシュを拒否し、正しいプリセットで復旧した。256／509フレームの分割で48,000フレームのPCMが参照値とバイト一致し、原本を保持した。配布CIでLinux生成の同一OSTFPをmacOSとWindowsに渡す。3 OSの実測はワークフローの完了後に照合する。

CLAP復旧再生のイベント検証で、音声コールバックと同じスレッドのイベント、同じホストの別スレッドで同時に起きたイベント、別プロセスのイベントを区別した。待機・I/Oの回帰試験は16件通過。Windowsの独立トレースは専用セッションを作成できたが、PIDを指定したファイルイベント取得で EnableTraceEx2 が 5（アクセス拒否）を返した。試験セッションを終了し、Eドライブの未取得ETL 65,536バイトを削除した。権限のあるWindows環境で校正付きのイベント記録を取得する工程が残る。

必須外部CLAPプリセットを復旧したWASAPI試験で、独立したWindows待機チェーンサンプラーを起動した。初回・別プロセスでの再オープン後とも音声照合とミューテックスの校正に成功した。48件・50件の照会のうち、各101回の対象コールバックに時刻とスレッドで帰属できた照会は0件だった。PCM照合と同じ区間に独立イベントまたは待機サンプルを関連付ける検証オプションを追加した。次は校正イベントを含む独立したスケジューラー・ファイルI/O記録を取得する。

必須外部CLAPプリセットの試験を別のWindows x64ホストで実施した。初回と別プロセスでの再オープン後に、コールバックPCMとWASAPIのプロセス出力が48,000フレーム完全一致した。デジタル出力は観測音量との差がフルスケール比1.93 × 10⁻⁹以内。QPCの両端を記録する検証オプションと4言語の手順を追加し、出力を改変した対照など4件を拒否した。次は待機の原因を特定できる独立した計測を用いて、I/Oとコールバックの時間範囲を照合する。

SDK 1.1.19の必須外部CLAPプリセットを復旧し、Windows x64のWASAPIホストで48 kHzの連続48,000フレームを参照PCMと照合した。334回の処理は最長305.1 µsで、3 msを超えた処理はなかった。校正済みのDebug CRTで確保と解放は0件だった。ホストプロセスでは書き込み1件とその他のI/Oが1件あり、発生元とブロッキングは未特定。素材生成と再検査のコマンドを4言語のSDK導入ガイドに追記した。次は同じ素材を別の独立したホストで再生し、出力と計測時刻を照合する。

## 外部プリセットの復旧をVST3の参照ホストと独立DAWで確認

Windows x64のVST3参照ホストでは、ステレオ主入力とモノ検出器で別々の2プロセスに保存状態を復元し、2,400フレームのPCMと補助バスの構成が一致した。独立DAWではモノ主入力・モノ検出器を使い、左出力・右無音の状態で接続・切断・Undo・新規プロセスでの再読込が基準と一致した。両方を別々の受入素材にし、ローカルでのプリセット再承認を確認した。18件のWindowsサイドチェーン試験が通過した。

## 独立DAWで外部プリセットを復旧しサイドチェーンを再読込

Windows x64の独立DAWで既定値と異なるプリセットを復旧し、接続、切断、Undo、新規プロセスでの再読込を実行した。48 kHzで各2,400フレームのステレオPCMが基準と完全一致した。WAVファイル全体のハッシュは異なるため、確認結果はPCMの一致として扱う。絶対パスを除いたZIPを別の場所に展開し、再承認なしの拒否と再承認後の一致を確認した。

## 外部ホストのサイドチェーン受け渡し記録からプリセットを再照合

外部ホスト向けの準備記録にプリセットとデバイスの照合結果を追加し、再検証でもローカルファイルの明示指定を求める。Windowsで準備・再検証などの23試験が通過した。受け渡しCLIの準備から計算した参照PCMは、先に実CLAPで取得した4フレームと一致した。承認の欠落、別ID、内容の変更、準備記録と状態ファイルの改変を拒否した。他社ホストでの新規収録は未実施。

## 外部プリセットを照合して保存済みサイドチェーンを試聴

参照ホストがOSTFPの識別情報を先に確認し、指定されたローカルプリセットを対象デバイスの保存状態と照合する。Windowsの回帰7件が通過した。実CLAPではプリセットの欠落で試聴を拒否し、復旧後の保存状態と4フレームのステレオPCMがブロック長1と3の両方で基準に一致した。古いアーカイブ指定ではプリセットを読む前に停止し、原本とプリセットのバイト列を保持した。4言語の採用ガイドを更新した。

## CLAP参照ホストでリージョン選択の失敗位置を報告

保存済みオーディオリージョンに一致しないIDを指定した場合は、Productionメンバーの位置と対象IDを返す。Production文書がない場合はManifestの文書一覧を示す。どちらも照合済みのOSTFP原本を保持し、デバイスを読み込む前に停止する。Windowsのインストール済みSDK 1.1.19で、欠落診断、外部プリセット復旧、実CLAPのデバイス順と処理の3試験が通過した。Productionメンバーを移動した試験素材でも位置を確認した。4言語の採用ガイドを更新した。公開候補のコミットは固定し、この変更は次の開発として扱う。

## SDK 1.1.19の公開候補を準備

SDK 1.1.19を正式公開した。公開した配布物8点を再取得し、公開候補の検証結果と一致することを確認した。 [正式リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.19) · [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49907170452) · [公開証跡](../../../releases/receipts/SDK-1.1.19.json) · [外部素材の受入証跡](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.19/OSTFP-external-asset-acceptance.json)

OSTFPの保存状態と代替音声の受け渡し、複数CLAPの保存順、外部プリセットの復旧、圧縮器の極小信号域の最適化をSDK 1.1.19の候補にまとめた。SDK 1.0.0と正式版SDK 1.1.18との互換性、および候補コミットの3環境の配布結果を確認してから公開する。

## サイドチェイン圧縮器の極小信号域の計算を削減

検出エンベロープが既存の計算下限以下の間、ブロック内で同じ圧縮ゲインを再利用した。曲線イベント後は再計算する。Windows x64で16件のCTestとC ABIのPython・WAV試験を確認した。44.1 kHz・8,191フレームの共通ステレオ素材は最適化前後のCLAPとPython・JavaScript・C ABIでPCMがバイト一致した。参照ホストの非正規化数入力の中央値は48 kHz・256フレームで13.9 µsから6.2 µs、44.1 kHz・64フレームで3.6〜3.7 µsから1.6 µsに低下した。両レイアウトで期間を超えたブロックもあった。ローカルの独立CLAPバリデーターは警告項目を含む32件を通過した。

## 外部プリセットを補って複数デバイスの処理可否を再判定

同じOSTFPのまま必須プリセットの欠落、ハッシュ不一致、別インスタンスへの割り当てを拒否し、正しいファイルを補うと対象デバイスの保存状態に一致することを確認した。Windows x64のCLAP参照ホストで処理し、保存順の独立DAW収録を再利用して48 kHz・30,000フレームの左右PCMが一致した。今回はプリセット宣言を加えたアーカイブに対する再照合で、独立DAWの新規収録は行っていない。

## 同種のCLAPを複数並べたときの保存順と状態を照合

Windows x64で有効なCLAPゲイン2台を個別の保存状態から復元し、バイパスしたスロットを飛ばして保存順に処理した。同じ保存順を使った独立DAWの48 kHz・30,000フレームの左右PCMは参照値と一致した。2台を逆順にした書き出しはフレーム12,002の左チャンネルで最初に不一致を返した。受入試験では、2台目が状態復元を拒否すると、そのデバイスIDと保存状態の位置を返し、完了済みのPCMとして報告しないことも確認した。

## 独立DAWで保存・再オープンしたゲイン処理を照合

Windows x64の独立DAWで、同じOSTFPの保存状態と入力WAVのフレーム11からの切り出しを使用した。48 kHzの初回書き出しと、状態を保存したプロジェクトを別プロセスで再オープンした書き出しの2件を照合した。両方とも配置フレーム12,000から42,000までの左右PCMが参照ホストと一致し、合計42,128フレームの範囲外は無音だった。テストでは開始直前の右チャンネルに音を加えた対照を位置付きで拒否した。

## 状態復元とネイティブのオフライン信号処理を個別に確認

Windows x64のCLAP参照ホストを再ビルドし、48 kHzで審査済みWAVの入力フレーム11から30,000フレームを127および256フレーム単位で処理した。両出力チャンネルが設定済みゲインの期待値に一致した。線形オートメーション付きの例では状態復元が成功し、オフライン確認は適用範囲外と報告した。同じ試験で状態復元拒否後の代替WAVも確認した。前回CIで古いと判定されたPython APIリファレンスの参照位置を再生成した。

## 実CLAPの状態復元結果で代替音声を選択

Windows x64でPortable DSPとCLAP参照ホストをビルドした。ゲインエフェクトで状態復元の成功と拒否を観測し、拒否時のみ記録を作成して元のOSTFPを保持したまま審査済みWAVを確定した。ホストを起動できない場合は記録を作らず、既存の記録も置き換えなかった。試験は状態復元の範囲。

## 検出はできても復元できないエフェクトの代替音声

Windowsの関連3試験で、ホストが記録した状態復元の失敗からPythonで代替WAVを準備し、JavaScript側で同じ審査ハッシュとWAVのバイト列を確認した。古い失敗記録では両経路を拒否し、JavaScript側でも承認後に記録が変わると出力を作らなかった。復元失敗はテストが入力したホスト記録であり、実プラグインのロードはこの試験の対象外。

## 必須プリセット復旧後に代替音声とネイティブ状態を個別に判定

受け取り例に経路ごとの可否判定を追加した。Windowsの3試験で、必須プリセット欠落時の両経路の拒否、復旧後の代替WAV受け渡し、インベントリとマッピングが一致する場合の保存状態の受け渡し可否、ネイティブ用マップ欠落の影響範囲を確認した。代替音声の審査ハッシュを使った確定でもOSTFPと既存の入力を保持した。
