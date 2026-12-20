<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-036.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-036.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-036.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-036.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../PROGRESS.md)


[五线谱与小节位置检测 0.1.0-rc.1 预览版](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[全部记录](PROGRESS.md) · 3501–3600

> 测量记录保留原文。各条目链接提供相应语言的操作步骤与测试条件。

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



多小节休止符建议会保留已保存的分组边界。两个 SDK 在 Windows 上各通过了 39 项记谱测试，并复现了六小节示例。

使用同一组八个文件验证了已发布的 OSTF 6.0.0 和开发中的 D6-113。通过已发布的 SDK 1.1.25 和开发版重新打开，确认保留了两个声部、八个小节、拍号变化和反复后的发音位置。开发版保留旧扩展，支持显式迁移并报告显示损失。

多小节休止符已改用标准区间。两个 SDK 均成功读取旧扩展并生成一致的迁移乐谱。

两个 SDK 都将两个音符之间的四个小节合并为多小节休止符，并在取消后逐字节恢复原有六小节乐谱。

两个 SDK 均在 6/8 拍的下声部写入两个附点四分休止符，播放音符保持不变。

两个 SDK 均将一个全音符拆为四个用延音线连接的四分音符，只起音一次，取消拆分后恢复原始字节。

两个 SDK 均在四分音符的三分之一和三分之二处为连结的三连音第二、第三音添加了临时记号，播放仍只起音一次。

两个 SDK 均保留了跨三个小节的一个升 F 播放音，并在后两个小节开头分别添加了圆括号和方括号提示记号。

两个 SDK 均添加了三个提示性临时记号，清除后恢复了原始乐谱字节。

两个 SDK 均为 G4 前的第二个倚音添加了升号，并保留七个播放音符。

两个 SDK 都添加了四个倚音，保留七个播放音符，生成了相同的乐谱字节。

两个 SDK 均为带力度记号的七音练习曲添加了两条连奏线和四个记号。移除后恢复了包含渐强渐弱线的原始字节。

两个 SDK 均在七个音符上重现了六个记号和两条渐强渐弱线。全部移除后恢复了原始乐谱字节。

两个 SDK 从六小节的 D.S. al Coda 乐谱中按 1、2、3、4、5、2、3、6 的顺序读取音符。移除跳转后恢复了原始字节。

两个 SDK 都从五个谱面音符中按 1、2、3、2、4、5 的顺序读取了六次起音。移除反复后恢复了原始字节。

两个 SDK 在 5/8 拍中组合了 480 tick 的弱起和 720 tick 的末小节。恢复原结尾后，乐谱字节与原始数据一致。

两个 SDK 均在 3360 tick 内重现了两个八分音符的弱起以及后续 2+3 和 3+2+2 分组。

两个 SDK 均在 9840 tick 内重现了五种拍号、41 个八分音符和 16 组符杠。

两个 SDK 均将四个十六分音符分成两对。打开归档、恢复自动分组并再次拆分后，乐谱字节与原始数据一致。

两个 SDK 在实音、降 B 调和降 E 调记谱间切换，七个演奏音符保持不变，切回降 B 调后与原始字节一致。

在调号变化处将延音线连接的升 C 改写为降 D。两个 SDK 的九个演奏音符均保持不变。

钢琴示例中的三连音和五连音在 480 tick 处对齐。将休止符改为音符后再还原，字节与原始数据一致。

两个 SDK 均复现了包含 10 个演奏音符和 3 条延音线的附点钢琴示例。切换延音线与附点写法时，演奏音符保持不变。

两个 SDK 将延音线连接的中央 C 移到上方谱表，12 个演奏音符均保持不变。还原后再次编辑得到相同的字节。

两个 SDK 均重新打开了双声部 OSTFP，修改下声部的持续音后，上声部的七个音符保持不变。

两个 SDK 保存的跨小节三和弦字节一致，已验证各音的延音线、修改三音和重新打开新建的 OSTFP。默认仍拒绝重叠的音符。

SDK 1.1.17 已正式发布。重新下载的 7 个公开文件与已验证的候选版本一致。 [正式版本](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.17) · [分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49853159393) · [发布记录](../../../releases/receipts/SDK-1.1.17.json)

打开诊断现在区分外部素材 ID 重复和与内嵌素材 ID 冲突。Windows 上的 C、Python 与 JavaScript 对原因、目标及位置的判断一致，并确认保留原始 OSTFP 和已验证的乐谱。

验收测试新增同一 OSTFP 同时出现五条外部素材诊断的用例。Windows 上的三种运行时对原因、目标 ID 和位置的判断一致，并验证了拒绝旧摘要、重新打开已修正的归档以及乐谱字节保持。

当 authorizationRequired 缺失、为 false 或为数值时，打开预检会指出外部素材 ID 和清单字段。Windows 上 C、Python 和 JavaScript 对三个无效声明及以往四个恢复状态的结果一致。此变更与 SDK 1.1.17 候选版分开，在合入后进行三平台验证。

SDK 1.1.17 候选版纳入打开诊断与可选预设恢复验收。实现提交已在 Windows 和 Ubuntu 核对四种状态和 24 个已保存 Comp 用例。候选版将在三个系统上以 SDK 1.1.16 为基准重新验证分发与兼容性。

发布后的分发检查发现附属文档异常元数据存在兼容性回归。现已恢复原有的 documentId 字段，打开预检仍能定位受影响的片段。

可选外部预设交接在 C、Python 和 JavaScript 中检查缺失、摘要不匹配、恢复和撤回。Windows 的四个用例全部通过，归档和乐谱身份保持一致。

SDK 1.1.16 发布后的打开诊断修改移动了公开 API 的源码链接。已在完整检出中重新生成索引和四种语言的阅读版。首次 Ubuntu 原生验收通过。分发任务因旧 API 链接停止，将在修正提交上重新运行。

SDK 1.1.16 已正式发布。重新下载的 7 个公开文件与已验证的候选版本一致。 [正式版本](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.16) · [分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49821492190) · [发布记录](../../../releases/receipts/SDK-1.1.16.json)

Windows 回放中，三种接口均阻止了两个静音字段错误用例的编辑和渲染。C 客户端保留了经过校验的乐谱概览和原始 OSTFP 归档。

Windows 交接试验通过了 24 个保留渲染用例。C、Python 和 JavaScript 对两个无效静音字段报告了相同的位置和原因。

Windows 上的 Package C 交接通过了 24 个保留渲染用例。静音字段缺失和误填字符串均能定位到 Production 字段，并保留原始归档。集成验证待开展。

已保存 Comp 的 CI 检查对比八个用例的候选列表、试听就绪状态、原始数据保留及诊断位置。检查接受了 Windows 实测报告，并拒绝了 30 个修改诊断字段的对照用例。三种操作系统上的实测结果将在合入 develop 后记录。

Windows MSVC 构建与未修改的 C 客户端通过了 22 个保留渲染用例。通道不匹配指向 Comp 引用，静音标志与已保存的选择冲突时指向片段字段。两种诊断均保留原始归档。STATUS.json 记录了验证证据和集成步骤。

无法列出保留渲染候选项时，打开预检会区分片段缺失、活动 Comp 缺失及通道无法承载选段组。Windows 上使用 C、Python 和 JavaScript 的恢复测试覆盖了 20 个保留渲染用例，并验证了原始归档保留。

参考宿主现在可以在 Windows 的 exFAT 上导出新的 OSTFP 和 WAV。已通过重新打开、并发唯一写入、保留已有文件及清理暂存文件的验证。WAV 示例通过显式指定的 Python 读取器完成保存。

打开预检省略保留渲染候选项时，会报告已保存 Take 或 Comp 的重复成员关系。使用未经修改的 C 客户端在 Windows 验证了重复引用的位置、片段 ID 和原始归档的逐字节保留。
SDK 1.1.16 候选版通过了 macOS 原生测试。汇总三个系统的结果时，四组测试归档的哈希不同，因为新增 ZIP 成员使用了主机的时间与创建平台。现已固定测试素材的元数据，将在更新后的候选提交上重新验证。

已准备 SDK 1.1.16 候选版本。使用公开的 1.1.15 软件包作为直接兼容性基准，在三个系统上验证候选提交的分发与验收。

与公开发行的 SDK 1.1.15 软件包的兼容性检查涵盖 592 个 Python 调用签名，以及跨正式版和开发版的检查点保存与恢复。根据分发 CI 的结果补充了 Score API 的翻译，并重新生成四种语言的阅读版。

三平台验收报告现在检查已保存 Comp 的保留渲染候选项身份。验证器接受了 Windows 实测报告，并拒绝了七种篡改，包括证据缺失、片段 ID 错误、原始归档身份重复及未经解码检查就允许试听。

GitHub Actions 在 Linux 和 Windows 上使用迁移位置后的 Package C SDK，通过了 OSTFP 素材恢复和已保存 Comp 检查。根据当前 SDK 声明重新生成了 API 参考，修复分发检查发现的过期条目。macOS 原生任务仍在排队。

如果已保存的选段组成员关系与静音标志一致，Package C ABI 会将活动 Comp 的输出纳入保留渲染的片段 ID。Windows 上未经修改的 SDK 1.1.15 C 客户端对活动和非活动 Comp 的结果与 Python、JavaScript 一致。出现重复归属时省略候选列表。Comp 片段和 Visit 仍由对应版本的读取器评估。

Package C ABI 的打开报告现在可标识已验证的普通片段保留渲染候选项。Windows 上使用未修改的 1.1.15 C 客户端验证了 16 个用例。已验证候选项的标识与 Python 和 JavaScript 一致，涉及选段组的用例则暂不提供候选列表。

打开检查现在会排除仅引用已静音且未选用 Comp 的保留渲染。已选用的 Comp 仍需单独检查试听条件。在 Windows 上，使用未修改的 SDK 1.1.15 C 客户端与 Python 和 JavaScript 核对了 16 个用例，其中包括已选用和未选用的 Comp。

当已保存渲染仅引用静音的普通片段时，Package C、Python 和 JavaScript 现在返回相同的试听不可用原因。未修改的 Windows SDK 1.1.15 C 客户端使用新 DLL 验证了 14 个用例和一个未静音的对照。

如果通过硬链接创建新输出失败，开发版 JavaScript CLI 会提示选择支持硬链接且可写的目标位置。Windows 测试覆盖了在 exFAT 上新建输出、输入缺失以及 NTFS 上已存在的输出，并核对了输入诊断和拒绝覆盖行为。

开发版 Python 转换器可以在 Windows 的 exFAT 上创建新文件。测试核对了输出、原始字节保留、拒绝覆盖、并发保存只有一个成功以及暂存清理。此改动未纳入 SDK 1.1.15 候选版。JavaScript CLI 输出仍要求支持硬链接。

在隔离的 Windows x64 环境中，使用 SDK 1.1.15 的 CI 分发包重放了 Linux、macOS 和 Windows 保存的 CLAP 侧链测试素材。44.1 kHz 和 48 kHz 共六个用例全部匹配，每个包含八个曲线点和八帧立体声 PCM。修改过的曲线被拒绝。

已将 SDK 1.1.15 的 CI 分发包安装在隔离的 Windows 环境中。JavaScript CLI 无法在 exFAT 上为新输出创建硬链接，同一保存操作在 NTFS 上成功。四种语言的指南已注明输出位置的要求。

通过 Windows Media Foundation 从含必需附属文档的已审查 OSTFP 读取了 48 kHz 的 30,000 帧。PCM 与 Transit 接收证据一致。附属文档标识发生变化或摘要过期时拒绝处理，并保留了现有输出。

采用矩阵会记录已审查的 OSTFP 和交接凭据的 SHA-256，并在验证时复用。Windows x64 测试将 Transit 实测记录纳入矩阵，验证了保留的全部 48 个文件，并重新得出了接收验证结果。

现在可使用事先确认的 OSTFP 和交接凭据 SHA-256 复核 Transit 实测记录。已核对保存的素材、撤销和重新打开后的位置以及左右输出声道。报告将 OSTFP 和交接凭据重放标记为验证依据。

使用 Windows x64 上的 C ABI 1、Python 和 JavaScript 检查了交给 Transit 的 DAWproject 所对应的 OSTFP。三者对必需附属文档的位置、试听的前置条件、过期审查的拒绝和原始字节保留的判定一致。C ABI 读取文档前需要进一步验证。Python 和 JavaScript 支持在已验证范围内读取。

另一次 Windows x64 测试使用 Transit 0.7.6 的空音频后端直接打开了此次导出。片段从帧范围 [12000, 42000) 移至 [0, 30000)，撤销操作恢复了原始位置，随后在新进程中重新打开了保存的工程。采样率为 48 kHz 时，保存的单声道素材与参考 PCM 完全一致。应用预期的 -3 dB 增益后，立体声导出每个声道的最大误差为 1.12e-8。

当前带必需交接凭据的 DAWproject 与两个 Windows 宿主归档收录所使用的项目在 WAV、布局和路由上一致，比较只排除 Application 版本。重新验证原收录后，确认了 48 kHz 的第 12000 至 42000 帧。

DAWproject 转换验证必需的交接凭据，并记录该文档留在源文件中。整个 ZIP 与先前输出逐字节一致，音频范围为 48 kHz 下第 12000 至 42000 帧。

SQLite 参考宿主在同一修订中保存了必需附属文档的复核与保留音频的选择。新连接匹配了 30,000 帧 PCM。撤消移除了音频选择及其复核记录并保留原件。宿主拒绝批准缺失、批准过期或预设缺失的请求。

Python 和 JavaScript 参考宿主打开同一个带必需交接凭据的 OSTFP，得到一致的 WAV、PCM 及 Tick 到帧的边界。JavaScript 还拒绝了过期的归档哈希、不同的凭据、不支持的文档角色和已有的输出路径。

当必需交接凭据与独立复核的凭据一致、且 OSTFP 通过已复核的 SHA-256 校验时，参考宿主重新评估已保存音频。获批的 WAV 一致。授权过期、内嵌凭据变化或越界请求均保留现有输出。

C、Python 和 JavaScript 现在会为必需的不透明附属文档和元数据报告文档 ID、ZIP 路径及清单中的 required 字段。三种实现均验证了可选和必需文档。参考宿主无法确认必需语义时拒绝试听，并保留输入 OSTFP 及现有 WAV。

嵌入素材长度与 sizeBytes 不符时，C、Python 和 JavaScript 返回一致的素材 ID、ZIP 路径和清单字段。长度与 SHA-256 都不符时优先报告长度。原始字节仍可保留，已验证的乐曲概览仍可读取。

C、Python 和 JavaScript 在同一个 OSTFP 上分别验证了乐曲、附属文档和素材的 SHA-256 不匹配。诊断保留 ZIP 成员路径，并通过 manifestPointer 指出清单的声明位置。三者均保留原始文件并拒绝读取整个项目。乐曲字节通过验证时，三者的乐曲概览一致。

现可通过 CMake 安装 HPSS 共享库和静态库。在 Windows x64 的 MSVC Release 构建中，独立 C 项目从移动后的安装位置找到两种库，并验证了 PCM 重建。Linux 和 macOS 的安装验证尚未完成。

两个 SDK 保存的跨小节旋律逐字节一致，已验证再次编辑和拒绝不支持的输入。

Python 离线示例支持持续音移调。将随附 WAV 中间 300 毫秒升高 300 音分后，实测为 523.28 Hz，前后 PCM 保持不变。

SDK 1.1.15 已正式发布。Windows、Ubuntu 和 macOS 通过分发及原生验收，重新下载的 7 个文件的大小和 SHA-256 均一致。 [正式版本](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.15) · [发布记录](../../../releases/receipts/SDK-1.1.15.json) · [分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49766046306)

校验嵌入乐谱的哈希后，C、Python 和 JavaScript 会检查其版本和格式。版本不匹配指向乐谱内的 /version，格式不匹配指向 /format。原归档可按原字节保留。

C、Python 和 JavaScript 参考宿主对不支持的 OSTFP 包版本和不兼容的乐谱声明给出一致的诊断。位置分别为 `/packageVersion` 和 `/score/version`。两种情况均允许保留原始归档，同时阻止读取、编辑和其他操作。

使用同一 OSTFP 对 C、Python 和 JavaScript 进行了比较。对于缺少必需预设、预设大小相同但哈希不同、审核后归档被替换以及 ZIP 损坏，诊断和原始字节保留的结果一致。恢复后，C 要求进一步验证附属文档，Python 和 JavaScript 则报告可读取该版本。

Package C ABI 1 新增同一次调用中核对 OSTFP 的已审核 SHA-256 与打开评估的入口。Windows 试验验证了 ZIP 解析前拒绝旧评估，以及匹配时维持原有报告。 参考客户端的现有选项使用已审核的打开调用。即使缺少选定素材，也会先报告批准已过期。 CI 现在在三个环境之间核对诊断和保留状态，旧版正式发布的证据仍可验证。

SDK 1.1.14 已正式发布。Windows、Ubuntu 和 macOS 通过分发及原生验收，重新下载的 7 个文件的大小和 SHA-256 均一致。 [正式版本](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.14) · [发布记录](../../../releases/receipts/SDK-1.1.14.json) · [分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49748253548)

独立的 Windows DAW 放置了已批准的恢复音频。应用和在另一个进程重新打开时的主通道录制完全一致；DAW 自身撤销操作后的输出处于静音容差内。

从宿主当前修订读取恢复音频，并按 48 kHz 和 96 kHz 的项目时钟放置。三种分块方式的 PCM 完全相同，撤销后的修订输出静音。

SQLite 参考宿主把已批准的恢复音频与项目修订绑定。播放选择和撤销记录一次保存，并拒绝并发应用或撤销前的批准。

JavaScript 参考宿主核对 Python 批准的交付，在提交前拒绝素材或输出字节发生的变化。它只创建新文件，保留已有文件。

为恢复音频和原生状态的交付添加了审批哈希。评估后接收方清单或授权素材发生变化时，保留 OSTFP 原件和现有输出，并区分必需素材缺失与评估过期。

为 SDK 1.1.13 通用化了播放回调等待关联。来自独立 Windows 进程的 44 次查询中，没有一次完全位于 89 个播放回调之内，结果记录为无可归因样本。Windows 拒绝了独立采集内核事件所需的系统分析权限。

SDK 1.1.13 已正式发布。Windows、Ubuntu 和 macOS 通过分发及原生验收，重新下载的 6 个 GitHub 文件的大小和 SHA-256 均与记录一致。 [正式版本](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.13) · [发布记录](../../../releases/receipts/SDK-1.1.13.json) · [分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49734225156)

为同一份在播放中启用的恢复音频追加了经校准的资源计数证据。重放比对了 Transit 在 97 次已记录回调中的 88 次播放回调 PCM。播放期间 Debug CRT 分配和释放计数以及宿主进程 I/O 计数均未增加。重放拒绝了未校准对照，并在正对照中检测到了活动。

第二款 DAW 也在播放中应用了相同 OSTFP 的必需预设恢复，并在独立进程内记录恢复、撤回、重新打开和延迟启用。Transit 使用了 48 kHz 静音设备。四次测试各验证 43,000 个立体声帧。延迟对照从第 18,432 帧开始发声，随后与独立录制的离线 PCM 一致。

在独立 DAW 的主输出捕获了必需预设恢复、撤回和重新打开。Windows x64 的 48 kHz WASAPI 各捕获 43,000 个立体声帧。恢复及重新读取后，目标 30,000 帧的非零 PCM 完全一致，撤回时全区段低于静音判定上限。

第二款 DAW 拒绝直接打开同一 OSTFP，并保留当前会话。它将 SDK 准备的 DAWproject 导入为一条轨道。Windows x64 导出包含 43,000 帧，与应用 -3 dB 中置声像后的预期信号相比，最大误差约为 1.09e-8。

添加了必需预设恢复后的主输出 PCM 验证。公开版 SDK 1.1.12 复现了同样的 30,000 帧。重放通过合成对照验证，实际 DAW 捕获仍待完成。

SDK 1.1.12 已正式发布。Windows、Ubuntu 和 macOS 通过分发及原生验收，重新下载的 6 个 GitHub 文件的大小和 SHA-256 均与记录一致。 [正式版本](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.12) · [发布记录](../../../releases/receipts/SDK-1.1.12.json) · [分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49723141801)

Package C 恢复报告和 REAPER、Transit 的已保存捕获与已发布的 SDK 1.1.11 wheel 一起打包。在独立目录中解压后进行离线验收，核对了 44 个文件并复现结果。证据中改动一个字节的对照被拒绝。

将 Package C 的预设恢复报告与 Windows x64 上 REAPER 7.86 和 Transit 0.7.6 的已保存捕获记录对照。两者均把相同的恢复 WAV 放在第 12,000 到 42,000 帧，且各自重开前后的 PCM 一致。

Package C、Python 和 JavaScript 对同一含线性自动化的 OSTFP 核对了提供、撤回和恢复必需预设三个阶段。在 Windows x64 上，撤回预设后阻止处理，恢复后生成的 30,000 帧 WAV 与首次导出逐字节一致。

分发验收新增撤回必需预设后再次执行同一离线 DSP 导出的案例。在 Windows x64 上，已安装 SDK 1.1.11 的 Python 和 JavaScript 诊断一致，确认原始 OSTFP 与先前导出的 WAV 均得以保留。

保留 WAV 的重放示例新增了 Portable DSP 预检。在 Windows x64 上，Python 与 JavaScript 在延迟、非零位置裁剪、预设恢复加线性自动化、可选外部素材四个案例中的预检和 PCM 均一致。图的采样率不符时拒绝处理，并保留已有 WAV。

Windows x64 上的 C ABI、Python 和 JavaScript 参考宿主恢复了 OSTFP 必需的预设并核对了替代 WAV。撤回预设或更改 ZIP 注释后会拒绝导出。归档发生变化时，接收端会在打开外部素材之前拒绝操作。原文件和已保存的 WAV 均保持原样。

SDK 1.1.11 已正式发布。Windows、Ubuntu 和 macOS 通过分发及原生验收，重新下载的 5 个 GitHub 文件的大小和 SHA-256 均与记录一致。 [正式版本](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.11) · [发布记录](../../../releases/receipts/SDK-1.1.11.json) · [分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49710334866)

Portable DSP C ABI 新增压缩器检测输入和块布局的预检。调用无需传入 PCM 或句柄，即可查询被拒绝的字段及所需临时空间。

Python 和 JavaScript 新增串行 Portable DSP 的无 PCM 离线渲染预检。它与渲染共用校验，检查检测输入声道数、端口 ID 和资源上限。

使用 SDK 1.1.10 复现两个独立 DAW 的侧链录制。Python、JavaScript 和 C ABI 在 44.1 kHz 对照了 8191 帧，在 48 kHz 对照了 131069 帧。复现工具会拒绝 Python 与 JavaScript SDK 版本不一致的结果。

立体声主输入与单声道检测输入组合在两个正式发布的 SDK 1.0.0 实现中都返回 SDK.INVALID_ARGUMENT。检测输入同为立体声的对照在 1.0.0 和 1.1.10 中产生相同的 Float32 PCM。

新增 x86-64 参考测试，预先准备 CLAP 侧链输入并只测量处理回调。测试以相反顺序分别测量两轮正规数和非正规数样本，并检查 PCM 和宿主浮点模式是否恢复。

使用同一已发布二进制文件复现了 Windows CLAP 侧链性能警告。独立验证器在六次完整测试中警告一次，在六次单项测试中警告两次。拒绝时会记录二进制文件和日志的 SHA-256、退出码以及拒绝原因。

Python 和 JavaScript 的 OSTFP 打开检查 API 可接收已审核原始归档的 SHA-256。Windows x64 对照试验只更改了 ZIP 注释，得到与 Package C 相同的诊断。原始归档仍可保留，打开与素材检查被阻止。

为 JavaScript 乐器恢复参考实现添加了可重复的分发测试，使用双宿主合成数据和六个拒绝对照。已发布的 npm 包和 wheel 均通过本地重放。

SDK 1.1.10 已正式发布。Windows、macOS 和 Ubuntu 的发行与原生验收均已通过。重新从 GitHub 下载的 5 份发行文件大小与 SHA-256 均与记录一致。 [正式版本](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.10) · [发布记录](../../../releases/receipts/SDK-1.1.10.json) · [分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49691627870) · [发行笔记](releases/SDK-1.1.10.md)

新增用于校验已保存乐器恢复的 JavaScript 参考验证器。两款独立 Windows x64 宿主的归档采集在重新打开后，与授权预设及 Python 的 PCM 观测一致。验证器拒绝已变动的 OSTFP、缺失或不匹配的素材、不同的已保存状态、重新打开后发生变化的音频，以及更换预设后仍相同的音频。

SDK 1.1.10 的上一轮候选构建通过了全部 28 个 CI 任务，但包内的安装示例仍指向 1.1.9。已修正示例，并加入 CI 检查以确认示例与实际包名一致。

Package C ABI 1 的打开预览在 scoreOverview 中返回已验证乐谱的路径、版本、曲名、PPQ 和标识。在 Windows x64 上，现有 C 客户端、Python 和 JavaScript 在必需素材缺失、不匹配和恢复时结果一致。接下来在 Linux 和 macOS 上运行 develop 的验收测试。

Python 和 JavaScript 的打开报告可在外部素材缺失时选择返回已验证的乐谱概览。它会给出乐谱路径、曲名、版本、PPQ 和哈希，并单独报告能否读取整个项目。

如果保留的渲染指向缺失的区域或使用其他音频素材的区域，Package C 会返回备用渲染 ID 和 regionIds 中的位置。仍可读取单独校验过的乐谱概览。 [恢复步骤](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

对于保留渲染的区域引用错误和缺少 Production 校验值的情况，Python 与 JavaScript 返回与 C 相同的诊断代码、原因、文档路径、JSON Pointer 和目标 ID。

如果已保存的渲染引用 Production 中未声明的音频，C、Python 和 JavaScript 会报告 audioAssetId 的位置和渲染替代项 ID，并阻止试听。

如果已保存的渲染音频在 Production 中已声明，但缺少对应的 Manifest 绑定，C、Python 和 JavaScript 会指出 audioAssetId 的位置并阻止试听。

如果已保存的渲染引用非音频数据，或引用不存在的设备、图或来源通道，C、Python 和 JavaScript 会指出确切字段和渲染替代项 ID，并阻止试听。

对于已保存的渲染，C、Python 和 JavaScript 会指出重复 ID 第二次出现的 regionIds 元素，或结束 Tick 超出上限的 coverage 对象。

如果已保存的渲染声明为近似结果或作者声明，C、Python 和 JavaScript 会指出确切字段并要求单独审查。没有已保存区域的渲染仍可读取，但不提供试听。

查询音源恢复结果时可以指定事先审核的 OSTFP SHA-256。如果实测记录来自其他归档，则在重新验证 DAW 采集数据之前返回 SDK.STALE_ARTIFACT。

SDK 1.1.9 已正式发布。Windows、macOS 和 Ubuntu 的发行与原生验收均已通过。重新从 GitHub 下载的 5 份发行文件大小与 SHA-256 均与记录一致。 [正式版本](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.9) · [发布记录](../../../releases/receipts/SDK-1.1.9.json) · [分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49662079058) · [发行笔记](releases/SDK-1.1.9.md)

SDK 1.1.8 已正式发布。Windows、macOS 和 Ubuntu 均通过了分发和原生验收。从 GitHub 重新下载的五个发布文件的大小和 SHA-256 均与记录一致。下一步是在三个系统上核对 ZIP 成员缺失以及无备用渲染时的诊断。 [正式版本](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.8) · [发布记录](../../../releases/receipts/SDK-1.1.8.json) · [分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49628917916) · [发行笔记](releases/SDK-1.1.8.md)

SDK 1.1.7 已正式发布。Windows、macOS 和 Linux 均通过分发验证。重新下载了全部五个发布文件并核对了大小和 SHA-256。规范版本为 OSTF 6.0.0。候选版本锁定后单独验证的 OSTFP 打开诊断和 Portable DSP 变更已合入 develop，待在三个平台上验证合入后的分发构建。 [正式版本](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.7) · [发布记录](../../../releases/receipts/SDK-1.1.7.json) · [分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49589873266)

SDK 1.1.6 已正式发布。标签指向通过 Windows、macOS 和 Linux 分发 CI 的提交。重新下载了全部 5 个发布文件，并核对了大小和 SHA-256。OSTF 规范版本为 6.0.0。Package C ABI 1 的打开预览会报告素材、乐曲和 Production 诊断，并标识原始归档。 [正式版本](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.6) · [发布记录](../../../releases/receipts/SDK-1.1.6.json) · [分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49563466075)

分发 CI 记录恢复必需预设后双向重新打开过程中的首次保存、再次保存及撤销后归档。在 Windows 上，两个宿主的保存结果一致，第二次编辑后的撤销逐字节恢复了首次保存。验证器拒绝缺失一个方向、替换预设或撤销结果，以及错误的操作系统标记。 [验收步骤](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

如果 Portable DSP 文档声明了保留的渲染音频但缺少 Production 的 SHA-256，C 会指出文档和具体位置，并阻止打开项目和试听。归档标识与已验证的乐谱概览仍可获取。 [复现步骤](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

重新生成了 Ubuntu 分发 CI 指出的六份 API 参考文件中的示例行链接。原生矩阵现在要求验证 ZIP 损坏、清单和版本声明，以及源音频与试听用备用渲染的区别。验证程序接受了 Windows 实测报告，并拒绝了 12 份被省略或改写的报告。 [分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49653001552/job/152930629792)

原生验收汇总现在要求提供 JavaScript 重新打开后得到的 WAV 标识。下载的 Windows 和 Ubuntu CI 证据均记录了与 Python 预览一致的 96,044 字节输出和 SHA-256。两份报告均在缺少 JavaScript 记录、哈希不匹配或字节长度无效时遭到拒绝。 三平台汇总现在会检查三个内嵌成员缺失场景和一个重复声明场景的诊断位置及操作可用性。它接受了 Windows 的实测报告，并拒绝了十份存在缺失或篡改值的报告。 没有 Production 素材绑定时，C 打开预览会判定保存音频不可播放。Windows 上的结果与 Python 和 JavaScript 一致；包含保留音频候选的归档仍需完成播放前检查。 Windows 上的 C、Python 和 JavaScript 读取器区分了普通 WAV 输入与已保存的替代渲染。普通输入未被当作替代渲染，明确保存的 WAV 则以完全相同的字节重新打开。

Python 和 JavaScript 使用正式发布的 SDK 1.1.7 wheel 与当前开发版生成的报告重新打开同一个 OSTFP。两者核验了必需的预设和 WAV，并逐字节复现保存的 WAV。声明版本被替换的报告在导出 WAV 前被拒绝。C 验收重放现已加入 JavaScript 独立重新打开的检查。 Python 和 JavaScript 的 Tools 参考宿主在首次读取项目时执行字节上限检查。在 Windows 上，两个宿主均拒绝超限和缺失的项目，并保留工作文件及已有 SQLite 检查点。 工具提出建议期间工作文件消失或被更换时，两个宿主均拒绝预览。Windows 测试保留了并发状态，且未创建撤销记录。 Python 和 JavaScript 宿主在恢复后相互打开对方保存的 OSTFP，并预览、保存和撤销第二次编辑。Windows 上两份第二次保存的归档一致，撤销后精确恢复第一次保存的归档。 已发布的 SDK 也重新打开了两次编辑后的 OSTFP。JavaScript 1.0.0 能读取无外部素材的保存结果。JavaScript 和 Python 1.1.7 在宿主提供必需预设后也能读取恢复后的保存结果，且归档、乐谱和附件标识一致。 恢复必需预设前会核对先前评估记录的归档标识。Windows 的 CLAP 参考宿主在启动乐器前拒绝了仅修改 ZIP 注释的归档；归档和预设正确时，恢复后的 PCM 与保存前一致。 使用采集时记录的 OSTFP SHA-256 重新验证了 Transit 和 REAPER 的乐器恢复证据。两者重新打开后的 PCM 摘要均与记录一致。仅修改 ZIP 注释的归档在读取 DAW 数据前就被拒绝。

Python 和 JavaScript 现在可以在打开缺少素材或版本不受支持的 OSTFP 之前报告 Manifest 声明的包版本和乐谱版本。声明版本、已验证版本和打开判定分别报告。已从 C 盘移除 SDK 1.1.7 的五个重复验证下载文件，共 45,763,296 字节，保留已验证的正本和发布凭证。 C 现在区分不支持的包版本和不匹配的乐谱版本。Windows 上的 C、Python 和 JavaScript 均保留并拒绝打开这两种归档，且乐谱版本不匹配的诊断一致。

集成版本的分发 CI 发现 Portable DSP 的 C 示例漏打包头文件，以及 Package C 迁移重放时无法解析 Python 相对导入路径。两个修复均已在 Windows x64 本地验证。解压后的 DSP 验收包通过两项 CTest，Python 通过 75 项，JavaScript 通过 82 项。集成版本的跨平台 CI 仍待确认。 [修复前的 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49614888989)

打开诊断现在会指出 Production 通道数组中非对象项的位置。在 Windows x64 上，C、Python 和 JavaScript 参考宿主对同一个 OSTFP 均在 production.json 的 /channels/1 返回 SDK.INVALID_MANIFEST。原始归档标识一致，C 仍可读取已验证的乐谱概览。 当 ZIP 中缺少已声明的乐谱、伴随文档或素材时，C 打开预览会返回清单中的声明位置和目标 ID。Windows x64 上的 C、Python 和 JavaScript 参考宿主返回了相同的诊断和原始归档标识。现有的 C 素材检查仍会拒绝该归档。Linux 和 macOS 的验证尚待进行。 Windows 上的 C、Python 和 JavaScript 参考宿主验证了清单 JSON 损坏以及包和乐谱版本声明缺失的情况。它们保留了原始归档标识，阻止打开和后续操作。C 打开报告指出声明位置，原有素材检查 API 仍返回错误状态。 在 Windows 上，C、Python 和 JavaScript 返回相同的输入标识，并拒绝打开 ZIP 末尾被截断的 OSTFP。原有 C 素材检查 API 的错误状态也通过验证。 [复现步骤](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

附属文档或音频素材校验失败后，只要谱面 SHA-256 和结构验证通过，C 打开预检仍可提供谱面概要。谱面摘要或结构错误时，概要也会被阻止。完整项目打开和播放仍然被阻止。 [复现步骤](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

C 参考宿主在文件不可读或超过字节上限时报告素材 ID 与输入位置。在 Windows x64 上，首个或第二个文件缺失以及文件过大三种情况下，C、Python 和 JavaScript 的诊断均一致。 [复现步骤](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

在 Windows x64 上，于 SDK 源码树之外构建的 C 消费者使用移位后的 SDK 安装验证了 OSTFP 原本。同一旧 C 可执行文件使用新旧两版 DLL 时，必需素材缺失与校验成功两种情况的报告均逐字节一致。 [复现步骤](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

C 参考宿主核对已经审阅的 OSTFP SHA-256。字节一致时返回原有的打开报告。仅修改 ZIP 注释时，也会在读取所选素材前给出与 Python 相同的诊断。 [复现步骤](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

CTest 已加入 CLAP 收录比对和独立验证器。Windows x64 上选定的五项测试均通过。验证器在 Debug 构建中报告了一项有关次正规数输入处理耗时的警告。 [复现步骤](../sdk/portable-dsp/README.md#check-a-traced-planar-chain-in-a-host)

收录用 CLAP 在 48 kHz 参考宿主中运行通用 DSP 处理链，从宿主时间线第 0 帧起比对了 96,000 个立体声帧。重放命令检验波形和时间线位置。隔离启动的独立 DAW 未开始收录。 [复现步骤](../sdk/portable-dsp/README.md#check-a-traced-planar-chain-in-a-host)

CLAP 参考宿主查找现有增益插件的参数 ID 并发送带帧偏移的事件。在 Windows x64 上，连接宿主侧低通和延迟后，三个采样率、四种分块下的波形与共用参考一致，复位后输出为静音。 [复现步骤](../sdk/portable-dsp/README.md#build-the-optional-clap-gain-effect)

Windows 11 x64 的 WASAPI 参考宿主使用已安装的 Debug DLL 和 C ABI 1，在 44.1、48 和 96 kHz 下各处理了 64 个数据块，PCM 均与计算结果一致。所有采样率下观测到的 Debug CRT 内存分配与释放、进程读写及其他 I/O 操作均为零。宿主在提交静音前比对 PCM。独立宿主中的长时间运行和物理输出仍需另行验证。 [复现步骤](../sdk/portable-dsp/README.md#run-the-planar-chain-in-wasapi)

外部 C 程序通过已安装的 Debug DLL，在 12 种配置中验证了共享的增益、低通和延迟素材。测试核对波形与重置结果，并观察各处理块中的 Debug CRT 分配、释放和进程 I/O。 [复现步骤](../sdk/portable-dsp/README.md#build-and-run)

C 示例作为独立项目构建，并通过公开 C ABI 验证了已安装的共享库。C 和 C++ 测试共享输入和预期值，以三种采样率和四种分块大小验证增益事件时序、立体声输出和重置后的静音。 [复现步骤](../sdk/portable-dsp/README.md#build-and-run)

预先准备的增益、单极低通和固定延迟处理链在三种采样率与四种分块大小下均与计算参考输出一致。增益变化、3 帧延迟和重置后的静音都符合参考值。处理期间未观察到 C++ 内存分配或释放。 [复现步骤](../sdk/portable-dsp/README.md#build-and-run)

SDK 1.1.7 汇总了 OSTFP 附属文档引用诊断、素材恢复时的乐曲概要读取以及保存版 WAV 的独立复现。候选版本固定测试 ZIP 的平台元数据，并重新生成 API 参考中的示例链接。 [发行笔记](releases/SDK-1.1.7.md)

必需素材缺失或哈希不匹配阻止完整打开 OSTFP 时，C API 仍可提供范围受限的乐曲概要。必需预设缺失且乐曲损坏时，报告会同时指出两个问题，并保留原始归档。 [复现步骤](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

核验必需预设后，JavaScript 参考宿主独立重新打开 Python 参考宿主使用的同一 OSTFP，并将保存版 WAV 写入另一个文件。两份 WAV 逐字节一致，验证也拒绝了被修改的试听凭据与被替换的证据文件。 [复现步骤](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

C、Python 和 JavaScript 对附属文档中的乐曲文档 ID 和修订 ID 给出一致的打开诊断。过期 ID 会指出具体字段，ID 匹配且宿主提供了已核验的素材时，可通过打开检查。 [复现步骤](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

C、Python 和 JavaScript 对 Portable DSP、Musical Expression 中的乐曲引用版本与 SHA-256 不匹配给出一致诊断，报告附属文档 ID、成员路径和具体字段。原始归档完整保留，C API 仍可读取乐曲概要。 [复现步骤](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

C、Python 和 JavaScript 对 Musical Expression 中指向 Production 的有效引用和过期引用给出一致结果。诊断包含文档 ID、成员路径和 JSON Pointer，乐曲概要仍可查看，原始归档完整保留。 [复现步骤](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

在仅更新 ZIP 时间戳的副本上验证了已安装的 Python SDK 可以重新核对现有试听凭据，并导出相同的 WAV。 [复现步骤](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

修复 DSP 引用后，测试确认旧凭据会拒绝试听并且不会创建 WAV。使用明确审核过变更后 DSP 的凭据时，已保存的 WAV 与修复前试听结果逐字节一致。 [复现步骤](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

C、Python 和 JavaScript 验证了在单独的 OSTFP 中修复过时的 DSP 制作文档引用、提供已授权的预设后可以重新打开。被拒绝的原始归档和所有无关的内嵌文件均逐字节保留。 [复现步骤](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

当 Portable DSP 文档引用过时的 Production SHA-256 时，C、Python 和 JavaScript 会报告 DSP 文档 ID、路径及 JSON Pointer。 [复现步骤](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

在独立于 1.1.6 候选版的开发分支中，读取器可检测制作文档引用的乐谱版本或 SHA-256 不一致。C、Python 和 JavaScript 返回相同的文档 ID、路径和 JSON Pointer。 [复现步骤](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

OSTFP 打开诊断的改进已汇总到 SDK 1.1.6 候选版。现有 C ABI 1 调用仍可使用。候选版的分发流程检查素材校验、乐谱与 Production Session 诊断以及恢复后的试听。 [发行笔记](releases/SDK-1.1.6.md)

Package C ABI 1 新增预览接口，报告声明的版本、原始数据保留能力及各操作的状态。Windows x64 上，C 与 Python 对必需预设缺失、哈希不符和校验通过的诊断一致。还验证了旧格式的乐谱概览和不受支持版本的原始数据保留。C、Python 和 JavaScript 对可选预设缺失、哈希不符和恢复时的诊断代码、素材 ID 及 JSON Pointer 一致。缺少可选预设仍可读取乐谱概览。旧 C API 的输出逐字节一致，已删除 10,376,080 字节的编译中间文件。下一步在三个操作系统的 CI 中核对。 对包含无效乐谱的 OSTFP，打开预览在校验素材后报告乐谱的实际路径及诊断。它返回原始文件的 SHA-256，并阻止保存和执行。 当内嵌乐谱、配套文档或素材的哈希与 Manifest 声明不符时，C API 也会报告该成员的路径和原始归档标识。 对 Production Session 的无效通道列表，C、Python 和 JavaScript 返回的成员路径和 JSON Pointer 也一致。C API 会单独报告乐谱概览的可读状态。 [复现步骤](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

对于同一 OSTFP 的必需预设，Package C 和 Python 在缺失、不匹配及核验通过三种情况下得出相同结果。恢复后，试听 WAV 与已审核的哈希一致。过期凭据保留了原始归档和已有 WAV。公开验收命令和三个操作系统的原生 CI 均新增了此测试。 [复现步骤](SDK_ADOPTION.md#replay-the-detached-adoption-bundle)

SDK 1.1.5 候选版整合 JavaScript 参考宿主的恢复后编辑、真实 DAW 的预设重开验证、CLAP 侧链回归测试和失败证据保留。规范保持为 OSTF 6.0.0。分发 CI 将在 Windows、macOS 和 Linux 上验证候选提交。 [发行笔记](releases/SDK-1.1.5.md)

SDK 1.1.5 已正式发布，标签指向通过三个操作系统分发 CI 的提交。重新下载了五个公开文件，并核对了大小和 SHA-256。规范版本为 OSTF 6.0.0。本次发布包含用于交换恢复后已审核编辑的参考宿主，以及预设重开和 CLAP 侧链验收测试。 [正式版本](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.5) · [发布记录](../../../releases/receipts/SDK-1.1.5.json) · [分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49543040130)

SDK 1.1.4 候选版包含素材恢复后已审核的力度编辑，以及 Gain CLAP 对宿主浮点状态的恢复。规范版本为 OSTF 6.0.0。正式发布前将在三个操作系统上验证候选提交的分发。 [发行笔记](releases/SDK-1.1.4.md)

SDK 1.1.4 已正式发布，标签指向通过三个操作系统分发 CI 的提交。重新下载了五个公开文件，并核对了大小和 SHA-256。规范版本为 OSTF 6.0.0。恢复素材后的审核式编辑作为预览功能发布。删除 SDK 1.1.3 的三个已核验中间 ZIP 文件后，释放了约 58 MB 空间。 [正式版本](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.4) · [发布记录](../../../releases/receipts/SDK-1.1.4.json) · [分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49530585634)

在 Windows 上，CLAP 侧链连续处理了 16 个包含次正规数的块，验证了输出、输入字节以及成功或拒绝处理时浮点模式的恢复。同一二进制通过了独立验证器的 32 项测试。单独重跑计时测试四次，得到两次通过和两次警告。CI 在警告时保留原始 JSON 和标准错误输出。 [验证步骤](SDK_ADOPTION.md#retain-independent-clap-validation-with-sidechain-replay)

在 Windows DAW 中保存了使用映射预设的单个音符。另一个进程重新打开项目并再次渲染。48 kHz 的 10,240 个立体声帧完全相同，与参考波形的差值最多为一个 PCM24 量化单位。保存前后，12 字节的预设状态也一致。新增验收检查仅用两个 WAV 文件即可验证重新打开的结果。 [复现步骤](SDK_ADOPTION.md#instrument-preset-map-draft)

JavaScript 和 Python 参考宿主在同一 OSTFP 上验证了素材恢复、提案交换、保存、重新打开和撤销。保存的 OSTFP 字节完全一致，两个宿主拒绝了更改后的提案以及冲突的保存或撤销。真实 DAW 中通过 JavaScript 宿主直接保存仍待验证。下一步是在三个操作系统的分发 CI 中验证此测试。 [复现步骤](SDK_ADOPTION.md#replay-the-detached-adoption-bundle)

Windows 上运行的实际 DAW 在恢复素材后将已批准的力度应用于 MIDI 片段。编辑后的项目和撤销后的项目分别保存，在新进程中重新打开后，其 MIDI 字节与各自的保存状态一致。并发编辑发生后，检查拒绝了过期的撤销。 [复现步骤](SDK_ADOPTION.md#replay-the-detached-adoption-bundle)

Python 参考宿主在素材恢复后接受已审核的预览，将力度编辑保存到 SQLite，重新打开后执行撤销。如果 Score 与预览不符或出现并发保存，则拒绝操作。 [复现步骤](SDK_ADOPTION.md#replay-the-detached-adoption-bundle)

在恢复必需素材后，可将与已审核 Score 相符的力度编辑暂存为 OSTFP。TypeScript 和 Python 的输出一致。验证确认了 Production 引用的更新、外部素材声明与包内素材的保留，以及重新打开的结果。 [使用步骤](SDK_ADOPTION.md#replay-the-detached-adoption-bundle)

通过 Windows 上运行的实际 DAW 调用 Python 参考宿主，执行了五项恢复后的编辑前检查。原始归档、MIDI 事件、修订号以及撤销和重做标签均得到保留。已有的撤销和重做可以执行。在新进程中重新打开 DAW 的原生项目后，MIDI 事件仍然一致。 [复现步骤](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

现在可通过命令复现 Package C ABI 与 Tools 的素材恢复检查。Windows 测试比较了必需预设缺失、不匹配和校验通过的情况，并确认原始归档保持完整，且宿主在联系 Tool 之前停止。分发 CI 确认三个操作系统的判定一致。 [复现步骤](SDK_ADOPTION.md#replay-the-detached-adoption-bundle) · [分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49522587381)

SDK 1.1.3 候选版纳入了素材恢复后的编辑范围检查，并在三个操作系统的分发 CI 中加入了重新评估测试。Windows DAW 测试在启动时扫描插件的阶段停止，尚未验证该宿主中的编辑和重新打开。 [发行笔记](releases/SDK-1.1.3.md)

SDK 1.1.3 已正式发布。发布标签指向通过三个操作系统分发 CI 验证的提交。重新下载了五个公开文件，并核对了文件大小和 SHA-256。规范版本为 OSTF 6.0.0。素材恢复后的编辑范围检查以预览功能发布。删除旧版的十个已核对的重复下载文件后，释放了约 90 MB。 [正式版本](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.3) · [发布记录](../../../releases/receipts/SDK-1.1.3.json) · [分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49517167980)

已将素材恢复后的检查接入 JavaScript 和 Python 的 Tools 参考宿主。使用同一 OSTFP 比较了预设缺失、预设不匹配、校验通过、原始归档哈希过期以及文件无法读取的情况。校验通过后即可读取，编辑则等待依赖项审核。各用例均保留了原始归档、撤销记录和输出目录。下一步是在独立的实际宿主中复现重新评估。 [复现步骤](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

保留音频的接收端现在可以使用打开时核对过的 OSTFP 哈希。哈希过期时，会在打开素材或记录之前拒绝处理。使用 SDK 1.1.1 Python 分发包通过了全部 29 项试听与恢复回归测试。发布后删除了三个重复的 CI 归档，释放了约 58 MB。

在 SDK 1.1.2 候选版本之外，可检查恢复必需素材后的 OSTFP 编辑范围。TypeScript 和 Python 的共用素材验证原始身份、缺失或哈希不符时的拒绝，以及素材核验后仍需完成的包与附属文档审查。

用必需预设恢复的替代 WAV 与 REAPER 和 Transit 保存及重新打开时的录音一致。区间为 48 kHz 下第 12000 至 42000 帧。两次回放的 WAV 哈希及渲染源身份均一致。预设缺失或被修改、OSTFP 或记录选择过期时，会返回带位置的拒绝诊断。此次复用了已有的宿主录音。

SDK 1.1.2 已正式发布。发布标签固定到在三个操作系统上通过全部 28 项分发 CI 作业的提交。已重新下载全部 5 个公开文件，并核对文件大小和 SHA-256。规范版本为 OSTF 6.0.0。后续编辑范围工作另存于独立分支。 [正式版本](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.2) · [发布记录](../../../releases/receipts/SDK-1.1.2.json) · [分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49505370261)

JavaScript 和 Python 参考宿主会核验用户选定的必需预设和 WAV，并重新评估同一 OSTFP。打开素材前会核对归档哈希。共用素材覆盖文件缺失、哈希不符、恢复、撤销选择、过期的归档选择及无法读取的本地文件。试听、编辑、渲染和实时处理仍需单独检查。已使用正式发布的 SDK 1.1.0 npm 包和 wheel 复现该流程，并通过 SDK 1.0 调用形式的回归及 9 项原生 DSP 预检测试。下一步用同一素材对比原生参考读取器。 [恢复步骤](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

现有的 Windows x64 Package C ABI 参考读取器也在同一 OSTFP 上通过了 5 项素材判定，以及可选素材、重复指定和原始归档哈希的核对。分发 CI 指出的 API 参考页生成差异已修正，将在下一个候选版本中再次验证。

素材恢复流程已整理为 SDK 1.1.1 补丁候选版本，使用 OSTF 6.0.0 并保留 SDK 1.0 的稳定操作。分发验证以候选提交为准，正式发布需单独批准。 [释放笔记](releases/SDK-1.1.1.md)

SDK 1.1.1 已正式发布。发布标签固定到在三个操作系统上通过全部 28 项分发 CI 作业的提交。已重新下载全部 5 个公开文件，并核对文件大小和 SHA-256。规范版本为 OSTF 6.0.0。下一里程碑在独立分支上继续处理保留音频的交接。 [正式版本](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.1) · [发布记录](../../../releases/receipts/SDK-1.1.1.json) · [分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49496462261)

正在准备 SDK 1.1.0 的过渡正式版本。所参照规范为 OSTF 6.0.0，已发布的兼容性基准为 SDK 1.0.0。候选版覆盖已验证的成果，待验证各系统的分发包及哈希后正式发布。

SDK 1.1.0 已针对 OSTF 6.0.0 正式发布。发布标签固定到通过 Windows、macOS 和 Linux 分发 CI 的提交 55fd568e7f1d。已重新下载全部 5 个公开文件，并核对文件大小和 SHA-256。独立 DAW 的 MIDI 2.0 保存与重新打开、AU 宿主的兼容范围及进一步的实时安全验证留待后续。 [正式版本](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.0) · [发布记录](../../../releases/receipts/SDK-1.1.0.json) · [分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49470716425)

上一候选版本 `5415c1543f20` 的 CI 在两个 Tools 参考宿主上通过了相同用例。Windows DSP WAV 验证在上传产物后达到 8 分钟上限并取消，因此将作业时限设为 15 分钟。已审查 SDK 稳定性门禁发现的 6 个 API 签名差异，包括新增参数和检查结果的变化。在 `sdk/SCOPE.json` 中记录了准确的摘要值与兼容性依据。门禁的 5 项单元测试全部通过。下一步对包含此变更的提交运行分发 CI。

Windows CLAP 参考示例可从观测线程查询等待链。Transit 的互斥锁校准成功，并在 48 kHz 下验证了 201 次回调和 96000 个立体声帧。归属于回调的等待样本为零，因此等待状态仍无法判定。REAPER 的尝试没有获得可用采集。

Python 和 JavaScript 接收示例可将持续侧链采集与正在打开的 OSTFP 内的保存图绑定。普通与严格策略、原有投影、图 ID 不符、缺少 DSP 文档、压缩比改变六种情况下，完整 JSON 结果一致。压缩比改变时报告了字段位置，项目仍可读取。

已保存的 Portable DSP 压缩器图与两个独立 DAW 测得的检测输入相符。在 Windows x64 和 48 kHz 下，保存图与 C ABI 分别逐字节复现每份采集的 96000 个立体声帧。C ABI 在实测的 488 和 950 个处理块之间延续状态。迁移后结果一致，缺少 DSP 文档的对照被拒绝。其中一个宿主的现场观测仍未达到严格资源要求。

SDK 采用矩阵现可重放 MIDI 2.0 保存前和重新打开后的成对采集。使用参考宿主的实测追踪进行迁移对照，保存的 Clip File、有序 UMP 和 8000 个立体声 PCM 帧一致。重打开后的 PCM 有一个字节被改动时，验证拒绝并指出凭据中的位置。另一次运行验证了本地二进制文件。独立 DAW 保存和重新打开后成功传递事件仍待验证。

MIDI 2.0 验收示例增加了凭据校验，将保存工程、宿主程序、CLAP 二进制文件和两次采集关联起来。19 项回归测试通过，其中包括阻止文件替换和重复会话。重放确认参考宿主能够传递事件，而独立 DAW 未传递。独立 DAW 保存并重新打开后成功传递的流程仍待验证。

SDK 从同一 OSTFP 重建输入，并比较已保存的 Portable DSP 图与 REAPER 7.86 的 CLAP 侧链。在 Windows x64 和 48 kHz 下，接通、断开、撤销和重新打开各阶段的 3000 个立体声帧完全一致。采集位于设备输出之前。已验证的状态与素材交接可纳入过渡版本，发布前需固定提交并完成三种操作系统上的分发验证。

侧链 DAWproject 交接现在可以使用已保存的 Portable DSP 图计算检测器启用和静音的波形。生成的 DAWproject 与此前导入 Transit 的文件逐字节相同。导入、激活、断开检测器、撤销和重新打开的五份留存音频均与图渲染的波形一致。压缩比不一致会在导出前被拒绝，并返回已保存的字段位置。

Transit 与 REAPER 各重新处理了 96,000 帧。检测器输入及 PCM 均在容差内匹配，观测到的回调均在期限内完成。本次严格策略因 Transit 进程活动而拒绝通过。Python 与 JavaScript 读取端报告了相同的首个回调位置和计数值。

已保存图的预检现在可以核验 CLAP 端点观测。在 Windows x64 静音输出中，以 48 kHz、480 帧对每条路径测量 300 个区块。两条路径在观测范围内均未发现堆分配或 I/O。CLAP 的所有区块均按时完成，C ABI 有一个区块超时。指定不同 CLAP 模块时，预检拒绝该观测记录。

启动预检会在加载库之前拒绝无法读取的 OSTFP 或不兼容的 DSP 图。端点记录绑定到同一套 C ABI 1 二进制文件，48 kHz 通过采样率保持条件，96 kHz 因端点转换为 48 kHz 而被拒绝。两个独立宿主的 96,000 帧对照成功重放，而禁止回调资源活动的策略根据记录拒绝通过。

Python 与 TypeScript 均拒绝了将检测器系数或输入宽度设为布尔值的两个用例。Windows x64 预检加载了 C ABI 1，确认有效的保存配置匹配，并在检查端点前拒绝无效配置，返回按原始节点顺序定位的指针。

Portable DSP 离线渲染器现在可以定位无效的输入 ID、节点和连接端点。使用已保存文档中的第二个图新增八个用例，TypeScript 与 Python 返回相同的 JSON Pointer。全部 43 个用例的诊断代码、消息和成功输出的 PCM 与此前的本地发行包一致。

现已将 DAW 原生保存与重新打开的证据绑定到同一乐曲的接收测试。MultitrackStudio Lite 11.4.2 的两次导出包含相同演奏，但严格模式拒绝相对于源 UMP 的组、音高属性及事件时序差异。嵌入的 Clip File 不匹配时会报告成员路径和数据包位置。

在 CLAP 参考宿主运行 MIDI 2.0 时，改变区块划分和重新打开后 PCM 均完全一致。重放同一乐曲的 REAPER 留存记录，确认重新打开前后的 MPE 音符和 PCM 一致。MIDI 2.0 对照发现宿主未声明该能力且未投递 UMP。仅改变 UMP 目标时，会在 JSON 诊断中给出数据包位置和帧。

重新打开同一个 OSTFP，并分别通过 FluidSynth 2.6.3 和 MIDI 2.0 参考接收器渲染两条路径。在 Windows x64、48 kHz 下，重新打开后两条路径各自的 PCM 完全一致。MPE 测试中另一声部逐字节一致，MIDI 2.0 测试检测到了错误的音符索引。

新增参考示例，对包含两个同音高重叠音符的同一乐曲比较 MIDI 1.0、MPE 和 MIDI 2.0 的导出前检查。使用已安装的 SDK 时，Python 3.11.0 和 3.13.9 生成的 JSON 相同。此次检查的范围是导出前判定。

将验收 ZIP 解压到新位置后，使用随附的 wheel 重现了相同的 MIDI 诊断。重放验证了清单中的 822 个文件。

Windows 本地开发工作区通过了 npm 与 wheel 的综合分发测试。重新生成的 18 个待发布模式和规范源文件通过了检查，软件包 SHA-256 摘要也一致。正式发布评估需要针对固定的候选提交完成 Windows、Ubuntu 和 macOS 的分发测试。

多个轨道的原生恢复失败时，各轨道现可切换到已审核的替代 WAV。CLAP 参考宿主向不兼容的对照插件提交两份不同的保存状态，均被拒绝。SDK 1.0.0 逐字节复现两个 WAV，只提供一条拒绝记录时，另一轨道仍走原生路径。重复的记录和替换为其他轨道状态的记录会返回对应位置，并保留原始 OSTFP 和现有输出。将验收 ZIP 移至另一目录后可复现相同输出。

在同一双轨项目中，分别验证了试听不一致和原生状态恢复拒绝。复用试听证据时核对了原始归档和记录、预设、已审核 WAV、音符和时钟。REAPER 和 Transit 分别保存自己的项目格式，并在新进程中重新打开。四个 48 kHz PCM24 导出均与批准的 10,240 帧立体声混音完全一致。把包含 26 个文件的 ZIP 移至另一目录后复现了结果，并拒绝了重新计算哈希后的媒体引用、PCM 和原试听记录篡改。

在 REAPER 中通过直连主输出播放同一混合案例。主轨仅在还原状态与当前世代和路由匹配并及时就绪时切换到原生乐器。新进程重新打开项目后重现了该决策。迟到、未准备、旧世代和其他路由的四项对照均保留主轨 WAV。另一轨的 WAV 始终持续，48 kHz 下每次核对 30,720 个立体声帧。保留 WAV 的周期完全一致，切换周期的最大差为一个 PCM24 码值。迁移含 73 个文件的 ZIP 后复现了结果。

在 Windows x64 上使用 Transit 0.7.6 的空音频后端重复了同一混合案例，采样率为 48 kHz，每次回调 512 帧。六个案例各对照了 36,864 个立体声帧。就绪凭据迟到、缺失、属于旧代次或其他路由时，两份备用 WAV 均精确一致。首次播放和重新打开已准备的会话后，本机音源提前一帧，未经对齐的最大差值为 19,019 个 PCM24 码。比较时计入测得的偏移后，主旋律及总线的最大差值降至一个码，另一份 WAV 仍保持对齐。移动包含 69 个文件的 ZIP 后成功复验。切换的采样级对齐和物理输出尚未验证。

采集了 Transit 在首次运行、重新打开以及就绪迟到时发送给 CLAP 乐器的 MIDI 事件。乐谱的发音和消音分别位于第 25,576 和 28,651 帧，三次运行都在第 25,575 和 28,650 帧到达乐器。时间差在进入选择器前已经产生，保留备用 WAV 的对照中，乐器输出也一致。移动包含 48 个文件的 ZIP 后成功复验，校验器还拒绝了将发音位置改动一帧的记录。

恢复参考判定为要求采样级时间对齐的宿主加入可选时序检查。切换边界前若未收到同一路由、状态和代次的观测证据，则继续使用备用 WAV。遇到差异时会返回首个不同事件的位置及预期帧和实测帧。在 Transit 中，乐器状态有效但缺少合格的事前时序证据时，记录了 source-timing-unavailable，两份备用 WAV 均精确一致。下一步将比较其他采样率及块大小，并在实际宿主上验证采样级对齐的本机路径。

在 WASAPI 实际设备上执行了相同的时序检查。请求的缓冲区为 128 帧，实测回调为 480 帧。在 48 kHz 下，两份备用 WAV 在 36,864 个立体声帧内精确一致。乐器收到的发音和消音事件均提前一帧，与 512 帧的空音频后端结果相同。测量点为宿主回调，物理输出时序尚未测量。

将设备和项目均设为 44.1 kHz 后，实测 WASAPI 回调块为 441 帧。换算片段起点至乐谱发音、消音的相对时间后，预期帧分别为 25,495 和 28,320。首次播放及在另一进程中重新打开时，乐器均在这两帧收到事件。切换边界前尚无合格的时序证据，所以保留了两份备用 WAV。重新打开前后，选择器和总线的 PCM 各自逐位一致。移动包含 33 个文件的 ZIP 后成功复验，并拒绝了篡改采样率与将发音位置移动一帧的记录。

在 44.1 kHz 的 Transit 中，使用试播实测时序，在首次播放和另一进程重新打开后都于边界前确认了切换到本机乐器。参考适配器确认试播与当前项目相同，保存位置决定的标题允许变化，随后将观测到的发音和消音帧绑定到当前路由。每次对照 36,864 个立体声帧。切换后，选择器和乐器直接输出逐位一致，另一条音频路径的最大差异为 0.0625 个 PCM24 码。重新打开后，乐器、选择器和总线分别逐位一致。移动包含 66 个文件的 ZIP 后成功复验，并拒绝了篡改时序凭据代次、试播速度及备用 WAV 的记录。物理输出时序尚未测量。

通过 WASAPI 进程环回对照了切换到本机乐器前后的两个区间。收到采集就绪通知后才播放，并分别采集 44.1 kHz 和 48 kHz。首次播放及重新打开共四份录音，每份录音内两个区间的偏移一致。44.1 kHz 的最大绝对幅值差为 0.000424，48 kHz 与线性转换的参考相比为 0.003155。即使 WASAPI 未报告不连续，验证器也拒绝了区间间距发生变化的并行采集记录。移动包含 109 个文件的 ZIP 后成功复验。测量覆盖进程环回，物理输出时序尚未测量。

在 48 kHz 的 REAPER 中验证了相同的严格时序条件。试播和正式运行中，CLAP 输入的发音与消音分别位于第 25,576 和 28,651 帧。凭据有效时，首次播放和在另一个进程中重新打开后均在第 24,576 帧选择本机音源。将发音凭据移动一帧或省略凭据的两项对照均精确保留两份备用 WAV。每个案例核对了 30,720 个立体声帧。移动包含 54 个文件的 ZIP 后成功复验，并拒绝了对时序及试播项目的篡改。测量范围包括乐器和宿主回调。

REAPER 总线测量插件默认将输出静音，本次输出采集显式启用了直通。在 48 kHz WASAPI 下，首次播放和另一进程重新打开后均对照了三个播放区间及其间静音，共 24,289 个立体声帧。单独采集的进程环回与宿主 PCM 逐位一致。对宿主 PCM 应用实测的 Windows 音量后，隔离采集的设备输出最大绝对差为 8.36×10⁻¹⁰，且设备时钟连续。移动包含 71 个文件的 ZIP 后成功复验，两种采集都拒绝了对静音区间 PCM 的修改。测量覆盖数字输出，物理端口尚未测量。

现在可以用 SDK 1.0.0 和四个冻结轨原始 ZIP 一起复验 REAPER 的时序对照、REAPER 的 WASAPI 输出，以及 Transit 的进程环回。验收配置固定归档的 SHA-256 与大小，并标明记录所用的宿主、适配器和测量范围。复验器每次只临时解压一个采集 ZIP，结束时清除临时文件。Windows x64 上的复验成功复现了报告，且拒绝了归档互换和保持大小不变的单字节篡改。原始输入是本地测试记录，可能包含录制机器的路径。

为便于第三方复验，22 个保存项目改用相对媒体路径，并清除了 RPP 中录制机器专用的渲染位置。WAV 放在相对引用位置，OSTFP 与 PCM 原始字节得以保留。记录了移设前后项目和套件的 SHA-256，三项时序、音频与切换结果均一致。将含 56 个文件的 ZIP 独立解压后，用已安装的 SDK 1.0.0 复验，无需启动 DAW。向 RPP、Transit 和内嵌 OSTFP 的文本注入本地路径的对照也被拒绝。

验收示例现在会从同一个方案请求读取、保留未知数据、编辑和离线渲染。测试分别选择只读查看器以及支持保留和编辑的方案。范围受限的 48 kHz 立体声渲染需要进一步确认，而 44.1 kHz 单声道请求会被拒绝，并返回两个限制的位置。检出的源码与已安装的 SDK 1.0.0 中，Python 和 JavaScript 的四项结果均一致。规范和公共 API 保持不变。

在已安装的 Windows C ABI DLL 上验证了增益、双二阶滤波器和延迟串联。在 48 与 96 kHz 下，以 4 帧和 7 帧分块处理的 17 帧立体声输出与参考 PCM 一致。16 次处理期间，共享 Debug CRT 的分配与释放以及进程 I/O 计数的增量均为零。同步读取和堆操作的阳性对照均被检测到。

另一个线程观测了同一 Windows C ABI 处理链。五轮均以 48 kHz、128 帧每块处理 32,768 个块。115 个处理期间的采样点均未检测到等待或未知状态。每轮都检测到了已知互斥锁及其所有者，并拒绝了在处理期间插入等待的对照。采样之间的短暂等待、Windows 观察器不支持的等待类型以及 DAW 截止时间尚未验证。

验收 ZIP 现可包含 Windows 等待链测试。打包前核对原始日志和 DLL 哈希，并保留去除机器路径的观测行。离线重放会重新计算五次运行和插入等待的对照，并拒绝对日志字节、采样率、运行次数及对照等待计数的四种改动。

WASAPI 实机记录现在可分别重新计算 DSP 耗时和提交时的估计队列余量。48 kHz 输出以 44.1、48 和 96 kHz 客户端采样率各采集 300 个块。共 900 个块中无 DSP 超时、空队列或估计队列预算超时。试验提交静音，实际可听中断不在此次验证范围内。

在 Windows x64 上通过 48 kHz WASAPI 提交音频，基准试验与停顿对照各采集 250 块。基准试验的回环立体声 96,000 帧和两侧保护区完全吻合，DSP 超时和队列警告均为零。对照的队列在第 80 块耗尽，DSP 无超时，但预期脉冲处双声道均为零。由数据包时钟估计的样本时刻位于提交停顿期间。可通过 PCM 哈希复核报告。下一步是制作可迁移的验收材料。尚未测量物理输出。

验收 ZIP 包含 WASAPI 基准试验与停顿对照记录。从另一目录解压后，无需启动测试程序即可离线复现两项结果。颠倒两份记录的顺序时，打包程序在写入 ZIP 前拒绝操作。

在 48 kHz WASAPI 输出端点上，单声道侧链压缩器以 48 kHz 和 96 kHz 客户端采样率分别验证了 300 次回调。两次试验中的 DSP 超时、队列耗尽和估算队列超时均为零。PCM 在静音提交前核对。下一步是通过回环采集由侧链检测信号控制的立体声 PCM。

在 48 kHz WASAPI 上，单声道侧链压缩器的全部 96,000 个立体声帧均吻合，其中包括经检测输入衰减的脉冲以及保持原振幅的脉冲。在提交停顿对照中，队列在第 80 块耗尽，相对帧 33,120 处缺少一个脉冲。可从验收 ZIP 复核两次记录。测量范围为进程回环。

在 48 kHz 混音端点使用 44.1 kHz 客户端运行相同的侧链测试时，采样率转换被启用，第一个脉冲的振幅未通过精确比较。验收 ZIP 包含不匹配报告和 Float32 采集数据。从另一个目录复核时重现了第一处差异，并拒绝了修改差异位置的报告。

按两款 DAW 在 44.1 kHz 下实测的块边界运行 C ABI，直接与保留的 CLAP 回调样本比较。两次运行的 8,191 个立体声帧均逐位一致。交换主输入声道在第 0 帧检出，断开检测输入或将其延迟一帧均在第 1,025 帧产生首处差异。可使用验收 ZIP 和本地 C ABI 库复现比较。

Windows VST3 参考宿主在新进程中重新打开了 48 kHz 单声道和 44.1 kHz 立体声项目。四个用例覆盖原始 OSTFP 和修改检测器增益后的 OSTFP。重开前后，激活的主输入和辅助输入、主输出、渲染后的状态字节以及 720 帧 PCM 均一致。立体声试验检测到了声道互换、检测输入断开和一帧延迟。复核拒绝了辅助输入声道数或状态字节被修改的记录，也拒绝了重用进程 ID 的记录。

在独立的 VST3 DAW 中导入 44.1 kHz 的不同立体声主输入、单声道检测输入和已保存状态。随后断开推子前的检测路由，通过撤销恢复，并在新进程中重开已保存的工程。启用、撤销和重开后的 720 个立体声帧与参考宿主的实测输出完全一致。断开检测路由改变了输出。四个保存阶段的两个原生状态块都保留了原始字节。复核拒绝了篡改后的进程标识、取样位置、模块和控制器状态。

在两款独立的 VST3 DAW 中测试了同一个 OSTFP。一款使用单声道辅助输入，另一款请求立体声辅助输入。后一款使用测试模块，将第二个辅助输入留空，并在该输入收到非零样本时拒绝处理。在启用、断开、撤销和新进程重开这四个阶段，两个宿主的全部 720 个 44.1 kHz 立体声帧均逐字节一致。证据保留了各模块的标识和总线协商日志。复核拒绝了将不同模块声明为同一二进制文件的比较。

使用同一 VST3 模块采集了两个 DAW 的辅助输入。其中一个将单声道检测信号复制到第二声道，720 帧中有 360 帧非零；另一个的第二声道始终静音。测试构建接受静音或完全相同的样本。在启用、断开、撤销和新进程重开各阶段，两款宿主采集的 720 个立体声帧都逐字节一致。独立的辅助输入信号和更新哈希后的篡改采集均被拒绝。

还在关闭输入记录的情况下运行了 Windows x64 参考宿主测试。在 44.1 kHz 下，每种布局以 258 次回调处理了 32,765 帧。在 48 kHz 下，每种布局以 1,033 次回调处理了 131,069 帧。静音和复制布局均与单声道检测的 PCM 逐字节一致。处理期间调试 CRT 的分配与释放次数和进程 I/O 计数器的增量均为零。每种采样率的校准检测到一次分配、一次释放和一次同步读取。通过了 7 项 CTest 和 11 项 Python 验收重放测试。阻塞等待、实际 DAW 时限和物理输出尚待验证。

在 Windows x64 上使用同一 VST3 二进制文件，测量了两个 DAW 在 44.1 kHz 下的软件连续回放。REAPER 从第 4,096 帧开始核对了 112 次调用，Transit 从起点核对了 70 次调用。共有的 28,669 帧中，左声道输出与参考 PCM 逐字节一致。处理主体最长耗时分别为 3.3 和 10.0 微秒，均未超过块周期。在另一目录解压验收 ZIP 后复现了结果，分别篡改检测输入、播放位置和输入块边界的三个对照均被拒绝。

跟踪现在按相同回调边界记录左右声道输出。在 48 kHz 设备播放中，REAPER 和 Transit 从起点开始的 32,765 帧在两个声道上都与参考 PCM 逐字节一致。处理主体最大耗时分别为 4.4 和 3.7 微秒。44.1 kHz 软件播放共有的 28,669 帧也在两个声道上一致。含 49 个文件的 ZIP 移至另一目录后复现了结果，并拒绝右声道 PCM 被修改、截短或缺少设备记录的情况。本次采集点为插件输出，尚未验证物理输出和 DAW 整体时限。

在 48 kHz 下比较了同一次播放中的 VST3 输出和 WASAPI 进程回环。Transit 的 32,765 帧双声道样本值一致，右声道字节差异仅涉及零的符号。REAPER 主输出的左右样本值与 VST3 输出一致，但此前的进程回环信号少了 928 帧，而同时采集主输出的复测符合前 512 帧线性增益模型。两次比较区间均无数据包异常标志。将含 45 个文件的 ZIP 解压到另一位置后复现了结果。严格比较未通过 REAPER 的结果，修改进程 ID 或采集就绪时间的记录也被拒绝。

<a id="2026-12-18-sdk-1126を正式公開"></a>
## 2026-12-18 正式发布 SDK 1.1.26

六个发布文件的 SHA-256 均一致。已发布的 npm 和 wheel 通过验收 ZIP 复现，重新打开和撤销后 WAV 一致。

<a id="2026-12-18-independent-distributions"></a>
## 2026-12-18 独立分发

[发布清单](../../../releases/APPROVAL.txt) · FEATURES.tsv · Keys 0.24.0 · Windows x64 MSVC · 48000 samples · energy 113.58265251 · 2/2 ZIP.

[HPSS + Portable DSP 2026.12.18-rc.1](../../../releases/receipts/Independent-2026.12.18-rc.1.json) · GitHub 预发布 · 5c1cc1f30 · Windows x64 · C 1/1 · C++ 6/6 · SHA-256 一致 · 清理 1,460 个文件，释放 318,184,008 字节。

## 2026-12-18 Keys 0.24.0

[Instrument DSP](../../../../sdk/instrument-dsp/README.md) · C++17 · Windows x64 · 测试通过，30 个 WAV 完全一致。18 种负载条件中部分出现超时。下一步将单独测量 CPU 时间。

<a id="2026-12-18-受入zipで復元判定からundoまで検証"></a>
## 2026-12-18 从验收 ZIP 验证恢复预检和撤销

隔离安装的开发版重放了十四种恢复场景。使用同一验收 ZIP，通过 Python、JavaScript 和 Package C 核验了七项错误输入、预设恢复、重新打开与撤销。原始归档和既有输出均保留，恢复后的 WAV 一致。

<a id="2026-12-18-ネイティブ状態の復元を事前判定"></a>
## 2026-12-18 加载前评估原生状态恢复

Python 和 JavaScript Plugin API 在十四种恢复场景中一致，包括渲染器缺失、格式、ID 或版本变化、旁路、缺失保存状态和归档过期。检查保留了原始 OSTFP 和保存状态的标识。

<a id="2026-12-18-配布zipからostfp試験を再現"></a>
## 2026-12-18 从分发 ZIP 重放 OSTFP 测试

使用 1.1.26 候选 npm 和 wheel，七项保留音频诊断与 Package C 一致。恢复的 WAV 在重新打开及撤销后均一致。重放拒绝了错误的 ZIP 哈希和已修改的工程。

<a id="2026-12-18-sdk-1126-配布候補"></a>
## 2026-12-18 SDK 1.1.26 分发候选版

SDK 1.1.26 统一保留音频和不透明文档绑定的诊断。将基于候选提交在三个操作系统上验证分发产物和兼容性。

<a id="2026-12-18-代替音声一覧の型違いを診断"></a>
## 2026-12-18 诊断保留音频列表的类型错误

在 Windows x64 上，C ABI、Python 和 JavaScript 对类型有误的列表或项报告了相同的位置。31 个保留音频用例全部通过，恢复预设后也再现了同一 WAV。

<a id="2026-12-18-保存済み音声の範囲オブジェクトを検証"></a>
## 2026-12-18 验证保存音频的覆盖范围对象

在 Windows x64 上，当覆盖范围对象缺失或为文本时，C ABI、Python 和 JavaScript 返回相同的替代音频 ID 和覆盖范围 JSON Pointer。保存音频的 28 项检查以及预设恢复后的 WAV 回放均通过。

<a id="2026-12-18-保存済み音声の試聴範囲を検証"></a>
## 2026-12-18 验证保存音频的试听覆盖范围

在起始 Tick 缺失或时长为文本时，Windows x64 C ABI、Python 和 JavaScript 均阻止试听，并指出同一替代音频的覆盖范围。保存音频的 26 项检查全部通过，撤回和恢复预设后的回放生成了逐字节一致的 WAV。

<a id="2026-12-18-付随文書の素材紐付けを診断"></a>
## 2026-12-18 随附文档绑定诊断

Windows x64 C ABI、Python 和 JavaScript 拒绝了四种指向必需或可选 supplement 和 metadata 文档的无效绑定。清单行、资源 ID、原档及乐谱概览的可用性一致。也测试了无绑定的随附文档的现有行为。

<a id="2026-12-18-sdk-1125-正式公開"></a>
## 2026-12-18 SDK 1.1.25 正式发布

SDK 1.1.25 已正式发布。Windows、Ubuntu 和 macOS 的分发与原生验收全部通过。从公开页面下载的六个文件均与记录的字节数和 SHA-256 一致。发布同时包含 OSTFP 验收素材、预期诊断及复现步骤。

<a id="2026-12-18-sdk-1125-配布候補"></a>
## 2026-12-18 SDK 1.1.25 分发候选版

已准备 SDK 1.1.25 分发候选版，包含 OSTFP 诊断、记谱预览和独立宿主 CLAP 跳转验证。已发布规范仍为 6.0.0。三平台分发和原生验收使用同一候选提交。

<a id="2026-12-18-ostfp紐付けの欠落と重複を診断"></a>
## 2026-12-18 OSTFP 绑定缺失与重复诊断

Windows x64 C ABI、Python 和 JavaScript 能区分未声明的素材 ID、目标文档缺失和资源绑定重复。三种方式在清单行、资源 ID 和拒绝原因上保持一致，并保留对原档和乐谱概览的访问。现有的严格 C ABI 拒绝了这三种情况，未写入输出。

<a id="2026-12-18-ostfp素材種別の診断"></a>
## 2026-12-18 OSTFP 资源类型诊断

在 Windows x64 上，当 DSP 资源被指定为 Expression 类型时，C ABI、Python 和 JavaScript 一致返回清单绑定位置、资源 ID 和拒绝原因。旧版 DLL 漏报了错误。原始归档和乐谱概览仍可用，相关操作被拒绝。现有的外部素材复检和已保存音频试听测试也通过了。

<a id="2026-12-18-歌声合成の内部プレビュー"></a>
## 2026-12-18 内部歌声合成预览

基于 develop 的 e5995aea7 添加了 [Python 歌声合成示例](../examples/sdk/singing/README.md) 。在 Windows 上使用 check.py 和 preview.py 验证了三个 OSTF 6.0.0 声部，每个五秒，24 kHz、16 位。两种音色的起始独唱 D4 均估算为 292.68 Hz。听感和外部编辑器导入尚未验证。下一步处理显式指定的辅音提前发音。规范和公共 API 保持原样。

<a id="2026-12-18--保存した音声の再読込"></a>
## 2026-12-18 — 重新打开已保存的音频

在哈希、媒体类型或字节长度不符的三个本地绑定案例中，C ABI 1、Python 和 JavaScript 返回了相同的诊断代码、素材 ID 和绑定位置。原件和已验证的乐谱概要仍可用，整个版本的读取、编辑、预览及渲染均被阻止。

原生读取器的跨平台汇总现要求移设恢复与三种语言的打开报告指向同一原件和已验证的外部文件，并检查同一素材 ID 在不同文档中的绑定不会相互干扰。旧版发布证据仍可按原有条件复验。Ubuntu 文档检查报告过期的四种语言 API 索引已重新生成。

移设后的 Package C 回放会在恢复外部素材后，将剩余的本地绑定诊断与脚本版样例比较。Windows x64 上通过了五个案例、两项输入对照、两项缓冲区重叠对照和本地文件复检。

Package C 现在也会报告 Core、Portable DSP 和 Musical Expression 资源缺少本地绑定的情况。共用 ID 的测试中，完全未绑定时报告三项，只绑定 DSP 后仍报告 Core 和 Expression 两项。C ABI 1、Python 与 JavaScript 的结果一致。旧 DLL 未通过新增验收检查。

Package C 打开评估在验证外部预设和音频后，也会报告尚未绑定的 Production 素材。对同一 OSTFP，Windows x64 C ABI 1、Python 与 JavaScript 的诊断代码、成员路径和素材 ID 一致。原件标识以及已验证的外部素材标识仍可查询。重新打开和撤销检查通过。

在同一个 Transit 进程内通过预演确定音频线程，并仅对该线程进行等待采样。59 次查询的最短耗时为 28.9852 ms，最长的实测回调仅为 0.2952 ms。没有查询完整落在回调区间内。跳转后的 PCM 与参考一致。当前环境下，Windows 拒绝启动更精细的 WPR 采集配置。

播放中跳转验证器现在可接收独立的 Windows 等待观测。Null Audio 测试中跳转后的 PCM 与参考一致。35 个样本中没有一个完全落在目标线程的回调内。报告提供覆盖情况和无法归属的原因。调度等待仍待验证。

使用校准后的计数器复测了两个宿主的播放中跳转。边界的两次回调均未记录受监测的内存分配、释放或 I/O 增量。Transit 在跳转后的另一次回调期间记录到宿主进程的其他 I/O 增加一次。两个处理器的输出均与参考一致，并通过 QPC 记录了回调间隔。等待原因和设备输出仍待验证。

第二个 Windows x64 宿主在播放中跳回第 0 帧，使用同一个已恢复的预设逐字节重现了全部 48,000 帧。Null Audio 会话的素材从第 4096 帧开始。宿主状态与插件的工程时钟分别记录。未观察到显式重置。

Windows x64 WASAPI 宿主在播放中跳回第 0 帧。跳转前 28,800 帧和跳转后 48,000 帧均与参考 PCM 逐字节一致。跟踪未记录显式处理器重置。本次采集未测量内存分配、阻塞或设备输出。验证器与指南区分播放中跳转和停止后重播。

Windows x64 上的 CLAP 参考宿主验证了载入已恢复预设后的显式重置。不重置时，检测器的历史状态改变了第一块的输出。重置后，按 256 和 509 帧分块处理得到的 48,000 帧 PCM 与已保存预设均逐字节一致。仍需验证实际 DAW 播放中的跳转，以及本项测试在 Linux 和 macOS 上的结果。

SDK 1.1.24 已正式发布。Windows、Ubuntu 和 macOS 均通过分发验证。从 GitHub Releases 重新下载的六个文件，其哈希与字节长度全部匹配。

第二个宿主使用 WASAPI，在重启后匹配了全部 48,000 帧参考 PCM。核验工具现在也支持从工程第零帧开始的素材。

独立宿主使用恢复后的预设，在回放中停止并从第零帧重新播放。重启后 48,000 个立体声帧与参考 PCM 一致。未观察到 CLAP 重置调用。核验程序拒绝了错误起点、缺少重启、被更改的 PCM 和超时回调。

参考命令使用独立核验过的哈希检查回调 ZIP。首次回放和重新打开后的四份捕获均匹配参考音频。命令拒绝了被修改的 WAV、重复成员、错误的起始帧以及 OSTFP 未声明的预设。

在 Windows x64 上，使用 WASAPI 的 REAPER 7.86 和使用 Null Audio 的 Transit 0.7.6 共用同一重新打包的 OSTFP 和已核验的 CLAP 预设。首次回放和新进程重新打开后，48 kHz 下 48,000 个立体声 Float32 帧均与参考数据逐字节相同。REAPER 每次为 334 个 144 帧回调，Transit 每次为 94 个 512 帧回调，均未超出块时限。Transit 宿主进程首次记录 1 次其他 I/O，重新打开后记录 12 次。未测量阻塞和 Transit 的物理输出。

已准备 SDK 1.1.24 发布候选版本。基准提交通过本地 TypeScript 构建及各 SDK 的 26 项记谱测试。候选提交仍待三平台分发验证及正式发布。

重新打包的 OSTFP 通过了新的 SHA-256 核验，并恢复了必需的 CLAP 预设。256 和 509 帧离线处理结果与 48 kHz 下 48,000 帧参考 PCM 一致。REAPER 7.86 首次打开和新进程重新打开均在 334 次回调中匹配参考。实测块长为 144 帧，未超过块时限。首次运行观察到宿主 I/O，未测量阻塞。

将 Transit 会话和素材移动到新目录，并在临时移开原目录的 WAV 后重新打开。48 kHz 的 36,000 帧 Float32 输出与移动前完全一致。参考工具拒绝缺失的保存 WAV 或更改后的单个样本。32 项回归测试通过。五项旧验证文件或 Rust 文件经哈希核验转移到 E 盘，C 盘可用空间增加了 89,710,592 字节。

Transit 0.7.6 直接打开了同一 DAWproject。移动后撤销恢复了 12,000 至 24,000 帧的放置范围，在新进程中重新打开保存的会话后也保留了该范围。两次 Float32 输出的 36,000 帧完全匹配。计入声像规律后，左右声道相对参考的最大误差均为 2.5e-8。

重新打包的 OSTFP 外部音频导出为 DAWproject，在 REAPER 7.86 中保存并在新进程中打开。两次导出的 48 kHz 单声道 PCM16 共 36,000 帧全部匹配，其中包括第 12,000 至 24,000 帧的音频和两侧静音。31 项参考测试全部通过。

参考保存程序现已结合 Package C 和脚本验证。对需要外部音频和预设的 OSTFP，Python 与 Package C 对新 ZIP 哈希及两项素材的标识取得一致。缺少音频的重试保留了先前的保存结果。六个旧 Rust 库复制至 E 盘并通过哈希核验，C 盘可用空间增加了 49,319,936 字节。

参考示例核验外部预设并重新打包 OSTFP。使用 SDK 1.1.23 时，Python 保存的十个成员与原件字节一致，JavaScript 使用新哈希后返回相同的打开诊断。测试确认拒绝旧哈希、缺失或不匹配的素材以及已占用的保存路径。删除四个共 69,233,450 字节的旧 Rust 中间文件后，C 盘可用空间增加了 51,748,864 字节。

开发从 SDK 1.1.23 恢复。Web 接收方在启动浏览器前核验 PCM 报告、原始 OSTFP、采样率和片段位置。使用隔离安装的公开 Python wheel，30 项测试以及 Edge 中 44.1 kHz 和 48 kHz 的比较全部通过。

<a id="2026-12-17--外部プリセットの復旧再検査"></a>
## 2026-12-17 — 外部预设恢复与复验

> SDK 1.1.23 已正式发布。Windows、Ubuntu 和 macOS 上的分发与原生验收均已通过，重新下载的十项发布文件的字节数和 SHA-256 全部一致。根据用户要求，发布核验后暂停自动开发。 [正式版本](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.23) · [分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50043687368) · [发布记录](../../../releases/receipts/SDK-1.1.23.json)

为释放 C 盘空间，删除了 native-media-check 与 overview-proof 中 656 个过期的 Rust 增量编译缓存文件，共 98,404,036 字节。保留了已链接的二进制文件和验证记录。

两个 Edge 进程分别从不同路径重新打开已保存的 DAWproject，生成的 WAV 字节完全一致。44.1 kHz 的 88,200 帧单声道 PCM16 全部匹配已审核窗口。29 项参考测试全部通过。

接收方宿主的 PCM 比较器支持指定窗口报告的 SHA-256。即使嵌入的 PCM 及其哈希同时被替换，它也会在打开音频前拒绝该报告。同一报告通过了独立 DAW 的 48 kHz 保存输出和 Web 接收方的 44.1 kHz 输出核验。

SDK 1.1.23 候选版包含外部素材恢复、乐谱编辑和 CLAP 侧链播放验证。规范保持 6.0.0，兼容性检查覆盖 SDK 1.0 的九项稳定操作和现有 ABI。

分发 CI 检出过时链接后，重新生成了 JavaScript 和 TypeScript 归档 API 参考，并更新了四种语言中指向 OSTFP 交接示例行的链接。将九个生成的调试符号文件复制到 E 盘，核对 SHA-256 后删除 C 盘上的重复副本，释放 76,001,280 字节。

Ubuntu 分发任务通过了两项素材的本地恢复测试。后续试听交接测试仍要求旧版诊断结构，因此更新为将新增字段与未提供本地素材时的初始评估比较。分发验证现在要求三个运行环境的归档标识、素材标识和各项操作判定一致。

可分发的 Package C 验收测试现在支持核验迁移到其他目录的必需音频文件和预设。在 Windows 上从源码树外重放后，归档和乐谱标识保持不变，依赖素材的操作从被阻止转为需要单独检查。分发 CI 已加入同一项测试。

当本地恢复文件无法读取时，Package C 参考宿主现在也会返回归档标识、乐谱概要和各项操作判定。Windows 上的 C、Python 和 JavaScript 对第一个或第二个文件缺失以及文件超限的情况结果一致。若归档哈希有变化，则在读取素材之前拒绝恢复。

若指定文件缺失或超过容量上限，Python 和 JavaScript 参考宿主会返回素材 ID、输入位置、归档标识和各项操作判定。使用已发布的 SDK 1.1.22 验证，两种宿主均保留乐谱概要，并在收到正确文件后恢复读取同一份 OSTFP。

侧链核验器可直接读取同一次录制的 Windows 内核原始事件。它核验进程、QPC 频率及录制范围，并自动选择回调和阳性对照线程。本机 WPR 拒绝启动采集（0x80070005）。原始事件转换已通过测试数据验证。独立宿主持续播放的实际采集仍待验证。

侧链播放示例可将 Windows 内核等待与文件读取关联到已与 PCM 核验的回调区间。它排除所选回调外的事件，并拒绝事件丢失、线程覆盖不足以及仅含标记的记录。独立宿主持续播放的内核采集仍待验证。

将 Windows 独立等待观察与八秒侧链播放进行比对。等待对照成功，但 185 个样本中没有一个可归属到回调线程的回调区间。该结果无法确认回调是否等待。PCM 在停止后达到上限时，完整播放窗口仍可核验。播放区间不完整和来自不同进程的样本均被拒绝。

独立 DAW 在另一进程重新打开后，以 48 kHz 连续播放八秒，重现了全部八次阈值切换和 384,000 帧立体声 PCM。每次 750 个回调均未超过块周期。回调线程的 Debug CRT 分配和释放为零，进程范围内分别记录到 19 和 45 次其他 I/O。未测量逐线程 I/O 和等待。

保留的 96 kHz 宿主比对将五份回调记录和四份 Float32 混音汇集在一个 ZIP 中。从另一目录复核了事件位置和 PCM，无需加载原宿主或插件。复核拒绝了不匹配的摘要、额外成员以及对 PCM 或测量记录的更改。

第二个 DAW 接收了 96 kHz 素材和 dBFS 阈值，保存后在另一进程重新打开时仍能保留。它的 1024 帧离线回调与第一个宿主的 144 帧回调均在第 21120 帧送达变化，比较的 14,400 帧全部一致。第二个 DAW 在静音设备上以 512 帧回调实时播放，也复现了相同的 PCM。

同一阈值和释放测试在独立 DAW 的 44.1 和 96 kHz 离线导出中运行。在每种采样率下，另一进程重新打开保存的会话后，220 ms 的事件位置和回调 PCM 均一致。各次导出的 Float32 WAV 对应区间也与回调一致。音频设备播放仍为 48 kHz，其跟踪记录无法作为其他采样率的证据。

独立 DAW 在 48 kHz 下于第 10560 帧送达阈值阶跃，即 144 帧回调块内的偏移 48。在另一进程重新打开保存的工程后，事件位置和全部 7200 帧 PCM 得以重现。检测输入在第 11040 帧静音，解析包络最大误差约为 1.49e-8。验证器分别拒绝了延迟一帧的事件和被改动的 PCM。

Windows x64 的 CLAP 参考宿主在 44.1、48 和 96 kHz 下验证了 20 ms 的阈值变化和 30 ms 的检测输入关闭。各采样率下，单次回调与不等长回调逐字节一致，与包络解析解的最大误差约为 1.42e-8。另一次 Debug 测试检测到阳性对照，各采样率的 512 次回调内均未观察到 CRT 分配、释放或同步 I/O。

已发布的 SDK 1.1.22 Windows x64 C ABI 验证了 44.1、48 和 96 kHz 的侧链压缩。10 ms 起音和 20 ms 释放按各采样率换算为帧。分块时，20 ms 的曲线切换恰在块起点。每种采样率下不同分块的 PCM 字节完全一致，且全部帧都符合包络解析解的容差。

Windows x64 的 Web Audio 将同一素材离线转换为 44.1 kHz，片段末尾向下取整至 [11025,38587)，且无尾音。其边界和全部 88,200 个 PCM 帧已单独核验，DAW 的末尾向上取整并带有 41 帧尾音。

验证了接收端 44.1 kHz 导出。48 kHz 区间 [12000,42000) 经末尾向上取整映射为 [11025,38588)。未声明尾音时在第 38588 帧拒绝。提供单独导出的 41 帧尾音后，完整的 88,200 帧 PCM 一致。

在独立接收宿主中载入保留 WAV，并将 48 kHz 的 96,000 帧渲染与 JavaScript 检查点区间逐字节比较。修改静音区域的一个采样后，返回了不匹配的绝对帧。

Python 试听读取器改为使用只读 SQLite。对比了 Python 与 JavaScript 在路径缺失、无关 SQLite、非 SQLite 数据、试听记录缺失和无效 UTF-8 时的诊断。未创建文件，源字节保持一致。

JavaScript 参考读取器可从已保存的试听结果返回绝对帧区间的 PCM16。撤销前后，片段边界、静音区间和零帧区间均与 Python 结果逐字节一致。

SDK 1.1.22 已正式发布。重新下载的 10 个公开文件与已验证的候选版本一致。 [正式版本](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.22) · [分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50003029927) · [发布记录](../../../releases/receipts/SDK-1.1.22.json) · [外部素材验收证据](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.22/OSTFP-external-asset-acceptance.json) · [离线预设恢复素材](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.22/OSTFP-offline-preset-acceptance.zip) · [跨宿主原生状态恢复素材](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.22/OSTFP-cross-host-native-recall.zip)

Python 与 JavaScript 的已保存 PCM16 采样率、帧数及 SHA-256 一致。将帧范围延长一帧后重新计算路径哈希，两者仍拒绝该配置，并保留 SQLite 和 WAV 字节。

已准备 SDK 1.1.22 分发候选版本，保留 OSTF 6.0.0。候选提交通过三平台检查后将核验分发文件。

JavaScript 参考读取器通过原检查点 SHA-256 识别出具有相同修订号、素材和 WAV 的重新打包 OSTFP。它在打开外部文件前拒绝替换，并保留了两个保存结果和 WAV。

通过 C ABI、Python 和 JavaScript 比对了同一 OSTFP 的五种双素材恢复情况。部分恢复保留原始字节，并继续阻止试听和离线渲染。两项均恢复后，两种操作分别进入自己的核验流程。

Windows 和 Linux 分发任务发现 TypeScript 公共 API 索引中的声明行号过时。已重新生成索引，并更新全部四种语言中的声明链接。

使用同一 OSTFP 和预设，在撤销前后重新打开 Python 试听检查点，与 C ABI 1 的开封诊断进行比对。必需素材缺失、不匹配以及恢复后的试听判定一致，已保存的 WAV 得以保留。

通过只读 SQLite 在 JavaScript 中重新核验了 Python 保存的试听检查点。比较了正确、缺失、不匹配的预设、过期修订和撤销后重新打开的情况。核验保留了 SQLite 和已保存 WAV 的字节。

删除了四个可重新生成的 CLAP 测试调试符号文件，在 C 盘释放了 36,986,880 字节。核验在 E 盘进行。

SQLite 试听检查点现在保存打开时核验的外部素材标识。重新打开和撤销后可再次核验同一素材；缺失或不匹配时，试听选择、PCM 和工程修订号保持一致。

JavaScript 在写入经 Python 审核的保留音频或原生状态前，会用 SDK 重新核验同一 OSTFP 和素材。必需预设缺失或不匹配时返回 Manifest 中的位置。成功保存的 WAV 字节与原有的交付评估保持一致。

C、Python 和 JavaScript 现在报告已核验外部素材的 ID、Manifest 位置、摘要及字节数。Windows 上用同一个 OSTFP 核对了预设缺失、不匹配、恢复、原始归档过期和损坏的情况。恢复后仍按操作分别判断。

已将不依赖 DAW 的验收测试加入分发 CI。测试区分必需预设缺失和不匹配，检查提供正确字节后的恢复，拒绝移动后的片段，并核对撤销后保存的新关联记录与 PCM。

在 REAPER 7.86 中导入从同一 DAWproject 提取的 WAV，分别保存移动后和撤销后的工程，并在独立进程中重新打开。移动后的存档被拒绝，撤销后 48 kHz 的 96,000 帧单声道 PCM 与初次导出完全一致。接收端也核对实际导入 WAV 的 SHA-256。

在 Transit 中将片段从第 12,000 帧移到第 24,000 帧并保存后，接收端拒绝了该存档。仅恢复声明的位置时，混音核验仍在第 12,005 帧失败。撤销并重新保存后，48 kHz 的 96,000 帧立体声全部一致，关联记录也在独立进程中通过核验。

在 Transit 0.7.6 中添加空 MIDI 轨道、另存工程，并在独立进程中重新打开。新轨道得以保留，48 kHz 的 96,000 帧立体声 PCM 和片段位置一致。新关联记录需要旧工程和旧关联记录，并拒绝不匹配的上一个工程。

接收端重新核验前后两份原生工程和先前的关联记录，再写入替换后的关联。已用两份真实 DAW 的归档记录验证交接，并拒绝来自其他存档的关联记录及原始归档不同的情况。

DAWproject 接收端在独立文件中保存原始 OSTFP 与原生工程的关联，供新进程复核。测试确认会拒绝使用未核验的来源保存记录、覆盖现有记录或将记录用于其他 DAW 工程存档。

DAWproject 交付记录现在标识原始 OSTFP 的乐谱、制作文档、DSP、输入、设置及保留的 WAV。已在 Windows 上重新核对两份实际 DAW 的保存记录，确认工程与 PCM 的字节保持一致，并拒绝了不匹配的 DSP。

OSTFP 预览与交付示例现共用保存失败诊断。在 Windows 上可明确指定 Python，以免覆盖的方式发布到 exFAT。已检查 NTFS 的链接路径及 exFAT 的发布、拒绝和并发保存。

参考宿主随留存音频的播放选择保存原始 OSTFP、已批准媒体、DSP 与设置标识。重新打开时会拒绝具有相同 PCM 的另一份归档。已验证旧检查点仍可播放。

如果缺少设备状态字节，OSTF Tools 参考宿主会在写入前拒绝 Apply、Undo 和重新加载。Undo 或回滚完成后会复查所有已采集的设备，识别不完整的恢复。

验证器可将 DAW 的回调 JSON 和 PCM 直接与已审查的 OSTFP 对照。两个宿主的三次 48 kHz 回放具有相同插入 PCM。已拒绝修改的 PCM 及早先运行的录制，并通过人工事件验证了自动 QPC 区间。

共用录制流程通过了 GitHub Actions 上的 Windows 对照测试。真实 DAW 在 48 kHz、256 帧下记录了 211 次回调及两项 QPC 对照。插入 PCM 与以前的验证结果一致。仍未获得该次 DAW 运行的内核事件。 [Windows 内核回调证据](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49971580154)

将 Windows 内核归属绑定到已固定散列的原生增益回放报告及原始 OSTFP。两个独立 DAW 保留的四次 48 kHz 回放具有相同的已验证插入 PCM。人工事件测试区分回调等待和后台读取，并拒绝过期报告、覆盖不全和外部进程线程。

Windows 对照试验通过，共记录 5,913 条原生内核事件且无丢失。回调线程与另一线程的等待和读取得以区分，保留的 JSON 可用公共校验器重放。实际 DAW 的回调归属仍待测试。

新增 Windows 验收任务，将独立采集的内核等待和读取与对照及回调时间窗进行比较。托管环境验证待完成。

新增 Windows 原始 ETL 解码和限定线程选择，再进行回调归属分析。MSVC 从公开 QPC ETL 解码了 1,342 条线程生命周期记录，拒绝了不完整的跟踪，37 项 Python 检查通过。Windows 拒绝此账户进行实时系统采集。

SDK 1.1.21 已正式发布。重新下载的 10 个公开文件与已验证的候选版本一致。 [正式版本](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.21) · [分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49956295107) · [发布记录](../../../releases/receipts/SDK-1.1.21.json) · [外部素材验收证据](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.21/OSTFP-external-asset-acceptance.json) · [离线预设恢复素材](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.21/OSTFP-offline-preset-acceptance.zip) · [跨宿主原生状态恢复素材](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.21/OSTFP-cross-host-native-recall.zip)

SDK 1.1.21 候选版本包含两个独立宿主的重新打开与离线 PCM 对比、Windows 等待诊断和独立 Portable DSP 效果。发行 CI 将在三个平台对确切提交验证与 SDK 1.1.20 的兼容性。

第二个独立 DAW 保存并重新打开了恢复必需预设的同一编辑后 OSTFP，在 48 kHz 下进行核对。30,000 个增益值和自动化后的状态一致。每个宿主重开前后的 PCM 字节完全一致。比较全部 42,128 帧的 PCM24 和 Float32 输出，最大差异为一个 PCM24 码。检查拒绝重复使用同一宿主，以及修改预设、增益或波形的输入。

独立 DAW 对编辑后的 OSTFP 恢复原生路径并离线渲染 48 kHz 音频。初次载入状态与批准的字节一致。在新进程重新打开后，30,000 个增益值、自动化后的状态和立体声 PCM24 一致。两次渲染与参考值的最大差异均为一个 PCM24 码。验证拒绝了旧保留 WAV、错误预设以及被修改的状态和 PCM。旧记录的重放也通过。

OSTFP 接收示例现在独立评估原生状态准备和保留 WAV 比对。恢复必需预设后，会按更新的增益计划准备原生状态，同时拒绝旧的保留 WAV。47 项回归用例分批通过，其中 JavaScript 发布在 NTFS 上验证，原生恢复由重新构建的 CLAP 参考宿主验证。仍需在独立 DAW 中检查状态加载和播放。

已添加将 Windows 已解码内核事件转换为回调核对区间的处理。读取归属发起线程，等待结束于线程变为就绪时。检查会拒绝事件丢失、未配对事件、ID 重用和回调覆盖不完整。35 项回归测试全部通过。实际 DAW 内核 ETL 的获取和解码仍待验证。

Windows 测试进程记录了等待和文件读取的 ETW 事件，并用原始 QPC 时间戳进行核对。重放匹配到回调内的一次等待和一次读取，以及另一线程上的一次并发读取。事件和缓冲区均无丢失。MSVC 将警告视为错误的构建和 32 项回归测试全部通过。实际 DAW 的内核事件验证仍待完成。

Windows 独立观察器现在可以指定单个线程。使用 MSVC 将警告视为错误完成构建，检测到受控等待，确认原有的进程范围采样仍然可用，并拒绝了其他进程和已退出的线程。30 项回归测试全部通过。保留的实机记录中，初次播放和重新打开时，针对回调线程的查询分别耗时 41.2 ms 和 38.4 ms，最长回调分别为 133.1 µs 和 155.2 µs。下一步将单独评估适用于短回调的事件观测。

Windows 独立等待报告现在给出查询无法归属到回调的原因。保留素材包含 89 个回调和 44 次查询，其中 43 次来自其他线程，1 次在播放范围之外。29 项时钟和等待观测回归测试全部通过。下一次实机测试将把独立采样集中在宿主回调线程上。

SDK 1.1.20 已正式发布。重新下载的 9 个公开文件与已验证的候选版本一致。 [正式版本](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.20) · [分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49936672818) · [发布记录](../../../releases/receipts/SDK-1.1.20.json) · [外部素材验收证据](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.20/OSTFP-external-asset-acceptance.json) · [离线预设恢复素材](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.20/OSTFP-offline-preset-acceptance.zip)

SDK 1.1.20 的首次候选检查因记录版本不同而拒绝了 1.1.19 的侧链录制。复验现保留原始记录版本，并对兼容记录校验归档、预设、素材及 PCM。已发布的 CLAP 和 VST3 素材在隔离安装的 1.1.20 wheel 中复验通过。

已准备 SDK 1.1.20。两种本地软件包在隔离环境中均报告了候选版号。安装后的 wheel 通过七项接收器回归测试。macOS 原生 AU 恢复测试也通过。发布需核对该候选提交在三个操作系统上的分发和兼容性结果。

新增了必需外部 AU 预设的验收测试。在 Windows 上根据保留的 macOS 录制重建了五组参考输入。缺少或不匹配的预设会报告资源 ID 和 Manifest 位置。授权后，44.1 kHz 和 48 kHz 的计算 PCM 均匹配，未授权重放会被拒绝。macOS CI 将验证原生 AU 状态回读和 PCM。CLAP 恢复及修正后的 API 检查已在三个系统通过。

在[分发 CI 49929734176](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49929734176)中，Linux、macOS 和 Windows 的参考宿主均成功恢复预设并重新渲染同一份在 Linux 生成的 OSTFP。该运行保留了原始素材和三份报告。[运行 49931019004](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49931019004)包含 Python API 参考链接修复。已从 E 盘删除 76,506,647 字节的临时 API 索引归档和副本。

三平台分发流程中的 Linux 恢复测试通过。分发检查因现有 Python API 示例指向旧行号而停止。重新生成参考资料后只改动了该链接，生成检查通过。

新增了必需 CLAP 预设的 OSTFP 跨平台重放。Windows x64 上的 SDK 1.1.19 拒绝了缺失和不匹配的预设以及过期的归档标识。显式授权后，按 256 和 509 帧分块输出的 48,000 帧均与参考逐字节一致，且原始归档保持不变。CI 将在 Linux 生成的 OSTFP 传到 macOS 和 Windows 复验。

CLAP 恢复验证器现可区分音频回调线程事件、同一宿主的其他线程在同一时段的事件，以及其他进程的事件。16 项回归测试通过。启用按进程筛选的 Windows 文件事件时返回访问被拒绝（5）。专用会话已停止，E 盘上 65,536 字节的临时 ETL 已删除。校准后的事件捕获仍需允许访问该提供程序的 Windows 环境。

恢复 CLAP 预设后，WASAPI 播放使用了独立的 Windows 等待链采样器。首次和重开后的 PCM 对比及互斥锁校准均通过。48 次和 50 次查询均未按线程和完整时段匹配各自选中的 101 次回调。重放现可将独立事件或等待采样与 PCM 区间关联。下一步捕获经校准的调度和文件 I/O 事件。

第二个 Windows x64 宿主在首次和重新打开后，回调及 WASAPI 进程输出均与全部 48,000 帧参考一致。数字端点在观测音量下的最大误差为 1.93 × 10⁻⁹。验证器记录 QPC 的两端，并拒绝了四种更改后的输入，包括修改单个声道。下一步用独立等待证据对照 I/O 与回调区间。

使用 SDK 1.1.19 恢复必需的 CLAP 预设后，Windows x64 WASAPI 宿主的 48 kHz 连续 48,000 帧与参考一致。334 次调用最长 305.1 µs，低于 3 ms 块时长。校准后的调试 CRT 未观察到分配或释放。宿主进程记录了一次写入和一次其他 I/O，来源与阻塞未知。四个语言版本已加入复验命令，下一步验证第二个宿主。

<a id="外部プリセットの復旧をvst3の参照ホストと独立dawで確認"></a>
## 在 VST3 参考宿主和独立 DAW 中验证外部预设恢复

Windows x64 的 VST3 参考宿主在两个进程中用立体声主输入和单声道检测器恢复了保存状态。辅助总线与 2,400 帧 PCM 相同。独立 DAW 采用单声道主输入和检测器，在启用、断开、撤销和新进程重新打开阶段，左侧信号和右侧静音均与参考一致。两份材料分别接受验证，并要求重新授权本地预设。Windows 通过了 18 项侧链测试。

<a id="独立dawで外部プリセットを復旧しサイドチェーンを再読込"></a>
## 在独立 DAW 中恢复外部预设并重新打开侧链

独立 Windows x64 DAW 恢复了非默认预设，并验证了连接、断开、撤销和在新进程中重新打开。各阶段的 2,400 帧 48 kHz 立体声 PCM 与参考一致，WAV 容器哈希不同。ZIP 使用可移植路径。在另一个目录中复验时，无授权会拒绝预设，重新授权后录制结果匹配。

<a id="外部ホストのサイドチェーン受け渡し記録からプリセットを再照合"></a>
## 根据外部宿主的侧链准备回执重新核对预设

外部宿主的准备回执记录了预设和设备标识。复验时需要再次明确授权本地文件。Windows 的 23 项测试通过。根据准备 CLI 计算的参考 PCM 与此前实际 CLAP 宿主测得的四帧一致。缺少授权、ID 不同、字节变化以及回执或保存状态被修改时均被拒绝。尚未在独立 DAW 中进行新的录制。

<a id="外部プリセットを照合して保存済みサイドチェーンを試聴"></a>
## 核对外部预设后试听已保存的侧链

参考宿主先核对 OSTFP 标识，再将指定的本地预设与设备绑定状态比较。Windows 通过七项回归测试。实际 CLAP 宿主在预设缺失时拒绝试听。恢复后，块长为 1 和 3 时，保存状态与四帧立体声 PCM 均与参考一致。过期的归档标识会在读取预设前停止，两个文件的字节均保持原样。采用指南已更新四种语言。

<a id="clap参照ホストでリージョン選択の失敗位置を報告"></a>
## CLAP 参考宿主定位区段选择失败

当区段 ID 与保存的音频区段不匹配时，接收端会指出 Production 成员和请求的 ID。若缺少 Production 文档，则指出 Manifest 的文档列表。接收端会保留已核对的 OSTFP，并在加载设备前停止。在 Windows 上安装 SDK 1.1.19 后通过了三项测试，覆盖区段缺失诊断、外部预设恢复以及实际 CLAP 排序和处理。移动 Production 成员的测试材料验证了路径。采用指南已更新四种语言。此更改与已固定的候选版本分开。

<a id="sdk-1119の公開候補を準備"></a>
## 准备 SDK 1.1.19 候选版

SDK 1.1.19 已正式发布。重新下载的 8 个公开文件与已验证的候选版本一致。 [正式版本](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.19) · [分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49907170452) · [发布记录](../../../releases/receipts/SDK-1.1.19.json) · [外部素材验收证据](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.19/OSTFP-external-asset-acceptance.json)

SDK 1.1.19 候选版汇总了保存状态与保留音频交付、CLAP 保存顺序、外部预设恢复及极小信号压缩优化。发布需确认与 SDK 1.0.0 和正式版 SDK 1.1.18 的兼容性，以及候选提交在三种环境的分发结果。

<a id="サイドチェイン圧縮器の極小信号域の計算を削減"></a>
## 减少极小侧链信号的重复增益计算

对低于现有检测下限的信号复用块内压缩增益，并在曲线事件后重新计算。Windows x64 上运行了 16 项 CTest 及 C ABI 的 Python 和 WAV 检查。44.1 kHz、8,191 帧立体声素材在优化前后的 CLAP、Python、JavaScript 和 C ABI 上生成的 PCM 字节一致。次正规数输入的中位时间在 48 kHz、256 帧时从 13.9 降到 6.2 微秒，在 44.1 kHz、64 帧时从 3.6–3.7 降到 1.6 微秒。两种配置仍有块超过处理周期。本地独立 CLAP 验证器通过 32 项，包括此前出现警告的项目。

<a id="外部プリセットを補って複数デバイスの処理可否を再判定"></a>
## 提供外部预设后重新检查多设备链

使用同一 OSTFP 时，接收端拒绝缺少所需预设、哈希不一致及匹配到其他实例的情况。提供正确文件后，预设与目标设备保存状态一致。Windows x64 的 CLAP 参考宿主按照保存顺序处理后，与此前独立 DAW 采集的 48 kHz 下 30,000 帧立体声 PCM 一致。归档增加了预设声明，沿用原有采集。

<a id="同種のclapを複数並べたときの保存順と状態を照合"></a>
## 核对多个同类 CLAP 效果器的状态与顺序

在 Windows x64 上，两个活动的 CLAP 增益插槽分别恢复不同的保存状态并按顺序处理输入，跳过了旁通插槽。独立 DAW 按相同顺序处理时，在 48 kHz 下 30,000 帧的立体声 PCM 与参考结果一致。反序导出首次在第 12,002 帧的左通道出现差异。验收测试还确认，第二个状态被拒绝时会给出保存的设备和状态位置，并且不会报告完整的 PCM。

<a id="独立dawで保存再オープンしたゲイン処理を照合"></a>
## 在独立 DAW 中验证保存并重新打开后的原生增益

Windows x64 上的独立 DAW 使用同一 OSTFP 的保存状态，并从输入 WAV 的第 11 帧裁切。首次以 48 kHz 导出，随后保存项目并在另一进程中重新打开后再次导出。两次导出在第 12,000 至 41,999 帧的立体声 PCM 均与参考输出一致，42,128 帧内的其余区间均为静音。负例在起点前的右声道插入一个样本，并验证了报告的位置。

<a id="状態復元とネイティブのオフライン信号処理を個別に確認"></a>
## 分别验证原生状态恢复与离线信号处理

重新编译 Windows x64 的 CLAP 参考宿主，从已审查 WAV 的输入帧 11 开始，在 48 kHz 下分别以 127 帧和 256 帧的块处理 30,000 帧。两条输出通道均与保存的增益参考值一致。线性自动化示例恢复了状态，同时报告离线比较超出范围。测试还确认了状态被拒绝后可以交付保留的 WAV，并重新生成了上一次 CI 标记过期的 Python API 参考位置。

<a id="実clapの状態復元結果で代替音声を選択"></a>
## 根据实际 CLAP 恢复结果选择保留音频

在 Windows x64 上编译了 Portable DSP 和 CLAP 参考宿主。增益效果器接受了一种状态并拒绝了另一种状态。只有拒绝才生成新记录，并在保留 OSTFP 的同时核对已审查的 WAV。宿主启动失败时不生成记录，已有记录也得到保留。测试覆盖状态恢复。

<a id="検出はできても復元できないエフェクトの代替音声"></a>
## 已发现的效果器无法恢复时使用保留音频

Windows 上的三项相关测试验证了 Python 可根据宿主记录的状态恢复失败准备替代 WAV，JavaScript 可确认相同的审批摘要和 WAV 字节。过期的失败记录会阻止两条路径。审批后记录发生变化时，JavaScript 也不创建输出。失败记录由测试素材提供，这次测试未加载实际插件。

<a id="必須プリセット復旧後に代替音声とネイティブ状態を個別に判定"></a>
## 恢复必需预设后分别判断保留音频与原生状态交付

接收示例增加了逐路径判断。Windows 的三项测试确认了缺少所需预设时两路均被拒绝、恢复后可交付替代 WAV、清单和映射匹配时可交付原生状态，以及原生自动化映射缺失仅影响该路径。使用替代音频的审批摘要确认交付时，OSTFP 和已有输入保持不变。
