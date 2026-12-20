<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-036.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-036.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-036.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-036.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../PROGRESS.md)


[Vista previa de detección de pentagramas 0.1.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[Todos los registros](PROGRESS.md) · 3501–3600

> Se conserva el registro original de mediciones. Los enlaces llevan a los procedimientos y condiciones de prueba en cada idioma.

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



Las sugerencias de silencios de varios compases respetan los límites guardados. En Windows cada SDK superó 39 pruebas de notación y reprodujo el ejemplo de seis compases.

Se comprobaron ocho archivos con OSTF 6.0.0 publicado y D6-113 en desarrollo. Al reabrirlos con el SDK publicado 1.1.25 y la versión de desarrollo se conservaron dos voces, ocho compases, el cambio de compás y los ataques tras la repetición. La versión de desarrollo conserva los grupos antiguos y permite migrarlos explícitamente y diagnosticar la pérdida visual.

Los silencios de varios compases ahora usan un intervalo estándar. Ambos SDK leyeron la extensión anterior y generaron partituras migradas idénticas.

Ambos SDK agruparon cuatro compases de silencio entre dos notas y recuperaron los bytes originales de los seis compases.

Ambos SDK dividieron la voz inferior de un compás de 6/8 en dos silencios de negra con puntillo sin modificar la reproducción.

Ambos SDK dividieron una redonda en cuatro negras ligadas con un solo ataque y recuperaron los bytes originales al quitar las divisiones.

Ambos SDK marcaron la segunda y la tercera nota ligadas de un tresillo a un tercio y dos tercios de negra, con un solo ataque en la reproducción.

Ambos SDK mantuvieron un solo fa sostenido durante tres compases y añadieron signos de cortesía entre paréntesis y corchetes al inicio de los dos últimos.

Ambos SDK añadieron tres alteraciones de cortesía y recuperaron los bytes originales al quitarlas.

Ambos SDK añadieron un sostenido al segundo adorno antes de Sol4 y conservaron las siete notas de reproducción.

Ambos SDK reprodujeron los mismos bytes con cuatro adornos y siete notas de reproducción intactas.

Ambos SDK añadieron dos ligaduras de expresión y cuatro símbolos al estudio de siete notas. Al quitarlos se recuperaron los bytes originales con los reguladores.

Ambos SDK reprodujeron seis marcas y dos reguladores en siete notas. Al quitarlos se recuperaron los bytes originales.

Ambos SDK leyeron los compases 1, 2, 3, 4, 5, 2, 3, 6 en una partitura de seis compases con D.S. al Coda. Quitar el salto recuperó los bytes originales.

Ambos SDK leyeron seis ataques de cinco notas escritas en el orden 1, 2, 3, 2, 4, 5. Quitar las repeticiones restauró los bytes originales.

Ambos SDK combinaron una anacrusa de 480 ticks y un compás final de 720 ticks en 5/8. Al restaurar el final se recuperaron los bytes originales.

Ambos SDK reprodujeron una anacrusa de dos corcheas seguida de 2+3 y 3+2+2 en 3360 ticks.

Ambos SDK reprodujeron 41 corcheas y 16 grupos de barras en cinco tipos de compás y 9840 ticks.

Ambos SDK dividieron cuatro semicorcheas en dos pares. Tras abrir el archivo, reagrupar automáticamente y repetir la división, se recuperaron los bytes originales de la partitura.

Ambos SDK alternaron entre sonido real, si bemol y mi bemol. Las siete notas de reproducción no cambiaron y se recuperaron los bytes originales de la parte en si bemol.

Ambos SDK cambiaron un do sostenido ligado por un re bemol al cambiar la armadura. Las nueve notas de reproducción permanecieron idénticas.

El tresillo y el quintillo del estudio de piano coinciden en el tick 480. Al llenar y restablecer el silencio se recuperaron los bytes originales.

Ambos SDK reprodujeron los datos de un estudio de piano con puntillos, diez notas y tres ligaduras de prolongación. Cambiar entre puntillos y ligaduras conservó las notas de reproducción.

Ambos SDK pasaron el do central ligado al pentagrama superior sin alterar las 12 notas de reproducción. Al repetir la edición se obtuvieron los mismos bytes.

Ambos SDK reabrieron un OSTFP a dos voces y cambiaron una nota sostenida de la voz inferior sin modificar las siete notas superiores.

Ambos SDK guardaron la misma tríada a través de una barra de compás, ligaron cada nota, cambiaron la tercera y reabrieron un OSTFP nuevo. Por defecto se siguen rechazando los solapamientos.

Se publicó SDK 1.1.17. Los siete archivos públicos descargados coinciden con el candidato verificado. [Versión oficial](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.17) · [Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49853159393) · [Registro de publicación](../../../releases/receipts/SDK-1.1.17.json)

Los diagnósticos de apertura distinguen los ID externos repetidos de las colisiones con ID de recursos incluidos. En Windows, C, Python y JavaScript coincidieron en la causa, el objetivo y la ubicación y verificaron la preservación del OSTFP y de la partitura.

La prueba de aceptación incluye cinco diagnósticos simultáneos de recursos externos en un OSTFP. En Windows coincidieron las causas, los ID y las ubicaciones en tres entornos. Se rechazó el hash anterior, se reabrió el archivo corregido y se conservaron los bytes exactos de la partitura.

La comprobación de apertura identifica el ID del recurso externo y el campo del manifiesto si authorizationRequired falta, es falso o es numérico. En Windows coincidieron tres declaraciones inválidas y cuatro estados de recuperación previos en C, Python y JavaScript. El cambio se prepara aparte de SDK 1.1.17 para su verificación en tres plataformas después de la integración.

El candidato SDK 1.1.17 incluye los diagnósticos de apertura y las pruebas de recuperación de preajustes opcionales. En el commit de implementación se cotejaron los cuatro estados y 24 casos de Comp guardado en Windows y Ubuntu. La distribución y la compatibilidad del candidato se comprobarán en tres sistemas con SDK 1.1.16 como referencia.

La distribución posterior a la publicación detectó una regresión en los metadatos de error del documento complementario. Se restauró el campo documentId y la comprobación de apertura sigue identificando la región afectada.

La transferencia del preset externo opcional comprueba ausencia, hash discordante, recuperación y retirada en C, Python y JavaScript. Los cuatro casos de Windows pasaron con las mismas identidades de archivo y partitura.

Tras SDK 1.1.16, los diagnósticos de apertura desplazaron los enlaces al código de la API pública. Se regeneraron el índice y las cuatro ediciones de lectura desde la copia completa. La primera prueba nativa en Ubuntu pasó. La distribución se detuvo por enlaces obsoletos y volverá a ejecutarse en el commit corregido.

Se publicó SDK 1.1.16. Los siete archivos públicos descargados coinciden con el candidato verificado. [Versión oficial](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.16) · [Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49821492190) · [Registro de publicación](../../../releases/receipts/SDK-1.1.16.json)

En la repetición en Windows, las tres interfaces bloquearon la edición y el renderizado en los dos casos de silencio incorrecto. El cliente C conservó la vista general de la partitura verificada y el archivo OSTFP original.

La prueba de transferencia en Windows pasó 24 casos de render conservado. C, Python y JavaScript coincidieron en la ubicación y la causa de los dos campos de silencio incorrectos.

La transferencia con Package C en Windows pasó 24 casos de render conservado. La ausencia del campo de silencio y el uso de una cadena en lugar de un booleano identifican el campo de Production y conservan el archivo original. La validación integrada queda pendiente.

La comprobación de CI del Comp guardado compara la lista de candidatos, la disponibilidad de preescucha, la conservación del original y la ubicación del diagnóstico en ocho casos. Aceptó el informe medido de Windows y rechazó 30 controles con campos de diagnóstico alterados. Los resultados de los tres sistemas se registrarán después de integrar el cambio en develop.

La compilación con MSVC en Windows y el cliente C sin cambios pasaron 22 casos de renderizado conservado. Un canal incompatible señala la referencia del Comp. Un indicador de silencio incompatible con la selección guardada señala el campo de la región. Ambos diagnósticos conservan el archivo original. STATUS.json registra la evidencia y el paso de integración.

La comprobación de apertura distingue las regiones ausentes, los Comps activos ausentes y los canales que no pueden alojar un grupo de tomas cuando omite candidatos de render conservados. Las pruebas de recuperación en Windows con C, Python y JavaScript cubrieron 20 casos y la conservación del archivo original.

El host de referencia puede exportar nuevos archivos OSTFP y WAV en exFAT de Windows. Se verificaron la reapertura, la publicación concurrente exclusiva, la conservación de archivos existentes y la limpieza temporal. El ejemplo WAV usa el lector Python seleccionado explícitamente para publicar el archivo.

La comprobación de apertura ahora informa de la pertenencia duplicada a Take o Comp guardados al omitir los candidatos de render conservados. La prueba en Windows con el cliente C sin cambios verificó la ubicación de la referencia duplicada, el ID de región y la conservación exacta del archivo.
El SDK 1.1.16 candidato pasó la prueba nativa de macOS. Al reunir los tres sistemas, cuatro hashes de los archivos de prueba diferían porque un miembro ZIP añadido heredaba la hora y la plataforma de creación del equipo. Se fijaron los metadatos de la prueba para verificar el commit candidato actualizado.

Se preparó SDK 1.1.16 como versión candidata. Los paquetes publicados de 1.1.15 son la referencia inmediata de compatibilidad para la distribución y la aceptación en los tres sistemas.

La comparación con los paquetes públicos de SDK 1.1.15 abarcó 592 firmas de llamada de Python y el guardado y la recuperación de puntos de control entre la versión publicada y la de desarrollo. Se añadieron las traducciones de la API Score que faltaban y se regeneraron las cuatro ediciones.

El informe de aceptación de tres plataformas ahora comprueba la identidad de las alternativas conservadas para Comps guardados. El verificador aceptó el informe medido en Windows y rechazó siete alteraciones, entre ellas evidencias ausentes, identificadores de región incorrectos, una identidad de archivo repetida y preescucha sin comprobar el decodificador.

GitHub Actions superó en Linux y Windows las pruebas de recuperación de recursos OSTFP y de Comp guardados con una instalación reubicada de Package C SDK. La referencia de API se regeneró a partir de las declaraciones actuales para corregir las referencias desactualizadas detectadas en la distribución. La prueba nativa de macOS estaba en cola.

Package C ABI incluye la salida del Comp activo guardado entre los identificadores de regiones de cada render conservado si la pertenencia al grupo de tomas y el estado de silencio coinciden. En Windows, el cliente C de SDK 1.1.15 sin cambios coincidió con Python y JavaScript para los Comps activos e inactivos y omitió la lista cuando había pertenencia duplicada. El lector de la edición evalúa los segmentos del Comp y los Visit.

El informe de apertura de Package C ABI identifica los candidatos a render conservado para las regiones ordinarias cuando se verifican. En Windows, el cliente C 1.1.15 sin modificar verificó 16 casos. Las identidades coincidieron con Python y JavaScript en los candidatos verificados, y la lista se omitió en casos con grupos de tomas.

La apertura excluye ahora un render conservado que solo hace referencia a un Comp inactivo silenciado. Un Comp activo sigue requiriendo una comprobación de preescucha por separado. En Windows se comparó el cliente C de SDK 1.1.15 con Python y JavaScript en 16 casos, incluidas las salidas de Comp activo e inactivo.

Package C, Python y JavaScript devuelven el mismo motivo de preescucha no disponible cuando un render conservado solo referencia regiones ordinarias silenciadas. El cliente C de Windows de SDK 1.1.15 comprobó con la nueva DLL 14 casos y un control sin silenciar.

La CLI de JavaScript en desarrollo indica cómo elegir un destino escribible compatible con enlaces físicos si falla la publicación por enlace. Las pruebas de Windows cubrieron una salida nueva en exFAT, una entrada ausente y una salida existente en NTFS. Se verificaron el diagnóstico de entrada y el rechazo de sobrescritura.

El convertidor Python de desarrollo puede crear archivos en exFAT en Windows. Las pruebas verificaron el resultado, la conservación del original, el rechazo de la sobrescritura, un solo ganador en guardados simultáneos y la limpieza temporal. El cambio queda fuera del candidato SDK 1.1.15. La CLI de JavaScript sigue requiriendo enlaces físicos.

Los paquetes de CI del SDK 1.1.15 reprodujeron en un entorno Windows x64 aislado las muestras de sidechain CLAP guardadas en Linux, macOS y Windows. Los seis casos a 44,1 kHz y 48 kHz coincidieron en ocho puntos de curva y ocho fotogramas PCM estéreo cada uno. Se rechazó una curva modificada.

Los paquetes de CI del SDK 1.1.15 se instalaron en un entorno aislado de Windows. La CLI de JavaScript no pudo crear el enlace físico para una salida nueva en exFAT. La misma operación funcionó en NTFS. Las cuatro ediciones indican ahora el requisito del destino.

Windows Media Foundation leyó 30.000 fotogramas a 48 kHz del OSTFP revisado con un documento adjunto obligatorio. El PCM coincidió con la evidencia de recepción de Transit. Se rechazaron la identidad modificada del documento y los resúmenes obsoletos, preservando las salidas existentes.

La matriz de adopción registra los SHA-256 del OSTFP y del comprobante revisados y los reutiliza durante la verificación. En Windows x64 se incorporó la captura de Transit a la matriz, que verificó los 48 archivos conservados y reprodujo el resultado de recepción.

La captura de Transit ya se puede verificar con los SHA-256 del OSTFP y del comprobante revisados previamente. Coincidieron el audio guardado, la posición tras Deshacer y reabrir y ambos canales de la mezcla. El resultado identifica la reproducción del OSTFP y del comprobante como base de la verificación.

La ABI 1 de C en Windows x64, Python y JavaScript comprobaron el OSTFP de la transferencia a Transit. Coincidieron en la ubicación del documento adjunto obligatorio, el requisito para la preescucha, el rechazo de una revisión obsoleta y la conservación exacta. La ABI de C requiere una comprobación adicional para leer los documentos. Python y JavaScript permiten una lectura de alcance limitado.

En una prueba independiente en Windows x64, Transit 0.7.6 abrió directamente esta exportación con audio nulo. El clip pasó de los fotogramas [12000, 42000) a [0, 30000). Deshacer restauró su posición y un nuevo proceso reabrió el proyecto guardado. A 48 kHz, el audio mono guardado coincidió exactamente con el PCM de referencia. La exportación estéreo difirió como máximo en 1,12e-8 por canal tras aplicar la ganancia esperada de -3 dB.

La exportación actual con comprobante obligatorio coincide con el WAV, la disposición y el enrutamiento del proyecto usado por dos anfitriones de Windows, salvo el atributo de versión de Application. Se volvieron a verificar las capturas archivadas, entre los fotogramas 12000 y 42000 a 48 kHz.

La conversión DAWproject verifica el comprobante obligatorio y registra que el documento permanece en el origen. Su ZIP coincide byte a byte con la salida anterior y conserva la colocación entre los fotogramas 12000 y 42000 a 48 kHz.

El anfitrión SQLite guardó la revisión del suplemento obligatorio y la selección de audio en la misma revisión. Una conexión nueva comparó 30.000 fotogramas PCM. Deshacer eliminó la selección y su revisión y conservó el original. El anfitrión rechazó aprobaciones ausentes u obsoletas y un preset ausente.

Los anfitriones de referencia Python y JavaScript abrieron el mismo OSTFP con un comprobante obligatorio y coincidieron en WAV, PCM y los límites entre ticks y fotogramas. JavaScript también rechazó un SHA-256 antiguo del archivo, un comprobante distinto, un rol de documento incompatible y una ruta de salida existente.

El anfitrión de referencia reevalúa el audio guardado si el comprobante obligatorio coincide con el revisado por separado y el OSTFP coincide con su SHA-256 revisado. El WAV aprobado coincidió. Se conservaron las salidas existentes ante una autorización antigua, un comprobante cambiado o una solicitud fuera del intervalo.

C, Python y JavaScript ya indican el ID, la ruta ZIP y el campo required del manifiesto para los suplementos y metadatos opacos obligatorios. Se comprobaron documentos opcionales y obligatorios en los tres SDK. El anfitrión de referencia rechazó la escucha cuando no pudo comprobar la semántica y conservó el OSTFP de entrada y el WAV existente.

C, Python y JavaScript coinciden en el ID del recurso, la ruta ZIP y el campo del manifiesto cuando la longitud de un recurso incrustado difiere de sizeBytes. Si también difiere el SHA-256, el informe indica primero la longitud. Se conservan los bytes originales y se puede consultar la vista del score verificado.

C, Python y JavaScript comprobaron por separado discrepancias SHA-256 en el score, un documento adjunto y un recurso del mismo OSTFP. El diagnóstico conserva la ruta ZIP y añade manifestPointer para la declaración en el manifiesto. Los tres conservaron el original y rechazaron la lectura de la edición. La vista del score coincidió cuando sus bytes eran válidos.

CMake ya permite instalar las bibliotecas compartida y estática de HPSS. En Windows x64 con MSVC Release, un proyecto independiente en C localizó la instalación trasladada y reconstruyó PCM con ambas bibliotecas. Quedan por comprobar las instalaciones en Linux y macOS.

Ambos SDK guardaron una melodía de dos compases con bytes idénticos y verificaron la edición y el rechazo de entradas no admitidas.

El ejemplo de Python transpone una nota sostenida. Al subir 300 cents los 300 ms centrales del WAV incluido se midieron 523,28 Hz sin cambios en el PCM exterior.

Se publicó SDK 1.1.15. La distribución y la aceptación nativa pasaron en Windows, Ubuntu y macOS. Los tamaños y SHA-256 de los siete archivos descargados coincidieron. [Versión oficial](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.15) · [Registro de publicación](../../../releases/receipts/SDK-1.1.15.json) · [Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49766046306)

Tras verificar el hash de la partitura integrada, C, Python y JavaScript comprueban su versión y formato. Una versión incompatible señala /version y un formato incompatible señala /format en la partitura. El archivo original se puede conservar byte a byte.

Los hosts de referencia en C, Python y JavaScript coinciden ante paquetes OSTFP no compatibles y declaraciones incompatibles de la partitura. Las ubicaciones son `/packageVersion` y `/score/version`. En ambos casos se puede conservar el archivo original y se bloquean la lectura, la edición y otras operaciones.

Se comprobó el mismo OSTFP en C, Python y JavaScript. Coincidieron los diagnósticos y la conservación del original ante un preset obligatorio ausente, un hash distinto con el mismo tamaño, un archivo sustituido tras la revisión y un ZIP dañado. Tras la recuperación, C exige validar los documentos adjuntos. Python y JavaScript declaran disponible la lectura de la edición.

Package C ABI 1 incorpora una entrada única para verificar el SHA-256 revisado del OSTFP y su apertura. Se verificó en Windows el rechazo antes de analizar el ZIP y el resultado habitual tras una coincidencia. La opción del cliente de referencia usa la llamada de apertura revisada. La aprobación obsoleta se diagnostica antes que un recurso seleccionado ausente. La CI compara ahora los diagnósticos y el estado de conservación en tres entornos. Las evidencias publicadas de la versión anterior siguen siendo verificables.

Se publicó SDK 1.1.14. La distribución y la aceptación nativa pasaron en Windows, Ubuntu y macOS. Los tamaños y SHA-256 de los siete archivos descargados coincidieron. [Versión oficial](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.14) · [Registro de publicación](../../../releases/receipts/SDK-1.1.14.json) · [Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49748253548)

Un DAW independiente en Windows colocó el audio recuperado aprobado. Las capturas del maestro coincidieron al aplicar y al reabrir en un proceso separado. La operación Deshacer nativa dejó la salida dentro de la tolerancia de silencio.

El audio recuperado se lee de la revisión actual del host y se coloca en los relojes de proyecto de 48 y 96 kHz. El PCM coincide con tres tamaños de bloque y la revisión después de Deshacer produce silencio.

El host de referencia SQLite vincula el audio recuperado aprobado a la revisión del proyecto. Guarda en conjunto la selección de reproducción y la operación Deshacer, y rechaza aplicaciones simultáneas o aprobaciones anteriores a Deshacer.

El host de referencia JavaScript comprueba la entrega aprobada por Python y rechaza cambios en los recursos o en los bytes de salida antes de guardar. Crea un destino nuevo y conserva los archivos existentes.

Se añadió un hash de aprobación a la entrega del audio recuperado y del estado nativo. Si el inventario o los recursos autorizados cambian tras evaluar, se conservan el OSTFP y la salida existente. La falta de recursos y la evaluación obsoleta se diagnostican por separado.

Se generalizó la correlación de esperas para SDK 1.1.13. Ninguna de las 44 consultas de un proceso Windows separado quedó íntegramente dentro de los 89 callbacks. Se conservó el diagnóstico sin muestras atribuibles. Windows denegó el permiso de perfilado necesario para registrar eventos independientes del kernel.

Se publicó SDK 1.1.13. La distribución y la aceptación nativa pasaron en Windows, Ubuntu y macOS. Los tamaños y SHA-256 de las seis descargas de GitHub coincidieron con el registro. [Versión oficial](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.13) · [Registro de publicación](../../../releases/receipts/SDK-1.1.13.json) · [Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49734225156)

Se añadieron contadores de recursos calibrados para el mismo audio retenido habilitado durante la reproducción. El replay comparó el PCM de Transit en 88 callbacks de reproducción de 97 registrados. Los contadores de asignación y liberación del CRT de depuración y los de E/S del proceso anfitrión no aumentaron durante la reproducción. El replay rechazó el control sin calibración y detectó la actividad del control positivo.

El segundo DAW también aplicó la recuperación del preset obligatorio durante la reproducción, en procesos separados para restauración, retirada, reapertura y activación tardía. Transit usó su dispositivo silencioso a 48 kHz. Las cuatro pruebas compararon 43 000 cuadros estéreo. En la prueba tardía hubo audio desde el cuadro 18 432 y coincidió con el PCM independiente sin conexión.

Se capturó la salida maestra de un DAW independiente durante la restauración, retirada y reapertura de un preset obligatorio. Cada captura WASAPI a 48 kHz en Windows x64 cubrió 43 000 cuadros estéreo. El PCM no nulo coincidió exactamente en los 30 000 cuadros de destino tras la restauración y reapertura. La retirada se mantuvo dentro del límite de silencio.

El segundo DAW rechazó abrir directamente el mismo OSTFP y conservó la sesión abierta. Aceptó el DAWproject preparado por el SDK como una pista. La exportación en Windows x64 cubrió 43 000 cuadros y coincidió con la panorámica central esperada de -3 dB dentro de unos 1.09e-8.

Se añadió un verificador del PCM maestro para la reproducción tras restaurar un preset obligatorio. El SDK 1.1.12 publicado reprodujo los mismos 30 000 cuadros. Se verificó la repetición con controles sintéticos. Quedan pendientes las capturas en un DAW.

Se publicó SDK 1.1.12. La distribución y la aceptación nativa pasaron en Windows, Ubuntu y macOS. Los tamaños y SHA-256 de las seis descargas de GitHub coincidieron con el registro. [Versión oficial](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.12) · [Registro de publicación](../../../releases/receipts/SDK-1.1.12.json) · [Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49723141801)

El informe de Package C y las capturas guardadas de REAPER y Transit se empaquetaron con el wheel publicado del SDK 1.1.11. La reproducción sin conexión desde otra carpeta verificó 44 archivos y reprodujo los resultados. Se rechazó un cambio de un byte en la evidencia.

El informe de recuperación de Package C se contrastó con capturas guardadas de REAPER 7.86 y Transit 0.7.6 en Windows x64. Ambos colocaron el mismo WAV recuperado entre los fotogramas 12 000 y 42 000, y el PCM de cada aplicación coincidió antes y después de volver a abrir el proyecto.

Package C, Python y JavaScript compararon la selección, retirada y restauración del mismo preset obligatorio para un OSTFP con automatización lineal. En Windows x64, la retirada bloqueó el procesamiento y el WAV recuperado de 30 000 fotogramas coincidió byte a byte.

La aceptación de la distribución vuelve a intentar la misma exportación offline tras retirar un preset obligatorio. En Windows x64, Python y JavaScript con SDK 1.1.11 instalado coincidieron y confirmaron que se conservaron el OSTFP original y el WAV anterior.

La reproducción del WAV conservado incorpora la comprobación previa de Portable DSP. En Windows x64, Python y JavaScript coincidieron en la comprobación y el PCM en cuatro casos con retardo, recorte desde un punto no nulo, preset recuperado con automatización lineal y recursos opcionales. Se rechazó una frecuencia distinta en el grafo y se conservó el WAV existente.

Los anfitriones de referencia de Windows x64 para C ABI, Python y JavaScript recuperaron el preset obligatorio de OSTFP y comprobaron el WAV alternativo. Se rechazó la exportación al retirar el preset o modificar el comentario ZIP. El archivo modificado se rechazó antes de abrir recursos externos. El original y el WAV guardado se conservaron.

Se publicó SDK 1.1.11. La distribución y la aceptación nativa pasaron en Windows, Ubuntu y macOS. Los tamaños y SHA-256 de las cinco descargas de GitHub coincidieron con el registro. [Versión oficial](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.11) · [Registro de publicación](../../../releases/receipts/SDK-1.1.11.json) · [Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49710334866)

Se añadió una consulta a la ABI C de Portable DSP para las entradas de detección y la configuración de bloques del compresor. Identifica los campos rechazados y el espacio auxiliar necesario sin recibir PCM ni un identificador.

Se añadió una comprobación previa sin PCM para el renderizado offline de Portable DSP en serie en Python y JavaScript. Comparte la validación con el renderizador y comprueba los canales y el ID del detector y los límites de recursos.

Se reprodujeron capturas de cadena lateral de dos DAW independientes con el SDK 1.1.10. Python, JavaScript y la ABI C coincidieron en 8191 fotogramas a 44,1 kHz y 131 069 a 48 kHz. La reproducción rechaza versiones distintas del SDK de Python y JavaScript.

Las dos implementaciones publicadas del SDK 1.0.0 devolvieron SDK.INVALID_ARGUMENT con entrada principal estéreo y detección mono. El control con detección estéreo produjo el mismo PCM Float32 en los SDK 1.0.0 y 1.1.10.

Se añadió una prueba de referencia x86-64 que prepara las entradas de la cadena lateral CLAP antes de medir la llamada de procesamiento. Mide muestras normales y subnormales dos veces en orden inverso y verifica el PCM y la restauración del modo de coma flotante.

El aviso de rendimiento de la cadena lateral CLAP en Windows se reprodujo con el mismo binario publicado. El validador independiente emitió el aviso en una de seis pruebas completas y en dos de seis pruebas aisladas. Los rechazos registran los SHA-256 de los binarios y registros, el código de salida y el motivo.

Las API de apertura de OSTFP de Python y JavaScript aceptan el SHA-256 de un archivo revisado. En el control de Windows x64, cambiar solo el comentario ZIP produjo el mismo diagnóstico que Package C. Se conservó el original y se bloqueó la apertura y la inspección de recursos.

Se añadió una prueba de distribución repetible para la referencia de restauración de instrumentos en JavaScript, con capturas sintéticas de dos hosts y seis controles de rechazo. El paquete npm y el wheel publicados pasaron la ejecución local.

Se publicó SDK 1.1.10. La distribución y la aceptación nativa pasaron en Windows, macOS y Ubuntu, y los tamaños y hashes SHA-256 de las cinco descargas de GitHub coincidieron. [Versión oficial](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.10) · [Registro de publicación](../../../releases/receipts/SDK-1.1.10.json) · [Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49691627870) · [La publicación de la nota](releases/SDK-1.1.10.md)

Se añadió un verificador de referencia en JavaScript para restaurar instrumentos guardados. Las capturas archivadas de dos hosts independientes en Windows x64 coincidieron con el preset autorizado y las observaciones PCM de Python tras reabrir. Se rechazaron un OSTFP desactualizado, recursos ausentes o incorrectos, un estado guardado distinto, audio alterado tras reabrir y audio idéntico con un preset alternativo.

La compilación candidata anterior del SDK 1.1.10 pasó las 28 tareas de CI, pero los ejemplos incluidos de instalación apuntaban a 1.1.9. Se corrigieron los ejemplos y ahora la CI los coteja con los nombres de los paquetes.

La vista preliminar de apertura de Package C ABI 1 devuelve la ruta, versión, título, PPQ e identidad de la partitura verificada en scoreOverview. En Windows x64, el cliente C existente, Python y JavaScript coincidieron al faltar, no coincidir o recuperarse un recurso obligatorio. Quedan las pruebas de aceptación de develop en Linux y macOS.

Los informes de apertura en Python y JavaScript pueden devolver un resumen de la partitura verificada aunque falte un recurso externo. Indican la ruta, el título, la versión, el PPQ y el hash por separado de la disponibilidad de la lectura del proyecto completo.

Package C indica el ID del renderizado alternativo y la posición en regionIds si una región falta o utiliza otro recurso de audio. La vista de la partitura verificada por separado se mantiene disponible. [Pasos de recuperación](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

Python y JavaScript devuelven el mismo código, causa, ruta del documento, JSON Pointer e ID del objetivo que C para estas referencias de región y la ausencia de la huella de Production.

Si un render guardado hace referencia a audio no declarado en Production, C, Python y JavaScript informan de la ubicación de audioAssetId y del ID de la alternativa de render, y bloquean la preescucha.

Si el recurso de audio guardado está declarado en Production pero le falta su vínculo en el Manifest, C, Python y JavaScript indican la ubicación de audioAssetId y bloquean la preescucha.

C, Python y JavaScript señalan el campo exacto y el ID de la alternativa guardada y bloquean la preescucha cuando esta apunta a datos que no son de audio o a un dispositivo, un grafo o un canal de origen ausente.

En un render guardado, C, Python y JavaScript señalan el segundo elemento de regionIds si se repite un ID y el objeto coverage si el Tick final supera el límite.

C, Python y JavaScript señalan el campo exacto y requieren una revisión independiente si el render guardado es una aproximación o una declaración del autor. Un render guardado sin región sigue siendo legible y no ofrece preescucha.

La consulta de restauración del instrumento admite el SHA-256 del OSTFP revisado. Si la evidencia medida corresponde a otro archivo, devuelve SDK.STALE_ARTIFACT antes de volver a verificar la captura del DAW.

Se publicó SDK 1.1.9. La distribución y la aceptación nativa pasaron en Windows, macOS y Ubuntu, y los tamaños y hashes SHA-256 de las cinco descargas de GitHub coincidieron. [Versión oficial](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.9) · [Registro de publicación](../../../releases/receipts/SDK-1.1.9.json) · [Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49662079058) · [La publicación de la nota](releases/SDK-1.1.9.md)

Ya está disponible SDK 1.1.8. Las pruebas de distribución y aceptación nativa se completaron en Windows, macOS y Ubuntu. Los cinco archivos descargados de GitHub coincidieron en tamaño y SHA-256. El siguiente paso es comparar los diagnósticos de miembros ZIP ausentes y de falta de renderizado alternativo en los tres sistemas. [Versión oficial](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.8) · [Registro de publicación](../../../releases/receipts/SDK-1.1.8.json) · [Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49628917916) · [La publicación de la nota](releases/SDK-1.1.8.md)

Se publicó la versión estable 1.1.7 del SDK. Las pruebas de distribución pasaron en Windows, macOS y Linux. Se descargaron los cinco archivos publicados y se verificaron sus tamaños y SHA-256. La especificación mantiene la versión OSTF 6.0.0. Los cambios en los diagnósticos de apertura de OSTFP y en Portable DSP, verificados por separado tras fijar la versión candidata, se integraron en develop. Quedan pendientes las pruebas de distribución del commit integrado en las tres plataformas. [Versión oficial](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.7) · [Registro de publicación](../../../releases/receipts/SDK-1.1.7.json) · [Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49589873266)

Se publicó la versión estable 1.1.6 del SDK. La etiqueta señala el commit que superó las pruebas de distribución en Windows, macOS y Linux. Se volvieron a descargar los cinco archivos publicados y se verificaron sus tamaños y SHA-256. OSTF mantiene la versión 6.0.0. La vista previa de apertura de Package C ABI 1 informa de diagnósticos de recursos, partitura y Production e identifica el archivo original. [Versión oficial](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.6) · [Registro de publicación](../../../releases/receipts/SDK-1.1.6.json) · [Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49563466075)

La CI de distribución conserva el primer guardado, el segundo y el resultado de deshacer en ambos sentidos tras recuperar el preset obligatorio. En Windows ambos hosts guardaron archivos idénticos y deshacer la segunda edición restauró el primer guardado exacto. El verificador rechazó la omisión de un sentido, sustituciones del preset o del resultado de deshacer y un sistema operativo incorrecto. [Procedimiento de aceptación](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

Si Portable DSP declara un renderizado conservado y falta el SHA-256 de Production, C indica el documento y la ubicación y bloquea la apertura y la escucha. La identidad del archivo y la vista verificada de la partitura siguen disponibles. [Pasos para reproducir](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

Se regeneraron los enlaces a líneas de ejemplo en los seis archivos de referencia de API señalados por la CI de distribución de Ubuntu. La matriz nativa exige comprobar ZIP dañados, declaraciones del manifiesto y de versión, y la distinción entre audio de origen y audio alternativo. El verificador aceptó el informe de Windows y rechazó 12 informes alterados. [Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49653001552/job/152930629792)

La matriz de aceptación nativa ahora exige la identidad del WAV obtenido al reabrirlo en JavaScript. Las evidencias de CI de Windows y Ubuntu registraron la misma salida de 96 044 bytes y el mismo SHA-256 que la vista previa de Python. En ambos informes se rechazaron la ausencia del registro de JavaScript, un hash distinto y una longitud inválida. El informe agregado de las tres plataformas ahora comprueba la ubicación del diagnóstico y la disponibilidad de las operaciones para tres entradas ausentes y una declaración duplicada. Aceptó el informe obtenido en Windows y rechazó diez informes con valores omitidos o modificados. La vista previa de apertura en C descarta ahora la escucha de audio guardado cuando no hay un enlace a recursos de Production. En Windows coincidió con Python y JavaScript. El paquete con audio conservado siguió requiriendo comprobaciones antes de reproducirlo. En Windows, C, Python y JavaScript distinguieron la entrada WAV normal de la alternativa guardada. La entrada normal no se ofreció como renderizado guardado, y el WAV retenido se reabrió con bytes idénticos.

Python y JavaScript volvieron a abrir el mismo OSTFP con informes generados por la rueda publicada del SDK 1.1.7 y por el SDK en desarrollo. Verificaron el preset y el WAV obligatorios y reprodujeron el WAV guardado byte por byte. Se rechazó un informe con una versión declarada sustituida antes de exportar el WAV. La prueba de aceptación de C incluye ahora la reapertura independiente en JavaScript. Los hosts de referencia de Tools para Python y JavaScript aplican el límite de bytes al abrir el proyecto. En Windows, rechazaron proyectos demasiado grandes o ausentes y conservaron el archivo de trabajo y el punto de control existente de SQLite. Ambos hosts rechazan la vista previa si el archivo desaparece o cambia durante la propuesta. Las pruebas en Windows conservaron el estado concurrente y no crearon una entrada de deshacer. Los hosts de Python y JavaScript reabrieron el OSTFP guardado por el otro tras recuperar los recursos, previsualizaron y guardaron una segunda edición y la deshicieron. En Windows, ambos archivos coincidieron y se restauró el primero de forma exacta. Las versiones publicadas del SDK también reabrieron el OSTFP editado dos veces. JavaScript 1.0.0 leyó el archivo sin recursos externos. JavaScript y Python 1.1.7 también leyeron el archivo recuperado con el ajuste preestablecido obligatorio del host, y coincidieron las identidades del archivo, de la partitura y del adjunto. La restauración del ajuste obligatorio verifica la identidad de la evaluación anterior. La referencia CLAP en Windows rechazó un cambio del comentario ZIP antes de iniciar el instrumento y obtuvo el mismo PCM cuando el archivo y el ajuste eran correctos. Las capturas conservadas de Transit y REAPER se verificaron con el SHA-256 del OSTFP registrado al capturarlas. Coincidieron los hashes del PCM tras reabrir cada proyecto. Se rechazó un archivo con solo el comentario ZIP modificado antes de leer los datos del DAW.

Python y JavaScript ahora informan de las versiones declaradas en el Manifest antes de abrir un OSTFP con recursos faltantes o una edición incompatible. Las versiones declaradas, las verificadas y el permiso de apertura se comunican por separado. Se eliminaron de la unidad C cinco descargas duplicadas de verificación del SDK 1.1.7, con un total de 45 763 296 bytes. Se conservaron los originales verificados y el comprobante de publicación. C ahora distingue un paquete con versión no admitida de una versión de partitura incompatible. En Windows, C, Python y JavaScript conservaron y rechazaron ambos archivos y coincidieron en el diagnóstico de la versión de partitura.

La verificación de distribución del commit integrado detectó cabeceras ausentes del consumidor de Portable DSP y una ruta de importación relativa de Python que fallaba al trasladar la prueba de Package C. Las dos correcciones se verificaron localmente en Windows x64. Pasaron dos casos CTest del paquete independiente y las 75 pruebas de Python y 82 de JavaScript. Queda pendiente la matriz integrada. [CI antes de la corrección](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49614888989)

El diagnóstico de apertura ahora identifica la posición de una entrada que no es un objeto en la lista de canales de Production. En Windows x64, los hosts de referencia de C, Python y JavaScript devolvieron SDK.INVALID_MANIFEST en /channels/1 de production.json para el mismo OSTFP. Las identidades del archivo coincidieron y C pudo leer el resumen verificado de la partitura. La vista previa de apertura en C ahora informa de la ubicación en el manifiesto y del ID de destino cuando falta en el ZIP una partitura, un documento auxiliar o un recurso declarado. En Windows x64, los hosts de referencia de C, Python y JavaScript coincidieron en el diagnóstico y la identidad del archivo original. La comprobación anterior de recursos en C sigue rechazando el archivo. Queda pendiente la verificación en Linux y macOS. Los hosts de referencia de C, Python y JavaScript en Windows comprobaron un manifiesto JSON dañado y declaraciones de versión ausentes. Conservaron la identidad original y bloquearon la apertura y operaciones posteriores. C indicó la ubicación de las declaraciones y conservó el estado de error de la API anterior. En Windows, C, Python y JavaScript devolvieron la misma identidad de entrada y rechazaron un ZIP OSTFP truncado. También se confirmó el estado de error de la API C anterior para comprobar recursos. [Pasos para reproducir](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

La vista previa de C conserva el resumen de la partitura cuando falla un documento o audio adjunto y la partitura supera las comprobaciones de SHA-256 y estructura. Una suma o estructura inválida impide consultar el resumen. La apertura completa y la reproducción siguen bloqueadas. [Pasos para reproducir](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

El host de referencia C indica el ID del recurso y su posición cuando no puede abrirlo o supera el límite de bytes. En Windows x64, los diagnósticos de C, Python y JavaScript coincidieron para un primer o segundo archivo ausente y para un archivo demasiado grande. [Pasos para reproducir](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

En Windows x64, un consumidor C compilado fuera del código fuente del SDK comprobó la vigencia del OSTFP en una instalación reubicada. El mismo consumidor C ya compilado produjo informes idénticos byte a byte con ambas DLL, tanto con el recurso imprescindible ausente como después de verificarlo. [Pasos para reproducir](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

El host C de referencia comprueba el SHA-256 revisado del OSTFP. Con el mismo archivo devuelve el informe de apertura habitual. Un cambio solo en el comentario ZIP da el mismo diagnóstico que Python antes de leer los archivos indicados. [Pasos para reproducir](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

CTest ejecuta la comparación de la captura CLAP y el validador independiente. Las cinco pruebas seleccionadas pasaron en Windows x64. El validador notificó una advertencia sobre el tiempo de proceso con entradas subnormales en Debug. [Pasos para reproducir](../sdk/portable-dsp/README.md#check-a-traced-planar-chain-in-a-host)

El módulo CLAP de captura ejecutó la cadena común en el host de referencia a 48 kHz y coincidió en 96 000 fotogramas estéreo desde el fotograma cero. El comando comprueba la posición y la forma de onda. La sesión aislada del DAW independiente no inició la captura. [Pasos para reproducir](../sdk/portable-dsp/README.md#check-a-traced-planar-chain-in-a-host)

El host de referencia CLAP identifica el parámetro del complemento de ganancia y envía eventos con posiciones de fotograma. En Windows x64, la cadena con filtro de paso bajo y retardo en el host coincidió con la forma de onda común y el silencio tras el reinicio para tres frecuencias y cuatro tamaños de bloque. [Pasos para reproducir](../sdk/portable-dsp/README.md#build-the-optional-clap-gain-effect)

El host WASAPI de Windows 11 x64 ejecutó 64 bloques por frecuencia a 44,1, 48 y 96 kHz con la DLL Debug y la ABI de C 1. El PCM coincidió con la referencia y la instrumentación no observó operaciones de memoria de la CRT de depuración ni operaciones de E/S del proceso. El host comparó el PCM antes de enviar silencio. Quedan por verificar las sesiones largas en un host independiente y la salida física. [Pasos para reproducir](../sdk/portable-dsp/README.md#run-the-planar-chain-in-wasapi)

El programa C externo verificó la prueba compartida de ganancia, paso bajo y retardo mediante la DLL Debug instalada en 12 configuraciones. Comprobó la forma de onda y el reinicio, y observó las asignaciones y liberaciones de la CRT Debug y la E/S del proceso en cada bloque. [Pasos para reproducir](../sdk/portable-dsp/README.md#build-and-run)

El ejemplo en C se compiló como proyecto independiente y verificó la biblioteca compartida instalada mediante la ABI C pública. Las pruebas de C y C++ usan las mismas entradas y valores esperados y verifican los eventos de ganancia, la salida estéreo y el silencio tras el reinicio a tres frecuencias y cuatro tamaños de bloque. [Pasos para reproducir](../sdk/portable-dsp/README.md#build-and-run)

La cadena preparada de ganancia, filtro paso bajo de un polo y retardo fijo coincidió con la salida calculada a tres frecuencias de muestreo y cuatro tamaños de bloque. Los cambios de ganancia, el retardo de tres fotogramas y el silencio tras el reinicio coincidieron con la referencia. No se observaron asignaciones ni liberaciones de memoria C++ durante el procesamiento. [Pasos para reproducir](../sdk/portable-dsp/README.md#build-and-run)

SDK 1.1.7 reúne los diagnósticos de referencias de los documentos OSTFP, el acceso a la vista general de la partitura durante la recuperación y la reproducción independiente del WAV guardado. El candidato fija los metadatos ZIP de prueba y regenera los enlaces a ejemplos de la referencia de API. [La publicación de la nota](releases/SDK-1.1.7.md)

La API de C puede mantener disponible la vista general de la partitura cuando un recurso obligatorio ausente o incorrecto impide abrir todo el OSTFP. Si faltaba el preajuste y la partitura era inválida, el informe indicó ambos problemas y conservó el archivo original. [Pasos para reproducir](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

Tras verificar el preajuste obligatorio, el anfitrión de referencia JavaScript reabrió por su cuenta el mismo OSTFP que el de Python y escribió el WAV guardado en otro archivo. Ambos WAV coincidieron byte a byte. Las comprobaciones rechazaron un recibo de revisión alterado y la sustitución del archivo de evidencia. [Pasos para reproducir](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

C, Python y JavaScript coinciden en el diagnóstico del ID de documento y del ID de revisión declarados por un documento complementario. Los ID obsoletos identifican el campo exacto. Los ID correctos superaron la apertura cuando el anfitrión proporcionó el recurso verificado. [Pasos para reproducir](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

C, Python y JavaScript coincidieron al detectar diferencias de versión y SHA-256 en referencias a la partitura de Portable DSP y Musical Expression. El diagnóstico indica el ID del documento complementario, su ruta y el campo correspondiente. El archivo original se conserva y la API de C puede leer la vista general de la partitura. [Pasos para reproducir](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

C, Python y JavaScript coincidieron al comprobar referencias válidas y obsoletas de Musical Expression a Production. El diagnóstico identifica el ID del documento, la ruta del miembro y el JSON Pointer. Se conservan la vista general de la partitura y el archivo original. [Pasos para reproducir](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

Se comprobó que el SDK de Python instalado vuelve a verificar el recibo existente y exporta el mismo WAV desde una copia con las marcas de tiempo del ZIP actualizadas. [Pasos para reproducir](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

Tras reparar la referencia DSP, la prueba rechazó la escucha con el recibo anterior y no creó ningún WAV. Con un recibo de revisión explícita del DSP modificado, el WAV guardado coincidió byte a byte con la escucha del proyecto original revisado. [Pasos para reproducir](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

C, Python y JavaScript comprobaron la reapertura de un OSTFP separado después de corregir la referencia DSP obsoleta a Production y proporcionar el preset autorizado. El archivo original rechazado y todos los miembros ajenos al cambio se conservaron byte a byte. [Pasos para reproducir](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

C, Python y JavaScript indican el ID y la ruta del documento DSP y el JSON Pointer si un documento Portable DSP hace referencia a un SHA-256 de Production obsoleto. [Pasos para reproducir](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

En una rama separada de la versión candidata 1.1.6, los lectores detectan referencias de Production a una versión o un SHA-256 incorrectos de la partitura. C, Python y JavaScript coinciden en el ID del documento, la ruta y el JSON Pointer. [Pasos para reproducir](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

Las mejoras de diagnóstico de apertura de OSTFP se agruparon en la versión candidata SDK 1.1.6. Las llamadas existentes de C ABI 1 se conservan. El proceso de distribución verifica los recursos, los diagnósticos de partitura y Production Session y la escucha después de la recuperación. [La publicación de la nota](releases/SDK-1.1.6.md)

Se añadió una vista previa de Package C ABI 1 que indica las versiones declaradas, la conservación del original y el estado por operación. En Windows x64, C y Python coincidieron para un preset obligatorio ausente, no coincidente y verificado. También se comprobaron la vista general de una partitura antigua y la conservación de una edición no compatible. C, Python y JavaScript coincidieron en los códigos, los ID de recursos y el JSON Pointer para presets opcionales ausentes, no coincidentes y recuperados. La vista general sigue disponible cuando falta un preset opcional. La salida de la API C anterior coincidió byte a byte y se liberaron 10 376 080 bytes de archivos intermedios de compilación. Queda comparar los resultados en CI en tres sistemas. La vista previa de apertura comunica la ruta real y el diagnóstico de una partitura inválida después de verificar los recursos del OSTFP. Devuelve el SHA-256 del original y bloquea el guardado y la ejecución. La API C también informa de la ruta y la identidad del original cuando el hash de una partitura, un documento adjunto o un recurso no coincide con el manifiesto. C, Python y JavaScript también coincidieron en la ruta y el JSON Pointer de una lista de canales no válida en Production Session. La API C indica por separado la disponibilidad de la vista general de la partitura. [Pasos para reproducir](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

Package C y Python coincidieron al detectar los bytes ausentes, no coincidentes y verificados de un preset obligatorio en el mismo OSTFP. Tras recuperar el preset, el WAV de preescucha coincidió con la suma revisada. Un recibo obsoleto conservó el original y el WAV existente. El comando público de aceptación y el CI nativo de los tres sistemas operativos incluyen ahora esta prueba. [Pasos para reproducir](SDK_ADOPTION.md#replay-the-detached-adoption-bundle)

El candidato SDK 1.1.5 reúne la edición tras recuperar recursos en el host JavaScript de referencia, la comprobación de reapertura del preset en una DAW real, la regresión de la cadena lateral CLAP y la conservación de evidencias al fallar. La especificación es OSTF 6.0.0. El CI de distribución valida el commit candidato en Windows, macOS y Linux. [La publicación de la nota](releases/SDK-1.1.5.md)

SDK 1.1.5 se publicó desde el commit que superó el CI de distribución en tres sistemas operativos. Se volvieron a descargar los cinco archivos públicos y se verificaron sus tamaños y sumas SHA-256. La especificación es OSTF 6.0.0. La versión incluye los hosts de referencia para intercambiar ediciones revisadas tras recuperar recursos y pruebas de aceptación para reabrir presets y verificar la cadena lateral CLAP. [Versión oficial](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.5) · [Registro de publicación](../../../releases/receipts/SDK-1.1.5.json) · [Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49543040130)

El candidato a SDK 1.1.4 incluye los cambios de velocidad revisados tras recuperar recursos y la restauración del estado de coma flotante del host en Gain CLAP. Usa OSTF 6.0.0. Se verificará la distribución en los tres sistemas operativos antes de publicar. [La publicación de la nota](releases/SDK-1.1.4.md)

Se publicó SDK 1.1.4 desde el commit que superó las pruebas de distribución en los tres sistemas operativos. Se descargaron de nuevo los cinco archivos públicos y se verificaron sus tamaños y sumas SHA-256. La especificación es OSTF 6.0.0. La edición revisada tras recuperar recursos se publicó como función preliminar. Se recuperaron unos 58 MB al eliminar tres archivos ZIP intermedios verificados de SDK 1.1.3. [Versión oficial](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.4) · [Registro de publicación](../../../releases/receipts/SDK-1.1.4.json) · [Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49530585634)

La prueba de cadena lateral de CLAP en Windows procesó 16 bloques consecutivos con números subnormales. Verificó la salida, los bytes de entrada y la restauración del modo de coma flotante tras aceptar o rechazar el procesamiento. El validador independiente superó 32 casos con el mismo binario. Al repetir cuatro veces el caso de tiempo, hubo dos éxitos y dos advertencias. El CI conserva el JSON y stderr cuando el validador avisa. [Procedimiento de verificación](SDK_ADOPTION.md#retain-independent-clap-validation-with-sidechain-replay)

Se guardó una nota con el preset asignado en una DAW de Windows. Un proceso nuevo volvió a abrir el proyecto y lo renderizó. Los 10.240 fotogramas estéreo a 48 kHz coincidieron exactamente, con una diferencia máxima de un código PCM24 respecto a la referencia. Los 12 bytes del estado del preset se conservaron. Una prueba de aceptación comprueba ahora la reapertura con solo los dos archivos WAV. [Pasos para reproducir](SDK_ADOPTION.md#instrument-preset-map-draft)

Los hosts de referencia JavaScript y Python verificaron la recuperación sobre el mismo OSTFP, intercambiaron propuestas, guardaron, volvieron a abrir y ejecutaron Deshacer. Los archivos OSTFP guardados coincidieron byte por byte y se rechazaron propuestas modificadas y operaciones Guardar o Deshacer en conflicto. Queda por verificar el guardado directo con el host JavaScript en una DAW real. El siguiente paso es ejecutar la prueba en el CI de distribución de tres sistemas operativos. [Pasos para reproducir](SDK_ADOPTION.md#replay-the-detached-adoption-bundle)

En una DAW de Windows se aplicó a la toma MIDI la velocidad aprobada después de recuperar los recursos. Se guardaron el proyecto editado y el proyecto después de deshacer. Al abrirlos en un proceso nuevo se conservaron los bytes MIDI correspondientes. La comprobación rechazó un intento de deshacer obsoleto tras una edición concurrente. [Pasos para reproducir](SDK_ADOPTION.md#replay-the-detached-adoption-bundle)

El host de referencia de Python aprobó una vista previa tras recuperar los recursos, guardó el cambio de velocidad en SQLite, volvió a abrirlo y lo deshizo. Se rechazan los cambios que difieren de la vista previa y los guardados que entran en conflicto. [Pasos para reproducir](SDK_ADOPTION.md#replay-the-detached-adoption-bundle)

Tras recuperar los recursos se puede preparar un OSTFP con un cambio de velocidad que coincida con el Score revisado. TypeScript y Python generaron la misma salida. Las pruebas confirmaron la actualización de las referencias de Production, la conservación de las declaraciones externas y los recursos empaquetados, y la reapertura. [Uso](SDK_ADOPTION.md#replay-the-detached-adoption-bundle)

Una DAW en Windows ejecutó cinco comprobaciones de recuperación previas a la edición mediante el host de referencia de Python. Se conservaron el archivo, los eventos MIDI, la revisión y las etiquetas de deshacer y rehacer. Ambas operaciones funcionaron y los eventos MIDI coincidieron al volver a abrir el proyecto nativo en un proceso nuevo. [Pasos para reproducir](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

Las comprobaciones de recuperación de recursos de Package C ABI y Tools cuentan con un comando reproducible. En Windows se comparó un preset ausente, uno distinto y uno verificado. Se confirmó que el archivo quedó intacto y el host se detuvo antes de contactar a una herramienta. La CI de distribución confirmó que las decisiones coincidían en los tres sistemas operativos. [Pasos para reproducir](SDK_ADOPTION.md#replay-the-detached-adoption-bundle) · [Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49522587381)

Se preparó el candidato a SDK 1.1.3 con la comprobación del alcance de edición tras recuperar recursos y una prueba de reevaluación en la CI de distribución de los tres sistemas operativos. La prueba en una DAW de Windows se detuvo durante el escaneo inicial de plugins. Queda pendiente comprobar la edición y la reapertura en esa DAW. [La publicación de la nota](releases/SDK-1.1.3.md)

Se publicó el SDK 1.1.3. La etiqueta identifica el commit verificado por la CI de distribución en los tres sistemas operativos. Se volvieron a descargar los cinco archivos publicados y se comprobaron sus tamaños y huellas SHA-256. La especificación es OSTF 6.0.0. La comprobación del alcance de edición tras recuperar recursos está en vista previa. Al eliminar diez descargas duplicadas verificadas de versiones anteriores se liberaron unos 90 MB. [Versión oficial](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.3) · [Registro de publicación](../../../releases/receipts/SDK-1.1.3.json) · [Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49517167980)

La comprobación tras recuperar recursos se integró en los hosts de referencia de Tools para JavaScript y Python. En un OSTFP común se compararon un preset ausente, uno distinto y uno verificado, un hash de origen obsoleto y un archivo ilegible. Tras verificar el preset se habilitó la lectura y la edición quedó pendiente de una revisión de dependencias. Todos los casos preservaron el original, el historial de deshacer y el directorio de salida. El siguiente paso es repetir la evaluación en un host real independiente. [Pasos para reproducir](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

El receptor de audio conservado ahora admite el hash del OSTFP comprobado al abrirlo. Rechaza un hash obsoleto antes de abrir los recursos o el registro. Pasaron las 29 pruebas de regresión de preescucha y recuperación con la distribución Python del SDK 1.1.1. Tras la publicación se eliminaron tres archivos CI duplicados y se liberaron unos 58 MB.

En una rama separada del candidato del SDK 1.1.2, ya se puede inspeccionar el alcance de edición de un OSTFP con los recursos obligatorios recuperados. El caso compartido para TypeScript y Python compara la identidad original, los rechazos por bytes ausentes o distintos y las revisiones del paquete y sus documentos complementarios que siguen siendo necesarias.

El WAV alternativo recuperado con el preajuste requerido coincidió con las grabaciones de guardado y reapertura de REAPER y Transit. El intervalo fue de los frames 12000 a 42000 a 48 kHz. Las dos reproducciones coincidieron en el hash del WAV y las identidades de origen del render. Los preajustes ausentes o alterados y las selecciones obsoletas de OSTFP o registro se rechazaron con diagnósticos localizados. Se reutilizaron grabaciones existentes.

Se publicó el SDK 1.1.2. La etiqueta fija el commit que pasó las 28 tareas de CI de distribución en tres sistemas operativos. Se volvieron a descargar los cinco archivos públicos y se verificaron su tamaño y su SHA-256. La edición de la especificación es OSTF 6.0.0. El trabajo posterior sobre el alcance de edición quedó registrado en otra rama. [Versión oficial](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.2) · [Registro de publicación](../../../releases/receipts/SDK-1.1.2.json) · [Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49505370261)

Los anfitriones de referencia de JavaScript y Python verifican el preajuste y el WAV obligatorios que selecciona el usuario y vuelven a evaluar el mismo OSTFP. Comprueban el hash del archivo antes de abrir los recursos. El caso compartido cubre archivos ausentes, discrepancias de hash, recuperación, revocación, selección obsoleta y un archivo local ilegible. La preescucha, la edición, el renderizado y el procesamiento en tiempo real requieren sus propias comprobaciones. El paquete npm y el wheel publicados del SDK 1.1.0 reprodujeron el flujo, incluida la convención de llamadas del SDK 1.0 y nueve pruebas de comprobación previa de DSP nativo. El siguiente paso es comparar los lectores nativos con el mismo caso. [Pasos de recuperación](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

El lector de referencia Package C ABI existente para Windows x64 también coincidió en cinco decisiones sobre recursos del mismo OSTFP, los controles de recursos opcionales y duplicados y el hash del archivo original. Se corrigió la diferencia en la referencia de API señalada por la CI de distribución. Se volverá a verificar en el siguiente candidato.

El flujo de recuperación se preparó como SDK 1.1.1, un candidato de mantenimiento para OSTF 6.0.0 que conserva las operaciones estables del SDK 1.0. La distribución se verifica contra el commit candidato y su publicación requiere una aprobación separada. [Liberación de notas](releases/SDK-1.1.1.md)

Se publicó el SDK 1.1.1. La etiqueta fija el commit que pasó las 28 tareas de CI de distribución en tres sistemas operativos. Se volvieron a descargar los cinco archivos públicos y se verificaron su tamaño y su SHA-256. La edición de la especificación es OSTF 6.0.0. El siguiente hito continúa la transferencia de audio conservado en una rama separada. [Versión oficial](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.1) · [Registro de publicación](../../../releases/receipts/SDK-1.1.1.json) · [Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49496462261)

Se prepara SDK 1.1.0 como versión intermedia formal. La especificación de referencia es OSTF 6.0.0 y la base de compatibilidad publicada es SDK 1.0.0. Tras verificar los paquetes y sus hashes se publicará la versión.

Se publicó el SDK 1.1.0 para OSTF 6.0.0. La etiqueta de publicación fija el commit 55fd568e7f1d, que pasó la CI de distribución en Windows, macOS y Linux. Se volvieron a descargar los cinco archivos públicos y se verificaron su tamaño y su SHA-256. Quedan pendientes el guardado y la reapertura de MIDI 2.0 en DAW independientes, la cobertura de anfitriones AU y las pruebas adicionales de seguridad en tiempo real. [Versión oficial](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.0) · [Registro de publicación](../../../releases/receipts/SDK-1.1.0.json) · [Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49470716425)

La CI del candidato `5415c1543f20` pasó los mismos casos en ambos anfitriones de referencia de Tools. La tarea DSP WAV de Windows agotó sus 8 minutos tras subir los artefactos. El límite se amplió a 15 minutos. Se revisaron las seis diferencias de firmas de API, incluidos los argumentos adicionales y los cambios en los resultados de inspección. En `sdk/SCOPE.json` se registran los valores hash exactos y el análisis de compatibilidad. Pasaron las cinco pruebas unitarias de la comprobación. El siguiente paso es ejecutar la CI de distribución para el commit que contiene este cambio.

El ejemplo CLAP en Windows ahora puede consultar cadenas de espera en un hilo de observación. En Transit la calibración de mutex tuvo éxito y se comprobaron 201 callbacks y 96000 fotogramas estéreo a 48 kHz. No pudo atribuirse ninguna muestra de espera a un callback, por lo que la prueba quedó inconclusa. Los intentos en REAPER no produjeron una captura utilizable.

Los ejemplos receptores en Python y JavaScript vinculan las grabaciones sostenidas al grafo guardado en el OSTFP que se abre. Coincidió todo el JSON en seis casos: condiciones normal y estricta, proyección original, ID de grafo incorrecto, documento DSP ausente y relación del compresor modificada. El diagnóstico localizó el campo modificado y el proyecto siguió siendo legible.

El grafo compresor Portable DSP guardado coincidió con la entrada de detección medida en dos DAW independientes. En Windows x64 a 48 kHz, el grafo y la C ABI reprodujeron los 96000 fotogramas estéreo de cada captura byte a byte. La C ABI mantuvo el estado entre 488 y 950 bloques observados. La verificación se reprodujo tras trasladar el conjunto y rechazó el control sin documento DSP. Un host siguió sin cumplir la condición estricta de recursos en vivo.

La matriz de adopción del SDK admite capturas MIDI 2.0 antes de guardar y al reabrir. Una prueba de traslado con trazas medidas del host de referencia reprodujo el Clip File guardado, el orden UMP y 8000 fotogramas PCM estéreo. Rechazó el cambio de un byte en el PCM reabierto e indicó su ubicación en el recibo. Otra ejecución cotejó los binarios locales. Queda por verificar la entrega en un DAW independiente tras guardar y reabrir.

El ejemplo de aceptación MIDI 2.0 verifica un recibo que vincula el proyecto guardado, el ejecutable del host, el binario CLAP y las dos capturas. Pasaron 19 pruebas, incluida la detección de sustituciones y sesiones duplicadas. La reproducción confirmó la entrega en el host de referencia y su ausencia en el DAW independiente. Queda pendiente verificar la entrega tras guardar y reabrir en un DAW independiente.

El SDK reconstruyó las entradas del mismo OSTFP y comparó el grafo Portable DSP guardado con la cadena lateral CLAP de REAPER 7.86. En Windows x64 a 48 kHz, los 3000 fotogramas estéreo coincidieron en cada etapa: conexión, desconexión, deshacer y reapertura. La captura precede a la salida al dispositivo. Las transferencias verificadas de estados y recursos son candidatas a una versión intermedia, pendiente de comprobar la distribución en tres sistemas operativos con un commit fijo.

La transferencia de entrada lateral mediante DAWproject ahora puede calcular las formas de onda con detector activo y en silencio a partir de un grafo Portable DSP guardado. El DAWproject generado fue idéntico byte a byte al importado en Transit. Las cinco capturas conservadas coincidieron con las formas de onda del grafo, incluida la importación, el estado activo, la desconexión, Deshacer y la reapertura. Una relación de compresión distinta se rechazó antes de exportar, indicando la ubicación del campo guardado.

Transit y REAPER procesaron una nueva captura de 96.000 tramas cada uno. La entrada del detector y el PCM coincidieron dentro de la tolerancia, y todos los callbacks observados cumplieron los plazos. La política estricta rechazó esta captura por la actividad registrada del proceso de Transit. Los lectores Python y JavaScript coincidieron en la ubicación del primer callback y sus contadores.

La comprobación de un grafo guardado ahora verifica observaciones de un punto de conexión CLAP. La salida silenciosa en Windows x64 midió 300 bloques por ruta a 48 kHz y 480 tramas. No hubo asignaciones en el montón ni E/S dentro del alcance observado. Todos los bloques CLAP cumplieron el plazo y un bloque C ABI lo superó. La comprobación rechazó la observación con otro módulo CLAP.

La comprobación de arranque rechaza un OSTFP ilegible o un grafo DSP incompatible antes de cargar la biblioteca. Con observaciones del punto de conexión vinculadas a los mismos binarios de C ABI 1, 48 kHz cumplió la condición de conservar la frecuencia y 96 kHz se rechazó porque el punto de conexión lo convirtió a 48 kHz. Se reprodujo la comparación de 96.000 tramas de dos hosts independientes y la política sin actividad de recursos rechazó la actividad registrada.

Python y TypeScript rechazaron dos casos con un coeficiente o un ancho de entrada booleano. La comprobación previa de Windows x64 cargó C ABI 1, reconoció la configuración guardada válida y rechazó la incorrecta con un puntero en el orden original de nodos antes de comprobar el punto de conexión.

El renderizador sin conexión de Portable DSP ahora localiza ID de entrada, nodos y extremos de conexiones no válidos. TypeScript y Python coincidieron en los JSON Pointer de ocho casos adicionales que usan el segundo grafo del documento guardado. En los 43 casos, los códigos, los mensajes y el PCM de las ejecuciones correctas coincidieron con las distribuciones locales anteriores.

La evidencia del guardado y la reapertura nativos del DAW quedó vinculada a las pruebas del receptor para la misma partitura. Las dos exportaciones de MultitrackStudio Lite 11.4.2 contenían la misma interpretación, pero el modo estricto rechazó los cambios de grupo, atributos de altura y posición de eventos frente al UMP original. Un Clip File incrustado que difiere indica la ruta del miembro y la posición del paquete.

El procesamiento MIDI 2.0 en el host CLAP de referencia produjo PCM idéntico al cambiar la división de bloques y al reabrir. La reproducción de la captura conservada de REAPER para la misma partitura confirmó notas MPE y PCM idénticos antes y después de reabrir. El control MIDI 2.0 indicó la falta de declaración y de entrega de UMP. Cambiar solo el destino UMP generó un diagnóstico JSON con la posición del paquete y la trama.

Se volvió a abrir el mismo OSTFP y se renderizó con FluidSynth 2.6.3 para MPE y con el receptor de referencia para MIDI 2.0. En Windows x64 a 48 kHz cada ruta reprodujo exactamente su PCM tras la reapertura. La prueba MPE mantuvo la otra voz idéntica byte a byte y la prueba MIDI 2.0 detectó un índice de nota incorrecto.

Se añadió un ejemplo de referencia que compara MIDI 1.0, MPE y MIDI 2.0 antes de exportar la misma partitura con dos notas superpuestas de igual altura. Python 3.11.0 y 3.13.9 produjeron el mismo JSON con el SDK instalado. La reproducción y el envío a puertos quedan fuera de esta comprobación.

Tras extraer el ZIP de aceptación en otra ubicación, el wheel incluido reprodujo los mismos diagnósticos MIDI. La reproducción verificó 822 archivos del inventario.

La copia de desarrollo de Windows superó las pruebas de distribución de npm y wheel. Se regeneraron los 18 esquemas preparados y las fuentes de la especificación, y las sumas SHA-256 de los paquetes coincidieron. La evaluación de la versión requiere pruebas de distribución en Windows, Ubuntu y macOS para el commit candidato fijado.

Cuando falla la restauración nativa de varias pistas, cada pista puede usar su WAV de sustitución revisado. El host CLAP de referencia entregó dos estados guardados distintos a un plug-in de control incompatible y ambos se rechazaron. SDK 1.0.0 reprodujo ambos WAV byte a byte y mantuvo la ruta nativa de la otra pista si solo se aportaba un rechazo. Los recibos duplicados o con el estado de otra pista identificaron el recibo y conservaron el OSTFP original y la salida existente. El ZIP trasladado reprodujo la salida.

Se verificaron una discrepancia de audición y un rechazo de estado nativo en dos pistas del mismo proyecto. Para reutilizar la audición se comprobaron el archivo y recibo originales, el preset, el WAV aprobado, las notas y el reloj. REAPER y Transit guardaron sus proyectos nativos y los reabrieron en procesos nuevos. Las cuatro exportaciones PCM24 a 48 kHz coincidieron exactamente con la suma estéreo aprobada de 10 240 fotogramas. El ZIP de 26 archivos reprodujo el resultado en otra carpeta y rechazó sustituciones con hashes recalculados de la referencia de medios, el PCM y el recibo original.

Se reprodujo el caso mixto en REAPER con rutas directas al máster. La pista principal cambió al instrumento nativo solo al restaurar el estado correcto para la generación y ruta vigentes a tiempo. La reapertura en otro proceso reprodujo la decisión. Los cuatro controles mantuvieron el WAV principal. El WAV de la otra pista continuó en todos los casos y se cotejaron 30 720 fotogramas estéreo por captura a 48 kHz. Los ciclos con WAV coincidieron exactamente y el ciclo con cambio difirió como máximo en un código PCM24. La extracción del ZIP de 73 archivos produjo el mismo resultado.

Transit 0.7.6 reprodujo el mismo caso mixto en Windows x64 con audio nulo a 48 kHz y bloques de 512 tramas. Se cotejaron 36 864 tramas estéreo en cada uno de los seis casos. Los comprobantes tardíos, ausentes, de una generación anterior o de otra ruta conservaron ambos WAV con exactitud. El instrumento principal sonó una trama antes en la primera reproducción y tras reabrir la sesión preparada. Sin alinear, la diferencia máxima fue de 19 019 códigos PCM24. Al aplicar el desfase observado a la comparación, la diferencia máxima de la pista principal y del máster fue de un código y el segundo WAV permaneció alineado. La comprobación se reprodujo trasladando el ZIP de 69 archivos. Quedan por verificar el cambio con precisión de muestra y la salida física.

Se midieron los eventos MIDI que Transit entregó al instrumento CLAP en la primera ejecución, tras reabrir y en el caso de disponibilidad tardía. La partitura sitúa el inicio y la liberación en las tramas 25 576 y 28 651. El instrumento los recibió en 25 575 y 28 650 en los tres casos. La diferencia aparece antes del selector. La salida del instrumento también fue idéntica en el control que mantuvo los WAV. El ZIP de 48 archivos reprodujo la comprobación después de trasladarlo y el verificador rechazó un registro de inicio alterado en una trama.

El selector de referencia incorpora una comprobación temporal opcional para los hosts que exigen alineación de muestra. Conserva el WAV de respaldo si no recibe antes del límite evidencia de la misma ruta, estado y generación. Un desfase identifica la primera posición distinta junto con la trama esperada y la observada. En Transit, con el estado del instrumento válido y sin evidencia temporal anticipada que cumpliera el requisito, se obtuvo source-timing-unavailable y coincidieron exactamente los dos WAV. Los próximos ensayos compararán otras frecuencias y tamaños de bloque y verificarán una ruta nativa alineada en un host real.

Se repitió la comprobación de tiempos con un dispositivo WASAPI. Se solicitaron 128 tramas y se observaron bloques de 480. A 48 kHz, ambos WAV de respaldo coincidieron exactamente durante 36 864 tramas estéreo. El instrumento recibió los eventos de inicio y liberación una trama antes, igual que con el audio nulo de 512 tramas. La medición se hizo dentro de la devolución de llamada del host. Falta medir la salida física.

Se ajustaron el dispositivo y el proyecto a 44,1 kHz y se midieron bloques WASAPI de 441 tramas. Al convertir el tiempo relativo al inicio del clip, las tramas esperadas de inicio y liberación fueron 25 495 y 28 320. El instrumento recibió los eventos exactamente en esas tramas en la primera reproducción y tras reabrir en otro proceso. Todavía no había prueba temporal antes del límite de cambio, por lo que se conservaron los dos WAV. El PCM del selector y el máster coincidió bit a bit tras reabrir. Un ZIP trasladado de 33 archivos reprodujo el resultado y rechazó cambios en la frecuencia y un desplazamiento de una trama en el inicio.

En Transit a 44,1 kHz, la medición del ensayo habilitó el cambio al instrumento antes del límite, tanto en la primera reproducción como al reabrir en otro proceso. El adaptador comprueba que el proyecto actual coincide con el del ensayo salvo el título derivado del destino del guardado, y vincula las tramas de inicio y liberación observadas a la ruta actual. Se compararon 36 864 tramas estéreo por ejecución. Tras el cambio, el selector y la salida directa del instrumento coincidieron bit a bit. La diferencia máxima de la segunda ruta fue de 0,0625 códigos PCM24. El instrumento, el selector y el máster reprodujeron sus señales bit a bit tras reabrir. El ZIP trasladado de 66 archivos reprodujo el resultado y rechazó cambios en la generación del comprobante temporal, el tempo del ensayo y el WAV de respaldo. Falta medir el tiempo de la salida física.

Se compararon dos intervalos a ambos lados del cambio al instrumento mediante el bucle de proceso de WASAPI. La reproducción comenzó tras el aviso de captura lista y se grabó por separado a 44,1 y 48 kHz. Los desplazamientos de los dos intervalos coincidieron en cada una de las cuatro grabaciones, incluida la primera reproducción y la reapertura. La diferencia absoluta máxima fue de 0,000424 a 44,1 kHz y de 0,003155 frente a una referencia convertida linealmente a 48 kHz. Se rechazó una captura simultánea con un intervalo alterado aunque WASAPI no indicara una discontinuidad. El ZIP trasladado de 109 archivos reprodujo el resultado. La medición cubre el bucle de proceso. Queda por medir la salida física.

Se verificaron las mismas condiciones estrictas de tiempo en REAPER a 48 kHz. La entrada CLAP del ensayo y de la ejecución real recibió el inicio y la liberación en las tramas 25 576 y 28 651. Un comprobante válido seleccionó el instrumento nativo en la trama 24 576, tanto al reproducir por primera vez como tras reabrir en otro proceso. Un inicio desplazado una trama y la ausencia de comprobante conservaron exactamente ambos WAV de respaldo. Se compararon 30 720 tramas estéreo por caso. El ZIP de 54 archivos permitió repetir la verificación tras trasladarlo y se rechazaron las modificaciones del tiempo y del proyecto de ensayo. La medición cubre las devoluciones de llamada del instrumento y del host.

El medidor del máster de REAPER silencia la salida de forma predeterminada, por lo que se habilitó expresamente el paso de audio para capturar la salida. Con WASAPI a 48 kHz se cotejaron 24 289 tramas estéreo de tres ventanas y del silencio entre ellas, tanto en la primera reproducción como tras reabrir en otro proceso. La captura del proceso coincidió bit a bit con el PCM del host. Al aplicar el nivel medido de Windows, la captura aislada del dispositivo tuvo un error absoluto máximo de 8,36×10⁻¹⁰ y un reloj continuo. El ZIP trasladado de 71 archivos reprodujo la verificación, y ambas comprobaciones rechazaron PCM alterado en el silencio. El alcance cubre la salida digital. La salida física sigue sin medirse.

Los cuatro ZIP originales de pistas congeladas permiten verificar juntos los controles temporales de REAPER, su salida WASAPI y el bucle de proceso de Transit con SDK 1.0.0. El perfil de aceptación fija el SHA-256 y el tamaño de los archivos e indica el host, adaptador y alcance de medición registrados. El verificador extrae un ZIP de captura cada vez y borra los archivos temporales al terminar. La ejecución en Windows x64 reprodujo los informes y rechazó un archivo intercambiado y una edición de un byte que conservaba el tamaño. Los originales son registros de prueba locales y pueden contener rutas de la máquina de grabación.

Las copias para terceros usan rutas relativas a medios en 22 proyectos guardados y eliminan los destinos de renderizado locales de los RPP. Los WAV están en las ubicaciones referenciadas y se conservan los bytes originales de OSTFP y PCM. Se registraron los valores SHA-256 de los proyectos y del conjunto antes y después del traslado, y se reprodujeron los tres resultados de tiempo, audio y cambio de fuente. El ZIP de 56 archivos se extrajo por separado y se verificó con el SDK 1.0.0 instalado sin abrir un DAW. Los controles rechazaron rutas locales inyectadas en texto RPP, Transit y OSTFP anidado.

La prueba de aceptación solicita lectura, conservación de datos desconocidos, edición y renderizado sin conexión en una oferta. Comprueba la selección del visor y la del editor que conserva datos. El renderizado limitado a estéreo de 48 kHz requiere más comprobaciones. El mono a 44,1 kHz se rechaza con las ubicaciones de ambos límites. Los cuatro resultados coincidieron en Python y JavaScript con el código local y el SDK 1.0.0 instalado. La especificación y la API pública se mantienen.

La DLL de la C ABI instalada en Windows ejecutó en serie la ganancia, el biquad y el retardo. A 48 y 96 kHz, los 17 fotogramas estéreo coincidieron con la referencia PCM con particiones de cuatro y siete fotogramas. En las 16 llamadas no se registraron asignaciones ni liberaciones del CRT de depuración compartido ni incrementos en los contadores de E/S del proceso. Los controles de lectura síncrona y de memoria sí registraron actividad.

Un hilo observador muestreó la misma cadena de la C ABI de Windows. Cada una de las cinco ejecuciones procesó 32 768 bloques de 128 tramas a 48 kHz. En 115 observaciones activas no se detectaron esperas ni estados desconocidos. Se detectaron el mutex conocido y su propietario en todas las ejecuciones, y falló el control que introdujo una espera durante el procesamiento. Quedan fuera las esperas breves entre muestras, las no compatibles con el observador de Windows y los plazos del DAW.

El ZIP de aceptación puede incluir ahora la prueba de cadenas de espera de Windows. La preparación comprueba los registros originales y el hash de la DLL y guarda las observaciones sin rutas de la máquina. La reproducción sin conexión recalcula las cinco ejecuciones y el control con espera insertada. Rechazó cuatro cambios en el registro, la frecuencia de muestreo, el número de ejecuciones y las esperas detectadas en el control.

Los registros del dispositivo WASAPI permiten recalcular por separado el tiempo de DSP y el margen estimado de la cola. Con una salida a 48 kHz se capturaron 300 bloques a cada frecuencia de cliente de 44,1, 48 y 96 kHz. En los 900 bloques no hubo exceso de tiempo de DSP, cola vacía ni exceso del presupuesto estimado de cola. Se envió silencio, por lo que las interrupciones audibles quedan fuera de esta prueba.

WASAPI a 48 kHz en Windows x64 envió audio durante 250 bloques en cada prueba. Los 96 000 fotogramas estéreo y sus dos márgenes coincidieron exactamente en la prueba normal, sin excesos de tiempo de DSP ni avisos de la cola. En el control, la cola se vació en el bloque 80 y ambos canales registraron cero donde se esperaba un pulso, sin excesos de DSP. El tiempo estimado a partir del paquete quedó dentro de la pausa de envío. El informe se puede comprobar con el hash del PCM. El siguiente paso es preparar una prueba de aceptación transportable. No se midió la salida física.

El ZIP de aceptación incluye la prueba normal de WASAPI y el control de bloqueo. Tras extraerlo en otro directorio, la comprobación sin conexión reprodujo ambos resultados sin iniciar el ejecutable de prueba. El empaquetador rechazó las dos capturas en orden inverso antes de escribir el ZIP.

El compresor con cadena lateral mono se comprobó durante 300 llamadas por frecuencia de cliente, a 48 y 96 kHz, con una salida WASAPI a 48 kHz. En ambas pruebas hubo cero excesos de DSP, colas vacías o excesos del presupuesto estimado de la cola. El PCM se comprobó antes del envío silencioso. El siguiente paso es capturar en bucle el PCM estéreo que depende del detector.

Con WASAPI a 48 kHz, el compresor con cadena lateral mono coincidió en los 96 000 fotogramas estéreo, incluidos los pulsos atenuados por el detector y los que conservaron su amplitud. En el control de bloqueo del envío, la cola se vació en el bloque 80 y faltó un pulso en el fotograma relativo 33 120. Ambas capturas se pueden verificar desde el ZIP de aceptación. La medición cubre el retorno de audio del proceso.

La misma prueba de cadena lateral con un cliente de 44,1 kHz en una mezcla de 48 kHz activó la conversión de frecuencia y la amplitud del primer pulso no superó la comparación exacta. El ZIP de aceptación incluye el registro de la discrepancia y la captura Float32. La reproducción desde otro directorio reprodujo la primera diferencia y rechazó un informe con su posición modificada.

La C ABI reprodujo los límites de bloque medidos en dos DAW a 44,1 kHz y su salida se comparó directamente con las llamadas CLAP conservadas. Los 8 191 fotogramas estéreo coincidieron bit por bit en ambas ejecuciones. El intercambio de canales se detectó en el fotograma 0. Desconectar el detector o retrasarlo un fotograma produjo la primera diferencia en el fotograma 1 025. El ZIP de aceptación y una biblioteca C ABI local permiten reproducir la comparación.

El anfitrión de referencia VST3 de Windows reabrió proyectos mono a 48 kHz y estéreo a 44,1 kHz en procesos nuevos. Los cuatro casos cubrieron OSTFP originales y con la ganancia del detector modificada. Las entradas principal y auxiliar activas, la salida principal, los bytes de estado tras el renderizado y 720 fotogramas PCM coincidieron al reabrir. La prueba estéreo detectó canales intercambiados, el detector desconectado y un retraso de un fotograma. La verificación rechazó cambios en el ancho auxiliar y los bytes de estado, y la reutilización del identificador de proceso.

Un DAW VST3 independiente importó dos canales principales distintos a 44,1 kHz, el detector mono y el estado guardado. Desconectó la ruta del detector antes del fader, la restauró con Deshacer y reabrió el proyecto en un proceso nuevo. Las exportaciones estéreo activa, deshecha y reabierta coincidieron exactamente con los 720 fotogramas medidos en el anfitrión de referencia. Desconectar el detector cambió la salida. Los dos bloques de estado conservaron los bytes originales en los cuatro guardados. Se rechazaron evidencias con el proceso, el punto de toma, el módulo o el estado del controlador modificados.

Se comprobó el mismo OSTFP en dos DAW VST3 independientes. Uno usó una entrada auxiliar mono y el otro solicitó una entrada auxiliar estéreo. En el segundo, el módulo de prueba dejó el segundo canal auxiliar sin conectar y rechazó cualquier muestra distinta de cero en ese canal. Los 720 fotogramas estéreo a 44,1 kHz coincidieron byte por byte en ambos anfitriones en las cuatro fases: conexión, desconexión, Deshacer y reapertura en un proceso nuevo. La evidencia conserva la identidad de cada módulo y el registro de negociación de buses. Se rechazó una comparación que presentaba los dos módulos distintos como un mismo binario.

El mismo módulo VST3 capturó la entrada auxiliar de dos DAW. Uno duplicó el detector mono en el segundo canal, con 360 fotogramas no nulos de 720. El otro mantuvo el segundo canal en silencio. La compilación de prueba aceptó el silencio o las muestras idénticas. Las capturas activa, desconectada, deshecha y reabierta en un proceso nuevo coincidieron byte por byte en los 720 fotogramas estéreo de cada fase. Se rechazaron una señal auxiliar independiente y una captura modificada con el hash recalculado.

La prueba en el host de referencia para Windows x64 también se ejecutó con el registro de entradas desactivado. A 44,1 kHz, 258 llamadas por configuración cubrieron 32 765 muestras por canal. A 48 kHz, 1033 llamadas por configuración cubrieron 131 069 muestras por canal. Las configuraciones silenciosa y duplicada coincidieron byte a byte con la PCM del detector mono. Durante el procesamiento, se observaron cero asignaciones y liberaciones de la CRT de depuración y cero aumentos de los contadores de E/S. A cada frecuencia, la calibración detectó una asignación, una liberación y una lectura síncrona. Pasaron siete pruebas de CTest y once pruebas de reproducción en Python. Quedan por verificar las esperas bloqueantes, los plazos en un DAW real y la salida física.

Se midió la reproducción por software a 44,1 kHz en dos DAW de Windows x64 con el mismo binario VST3. Se verificaron 112 llamadas de REAPER desde el fotograma 4096 y 70 de Transit desde el principio. La salida izquierda coincidió byte a byte en los 28 669 fotogramas comunes. Las llamadas más largas duraron 3,3 y 10,0 microsegundos y ninguna excedió el periodo del bloque. La extracción en otra carpeta reprodujo los resultados. Se rechazaron tres controles que alteraban la entrada del detector, la posición de reproducción o la partición de entrada.

El registro captura ambos canales de salida con los mismos límites de bloque. Con dispositivo a 48 kHz, REAPER y Transit coincidieron byte a byte con la referencia durante 32 765 fotogramas desde el principio. Las llamadas más largas duraron 4,4 y 3,7 microsegundos, respectivamente. Con reproducción por software a 44,1 kHz, ambos canales coincidieron durante los 28 669 fotogramas comunes. El ZIP de 49 archivos se verificó en otra carpeta. Se rechazó el PCM derecho alterado o recortado y la ausencia del registro del dispositivo. La captura se hizo a la salida del plug-in. La salida física y los plazos del DAW siguen pendientes.

A 48 kHz se compararon la salida VST3 y la captura WASAPI del proceso en la misma reproducción. Transit coincidió en los valores de los 32 765 fotogramas estéreo y el signo del cero fue la única diferencia binaria en el canal derecho. La salida maestra de REAPER coincidió en valores con la salida VST3. Su captura del proceso en una prueba anterior tenía 928 fotogramas menos de señal. Una repetición con captura maestra coincidió con una ganancia lineal inicial de 512 fotogramas. No hubo marcas de anomalía en el intervalo. El ZIP de 45 archivos, extraído en otro lugar, reprodujo los resultados. La comparación estricta rechazó el resultado de REAPER y se rechazaron las alteraciones en el ID del proceso y en la hora de preparación de la captura.

<a id="2026-12-18-sdk-1126を正式公開"></a>
## 2026-12-18 Publicar SDK 1.1.26

Los SHA-256 coincidieron para los seis archivos. El npm y la wheel publicados reprodujeron el ZIP de aceptación con WAV idéntico tras reabrir y deshacer.

<a id="2026-12-18-independent-distributions"></a>
## 2026-12-18 Distribuciones independientes

[Lista de publicación](../../../releases/APPROVAL.txt) · FEATURES.tsv · Keys 0.24.0 · Windows x64 MSVC · 48000 samples · energy 113.58265251 · 2/2 ZIP.

[HPSS + Portable DSP 2026.12.18-rc.1](../../../releases/receipts/Independent-2026.12.18-rc.1.json) · Prelanzamiento de GitHub · 5c1cc1f30 · Windows x64 · C 1/1 · C++ 6/6 · SHA-256 verificado · limpieza de 1.460 archivos y 318.184.008 bytes.

## 2026-12-18 Keys 0.24.0

[Instrument DSP](../../../../sdk/instrument-dsp/README.md) · C++17 · Windows x64 · Pruebas superadas. Los 30 WAV coinciden. Hubo retrasos en algunas de las 18 condiciones. Sigue medir el tiempo de CPU por separado.

<a id="2026-12-18-受入zipで復元判定からundoまで検証"></a>
## 2026-12-18 Verificar la restauración y deshacer desde el ZIP de aceptación

La compilación aislada reprodujo catorce condiciones de restauración. El mismo ZIP verificó siete entradas incorrectas con Python, JavaScript y Package C, la recuperación del preset, la reapertura y deshacer. El original y la salida existente se conservaron y el WAV recuperado coincidió.

<a id="2026-12-18-ネイティブ状態の復元を事前判定"></a>
## 2026-12-18 Evaluar la restauración del estado nativo antes de cargar

Las API Plugin de Python y JavaScript coincidieron en catorce casos, como motor ausente, formato, ID o versión distintos, bypass, estado guardado ausente y ZIP obsoleto. Las comprobaciones conservaron el OSTFP original y la identidad del estado guardado.

<a id="2026-12-18-配布zipからostfp試験を再現"></a>
## 2026-12-18 Reproducir pruebas OSTFP desde el ZIP de distribución

Con el npm y la wheel candidatos 1.1.26, siete diagnósticos de audio conservado coincidieron con Package C. El WAV recuperado coincidió al reabrir y tras deshacer. La prueba rechazó un hash ZIP incorrecto y un proyecto modificado.

<a id="2026-12-18-sdk-1126-配布候補"></a>
## 2026-12-18 Versión candidata de distribución del SDK 1.1.26

El SDK 1.1.26 unifica los diagnósticos de audio conservado y vinculaciones opacas. La distribución y compatibilidad se comprobarán con el commit candidato en tres sistemas operativos.

<a id="2026-12-18-代替音声一覧の型違いを診断"></a>
## 2026-12-18 Diagnóstico de listas de audio conservado

En Windows x64, la ABI de C, Python y JavaScript coincidieron en la ubicación de listas o entradas incorrectas. Pasaron los 31 casos de audio conservado y la reproducción del mismo WAV tras recuperar el preset.

<a id="2026-12-18-保存済み音声の範囲オブジェクトを検証"></a>
## 2026-12-18 Validación del objeto de cobertura del audio conservado

En Windows x64, la ABI de C, Python y JavaScript indicaron el mismo ID de alternativa y el mismo JSON Pointer de cobertura cuando el objeto faltaba o era texto. Pasaron los 28 controles de audio conservado y la reproducción WAV tras recuperar el preset.

<a id="2026-12-18-保存済み音声の試聴範囲を検証"></a>
## 2026-12-18 Verificación de la cobertura del audio conservado

La ABI de C en Windows x64, Python y JavaScript bloquearon la preescucha e identificaron la misma cobertura de la alternativa cuando faltaba el tick de inicio o la duración era texto. Pasaron los 26 controles de audio conservado y la reproducción tras retirar y restaurar el preset, con el mismo WAV byte a byte.

<a id="2026-12-18-付随文書の素材紐付けを診断"></a>
## 2026-12-18 Diagnóstico de vinculaciones a documentos auxiliares

La ABI de C en Windows x64, Python y JavaScript rechazaron cuatro vinculaciones no válidas a documentos supplement y metadata obligatorios u opcionales. Coincidieron la fila del manifiesto, el ID del recurso y la disponibilidad del original y de la vista de partitura. También se probó el comportamiento existente sin vinculaciones.

<a id="2026-12-18-sdk-1125-正式公開"></a>
## 2026-12-18 Publicación del SDK 1.1.25

Se publicó el SDK 1.1.25. La distribución y la aceptación nativa pasaron en Windows, Ubuntu y macOS. Las seis descargas públicas coincidieron con su tamaño y SHA-256 registrados. La versión incluye datos de aceptación de OSTFP, diagnósticos esperados e instrucciones de reproducción.

<a id="2026-12-18-sdk-1125-配布候補"></a>
## 2026-12-18 Versión candidata de distribución del SDK 1.1.25

Se preparó la versión candidata del SDK 1.1.25 con diagnósticos OSTFP, vistas previas de Notation y pruebas de saltos CLAP en hosts independientes. La especificación publicada sigue siendo 6.0.0. La distribución y la aceptación nativa usarán el mismo commit candidato en tres plataformas.

<a id="2026-12-18-ostfp紐付けの欠落と重複を診断"></a>
## 2026-12-18 Diagnóstico de vinculaciones OSTFP ausentes y repetidas

La ABI de C en Windows x64, Python y JavaScript distinguieron IDs de recursos no declarados, documentos de destino ausentes y vinculaciones repetidas. Las tres vías coincidieron en la fila del manifiesto, el ID del recurso y el motivo del rechazo, y conservaron el acceso al archivo y a la vista de la partitura. La ABI de C estricta existente rechazó los tres casos sin escribir la salida.

<a id="2026-12-18-ostfp素材種別の診断"></a>
## 2026-12-18 Diagnóstico del tipo de recurso OSTFP

En Windows x64, la ABI de C, Python y JavaScript coincidieron en la ubicación de la vinculación del manifiesto, el ID del recurso y el motivo del rechazo al asignar el tipo Expression a un recurso DSP. La DLL anterior omitió el error. Se conservaron el archivo y la vista de la partitura y se bloquearon las operaciones afectadas. También pasaron la reevaluación de recursos externos y la escucha del audio guardado.

<a id="2026-12-18-歌声合成の内部プレビュー"></a>
## 2026-12-18 Vista previa interna de síntesis vocal

A partir de develop en e5995aea7, se añadió el [Ejemplo de síntesis vocal en Python](../examples/sdk/singing/README.md) . En Windows, check.py y preview.py verificaron tres voces OSTF 6.0.0 de cinco segundos cada una, a 24 kHz y 16 bits. El Re4 inicial se estimó en 292,68 Hz con ambos timbres. Quedan por verificar la escucha y la importación en editores externos. El siguiente paso es la anticipación explícita de consonantes. La especificación y las API públicas se mantienen.

<a id="2026-12-18--保存した音声の再読込"></a>
## 2026-12-18 — Reapertura del audio guardado

C ABI 1, Python y JavaScript devolvieron el mismo código, ID del recurso y ubicación de la vinculación en tres casos con hash, tipo de medio o longitud distintos. La conservación del original y el resumen verificado de la partitura siguieron disponibles. Se bloquearon la lectura completa, la edición, la vista previa y el renderizado.

La matriz de lectores nativos exige que la recuperación trasladada y la apertura en tres lenguajes identifiquen el mismo archivo y los mismos recursos externos verificados. Comprueba que un vínculo no afecte a otro documento con el mismo ID. La evidencia de publicaciones anteriores conserva sus criterios originales. Se regeneraron los cuatro índices de API que la comprobación de Ubuntu marcó como obsoletos.

La prueba trasladada de Package C compara ahora los diagnósticos de vínculos locales pendientes con el ejemplo de scripting tras la recuperación externa. En Windows x64 pasaron cinco casos, dos controles de entrada, dos controles de solapamiento de búfer y las comprobaciones de archivos locales.

Package C ahora diagnostica las vinculaciones locales ausentes en recursos de Core, Portable DSP y Musical Expression. El caso con ID compartido devolvió tres diagnósticos sin vínculos y dos para Core y Expression tras añadir solo el vínculo de DSP. C ABI 1, Python y JavaScript coincidieron. La DLL anterior falló en esta nueva comprobación.

La evaluación de apertura de Package C informa de un recurso de Production sin vínculo tras verificar el preset y el audio externos. Para un OSTFP, C ABI 1 en Windows x64, Python y JavaScript coincidieron en el código de diagnóstico, la ruta y el ID del recurso. Se mantuvieron las identidades del original y de los recursos externos verificados. Pasaron las comprobaciones de reapertura y de deshacer.

En el mismo proceso de Transit se identificó el hilo de audio durante un ensayo y se limitó el muestreo de espera a ese hilo. Las 59 consultas duraron al menos 28,9852 ms, frente a un callback máximo de 0,2952 ms. Ninguna quedó dentro de un callback. El PCM posterior al salto coincidió con la referencia. Windows denegó el acceso al perfil WPR de mayor resolución.

El verificador de saltos acepta una observación independiente de esperas de Windows. En Null Audio, el PCM posterior coincidió con la referencia. Ninguna de las 35 muestras quedó dentro de un callback seleccionado en su propio hilo. El informe muestra la cobertura y los motivos de las muestras sin atribuir. Falta verificar las esperas del planificador.

Se repitió el salto durante la reproducción en ambos hosts con contadores calibrados. Los dos callbacks del límite registraron cero asignaciones, liberaciones e incrementos de E/S observados. En un callback posterior, Transit registró un incremento de otra E/S del proceso del host. La salida de ambos procesadores coincidió con la referencia. QPC midió el tiempo entre callbacks. Falta comprobar las causas de espera y la salida del dispositivo.

Un segundo host Windows x64 volvió a cero durante la reproducción y reprodujo los 48 000 fotogramas byte por byte con el mismo preset recuperado. La sesión de Null Audio situó los medios en el fotograma 4096. Se registraron por separado el estado del host y el reloj de proyecto del plugin. No se observó un reinicio explícito.

Un host WASAPI de Windows x64 volvió al fotograma cero durante la reproducción. Los 28 800 fotogramas anteriores y los 48 000 posteriores coincidieron byte por byte con el PCM de referencia. La traza no registró un reinicio explícito del procesador. La captura no midió asignaciones, bloqueo ni salida del dispositivo. El verificador y la guía distinguen el salto en reproducción de la parada y el reinicio.

El host de referencia CLAP de Windows x64 verificó un reinicio explícito tras cargar el preset recuperado. Sin reinicio, el historial del detector cambió el primer bloque. Tras reiniciar, los 48 000 fotogramas PCM y el preset guardado coincidieron byte por byte con bloques de 256 y 509 fotogramas. Queda por verificar el salto durante la reproducción en un DAW y esta prueba en Linux y macOS.

Se publicó SDK 1.1.24. Las verificaciones de distribución pasaron en Windows, Ubuntu y macOS. Las seis descargas de GitHub Releases coincidieron con sus huellas y tamaños verificados.

Un segundo host con WASAPI coincidió con los 48 000 cuadros de referencia al reiniciar. El verificador admite material situado en el cuadro cero del proyecto.

Un host independiente utilizó el preset recuperado, detuvo la reproducción y reinició desde el cuadro cero. Los 48 000 cuadros estéreo coincidieron con la referencia tras reiniciar. La traza no registró una llamada de reinicio de CLAP. Se rechazaron un inicio incorrecto, la falta de reinicio, el PCM alterado y un plazo incumplido.

El comando de referencia verifica el archivo mediante su huella revisada de forma independiente. Las cuatro capturas coincidieron con la referencia. Rechazó un WAV modificado, un miembro duplicado, un cuadro inicial incorrecto y un preset ausente de la declaración OSTFP.

En Windows x64, REAPER 7.86 con WASAPI y Transit 0.7.6 con Null Audio usaron el mismo OSTFP reconstruido y el mismo preset CLAP verificado. Los 48 000 cuadros estéreo Float32 a 48 kHz coincidieron byte por byte en la primera reproducción y al reabrir en un proceso nuevo. Cada prueba de REAPER abarcó 334 callbacks de 144 cuadros. Cada prueba de Transit abarcó 94 de 512 cuadros. Ningún callback excedió su plazo. En el proceso de Transit se observó un evento de otra E/S al inicio y doce al reabrir. Quedaron fuera de la medición el bloqueo y la salida física de Transit.

Se preparó la versión candidata del SDK 1.1.24. En el commit de base pasaron la compilación local de TypeScript y 26 pruebas de Notation por SDK. Quedan pendientes la verificación de distribución en tres plataformas y la publicación del commit candidato.

El OSTFP reconstruido pasó una nueva verificación SHA-256 y se restauró el preset CLAP requerido. Las ejecuciones sin conexión con bloques de 256 y 509 cuadros coincidieron con los 48 000 cuadros de referencia a 48 kHz. REAPER 7.86 coincidió en 334 callbacks al abrir por primera vez y al reabrir en un proceso nuevo. Los callbacks usaron 144 cuadros sin exceder el plazo. Hubo E/S del host en la primera ejecución. No se midió el bloqueo.

La sesión guardada de Transit y su audio se trasladaron y reabrieron con el WAV original apartado temporalmente. Los 36 000 cuadros Float32 a 48 kHz coincidieron con la salida anterior. El ejemplo rechaza un WAV ausente o una muestra alterada. Pasaron 32 pruebas de regresión. Se trasladaron cinco archivos antiguos de verificación o de Rust a E con revisión de hashes. El espacio libre en C aumentó 89 710 592 bytes.

Transit 0.7.6 abrió el mismo DAWproject directamente. Mover y deshacer restauró el intervalo de 12 000 a 24 000 cuadros, y la sesión guardada conservó la posición al reabrir en otro proceso. Coincidieron los 36 000 cuadros de ambas salidas Float32. Con la ley de panorama, el error máximo frente a la referencia fue de 2,5e-8 en ambos canales.

El audio externo del OSTFP reconstruido se exportó como DAWproject, se guardó en REAPER 7.86 y se reabrió en otro proceso. Ambas exportaciones coincidieron en los 36 000 cuadros mono PCM16 a 48 kHz, incluido el audio entre los cuadros 12 000 y 24 000 y el silencio a ambos lados. Pasaron las 31 pruebas de referencia.

El guardado de referencia combina Package C con la validación por scripts. Python y Package C coincidieron en el nuevo hash ZIP y los dos recursos de un OSTFP que requiere audio y un preset externos. Un reintento sin audio mantuvo el guardado previo. Se copiaron seis bibliotecas antiguas de Rust a la unidad E y se verificaron sus hashes. El espacio libre en C aumentó 49 319 936 bytes.

El ejemplo verifica un preset externo y reconstruye el OSTFP. Con SDK 1.1.23, Python guardó diez miembros con los bytes originales y JavaScript devolvió el mismo diagnóstico con la nueva huella. Se comprobó el rechazo de la huella anterior, los recursos ausentes o incorrectos y el destino ocupado. Se retiraron cuatro archivos intermedios de Rust de 69 233 450 bytes en total y el espacio libre en C aumentó 51 748 864 bytes.

El desarrollo se reanudó desde SDK 1.1.23. El receptor web comprueba el informe PCM, el OSTFP original, la frecuencia de muestreo y la colocación del clip antes de abrir el navegador. Las 30 pruebas y las comparaciones de Edge a 44,1 kHz y 48 kHz pasaron con el wheel público de Python instalado de forma aislada.

<a id="2026-12-17--外部プリセットの復旧再検査"></a>
## 2026-12-17 — Recuperación y repetición con presets externos

> Se publicó SDK 1.1.23. Pasaron las pruebas de distribución y compatibilidad nativa en Windows, Ubuntu y macOS. Coincidieron los tamaños y los SHA-256 de las diez descargas públicas. Tras verificar la publicación, se pausa el desarrollo automático por indicación del usuario. [Versión oficial](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.23) · [Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50043687368) · [Registro de publicación](../../../releases/receipts/SDK-1.1.23.json)

Se eliminaron 656 archivos obsoletos de la caché de compilación incremental de Rust en native-media-check y overview-proof para liberar espacio en la unidad C. Los archivos sumaban 98 404 036 bytes. Se conservaron los binarios y los registros de verificación.

Dos procesos de Edge reabrieron el DAWproject guardado desde rutas distintas y produjeron WAV idénticos. Las 88 200 muestras mono PCM16 coincidieron con la ventana revisada a 44,1 kHz. Pasaron las 29 pruebas de referencia.

El comparador PCM del host receptor admite el SHA-256 del informe de ventana. Rechaza un informe sustituido antes de abrir el audio, incluso si se sustituyen tanto el PCM incrustado como su huella. El mismo informe coincidió con las salidas guardadas del DAW independiente a 48 kHz y del receptor web a 44,1 kHz.

El candidato SDK 1.1.23 incluye recuperación de recursos externos, edición de notación y verificación de cadena lateral CLAP. La especificación sigue en 6.0.0. Las pruebas de compatibilidad abarcan las nueve operaciones estables del SDK 1.0 y la ABI existente.

Tras detectar enlaces anticuados en la CI de distribución, se regeneraron las referencias de la API de archivos de JavaScript y TypeScript. Se actualizaron en los cuatro idiomas los enlaces a líneas del ejemplo de entrega de OSTFP. Se copiaron nueve archivos de símbolos de depuración generados a la unidad E y se verificaron sus SHA-256 antes de eliminar los duplicados de C, liberando 76.001.280 bytes.

La prueba de recuperación local de dos recursos pasó en la CI de Ubuntu. La prueba posterior de entrega de preescucha esperaba el diagnóstico anterior, por lo que se actualizó para cotejar el nuevo campo con la evaluación inicial sin archivos locales. La verificación de distribución ahora exige que los tres entornos coincidan en las identidades y en las decisiones por operación.

La prueba de aceptación distribuible de Package C verifica un archivo de audio y un preset obligatorios después de moverlos. Se reprodujo en Windows fuera del árbol de código. Se conservaron las identidades del archivo y la partitura, y las operaciones dependientes pasaron de bloqueadas a pendientes de comprobaciones propias. La CI de distribución incorpora la misma prueba.

El host de referencia de Package C devuelve la identidad del archivo, el resumen de la partitura y las decisiones por operación cuando no se puede leer un recurso local. C, Python y JavaScript en Windows coincidieron si faltaba el primer o el segundo archivo, o si un archivo excedía el límite. Si el hash del archivo cambió, se rechazó la recuperación antes de abrir los recursos.

Cuando faltaba un archivo proporcionado o superaba el límite, los hosts de referencia de Python y JavaScript devolvían el ID y la posición de entrada del recurso junto a la identidad del archivo y las decisiones por operación. Con el SDK 1.1.22 publicado, conservaron el resumen de la partitura y pudieron volver a leer el mismo OSTFP tras recibir el archivo correcto.

El verificador de cadena lateral acepta eventos brutos del núcleo de Windows de la misma grabación. Comprueba el proceso, la frecuencia QPC y el intervalo registrado y selecciona automáticamente los hilos de las llamadas y de los controles positivos. WPR rechazó el inicio de la captura por falta de acceso (0x80070005). Se comprobó la conversión con datos de prueba. Queda por verificar la captura nativa durante la reproducción sostenida en el host independiente.

El ejemplo de reproducción de cadena lateral correlaciona las esperas y lecturas de archivo del núcleo de Windows con los intervalos de las llamadas cotejadas con el PCM. Excluye los eventos fuera de las llamadas seleccionadas y rechaza pérdidas, cobertura incompleta y registros que solo contienen marcadores. Queda por verificar la captura del núcleo durante la reproducción sostenida en el host independiente.

Se cotejaron observaciones independientes de espera de Windows con ocho segundos de reproducción de cadena lateral. El control de espera funcionó, pero ninguna de las 185 muestras pudo atribuirse al hilo dentro de una llamada. El resultado deja sin determinar las esperas de las llamadas. El intervalo completo de reproducción pudo verificarse cuando el PCM llegó a su límite después de detenerse. Se rechazaron una captura de reproducción parcial y muestras de otro proceso.

Un DAW independiente a 48 kHz reprodujo los ocho cambios de umbral y 384 000 fotogramas estéreo durante ocho segundos después de reabrir en un proceso separado. Las 750 llamadas de cada ejecución estuvieron dentro de los períodos de sus bloques. El hilo de audio registró cero asignaciones y liberaciones de la CRT de depuración, mientras el proceso registró 19 y 45 operaciones de E/S de otro tipo. No se midieron la E/S ni las esperas por hilo.

La comparación conservada a 96 kHz reúne cinco registros de llamadas y cuatro mezclas Float32 en un ZIP. La repetición desde otro directorio verificó las posiciones de los eventos y el PCM sin cargar los anfitriones ni el complemento. Rechazó un resumen incorrecto, un archivo adicional y las modificaciones del PCM o del registro de mediciones.

Un segundo DAW recibió el material de 96 kHz y el umbral en dBFS, y los conservó al reabrir la sesión guardada en otro proceso. Sus llamadas sin conexión de 1024 fotogramas y las de 144 fotogramas del primer anfitrión entregaron el cambio en el fotograma 21120 y coincidieron en los 14 400 fotogramas comparados. La reproducción en tiempo real con dispositivo silencioso del segundo DAW reprodujo el mismo PCM en llamadas de 512 fotogramas.

La misma prueba de umbral y liberación se ejecutó en renderizados sin conexión de un DAW independiente a 44,1 y 96 kHz. A cada frecuencia coincidieron el evento de los 220 ms y el PCM de la llamada tras volver a abrir la sesión guardada en otro proceso. El intervalo WAV Float32 de cada renderizado coincidió con la llamada. La reproducción por dispositivo permaneció a 48 kHz y su traza se rechazó como prueba para otra frecuencia.

Un DAW independiente a 48 kHz entregó el escalón en el fotograma 10560, desplazamiento 48 dentro de una llamada de 144 fotogramas. Al abrir el proyecto guardado en otro proceso se reprodujeron la posición del evento y los 7200 fotogramas PCM. El detector quedó en silencio en el fotograma 11040 y el error máximo respecto a la envolvente analítica fue de unos 1,49e-8. La prueba rechazó por separado un retraso de un fotograma y el PCM alterado.

El anfitrión CLAP de referencia en Windows x64 comprobó el cambio de umbral a los 20 ms y el cese de la entrada de detección a los 30 ms a 44,1, 48 y 96 kHz. Una llamada y varias de tamaños desiguales produjeron los mismos bytes a cada frecuencia, con un error máximo de aproximadamente 1,42e-8 frente a la envolvente analítica. Una prueba Debug separada detectó sus controles positivos y no observó asignaciones, liberaciones ni E/S síncrona en 512 llamadas por frecuencia.

La ABI de C del SDK 1.1.22 publicado para Windows x64 verificó la compresión con cadena lateral a 44,1, 48 y 96 kHz. El ataque de 10 ms y la liberación de 20 ms se expresaron en fotogramas a cada frecuencia. En bloques divididos, el cambio de curva a los 20 ms quedó al comienzo de un bloque. El PCM coincidió byte a byte entre particiones y todos los fotogramas cumplieron la tolerancia de la envolvente analítica.

Web Audio convirtió la misma fuente a 44,1 kHz en Windows x64, redondeó el final hacia abajo a [11025,38587) y no produjo cola. Se comprobaron sus límites y los 88 200 fotogramas PCM por separado del final redondeado hacia arriba y la cola de 41 fotogramas del DAW.

Se verificó una exportación a 44,1 kHz. El intervalo de 48 kHz [12000,42000) se asignó a [11025,38588) redondeando el final hacia arriba. Sin cola declarada se rechazó el fotograma 38588. Con una cola de 41 fotogramas exportada por separado, coincidió todo el PCM de 88 200 fotogramas.

Se cargó el WAV conservado en un host receptor independiente y se comparó su renderizado de 96 000 fotogramas a 48 kHz, byte a byte, con el intervalo del punto de control de JavaScript. Cambiar una muestra en silencio devolvió el fotograma absoluto discrepante.

Se cambió el lector de Python a SQLite de solo lectura. Se compararon los diagnósticos de Python y JavaScript para una ruta ausente, una base SQLite ajena, datos no SQLite, una fila ausente y UTF-8 inválido. No se crearon archivos y los bytes originales permanecieron intactos.

El lector de referencia JavaScript devuelve PCM16 para un intervalo absoluto de la reproducción guardada. Coincidió byte a byte con Python en los límites del clip, el silencio y los intervalos vacíos antes y después de deshacer.

Se publicó SDK 1.1.22. Los diez archivos públicos descargados coinciden con el candidato verificado. [Versión oficial](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.22) · [Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50003029927) · [Registro de publicación](../../../releases/receipts/SDK-1.1.22.json) · [Evidencia de aceptación de recursos externos](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.22/OSTFP-external-asset-acceptance.json) · [Material de recuperación de presets sin conexión](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.22/OSTFP-offline-preset-acceptance.zip) · [Material de restauración nativa entre hosts](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.22/OSTFP-cross-host-native-recall.zip)

Python y JavaScript coincidieron en la frecuencia de muestreo, los fotogramas y el SHA-256 del PCM16 guardado. Ambos rechazaron un intervalo alargado un fotograma con el hash de ruta recalculado y conservaron SQLite y WAV.

Se preparó la versión candidata SDK 1.1.22 con OSTF 6.0.0. Se verificarán los artefactos después de las comprobaciones del commit candidato en las tres plataformas.

El lector de JavaScript detectó mediante el SHA-256 del punto de control original un OSTFP reempaquetado con la misma revisión, recursos y WAV. Rechazó el cambio antes de abrir recursos externos y conservó ambos guardados y el WAV.

Se compararon cinco casos de recuperación de dos recursos OSTFP en la ABI de C, Python y JavaScript. La recuperación parcial preservó los bytes originales y mantuvo bloqueadas la preescucha y la renderización sin conexión. Tras la recuperación completa, ambas operaciones quedaron pendientes de sus propias verificaciones.

Las comprobaciones de distribución en Windows y Linux detectaron una línea de declaración obsoleta en el índice de API de TypeScript. Se regeneró el índice y se actualizó el enlace en los cuatro idiomas.

Se compararon los diagnósticos de apertura de la ABI de C 1 con el punto de control de reproducción de Python reabierto antes y después de deshacer, usando el mismo OSTFP y preset. Coincidieron los fallos de recursos obligatorios y la decisión de preescucha tras la recuperación. Se conservó el WAV.

Se verificó en JavaScript un punto de control de reproducción de Python mediante SQLite en modo de solo lectura. Se compararon el preset correcto, el ausente y el discrepante, la revisión obsoleta y la reapertura tras deshacer. Se conservaron los bytes de SQLite y del WAV guardado.

Se eliminaron cuatro archivos regenerables de símbolos de depuración de pruebas CLAP y se recuperaron 36 986 880 bytes en la unidad C. Las pruebas se ejecutaron en la unidad E.

El punto de control SQLite de reproducción guarda las identidades de los recursos externos verificados al abrir. Se comprobaron los mismos recursos después de reabrir y deshacer. Los recursos ausentes o diferentes dejaron intactos la selección, el PCM y la revisión del proyecto.

JavaScript comprueba nuevamente el OSTFP capturado y los recursos en el SDK antes de escribir audio conservado o estado nativo revisado en Python. Un preajuste obligatorio ausente o incorrecto se señala en el Manifest. La evaluación aprobada y los bytes del WAV guardado se conservaron íntegros.

C, Python y JavaScript informan ahora del ID, la ubicación en el Manifest, el resumen y el tamaño en bytes de los recursos verificados. En Windows se cotejaron con el mismo OSTFP el preajuste ausente, incorrecto y recuperado, el origen obsoleto y los daños. Tras recuperar los recursos siguen aplicándose las comprobaciones por operación.

Se añadió a la CI de distribución una prueba de aceptación independiente del DAW. Distingue un preajuste obligatorio ausente de uno incorrecto, comprueba la recuperación con los bytes correctos, rechaza un clip desplazado y verifica el vínculo nuevo y el PCM tras Deshacer.

Se importó en REAPER 7.86 el mismo WAV extraído de DAWproject. Los estados tras el desplazamiento y tras Deshacer se guardaron y reabrieron en procesos separados. Se rechazó el guardado desplazado. Tras Deshacer coincidieron con la exportación inicial los 96 000 fotogramas PCM mono a 48 kHz. El receptor también coteja el SHA-256 del WAV importado.

El receptor rechazó un guardado de Transit tras mover el clip del fotograma 12 000 al 24 000. Cambiar solo la posición declarada tampoco pasó la comprobación de la mezcla en el fotograma 12 005. Tras Deshacer y volver a guardar, coincidieron los 96 000 fotogramas estéreo a 48 kHz y el vínculo se verificó en otro proceso.

En Transit 0.7.6 se agregó una pista MIDI vacía, se guardó como otro proyecto y se reabrió en un proceso independiente. Se conservó la pista nueva y coincidieron los 96 000 fotogramas PCM estéreo a 48 kHz y la posición del clip. El vínculo nuevo requirió el guardado anterior y su vínculo. Se rechazó un guardado previo que no coincidía.

El receptor escribe el vínculo de sustitución tras comprobar ambos guardados nativos y el vínculo anterior. Se verificó la transferencia con dos capturas de DAW archivadas y se rechazaron vínculos de otro guardado o de un archivo de origen distinto.

El receptor de DAWproject guarda en un archivo separado el vínculo entre el OSTFP original y el proyecto nativo para verificarlo en otro proceso. Se rechazó guardar sin revisar el origen, reemplazar un registro existente y reutilizarlo con otro guardado de DAW.

El registro de entrega de DAWproject identifica los elementos del OSTFP original: partitura, documento de producción, DSP, entrada, ajustes y WAV conservado. Se volvieron a comprobar dos capturas guardadas de DAW en Windows, conservando los bytes del proyecto y el PCM y rechazando un DSP que no coincidía.

Los ejemplos de vista previa y entrega OSTFP comparten diagnósticos de guardado. En Windows se puede indicar Python para publicar en exFAT sin reemplazar archivos. Se comprobó el enlace en NTFS y la publicación, los rechazos y la concurrencia en exFAT.

El host de referencia guarda el OSTFP original y las identidades aprobadas de medios, DSP y ajustes con la selección de audio conservado. Al reabrir, rechaza otro archivo con el mismo PCM. Se verificó la reproducción de los puntos de control anteriores.

El host de referencia de OSTF Tools rechaza Apply, Undo y la recarga antes de escribir si no puede obtener los bytes de estado. Comprueba todos los dispositivos capturados al terminar Undo o la reversión para detectar una restauración incompleta.

Se comprueban directamente el JSON de callbacks y el PCM del DAW frente al OSTFP revisado. El PCM de inserción coincidió en tres reproducciones a 48 kHz de dos hosts. Se rechazaron un PCM modificado y una grabación de otra ejecución. Se probaron los límites QPC automáticos con eventos preparados.

El grabador compartido superó el control de Windows en GitHub Actions. En un DAW real se capturaron 211 callbacks y ambos controles QPC a 48 kHz y 256 tramas. El PCM de inserción coincidió con la verificación anterior. Los eventos del núcleo de esa ejecución siguen sin estar disponibles. [Evidencia de callbacks del núcleo de Windows](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49971580154)

Se vinculó la atribución del núcleo de Windows al informe de reproducción de ganancia y al OSTFP original mediante hashes. Cuatro capturas conservadas a 48 kHz de dos DAW compartieron el mismo PCM de inserción. Con eventos construidos se distinguieron esperas y lecturas de fondo y se rechazaron informes antiguos, cobertura incompleta e hilos ajenos.

La prueba controlada de Windows pasó con 5.913 hechos nativos del núcleo y sin pérdidas registradas. Distinguió las esperas y lecturas del callback y de otro hilo. El JSON conservado se puede reproducir con el verificador común. Falta probar la atribución en un DAW real.

Se añadió una prueba de aceptación en Windows para comparar las esperas y lecturas capturadas por el núcleo con sus controles y la ventana del callback. La verificación está pendiente.

Se añadió un decodificador ETL nativo y una selección acotada de hilos antes de atribuir callbacks. MSVC decodificó 1.342 eventos del ciclo de vida de hilos en un ETL QPC público, la traza parcial se rechazó y pasaron 37 pruebas Python. Windows denegó la captura en vivo del sistema en esta cuenta.

Se publicó SDK 1.1.21. Los diez archivos públicos descargados coinciden con el candidato verificado. [Versión oficial](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.21) · [Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49956295107) · [Registro de publicación](../../../releases/receipts/SDK-1.1.21.json) · [Evidencia de aceptación de recursos externos](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.21/OSTFP-external-asset-acceptance.json) · [Material de recuperación de presets sin conexión](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.21/OSTFP-offline-preset-acceptance.zip) · [Material de restauración nativa entre hosts](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.21/OSTFP-cross-host-native-recall.zip)

Se preparó SDK 1.1.21 con reapertura y comparación PCM sin conexión en dos hosts, diagnóstico de esperas en Windows y efectos Portable DSP independientes. La CI comprueba el candidato exacto en tres plataformas frente a SDK 1.1.20.

Otro DAW independiente guardó y reabrió el mismo OSTFP editado con su preset obligatorio restaurado a 48 kHz. Coincidieron los 30.000 valores de ganancia y el estado posterior a la automatización. Cada host produjo el mismo PCM antes y después de reabrir. Las salidas PCM24 y Float32 difirieron como máximo en un código PCM24 en los 42.128 fotogramas. La verificación rechazó reutilizar el mismo host y alterar el preset, la ganancia o la forma de onda.

Un DAW independiente renderizó a 48 kHz la ruta nativa recuperada del OSTFP editado. Su estado inicial coincidió con los bytes aprobados. Los 30.000 valores de ganancia, el estado posterior y el PCM24 estéreo coincidieron al reabrir en otro proceso. Los dos renders quedaron a una unidad PCM24 de la referencia. Se rechazaron el WAV obsoleto, un preset erróneo y las alteraciones de estado y PCM. También pasó la reproducción de la evidencia anterior.

El ejemplo de recepción OSTFP separa la preparación del estado nativo de la comparación del WAV de sustitución. Tras recuperar el preset obligatorio, prepara el estado con el plan de ganancia actualizado y rechaza el WAV obsoleto. Pasaron las 47 pruebas de regresión, con la publicación JavaScript en NTFS y la restauración nativa en un host CLAP recompilado. Falta verificar la carga del estado y la reproducción en un DAW independiente.

Se añadió un conversor de eventos decodificados del kernel de Windows a intervalos de callback. Las lecturas pertenecen al hilo iniciador y las esperas terminan cuando el hilo queda listo. La comprobación rechaza pérdidas, eventos sin pareja, IDs reutilizados y cobertura incompleta. Pasaron las 35 pruebas de regresión. La captura y decodificación de ETL del kernel en un DAW real siguen sin verificar.

El proceso de prueba de Windows registró eventos ETW de espera y lectura y los cotejó mediante marcas QPC sin convertir. La reproducción encontró una espera y una lectura en la callback, más una lectura simultánea en otro hilo. No se perdieron eventos ni búferes. Pasaron la compilación de MSVC con advertencias como errores y las 32 pruebas de regresión. Sigue pendiente comprobar eventos de kernel en un DAW en funcionamiento.

El observador independiente de Windows ya permite seleccionar un hilo. La compilación con MSVC sin advertencias detectó una espera controlada, conservó el muestreo del proceso y rechazó hilos ajenos o terminados. Pasaron las 30 pruebas de regresión. En las capturas del host, las consultas al hilo de callback tardaron 41,2 ms en la primera reproducción y 38,4 ms al reabrir. Las callbacks más largas duraron 133,1 µs y 155,2 µs. La próxima prueba evaluará la medición por eventos para callbacks cortas.

El informe independiente de esperas de Windows ahora explica por qué una consulta no pudo asociarse con una callback. De 44 consultas para 89 callbacks del material conservado, 43 correspondieron a otros hilos y una quedó fuera de la reproducción. Pasaron las 29 pruebas de regresión de reloj y observación de esperas. La siguiente ejecución centrará el muestreo independiente en el hilo de las callbacks del host.

Se publicó SDK 1.1.20. Los nueve archivos públicos descargados coinciden con el candidato verificado. [Versión oficial](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.20) · [Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49936672818) · [Registro de publicación](../../../releases/receipts/SDK-1.1.20.json) · [Evidencia de aceptación de recursos externos](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.20/OSTFP-external-asset-acceptance.json) · [Material de recuperación de presets sin conexión](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.20/OSTFP-offline-preset-acceptance.zip)

La primera ejecución candidata de SDK 1.1.20 rechazó las capturas de sidechain de 1.1.19 por la diferencia de versión. La comprobación conserva la versión registrada y verifica archivo, preset, medios y PCM para recibos compatibles. Las pruebas publicadas de CLAP y VST3 pasaron con el wheel 1.1.20 aislado.

Se preparó SDK 1.1.20. Ambos paquetes locales indicaron la versión candidata al cargarlos en aislamiento. Siete regresiones del receptor pasaron con el wheel instalado. La recuperación nativa de AU también pasó en macOS. La publicación requiere los resultados de distribución y compatibilidad del commit candidato en los tres sistemas operativos.

Se añadieron pruebas de presets AU externos obligatorios. En Windows se reconstruyeron cinco entradas de referencia a partir de una captura de macOS. Los rechazos identificaron el recurso y su ubicación en el Manifest. Con autorización, el PCM calculado coincidió a 44,1 y 48 kHz. Se rechazó la verificación sin autorización. La lectura del estado AU y el PCM nativo quedan para el CI de macOS. La recuperación CLAP y las comprobaciones de API corregidas pasaron en tres sistemas.

En el [CI de distribución 49929734176](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49929734176), los hosts de referencia de Linux, macOS y Windows restauraron el preset y renderizaron el mismo OSTFP generado en Linux. La ejecución conserva el original y los tres informes. La [ejecución 49931019004](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49931019004) incluye la corrección de la referencia de API de Python. Se retiraron de la unidad E 76.506.647 bytes de archivos y copias temporales del índice.

La prueba de recuperación de Linux pasó en el flujo de distribución de tres plataformas. La comprobación de distribución se detuvo porque un enlace de ejemplo de la API de Python apuntaba a una línea antigua. Al regenerar la referencia cambió solo ese enlace y se superó la comprobación del generador.

Se añadió la repetición entre plataformas de un OSTFP con un preset CLAP obligatorio. Windows x64 con SDK 1.1.19 rechazó el preset ausente o incorrecto y la identidad de archivo antigua. El preset autorizado produjo 48.000 fotogramas idénticos a la referencia en bloques de 256 y 509 sin cambiar el archivo. El CI transfiere el OSTFP generado en Linux a macOS y Windows.

El verificador CLAP distingue eventos en el hilo de audio, coincidencias temporales en otros hilos del mismo host y otros procesos. Pasaron 16 pruebas de regresión. Windows denegó el acceso (5) al activar el proveedor de archivos filtrado por proceso. Se detuvo la sesión privada y se retiró de la unidad E su ETL temporal de 65.536 bytes. Aún hace falta un equipo Windows con acceso al proveedor para capturar eventos calibrados.

Un muestreador independiente de cadenas de espera de Windows se ejecutó durante la reproducción CLAP por WASAPI. El PCM y el control de exclusión mutua pasaron antes y después de reabrir. Ninguna de las 48 o 50 consultas coincidió por hilo e intervalo completo con las 101 llamadas seleccionadas. Se pueden relacionar muestras de espera o eventos con el intervalo PCM. La captura calibrada de planificación y E/S queda pendiente.

En un segundo host Windows x64, las llamadas de audio y la salida del proceso WASAPI coincidieron en los 48.000 fotogramas antes y después de reabrir. El error máximo de la salida digital fue 1,93 × 10⁻⁹ al volumen observado. El verificador registra ambos extremos QPC y rechazó cuatro entradas alteradas, incluido un canal modificado. El paso siguiente es contrastar E/S con los intervalos de audio mediante observación independiente.

Tras restaurar un preset CLAP obligatorio con SDK 1.1.19, el host WASAPI de Windows x64 coincidió con 48.000 fotogramas a 48 kHz. La mayor de 334 llamadas duró 305,1 µs, dentro de los 3 ms del bloque. El CRT de depuración calibrado no registró asignaciones ni liberaciones. El proceso registró una escritura y otra operación de E/S, de origen y bloqueo desconocidos. Las cuatro ediciones incluyen los comandos; queda probar otro host.

<a id="外部プリセットの復旧をvst3の参照ホストと独立dawで確認"></a>
## Verificar la recuperación del preset externo en un host VST3 de referencia y un DAW independiente

El host VST3 de referencia en Windows x64 restauró el estado en dos procesos con programa estéreo y detector mono. Coincidieron el bus auxiliar y los 2.400 fotogramas PCM. El DAW independiente usó programa y detector mono. Coincidieron la ruta activa, la desconexión, deshacer y la reapertura en otro proceso, con audio a la izquierda y silencio a la derecha. Ambos casos tienen material de aceptación separado y requieren volver a autorizar el preset local. Pasaron 18 pruebas de sidechain en Windows.

<a id="独立dawで外部プリセットを復旧しサイドチェーンを再読込"></a>
## Restaurar un preset externo y reabrir una ruta de sidechain en un DAW independiente

Un DAW independiente en Windows x64 restauró un preset distinto del predeterminado y probó la conexión, la desconexión, deshacer y la reapertura en un proceso nuevo. Los 2.400 fotogramas PCM estéreo a 48 kHz coincidieron con sus referencias en cada etapa. Los hashes WAV variaron. Las rutas del ZIP son portables. En otro directorio, la repetición rechazó el preset sin autorización y comparó las capturas tras autorizarlo.

<a id="外部ホストのサイドチェーン受け渡し記録からプリセットを再照合"></a>
## Volver a verificar el preset en el recibo de sidechain del host externo

El recibo de preparación para el host externo registra las identidades del preset y del dispositivo. La repetición vuelve a exigir autorización local explícita. Pasaron 23 pruebas en Windows. El PCM de referencia preparado por la CLI coincidió con los cuatro fotogramas medidos anteriormente en el host CLAP real. Se rechazaron la falta de autorización, otro ID, cambios de bytes y alteraciones del recibo o estado guardado. Sigue pendiente una nueva captura en un DAW independiente.

<a id="外部プリセットを照合して保存済みサイドチェーンを試聴"></a>
## Audicionar una ruta de sidechain después de comprobar un preset externo

El host de referencia comprueba primero la identidad del OSTFP y compara el preset local con el estado vinculado del dispositivo. Siete pruebas de regresión pasaron en Windows. El host CLAP real rechazó la audición sin preset. Tras restaurarlo, el estado y cuatro fotogramas de PCM estéreo coincidieron con bloques de 1 y 3. Una identificación obsoleta detuvo la lectura antes de abrir el preset, y ambos archivos conservaron sus bytes. Se actualizó la guía en cuatro idiomas.

<a id="clap参照ホストでリージョン選択の失敗位置を報告"></a>
## El host CLAP de referencia localiza una selección de región fallida

Si el ID no corresponde a una región de audio guardada, el receptor identifica el miembro Production y el ID solicitado. Si falta el documento Production, señala la lista de documentos del manifiesto. Conserva el OSTFP cotejado y se detiene antes de cargar un dispositivo. SDK 1.1.19 instalado en Windows superó tres pruebas: diagnóstico de región ausente, recuperación de un preset externo y orden y procesamiento CLAP reales. Un archivo de prueba con el miembro Production trasladado confirmó su ruta. Se actualizó la guía en cuatro idiomas. El cambio se mantiene separado del candidato fijado.

<a id="sdk-1119の公開候補を準備"></a>
## Preparar la versión candidata del SDK 1.1.19

Se publicó SDK 1.1.19. Los ocho archivos públicos descargados coinciden con el candidato verificado. [Versión oficial](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.19) · [Distribución CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49907170452) · [Registro de publicación](../../../releases/receipts/SDK-1.1.19.json) · [Evidencia de aceptación de recursos externos](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.19/OSTFP-external-asset-acceptance.json)

El SDK 1.1.19 candidato reúne la entrega de estado y audio conservado, el orden guardado de CLAP, la recuperación de presets y la optimización del compresor con señales muy bajas. La publicación exige compatibilidad con el SDK 1.0.0 y el SDK 1.1.18 publicado, y resultados de distribución del commit candidato en las tres plataformas.

<a id="サイドチェイン圧縮器の極小信号域の計算を削減"></a>
## Reducir los cálculos repetidos de ganancia con entradas auxiliares muy bajas

Se reutilizó la ganancia dentro del bloque por debajo del mínimo del detector y se recalculó tras los eventos de curva. En Windows x64 se ejecutaron 16 pruebas de CTest y las pruebas Python y WAV de la ABI C. Un ejemplo estéreo de 8.191 fotogramas a 44,1 kHz produjo PCM idéntico en la versión CLAP anterior y nueva, Python, JavaScript y la ABI C. La mediana con entradas subnormales bajó de 13,9 a 6,2 µs a 48 kHz con 256 fotogramas, y de 3,6–3,7 a 1,6 µs a 44,1 kHz con 64. Ambas configuraciones conservaron bloques que superaron su período. El validador CLAP independiente local aprobó 32 casos, incluido el que había advertido.

<a id="外部プリセットを補って複数デバイスの処理可否を再判定"></a>
## Reevaluar una cadena de varios dispositivos tras suministrar un preset externo

Con el mismo OSTFP, el receptor rechazó un preset requerido ausente, un hash incorrecto y una asignación a otra instancia. Al suministrar el archivo correcto coincidió el estado guardado del dispositivo. El anfitrión CLAP de referencia en Windows x64 coincidió en 30.000 fotogramas estéreo a 48 kHz con una captura anterior de un DAW independiente en el orden guardado. Se añadió la declaración del preset al archivo y se reutilizó la captura anterior.

<a id="同種のclapを複数並べたときの保存順と状態を照合"></a>
## Comprobar el estado y el orden de efectos CLAP repetidos

En Windows x64, dos slots activos de ganancia CLAP restauraron estados distintos y procesaron la entrada en el orden guardado, omitiendo un slot en bypass. Un DAW independiente en el mismo orden coincidió con el PCM estéreo de referencia durante 30.000 fotogramas a 48 kHz. La exportación invertida mostró la primera diferencia en el canal izquierdo en el fotograma 12.002. La prueba también confirmó que el rechazo del segundo estado identifica el dispositivo y su posición y no informa de un PCM completo.

<a id="独立dawで保存再オープンしたゲイン処理を照合"></a>
## Verificar la ganancia nativa tras guardar y volver a abrir en un DAW independiente

Un DAW independiente en Windows x64 usó el estado del mismo OSTFP y el recorte WAV desde el fotograma de entrada 11. Su primera exportación a 48 kHz y la posterior al guardado y reapertura en otro proceso coincidieron con el PCM estéreo de referencia desde el fotograma 12.000 hasta el 41.999, con silencio fuera de la región en 42.128 fotogramas. La prueba negativa añadió una muestra en el canal derecho justo antes del inicio y comprobó la ubicación indicada.

<a id="状態復元とネイティブのオフライン信号処理を個別に確認"></a>
## Comprobar por separado la restauración y el procesamiento sin conexión

Se recompiló el anfitrión CLAP de referencia en Windows x64 y se procesaron 30.000 fotogramas a 48 kHz desde el fotograma 11 del WAV revisado, con bloques de 127 y 256. Ambos canales coincidieron con la referencia de ganancia. El ejemplo con automatización lineal restauró el estado e indicó que la comparación quedaba fuera de alcance. La prueba también confirmó la entrega del WAV tras el rechazo de estado. Se regeneraron las ubicaciones de referencia de la API Python que el CI anterior marcó como obsoletas.

<a id="実clapの状態復元結果で代替音声を選択"></a>
## Seleccionar el audio conservado con un resultado real de restauración CLAP

Se compilaron Portable DSP y el anfitrión de referencia CLAP en Windows x64. El efecto de ganancia aceptó un estado y rechazó otro. Solo el rechazo generó un registro nuevo y la entrega confirmó el WAV revisado preservando el OSTFP. Un fallo de inicio no creó registros y se conservó cualquier registro existente. La prueba cubre la restauración del estado.

<a id="検出はできても復元できないエフェクトの代替音声"></a>
## Usar audio conservado si el efecto detectado no puede restaurarse

Tres pruebas en Windows verificaron que Python preparaba el WAV conservado a partir del fallo de restauración registrado por el anfitrión, y que JavaScript confirmaba el mismo hash de aprobación y los mismos bytes. Un registro obsoleto bloqueó ambas rutas. JavaScript tampoco creó la salida si el registro cambió tras aprobarlo. La prueba suministró el registro de fallo y no cargó un complemento real.

<a id="必須プリセット復旧後に代替音声とネイティブ状態を個別に判定"></a>
## Comparar la entrega de audio y estado nativo tras recuperar un preset obligatorio

Se añadió al ejemplo receptor la evaluación de cada ruta. Tres pruebas en Windows comprobaron el rechazo de ambas sin el preset requerido, la entrega del WAV tras recuperar el preset, la preparación del estado nativo con un inventario y mapeo compatibles, y el efecto aislado de un mapa de automatización no disponible. El hash aprobado permitió confirmar la entrega sin modificar el OSTFP ni las entradas anteriores.
