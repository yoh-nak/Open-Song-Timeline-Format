<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-036.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-036.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-036.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-036.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../PROGRESS.md)


[Score layout 0.1.0-rc.1 preview](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[All entries](PROGRESS.md) · 3501–3600

> Measurements retain their original wording. Follow each entry’s link for the localized procedure and test conditions.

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



Multi-measure rest suggestions preserve saved boundaries. On Windows both SDKs passed 39 notation tests each and reproduced the six-bar example.

Eight scores were checked against published OSTF 6.0.0 and development amendment D6-113. Reopening with released SDK 1.1.25 and the working tree preserved two voices, eight bars, the meter change and repeated attack positions. The working tree retains legacy groups and supports explicit migration and display loss diagnostics.

Multi-measure rests now use a standard span. Both SDKs read the legacy extension and produced identical migrated scores.

Both SDKs grouped four silent measures between two notes and restored the original six-measure score byte for byte.

Both SDKs divided the lower voice of a 6/8 measure into two dotted quarter rests with no change to playback.

Both SDKs split a whole note into four tied quarters, kept one playback attack and restored the original bytes on clearing the splits.

Both SDKs marked the second and third tied notes of a triplet at one third and two thirds of a quarter note while preserving a single playback attack.

Both SDKs kept one F sharp sounding across three bars and added courtesy signs in parentheses and square brackets at the two barlines.

Both SDKs added three courtesy accidentals and restored the original score bytes on clearing them.

Both SDKs added a sharp to the second grace note before G4 while preserving the seven playback notes.

Both SDKs reproduced the same score bytes with four grace notes and seven unchanged playback notes.

Both SDKs added two slurs and four symbols to the seven-note dynamics study. Removing them restored the original bytes, including hairpins.

Both SDKs reproduced six marks and two hairpins on seven notes. Removing the marks and hairpins restored the original score bytes.

Both SDKs performed bars 1, 2, 3, 4, 5, 2, 3, 6 from a six-bar D.S. al Coda score. Removing the jump restored the original bytes.

Both SDKs read six attacks from five written notes in the order 1, 2, 3, 2, 4, 5. Removing repeats restored the source bytes.

Both SDKs paired a 480-tick pickup with a 720-tick closing measure in 5/8. Restoring the original ending reproduced the source bytes.

Both SDKs reproduced a two-eighth pickup followed by 2+3 and 3+2+2 in 3360 ticks.

Both SDKs reproduced 41 eighth notes and 16 beam groups across five meters in 9840 ticks.

Both SDKs split four sixteenths into two pairs. Reopening the archive and repeating the split after automatic regrouping restored the original score bytes.

Both SDKs converted a seven-note part between concert pitch, B-flat and E-flat. Playback stayed identical and the B-flat bytes were restored.

Both SDKs respelled a tied C sharp as D flat across a key signature change. All nine playback notes remained identical.

The triplet and quintuplet in the piano study both reach tick 480. Filling and clearing the rest restored the original bytes.

Both SDKs reproduced a dotted piano study with ten playback notes and three ties. Switching between ties and dots preserved playback.

Both SDKs moved a tied middle C to the treble staff without changing any of the 12 playback notes. Reapplying the edit reproduced the same bytes.

The two SDKs reopened a two-voice OSTFP and changed a sustained lower note while preserving all seven upper notes.

Both SDKs saved the same triad across a barline, tied each pitch, changed the third and reopened a fresh OSTFP. The default still rejects overlaps.

SDK 1.1.17 was published. The seven public downloads match the verified release candidate. [Official release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.17) · [Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49853159393) · [Publication receipt](../../../releases/receipts/SDK-1.1.17.json)

Opening diagnostics now distinguish repeated external asset IDs from collisions with embedded asset IDs. Windows C, Python and JavaScript agreed on the cause, target and location and verified original OSTFP and Score preservation.

The acceptance test now exercises five concurrent external-asset findings in one OSTFP. Windows matched causes, IDs and locations across three runtimes, rejected the old archive digest, reopened the corrected archive and preserved the exact Score bytes.

Opening preflight now identifies the external asset ID and Manifest field when authorizationRequired is missing, false or numeric. Windows matched three invalid declarations and four prior recovery states in C, Python and JavaScript. The change is staged separately from SDK 1.1.17 for three-platform verification after integration.

The SDK 1.1.17 candidate includes opening diagnostics and optional preset recovery acceptance. On the implementation commit, Windows and Ubuntu agreed on four states and 24 saved Comp cases. The candidate will be checked for distribution and compatibility on three systems against SDK 1.1.16.

The post-release distribution run found a compatibility regression in the companion error metadata. The established documentId field is restored, and preflight continues to identify the affected Region.

The optional external preset handoff now checks absence, digest mismatch, recovery and withdrawal in C, Python and JavaScript. The four Windows controls passed with the same archive and Score identities.

After SDK 1.1.16, the opening diagnostics shifted public API source links. The index and four reader editions were regenerated from the full checkout. The initial Ubuntu native acceptance passed. The distribution job stopped at stale API links and will rerun on the corrected commit.

SDK 1.1.16 was published. The seven public downloads match the verified release candidate. [Official release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.16) · [Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49821492190) · [Publication receipt](../../../releases/receipts/SDK-1.1.16.json)

In the Windows replay, all three bindings blocked editing and rendering for the two malformed mute cases. The C client retained the verified Score overview and the exact OSTFP archive.

Windows handoff replay passed 24 retained-render cases. C, Python and JavaScript agree on the positions and causes for the two invalid mute fields.

The Windows Package C handoff passed 24 retained-render cases. A missing mute flag and a string in place of a boolean both identify the Production field and preserve the original archive. Hosted integration is pending.

The saved Comp CI check compares candidate lists, preview readiness, original preservation and diagnostic locations in eight cases. It accepted the measured Windows report and rejected 30 controls with altered diagnostic fields. Record the three operating systems' results after integration into develop.

Windows MSVC and the unchanged C client passed 22 retained-render cases. A channel mismatch points to the Comp reference. A mute flag inconsistent with the saved selection points to the Region field. Both findings preserve the original archive. STATUS.json records the evidence and the integration step.

Opening preflight now distinguishes missing Regions, missing active Comps, and channels that cannot own a Take Group when it withholds retained render candidates. Windows recovery checks with C, Python and JavaScript covered 20 retained-render cases and original archive preservation.

The reference host can now export new OSTFP and WAV files on Windows exFAT. Reopening after export, exclusive concurrent publication, existing file preservation and staging cleanup passed. The WAV example uses the explicitly selected Python reader to publish the file.

Opening preflight now reports repeated saved Take or Comp membership when it withholds retained-render candidates. Windows acceptance with the unchanged C client checked the location of the duplicate reference, Region ID and exact archive preservation.
The SDK 1.1.16 candidate passed the macOS native job. The three-system aggregation found four fixture archive hashes differed because an added ZIP member inherited the host clock and creator platform. The fixture metadata is fixed for verification on the updated candidate commit.

Prepared SDK 1.1.16 as a release candidate. The published 1.1.15 packages are the immediate compatibility baseline for distribution and acceptance on all three systems.

Compatibility checks against the public SDK 1.1.15 packages covered 592 Python call signatures and checkpoint saving and recovery across the released and development SDKs. The missing Score API translations identified by distribution CI were added and all four reader editions regenerated.

The three-platform acceptance report now checks retained candidate identity for saved Comps. The verifier accepted the measured Windows report and rejected seven alterations covering missing evidence, wrong Region IDs, a repeated archive identity, and preview readiness without decoder checks.

GitHub Actions passed OSTFP asset recovery and saved Comp checks using the relocated Package C SDK on Linux and Windows. The API reference was regenerated from current SDK declarations to address the stale references found by distribution checks. The macOS native job was queued.

Package C ABI now includes the saved active Comp output among retained-render Region IDs when saved Take Group membership and mute flags agree. The unchanged SDK 1.1.15 C client on Windows matched Python and JavaScript for active and inactive Comps and withheld the list for duplicate membership. Comp segment and Visit evaluation stays with the edition reader.

The Package C ABI opening report now identifies retained render candidates for ordinary Regions when verified. On Windows, the unchanged 1.1.15 C client verified 16 cases. Verified candidate identities matched Python and JavaScript, and Take Group cases deferred the candidate list.

The opening check now excludes a retained render that refers only to a muted inactive Comp. An active Comp still requires a separate preview check. On Windows the unchanged SDK 1.1.15 C client was compared with Python and JavaScript across 16 cases including active and inactive Comp outputs.

Package C, Python and JavaScript now return the same unavailable-preview reason when a retained render refers only to muted ordinary regions. The unchanged Windows SDK 1.1.15 C client used the new DLL to check 14 cases and an unmuted control.

The development JavaScript CLI explains how to choose a writable destination with hard-link support when hard-link publication fails. Windows checks covered new output on exFAT, a missing input, and an existing NTFS output. The input diagnostic and overwrite refusal were verified.

The development Python converter can create new files on Windows exFAT. The checks verified output, original byte preservation, refusal to overwrite, one winner during concurrent saves, and staging cleanup. The change is outside the SDK 1.1.15 candidate. JavaScript CLI output still requires hard links.

The SDK 1.1.15 CI packages replayed CLAP sidechain fixtures saved on Linux, macOS and Windows in an isolated Windows x64 environment. All six cases at 44.1 kHz and 48 kHz matched eight curve points and eight stereo PCM frames each. A changed curve was rejected.

The SDK 1.1.15 CI packages were installed in an isolated Windows environment. The JavaScript CLI could not create a hard link for a new output on exFAT. The same save worked on NTFS. The four language editions now state the destination requirement.

The reviewed OSTFP with a required companion yielded 30,000 frames at 48 kHz through Windows Media Foundation. Its PCM matched the Transit receiving evidence. A changed companion identity and stale digests were refused, and existing output was preserved.

The adoption matrix records the reviewed OSTFP and receipt SHA-256 values and reuses them during verification. On Windows x64 the Transit capture was recorded in the matrix, which verified all 48 retained files and reproduced the receiving result.

The Transit capture can now be replayed with previously reviewed OSTFP and receipt SHA-256 values. The checks matched the saved media, Undo and reopened placement, and both mixdown channels. The result identifies the OSTFP and receipt replay as its source verification basis.

Windows x64 C ABI 1, Python and JavaScript checked the OSTFP behind the Transit handoff. They agreed on the required companion location, the preview prerequisite, the stale review refusal and exact preservation. The C ABI requires a separate check for document reading. Python and JavaScript allow bounded reading.

A separate Windows x64 run opened this export directly in Transit 0.7.6 with null audio. The clip moved from frames [12000, 42000) to [0, 30000), Undo restored its original placement, and a fresh process reopened the saved project. At 48 kHz the saved mono media matched the reference PCM exactly. The stereo bounce differed by at most 1.12e-8 per channel after the expected -3 dB gain.

The current export with a required receipt was compared with the DAWproject used in two archived Windows receiving-host captures. The WAV, arrangement and routing matched after removing only the Application version attribute. The original captures were replayed and still match at frames 12000 through 42000 at 48 kHz.

The DAWproject conversion checks the required handoff receipt and records that the companion remains in the source. Its complete ZIP matched the prior conversion byte for byte, with audio at frames 12000 through 42000 at 48 kHz.

The SQLite reference host saved the required companion review with the retained-audio selection in the same revision. A fresh connection matched 30,000 PCM frames. Undo removed the audio selection and its review and kept the original. The host refused absent or stale approval and a missing preset.

Python and JavaScript reference hosts opened the same OSTFP with a required handoff receipt and matched the saved WAV, PCM and Tick-to-frame boundaries. JavaScript also refused a stale archive pin, a different receipt, an unsupported document role and an existing output path.

The reference host reassesses saved audio when the required receipt matches a separately reviewed receipt and the OSTFP matches its reviewed SHA-256. The approved WAV matched. Stale approval, a changed embedded receipt and a request outside the approved range preserved existing output.

C, Python and JavaScript now report the document ID, ZIP path and Manifest required field for opaque required supplements and metadata. All three checked both optional and required documents. The reference host refused preview when it could not establish the required semantics and preserved the input OSTFP and existing WAV.

C, Python and JavaScript now match the asset ID, ZIP path and Manifest field when the length of an embedded asset disagrees with sizeBytes. If both length and SHA-256 disagree, the report identifies length first. The original remains available for exact retention, and the verified score overview can still be read.

C, Python and JavaScript replayed separate SHA-256 mismatches for the score, a companion and an asset in the same OSTFP. The diagnostic retains the ZIP member path and adds manifestPointer for the Manifest declaration. All three preserved the original and refused edition reading. They also matched the score overview when its bytes passed verification.

HPSS shared and static libraries can now be installed with CMake. On Windows x64 with MSVC Release, a separate C project located the relocated installation and reconstructed PCM in both builds. Installation checks on Linux and macOS remain pending.

Both SDKs saved identical bytes for a melody across two bars and verified edits and rejection of unsupported input.

The offline Python example transposes a selected sustain. Raising the middle 300 ms of the bundled WAV by 300 cents measured 523.28 Hz with identical surrounding PCM.

SDK 1.1.15 was published. Distribution and native acceptance passed on Windows, Ubuntu and macOS, and the sizes and SHA-256 digests of seven downloaded assets matched. [Official release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.15) · [Publication receipt](../../../releases/receipts/SDK-1.1.15.json) · [Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49766046306)

After verifying the embedded Score hash, C, Python and JavaScript check its version and format. A version mismatch points to /version, and a format mismatch points to /format in the Score. The original archive remains available for exact preservation.

The C, Python and JavaScript reference hosts agree on unsupported OSTFP packages and incompatible Score declarations. The positions are `/packageVersion` and `/score/version`. Both cases allow retaining the original archive and block reads, edits and other operations.

The same OSTFP was checked in C, Python and JavaScript. Diagnostics and original-byte preservation agreed for a missing required preset, a same-size hash mismatch, an archive replaced after review and a damaged ZIP. Following recovery, C requires companion validation. Python and JavaScript report the edition read as ready.

Package C ABI 1 gained a single entry point for a reviewed OSTFP SHA-256 and opening assessment. Windows tests verified stale refusal before ZIP parsing and the existing result after a match. The existing reference-client option uses the reviewed opening call. A stale approval is reported before a missing selected asset. CI now compares the diagnostics and preservation status across three environments. The published older evidence still verifies.

SDK 1.1.14 was published. Distribution and native acceptance passed on Windows, Ubuntu and macOS, and the sizes and SHA-256 digests of seven downloaded assets matched. [Official release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.14) · [Publication receipt](../../../releases/receipts/SDK-1.1.14.json) · [Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49748253548)

An independent Windows DAW placed the approved recovery audio. Its master callback captures matched after applying and after reopening in a separate process, and after native Undo the output stayed within the silence tolerance.

Recovery audio is read from the current host revision and placed on the 48 and 96 kHz project clocks. PCM matched across three block sizes and the revision after Undo rendered silence.

The SQLite reference host ties approved recovery audio to the project revision. It commits playback selection and Undo in one save and rejects competing applies or approvals from before Undo.

The JavaScript reference host checks the delivery approved by Python and refuses changes to assets or payload bytes before committing. It creates a new destination and preserves existing files.

Added a delivery review hash for recovered audio and native state. An inventory or authorized asset change after assessment preserves the input OSTFP and any existing output. Missing required media and a stale assessment have distinct diagnostics.

Generalized callback wait correlation for SDK 1.1.13. None of the 44 queries from a separate Windows process fit wholly inside the 89 playback callbacks. The saved diagnostic reports no attributed samples. Windows denied the system profiling rights required to record independent kernel events.

SDK 1.1.13 was published. Distribution and native acceptance passed on Windows, Ubuntu and macOS, and all six GitHub downloads matched the recorded sizes and SHA-256 digests. [Official release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.13) · [Publication receipt](../../../releases/receipts/SDK-1.1.13.json) · [Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49734225156)

Added calibrated resource counters for the same retained audio enabled during playback. The replay checked Transit PCM against 88 playing callbacks out of 97 recorded. During playback the Debug CRT allocation and free counters and the host-process I/O counters recorded no increases. The replay refused an uncalibrated control and detected reported activity in a positive control.

The second DAW also ran the same required-preset recovery during playback in separate processes for restoration, withdrawal, reopen and a late enable. Transit used its silent device at 48 kHz. All four runs checked 43,000 stereo frames. The late run began sounding at frame 18,432 and matched the independently captured offline PCM from that point.

Captured the master output of an independent DAW during required preset restoration, withdrawal and reopen. Each Windows x64 WASAPI 48 kHz capture covered 43,000 stereo frames. Nonzero PCM matched exactly across the 30,000-frame target after restoration and reopen. The withdrawal capture stayed within the silence limit throughout.

The second DAW refused direct open of the same OSTFP and preserved the open session. It accepted the SDK-prepared DAWproject as one track. The Windows x64 export covered 43,000 frames and matched the expected -3 dB center pan within about 1.09e-8.

Added a master PCM verifier for playback after restoring a required preset. Published SDK 1.1.12 reproduced the same 30,000 frames. Generated controls verified the replay. Live DAW captures remain pending.

SDK 1.1.12 was published. Distribution and native acceptance passed on Windows, Ubuntu and macOS, and all six GitHub downloads matched the recorded sizes and SHA-256 digests. [Official release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.12) · [Publication receipt](../../../releases/receipts/SDK-1.1.12.json) · [Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49723141801)

The Package C recovery report and the saved REAPER and Transit captures were bundled with the published SDK 1.1.11 wheel. An offline replay in a separate extraction verified 44 files and reproduced the results. A one-byte evidence change was rejected.

The Package C preset recovery report was matched against saved Windows x64 captures from REAPER 7.86 and Transit 0.7.6. Both place the same recovered WAV at frames 12,000 through 42,000, and each host's PCM matched before and after reopening.

Package C, Python and JavaScript compared supplying, withdrawing and restoring a required preset for the same OSTFP with linear automation. On Windows x64, processing was blocked after withdrawal and the restored 30,000-frame WAV matched the first WAV byte for byte.

Distribution acceptance now retries the same offline DSP export after withdrawing a required preset. On Windows x64, the installed SDK 1.1.11 Python and JavaScript checks agreed and confirmed that the original OSTFP and previously exported WAV were preserved.

The retained WAV replay now preflights Portable DSP. On Windows x64, Python and JavaScript agreed on the preflight and PCM for four cases covering delay, a nonzero crop, a recovered preset with linear automation, and optional assets. A graph sample rate mismatch was refused and the existing WAV was preserved.

The Windows x64 C ABI, Python and JavaScript reference hosts recovered the required OSTFP preset and checked the fallback WAV. Export was refused after withdrawal of the preset or a ZIP comment change. A changed archive was refused before opening external media. The source and saved WAV were preserved.

SDK 1.1.11 was published. Distribution and native acceptance passed on Windows, Ubuntu and macOS, and all five GitHub downloads matched the recorded sizes and SHA-256 digests. [Official release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.11) · [Publication receipt](../../../releases/receipts/SDK-1.1.11.json) · [Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49710334866)

Added a Portable DSP C ABI query for compressor detector inputs and block layout. It identifies rejected settings and required scratch space without a handle or PCM.

Added PCM-free preflight for serial Portable DSP offline rendering in Python and JavaScript. It shares validation with the renderer and checks the detector width, port ID and resource limits.

Replayed retained sidechain captures from two independent DAWs with SDK 1.1.10. Python, JavaScript and the C ABI matched 8,191 frames at 44.1 kHz and 131,069 frames at 48 kHz. The replay refuses a mismatch between the Python and JavaScript SDK versions.

Both published SDK 1.0.0 implementations returned SDK.INVALID_ARGUMENT for a stereo main input with a mono detector. The control with a stereo detector produced the same Float32 PCM in both SDK 1.0.0 and 1.1.10.

Added an x86-64 reference test that prepares the CLAP sidechain inputs before timing only the callback. It measures normal and subnormal samples twice each in reverse order and checks the PCM and restoration of the host floating-point mode.

The Windows CLAP sidechain performance warning was reproduced with the same released binary. The independent validator warned in one of six full runs and two of six isolated runs. Rejections now record SHA-256 digests for the binaries and logs, the exit code and the reason.

The Python and JavaScript OSTFP preflight APIs can now take the SHA-256 of a reviewed archive. In the Windows x64 control, changing only the ZIP comment produced the same finding as Package C. Original retention remained available while opening and asset inspection stopped.

Added a repeatable distribution test for the JavaScript instrument recall reference, using synthetic captures from two hosts and six refusal controls. The published npm package and wheel passed the local replay.

SDK 1.1.10 was published. Distribution and native acceptance passed on Windows, macOS and Ubuntu, and the sizes and SHA-256 digests of all five GitHub downloads matched. [Official release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.10) · [Publication receipt](../../../releases/receipts/SDK-1.1.10.json) · [Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49691627870) · [Release note](releases/SDK-1.1.10.md)

Added a JavaScript reference verifier for saved instrument recall. Archived captures from two independent Windows x64 hosts matched the approved preset and the Python PCM observations after reopening. The verifier refused a stale OSTFP, missing and mismatched assets, a different saved state, changed reopened audio and unchanged alternate-preset audio.

The previous SDK 1.1.10 candidate build passed all 28 CI jobs, but the packaged installation examples pointed to 1.1.9. The examples were corrected and CI now checks them against the package filenames.

The Package C ABI 1 opening preview returns the verified Score path, version, title, PPQ and identity in scoreOverview. On Windows x64, the existing C consumer, Python and JavaScript agreed when a required asset was missing, mismatched or restored. Next, check the develop acceptance tests on Linux and macOS.

The Python and JavaScript opening reports can optionally return a verified Score overview while an external asset is missing. It gives the Score path, title, version, PPQ and hash separately from whether the whole project can be read.

Package C reports the render alternative ID and regionIds position when a retained render points to a missing Region or a Region that uses another asset. The separately verified Score overview remains readable. [Recovery steps](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

Python and JavaScript report the same diagnostic code, cause, document path, JSON Pointer and target ID as C for the retained-render Region references and a missing Production pin.

If a retained render names audio absent from Production, C, Python and JavaScript report the audioAssetId location and the render alternative ID and block preview.

When the retained audio asset is declared in Production but lacks its own Manifest binding, C, Python and JavaScript report the audioAssetId location and block preview.

C, Python and JavaScript report the exact field and retained alternative ID and block preview when a retained render references non-audio data or a missing device, graph or source channel.

For a retained render, C, Python and JavaScript identify the second regionIds element when an ID repeats and the coverage object when the ending Tick exceeds the limit.

C, Python and JavaScript identify the exact field and require separate review for a retained render marked as an approximation or author declaration. A retained render with no saved Region remains readable and offers no preview.

The instrument recall query accepts the previously reviewed OSTFP SHA-256. If the measured evidence comes from another archive, it returns SDK.STALE_ARTIFACT before replaying the DAW capture.

SDK 1.1.9 was published. Distribution and native acceptance passed on Windows, macOS and Ubuntu, and the sizes and SHA-256 digests of all five GitHub downloads matched. [Official release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.9) · [Publication receipt](../../../releases/receipts/SDK-1.1.9.json) · [Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49662079058) · [Release note](releases/SDK-1.1.9.md)

SDK 1.1.8 is published. Distribution and native acceptance passed on Windows, macOS and Ubuntu. The five assets downloaded from GitHub matched their expected sizes and SHA-256 digests. Next, compare the missing ZIP member and absent fallback render diagnostics on all three platforms. [Official release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.8) · [Publication receipt](../../../releases/receipts/SDK-1.1.8.json) · [Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49628917916) · [Release note](releases/SDK-1.1.8.md)

SDK 1.1.7 was formally released. Distribution checks passed on Windows, macOS and Linux. All five published files were downloaded and verified by size and SHA-256. The specification remains OSTF 6.0.0. Changes to OSTFP opening diagnostics and Portable DSP verified separately after the release candidate was frozen are now integrated into develop. Distribution checks on the integrated revision are pending on all three platforms. [Official release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.7) · [Publication receipt](../../../releases/receipts/SDK-1.1.7.json) · [Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49589873266)

SDK 1.1.6 was formally released. The tag points to the commit that passed distribution CI on Windows, macOS and Linux. The five published assets were downloaded again and verified by size and SHA-256. OSTF remains at 6.0.0. The Package C ABI 1 opening preview reports asset, Score and Production diagnostics and identifies the original archive. [Official release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.6) · [Publication receipt](../../../releases/receipts/SDK-1.1.6.json) · [Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49563466075)

The distribution workflow now retains the first save, second save and Undo from both reopen directions after required preset recovery. The Windows hosts saved identical archives and Undo after the second edit restored the exact first save. The verifier refused a missing direction, a substituted preset or Undo, and an incorrect OS. [Acceptance procedure](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

If a Portable DSP document declares a retained render and omits the Production SHA-256, C identifies the document and location and blocks project opening and audition. The archive identity and verified Score overview remain available. [Reproduction steps](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

Regenerated example line links in the six API reference files flagged by Ubuntu distribution CI. The native matrix now requires the damaged ZIP, Manifest and version declarations, and source audio versus retained audition controls. The verifier accepted the Windows observation and refused 12 altered reports. [Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49653001552/job/152930629792)

The native acceptance matrix now requires the WAV identity from the JavaScript reopen. Downloaded Windows and Ubuntu CI evidence recorded the same 96,044-byte output and SHA-256 as the Python preview. Both captured reports rejected a missing JavaScript record, a mismatched hash and an invalid byte length. The three-platform aggregate now checks diagnostic locations and operation readiness for three missing embedded members and one duplicate declaration. It accepted the observed Windows report and rejected ten reports with omitted or altered values. The C opening preview now rules out saved-audio playback when there is no Production asset binding. On Windows it agreed with Python and JavaScript, while the package with a retained candidate still required checks before playback. The Windows C, Python and JavaScript readers distinguished ordinary WAV inputs from retained alternatives. They did not offer an ordinary input as a retained renderer, and the explicitly retained WAV reopened byte-identically.

Python and JavaScript reopened the same OSTFP using handoff reports from the published SDK 1.1.7 wheel and the current development SDK. They verified the required preset and WAV and reproduced the saved WAV byte for byte. A report with a substituted declared version was refused before WAV export. The C acceptance replay now includes the independent JavaScript reopen. The Python and JavaScript Tools reference hosts enforce the project byte limit on initial reading. On Windows, they refused oversized and missing projects and preserved the working file and existing SQLite checkpoint. Both hosts also refuse the preview when the working file disappears or changes during the Tool proposal. Windows tests preserved the competing state and created no Undo entry. The Python and JavaScript hosts reopened each other's saved OSTFP after recovery, previewed and saved a second edit, and undid it. On Windows, the second archives agreed and Undo restored the first saved archive exactly. Published SDK readers also reopened the twice-edited OSTFP. JavaScript 1.0.0 read the save with no external assets. JavaScript and Python 1.1.7 also read the recovered save with the required preset supplied by the host and matched the archive, Score and attachment identities. Required preset recall checks the archive identity from the earlier assessment. The Windows CLAP reference test refused a ZIP comment change before starting the instrument and matched the saved PCM when the archive and preset were both correct. The retained Transit and REAPER instrument recall captures were reverified against the OSTFP SHA-256 from capture time. Both reopened PCM digests matched the records. An archive with only a changed ZIP comment was refused before reading DAW data.

Python and JavaScript now report the package and Score versions declared in the Manifest before opening an OSTFP with missing assets or an unsupported edition. Declared and verified versions remain separate from opening permissions. Five duplicate verification downloads for SDK 1.1.7 totaling 45,763,296 bytes were removed from drive C. The verified originals and publication receipt were retained. C now distinguishes an unsupported package version from a mismatched Score version. On Windows, C, Python and JavaScript preserved and refused both archives and agreed on the Score version diagnostic.

The integrated distribution run found missing Portable DSP consumer headers and a relative Python import path that broke in the relocated Package C replay. Both repairs passed locally on Windows x64. The detached Portable DSP package passed both CTest cases, and the byte-contract suites passed 75 Python and 82 JavaScript tests. The integrated matrix is pending. [CI before the fix](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49614888989)

Opening diagnostics now identify the position of a non-object entry in a Production channel array. On Windows x64, the C, Python and JavaScript reference hosts reported SDK.INVALID_MANIFEST at /channels/1 in production.json for the same OSTFP. The archive identities matched and C could read the verified Score overview. The C opening preview now reports the Manifest declaration location and target ID when a declared Score, companion or asset is missing from the ZIP. On Windows x64, the C, Python and JavaScript reference hosts agreed on the findings and original archive identity. The existing C asset-only check still refuses the archive. Linux and macOS verification remains pending. The Windows C, Python and JavaScript reference hosts checked malformed Manifest JSON and missing package and Score version declarations. They retained the original identity and blocked opening and later operations. C opening reports located the declarations and the older asset-only API kept its error status. On Windows, C, Python and JavaScript returned the same input identity and refused a truncated OSTFP ZIP. The existing asset-only C status error was also confirmed. [Reproduction steps](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

The C opening preview keeps the Score overview available after a companion document or audio asset fails verification, provided that the Score hash and structure pass. A Score hash mismatch or structural error still blocks that overview. Full project opening and playback remained blocked. [Reproduction steps](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

The C reference host reports the selected asset ID and input position when a file cannot be opened or exceeds the supplied-byte limit. On Windows x64, the C, Python and JavaScript diagnoses matched for a missing first or second file and an oversized file. [Reproduction steps](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

On Windows x64, a C consumer built outside the SDK source tree verified archive freshness against a relocated SDK installation. The same previously compiled C consumer produced byte-identical reports with the old and new DLLs for both missing and verified required assets. [Reproduction steps](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

The C reference host checks the reviewed OSTFP SHA-256. A matching archive yields the existing opening report. Changing only the ZIP comment produces the same diagnostic as Python before any selected asset file is read. [Reproduction steps](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

CTest now runs the CLAP capture comparison and the independent validator. All five selected Windows x64 tests passed. The validator reported one warning about subnormal input timing in Debug. [Reproduction steps](../sdk/portable-dsp/README.md#check-a-traced-planar-chain-in-a-host)

The capture CLAP module ran the common DSP chain in the 48 kHz reference host and matched 96,000 stereo frames from frame zero on the host timeline. The replay command checks timeline placement and waveform. The isolated independent DAW session did not start capture. [Reproduction steps](../sdk/portable-dsp/README.md#check-a-traced-planar-chain-in-a-host)

The CLAP reference host discovers the existing gain plug-in parameter ID and sends frame-offset events. With the host-side low-pass and delay on Windows x64, it matched the common waveform and reset silence for three sample rates and four block sizes. [Reproduction steps](../sdk/portable-dsp/README.md#build-the-optional-clap-gain-effect)

A Windows 11 x64 WASAPI reference host ran the installed Debug DLL (Portable DSP C ABI 1) with the stereo planar chain. Its calculated PCM matched for 64 blocks at each of 44.1, 48 and 96 kHz. The observed Debug CRT allocations and frees, and process read, write and other I/O operations, were zero at all three rates. The host compares PCM before submitting silence. Long runs in an independent host and physical output require separate checks. [Reproduction steps](../sdk/portable-dsp/README.md#run-the-planar-chain-in-wasapi)

The external C program verified the shared gain, low-pass and delay fixture through the installed Debug DLL in 12 configurations. It checked the waveform and reset behavior and observed Debug CRT allocation, deallocation and process I/O for each processing block. [Reproduction steps](../sdk/portable-dsp/README.md#build-and-run)

The C sample was built as a separate project and verified the installed shared library through the public C ABI. The C and C++ tests share the same inputs and expected values and verify gain event timing, stereo output and silence after reset at three sample rates and four block sizes. [Reproduction steps](../sdk/portable-dsp/README.md#build-and-run)

The prepared gain, one-pole low-pass and fixed-delay chain matched the calculated output at three sample rates and four block sizes. Gain changes, the three-frame delay and silence after reset matched the reference. The probe observed no C++ allocation or deallocation during processing. [Reproduction steps](../sdk/portable-dsp/README.md#build-and-run)

SDK 1.1.7 collects OSTFP companion reference diagnostics, access to the Score overview during asset recovery and independent reproduction of saved WAV audio. The candidate fixes platform-specific ZIP metadata in the test fixture and regenerates sample links in the API reference. [Release note](releases/SDK-1.1.7.md)

The C API can keep the bounded Score overview available when a missing or mismatched required asset blocks full OSTFP opening. When the preset was missing and the Score was invalid, both findings were reported and the original archive stayed intact. [Reproduction steps](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

After verifying the required preset, the JavaScript reference host independently reopened the same OSTFP as the Python reference and wrote the saved WAV to another file. Both WAVs matched byte for byte. The checks refused a modified review receipt and substituted evidence. [Reproduction steps](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

C, Python and JavaScript agree on the opening diagnostics for a companion's Score document ID and revision ID. Stale IDs identify the exact field. Matching IDs passed the opening checks when the host supplied the verified asset. [Reproduction steps](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

C, Python and JavaScript agreed on version and SHA-256 mismatches in Portable DSP and Musical Expression Score pins. The diagnostic reports the companion ID, member path and relevant field. The original stays intact and the C API can read the Score overview. [Reproduction steps](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

C, Python and JavaScript agreed on valid and stale Musical Expression references to Production. The mismatch reports the document ID, member path and JSON Pointer, while the Score overview and original archive remain available. [Reproduction steps](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

An installed Python SDK rechecked the existing receipt and exported the same WAV from a copy with updated ZIP timestamps. [Reproduction steps](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

After repairing the DSP reference, the replay refused playback with the old receipt and created no WAV. With an explicit receipt reviewing the changed DSP, the saved WAV matched playback of the original reviewed project byte for byte. [Reproduction steps](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

C, Python and JavaScript verified reopening a separate OSTFP after repairing the stale DSP reference to Production and supplying the authorized preset. The refused original and every unrelated embedded file remained byte-identical. [Reproduction steps](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

C, Python and JavaScript now report the DSP document ID, path and JSON Pointer when a Portable DSP document references an outdated Production SHA-256. [Reproduction steps](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

On a development branch separate from the 1.1.6 candidate, the readers detect Production references to the wrong Score version or SHA-256. C, Python and JavaScript agree on the document ID, path and JSON Pointer. [Reproduction steps](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

Grouped the OSTFP opening diagnostics for SDK 1.1.6. The existing C ABI 1 calls remain available. The candidate distribution workflow checks asset verification, Score and Production Session diagnostics, and retained preview after recovery. [Release note](releases/SDK-1.1.6.md)

Added the Package C ABI 1 opening preview for declared versions, preservation and operation status. On Windows x64, C and Python agreed for missing, mismatched and verified required presets. The legacy Score overview and preservation of an unsupported edition also passed. For optional presets, C, Python and JavaScript agreed on diagnostic codes, asset IDs and JSON Pointers for missing, mismatched and recovered assets. A missing optional preset leaves the Score overview available. Legacy C API output matched byte for byte. Removing build intermediates reclaimed 10,376,080 bytes. The next check is CI across three operating systems. The opening preview now reports the actual member path and a diagnostic after verifying the assets of an OSTFP containing an invalid score. It returns the original SHA-256 and keeps save and execution blocked. The C API also reports the member path and original archive identity when the embedded score, companion or asset hash differs from its Manifest declaration. C, Python and JavaScript also agreed on the member path and JSON Pointer for an invalid Production Session channel list. The C API reports Score overview readiness separately. [Reproduction steps](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

Package C and Python agreed on missing, mismatched and verified required preset bytes for the same OSTFP. The preview WAV matched the reviewed digest after recovery. A stale receipt left the original and existing WAV intact. The public acceptance command and the native CI on three operating systems now include this test. [Reproduction steps](SDK_ADOPTION.md#replay-the-detached-adoption-bundle)

SDK 1.1.5 candidate brings together the JavaScript reference host edit after recovery, the real DAW preset reopen check, the CLAP sidechain regression test, and retention of failure evidence. The specification is OSTF 6.0.0. Distribution CI verifies the candidate commit on Windows, macOS, and Linux. [Release note](releases/SDK-1.1.5.md)

SDK 1.1.5 was released from the commit that passed distribution CI on all three operating systems. All five public files were downloaded again and verified by size and SHA-256. The specification is OSTF 6.0.0. The release includes reference hosts for sharing reviewed edits after asset recovery, plus acceptance tests for preset reopening and the CLAP sidechain. [Official release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.5) · [Publication receipt](../../../releases/receipts/SDK-1.1.5.json) · [Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49543040130)

The SDK 1.1.4 candidate includes reviewed velocity edits after asset recovery and restoration of the host floating-point state in Gain CLAP. It uses OSTF 6.0.0. Distribution verification will run on all three operating systems before publication. [Release note](releases/SDK-1.1.4.md)

SDK 1.1.4 was released from the commit that passed distribution CI on all three operating systems. All five public assets were downloaded again and verified by size and SHA-256. The specification is OSTF 6.0.0. Reviewed edits after asset recovery were released as a preview. Removing three verified intermediate ZIPs for SDK 1.1.3 reclaimed about 58 MB. [Official release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.4) · [Publication receipt](../../../releases/receipts/SDK-1.1.4.json) · [Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49530585634)

The Windows CLAP sidechain fixture processed 16 consecutive blocks containing subnormals and checked output, input bytes, and restoration of the floating-point mode on success and refusal. The independent validator passed 32 cases on the same binary. Repeating the timing case four times gave two passes and two warnings. CI retains the raw JSON and stderr when the validator warns. [Verification procedure](SDK_ADOPTION.md#retain-independent-clap-validation-with-sidechain-replay)

One note using the mapped preset was saved in a Windows DAW. A fresh process reopened the project and rendered it again. All 10,240 stereo frames at 48 kHz matched exactly, with a maximum difference of one PCM24 code from the reference waveform. The 12 preset state bytes matched across saves. An acceptance check now verifies reopening with just the two WAV files. [Reproduction steps](SDK_ADOPTION.md#instrument-preset-map-draft)

The JavaScript and Python reference hosts verified recovery on the same OSTFP, exchanged proposals, saved, reopened and executed Undo. The saved OSTFP files were byte-identical, and changed proposals and competing saves or Undo were refused. A real DAW has yet to verify direct saves through the JavaScript host. The next check runs the test in distribution CI on three operating systems. [Reproduction steps](SDK_ADOPTION.md#replay-the-detached-adoption-bundle)

In a live Windows DAW, an approved velocity was applied to the MIDI take after asset recovery. The edited project and the project after Undo were both saved. Reopening them in a new process preserved the corresponding MIDI bytes. A stale Undo was refused after a competing edit. [Reproduction steps](SDK_ADOPTION.md#replay-the-detached-adoption-bundle)

The Python reference host accepted a reviewed preview after asset recovery, saved the velocity edit to SQLite, reopened it and performed Undo. A Score that differs from the preview or a competing save is refused. [Reproduction steps](SDK_ADOPTION.md#replay-the-detached-adoption-bundle)

After asset recovery, a velocity edit that matches the reviewed Score can be staged as an OSTFP. TypeScript and Python produced identical output. The checks verified updated Production references, preserved external declarations and packaged assets, and successful reopening. [Usage](SDK_ADOPTION.md#replay-the-detached-adoption-bundle)

A Windows DAW called the Python reference host and ran five pre-edit recovery checks. The archive, MIDI events, revision and Undo and Redo labels were preserved. The existing Undo and Redo worked, and the MIDI events matched after reopening the native project in a fresh process. [Reproduction steps](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

The Package C ABI and Tools asset recovery checks now have a reproducible command. Windows replay compared a missing, mismatched and verified preset and confirmed that the archive stayed intact and the host stopped before contacting a Tool. Distribution CI confirmed matching decisions on all three operating systems. [Reproduction steps](SDK_ADOPTION.md#replay-the-detached-adoption-bundle) · [Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49522587381)

Edit-scope checks after asset recovery were staged for SDK 1.1.3, with a reassessment test in distribution CI on all three operating systems. The Windows DAW trial stopped during startup plug-in scanning. Editing and reopen remain unverified in that host. [Release note](releases/SDK-1.1.3.md)

SDK 1.1.3 was released. The tag pins the commit verified by distribution CI on all three operating systems. All five public assets were downloaded again and checked for size and SHA-256. The specification is OSTF 6.0.0. Edit-scope checking after asset recovery is a preview. Deleting ten verified duplicate downloads from earlier releases recovered about 90 MB. [Official release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.3) · [Publication receipt](../../../releases/receipts/SDK-1.1.3.json) · [Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49517167980)

The JavaScript and Python Tools reference hosts now check assets after recovery. They used the same OSTFP to compare a missing, mismatched and verified preset, a stale archive hash and an unreadable file. After verification, reading was ready and editing still required dependency review. Every case preserved the source archive, Undo history and output directory. The next step is to reproduce the reassessment in an independent live host. [Reproduction steps](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

The retained-audio receiver now accepts the OSTFP hash established during opening. It rejects a stale hash before opening assets or the receipt. All 29 preview and recovery regressions passed with the SDK 1.1.1 Python distribution. Removing three duplicate CI archives after publication freed about 58 MB.

Separate from the SDK 1.1.2 candidate, the edit scope can now be inspected for an OSTFP with restored required assets. The shared TypeScript and Python fixture compares original identity, refusals for missing or mismatched bytes, and the package and companion reviews that remain after verifying the assets.

The fallback WAV recovered with the required preset matched the saved and reopened REAPER and Transit recordings. The range was frames 12000 to 42000 at 48 kHz. Both replays matched the WAV hash and render source identities. Missing or changed presets and stale OSTFP or receipt selections were refused with position-specific diagnostics. The verification reused existing host recordings.

SDK 1.1.2 was published. The release tag pins the commit that passed all 28 distribution CI jobs across three operating systems. The five public files were downloaded again and verified by size and SHA-256. The specification edition is OSTF 6.0.0. The next edit-scope work was recorded on a separate branch. [Official release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.2) · [Publication receipt](../../../releases/receipts/SDK-1.1.2.json) · [Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49505370261)

The JavaScript and Python reference hosts now verify a user-selected required preset and WAV and reassess the same OSTFP. They check the archive hash before opening assets. The shared fixture covers missing files, hash mismatches, recovery, revocation, stale archive selection and an unreadable local file. Preview, editing, rendering and real-time processing retain their individual checks. The released SDK 1.1.0 npm archive and wheel replayed the workflow, including the SDK 1.0 calling convention and nine native DSP preflight tests. Next, compare the native reference readers on the same fixture. [Recovery steps](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

The existing Windows x64 Package C ABI reference reader also matched five asset decisions for the same OSTFP, the optional and duplicate asset controls, and the original archive hash. The generated API reference difference flagged by distribution CI was corrected and will be rechecked in the next candidate.

The asset recovery workflow was staged as SDK 1.1.1, a patch candidate using OSTF 6.0.0 and carrying forward the stable SDK 1.0 operations. Distribution is verified against the candidate commit, with separate approval for formal publication. [Release notes](releases/SDK-1.1.1.md)

SDK 1.1.1 was published. The release tag pins the commit that passed all 28 distribution CI jobs across three operating systems. The five public files were downloaded again and verified by size and SHA-256. The specification edition is OSTF 6.0.0. The next milestone continues retained-audio handoff on a separate branch. [Official release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.1) · [Publication receipt](../../../releases/receipts/SDK-1.1.1.json) · [Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49496462261)

SDK 1.1.0 is being prepared for an interim formal release. The specification reference is OSTF 6.0.0 and the published compatibility baseline is SDK 1.0.0. The candidate covers verified work to date. Formal publication follows package checks and hash verification for the candidate.

SDK 1.1.0 was published for OSTF 6.0.0. The release tag pins commit 55fd568e7f1d, which passed distribution CI on Windows, macOS and Linux. All five public assets were downloaded again and verified by size and SHA-256. MIDI 2.0 save and reopen in independent DAWs, AU host coverage and further real-time safety verification remain open. [Official release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.0) · [Publication receipt](../../../releases/receipts/SDK-1.1.0.json) · [Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49470716425)

CI for candidate `5415c1543f20` CI passed the same cases on both reference Tools hosts. The Windows DSP WAV job timed out at 8 minutes after uploading artifacts, so the job limit is now 15 minutes. The stability gate flagged six API signature differences. The review confirmed the additional arguments and inspection result changes. The `sdk/SCOPE.json` file records the exact digests and compatibility rationale. All five gate unit tests passed. The next step is distribution CI for the commit containing this change.

The Windows CLAP reference fixture can now query wait chains from an observer thread. In Transit, the mutex calibration succeeded and replay checked 201 callbacks and 96,000 stereo frames at 48 kHz. Zero wait samples could be attributed to a callback, leaving wait status inconclusive. The REAPER attempts produced no usable capture.

The Python and JavaScript receiving examples now bind sustained sidechain recordings to the saved graph in the OSTFP being opened. All JSON results matched in six cases covering the standard and strict policies, the original projection, a mismatched graph ID, a missing DSP document and a changed compressor ratio. The ratio diagnostic located the field in the DSP document while the project remained readable.

The saved Portable DSP compressor graph matched detector inputs measured in two independent DAWs. On Windows x64 at 48 kHz, the saved graph and C ABI each reproduced 96,000 stereo frames from each capture byte for byte. The C ABI kept continuous state across 488 and 950 observed processing blocks. Relocation preserved the result, and a control without the DSP document was rejected. One host still failed the strict resource condition in the live observation.

The SDK adoption matrix can now replay a paired MIDI 2.0 save and reopen capture. A relocation control using recorded reference-host traces reproduced the saved Clip File, ordered UMP and 8,000 stereo PCM frames. It refused a one-byte change to the reopened PCM at its receipt location. A separate run checked the supplied binary bytes. Positive delivery across an independent DAW save and reopen remains unverified.

The MIDI 2.0 acceptance example now checks a receipt that binds the saved project, host executable, CLAP binary and both captures. Nineteen regression tests passed, including substitution and duplicate-session refusals. Replay reproduced delivery in the reference host and absent delivery in the independent DAW. Positive delivery across an independent DAW save and reopen remains unverified.

The SDK rebuilt the inputs from the same OSTFP and compared the saved Portable DSP graph with the CLAP sidechain in REAPER 7.86. On Windows x64 at 48 kHz, 3,000 stereo frames matched exactly at each stage: active, detached, Undo and reopen. The capture was taken before device output. Verified saved-state and asset handoffs are candidates for an interim release, pending distribution checks on three operating systems at a pinned commit.

The sidechain DAWproject handoff can now calculate the detector-active and detector-silent waveforms with a saved Portable DSP graph. The generated DAWproject was byte-identical to the one imported into Transit. All five retained captures matched the graph waveforms, including import, active, detached, Undo and reopen. A different compressor ratio was refused before export with the saved field location.

Transit and REAPER each processed a fresh 96,000-frame capture. Detector input and PCM matched within tolerance and all observed callbacks met their deadlines. The strict resource policy refused this capture because of recorded Transit process activity. The Python and JavaScript readers agreed on the first callback location and its counter values.

Saved-graph preflight can now verify a CLAP endpoint observation. Silent output on Windows x64 measured 300 blocks per route at 48 kHz and 480 frames. Neither route showed heap allocation or I/O in the observed scope. Every CLAP block met its deadline, and one C ABI block exceeded it. The preflight refused the observation with a different CLAP module.

Startup preflight now refuses an unreadable OSTFP or unsupported DSP graph before loading the library. With endpoint observations bound to the same C ABI 1 binaries, 48 kHz met the rate-preservation requirement and 96 kHz was refused because the endpoint converted it to 48 kHz. The 96,000-frame comparison from two independent hosts replayed successfully, and the policy requiring no callback resource activity refused the recorded activity.

Both Python and TypeScript refused two cases with boolean detector coefficients or input width. The Windows x64 preflight loaded C ABI 1, matched the valid saved configuration, and refused the invalid configuration with a pointer in the original node order before checking the endpoint.

The Portable DSP offline renderer now locates invalid input IDs, nodes and connection endpoints. TypeScript and Python agreed on the JSON Pointers in eight additional cases using the second graph in the saved document. Across all 43 cases, codes, messages and successful PCM matched the earlier local distributions.

Native DAW save and reopen evidence is now bound to the receiver checks for the same Score. Both MultitrackStudio Lite 11.4.2 exports contained the same performance, but strict mode refused differences from the source UMP in group, pitch attributes and event timing. A mismatched embedded Clip File reports the member path and packet position.

MIDI 2.0 processing ran in the CLAP reference host and produced identical PCM across block partitions and reopening. Replaying the retained REAPER capture for the same Score confirmed identical MPE notes and PCM before and after reopening. The MIDI 2.0 control reported absent capability declaration and UMP delivery. Changing only the UMP target produced a JSON diagnostic with the packet position and frame.

The same OSTFP was reopened and rendered through FluidSynth 2.6.3 for MPE and the MIDI 2.0 reference receiver. On Windows x64 at 48 kHz each route reproduced its PCM exactly after reopening. The MPE test kept the other voice byte-identical, and the MIDI 2.0 test detected a wrong Note Index.

Added a reference example that checks MIDI 1.0, MPE and MIDI 2.0 before exporting the same score with two overlapping notes of the same pitch. Python 3.11.0 and 3.13.9 produced identical JSON using the installed SDK. Playback and port delivery are outside this check.

The acceptance ZIP reproduced the same MIDI diagnostics from its bundled wheel after extraction to a new location. The replay verified 822 inventory files.

The Windows development checkout passed the npm and wheel distribution suite. The 18 staged schemas and specification sources were regenerated, and the package SHA-256 digests matched. Release evaluation requires distribution tests on Windows, Ubuntu and macOS for the pinned candidate commit.

When native restoration fails on multiple tracks, each track can now switch to its reviewed replacement WAV. The CLAP reference host submitted two distinct saved states to an incompatible control plug-in, which rejected both. SDK 1.0.0 reproduced both WAVs byte for byte and kept the other track on its native path when only one refusal was supplied. Duplicate receipts and substituted state from another track returned the receipt location while preserving the original OSTFP and the existing output. Relocating the acceptance ZIP reproduced the output.

An audition mismatch and a native state refusal were replayed on separate tracks of the same project. Reusing the audition evidence required matching the original archive and receipt, preset, approved WAV, notes and clock. REAPER and Transit saved their native projects and reopened them in new processes. All four 48 kHz PCM24 exports matched the approved 10,240-frame stereo sum exactly. The relocated 26-file ZIP reproduced the comparison and refused repinned substitutions of a media reference, PCM and the original audition receipt.

The mixed-reason case ran in REAPER with direct master routing. The lead changed to the native instrument only when its restored state matched the current generation and route before the boundary. Fresh-process reopen reproduced the decision. Late, withheld, stale and foreign controls kept the lead WAV. The peer WAV continued in all cases, with 30,720 stereo frames checked per run at 48 kHz. Retained cycles matched exactly and the switched cycle differed by at most one PCM24 code. The relocated 73-file ZIP reproduced the results.

Transit 0.7.6 ran the same mixed case on Windows x64 using its null audio backend at 48 kHz with 512-frame callbacks. Each of the six cases was checked over 36,864 stereo frames. Late, withheld, stale and foreign readiness kept both retained WAVs exact. The native lead started one frame early on first playback and after reopening the prepared session. The unaligned difference peaked at 19,019 PCM24 codes. Accounting for the observed offset brought the lead and master differences within one code, and the peer WAV stayed aligned. The relocated 69-file ZIP reproduced the checks. Sample-aligned switching and physical output are unverified.

The MIDI events delivered to the CLAP instrument in Transit were captured in the fresh, reopened and late-readiness cases. The score places onset and release at frames 25,576 and 28,651, and all three runs delivered them at 25,575 and 28,650. The difference arises upstream of the selector, and the instrument output was identical in the control that retained the WAVs. The relocated 48-file ZIP reproduced the result and the checker rejected a trace with a one-frame onset edit.

The reference restore gate now offers an opt-in timing check for hosts that require sample-aligned playback. It keeps the retained WAV unless it receives evidence for the same route, state and generation before the boundary. A mismatch reports the first differing position and the expected and observed frames. In Transit, a valid instrument state without qualifying advance timing evidence produced source-timing-unavailable and both WAVs matched exactly. The next checks will compare additional rates and block sizes and verify a sample-aligned native route on a real host.

The same timing check ran on a WASAPI device. The requested buffer was 128 frames and the observed callbacks were 480 frames. At 48 kHz both retained WAVs matched exactly over 36,864 stereo frames. The instrument's onset and release events arrived one frame early, matching the 512-frame null audio backend. Measurements were taken from the host callback. The timing at the physical output remains unmeasured.

Both the device and project were set to 44.1 kHz, and the WASAPI callbacks measured 441 frames. Converting the score-relative time from the clip origin gave expected note-on and note-off frames of 25,495 and 28,320. The instrument received those exact frames on first playback and after reopening in a separate process. Timing proof was unavailable before the switch boundary, so both retained WAVs remained selected. The selector and master PCM each matched bit for bit after reopen. A relocated 33-file ZIP reproduced the results and rejected an altered rate and a one-frame onset change.

At 44.1 kHz in Transit, measured rehearsal timing qualified the native switch before the boundary on first playback and after reopening in a separate process. The reference adapter checks that the current and rehearsal projects match apart from the title derived from the save destination, then binds the observed onset and release frames to the active route. The comparison covered 36,864 stereo frames per run. After the switch the selector and direct instrument PCM matched bit for bit, and the peer maximum difference was 0.0625 PCM24 code. Instrument, selector and master PCM each reproduced bit for bit across reopen. The relocated 66-file ZIP reproduced the result and rejected edits to the timing generation, rehearsal tempo and retained WAV. Timing at the physical output remains unmeasured.

Two windows on either side of the native switch were checked through WASAPI process loopback. Playback followed a capture-ready notification, with 44.1 and 48 kHz recorded separately. The two window offsets matched within each of the four recordings covering first playback and reopen. Peak absolute difference was 0.000424 at 44.1 kHz and 0.003155 against a linearly converted reference at 48 kHz. A concurrent capture with altered window spacing was rejected even though WASAPI reported no discontinuity. A relocated 109-file ZIP reproduced the results. The measurements cover process loopback. Physical output timing remains unmeasured.

The same strict timing conditions were tested in REAPER at 48 kHz. CLAP input in the rehearsal and live runs delivered onset and release at frames 25,576 and 28,651. Valid timing selected the native source at frame 24,576 on first playback and after reopening in another process. An onset modified by one frame and a missing timing receipt both preserved the two WAVs exactly. The comparison covered 30,720 stereo frames per case. A 54-file ZIP replay reproduced the result after relocation and rejected edited timing and rehearsal-project evidence. The measurements cover instrument and host callbacks.

The REAPER master tap mutes its output by default, so pass-through was enabled explicitly for output capture. At 48 kHz over WASAPI, initial playback and a separate-process reopen each checked 24,289 stereo frames across three playback windows and their intervening silence. The process-only capture matched host PCM bit for bit. After applying the measured Windows playback level, the isolated endpoint capture had a peak absolute error of 8.36×10⁻¹⁰ and a continuous device clock. A relocated 71-file ZIP reproduced these checks, and both capture checks rejected modified PCM in silence. The capture covers digital output. The physical connector remains unmeasured.

Four original frozen-track ZIPs can now replay the REAPER timing controls, REAPER WASAPI output and Transit process loopback together with SDK 1.0.0. The acceptance profile pins archive SHA-256 and size and identifies the recorded host, adapter and measurement scope. The runner extracts one recording ZIP at a time and cleans it up when finished. The Windows x64 run reproduced the reports and rejected a swapped archive and an equal-size one-byte edit. The original inputs are local test records and may contain paths from the recording machine.

The third-party replay copies use relative media paths in 22 saved projects and clear the recording machine's RPP render destinations. WAVs sit at the referenced locations, and the original OSTFP and PCM bytes are preserved. The before-and-after project and suite SHA-256 values are recorded, and the three timing, audio and switching results reproduced. The 56-file ZIP was extracted separately and replayed with installed SDK 1.0.0 without launching a DAW. Controls refused injected local paths in RPP, Transit and nested OSTFP text.

The acceptance example now requests reading, preservation of unknown data, editing and offline rendering from one offer. It checks selection of a read-only viewer and selection of an offer that also preserves and edits. The bounded 48 kHz stereo render requires further checks, and 44.1 kHz mono is refused with locations for both limits. All four results matched in Python and JavaScript from the checkout and installed SDK 1.0.0. The specification and public API are unchanged.

The installed Windows C ABI DLL ran gain, biquad and delay in series. At 48 and 96 kHz, the 17 stereo frames matched the reference PCM for both four- and seven-frame partitions. Across 16 processing windows, shared Debug CRT allocations and releases and process I/O increments were all zero. The synchronous read and heap controls registered activity.

A separate observer thread sampled the same Windows C ABI processing chain. Each of five runs processed 32,768 128-frame blocks at 48 kHz. No waits or unknown states were seen in 115 active snapshots. The known mutex and its owner were detected in every run, and a control with a wait in the processing window failed. Short waits between samples, waits unsupported by the Windows observer and DAW deadlines remain unverified.

The acceptance ZIP can now include the Windows wait-chain test. Staging verifies the original logs and library hashes and retains observations without machine paths. Offline replay recalculates the five runs and the injected-wait control. It refused four changes to log bytes, sample rate, run count and the detected wait count in the control.

The WASAPI device records now support separate recomputation of DSP time and estimated queue margin at submission. A 48 kHz endpoint drove 300 blocks at each client rate of 44.1, 48 and 96 kHz. The 900 blocks had no DSP budget overrun, empty queue or estimated queue-budget overrun. The probe submitted silence, and audible dropout was outside the test.

Windows x64 WASAPI at 48 kHz submitted audio for 250 blocks in each of the baseline and stall control runs. The baseline matched all 96,000 stereo loopback frames and both guards, with zero DSP overruns and queue warnings. In the control the queue ran empty at block 80 and both channels were zero where a pulse was expected, with zero DSP overruns. The estimated sample time from the packet clock fell during the stall. The report can be replayed against the PCM hash. The next step is a relocatable acceptance fixture. Physical output was not measured.

The acceptance ZIP includes the WASAPI baseline and stall control. After extraction to a different directory, offline replay reproduced both results without launching the test executable. Packaging refused the two runs in reverse order before writing the ZIP.

The mono-sidechain compressor was also checked for 300 callbacks per client rate at 48 and 96 kHz on a 48 kHz WASAPI endpoint. Both runs had zero DSP overruns, empty queues or estimated queue-budget overruns. PCM was checked before silent submission. The next step is to capture detector-dependent stereo PCM through loopback.

On 48 kHz WASAPI, the mono-sidechain compressor matched all 96,000 stereo frames, including pulses attenuated by the detector and pulses that retained their amplitude. In the submission stall control, the queue emptied at block 80 and a pulse was missing at relative frame 33,120. Both runs can be replayed from the acceptance ZIP. Measurements cover process loopback.

Running the same sidechain test with a 44.1 kHz client on a 48 kHz mix enabled rate conversion, and the first pulse amplitude failed the exact comparison. The acceptance ZIP includes the mismatch record and Float32 capture. Replay from another directory reproduced the first difference and refused a report with an altered difference position.

The C ABI was replayed at the measured block boundaries of two 44.1 kHz DAWs and compared directly with the retained CLAP callbacks. All 8,191 stereo frames matched bit for bit in both runs. A program channel swap was detected at frame 0. Disconnecting the detector or delaying it by one frame first differed at frame 1,025. The acceptance ZIP and a local C ABI library reproduce the comparison.

The Windows VST3 reference host reopened 48 kHz mono and 44.1 kHz stereo projects in fresh processes. The four cases covered the original OSTFP and a detector-gain edit. Active main and auxiliary inputs, the main output, post-render state bytes and 720 frames of PCM matched after reopening. The stereo run detected a channel swap, a disconnected detector and a one-frame detector delay. Replay refused evidence with a changed auxiliary width, state bytes or a reused process ID.

An independent VST3 DAW imported distinct 44.1 kHz stereo program channels, the mono detector and the saved state. It disconnected the pre-fader detector route, restored it with Undo and reopened the saved project in a fresh process. The active, undone and reopened stereo bounces matched all 720 measured reference-host frames exactly. Disconnecting changed the output. Both native state chunks matched the original bytes in all four saves. Replay refused altered process, tap, module and controller state evidence.

Two independent VST3 DAWs were checked with the same OSTFP. One used a mono auxiliary input, and the other requested a stereo auxiliary input. For the latter, the test module kept the second auxiliary input unconnected and refused nonzero samples on it. All 720 stereo frames at 44.1 kHz matched byte for byte across the two hosts at all four stages: active, disconnected, Undo and fresh-process reopen. The evidence retains each module identity and the bus negotiation log. A comparison claiming the different modules were the same binary was refused.

The same VST3 module captured auxiliary input from two DAWs. One duplicated the mono detector onto the second channel at 360 of the 720 frames with nonzero samples. The other kept the second channel silent throughout. The test build accepted silence or identical samples. The active, detached, Undo and fresh-process reopen captures from the two hosts matched byte for byte over 720 stereo frames at every phase. An independent auxiliary signal and an altered capture with a refreshed hash were both refused.

The Windows x64 reference-host test also ran with input tracing disabled. At 44.1 kHz, 258 callbacks per layout covered 32,765 frames. At 48 kHz, 1,033 callbacks per layout covered 131,069 frames. Both the silent and duplicated layouts matched the mono detector PCM byte for byte. Debug CRT allocations, frees and process I/O counter increments were all zero during processing. Each rate's calibration detected one allocation, one free and one synchronous read. Seven CTests and eleven Python acceptance replay tests passed. Blocking waits, real DAW deadlines and physical output remain unverified.

Software playback at 44.1 kHz was measured in two Windows x64 DAWs using the same VST3 binary. REAPER was checked from frame 4,096 in 112 calls and Transit from the start in 70 calls. Left output matched reference PCM byte for byte for the shared 28,669 frames. The longest processor calls were 3.3 and 10.0 microseconds, respectively, and none exceeded its block period. Relocating the acceptance ZIP reproduced the results. Controls that changed detector input, playback position or an input partition were rejected.

The trace now records both output channels on the same callback boundaries. At 48 kHz with device playback, REAPER and Transit matched the reference PCM byte for byte in both channels over 32,765 frames from the start. The maximum processor call took 4.4 microseconds in REAPER and 3.7 in Transit. At 44.1 kHz with software playback, both channels matched in the common 28,669-frame window. The 49-file ZIP reproduced the result after relocation. Controls rejected modified or truncated right PCM and a missing device observation. The capture point was the plug-in output. Physical output and host-wide deadlines remain unverified.

At 48 kHz, VST3 output and WASAPI process loopback were compared from the same playback. Transit matched all 32,765 stereo sample values, and the right-channel byte differences were signed zeros. REAPER's master values matched both VST3 outputs. Its earlier loopback had a signal extent 928 frames shorter, and a repeat with the master tap matched a linear gain over the first 512 frames. No packet anomaly flags appeared in the comparison windows. The relocated 45-file ZIP reproduced the results. Strict comparison refused the REAPER result, and altered process IDs and capture readiness times were also refused.

<a id="2026-12-18-sdk-1126を正式公開"></a>
## 2026-12-18 Publish SDK 1.1.26

SHA-256 matched for all six assets. The published npm and wheel passed the acceptance ZIP replay with identical WAV after reopen and Undo.

## 2026-12-18 Independent distributions

[Release checklist](../../../releases/APPROVAL.txt) · FEATURES.tsv · Keys 0.24.0 · Windows x64 MSVC · 48000 samples · energy 113.58265251 · 2/2 ZIP.

[HPSS + Portable DSP 2026.12.18-rc.1](../../../releases/receipts/Independent-2026.12.18-rc.1.json) · GitHub Pre-release · 5c1cc1f30 · Windows x64 · C 1/1 · C++ 6/6 · SHA-256 OK · cleanup 1,460 files / 318,184,008 bytes.

## 2026-12-18 Keys 0.24.0

[Instrument DSP](../../../../sdk/instrument-dsp/README.md) · C++17 · sdk-v1.1.25 + 0ccdf7d · codex/keys-024 → develop. Windows x64 MSVC tests passed. All 30 WAVs matched the original. In 18 benchmark cases, some buffers missed deadlines. Other platforms unverified. SDK API and reader diagrams unchanged. Next, separate CPU and elapsed time using `cl /EHsc /std:c++17 /O2 benchmark.cpp && benchmark.exe`.

<a id="2026-12-18-受入zipで復元判定からundoまで検証"></a>
## 2026-12-18 Verify restore assessment through Undo from the acceptance ZIP

The isolated development build replayed fourteen native restore conditions. The same acceptance ZIP verified seven malformed inputs with Python, JavaScript and Package C, preset recovery, reopening and Undo. The original and existing output stayed intact, and the recovered WAV matched.

<a id="2026-12-18-ネイティブ状態の復元を事前判定"></a>
## 2026-12-18 Assess native state restoration before loading

The Python and JavaScript Plugin APIs agreed on fourteen native restore cases including an absent renderer, changed format, ID or version, bypass, missing saved state and a stale archive. The checks retained the original OSTFP and the saved-state identity.

<a id="2026-12-18-配布zipからostfp試験を再現"></a>
## 2026-12-18 Replay OSTFP tests from the distribution ZIP

With the 1.1.26 candidate npm archive and wheel, seven retained-audio diagnostics matched Package C. The restored WAV matched after opening and after Undo. The replay refused an incorrect ZIP hash and a modified project.

<a id="2026-12-18-sdk-1126-配布候補"></a>
## 2026-12-18 SDK 1.1.26 distribution candidate

SDK 1.1.26 aligns retained-audio and opaque binding diagnostics. Distribution and compatibility will be verified against the candidate commit on three operating systems.

<a id="2026-12-18-代替音声一覧の型違いを診断"></a>
## 2026-12-18 Diagnose malformed retained audio lists

On Windows x64, the C ABI, Python and JavaScript agreed on the location of a malformed alternative list or entry. All 31 retained audio cases and the replay of the same WAV after preset recovery passed.

<a id="2026-12-18-保存済み音声の範囲オブジェクトを検証"></a>
## 2026-12-18 Validate retained audio coverage objects

On Windows x64, the C ABI, Python and JavaScript identified the same alternative ID and coverage JSON Pointer when the coverage object was missing or was text. The 28 retained audio controls and the WAV replay after preset recovery passed.

<a id="2026-12-18-保存済み音声の試聴範囲を検証"></a>
## 2026-12-18 Verify retained audio coverage for preview

The Windows x64 C ABI, Python and JavaScript all blocked preview and identified the same alternative coverage when the start Tick was missing or duration was text. The 26 retained audio controls and the replay after withdrawing and restoring the preset passed with byte-identical WAV output.

<a id="2026-12-18-付随文書の素材紐付けを診断"></a>
## 2026-12-18 Diagnose bindings to companion documents

The Windows x64 C ABI, Python and JavaScript rejected four invalid bindings targeting required or optional supplement and metadata documents. The Manifest row, resource ID, and availability of the original and Score overview matched. Existing handling of companions without bindings was also exercised.

<a id="2026-12-18-sdk-1125-正式公開"></a>
## 2026-12-18 SDK 1.1.25 published

Published SDK 1.1.25. Distribution and native acceptance passed on Windows, Ubuntu and macOS. All six files downloaded from the public release matched their recorded byte lengths and SHA-256 digests. The release includes OSTFP acceptance fixtures, expected diagnoses and replay instructions.

<a id="2026-12-18-sdk-1125-配布候補"></a>
## 2026-12-18 SDK 1.1.25 distribution candidate

Prepared the SDK 1.1.25 distribution candidate with OSTFP diagnostics, Notation previews and independent-host CLAP seek evidence. The published specification remains 6.0.0. Distribution and native acceptance are to use the same candidate commit on three platforms.

<a id="2026-12-18-ostfp紐付けの欠落と重複を診断"></a>
## 2026-12-18 Diagnose missing and repeated OSTFP bindings

The Windows x64 C ABI, Python and JavaScript distinguished undeclared asset IDs, absent target documents and repeated resource bindings. All three agreed on the Manifest row, resource ID and rejection reason and retained access to the archive and Score overview. The existing strict C ABI rejected all three without writing output.

<a id="2026-12-18-ostfp素材種別の診断"></a>
## 2026-12-18 OSTFP resource kind diagnostics

On Windows x64, the C ABI, Python and JavaScript agreed on the Manifest binding location, resource ID and rejection reason when a DSP resource was assigned the Expression resource kind. The old DLL missed the mismatch. The archive and Score overview remained available and affected operations were blocked. Existing external asset reassessment and retained audio preview also passed.

<a id="2026-12-18-歌声合成の内部プレビュー"></a>
## 2026-12-18 Internal singing synthesis preview

Based on develop at e5995aea7, added the [Python singing synthesis example](../examples/sdk/singing/README.md) . On Windows, check.py and preview.py verified three OSTF 6.0.0 voices at 24 kHz and 16 bit, each five seconds long. Both timbres yielded an estimated 292.68 Hz for the opening solo D4. Listening and external editor import remain unverified. Next is explicit consonant anticipation. The specification and public APIs are unchanged.

<a id="2026-12-18--保存した音声の再読込"></a>
## 2026-12-18 — Reopening saved audio

C ABI 1, Python and JavaScript returned the same code, resource ID and binding location for three local binding cases with a mismatched hash, media type or byte length. Exact source retention and the verified Score overview stayed available. Edition reading, editing, preview and rendering were blocked.

The native-reader matrix now requires relocated recovery and the three-language opening report to identify the same archive and verified external files. It checks that a binding for one document does not affect another document with the same resource ID. Earlier release evidence still verifies with its existing criteria. The four API indexes reported stale by the Ubuntu documentation job were regenerated.

The relocated Package C replay now compares remaining local binding findings with the scripting fixture after external recovery. On Windows x64, five cases, two input controls, two buffer-overlap controls and local-file rechecks passed.

Package C now diagnoses missing local bindings for Core, Portable DSP and Musical Expression resources. The shared ID fixture returned three findings with no bindings, and two for Core and Expression after adding only the DSP binding. C ABI 1, Python and JavaScript agreed. The previous DLL failed this new acceptance check.

Package C opening now reports an unbound Production asset after verifying the external preset and audio. For one OSTFP, Windows x64 C ABI 1, Python and JavaScript agreed on the diagnostic code, member path and asset ID. Original identity and verified external identities remained available. Reopen and Undo checks passed.

Targeted wait sampling used the audio thread identified in a rehearsal in the same Transit process. The 59 queries took at least 28.9852 ms each, against a longest measured callback of 0.2952 ms. None fit the callback windows. Post-seek PCM matched the reference. Windows denied access to the finer-grained WPR profile in this environment.

The live-seek verifier accepts an independent Windows wait observation. Post-seek PCM matched the reference in the Null Audio run. None of the 35 samples fit inside a selected callback on its thread. The report exposes coverage and reasons for unassigned samples; scheduler waits remain unverified.

Calibrated counters measured a second live seek in both hosts. Neither boundary callback recorded tracked allocations, frees or I/O counter increments. Transit recorded one host-process other-I/O increment in a later callback. Both processors matched the reference, and QPC measured time between the calls. Wait causes and device output remain unverified.

A second Windows x64 host sought to zero during playback and reproduced all 48,000 frames byte for byte with the same recovered preset. The Null Audio session placed the media at frame 4096. Host status and the plug-in project clock were recorded separately. No explicit reset was observed.

A Windows x64 WASAPI host sought to zero during playback. Its 28,800 frames before the seek and 48,000 frames after it matched the reference PCM byte for byte. The trace recorded no explicit processor reset. This capture did not measure allocation, blocking or device output. The verifier and guide distinguish a live seek from a stop and restart.

The Windows x64 CLAP reference host verified an explicit reset after loading the recovered preset. Without a reset, detector history changed the first block. After resetting, all 48,000 PCM frames and the saved preset matched byte for byte with 256- and 509-frame blocks. Live seeking in a DAW and this test on Linux and macOS remain unverified.

Published SDK 1.1.24. Distribution checks passed on Windows, Ubuntu and macOS. All six GitHub Releases downloads matched the verified digests and byte lengths.

A second host using WASAPI matched all 48000 reference frames after restarting. The verifier also accepts a fixture placed at project frame zero.

An independent host using the recovered preset stopped during playback and restarted from frame zero. All 48000 stereo frames matched the reference after restart. The trace recorded no CLAP reset call. The checker rejected an incorrect start, a missing restart, changed PCM and a missed deadline.

The reference command verifies the capture archive using its independently reviewed digest. All four initial and reopened captures matched the reference. It rejected a changed WAV, a duplicate member, an incorrect start frame and a preset missing from the OSTFP declaration.

On Windows x64, REAPER 7.86 with WASAPI and Transit 0.7.6 with Null Audio used the same repacked OSTFP and verified CLAP preset. All 48000 stereo Float32 frames at 48 kHz matched the reference bytes on initial playback and after reopening in a new process. Each REAPER run covered 334 callbacks of 144 frames. Each Transit run covered 94 callbacks of 512 frames. No callback exceeded its block duration. Transit host-process counters recorded one other I/O event initially and twelve after reopening. Blocking and Transit's physical output were outside the measurement.

Prepared the SDK 1.1.24 distribution candidate. The baseline commit passed a local TypeScript build and 26 Notation tests per SDK. Three-platform distribution verification and publication for the candidate commit are pending.

The repacked OSTFP passed a fresh SHA-256 check and the required CLAP preset was restored. The offline 256- and 509-frame runs matched 48000 reference PCM frames at 48 kHz. REAPER 7.86 matched those frames in 334 callbacks in each of the initial and fresh-process reopen runs. The host used 144-frame callbacks, with no deadline overruns. Host I/O was observed during the initial run. Blocking was outside the measurement.

The saved Transit session and its media were relocated and reopened with the original WAV temporarily withheld. All 36000 Float32 frames at 48 kHz matched the earlier output. The reference rejects a missing saved WAV or a changed sample. All 32 regression tests passed. Five old verification or Rust files were copied to E and hash-verified, increasing free space on C by 89,710,592 bytes.

In Transit 0.7.6 on Windows x64, the same DAWproject opened directly. Move and Undo restored frames 12000 through 23999. The first and fresh-process reopened Float32 mixes matched across all 36000 frames. The maximum per-channel error against the expected mix with the host pan law was 2.5e-8.

External audio from the rebuilt OSTFP was exported as DAWproject, saved in REAPER 7.86 and reopened in a fresh process. Both exports matched all 36,000 mono PCM16 frames at 48 kHz, including the audio from frame 12,000 to 24,000 and silence on either side. All 31 reference tests passed.

The reference saver now combines Package C with scripting validation. For an OSTFP requiring external audio and a preset, Python and Package C agreed on the new ZIP hash and both assets. Retrying without audio kept the previous save intact. Six old Rust libraries were copied and hash-verified on E, increasing free space on C by 49,319,936 bytes.

The new reference saver verifies an external preset and rebuilds the OSTFP. Using SDK 1.1.23, Python saved ten members matching the original bytes and JavaScript returned the same opening assessment with the new hash. The checks refused the old hash, missing or wrong assets and an occupied destination. Removing four obsolete Rust intermediates totaling 69,233,450 bytes increased free space on C by 51,748,864 bytes.

Development resumed from SDK 1.1.23. The web receiver checks the PCM report, original OSTFP, sample rate and clip placement before starting the browser. All 30 tests and the 44.1 kHz and 48 kHz Edge comparisons passed with the isolated public Python wheel.

<a id="2026-12-17--外部プリセットの復旧再検査"></a>
## 2026-12-17 — External preset recovery and replay

> SDK 1.1.23 was published. Distribution and native acceptance passed on Windows, Ubuntu and macOS, and the sizes and SHA-256 digests of all ten public downloads matched. Automatic development pauses after publication verification, as requested. [Official release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.23) · [Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50043687368) · [Publication receipt](../../../releases/receipts/SDK-1.1.23.json)

Removed 656 obsolete Rust incremental compiler cache files from native-media-check and overview-proof to free space on the C drive. The removed files totaled 98,404,036 bytes. Linked binaries and verification records were retained.

Separate Edge processes reopened the saved DAWproject from two paths and produced byte-identical WAV files. All 88,200 mono PCM16 frames matched the reviewed window at 44.1 kHz. All 29 reference tests passed.

The receiving-host PCM comparator accepts the window report SHA-256. It refuses a replaced report before opening audio even when both the embedded PCM and its digest are replaced. The same report matched the retained 48 kHz independent DAW render and 44.1 kHz web receiver output.

SDK 1.1.23の配布候補に外部素材の復旧、譜面編集、CLAPサイドチェイン再生の検証を収録する。規格は6.0.0のまま、SDK 1.0の安定9操作と既存ABIを互換性の検査対象にする。

Regenerated the JavaScript and TypeScript archive API references after distribution CI caught outdated links. The OSTFP handoff sample line links were corrected in all four languages. Nine generated debug symbol files were copied to drive E and their SHA-256 digests verified before the redundant copies were removed from C, freeing 76,001,280 bytes.

The Ubuntu distribution job passed the two-asset local recovery replay. The subsequent preview handoff test expected the older diagnostic shape, so it was updated to compare the new field with the initial assessment without local inputs. Distribution verification now requires all three runners to agree on archive and asset identities and on operation decisions.

The packaged Package C acceptance can now verify a required audio file and preset after relocating them. It was replayed on Windows outside the source tree. Archive and Score identities stayed the same and operations that depend on the assets moved from blocked to requiring their own checks. Distribution CI now includes the same replay.

The Package C reference host now returns the archive identity, Score overview and operation decisions when a local recovery file cannot be read. Windows C, Python and JavaScript agreed for a missing first or second file and an oversized file. A changed archive hash refused recovery before opening any supplied inputs.

When a supplied file was missing or over the limit, the Python and JavaScript reference hosts returned the asset ID and input position alongside the archive identity and operation decisions. With published SDK 1.1.22, they preserved the Score overview and resumed reading the same OSTFP after receiving the correct file.

The sidechain verifier now accepts raw Windows kernel events from the same recording. It checks the process, QPC frequency and recording interval, then selects callback and positive-control threads automatically. Local WPR refused to start collection with access denied (0x80070005). Test data exercised raw conversion. Native collection from sustained playback in the independent host remains unverified.

The sidechain playback example can correlate Windows kernel waits and file reads with the callback intervals verified against PCM. It excludes events outside the selected callbacks and rejects lost events, missing thread coverage and marker-only data. Kernel recording of sustained playback in the independent host remains unverified.

Matched independent Windows wait observations to eight seconds of sidechain playback. The wait control succeeded, but none of the 185 samples could be attributed to the callback thread inside a callback. The result leaves callback waiting unqualified. The complete playing window remained verifiable when the PCM limit was reached after stop. A partial playing capture and samples from another process were refused.

An independent DAW at 48 kHz reproduced all eight threshold changes and 384,000 stereo frames during eight seconds of playback after reopening in a separate process. All 750 callbacks per run were within their block periods. The callback thread recorded zero Debug CRT allocations and frees, while process-wide counters recorded 19 and 45 other I/O operations. Per-thread I/O and waits were not measured.

The retained 96 kHz host comparison combines five callback recordings and four Float32 mixdowns in a ZIP. Replay from another directory checked event positions and PCM without loading the original hosts or plug-in. It rejected a digest mismatch, an extra member, and changes to the PCM and measurement receipt.

A second DAW accepted the 96 kHz fixture and dBFS threshold values and preserved both when the saved session was reopened in another process. Its 1024-frame offline callbacks and the other host's 144-frame callbacks delivered the change at frame 21120 and matched all 14,400 frames in the compared window. Silent-device realtime playback in the second DAW reproduced the same PCM in 512-frame callbacks.

The same threshold and release exercise ran in an independent DAW's 44.1 and 96 kHz offline renders. At each rate the event at 220 ms and callback PCM matched after reopening the saved session in another process. The Float32 WAV window from each render matched the callback. Device playback remained at 48 kHz and its trace was refused as evidence for a different rate.

An independent DAW at 48 kHz delivered the threshold step at frame 10560, offset 48 inside a 144-frame callback. Reopening the saved project in another process reproduced the event position and all 7200 PCM frames. The detector fell silent at frame 11040 and the maximum error against the analytic envelope was about 1.49e-8. The checker refused a one-frame event delay and altered PCM separately.

The Windows x64 CLAP reference host verified the threshold change at 20 ms and detector release at 30 ms at 44.1, 48 and 96 kHz. One callback and uneven callbacks matched byte for byte at each rate, with a maximum error of about 1.42e-8 against the analytic envelope. A separate Debug run detected its positive controls and observed no CRT allocations, frees or synchronous I/O in 512 callbacks per rate.

The published SDK 1.1.22 Windows x64 C ABI verified sidechain compression at 44.1, 48 and 96 kHz. The 10 ms attack and 20 ms release were expressed in frames for each rate. In the split run the curve change at 20 ms was at block offset zero. At each rate PCM matched byte for byte across partitions and all frames met the analytic envelope tolerance.

An offline Web Audio run on Windows x64 converted the same source to 44.1 kHz, rounded the clip end down to get [11025,38587), and had no tail. Its boundaries and all 88,200 PCM frames were checked separately from the DAW's rounded-up clip and 41-frame tail.

Checked a 44.1 kHz receiving export. The 48 kHz range [12000,42000) mapped to [11025,38588) with end rounding up. Without a declared tail, the comparison refused frame 38588. Supplying a separately rendered 41-frame tail matched the full 88,200-frame PCM output.

Loaded the retained WAV in an independent receiving host and compared its 96,000-frame, 48 kHz render byte for byte with the JavaScript checkpoint window. Changing one sample in the silent region reported the absolute mismatching frame.

Switched the Python playback reader to read-only SQLite. Compared Python and JavaScript diagnostics for a missing path, unrelated SQLite, non-SQLite data, a missing playback row and invalid UTF-8. No files were created and source bytes stayed identical.

The JavaScript reference reader now returns PCM16 for an absolute frame window from saved playback. It matched Python byte for byte at clip boundaries, in silent windows and for zero frames before and after Undo.

SDK 1.1.22 was published. The ten public downloads match the verified release candidate. [Official release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.22) · [Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50003029927) · [Publication receipt](../../../releases/receipts/SDK-1.1.22.json) · [External asset acceptance evidence](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.22/OSTFP-external-asset-acceptance.json) · [Offline preset recovery fixtures](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.22/OSTFP-offline-preset-acceptance.zip) · [Cross-host native recall fixture](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.22/OSTFP-cross-host-native-recall.zip)

Python and JavaScript matched the sample rate, frame count and SHA-256 of the saved PCM16. Both rejected a frame range made one frame longer with a recomputed route digest, preserving SQLite and WAV bytes.

Prepared the SDK 1.1.22 distribution candidate with OSTF 6.0.0. Distribution artifacts will be verified after the candidate commit passes checks on all three platforms.

Verified that the JavaScript reference reader identifies a repacked OSTFP with the same checkpoint revision, assets and WAV by checking the original checkpoint SHA-256. Refusal occurred before opening external files, and both saved checkpoints and the WAV were preserved.

Compared five two-asset OSTFP recovery cases in C ABI, Python and JavaScript. Partial recovery preserved the original bytes and kept preview and offline render blocked. Full recovery moved both operations to their separate checks.

The Windows and Linux distribution jobs found a stale declaration line in the TypeScript public API index. Regenerated the index and updated the declaration link in all four languages.

Compared C ABI 1 opening diagnostics with the reopened Python playback checkpoint before and after Undo using the same OSTFP and preset. Required-asset failures and the preview decision after recovery agreed. The saved WAV was preserved.

Rechecked a Python playback checkpoint in JavaScript over read-only SQLite. Compared the correct, missing and mismatched preset, stale revision, and reopening after Undo. Verification preserved the SQLite and saved WAV bytes.

Removed four regenerable CLAP test debug symbol files and reclaimed 36,986,880 bytes on the C drive. Ran the checks on the E drive.

The SQLite playback checkpoint now saves external asset identities verified at opening. The same assets were rechecked after reopen and Undo. Missing or mismatched inputs left the selection, PCM and project revision intact.

JavaScript rechecks the captured OSTFP and supplied assets in the SDK before writing retained audio or native state reviewed in Python. Missing or mismatched required presets report their Manifest locations. The approved delivery assessment and successful WAV bytes remained identical.

C, Python and JavaScript now report the ID, Manifest location, digest and byte length of verified external assets. Windows tests compared missing, incorrect and recovered presets, stale source and damage for the same OSTFP. Operation checks still apply after recovery.

Added a DAW-independent acceptance test to distribution CI. It distinguishes missing and incorrect required presets, checks recovery with correct bytes, refuses a moved clip, and verifies the new binding and PCM after Undo.

Imported the same WAV extracted from DAWproject into REAPER 7.86, saved the moved and undone states, and reopened both in separate processes. The moved save was refused. After Undo all 96,000 mono PCM frames at 48 kHz matched the initial export. The receiver now also checks the imported WAV SHA-256.

The receiver refused a Transit save after the clip moved from frame 12,000 to 24,000. Replacing only the declared placement still failed on the mixdown at frame 12,005. After Undo and resave, all 96,000 stereo frames matched at 48 kHz and the binding was verified in a separate process.

Added an empty MIDI track in Transit 0.7.6, saved as a new project, and reopened it in a separate process. The new track persisted, and all 96,000 stereo PCM frames at 48 kHz and the clip placement matched. A new binding required the previous save and its binding. A mismatched parent was refused.

The receiver writes a replacement binding only after rechecking both native saves and the previous binding. Verified the transfer using two archived DAW captures and refused a binding from another save or a different source archive.

The DAWproject receiver saves the link between the original OSTFP and the native project in a separate file for verification in a new process. Saving without reviewed source, replacing an existing record, and reusing it with a different DAW save were refused.

The DAWproject handoff record now identifies the original OSTFP score, production document, DSP, input, settings and retained WAV. Rechecked two saved DAW captures on Windows, preserving PCM and project bytes and rejecting a DSP mismatch.

The OSTFP preview and delivery examples now share save-failure diagnostics. On Windows an explicitly selected Python can publish to exFAT without replacing a file. Tested the NTFS link path and exFAT publication, refusals and a competing save.

The reference host now saves the original OSTFP and approved media, DSP and settings identities with the retained playback selection. Reopening rejects a different archive with the same PCM. Existing checkpoints were verified to remain playable.

The OSTF Tools reference batch host refuses Apply, Undo and reload before writing if device state bytes are unavailable. It checks every captured device again after Undo or rollback to detect incomplete restoration.

The verifier now compares DAW callback JSON and PCM directly with the reviewed OSTFP. Insertion PCM matched across three 48 kHz playbacks from two hosts. Modified PCM and a recording from an earlier run were rejected. Authored events exercised automatic QPC bounds.

The shared recorder passed the Windows control on GitHub Actions. A live DAW capture recorded 211 callbacks and both QPC controls at 48 kHz and 256 frames. The insertion PCM matched the previous verification. Kernel events from that DAW run remain unavailable. [Windows kernel callback evidence](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49971580154)

Bound Windows kernel attribution to the pinned native gain playback report and original OSTFP. Four retained 48 kHz playback captures from two independent DAWs shared the same verified insertion PCM. Authored event trials distinguished callback waits from background reads and rejected stale reports, incomplete coverage and foreign thread ownership.

The hosted Windows control passed with 5,913 native kernel facts and zero recorded loss. The callback and another thread reported separate waits and reads. The retained JSON replays against the shared verifier. Real DAW callback attribution remains to be tested.

Added a Windows acceptance job to compare independently captured kernel waits and reads with their controls and the callback window. Hosted verification is pending.

Added a native raw Windows ETL decoder and bounded thread selection before callback attribution. An MSVC build decoded 1,342 thread lifecycle facts from a public QPC ETL, the partial trace was rejected, and 37 Python checks passed. Windows denied live system capture in this account.

SDK 1.1.21 was published. The ten public downloads match the verified release candidate. [Official release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.21) · [Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49956295107) · [Publication receipt](../../../releases/receipts/SDK-1.1.21.json) · [External asset acceptance evidence](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.21/OSTFP-external-asset-acceptance.json) · [Offline preset recovery fixtures](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.21/OSTFP-offline-preset-acceptance.zip) · [Cross-host native recall fixture](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.21/OSTFP-cross-host-native-recall.zip)

Prepared SDK 1.1.21 with independent two-host recall and offline PCM comparison after required preset recovery, Windows wait diagnostics, and standalone Portable DSP effects. Distribution CI checks the exact candidate on three platforms against SDK 1.1.20.

A second independent DAW saved and reopened the same edited OSTFP with its required preset restored at 48 kHz. All 30,000 gain values and the post-automation state matched. Each host produced byte-identical PCM before and after reopening. The PCM24 and Float32 outputs differed by at most one PCM24 code across all 42,128 frames. The checker refused the same host reused as its peer and changes to the preset, gain or waveform.

An independent DAW rendered the edited OSTFP's recovered native route at 48 kHz offline. Its initial state matched the approved bytes. The 30,000 gain values, post-automation state and stereo PCM24 matched after reopening in a fresh process. Both renders were within one PCM24 code of the reference. Replay refused the old retained WAV, wrong preset, altered states and altered PCM. The older evidence replay also passed.

The OSTFP receiving example now assesses native-state preparation and retained WAV comparison independently. After required preset recovery, it prepares native state with the updated gain plan and refuses the old retained WAV. All 47 regression cases passed across runs, with JavaScript publishing on NTFS and native restoration using a rebuilt CLAP reference host. State loading and playback in an independent DAW remain to be checked.

Added a converter from decoded Windows kernel events to callback trace intervals. Reads belong to the initiating thread, and waits end when the thread becomes ready. Replay refuses losses, unmatched events, reused IDs and incomplete callback coverage. All 35 regression tests passed. Capturing and decoding kernel ETL from a live DAW remains unverified.

The Windows control process recorded wait and file-read ETW events and correlated raw QPC timestamps. Replay matched one wait and one read in the callback plus one concurrent read on another thread. No events or buffers were lost. The warning-as-error MSVC build and all 32 regression tests passed. Kernel-event verification in a live DAW remains open.

The independent Windows observer can now target a single thread. The warning-clean MSVC build detected a controlled wait, preserved process-wide sampling and refused foreign or exited threads. All 30 regression tests passed. In the retained live-host captures, queries on the callback thread took 41.2 ms on initial playback and 38.4 ms on reopen. The longest callbacks were 133.1 µs and 155.2 µs, respectively. The next check will evaluate event-based measurements for short callbacks.

The independent Windows wait report now explains why a query could not be associated with a callback. Of 44 queries for 89 callbacks in the retained fixture, 43 targeted other threads and one fell outside playback. All 29 clock and wait-observation regression tests passed. The next live run will focus the independent sampler on the thread handling the host callbacks.

SDK 1.1.20 was published. The nine public downloads match the verified release candidate. [Official release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.20) · [Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49936672818) · [Publication receipt](../../../releases/receipts/SDK-1.1.20.json) · [External asset acceptance evidence](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.20/OSTFP-external-asset-acceptance.json) · [Offline preset recovery fixtures](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.20/OSTFP-offline-preset-acceptance.zip)

The first SDK 1.1.20 candidate run rejected the retained 1.1.19 sidechain tests because the recorder versions differed. Replay now preserves the recorded version and verifies the archive, preset, media and PCM for compatible receipts. The published CLAP and VST3 fixtures passed with an isolated 1.1.20 wheel.

Prepared SDK 1.1.20. Both local packages reported the candidate version when loaded in isolation. Seven receiver regressions passed with the installed wheel. Native AU recovery also passed on macOS. Publication requires the distribution and compatibility results from the candidate commit on all three operating systems.

Added acceptance tests for required external AU presets. Five reference inputs were reconstructed on Windows from a retained macOS capture. Missing or mismatched presets reported the asset ID and Manifest location. After authorization the computed PCM matched at 44.1 and 48 kHz, and replay without authorization was refused. Native AU state readback and PCM will be checked on macOS CI. CLAP recovery passed on three operating systems, as did the API checks after the reference fix.

In [distribution CI 49929734176](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49929734176), Linux, macOS and Windows reference hosts all restored the preset and rendered the same OSTFP generated on Linux. The run retained the source and all three reports. [Run 49931019004](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49931019004) includes the Python API reference correction. Removed 76,506,647 bytes of temporary API index archives and copies from drive E.

The Linux recovery test passed in the three-platform distribution workflow. The distribution gate stopped because an existing Python API example anchor pointed to the wrong line. Regenerating the reference changed that link alone and the generator check passed.

Added cross-platform replay of an OSTFP with a required CLAP preset. Windows x64 with SDK 1.1.19 rejected missing and mismatched presets and a stale archive pin. The authorized preset produced 48,000 frames matching the reference bytes at block sizes of 256 and 509 without changing the archive. CI transfers the Linux-generated OSTFP to macOS and Windows for verification.

The CLAP recovery verifier now distinguishes events on the audio callback thread from concurrent events on another thread of the same host and from other processes. Sixteen regression tests passed. The process-filtered Windows file trace returned access denied (5) when enabling the provider. Its private session was stopped and its 65,536-byte temporary ETL was removed from drive E. Calibrated event capture still requires a Windows worker with access to the provider.

A separate Windows wait-chain sampler ran during restored CLAP playback over WASAPI. PCM and mutex controls passed before and after reopening. None of the 48 or 50 queries matched one of the 101 selected callbacks by both thread and complete time interval. Replay can now associate event or wait samples with the PCM comparison window. Next comes calibrated scheduler and file I/O capture.

On a second Windows x64 host, the callback and WASAPI process output matched all 48,000 reference frames before and after reopening. The maximum digital endpoint error was 1.93 × 10⁻⁹ at the observed volume. The verifier records both QPC anchors and rejected four altered inputs, including a modified channel. Next, use independent wait evidence to check I/O against the callback intervals.

After restoring a required CLAP preset with SDK 1.1.19, the Windows x64 WASAPI host matched 48,000 consecutive reference frames at 48 kHz. The longest of 334 calls was 305.1 µs, within the 3 ms block duration. Calibrated Debug CRT counters showed no allocations or frees. Host-wide counters recorded one write and one other I/O operation, with attribution and blocking still unresolved. The four reader editions include commands and a second host is the next check.

<a id="外部プリセットの復旧をvst3の参照ホストと独立dawで確認"></a>
## Verify external preset recovery in a VST3 reference host and independent DAW

The Windows x64 VST3 reference host restored the saved state in two processes with a stereo program and a mono detector. The auxiliary bus and 2,400 PCM frames matched. The independent DAW used a mono program and detector. Active, detached, Undo and fresh-process reopen matched with audio on the left and silence on the right. Both captures have separate acceptance fixtures that require local preset reauthorization. Eighteen Windows sidechain tests passed.

<a id="独立dawで外部プリセットを復旧しサイドチェーンを再読込"></a>
## Restore an external preset and reopen a sidechain in an independent DAW

An independent Windows x64 DAW restored a non-default preset and tested the connected route, detachment, Undo and reopen in a new process. All 2,400 stereo PCM frames at 48 kHz matched their references in each phase. The WAV container hashes differed. The ZIP uses portable paths. Replay from a separate directory refused the preset without authorization and matched the captures after authorization.

<a id="外部ホストのサイドチェーン受け渡し記録からプリセットを再照合"></a>
## Reverify the preset from an external host's sidechain preparation receipt

The external host preparation receipt records the preset and device identities. Replay requires explicit local file authorization again. Twenty-three Windows tests passed. Reference PCM derived from the staging CLI matched all four frames measured earlier in the actual CLAP host. Missing authorization, another ID, changed bytes and tampering with the receipt or saved state were refused. No new capture was taken in an independent DAW.

<a id="外部プリセットを照合して保存済みサイドチェーンを試聴"></a>
## Audition a saved sidechain after checking an external preset

The reference host checks the OSTFP identity first and compares the selected local preset with the bound device state. Seven regression tests passed on Windows. The actual CLAP host refused an audition with the preset missing. After recovery, the state and four frames of stereo PCM matched at block sizes 1 and 3. A stale archive pin stopped before the preset was read, and both files kept their original bytes. The adoption guide was updated in four languages.

<a id="clap参照ホストでリージョン選択の失敗位置を報告"></a>
## CLAP reference host locates a failed region selection

A region ID that does not match saved audio now identifies the Production member and the requested ID. A missing Production document points to the Manifest document list. The receiver preserves the reviewed OSTFP and stops before loading a device. Three tests with installed SDK 1.1.19 on Windows passed: the missing-region diagnostic, external preset recovery, and actual CLAP ordering and processing. A witness with a moved Production member confirmed its path. The adoption guide was updated in four languages. This change is separate from the pinned release candidate.

<a id="sdk-1119の公開候補を準備"></a>
## Prepare the SDK 1.1.19 release candidate

SDK 1.1.19 was published. The eight public downloads match the verified release candidate. [Official release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.19) · [Distributed by](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49907170452) · [Publication receipt](../../../releases/receipts/SDK-1.1.19.json) · [External asset acceptance evidence](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.19/OSTFP-external-asset-acceptance.json)

The SDK 1.1.19 candidate includes saved-state and retained-audio delivery, saved CLAP order, external preset recovery and reduced compressor work on quiet signals. Publication requires compatibility against SDK 1.0.0 and the published SDK 1.1.18, and distribution evidence from the candidate commit on all three platforms.

<a id="サイドチェイン圧縮器の極小信号域の計算を削減"></a>
## Reduce repeated gain calculations for very quiet sidechain inputs

Reused a block-local compressor gain below the existing detector floor and recomputed it after curve events. Windows x64 exercised 16 CTest cases and the Python and WAV C ABI tests. An 8,191-frame stereo fixture at 44.1 kHz produced byte-identical PCM in the old and new CLAP, Python, JavaScript and C ABI. Reference-host subnormal-input median times moved from 13.9 to 6.2 µs at 48 kHz/256 frames, and from 3.6–3.7 to 1.6 µs at 44.1 kHz/64 frames. Both layouts still had blocks that exceeded their period. The local independent CLAP validator passed 32 cases including the prior warning case.

<a id="外部プリセットを補って複数デバイスの処理可否を再判定"></a>
## Recheck a multi-device chain after supplying an external preset

The receiver rejected a missing required preset, a hash mismatch and a match against another instance using the same OSTFP. Providing the correct file matched the target device's saved state. The Windows x64 CLAP reference host matched 30,000 stereo frames at 48 kHz against a previous independent DAW capture in saved order. The archive added a preset declaration and the previous capture was reused.

<a id="同種のclapを複数並べたときの保存順と状態を照合"></a>
## Check saved state and order for repeated CLAP effects

On Windows x64, two active CLAP gain slots restored distinct saved states and processed the input in order while skipping a bypassed slot. An independent DAW in the saved active order matched the reference stereo PCM for 30,000 frames at 48 kHz. The reversed export first differed in the left channel at frame 12,002. The acceptance test also confirmed that refusing the second state identifies its saved device and state location and does not report a completed PCM result.

<a id="独立dawで保存再オープンしたゲイン処理を照合"></a>
## Verify native gain after saving and reopening in an independent DAW

An independent DAW on Windows x64 used the same OSTFP state and WAV crop starting at input frame 11. Its initial 48 kHz export and the export after restarting and reopening its saved project both matched the reference stereo PCM from frame 12,000 through frame 41,999, with silence outside the region across 42,128 frames. A negative test inserted a right-channel sample just before the start and verified its reported location.

<a id="状態復元とネイティブのオフライン信号処理を個別に確認"></a>
## Check native state restoration and offline signal processing separately

Rebuilt the Windows x64 CLAP reference host and processed 30,000 frames at 48 kHz starting at input frame 11 of the reviewed WAV, using blocks of 127 and 256 frames. Both output channels matched the saved gain reference. The linear-automation example restored state and reported offline comparison outside its scope. The test also confirmed retained WAV delivery after state refusal. Regenerated the Python API reference locations rejected as stale in the previous CI.

<a id="実clapの状態復元結果で代替音声を選択"></a>
## Use a real CLAP restore result to select retained audio

Built Portable DSP and the CLAP reference host on Windows x64. The gain effect accepted one state and rejected another. Only rejection produced a new observation, and delivery confirmed the reviewed WAV while preserving the OSTFP. Failure to launch created no observation, and an existing observation was preserved. The test covers state restoration.

<a id="検出はできても復元できないエフェクトの代替音声"></a>
## Use retained audio when a discovered effect cannot be restored

Three Windows tests covered preparing a retained WAV in Python from a host's state-restoration failure record and confirming the same approval digest and WAV bytes in JavaScript. An obsolete failure record blocked both routes. JavaScript also refused to create output when the record changed after approval. The fixture supplied the host failure record. Loading a real plug-in was outside this test.

<a id="必須プリセット復旧後に代替音声とネイティブ状態を個別に判定"></a>
## Compare retained audio and native-state delivery after recovering a required preset

Added independent route assessment to the receiving example. Three Windows tests verified refusal of both routes without the required preset, retained WAV delivery after recovery, native-state readiness with a matching inventory and mapping, and isolation of a missing native automation map. The approved fallback digest supported a subsequent delivery without changing the OSTFP or previous inputs.
