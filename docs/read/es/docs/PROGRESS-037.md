<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-037.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-037.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-037.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-037.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../PROGRESS.md)


[Vista previa de detección de pentagramas 0.1.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[Todos los registros](PROGRESS.md) · 3601–3700

> Se conserva el registro original de mediciones. Los enlaces llevan a los procedimientos y condiciones de prueba en cada idioma.

## 2026-12-20 · mano から「あの」への声帯音源と音量

develop 22a4f12ca860839e308975409b398f74aeae2f09 · OSTF 6.0.0 offline-singing/0.2

[比較例](../../../../examples/sdk/offline-singing/check_open_release.py) の生成と --verify を実施。extended の主旋律で /o/ 末尾の突出が0.986 → 0.223 dB、下声で0.570 → 0.225 dB。声帯音源の気流ノイズ対周期成分比が約2.7 dB上昇。試作中の識別子変更で一度全体合成になったため、版をそろえて再生成し partial/reused と全体の一致を確認。位相、ノイズ列、途中再開、既存版一致、6本のRMS差0.001 dB未満、リンクを確認。聴感未評価。次は PYTHONPATH=sdk/python/src で `py -3 examples/sdk/offline-singing/check_open_release.py open-next` を実行し、/a/ のカーブと音量、共鳴処理後の息の寄与を調べる。

## 2026-12-20 · 長い鼻音の音程と閉鎖区間

develop 344abf8b20654ffcea8f4cf583dd8066d2d858db · OSTF 6.0.0 offline-singing/0.2

[比較例](../../../../examples/sdk/offline-singing/check_nasal_duration.py) の high_line を生成し --verify を実行。MIDI 70 → 60 の /n/ で2配役・2語とも局所音程差RMSが縮小。続く母音の最初の60 msの音量差は最大0.0091 dB未満。内部試験は20条件で冒頭と区間全体の差が縮小、26条件でPCM不変。短い下行で局所推定が不安定なため範囲外の対照はPCM比較。声帯励振、途中再開、差分と全体の一致、A/B 6本のRMS差0.001 dB未満、リンクを確認。聴感未評価。次は PYTHONPATH=sdk/python/src で `py -3 examples/sdk/offline-singing/check_nasal_duration.py duration-next` を実行し、mano から「あの」への母音の切り替わりと息の成分を比較する。

## 2026-12-20 · 下行する鼻音の音域別検証

develop 98c36988a7c4a6b1df14ad03f95383bcd7c8c090 · OSTF 6.0.0 offline-singing/0.2

[比較例](../../../../examples/sdk/offline-singing/check_crossing_range.py) で2配役を生成。--nasal-crossing-v2 の内部試験24条件で5～55 msの音程差RMSが24.161 → 23.623セント。別途実行した14条件でも同区間は改善。70 → 60 の冒頭5～20 msは両シンガーで約0.9セント悪化。範囲外8条件、従来版、途中再開、差分と全体の一致、A/B 6本のRMS差0.001 dB未満、リンクを確認。聴感未評価。次は PYTHONPATH=sdk/python/src で `py -3 examples/sdk/offline-singing/check_crossing_range.py range-next` を実行し、70 → 60 と隣接音程の鼻音長、閉鎖時と母音の音量を比較する。

## 2026-12-20 · 下行する鼻音の共鳴

develop 4a67a3d1ce8b45b072299d65744182dfdd7ac74d · OSTF 6.0.0 offline-singing/0.2

[比較例](../../../../examples/sdk/offline-singing/check_nasal_crossing.py) で生成と --verify を実施。純音、声帯パルス、出力PCMを同じ位相で比較。MIDI 67 → 60 の /n/ で「なみのね」と mano の配役交換を含む4例とも最大差・RMS差が縮小。最大差は44.56 → 33.43セント。前半に差が増す点もある。主旋律不変、途中再開、差分と全体の一致、従来版との一致、A/B 6本のRMS差0.001 dB未満、リンクを確認。聴感未評価。次は PYTHONPATH=sdk/python/src で `py -3 examples/sdk/offline-singing/check_nasal_crossing.py crossing-next` を実行し、隣接音程で前半の差と音量を調べる。

## 2026-12-20 · 鼻音内の上行と下行

develop aeb5c235a4ae1b9d1dbfb01dcf3b7322f53c4b9f · OSTF 6.0.0 offline-singing/0.2

[実行例](../../../../examples/sdk/offline-singing/check_nasal_slope.py) で生成、--verify、配役交換、途中再開、差分と全体の一致、従来の no-arrival との同一性、リンク、A/B 6本のRMS差0.001 dB未満を確認。mano の /n/ でパルスの最大変化速度が上行12.00 → 10.69、下行16.80 → 14.97セント/ms。母音開始時の位相差は10億分の1周期未満。PCM局所推定とパルスの差は処理後最大40.53セント。聴感未評価。次は PYTHONPATH=sdk/python/src で `py -3 examples/sdk/offline-singing/check_nasal_slope.py slope-next` を実行し、下行時の差を音源と共鳴処理に分けて調べる。

## 2026-12-20 · mano と「あの」の /n/ から /o/ への移行

develop 6889d01538a5c5977337ef42cfce836225d3f74e · OSTF 6.0.0 offline-singing/0.2

[実行例](../../../../examples/sdk/offline-singing/check_no_arrival.py) の生成と --verify、単独指定、ma の --verify、リンク、A/B 4本のRMS差0.001 dB未満を確認。2配役・2声部・5箇所のうち14箇所で補正。compact 主旋律の mano で突出が2.161 → 1.159 dB。20箇所で母音からの再開が一致し、差分と全体も一致。母音開始25 ms後の音程誤差は最大約0.158セント。鼻音開始20 ms後は一部が局所推定器の探索範囲外で、聴感も未評価。次は PYTHONPATH=sdk/python/src で `py -3 examples/sdk/offline-singing/check_no_arrival.py no-next` を実行し、鼻音内の上行・下行を声帯パルス位相と照合する。

## 2026-12-20 · mano の母音の入り口

develop cada49509278280dc9ae9e6e1045b848360ef02e · OSTF 6.0.0 offline-singing/0.2

[実行例](../../../../examples/sdk/offline-singing/check_ma_arrival.py) の生成と --verify、単独指定、既存 mi の --verify、リンク、A/B 4本のRMS差0.001 dB未満を確認。--ma-arrival は extended の /a/ 冒頭の突出を 0.984 → 0.617 dB、配役交換時は 1.038 → 0.644 dB に抑えた。compact は波形不変。声帯パルス位相、母音からの再開、差分と全体の一致を確認。先読みは単独で4224フレーム増え、mi 併用時は追加なし。聴感未評価。次は PYTHONPATH=sdk/python/src で `py -3 examples/sdk/offline-singing/check_ma_arrival.py ma-next` を実行し、mano と「あの」の /a n o/ を比較する。

## 2026-12-20 · 二声の母音末尾から次の鼻音へ

develop 210653e310b9c89b0ddc233ae9ad44b3bff77325 · OSTF 6.0.0 offline-singing/0.2

[比較例](../../../../examples/sdk/offline-singing/check_phrase_balance.py) の生成と --verify を実行。--linked-unison の固定60 msの戻しを減衰に追従させ、末尾の上昇が mi で1.891 → 0.811 dB、no で1.341 → 0.367 dB。次の子音以降は一致。配役交換、差分と全体の一致、A/B 6本のRMS差0.001 dB未満、リンクを確認。聴感未評価。次は PYTHONPATH=sdk/python/src で `py -3 examples/sdk/offline-singing/check_phrase_balance.py linked-next` を実行し、各声部の mano の /m/ から /a/ への音量と音程を測る。

## 2026-12-20 · 長音後の二声の歌い出し

develop 273761b55e4c7d0a64e09c103881799da5c67e07 · OSTF 6.0.0 offline-singing/0.2

[比較例](../../../../examples/sdk/offline-singing/check_phrase_balance.py) の生成処理と --verify、duet_preview.py --linked-unison、案内リンクを確認。前の母音終了30 ms前と次の母音開始20 ms後の差が /no/ で 2.104 → 0.604 dB、/mi/ で 5.402 → 3.902 dB。先行子音前の285、1000フレームと元の声部・ミックスを保持。配役交換、差分と全体の一致、A/B 6本のRMS差0.001 dB未満を確認。聴感評価は未実施。次は PYTHONPATH=sdk/python/src で `py -3 examples/sdk/offline-singing/check_phrase_balance.py linked-next` を実行し、mi から mano への音量の戻りを調べる。

## 2026-12-20 · 二声で伸ばす母音の音量

develop · 2d53c4ca53b7f2ee5039e2f1f50f68dd3c0fe9b2 · OSTF 6.0.0 offline-singing/0.2。
[duet_preview.py の --sustain-level](../examples/sdk/offline-singing/phrase-v5.md) で同じ音高・時刻・母音の持続区間を最大 2 dB 補正。元の声部と mix.wav は維持。「青」の /o/ の中央で声部の電力和を基準にした最小相対電力は −1.548 → −0.687 dB、交換後 −1.889 → −0.892 dB。生成、--verify、差分と全合成の試聴結果一致、3帯域、無音・逆相・不一致・カーブの除外、CLI とリンクを確認。聴感と実時間は未評価。
次は PYTHONPATH=sdk/python/src で `py -3 examples/sdk/offline-singing/check_sustain_level.py duet-next` を使い、同音の長音から次のフレーズに移る音量変化を測る。

## 2026-12-20 · mi mano の唇の開き

develop · 69d7b4a1d8d0a2f20b4c6818fdfdee8bf857a1c4 · OSTF 6.0.0 offline-singing/0.2。
[continuous.py の --mi-arrival](../examples/sdk/offline-singing/phrase-v5.md) は先読みを 88 ms 延長し、再開形式に +mi-arrival/1 を追加。二声の /i/ 冒頭の上振れは 1.659 → 0.874 dB、交換後 1.669 → 0.883 dB。生成と --verify、24音高条件（13変更、11同一）、なみの波形、休符、位相、PCM 音程、鼻音と母音からの再開、差分合成、比較 WAV、依存エラー、リンクを検証。check_tap_arrival.py --verify も通過。聴感・実時間は未評価。
次は PYTHONPATH=sdk/python/src で `py -3 examples/sdk/offline-singing/check_mi_arrival.py mi-next` を使い、鼻音から続く同音の二声で位相と音量の関係を調べる。

## 2026-12-20 · 休符後の no と mi

develop · a749515558ee90ae0208249831f22cfc5338e896 · OSTF 6.0.0 offline-singing/0.2。
[continuous.py の --pickup-slide](../examples/sdk/offline-singing/phrase-v5.md) で 60 ms 未満の休符を挟む別フレーズの先行鼻音に直前の音高を一部反映。2シンガー・2声部で鼻音開始20 ms 後の PCM 推定偏差は −42.04～−37.35 セント、母音開始25 ms 後は絶対値最大 0.21 セント。生成、休符の無音、途中再開、差分と全合成の一致、比較 WAV、下降・指定カーブ・情報欠落などの内部試験、依存エラーとリンクを確認。聴感・実時間は未評価。
次は PYTHONPATH=sdk/python/src で `py -3 examples/sdk/offline-singing/check_pickup_slide.py pickup-next` を基準に短い休符後の /m/ → /i/ での音量上昇を測る。

## 2026-12-20 · 長音から短い休符へ

develop · b4f6f44776dc5c0f02bfcb5bb1fb86e9b33e5a0b · OSTF 6.0.0 offline-singing/0.2。
[continuous.py の --close-phrases](../examples/sdk/offline-singing/phrase-v5.md) で 60 ms 未満の休符に合わせて語尾の下降と減衰を弱める。extended 主旋律の終了60 ms 前から9 ms 前の音量低下は 285 フレーム休符で 6.641 → 0.474 dB、1000 フレームで 6.822 → 1.461 dB。休符なしと1フレーム休符では終了9 ms 前の差が最大 1.44 dB 残る。生成と --verify、休符内の無音、0・60・250 ms の PCM 一致、シンガー交換、途中再開、差分合成、比較音声、依存エラー、リンクを確認。聴感と実時間は未検証。
次は PYTHONPATH=sdk/python/src で `py -3 examples/sdk/offline-singing/check_close_phrases.py close-next` を基準に、短い休符後の /n m/ の音量と音程を調べる。

## 2026-12-20 · 長音の強弱と語尾

develop · e3a5592bd9205e72b54bf2e2654f3ae620357b15 · OSTF 6.0.0 offline-singing/0.2。
[continuous.py の --phrase-v5](../examples/sdk/offline-singing/phrase-v5.md) に既存の発音処理と長音の強弱、ビブラート、休符と曲末に応じた下降を統合。独立母音の 400～600 ms で徐々に揺れを強める。生成と --verify で日西3フレーズ、シンガー交換、35セントの指定カーブ、途中再開、差分合成、比較 WAV を確認。主旋律の 600 ms 前後で1フレーム変更時の最大偏差の変化は約 0.0008 セント。extended 主旋律の語尾40 ms 前の PCM 推定偏差は −12.48、−14.48、−19.63 セント。リンクと併用不可エラーも確認。聴感・実時間は未評価。
次は PYTHONPATH=sdk/python/src で `py -3 examples/sdk/offline-singing/check_phrase_v5.py phrase-next` を基準に、長音後の短い休符とレガートの境界を測る。

## 2026-12-20 · 短い弾き音の時刻編集

develop · 60eacdc49baa7baee32bb191a04c36b3347ea7ea · OSTF 6.0.0 offline-singing/0.2。
[continuous.py の比較例](../examples/sdk/offline-singing/phrase-v4.md) の --tap-arrival と --tap-approach を併用。iré の /ɾ/ 直前からの上振れは主旋律で 5.695 → 3.303 dB、交換後 6.405 → 4.008 dB。各シンガー・各モードで13種類の長さを測定し、28 ms 前後で1フレーム動かしたときの母音開始時の差は最大 0.00166 dB。音素時刻変更は主旋律全合成、音高変更は差分合成。下声を再利用して全合成と一致。位相、途中再開、比較音声、check_repeated_taps.py、リンクも確認。聴感と実時間は未検証。
次は PYTHONPATH=sdk/python/src で `py -3 examples/sdk/offline-singing/check_tap_span.py tap-span-next` を用い、日西混在の通し歌唱でフレーズ全体の強弱と音程変化を調べる。

## 2026-12-20 · iré と「そら」の弾き音

develop · 071a275e49addf970029b72c8d066db5ad576270 · OSTF 6.0.0 offline-singing/0.2。
[continuous.py の比較例](../examples/sdk/offline-singing/phrase-v4.md) に --tap-arrival を追加。先読みを 74 ms 延長し、再開形式に +tap-arrival/1 を追加。iré の /e/ 冒頭の上振れは主旋律で 1.744 → 1.035 dB、交換後 2.540 → 1.332 dB。「そら」の波形は一致。生成と --verify、70内部条件（41変更、29同一）、位相、両母音の再開、差分と全合成の一致、依存指定エラー、リンクを確認。聴感と実時間は未検証。
次は PYTHONPATH=sdk/python/src で `py -3 examples/sdk/offline-singing/check_tap_arrival.py tap-next` を基準に、舌が触れる前の音量変化を /ɾ/ の長さを変えて調べる。

## 2026-12-20 · no me iré、あのそら

develop · e65d0b65bd11100e79a2684b3dc9a68429e68633 · OSTF 6.0.0 offline-singing/0.2。
[continuous.py の比較例](../examples/sdk/offline-singing/phrase-v4.md) に --ei-level を追加。/e/ 末尾の低下を測り /i/ の再開情報に補正量を保持。主旋律の低下は 7.802 → 4.654 dB、交換後 7.274 → 4.968 dB。下降する下声の PCM 一致、位相、/i/ からの再開、差分と全合成の一致、26音高条件、依存フラグエラー、リンクを確認。聴感、実時間、一般の多言語対応は未評価。
次は PYTHONPATH=sdk/python/src で `py -3 examples/sdk/offline-singing/check_me_ire.py me-ire-next` を用い、iré の /ɾ/ と強勢母音への移行を調べる。

## 2026-12-20 · 「波へ」の /i e/

develop · 7a1de4d0558aee4eca11508dd01e078239ed6b43 · OSTF 6.0.0 offline-singing/0.2。
[continuous.py の比較例](../examples/sdk/offline-singing/phrase-v4.md) で --clarify-e の短い母音を第2・第3倍音に合わせて調整。単独指定で先読み 15360 フレーム、48 kHz。シンガー交換を含む4条件で「み」「へ」の中央の5帯域距離が従来値と無補正値を上回り、母音全体の音量差は無補正比 0.08 dB 未満。逆順の /m e i/ で距離が縮む例を確認し、/i/ の直前は従来の補正に戻した。内部20条件の波形一致、位相、差分合成と全合成の一致、比較 WAV、案内リンクを確認。聴感と実時間は未評価。
次は PYTHONPATH=sdk/python/src で `py -3 examples/sdk/offline-singing/check_front_vowels.py front-next` を基準に、逆順の /e i/ を発音付きスコアで比較する。

## 2026-12-20 · なみのねの /e/

develop · b71e075cc8b558f3c5fc56dd33b86bd0f5c92a60 · OSTF 6.0.0 offline-singing/0.2。
[continuous.py の比較例](../examples/sdk/offline-singing/phrase-v4.md) の --clarify-e で /e/ の中央を補正。4声部条件で /a i o/ への最小5帯域距離が増え、母音全体の音量差は 0.05 dB 未満。位相、境界、他音素 PCM、20音高条件、比較 WAV、リンクを検証。冒頭の音高編集では主旋律を全合成し、後半のカーブ編集では差分合成。いずれも下声を再利用し、新規合成と一致。聴感、一般の多言語対応、実時間は未検証。
次は PYTHONPATH=sdk/python/src で `py -3 examples/sdk/offline-singing/check_vowel_contrast.py contrast-next` を基準に、別の子音や前舌母音が隣接する /e/ を測る。

## 2026-12-20 · 目標音の上下から入る母音

develop · 5f7f79583a465f90a2e81eee3eab5861fc4d5f55 · OSTF 6.0.0 offline-singing/0.2。
[continuous.py の比較例](../examples/sdk/offline-singing/phrase-v4.md) で --bent-s-attack の対象を拡張し、キャッシュ識別子を更新。--scoop 生成と両スコアの --verify を実行。±30 セントから戻る二声の最大 5 ms 変化は 8.389 → 7.245 dB、交換後 7.098 → 6.407 dB。補正後の単声 PCM の指定音付近の周期から求めた誤差は 3 時点で最大 0.902 セント。位相、時刻、差分と全合成の一致、リンクを確認。聴感と実時間は未検証。
次は PYTHONPATH=sdk/python/src で `py -3 examples/sdk/offline-singing/check_bent_s_attack.py scoop-next --scoop` を用い、日西の通し歌唱で母音の区別を調べる。

## 2026-12-20 · そらの上行と下降

develop · 58f85fd029322168d820094c88eaaf81f7c88b5d · OSTF 6.0.0 offline-singing/0.2。
[接続例](../examples/sdk/offline-singing/phrase-v4.md) の continuous.py に任意の --bent-s-attack を追加。日西混在の二声で /s/ の先行と音声を保ち、母音冒頭の 4000 フレームの位相差を指示値と照合。二声の最大 5 ms 変化は 6.809 → 5.245 dB、交換後は 4.883 → 3.533 dB。生成と --verify、主旋律の編集と下声再利用、全合成との一致、従来の 80 条件、案内リンクを確認。自然さ、聞き取り、実時間は未評価。
次は PYTHONPATH=sdk/python/src で `py -3 examples/sdk/offline-singing/check_bent_s_attack.py bent-sora-next` を基準に、開始時の音程偏差がゼロ以外のケースを測る。

## 2026-12-20 「そら」の母音の立ち上がり

develop 53c236abd8fb8584523108278c3703533fba5e6e の[接続例](../examples/sdk/offline-singing/phrase-v4.md)で check_s_attack_balance.py の生成と --verify、リンク検査に成功。/s/ 後の5 msの最大音量変化が4声部、ミックス2例、相殺補正後2例、内部移調80例で縮小。/s/、母音冒頭1 msと30 ms以降、声門位相、再開状態を維持。主声編集の差分と全合成が一致。聴感・明瞭度・実時間は未評価。阻害事項なし。次は PYTHONPATH=sdk/python/src で `py -3 examples/sdk/offline-singing/check_s_attack_balance.py sora-next` を基に音程カーブ付きの母音を確認。

## 2026-12-20 ユニゾン補正の開始・終了

develop 68e5afa8e0021a110ae98315635ea9ba5c58ed3e の[比較例](../examples/sdk/offline-singing/unison-recovery.md)で check_unison_recovery.py --verify と新規生成からの通し試験、リンク検査が成功。既存の対称補正と比べて5 msの最大音量変化が8境界中7か所で縮小、1か所で同値。シンガー交換後の /i/ 終端は2.765→1.548 dB。母音中央・子音のPCMを維持。編集後の差分と全合成の試聴音源は一致。聴感・実時間は未評価。阻害事項なし。次は PYTHONPATH=sdk/python/src で `py -3 examples/sdk/offline-singing/check_unison_recovery.py edge-next` を基に /s/ から /o/ の立ち上がりを調査。

## 2026-12-20 日西二重唱のユニゾン相殺

develop 782acbb44946890509c0afc436ba79d102a9b8c3 の[試聴例](../examples/sdk/offline-singing/unison-recovery.md)で check_ma_release.py の既存出力に check_unison_recovery.py --verify と duet_preview.py --recover-unison を実行しリンクも確認。設定交換後の「そら」の /o/ 中央は独立パワー和比 −8.742→−0.963 dB。両設定で /s/ を含む子音、原音、元のミックスを維持。差分と新規の試聴PCM一致。声部比率を局所変更。聴感・実時間は未評価。阻害事項なし。次は PYTHONPATH=sdk/python/src で `py -3 examples/sdk/offline-singing/check_unison_recovery.py recovery-next` を使い深い相殺の前後を検査。

## 2026-12-20 mi ma の /m/ 開放

develop 17b2d26a8426451fc359ff6a3a8c96b061ed3ed8 の[接続例](../examples/sdk/offline-singing/phrase-v4.md)で check_ma_release.py の生成と --verify、リンク検査が成功。設定交換を含む4声部で5 ms間の最大音量変化が縮小。内部移調32例は17例で縮小、15例はPCM同一。声門位相、再開状態、補正区間外のPCMを維持し、差分合成と全合成が一致。聴感・実時間は未評価。阻害事項なし。次は PYTHONPATH=sdk/python/src で `py -3 examples/sdk/offline-singing/check_ma_release.py ma-next` を基にフレーズ全体の音量と二重唱での /s/ を調べる。

## 2026-12-20 mi mano の鼻音接続

develop 9632764c787235cc74e23ec39d0fb68c3a678db3 の[接続例](../examples/sdk/offline-singing/phrase-v4.md)で check_mano.py の生成と --verify、リンク検査が成功。/a n o/ 周辺の音量差が主声・下声の設定交換を含む4例と内部音域試験12例で縮小。境界8例は同一。両声の声門位相、/a/ 開始前のPCM、/n/ と /o/ からの再開、主声編集後の差分と全合成が一致。聴感・明瞭度・実時間は未評価。阻害事項なし。次は PYTHONPATH=sdk/python/src で `py -3 examples/sdk/offline-singing/check_mano.py mano-next` を使い /i m a/ の開放と音域の関係を調べる。

## 2026-12-20 日西混在歌詞の下降する鼻音

develop 10327eb41187889d76fdec75083379bec393cd99 の [--phrase-v4](../examples/sdk/offline-singing/phrase-v4.md) で check_phrase_v4.py の生成と --verify、リンク検査が成功。既存の下降補正を含む比較元に対して、主声の /n/ 周辺4例で音量差縮小。シンガー設定交換前後とも主声の声門位相、下声PCM・状態、再開と全合成、主声のカーブ編集後の差分と全合成が一致。聴感・明瞭度・実時間は未評価。阻害事項なし。次は PYTHONPATH=sdk/python/src で `py -3 examples/sdk/offline-singing/check_phrase_v4.py nasal-next` を基に mi mano の子音接続を複数音域で調べる。

## 2026-12-20 長さの異なる「お→い」の接続

develop 0d8b7314619524f16c3880f366a9904968f36cfb の[接続例](../examples/sdk/offline-singing/connected-lines.md)で check_unequal_oi.py、check_oi_handoff.py、旧版比較の check_long_oi.py、リンクを確認。上声で長い /i/ の途中の低下6例と長い /o/ 後の落ち込み6例を軽減。下声14例と上声対照2例はPCM・状態同一。各境界の再開とホスト編集の全合成一致を確認。聴感・実時間は未評価。阻害事項なし。次は PYTHONPATH=sdk/python/src で `py -3 examples/sdk/offline-singing/check_connected_lines.py mixed-next` を基に日西混在フレーズの母音回復と子音の明瞭度を調査。

## 2026-12-20 長めの「い」の補正

develop 4a46b4745ef05ef9e5bad9d703f586321c085741 の[接続例](../examples/sdk/offline-singing/connected-lines.md)で check_long_oi.py、check_oi_handoff.py、リンク確認が成功。62.5、80、100 msとMIDI 69〜73で30例の落ち込みが縮小。隣接母音を上回る最大幅は0.242→0.313 dB。対照4例はPCM・状態同一。MIDI 71の再開とホスト編集の全合成一致を確認。聴感・実時間は未評価。阻害事項なし。次は PYTHONPATH=sdk/python/src で `py -3 examples/sdk/offline-singing/check_long_oi.py long-next` を基に異なる母音長と /a/ 直前の音量を検査。

## 2026-12-20 上声「お→い」の音量と再開

develop 1b926f6ad82241b083eba78da73f5004f13cfcf2 の [接続例](../examples/sdk/offline-singing/connected-lines.md) で check_oi_handoff.py の24例とホスト編集2例を分けて実行。上声7例で落ち込み縮小、下声12例はPCM不変。変更例は /o i a/ 各開始からの再合成が全合成に一致。先読み33888フレームの短い導入では主声を全合成、長い導入では差分合成、いずれも下声再利用で新規全合成とPCM・状態・ミックス一致。リンク確認済み。聴感と実時間は未評価。阻害事項なし。次は PYTHONPATH=sdk/python/src で `py -3 examples/sdk/offline-singing/check_oi_handoff.py oi-next` を基に62.5 msと周辺音高で補正の減衰を確認。

## 2026-12-20 下声の短い「お」の音量

develop 2a657d809cf183367ad518d61c3d9b96b83f8940 の[接続例](../examples/sdk/offline-singing/connected-lines.md)で check_curved_o.py と check_rising_curves.py、リンクを確認。線形カーブ付き /o/ の前半に最大1 dBの補正。24例中4例で落ち込み縮小、20例で同値。最悪1.4547→0.8532 dB。変更6例で両母音からの再開PCM・状態一致。残り18例はPCM不変。下声・二重唱の比較WAV生成。聴感と実時間は未評価。阻害事項なし。次は PYTHONPATH=sdk/python/src で `py -3 examples/sdk/offline-singing/check_curved_o.py curved-next` の上声 /i/ の音量推移を調査。

## 2026-12-20 短い母音から上行するカーブ

develop 922b3cdb6aa0e3e6bad8c61aa11a8baf23a46448 の [接続例](../examples/sdk/offline-singing/connected-lines.md) で旧版の滑音長と比較。check_rising_curves.py と check_connected_lines.py --verify が成功。40、50、62.5 msの24例で音源の最大音程変化が約25〜50%縮小。100 msの8例は同一。62.5 msで境界両側からの再開PCM・状態一致。音量の落ち込みは最悪1.4443→1.4547 dB。聴感・実時間は未評価。阻害事項なし。次は PYTHONPATH=sdk/python/src で `py -3 examples/sdk/offline-singing/check_rising_curves.py rising-next` を使い40 msの下声を調査。

## 2026-12-20 連続母音から指定音程への移行

develop の f8b6577add86529eec1b1fa4e6840c113d4844d2 で [接続例](../examples/sdk/offline-singing/connected-lines.md) を検証。OSTF 6.0.0、offline-singing/0.2 の continuous.py に任意の --vowel-arrival を追加。check_connected_lines.py の生成と --verify、リンク検査を実施。日西混在3行、各21音、5テンポ、先行96 tick、2声の同期と設定交換、休符、カーブの指定値を確認。下降4境界で音源位相の最大変化は282〜312から0.21セント/サンプル未満へ。主声の始点編集後は差分合成と下声再利用で全合成のPCM・再開状態・ミックスに一致。RMS差0.001 dB未満の比較音源を生成。聴感と実時間は未検証。阻害事項なし。次は PYTHONPATH=sdk/python/src で `py -3 examples/sdk/offline-singing/check_connected_lines.py connected-lines-02` を基に上行と短音を検査。

## 2026-12-20 短い「お」の終端音量

develop 8cf674f3ad4cae652d5db6978c7cf769fccd2b26。[比較手順と計測](../examples/sdk/offline-singing/phrase-v3.md)。OSTF 6.0.0、offline-singing/0.2 の shortoi2 で混合時の打ち消しと後半の音量低下が重なった場合だけ最後の3分の1を補正。check_inner_o_balance.py、check_inner_o.py、check_unequal_vowel_core.py、check_quick_ne_core.py 合格。8〜14 msの13例で後半のRMS低下が縮小、残り3例と対照8例はPCM一致。母音中央、前後の波形、再開状態を保持。比較WAVとリンクを確認。聴感・外部接続・変換・リアルタイムは未検証。次は `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_inner_o_balance.py balance-demo` を基に子音と連続母音が交互に現れる長い歌詞を調べる。

## 2026-12-20 語中の短い「お」

develop 93040df1cd1902bca85f2bed9fd8709e37766dcc。[手順と実測](../examples/sdk/offline-singing/phrase-v3.md)。OSTF 6.0.0、offline-singing/0.2 の shortOI で /o/ の響きを並列に合成し、元のフィルターと音量追従の状態を保持。check_inner_o.py、check_unequal_vowel_core.py、check_quick_ne_core.py が合格。8〜14 msの16例で同じ開始状態から160 msに延ばした基準音に対する中央3分の1の誤差が減少。前後のPCMと再開状態は一致。局所RMS差は−0.96〜+0.43 dB。5・16 ms対照8例、途中再開16か所、比較WAVとリンクを確認。聴感、外部接続、変換、リアルタイムは未検証。次は `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_inner_o.py inner-demo` を基に短い /o/ の終わりで音量低下や打ち消しがないか調べる。

## 2026-12-19 長さの異なる母音と先行子音

develop caefc994bde479782aeec31624e96302eec3db0f。[比較と測定](../examples/sdk/offline-singing/phrase-v3.md)。OSTF 6.0.0、offline-singing/0.2 の quickcore2 で20 msの急な切り替えを緩和。check_unequal_vowel_core.py と check_quick_ne_core.py 合格。/me/ と /se/ の32例で中央3分の1の相対波形誤差が減少、16対照はPCM一致。compact上声の /me/ で960→961フレーム時の最初の640フレームの相対誤差は−9.16→−61.18 dB。/s/ 全体の一致試験は既存の母音連動処理で失敗し、末尾6 msを分けて検証。最大0.0078 dBのRMS変化、それ以前は一致。20 msで位相と16か所の再開、比較WAVとリンクを確認。聴感・外部接続・変換・リアルタイムは未検証。次は `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_unequal_vowel_core.py unequal-demo` を基に後続の短い /o/ と /i/ のつながりを調べる。

## 2026-12-19 短い「ね」の母音中央

develop 01ab5ed97ec0fccb43e347ad94d3537d90119bf4。[比較手順と実測](../examples/sdk/offline-singing/phrase-v3.md)。OSTF 6.0.0、offline-singing/0.2 の quickVowelCore で後続母音の響きが早く混ざる現象を抑制。50 ms低声で音量処理が前半に入ったため重なりを後半以内に修正。比較用の識別子も分離し、check_quick_ne_core.py、check_direct_fast_glide.py、check_direct_short_fall.py を再実行して合格。25〜59 msの16例で160 msの /e/ に対する中央3分の1の波形誤差が減少。60 ms対照は一致。25・40 msの位相、再開16か所、比較音源の再生成とリンクを確認。明瞭度・自然さの聴感、外部接続、変換、リアルタイムは未検証。次は `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_quick_ne_core.py ne-demo` を基に長さの違う母音と別の先行子音を調べる。

## 2026-12-19 40 ms付近の母音移行

develop b2be0e19a0f7b0c50db513d5027771a2dfa63859。[比較手順と計測](../examples/sdk/offline-singing/phrase-v3.md)。OSTF 6.0.0、offline-singing/0.2 の shortslide2 で短い母音の滑音を確保。check_direct_fast_glide.py と check_direct_short_fall.py が合格。25〜60 msの20例で前半PCMを維持し、40 msの下行で発振位相の最大変化が1200→3.75セント/サンプル。62.5 msの4例は波形一致。40・42 msの16か所で途中再開を確認。比較WAVとリンクを確認。聴感、外部接続、変換、リアルタイムは未検証。次は `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_direct_fast_glide.py quick-demo` を基に短い母音の響きと先行子音の重なりを調べる。

## 2026-12-19 短い母音の下行

develop b337f228fdf406d0678172eabb28b03153001744。[実測と比較](../examples/sdk/offline-singing/phrase-v3.md)。OSTF 6.0.0、offline-singing/0.2 の滑音と音量制御を併用したときに100 ms未満でも移行を継続。完全5度・1オクターブ、2設定×2声、120→200/201/250/320 BPM。短音24例、100 msのPCM一致8例、80 msで再開16か所。音量補正が滑音に先行するため、前半の波形一致と最初の3分の2の音程維持を別々に検証。check_phrase_v3.py と1サンプル境界も合格。初回のテスト名重複は既存ファイルを元のバイトに復元し、新規テストを別名に分離。check_short_fall.py passed.聴感、外部接続、変換、リアルタイムは未検証。次は `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_direct_short_fall.py short-demo` を基に62.5 ms未満を調べる。

## 2026-12-19 低声の上行と広い音程

develop e34a5ec89c089ef7343510b9ebbdb60ba4cc5adc。[検証例と音量変化](../examples/sdk/offline-singing/phrase-v3.md)。OSTF 6.0.0、offline-singing/0.2 の vowellevel4 で「え→お」の最後の周期が強い場合に音量上昇を緩和。check_rising_o.py、check_e_to_o.py、check_phrase_v3.py が合格。MIDI 50から2、4、5、7、9、12半音上行する2設定で6例の変化が減り、6例はPCM一致。全12例の音程到達と再開を確認。比較音源とリンクを確認。聴感、外部接続、変換、リアルタイムは未検証。次は `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_rising_o.py rising-demo` を基に広い下行と短い母音を調べる。

## 2026-12-19 「え→お」の音量変化

develop 669fd36fbb34fb2311ab724380ce82a97721508b。[測定と比較](../examples/sdk/offline-singing/phrase-v3.md)。OSTF 6.0.0、offline-singing/0.2 の vowellevel3 で母音遷移前の60 ms以内を補正。check_phrase_v3.py と check_e_to_o.py が合格。前のv3と比べて上下3半音の移調を含む24例で30 msハン窓の5 msごとの最大変化が減少。v2と比べると原調の低声上行2例がまだ大きい。原調8例の位相・再開・比較WAV再生成とリンクを確認。聴感、外部接続、変換、リアルタイムは未検証。次は `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_e_to_o.py eo-demo` を基に低声上行と広い音程を調べる。

## 2026-12-19 母音のレガートと音程移行

develop f871651690b2da402708c2dccfef078e0c3d91a6。[実測と比較手順](../examples/sdk/offline-singing/phrase-v3.md)。OSTF 6.0.0、offline-singing/0.2 の例示エンジンで既存の母音混合、音量制御、滑音を --phrase-v3 に統合。2設定×2声×上行下行の24境界で音程到達と再開を確認。30 msハン窓での5 msごとの最大音量差は20か所で減少、/e/ → /o/ の4か所で増加。10 ms休符はv2と同一。8比較WAVの再生成一致とリンクを確認。聴感・外部エンジン・変換・リアルタイムは未検証。次は `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_phrase_v3.py legato-demo` で /e/ → /o/ と低声の音量変化を調べる。

## 2026-12-19 連続母音の短い休符

develop 8d904a8c8710d34b9e69178a5c05e6951ce64c0c。[日西混在の2声例](../examples/sdk/offline-singing/bilingual-gaps.md)。OSTF 6.0.0、offline-singing/0.2 の briefgap2 で同一フレーズ内の母音から母音への短い休符に対応。check_direct_vowels.py と check_bilingual_gaps.py が合格。10 ms で2声×2設定×3境界の直前10 msのRMSが2.56〜6.52 dB上昇。休符は無音。発振位相、16か所の再開、比較WAVとリンクを確認。聴感・外部エンジン・変換・リアルタイムは未検証。次は `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_direct_vowels.py direct-demo` を基に音域を変えた際の母音の入りとレガートを調べる。

## 2026-12-19 低音の /e/ の息

develop ab5dad457a79f0a99bec999a27ea244caf83fef9。[10組の測定と比較手順](../examples/sdk/offline-singing/rest-e.md)。OSTF 6.0.0、offline-singing/0.2 の clearreste3 で末尾60 ms以内の息のみを平滑化。84 BPMのcompactの倍音比の戻りはMIDI 52で1.35→0 dB、53で3.04→0 dB。10例の末尾100 msのRMS差は0.02 dB未満。実行中の試験編集で親子プロセスの引数が不一致になり、生成済み5スコアで --verify を再実行して合格。位相、再開波形、比較音量、リンクを確認。聴感・外部接続・変換・リアルタイムは未検証。次は `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_low_rest_e.py low-demo` を基に短い休符と連続母音を調べる。

## 2026-12-19 低音の /e/ と息の切り替わり

develop d8d7025b045a62c289d76e86df898e0344d6a7e0。[比較手順と実測](../examples/sdk/offline-singing/rest-e.md)。OSTF 6.0.0、offline-singing/0.2 の任意指定 `--clear-rest-e` の低音域を調整。MIDI 52の2声、92/84/75 BPMで再開PCM、発振位相、休符以降の一致、比較WAVとリンクを確認。末尾100 msのRMS差は0.04 dB未満。倍音の戻りが6件中5件で減り、84 BPMのcompactでは0.38→1.35 dBに増加。聴感・外部接続・変換・リアルタイムは未検証。次は `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_low_rest_e.py low-demo` を基に84 BPM付近の息と隣接音を調べる。

## 2026-12-19 休符前の長い /e/

develop の ac9ceb8b863c6f50e47c0a7aa05934788835c057。[試験と比較音源の作り方](../examples/sdk/offline-singing/rest-e.md)。OSTF 6.0.0、offline-singing/0.2 の例示エンジンで任意の `--clear-rest-e` を追加。日西混在2声の MIDI 62、833 ms の /e/ で、終了100〜50 ms前の高次倍音比が5.33、5.76 dB増加。RMS差は0.2 dB未満。位相、チェックポイント、途中再開、対象外のPCMと500 ms対照を確認。比較WAVとガイドのリンクを確認。聴感、外部エンジン、変換、リアルタイムは未検証。次は `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_rest_e.py rest-e-demo` の低音域・中間長への展開。

## 2026-12-19 長い母音のアクセントと語尾

develop `46fbfb123e5e513e9b51cb54e9468f3488a7ae47` · OSTF 6.0.0 offline-singing/0.2 [手順と実測値](../examples/sdk/offline-singing/accent-host.md)。`check_accent_release.py` で2声×3行×2テンポマップを確認。低速6例で冒頭の最大下降量と150 ms以降の再上昇量が縮小。445 ms超は最後の260 msを維持、375 msは旧処理と波形一致。正負20通りのピーク配置、強度0、強度編集時の両声部再利用と全体合成の一致を確認。丸め余裕の最終調整前に `check_accent_host.py` も実行。聴感未評価。次は長音の音色とビブラートの揺れを調べる。

## 2026-12-19 歌唱アクセントをホストで一度だけ適用

develop `da757c5ef06403b30d841cdf5311d673006d7b9c` · OSTF 6.0.0 offline-singing/0.2 [例と測定値](../examples/sdk/offline-singing/accent-host.md)。継承仕様 COMPLETE_MANUAL §6.3 と `$defs/vocalTechnique` の意図を専用ホスト例で解釈。対象ノート全体と明示強度がある単一アクセントだけを分離し、原入力と合成用入力のハッシュを区別。`check_accent_host.py` で2種類の日西混在歌詞、歌手交替、拒否9例、強さ変更時の両声部再利用と全体ミックスの一致を確認。「mi」の RMS 増加は1.192→0.280 dB。別の「さ」スコアを時刻確認用 tone と continuous で合成し本体時刻一致、末尾0・480フレーム。CLI の tone ミックスも SHA-256 一致。聴感、第三者製エンジン、リアルタイムは未検証。次は長い母音と語尾、増幅余裕を検証。

## 2026-12-19 混在言語の3行で母音の強弱を調整

develop `7ccccda18e31ab1f64c3877668a9c55520281a7b` · OSTF 6.0.0 offline-singing/0.2 [比較と実行手順](../examples/sdk/offline-singing/phrase-level.md)。任意指定の `--phrase-level` を追加。試験中のディスク容量不足から復旧し、失敗した2組の一時出力を片付けた後、`check_phrase_level.py` の全工程を完走。2テンポマップ×歌手交替×2声で168母音中70個を調整。中央半分の RMS 範囲は2.96〜4.51 dBから2.16〜2.86 dBへ。子音、両端8 ms、行末、再開状態は一致。3行目の編集で主声部の部分合成と下声部再利用が全体合成と一致。比較音源の RMS 差は0.001 dB未満。単独指定の拒否も確認。聴感未評価。次は別の歌詞でアクセント、語頭と語尾の強弱を調べる。

## 2026-12-19 鼻音の下降と発声周期

develop `b6dca657de21356b236a70e1e878ced4ead27588` · OSTF 6.0.0 offline-singing/0.2 [再現手順と比較音源](../examples/sdk/offline-singing/nasal-core.md)。`check_brief_nasal_leap.py`、`check_nasal_cycles.py` を順に実行。5 ms の /m/ の前後10 msを含む完全な周期で、最大 RMS 上昇が9.096→7.992 dB。鼻音の前後半の差は8.741→7.370 dB。合成器内の直前母音の音高変更17例で最大上昇が縮小。移調12例のうち8例で縮小、4例は波形一致。下声部の部分合成と主声部再利用で全体ミックス一致。音量差は残り聴感未評価。次は複数行の混在言語フレーズで強弱を調べる。

## 2026-12-19 短い鼻音の音程と強弱

develop `c4a30a68c9733ccb295bd2215f07202803875f74` · OSTF 6.0.0 offline-singing/0.2 [比較試聴と測定](../examples/sdk/offline-singing/nasal-core.md)。`check_brief_nasal_leap.py` の生成と集計を別々に実行。5・10・15 ms の /m/ に入る音程差は指定カーブの1サンプル分。音程補正だけの場合と比べて下行の前後半の RMS 差は10 msで8.722→7.464 dB、15 msで8.119→7.125 dB。5 msは8.741 dBのまま。18・24・30 msの6例は前版と波形一致。母音位置は全12例で104204フレーム。10 msのカーブ編集も部分合成と全体合成が一致。`check_short_nasal.py`、`check_nasal_leap.py`、`check_nasal_rest_pitch.py` も実行。聴感未評価。次は5 msの下行を前後の発声周期も含めて評価する。

## 2026-12-19 休符なしで1オクターブを超える鼻音の跳躍

develop `6488ce20991153040f2af4c288d35c4b25a3808f` · OSTF 6.0.0 offline-singing/0.2 [試聴手順と音程測定](../examples/sdk/offline-singing/nasal-core.md)。`check_nasal_leap.py` の生成と集計を別々に実行。30 msの /m/、上行と下行、直前と直後のカーブを含む1,200セントでは波形一致。1,201・1,460セントでは鼻音の両端の位相増分に基づく音程差が0.004セント未満。/n/ は合成器単体で確認。直前のカーブ編集で主声部が部分合成、下声部再利用、全体合成と一致。`check_short_nasal.py` と `check_nasal_rest_pitch.py` も実行。聴感は未評価。次は短い鼻音での音程差と強弱を調べる。

## 2026-12-19 休符後の先行鼻音とピッチカーブ

develop `8ee525d9ef74b14ebc1f8c8dc78bb3b067852407` · OSTF 6.0.0 offline-singing/0.2 [比較手順](../examples/sdk/offline-singing/nasal-core.md)。`check_nasal_rest_pitch.py` の生成と集計を別々に実行。初回の休符時刻の誤りを修正し50・200 msと先行30 msをフレーム数で確認。/m/ の6例で境界の声帯パルス音程差が100セントから0.001セント未満に縮小。代替規則、歌手交替、部分合成と全体ミックスの一致、休符なし2例の波形一致を確認。歌い出しの /m/ と /n/ は合成器単体で検証。`check_short_nasal.py` も実行。聴感未評価。次は休符なしの大きな跳躍と直前のピッチカーブを調べる。

## 2026-12-19 「む」の短音とピッチカーブ

develop `c5afc92a7a12f5e7c4b7f708eb41ddd2704cd4d4` · OSTF 6.0.0 offline-singing/0.2 [測定と再現手順](../examples/sdk/offline-singing/nasal-core.md)。`check_nasal_bend.py` を実行し、位相投影の追加後に verify を再実行。110→75 BPM、20・40・60・100・200 ms の2声で±100セントからD5へ移行。20 msの波形一致、残り8例で冒頭10 msの基音投影が0.955〜3.977 dB増加。パルス位相一致、母音内の位相差から算出した指定カーブとの誤差は0.001セント未満。100 ms主声部のカーブ編集は部分合成、下声部再利用、全体合成と一致。前版との比較は長いD5のカーブなし2例で波形一致。13音の再測定と聴感評価は未実施。次は休符後と代替音素での子音から母音へのピッチ連続性を調べる。

## 2026-12-19 鼻音からの立ち上がりと1オクターブの母音比較

develop `42955dbd675d90b5bb658473754128f46a80fded` · OSTF 6.0.0 offline-singing/0.2 [再現手順と測定窓](../examples/sdk/offline-singing/nasal-core.md)。`check_nasal_core.py` で A4・D5 の再開、パルス位相、音量を確認。`check_nasal_register.py` の生成と集計を別々に実行し、最終集計も再実行。13スコア×3条件の原文ハッシュ、先行子音、時刻一致。補正による冒頭20 msの RMS 変化は最大0.657 dB。D♯5ではハン窓での H3/H2 差が0.44 dB、H4/H2 差は−7.89 dB。聴き分けは未検証。次は短い「む」とピッチカーブを含む移行を検証する。

## 2026-12-19 先行する /m/ と高音の母音

develop `3a451a4b8b4fcd72fb2dd50440753fae82c37970` · OSTF 6.0.0 offline-singing/0.2 [比較と再現手順](../examples/sdk/offline-singing/nasal-core.md)。`python examples/sdk/offline-singing/check_nasal_core.py nasal-demo` を SDK の Python ソースで実行し、集計位置を各ジョブから取得する修正後に verify を再実行。D5の /mɯ/ と代替 /mu/ で冒頭10 msの基音成分が2.25〜3.90 dB上昇。A4の3例と先行子音は波形一致。母音からの再開と声帯パルス位相も一致。冒頭20 msの H3/H2 の差は約0.7 dB縮小。次は音域を広げて母音間の差と代替時の立ち上がりを検証する。試聴未評価。

## 2026-12-19 日本語の /ɯ/ とシンガー交替

develop `24f37f7f83ba170ff8397222936da17411d23881` · OSTF 6.0.0 offline-singing/0.2 [比較音源の生成手順](../examples/sdk/offline-singing/close-tail.md)。`python examples/sdk/offline-singing/check_unrounded_tail.py ja-demo` を SDK の Python ソースを参照して実行。D5「なみやむ」の末尾10 msの落差は extended で10.77→9.15 dB、compact-unrounded で10.77→9.86 dB。声帯パルス位相一致。compact は未対応1件を報告。日本語の明示マップで /u/ に代替し、交替前後の原文、ノート、音素時刻、ピッチ、PCM配置を維持。片声部再利用と全体再合成でミックス一致。聴感は未評価。次は高音の鼻音から母音に移る区間で /ɯ/ と /u/ の識別性を調べる。

## 2026-12-19 高音の /i/ と /u/ の語尾

develop `d9e5579d88d6784fdbc1d04ff16498dbebc02112` · OSTF 6.0.0 offline-singing/0.2 [比較と再現手順](../examples/sdk/offline-singing/close-tail.md)。`examples/sdk/offline-singing/check_close_tail.py` で4母音、MIDI 50・62・74、2シンガーを合成。D5の /i/ と /u/ 計4例は末尾5・10・20 msの各落差が縮小し、声帯パルス位相一致。残り20例は波形一致。480フレームの残響は少し強まり最終サンプルはゼロ。短い入力は主声部全体を再合成し、前半を延ばした入力では差分と全体合成が一致。単独指定の拒否も確認。スペイン語 /u/ を使用し、日本語 /ɯ/ と聴感は未確認。次は `python examples/sdk/offline-singing/check_close_tail.py close-demo` を基に非円唇母音と歌手交替時の診断を調べる。

## 2026-12-19 曲末のビブラートと音程下降

develop `e7eebee56c42ec0c9dad410e444fffc2feda0242` · OSTF 6.0.0 offline-singing/0.2 [試聴と再現手順](../examples/sdk/offline-singing/smooth-cadence.md)。`examples/sdk/offline-singing/check_smooth_cadence.py` で2テンポ表・2配置の8声部を測定。曲末 /a/ の4区間の PCM 推定音程が順に下降。400・600 ms前後で合成器のゲートを1フレーム変えた際の声帯パルス音程差は0.008セント未満。ピッチカーブを加えた主声部は補正有無で同一、差分合成と全体合成も一致。比較12本の RMS 差は0.001 dB未満。連結ビブラートとの同時指定は拒否。聴感未評価。次は `python examples/sdk/offline-singing/check_smooth_cadence.py breath-demo cadence-demo` から別母音と異なる音域へ広げる。

## 2026-12-19 休符前の持続母音と息遣い

develop `35f3b85f8899e148f22e503583b73f50e8ea8968` · OSTF 6.0.0 offline-singing/0.2 [試聴と再現手順](../examples/sdk/offline-singing/breath-tail.md)。`examples/sdk/offline-singing/check_breath_tail.py` で v2 の2テンポ表・2配置を再合成。遅い設定で休符直前の /a/ と /e/ 計8区間の末尾10 msとその直前10 msの落差が9.27～11.39から5.85～7.36 dBに縮小。声帯パルス位相一致、最後の10 msの息の励振エネルギー増加、休符の無音、対象外の波形一致を確認。比較6本の RMS 差0.001 dB未満。2行目の主声部を差分合成し、下声部再利用で全体合成と一致。単独フラグは拒否。聴感未評価。次は `python examples/sdk/offline-singing/check_breath_tail.py lines-demo breath-demo` の曲末母音とビブラートを調べる。

## 2026-12-19 下行する短い /no/

develop `6cee93b62e697a348b524919f9fba0715096d21c` · OSTF 6.0.0 offline-singing/0.2 [再現と試聴](../examples/sdk/offline-singing/falling-no.md)。`examples/sdk/offline-singing/check_falling_no.py` で v2 の2テンポ表・2配置を再合成。下声部の鼻音4区間で4、5、7、8 msの上昇を軽減。1行目の5 ms上昇は3.74→3.16、3.66→3.18 dBで v1 をなお上回る。主声部と遅い設定の PCM、チェックポイント、補正対象声部の声帯パルス位相は一致。下声部の3行目編集では主声部再利用と差分合成が全体合成と一致。単独指定の拒否と4比較の RMS 差0.001 dB未満を確認。聴感未評価。次は `python examples/sdk/offline-singing/check_falling_no.py lines-demo fall-demo` の遅い設定で持続母音と語尾の息遣いを確認する。

## 2026-12-19 3行の日西混在歌唱

develop `b4602b528ce959e2c6e21ad1d84399f87dfeed7b` · OSTF 6.0.0 offline-singing/0.2 [比較と再現手順](../examples/sdk/offline-singing/phrase-v2.md)。`examples/sdk/offline-singing/check_phrase_v2.py` の生成、照合、編集試験を実行。テンポ表2種類と両シンガー配置で先行96ティック、各声部42音素、3本のカーブ、休符、開始位置と長さを確認。12比較の RMS 差は0.001 dB未満。3行目の主声部編集で下声部を再利用し個別指定の全体合成と一致。v1回帰試験と両バージョン同時指定の拒否も確認。速い下声部では最初の /n/ の入口の段差が減る一方、内部の最大上昇が2.64→3.74 dB、交替時2.68→3.66 dB。聴感未評価。次は `python examples/sdk/offline-singing/check_phrase_v2.py lines-demo` でこの下行部分を調べる。

## 2026-12-19 上行する /no/ の音量と音程

develop `82d1b906794aa18063d49097a64d60375fd63381` · OSTF 6.0.0 offline-singing/0.2 [比較と再現手順](../examples/sdk/offline-singing/linked-no.md)。`examples/sdk/offline-singing/check_linked_no.py` で主声部の5半音上行と下声部の7半音下行を確認。30 msの鼻音で既存の音程移行と共鳴補正を適用し、追加処理の有無で比較。4条件で隣接5 ms窓の最大上昇が4.354～6.278 dBから3.611～5.246 dBに縮小。位相、母音、下声部は追加処理前と一致。先読み30048フレーム内の編集は主声部全体、末尾の上行音型の編集は差分で再合成し、いずれも下声部再利用で全体合成と一致。単独フラグの拒否も確認。聴感は未評価。次は `python examples/sdk/offline-singing/check_linked_no.py no-demo` の設定を長い多言語の歌唱で試す。

## 2026-12-19 「ま」の鼻音中央と開放の強弱

develop `cf9bf1d3f7b980451d0b537924420eb0d07a8f8c` · OSTF 6.0.0 offline-singing/0.2 [比較と再現手順](../examples/sdk/offline-singing/ma-contrast.md)。`examples/sdk/offline-singing/check_ma_contrast.py` で「mi mano、そのまま」のテンポ3組とシンガー交替を確認。8声部で最後の /m/ の末尾と中央の RMS 差は処理後1.85～3.06 dB。強弱のあるスペイン語の /ma/、母音、音素時刻、声帯パルス位相は一致。下声部末尾の変更で主声部再利用と差分合成が全体合成と一致。8比較の RMS 差は0.000003 dB未満。単独フラグの拒否、短すぎる・長すぎる・弱い入力も確認。聴感評価は未実施。次は `python examples/sdk/offline-singing/check_ma_contrast.py ma-demo` の上行する /no/ を声部別に調べる。

## 2026-12-19 摩擦音内の一致波形での接続

develop `a800010fadef1e5c44959a937337cdeb83222bc6` · OSTF 6.0.0 offline-singing/0.2 [比較と再現手順](../examples/sdk/offline-singing/short-unison.md)。`examples/sdk/offline-singing/check_shared_unison.py` で日西混在2スコアを各16位相で合成し、基準8通りで比較。「そのまま」の打ち消し判定は10→2、「さよなら」は7→4。8接続は /s/ の100～777サンプルが完全一致し、前後のPCMはそれぞれの元音源と一致。保護区間の最大変化0.986 dB未満。比較の RMS 差は0.001 dB未満。CLI と nasal-0 が一致。破裂音2モードの回帰試験を実施。聴感と外部合成器は未確認。次は `python examples/sdk/offline-singing/check_shared_unison.py shared-demo` からテンポ変化前後の単独声部の母音と子音の強弱を測る。

## 2026-12-19 破裂前の静かな区間での接続

develop `ad0001e5b57787cf7a14a518d847304011c58894` · OSTF 6.0.0 offline-singing/0.2 [比較と再現手順](../examples/sdk/offline-singing/short-unison.md)。`examples/sdk/offline-singing/check_stop_routes.py` で日西混在の2フレーズ、計24条件を合成。「そのたね」は割り当てを入れ替えても各12→6区間。8接続の破裂以降は後のテイクと一致し、同一でも大音量の窓は拒否。「そのまま」は10区間残り接続なし。CLIの t-0 は試験と同一。比較8本の前後 RMS 差は0.00001 dB未満。既存の check_stop_unison.py も通過。聴感や他エンジンの破裂時刻は未確認。次は `python examples/sdk/offline-singing/check_stop_routes.py closure-demo` の後に、無声破裂音がないフレーズの母音を調べる。

## 2026-12-19 無声破裂音での下声部の接続

develop `592c610478854b4a48aaeed0eed13d4e587135f6` · OSTF 6.0.0 offline-singing/0.2 [比較と再現手順](../examples/sdk/offline-singing/short-unison.md)。`examples/sdk/offline-singing/check_stop_unison.py` で既存の日西混在12条件を再処理。/p/ 1件と /k/ 2件の192サンプルで下声部を接続し、他9件は全サンプル一致。保護音素の変化は接続3件で最大0.368 dB。差の大きい接続は拒否。CLI の e-4 と試験の WAV が一致。比較3本の前後の RMS 差は0.00001 dB未満。判定は4区間から0だが o-2 の /o/ は約0.11 dBの変化に留まる。聴感評価なし。次は `python examples/sdk/offline-singing/check_stop_unison.py mixed-demo stops-demo` に続き、新規フレーズで /t/ と有声区間の除外を試す。

## 2026-12-19 ユニゾンと和声の移行

develop `a7d04f848617e718a59194ec1892865aa03061d5` · OSTF 6.0.0 offline-singing/0.2 [比較と再現手順](../examples/sdk/offline-singing/short-unison.md)。`examples/sdk/offline-singing/check_mixed_unison.py` で日西混在の短3度・完全5度・オクターブと開始位相4通りを確認。打ち消しの延べ数は15→8→4。保護区間の最大変化は0.579 dB。同音高で主声部だけが曲がる場合も子音と母音のPCMが選択テイクの未補正ミックスと一致。下声部末尾の差分合成と全体合成が一致。短3度の `unison_mix.py --mixed` の WAV と JSON は試験出力と一致。既存の短音選択試験も実行。試聴評価、実時間処理、他言語の一般化は未確認。次は `python examples/sdk/offline-singing/check_mixed_unison.py mixed-demo` で残る完全5度とオクターブの4区間を音素別に調べる。

## 2026-12-19 フレーズ単位の位相選択

develop `0f843abb4b0165928e28e4c3262fa97532047282` の[位相選択](../examples/sdk/offline-singing/short-unison.md)で、意図的に半周期ずらした6例の母音22・子音18区間の打ち消しが選択後はゼロ。主声部を¼周期ずらした追加例は¼周期の候補を選択。CLIの出音と報告が一致し、不一致入力と非ユニゾンも確認。既定設定の改善・聴感は未評価。次は `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_short_selection.py short-demo selected` から声部別の表情を含む同音とオクターブの移行を検証する。

## 2026-12-19 短いユニゾンの試聴

develop `c486836d5691dc7fa7487b4bde3d7b5ff43ddb03` の[試聴例](../examples/sdk/offline-singing/short-unison.md)で /ha, he, ho/ を含む6フレーズと4位相を検証。子音のPCMは一致し、位相差ゼロで /h/ と母音の平均音量差は12.62→11.08 dB。比較WAV6本は再生成で一致。半周期差で42区間中22区間の打ち消しを検出して原音を保持。聴感は未評価。次は `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_short_unison.py short-demo` から子音時刻を保つフレーズ単位の位相選択を検証する。

## 2026-12-19 変速点と短い /h/

develop `4d1cbb182b197d8ce526a85c189f6f8403d1528c` の[任意設定と比較](../examples/sdk/offline-singing/first-hearing.md)で /ha/ と変速点をまたぐ /ho/ を24例測定。開始5〜10 msの平均RMSは子音長別に1.54〜5.37 dB上昇。母音の最初10 msの差は最大0.011 dB以内。再開・末尾音程の差分編集は全体合成と一致。2回分の比較WAV36本と測定結果が一致。聴感未評価。次は `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_brief_h.py fast-air brief-h` の対象を別の母音とユニゾンに広げる。

## 2026-12-19 速い混在言語フレーズ

develop `de96890d8e5654b77992dbd3efa9d2a8fc14dea6` の[比較例](../examples/sdk/offline-singing/first-hearing.md)で短縮前の息の長さから音量を補正。generate と measure を分けて実行。160・200・240 BPMの24例中23例で段差縮小、extended 主声部 /ha/ の1例は6.18→6.20 dB。旧版との差は母音冒頭30 ms内のみ。母音からの再開、通常速度の差分編集、位相32組と追加16例も確認。聴感未評価。次は `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_fast_air.py fast-air` の変速点前後で子音と音節の強弱を比較する。

## 2026-12-19 息から母音への音量補正

develop `4f98a9f0943043691815a0fdc0718b6bfce8aec1` の[位相比較](../examples/sdk/offline-singing/first-hearing.md)で /ha, ho/ 32例とIPAを直接指定した /he, hu/ 16例の最大音量差が縮小。元の8例では旧版との違いは母音冒頭30 ms内のみ、チェックポイント一致。明示曲線と独自名前空間の除外、差分編集後の両声部とミックスの一致を確認。聴感と文字変換は未評価。次は `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_long_air_phase.py long-air air-phase` を短い母音とフレーズ内の強弱に広げる。

## 2026-12-19 息から母音への移行

develop `f169abe6a908311ff3b3410198baba3d4f0c065d` の[任意設定と比較例](../examples/sdk/offline-singing/first-hearing.md)で /ha/・/ho/ 8例を測定。隣接10 msの最大音量差は平均7.01→5.54 dB、extended 低声部 /ha/ は3.60→5.59 dBに増大。prepare、edit_check、verifyを分けて実行。子音までのPCM、母音からの再開、明示曲線・独自名前空間の除外を確認。中央の編集では主声部全体を合成。末尾「ことのは」の編集では主声部の差分と下声部再利用が全体合成と一致。試聴未実施。次は `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_long_air.py long-air` から低声部 /ha/ の位相依存と過補正を検証する。

## 2026-12-19 語尾300 msの音色

develop `d5d5f72566e4fde31b413014b6c35dd47c11eb18` の[比較と図](../examples/sdk/offline-singing/first-hearing.md)で /e/ の声帯閉鎖変化を減衰区間全体に戻し、中間音域で変化量を抑えた。60組の50 ms間の高低域比の最大変化は設定なし6.66、旧版6.41、新版3.13 dB（平均）。最後の1区間だけでは45組で縮小。MIDI 56の編集は差分と全体で声部・ミックスが一致。聴感は未評価。次は `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_final_e_trajectory.py phase sources trajectory` の測定を短い混在言語フレーズの子音と母音の境界にも広げる。

## 2026-12-19 中間音域の声帯閉鎖と息

develop `d0c1675787ac51e9fdb3bd6d2bd9ac1d3be4d2b9` の[合成例](../examples/sdk/offline-singing/first-hearing.md)で中間音域の /e/ の閉鎖変化を早めに終える。位相比較60組中47組で設定なしより高低域比の変化幅が縮小。MIDI 57の20組で旧版2.46→新版1.99 dB。MIDI 50・62の比較WAV6本は旧版と一致。音域試験22組のうちMIDI 56・675 msの2組で変化幅増大。MIDI 56への編集は差分と全体の声部・ミックスが一致。聴感未評価。次は `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_final_e_sources.py clear-e sources` の混在言語フレーズで末尾300 ms全体の音色を比較する。

## 2026-12-19 声帯振動の位相と隣接音高

develop `1358b93c1de363baa6df1049864b15b769c139f3` の[位相比較](../examples/sdk/offline-singing/first-hearing.md)で60組の測定値を再現、既存22組の結果とWAVも一致。MIDI 56の5条件全てで位相により増減が逆転。開放時の息にも一次ローパスを試したがMIDI 57の変化幅平均が2.46→2.53 dBに増えたため不採用。聴感未評価。次は `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_final_e_phase.py clear-e phase` からMIDI 57の周期成分と息を分離する。

## 2026-12-19 中間音域の /e/ と連続した息

develop `bf2e3d01d53e61ad8d01d886f233dc0f43918c64` の[比較例](../examples/sdk/offline-singing/first-hearing.md)で語尾の連続した息に一次ローパスを適用。高低域比の変化幅は18組平均3.04→1.68 dB。13組で縮小、MIDI 56の5組で拡大。600 msと明示曲線付き850 msの4組は設定間で波形一致。2声部の差分合成も再確認。聴感未評価。次は `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_final_e_range.py clear-e sweep` の5組で隣接音高と声帯位相の影響を分ける。

## 2026-12-19 長い /e/ の音色

develop `f885fc241b4f91d0c63897d13b2dd09490ed42cd` の[任意設定と測定例](../examples/sdk/offline-singing/first-hearing.md)で2種類の声、MIDI 50・62、120→100 BPMを検証。末尾50 msで高域対低域の比が5.23〜7.00 dB上がる現象を−1.52〜+1.92 dBに抑えた。周期法の推定音程差は最大2.77セント以内。差分編集後の両声部とミックスは全体合成と一致。聴感は未評価。次は `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_final_e.py held clear-e` から音域の中間、長さと明示曲線の検証に広げる。

## 2026-12-19 語尾の息と声帯振動の分離

develop `9b2a4ee1a5d29a8e9ecf38f77292c9dce944a4e8` の[検証例](../examples/sdk/offline-singing/first-hearing.md)で18回合成し、通常の比較WAVは既存3組とバイト一致。新版の最後110 msの声帯モデルの音程上昇は3例ともゼロ。息を両方除いた波形で最大3.42セントの推定上昇が残るため、この値から息の削減は決めない。試聴未実施。次は `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_release_air.py held rates air` の声帯時刻を保ち母音・音域別に語尾の音色を比較する。

## 2026-12-19 語尾の音程推定

develop `c648a2207eee110b903b64b0709a7ad43857592e` の[比較例](../examples/sdk/offline-singing/first-hearing.md)で /i/ 10組と試聴ページ内のWAVのバイト一致を確認。固定音程24条件の減衰時に最大約6セントの誤差があり、950・1050・1900 msの上昇幅の増減は手法間で不一致。聴感は未評価。次は `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_release_pitch.py rates audit` の3組で語尾の息の寄与を分離する。

## ビブラート速度別の語尾

develop 44773de833d0848995fa24668baca884bdecdc92 の[比較例](../examples/sdk/offline-singing/first-hearing.md)。4〜7 Hzの制御値480条件と /i/ のPCM10条件を別に計測。850 ms以上の8例中6例で推定上昇量が減り、平均2.72→2.29セント。950 ms・7 Hzと1050 ms・5 Hzでは増加。既存12声部の再開、指定カーブ、差分ミックスが通過。聴感・外部・リアルタイム未検証。次は `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_release_rates.py held rates-next` で増加した2例を別の音程推定法と有声度で確認する。

## 長い母音の語尾とビブラート

develop e435f548c49cff1eb493ec76a812dfe23b5b03fa の[比較例](../examples/sdk/offline-singing/first-hearing.md)。1.2秒の /a/・/i/・/e/ を2声種、上下2声で比較。任意の語尾下降で終端付近の推定上昇量が平均21.31→2.36セント。50 msごとの音量差は最大0.36 dB。12声部の途中再開と差分二声ミックスが一致。指定カーブ、独自名前空間、599・600・700・850 msの境界、既存ビブラート回帰を確認。聴感・外部・リアルタイム未検証。次は `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_held_release.py held-next` から長さとビブラート速度を変えて検証する。

## モノ互換の二声ステレオ試聴

develop 6a9b116da74b806741a7e0d6b10820cab1e45121 の[試聴例](../examples/sdk/offline-singing/first-hearing.md)。日西8音源の /n/ 28か所で5 ms段差の平均はモノ6.13、左右の平均パワーで幅0.5のステレオ3.11 dB。全522,240フレームのモノ復元が一致。単独CLIで幅0、0.5、1と選択版・鼻音版・主旋律版を照合。モノの揺れは残る。聴感・外部・リアルタイム未検証。次は `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_stereo_preview.py sung-n stereo-next` を基準に、日西混在の長い母音とフレーズの強弱を検証する。

## /n/ の実合成と鼻音の補正判定

develop faf91035e4088a0d71dcb7c2fc0a57db31a26ec9 の[試聴例](../examples/sdk/offline-singing/first-hearing.md)。日西4フレーズ×2声種、28か所の /n/ のうち11か所の /ni/ に補正。5 ms最大段差の平均は下声1.24→0.70 dB、ミックス7.82 dBで不変。下声とミックスを比較し不適な候補を除外。先行の /m/ 11例も回帰通過。聴感・外部・リアルタイム未検証。次は `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_sung_n.py sung-n-next` でモノと時刻を保ったステレオの揺れを比較する。

## 鼻音と母音をつなぐ下声の音量補正

develop 76ced49f97174ccbec1c0e585d4478a81d2978e3 の[任意の試聴設定](../examples/sdk/offline-singing/first-hearing.md)。/mi/ 10例と /me/ 1例で5 ms段差の平均は下声1.32→0.72 dB、二声6.79→6.70 dB。冒頭20 msの下声超過は1.58→0.96 dB。16組の従来版WAVが一致。CLIと従来の補正回帰が通過。/n/ は人工波形の条件のみ、聴感・外部・リアルタイムは未検証。次は `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_nasal_focus.py harmony nasal-next` を基準に同じ音で /n/ を実合成する。

## 主旋律を前に出す試聴

develop 2a114e432daf025097678e6b60abe0095414eda7 の[二声試聴](../examples/sdk/offline-singing/first-hearing.md)。3度と5度の16組で112母音中21か所を調整。下声の超過量は対象母音の中央で平均1.59→0.40 dB、冒頭20 msで2.84→1.76 dB。91母音、子音と末尾の保護区間は同一。無音・独自名前空間・短音の除外、比較音量、既定と追加のCLIを確認。短い区間で段差が増える例あり。聴感・外部・リアルタイム未検証。次は `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_lead_focus.py harmony focus-next` で鼻音後の1・5 ms段差を調べる。

## 長短3度と完全5度の二声試聴

develop 5124f65d2a00934a96b50693f8ec0bc503d4b39f の[試聴例](../examples/sdk/offline-singing/first-hearing.md)。日西16組112母音で下声を1/12周期ずらした候補を比較。3組採用、13組は原音を維持。完全5度の干渉偏差RMS平均は原音0.517、一律変更0.568、選択後0.458 dB。母音中央の音程差の最大絶対誤差は約0.36セント。単独実行、既定モードの3度拒否、下声1音編集の差分ミックス一致を確認。聴感・任意和声・外部・リアルタイム未検証。次は `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_thirds_fifths.py harmony-next` で下降時の声部間の音量を調べる。

## 母音の帯域を保つ二声試聴

develop a83fbf3b67cbfd1954537df2509ac92ec3a9579a の[試聴例](../examples/sdk/offline-singing/first-hearing.md)。オクターブ16組、112母音で500・1500・3000 Hz付近の偏りの絶対値は平均1.61→0.28 dB、最大4.86→1.13 dB。Compact の3.ostfは8候補目で採用。下声の母音中央で最大0.63セント、単独実行、差分ミックス、別スコア拒否、無音の測定除外を確認。聴感、任意和声、外部エンジン、リアルタイム未検証。次は `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_octave_contour.py hearing-contour octave-next` を基準に日西混在の別の音程間隔を検証する。

## オクターブで歌う二声の打ち消し

develop 6c444425ba7597ba259204d508343a1465be4cea の[試聴ホスト](../examples/sdk/offline-singing/first-hearing.md)。下声のパルス位相だけを変更。日西混在16組中15組で候補を採用、1組は原音を維持。フレーズごとの干渉偏差のRMS平均は3.17→0.46 dB、最悪の語尾は−7.00→−0.75 dB。下声中央112窓の最大誤差は約0.61セント。別スコアの拒否、単独実行、下声1音編集後の主旋律再利用と全合成の一致を確認。聴感・任意和声・外部エンジン・リアルタイム未検証。次は `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_octave_contour.py hearing-contour octave-next` で Compact の3.ostfに残る干渉と帯域別の偏りを調べる。

## 息に応じた歌い出しと語尾の音程

develop bfd622d61178079c344185a24fe047440c0361b4 の[抑揚比較](../examples/sdk/offline-singing/first-hearing.md)。任意指定の `--phrase-contour` で日西混在16音源を合成。/k/ 後の平均は +9.69、語尾は −19.82 セント。母音中央112区間で最大絶対誤差0.48セント。全音にカーブを指定した2声種でオンとオフのPCMが一致。途中再開6例、差分二声ミックス、初聴フォームも通過。聴感、外部エンジン、リアルタイム未検証。次は `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/first_hearing.py --phrase-contour hearing-next` で下声の音程と二声の語尾の音量を測る。

## /se/ の音量上昇

develop 6a4566cddadeb97edfe96baf261150651161af16 の[比較例](../examples/sdk/offline-singing/first-hearing.md)。子音と母音の最初の2.5 msを保ち、/se/ の5 ms段差は compact 8.75→6.41、extended 9.23→6.59 dB。1〜5 msの各幅で増加なし。5母音×5音程×2声種の30/50例で変化。途中再開、短い母音、カーブ、独自名前空間、空隙、初聴フォーム、112接続、差分二声ミックスを確認。人の聴感、外部エンジン、リアルタイムは未検証。次は `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/first_hearing.py hearing-next` で8フレーズの音程推移を測る。

## /s/ から母音へ移るときの共鳴

develop 89dbf9f9f16b854dce623cc3eda18c26fec60b38 の[比較例](../examples/sdk/offline-singing/first-hearing.md)。追加処理だけを切り替えて末尾6〜1 msの共鳴を調整し、最大5 ms段差の平均が7.88から7.17 dBに低下。8例とも最後の1 msと母音は同一。再開8例、音程編集と下声再利用、短い母音・空隙・カーブ指定、112接続の再測定、初聴フォームと既存の /s/ 回帰が通過。聴感、外部エンジン、リアルタイム未検証。次は `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/first_hearing.py hearing-next` で両声種の2.ostfに残る /se/ の母音側を検証する。

## 日西混在の母音の入り

develop 3693d1fb81b6a2154a7ae9f295e82170baae2168 の [比較手順](../examples/sdk/offline-singing/first-hearing.md)。既存の /s/ 補正と新しい空気音後の補正を併用。16音源の112接続で隣接5 msの最大音量差が40か所で縮小し、72か所は不変。母音中央の推定誤差は最大0.47セント。途中再開4例、主旋律の1音編集と下声再利用のPCM・ミックスが全合成と一致。初聴フォーム、操作シミュレーション、従来の /s/ 回帰も通過。人の聴感、外部エンジン、リアルタイムは未検証。次は `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/first_hearing.py hearing-next` で /s/ 後に残る段差を調べる。

## 日西混在の初聴テスト

develop 1419032bc の [書き取り例](../examples/sdk/offline-singing/first-hearing.md) で8スコアと2音源を合成。check_first_hearing.py で16音声、歌詞の重複なし、音源割り当て、初回と再試聴の集計を確認。Node の check_first_hearing.mjs で再生失敗・回答固定・言語切り替え・保存を模擬検証。実ブラウザーと聴感は未検証。次は PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/first_hearing.py hearing-next で全8フレーズの子音接続を測る。

## 歌い回しのブラインド試聴

develop b6d0af6e0 で [試聴と集計](../examples/sdk/offline-singing/blind-expression.md) を追加。blind_expression.py で3スコア、4処理、各2音源を生成。check_blind_expression.py で16本の埋め込みPCM、音量合わせ、順序、未回答、メモリー内の集計試験、誤った回答の拒否、旧固定長ページを確認。Node構文検査通過。実際の聴感、ブラウザーでの再生・回答保存は未検証。次は PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/blind_expression.py study-next を基準に重複しない歌詞の初聴試験を準備する。

## 「me mece」の最後の母音

develop 5956de019 の [比較例](../examples/sdk/offline-singing/breath-release.md) で check_final_breath.py、check_breath_release.py、check_stop_ending.py が通過。--final-breath で終止母音の最大60 msに息を混ぜ、2音源各2声で直前の me のPCM、声帯音源の位相、途中再開、移調後の差分ミックスを確認。50〜200 msの6音価と無音を追加した場合も検証。聴感は未評価。次は PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_final_breath.py final-next から音量を合わせた無作為順の聴き比べを準備する。

## 「なみのね、me mece」での /n/ の下降

develop 46ac6c03b の [日西二重唱](../examples/sdk/offline-singing/wave-release.md) で check_falling_n.py と check_wave_release.py が通過。--falling-n で「のね」の音量幅はExtendedで10.74→7.23 dB、Compactで10.11→6.53 dB。2音源54条件で音量幅縮小。声帯音源の位相、途中再開、主旋律切り替え時の下声部再利用、移調後の差分ミックスを確認。聴感は未評価。次は PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_falling_n.py falling-n-next で言語切り替え後の me の反復と語尾を比較する。

## 「させ」反復の音程と強弱

develop 8d47b6eb6 の [二重唱](../examples/sdk/offline-singing/repeated-s.md) で check_s_inflection.py と check_repeated_s.py が通過。任意の --s-inflection で息の状態に応じた入りを追加。2音源各2声、6音の母音中央で指定周期付近の推定誤差は最大0.22セント。休符、120→100 BPM、明示した0セントのカーブ、途中再開と移調後の差分ミックスを確認。聴感未評価。次は PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_s_inflection.py sa-se-next を基準に多言語フレーズで母音と音価を変えて検証する。

## 短い /s/ に続く母音と休符

develop 591b9d345 の [比較例](../examples/sdk/offline-singing/s-onset-level.md) で check_brief_s_onset.py と check_s_onset_level.py が通過。3音源と5母音、休符0、4、30 msの抜粋で母音長30、50 msの90条件で入りの音量差が縮小。90 msの45条件はPCM一致。「かさ」の休符追加は主旋律全体を再合成し、2音目の移調は部分合成で全体合成と一致。コーラス再利用、無音、途中再開を確認。聴感未評価。次は PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_brief_s_onset.py brief-entry-next を基準に反復音節を含むフレーズの音量と音程を調べる。
