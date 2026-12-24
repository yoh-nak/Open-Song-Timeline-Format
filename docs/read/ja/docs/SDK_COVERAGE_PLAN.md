<a id="sdk-coverage-plan--sdk対応範囲計画"></a>
# SDKの操作別対応範囲

[![English](../../../images/nav/lang-en.svg)](../../en/docs/SDK_COVERAGE_PLAN.md) [![日本語](../../../images/nav/lang-ja.svg)](SDK_COVERAGE_PLAN.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/SDK_COVERAGE_PLAN.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/SDK_COVERAGE_PLAN.md)

[MusicXML ↔ OSTF](../../../../examples/sdk/musicxml-playback/roundtrip.md#guide.ja) · 安定保証 · XML / MXL · Python CLI。小節のそろった1〜8パート、各1〜2声。音符・タイ・休符・最大8音の同長和音と2番までの歌詞を再照合。

[楽譜認識 · PDF / PNG → OSTF](../../../../sdk/features/conversion.ja.md#recognition) · 確認用のスコア候補を生成。配置や臨時記号の綴りは変わる場合があります。

[楽譜PDF書出 · OSTF → PDF](../../../../examples/sdk/score-pdf/README.md#ja) · 安定保証 · Python CLI、ReportLab 4.4.9。A4、ト音記号1声、3/4・4/4、1〜64小節。ページ数・相互参照表の位置・ファイル末尾を保存前に確認。

[DAWproject](../../../../examples/sdk/dawproject-cli.md#ja) · Python CLIプレビュー。一定テンポ、4/4、各トラックに全長1クリップ、チャンネル0。音声・機器・自動制御は移しません。

[OSTF ↔ SVP / VSQX / VPR / USTX / VSQ / UST](../../../../examples/sdk/vocal-cli.md#guide.ja) · 開発版Python CLI＋LibreSVIP 2.9.3。3声24音の音高・発音区間・歌詞を再照合。4形式間の直接変換12方向を確認。 開発版Python CLI。Shift_JISのかな歌詞でVSQは3声24音、USTは単声8音。6形式間の直接変換は単声で全30方向を確認。 信頼できる入力専用。調声は移さず、編集ソフトでの再生は未検証です。

[ostf_separation_planar_v1](../sdk/source-separation/README.md#planar) · [2026.12.21-rc.4](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.21-rc.4) · Windows x64の独立Cホストから動的モジュールを読み込み、共有版・静的版でHPSSとpitch-combのモノラル・ステレオ処理、進捗、キャンセルを確認。オフライン専用。実DAW・VST3は未検証。

[separation-host/1](../../../../examples/sdk/separation-host/README.md#ja) · Windows x64、rc.4を使うC++17のオフライン参照例。編集・取り消し・再実行・再オープン後の古い結果を破棄。全音声をコピー。実DAWは未検証。

[separation-host/2](../../../../examples/sdk/separation-host/README.md#blocks) · Windows x64、rc.4のブロック処理例。8 kHzでモノラル180秒・ステレオ90秒に各37フレームを加えて検証。一時ファイルを使うオフライン処理です。

[separation-host/3](../../../../examples/sdk/separation-host/README.md#wav) · Windows x64、Python 3.12.14、rc.4でWAV保存を検証。12条件で2本のPCM16 WAVが一括処理と一致。失敗時の破棄8件。DAWへの取り込みは未検証。

[separation-host/4](../../../../examples/sdk/separation-host/README.md#import) · Windows x64、Python 3.12.14、rc.4。両方式で48 kHzの70,037フレームをモノラル・ステレオで一括配置。参照ホスト内のみ。

[separation-host/5](../../../../examples/sdk/separation-host/README.md#session) · Windows x64、Python 3.12.14で4条件の移動・復元・再保存後にWAVの完全一致を確認。参照ホストの1組のみ。実DAW・OSTFPは対象外。

[separation-host/6](../../../../examples/sdk/separation-host/README.md#set) · Windows x64、rc.4、Python 3.12.14。8 kHzの分割処理、WAV比較12件、異常系8件。両方式で48 kHzの70,037フレームを配置・復元。3組6トラックの重なりを全サンプル照合し、破損した組を拒否。同一レートのみ。実DAW・OSTFPは対象外。

[separation-host/7](../../../../examples/sdk/separation-host/README.md#remix) · Windows x64 rc.4, Python 3.12.14. 各トラックの音量とミュートを反映し、オフラインでステレオfloat32 WAVを出力。257と4093フレームの分割で全70,140フレームが一致。読み出し失敗時は出力なし。

[separation-host/8](../../../../examples/sdk/separation-host/README.md#controls) · Windows x64 rc.4, Python 3.12.14. 移動と保存後に音量とミュートを復元。ミュート時と解除時のWAVが各70,120フレーム一致。旧版は /2 非対応。

[separation-host/9](../../../../examples/sdk/separation-host/README.md#history) · Windows x64 rc.4, Python 3.12.14. 3出力を一括編集。Undo・Redo各70,116フレーム一致。不正な編集後も再実行可能。履歴はメモリー内128回。

[separation-host/10](../../../../examples/sdk/separation-host/README.md#cancel) · Windows x64 rc.4, Python 3.12.14. 60秒を88分割で出力。開始・途中・最終通知での中断時は出力なし。APIとCLIの再試行は70,116フレーム一致。

[separation-host/11](../../../../examples/sdk/separation-host/README.md#queue) · Windows x64 rc.4, Python 3.12.14. ワーカー1本で70,116フレーム一致。編集後の破棄、待機中・実行中の中断、出力先競合、失敗時の後始末を確認。

[separation-host/12](../../../../examples/sdk/separation-host/README.md#status) · Windows x64 rc.4, Python 3.12.14. 反復音源60秒と短い処理で7状態を照会。全フレーム処理後も未確定。確定待ちの編集で失効。

[separation-host/13](../../../../examples/sdk/separation-host/README.md#prepare-cancel) · Windows x64 rc.4, Python 3.12.14. 2組目の検証中に4か所で中断し、一時ファイルを解放。再実行は全70,116フレーム一致。

[separation-host/14](../../../../examples/sdk/separation-host/README.md#clip-counts) · Windows x64 rc.4, Python 3.12.14. 4か所の中断と2種類の照合エラーで検証済み1/2件、出力0フレーム。再実行は2/2件。

[separation-host/15](../../../../examples/sdk/separation-host/README.md#failure) · Windows x64 rc.4, Python 3.12.14. 失敗9件を検証。処理段階・原因・特定できたクリップ番号をパスなしで照会。finishは元の例外を維持。

[separation-host/16](../../../../examples/sdk/separation-host/README.md#finish-result) · Windows x64 rc.4, Python 3.12.14. 実際の保存先競合と模擬したリンク・後片付けの失敗でパスなしの結果を確認。保存済みWAVを保持。

[separation-host/17](../../../../examples/sdk/separation-host/README.md#submit-result) · Windows x64 rc.4, Python 3.12.14. 受付拒否10種、上限8件と再受付を確認。従来と70,037フレームのWAV一致。入出力障害は模擬。

[separation-host/18](../../../../examples/sdk/separation-host/README.md#queue-status) · Windows x64 rc.4, Python 3.12.14. 上限8件、6状態の同時集計と順不同の回収を確認。終了後も回収まで枠を保持。

[separation-host/19](../../../../examples/sdk/separation-host/README.md#cancel-queued) · Windows x64 rc.4, Python 3.12.14. 待機4件を取消。確定待ち・実行中・開始直後の各70,116フレーム一致。回収後に枠を解放。

[separation-host/20](../../../../examples/sdk/separation-host/README.md#collect) · Windows x64 rc.4, Python 3.12.14. 終了一覧の取得では保存せず、破棄時に別のファイルを保持。選択したWAVは全70,037フレーム一致。

[separation-host/21](../../../../examples/sdk/separation-host/README.md#preview) · Windows x64 rc.4, Python 3.12.14. ステレオ試聴用データを2回に分けて取得し、保存後の70,140フレームと一致。破棄とサイズ変更時の拒否を確認。実再生は未検証。

[separation-host/22](../../../../examples/sdk/separation-host/README.md#solo) · Windows x64 rc.4, Python 3.12.14. ミックスと4出力の個別試聴で各70,140フレーム一致。音量適用後も単独出力WAVと一致。実再生は未検証。

[separation-host/23](../../../../examples/sdk/separation-host/README.md#compare) · Windows x64 rc.4, Python 3.12.14. 原音とソロの比較で4成分それぞれ70,140フレームが期待値と一致。読取失敗後の再試行を確認。実再生は未検証。

[separation-host/24](../../../../examples/sdk/separation-host/README.md#reconstruction) · Windows x64 rc.4, Python 3.12.14. 原音とソロの位置一致。合成PCM16でモノHPSSとステレオpitch-combの各70,037フレームを再合成し全チャンネルで許容値超過なし。この試験では漏れ未評価。

[separation-host/25](../../../../examples/sdk/separation-host/README.md#quality) · Windows x64 rc.4, Python 3.12.14. 保存後の合成モノHPSSで調波→打音−21.03 dB、逆−10.94 dB。8打のピーク位置一致、冒頭10 msで1.47～1.98 dB低下。

[separation-host/26](../../../../examples/sdk/separation-host/README.md#stereo-quality) · Windows x64 rc.4, Python 3.12.14. 合成ステレオHPSSで16打のピーク位置一致。左右交換一致、無音側ゼロ。冒頭10 msは1.83～4.55 dB低下。

[separation-host/27](../../../../examples/sdk/separation-host/README.md#interaction) · Windows x64 rc.4, Python 3.12.14. 合成ステレオHPSSで片側固定6条件。反対側に持続音を加えると冒頭10 msで0.36～2.52 dB低下。ピーク位置一致。

[separation-host/28](../../../../examples/sdk/separation-host/README.md#modes) · Windows x64 rc.4, Python 3.12.14. 合成HPSSの共通・独立処理を比較。左右で打音をずらした場合の音量差の誤差は+1.83、+0.42 dB。聴感未評価。

[separation-host/29](../../../../examples/sdk/separation-host/README.md#prepare-modes) · Windows x64 rc.4, Python 3.12.14. ステレオWAV1本から共通・独立HPSSを準備。各70,037フレーム。中断・再試行・移動後の再読込を確認。

[separation-host/30](../../../../examples/sdk/separation-host/README.md#export-modes) · Windows x64 rc.4, Python 3.12.14. 共通・独立HPSSをステレオfloat WAV 2本に出力。各70,037フレームが試聴値と一致。開始位置はJSON。途中失敗時の破棄を確認。

[separation-host/31](../../../../examples/sdk/separation-host/README.md#import-modes) · Windows x64 rc.4, Python 3.12.14. 標準Pythonで共通・独立HPSSの2本を再配置。無音込み各70,140フレーム一致。破損・中断を検証。

[separation-host/32](../../../../examples/sdk/separation-host/README.md#verify-modes) · Windows x64 rc.4, Python 3.12.14. 独立ホストで原音照合。合成HPSS両方式各70,037フレームの誤差は0.00004以内。右だけの1フレームずれを検出。

[separation-host/33](../../../../examples/sdk/separation-host/README.md#verify-range) · Windows x64 rc.4, Python 3.12.14. 独立ホストでHPSS両方式各7区間を照合。原音コピーの再利用、中断・再試行、1フレーム単位の判定を確認。

[separation-host/34](../../../../examples/sdk/separation-host/README.md#error-spans) · Windows x64 rc.4, Python 3.12.14. 合成HPSSの右打音を1フレームずらし、0.00004超は右で共通236区間・独立18区間、左0。続きの取得も一致。

[separation-host/35](../../../../examples/sdk/separation-host/README.md#error-regions) · Windows x64 rc.4, Python 3.12.14. HPSS両方式で人工誤差9フレームを左右統合して4区間に集約。ピーク位置の読取と再開を確認。DAW画面は未検証。

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../SDK_COVERAGE_PLAN.md)

[音高ガイドで抽出](../sdk/source-separation/README.md#pitch-guided) · [2026.12.21-rc.3 プレリリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.21-rc.3) · Python例の --refine-harmonics で、80～200 msの合成音64条件の誤補正が16件から0件に減りました。単独の減衰音は±25セントのずれを16条件すべてで補正しました。

[音高ガイドで抽出](../sdk/source-separation/README.md#pitch-guided) · [2026.12.21-rc.2 プレリリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.21-rc.2) · Python例の --refine-harmonics で競合する倍音を確認し、合成音32条件で誤補正を16件から0件に減らしました。別の歌手の4テイクでは、音高をずらした8条件中7件で補正前より抽出誤差が減りました。

[音高ガイドで抽出](../sdk/source-separation/README.md#pitch-guided) · [2026.12.21-rc.1 プレリリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.21-rc.1) · Python例に倍音から音高を補正する --refine-harmonics を追加。VocalSetの母音4例で±25セントずらした24条件すべてで対象音の誤差が減り、伴奏の漏れは最大2.49 dB増えました。

[音高ガイドで抽出](../sdk/source-separation/README.md#pitch-guided) · [2026.12.20-rc.6 プレリリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.20-rc.6) · Python例の steady-phase/3 は音高が安定したまま減衰する音も補正します。220 Hzの合成音で、+25セントのずれを補正できた条件は12件中6件から12件に増えました。近接音96条件で誤補正はありませんでした。

[音高ガイドで抽出](../sdk/source-separation/README.md#pitch-guided) · [2026.12.20-rc.5 プレリリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.20-rc.5) · Python例の steady-phase/2 は近接音による誤補正を抑えます。220 Hzに218 Hzまたは222 Hzを重ねた48条件で、正しいガイドを変更した件数が30件から0件に減りました。

[音高ガイドで抽出](../sdk/source-separation/README.md#pitch-guided) · [2026.12.20-rc.4 プレリリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.20-rc.4) · Python例に任意の音高補正を追加。220 Hzに277 Hzを混ぜた合成音では±25、±50セントの指定ずれで抽出誤差が減少。残差の打音は72000フレーム目でピーク振幅95.83%を維持。+25セントのVocalSet母音4例は変化なし。連続追従と楽器識別は未対応。

[音高ガイドで抽出](../sdk/source-separation/README.md#pitch-guided) · [Source Separation 2026.12.20-rc.3 プレリリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.20-rc.3)。Windows x64の独立Cホストで共有・静的両構成と3通りの分割が一致。VocalSetの4人で誤差を測定。同音・倍音は残る。楽器別の分離、他OS、実DAWは未検証。

[分離結果の確認](../sdk/source-separation/README.md#separation-result) · HPSSの調波・打楽器成分と楽器別ステムの能力を分離。Windows x64で独立Cホストの共有・静的両構成、44分割、途中失敗、PythonでWAVとJSONの一括保存・失敗時の破棄を検証。楽器別の方式は未提供・未評価。


[五線・小節位置検出 0.1.0-rc.1 プレビュー](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)


> 開発時の計測記録は原文です。各項目のリンクから各言語の手順と測定条件を確認できます。

[再生中の小節の前で休みを分割](../../../../sdk/multi-rests/README.md#split-playhead) · 複小節休符を現在の小節の直前で分け、前後をそれぞれ2小節以上のまとまりとして表示します。 0.25.0-rc.1 · 公開プレビューの ZIP を再取得し、反復両回の各小節の先頭・末尾を検証済み。1パートの固定演奏順。DAW・描画は未検証。 (D6-113, Windows x64 CLI, CPython 3.12.14)

[再生中の小節を開く](../../../../sdk/multi-rests/README.md#reveal-playhead) · 複小節休符から再生中の小節を開き、前後で2小節以上続く休みをまとめ直します。 0.23.0-rc.1 · 候補。1パートの固定演奏順。DAW・描画は未検証。 (D6-113, Windows x64 CLI, CPython 3.12.14)

[複小節休符の再生位置](../../../../sdk/multi-rests/README.md#rest-playhead) · 演奏順の Tick から、保存済みの複小節休符の何小節目にいるかを取得します。 [0.22.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.22.0-rc.1) · 公開プレビュー。1パート、固定の演奏順に限定。DAW・描画は未検証。 (D6-113, Windows x64 CLI, CPython 3.12.14)

[再生位置から音符を探す](../../../../sdk/multi-rests/README.md#playhead) · 再生中の声部で、タイのどの音符を強調表示するかを小節・譜表・イベント ID から判断できます。 [0.20.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.20.0-rc.1) · 公開プレビュー。1パート内の1声部限定。DAW・描画は未検証。 (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27)

[反復時の発音位置を確認](../../../../sdk/multi-rests/README.md#phrase-visits) · 選択した声部の音符が演奏順のどこで鳴るかを、元の音符 ID と再生 Tick で確認できます。 0.18.0-rc.1 · 候補。1パート内の1声部限定。DAW・描画は未検証。 (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27)

[フレーズの移調](../../../../sdk/multi-rests/README.md#transpose-phrase) · 指定した声部の和音と後続音を半音単位でまとめて移調します。タイ、強弱記号、他声部と調号を保ちます。 [0.17.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.17.0-rc.1) · 公開プレビュー。1パート内の1声部限定。DAW・描画は未検証。 (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27)

[フレーズの伸縮](../../../../sdk/multi-rests/README.md#stretch-phrase) · 選択範囲の始点を固定し、音の長さと間隔を同じ比率で伸縮します。整数 Tick に収まらない場合は変更しません。 0.16.0-rc.1 · 候補。1パート内の1声部限定。DAW・描画は未検証。 (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27)

[フレーズ削除](../../../../sdk/multi-rests/README.md#delete-phrase) · 1声部の和音と後続音をまとめて削除し、後続の小節や他声部の位置を保ちます。空いた小節は指定範囲で複小節休符にまとめられます。 0.15.0-rc.1 · 候補。1パート限定。DAW・描画は未検証。 (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27)

[フレーズ移動](../../../../sdk/multi-rests/README.md#move-phrase) · 0.14.0-rc.1 候補。上声部の和音と次の音を間隔ごと移動します。元の範囲と重なっても音符 ID と下声部を保ち、小節線でタイを付け直します。 (Python SDK 1.1.27, Windows x64 CLI)

[フレーズを複製する](../../../../sdk/multi-rests/README.md#phrase) · 0.13.0-rc.1 候補。公開 Python SDK 1.1.27 の参照例です。先頭の休みを含めて三和音と後続音をまとめて複製し、音の間隔と下声を保ちます。複製先の範囲に同じ声部の音があれば、操作全体を拒否します。実DAWでは未検証です。

[音符や和音を複製する](../../../../sdk/multi-rests/README.md#copy) · [公開プレビュー 0.12.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.12.0-rc.1)。公開 Python SDK 1.1.27 の参照例です。上声の三和音を別の位置に複製すると、元の音と下声を保ったまま、複製先の小節線にタイが3本付きます。強弱記号は元の位置だけに残ります。実DAWでは未検証です。

[音符と和音の開始位置を移動する](../../../../sdk/multi-rests/README.md#move) · [公開プレビュー 0.11.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.11.0-rc.1)。公開 Python SDK 1.1.27 の参照例です。上声の三和音を小節線にまたがる位置へ動かすと、3音にタイが付きます。下声は元の位置に残り、後ろの2小節は長休符のままです。実DAWでは未検証です。

[和音の各音に別々の音高を指定する](../../../../sdk/multi-rests/README.md#revoice) · [公開プレビュー 0.10.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.10.0-rc.1)。公開 Python SDK 1.1.27 の参照例です。ド・ミ・ソのミを残し、ドをラに、ソをファに一度で変更できます。音の高低が入れ替わっても、タイと強弱記号は元の音符IDに結び付きます。実DAWでは未検証です。

[和音の一部を移調する](../../../../sdk/multi-rests/README.md#transpose-tones) · [公開プレビュー 0.9.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.9.0-rc.1)。公開 Python SDK 1.1.27 の参照例です。ド・ミ・ソのミとソを同時に3半音上げると、ド・ソ・ラ♯になります。タイ、強弱記号、後続の長休符を保ちます。実DAWでは未検証です。

[和音から複数の音を削除する](../../../../sdk/multi-rests/README.md#delete-tones) · [公開プレビュー 0.8.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.8.0-rc.1)。公開 Python SDK 1.1.27 の参照例です。三和音からミとソを一度に削除しても、ドのタイと強弱記号は残ります。全音を削除して範囲を指定すると、全声部が休む小節を長休符にまとめます。実DAWでは未検証です。

[和音に音を追加する](../../../../sdk/multi-rests/README.md#add-tone) · [公開プレビュー 0.7.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.7.0-rc.1)。公開 Python SDK 1.1.27 の参照例です。小節線をまたぐレにファ♯を重ねると、両方にタイが付きます。声部と表示先の譜表を引き継ぎ、後ろの長休符を保ちます。実DAWでは未検証です。

[和音の移調と音価変更](../../../../sdk/multi-rests/README.md#chord) · [公開プレビュー 0.6.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.6.0-rc.1)。公開 Python SDK 1.1.27 を使う参照例です。上声のミを選んでド・ミ・ソを長2度上げ、小節線を越えて伸ばすと、レ・ファ♯・ラの各音にタイが付きます。下声と後ろの3小節の長休符は保たれます。実DAWでは未検証です。

[Source Tick での小節展開と音符の変更](../../../../sdk/multi-rests/README.md#change) · [公開プレビュー 0.5.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.5.0-rc.1)。単体で指定区間と重なる長休符の小節を展開できます。公開 Python SDK 1.1.27 を使う参照例では、開始位置を保ったまま音高と長さを変更できます。下声の音を伸ばすとタイが付き、後ろの2小節は長休符のままです。実際のDAWでは未検証です。

[複小節休符の再グループ化と音符削除](../../../../sdk/multi-rests/README.md#delete) · 0.4.0-rc.1。公開SDK 1.1.27の参照例で2声の片方を削除すると2小節ずつの長休符が残り、もう片方の削除後に5小節をまとめた。取り消しで原本と一致。実DAW未検証。 [GitHub · multi-rests-v0.4.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.4.0-rc.1) · [ZIP · 36,277 B](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/multi-rests-v0.4.0-rc.1/multi-rests-0.4.0-rc.1-58fd33e55901.zip)

[複小節休符の部分展開と音符入力](../../../../sdk/multi-rests/README.md#entry) · 0.3.0-rc.1。展開は単体で実行。公開SDK 1.1.27を使う参照例では、7小節の途中にタイを伴う1音を入力し、前後に3小節と2小節の長休符を残して原本に戻せた。実DAW未検証。

[複小節休符の編集 0.2.0-rc.1](../../../../sdk/multi-rests/README.md#edit) · 2声11小節で選択、範囲変更、解除、取り消しを確認。公開SDK 1.1.27と4操作のバイト列が一致。独立配布の開発版。実DAW未検証。

[Multi-rests 0.1.0-rc.1](../../../../sdk/multi-rests/README.md#api) · Independent Python and JSON CLI preview for one part. Four groups across 11 measures matched released SDK 1.1.27. OSTF and MusicXML display comparisons report lost ranges and symbol style. Fixture-only round trip, no DAW coverage. [GitHub · multi-rests-v0.1.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.1.0-rc.1) · [ZIP · 18,999 B](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/multi-rests-v0.1.0-rc.1/multi-rests-0.1.0-rc.1-68d9dd36aa3a.zip)

[HPSS 2026.12.20-rc.1](../sdk/source-separation/README.md) · The C ABI and two roles are unchanged. Windows x64 shared and static consumers matched 44 blocks. On four VocalSet vowel excerpts, leakage into percussion fell by 2.46–7.60 dB. No DAW or blind listening test.

[Pitch boundary listening pairs](../sdk/portable-dsp/README.md#pitch-listen) · Windows Python example with four additional singers and a local CSV rating page. Eight pairs matched the measured records after isolated extraction. No human ratings or DAW claims. The existing frame diagrams still apply because the edit and clock are unchanged.

[Single staff CLI](../sdk/score-layout/README.md) · Independent P5 geometry preview. [PDF study](../examples/sdk/score-recognition/README.md) verifies page-relative recognition after translation and scaling. No new SDK exports. Existing review diagrams still apply.

2026-12-20 · develop ebb224a6c · OSTF 6.0.0 offline-singing/0.2 [trio vibrato](../../../../examples/sdk/offline-singing/trio_vibrato.py) tests all three pitch correlations, two assignments, unchanged lead and middle-only partial/full equality. Example host only. Listening, external engines, realtime and conversion untested. Next measure simultaneous consonants and attacks.

2026-12-20 · develop 14d24bed6 · OSTF 6.0.0 offline-singing/0.2 [phrase phase](../../../../examples/sdk/offline-singing/check_phrase_phase.py) tests phrase-specific offsets in a staggered duet, singer swaps, replay and an unchanged earlier phrase after a partial edit. Optional example. Listening, realtime, conversion and external engines untested. Next assess three simultaneous voices.

2026-12-20 · develop d314e66b8 · OSTF 6.0.0 offline-singing/0.2 [staggered vibrato](../../../../examples/sdk/offline-singing/check_staggered_vibrato.py) selects one lower phase for overlapping sustained vowels with independent onset clocks. Aligned regression and edited replay passed with both assignments. Host example only. Listening, external engines, conversion and realtime untested. Next compare phrase-specific offsets.

2026-12-20 · develop 65f4ed679 · OSTF 6.0.0 offline-singing/0.2 [duet phase selection](../../../../examples/sdk/offline-singing/duet_vibrato.py) covers two aligned automatic vibrato windows, explicit control guards, swapped profiles and pinned lower phase during partial edits. Host example only. Listening, staggered gates, conversion, realtime and external engines untested. Next examine partially overlapping vowels.

2026-12-20 · develop f0508d8c9 · OSTF 6.0.0 offline-singing/0.2 [phrase v8](../examples/sdk/offline-singing/phrase-v8.md) bundles optional example controls. Two 36-note lines, Japanese/French IPA choices, swapped profiles, partial lead and reused lower voice matched fresh rendering. Listening, realtime, conversion and external engines untested. Next measure sustained-note variation.

2026-12-20 · develop 9b115df02 · OSTF 6.0.0 offline-singing/0.2 [portamento balance](../../../../examples/sdk/offline-singing/check_portamento_balance.py) covers 12 reduced boundary steps, 75 ms control, unchanged phases and 60 ms checkpoint replay with both assignments. Optional example. Listening, realtime, external engines and conversion untested. Next combine vowel controls across longer phrases and edits.

2026-12-20 · develop 95e5fc141 · OSTF 6.0.0 offline-singing/0.2 [vowel portamento](../../../../examples/sdk/offline-singing/check_vowel_portamento.py) measures seven gates, ascending and descending pitch, curve protection, replay and matched duet mixes. Optional example. Six of twelve affected level steps increased. Next examine the lower voice. Listening, external engines, conversion and realtime untested.

2026-12-20 · develop 6b1f406d4 · OSTF 6.0.0 offline-singing/0.2 [linked nuclei](../../../../examples/sdk/offline-singing/check_linked_nuclei.py) compares consecutive short vowels with sustained references. Two profiles, both voices, replay and matched A/B mixes at 12+12 ms. Optional example only. Listening, realtime, conversion and external engines untested. Next measure 60–150 ms connected vowels.

2026-12-20 · develop c044fb855 · OSTF 6.0.0 offline-singing/0.2 [brief nucleus](../../../../examples/sdk/offline-singing/check_brief_nucleus.py) covers a 12 ms vowel crash, optional preservation of early /e/, spectral distance and replay for a Japanese/Spanish duet. Example only. Intelligibility, external engines, conversion and realtime untested. Next measure consecutive short vowels.

2026-12-20 · develop 3a4810685 · OSTF 6.0.0 offline-singing/0.2 [vowel rise](../../../../examples/sdk/offline-singing/check_vowel_rise.py) measures 20 vowel joins across two assignments. Eight peak rises decreased with unchanged surrounding PCM, replay and partial/full equality. Optional example. Listening, external engines, conversion and realtime untested. Next examine short vowel contrast.

2026-12-20 · develop 4ad8b8e92 · OSTF 6.0.0 offline-singing/0.2 [plain z](../../../../examples/sdk/offline-singing/check_plain_z.py) tests short uncurved joins within one octave, six automatic vibrato probes, replay and adding a curve with partial/full equality in two assignments. Optional example. Listening, external engines, conversion and realtime untested. Next measure voiced joins and levels across the phrase.

2026-12-20 · develop 0a5ded132 · OSTF 6.0.0 offline-singing/0.2 [early z](../../../../examples/sdk/offline-singing/check_early_z.py) tests optional anticipation into an authored bend, both singer assignments, checkpoint replay, partial/full PCM equality and protection of the preceding curve. Example only. Listening, external engines, conversion and realtime untested. Next measure uncurved note pairs.

2026-12-20 · develop 9b13fb137 · OSTF 6.0.0 offline-singing/0.2 [short z](../../../../examples/sdk/offline-singing/check_short_z.py) covers the former 36 ms cutoff, two assignments, 25 ms gate, partial/full and checkpoint replay. A one-frame consonant still leaves a large pitch jump. Example only. Listening, conversion, realtime and external engines untested. Next evaluate anticipation from uncurved vowels.

2026-12-20 · develop c91d1a5b5 · OSTF 6.0.0 offline-singing/0.2 [z into a bend](../../../../examples/sdk/offline-singing/check_z_curve.py) checked both singer assignments, exact partial lead and reused harmony vs full render, minimal Japanese replay and source/PCM pitch probes. Optional example only. Listening, external engines, conversion and realtime untested. Next examine short z near 36 ms.

2026-12-20 · develop 24e108c3d · OSTF 6.0.0 offline-singing/0.2 [short hold between bends](../../../../examples/sdk/offline-singing/check_bend_onset.py) corrects explicit vibrato onset depth. Both profiles passed split replay. The edit rendered the entire lead and reused the lower stem. No SDK or schema changes. Listening, conversion, external engines and realtime untested. Next verify partial lead replay on a longer phrase.

2026-12-20 · develop a6a9437ac · OSTF 6.0.0 offline-singing/0.2 [vibrato onset](../../../../examples/sdk/offline-singing/check_vibrato_onset.py) checked two singer assignments, early pitch variation, curve and zero-depth identity, split sustain and partial/full equivalence. Optional example only. Listening, conversion, realtime and external engines untested. Next check a joined sustain immediately after an authored bend.

2026-12-20 · develop 01f9167b4 · OSTF 6.0.0 offline-singing/0.2 [vibrato depth](../../../../examples/sdk/offline-singing/check_vibrato_depth.py) verified reduced pitch excursions, zero-depth phrase descent, curve bypass, singer swaps, split-note and partial/full identity. Example only. Listening, conversion, realtime and external engines untested. Next inspect pitch during the transition into vibrato.

2026-12-20 · develop 17200af9f · OSTF 6.0.0 offline-singing/0.2 [blind phase comparison](../../../../examples/sdk/offline-singing/blind_phase.py) measures interval variation for three settings in two singer assignments. Verified six comparisons and two identical controls with no listener responses. Browser playback, realtime and third-party engines untested. Example only. Next evaluate independent vibrato depth.

2026-12-20 · develop 711a3cfd2 · OSTF 6.0.0 offline-singing/0.2 [optional vibrato phase](../../../../examples/sdk/offline-singing/check_vibrato_phase.py) checked singer swaps, split and single vowel identity, checkpoint replay, curve bypass and partial/full renders. Example only. No listening, conversion, realtime or third-party tests. Next measure the interval between parts across phase choices.

2026-12-20 · develop 8ad846fa5 · OSTF 6.0.0 offline-singing/0.2 [optional z entry](../../../../examples/sdk/offline-singing/check_z_entry.py) checks vowel and consonant resume, partial/full identity, 4–12 kHz power and unchanged release in both assignments. Example only. Listening, conversion, realtime and external engines untested. Next check the held /i/ into final /k/.

2026-12-20 · develop 58750e3fd · OSTF 6.0.0 offline-singing/0.2 [optional z opening](../../../../examples/sdk/offline-singing/check_z_opening.py) checked /yzi/ and /uzi/ on both parts, 4–12 kHz power, glottal phase, unchanged /i/, checkpoint and partial/full identity. Example only. Listening, conversion, realtime and third-party engines untested. Next examine the preceding vowel closure.

2026-12-20 · develop dcf0fa451 · OSTF 6.0.0 offline-singing/0.2 [phrase v7](../examples/sdk/offline-singing/phrase-v7.md) combines existing example options. Japanese/French two-voice renders checked singer swaps, explicit lossy IPA choices, tempo bend, expanded settings and edited partial/full identity. No SDK or schema change. Listening, conversion, realtime and third-party engines untested. Next measure /my/ and /mu/ into /zik/.

2026-12-20 · develop 6df5156cc · OSTF 6.0.0 offline-singing/0.2 [descending /no/ revision 2](../../../../examples/sdk/offline-singing/check_descending_no.py) compares damping and pressure in two transitions across two assignments. Full PCM agrees with the short probes through 20 ms after release. Partial/full and upper voice identity checked. Optional example only. Listening, realtime and other engines untested. Next check combined settings on independent mixed lyrics.

2026-12-20 · develop dbb2e5bb2 · OSTF 6.0.0 offline-singing/0.2 [descending /no/](../../../../examples/sdk/offline-singing/check_descending_no.py) tests two lower-voice closures, swapped profiles, unchanged upper PCM, explicit curve bypass and partial/full identity. Optional Python example only. No SDK or schema changes. Listening, other engines and realtime remain untested. Next measure early /i/ → /no/ phase drift.

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Wide descending m](../examples/sdk/offline-singing/phrase-v6.md) — Optional resonance damping during high descents into open vowels. /ma/ の位相差と音量変化を測定。聴感未評価。仕様、SDK API、既定値は変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Blind high-register phrases](../examples/sdk/offline-singing/blind-ni.md) — Six treatment pairs and two identical controls, scored separately. 日西二声の試聴ページと回答集計を検証。聴感評価は未実施。仕様、SDK API、音声処理の変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [High ni range](../examples/sdk/offline-singing/phrase-v6.md) — Optional singer-dependent resonance ceiling and nasal onset smoothing. 高い「に」の音量推移と倍音を測定。聴感未評価。仕様、SDK API、既定値は変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [High ni balance](../examples/sdk/offline-singing/phrase-v6.md) — Optional singer-dependent H3 control with versioned internal resume state. 高い「に」の第3倍音を測定。聴感未評価。仕様、SDK API、既定値は変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [High ni transition](../examples/sdk/offline-singing/phrase-v6.md) — Optional resonator handoff across nasal and vowel checkpoints. 高い「に」の倍音と再開波形を確認。聴感未評価。仕様、SDK API、既定値は変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [High n](../examples/sdk/offline-singing/phrase-v6.md) — Optional fundamental support during high /n/ closures, with paired mi and ni probes. 高音の鼻音を比較。音高感と聞き取りは未評価。仕様、SDK API、既定値は変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Pre-note m](../examples/sdk/offline-singing/phrase-v6.md) — Optional nasal resonance support with measured harmonic ratios and matched duet excerpts. /m/ の閉鎖中の響きを調整。聞き取りやすさは未評価。仕様、SDK API、既定値は変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Balanced breath](../examples/sdk/offline-singing/phrase-v6.md) — Optional release attenuation relative to each sustained vowel. Measured two singer assignments and four pitch targets. 長母音の語尾を実測レベルで調整。聴感未評価。SDK API、既定値、仕様の変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Unequal duet endings](../examples/sdk/offline-singing/phrase-v6.md) — Compared offline-mix/1 and /2 on the same score with both singer assignments. 声部別の余韻とミックスの整列を検証。聴感未評価。SDK API、既定値、仕様の変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Terminal breath](../examples/sdk/offline-singing/phrase-v6.md) — Optional earlier voicing decay on held final vowels. Measured /o/ with both assignments and two keys. 曲末の声と息の減衰を調整。聴感未評価。仕様、SDK API、既定値は変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Timed vibrato](../examples/sdk/offline-singing/phrase-v6.md) — Optional duration-dependent entrance with phase recovery before release. Checked both assignments, written pitch curves, fixed vibrato rate and incremental output. 長音の揺れ始めを調整。聴感未評価。仕様とSDK APIの変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Held detail preview](../examples/sdk/offline-singing/held-unison.md) — Optional frequency-dependent blend evaluated on eight saved duets. Four smoother attacks with slightly less cancellation recovery. 長音の試聴版で声部の倍音配分を調整。聴感未評価。仕様とSDK APIの変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Held unison preview](../examples/sdk/offline-singing/held-unison.md) — Rebalance long unbent vowels releasing into silence, keeping both stems and the default mix. Verified eight duets and one incremental edit. 長いユニゾンの試聴用処理。声部の比率は変化。聴感未評価。仕様とSDK APIの変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Rising /e/ to /i/](../examples/sdk/offline-singing/phrase-v6.md) — Optional gain carried across the vowel boundary with a distinct checkpoint format. Both fixed and sliding peak steps fell in the transposed duet set. 高音への移行を調整し、後続子音と下声部のPCM保持を確認。聴感未評価。仕様とSDK APIの変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Transposed duets](../examples/sdk/offline-singing/phrase-v6.md) — Optional upper-register /i/ timing. Six lead entries showed smaller sliding rises but a higher maximum at the fixed vowel boundary. 全音符を3〜5半音移調し、歌手交換と高音域の発音を確認。聴感未評価。仕様とSDK APIの変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Short high /i/](../examples/sdk/offline-singing/phrase-v6.md) — Optional earlier resonance with --close-support. Checked Japanese and Spanish entries in both singer assignments, including the following consonant and resumed PCM. 高音の短い /i/ の冒頭を補強。聴感未評価。仕様とSDK APIの変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Combined phrase example](../examples/sdk/offline-singing/phrase-v6.md) — Japanese/Spanish duet with nasal, vowel and stop controls, five tempos and two singer assignments. Worker exceptions preserve unsupported event IDs. 日西混在の二重唱で先行子音と差分合成を確認。聴感未評価。仕様とSDK APIの変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Duration-aware vowel recovery](../examples/sdk/offline-singing/phrase-v5.md) — The example's optional voicedrise/2 reduced late level steps versus /1 on a duet. Added a short OSTF score with 50, 60 and 75 ms vowels. 短音の末尾と声部同期を確認。聴感未評価。仕様とSDK APIの変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Voiced rise](../examples/sdk/offline-singing/phrase-v5.md) — Optional short-aspiration envelope. In 16 duet entries the first step shrank while subsequent changes grew. Verified phase, timing and incremental output. 例示エンジンで息から母音への音量変化を調整。聴感は未評価。仕様とSDK APIは変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Pre-note stops](../examples/sdk/offline-singing/phrase-v5.md) — Optional vowel decay before /p t k/. Verified /t/ in a Japanese/French duet, /p k/ by substitution, unchanged burst PCM and matching incremental output. 例示エンジンのみ。破裂音の直前で減衰を調整し、歌手交換と途中再開を確認。聴感未評価。仕様とSDK APIは変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Nasal measurement correction](../examples/sdk/offline-singing/phrase-v5.md) — Four example checks now compare local PCM estimates with the phase increment ending on the same frame. Remeasured all four suites, with unchanged WAVs and improvement decisions. 参照位置を1フレーム訂正し比較表を更新。合成器、仕様、SDK APIの変更なし。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Open vowel bridge](../examples/sdk/offline-singing/phrase-v5.md) — Example engine gain across descending /o/ to /a/. Verified both assignments, authored pitch, filtered air residual and restart parity. No SDK or specification change. 気流ノイズを除いた再合成との差は独立した息の音声ではない。聴感とリアルタイム性能は未評価。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Open vowel release](../examples/sdk/offline-singing/phrase-v5.md) — Optional example engine only. Verified descending /o/ to /a/ across Spanish and Japanese units with a linear incoming curve, two assignments, unchanged phase and noise sequence and checkpoint parity. No API or format change. 声帯音源の息の比率を測定。自然さ、外部製品、リアルタイム性能は未評価。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Long nasal descents](../examples/sdk/offline-singing/phrase-v5.md) — Example engine only. Measured a modified 70 → 60 score in two assignments and internal 40–90 ms controls. Verified pulse and excitation identity and restart parity. No API or specification change. 長い下行の鼻音を検証。言語全般の聴感やリアルタイム性能は未評価。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Timed nasal crossing](../examples/sdk/offline-singing/phrase-v5.md) — Optional example engine, 19 internal pitch pairs per singer plus unchanged controls and two original score assignments. No SDK API or specification change. 62.5 ms の鼻音で38条件を比較。70 → 60 の冒頭に誤差増加あり。聴感、リアルタイム動作は未評価。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Nasal crossing](../examples/sdk/offline-singing/phrase-v5.md) — Optional example engine damping for a descending /n/. Two assignments, two words, one descending interval. Verified unchanged excitation, lower PCM pitch discrepancy over each sampled segment, resume and partial/full parity. No API or specification change. 鼻音前半の局所的な差と聴感は引き続き評価対象。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Nasal slope](../examples/sdk/offline-singing/phrase-v5.md) — Optional example engine timing within pre-note nasals. Verified /n/ rising five and falling seven semitones, unchanged clocks, phase at vowel onset and partial/full parity. No SDK API or specification changes. 鼻音内の局所音程推定と声帯パルスは完全には一致せず、聴感とリアルタイム性能は未評価。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Optional no arrival](../examples/sdk/offline-singing/phrase-v5.md) — Two assignments on a Japanese/Spanish fixture, shared lookahead, oscillator phase, 20 vowel restarts and partial/full parity verified. No SDK API or specification changes. 混在スコアで /no/ の音量を実測。鼻音途中の音程推定と聴感評価は未完了。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Optional ma arrival](../examples/sdk/offline-singing/phrase-v5.md) — Engine example only. Verified two assignments, unchanged oscillator phase, restart and partial/full parity, pitch-curve and namespace exclusions. No public SDK or specification changes. 同一音符内の /ma/ を検証。多言語全般の聴感、リアルタイム動作、外部製品の互換性は未評価。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Adaptive release](../examples/sdk/offline-singing/phrase-v5.md) — Measured the optional duet preview on /no/ and /mi/ before /m/. Verified fixed versus adaptive gain, unchanged following phones and partial/full parity. No SDK or specification changes. 二声の試聴例で母音末尾の上昇を測定。聴感とリアルタイム性能は未評価。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [linked unison](../examples/sdk/offline-singing/phrase-v5.md) — Optional 48 kHz mono two-stem preview after a 1–2880 frame rest. Tested aligned /no/ and /mi/ pickups in both assignments, silence, cancellation, pitch, curve, timing and namespace exclusions and partial/full parity. No SDK API or format changes. 歌い出しの音量を実測。自然さ、多言語全般、外部エンジン、リアルタイム動作は未評価。

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Sustained duet level / 二声の長音](../examples/sdk/offline-singing/phrase-v5.md).
The optional --sustain-level preview uses verified aligned stems and emits a separate WAV and sustain-level-preview/1 JSON report. check_sustain_level.py verifies moderate cancellation compensation and bypasses deep nulls, written bends and mismatches. No SDK or format declaration change. Listening and real time remain open.

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Lip opening / 唇の開き](../examples/sdk/offline-singing/phrase-v5.md).
Optional --mi-arrival adds 4224 frames of lookahead at 48 kHz and a versioned checkpoint byte. check_mi_arrival.py verifies the Spanish /m i/ transition and Japanese control, two singer assignments, vowel resume and pitch edit reuse. No SDK or format declaration change. Listening and real time remain open.

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Nasal pickup pitch / 休符後の鼻音の音程](../examples/sdk/offline-singing/phrase-v5.md).
Optional --pickup-slide uses the example engine's existing checkpoint slide field across short rests between identified phrases. check_pickup_slide.py verifies two Spanish syllables in a bilingual duet, local pitch estimates, checkpoint resume and edit reuse. No SDK or format declaration change. Listening and real time remain open.

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Short phrase gaps / 短い休符](../examples/sdk/offline-singing/phrase-v5.md).
Optional --close-phrases in the example engine scales the pre-rest release while keeping written silence. check_close_phrases.py checks two nasal pickups in a bilingual duet, zero-gap and 60 ms boundaries, singer swaps and pitch edit reuse. No SDK or format declaration change. Listening and real time remain open.

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Sustains and releases / 長音と語尾](../examples/sdk/offline-singing/phrase-v5.md).
Optional example --phrase-v5 combines articulation controls with graded vibrato and dynamics for separate vowels. check_phrase_v5.py verifies duration continuity on a mid-song gate, authored linear pitch, local PCM periodicity, two singer assignments and edit reuse. No SDK or format declaration change. Listening, tied vibrato and real time remain outside this check.

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Short tap timing / 弾き音の時刻編集](../examples/sdk/offline-singing/phrase-v4.md).
Example --tap-arrival now ramps from 28 to 34 ms and coordinates with --tap-approach. check_tap_span.py verifies timing edits with full lead replacement, pitch-only edits with suffix replacement, and unchanged lower-stem reuse. No SDK or format declaration change. Listening and real time remain open.

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Tap arrivals / 弾き音後の母音](../examples/sdk/offline-singing/phrase-v4.md).
The optional --tap-arrival example adds 3552 frames of lookahead at 48 kHz and versions its checkpoint state separately. check_tap_arrival.py verifies Spanish and Japanese vowel resumes, two assignments and edit reuse. No format or SDK declaration change. Listening and real time remain open.

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Rising /e i/ / 上行する連続母音](../examples/sdk/offline-singing/phrase-v4.md).
Optional example --ei-level shares the incoming /i/ checkpoint slot with --curved-oi-level. check_me_ire.py verifies level changes, onset resume, phase, two singer assignments and edit reuse on one Spanish/Japanese score. No SDK or format declaration change. Intelligibility and real time remain open.

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Adjacent front vowels / 連続する前舌母音](../examples/sdk/offline-singing/phrase-v4.md).
Example --clarify-e now declares at least 320 ms lookahead and uses harmonic support for short uncurved /e/ unless followed directly by /i/. check_front_vowels.py compares spelling へ, pronunciation え and IPA /e/ in two singer assignments. Reverse /e i/ coverage is internal PCM regression only. No SDK or format declaration change. Listening remains open.

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Vowel contrast / 母音の響き](../examples/sdk/offline-singing/phrase-v4.md).
Optional example --clarify-e in continuous.py. check_vowel_contrast.py measures a single /ne/ context per stem against 20 other vowels with two singer assignments and verifies early and later edit modes. Five-band distance is a signal measurement. Listening and intelligibility remain open. No SDK declaration or format change.

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Pitch approach / 目標音への移行](../examples/sdk/offline-singing/phrase-v4.md).
The optional example now balances gentle nonzero entries, fading out at 60 cents absolute initial offset. The --scoop fixture checks two singer assignments, phase and local PCM periodicity around the score pitch. This is neither octave detection nor a listening assessment. No schema or SDK API change.

2026-12-20 · OSTF 6.0.0 offline-singing/0.2 · [Post-s pitch bends / 子音後の音程変化](../examples/sdk/offline-singing/phrase-v4.md).
Example-only --bent-s-attack uses the first 40 ms of linear bends starting at zero cents. Verified opposite 30-cent excursions in two voice assignments, pre-roll PCM, phase, alignment and edited reuse with check_bent_s_attack.py. No SDK declaration or format change. Listening, general language coverage and real time remain open.

### 2026-12-20 · [Post-s vowel onset / 摩擦音後の母音](../examples/sdk/offline-singing/phrase-v4.md)

OSTF 6.0.0 offline-singing/0.2 example only, develop 53c236abd. check_s_attack_balance.py verified smaller peak 5 ms changes across four bilingual stems, two mixes and both recovery previews. Eighty internal pitch probes were measured separately. The optional pass excludes authored bends. Phase, resume and edited reuse checks passed. No SDK or format change. Listening pending.

### 2026-12-20 · [Unison crossfades / ユニゾン補正の両端](../examples/sdk/offline-singing/unison-recovery.md)

OSTF 6.0.0 offline-singing/0.2 preview example only, develop 68e5afa8e. Full check_unison_recovery.py and --verify passed. Independent entry and exit shapes reduced seven of eight maximum 5 ms level changes with one unchanged. Central PCM and consonants stayed exact. No SDK or format change. Listening pending.

### 2026-12-20 · [Unison recovery / ユニゾン相殺](../examples/sdk/offline-singing/unison-recovery.md)

OSTF 6.0.0 offline-singing/0.2 preview example only, develop 782acbb44. check_unison_recovery.py --verify and the CLI ran on existing verified bilingual renders. Four matched vowel interiors had reduced cancellation. Consonants, source PCM and the original mix stayed exact. The preview changes local voice weights. No SDK or format change. Listening pending.

### 2026-12-20 · [Nasal release into /a/ / 母音直前の鼻音](../examples/sdk/offline-singing/phrase-v4.md)

OSTF 6.0.0 offline-singing/0.2 example only, develop 17b2d26a8. check_ma_release.py verified smaller peak 5 ms changes in four bilingual stems, and 17 of 32 internal probes with 15 unchanged. Phase, checkpoint and edited reuse checks passed. No SDK or format change. Listening pending.

### 2026-12-20 · [Mid-register /n/ / 中音域の鼻音](../examples/sdk/offline-singing/phrase-v4.md)

OSTF 6.0.0 offline-singing/0.2 example only, develop 9632764c7. Optional --nasal-body records a resonance weight in +nbody/1. check_mano.py verified four bilingual stems, exchanged profiles, phase preservation, checkpoint resumes and edited reuse. Internal pitch probes are separate from host evidence. No SDK or format change. Listening pending.

### 2026-12-20 · [Descending /n/ in bilingual phrases / 混在歌詞の鼻音](../examples/sdk/offline-singing/phrase-v4.md)

OSTF 6.0.0 offline-singing/0.2 example only, develop 10327eb41. check_phrase_v4.py verified four smaller nasal level ranges relative to v3 with falling-n and curve options. Two profile assignments retained exact lead glottal phase and lower PCM. Resume and edited reuse checks passed. No SDK or format change. Listening and intelligibility pending.

### 2026-12-20 · [Unequal /o i/ gates / 異なる母音長](../examples/sdk/offline-singing/connected-lines.md)

OSTF 6.0.0 offline-singing/0.2 example only, develop 0d8b73146. check_unequal_oi.py verified tempo boundaries, six smaller sustained-vowel reversals and six smaller neighboring-vowel dips. Sixteen controls retained exact PCM and checkpoints. check_oi_handoff.py verified host reuse. check_long_oi.py reproduces the historical versions. Listening pending. No SDK or format change.

### 2026-12-20 · [Longer /i/ support / 長めの母音](../examples/sdk/offline-singing/connected-lines.md)

OSTF 6.0.0 offline-singing/0.2 example only, develop 4a46b4745. check_long_oi.py measured smaller dips in 30 upper cases with a slight increase in maximum overshoot. Four controls retained exact PCM and checkpoints. check_oi_handoff.py verified lower stems and host reuse. Engine ID changed, checkpoint layout retained. Listening pending. No SDK or format change.

### 2026-12-20 · [Upper /o i/ transition / 上声の母音接続](../examples/sdk/offline-singing/connected-lines.md)

OSTF 6.0.0 offline-singing/0.2 example only, develop 1b926f6ad. Optional --curved-oi-level uses a distinct +oilevel/1 checkpoint. check_oi_handoff.py matrix and edit cases ran separately. Seven upper dips decreased. All 12 lower stems remained exact. Partial reuse and full fallback agreed with fresh renders. No SDK or format change. Listening pending.

### 2026-12-20 · [Curved /o/ before /i/](../examples/sdk/offline-singing/connected-lines.md)

OSTF 6.0.0 offline-singing/0.2 example only, develop 2a657d809. check_curved_o.py compared 24 cases across two profiles. Four lower voice dips decreased, 20 unchanged. All six changed stems resumed exactly from both vowels. check_rising_curves.py isolates the earlier pitch comparison. No SDK or format change. Listening pending.

### 2026-12-20 · [Short rises / 短い上行](../examples/sdk/offline-singing/connected-lines.md)

OSTF 6.0.0 offline-singing/0.2 example only, develop 922b3cdb6. check_rising_curves.py verified the optional vowelarrival2 engine on two profiles and two voices, 24 short rises and eight unchanged 100 ms controls. Matched duet comparisons and exact suffix checks at 62.5 ms passed. The worst local RMS dip increased slightly. Listening pending. No SDK or format change.

### 2026-12-20 · [Connected vowels / 母音と指定音程](../examples/sdk/offline-singing/connected-lines.md)

OSTF 6.0.0 offline-singing/0.2 example only, develop f8b6577ad. check_connected_lines.py verified four descending arrivals into linear pitch curves, explicit ja/es IPA, two aligned profiles and swapped routing, anticipatory consonants, tempo changes and partial versus fresh PCM. The measured maximum oscillator step fell below 0.21 cents/sample. No SDK or format change. Listening, rising intervals and real-time use remain open.

[Short vowel level / 短い母音の終端音量](../examples/sdk/offline-singing/phrase-v3.md) · Optional shortoi2 example. Smaller second-half RMS drops in 13 cases, three non-dropping gates and eight controls unchanged. No SDK, default or protocol change. Listening pending.

[Short /o/ before /i/ · 語中の短い「お」](../examples/sdk/offline-singing/phrase-v3.md) · Optional shortOI example. Sixteen 8–14 ms gates, exact surrounding PCM and checkpoints, eight unchanged controls. No SDK, default or wire change. Listening pending.

[Unequal vowels / 長さの異なる母音](../examples/sdk/offline-singing/phrase-v3.md) · Optional quickcore2. Measured 32 unequal joins, 16 controls and 16 resumes. Existing /s/ release adapts within 6 ms. No default, SDK or protocol change. Listening pending.

[Short vowel nucleus / 短い母音の響き](../examples/sdk/offline-singing/phrase-v3.md) · Optional quickVowelCore in phrase-v3. Sixteen shorter /ne/ examples closer to aligned 160 ms reference, four 60 ms controls unchanged. No SDK, protocol or default change. Listening pending.

[Short vowel pitch / 短音の滑音](../examples/sdk/offline-singing/phrase-v3.md) · Optional shortslide2 example. Checked 20 vowel pairs at 25–60 ms and four 62.5 ms controls. Sixteen resumes matched. No SDK, protocol or default change. Listening pending.

[Brief descents / 短い母音の下行](../examples/sdk/offline-singing/phrase-v3.md) · Optional slide and level controls. Verified fifth and octave pitch trajectories through a tempo change, 100 ms controls and 16 resumes. No SDK, protocol or default change. Listening pending.

[Rising vowel / 低声上行](../examples/sdk/offline-singing/phrase-v3.md) · Optional vowellevel4 example. Twelve low-part approaches through one octave reached pitch and resumed exactly. Six smaller envelope steps, six unchanged. No SDK, default or protocol change. Listening pending.

[Vowel level / 母音の音量変化](../examples/sdk/offline-singing/phrase-v3.md) · Optional vowellevel3 example. Smaller maximum envelope steps than prior v3 on 24 e-o transitions. Two rising low cases still exceed v2. No SDK, default or protocol change. Listening pending.

[Connected vowel pitch / 連続母音のレガート](../examples/sdk/offline-singing/phrase-v3.md) · Optional phrase-v3 example bundle, equivalent to explicit options. Checked 24 rising/falling joins and resumes. Four e-o level steps increased. No SDK, wire or default change. Listening pending.

[Direct vowels / 連続母音](../examples/sdk/offline-singing/bilingual-gaps.md) · Optional briefgap2 example. Verified two voices and profiles across six gap lengths and 16 resumes at 10 ms. No SDK, wire or default change. Listening pending.

[Breath noise / 語尾の息](../examples/sdk/offline-singing/rest-e.md) · Optional clearreste3 engine example. Ten comparisons covering MIDI 51–53 at 84 BPM and MIDI 52 at 75/92 BPM. Phase and resume verified, perceptual quality unassessed. SDK and wire unchanged.

[Low /e/ · 低音の語尾](../examples/sdk/offline-singing/rest-e.md) · Optional clearreste2 example, MIDI 52 at three tempos on two voices. Five smaller harmonic rebounds and one larger rebound. Phase and resumed suffix checked. No SDK or wire change. Listening pending.

[Pre-rest /e/ · 休符前の長い /e/](../examples/sdk/offline-singing/rest-e.md) · Optional offline-singing/0.2 engine example. Measured harmonic balance and exact phase and resume behavior on two MIDI 62 stems. No format, SDK, default or adapter change. Perception, external engines and real-time use unverified.

[Sustained accents / 長音のアクセント](../examples/sdk/offline-singing/accent-host.md) · Optional host example. Duration-shaped accents preserve the last 260 ms of vowels longer than 445 ms. Tested 12 endings, s16 peak limits and strength edits. No SDK, wire, converter or format change. Listening, third-party engines and real-time behavior unverified.

[Whole-note accent host / 歌唱アクセント](../examples/sdk/offline-singing/accent-host.md) · Separate offline-singing/0.2 example. Explicit intensity and one timed vowel required. Dry input and source hashes tracked separately. Standard projection still rejects techniques. Two local engines checked for timing, only continuous for bilingual singing. No SDK, conversion or format changes. Listening and real-time operation unverified.

[Phrase vowel levels / 母音の強弱](../examples/sdk/offline-singing/phrase-level.md) · offline-singing/0.2 optional example `--phrase-level`. Two tempo maps, swapped singers, 168 Japanese/Spanish vowel gates and a partial mix verified. The level reference is specific to the example. No SDK, default, converter or format changes. Listening, third-party engines and real-time operation unverified.

[Nasal cycles / 鼻音の発声周期](../examples/sdk/offline-singing/nasal-core.md) · offline-singing/0.2 example `-nasalcurve5-restpitch/1` scales short descending level adjustments by accumulated cycles. Verified 5–30 ms gates, 17 phase variations, 12 renderer transpositions and a lower-voice partial edit. Listening, third-party engines and real-time behavior unverified. No SDK, format or converter change.

[Brief nasal leaps / 短い鼻音の跳躍](../examples/sdk/offline-singing/nasal-core.md) · offline-singing/0.2 example `-nasalcurve4-restpitch/1`. Tested 5–30 ms /m/ in two directions. Pitch followed the written slope, 10 and 15 ms descending levels were moderated. The 5 ms half-gate level rise remains. No SDK, converter or format changes. Listening, third-party engines and real-time operation unverified.

[Connected nasal leaps / 鼻音を挟む跳躍](../examples/sdk/offline-singing/nasal-core.md) · offline-singing/0.2 example `--nasal-curve` preserves both pitch endpoints above an octave for the tested 30 ms nasal. Two directions, 1200/1201/1460 cents, explicit Japanese mapping and partial render checked. No public SDK, converter or format changes. Listening, third-party engines and real-time operation unverified.

[Pre-note nasal pitch / 休符後の先行鼻音](../examples/sdk/offline-singing/nasal-core.md) · offline-singing/0.2 example `--nasal-curve` now keeps the receiving note's initial offset after silence. Tested /m/ with 50 and 200 ms rests and explicit Japanese substitution. Fresh /n/ tested only in the renderer. No SDK, format or converter changes. Listening, third-party engines and real-time operation unverified.

[Bent /mɯ/ and short gates / 短音とピッチカーブ](../examples/sdk/offline-singing/nasal-core.md) · offline-singing/0.2 optional `-nasalcore3/1` example. Verified two native routes, linear arrivals over 20–200 ms notes and an edited mix. No public SDK, converter, format or default changes. Listening, mapped bends, third-party engines and real-time operation unverified.

[Nasal onset energy / 鼻音後の音量](../examples/sdk/offline-singing/nasal-core.md) · offline-singing/0.2 optional `-nasalcore2/1` example, same checkpoint layout. Compared MIDI 69–81 on three routes, A4/D5 resume checked. Harmonic differences measured, perceptual distinction unverified. No public API, converter, format or default changes. Third-party engines and real-time behavior untested.

[High vowels after /m/ · 「む」の立ち上がり](../examples/sdk/offline-singing/nasal-core.md) · offline-singing/0.2 optional example engine state suffix `+nasal-core/1`. A4 and D5, three singer routes, exact vowel resume. H3/H2 contrast decreased slightly. Listening, external engines and real-time rendering unverified. No public SDK, format, default or conversion changes.

[Japanese /ɯ/ release / 日本語の語尾](../examples/sdk/offline-singing/close-tail.md) · offline-singing/0.2 example extension. D5 native release, strict diagnostic, explicit Japanese approximation, route swap and fresh vs reused mix checked. Updated optional engine identity for profiles supporting /ɯ/. No SDK, format, converter or default changes. Listening, third-party engines and real-time behavior unverified.

[High vowel endings / 高音の語尾](../examples/sdk/offline-singing/close-tail.md) · Optional offline-singing/0.2 example. Four D5 releases changed, 20 controls identical. Tested Spanish /u/, not Japanese /ɯ/. No public SDK, default, converter or format changes. Listening, external engines and real-time operation unverified.

[Terminal vibrato / 曲末のビブラート](../examples/sdk/offline-singing/smooth-cadence.md) · Optional offline-singing/0.2 example. Eight terminal /a/ stems, four descending pitch estimates each. Authored pitch curve and incremental PCM verified. No changes to SDK, defaults, converters or format. Perceptual quality, other engines and real-time use unverified.

[Breath before rests / 休符前の息遣い](../examples/sdk/offline-singing/breath-tail.md) · Optional offline-singing/0.2 renderer control. Eight slow pre-rest releases had smaller final level drops, increased air excitation energy and identical glottal phase. Partial lead edit matched fresh. No SDK, default, converter or specification changes. Listening and real-time operation unverified.

[Falling no / 下行する「の」](../examples/sdk/offline-singing/falling-no.md) · Optional offline-singing/0.2 control on top of phrase-v2. Four descending intervals changed and the first-line rise stayed above v1. Unchanged lead and slow PCM, lower edit matched fresh. No SDK, bundle default, converter or specification changes. Listening and real-time operation unverified.

[Three bilingual lines / 3行の混在歌唱](../examples/sdk/offline-singing/phrase-v2.md) · Optional offline-singing/0.2 renderer bundle. Two tempo maps and two route assignments, 12 matched comparisons. Fast lower-voice /n/ entry improved numerically while its internal rise steepened. No SDK, default, format or converter change. Listening, external engines and real-time operation unverified.

[Rising no / 上行する「の」](../examples/sdk/offline-singing/linked-no.md) · Optional offline-singing/0.2 example renderer. Four two-voice cases separated glide and level control. Early full and late incremental lead edits matched fresh output. No SDK, default, converter or format changes. Listening, other engines and real-time operation unverified.

[Lip closure in ma / 「ま」の強弱](../examples/sdk/offline-singing/ma-contrast.md) · Optional offline-singing/0.2 example renderer control. Eight Japanese/Spanish stems verified for unchanged vowel PCM, timing and glottal phase. One incremental lower-voice edit matched fresh output. No default, SDK, converter or format changes. Listening, external engines and real-time processing unverified.

[Shared frication / 摩擦音での接続](../examples/sdk/offline-singing/short-unison.md) · Optional offline-singing/0.2 example. Eight sample-identical /s/ transitions in 16 bilingual cases. Six flagged phone intervals remain. No changes to public SDK, format, converters or default rendering. Listening, external engines and real-time behavior unverified.

[Before release / 破裂前の接続](../examples/sdk/offline-singing/short-unison.md) · Optional offline-singing/0.2 example. Tested /t/ with both profile assignments, 8 transitions in 16 cases. Eight nasal controls retained their whole previews. This supersedes the earlier untested /t/ note for the new closure mode only. SDK, score contracts, defaults and converters unchanged. No external timing, listening or real-time claim.

[Stop transition / 無声破裂音での接続](../examples/sdk/offline-singing/short-unison.md) · Optional offline-singing/0.2 example preview only. Three p/k transitions at 48 kHz, nine unchanged whole-take previews. No remaining flagged intervals in this fixture. No SDK, format, default rendering or converter changes. Listening, /t/ and real-time behavior unverified.

[Harmony transitions / 和声との移行](../examples/sdk/offline-singing/short-unison.md) · Optional offline-singing/0.2 preview guards harmony and pitch curves. Twelve phase/interval cases at 48 kHz left four flagged phone intervals. Incremental edit matched fresh PCM. No public SDK, specification, converter or default synthesis change. Listening and real-time behavior unverified.

[Whole-take phase selection / フレーズ単位の位相選択](../examples/sdk/offline-singing/short-unison.md) · Optional short unison preview chooses among supplied receipts. Seven deliberately offset examples verified. No SDK, format, default rendering or real-time change. Listening pending.

[Short unison / 短いユニゾン](../examples/sdk/offline-singing/short-unison.md) · Optional two-stem preview limits constructive overlap on matching short vowels. Cancellation is reported only. No SDK, format or real-time change. Intelligibility untested.

[Brief /h/ / 短い息](../examples/sdk/offline-singing/first-hearing.md) · Optional offline example `--brief-h` changes pressure rise inside short IPA /h/ events. Verified two profiles and 24 entries with exact vowel resume. No intelligibility, real-time or SDK coverage claim.

[Fast phrases / 速い歌詞](../examples/sdk/offline-singing/first-hearing.md) · Optional offline example `-longair3` decouples gain from shortened aspiration. 24 fast voice renders compared with the option disabled. All vowel resumes matched. No format, SDK or real-time change. Listening pending.

[Onsets by phase / 位相別の発音](../examples/sdk/offline-singing/first-hearing.md) · Optional offline example `-longair2` balances the first 30 ms of qualifying vowels. Verified 32 phase pairs and 16 direct IPA probes. No SDK, format, real-time or language coverage change. Listening pending.

[Aspirated entries / 息から母音へ](../examples/sdk/offline-singing/first-hearing.md) · Optional offline example `--long-air-blend`. Seven of eight /ha, ho/ entries showed smaller peak RMS steps. One lower part worsened. No SDK, real-time or format change. Listening pending.

[Release trajectory / 語尾全体](../examples/sdk/offline-singing/first-hearing.md) · Optional offline example `-cleare4`. Measured 26 overlapping windows per matched clip, including an edited mixed-language duet. No SDK, format, conversion or real-time change. Listening pending.

[Air and harmonics / 息と倍音](../examples/sdk/offline-singing/first-hearing.md) · Optional offline example `-cleare3` adjusts mid-register closure timing. Tested periodic, gated and continuous air at MIDI 57 and partial edit at 56. No SDK, format or conversion changes. Listening pending.

[Pulse phase / 声帯の位相](../examples/sdk/offline-singing/first-hearing.md) · Five held /e/ cases at MIDI 55–57 and four pulse offsets. Spectral step decreased in 36/60 comparisons. No synthesis, SDK or format change. Listening pending.

[Middle register / 中間音域](../examples/sdk/offline-singing/first-hearing.md) · Optional offline example `-cleare2` filters terminal air. 22 suffix pairs include 4 bypass checks and 5 larger spectral changes. No SDK or format changes. Listening pending.

[Held final /e/ / 長い /e/ の音色](../examples/sdk/offline-singing/first-hearing.md) · Optional offline example flag `--clear-final-e`. Two profiles × two parts verified for spectral balance and checkpoint replay. No SDK, format, conversion or real-time change. Listening pending.

[Release air isolation / 語尾の息の分離](../examples/sdk/offline-singing/first-hearing.md) · Offline example only. Three /i/ probes separate periodic source motion, open-phase noise and terminal air. Normal WAV pairs unchanged. No listening verdict or SDK contract change.

[Release pitch audit / 語尾の音程測定](../examples/sdk/offline-singing/first-hearing.md) · OSTF 6.0.0 offline-singing/0.2 example only. Lag and phase trends differ for three of ten matched /i/ pairs. No listening, language or real-time claims. SDK and format unchanged.

[Held release rates](../examples/sdk/offline-singing/first-hearing.md) at 44773de83 covers offline-singing/0.2 control sweeps and 10 PCM rate probes. Two full-depth PCM cases showed larger rebounds. No SDK or specification change. Listening, external engines and real-time use remain unverified. Next compare independent pitch estimates after `check_release_rates.py held rates-next`.

[Held vowel releases](../examples/sdk/offline-singing/first-hearing.md) at e435f548c covers optional offline-singing/0.2 falling endings, 12 stems, exact resumes and partial duet rendering. No public API or format change. Listening, external engines and real-time use remain unverified. Next vary exit phases after `check_held_release.py held-next`.

[Stereo preview](../examples/sdk/offline-singing/first-hearing.md) at 6a9b116da covers optional post-mix stereo PCM in offline-singing/0.2 examples, 522240 exact fold-down frames and 28 nasal transitions. Engine output remains mono. No SDK or specification change. Listening, external engines and real-time use remain unverified. Next inspect longer phrase dynamics after `check_stereo_preview.py sung-n stereo-next`.

[Sung /n/](../examples/sdk/offline-singing/first-hearing.md) at faf91035e covers 28 /n/ gates in offline-singing/0.2 previews, 11 adjusted /ni/ entries and regression checks on /m/. Lower steps decreased, mono 5 ms steps stayed unchanged. No SDK or specification change. Listening, external engines and real-time use remain unverified. Next compare mono and stereo after `check_sung_n.py sung-n-next`.

[Shared nasal focus](../examples/sdk/offline-singing/first-hearing.md) at 76ced49f9 covers offline-singing/0.2 monitor mixes for 11 /m/ releases and byte-identical conventional previews for 16 pairs. Only synthetic gates covered /n/. No SDK or specification change. Listening, external engines and real-time use remain unverified. Next render /n/ controls after `check_nasal_focus.py harmony nasal-next`.

[Optional lead focus](../examples/sdk/offline-singing/first-hearing.md) at 2a114e432 covers offline-singing/0.2 monitor mixes, 16 aligned pairs, 21 attenuated vowels and 91 untouched vowels. No SDK or format changes. Some onset steps increase. Listening, external engines and real-time use remain unverified. Next inspect nasal onset steps after `check_lead_focus.py harmony focus-next`.

[Thirds and fifths](../examples/sdk/offline-singing/first-hearing.md) at 5124f65d2 covers offline-singing/0.2 aligned 3/4/7-semitone pairs with per-vowel guards, 112 interval estimates and exact partial editing. No SDK or specification change. Listening, arbitrary harmonies, external engines and real-time use remain unverified. Next inspect relative vowel levels after `check_thirds_fifths.py harmony-next`.

[Octave vowel bands](../examples/sdk/offline-singing/first-hearing.md) at a83fbf3b6 covers offline-singing/0.2 phase refinement with three equal-power band probes, 16 paired phrases, 112 vowels and exact partial editing. No SDK or format change. Listening, arbitrary harmony, external engines and real-time use remain unverified. Next compare non-octave intervals separately after `check_octave_contour.py hearing-contour octave-next`.

[Octave preview](../examples/sdk/offline-singing/first-hearing.md) at 6c444425b covers offline-singing/0.2 aligned octave receipts without pitch curves. Verified 16 pairs, lower pulse phase selection, rejection of mismatched scores and exact partial mix. No SDK or format change. Listening, arbitrary harmonies, external engines and real-time use remain unverified. Next inspect spectral balance after `check_octave_contour.py hearing-contour octave-next`.

[Optional phrase contour](../examples/sdk/offline-singing/first-hearing.md) at bfd622d61 covers offline-singing/0.2 example PCM, 16 leads, 112 center windows, written bends, exact resumes and partial duet rendering. No SDK or specification change. Listening, external engines and real-time use are unverified. Next measure lower parts and summed releases with `first_hearing.py --phrase-contour hearing-next`.

[Vowel rise after /s/](../examples/sdk/offline-singing/first-hearing.md) at 6a4566cdd covers offline-singing/0.2 example rendering, five window widths on two /se/ entries, 50 vowel/pitch probes and exact resumes. No public API or specification changes. Listening, external engines and real-time use remain unverified. Next measure pitch trajectories on the same eight scores from `first_hearing.py hearing-next`.

[Resonances before vowel onset](../examples/sdk/offline-singing/first-hearing.md) at 89dbf9f9f covers offline-singing/0.2 example PCM. Six of eight /s/ transitions had a smaller maximum 5 ms step. Two /se/ transitions stayed unchanged. Exact resumes and edited duet verified. No public API or specification change. Listening, external engines and real-time use unverified. Next inspect phrase 2 after `check_s_tract.py hearing-next tract-next`.

[Vowel entry comparison](../examples/sdk/offline-singing/first-hearing.md) at 3693d1fb8 covers offline-singing/0.2 example PCM, 112 Japanese/Spanish joins, four exact resumes and one byte-identical partial duet edit. No public API or format change. Human listening, external engines and real-time performance remain unverified. Next inspect residual /s/ steps with `check_air_onset.py hearing-next comparison-next`.

[First-hearing transcription](../examples/sdk/offline-singing/first-hearing.md) at 1419032bc covers two counterbalanced offline-singing/0.2 forms, 16 level-matched leads and separate first and replay answers. PCM and simulated control checks passed. Real browser playback, human intelligibility and naturalness unverified. No SDK or format change. Next measure transitions after `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/first_hearing.py hearing-next`.

[Blind expression study](../examples/sdk/offline-singing/blind-expression.md) at b6d0af6e0 covers eight offline-singing/0.2 example pairs with separate preference, paired naturalness and transcription fields. PCM, template syntax and decoding checked. No listener ratings or browser playback verification. No SDK or format change. Next prepare distinct lyrics for first-hearing trials after `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/blind_expression.py study-next`.

[Terminal vowel breath](../examples/sdk/offline-singing/breath-release.md) at 5956de019 covers optional --final-breath in the offline-singing/0.2 example. Two profiles, two voices, six vowel lengths, padded silence, resume and edited mix checked. No SDK or format change. Listening and real-time use unverified. Next prepare randomized listening comparisons from `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_final_breath.py final-next`.

[Falling /n/ in a bilingual duet](../examples/sdk/offline-singing/wave-release.md) at 46ac6c03b covers optional --falling-n in the offline-singing/0.2 example. Two lead profiles, 54 excerpts, tempo change, singer switch, resume and pitch edit verified. Listening, real-time use and broader language coverage unverified. No SDK or format change. Next examine repeated me and the ending after `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_falling_n.py falling-n-next`.

[Repeated duet inflection](../examples/sdk/offline-singing/repeated-s.md) at 8d47b6eb6 covers optional --s-inflection in the offline-singing/0.2 example. Two voices, two synthetic profiles, six notes, two rests, tempo change, resume and pitch edit verified. Pitch estimates search near the written period. Listening and real-time operation unverified. No SDK or format change. Next test mixed-language lines after `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_s_inflection.py sa-se-next`.

[Brief vowel entries after s](../examples/sdk/offline-singing/s-onset-level.md) at 591b9d345 cover --brief-s with --s-onset-level in the offline-singing/0.2 example. 135 excerpt checks, silence, resumed PCM and an edited mix passed. Listening and real-time use unverified. No SDK or format change. Next compare repeated syllables across a phrase after `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_brief_s_onset.py brief-entry-next`.

[Brief /s/ and /z/](../examples/sdk/offline-singing/fricative-z.md) at 05b217944 covers optional --brief-s in the offline-singing/0.2 example. Three profiles, three pitches, seven durations, resume and incremental mix checked. No SDK or specification change. Listening and real-time use remain unverified. Next compare different following vowels and rests after `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_brief_s.py brief-s-next`.

[Register and friction](../examples/sdk/offline-singing/wind-song.md) at b90a972e2 covers optional --z-balance in the offline-singing/0.2 example. Three profiles, 48 transpositions, bilingual PCM outside both /z/ intervals, resume and edited mix checked. No SDK or specification change. Listening and real-time use unverified. Next compare /s/ and /z/ on matched notes after `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_z_balance.py z-register-next`.

The [brief voiced z level example](../examples/sdk/offline-singing/wind-song.md) at 394629e0d checks PCM descriptors and oscillator pitch in 63 cases. Level range narrowed in 15 cases and the other 48 buffers were unchanged. No SDK or format change. Listening and real-time use remain unverified. Next compare nearby registers after `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_wide_z.py brief-z-next`.

[Short /z/ comparison](../examples/sdk/offline-singing/wind-song.md) at ae3eb4c1b covers 63 oscillator trajectories and matched bilingual audio in offline-singing/0.2. Full interval level range rose in the 46.875 ms case. Listening and real-time use remain unverified. No SDK or specification change. Next trace that interval with `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_wide_z.py short-z-next`.

In the [offline-singing/0.2 example](../examples/sdk/offline-singing/wind-song.md) at 24a79693f, joint gain after the first 6 ms of /z/ reduces mean range relative to glide alone across six descents per profile. Target MIDI 62, anticipation 75 ms. No SDK or specification change. Listening pending. Next vary both parameters after running `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_wide_z.py wide-z-next`.

The [wide z comparison](../examples/sdk/offline-singing/wind-song.md) on develop at c494a0e4d covers optional 13–18 semitone descents in the offline-singing/0.2 example. All 18 onset steps decreased, while the mean level range across the consonant increased in each profile. Pitch source, friction band, resume and edited mixes checked. Listening, other engines and real-time use remain unverified. No SDK or format change. Next, repeat `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_wide_z.py wide-z-demo` to evaluate the level trough.

The [rounded vowel level example](../examples/sdk/offline-singing/wind-song.md) on develop at 96a4b9c9b adds optional --rounded-level to continuous.py in OSTF 6.0.0 offline-singing/0.2. No SDK or format change. check_rounded_level.py passed across three lead profiles. Six pitches on each native profile retained over 95% of the original /y/ to /u/ harmonic distance. Compact uses an explicit approximation. Listening, external products and real-time use remain untested. Next run `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_rounded_level.py rounded-demo` and measure the following /z/ onset.

The [bilingual descent](../examples/sdk/offline-singing/wind-song.md) at develop cec7d5fbe adjusts continuous.py in OSTF 6.0.0 offline-singing/0.2. No SDK or format change. check_wind_fall.py and check_falling_nasals.py passed. Mean maximum 2 ms onset changes fell from 2.476 to 1.552 dB on extended and 2.376 to 1.290 dB on compact. The following /y/ remains weak. Listening, external products and real-time use remain untested. Next run `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_wind_fall.py wind-fall-demo` and compare /y/ and /u/ at the same pitch.

The [descending nasal comparison](../examples/sdk/offline-singing/mixed-nasal.md) at develop 0f48ceeab adjusts continuous.py in OSTF 6.0.0 offline-singing/0.2. No SDK or format change. check_falling_nasals.py, check_bent_closure.py and check_nasal_support.py passed. Mean whole /m/ range fell from 13.045 to 10.130 dB on extended and 11.452 to 8.692 dB on compact. Onset range rose by up to 0.55 dB. Listening, external products and real-time use remain untested. Next run `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_falling_nasals.py fall-demo` and vary /m/ duration in longer lyrics.

The [pitch curve and nasal example](../examples/sdk/offline-singing/mixed-nasal.md) at develop 39ecade8c adjusts continuous.py in OSTF 6.0.0 offline-singing/0.2. No SDK or format change. check_bent_closure.py, check_nasal_curve.py and check_upper_n.py passed. Mean largest 2 ms onset change fell from 2.276 to 1.527 dB on extended and 1.557 to 1.060 dB on compact. Whole nasal range rose up to 0.037 dB in individual cases. Listening, external products and real-time use remain untested. Next run `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_bent_closure.py bend-demo` and measure departing bends before descending /m/ and /n/.

The [high n comparison](../examples/sdk/offline-singing/mixed-nasal.md) at develop aaf30bc4b adjusts continuous.py in OSTF 6.0.0 offline-singing/0.2. No SDK or format change. check_upper_n.py and check_brief_closure.py passed. The whole nasal range at MIDI 78 fell from 7.274 to 3.182 dB on extended and 9.077 to 3.670 dB on compact. Compact /e/ at MIDI 80 increased by 0.34 dB. Listening, external products and real-time use are untested. Next run `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_upper_n.py upper-demo` and check bends and unequal intervals.

The [mixed nasal example](../examples/sdk/offline-singing/mixed-nasal.md) at develop b73cead45 adjusts continuous.py for OSTF 6.0.0 offline-singing/0.2. No SDK or format change. check_brief_closure.py passed with a 120 to 100 BPM change. Mean RMS ranges fell from 1.944 to 1.491 dB on extended and 1.513 to 0.856 dB on compact with explicit IPA mapping. Individual increases reached 0.179 dB. Listening, external products and real-time use remain untested. Next run `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_brief_closure.py closure-demo` and vary the register before nasal entries.

The [unequal pitch interval example](../examples/sdk/offline-singing/rounded-line.md) on develop at 658e28ea4 adjusts continuous.py in OSTF 6.0.0 offline-singing/0.2. No SDK or format change. check_back_exit.py, check_back_arrival.py and check_back_step.py passed. Mean exit range fell from 2.450 to 1.606 dB on compact-wide and 2.804 to 1.729 dB on extended. Two individual ranges increased. Harmonic comparisons do not establish intelligibility. External products and real-time use remain unverified. Next run `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_back_exit.py exit-demo` and check short vowels before consonants in mixed lyrics.

The [descending i/u example](../examples/sdk/offline-singing/rounded-line.md) on develop at d8aa35f35 adjusts continuous.py in OSTF 6.0.0 offline-singing/0.2. No SDK or format change. check_back_arrival.py and check_back_step.py passed. The full lead-in reduced the entry range from 3.908 to 1.282 dB on compact-wide and 2.011 to 1.033 dB on extended with short-vowel controls enabled. Exit range increased by up to 0.420 dB in the sweep. Listening, external products and real-time use remain unverified. Next run `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_back_arrival.py arrival-demo` and measure unequal intervals around /u/.

The [moving i/u example](../examples/sdk/offline-singing/rounded-line.md) on develop at ef730d2d8 extends continuous.py in offline-singing/0.2 for OSTF 6.0.0. No SDK or format change. check_back_step.py, check_back_join.py and check_front_step.py passed. Mean boundary ranges fell from 5.510 to 2.929 dB (extended) and 5.004 to 2.380 dB (compact-wide). Pitch probes, checkpoint resume and partial mix equality passed. Listening, external engines and real-time use remain unverified. Next run `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_back_step.py back-step-demo` and measure individual increases in context.

The [high i/u transition example](../examples/sdk/offline-singing/rounded-line.md) on develop at 46dcf7075 covers examples/sdk/offline-singing/continuous.py backjoin (OSTF 6.0.0, offline-singing/0.2). check_back_join.py and check_rounded_line.py verified level, pitch, control cases, resumed PCM and edited mix equality. No SDK or format changes. Listening, third-party and live tests remain open. Next run PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_back_join.py back-demo and compare unequal pitches.

The [brief high pitch steps](../examples/sdk/offline-singing/rounded-line.md) on develop at 54c19a25e cover examples/sdk/offline-singing/continuous.py frontslide (OSTF 6.0.0, offline-singing/0.2). check_front_step.py and separate bypass probes verified level, pitch, controls, exact resume and edited mixes. No SDK or format changes. Listening, external and live use remain open. Next run PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_front_step.py step-demo and measure transitions into /u/.

The [high front vowel example](../examples/sdk/offline-singing/rounded-line.md) on develop at 53148de04 covers examples/sdk/offline-singing/continuous.py briefjoin (OSTF 6.0.0, offline-singing/0.2). check_front_join.py and check_rounded_line.py passed for level, pitch, resumed PCM and edited mix. No SDK or format change. Listening, third-party and live tests remain open. Next run PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_front_join.py front-demo and compare unequal pitches.

The [rounded line](../examples/sdk/offline-singing/rounded-line.md) on develop at 87a55d777 tests examples/sdk/offline-singing/mixed_entries.py --line compact-wide and continuous.py briefcore (OSTF 6.0.0, offline-singing/0.2). check_rounded_line.py and the direct CLI verified three close vowels, resumed PCM, chorus reuse and edited mixes. No SDK or format changes. Tone, listening, third-party and live tests remain open. Next run PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_rounded_line.py demo and measure high-vowel pitch and level transitions.

The [mapped vowel line](../examples/sdk/offline-singing/mixed-entries.md) on develop at ae02af6b6 covers examples/sdk/offline-singing/mixed_entries.py --line (OSTF 6.0.0, offline-singing/0.2). check_mapped_line.py switch and edit checks, separate short probes, both CLI routes and check_mixed_entries.py passed. No SDK or format changes. Compact retains an approximate vowel. Listening, tone, third-party and live use remain untested. Next run PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_mapped_line.py demo and compare direct rounded vowel support.

The [eight-note line](../examples/sdk/offline-singing/vowel-level.md) on develop at f5037fb55 covers examples/sdk/offline-singing/continuous.py vowellevel2 (OSTF 6.0.0, offline-singing/0.2). check_vowel_line.py verified seven transitions across two profiles, pitch probes, exact resume and edited mix equality. No SDK or format changes. Listening, third-party engines and real-time operation remain untested. Next run PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_vowel_line.py line-demo and inspect pitch changes where approximations share a vowel.

The [voicing level example](../examples/sdk/offline-singing/rest-entry.md) on develop at ee8a7c6ec covers examples/sdk/offline-singing/continuous.py --rest-entry-level (OSTF 6.0.0, offline-singing/0.2). The 15 check_rest_entry_level.py cases, edited mixes and separate check_curve passed. Additional offline lookahead is 105 ms. No SDK or format changes. Listening, third-party engines and live use remain untested. Next run PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_rest_entry_level.py level-demo and compare longer phrases across vowels.

The [rest edge example](../examples/sdk/offline-singing/short-rest.md) on develop at 2b4bdb13b covers examples/sdk/offline-singing/continuous.py shortrest2 (OSTF 6.0.0, offline-singing/0.2). Both check_rest_edge.py sweeps and check_edit(240) ran separately. Silence, next onset, resume and mix equality were verified. Japanese phrase probes ran in memory due to low disk space. No SDK or format changes. Listening, external engines and live use remain untested. Next run PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_rest_edge.py edge-demo and inspect post-rest attack levels.

The [pre-rest fall example](../examples/sdk/offline-singing/reattack-core.md) on develop at 86e80b760 covers examples/sdk/offline-singing/continuous.py repeatcore6 (OSTF 6.0.0, offline-singing/0.2). check_rest_fall.py verified rest silence, unchanged following PCM and fresh mix equality after timing and pitch edits. No SDK or format changes. Listening, external engines and live use remain untested. Next run PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_rest_fall.py rest-demo and inspect short-gap releases and onsets.

The [short fall example](../examples/sdk/offline-singing/reattack-core.md) on develop at bc70d3cd0 tests examples/sdk/offline-singing/continuous.py repeatcore5 (OSTF 6.0.0, offline-singing/0.2). check_short_fall.py verified early peak reduction in both profiles, unchanged onset and release, exact resume and edited mixes. No SDK or format changes. Listening, external engines and live use remain untested. Next run PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_short_fall.py fall-demo and compare pre-rest gates.

The [one-sided slide example](../examples/sdk/offline-singing/reattack-core.md) on develop at d9b420039 covers examples/sdk/offline-singing/continuous.py repeatcore4 (OSTF 6.0.0, offline-singing/0.2). check_single_slide.py and check_reattack_core.py verified central pitch, exact resume and edited mixes. No SDK or format changes. Listening, external and live tests remain open. Next run PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_single_slide.py slide-demo and inspect boundary levels.

The [equal-pitch example](../examples/sdk/offline-singing/unison-core.md) on develop at 41e3c8df4 tests the optional repeatcore3 renderer in examples/sdk/offline-singing/continuous.py (OSTF 6.0.0, offline-singing/0.2). check_unison_core.py and check_reattack_core.py passed for harmonic variation, resumed PCM and edited mixes. No SDK or format changes. Listening, external engines and live use remain untested. Next run PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_unison_core.py unison-demo and vary just one interval.

The [middle vowel comparison](../examples/sdk/offline-singing/reattack-core.md) on develop at bc025cd6e updates the OSTF 6.0.0 offline-singing/0.2 reference engine identity to repeatcore2 for the optional reattack treatment. Five probes measured harmonic and level variation in extended. Compact output was unchanged. Both profiles passed resume and incremental checks. No SDK or format change. Listening, vowel discrimination, automatic readings, external engines, conversion and real-time operation remain untested. Next run `python examples/sdk/offline-singing/check_reattack_core.py core-demo` with PYTHONPATH=sdk/python/src and vary vowel duration and register.

The [middle syllable example](../examples/sdk/offline-singing/reattack-core.md) on develop at 1d8872b7f reserves pitch between two marked slides in the OSTF 6.0.0 offline-singing/0.2 reference engine. Two profiles verified five central pitch probes, four exact resumes and two partial edits. No SDK or format change. Listening, pronunciation, automatic readings, external engines, conversion and real-time operation remain untested. Next run `python examples/sdk/offline-singing/check_reattack_core.py core-demo` with PYTHONPATH=sdk/python/src and compare middle vowel levels and contrast.

The [short syllable example](../examples/sdk/offline-singing/brief-reattack.md) on develop at 76dc0a8a4 adds an optional +brief-reattack/1 checkpoint extension to the OSTF 6.0.0 offline-singing/0.2 reference engine. Two singers verified unequal vowel durations, four resumes and two incremental edits. No SDK or format change. Listening, pronunciation, automatic readings, external engines, conversion and real-time use remain untested. Next run `python examples/sdk/offline-singing/check_brief_reattack.py brief-demo` with PYTHONPATH=sdk/python/src and check three consecutive syllables.

The [close-vowel singer comparison](../examples/sdk/offline-singing/close-reattack.md) on develop at 8cf42b97e retains marked attacks across distinct close vowels in the OSTF 6.0.0 offline-singing/0.2 reference engine. Extended and compact verified fifths both ways, IPA decisions, score timing and four exact resumes. No SDK or format change. Listening, pronunciation accuracy, automatic readings, external engines, conversion and real-time use remain untested. Next run `python examples/sdk/offline-singing/check_close_reattack.py singer-demo` with PYTHONPATH=sdk/python/src and examine short mixed-language syllables.

The [slide landing example](../examples/sdk/offline-singing/slide-landing.md) on develop at c66b2bdcd trims local vowel peaks in the OSTF 6.0.0 offline-singing/0.2 reference engine. Compact verified octave levels, pitch and resume parity and unaffected fifths. No SDK or format change. Listening, pronunciation, other singers, external engines, conversion and real-time operation remain untested. Next run `python examples/sdk/offline-singing/check_slide_landing.py landing-demo` with PYTHONPATH=sdk/python/src and compare native and approximated vowels in memory.

The [wide slide example](../examples/sdk/offline-singing/wide-reentry.md) on develop at bbbecf90a scales explicit reentry duration in the OSTF 6.0.0 offline-singing/0.2 reference engine. Compact verified fifths and octaves both ways, four exact resumes and three unchanged intervals in memory. No SDK or format change. Listening, pronunciation, other singers, external engines, conversion and real-time use remain untested. Next run `python examples/sdk/offline-singing/check_wide_reentry.py wide-demo` with PYTHONPATH=sdk/python/src and examine level changes on wide descents.

The [sliding reattack example](../examples/sdk/offline-singing/reattack-slide-support.md) on develop at 6b7796d35 combines explicit slides and close-vowel support in the OSTF 6.0.0 offline-singing/0.2 reference engine. Compact verified two semitone directions, exact resumes and partial parity. No SDK or format change. Listening, pronunciation, other intervals, external engines, conversion and real-time use remain untested. Next run `python examples/sdk/offline-singing/check_reattack_slide_support.py slide-demo` with PYTHONPATH=sdk/python/src and probe larger intervals in memory.

The [mapped vowel example](../examples/sdk/offline-singing/reattack-support.md) on develop at b253a9650 preserves close-vowel resonance under marked attacks in the OSTF 6.0.0 offline-singing/0.2 reference engine. The five-language IPA fixture verifies compact and extended switching, four explicit approximations, vibrato reset, three resumes and partial parity. No SDK or format change. Listening, pronunciation, automatic readings, external engines, conversion and real-time operation remain untested. Next run `python examples/sdk/offline-singing/check_reattack_support.py mapped-demo` with PYTHONPATH=sdk/python/src and probe explicit slides across unequal pitches.

The [short hold example](../examples/sdk/offline-singing/curve-vibrato-exit.md) on develop at c6492ab39 scales vibrato before matching bends in the OSTF 6.0.0 offline-singing/0.2 reference engine. Two profiles verified a 250 ms Japanese vowel, split and resume parity and full lead regeneration with lower reuse. Compact also covered the 600 ms boundary. No SDK or format change. Listening, other languages, external engines, conversion and real-time use remain untested. Next run `python examples/sdk/offline-singing/check_curve_vibrato_exit.py exit-demo` with PYTHONPATH=sdk/python/src and compare mixed-language phrases.

The [vibrato entry example](../examples/sdk/offline-singing/curve-vibrato-entry.md) on develop at 7509dfc21 counts connected vowel time after a bend in the OSTF 6.0.0 offline-singing/0.2 reference engine. Two profiles verified pitch probes, explicit flat curves, reattack and mismatch guards and checkpoint resumes. An extended final-point edit verified partial parity separately. No SDK or format change. Listening, other languages, external engines, conversion and real-time operation remain untested. Next run `python examples/sdk/offline-singing/check_curve_vibrato_entry.py vibrato-demo` with PYTHONPATH=sdk/python/src and check short holds before bends.

The [curve swell example](../examples/sdk/offline-singing/curve-swell.md) on develop at 043419f3f shares phrase dynamics across matching bends in the OSTF 6.0.0 offline-singing/0.2 reference engine. Two profiles verified pitch probes, a deliberate semitone jump, checkpoint resumes and partial parity. No SDK or format change. Listening, other languages, external engines, conversion and real-time operation remain untested. Next run `python examples/sdk/offline-singing/check_curve_swell.py curve-demo` with PYTHONPATH=sdk/python/src and compare plain-to-curve transitions.

The [sustained vowel example](../examples/sdk/offline-singing/swell-voice.md) on develop at 73cc626df links pulse closure to existing phrase dynamics in the OSTF 6.0.0 offline-singing/0.2 reference engine. Two profiles verified one versus three notes, both checkpoint resumes and partial parity across a tempo change. No SDK or format change. Listening, other languages, external engines, conversion and real-time operation remain untested. Next run `python examples/sdk/offline-singing/check_swell_voice.py swell-demo` with PYTHONPATH=sdk/python/src and examine holds with authored pitch curves.

The [soft voice example](../examples/sdk/offline-singing/soft-voice.md) on develop at 0b97c2a72 varies glottal closure per singer in the OSTF 6.0.0 offline-singing/0.2 reference engine. The bilingual duet verifies pitch, harmonic balance, cache invalidation and partial rendering. No SDK or format change. Listening, external engines, conversion and real-time operation remain untested. Next run `python examples/sdk/offline-singing/check_soft_voice.py soft-demo` with PYTHONPATH=sdk/python/src and test effort changes during holds.

The optional [inhale level example](../examples/sdk/offline-singing/inhale-level.md) on develop at 78b1afa86 applies host gain to the OSTF 6.0.0 offline-singing/0.2 trio. It verifies local vowel tracking, silence, unchanged consonants and normal-level breaths. No SDK or format change. Listening, vocal effort, external engines, conversion and real-time operation remain untested. Next run `python examples/sdk/offline-singing/check_inhale_level.py quiet-demo` with PYTHONPATH=sdk/python/src and compare vowel harmonics at matched levels.

The [three-part inhale example](../examples/sdk/offline-singing/chorus-inhale.md) on develop at ffa4bfc0e uses OSTF 6.0.0 offline-singing/0.2 host-side layers. The Japanese/Spanish fixture verifies consonant protection, order independence and incremental parity after a middle entrance edit. No SDK or format change. Listening quality, external engines, conversion and real-time use remain unverified. Next run `python examples/sdk/offline-singing/check_chorus_inhale.py chorus-demo` with PYTHONPATH=sdk/python/src and compare soft passages.

### offline-singing/0.2 · develop ee9e9f5c8

[Staggered breathing / 交互の息継ぎ](../examples/sdk/offline-singing/staggered-inhale.md) covers optional --protect-voices in inhale_preview.py. Two stems checked for consonant protection, host recomputation after timing edits and original PCM preservation. Listening and larger ensembles remain open. 公開APIと仕様は変更なし。次は check_staggered_inhale.py を基に三声を検証。

### offline-singing/0.2 · develop bd89d8864

[Inhale stem / 吸気音の別トラック](../examples/sdk/offline-singing/inhale-preview.md) covers an optional host preview in inhale_preview.py. Verified explicit gap selection, separate 48 kHz WAV placement and dry-stem preservation. Listening remains open. 公開APIと仕様に変更なし。次は check_inhale_preview.py を基に他声部と重なる息継ぎを検証。

### offline-singing/0.2 · develop 74c725dc3

[Pitch turns and rests / 音程の折り返しと息継ぎ](../examples/sdk/offline-singing/bend-turn.md) covers bentsustain2 in continuous.py. Verified the 160 ms boundary, exhale duration, silent rest, four resumes and a partial edit. Listening remains open. 公開APIと仕様は変更なし。次は check_bend_turn.py を基に休符長と吐息を検証。

### offline-singing/0.2 · develop 2312997bb

[Final bends / 語尾の上行と下行](../examples/sdk/offline-singing/bent-sustain.md) covers optional --bent-sustain in continuous.py. Verified opposite bends, unchanged fast bends, four exact resumes and a partial edit. Listening remains open. 公開APIと仕様は変更なし。次は check_bent_sustain.py を基に音程の折り返しと息継ぎを検証。

### offline-singing/0.2 · develop 4cd1430bf

[Pitch bends / 混在歌詞の音程](../examples/sdk/offline-singing/pasito.md) covers optional --bent-air-level for small returning linear curves in continuous.py. Verified glottal pitch through a tempo change, swapped singers, six resumes and a curve-only partial edit. Listening remains open. 公開APIと仕様は変更なし。次は check_pasito.py を基に持続母音のカーブを検証。

### offline-singing/0.2 · develop 30f6c68e3

[A little star / きみとちいさなほし](../examples/sdk/offline-singing/little-star.md) covers optional --short-air-level in continuous.py. Measured six vowel attacks, two linked pitch glides, exact resumes and an incremental mix. Listening remains open. 公開APIと仕様は変更なし。次は check_little_star.py を基にピッチカーブと混在言語を検証。

### offline-singing/0.2 · develop 47cabf07d

[Ki, chi, shi / き・ち・し](../examples/sdk/offline-singing/ki-chi-shi.md) covers the dedicated /ɕ/ checkpoint marker and release exclusion in continuous.py. Verified 12 resumes, unchanged consonants, two protected endings and a partial lead edit. Listening remains open. 公開APIと仕様は変更なし。次は check_ki_chi_shi.py を基に旋律のある歌詞を検証。

### offline-singing/0.2 · develop 6989281ca

[Palatal /i/ onset / 「ひ」の強弱](../examples/sdk/offline-singing/palatal-i-level.md) covers optional --palatal-i-level in continuous.py. Measured a Japanese /çi/ duet and eight lower-part excerpt pitches, with suffix and edit checks. Listening and other consonants remain open. 公開APIと仕様は変更なし。次は check_palatal_i_level.py で他の口蓋音との接続を検証。

### offline-singing/0.2 · develop 1b605ef08

[Two sung lines / 二行の歌唱](../examples/sdk/offline-singing/phrase-v1.md) covers continuous.py --phrase-v1 and mirecovery2. Explicit flags and the combined option negotiated identical capabilities on both singers. Six resumes and a partial duet edit matched. Listening remains open. 公開APIと仕様は変更なし。次は check_phrase_v1.py を基に子音の異なる旋律を検証。

### offline-singing/0.2 · develop d53a0239d

[Mi and lead changes / 「み」と主声の切替](../examples/sdk/offline-singing/mi-recovery.md) covers optional --mi-recovery in continuous.py. Four resumed stems, unchanged vowel PCM, a lead-only switch and a repeated CLI render matched. Listening remains open. 公開APIと仕様は変更なし。次は check_mi_recovery.py を基に長い歌唱での併用を検証。

### offline-singing/0.2 · develop 69dbb369c

[Dynamics of me / 「me」の強弱](../examples/sdk/offline-singing/me-recovery.md) covers optional --me-recovery in continuous.py. Checked two /m/ entries per stem, 48 kHz phase and PCM timing, resumes and a compact duet edit. Listening remains open. 公開APIと仕様は変更なし。次は check_me_recovery.py を基に /mi/ とシンガー切替を検証。

### offline-singing/0.2 · develop 93da419a8

[Pitch after rests / 休符後の音程](../examples/sdk/offline-singing/rest-nasal-slide.md) covers optional --rest-nasal-slide in continuous.py. Checked /na/ phase trajectories, vowel PCM, eight resumes and a compact duet edit. Listening and /m/ remain open. 公開APIと仕様は変更なし。次は check_rest_nasal_slide.py を基に言語切替時の /m/ を検証。

### offline-singing/0.2 · develop 386daf953

[Short rests / 短い休符](../examples/sdk/offline-singing/na-attack.md) covers naattack2 in continuous.py. Checked 30–50 ms consonants, unchanged vowels and eight exact resumes at 48 kHz. Listening and pitch changes remain open. 公開APIと仕様に変更なし。次は check_short_na.py を基に休符後の音程移行を検証。

### offline-singing/0.2 · develop edc6deb3a

[Phrase-initial na / 「な」の歌い出し](../examples/sdk/offline-singing/na-attack.md) tests optional --na-attack in continuous.py with 50 and 60 ms nasal leads. Four resumes and the incremental mix matched. Short consonants and listening remain open. 公開APIと仕様は変更なし。次は check_na_attack.py で短い子音を検証。

### offline-singing/0.2 · develop 1c7e34e1e

[Two line endings / 二行の歌い終わり](../examples/sdk/offline-singing/wave-lines.md) covers optional --s-sustain in the example renderer. Checked Japanese/Spanish timing at 120 → 100 → 80 BPM, eight resumed stems and partial/reused mix equality. Listening, external engines, conversions and real-time behavior remain untested here. 公開APIと仕様に変更なし。次は check_wave_lines.py で休符後の母音を測る。

### OSTF 6.0.0 · offline-singing/0.2 · short bilingual gaps

On develop at 8ed199ab4 the [optional example](../examples/sdk/offline-singing/bilingual-gaps.md) adjusts voiced decay before short rests. With PYTHONPATH=sdk/python/src run `python examples/sdk/offline-singing/check_bilingual_gaps.py gap-demo`. Six gap lengths, two profiles and two voices preserved silence and the next consonant. Sixteen resumes and four repeatable WAVs passed. No SDK or score changes. Intelligibility, listening quality, other languages, external engines, conversion and real time remain untested. Next compare connected and separated words in a longer bilingual phrase.

### OSTF 6.0.0 · offline-singing/0.2 · repeated s

On develop at 586c0097e the [optional example](../examples/sdk/offline-singing/repeated-s.md) compares frame-anchored friction with and without interior smoothing. With PYTHONPATH=sdk/python/src run `python examples/sdk/offline-singing/check_repeated_s.py repeated-demo`. Two Japanese profiles and voices preserved articulation edges, vowels and rests with smoothing enabled. Sixteen resumes and eight repeatable WAVs passed. No SDK or score changes. Listening, other languages, external engines, conversion and real time remain untested. Next check bilingual lyrics with short gaps.

### OSTF 6.0.0 · offline-singing/0.2 · vowel entry after s

On develop at 00d0c4645 the [example engine](../examples/sdk/offline-singing/s-onset-level.md) optionally eases steep rises in the first 6 ms of a vowel. With PYTHONPATH=sdk/python/src run `python examples/sdk/offline-singing/check_s_onset_level.py onset-demo`. The bilingual fixture preserved consonant PCM, peaks, checkpoints and partial/full equality. In 40 engine probes 39 rises decreased and one stayed unchanged. No SDK or score changes. Listening, external engines, conversion and real time remain untested. Next compare repeated s across rests.

### OSTF 6.0.0 · offline-singing/0.2 · Japanese and Spanish nasal releases

On develop at 8184902dc the [optional example](../examples/sdk/offline-singing/wave-release.md) extends pre-note m and n releases into e. With PYTHONPATH=sdk/python/src run `python examples/sdk/offline-singing/check_wave_release.py wave-demo`. All 48 cycle comparisons improved, while the fixed 5 ms step rose on lower ne. Twelve resumes, a lead switch, lower reuse and partial/full equality passed. No SDK or score changes. Listening, other languages, external engines, conversion and real time remain untested. Next measure the final s to e onset.

### OSTF 6.0.0 · offline-singing/0.2 · low nasal release

On develop at 409d955fd the [optional example](../examples/sdk/offline-singing/low-ni.md) adjusts release duration by pitch period. With PYTHONPATH=sdk/python/src run `python examples/sdk/offline-singing/check_low_ni.py low-demo`. Full-cycle steps decreased for five notes, two profiles and four phase origins. Fixed 5 ms steps rose slightly at E3. Resume and previous linked nasal checks passed. No SDK or score changes. Listening, other languages, external engines, conversion and real time remain untested. Next compare mixed-language phrases with varied vowels.

### OSTF 6.0.0 · offline-singing/0.2 · connected nasal releases

On develop at 148f5d757 the [optional example](../examples/sdk/offline-singing/linked-nasals.md) scales the n to i transition by register. With PYTHONPATH=sdk/python/src run `python examples/sdk/offline-singing/check_linked_nasals.py linked-demo`. Japanese rising and falling duets passed phase, eight resume and four repeated WAV checks. No SDK or score changes. Listening, other languages, third-party engines, conversion and real time remain untested. Next measure the falling E3 release over whole pitch periods.

### OSTF 6.0.0 · offline-singing/0.2 · pre-note m into i

On develop at 665944c54 the [optional example](../examples/sdk/offline-singing/mi-opening.md) opens the tract over up to 34 ms. With PYTHONPATH=sdk/python/src run `python examples/sdk/offline-singing/check_mi_opening.py mi-demo`. Eight pitches and two profiles showed 14 smaller peak RMS steps, one tie and one increase of about 0.005 dB. G4 glottal phases matched despite differing waveform estimates. Two vowel resumes and repeated WAVs matched. No SDK or score change. Listening, other languages, third-party engines, conversion and real time remain untested. Next compare connected m and n releases into i.

### OSTF 6.0.0 · offline-singing/0.2 · even held accents

On develop at 181d288ce the [optional example](../examples/sdk/offline-singing/even-hold.md) keeps eight lead accents within a 0.14 dB range across 120→60 BPM on Japanese み. With PYTHONPATH=sdk/python/src run `python examples/sdk/offline-singing/check_even_hold.py even-demo`. Two profiles, unequal voice divisions, 16 exact resumes and four repeatable WAVs were checked. No score or SDK contract changes. Listening, other languages, third-party engines, conversion and real time remain untested. Next investigate the unchanged nasal onset pitch estimate against oscillator phase.

### OSTF 6.0.0 · offline-singing/0.2 · short holds

On develop at f1cca8c02 the [offline example](../examples/sdk/offline-singing/short-hold.md) scales a marked pulse with the shorter vowel. With PYTHONPATH=sdk/python/src run `python examples/sdk/offline-singing/check_short_hold.py short-demo`. Six G4 lengths and two profiles passed on Japanese み, including both resumes at 75 ms. Prior long PCM and states matched. No SDK or score changes. Listening, other languages, external engines, conversion and real time remain untested. Next check alternating durations across tempo changes.

### OSTF 6.0.0 · offline-singing/0.2 · light rearticulation

On develop at 1d4fc718d the [example engine](../examples/sdk/offline-singing/hold-attack.md) supports optional --hold-attack within a held vowel. check_hold_attack.py and check_reattack.py passed after recovering disk space. Lead PCM outside two 46 ms windows, lower PCM, oscillator phase, resumed output and edited partial synthesis matched their respective controls. No SDK or score change. Listening, third-party engines, conversion and real time remain untested. Next reduce intermediate storage and test shorter gates using `python examples/sdk/offline-singing/check_hold_attack.py attack-demo` with PYTHONPATH=sdk/python/src.

### OSTF 6.0.0 · offline-singing/0.2 · split holds

On develop at 445b4b950, [the optional preview](../examples/sdk/offline-singing/phrase-holds.md) joins aligned same-pitch IPA vowels across unequal note counts. Two runs of `python examples/sdk/offline-singing/check_phrase_holds.py hold-demo` with separate destinations and PYTHONPATH=sdk/python/src reproduced both WAV pairs. The four Japanese and Spanish RMS ranges decreased from 3.10–3.50 to 1.45–1.87 dB. Single-note checks and partial/full equality passed. No change to SDK or format contracts. Listening, external engines, conversion and real time remain untested. Next compare rendered reattacks at these boundaries.

[Unison within a phrase](../examples/sdk/offline-singing/phrase-unison.md) in offline-singing/0.2 (develop ba5d00257) tested two aligned single-note vowel holds in connected Japanese and Spanish, tempo changes and one edit out of unison. No public SDK or format change. Multi-note holds, listening, external engines and real-time use remain untested here.

[Joint unison comparison](../examples/sdk/offline-singing/unison-mix.md) in offline-singing/0.2 (develop 3f4941053) compared 60 trusted local renders and remeasured 15 written mixes. Three reduced level range by over 0.1 dB against both earlier methods. No public SDK or format change. Listening, connected lyrics, external engines and real-time use untested here.

[Balanced hold](../examples/sdk/offline-singing/balanced-hold.md) in offline-singing/0.2 (develop a2978cd41) tested a centered shelf for four retained Spanish unisons, 15 zero-offset mixes and an edit out of unison. This is an optional offline preview. No SDK or format change, listening, external engine or real-time evaluation.

[Five sustained vowels](../examples/sdk/offline-singing/unison-vowels.md) in offline-singing/0.2 (develop c8a4e7b07) tested optional three-band selection with 60 Spanish syllable renders and a separate vowel preview. Eleven of fifteen cases reduced level range. No SDK or format change. Continuous Spanish singing, listening, other engines and real-time use remain untested here.

[Sustained unison](../examples/sdk/offline-singing/unison-phase.md) in offline-singing/0.2 (develop c489b85ff) selected a lower oscillator offset on G4 /i/ with three vibrato settings. Minor third and changed final note excluded. Partial and full edits matched. No public SDK or format change. Other vowels, listening, external engines and real-time use untested here.

[Nasal interference](../examples/sdk/offline-singing/nasal-motion.md) in offline-singing/0.2 (develop 41efef77b) reduced measured short rises at a nine-semitone join. The octave control and a pitch edit exercised rejection. Edited and fresh previews matched, including combined consonant modes. No SDK or format change. Listening, external engines and real-time use untested.

[Oral opening](../examples/sdk/offline-singing/oral-opening.md) in offline-singing/0.2 (develop a3222f12c) tested optional pre-note m/n transitions to a/o, six resumes and an edited Spanish ma. Japanese no showed smaller lead rises and larger short-window duet rises. Unchanged defaults. No SDK or format change, listening test, external engine or real-time verification.

[Duet nasals](../examples/sdk/offline-singing/duet-nasals.md) in offline-singing/0.2 (develop b70b85247) tested aligned Japanese and Spanish m/n, combined stop previews and a partial pitch edit. The 3 dB cap left a 2.62 dB onset loss. No public SDK or format changes. Listening, real-time use and external engines untested.

[HPSS harmonic and percussive outputs](../sdk/source-separation/README.md) matched whole-clip processing bit for bit in a separate C host using relocated Windows x64 shared and static installs. Both outputs retained all 2,880,037 stereo frames at 16 kHz across 44 blocks. Three cancellation points, short reads and write rejection passed. Synthetic strike leakage into harmonic was −3.69 dB. Recordings and other systems remain untested.

[Offline pitch-shift v1](../sdk/portable-dsp/README.md#pitch-range-v1) binds a mono PCM16 selection and shared Audio Analysis windows to a WAV digest. Preview returns audition PCM. Apply checks the reviewed result before writing. [Four recorded takes](../../../../sdk/portable-dsp/examples/c-api/pitch_range_voice.json) cover waveform boundaries and pitch accuracy. Host integration and listening tests remain open.

[Score recognition 0.1](../sdk/score-recognition/README.md) · Experimental JSON bridge for one monophonic 4/4 page of quarter beats. Two fixed-layout readers agree on reviewed Core 6.0.0 output. No general OMR, physical scan validation or Notation export. Existing SDK diagrams and public declarations are unchanged.

[Scoped offline generation](../examples/sdk/scoped-generation/README.md) is a development example for Core 6.0.0. Two reference hosts checked chord-only, single, paired and three-part proposals against revision, score bytes and role bindings. Existing SDK diagrams still apply because the adapter composes unchanged public generation and Tools calls. Operation v2 uses [grouped-meter](../sdk/grouped-meter/README.md) for 5/4 and 7/8 part proposals with explicit groups. The standalone timing source ships separately. Public phrase APIs and v1 still use the original meters. [Operation v3](../examples/sdk/scoped-generation/README.md#group-chords) checks existing chord IDs at each group boundary in both hosts. The new MIDI example covers two changes and a held chord. Real DAW Undo and changes inside a group remain open.

[Duet stops](../examples/sdk/offline-singing/duet-bursts.md) in offline-singing/0.2 (develop abc5d7ab5) verified limited burst compensation on aligned JA/ES k and t, a partial edit, dry regions and the vowel preview regression. No SDK or format change. Intelligibility, external engines and real-time use untested.

[Changing harmony](../examples/sdk/offline-singing/harmony-phase.md) in offline-singing/0.2 (develop 98a71f474) selected among 16 lower takes per lead at two silent rests. A switched lead and edited lower take matched fresh synthesis. The assembled preview has no restart state. No listening, real-time or external engine tests. No public SDK or format change.

[Duet phase](../examples/sdk/offline-singing/pulse-phase.md) in offline-singing/0.2 (develop 138ecac4b) tested eight glottal offsets on one JA/ES octave duet. Four resumed renders and a pitch edit matched full output. Zero preserved prior PCM. Listening and real-time use untested. No SDK or format change.

[Rising and falling short i](../examples/sdk/offline-singing/hibiki.md) in offline-singing/0.2 (develop 0ba543dfe) combines periodic and air level control, checking three profiles, pitch changes, curve exclusion and two-voice partial edits. No listening ratings, SDK or format changes.

[Periodic short i](../examples/sdk/offline-singing/periodic-i.md) in offline-singing/0.2 (develop 949656743) tests two JA/ES duets, eight direct attack variations per singer, noise rejection, shared lookahead, phase and restarts. No listener ratings or SDK and format changes.

[Brief bi](../examples/sdk/offline-singing/vida.md) in offline-singing/0.2 (develop bda2a1b4f) adds optional local support with 960 additional lookahead frames. Verified JA/ES singer change, alternate vowel, seven pitches, phase, resumes and partial edit. No listening results or SDK and format changes.

[Short vowels before voiced stops](../examples/sdk/offline-singing/manabi.md) in offline-singing/0.2 (develop 6f3be1cee) checks six Japanese vowels before b/d with optional tract timing, direct ɡ probes, phase, checkpoints and pitch edits. No listener ratings or SDK and format changes.

[Vowel opening after b](../examples/sdk/offline-singing/b-opening.md) in offline-singing/0.2 (develop 459227fc5) adds optional +b-opening/1 with one byte and 2880 extra lookahead frames. Verified two lead profiles, lower voice, short closures, curve guards, partial edits and prior PCM. No listener ratings or SDK and format changes.

[Rested high nasals](../examples/sdk/offline-singing/moon.md) in offline-singing/0.2 (develop 0aa8b6763) adjusts the combined register and rest response. JA/ES singer switch, checkpoints, partial edits, mix and four blind pairs verified. No listener answers, SDK or schema changes.

[Nasal register](../examples/sdk/offline-singing/waves.md) in offline-singing/0.2 (develop 893ab4460) adds optional low resonance adjustment for /m/. Two voices, five fixed pitches per profile, descending melody, phase, restart and partial render checked. No listener scores, SDK or specification changes.

[Nasal re-entry](../examples/sdk/offline-singing/nasal-reentry.md) in offline-singing/0.2 (develop a285ab3ab) reuses rest state for optional m/n attack shaping. Verified two JA/ES stems with /m/, direct m/n probes, pitch-curve exclusion and resume. No listener ratings or SDK and format changes.

[Final tap](../examples/sdk/offline-singing/tide.md) in offline-singing/0.2 (develop 8daa09a89) adds optional vowel taper with one checkpoint byte. Two JA/ES stems passed restart and mix comparisons with a 275 ms rest. No SDK declaration, schema, default or real-time change. No listening ratings.

[JA/ES singer switch](../examples/sdk/offline-singing/ruri.md) in offline-singing/0.2 (develop 0c8b1a8bb) verified explicit per-voice IPA alternatives, missing IPA diagnostics, restored singer, partial mix, authored curves and optional tap correction with 2880 additional lookahead frames and 8 state bytes. No listening ratings, default, SDK API or schema changes.

[Tap entries](../examples/sdk/offline-singing/tap-entry.md) in offline-singing/0.2 (develop 6b94180c2) verified optional phrase-initial attenuation on a Japanese octave duet, 6720 extra lookahead frames, restoration after rest and a partial edit. No listening ratings, default, SDK API or schema changes.

[Repeated taps](../examples/sdk/offline-singing/repeated-taps.md) in offline-singing/0.2 (develop f1f4e59bc) verified optional pre-contact attenuation, 768 extra lookahead frames, one checkpoint byte, pitch controls and partial rendering of an octave duet. No listening ratings, default, SDK API or schema changes.

[Tap release](../examples/sdk/offline-singing/tap-release.md) in offline-singing/0.2 (develop e18e85807) measured optional release attenuation in a JA/ES duet. Verified 2880 extra lookahead frames, unchanged vowel PCM, checkpoints, two restarts and a partial edit. No listening ratings, default, SDK API or schema changes.

[Staggered releases](../examples/sdk/offline-singing/staggered-preview.md) in offline-singing/0.2 (develop bd0326062) verified pre-rest sample preservation with offset JA/ES phonemes, lower-only re-render on timing edits and two partial renders on a fixed-time vowel edit. Optional offline-mix/1 preview only. No listening ratings, default, SDK API or schema changes.

[Vowel-only duet preview](../examples/sdk/offline-singing/vowel-preview.md) in offline-singing/0.2 (develop ad9134383) verified two render receipts, JA/ES consonants, gaps, release and a partial unison edit. Bounded IPA inventory and aligned offline-mix/1 only. No listening ratings, default, SDK API or schema changes.

[Duet vibrato](../examples/sdk/offline-singing/vibrato-duet.md) in offline-singing/0.2 (develop 5f37986af) verified optional voice rates and a separate aligned offline-mix/1 two-stem preview at 48 kHz, across 120 to 60 BPM and a partial edit. Lower pitch correlation did not ensure smaller unison mix swings. No listener ratings, default, SDK API or schema changes.

[Evolving vibrato](../examples/sdk/offline-singing/evolving-vibrato.md) in offline-singing/0.2 (develop a1a40f944) verified optional held-note motion across tempo changes, two profiles, explicit curves, restart and partial mix. [Low vowel probe](../examples/sdk/offline-singing/low-air-flow.md) covers 90 renderer cases including 17 wider initial level gaps. No listener ratings, default, SDK API or schema changes.

[Low-register excitation](../examples/sdk/offline-singing/low-air-flow.md) in offline-singing/0.2 (develop 9e0888f9a) verified an optional renderer ID, partial and fresh PCM, checkpoints and mixes for one JA/ES duet edit. No listener ratings, default, SDK API or schema changes.

[Vowel edits](../examples/sdk/offline-singing/vowel-context.md) in offline-singing/0.2 (develop 64db1e1c7) verified partial and fresh PCM, states and mixes on two explicit JA/ES scores. The 75 contextual probes include the preceding stop and phrase tail. No listener ratings, SDK API or schema changes.

[Air to voice](../examples/sdk/offline-singing/air-handoff.md) in offline-singing/0.2 (develop 82e4f71f6) optionally eases an energy dip during residual air. Six resumes, a partial pa edit, 75 fixed-state probes and four blind pairs checked. A4 /u/ retained a 4.45 dB dip in the probe. No listener ratings, SDK API or schema changes.

[Velar release](../examples/sdk/offline-singing/k-burst.md) in offline-singing/0.2 (develop 593856baf) optionally redistributes a strong /k/ burst into its following air. Fifteen vowel probes, 21 event guards, six resumes, partial ca edit, disabled parity and four blind pairs checked. The duet release fell about 0.20 dB. No listener ratings, SDK API or schema changes.

[Short vowel attacks](../examples/sdk/offline-singing/brief-entry.md) in offline-singing/0.2 (develop c785e39f8) optionally adapts the level reference for vowels between 70 and 125 ms. Six Japanese and Spanish /o/ sites, duration guards, six resumes, partial To edit and four blind pairs checked. No listener ratings, SDK API or schema changes.

[A5 upper resonances](../examples/sdk/offline-singing/high-vowel-level.md) in offline-singing/0.2 (develop 081814721) revises the experimental high vowel engine identity. Two isolated pairs matched stored previous renders. H3 gained about 0.96 dB with H1 within 0.36 dB. Compact-wide maximum 5 ms step rose from 0.31 to 0.42 dB. Ten unaffected mixes unchanged. No listener ratings, SDK API or schema changes.

[Upper vowel levels](../examples/sdk/offline-singing/high-vowel-level.md) in offline-singing/0.2 (develop a47d609fa) optionally smooths wide high rises and extends first-formant tracking for linked /ɯ/ and /u/. Six conditions, 18 controls, 18 resumes, incremental mix and 12 blinded pairs verified. Two G5 spans grew by up to 0.14 dB and two A5 harmonic ratios fell by about 8–10 dB. No listening ratings, SDK API or schema changes.

[Octave rise](../examples/sdk/offline-singing/rising-carry.md) in offline-singing/0.2 (develop 2c6ea3422) optionally extends marked vowel rises above eight through twelve semitones. Three leads, 18 extra intervals, three long gates, 30 controls, nine resumes, incremental mix and disabled-mode parity verified. Four extra rises widened level span by up to 0.27 dB. No listening ratings, SDK API or schema changes.

[Blind turn](../examples/sdk/offline-singing/blind-turn.md) in offline-singing/0.2 (develop 01f0a9848) combines two optional adjustments in a 2 × 2 comparison across three leads. Six balanced pairs, embedded offline playback, response export, independent PCM contrasts, two-part tempo alignment, nine resumes and incremental mix verified. No listening ratings, SDK API or schema changes.

[Palatal onset](../examples/sdk/offline-singing/palatal-rise.md) in offline-singing/0.2 (develop a5ec2a0d1) optionally eases the first 32 ms of close vowels after palatal opening. Three leads × eleven pitches, twelve guards, six resumes and incremental rendering checked. No added lookahead over settle-entry. Listening pending. No SDK API or schema change.

[Curve arrivals](../examples/sdk/offline-singing/carry-arrival.md) in offline-singing/0.2 (develop ab1b716ec) optionally anticipates a linear pitch point at the incoming gate of a marked vowel pair. Three leads, tempo-split bend, six offsets, 21 controls, six resumes, full lead on early edit and partial lead on later edit checked against fresh rendering. Listening pending. No SDK API or schema change.

[Falling sustains](../examples/sdk/offline-singing/falling-carry.md) in offline-singing/0.2 (develop efcfb1317) extends marked high descents by up to 24 ms. Three E5 to F4 leads, 12 extra descents, 21 controls, restart and incremental PCM checked. Five additional cases widened level span by up to 0.094 dB. Listening pending. No SDK API or schema change.

[Harmonic focus at E5](../examples/sdk/offline-singing/carry-focus.md) in offline-singing/0.2 (develop 7fa86d4ed) reduces added emphasis near the second resonance. Three leads, 30 probes, lower reuse, resumes and partial mix verified. Listening pending. No SDK API or schema change.

[Deep upper sustain](../examples/sdk/offline-singing/deep-carry.md) in offline-singing/0.2 (develop bb14d1581) uses optional +upper-carry/2 state. Two leads, lower reuse, 30 pitch probes, 300 ms return, suffixes and incremental mix verified. Raw pitch fit differed by up to 21.53 cents. Listening pending. No SDK API or schema change.

[Upper sustained vowels](../examples/sdk/offline-singing/upper-carry.md) in offline-singing/0.2 (develop 9fcf031cf) adds optional +upper-carry/1 checkpoint gain. Two leads, lower reuse, 30 pitch probes, phase and suffix equality, incremental mix verified. Raw pitch estimates exceeded 3 cents in the slide. Listening pending. No SDK API or schema change.

[Japanese-Spanish comparison](../examples/sdk/offline-singing/blind-phrase.md) in offline-singing/0.2 (develop 7cc41955e) validates four balanced blind pairs, explicit sustains and reattack, a two-event IPA fallback, timing, checkpoints and incremental mix. Listener ratings are empty. No SDK API or schema change.

[Alveolar burst balance](../examples/sdk/offline-singing/t-burst.md) in offline-singing/0.2 (develop 4d911a845) checks /t/ in と, た and tu. Identical closure and vowel PCM, lower voice reuse across lead switches, resumed PCM and incremental mix verified. Listening pending. No SDK API or schema change.

[Connected palatal friction](../examples/sdk/offline-singing/linked-palatal.md) in offline-singing/0.2 (develop 74aad2f65) uses existing tract state and gate length. Three profiles, four seeds each, unchanged timing, suffixes and incremental mix verified. Listening pending. No SDK API or schema change.

[Low-register sustain](../examples/sdk/offline-singing/low-carry.md) in offline-singing/0.2 (develop 51fb38128) saves optional --low-carry gain in +low-carry/1 checkpoints. Two smaller RMS ranges and ten unchanged PCM probes, restarts and partial mix verified. Listening pending. No SDK API or schema change.

[Wind sustained vowels](../examples/sdk/offline-singing/wind-sustain.md) in offline-singing/0.2 (develop f6127a5ec) uses explicit --carry-vowel pairs before IPA substitution. Three lead profiles, lower voice reuse, restarts and partial mix verified. Listening pending. No SDK API or schema change.

[Vowel onset](../examples/sdk/offline-singing/settle-entry.md) in offline-singing/0.2 (develop 0140c3fb9) adds 3840 frames of lookahead to the optional reference renderer. Two voices, eight pitch probes each, unchanged short vowels, identical restarts and incremental mix verified. Listening pending. No SDK API or schema change.

[Wind duet breath recovery](../examples/sdk/offline-singing/wind-breath.md) in offline-singing/0.2 (develop d3bac95f2) integrates short rests and phrase recovery in two parts across authored Japanese and French IPA. Listening pending. No SDK API or schema change.

[Terminal airflow](../examples/sdk/offline-singing/stop-air.md) in offline-singing/0.2 (develop 00a5d6671) covers two clock configurations, a final /k/ in a duet and /p t/ substitutions. Rebuild softend caches. Listening pending. No SDK API or schema change.

[Final stop ending](../examples/sdk/offline-singing/stop-ending.md) in offline-singing/0.2 (develop 8121ea6a7) covers same-note final /k/ in a duet and direct /p t/ probes. Rebuild softend caches. Listening pending. No SDK API or schema change.

[Voiced stop airflow](../examples/sdk/offline-singing/voiced-stop-clock.md) in offline-singing/0.2 (develop 39c27d408) compares vburst and vburst2 across b, d and ɡ in two profiles. Rebuild old burst caches. Listening pending. No SDK API or schema change.

[Velar closure support](../examples/sdk/offline-singing/wind-song.md) in offline-singing/0.2 (develop a632107ae) covers three leads, a lower voice, 44 resumes, repeated stops and a mora nasal join. Rebuild velar-g caches. Listening pending. No SDK API or schema change.

[Voiced z release](../examples/sdk/offline-singing/wind-song.md) in offline-singing/0.2 (develop bb61422bb) measures five window widths in four renders, preserving vowel samples and resume state. Rebuild zblend caches. Listening pending. No SDK API or schema change.

[Wind melody voiced z](../examples/sdk/offline-singing/wind-song.md) in offline-singing/0.2 (develop 1cd774005) covers 60 and 75 ms voiced fricatives in both parts, 4–12 kHz power share and pitch estimates. Listening pending. No SDK API or schema change.

[Wind melody pitch](../examples/sdk/offline-singing/wind-song.md) in offline-singing/0.2 (develop 24c6d6039) compares isolated nasal slide on three profiles across two 75 ms pre-note intervals. Listening pending. No SDK API or schema change.

[Wind melody nasal comparison](../examples/sdk/offline-singing/wind-song.md) in offline-singing/0.2 (develop 91aaba9ee) covers three lead profiles, explicit IPA choices and 20 resumes. High melody only. Listening pending. No SDK API or schema change.

[Tap level](../examples/sdk/offline-singing/tap-level.md) in offline-singing/0.2 (develop d46a9f208) covers connected IPA ɾ in two profiles, 24 probes, six resumes and partial remix. Listening pending. No SDK API or schema change.

[Voiced stop clock](../examples/sdk/offline-singing/voiced-stop-clock.md) in offline-singing/0.2 (develop 70bbb2194) checked b/d/ɡ on two profiles, 54 gate cases, exact closure and vowel PCM, resumes, partial mixes and a connected nasal transition. Listening, general language coverage, external engines and real time unverified. No SDK API or schema change.

[Unvoiced stop clock](../examples/sdk/offline-singing/stop-clock.md) in offline-singing/0.2 (develop 8a75b12f5) checked p/t/k on two profiles, 54 gate cases, exact vowel PCM, resumes and partial mixes. Listening, general language coverage, external engines and real time unverified. No SDK API or schema change.

[Repeated affricates](../examples/sdk/offline-singing/affricate-clock.md) in offline-singing/0.2 (develop 708d6b569) checked two profiles, four repetitions per phone, negative preroll, closure and vowel PCM, resumes and partial mixes. Listening, general language coverage, external engines and real time unverified. No SDK API or schema change.

[Repeated palatal friction](../examples/sdk/offline-singing/sh-clock.md) in offline-singing/0.2 (develop 32a98ca33) checked two profiles, four /ɕ/ entries, cross-voice noise, unchanged vowels, resume, retiming and partial pitch edits. Listening, general language coverage, external engines and real time unverified. No SDK API or schema change.

[Fricative lead-in level](../examples/sdk/offline-singing/fricative-level.md) in offline-singing/0.2 (develop 2aac8b21c) tested 36 duration pairs, two profiles, eight bends, exact checkpoints, resumes and partial mixes. Optional example flag only. Listening, general language coverage, external engines and real time unverified. No SDK API or schema change.

[Japanese し and Spanish sí](../examples/sdk/offline-singing/shi-entry.md) in offline-singing/0.2 (develop 5a8637b2c) tested 16 fixed and 8 bent explicit IPA probes, spectral contrast, exact resumes and partial mixes. Regenerate example checkpoints for +palatal/2. Listening, general language support, external engines and real time unverified. No SDK API or schema change.

[Resonance and bends](../examples/sdk/offline-singing/s-resonance.md) in offline-singing/0.2 (develop 0f7ad4165) checked 8 sweeps, 30 fixed notes, exact consonant PCM, resume and partial mixes. Whole-window pitch estimates only. Listening, external engines and real time unverified. No SDK API or schema change.

[High vowels after /s/](../examples/sdk/offline-singing/s-entry.md) in offline-singing/0.2 (develop 0f0635594) passed 72 consonant and 30 register probes, exact resume and mix comparisons. Explicit ja/es IPA fixture only. Listening, external engines and real time unverified. No SDK API or schema change.

[High vowel entries](../examples/sdk/offline-singing/voiced-entry.md) in offline-singing/0.2 (develop 69a21ad53) passed 72 probes and exact resume and mix comparisons on two profiles. Listening, language coverage, external engines and real time unverified. No SDK API or schema change.

[Vowel airflow](../examples/sdk/offline-singing/glottal-air.md) in offline-singing/0.2 (develop 1261b8c7d) uses voice and frame to vary turbulence across repeated entries. Verified two profiles, three A4 vowels, 100 ms rests, restart, harmony reuse and partial mix. Listening and real time untested. No SDK API or schema change.

[Long phrase dynamics](../examples/sdk/offline-singing/long-breath.md) in offline-singing/0.2 (develop 87a5e1355) optionally extends breath dynamics to eight seconds. Verified one lead profile, three rest lengths, pitch estimates, two restarts, harmony reuse and partial mix. Listening and real time untested. No SDK API or schema change.

[Breath and pitch](../examples/sdk/offline-singing/breath-curve.md) in offline-singing/0.2 (develop a74ce0171) separates the next curve offset from the current aspiration duration. Verified equivalent absolute pitch over three MIDI spellings, a connected positive offset, two profiles, restart and partial mix. Listening and real time untested. No SDK API or schema change.

[Repeated s](../examples/sdk/offline-singing/s-chain.md) in offline-singing/0.2 (develop 4a2fa81c7) uses the incoming resonance to shorten the friction attack. Verified eight connected boundaries, tempo change, aligned stems, one-frame gap, restart and partial vowel edits on both voices. Listening and real time untested. No SDK API or schema change.

[Quiet vowel onsets](../examples/sdk/offline-singing/s-balance.md) in offline-singing/0.2 (develop 5288eaf7d) limit excess s release energy with 432 extra lookahead frames. Verified 192 probes, unchanged vowel PCM, partial rendering, harmony reuse and restart. Listening and real time untested. No public SDK or schema change.

[Final s airflow](../examples/sdk/offline-singing/s-release.md) in offline-singing/0.2 (develop e2e523db4) optionally shapes up to 6 ms of friction toward the incoming vowel. Verified two profiles, 12 paired pitch/duration probes, gap exclusion, unchanged vowel PCM, partial rendering, harmony reuse and restart. Listening and real time untested. No public SDK or schema change.

[Sibilant shaping with resonance support](../examples/sdk/offline-singing/sibilant-support.md) in offline-singing/0.2 (develop 1e784f926) restores s filtering and onset air when later options extend the engine ID. Verified two profiles, three configurations against the combined lead, partial rendering, harmony reuse and restart. Listening and real time untested. No public SDK or schema change.

[Brief vowel slides](../examples/sdk/offline-singing/brief-slide.md) in offline-singing/0.2 (develop ef5b7d503) scale the approach duration over 40–85 ms. Verified 12 single-frame edits, two profiles, partial rendering, harmony reuse and restart. Listening and real time untested. No public SDK or schema change.

[Descending and rising close vowels](../examples/sdk/offline-singing/slide-close.md) in offline-singing/0.2 (develop e3e27c43e) carry low resonance during syllable slides. Verified local spectral peaks, RMS, two profiles, partial rendering, harmony reuse and restart. Listening and real time untested. No public SDK or schema change.

[Short i → u](../examples/sdk/offline-singing/graded-close.md) in offline-singing/0.2 (develop ddd0cde07) grades tract blending on brief close vowels. Verified 12 duration probes, two profiles, partial rendering, harmony reuse and restart. Listening and real time untested. No public SDK or schema change.

[Brief vowel joins](../examples/sdk/offline-singing/brief-vowel-join.md) in offline-singing/0.2 (develop 6235c6b3f) ease low resonance over 40–85 ms when both join and short support are enabled. Verified two profiles, partial rendering, harmony reuse and restart. Listening and real time untested. No public SDK or schema change.

[Equal-pitch close vowels](../examples/sdk/offline-singing/plain-vowel.md) in offline-singing/0.2 (develop e785be9f6) carry low resonance with --close-join on eligible plain notes. Two native inventories and a mapped reattack, boundary resumes, partial mix and zero-curve probes checked. Rebuild old caches. Listening pending. No public SDK or schema change.

[Holding pitch across vowels](../examples/sdk/offline-singing/vowel-hold.md) in offline-singing/0.2 (develop a914e595c) supports one-sided bends across eligible distinct close vowels. Two singers, i to y, i to u renderer probes, boundary resumes and partial mixes checked. Rebuild earlier caches. Listening pending. No public SDK or schema change.

[Matching bends and plain notes](../examples/sdk/offline-singing/bend-hold.md) in offline-singing/0.2 (develop cb6185407) preserve same-unit held close vowels under --curve-join. Two singers, three spellings, two durations, eight resumes and partial mixes checked. Rebuild earlier caches. Listening pending. No public SDK or schema change.

[Short high vowels](../examples/sdk/offline-singing/short-close.md) in offline-singing/0.2 (develop 00ebd8dfe) adapt the support envelope above A4 on request. Two singers, timed i and y or mapped i, eight pitches, eight resumes and pitch edit partial mix checked. Listening pending. No public SDK or schema change.

[Mixed nasal releases](../examples/sdk/offline-singing/mixed-nasal.md) in offline-singing/0.2 (develop f159f8a19) balance overlapping resonances on request. Timed ja/es/zh/fr IPA, three explicit approximations, singer round trip, 16 resumes and pitch edit partial mix checked. Listening, automatic reading and tones unverified. No public SDK or schema change.

[High n](../examples/sdk/offline-singing/nasal-n-support.md) in offline-singing/0.2 (develop 83483dda0) adjusts the lowest n resonance above 375 Hz on request. Two Japanese leads, nine pitches, m/n contrast, ten phrase resumes, four synthetic n-m-n resumes and pitch edit partial mix checked. Listening pending. No public SDK or schema change.

[High m](../examples/sdk/offline-singing/nasal-support.md) in offline-singing/0.2 (develop 15e6ee9e5) adjusts the lowest m resonance above 350 Hz on request. Two Japanese leads, nine pitches, source phase, ten resumes and pitch edit partial mix checked. Listening pending. No public SDK or schema change.

[Rapid nasal entry](../examples/sdk/offline-singing/nasal-entry.md) in offline-singing/0.2 (develop f8867816c) smooths m/n closure. Two Japanese leads, 12 resumes, pitch edit partial mix and timing edit full lead checked. Listening pending. No public SDK or schema change.

[Fast nasal releases](../examples/sdk/offline-singing/nasal-flow.md) in offline-singing/0.2 (develop c3cddc04f) smooth the 10 ms release switch. Two Japanese leads, 16 resumes, pitch edit partial mix and timing edit full lead checked. Listening pending. No public SDK or schema change.

[Short nasals](../examples/sdk/offline-singing/short-nasal.md) in offline-singing/0.2 (develop a599da480) retain target cents with +nasal-curve/2. Regenerate old checkpoints. Two Japanese leads, four resumes and partial mix checked. Listening pending. No public SDK or schema change.

[Nasal pitch](../examples/sdk/offline-singing/nasal-curve.md) in offline-singing/0.2 (develop 769537940) follows authored cents for contiguous pre-note m/n. Two Japanese renders, four resumes and partial mix checked. Listening pending. No public SDK or schema change.

[Tap pitch curves](../examples/sdk/offline-singing/tap-curve.md) in offline-singing/0.2 (develop 993457141) interpolate pre-note taps with an optional eight-byte state extension. Two profiles, Japanese taps, linear and step curves, four resumes and partial mix verified. Listening, other languages and real time remain open. No public SDK or schema change.

[Short voiced taps](../examples/sdk/offline-singing/short-tap.md) in offline-singing/0.2 (develop 7467cd383) adjust pitch carry over 6–12 ms. Two profiles, Japanese taps, a tempo change, four resumes and partial mix verified. Listening, other languages and real time remain open. No public SDK or schema change.

[High rounded bends](../examples/sdk/offline-singing/high-round.md) in offline-singing/0.2 (develop cf8655558) blend parallel low resonances. Two profiles, Spanish to French at MIDI 84, 31 local pitch windows, resumes and partial mixes verified. Listening, language accuracy and real time remain open. No public SDK or schema change.

[Rounded vowel bends](../examples/sdk/offline-singing/rounded-bend.md) in offline-singing/0.2 (develop 4b4c1f3c3) adapt the support resonance to the lower second formant. Two profiles, Spanish to French, five pitch windows, H3, resumes and partial mixes verified. Some higher notes still dip. Listening, language accuracy and real time remain open. No public SDK or schema change.

[Vowel harmonics](../examples/sdk/offline-singing/harmonic-blend.md) in offline-singing/0.2 (develop 52a8275a7) blend upper support with both vocal tracts. Two profiles, 21 harmonic windows, reverse probe, checkpoint and partial mixes verified. Listening, language accuracy and real time remain open. No public SDK or schema change.

[Distinct high vowels](../examples/sdk/offline-singing/native-curve.md) in offline-singing/0.2 (develop 39c198211) retain low resonance for eligible close vowels on continuous authored curves. Five-language fixture, two unmapped profiles, seven pitch windows, resumes and partial mixes verified. Pronunciation accuracy, listening and real time remain open. No public SDK or schema change.

[Singer switch and reattack](../examples/sdk/offline-singing/mixed-curve.md) in offline-singing/0.2 (develop bad298b89) retain resonance under a marked cross-unit reattack at matching authored pitch. Five-language fixture, explicit compact IPA approximations, restored mix, resumes and partial edit verified. Pronunciation accuracy, listening and real time remain open. No public SDK or schema change.

[Authored pitch connections](../examples/sdk/offline-singing/curve-join.md) in offline-singing/0.2 (develop d0290666f) optionally preserve close-vowel resonance at matching absolute pitch endpoints. Two profiles, Japanese mi, tempo change, linear bends, step endpoint checks, restart and partial mixes verified. Listening, other languages and real time remain open. No public SDK or schema change.

[Short vowel chains](../examples/sdk/offline-singing/vowel-chain.md) in offline-singing/0.2 (develop 5c2d7eff5) use 18-byte +close-join/2 state and at least 100 ms lookahead. Two profiles, Japanese mi, tempo change, vibrato, restart and partial mixes verified. Listening, other languages and real time remain open. No public SDK or schema change.

[Short passing notes](../examples/sdk/offline-singing/short-vibrato.md) in offline-singing/0.2 (develop 5393a3dcc) extend --close-join to 50 ms per side with cache invalidation. Japanese mi, two profiles, vibrato, tempo change, restart and partial mixes verified. Listening, other languages and real time remain open. No public SDK or schema change.

[Connected high notes](../examples/sdk/offline-singing/close-join.md) in offline-singing/0.2 (develop 604ea3ae0) carry a pitch-following resonator in an optional 17-byte checkpoint extension. Two profiles, one Japanese vowel, tempo change, two glides, restart and partial mix verified. Listening, other languages and real time remain open. No public SDK or schema change.

[High close vowels](../examples/sdk/offline-singing/close-support.md) in offline-singing/0.2 (develop 5f5c8b615) use an optional pitch-following resonance. Two profiles, Japanese i and ɯ, 56 isolated pitch cases and exact incremental mix verified. Listening, other languages and real time remain open. No public SDK or schema change.

[Syllable levels](../examples/sdk/offline-singing/syllable-balance.md) in offline-singing/0.2 (develop 50b66c48e) add 200 ms of lookahead for an optional same-note breath correction. Two Japanese voices, 54 pitch/position probes and exact incremental mix verified. Listening, multilingual coverage and real time remain open. No public SDK or schema change.

[Air levels](../examples/sdk/offline-singing/jet-balance.md) in offline-singing/0.2 (develop 2ca240b5e) covers bounded gain on h, ç and ɸ at twelve timeline positions. Verified vowel identity, resumes and a partial mix. Lower-part repeat differences increased. Listening remains open. No public API or schema change.

[Repeated words](../examples/sdk/offline-singing/phrase-air.md) in offline-singing/0.2 (develop a3cc0b9a8) varies h, ç and ɸ turbulence by voice and timeline. Verified two profiles, rest response, resumes and a partial mix. Listening remains open. No SDK API or schema change.

[Short vowel endings](../examples/sdk/offline-singing/gradual-release.md) in offline-singing/0.2 (develop cc22f7a7c) covers duration-dependent closure and aspiration. Verified six vowels, two profiles, seven gap lengths, checkpoint resumes and partial pitch editing. Listening remains open. No API or schema change.

[Breath before rests](../examples/sdk/offline-singing/breath-release.md) in offline-singing/0.2 (develop 48a680eb2) covers phrase-final o before two gaps. Silence, subsequent onsets, suffix resumes and pitch-edit mix verified. Event timing changes require full rendering of the affected voice. Listening remains open. No API or schema change.

[Glide level correction](../examples/sdk/offline-singing/carry-balance.md) in offline-singing/0.2 (develop 97274a6f3) covers bounded gain on marked high glides. Exact PCM outside transitions, suffix resumes and partial mix verified. Two direct probes rose under 0.0034 dB. Listening remains open. No API or schema change.

[Blinded vowel trials](../examples/sdk/offline-singing/blind-vowels.md) in offline-singing/0.2 (develop d89031326) covers six vowels, two high pitches, two profiles and three settings. Verified stimulus identity and rendering continuity. No listening scores, public API or schema change.

[High sustained vowels](../examples/sdk/offline-singing/carry-resonance.md) in offline-singing/0.2 (develop 593ec3a83) adjusts first resonance on marked carries. Verified ɯ and u in three profiles, resumes and a partial edit. Listening remains open. No public SDK or schema change.

[Explicit long vowels](../examples/sdk/offline-singing/long-vowel.md) in offline-singing/0.2 (develop 165fe9c94) connects selected event pairs across lyric units in the example engine. Verified ɯ and substitute u, checkpoint resumes and an edited descent. Listening remains open. No public API or schema change.

[Wind song](../examples/sdk/offline-singing/wind-song.md) in offline-singing/0.2 (develop 318d8d3a7) exercises ipa-choice/5 on a Japanese and French duet, nine explicit substitutions, singer changes and partial edits. Listening and automatic pronunciation remain open. No public API or schema change.

[Palatal airflow](../examples/sdk/offline-singing/palatal-flow.md) in offline-singing/0.2 (develop 25155ea73) covers 12 host cases and 108 direct renderer probes with timed ç, pitch variation and alternate noise seeds. Listening and cross-language testing remain open. No public API or schema change.

[Palatal opening](../examples/sdk/offline-singing/opening.md) in offline-singing/0.2 (develop c34eac5f4) compares two singers and six timed ç syllables each, vowel resumes and partial pitch editing. Two dips worsened. Listening remains open. No public API or schema change.

[Timed IPA ç](../examples/sdk/offline-singing/palatal-h.md) in offline-singing/0.2 (develop 6a63b3f42) covers two example singers, explicit h mapping, checkpoint resumes and a partial duet edit. Listening and general multilingual coverage remain open. No public SDK or schema change.

[Blue sky duet](../examples/sdk/offline-singing/blue-sky.md) in offline-singing/0.2 (develop 8ea726b9d) combines experimental timing and articulation in 18 notes per voice. Checked three tempos, a pitch curve crossing a tempo change, rests, releases, vibrato, resumes and partial mix. Listening untested. No public SDK or schema change.

[Stop release](../examples/sdk/offline-singing/release-bridge.md) in offline-singing/0.2 (develop 440d0f24b) reduces interior dips in p and t releases. Two singers, ten releases, burst contrast, unchanged vowels, short and gapped controls, exact resumes and partial mix verified. Listening untested. No public SDK or schema change.

[Vowel onset level](../examples/sdk/offline-singing/air-level.md) in offline-singing/0.2 (develop 808dce06c) attenuates early vowel energy in proportion to shortened air. Two singers, four k boundaries, unchanged s syllable, duration controls, exact resumes and partial mix verified. Listening untested. No public SDK or schema change.

[Rapid vowel voicing](../examples/sdk/offline-singing/quick-voicing.md) in offline-singing/0.2 (develop 433b7e6f4) shortens residual air in the experimental renderer. Two singers, six k/s boundaries, duration controls, exact resumes and partial mix verified. Listening and intelligibility remain untested. No public SDK or schema change.

[Short vowel spectra](../examples/sdk/offline-singing/vowel-core.md) in offline-singing/0.2 (develop 6b51fd70f) adds experimental timing for brief nuclei. Checked synthetic harmonic references, two singers, five pitches, four lengths, curve and gap guards, exact resumes and partial mix. Human intelligibility remains untested. No public SDK or schema change.

[Brief vowel overlap](../examples/sdk/offline-singing/brief-overlap.md) in offline-singing/0.2 (develop dab113b18) adjusts experimental overlap using duration and available voiced cycles. Two singers, connected and isolated entries, five pitches, one-frame edits, checkpoint and partial pitch mix checks passed. One local reversal increase remains. No public SDK or schema change.

[Vowel overlap levels](../examples/sdk/offline-singing/vowel-level.md) in offline-singing/0.2 (develop c267cfc40) adds experimental bounded attenuation within an uncurved overlap. Two singers, five pitches, two durations, one-frame edits, checkpoint and partial mix checks passed. No public SDK or schema change.

[Mixed vowels at compact scale](../examples/sdk/offline-singing/compact-wide.md) in offline-singing/0.2 (develop 81bf77d7f) adds the optional compact-wide experimental inventory. Both voices of mixed.ostf render without mapping. Three transitions, lower-only switch, resumes and partial mix verified. No public SDK or schema change.

[Unrounded IPA ɯ](../examples/sdk/offline-singing/unrounded-ku.md) in offline-singing/0.2 (develop 823f6e735) adds an optional compact-unrounded experimental inventory. Strict refusal, explicit Japanese approximation, five-language fixture, exact singer round trip, resumes and partial mix checked. No public SDK or schema change.

[Nasal to voiced stop](../examples/sdk/offline-singing/mora-stop.md) in offline-singing/0.2 (develop e7915a1dc) carries pitch and damping through the ɴ → ɡ boundary with optional +mora-stop/1 checkpoints. Two profiles, curve guards, exact resumes and partial mix checked. No public SDK or schema change.

[Medial nasal release](../examples/sdk/offline-singing/mora-release.md) in offline-singing/0.2 (develop c96d5b67f) balances ɴ before wider vowel openings in the experimental renderer. Two profiles, five vowel probes each, exact resumes and partial mix checked. No public SDK or schema change.

[Timed IPA ɴ](../examples/sdk/offline-singing/mora-nasal.md) in offline-singing/0.2 (develop 5b53e0e90) supports explicit nasal gates in the experimental renderer. Two-voice timing, rejection, resumes and partial mix verified. No automatic transcription, public SDK or schema change.

[Glide level](../examples/sdk/offline-singing/glide-balance.md) in offline-singing/0.2 (develop 0695c8881) blends semivowels with adjacent vowels. check_glide_balance.py verified six transitions, harmonic contrast, short and gapped controls, two profiles, resumes, harmony and partial mix. Some level fluctuation remains. Listening, general language support and real time are open. No public SDK or schema change.

[Semivowels](../examples/sdk/offline-singing/semivowels.md) in offline-singing/0.2 (develop 93377c2ab) independently enable timed j and w. check_semivowels.py verified harmonic contrast, vowel pitch, short timing, two profiles, resumes, harmony and partial mix. Level fluctuations remain. Listening, general language support and real time are open. No public SDK or schema change.

[Bilabial stops](../examples/sdk/offline-singing/lip-stops.md) in offline-singing/0.2 (develop 34571c0cf) independently enable timed p and b. check_lip_stops.py verified closure and release, short timing, two profiles, IPA substitution, resumes, harmony and partial mix. Listening, intelligibility, general language support and real time remain open. No public SDK or schema change.

[Voiced velar ɡ](../examples/sdk/offline-singing/velar-g.md) in offline-singing/0.2 (develop edfa4db72) supports timed U+0261 with a vowel-dependent release. check_velar_g.py verified closure, release spectrum, short timing, two profiles, resumes, harmony and partial mix. Listening, intelligibility, general language support and real time remain open. No public SDK or schema change.

[Voiced stop d](../examples/sdk/offline-singing/alveolar-d.md) in offline-singing/0.2 (develop 60e4068b2) retains periodic closure energy and releases within the authored gate. check_alveolar_d.py verified diagnostics, closure and release, short timing, two profiles, resumes, harmony and partial mix. Listening, intelligibility, general language support and real time remain open. No public SDK or schema change.

[Short vowel transitions](../examples/sdk/offline-singing/short-vowels.md) in offline-singing/0.2 (develop f8e2e785f) interpolate swept and parallel resonance states. check_short_vowels.py verified one-frame edits on both sides, endpoints, silent gap, resume, unchanged harmony and partial mix. Listening, intelligibility, general language support and real time remain open. No public SDK or schema change.

[Vowel resonance](../examples/sdk/offline-singing/vowel-blend.md) in offline-singing/0.2 (develop 06df5d51f) compensates shared excitation energy when blending adjacent vowels. check_vowel_blend.py verified two native vowel transitions, pitch, four resumes, unchanged harmony and partial mix. Listening, lexical tone, general language support and real time remain open. No public SDK or schema change.

[Re-entry pitch](../examples/sdk/offline-singing/reentry-slide.md) in offline-singing/0.2 (develop a9d578381) spans 48 ms at marked vowel boundaries. check_reentry_slide.py verified rising and falling PCM pitch, authored curve guards, exact resumes, unchanged harmony and partial mix. Listening, lexical tone, general language support and real time remain open. No public SDK or schema change.

[Mixed-language re-entry](../examples/sdk/offline-singing/mixed-entries.md) in offline-singing/0.2 (develop 1064590ef) uses explicit IPA substitutions and existing re-entry controls for distinct lyrics. check_mixed_entries.py verified five language tags, four substitutions, tempo, pitch, harmony, resume and partial mix. Listening, lexical tone, general language support and real time remain open. No public SDK or schema change.

[Repeated vowel attacks](../examples/sdk/offline-singing/breath-variation.md) in offline-singing/0.2 (develop 0cfac96f6) vary aspiration by voice and phoneme event ID. check_breath_variation.py verified repeated attacks, pitch, dry entries, two resumes, unchanged harmony and partial mix. Listening, general language support and real time remain open. No public SDK or schema change.

[Independent friction](../examples/sdk/offline-singing/friction-clock.md) in offline-singing/0.2 (develop 0d83c8350) anchors s and z noise to voice and frame. check_friction_clock.py verified one-frame changes, vowel noise, spectrum, resumes, unchanged harmony and partial mix. Listening, general language support and real time remain open. No public SDK or schema change.

[Voiced consonant transitions](../examples/sdk/offline-singing/voiced-smooth.md) in offline-singing/0.2 (develop ff4eac022) scale nasal and z slides and pre-z attenuation by duration. check_voiced_smooth.py verified pulse phase, pre-z level, vowel pitch, three resumes, unchanged harmony and partial mix. Listening, general language support and real time remain open. No public SDK or schema change.

[Tap duration](../examples/sdk/offline-singing/tap-smooth.md) in offline-singing/0.2 (develop c1891730f) scales vowel resonance and incoming pitch by duration. check_tap_smooth.py verified one-frame changes around 36/46 ms, six ramp boundaries, exact resumes, unchanged harmony and partial mix. Listening, general language support and real time remain open. No public SDK or schema change.

[Vowel before ɾ](../examples/sdk/offline-singing/tap-carry.md) in offline-singing/0.2 (develop 97108c0b4) carries the singer’s vowel into a long voiced tap. check_tap_carry.py verified a sustained vowel control, rising pitch, compact short gate, exact resumes, unchanged harmony and partial mix. Listening, general language support and real time remain open. No public SDK or schema change.

[Timed IPA ɾ](../examples/sdk/offline-singing/tap-r.md) in offline-singing/0.2 (develop cdc54d055) models a voiced tap with up to 22 ms of contact. check_tap_r.py verified strict diagnostics, two profiles, a short gate, pitch approach, exact resumes, harmony and partial mix. No public SDK or schema change. Listening, general language coverage and real time remain open.

[Phrase dynamics across rests](../examples/sdk/offline-singing/rest-dynamics.md) in offline-singing/0.2 (develop 1a472f6c7) preserve a weighted breath envelope within a lyric phrase. check_rest_dynamics.py verified 0/25/125/250 ms rests, different phrase control, exact silence, repeated-gap resumes, lower PCM and partial mix. Listening, general language coverage, real time and external engines remain open. No public SDK or schema change.

[Vowel entry after rests](../examples/sdk/offline-singing/rest-entry.md) in offline-singing/0.2 (develop 221f99001) blends aspiration over 20–100 ms rests and 50–125 ms vowels. check_rest_entry.py covered adjacent samples, five IPA vowels across two profiles, silence, exact resumes, harmony and incremental mix. Listening, general language coverage, external engines and real time remain open. No public SDK or schema change.

[Short-rest release](../examples/sdk/offline-singing/short-rest.md) in offline-singing/0.2 (develop 2609758b6) adjusts voiced release before supported IPA with 510 ms lookahead. check_short_rest.py verified 0/25/125/250 ms gaps, silence, unchanged suffix, resumes, full lead invalidation on timing edits and exact incremental mix after pitch edits. A 50 ms post-gap attack discontinuity remains. Listening, external engines and real time remain open. No public SDK or schema change.

[Held vowel dynamics](../examples/sdk/offline-singing/phrase-join.md) in offline-singing/0.2 (develop 3295b5acc) apply a shared swell and release with 1.5 s lookahead. check_phrase_join.py verified split and single PCM with vibrato, two profiles, 200 ms final notes, resumes, harmony and partial mix. The option also limits long single-note swell shoulders to 750 ms. Listening, external engines and real time remain open. No public SDK or schema change.

[Continuous vibrato](../examples/sdk/offline-singing/vibrato-join.md) in offline-singing/0.2 (develop 1da3c093a) carries phase and level followers across uncurved notes in one lyric unit. check_vibrato_join.py verified two profiles, the 600 ms threshold, single versus split PCM with matching first vowel ID and no phrase dynamics, resumes, reattack and curve guards, harmony and partial mix. Listening, external engines and real time remain open. No public SDK or schema change.

[Held high vowels](../examples/sdk/offline-singing/high-join.md) in offline-singing/0.2 (develop dd3f968ed) carry low resonance across eligible notes within one lyric unit. check_high_join.py verified single versus split PCM without vibrato, rising and falling joins, reattack and curve controls, resumes and incremental mix on both profiles. Continuous vibrato, listening, external engines and real time remain open. No public SDK or schema change.

[High-register vowel support](../examples/sdk/offline-singing/high-vowels.md) in offline-singing/0.2 (develop 2c838d3f0) mixes a glottal-driven low resonance between widely spaced formants. check_high_vowels.py measured harmonic levels on two synthetic profiles and verified low notes, four unchanged isolated vowels at MIDI 79, exact harmony, resumed PCM and incremental mix. Intelligibility, listening, external engines and real time remain unverified. No public SDK or schema change.

[Vibrato level correction](../examples/sdk/offline-singing/vibrato-level.md) in offline-singing/0.2 (develop 3cba2bc58) reduces excess sustained-vowel level modulation before phrase dynamics. check_vibrato_level.py compared two synthetic profiles and four notes. Fitted pitch differences stayed below 0.21 cents with identical attacks, curve-protected PCM, harmony and checkpoints. Incremental mix matched a fresh render. Listening, external engines and real time remain unverified. No public SDK or schema change.

[Voiced z level transitions](../examples/sdk/offline-singing/z-blend.md) in offline-singing/0.2 (develop a6a94798d) soften voiced gain independently of friction. check_z_blend.py verified reduced adjacent RMS differences at both boundaries with 5 and 1 ms strides, unchanged central PCM, harmony, vowel, resumes and incremental mix. No perceptual, external engine or real-time claims. No public SDK or schema change.

[Pre-note IPA z glide](../examples/sdk/offline-singing/z-slide.md) in offline-singing/0.2 (develop 31f8932b1) uses the preceding vowel pitch for up to 90 ms. check_z_slide.py measured both directions and verified exact resumed audio, unchanged harmony, incremental mix and authored curve protection. Perceptual quality, external engines and real time remain unverified. No public SDK or schema change.

[Timed IPA z](../examples/sdk/offline-singing/fricative-z.md) in offline-singing/0.2 (develop 4da852fc4) combines friction and voicing. check_fricative_z.py verified a 200-frame gate, 349.23 Hz energy, unsupported diagnostic, exact vowel resumes, partial mix and unchanged lower PCM. No listening, real-time or external engine claims. No SDK API or schema change.

[Timed IPA ɕ](../examples/sdk/offline-singing/fricative-sh.md) in the offline-singing/0.2 example (develop 99f181f90) adds sustained friction. check_fricative_sh.py verified contrast with s and t͡ɕ, diagnostic, resumes and exact partial mix. Two singers retained ɕ/s and timing on a five-language fixture with explicit approximations. Listening, free text and real time remain open. No SDK API or schema change.

[Timed IPA t͡ɕ](../examples/sdk/offline-singing/affricate-tch.md) in the offline-singing/0.2 example (develop 242dba087) uses a palatal release. check_affricate_tch.py verified contrast with t͡s, compact short gates, diagnostic and checkpoint behavior, exact partial mix and unchanged five-language fixture PCM. Listening, kana inference and real time remain open. No SDK API or schema change.

[Timed IPA t͡s](../examples/sdk/offline-singing/affricate-ts.md) in the offline-singing/0.2 example (develop a7e968123) treats the affricate as one event. check_affricate_ts.py verified closure and friction, strict diagnostics, compact mapping, vowel resume and exact partial mix. Listening, kana conversion and real time remain open. No SDK API or schema change.

[Timed IPA t](../examples/sdk/offline-singing/alveolar-t.md) in the offline-singing/0.2 example (develop 5e3f37876) shares stop timing logic with k. check_alveolar_t.py verified distinct burst spectra, short gates, strict diagnostics, vowel resumes and exact partial mix. Listening, affricates and real time remain open. No SDK API or schema change.

[Explicit IPA kʲ](../examples/sdk/offline-singing/palatal-k.md) in the offline-singing/0.2 example (develop dfe74d9ee) carries the palatal release into a resumed vowel. check_palatal_k.py verified diagnostics, ordinary k identity, two singer profiles, early harmonics and exact incremental mix. Listening, kana inference and real time remain open. No SDK API or schema change.

[Timed IPA k](../examples/sdk/offline-singing/velar-k.md) in the offline-singing/0.2 example (develop fc5459441) adds closure, burst and breath release. check_velar_k.py verified strict diagnostics, short compact gates, vowel resumes and incremental mix equality. Listening, palatalization and real time remain open. No SDK API or schema change.

[Parallel nasal closure](../examples/sdk/offline-singing/nasal-closure.md) in the offline-singing/0.2 example (develop d1ff2de71) blends into fixed nasal resonances over up to 24 ms. check_nasal_closure.py verified ten vowel probes and exact two-voice partial rendering after a shared lyric edit. Listening and real time remain open. No SDK API or schema change.

[Parallel nasal release](../examples/sdk/offline-singing/nasal-blend.md) in the offline-singing/0.2 example (develop 7d29918bd) uses two fixed resonator banks for up to 24 ms. check_nasal_blend.py verified source phase, ten vowel level probes, lower PCM and exact incremental mix. PCM period excursions decreased in two measured joins. Listening and real time remain open. No SDK API or schema change.

[Pre-note nasal pitch](../examples/sdk/offline-singing/nasal-slide.md) in the offline-singing/0.2 example (develop a39f9a737) carries pitch into m/n. check_nasal_slide.py verified 90 ms contours, timing, curves, resumes and incremental mix. Both controls and slides exhibit elevated period-based estimates at 110 ms. Transition accuracy and listening remain open. No SDK API or schema change.

[Pitch between distinct vowels](../examples/sdk/offline-singing/syllable-slide.md) in the offline-singing/0.2 example (develop a6d56d528) uses at most 72 ms of anticipation. check_syllable_slide.py verified rising and falling PCM pitch, curve protection, unchanged lower voice and exact incremental mix. Listening and real time remain unverified. No SDK API or schema change.

[Repeated vowel articulation](../examples/sdk/offline-singing/reattack.md) in the offline-singing/0.2 example (develop 8b6de7024) uses per-voice event IDs and glottal-repeat-state-le/1. check_reattack.py verified bounded PCM change, preserved held lyric, restart and incremental mix equality. Listening and real time remain unverified. No SDK API or schema change.

[Vowel entry](../examples/sdk/offline-singing/vowel-entry.md) in the offline-singing/0.2 example (develop 75dc52e05) uses glottal-entry-state-le/1 for bare vowels. check_vowel_entry.py verified 125 ms and 25 ms gaps, consonant bypass, origin, two resumes and exact incremental mix. Listening and real time remain unverified. No SDK API or schema change.

[Soft endings](../examples/sdk/offline-singing/soft-ending.md) in the offline-singing/0.2 example (develop 6570711e5) change closure duration and aspiration on final vowels. check_soft_ending.py verified six level and pitch windows, three vowel spectra, 75 ms bypass and incremental mix equality. Listening and real time remain unverified. No SDK API or schema change.

[Phrase dynamics](../examples/sdk/offline-singing/dynamics.md) in the offline-singing/0.2 example (develop a66e3a3f3) adds glottal-phrase-state-le/1 and 260 ms lookahead. check_dynamics.py verified five pitch and level windows, gap reset, unchanged lower PCM, origin invariance and exact incremental mix. Listening and real time remain unverified. No SDK API or schema change.

[Timed IPA ɸ](../examples/sdk/offline-singing/bilabial.md) in the offline-singing/0.2 example (develop 43add5755) uses lip friction with an airflow transition. check_bilabial.py verified strict diagnostics, explicit compact ɯ → u approximation, legacy h, vowel resumes and exact incremental mix. No automatic pronunciation, listening validation, SDK API or schema change.

[Timed IPA h](../examples/sdk/offline-singing/aspirate.md) in the offline-singing/0.2 example (develop ebed26b10) adds glottal-air-state-le/1 for up to 18 ms of airflow into the vowel. check_aspirate.py verified strict diagnostics, compact and extended timing, two exact checkpoint resumes and incremental mix equality. No automatic allophones, listening validation, SDK API or schema change.

[Delayed vibrato](../examples/sdk/offline-singing/vibrato.md) in the offline-singing/0.2 example (develop 1ad1c651f) preserves authored curves and requires 600 ms of vowel/note overlap. check_vibrato.py verified delayed PCM motion, origin independence, lower reuse and exact incremental mix. Listening, external engines, multilingual generalization and real time remain unverified. SDK API and score schema unchanged.

[Voiced n and m](../examples/sdk/offline-singing/nasal-n.md) adds optional timed IPA n and independent m/n inventory switches in the experimental Python engine. Windows checks covered spectral contrast at fixed pitch, timing, prior m-only audio, incremental restoration and lower reuse. No score schema or transport change.

[Voiced m](../examples/sdk/offline-singing/nasal.md) optionally adds timed IPA m to the Python glottal engine inventory. Two singer profiles, strict refusal on the original inventory, nasal pitch, rest reset and resume points were checked on Windows. No automatic text conversion, score schema or transport change.

[Sibilant onset](../examples/sdk/offline-singing/sibilant.md) adds optional s friction bands and vowel airflow to the glottal example engine. Windows checks covered spectral distribution, two onset lengths, rest reset and exact resumed PCM. No schema, IPA inventory or transport change.

[Legato](../examples/sdk/offline-singing/legato.md) optionally eases a repeated vowel across adjacent note gates in the Python glottal engine. Windows tests verified ascending and descending joins, protection of multi-point pitch curves and exact checkpoint recovery. Listening evaluation pending. No schema or transport change.

[Glottal excitation](../examples/sdk/offline-singing/glottal.md) is opt-in in the Python example engine. A distinct engine identity and opaque state support aspiration, smoothed dynamics and phrase-end release. Windows tests verified note targets, unchanged baseline WAV and exact partial PCM/state restoration. No score schema or engine transport change.

[Vowel level dips](../examples/sdk/offline-singing/vowel-gaps.md#levels) adds optional --level-dips to the offline-vowel-gaps/1 reader. Windows tests covered 5–40 ms block runs, quiet references, DC offset, note joins and exact gap precedence. Default output, engine protocol and score schema unchanged.

[Vowel gaps](../examples/sdk/offline-singing/vowel-gaps.md) reports exact zero runs of at least 96 frames on supported 48 kHz vowel spans. Windows checks covered note joins, exclusions and withholding overlapping pitch estimates. The experimental reader changes neither the score schema nor the engine protocol.

[Pitch uncertainty](../examples/sdk/offline-singing/compare-pitch.md#confidence) adds optional reasons to uncertain results in offline-pitch-comparison/1. Windows checks covered DC offset, shorter periods, tied minima and unsupported vowels. Six previous engine comparisons reproduced. No score schema or engine transport change.

[Two-engine pitch comparison](../examples/sdk/offline-singing/compare-pitch.md) reads trusted offline-singing/0.2 stems by voice ID and absolute frame. Windows checks verified six 250–500 Hz target-relative estimates, distinct origins, latency compensation, silence and lower reuse. No schema or engine transport change.

[Pitch plan](../examples/sdk/offline-singing/pitch-plan.md) adds optional offline-pitch-plan/1 per voice to the Python example host inspection and render reports. Windows checks measured a rising and falling vowel at six positions and verified exact mix equality after curve edits. No engine transport or schema change.

[Multi-note vowel reselection](../examples/sdk/offline-singing/melisma.md#reselect) supports explicit ipa-choice/3 noteIds and symbolIndices in offline-selection/1. Windows tests measured three pitches and verified stale choice refusal, lower reuse and exact mix equality. No schema or engine transport change.

[Unavailable alternatives](../examples/sdk/offline-singing/preflight.md#timing-recovery) add noAlternativeReason and, for retimed groups, the full timingChange to preflight and selection recovery. Windows tests covered partial split failure, merged pre-roll, a tempo crossing and explicit retry. No score schema or engine protocol change.

[Offline selection recovery](../examples/sdk/offline-singing/selection.md#recovery) adds optional offline-selection-recovery/1 data to conflicting selection errors. Windows tests verified a two-engine retry without another preflight, changed tempo, resolved units and duplicate rejection. Unselected means absent from the file. No score schema or engine protocol change.

[Rerouted selections](../examples/sdk/offline-singing/selection.md) report all conflicting saved rows in a structurally valid offline-selection/1 batch. A second inspection finds newly unsupported units. Windows Python and Node.js probes verified unchanged lead reuse, 256-frame latency compensation, unequal tails and exact restoration. No schema change.

[Explicit selections](../examples/sdk/offline-singing/selection.md) in the Python offline-singing/0.2 example bind offline-selection/1 rows to fresh voice requests and offered IPA sequences. Windows tests covered held vowels, stale input refusal and partial/full PCM equality. Engine identity relies on declared capabilities. No public SDK or score schema change.

[Offline preflight](../examples/sdk/offline-singing/preflight.md) aggregates unresolved phonemes after mapping across valid offline-singing/0.2 routes. Strict CLI failures return offline-preflight/1 JSON and status 2 before any render. Same-language suggestions remain advisory. Malformed input and other capability errors are not aggregated. No public SDK, score or engine protocol change.

[Voice-specific IPA files](../examples/sdk/offline-singing/voice-choices.md) bind independent ipa-choice/5 policies to voice IDs and report missing IPA for every candidate in the experimental offline-singing/0.2 host. A five-tag synthetic duet verified singer switching, isolated preference edits and agreement with shared policy inspection. No public SDK, score or engine protocol change.

[Ranked IPA](../examples/sdk/offline-singing/ranked.md) in experimental ipa-choice/5 selects the first complete authored same-language candidate supported by a singer before trying explicit approximation on the primary. Two synthetic singers, an incremental vowel edit and restoration passed on a Japanese example. Held-note selection was inspected. No public SDK, score or engine protocol change.

[Post-s vowel onset](../examples/sdk/offline-singing/onset.md) adds optional --soft-onset to the experimental Python example engine. The profile saves the leading s duration in an opaque checkpoint. Three s lengths, a short vowel, a gap and a causal resume were tested. No public SDK, score or host protocol change. Perceived quality remains unverified.

[Leading s transition](../examples/sdk/offline-singing/join.md) adds optional --soft-s to the experimental Python formant engine. A bounded release before the next lyric preserved timed gates and matched fresh rendering after edits. Only the example engine changed. No new score, SDK API or process requirement. Perceptual quality is untested.

[Pitch after note-off](../examples/sdk/offline-singing/coda.md) adds optional hold-last-frame/1 negotiation to the experimental offline-singing/0.2 process examples. Two independent engines retained the final in-gate pitch for a crossing phoneme. The downstream s was separately timed and diagnosed on the limited engine. No score or public SDK declaration change. General pronunciation quality remains untested.

[Per-voice endings](../examples/sdk/offline-singing/voice-ends.md) in the experimental offline-singing/0.2 host use optional --voice-ends and offline-mix/2 to preserve individual tails. Five synthetic voices matched the sample reference and a fresh mix. A later note with a shorter release did not truncate the lower voice. Six to eight voices remain untested. No public SDK, score or engine wire change.

[Fixed WAV origin](../examples/sdk/offline-singing/origin.md) adds --start-frame and planned body and stem lengths to the experimental offline-singing/0.2 host. An earlier fourth consonant and three retained voices matched full rendering. The separate per-voice ending example covers five voices. No public SDK, score or wire change.

[Three voices](../examples/sdk/offline-singing/trio.md) in the offline-singing/0.2 example host match prior verified stems by voice ID. Added, removed and reordered voices, a lower engine switch and a middle partial edit passed with synthetic engines. The separate start-frame example covers four voices. No public SDK or wire change.

[Aligned voice mix](../examples/sdk/offline-singing/held-duet.md) adds optional --mix to the offline-singing/0.2 example host. The offline-mix/1 sidecar records common placement and individual tail lengths. Two independent synthetic engines matched the full signed PCM reference and incremental edit. No public SDK, score or wire change. The separate trio example extends this check to three voices.

[Singer switching](../examples/sdk/offline-singing/switch.md) in experimental ipa-choice/4 selects one IPA per original event before repeating the held vowel across notes. Explicit compact mapping, unsupported diagnostics, harmony reuse and exact WAV restoration passed with two synthetic profiles. No change to the score, public SDK or engine protocol. Language quality remains untested.

[Held vowels](../examples/sdk/offline-singing/sustain.md) in the experimental offline-singing/0.2 host project a selected unassigned IPA vowel onto consecutive notes in one alignment. Both engines matched their own split-event WAV references on two voices. The harmonic probe silenced and reported s. No public API, schema or wire change. General pronunciation and real-time operation remain unverified.

[Melisma](../examples/sdk/offline-singing/melisma.md) in ipa-choice/3 binds a selected IPA sequence to contiguous, explicitly owned note events. The Extended example sustained the vowel across two joins. Gaps and unresolved note ownership remain unsupported.

[Per-voice IPA alternatives](../examples/sdk/offline-singing/choices.md) select written, equal-length token sequences before singer mapping. Version 1 retains its original boundaries. [Explicit single-note timing](../examples/sdk/offline-singing/timing.md) in ipa-choice/2 allows unequal counts with authored tick boundaries. It rejects gaps and multi-note partitions.

[Singer switching](../examples/sdk/offline-singing/mapping.md) projects timed IPA through optional exact engine and language rules. The two synthetic profiles preserved all 12 event intervals. Existing placement diagrams remain valid. Language inference and tone synthesis are outside this experiment.

[Partial singing renders](../examples/sdk/offline-singing/range.md) reuse checked local PCM for deterministic independent phonemes. Five edits matched ten reference WAVs on Windows. [Causal engines without lookahead](../examples/sdk/offline-singing/continuous.md) can opt into checkpoint restoration. A formant example matched six full stems and their states across three edits. [Bounded lookahead](../examples/sdk/offline-singing/lookahead.md) adds opt-in vowel transitions and prefix verification. Four WAVs and states matched full renders. The original placement diagram still describes whole stems.

[Offline singing 0.2 experiment](../examples/sdk/offline-singing/negotiation.md) adds per-voice capability queries, preflight refusal, synthetic delay compensation and retained tails. Source-clock figures still apply. Placement is measured with probes only.

[Offline singing I/O draft](../examples/sdk/offline-singing/README.md) covers timed phonemes, pitch curves and placed PCM for two test engines. It leaves the earlier preview and its figures unchanged. No stable API or specification change.

[Internal Python singing preview](../examples/sdk/singing/README.md) renders a bounded constant-tempo IPA subset to PCM and writes a lyric SMF example. Timed vocal performances, full language coverage, live switching and native project conversion remain open. Existing window diagrams still describe the unchanged SDK readers.



C、Python、TypeScriptの開封結果は、許可した素材のバイト列がManifestと一致すると verifiedExternalAssets を返します。保存済み音声の試聴には、対象レンダーとデコーダーの検査も必要です。

Plugin APIの復元プレビューは、観測したレンダラーを照合済みのOSTFP、選択中の有効なデバイス、保存状態の識別情報と結び付けます。保存された名前空間があれば観測値との一致を要求します。版の互換性と復元結果はホストが別途検証します。 [ネイティブ復元の事前判定](SDK_ADOPTION.md#check-native-restore-before-loading-a-plug-in)

SDK 1.1.27の受入再現は、Python・JavaScript・Package Cで操作の状態と診断位置を照合します。受け側の照合、ネイティブ状態の適用、静的出力の検証、代替WAVの再現はそれぞれ証拠を分けます。

Portable DSPのC++17スペクトル解析器は1チャンネルの連続音声を1024サンプルの窓で256サンプルごとに解析する。ホスト上の処理時間と多チャンネル同期は未検証。

C++17のSpectralProfileで周波数ごとの平均と最大パワーを記録し、選択区間の帯域差を測れる。ノイズの自動判別と除去は対象外。

PythonのWAV実行例ではWindowsのローカル認識器を使い、発話と単語の候補を元音声のフレームに対応付ける。話者分離、歌詞の自動抽出、スコアへの採用は対象外。

WAVの歌詞候補は発話推定または休止で分けた区間への既知歌詞の割り当てに対応する。JSONで元のフレームを保ち、簡易LRCでは単語時刻と終端を省く。歌唱認識とCoreへの採用は未検証。

PythonのPCM16実行例で音のある区間と急な音量上昇を別々に検出する。既知の歌詞の割り当てと終了しきい値、最小発音時間を共有できる。音の分類と修復は対象外。

C++17のステレオ解析器は同期した左右の入力から時間差ゼロの相関、MidとSideの実効値、周波数別パワーと位相差を返す。ホストの処理期限と独立した機器間の同期は未検証。

C++17の帯域メーターはモノ、Mid、Side、ステレオで連続するビンのパワーを合算する。上昇、下降、実効値のピーク保持を個別に設定し、256フレームごとに更新する。

Portable DSP 2026.12.20-rc.2でラウドネスv1のPCM16用Python参照例と32～512フレームのC++単体計測例を追加した。実際のDAWでの処理期限は未検証。

audio-analysisの参照例でMusicNetの独奏4曲に対して音量とスペクトルの変化による発音検出を比較できる。試作方式は評価専用。

audio-analysisの時刻評価はフレーム単位で発音の早まりと遅れを返し、対応を固定した比較と再照合を区別する。編集候補は変更しない。

audio-analysisの参照例は波形とスペクトルから発音ごとに開始位置を推定し、無補正と固定補正に照らして比較する。元音声のフレームと根拠を返し、自動編集は行わない。

audio-analysisの参照例は山ごとにしきい値と間隔による採否を記録し、見逃しと余分な検出を分類してオフラインの2方式を比較する。編集候補は変更しない。

audio-analysisの参照例はスペクトルの増加が続く割合を測り、低音量の注釈との一致を元音声のフレームで追跡する。オフライン評価専用で編集候補は変更しない。

audio-analysisの参照例でスペクトルの山の前後の波形差分を測り、判定で失った短い発音と再検出した発音を追跡する。オフライン比較専用で編集候補は変更しない。

audio-analysisの参照例は発音候補前後の主な周波数の幅、共通の倍音と音量の落ち込みを測り、同音再発音を追跡する。編集候補は変更しない。

audio-analysisの参照例は見逃した同音再発音を元音声の候補位置まで追跡し、音量の谷による時刻調整と弱い候補の追加を比較する。編集候補は変更しない。

audio-analysisの参照例で倍音の位相変化と山の相対的な強さから同数の候補を選び、音量の落ち込みが小さい同音再発音を追跡する。編集候補は変更しない。

audio-analysisの参照例は複数の周波数成分で位相変化が同じ時間帯に重なるかを調べ、同数の候補を選ぶ方式と比較する。編集候補は変更しない。

audio-analysisの参照例で未使用のピアノ6録音を同音再発音4件ずつにそろえ、奏者別の件数、録音別F1の平均と1録音ずつ除いた結果を返す。

audio-analysisの参照例で局所的な音量と波形の一次差分を測り、位相から追加した候補を発音中の音符と照合する。編集候補は変更しない。

audio-analysisの参照例で固定帯域の倍音の変化を測り、同じ録音内で注釈と一致した候補と未一致の候補を比較する。

audio-analysisの参照例で通常検出と位相から追加した弱い候補に同じ解析窓を使い、新しい周波数ピークを測る。

audio-analysisの参照例で発音候補の位置を保ち、候補時刻とスペクトル変化のピークで過渡音の強さを前後の区間と比較する。

audio-analysisの参照例で立ち上がり時刻と一律の時刻補正を比較し、再照合した一致数と元の対応を固定した誤差を返す。

audio-analysisの参照例でピアノの発音時刻の補正に伴う一致の増減と対応の変更を同音再発音も含めて追跡する。

audio-analysisの参照例で発音直前の実効値による選択補正と一律補正を比較し、発音候補の遅れと早まりを分けて集計する。

audio-analysisの参照例でピアノ、フルート、ヴァイオリン、チェロの発音時刻を録音別・区間別に比較し、元の対応を固定した誤差も返す。

audio-analysisの参照例で弦楽器の別区間を使い、10 ms早める前後の同音再発音と符号付き時刻誤差を追跡する。

audio-analysisの参照例で弦楽器の同音再発音を追跡し、除外段階ごとに候補を戻した結果を20 msと50 msで比較する。

audio-analysisの参照例で弦楽器の弱いピークを選ぶ4方式を、区間ごとの追加件数をそろえて比較する。

audio-analysisの参照例で弦楽器の既存の発音候補からの最小間隔を3通りに変え、同数の弱いピークを追加して比較する。

audio-analysisの参照例で弦楽器の別区間を使い、弱い候補の追加を見送る条件を追加なし・固定5件と比較する。

オフライン例 onset-pitch-ceiling/1 はフルートとチェロ519区間で上限4種を比較。1400 Hzでは700 Hzに対し一致66件を得て1件を失った。倍音照合で高域の一致をさらに1件失った。既定値は維持。

オフライン例 onset-ceiling-context/1 は643区間中104件でオクターブ違いを確認。前後の窓で決められない場合に低い候補を残すと一致2件を回復したが、高音の一致29件を失った。自動適用なし。

オフライン例 onset-adjacent-period/1 は6件の前後両窓で低い候補の差が小さいことを求めると修正1件を維持し、誤った引き下げを4件から2件に減らした。元の一致428件に対して427件。

オフライン例 onset-period-transfer/1 はフルート544件とチェロ99件で比較。対象内で回復可能な例はなく、前後の誤差を比べた5方式ともフルートの同じ一致1件を失った。上限で推定が異なる対象外の2件は低い候補が一致。

オフライン例 onset-shared-drift/1 は前後12窓で中央の周波数比を保つ共通変位3方式を比較。どれも個別探索と同じ判定で、前後両窓の誤差比較で一致1件を回復し3件を失った。

オフライン例 onset-period-drift/1 は前後12窓すべてで両候補を検出。前後とも低い候補の差が小さい場合に修正1件を維持したが、失った一致は固定周期の2件から3件に増えた。

オフライン例 onset-double-period/1 は両上限で一致した推定596件中545件に2倍周期付近の極小点を検出。倍音条件を加えて同じ区間で1件を修正し4件の一致を失った。自動補正なし。

オフライン例 onset-band-validation/1 は別区間1087件で高音の一致96件を維持。オクターブ違い135件に切り替えで回復できる例はなく、バイオリン2659では両探索が同じ1オクターブ上の値を返した。

オフライン例 onset-octave-bands/1 は104件でスペクトル2184列を測定。21窓の多数決で高音の一致を5件失った。事後に試した前後の窓の照合では同じ区間で一致1件を回復し、失った一致はなかった。

オフライン例 onset-half-period/1 はフルート2件で700 Hzをわずかに超える極小点を確認。残差と倍音で2群の低いオクターブ5件が一致し、判定対象の一致135件は維持。印を付けたほか3件は範囲外。既定値は維持。

オフライン例 onset-signed-offsets/1 はフルートとチェロ345区間中153件で音高を推定。外側の窓が揃う151件では音高変化時に絞ると誤検出2件が消え、範囲外42件中41件を見逃した。自動適用なし。

オフライン例 onset-boundary-validation/1 は同じ4録音の別区間571件を検証した。隣接音の確認条件は注釈から外れた2件をともに見逃し、一致1件を誤検出した。自動適用なし。

オフライン例 onset-period-harmonics/1 はチェロの再推定12件を再測定した。隣接音の注釈とピークで事後的に照合し、範囲外3件中2件に印が付き、一致9件には付かなかった。自動編集なし。

オフライン例 onset-period-context/1 は弦楽器786区間中の推定なし476件で前後の音高を照合した。ピーク照合も通過した12件中9件は注釈の±25セント以内、3件は差が100セントを超えた。

オフライン例 onset-period-limits/1 はバイオリンとチェロの原音786区間で周期検出条件を比較した。推定なしの場合に0.3で再試行すると注釈との一致が133件増え、オクターブ誤りが15件増えた。既定値は維持。

オフライン例 onset-search-transfer/1 はフルート、バイオリン、チェロの6録音で単音注釈458件に対するピーク探索範囲の影響を比較した。ピアノ2録音は該当なし。注釈は音符の基準音高を示す。

オフライン例 onset-octave-boundary/1 は雑音推定を5 kHz以上に固定。合成音294 Hzに4704 Hzからの干渉を加え、ピーク探索を4.5 kHzまで広げると保留72件すべてが±25セント以内になった。既定値は変更なし。

オフライン例 onset-octave-probe/1 は通常の音高推定と別に主ピークと半分の周波数を候補として比較した。短い高音を低く選んだ176件を含め、音高変化時はすべて保留した。

オフライン例 onset-octave-context/1 で確認対象の合成音19窓を再利用した。中央のスペクトルも照合すると、音高一定で38件中27件が25セント以内、音高変化時の114件は全件保留となった。

オフライン例 onset-noise-phase/1 で振幅比と位相差を変えた合成音1152窓を測定した。音高誤差が25セント以内の窓は逐次推定の599窓から833窓に増えた。確認フラグには改善17窓と悪化2窓が含まれる。

オフライン例 onset-noise-joint/1 で近接ピークを同時推定すると、音高誤差が25セント以内の合成音は216窓中16窓から183窓に増えた。2成分の振幅と初期位相は同じ。

オフライン例 onset-noise-multi/1 で高域の倍音を2～3個加えた合成音324窓中285窓が25セント以内だった。近接する2成分では216窓中16窓。対照216窓は前回の単一ピーク解析と一致した。

オフライン例 onset-noise-peaks/1 で雑音パワーの絶対誤差の中央値が9.37 dBから0.16 dBに低下した。解析用コピーで周期を再推定すると合成音324窓中25セント以内の窓は96窓から288窓に増えた。

オフライン例 onset-noise-covariance/1 で雑音の乱数を変えた2組の合成音を測定した。条件付き相関補正で音高誤差が25セント以内の例は648件中477件から585件に増えた。

オフライン例 onset-noise-shapes/1 で合成音324件中237件が25セント以内だった。隣接和の雑音では改善しなかった。外部機器とLLMからの解析依頼は計画段階。

オフライン例 onset-noise-grid/1 の合成音285件で白色雑音の影響を補正すると、音高誤差が25セント以内の例は108件から129件に増えた。−6 dBの45件はすべて初期周期を推定できなかった。

オフライン例 onset-tone-controls/1 の合成音75件で倍の周期を照合すると、音高変化の誤差が25セント以内の例は62件から75件に増えた。別の微弱な基音ではオクターブ誤推定が残った。

オフライン例 onset-string-ranks/1 で154組中130組の窓を比較した。50セント超の7組中3組は同じ録音でピーク順位が逆転し、4組は同じか隣の周波数区画に留まった。

オフライン例 onset-string-boundary/1 で境界を越える142フレームをゼロにすると共通の倍音次数がある39件を維持し、窓を移すと35件になった。全方式で同じ58件の主ピークが揃った。

オフライン例 onset-string-windows/1 では下限60 Hzで短い窓を優先し、不足時に長い窓を使うと、主ピークが揃う32件を維持し、未取得45件中27件を補えた。取得率のみの比較。

オフライン例 onset-string-harmonics/1 で追加77件中45件は主ピークが揃わず、別の12件は共通の倍音次数がなかった。連続と判定した3件中2件は発音注釈に一致したため、除外は行わない。

オフライン例 onset-string-audit/1 で弦楽器のモノラル24区間を集計した。20 ms判定で増えた誤検出61件中44件は、最寄りの発音注釈から50 msを超えて離れた持続音内だった。自動編集は行わない。

オフラインの参照例audio-analysis/2は1回に最大192万フレームを扱う。読み込み境界で音高窓と発音履歴を保ち、別の依頼では初期化する。

リポジトリの参照例audio-analysis/1は音高、オンセット、テンポ、統合ラウドネスを元音声のフレーム、根拠、未解析区間に結び付ける。スコアと明示した配置から分数のSource Tickを求める。承認したガイド、WAVの書き出し、スコア編集を分けて扱う。

portable-dsp.loudness/1は44.1 kHzと48 kHzのモノ・ステレオについて、指定区間、処理済みフレーム、単位、欠測を定めるSDK契約。再生中はピーク、M、Sと最大値を取得でき、統合値とLRAはオフラインで集計する。WAVレポートには選択したPCMのSHA-256が付く。

Pythonのオフライン例では、復号したPCMのハッシュと解析条件を照合して音程の解析窓を再利用できる。キャッシュは容量を制限したメモリ内に保持する。ファイル全体の同一性は判定しない。

PythonのAudio Analysis試作はPCMの一区間でピーク、実効値、主要な音程を測る。WAVの音程解析とオフライン移調は推定処理を共有する。インストール版SDKのAPIとファイル形式に変更はない。

ト音記号の五線1段、初期設定は4/4拍子、1〜64小節、120 BPM、480 PPQに対応します。各声部にMIDI音高0〜127の音を240 tick刻みで最大512音入力できます。作成時と再読込時に和音を有効にすると、同じ声部で開始と終了が一致する異なる高さの2〜8音をまとめます。下声を指定すると独立したリズムを2トラックで重ねられます。毎回、両声部の全音を渡してください。既存の下声を省略するとエラーになり、空の配列を渡すと下声を休符に置き換えます。既存OSTFPの直接編集は対象外です。

ピアノ大譜表に左右各1声を記録します。両手の全ノートと、反対の五線に表示する音のIDを毎回すべて指定します。空のID一覧で標準の配置に戻せます。タイで結ばれた音符はまとめて移り、担当する手、トラック、音高、演奏時刻は変わりません。各手で旋律編集と同じ時間単位の和音を扱えます。再読込できるのはSDKの旋律・大譜表編集で生成したバイト列と一致するスコアです。単体スコアを返します。描画と既存OSTFPの直接編集は対象外です。

旋律とピアノの編集で付点を有効にすると、120 tick刻みで入力できます。小節内の残りの音の長さが付点音価と一致するときにまとめます。付点八分音符は八分音符の境界から、付点・複付点の四分音符と二分音符は拍頭から使います。休符に付点は付きません。再読込時は付点または十六分音符があればこのモードを引き継ぎ、それ以外は240 tick刻みが既定です。無効に戻すと従来のグリッドに合う音はタイで表し、合わない入力は拒否します。

トラックごとに指定した1拍（480 tick）を、八分音符2個分の三連符または十六分音符4個分の五連符に分けます。1音分の長さはそれぞれ160 tickと96 tickです。空きは休符で埋め、和音は同じ位置にまとめます。持続音はタイで結び、再発音させません。連符一覧を省略すると既存の指定を維持します。変更時は全指定を渡し、すべて外す場合は空の一覧を渡します。変更後のグリッドに合わない音、同じトラックの同一拍への重複指定、入れ子、その他の比率は拒否します。

SDKの楽譜編集で生成したスコアに、調号と音名をまとめて指定します。最初の小節を0とし、調号を変更する小節を昇順に並べます。正の数はシャープ、負の数はフラットの個数です。音名を指定したい音だけ英字を渡すと、MIDI音高からオクターブと変化量が決まります。臨時記号は同じ小節・五線・オクターブ・音名の中で声部を越えて有効です。タイの継続音は音名を保ち、臨時記号を繰り返しません。その後のノート編集ではIDと音高が変わらない音の表記を保ちます。両方の一覧を空にすると元の表記規則に戻ります。

旋律とピアノの編集では、小節番号・分子・分母の組を第0小節から昇順に指定します。metersを省くと新規作成時は4/4、再編集時は元の拍子を使います。音符の位置は絶対tickで維持し、音符が収まらない短縮は拒否します。連符は3/4と4/4の四分音符の拍に指定できます。拍子変更後は連桁を自動生成し直してください。

SDKで作成した旋律やピアノのスコアで反復区間をまとめて置き換えます。小節番号は0から数え、終了位置の小節は範囲に含めません。重ならない区間を昇順に指定し、演奏回数は合計2〜8回とします。括弧を使う場合は、1回目に1番括弧まで演奏し、2回目は共通部分から2番括弧に進みます。

反復を再生するには有限の演奏プランを使います。元の音符は楽譜の順に保持されます。連続する小節を一つのVisitにまとめ、跳躍時に持続音を切ります。移動先より前に始まった音は鳴らし直しません。反復の入れ子には未対応です。

全声部が全小節休符の小節を2小節以上まとめます。先頭を0と数え、開始位置と終了小節の次の位置を指定します。範囲は重ねず記譜順に並べ、調号や拍子の変更、反復や跳躍の位置で区切ります。弱起と短縮した最終小節は対象外です。範囲内に音符や休符を手動で配置する前に長休符を解除します。

開発版SDKでは長休符の候補を追加できます。通常の読み込みは保存済みの範囲だけを返します。true を指定すると、全声部が休む完全な小節が2つ以上続く区間を、まとめられる最長の範囲で加えます。保存済みの区切りは維持されます。一覧を確認してから編集を適用してください。読み込みだけではスコアは変わりません。

公開仕様 OSTF 6.0.0 は長休符の表示を保証しません。公開 SDK 1.1.25 は開発仕様 D6-113 を読み、旧拡張を再編集時に移行します。SDK 1.1.26 の開発作業版では旧形式を保ち、移行を明示します。公開仕様向けの書き出しでは、表示の損失を許可した場合だけ各小節の休符に戻します。

~~~text
examples/sdk/notation-melody/compatibility.py
PPQ 480    | 4/4 × 5 (twice) | 3/4 × 3 |
written      0 480 9600 12480
performed    0 480 9600 10080 19200 22080     end 23520
~~~

声部と0から数えた小節番号を選び、小節先頭からの位置と長さをティックで指定します。1行が休符1つです。隣り合う区間を別々の行にすると休符を分割でき、長い休符1つにまとめることもできます。分母が8の拍子では、各休符を拍のまとまりの中に収めます。

手動指定は一括で置き換えます。空のリストで自動配置と全小節休符に戻ります。指定区間に音符や連符を入れる前に該当する指定を外してください。既存のスコアは変換不要です。旧版のSDKでは手動配置した休符を含むスコアを編集できない場合があります。

Coreの音符IDと音符の開始からのティック数を指定します。四分音符を480ティックとし、音符の内側にある十六分音符の刻みか、既存の連符の区切りを選びます。同じ声部の和音は一緒に分割します。拍子に合わせて追加のタイが付くことがあります。

手動の分割位置は一括で置き換えます。空のリストで自動分割に戻ります。継続音の位置をなくす前に、その位置の注意喚起の臨時記号を外してください。既存スコアの変換は不要です。旧版のSDKでは手動分割を含むスコアを編集できない場合があります。

Coreの音符IDでタイの先頭、装飾音IDで個々の装飾音を指定します。臨時記号は括弧なし、丸括弧、角括弧から選べます。異名同音の書き換えや移調に合わせて記号が変わり、再生音は変わりません。

小節線をまたぐタイには、Coreの音符IDと継続先の小節番号を指定します。先頭の小節を0とし、弱起があれば弱起を0と数えます。手前の音符の分割が変わっても指定した小節の先頭に記号が残ります。継続音がなくなる編集の前には指定を外してください。従来の3項目の指定も使えます。

小節内でタイの継続音を指定するときは、小節先頭からのティック数を末尾に加えます。四分音符は480ティックです。省略すると小節先頭を指定します。その位置に指定した音符の継続音が必要です。音符の分割を変えて継続音がなくなる場合は、先に記号の指定を外してください。

注意喚起の指定は一括で置き換えます。空のリストで自動表示に戻ります。対象音を削除する前にその指定を外してください。既存のスコアは変換不要です。

Coreの音符IDを指定すると、タイでつないだ最初の音符の前、または最後の音符の後に装飾音を置けます。主音の前後それぞれで入力順に並び、基準の音符と同じ譜表、声部、小節内位置を使います。

装飾音を一括で置き換え、空のリストですべて外せます。表示音価や斜線にかかわらず拍を消費せず、Coreの再生音符も変わりません。演奏時の時間配分はホストが決めます。

装飾音を含む楽譜では、小節ごとに調号を基準として、譜表とオクターブごとに記譜音の臨時記号を判定します。同じ時刻では、直前の音の後打音、次の音の前打音、次の主音の順に読みます。タイの継続音では臨時記号を付け直しません。旧版の装飾音付きスコアも読み込め、次の編集で新しい表示になります。

SDKで作成した旋律やピアノのスコアでCoreの音符IDを使います。各スラーにIDを付け、最初の音の開始位置から同じ声部の後の音の終了位置までを結びます。スラーは入れ子にしたり、五線をまたいだりできます。タイは別に保持します。スラーごとに自動配置、上側、下側を選べます。

装飾記号は音の開始位置に、フェルマータ、ブレス、カエスーラはタイでつないだ最後の音符の終了位置に付きます。記号とスラーの一覧を一緒に置き換えます。空の一覧を2つ渡すと、この操作で付けた記号とスラーだけを解除できます。強弱記号、ヘアピン、演奏ノートは維持されます。装飾音の鳴らし方や休止の長さはホストが決めます。

SDKで作成した旋律やピアノのスコアで、Coreの音符IDを使って記号とヘアピンの一覧を置き換えます。強弱記号とアーティキュレーションは音符の最初の発音位置に付きます。ヘアピンは同じ声部で指定した後の音符の開始位置まで伸びます。両端に同じIDを指定すると、タイの継続音を含む1音の終わりまで伸びます。

同じ声部の同時刻には強弱記号を1つ指定できます。ヘアピンは端点を共有できますが、同じ声部では重ねられません。音符を削除する前に、その音符に付けた記号を外します。空のリストを2つ渡すと強弱記号、アーティキュレーション、ヘアピンだけを解除できます。ベロシティと発音時間は変わりません。演奏への反映方法はホストが選びます。

SDKで作成した旋律やピアノのスコアで、小節線に戻りの指示を1か所設定します。弱起を含めて小節を0から数えます。戻る指示と復帰後の停止位置には直後の小節番号を、セーニョとコーダには移動先の小節番号を指定します。セーニョを省くと曲頭に戻ります。停止位置を省くと最後まで演奏し、停止位置だけならフィーネ、コーダも指定するとTo Codaになります。

反復は戻る指示の位置までに完了させます。戻った後は反復を行わず、1番括弧を飛ばします。フィーネとTo Codaは戻った後だけ有効です。戻る指示を解除しても反復は残り、反復を解除しても戻る指示は残ります。

SDKで作成した旋律またはピアノのスコアで、終止小節の頭からの長さを指定します。完全な小節より短い240 tickの正の倍数を指定し、0で拍子どおりの長さに戻します。弱起と終止小節は別の小節にします。既定の小節線は終止線です。各クリップとタイムラインの終端を更新し、音符の位置と長さは維持します。

連符は単純拍子の完全な拍に配置します。音符や連符が新しい終端を越える編集は拒否します。以後の編集でも終止小節の長さと小節線は維持されます。既存のスコアに移行作業は不要です。

旋律とピアノのスコアでは、5/8を3＋2、7/8を2＋2＋3にまとめます。5/8・6/8・7/8・9/8・12/8では、分子と合計が一致するように8分音符を2個または3個ずつに分け、その並びを指定できます。指定した並びを拍子記号と連桁の自動生成に使います。

弱起を小節数に含め、先頭を第0小節とします。長さは冒頭の完全な小節より短い240 tickの正の倍数で指定し、拍の末尾に合わせます。次の完全な小節を第1小節と表示します。再編集時に長さを省くと弱起を維持し、0を指定すると解除します。弱起内に連符は指定できません。

3/4と4/4では四分音符、6/8・9/8・12/8では付点四分音符を1拍として、8分音符と16分音符をまとめます。休符と声部の境界で連桁を切り、和音は一つの位置として扱います。分割したい位置の先頭の記譜イベントIDを重複なく指定します。空のリストで自動生成に戻せます。Coreの演奏ノートは変わりません。

パート全体に、記譜音から実音への音程を指定します。以前の設定は置き換わります。音名の移動数と半音数にオクターブ分は含めません。既存の調号とタイの継続音も更新します。調号がない場合は補いません。Coreの演奏ノートは変わりません。その後の音名編集では記譜上の音名と調号を指定します。すべて0にすると実音表記に戻ります。音名指定ではダブルシャープとダブルフラットも使えます。調号がシャープまたはフラット7個を超える場合や三重以上の変化記号が必要な場合は拒否します。

単体C ABIプレビューのostf_hpss_v1はモノラルかステレオのPCMをオフラインで2成分に分けます。Windows x64のC試験で440 Hzと8個のインパルスを重ね、再合成の最大誤差は2.98e-8でした。実楽曲の品質、ストリーミング、他環境は未検証です。

Pythonのオフライン例では、16〜48 kHzのモノラルPCM16を±600セントまで移調できます。基本周波数が80〜1000 Hzで安定した50ミリ秒から1秒の区間を指定します。推定が不確かな窓や中央値から15セントを超える変動がある場合は処理を中止します。フレーム数と区間外のPCMは変わりません。付加チャンクの複製、フォルマントの保持、Audio Modelの編集計画の実行には未対応です。 [WAV](../sdk/portable-dsp/README.md#shift-a-steady-note-in-a-wav)

Pythonのオフライン解析例では、PCM WAVの指定チャンネルに区間を設けて音程の推移を推定します。推定できなかった区間を残し、隣接区間を元のフレーム範囲付きのMIDIノート候補にまとめます。TypeScript、JavaScript、C ABIでの同等機能は未実装です。 [WAVのピッチ推移を調べる例](../sdk/portable-dsp/README.md#estimate-a-pitch-contour-from-a-pcm-wav)

Pythonの位置合わせ例は、テンポマップとWAVの開始位置からノート候補の正確なSource Tickを求めます。グリッドへの丸めを指定すると、時刻の誤差と長さがゼロになる候補を示します。CLIは公開済みのPython 1.0.0のwheelで検証しました。 [WAVノート候補の位置合わせの例](../sdk/portable-dsp/README.md#align-wav-note-candidates-to-the-score)

Pythonの実行例では、確認済みのWAVノート候補を有効で空のメロディークリップに保存します。スコアと解析を照合し、ノート配列の外側のバイトを保持します。衝突や長さがゼロになる候補は拒否します。公開済みのPython 1.0.0のwheelで検証しました。 [WAVからCoreの保存候補を作る例](../sdk/portable-dsp/README.md#stage-wav-note-candidates-in-an-empty-clip)

JavaScriptとPythonの参照例は、WAVのノート候補をCoreに位置合わせした確認結果を相互に読み込み、同じCoreバイトを出力します。公開済みSDK 1.0.0を使い、Windowsで小数テンポ、確認結果の有効性、丸めで長さがゼロになる候補の拒否を検証しました。 [JavaScriptのWAVからCoreへの実行例](../sdk/portable-dsp/README.md#stage-wav-note-candidates-in-javascript)

CoreのSource Tick APIは、開始Tickとサンプルレートを指定すると、昇順の音声フレーム位置をSource Tickの既約分数に変換します。TypeScript、JavaScript、Pythonはスコアのテンポマップを使います。WAVのノート候補の実行例もこの公開APIを利用します。 [音声フレームをSource Tickに変換する例](../sdk/portable-dsp/README.md#align-wav-note-candidates-to-the-score)

Coreのノート配置APIは、確認済みのCore 6.0スコアにある、有効で空のメロディークリップへ、開始時刻が昇順で重ならない最大64音を追加します。トラックとクリップのID、原本のSHA-256、整数Source Tickの境界とノートIDを呼び出し側が指定します。対象のノート配列の外側は原本のバイトを保持し、同じトラック上の既存ノートとの重なりを拒否します。 [WAVからCoreへの実行例](../sdk/portable-dsp/README.md#stage-wav-note-candidates-in-an-empty-clip)

製品非依存の導入試験で、能力照会の所見、オフラインDSPの出力バイト、独立したToolsホストの境界を照合します。 [SDKの導入と受入試験](SDK_ADOPTION.md)

参照受入試験で各試験の結果、実行環境、成果物のダイジェストを保存します。ネイティブの能力確認には対応するローカルバイナリーが必要です。 [参照受入試験の検証表](SDK_ADOPTION.md#run-and-share-the-reference-acceptance-matrix)

Windows用のCLAPゲインの例では、保存済み状態の再生時に校正済みのコールバック資源計測を追加できます。ゲインの出力PCMは個別に検証し、ブロッキング待機と実機での処理は未検証です。 [復元したゲインの再生](SDK_ADOPTION.md#verify-the-restored-gain-during-playback)

Tools起動チェッカーは、ホストの操作ログをCoreとOSTFPのプレビュー、保存、再読込、Undoの成果物と照合できます。 [独立ホストの操作ログ監査](SDK_ADOPTION.md#match-an-independent-host-transaction-log)

ドラフトのOSTFP編集受入試験は、参照ストレージ、ローカルのフレーム化通信Tool、PythonとJavaScriptのSDKを使って両方の保存経路を検証します。保存したスコアと素材のバイト列を照合し、古いProfileや改訂を拒否します。 [OSTFP編集の参照試験](SDK_ADOPTION.md#hand-off-a-draft-tool-reference-in-ostfp)

配布ワークフローはLinux、macOS、Windowsで移植可能な試験結果を記録して比較する構成です。 [OS間の比較](SDK_ADOPTION.md#compare-portable-captures-across-operating-systems)

任意のWindows音声出力試験は、イベント駆動の共有モードで、準備済みのゲイン、フィルター、ディレイのサンプルを期待値と照合し、無音送信時の観測値を記録します。 [Windows音声出力の観測](SDK_ADOPTION.md#observe-a-windows-audio-endpoint)

任意のWindows音声出力試験では、独立したモノ検出信号、ステレオを連動させた減衰、検出サンプルの保持も無音送信前に照合します。

独立CLAP検証の証拠をサイドチェイン再現で使ったモジュールに結び付け、参照OSTFPとPCMの証拠と一緒に保存できます。 [独立したCLAP検証](SDK_ADOPTION.md#retain-independent-clap-validation-with-sidechain-replay)

サイドチェインの配布検証例は、検証済みの主入力・検出入力WAVを書き出し、別のホストが書き出したステレオWAVをサンプル単位で照合できます。 [DAWのWAV書き出し照合](SDK_ADOPTION.md#check-sidechain-wav-exports-from-another-host)

別のOSTFPサンプルでは3形式が1つの検出素材を共有します。ゲインを編集したとき、対象外の経路と保存済みのデバイス状態が保持されることを検証します。レポートでは、新しく取得したネイティブの出力と参照計算の結果を分けて記録します。 [3形式のサイドチェイン受入試験](SDK_ADOPTION.md#share-one-detector-between-clap-vst3-and-au)

必須プリセットの受入素材には、異なる二つのWindows x64ホストのマスター収録と、第二ホストの独立したオフライン書き出しを収めています。コールバックのリプレイでは、復旧、取り消し、別プロセスでの再オープン、実際の有効化イベント、意図的な遅延適用を復旧済み音声に照合します。第二ホストがOSTFPの直接読み込みを拒否した結果も収録しています。ネイティブの直接インポート、物理出力、コールバックの資源使用は引き続き検証対象です。 [復旧したプリセットの再生受入](SDK_ADOPTION.md#check-recovered-preset-playback-at-the-host-master)

音源引き継ぎ例は、束縛済みのネイティブ状態と任意の外部プリセットをダイジェストで照合し、音源の利用不可と状態の読み込み拒否を個別に報告します。 [音源引き継ぎの受入試験](SDK_ADOPTION.md#transfer-instrument-state-between-hosts)

参照受信側はBankとProgramの指定をダイジェストで固定されたローカル状態へ割り当て、割り当ての欠落や曖昧さを試聴前に報告します。 [MIDI音色割り当ての受入試験](SDK_ADOPTION.md#resolve-a-midi-patch-in-the-receiving-host)

Instrument Preset Map草案ではSDK 1.0を使い、Pythonで事前検査、JavaScriptで結果の照合を行います。固定VisitのProgram Changeと受け側の2種類の束縛を再現できます。Windows x64のCLAPとFluidSynthの参照試験では、改めて検査してから保存状態を適用するか、認可済み音源のプリセットを選択します。実DAWとの連携は別の能力です。 [音色の割り当て草案](SDK_ADOPTION.md#instrument-preset-map-draft-v1)

ネイティブの受入例では、既存のABI 1プロセッサーを使い、2種類のレートでシーク時の状態再現とリセット、遅延を揃えたバイパス、末尾の残響を検証します。 [シークの受入試験](SDK_ADOPTION.md#seek-latency-matched-bypass-and-tail)

TypeScriptとPythonの開発版に、OSTFPを開く前のバージョン1の事前判定を追加しました。原本バイトを取得できたかと版に応じた検証の成否を分け、保存済み音声の試聴、オフラインレンダー、ホストでのリアルタイム実行に必要な追加検証を示します。 [OSTFPを開く前の事前判定](SDK_ADOPTION.md#ostfp-opening-preflight)

両言語のエディション検査・検証・事前確認では、ホストが許可した外部素材を任意で渡せる。必須素材は宣言済みSHA-256で照合する。SDKは元のバイト列とZIP内の束縛を維持する。ホストでのアクセス、素材の使用、レンダーは個別に検証する。 [外部素材の入力](SDK_ADOPTION.md#open-a-project-with-authorized-external-bytes)

ホストはOSTFP確認時に記録したSHA-256を、JavaScriptではexpectedArchiveSha256、Pythonではexpected_archive_sha256で渡せます。SDKはZIPを解析したり提供素材を調べたりする前に、取り込んだ原本のハッシュを照合します。差し替えがあれば実際の原本識別情報を保持し、/originalIdentity/sha256にSDK.STALE_ARTIFACTを返します。ホストが新しい原本を確認するまで、開封は拒否されます。

JavaScriptとPythonの参照ホストは、許可されたローカルファイルを受け取った後に、同じアーカイブを再判定できます。両方とも指定された原本を照合し、操作ごとの最新の判定を返します。 [素材の復旧と再判定](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

<a id="2026-12-18-independent-distributions"></a>
## 2026-12-18 独立配布

[公開チェックリスト](../../../releases/APPROVAL.txt) · FEATURES.tsv · Keys 0.24.0 · Windows x64 MSVC · 48000 samples · energy 113.58265251 · 2/2 ZIP.

<a id="sdk-1-0-stability-scope"></a>

<a id="sdk-10-proposed-stable-operations"></a>
## SDK 1.0の安定化候補

各行は、安定化候補として検証した入力と動作を示します。リンクから対応する公開APIのリファレンスを開けます。TypeScriptの入口はJavaScriptでも使えます。

| 操作ID | 対象の入力と動作 | タイトル / JavaScript | Python |
| --- | --- | --- | --- |
| `project-byte-preservation` | Core 5.4.0・6.0.0またはOSTFP 1.4・2.0を指定した上限内で開き、原本バイトを保持します。単体スコアは対応する版のManifestとともにパッケージ化できます。 | [openProject](../sdk/reference/typescript/archive.md#openproject) · [packageScore](../sdk/reference/typescript/archive.md#packagescore) | [open_project](../sdk/reference/python/archive.md#open_project) · [package_score](../sdk/reference/python/archive.md#package_score) |
| `bounded-lite-conversion` | Lite 1.0.0を展開し、対応範囲のCoreやOSTFPをLiteへ変換します。結果APIは完全変換、一部変換、拒否と、該当する情報損失を返します。 | [convertLiteToCore](../sdk/reference/typescript/migrate.md#convertlitetocore) · [convertCoreToLiteResult](../sdk/reference/typescript/migrate.md#convertcoretoliteresult) · [convertOstfpToLiteResult](../sdk/reference/typescript/migrate.md#convertostfptoliteresult) | [convert_lite_to_core](../sdk/reference/python/migrate.md#convert_lite_to_core) · [convert_core_to_lite_result](../sdk/reference/python/migrate.md#convert_core_to_lite_result) · [convert_ostfp_to_lite_result](../sdk/reference/python/migrate.md#convert_ostfp_to_lite_result) |
| `core-resource-migration` | 呼び出し側が参照素材の全バイトを渡して、単体Core 5.4.0を6.0.0へ移行します。保存済みURIを保持します。 | [migrateCoreWithSuppliedResources](../sdk/reference/typescript/migrate.md#migratecorewithsuppliedresources) | [migrate_core_with_supplied_resources](../sdk/reference/python/migrate.md#migrate_core_with_supplied_resources) |
| `musicxml-opening-tempo` | 非圧縮MusicXML 4.0の冒頭テンポを、既存の単体Core 6.0.0に取り込む前に確認し、変更候補を作ります。 | [previewMusicXmlInitialTempo](../sdk/reference/typescript/migrate.md#previewmusicxmlinitialtempo) · [stageMusicXmlInitialTempo](../sdk/reference/typescript/migrate.md#stagemusicxmlinitialtempo) | [preview_musicxml_initial_tempo](../sdk/reference/python/migrate.md#preview_musicxml_initial_tempo) · [stage_musicxml_initial_tempo](../sdk/reference/python/migrate.md#stage_musicxml_initial_tempo) |
| `musicxml-repeat` | 対応する有限反復を、明示した小節対応を使ってCore 6.0.0またはOSTFP 2.0へ取り込む前に確認し、変更候補を作ります。 | [previewMusicXmlRepeat](../sdk/reference/typescript/migrate.md#previewmusicxmlrepeat) · [stageMusicXmlRepeat](../sdk/reference/typescript/migrate.md#stagemusicxmlrepeat) · [previewMusicXmlOstfpRepeat](../sdk/reference/typescript/migrate.md#previewmusicxmlostfprepeat) · [stageMusicXmlOstfpRepeat](../sdk/reference/typescript/migrate.md#stagemusicxmlostfprepeat) | [preview_musicxml_repeat](../sdk/reference/python/migrate.md#preview_musicxml_repeat) · [stage_musicxml_repeat](../sdk/reference/python/migrate.md#stage_musicxml_repeat) · [preview_musicxml_ostfp_repeat](../sdk/reference/python/migrate.md#preview_musicxml_ostfp_repeat) · [stage_musicxml_ostfp_repeat](../sdk/reference/python/migrate.md#stage_musicxml_ostfp_repeat) |
| `ostfp-diagnostics` | 呼び出し側が指定した上限内で、対応するOSTFPの構造と参照を検査します。定義済みの診断コードと位置を返します。 | [validateOstfp](../sdk/reference/typescript/archive.md#validateostfp) · [validateEditionOstfp](../sdk/reference/typescript/archive.md#validateeditionostfp) | [validate_ostfp](../sdk/reference/python/archive.md#validate_ostfp) · [validate_edition_ostfp](../sdk/reference/python/archive.md#validate_edition_ostfp) |
| `serial-dsp-hard-clip` | 明示したPCM入力に対して、ハードクリップを含む対応範囲の独立した直列DSPグラフをレンダーします。 | [renderPortableDspSerial](../sdk/reference/typescript/audio.md#renderportabledspserial) | [render_portable_dsp_serial](../sdk/reference/python/audio.md#render_portable_dsp_serial) |
| `wave-pcm-comparison` | 明示したしきい値を使い、対応するPCM16・PCM24のRIFF/WAVE録音の比較結果を再計算します。 | [recomputeImplementationObservationPcm](../sdk/reference/typescript/evidence.md#recomputeimplementationobservationpcm) | [recompute_implementation_observation_pcm](../sdk/reference/python/evidence.md#recompute_implementation_observation_pcm) |
| `offline-phrase` | 内蔵のオフライン生成で１小節のフレーズ候補を作り、検証済みのメロディー・ベース・ドラム候補を明示的な呼び出しで採用します。 | [generatePhrase](../sdk/reference/typescript/generation.md#generatephrase) · [materializePhraseCandidate](../sdk/reference/typescript/generation.md#materializephrasecandidate) | [generate_phrase](../sdk/reference/python/generation.md#generate_phrase) · [materialize_phrase_candidate](../sdk/reference/python/generation.md#materialize_phrase_candidate) |

直列DSPの事前診断はPythonとJavaScriptの開発プレビューです。ホストがPCMを読み込む前に、チャンネル数とフレーム上限からオフライン実行の予定を検査します。

開発版では、これらの操作でMusicXML 4.0 Partwiseの任意の標準 `PUBLIC` 宣言を受け付けます。確認と入力ハッシュの計算には、宣言を含むXMLのバイト列を使います。 [MusicXMLの例と入力上限](../examples/sdk/musicxml-playback/README.md).

DAWprojectの参照エクスポーターは公開済みPython SDKを使い、レビュー済みの有限Visitから拍単位のMIDIクリップを引き継ぎます。入力は固定の演奏順を持つスコアのみのOSTFPです。採用試験のオプションで、独立した2つのホストのノートとプロジェクトの時間設定を再照合できます。 [DAWprojectへの引き継ぎ例](../examples/sdk/musicxml-playback/README.md#notation-dawproject-handoff)

公開SDK 0.15.0はWindows・Ubuntu・macOSで、Node.js 22.0.0とPython 3.11.0を使った９操作の検証に合格しました。1.0の候補版では、候補コミットから作った配布物を隔離導入し、同じ操作とランタイムを公開版と照合します。SQLiteストレージには個別の実行条件があります。ネイティブの形式読取、草案段階のToolsとプラグイン連携はプレビューです。Portable DSP C ABIの対応範囲は、環境とライブラリのビルドごとに照合します。 [機械可読の対応範囲](../../../../sdk/SCOPE.json) · [公開時の検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v0.15.0/SDK-0.15.0-verification.json) · [互換性の確認手順](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

TypeScriptとJavaScriptのOSTFP反復API 2件を安定化候補に加えました。候補パッケージで宣言を照合します。最小ランタイムの共通例では、静的ルーティングとネイティブPCM録音の区間を確認し、候補ZIPをPythonと比較します。 [OSTFPサンプル](../examples/sdk/musicxml-playback/README.md#repeat-order-ostfp-stage)

<a id="global-mix-control-development-plan"></a>
## Global Mix Controlの開発計画

既存のParameter Catalogは許可済みの一つのインスタンスを記述する。Project Syncはプロジェクト改訂を、Production Sessionは保存済みのルーティングを扱う。Phase 1では単一改訂のライブスナップショットをホストから受け取る。Python参考実装が許可されたトラック、プラグイン、接続を抽出し、既存カタログを検証する。実ホストは制御処理上でトラック、ルーティング、チェーン順を一度に取得し、同じ認可でカタログを供給する。次にライブ参考アダプターと任意の読み取りRPCを接続し、TypeScript、ネイティブホスト、MCPで照合する。スナップショットのスキーマと能力名は草案段階。

Python参考ホストはローカルのパラメーターパイプで読み取り専用の一覧を提供する。レイアウトと権限内の現在のカタログを、パラメーター編集と同じ直列化された制御経路で取得する。別プロセスの試験ではメモリー内のエフェクトを使う。実DAWからのレイアウト取得と他の接続方式はPhase 1の残作業。

Phase 2ではホストのトラック種別と演奏上の役割で絞り込み、対象インスタンスとカタログ改訂を明示して一括提案を作る。変更前後の値、理由、根拠、対象別診断を含める。プレビューは読み取り専用とする。Apply時にホストが再検証し、全体成功、拒否、部分成功を区別して、復元できなかった対象を報告する。確定した一括操作はホストのUndo一件とする。共通の意味IDを使う場合は型・単位・変換の互換性を確認する。ホストが宣言した役割を優先し、推定は情報源と信頼度を添えて別に保持する。

WindowsのPhase 2参考実装では、OSTFP保存の有無にかかわらず、VST3とCLAPの一括Apply・UndoをJSONパイプとMCPから検証しました。プロセス内の試験では、失われた保存応答をSQLiteから回収しました。接続の試験では、先に保存したアーカイブを維持し、競合で後続の一括操作が両機器を元に戻し、その要求の確定結果が発行されないことを確認しました。ホストは次の保存済み改訂を読み直し、各参照先へProject Syncで同じ改訂を配信できます。

Phase 3ではチェーンの挿入・削除・並べ替え・バイパス・プリセット・状態復元を、パラメーター書き込みから独立した能力として交渉する。対応するホストアダプターでPortable DSPを処理候補にできる。Phase 4ではScore、MIDI、音声、ルーティングから役割の根拠やミックス案を作る。Studioと独立DAWが列挙、ルーティング、処理、承認、再生、Undoを担当する。SDKは交換と検証の共通契約を担う。フィクスチャ内のVST3・CLAP・AUの識別子は、実ホストの機能を示さない。AAXはアダプターの対象外とする。

Phase 3の参考ホストでは、特定の改訂でトラック上の参照可能なエフェクトを照会できます。パイプとMCPは同じ応答スキーマを使い、エフェクトのIDとバイパス状態を順番に返します。チェーン編集が未実装の間、supportedOperationsは空です。

並べ替えプレビューは、指定改訂の参照可能なチェーン全体と変更前後の順序を照合します。権限が不足する場合、順序が古い場合、構成が変わった場合は拒否します。任意で有効にするレイアウトアダプターでApply、読み戻し、復元、Undoを検証しました。ホストがアダプターと権限を提供すると、パイプとMCPで編集操作を利用できます。参考実装はメモリ内のレイアウトで接続単位の確定結果を検証します。チェーンの保存と音声処理は別工程です。

保存用の参考アダプターは、対応付けられた1つのProductionチャンネル内でエフェクトを並べ替え、保存済みの順序を読み直し、Undoで元のアーカイブを正確に復元します。Windowsの試験はVST3とCLAPのネイティブ状態を使い、SQLiteへの保存を確認します。新しい順序での音声処理は今後検証します。

新しいMCPホストは、ライブプロジェクトの公開前に、保存済みのProductionの順序と対応付けられたネイティブ状態を復元できます。セッションの権限、確定結果、Undoは新しい接続に属します。Windowsの試験では再読込後の順序と、新たなApply・Undoを確認しました。

挿入のプレビューでは、トラックの権限で絞り込んだホストのカタログを使います。形式とプラグインIDをカタログ改訂で照合し、チェーン全体の順序をプロジェクト改訂で確認します。パイプとMCPは稼働中の参考アダプターで承認付き挿入とUndoに対応し、確定結果は接続ごとに保持します。Windowsの参考試験では1本のOSTFPチャンネルにCLAPとVST3を保存します。新しいMCPホストはローカルで許可した識別子を使って順序とゲインを復元します。元のセッションのUndoでパッケージを完全に復元します。汎用的なプラグインの復元と独立DAWの検証は今後の範囲です。

Windowsの保存済み挿入の再現試験では、別のMCPクライアントから挿入とUndoそれぞれの保存直前・直後にキャンセルします。保存前はプロジェクトとパッケージの改訂が維持され、保存後は元の接続から確定結果を回収できます。SQLiteのDELETEとWALで実行します。

Windowsの参考試験では、公開されたチェーン順に4個のFloat32サンプルを処理します。VST3の出力は、挿入したCLAPの左右のチャンネルに入ります。挿入前、保存後、新しいMCPホストでの再読込後、Undo後のサンプルを比較します。検証範囲はモノ入力とステレオ出力のゲインチェーン1本です。

Pythonの参考ホストとパイプ・MCPアダプターは、1本のProductionチャンネルの現在の改訂に対してネイティブエフェクトの削除をプレビューできます。オートメーションとサイドチェーンの参照を報告します。削除を適用すると、参照のないスロットが外れ、稼働中の一覧とProject Syncが更新されます。操作元の接続でUndoすると同じインスタンスと元のパッケージが戻ります。パイプとMCPでは同じ要求ID・提案またはUndoの改訂に元の確定結果を返します。独立DAWでの検証は今後の範囲です。

試聴クライアントはWAVの保存や別の測定ツールを実行せずにMCPから測定値を取得できる。ローパスと保存済みゲインはどちらもフレーム区間を指定できる。

保存済みゲインレーンの試聴は、カットオフ計画と同じ方法でMCPプレビューとWAV書き出しを照合する。試聴クライアントは保存済みゲイン計画とピーク・RMSの測定値を返す。

生成フレーズの試聴クライアントはローパスのプレビュー対応を確認し、試聴WAV、フレームに変換したカットオフ計画、実際のフレーム範囲を照合して書き出す。

SDKの配布ジョブはローパスの入力WAV、カットオフ計画、照合レポートを再現用に保存する。独立ビルドのLinuxライブラリで3環境のPCMを再処理し、出力と測定値を照合する。

ローパス区間の照合例はWAVからプレビューの測定値を再計算し、選択範囲のPCMを別の全体レンダーと比較する。全体レンダーには別ビルドのC ABIライブラリを指定できる。

ローパスとゲインのプレビューは、24ビットの有効データを持つ32ビット容器を結果に明記する。Windowsで両入力形式の測定値と3バイトPCM24の出力を照合し、範囲より後にある不正なパディングを拒否した。

ローパス計画の書き出し時に、プレビューのWAV、正規化したカットオフ計画、実際のフレーム範囲を照合できる。WindowsでCLIとローカルMCPの出力の一致と、照合付き書き出しの途中でWAVを変更したときの出力の破棄を確認した。

ローパスのカットオフ計画はWAVを書き出さずに、指定した入力フレーム範囲や区間のピーク・RMSをチャンネル別に測れる。WindowsでCLIとローカルMCPの結果が入力・出力のPCM16と一致した。

WAVのローパス計画は入力フレーム範囲を指定して書き出せる。フィルター状態とカットオフ変更は元の時間軸に従う。Windowsでは全体をレンダーして切り出したPCMと一致した。

ゲイン抜粋の検証ではマニフェストのハッシュ、PCMの切り出し、測定値を確認し、保存した計画を独立して再処理できる。配布比較はLinux・macOS・Windowsの記録を独立ビルドのLinuxライブラリで検証する。

配布試験は、保存済みOSTFPのゲイン抜粋を独立して再現できるように、出力した計画、WAV、測定プレビュー、レンダー結果、各ファイルのSHA-256をアーカイブに残す。

ゲインプレビューで、書き出しに使うWAV、ゲイン計画、フレーム範囲を照合できる。レンダーは識別情報を照合し、確定前にファイルをもう一度確認する。Windowsで入力の差し替えの拒否と一時出力の破棄を確認した。

保存済みOSTFPのゲインオートメーションを268フレームの計画に出力し、独立したWAV MCPアダプターに渡す。Windowsでテンポ変更をまたぐ抜粋と3区間のピーク・RMSを、全体のPCM24レンダーに照合した。

ゲインプランのWAVレンダーは、前のフレームから続くゲイン状態を保って入力上の範囲を書き出せる。クリップ判定は書き出すフレームに適用する。WindowsではPCM24区間が全体レンダーと一致し、選択範囲より後に破損のある入力を拒否した。

ゲインプレビューでは入力WAV上のフレーム範囲を指定でき、範囲の手前から続くランプの状態を反映する。Windowsでランプ途中からのPCM24プレビューが出力WAVと一致し、範囲外の指定は拒否された。

曲線のチェックサムを必須にしたサイドチェイン横断比較が、GitHub Actionsの実行48075718493でLinux・macOS・Windowsすべてに対して通過した。取得した記録を独立ビルドのWindows C ABIで再処理し、87件すべてがホスト側の比較結果と一致した。 [GitHub Actionsの比較結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48075718493/job/147527494471)

ゲインプランの書き出しでは、PCM量子化時に範囲外となるサンプルを拒否できる。オプションを指定するとWAV確定前に中止する。WindowsでPCM16・PCM24の途中クリップと、範囲内のフルスケールサンプルの正常な書き出しを確認した。

ゲインプレビューは、丸めた出力が符号付きPCMの範囲外にあり、上下限へ収められたサンプルを数えられる。ファイル全体と指定区間の件数をチャンネル別に返す。WindowsでPCM16・PCM24のフルスケールと実際のクリップを確認した。

ゲインプランのプレビューはファイル全体の値とともに、最大256件の連続するフレーム区間の値を返せる。WindowsでPCM16・PCM24の区間を測定し、最後の短い区間も実際に書き出したサンプルと照合した。

ゲインプランのプレビューは、ファイルを作らずネイティブ処理を実行する。各チャンネルのピークとRMSにはWAV書き出しのPCM丸めとクリッピングが反映される。WindowsでPCM16とPCM24の出力サンプルと一致することを確認した。

ゲインプランの事前検査は、PCMを読み、入力のフレーム数にイベントが収まるかを確認し、最後のイベントの終了境界を返す。WindowsのCLIとMCPで結果が一致し、末尾を越えるランプを拒否した。

単体WAVのMCPアダプターは、ゲインスムーザーが利用できる場合にフレーム単位のゲイン変更とランプを提供する。WindowsでCLIとMCPの出力が一致し、フレーム数やスケジュールが不正な場合は拒否された。

配布試験では、ビット深度、検出信号の切り替え、検出ゲインの内訳を含め、すべての曲線付き測定レポートに曲線のチェックサムを必須とする。既定の比較はチェックサムを持たない旧レポートにも対応する。

新しい曲線付きサイドチェイン測定では、順序を保持した曲線計画のSHA-256を記録する。曲線だけを変更すると検証で拒否する。旧レポートも保存したWAVを使って照合・再レンダーできる。

新しいサイドチェーンCIの計測には、実際に使用したライブラリとWAV検査ツールが含まれる。複数OSの比較で各バイナリを計測元の記録と照合し、別途ビルドしたローカルC ABIライブラリでWAVを再レンダーする。

サイドチェイン測定クライアントは、固定設定と曲線付きの両方で元のWAVの識別情報をレンダーへ渡す。WindowsのMCP試験では、レンダー前に検出WAVを差し替えると出力が確定されなかった。

固定サイドチェインの事前検査は、両方のPCMとサンプルレート・フレーム数の一致を検査し、レンダーせずに入力WAVの識別情報を返す。WindowsでCLIとMCPの結果が一致し、返された識別情報をレンダーに渡せることを確認した。

固定設定と曲線付きのサイドチェインレンダーで、記録済み入力WAVの識別情報を照合できる。固定設定はプログラムと検出の情報を受け取り、曲線付きでは曲線のチェックサムも必要。WindowsでCLIとMCPが一致し、LinuxとWindowsで採取した58件を再現した。

サイドチェイン曲線の再レンダーでは、記録済みのプログラムWAVと検出WAVの識別情報をレンダーに渡し、保存済みレポートから曲線の識別情報を計算する。照合後に入力が変わった場合は拒否する。LinuxとWindowsの採取記録を独立ビルドで再レンダーした結果、Windowsで58件すべてが一致した。

Windowsのネイティブ参照試験では、同じVST3製品の2インスタンスを保存済みProductionの同一チャンネルに置きます。OSTFP 8個の実行時検証とオフライン照合が通過しました。試験記録上で再読込後も一貫して紐付けを入れ替えているケースを、オフラインで拒否しました。

同一製品のAUv3を2台使うネイティブジョブでも、デバイスごとの状態を検証するために8個のOSTFPを書き出します。ローカル試験では、同じチャンネルに置いた2台の製品IDが同じ場合でも、インスタンスとデバイスの紐付けの入れ替えを検出しました。

macOSのAUv3／CLAP混在ジョブは8個のOSTFPを書き出し、実行時とLinuxのオフライン検証でデバイス別のネイティブ状態を照合する設定です。実行結果はCIに記録されます。

ネイティブチェックポイント検査は、2台の保存済みデバイスのうち各Applyの対象だけが状態のバイト列を変えることを検証できます。WindowsのVST3・CLAPでは、中間のOSTFPを2個書き出したSQLite試験とオフライン照合が通過しました。

外部チェックポイント検査では、内部保存形式の詳細に依存せず、書き出した6個のOSTFPを保持し、バイト列とデバイスの紐付けをオフラインで検証できます。WindowsのVST3・CLAPのSQLite試験が通過し、書き出しの欠落と別段階で保存した有効なOSTFPへの差し替えを検出しました。

保存アーカイブとデバイスの紐付けの両方を必須にすると、外部チェッカーは直接保存されたOSTFPを独立して開きます。保存済みProductionのチャンネルで両デバイスを解決し、製品IDと紐付いたプラグイン状態を検証します。WindowsのVST3・CLAPで直接保存の再現試験が通過しました。

外部チェックポイント検査は実行中のホストと試験記録の両方でカタログ応答を検証します。実行中に不正な応答を受け取ると、次の要求を送る前に試験を停止します。WindowsのVST3・CLAPで実行試験とオフライン照合が通過しました。

ネイティブチェックポイント検査は、同じ未変更のOSTFPで提案を再試行する前に、2台の保存済みゲインのカタログと新しいプロジェクトIDを照合します。WindowsのVST3・CLAPの実行試験とオフライン照合が通過しました。

チェックポイント検査は再読込後とUndo後の再読込で、確定結果の照会や次の編集を送る前に、2台の保存済みゲインのカタログを確認します。WindowsのVST3・CLAP参照でOSTFPの実行試験と試験記録のオフライン照合が通過しました。

OSTF Toolsのチェックポイント検査は、新しいホストプロセスで最初の編集を送る前に2台の開始時のパラメーターカタログを照合します。WindowsのVST3・CLAP参照ホストでOSTFP保存とオフライン照合を確認しました。独立DAWでの実行は未検証です。

Windowsの単体試験では、CLIでトリムしたPCM24 WAVをMCPのDC補正、ゲイン、計測に順に渡します。独立クライアントは公開された入出力スキーマを検証し、返されたファイル名を引き継ぎ、処理後のピーク・RMS・オフセットを別途作成したサンプルと照合します。 [単体WAVツール](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)

PythonとJavaScriptの即時編集参照ホストは共通の出力スキーマを使います。Windowsでは、独立したPythonクライアントが編集可能なデバイスと読み取り専用デバイスについて、Nodeホストの宣言と実際の応答を照合しました。macOS CIでは、保存に対応する実AUv3のMCPクライアントを5種類の即時編集応答スキーマで検証しました。 [カタログと編集の応答](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md)

参照パイプとMCPはインスタンス一覧の応答スキーマを公開します。一覧には参照できるインスタンスのID、ネイティブ形式、プラグインIDが入ります。空の一覧も正常な応答です。外部チェッカーは、このスキーマを公開しない旧ホストにも対応します。

参照試験のクライアントは、編集を要求する前に各カタログのインスタンスID、ネイティブ形式、プラグインIDが一覧と一致することを確認します。2台を使う試験では、開始時の両カタログのプロジェクトと改訂番号も照合します。

参照パイプと任意のMCPアダプターは、許可範囲のパラメーターカタログ、即時Preview、Apply、確定結果の照会、Undoの出力スキーマを公開します。Windowsの独立クライアントは、読み取り専用や利用不可のインスタンスを含む実VST3・CLAPの応答と、両方のSQLiteジャーナル方式でのOSTFP保存結果を検証しました。macOS CIはAUv3のカタログ照会を確認しました。複数フィールドにまたがる制約は引き続きSDKパーサーが検証します。 [応答スキーマの照会](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md)

インストール済みSDKの固定Distributed Session 0.7チェックポイント試験は、SQLite保存応答の消失からの復旧も扱います。同等のJSONの再送では元の結果を返し、同じイベントIDで割り当て内容が変わると拒否します。2つのプロセスが同じ保存改訂に対して異なる有効なチェックポイントを保存し、確定した側のバイト列だけが残ることを確認しました。macOS CIで生成したnpmとwheelを検証してWindowsにオフラインでインストールしました。両SDKとも元のチェックポイントの識別情報と一致し、完全再送、引き継ぎ、保存競合、応答消失、ライフサイクルの通知が順不同で届く試験を通過しました。 [保存結果の復旧](../../../guides/ja/sessions.md#session-save-recovery) · [macOSの候補パッケージ](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47623951466/artifacts/15976218749)

WindowsのMinGWでビルドする任意のCLAPモジュールは、コンパイラーのランタイムを静的にリンクします。ゲイン、リミッター、単音・8音の音源、および試験用プラグイン3種が、Windowsのシステムディレクトリーだけを `PATH` に設定してclap-validator 0.4.1を通過しました。 [ビルドと配布](../sdk/portable-dsp/README.md#build-the-optional-clap-gain-effect)

WindowsのMinGW参照ホストもコンパイラーのランタイムを静的にリンクします。実行ファイルの検索パスをWindows標準ディレクトリだけに限定して、4件のホスト試験を実行しました。

同一プロセスのOSTF Tools参照ホストは、実プラグインの状態取得後にローカルクライアントの権限を再確認します。WindowsのVST3・CLAP試験では、カタログ取得、Preview、Apply、確定結果の照会、Undoの途中で切断した場合を検証します。Project Syncへの通知待ちでも、許可済みの同一要求を再送すると確定結果と通知待ちの状態を取得できます。新しい書き込みと確認済みのUndoは通知完了を待ちます。独立DAW接続と外部搬送は未検証です。 [実プラグインでの再現](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

4言語の閲覧版は、模擬パラメーター編集の最初の例から、Windowsの実VST3・CLAPでの再現手順へ案内します。カタログの変更で古くなった提案、呼び出し元ごとの確定結果、Project Syncの通知復旧を扱います。 [共通クライアントの手順](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

独立Portable DSPのWAV検査とフレームを揃えた比較は、モノラルまたはステレオのパック形式PCM24 RIFF WAVEにも対応します。WindowsのCLIとMCPで、符号付きサンプルの復号、正規化した範囲と窓ごとの計測、PCM16とPCM24の比較を確認しました。PCM16の端点カウントにはPCM16入力が必要です。 [WAV検査](../sdk/portable-dsp/README.md#measure-peak-and-rms-in-a-wav-file)

単体WAVのゲイン処理には、丸めと飽和の前に共通のPortable DSP Float32処理を適用します。パック形式PCM24と、32ビットコンテナに24有効ビットを格納し下位のパディングがゼロのWAVE_FORMAT_EXTENSIBLEに対応し、どちらもパック形式PCM24を出力します。WindowsのCLIとMCPで、ビット幅の情報、等倍ゲイン、中間値の丸め、クリップ、ブロック境界を検証しました。 [WAVゲイン](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)

単体のピーク正規化はパック形式PCM24と32ビットコンテナ内の24有効ビットを入力でき、パック形式PCM24を書き出します。WindowsのCLIとMCPで目標と実測のピークを照合し、PCM16の1段分より小さいPCM24の2段分のピークも検証しました。CLIでは正負で異なる端点、無音、空のWAV、後続のステレオブロックのピークも確認しました。 [WAV正規化](../sdk/portable-dsp/README.md#normalize-a-wav-to-a-target-peak)

単体のフェードはパック形式PCM24と32ビットコンテナ内の24有効ビットに対応し、同じフェードの設定でパック形式PCM24を書き出します。WindowsのCLIではフェードの両端点と、ブロック境界をまたぐステレオの全サンプルを照合します。MCPでは報告されたピークと入力コンテナのビット幅を検証します。 [WAVフェード](../sdk/portable-dsp/README.md#fade-the-beginning-and-end-of-a-wav)

単体の先頭・末尾トリムはパック形式PCM24と32ビットコンテナ内の24有効ビットに対応します。いずれもパック形式PCM24を書き出し、元の開始位置とフレーム数を報告します。WindowsのCLIで厳密なしきい値比較と範囲内の静かなフレームの保持を確認し、MCPではトリムからフェードへつないだときのパック形式出力を検証します。 [WAVトリム](../sdk/portable-dsp/README.md#trim-quiet-audio-from-the-ends-of-a-wav)

単体のダウンミックスとチャンネル選択は、ステレオのパック形式PCM24または32ビットコンテナ内の24有効ビットを読み、モノラルのパック形式PCM24を書き出します。WindowsのCLIでは、ダウンミックス時の正負の中間値、選択チャンネルの値の完全一致、端点、ブロック境界、空音声を照合します。MCPではモノラルサンプル、ピークと入力コンテナのビット幅を検証します。 [WAVダウンミックス](../sdk/portable-dsp/README.md#convert-a-stereo-wav-to-mono) · [チャンネル選択](../sdk/portable-dsp/README.md#export-one-channel-of-a-stereo-wav)

単体の極性反転はパック形式PCM24または32ビットコンテナ内の24有効ビットを読み、全チャンネルまたはステレオの片側に適用してパック形式PCM24を書き出します。WindowsのCLIでは最小値の飽和、飽和しないサンプルの可逆性、左右どちらかに不正なパディングがある場合の拒否を確認しました。MCPでは右チャンネルを反転してダウンミックスした後に残る1段分を検証しました。 [WAVの極性反転](../sdk/portable-dsp/README.md#invert-the-polarity-of-a-wav)

単体のDCオフセット除去はパック形式PCM24または32ビットコンテナ内の24有効ビットを読み、丸めとクリップの前に各チャンネルの正確な平均値を引き、パック形式PCM24を書き出します。WindowsのCLIでは両端点、中間値の丸め、複数ブロックにまたがるステレオを検証しました。MCPでは入力のオフセットを確認し、補正済みWAVを独立の検査処理で測定しました。 [DCオフセット除去](../sdk/portable-dsp/README.md#center-a-wav-around-zero)

単体WAVツールはWAVE_FORMAT_EXTENSIBLEで対応するチャンネルマスクをチャンネル数ごとにCLIとMCPの入力情報に示します。

独立WAV CLIとMCPは、拡張形式の整数PCMの有効ビット数を格納幅ごとに示します。格納幅と有効ビット数はそれぞれ16と16、24と24、32と24です。

WAV書き出しの記述子は、CLI、ローカルJSONツール、MCPで出力の形式タグ、エンコードの対応、チャンネル数の候補を公開します。

C ABIを使うWAVファイル用エフェクトはCLIとMCPで出力の形式タグとエンコードの対応を公開し、Python 3.12以降では拡張形式の有効ビット数を示します。

サイン波の単音、ディレイセンド、複数音のWAV記述子は、従来のPCMの形式タグと指定ビット幅に対応するエンコードを公開します。

ステレオ結合と連結は、2つの入力で一致させる項目をCLI、ローカルJSONツール、MCPで公開します。

ローカル WAV アダプターの `compare` と `describe-comparison` で、位置をそろえたピークとRMSの比較と、対応機能の確認を行える。入出力にはローカルJSONと同じ契約を使う。

独立した比較CLIは、ネイティブツールが示す窓数上限に合わせて長い範囲を分割し、絶対フレーム位置を保って結合する。範囲全体のRMSはネイティブツールが指定範囲を通しで測定する。

分割比較CLIは、範囲全体の計測後と各分割区間の計測後に、両方の入力のファイル識別子・サイズ・時刻情報を照合する。変更を検出すると `input_changed` を返す。

独立WAVの比較CLIは、窓を作らないネイティブ計測を使い、範囲内のチャンネル別ピーク差とRMS差を結果バージョン付きで取得できる。

独立WAVの範囲サマリーを、ローカルJSONと読み取り専用のMCPツールから利用できる。両方ともCLIと同じ結果バージョンと比較結果を返す。

プラナー比較クライアントのサマリーモードは、解析サーバーが範囲サマリーを公開していればそれを呼び出す。従来の解析サーバーでは1つの窓として計測する。どちらも計測した出力ピークを書き出し結果と照合する。

単体WAVツールは、有効ビット数とコンテナ幅が一致し、チャンネルマスクがフロント中央のモノラルまたはフロント左・右のステレオを示す場合に、WAVE_FORMAT_EXTENSIBLEのPCM16とパック形式PCM24も読み取れます。WindowsのCLIは両方のビット幅と配置を検証し、MCPは拡張形式のモノラルPCM24を処理しました。WAV書き出しは通常のPCMヘッダーを使います。 [WAVの入力形式](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)

単体の検査と区間抽出は、拡張PCMの32ビットコンテナ内の24有効ビットにも対応します。抽出は有効なサンプルをパック形式PCM24で保持します。WindowsのCLIとMCPではメタデータ、正負の端点、範囲、バイト一致を照合しました。CLIは下位バイトがゼロでない入力を拒否し、中断時の出力を削除します。 [PCM24の取り込み](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)

Ubuntu 24.04でも、3ea4320cの独立ソース配布からCLIとMCPのWAV試験が通過しました。パック形式PCM24と32ビットコンテナ内のPCM24を含みます。 [Ubuntu単体ジョブ](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47543538585/job/145746952747)

単体WAVの区間抽出は、選択したフレーム範囲のパック形式PCM24のサンプルバイト列と元の形式を保持します。WindowsのCLIでは、奇数バイトのモノラルデータのパディング、空区間、複数のコピー用ブロックをまたぐステレオ区間を検証しました。MCP応答はスキーマに適合し、書き出したWAVはCLIとバイト単位で一致しました。 [WAVの区間抽出](../sdk/portable-dsp/README.md#extract-a-pcm-frame-range-to-a-new-wav)

単体の逆順処理はパック形式PCM24または32ビットコンテナ内の24有効ビットのフレーム順を反転し、パック形式PCM24を書き出します。WindowsのCLIではモノラル、空ファイル、複数ブロックのステレオと、出力の仮書き込み後に見つかるパディングエラーを検証しました。CLIとMCPの両方で、2回反転するとパック形式のサンプルが完全に戻ります。 [WAVの逆順処理](../sdk/portable-dsp/README.md#reverse-a-wav-in-time)

単体の無音追加はパック形式PCM24と32ビットコンテナ内の24有効ビットを受け取り、パック形式PCM24を書き出します。WindowsのCLIでは、アラインメント用の1バイトを含めたRIFFサイズの上限を照合しました。CLIとMCPで追加した無音フレーム、入力コンテナのビット幅、再抽出したサンプルが元と完全に一致することを検証しました。 [WAVの無音追加](../sdk/portable-dsp/README.md#add-silence-to-the-ends-of-a-wav)

単体WAVツールは、互換性のあるパック形式PCM24と32ビットコンテナのファイルを組み合わせて連結できます。WindowsのCLIとMCPで、サンプルの順序、各入力のフレーム数、PCM16とPCM24の混在拒否、後半で見つかった不正パディングの拒否、連結位置で元のサンプルを完全に抽出できることを確認しました。 [WAVの連結](../sdk/portable-dsp/README.md#append-one-wav-after-another)

単体のステレオ結合は、パック形式PCM24または32ビットコンテナ内の24有効ビットを持つ互換性のあるモノラル入力を受け取ります。左右でコンテナ幅が異なっても、パック形式PCM24で出力します。WindowsのCLIとMCPでサンプルのインターリーブが正確であることと、パディングありの各入力でコンテナ幅が報告されることを確認しました。CLIでは奇数バイトのモノラル入力、バイトレート上限、フレーム数不一致、PCM16とPCM24の混在拒否も検証しました。 [ステレオ結合](../sdk/portable-dsp/README.md#join-two-mono-wav-files-as-stereo)

独立Portable DSPのWAV検査は、選択範囲と連続する窓について、チャンネルごとのクレストファクターをオプションで報告します。WindowsのCLIとMCPの報告は一致します。無音や空のチャンネルはnullです。 [クレストファクターの計測](../sdk/portable-dsp/README.md#measure-per-channel-crest-factor)

フレームを揃えたPortable DSPのWAV比較では、全範囲と窓ごとに処理前後のクレストファクターとその差を含められます。WindowsのCLIとMCPで、ゲイン処理、クリップ、無音時に差が定義されない場合を検証しました。 [クレストファクターの比較](../sdk/portable-dsp/README.md#compare-crest-factor-before-and-after-processing)


[D4を伸ばしている間のMIDI操作を読む](../../../guides/ja/score.md#midi-messages) · [ノートより先に始まる子音を読む](../../../guides/ja/score.md#phoneme-window) · [選んだ区間のノートと歌詞を読む](../../../guides/ja/score.md#lyric-window)

独立Portable DSPの任意のCLAP正弦波サンプルは、明示的に指定した発音中のMIDIノートの音量表現に対応します。Windowsの参照ホストでは、ほかのノートとの分離、ブロックを一括処理した場合と分割した場合の一致、拒否されたイベントの後も出力と受信側の状態が変わらないことを確認しました。 [CLAPのノート音量](../sdk/portable-dsp/README.md#clap-sine-note-volume)

CLAPのサイン波音源サンプルは、チャンネルとキーで指定した発音中のMIDIノートの相対音程に対応する。Windowsの試験で、チャンネルピッチベンドとの合成、別チャンネルの同じキーへの影響の分離、ノートオン時のリセット、不正な編集を適用せずにブロックを拒否することを確認した。 [CLAPのノート音程](../sdk/portable-dsp/README.md#clap-sine-note-tuning)

別モジュールのCLAPネイティブ音源サンプルは、同時に8音まで鳴らし、重なった音をホストのノートIDで指定する。参考ホストでは、個別の音量と音程、リリースとチョーク、再送した終了通知に元のアドレスが含まれることを確認する。 [CLAPネイティブのノートID](../sdk/portable-dsp/README.md#clap-native-note-id)

CLAPネイティブのサンプルでは、ノートオンと同じフレームの対象に一致する演奏表現から、発音開始時の音程とアタックの音量を決める。参考ホストはノートオンの前後にイベントを送る場合と、そのフレームでブロックを分けた場合の波形を比較し、後続の同じフレームで2音の終了通知を確認する。

CLAP参考ホストは640フレームのネイティブノートイベントを3通りのブロック分割で再生する。両チャンネルの波形を個別にレンダーした5ボイスと照合し、5件の終了通知のアドレスとサンプル位置を確認する。4回目の実行では同時の2件のうち1件を拒否し、その通知だけを遅れて受け取ることを確認する。

CLAPネイティブの参考ホストとインストール済みC ABIのWAVレンダラーが、同じ640フレームの演奏を異なるブロックサイズで処理する。WindowsではPCM16と3バイト格納PCM24で両チャンネルの全サンプルが一致した。LinuxとWindowsのCLAP検証でこの比較を実行する。

比較にはノートの間隔と長さを伸ばした1.408秒の試聴版もある。Windowsでは、最後の音の前後にある無音を含め、CLAPとC ABIの67,584フレームのWAVが両方のPCM形式で一致した。

CLAPの比較機能は、C ABIレンダラーに送るノートプログラムからタイムラインを生成する。音程とゲインのイベントをソースフレーム軸に置き、リリースの余韻とチョークを区別する。LinuxとWindowsのCLAP検証は、再生成した試聴版の図をマニュアルの図と照合する。

試聴版のタイムラインには、CLAPのPCM24 WAVから測ったピークも同じ軸に表示する。比較機能は384フレームごとに両チャンネルを対象とした最大絶対PCM値を保持し、Windowsでは176区間が独立したWAV検査ツールと一致した。

CLAPの試聴版は、既存のC ABIハイパスと独立WAVゲインツールで処理できる。Windowsの例では、2種類のブロックサイズでフィルター出力が一致し、ゲイン0.5のPCM丸めと処理前後の測定区間が合うことを確認した。 [試聴版のエフェクトチェーン](../sdk/portable-dsp/README.md#clap-audition-effects)

OSTFPの比較例は、試聴WAVと同じフィルター・ゲインのグラフを保存します。Windowsでは両SDKのFloat64音声が全バイト一致し、パッケージ検査はいずれも診断なしでした。グラフの出力をPCM24に丸めると、ファイルを介して2段階で処理した結果との差は最大1サンプルコードでした。 [保存した試聴用グラフ](../sdk/portable-dsp/README.md#clap-audition-ostfp)

両SDKは、紐付けられたPCM24 WAVをそれぞれデコードしてからグラフを実行します。中間PCMの改変、PCM16 WAVへの差し替え、Coreリソースの紐付け欠落を検出すると比較を中止します。 [試聴の比較手順](../sdk/portable-dsp/README.md#clap-audition-ostfp)

比較例は保存したグラフの処理結果を `output.wav`へ書き出します。JavaScriptは全PCM24サンプルを自分の処理結果と照合し、単体のWAV検査ツールがピークを確認します。 [試聴用の出力](../sdk/portable-dsp/README.md#clap-audition-ostfp)

保存プロジェクトのプレビューは、紐付けられた元WAVと出力WAVを同じ384フレーム区間で比較します。Windowsで両音声・両チャンネルのピークとRMSを176区間すべてで照合しました。 [保存プロジェクトの音量比較](../sdk/portable-dsp/README.md#clap-audition-ostfp-levels)

任意の8ボイス試験では、各ブロックに宛先を指定した音量イベントを128件入れ、128個の連続ステレオブロックで直接処理とCLAP処理のサンプルが一致することを検証します。資料に示すWindowsの測定時間にはOSのスケジューリングが含まれます。 [高密度ノート音量の計測](../sdk/portable-dsp/README.md#measure-polyphonic-clap-note-volume)

OSTF ToolsのNode.js参照ホストは、模擬バックエンドでパラメーター1項目の編集とUndoを確認します。既存のSDK提案形式を再利用します。ネイティブ接続と保存済みプロジェクトの相互運用は今後の課題です。 [対応範囲と例](../examples/sdk/tools-editing/README.md#try-one-plug-in-parameter-edit)

JavaScriptとPythonの参照ホストは、模擬リバーブ編集の同じ19段階を再生し、要求バイト列と観測結果が一致します。 [共通試験ケース](../../../../examples/sdk/tools-editing/plugin-parameter-vectors.json)

WindowsのVST3試験モジュールは、実コントローラーと音声プロセッサーで公開ゲインパラメーターを検証します。ブロック先頭での書き込みがモノラルFloat32の4サンプルに反映されます。ネイティブ試験とJavaScript・Python参照ホストの試験は別々に実行します。 [ネイティブ試験](../sdk/cpp/README.md#windows-native-module-smoke-test)

Python参照ホストは、JavaScriptとPythonのエンコーダーが生成した同一の提案で、実VST3のゲイン試験モジュールも操作できます。Windows試験は1つの実インスタンスでApply、Undo、その後の手動編集の保持を確認します。 [ネイティブ接続](../examples/sdk/tools-editing/README.md#apply-the-same-request-to-a-live-vst3)

同じホストはVST3試験モジュールと独立ビルドしたPortable DSPのCLAPゲインを操作します。Windowsでは同じ要求に対するブロック先頭の即時変更、ネイティブの読み戻し、出音、Undoの結果が一致しました。読み戻しの完全一致を要求するセッションでは、CLAPのFloat32ゲインで往復できない割合を拒否します。 [VST3とCLAPの比較](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

Pythonの参照プロジェクトセッション1つで、JavaScriptの提案クライアントからWindowsの両試験モジュールに接続できます。許可されたインスタンスを列挙し、両方でプロジェクト改訂を共有します。Preview、ネイティブApply、読み戻し、Undoはいずれの対象でも同じ型付き提案の契約を使います。同一プロセスでの即時数値編集の参照例です。 [2インスタンスの例](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

同じ参照セッションの複数のローカルクライアントに対し、権限範囲内のデバイス情報と要求ごとの確定結果を返します。Windowsの再現試験は、別クライアントのUndo、読み取り専用での書き込み、古い編集、切断後の操作を拒否します。残ったクライアントは編集、読み取り、Undoを続けられます。 [複数クライアントの再現](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

2デバイスの参照例は、デバイスの照会、編集、Undoの権限をProject Sync購読に結び付け、差し替え、再接続、明示的な切断、プロジェクト終了を確認します。ApplyとUndoはホストの直列化された制御経路で1回だけ通知します。状態取得に失敗しても通知待ちの改訂が1つ残り、実プラグインへの書き込みを繰り返さずに通知できます。 [クライアント接続と復旧](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

JSONパイプのアダプターは、要求の処理前と書き込み直前に接続を確認します。この確認は、パイプに接続状態を渡し、クライアント権限には渡さない呼び出し元にも適用されます。受信済みの要求が残っていた場合も、承認中に切断した場合も、値と改訂は変わりません。切断前に確定した変更は新しい接続から読めます。旧接続の処理結果とUndoは閉じた接続に属します。 [JSONパイプの再現試験](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

Windowsの保存プロジェクト参照例は、VST3とCLAPを1つずつ共通のOSTFPチェックポイントで開きます。交互に編集した後も両SDKは同じバインディングを解決します。直近のUndoで他方の保存済み状態を含む以前のZIPが完全に戻り、再読込で両方のデバイスが復元されます。 [共通チェックポイント](../examples/sdk/tools-editing/README.md#save-both-devices-in-one-ostfp)

共通チェックポイントでは、1つのProductionチャンネルに挿した同一VST3製品の2インスタンスも扱います。参照実装はチャンネルIDとデバイスIDで操作先を特定し、同じ保存先への重複割り当てを拒否します。保存・Undo・再読込を通じて、もう一方のインスタンスを保持します。 [同一製品の2インスタンス試験](../examples/sdk/tools-editing/README.md#save-both-devices-in-one-ostfp)

外部チェックポイントチェッカーはホストが発行した2つのインスタンスIDを受け取り、オフライン再検査用に役割との対応を記録します。Windowsでは別プロセスのJavaScriptホストで、独自IDを使ったApply・再起動・Undoを確認しました。検証器は役割を入れ替えた証跡を拒否しました。独立DAWでの証跡は未取得です。 [外部チェックポイントの再現試験](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

任意の `--require-instance-scope` で、ホストが許可された試験用インスタンス2台だけを一覧に返すことを検査します。JavaScriptの保存・再読込試験は通過しました。オフライン検証では、最初の照会時とUndo後の再起動時に余分なインスタンスを拒否しました。独立DAWでの証跡は未取得です。

改訂6の保存試験は、WindowsのVST3・CLAPとmacOSのAUv3・CLAPの両方で、CIの保存・再起動・Undoの検査を通過しました。独立ホスト用の手順に経路・試験入力・証跡の要件を記載しました。独立DAWでの証跡は未取得です。

証跡の改訂2では、初回と再起動後に、その接続に許可されたインスタンス一覧を記録します。チェッカーは要求を送る前に、形式と製品IDをパラメーターカタログと照合します。WindowsのJavaScript証跡再検査では、IDの重複、カタログとの不一致、再起動を挟んだ製品のすり替えを拒否します。改訂1の証跡は従来の順序で再検査します。 [証跡の再検査](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

再ビルドしたWindowsのVST3・CLAP参照実装は、`--require-saved-ostfp` を指定した改訂2の照会、PCM、OSTFPの再検査に通過しました。このモードは全工程の観測を要求し、最初のApplyでアーカイブの識別情報が変わり、保存の改訂が1つだけ進むことを確かめます。以前のmacOS AUv3試験も改訂2に通過しました。独立DAWは未検証です。 [証跡の再検査](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [macOSの結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47585811976/job/145880439336)

Windowsの配布CIは、固定版のSteinberg VST3とCLAPのインターフェースを使ってネイティブモジュールをビルドし、厳格なチェックポイントプロファイルを検証して `windows-tools-checkpoint` を保存します。ローカルの同じVisual Studio Release構成で、両方のPCM、保存済みOSTFP、4バイナリーの識別情報を照合できました。macOSも厳格なAUv3プロファイルに通過しました。 [Windowsの再現試験](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [macOSの試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47586323707/job/145882077366)

ホスト型Linuxの再検査では、WindowsのVST3・CLAPとmacOSのAUv3で生成された成果物、記録されたソースコミット、チェッカーの識別情報を照合します。両方の証跡が `--require-device-bindings` に通過しました。Windowsの試験では、製品IDが同じでも、再起動後に保存先が欠落・重複・入れ替わった証跡を拒否しました。独立DAWでの証跡は未取得です。 [ホスト型CIの保存先照合](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47587740191/job/145887014969) · [証跡の検証](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

共有セッションは次の外部チェックポイントから両デバイスを復元してから、新しいビューを公開します。ネイティブ試験では2台目の復元を失敗させ、通知を送らずに状態を戻した後、再試行が成功することを確認しました。 [複数デバイスの再読込](../examples/sdk/tools-editing/README.md#reload-an-external-multi-device-save)

WindowsのVST3・CLAPおよびVST3同士の試験では、2台を順に復元する途中で別プロセスが新しいZIPを保存します。ライブ状態は公開せずに前の状態に戻り、開き直したセッションは先に確定した保存改訂から編集を続けます。 [再読込中の保存競合](../examples/sdk/tools-editing/README.md#reload-an-external-multi-device-save)

一方のデバイスが保存状態を拒否し、最初のデバイスの復元も失敗すると、参照実装はセッションを閉じます。Windowsの試験では購読、直接のローカル読み取り、提案、Undo、過去の確定結果へのアクセスが失効することを確認しました。新しいインスタンスが保存済みZIPを復元し、編集を再開します。 [ロールバック失敗](../examples/sdk/tools-editing/README.md#reload-an-external-multi-device-save)

Windowsでは両方のネイティブゲイン試験モジュールが、新しいインスタンスで自身の保存状態を復元します。参照試験は実機の読み戻し、レンダーサンプル、元のバイト列、不正な状態や別製品の状態の拒否を確認します。試験ごとに別の一時ファイルを使います。 [状態の復元](../examples/sdk/tools-editing/README.md#restore-state-in-fresh-instances)

2形式の参照試験では、両方のネイティブ状態を収めたOSTFPを1つ作ります。JavaScriptとPythonがデバイスチェーンを再読込して宣言済みの状態との対応を解決し、Windowsの新規インスタンスで復元します。対応の入れ替えや欠落、パッケージ内ファイルの改変は、ネイティブ復元前に検査します。 [OSTFPの状態復元試験](../examples/sdk/tools-editing/README.md#restore-state-in-fresh-instances)

TypeScriptとPythonは、Production文書が1つあるOSTFP 2.0.0で、単一デバイスだけに紐付いたVST3・CLAP・AUの状態の置換を準備します。Windowsのネイティブ試験はVST3状態を置換し、CLAP状態と無関係のWAVを保持して、新規インスタンスに両状態を復元します。macOSでは、同一製品のAUv3が2台あるうち1台の状態を置換した後、両SDKで同一のOSTFPを生成し、新規プロセスで対象パラメーターとPCMを確認しました。 [パラメーターとエラーコード](../sdk/API_REFERENCE.md#replace-saved-plug-in-state) · [macOSネイティブ試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47562233292/job/145805911324)

Windows参照試験は、既存のSQLiteチェックポイントストレージで、準備済みUndo、永続的な保存結果、同時書き込みを確認します。ロールバックジャーナルとWALのどちらでも、再読込したバイト列は一致します。別プロセスで確定済みの編集をUndoでき、古い保存やUndoの要求は後から確定したチェックポイントを変更しません。 [保存とUndoの図](../examples/sdk/tools-editing/README.md#save-and-undo-with-a-competing-writer)

JavaScriptとPythonのProject Sync参照ホストは、ネイティブ状態の8つのチェックポイントを再生します。CLAPを選択したまま、エディターは許可されたVST3の値を更新します。対象範囲の縮小と古い配信の拒否は同一プロセス内で確認しました。 [プラグイン表示の再現試験](../examples/sdk/tools-editing/README.md#refresh-authorized-plug-in-views-in-another-tool)

スコア編集の比較では、単体のOSTFとOSTFPを標準入出力とネイティブVST3の提案インターフェースで検証します。別々のJavaScriptとPythonのProject Sync例では、選択中のNoteを保ちながら、改訂2で新しいハーモニーを公開し、改訂3でUndoします。 [スコア編集とバックグラウンドのハーモニー更新](../examples/sdk/tools-editing/README.md#compare-score-edits)

WindowsのVST3 ABIプローブは、各SDKが出力したパラメータービューを実際に動作する2つの試験用Toolで再生します。古い改訂の応答と範囲縮小前の通知を拒否し、重複通知や拒否された書き込みでは追加のスナップショットを取得しません。 [ネイティブの再現試験](../examples/sdk/tools-editing/README.md#replay-the-parameter-views-through-vst3)

TypeScriptとPythonは、草案の型付きパラメーターカタログを解釈します。共通試験は数値・真偽値・選択肢、実効権限、改訂、不正なカタログを扱います。WindowsではApplyの前後とUndo後に、両SDKでVST3・CLAPのゲインを読み取ります。真偽値と選択肢の即時変更は個別にネイティブ試験があります。macOSではApple Multichannel Mixerの即時ゲイン編集とOSTFPの初期値の再適用を確認しました。サンプル375の変更予約は受理され、PCMはサンプル376から徐々に変化しました。AUでサンプル単位のステップ再生、外部AU、モジュレーションは未検証です。 [パラメーターカタログ](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) · [macOSでの測定](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47559121591/job/145796031956)

共通のPython参照ホストは真偽値と選択肢の編集・Undoに対応します。値の変換はネイティブアダプターが担当し、クライアントは単位を付けずにJSONの真偽値またはカタログの選択肢IDを送ります。WindowsのVST3・CLAP参照試験は、両方の型をJSONパイプで使い、読み戻し、応答の再取得、Undoを検証します。

AUv3の参照試験では、アダプターで既知のゲイン値を真偽値と選択肢に対応づけます。ビルドしたプローブを指定して、AUパラメーターツリーのチェッカーを `--discrete` 付きで実行します。2台の出力測定、Undo、別インスタンスでの編集済み状態の復元を照合します。

保存の参照試験では、同一製品を2つ読み込んで真偽値と選択肢を編集します。ホストは変更したデバイス状態をOSTFPに保存し、Project Syncで型付きの値を公開して、両デバイスを新しいインスタンスで開き直します。Undoで元のOSTFPのバイト列を復元します。もう一方のデバイス、スコア、元のWAVのバイト列は編集を通して保持されます。

保存の参照試験では、最初のホストが確認を待つ間に、別ホストがもう一方のデバイスの編集を保存します。最初の提案は古い改訂として拒否され、応答記録やネイティブ書き込みは発生しません。明示的に取り込むと、保存されたOSTFPとProject Syncの型付きビューが一致します。古い改訂でのUndoは、先に保存されたアーカイブを保持します。

参照試験では、真偽値・選択肢を実プラグインに書き込んだ後の保存競合も確認します。別ホストが先に保存した場合、元のホストはプラグイン状態をバイト単位で復元し、Project Syncのビューを保持します。古い編集に適用の応答記録や有効なUndoは残りません。明示的に再同期すると、先に保存された状態を読み込みます。

参照試験では、保存した状態を読み込んだ後にプラグインアダプターが失敗を返す状況を模擬します。ホストは取り込み前の状態に戻し、公開済みの改訂を保持します。再試行に成功すると、保存状態を取り込み、新しい改訂を一度だけ公開します。

ネイティブ状態の復元中に別ホストがさらに新しい改訂を保存した場合、参照ホストは取り込み前の状態に戻し、Project Syncの改訂を保持します。開き直すと最新の保存済みOSTFPを読み込み、新しいセッションで型付きの値を公開します。

ネイティブ状態の取り込みと取り込み前の状態への復元が両方失敗すると、参照ホストは対象のプロジェクトセッションを閉じます。既存のカタログと編集のクライアントはアクセスできなくなり、Project Syncの購読からも読み取れなくなります。新しいセッションでは最後に保存したOSTFPを開けます。

セッションを閉じると、接続済みのJSONパイプクライアントには、空のインスタンス一覧とnullのカタログが返ります。プレビュー、適用、応答記録の照会、Undoは拒否されます。応答には既存の公開済み出力スキーマを使います。

適用やUndoの保存に失敗した場合、実プラグインには書き込み途中の状態が残ることがあります。元の状態へ戻せない場合、参照ホストは再オープンが必要と応答し、クライアントとProject Syncのアクセスを閉じます。新しいセッションでは最後に保存したOSTFPを開けます。

ネイティブに値を書き込んだ後でクライアントの書き込み権限を取り消す場合も、元の状態に戻す必要があります。復元できなければ、同じ再オープン応答を返してセッションを閉じます。

MCPの保存試験では、適用の保存に失敗して元に戻せない場合に、ホストプロセスを再起動します。開き直したセッションは最後に保存したOSTFPを読み込み、失敗した書き込みの成功記録は見つからず、閉じたセッション宛ての提案を拒否します。新しいセッション向けに作った提案は同じ保存済みOSTFPを基準に保存とUndoを実行できます。

中断したUndoにも固有の保存記録の識別情報があります。Undoが確定していなければ、新しいホストはその前に確定した適用と保存済みOSTFPを保持します。適用の成功記録は保存ストアに残りますが、閉じたMCPセッションのどちらのリクエストIDも新しい接続には引き継がれません。

適用を保存した後、その応答が返る前に別の保存が入ることがあります。MCP参照ホストは両方の保存に対応する正確な成功記録を保持します。古いネイティブ状態へ戻せない場合は再オープンが必要です。先の適用のUndoでは後から保存された状態を上書きできません。

ネイティブ状態を元に戻せてもプロジェクトの再オープンが必要な場合、参照ホストは最後に公開したカタログを保持し、そのプロジェクトのすべてのインスタンスで新しい書き込みとプレビューを拒否します。開き直せば最新の保存済みデータを読み、その改訂に対する提案を作れます。

オフライン検証器は外部ホストのMCP再オープントレースと両段階のOSTFPを照合します。Windows参照ホストの証跡はSQLiteのロールバックジャーナルとWALに対応します。

同じオフライン検証器で、ネイティブ状態を復元できず閉じたMCPセッションのアクセス停止と、再オープン後に最新のOSTFPが維持されることも照合できます。

外部MCP検証器は、後から別の保存が入った場合と、中断した保存が一度も確定しなかった場合を区別します。後者では、停止後と再オープン後のOSTFPを別に書き出した編集前のファイルと照合します。

MCPの再試行の証跡を指定すると、再オープン後の適用とUndoの応答記録、対象デバイスの保存状態だけが変わること、再オープン直後のOSTFPが完全に復元されることを照合します。

外部の再試行チェッカーは、適用の前後で編集対象外のすべてのOSTFPメンバーがバイト単位で一致することも確認します。

ネイティブ状態の再試行の検証では、ManifestとProduction Sessionの変更が、対象の状態のチェックサムとバイト数、および更新された文書のチェックサムに限られることも確認します。

両SDKはネイティブAPIに渡す前に型付き提案を検証できます。共通試験は即時操作23件とブロック単位26件の判定を比較し、権限の優先順、古いカタログ、型付きの値、フレーム境界を確認します。 [SDK API](../sdk/API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal) · [参照試験](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

ホストが直接組み立てた要求の改訂番号は数値の1で指定します。真偽値を指定すると、両SDKで `invalid-proposal` が返ります。

macOS参照試験では、グループ化されたパラメーターツリーを持つAUv3サブクラスを同一プロセス内で登録します。Node.js上のTypeScript SDKとPythonは、下位32ビットが同じで全体は異なる2つのアドレスを使い、同等の即時編集提案を生成しました。Node.jsからアドレス `9007199254740993` を編集してUndoしても、アドレス `1` は変わりませんでした。確認範囲は登録した試験用ユニットの即時操作です。 [macOSの試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47560386833/job/145800053616)

AUv3試験用の2つのネイティブインスタンスは、製品、ID、初期値が同じです。参照ホストは別のインスタンス宛ての即時提案を拒否し、編集の確定結果とUndoもインスタンスごとに扱います。対象側のオフライン48 kHz・モノラルFloat32の出力はApplyとUndoに対応し、Preview時と対象外インスタンスのPCMは変わりませんでした。 [2インスタンスの再現試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47561031584/job/145802106374)

1つのOSTFPに、同じ完全なAUv3アドレスを使うProductionの初期値ポイントをデバイス別に2つ保存します。参照試験は1つを更新して開き直し、Undo後に25%の値を明示的に再適用します。対応するインスタンスのオフライン出力だけが変わります。 [OSTFPでのAUv3再現試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47561401633/job/145803270777)

macOSの別試験では、登録済みAUv3ユニットのバイナリー文書状態を取得し、対応するOSTFP内ファイルの正確なバイト列を読みます。新規プロセスで復元すると、保存したパラメーターと対象インスタンスのPCMが再現されました。外部AUv3と状態の移行は未検証です。 [AUv3ネイティブ状態の復元](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47561739861/job/145804337211)

共通の保存ホストはSQLiteのDELETEとWALでAUv3の編集を適用・Undoします。別のSQLite接続で更新後のプロジェクトとUndo後の元のアーカイブの完全一致を照合します。Project Syncでビューを準備する際に両方のネイティブPCMを検査します。コミット前の中断では確定済みのバイト列と音声が保たれます。コミット成功後に保存結果の応答を失っても永続化した確定結果を取得でき、同じ要求を再送しても確定改訂とPCMは変わりません。 [AUv3のSQLite試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47563320967/job/145809342418)

AUv3の保存操作をMCP経由で試す例では、同じ接続で編集可能なミックスと、読み取り専用のコピーを扱います。拒否した編集の確定結果が記録されないこと、チェックポイントをまたいでもコピーが同じこと、ホストでの2回の確認時点のPCMを照合します。ローカルの模擬ゲイン試験とCI上のmacOSネイティブ試験で、OSTFPの完全復元、PCM、権限範囲内の確定結果の再取得、再読込が通過しました。 [AUv3ネイティブMCPの証跡](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47630174612/job/146020665501) [AUv3 MCPの試験コード](../../../../examples/sdk/tools-editing/check_saved_au_mcp.py)

別プロセスのMCP標準入出力クライアントが、SQLiteで確定した後のAUv3 ApplyとUndoの応答を取り消し、同じ接続で両方の結果を取得し直します。一方のデバイスの権限を取り消すと、そのデバイスの過去の結果は取得できなくなり、もう一方は引き続き表示されます。開き直したプロジェクトは閉じた接続の結果やUndoを引き継ぎません。試験ではアーカイブの識別情報と実機のPCMを確認しました。 [AUv3 MCPでの再現試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47564082507/job/145811765690)

専用AUv3ゲイン試験は、フレーム188と375の保存済みステップ点をレンダーし、合意したブロックの全512サンプルが一致することを確認しました。Node.jsクライアントはTypeScript SDKで提案を作ります。オフラインホストはブロックのレンダーを1回だけ許可し、確認後に権限を再検査して、不正なステップ一覧を拒否します。Apple Multichannel Mixerでは、予定したゲイン変更に平滑化がかかりました。 [AUv3のオフラインステップ試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47565610749/job/145816567105) · [Appleミキサーの測定](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47559121591/job/145796031956)

次のAUv3オフラインブロックは、ネイティブのパラメーターツリーから読み戻した50%を提案の基準にし、古い75%の入力を拒否します。TypeScriptの2つの提案に対して、ブロックをまたぐ4つのステップ位置を含む全1024サンプルが一致しました。別のテンポ変更試験ではサンプル511と512に隣接したステップを確認し、丸めで同じサンプルに重なるSource Tickを拒否しました。 [連続するAUv3ブロック](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47566064106/job/145817965317) · [境界の再現試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47566815528/job/145820330487)

専用AUv3試験では、2つのオフラインブロックをまたいでフレーム508から516までゲインのランプも処理しました。オフライン処理を担当するスレッドでキャッシュを更新した後、全1024 PCMサンプルとパラメーターツリーから読み戻した最終値が一致しました。共通の型付きオートメーション提案は引き続き離散点を渡します。 [AUv3ネイティブランプ](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47567459244/job/145822365727)

AUv3試験は、保存済みの線形Productionレーンを読み、ネイティブのオフラインランプに変換します。ブロック境界とブロック内の両方でテンポ変更を試し、両デバイスの出力で1024サンプルを照合しました。プローブは予約前に2つの項目を検査し、重複するランプやブロック外からの開始を拒否します。終点がサンプル位置の整数にならない場合は検証範囲外です。 [テンポ分割とブロック境界](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47568344087/job/145825181873) · [ブロック内のテンポ分割](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47568799687/job/145826598408)

TypeScriptとPythonは、発行済みブロックに対して別途交渉したランプ操作の草案を検証します。共通試験は数値パラメーターの明示的な操作権限、継続時間、重複、ステップ提案との互換性を扱います。参照ホストは確認後に要求を再検査し、処理枠を一度だけ使います。Windowsは3つの保存済みゲイン計画を模擬プロセッサーで再現し、macOSのAUv3試験は共通提案を受け入れて各計画の全1024サンプルと一致しました。別のネイティブ試験では、確認時に権限を取り消した後の処理と、次のブロックで継続中のランプの終点より前に始まるステップおよびランプを拒否しました。この段階の時間指定レンダーの処理枠は、オフライン参照ホストの内部で利用します。 [ランプ操作の草案](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#linear-ramps-in-an-issued-block) · [共通提案のネイティブ試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47569769465/job/145829663450) · [権限取り消しの試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47569976619/job/145830331465) · [ブロックをまたぐ処理の予約](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47570284976/job/145831312430)

任意のローカルパイプとMCPの経路は、範囲と時刻を限定したブロックを発行し、プレビュー後にホストの確認を経てレンダーします。macOS AUv3の試験は標準入出力での照会と失効を確認しました。後続のネイティブ試験はMCPで512 PCMサンプルが一致し、別インスタンスからの要求や再実行を拒否しました。WindowsのネイティブVST3・CLAPをローカルパイプで試した結果、フレーム1と3の切り替えと最終ゲイン25%が一致し、無許可接続からの要求や再実行を拒否しました。確認範囲は参照プラグインのオフライン処理です。 [時間指定の照会とレンダー](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#reference-timed-offer-discovery) · [AUv3ネイティブ照会](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47571099333/job/145833858263) · [AUv3ネイティブレンダー](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47571709281/job/145835811385) · [VST3とCLAPの再現試験](../../../../examples/sdk/tools-editing/check_native_automation.py)

別プロセスのMCP標準入出力クライアントで、WindowsのネイティブVST3・CLAPのステップを検証します。両方とも48 kHzで4フレームを試聴用にレンダーし、保持ゲインを返します。同じ処理枠の再利用は拒否します。VST3は1チャンネル、CLAPは左右両チャンネルを検証します。 [MCPステップの再現試験](../../../../examples/sdk/tools-editing/check_timed_step_mcp.py)

参照実装の処理枠とレンダー結果には、PCMのサンプルレート、フレーム数、チャンネル数、並び順が含まれます。WindowsのネイティブMCP試験ではモノラルとプレーナー形式のステレオ、macOSではAUv3のモノラルを確認しました。ローカル試験ではインターリーブ形式のステレオと不正なPCMの拒否も確認しました。時間指定パイプの記述子とMCPレジストリーは同じ出力スキーマを公開し、WindowsのVST3・CLAPクライアントは実際の応答をそのスキーマで検証しました。 [PCMの契約](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#reference-timed-offer-discovery) · [AUv3のメタデータとPCM](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47572640777/job/145838740860)

参照実装は応答上限を超える時間指定PCMを、サイズ上限付きで接続内だけから参照できるスナップショットとして返します。WindowsとmacOSのMCP試験は合成ステレオ結果の全768000バイトを再構成してSHA-256を照合しました。完了後の応答を取り消しても、再レンダーせずにインスタンスIDとブロックIDで元の音声情報を取得しました。ローカル試験は別接続からの要求の拒否、権限の取り消し、期限切れ、同じ範囲の再読み取りを扱います。macOSのネイティブAUv3は96ブロックでモノラル49152フレームをレンダーし、応答取り消し後に全393216バイトを取得しました。2台目のゲインは元のままです。 [PCM分割取得の契約](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#pcm-that-exceeds-the-inline-limit) · [長い音声のネイティブ試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47574272185/job/145843937062)

外部MCPの参照試験は、インストール済みのPortable DSP C ABIをプラグインホストなしで実行します。WindowsとLinuxで、48000フレームの試聴用処理に固定ゲインのステップ変更を2回入れ、インターリーブのステレオ全768000バイトを取得してダイジェストを検証し、再実行を拒否しました。 [Portable DSP試聴の再現試験](../../../../examples/sdk/tools-editing/check_timed_audio_mcp.py) · [Linuxでの検証](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47574815923/job/145845614831)

ホスト側のランプ再現試験は、単体C++のGainTimelineサンプルを使います。WindowsとLinuxで処理ブロック511と512フレームにおける隣接ランプを確認し、MCPの応答を取り消した後にステレオPCMの全バイトを照合しました。単体試験は1・257・1024・48000フレームも比較します。アダプターは、OSTFで元の値を保持する開始フレームを、Portable DSPで最初に補間値が出るフレームに対応づけます。 [単体ランプのサンプル](../../../../sdk/portable-dsp/examples/standalone/render_gain_timeline.cpp) · [Linuxのブロックサイズ検証](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47575605533/job/145848084822)

Portable DSP ABI 1は、状態を保持するインターリーブ音声向けゲインランプを任意機能として公開します。WindowsとLinuxでインストール済みABIを使うC試験は、ブロックをまたぐランプ、不正入力を拒否しても音声と状態が変わらないこと、空入力、リセットを確認しました。WindowsのPythonバインディングは4つの任意シンボルを検出します。新しいC ABIを使ったMCP試聴では511フレームの分割でレンダーし、応答の取り消し後にステレオPCMの全768000バイトを取得しました。動的リンクの固定ゲイン試験は旧版と新版の共有ライブラリで通過しています。 [Cのゲインランプ](../sdk/portable-dsp/README.md#carry-a-gain-ramp-across-c-audio-blocks) · [Pythonのゲインランプ](../sdk/portable-dsp/README.md#carry-a-gain-ramp-across-python-audio-blocks)

Windowsでは、状態を持つ処理を試験する旧C実行ファイルを、当時のABI 1ライブラリと現在のABI 1ライブラリで動かした。試験はゲイン、ディレイ、プレーナー形式のフィルター、コンプレッサーのサイドチェーン、先読みリミッター、サイン波ボイスの処理を検査した。 [ABIの差し替え手順](../sdk/portable-dsp/README.md#call-fixed-gain-through-the-c-abi-preview)

任意のプレーナー形式向けCエントリーポイントは、チャンネルごとに入力・出力バッファーを受け取ります。WindowsとLinuxでは、入力と同じ領域への書き込みと別領域への書き込みの混在、インターリーブ入力から続くランプを確認しました。不正な領域の重なりやチャンネル数の不一致では、サンプルとランプ履歴が保たれました。WindowsのPythonラッパーは書き込み可能なFloat32プレーンを借用し、プレーナー用シンボルが利用できない場合を処理しました。参照MCP経路では応答の取り消し後にプレーナーPCMの768000バイトを取得しました。 [Cでの利用例](../../../../sdk/portable-dsp/examples/c-api/main.c) · [Pythonでの利用例](../../../../sdk/portable-dsp/examples/c-api/test_portable_dsp_gain_smoother.py)

時間指定MCPの参照例では、ホストが供給したステレオ信号もC ABIで処理できます。`--dsp-vary-input` の試験では、無音と正負の振幅を含む繰り返し信号をチャンネルごとに変えます。WindowsとLinuxで、両方の並び順について、取得し直した全768000バイトをゲイン適用後の期待値とサンプル単位で照合しました。 [時間指定MCPの参照例](../../../../examples/sdk/tools-editing/check_timed_audio_mcp.py)

4言語の閲覧版では、WindowsのVST3・CLAPでApply前、Apply後、Undo後にカタログを再検査した記録も読めます。呼び出し元に限定した確定結果と、ネイティブのProject Syncビューも扱います。 [型付きカタログの再現試験](../examples/sdk/tools-editing/README.md#read-a-typed-parameter-catalog)

Pythonの参照ホストは両SDKから同じバイト列の型付き提案を受け取り、確認済みの数値提案をWindowsのVST3またはCLAPのゲインへ送ります。両アダプターは同じ形式で現在値を取得し、元の値を照合してから書き込みます。未公開ID、単位の不一致、取り消された権限、古い提案の再送を拒否し、実際の音声とUndoを確認します。 [ネイティブの再現試験](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

WindowsのVST3・CLAP参照アダプターは、出所を示したゲインの意味とパーセント単位を公開します。クライアントは許可されたカタログを検索し、返されたIDを指定して編集を提案します。両SDKが読むカタログは、Apply前、読み戻し後、Undo後のそれぞれで一致しました。この対応づけは試験用です。 [意味情報から検索する例](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

同じ試験では、1つのプロジェクトで意味が一致する書き込み可能な候補が2つ見つかります。参照クライアントはインスタンスを選ぶまで提案を作らず、両デバイスのネイティブ状態と改訂を保持します。読み取り専用のクライアントや、選んだデバイスにアクセスできないクライアントも提案を作りません。 [複数デバイスの例](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

参照試験は、両方のネイティブプラグインを対象に、プレビュー後とアダプターから処理を送る時点でカタログの改訂が変わるケースを模擬します。古い改訂と、許可済みカタログから削除されたIDは拒否されます。更新後のカタログを読むと、編集を適用してUndoできます。 [カタログ更新の再現試験](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

確定編集の後にパラメーターの対応変更を模擬すると、古いUndoが拒否され、ネイティブへの書き込みとプロジェクト改訂の変更は発生しません。新しい編集は自身のUndoを持ち、どちらの形式でも、その編集前のネイティブ状態をバイト単位で復元します。 [対応変更後のUndo](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

WindowsのCLAP参照試験は、状態の復元時に実際の値変更のみの再スキャン通知を観測します。許可済みカタログを読み直しても改訂番号は変わらず、復元前の値を前提にした提案は拒否されます。新しいApplyとUndoを行うと、復元時の状態バイト列に戻ります。 [CLAP再スキャン試験](../examples/sdk/tools-editing/README.md#clap-value-rescan)

WindowsのCLAPメタデータ専用試験は、ラベルを変更すると情報と値をまとめた通知を送ります。記述子を読み直すと許可済みカタログの改訂が進み、プロジェクト改訂と値は変わりません。古い提案は拒否され、続く値のみの通知ではカタログ改訂が変わりません。 [CLAPメタデータの再現試験](../examples/sdk/tools-editing/README.md#clap-metadata-rescan)

WindowsのVST3専用試験は、ネイティブのタイトル変更通知を共通カタログの更新経路につなぎます。参照実装は新しいタイトルを照合し、古い提案を拒否してから、新しい編集とUndoでネイティブ状態が完全に戻ることを確認します。 [VST3メタデータの再現試験](../examples/sdk/tools-editing/README.md#vst3-metadata-rescan)

2つのネイティブのメタデータ試験は、1つの参照プロジェクトも共有します。タイトル変更通知は対象デバイスのカタログだけを無効にし、もう一方で既にプレビューした提案は適用できます。編集を確定すると共通のプロジェクト改訂が進みます。 [複数デバイスのメタデータ試験](../examples/sdk/tools-editing/README.md#multi-metadata-rescan)

プロジェクト参照実装は、購読権限に応じたカタログのポーリングを公開します。VST3とCLAPの実際のタイトル変更はカタログを読み取れるクライアントだけに届き、Project Syncの改訂は公開されませんでした。アタッチメントを差し替えると旧ポーリングは終了し、再接続では新しい権限範囲を基準に取得します。 [カタログのポーリング試験](../examples/sdk/tools-editing/README.md#multi-metadata-rescan)

カタログのポーリング中にデバイスが読み取れなくなった場合、参照実装は前回成功した取得結果を基準として保持し、復旧後に未配信の変更を返します。実行中の読み取りが失敗した場合も、権限の取り消しを優先します。 [ポーリングの復旧](../examples/sdk/tools-editing/README.md#multi-metadata-rescan)

閲覧版の手順では、カタログとプロジェクトの両改訂を保つCLAPの値のみの復元と、通知元デバイスのカタログ改訂だけを進めるメタデータまたはタイトルの通知を区別しています。 [ネイティブ通知の確認](../examples/sdk/tools-editing/README.md#clap-value-rescan)

CLAP試験は、ネイティブ値を正確に読み戻せないとき、確認済みの25.5%の型付き提案を拒否します。Previewでは公開範囲内の値として受け付けます。ネイティブ側の拒否後も、確定済みの25%のゲイン、改訂、状態バイト列、実行可能なUndoが保たれます。 [ネイティブ値の精度に関する試験](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

型付き提案の参照ホストは、1セッションの間、確定済みApplyの結果を保持します。Windowsでは両プラグイン形式が、認可された同一バイト列の再送に対して、Undo後も元の確定結果を返しました。同じIDで異なる提案バイト列を送ると競合になり、権限を取り消すと取得できません。最初のネイティブ書き込みを待機させた間に2つの要求が到着する試験でも、両アダプターはApplyを1回だけ確定し、Undoを1件保持しました。 [確定結果の取得例](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

参照ホストは、確定結果をローカルの呼び出し元の権限範囲ごとに分けます。WindowsのVST3・CLAPでは、同じ要求IDを独立して使えること、読み取り専用または権限を取り消した呼び出し元が拒否されること、両方の編集を正確にUndoできることを確認しました。権限範囲を表すハンドルは同じプロセス内でだけ有効です。 [呼び出し元の権限範囲の例](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

Pythonのパラメーター接続は、呼び出し元のアクセス権をProject Syncの購読に結び付けます。WindowsのVST3・CLAPでは、接続解除、購読の差し替え、プロジェクトの終了により古い経路の権限が失効することを確認しました。先に接続したクライアントを解除しても、もう一方の購読と確定結果は引き続き使えます。 [購読への接続例](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

VST3・CLAP・AUv3の参照クライアントは、デバイス照会、誤った対象の拒否、Preview、Apply、確定結果の取得、Undoを同じ即時数値変更の手順で試します。Windowsでは別プロセスとのJSONパイプも使い、ネイティブ値の読み戻し、対象外デバイスの状態保持、対象ごとのネイティブ書き込みが2回であることを確認しました。macOSでは、同一プロセスと別プロセスとのJSONパイプの両方で、Apply前、Apply後、Undo後に対象側ともう一方のPCMが期待値と一致しました。 [共通クライアントの再現試験](../../../../examples/sdk/tools-editing/immediate_parameter_replay.py) · [macOS AUv3の検証](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47579210436/job/145859536667)

ローカルJSONパイプのクライアントは返されたカタログを検証します。共通試験は、Apply、確定結果の再取得、Undoを通じて、両インスタンスのプロジェクト改訂と読み取り可能な値を照合します。WindowsのVST3・CLAPとJavaScriptの参照試験が通過しました。JavaScript試験は読み取り不可の項目が追加されたカタログを受け入れ、その値を漏らす応答や、もう一方の古い改訂を返す応答を拒否しました。macOSでも同じ照合を含むネイティブAUv3試験とMCP試験が通過しました。 [外部ホストのチェッカー](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [macOSの結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47623283800/job/145998982667)

即時編集のパイプチェッカーは、カタログを照会する前に、ホストが公開した提案機能から改訂1と型付き編集操作をSDKで交渉します。ローカル参照試験では、非対応の改訂、操作の欠落、異なる対象、前提機能の不足をカタログの読み取り前に拒否します。JavaScriptとWindowsのネイティブ試験モジュールは同じ照会に通過しました。macOSのCIでも、更新した外部試験とネイティブAUv3のケースが通過しました。 [操作の交渉と再現試験](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [macOSの結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47623560697/job/145999834785)

形式をまたぐ任意の即時編集プロファイルの草案はホスト側の契約を定義し、プラグイン形式への対応を示すにはネイティブの証跡を求めます。参照試験は、記載した試験モジュールの範囲でVST3・CLAP・AUv3を扱います。外部パイプチェッカーでは、2台のゲインの読み取りが可能で、そのうち1台だけに書き込める接続も試せます。Windowsでは、読み取り専用のCLAPがPreviewとApplyを拒否しても、確定結果の記録、改訂変更、ネイティブ書き込み、確認要求は発生せず、VST3の編集とUndoの間もCLAPの状態は完全に保持されました。macOSのCIでは、読み取り専用の1台を含むAUv3の2インスタンスで、Undo前後の両PCMが一致しました。外部チェッカーは交渉前にSDKでホストの機能宣言を検証し、不完全または大きすぎる応答、JSONの重複キー、JSONで許されない数値定数を拒否します。 [AUv3のネイティブ証跡](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47629092352/job/146017228033) 独立DAWでの実行は引き続き未検証です。 [形式をまたぐ即時編集プロファイル](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#cross-format-immediate-edit-profile) · [異なる書き込み権限の再現試験](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

参照セッション1つで、異なるネイティブプラグイン形式の2台のどちらにも即時編集を送れます。WindowsのVST3・CLAPとmacOSのAUv3・CLAPでは、各デバイスのPCMをそれぞれの参照サンプルと比較し、Preview、Apply、再送、Undoを通じて対象外デバイスの状態が完全に保たれることを確認しました。WindowsではローカルJSONパイプを介した試験も通過し、ホストの承認時とクライアントプロセス終了後にネイティブPCMを記録しました。macOSのJSONパイプ試験はCIに組み込まれています。 [混在形式のネイティブ試験](../../../../examples/sdk/tools-editing/check_mixed_native_parameter.py) · [macOS同一プロセス内の結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47651053669/job/146086954271)

WindowsのMCP標準入出力試験では、1つの接続に書き込み可能なVST3と表示できる読み取り専用のCLAPを割り当てました。読み取り専用側のPreviewとApplyは拒否され、確定結果は記録されません。VST3のApplyとUndo中も、CLAPのカタログ値とネイティブ状態は変わりませんでした。 [MCP参照試験](../../../../examples/sdk/tools-editing/check_parameter_mcp.py)

macOSのAUv3・CLAPの組み合わせは、JSONパイプでの即時編集試験と、独立したOSTFP保存試験に通過しました。保存試験はプロセスの再起動とUndoの後に各デバイスのPCMと保存先IDの安定性を確認しました。CIジョブは証跡を公開する前に、記録されたチェックポイントと試験モジュールの識別情報を再検証しました。 [macOSの保存試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47651632199/job/146088777144) · [保存の参照アダプター](../../../../examples/sdk/tools-editing/au_clap_checkpoint_adapter.py)

WindowsネイティブのMCP試験では、ホストがVST3のApplyとCLAPのUndoを確認している間に、書き込み権限を取り消しました。両方の操作が拒否され、再送しても確認は表示されません。拒否されたUndoより前に確定済みのCLAP編集はネイティブ状態を完全に保持し、両カタログは読み取り可能なままでした。 [MCP参照試験](../../../../examples/sdk/tools-editing/check_parameter_mcp.py)

保存対応の参照ホストはネイティブ側で変更を準備した後、チェックポイントを書き込む前に実効的な読み書き権限を再検査します。Windowsの実VST3・CLAPをMCPで試し、SQLiteのロールバックジャーナルとWALのどちらでも、準備中の権限取り消しを受けて編集を拒否し、ネイティブ状態を戻してOSTFPをバイト単位で保持しました。書き込み権限の回復後はUndoが完了しました。 [MCPでの保存試験](../../../../examples/sdk/tools-editing/check_parameter_mcp_saved.py)

Windowsのネイティブ保存試験では、Undoの計画が永続化された後、対応する保存の確定結果が記録される前にも書き込み権限を取り消します。独立したSQLite読み取り側で、その計画だけではUndoが確定していないことを確認します。プロジェクト改訂が同じなら、権限の回復後に同じ要求を確定でき、確定結果は準備済みの操作と一致します。 [MCPでの保存試験](../../../../examples/sdk/tools-editing/check_parameter_mcp_saved.py) · [Windows DELETE・WALの証跡](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47631180097/job/146023848553)

WindowsのVST3・CLAPをJSONパイプとMCPで試し、完了済みのUndoの結果を取得し直し、元のプロジェクト改訂と要求IDで再送しました。応答とプロジェクト改訂は最初のUndoと一致し、ホストは2回目の確認や書き込みを記録しませんでした。macOSのAUv3をJSONパイプで操作する試験でも同じUndoの再送が通過しました。 [MCPクライアントの再現試験](../../../../examples/sdk/tools-editing/check_parameter_mcp.py) · [macOS AUv3の検証](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47579490334/job/145860427208)

外部パイプチェッカーは呼び出し元が指定したホスト実行ファイルと引数を受け付けます。WindowsのVST3・CLAP試験では、意味IDによるゲインの自動検出と公開IDの明示指定を確認しました。別プロセスのJavaScriptホストはTypeScript SDKとメモリー上のゲインレンダーを使います。書き込みのたびに両方のFloat32 PCMが一致し、デバイスごとに2回の書き込みが記録されました。その間、Pythonクライアントは確定結果とUndoを確認しました。独立DAWの実音声と保存は別途検証が必要です。 [外部ホストの手順](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

JavaScriptホストのチェックポイント試験は、編集結果を公開する前に内部のJSONスナップショットを保存します。WindowsとmacOSで、ApplyとUndoの後に別プロセスでゲインとPCMを照合し、変更前の保存失敗、古い提案の拒否、セッションの終了による確定結果の失効を確認しました。チェッカーには外部アダプターのコマンドも指定でき、プロジェクトとパラメーターのIDを照会できます。WindowsではプロジェクトID、2つのゲインID、開始時の改訂を変えてこの経路を検証しました。 [チェックポイントの再現試験](../../../../examples/sdk/tools-editing/check_parameter_checkpoint.py) · [macOSでの検証](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47580689410/job/145864194431)

AUv3のチェックポイントアダプターは、外部チェッカーをSQLiteで保存するOSTFPにつなぎ、開き直すと新しいProject Syncセッションを開始します。保存成功後と再読込時にPCMを報告します。macOSではネイティブAUv3の2インスタンス、旧セッションの要求の拒否、OSTFPのバイト単位のUndoを検証しました。Windowsでは代替DSPで保存とプロトコルを検査し、保存失敗直後のPCMも直接比較しました。 [AUv3アダプター](../../../../examples/sdk/tools-editing/au_parameter_checkpoint_adapter.py) · [macOSのネイティブAUv3検証](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47581791624/job/145867670213)

Windowsでは実VST3・CLAPをSQLiteに保存したOSTFPで復元する試験も通過しました。ネイティブプローブはVST3のモノラルとCLAPの両チャンネルのFloat32レンダーを各4フレーム返します。外部チェッカーは再読込、Apply、Undoの後にPCMを照合しました。アダプターは保存拒否直後にPCMが変わらず、Undo後のOSTFPがバイト単位で一致することを確認しました。 [VST3・CLAPの保存アダプター](../../../../examples/sdk/tools-editing/vst3_clap_checkpoint_adapter.py)

チェックポイントチェッカーは全検査が通った後にJSONの証跡を書き出せます。WindowsでVST3・CLAPの記録済みプロトコル応答、PCM、ファイルの識別情報、ネイティブアダプターが報告したOSTFPの識別情報を照合しました。JavaScript試験のチェックポイントファイルの識別情報も確認しました。試験失敗時には新しい証跡を作らず、既存の証跡を保持します。 [チェックポイントの証跡チェッカー](../../../../examples/sdk/tools-editing/check_parameter_checkpoint.py)

オフラインで証跡を再検査する場合も、同じ試験の期待値を使い、ホストは起動しません。WindowsでVST3・CLAPとJavaScriptの証跡を照合し、要求、応答、PCM、チェックポイントの識別情報、工程順の変更や、照合用ファイルの不一致を拒否しました。macOSではネイティブAUv3の証跡出力を確認しました。 [macOSの証跡出力](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47582947717/job/145871365846)

厳格なチェックポイント証跡では、永続化する各工程の後に空でない保存ファイルがあり、保存失敗先にはチェックポイントがないことが必要です。OSTFPに直接保存する場合は、実ファイルの識別情報を最後に報告されたアーカイブの識別情報と照合します。WindowsではSQLiteに保存する実VST3・CLAPの証跡と、模擬証跡を使った直接保存ファイルのオフライン検証を確認しました。 [チェックポイントの再現試験](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

WindowsのネイティブVST3・CLAPアダプターは、ファイルへの直接保存でも実機試験を完了しました。隣接するSQLiteジャーナルと照合してからOSTFPファイルでプラグイン状態を復元し、改変されたアーカイブやジャーナルの欠落を拒否しました。この試験の書き込み元は1つで、独立DAWでの計測は未実施です。 [直接保存の再現試験](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

直接保存の試験モジュールは、保存先ファイルが記録された直前の版と完全に一致し、ジャーナルに現在の保存改訂の確定結果がある場合に、中断した書き出しを明示的な操作で再開できます。WindowsのVST3・CLAPで、Apply確定後の中断から復旧し、対象値の読み戻しと対象外デバイスのPCMが変わらないことを確認しました。個別試験では確定前の中断と無関係なバイト列の置換拒否も検証しました。 [復旧オプション](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

WindowsのネイティブUndo試験では、Undoをジャーナルで確定した後にファイル置換を中断します。明示的に復旧すると、両方のPCMと編集前のOSTFPがバイト単位で戻ります。新しいセッションは古い提案を拒否し、確定結果を取得できる範囲とUndo履歴を新しく開始します。 [Undo中断の再現試験](../../../../examples/sdk/tools-editing/test_direct_checkpoint_publication.py)

AUv3参照アダプターも同じ直接保存と復旧の操作を公開します。macOSのCIでAUv3の直接保存とUndo中断の試験が通過し、LinuxのCIでは両プラットフォームの直接保存の証跡をSQLiteの証跡とあわせて再検査しました。 [チェックポイントの結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47605368621)

書き込み元が1つの試験では、確定結果が未反映の一時ファイルと一致すれば、中断した初回保存も復旧できます。Windows・macOSのCIではプラグインの元のPCMが戻りました。一時ファイルが一致しない場合、保存が未確定の場合、初回保存が成功した後に保存ファイルを削除した場合は、復旧を拒否しました。 [初回保存のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47605665560)

外部チェックポイントの再現試験では、ホスト側のインスタンスごとに、読み書き可能なパーセント単位のゲインを公開パラメーターIDで選べます。Windowsでは、意味タグのないJavaScript試験モジュールと、明示的なIDを指定したネイティブVST3・CLAPを対象に、実行時検査とオフライン再検査を確認しました。値の入れ替えと、指定したインスタンスの範囲外のIDは拒否されました。 [外部チェックポイントの再現試験](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

型付き編集の保存参照試験は、動作中のデバイスの数値を1つ変更し、ネイティブ状態をOSTFPに保存してからProject Syncビューを公開します。WindowsのVST3とCLAPの両方で、購読側から読める保存済みゲインとUndo後のZIPの完全一致を確認しました。プレビュー、拒否、確定結果の再取得では新しい通知は出ません。 [保存付き編集の例](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

Tools編集の4言語ガイドに、参照編集と外部DAW向けの9段階の手順を記載しています。閲覧版の生成では証跡のフィールド名とサンプルコマンドを4言語で共通に保ちます。チェッカーの試験は試験用アダプターで証跡の対象範囲と保存済みプロジェクトを確認します。独立DAWでの結果には、実際のホストでの試験が必要です。 [外部DAWの手順](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

WindowsのSQLite参照試験では、ネイティブVST3の記述子・要求・提案を保存し、確定した編集と照合できる。同じ手順で状態付きVST3と単一ノート選択も検査できる。 [外部DAWの検証手順](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

Project Syncの証拠は、DAWが作成した既存のエクスポートディレクトリからも取り込める。チェッカーは同じ試験入力でトレース、保存済みOSTFP、採取した通信データを検証し、報告に取り込み方式を記録する。 [外部DAWの検証手順](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

Editing Profileの検証ツールは要求、提案、保存済みプロジェクト、再読込したスコア、最終出力を保持できる。オフライン検証では保存したバイト列のハッシュを照合し、ファイルから編集内容と最終状態を再確認する。 [外部アダプターの検証記録](../examples/sdk/tools-editing/README.md#run-a-third-party-host-adapter)

Editing Profileの検証ツールは、実行時とオフラインで試験ケースごとの期待する要求と提案を確認する。ノートの順序と選択、絶対Source Tick、和声範囲の境界、意図的に無効な提案を照合する。

Editing Profileの任意のプレビュー試験では、有効な候補を期待する編集結果と照合し、取り消しまで保存済みプロジェクトと報告されたTool編集のUndo件数が維持されることを確認する。CoreとOSTFPの両方を対象とする。

Editing Profileの任意試験では、プレビュー候補と保存状態を適用前に記録し、保存・再読込とUndoを検証する。適用とUndoの件数とは別に、プレビュー中のUndo件数を試験開始時と比較する。

SDK配布のCIではLinux、Windows、macOSでEditing Profileの標準入出力と両方のプレビューを検証する。別のLinuxジョブが3環境すべてのレポートと出力をオフラインで照合する。

事前宣言を使う任意の参考試験では、両ホストが未宣言の操作を追加した実行時記述子を拒否してから、提案の要求を止める。別の対照試験では正当な絞り込み後も適用・Undoが可能であることを確認する。

Editing Profileの事前照合例は、任意で実行時能力を絞り込む案を評価できる。Toolを起動せずに、追加されたリビジョン・操作と対象の組、緩和されたホスト要件、重複する組を検出する。

Editing Profileの標準入出力の検証では、リビジョン1に対応する事前の宣言と、その対応を外した実行時の記述子を保存する。両参照ホストは編集要求を送らず、CoreとOSTFPのプロジェクト、およびUndoを保持する。

Editing Profileの事前照合例は、ホストもToolも起動せずに保存した能力JSONを読み取る。選択した操作をリビジョン1で評価し、記録済みの実行時記述子と比較できる。

Editing Profileの標準入出力の証跡は実際のdescribe応答を保存できる。オフライン再検証は応答のバイト列を照合し、要求した編集が成立する条件だったかを判定する。

標準入出力のEditing Profile試験は、構造が不正なTool記述子を単体CoreとOSTFPの編集前に拒否する。両参照ホストが同じ構造化診断を返し、プロジェクトのバイト列とUndoを保持する。

Editing Profileの比較ツールは、2つの標準入出力の保存済み記録をそれぞれ検証し、両方の参照ホストでJSON要求・提案、保存した曲データ、Undoの結果を比較する。

Editing Profileの検証は、利用者が指定したローカルToolのスクリプトを2つの参照ホストで実行できる。参照ホストとは別にスクリプトとインタープリターの識別情報を記録し、オフラインで照合できる。

Editing Profileの検証ではJavaScript製Toolに加え、Python製Toolを起動できる。同じJavaScriptとPythonの参照ホストで、両Toolの能力合意、プレビュー、Apply、保存、Undoを確認する。

Editing Profileの標準入出力の検証は共通リビジョンがないToolと、操作の対象が合わないToolを試す。両参照ホストは単体CoreとOSTFPで編集要求を送らず、プロジェクトのバイト列とUndoを保持する。

Editing Profileの標準入出力の証跡は、インタープリターの実行ファイルに加えて起動スクリプトも識別できる。配布ジョブの再検証では、Python参照アダプターのスクリプトを記録済みのハッシュと照合する。

標準入出力のEditing Profile検証は、外部アダプターに試験用Toolの入口を渡せる。SDK配布CIは、この入口を使うPython参照アダプターを起動し、保存済みプロジェクトとUndoの観測をオフライン再検証のために保持する。

標準入出力の任意試験では、Tool編集を保存して再読込した後に競合する別のプロジェクトを保存する。古いUndoから新しいプロジェクトと報告されたUndo件数を保持できるか照合する。移植可能なCIの試験ではCoreとOSTFPを対象とする。

標準入出力のPython参照アダプターはSQLiteにプロジェクトを保存できる。プレビュー中の保存改訂を読み取り、適用とUndoでは改訂を照合してから置き換える。最終チェックポイントは2ホストで比較するために出力する。

移植可能なSQLite参照試験では、閉じたデータベースの証跡を任意で検証できる。実行時とオフライン再検証で、最終改訂、プロジェクトの正確なバイト列、維持された別プロジェクトを確認する。各CI環境はアップロード前に保持ファイルを再検証する。

編集証跡チェッカーはNode.jsの参照ホストをアダプターとして利用できます。Windowsでは、ネイティブVST3の30ケース、3段階のUndo深度、期待される出力を照合しました。レポートには参照ビルドの識別情報が含まれます。 [参照アダプターのコマンド](../examples/sdk/tools-editing/README.md#check-the-adapter-command-with-the-reference-host)

Windowsの両形式で、別プロセスのSQLite書き込みが先にチェックポイントを確定する競合を試しました。競合で拒否された型付き編集はライブ状態を元に戻し、通知も実行可能なUndoも作りません。参照ホストは先に確定した次の改訂を再読込して保存値を一度だけ公開し、新しい編集とZIPを完全に戻すUndoを受け付けます。複数の改訂を取りこぼした場合は、開き直す必要があります。 [保存競合後に読み直す例](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

保存付きの型付きApplyでは、意図的に失ったSQLiteの応答の代わりに、該当するチェックポイントの確定結果を取得します。WindowsのVST3とCLAPで、確定した試行について書き込みと改訂の公開がそれぞれ1回であることを確認しました。確定前の中断ではネイティブ状態を戻し、Undoや通知は作りません。 [保存結果の復旧例](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

保存付きの型付きUndoも、該当する確定結果で同じように復旧します。WindowsのVST3とCLAPで、Undoの保存応答が失われた後も、復元結果の公開が1回であり、元のApplyと保存済みUndoの確定結果を両方取得できることを確認しました。別プロセスはチェックポイントを追加で書き込まずにUndoの改訂を取得します。 [Undoの確定結果の復旧例](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

別プロセスのSQLite書き込みで新しい保存が確定した後、過去のApplyの結果を取得し直すケースも、Windowsの両形式で確認しました。新しいZIPを保持し、古い通知は送らず、次のプレビューまたは編集の前にプロジェクトの再読込を求めます。 [後続保存が確定した場合の例](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

新しいVST3とCLAPのプロセスがSQLite改訂8を開き直し、ビュー改訂1のProject Syncインスタンスを新たに開始して、SQLite改訂9と10へ保存を続けます。再読込したホストは旧インスタンス宛ての提案を拒否し、Undoで再読込時のアーカイブをバイト単位で戻します。 [再読込の例](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

型付き編集の保存チェッカーは、VST3・CLAPのチェックポイントアーカイブをJavaScriptで再検査します。デバイスごとに、Pythonが実行した17工程とJavaScript側で、アーカイブの識別情報、パラメーター値、ビューの改訂、通知の結果が一致しました。再読込後の新しい接続も確認範囲に含まれます。 [言語間の再現試験](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

WindowsのネイティブVST3 Project Syncプローブは、型付き編集の17工程ごとに両言語のビューのバイト列を再生します。動作中の2つの試験用Toolは、再読込時に購読を差し替え、終了した購読からの通知や、要求した改訂より古い応答を拒否します。重複や拒否の要求で追加のスナップショットは読み取りません。 [型付き編集のネイティブ保存試験](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

保存済みスコアと音声素材を含むプロジェクトの例では、ネイティブVST3 Project Syncプローブを使い、JavaScriptとPythonの参照ホストが記録したビューを比較します。Windowsで、独立した再読込時の新規購読、アーカイブとWAVの保持、終了した購読の権限の拒否を確認しました。 [ネイティブProject Syncのビルドと再現試験](../examples/sdk/tools-editing/README.md#verify-the-native-project-sync-binding)

音声素材を含む保存プロジェクトの再現試験では、Undo後に遅れて到着した応答、権限範囲内のビュー作成が失敗した後の再試行、ベロシティ編集へ分岐したプロジェクトを両SDKで開き直す手順を記録しています。参照試験は、復元したチェックポイントの完全一致と、再読込時に新しい購読ごとにビューを1回だけ取得することを確認します。 [復旧と再読込](../examples/sdk/tools-editing/README.md#handle-delayed-notifications-and-retry-undo)

WindowsのCLAPスイッチ試験は、動作中の真偽値パラメーターについて両SDKの判定を確認します。確定した編集でステレオ出力がミュートになります。Undoは元のバイト列とサンプルを復元し、新規インスタンスは保存済みのミュート状態を開きます。 [真偽値の再現試験](../examples/sdk/tools-editing/README.md#apply-and-undo-a-boolean-clap-switch)

WindowsのVST3スイッチ試験は同じ真偽値の提案を使い、モノラルの音声を確認します。クラスの識別情報とバイナリー状態はVST3固有です。 [2形式の真偽値の再現試験](../examples/sdk/tools-editing/README.md#apply-and-undo-a-boolean-clap-switch)

WindowsのCLAPとVST3の選択肢試験は、共通の3つの安定IDを各ネイティブ列挙値に対応づけます。両SDKで判定を検査し、ネイティブプローブでCLAPのステレオ出力、VST3のモノラル出力、Undo、保存状態の復元を確認します。 [選択肢の再現試験](../examples/sdk/tools-editing/README.md#apply-and-undo-a-clap-choice)

真偽値と選択肢の試験では、4言語の閲覧版に同じ実行コマンド、VST3のビルドフラグ、固定の提案IDを掲載しています。Windowsでは保存済みのスイッチを復元した後のゲインがゼロになり、保存済みの選択肢を復元した後は200%になることを確認しました。 [各言語版の試験手順](../examples/sdk/tools-editing/README.md#apply-and-undo-a-boolean-clap-switch)

両SDKは、ホストが発行したレンダーブロック用の型付きステップオートメーションを検証します。共通の26ケースは、オフセット、改訂、ブロック識別子、書き込み権限から独立したオートメーション権限を確認します。検査はネイティブ処理へ渡す前に行います。 [オートメーション提案](../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

CLAPゲイン試験では、確認済みの2点の変更計画を4フレームのステレオブロックへ渡し、サンプルオフセットと最終ゲインを照合します。参照試験では、権限取り消し済み、使用済みブロック、古いネイティブゲインの場合も検査します。 [ネイティブオートメーション試験](../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

VST3のオートメーション試験は、検証済みの同じ計画をネイティブのパラメーターキューに渡し、CLAPの左チャンネルと一致することを確認します。プローブは前のブロックから保持したゲインも照合し、後続の点が無効なら出力を変更する前に拒否します。独立したプラグインとホストでのネイティブ動作は未検証です。 [2形式のオートメーション試験](../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

保存レーンの試験は、両SDKで同じOSTFPを開き直し、ネイティブデバイスIDごとに正規化したステップ値を評価し、テンポ変更をまたいだ正確なフレーム位置を計算します。アダプターは各ネイティブ試験モジュールで同じゲイン計画を生成します。ブロック終端の点はそのブロックに含めず、丸めで同じフレームに重なる点は拒否します。 [保存レーンの再現試験](../examples/sdk/tools-editing/README.md#render-a-saved-device-automation-lane)

両SDKは未使用のSource Tickに正規化した点を1つ挿入し、既存の点と無関係のパッケージ内ファイルのバイト列を保持します。Windowsではサンプルフレーム2に挿入した値、CLAPのレーンが変わらないこと、保存競合の前後でUndoが元の状態を正確に復元することを確認しました。 [挿入の例](../examples/sdk/tools-editing/README.md#insert-a-saved-device-automation-point)

両SDKは既存の数値デバイスのステップ点を1つ削除し、前後のJSONトークンを保持します。WindowsのVST3とCLAPは削除後も直前のゲインを保持し、Undoは元のZIPとVST3の出力音を復元します。レーンの最後の1点を削除しようとすると書き込み側が拒否します。 [削除の例](../examples/sdk/tools-editing/README.md#remove-a-saved-device-automation-point)

WindowsのVST3 Tool試験では、保存済みの点を削除する機能を交渉し、両SDKと同じ対象範囲の提案を返します。同時に点を変更する要求が先に確定すると、確認済みの削除提案は適用できません。新しい削除提案は確定でき、Undoは先に確定したZIPを完全に復元します。 [削除提案の再現試験](../examples/sdk/tools-editing/README.md#request-removal-of-a-saved-device-point)

両SDKとWindowsの2つのVST3 Tool試験モジュールで、点の削除に関する12の永続チェックポイントを通じて、許可範囲内の点のビューを再現しました。Previewや拒否された提案では追加のスナップショットを読みませんでした。 [削除時の同期試験](../examples/sdk/tools-editing/README.md#sync-removal-of-a-saved-device-point)

Windowsの保存済みオートメーションチェッカーは、オートメーション対応のVST3ゲイン試験モジュールとCLAPゲインモジュールを使い、必要に応じてVST3ネイティブ提案とProject Syncのプローブも使います。4言語の閲覧版は同じコマンドを掲載し、ライブ音声、保存済みZIP、購読側のビューを区別します。 [保存済みオートメーションのガイド](../examples/sdk/tools-editing/README.md#edit-and-undo-a-saved-device-automation-point)

保存済みポイントへの挿入試験は、専用のホスト機能を交渉し、固定したZIPで対象Tickが空いていることを求めます。TypeScriptとPythonはバイト単位で同じ提案を生成します。別のSQLite書き込みが同じTickに先に確定すると、競合に負けた挿入操作にUndoは作られず、そのTickへの新しい挿入要求も拒否されます。 [挿入提案の再現試験](../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)

WindowsのVST3 Tool試験モジュールは挿入機能を公開し、両SDKとバイト単位で同じ範囲付き提案を返します。参照ホストは、このネイティブ提案をSQLiteでの確定、競合、Undoの試験に使います。Toolは無関係のレーンや既存点の置換を指定する文脈を拒否します。 [ネイティブ挿入提案](../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)

両SDKは、保存済みレーンへの挿入で、確定した場合と変更されなかった場合を含む13工程を再現します。Windows上の2つのVST3 Toolが同じ権限範囲のビューを読み、Undo後に点が空いていることと、同じTickで先に確定した保存値を確認します。拒否された提案と重複通知で追加の読み取りは発生しません。 [挿入時の同期試験](../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)

同じ試験では両SDKで5つのブロック開始位置を比較し、前区間から引き継いだゲイン、開始境界の変更点、イベントのない区間を確認します。最初の区間はネイティブ試験モジュールでレンダーします。 [ブロックの比較](../examples/sdk/tools-editing/README.md#render-a-saved-device-automation-lane)

隣接区間の試験は、各形式について同じネイティブインスタンスで3ブロックをレンダーし、プロセッサーが実際に引き継いだ値を照合します。境界イベント、イベントのないブロック、第2ブロックで古いゲインを拒否するケースを含みます。 [隣接する区間](../examples/sdk/tools-editing/README.md#render-a-saved-device-automation-lane)

Windowsの保存レーン再生試験は、用意したゲイン50%の状態を新規インスタンスで復元してから、サンプル2を起点に再生するケースも扱います。両形式で音声を照合し、未準備・古い・別の形式の状態をレンダー前に拒否します。確認範囲は過去の信号に依存しない試験用ゲインです。 [再生位置を移動する試験](../examples/sdk/tools-editing/README.md#render-a-saved-device-automation-lane)

4言語の閲覧版では、提案の時間軸とネイティブ音声のサンプル時間軸の違い、Source Tick 2でのテンポ変更、保存レーンの途中から再生する手順を説明しています。 [オートメーションの手順](../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

TypeScriptとPythonは、既存の数値デバイスのステップ点の変更を準備できます。参照試験では、他のパッケージ内ファイルがバイト単位で変わらないこと、ネイティブ出力が更新されること、確定値の読み戻し、別プロセスからのUndoで元のバイト列に戻ることを確認します。 [保存済みの点を編集するAPIと例](../sdk/API_REFERENCE.md#replace-a-saved-device-automation-point)

保存済みの点の参照編集では、永続化する操作を別途交渉し、エンコーダーのバイト列を比較します。現在の権限と改訂を確認し、チェックポイントの保存競合も試します。条件付きの確定とUndoはPythonホストが管理します。 [保存操作の交渉](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#negotiating-a-persisted-edit)

両SDKのProject Sync参照試験は、SQLiteで確定したチェックポイントから許可範囲内の保存済みの点をビューとして再生します。エディターはCLAPの選択を維持しながらVST3の点を裏で更新し、そのビューの権限を取り消せます。確定とUndoは通知を送り、競合で拒否された編集は追加の通知を送りません。 [保存済みの点の同期](../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

Windowsの参照コマンドは、VST3ネイティブ提案のプローブとProject Syncのプローブを一緒に実行します。4言語の閲覧版では、保存した改訂とゲインを、観測したProject Syncの通知と区別して示します。 [同時に検証するコマンド](../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

WindowsのVST3 ABIプローブは、保存済みの点に関する各SDKの7工程の証跡を2つのToolインスタンスで再生します。ビューのバイト列、対象範囲の失効、遅延応答、スナップショット読み取り回数を照合します。 [ネイティブでの保存点同期](../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

Windowsのプロファイル試験モジュールは、共通VST3 Tool ABIを通じて保存付き編集の提案を生成します。応答は両SDKのエンコーダー出力と一致し、ホストの保存、音声、Undoの試験に使われます。 [VST3提案の再現試験](../examples/sdk/tools-editing/README.md#request-a-saved-point-edit-from-vst3)

保存済みの点の試験は、競合したCLAP側の保存が確定した後と、バイト単位で復元するUndoの後にネイティブ提案を取り直します。両SDKで、確定・拒否を含む7つの状態を比較し、ネイティブ出力で別のレーンが保持されたことを確認します。 [改訂と音声の比較](../examples/sdk/tools-editing/README.md#request-a-saved-point-edit-from-vst3)

WindowsのVST3プローブは、各SDKの独立した7工程の更新証跡を再生します。競合と古い要求の再送では追加のスナップショットを読みません。改訂2から5の確定に応じて2つのToolインスタンスが更新されます。 [ネイティブの競合・更新試験](../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

SDK 0.5.0では、Core 6.0.0の有限の演奏順検索で、トラックごとの固定演奏と明示的な無音を扱えます。未解決のopen Part、未指定トラック、Clip Choicesを含む照会で返る診断と、対応する言語・版を記載しています。 [API契約](../sdk/API_REFERENCE.md#read-a-finite-visit-note-window) · [スコアと図解](../../../guides/ja/score.md#visit-parts)

SDK 0.4.0のTypeScript/JavaScript・Pythonは、Core 6.0.0の固定・有限プランで、演奏位置に重なるノートを元ノートに対応づけます。Visit別Comp、明示的な無音、連続するSectionとカットを扱います。Part別の実現方式、Clip Choices、ライブ演奏、外部エンジン、C++・Rustの同等APIは継続課題です。 [範囲と診断](../sdk/API_REFERENCE.md#read-a-finite-visit-note-window)

公開APIは、言語ごとの目的別索引から探せます。図は選択区間、発音、ベロシティ、コード、テンポ、PCMの変化を示します。 [SDK 0.3.0の目的別APIリファレンス](../../../../sdk/reference/README.ja.md)

SDK 0.3.0のTypeScript・Pythonは、単体Core 6.0.0の保存済みノートをSource Tickで抽出します。共通スコアで24ケースを検証しています。C++とRustのプレビューには、それぞれ独立した対応範囲があります。 [言語別API](../../../../sdk/reference/README.ja.md) · [契約](../sdk/API_REFERENCE.md#read-a-core-note-window)

SDK 0.2.0の両言語は、単体Lite 1.0.0で指定区間に重なるノートを取得します。曲全体を上限付きで展開し、Source Tickの開始・終了、クリップID、ノートID、MIDIピッチ、任意のベロシティを返します。Coreの複数トラック、Compの選択、演奏順はこの対応範囲外です。 [図解](../../../guides/ja/score.md#note-window) · [API](../sdk/API_REFERENCE.md#read-a-lite-note-window)

6.0のDistributed Session 0.8、Generation 1.2.0、Reproducibility 1.1.0の読込では、役割・版・Scoreとの結合、生成のアクティブIDと素材宣言、Snapshotの権限者、明示的な素材束縛を確認します。両Validatorの `--auto` と `--candidate` は新しい役割の組み合わせを開き、履歴のない生成用ZIPの音楽状態と再現性の参照グラフを確認します。全イベントを適用するセッションエンジン、生成モデルの実行、全主張の実測は、この読込試験の確認範囲外です。 [独立した作成例](../../../../examples/sdk/full_companions.py)

Generation Contextの宣言またはスナップショットの検査が失敗したときは、特定できた同梱文書とJSON Pointerを返す。 [生成スナップショットの診断例](../examples/sdk/validator-diagnostics.ja.md#generation-context-validation)

C++・Rustの開発プレビューでは、単体Core 5.4.0と6.0.0のリソースを識別できます。ホストはユーザーが指定した録音を保存済みのダイジェストと照合し、ダイジェストがなければ実測した識別情報を保持できます。 [C++](../sdk/cpp/README.md) · [Rust](../sdk/rust/README.md)

JavaScriptとPythonの開発版SDKは、Portable DSP 1.0.0と1.1.0の固定tanhサチュレーションをレンダーします。11の参照ケースは両版を対象に、伝達曲線、ステレオのチャンネル分離、ドライ・ウェットのミックス、一部フレームの処理を確認します。この処理はオートメーションとオーバーサンプリングを扱いません。 [PCM](../../../guides/ja/audio.md#soft-saturation) · [JSON](../../../../sdk/fixtures/serial-tanh.json)

TypeScript/JavaScript・Pythonの開発版SDKは、Portable DSP 1.0.0と1.1.0の直列グラフで固定の正規化バイクアッドをレンダーします。共通試験ではインパルス、ステレオ、サブノーマル値、数値異常を対象に、両版のfloat64出力を厳密に比較します。 [インパルス応答](../../../guides/ja/audio.md#biquad) · [API](../sdk/API_REFERENCE.md#render-a-serial-portable-dsp-graph)

両SDKのRendering入口から既存の直列PCMレンダーを呼べる。FIRの例では、隔離インストールしたnpmとwheelから機能別インポートを使い、同じインパルス応答を再現する。 [Renderingの機能別入口](../sdk/API_ARCHITECTURE.ja.md#rendering-entry-points)

同じ直列レンダラーは両プロファイルで、チャンネル間で共有するインラインカーネルを使ったFIR畳み込みに対応します。共通試験ではfloat64出力の完全一致、タップ順、インターリーブされた各チャンネルの履歴、処理上限の境界を確認します。 [FIRのインパルス応答](../../../guides/ja/audio.md#inline-fir) · [テストベクトル](../../../../sdk/fixtures/serial-inline-fir.json)

直列レンダラーは両プロファイルで、OSTFPを介して紐付けた有限のbinary64値から成るFIRリソースにも対応します。レンダー前に、宣言された種類、係数の個数、実ファイルのバイト列を確認します。 [リソースの紐付け](../../../guides/ja/audio.md#resource-fir) · [テストベクトル](../../../../sdk/fixtures/serial-resource-fir.json)

両プロファイルは、内容を固定したProduction SessionでaudioSource素材に紐付けたPCM16 WAVの範囲も処理できます。レンダラーは畳み込み前にサンプルレート、チャンネルの対応、読み取り可能なフレーム数を検査します。 [WAVの範囲を示す図](../../../guides/ja/audio.md#wav-fir) · [テストベクトル](../../../../sdk/fixtures/serial-wav-fir.json)

WAVを係数に使うFIRの例は、`--candidate` で6.0候補OSTFPを明示的に開けます。Windowsでは、元の5.4 OSTFP、候補版、5.4互換出力のすべてで、両SDKがテールを含む同一のFloat64サンプルを返しました。別のパラメーター付きフィードバックグラフは、両レンダラーが `SDK.UNSUPPORTED_FORMAT` と診断しました。 [5.4互換出力と再生](../../../guides/ja/audio.md#wav-fir-projection)

両プロファイルは、PCM24のパック形式のWAV範囲を読み込めます。拡張形式では有効ビット数がコンテナ幅と等しいものを含みます。試験ではPCM16とPCM24の等価な応答、符号付きの最大値と最小値、非対応の有効ビット幅を確認します。 [PCM24の例](../../../guides/ja/audio.md#wav24-fir) · [テストベクトル](../../../../sdk/fixtures/serial-wav24-fir.json)

両プロファイルは、符号付き整数PCM32のWAV範囲を読み込めます。サンプルでは、等価なPCM16・PCM24・PCM32の範囲を比較し、符号付きPCM32の最小値と最大値を示します。 [PCM32の例](../../../guides/ja/audio.md#wav32-fir) · [テストベクトル](../../../../sdk/fixtures/serial-wav32-fir.json)

両FIRレンダラーは、従来形式または拡張形式のメタデータを持つ、有限のIEEE Float32値から成るWAV範囲も読み込みます。振幅が1を超える値と、選んだオフセットにある非有限値を検査します。 [Float32の例](../../../guides/ja/audio.md#float32-fir) · [テストベクトル](../../../../sdk/fixtures/serial-wav-float-fir.json)

音声素材を使うFIRの経路は、符号なしPCM8 WAVも読み込みます。サンプルでは符号なし値のバイアス、2チャンネルで共有するモノラルカーネル、データチャンクが奇数バイトのときに付くRIFFの埋め合わせバイトの扱いを確認します。 [PCM8の例](../../../guides/ja/audio.md#pcm8-fir) · [テストベクトル](../../../../sdk/fixtures/serial-wav8-fir.json)

直列レンダラーは、フレームごとに1つのサンプルピークリミッターのゲインを全チャンネルへ適用します。共通テストベクトルは、先読みなし、リリース、ゲインと遅延の組み合わせ、数値異常後も完全なフレームだけを返すことを検証します。 [Portable DSP](../../../guides/ja/audio.md#sample-peak-limiter)

上限内の正の先読みを使い、全チャンネル共通のサンプルピークリミッターでレンダーできます。

入力信号を検出に使い、設定が固定されたチャンネル連動コンプレッサーでレンダーできます。 [Portable DSP](../../../guides/ja/audio.md#linked-compressor)

ストリーミングでDC成分を除去する一次ハイパスを設計し、インストール済みのC++ Biquadで処理できます。 [独立Portable DSP](../sdk/portable-dsp/README.md#streaming-dc-block)

単体C++のヒープ試験は、Delay準備中の割り当てと解放を確認し、処理スレッドで準備済みのゲイン、Delay、biquad、FIR、コンプレッサー、先読みリミッター、正弦波ボイスプールを検査します。 [単体ビルドと試験](../sdk/portable-dsp/README.md#build-and-run)

独立Portable DSPのC++ライブラリと共有C ABIのプレビューでは、中心周波数、Q、正負のdBゲインからベルEQも設計できます。単体のPythonサンプルは、返された係数をインストール済みCライブラリで適用します。Windowsでは中心周波数の応答、0 dBでの正確なバイパス係数、無効な設計入力の処理、ブロックサイズに依存しないFloat32出力を確認しました。 [ピーキングEQの例](../sdk/portable-dsp/README.md#boost-or-cut-one-frequency-band)

独立ライブラリのC++と共有Cプレビューでは、中心周波数とQからノッチフィルターも設計できます。WindowsでPythonの利用例を60 Hzと120 Hzの合成トーンで検証しました。応答が安定した後のゲインは、それぞれ−153.6281 dBと−0.0765 dBでした。処理ブロックサイズを変えてもFloat32出力は一致しました。 [ノッチフィルターの例](../sdk/portable-dsp/README.md#remove-a-narrow-tone-with-a-notch-filter)

単体PCM16 WAVのCLIと任意のローカルMCPアダプターでも、このノッチフィルターを使えます。Windowsの48 kHzステレオ試験では、安定後の60 HzチャンネルのRMSが75 dBを超えて低下し、120 Hzチャンネルの変化は−0.076 dBでした。ブロックサイズを変えても、CLIとMCPのWAVはバイト単位で一致しました。インストール済みDLLにノッチ設計のエントリーポイントがない場合、MCPは操作を公開しませんでした。 [WAVとMCPの例](../sdk/portable-dsp/README.md#apply-the-notch-to-a-wav-or-over-local-mcp)

OSTFPでの比較例は、単体ライブラリで設計したノッチ係数を既存のSerial Biquadに保存できます。Windowsでは両SDKのFloat64レンダーが一致し、Float32に丸めると単体C ABIの結果にも一致しました。両Validatorの診断件数はゼロでした。 [OSTFPでの比較](../sdk/portable-dsp/README.md#peaking-eq-biquad-project)

単体C++ライブラリとC ABIのプレビューでは、中心周波数とQからピークゲインが1のバンドパスも設計できます。Windowsのネイティブ試験は直流とナイキスト周波数で応答がゼロであることを検証し、Pythonの利用例は1200 Hzの通過、6000 Hzの減衰、ブロックサイズを変えても出力が一致することを確認しました。WindowsではPCM16 WAVのCLIとローカルMCPの出力がバイト単位で一致し、1200 Hzで0.000 dB、6000 Hzで−28.099 dBでした。ライブラリに新しい設計関数がなければMCPはこの操作を公開しません。 [バンドパスの例](../sdk/portable-dsp/README.md#isolate-a-frequency-band) · [WAVとMCP](../sdk/portable-dsp/README.md#apply-the-band-pass-to-a-wav-or-over-local-mcp)

OSTFPでの比較例は、1200 Hz・Q 5で設計した係数もSerial Biquadに保存します。Windowsでは両SDKのFloat64出力が一致し、Float32に丸めた結果は単体C ABIとも一致しました。両Validatorの診断件数はゼロでした。 [バンドパスのOSTFP例](../sdk/portable-dsp/README.md#band-pass-biquad-project)

ベルEQ、ノッチ、バンドパスのWAVコマンドとローカルMCP操作は、パック形式のPCM24も受け付け、入力のビット幅を保持して `sampleBits: 24` を返します。Windowsのモノラル試験では、バンドパス出力がCLIとMCPでバイト単位で一致すること、PCM16の量子化刻みより小さい入力、奇数長RIFFの埋め合わせ、ゲイン0のバイパス、ノッチの減衰、切り詰められた出力を書き出さないことを検証しました。 [WAVでの使い方](../sdk/portable-dsp/README.md#apply-the-band-pass-to-a-wav-or-over-local-mcp)

ハイパスとローパスのWAV CLI・MCP操作も、パック形式のPCM24を保持します。Windowsのステレオ試験は、ブロックサイズを変えても同じ出力になることを確認しました。PCM16の量子化刻みより小さい正負のDC成分は、ローパスでは保持され、ハイパスでは除去されました。 [カットオフフィルターをWAVに使う](../sdk/portable-dsp/README.md#apply-a-low-pass-to-a-pcm16-or-pcm24-wav)

Python 3.12以降では、単体WAV用の5つのフィルターが、32ビットコンテナに24有効ビットを格納した拡張PCMを受け付け、パック形式のPCM24を書き出します。Windowsのバンドパス試験では、CLIとMCPの両方で、等価なパック形式の入力の出力と一致しました。全ビットを使うPCM32、未使用ビットが0でない入力、途中で切れた入力は拒否し、出力を公開しませんでした。 [24-in-32 WAV入力](../sdk/portable-dsp/README.md#filter-24-bit-recordings-stored-in-a-32-bit-wav)

フィルターと単体WAVのMCPアダプターは、任意のツールメタデータで入出力のエンコード情報を公開します。Windowsのプロトコル試験は、パック形式、入力専用の24-in-32形式、読み取り専用の検査操作のメタデータを照合しました。 [WAVの対応形式を取得する](../sdk/portable-dsp/README.md#discover-input-and-output-wav-formats)

単体PCM16 WAVとローカルMCPは同じ設計を適用でき、指定した中心周波数、Q、ゲインを返します。Windowsで1200 Hzの+6.000 dBと6000 Hzの+0.241 dBを測定し、ブロックサイズが異なってもCLIとMCPの出力がバイト単位で一致することを確認しました。インストール済みCライブラリが設計関数と処理関数の両方を公開する場合に限り、アダプターはEQを公開します。 [WAVのEQとMCP](../sdk/portable-dsp/README.md#apply-a-bell-eq-to-a-pcm16-wav)

ネイティブの正規化係数を既存のOSTF文書の `biquad` ノードで再利用できます。Windowsでは同じ有限値の入力に対し、両SDKのFloat64バイト列が一致し、Float32に丸めたバイト列は独立ランタイムとも一致しました。 [プロジェクト内Biquadとの比較](../sdk/portable-dsp/README.md#high-pass-biquad-project)

同じプロジェクト比較では、ネイティブで設計したベルEQを既存の `biquad` ノードに保存し、両SDKで開き直します。WindowsではValidatorの診断がゼロで、直列Float64出力が両SDKで一致し、独立ネイティブランタイムとはFloat32バイト列が一致しました。この試験で、中心の1200 Hzに+6.000 dB、6000 Hzに+0.241 dBを測定しました。 [ピーキングEQのプロジェクト例](../sdk/portable-dsp/README.md#peaking-eq-biquad-project)

4言語の閲覧版は、同じハイパスについて、C ABIの準備、Pythonでの処理、WAVコマンド、ローカルMCPの要求、実測したPCM16の範囲を掲載しています。 [閲覧ガイド](../sdk/portable-dsp/README.md#streaming-dc-block)

承認済みの最初のSDK実装では、TypeScript/JavaScriptとPythonが単体Core 6.0.0で4小節のハーモニーをオフライン生成します。同じ候補検査は呼び出し元が指定したProviderを受け付け、確認用の別スコアを作成できます。既存OSTFPの範囲付き編集は、2つの入力の識別情報を照合し、互換性のあるProduction Sessionの参照を更新して添付を保持します。外部AIとの実通信は別の開発項目です。 [オフラインHarmonyのAPIと例](../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

Harmonyの4小節生成には、選択範囲に適用される3/4・4/4・6/8の拍子を使う。選択範囲の前後には別の拍子を置ける。CoreとOSTFPへ反映するときにテンポと拍子の宣言を保持する。

両SDKはHarmony、Melody、Bass、Rhythm、Phraseの小節境界を、有効な拍子の変更位置からSource Tickで求めます。保存した `timeline.barOrigin` は表示上の小節番号に反映され、生成結果をスコアに反映するときも保持されます。480 PPQの3パートの例では、4/4のイントロに続くTick 1920から3360までの6/8の小節を使います。

`offline-harmony-3-4` はSource Tick 0に固定の3/4拍子を指定し、1小節にコードを1つ置きます。両言語のサンプルは `--waltz` を受け付け、生成したプロジェクトを開き直します。

`offline-rhythm-6-8` は複合拍子1小節に対応します。既定のパターンはキックとスネアを8分音符のステップ0と3に置き、ハイハットをステップ0から5に置きます。独自のProviderにも明示した6/8拍子と同じ6ステップのグリッドを渡します。

`offline-harmony-6-8` は固定の6/8拍子で、各1小節のコードを4つ生成します。Providerには各小節について4分音符3つ分のSource Tickを渡します。保存する拍子は6/8のままです。

`offline-harmony-ending` は、4小節の範囲で主和音、第5度の和音、または変格終止で曲を結びます。両SDKは指定した終止形を独自のProviderに渡し、生成時と保存用スコアに反映する時に必要な和音の度数を検証します。

`offline-harmony-seed` は符号なし32ビットのシードから再現可能なパターンを選びます。シードはProviderのコンテキストで利用でき、生成結果をスコアに反映する際に検査されます。組み込みパターンは、シード付きの要求にエンジン版 `2` を返します。

`offline-harmony-minor` は音名の綴りを指定した主音を基準に、自然短音階のハーモニーを生成します。SDKは音階内の和音の音程を求め、要求した旋法が記述済みのKeyと、生成区間に重なるHarmony Scaleに一致することを確認します。この操作では第5度の和音は短三和音です。

`offline-harmony-harmonic-minor` は第7音を半音上げ、第5度に長三和音を使います。4小節をCoreに反映する処理とProvider契約は共通です。記譜上のKeyは短調のままで、該当区間に重なるHarmony Scaleの宣言は、要求した音の集合と一致する必要があります。

`offline-melody` は、三和音の構成が記述された固定4/4拍子の1小節にある、既存の空のメロディーClipを対象にします。TypeScriptとPythonのSDKは内蔵処理または呼び出し元が指定した音高の選択を使えます。Coreの入力を厳密に照合し、対象のNote配列以外のデータをバイト単位で保持します。 [メロディーAPIと実行例](../sdk/API_REFERENCE.md#generate-a-melody-in-an-existing-clip)

`offline-melody-3-4` は固定3/4拍子の1小節で同じClip・Chordの検査を行い、4分音符3つを返します。Providerに渡す任意の拍数は3です。

`offline-melody-6-8` は、小節全体をカバーする構造化された三和音と偶数のPPQを使い、付点4分音符2つを返します。独自のProviderには拍子と正確な拍の長さを渡します。960 PPQの試験では記述済みの6/8拍子をそのまま保持し、両SDKの出力がバイト単位で一致しました。スコアだけを入れたOSTFPを開き直した場合も同じです。 [メロディーAPI](../sdk/API_REFERENCE.md#generate-a-melody-in-an-existing-clip)

ルーティングだけを持つProduction文書付きの既存OSTFP 2.0にも、両SDKで同じ候補を反映できます。Windowsでは2つの入力成果物を照合し、両SDKのアーカイブがバイト単位で一致すること、対象範囲のルーティングと添付が保持されること、Audio Modelの確認が必要なら処理が拒否されることを検証しました。 [既存プロジェクトの例](../../../../examples/sdk/melody-routing.ostfp)

`offline-bass` は、単体Core 6.0の既存の空のメロディーClip 1つに3つのNoteを生成して反映します。両SDKは、記述されたルートと第5音を検証し、480 PPQの出力試験データを共用します。呼び出し元のProviderは、同じ3つの位置で対象の音高から選べます。 [ベースAPIと実行例](../sdk/API_REFERENCE.md#generate-a-bass-phrase-in-an-existing-clip)

`offline-bass-3-4` は固定3/4拍子でNoteを2つ生成します。組み込みProviderはルートを2拍、第5音を1拍使います。独自のProviderは、その2つの位置に置く音高を選べます。

`offline-bass-6-8` はルートと記述済みの第5音を、付点4分音符2つ分の位置に置きます。両SDKは、その2つの位置に外部からProviderを指定できます。PPQは偶数が必要です。

`offline-rhythm` は、既存のDrum Trackと空のClip 1つで、宣言済みの3つのSound Slot IDを対象に打音を生成して反映します。両SDKはキットに含まれること、一意性、候補が現在も適用可能なことを確認します。共通例には異なるスロットの同時打音を含む12イベントがあります。 [リズムAPIと実行例](../sdk/API_REFERENCE.md#generate-a-drum-pattern-in-an-existing-clip)

`offline-rhythm-3-4` は8分音符6ステップを使い、異なる打音を最大18件まで扱います。組み込みProviderは3つのスロットに9件の打音を配置します。

JavaScriptとPythonのHarmony例は、サイズ上限を設けたローカルのJSON通信で、同じ独立ワーカーを呼び出します。両方とも元のCoreをホスト内に保持し、既存のProvider経路でワーカーが返した度数を検証します。Windowsで、出力Coreのハッシュが一致することと、同じ4つの失敗条件を検証しました。 [ローカルHarmony Providerの例](../../../MUSIC_GENERATION_ENGINE.ja.md#local-harmony-provider)

ローカルの例では、通信版2を指定すると固定の拍子も送信できます。両ホストの既定は版1です。独立ワーカーは同じ小節の長さでも3/4と6/8を区別でき、同梱ワーカーはどちらの通信版でも同じ識別情報のスコアを生成しました。 [拍子を送る通信形式](../../../MUSIC_GENERATION_ENGINE.ja.md#local-harmony-provider)

試聴例は、承認済みのCoreのコードをアプリケーションスクリプトで絶対フレーム位置のノートイベントに変換し、独立したポリフォニックレンダラーで処理します。Windowsでは、一定テンポでも小節途中でテンポを変えた場合でも、開始フレームとリリース境界が正確で、処理ブロックの分け方を変えてもWAVの識別情報が一致することを確認しました。 [ハーモニー試聴の例](../../../MUSIC_GENERATION_ENGINE.ja.md#audition-generated-harmony)

`offline-phrase` は、記述済みの1小節の異なるTrackに対してMelody・Bass・Rhythmの3候補を生成し、まとめて反映します。両SDKは同じ元のCoreで各候補を検証し、1つにまとめた結果を返します。検証に失敗した場合やバイト数の上限を超えた場合は、元のCoreを維持します。 [フレーズAPIと実行例](../sdk/API_REFERENCE.md#generate-and-apply-one-three-part-phrase)

`offline-phrase-3-4` は、固定3/4拍子のパターンを1小節に組み合わせます。単体サンプルは、3パートを通じて計14ノートを読み直します。

`offline-phrase-6-8` は、4で割り切れるPPQで、メロディー2音、ベース2音、ドラム8打音を組み合わせます。両SDKの単体Coreの出力はバイト単位で一致し、スコアだけを入れたOSTFPを開き直した場合も同じスコアを取得できました。

2小節をつなぐ処理と独立Portable DSPによる試聴は、固定6/8拍子にも対応します。両SDKはリード4音、ベース4音、ドラム16打音について、バイト単位で同じCoreを生成します。音高付きノートとドラムの発音イベントをレンダーした結果、ブロック長を2通りに変えても同じステレオWAVになりました。 [6/8の試聴](../../../MUSIC_GENERATION_ENGINE.ja.md)

4小節の作曲例は、6/8拍子に固定したCoreテンプレートも受け付けます。両SDKは同じシードから同じ4つのコードを生成して配置します。独立した試聴処理は48 kHzでステレオ288000フレームをレンダーし、ブロック長を2通りに変えてもWAVのバイト列が一致しました。 [6/8の4小節例](../../../MUSIC_GENERATION_ENGINE.ja.md#audition-four-bars-in-68)

4/4のイントロと後続の3/4区間がある曲で、作曲サンプルはSource Tick 1920から7680までの6/8の4小節を書き込む。Windowsでは、両OSTFPを開き直して同じCoreバイト列を得た。保持したProductionのミキサー経路と添付ファイル、更新したダイジェストも照合した。 [拍子変更の例](../../../../examples/sdk/composition-mixed-meter.ostf)

両SDKで、プロセス内のHarmony Providerに、固定のソース拍子をコンテキストとして渡します。以前の候補に拍子の記載がなくても読み込めます。拍子が記載されていて一致しない候補は、適用するときに拒否されます。 [Harmony API](../sdk/API_REFERENCE.md)

4小節のアプリケーション例は、生成したHarmony Chordを1つずつ既存の1小節Phrase操作に渡します。インストール済みの両SDKで、既定値とシードを使う作曲、出力バイトの一致、最終小節での失敗を検証します。準備した小節境界にある0以外のSource Tickからも生成できます。両SDKでイントロ後に同じ4和音とパートを生成し、イントロの和音とノートを保持しました。既存部分との重複や小節途中からの要求は拒否しました。条件を満たす準備済みClipは、任意のIDを持ち、小節より前から始められます。両SDKはClip内の相対タイミングを保持し、対象が曖昧ならスコアを作成しません。呼び出し元がTrackとドラムスロットのIDを指定でき、選んだTrackのキット割り当てを保持します。両SDKで独自ルーティングを確認し、キットにないスロットや重複Track IDを拒否しました。単体試聴CLIとMCPの例にも同じ割り当てを渡せます。Windowsでは全Track・ドラムスロットの名前を変えた後、両レンダー経路でノートイベントとWAVのバイト列が一致することを確認しました。 [オフライン作曲](../../../MUSIC_GENERATION_ENGINE.ja.md#compose-four-bars-offline) · [イントロの後に作曲する](../../../MUSIC_GENERATION_ENGINE.ja.md#compose-after-an-intro)

オフライン作曲例は、既定・代替どちらのクリップにも有効・空・小節全体を覆う条件を適用する。代替は候補が1つの場合に選び、対象小節の同じトラックに既存ノートがある場合はSDKが生成を拒否する。

4小節の作曲例は、`--clip-map` でメロディー・ベース・ドラムのクリップIDを小節ごとに指定できる。未指定の小節は通常の選択規則で選び、指定したクリップも対象トラックと小節の条件を検証する。

4小節の作曲例は、同じパートの明示指定に重複したクリップIDがあると生成前に検出し、該当する両方の小節を表示します。

クリップの自動選択では、同じパートの後続小節に明示指定されたクリップを予約します。

Portable DSPの試聴試験では、2小節にまたがるメロディーのクリップを第2小節向けに指定して保存したOSTFPを開き直します。第2小節のイベントとPCM24 WAVを通常のクリップ配置と比較し、保存したルーティング、スコアのダイジェスト、添付ファイルも確認します。

フレーズ試聴クライアントは、ファイル名、フレーム数、サンプルレート、チャンネル数、PCMビット深度をWAVの応答と照合してから成功を返します。従来の応答と同じく、ビット深度が省略された場合はPCM16として扱います。

試聴クライアントは保存したWAVを開き、ヘッダーを同じ要求と照合してから最終PCMフレームを読み、末尾欠損を検出します。通常の書き出しで実行され、オプションのWAV検査ツールは不要です。

通常の試聴とMCP経由の試聴では、CoreとOSTFPでSource Tickの半開区間を指定できます。ノートの位置はテンポマップから求め、拍子が変わるスコアにも対応します。

拍子が小節境界で変わる場合は、拍子マップに基づいて小節番号から試聴範囲を求めます。小節途中で拍子が変わる場合は、Source Tickで範囲を指定します。

試聴結果のオプションのスコアクロックに、範囲内の拍子変更と正確なフレーム位置を記録します。計測SVGでは変更後の拍子を表示し、同じ位置のテンポ変更とマーカーを共有します。

両方の例で `--list-clips` を使うと、選んだトラック上の候補クリップIDと小節別のSource Tick範囲を読み取り専用で確認できます。一覧は生成前の入力から作ります。

4小節のオフライン作曲例は、既存のOSTFPにHarmonyとPhraseを反映できる。両SDKのサンプルは対象を限定したパッケージ編集を使い、段階ごとに再読込し、4小節がすべて成功した時点で完成したアーカイブを出力する。

両SDKのオフライン作曲例は、`--output` で完成したCoreまたはOSTFPを新しいパスに保存できる。生成したOSTFPはそのままフレーズ試聴に渡せる。

6/8の作曲回帰テストは、生成したOSTFPを再読込して添付素材とProductionルーティングを確認し、第2小節の試聴イベントとPCM24 WAVを単体スコアと照合する。

拍子が変わる曲の作曲例では、単体Coreの第2〜5小節とOSTFPのSource Tick 1920〜7680から同じ96イベントが得られる。Windowsでは、ブロック長4096の直接レンダーと257のMCP経由で、ステレオ308,571フレームのPCM24 WAVがバイト単位で一致した。波形用マーカーデータではフレーム0に6/8を置き、範囲の終端から始まる拍子は含めない。

同じ拍子変更の試聴例を、現行のWAV検査ツールで13区間に分けて計測し、SVGを検証した。図には2つのチャンネルがあり、フレーム0に6/8、フレーム308,571に試聴範囲の終端を表示する。

試聴クライアントは、Source Tickで指定したローパスの処理前後を同じ一時ミックスで測定する。変拍子の例では、6/8に入る位置と最初のカットオフをフレーム102857に示す。 [スコア上の位置を指定してフィルターの効果を比較する](../../../MUSIC_GENERATION_ENGINE.ja.md#compare-a-filter-scheduled-in-score-time)

120 BPMから90 BPMに変わる試聴で、同じカットオフをサンプルフレームで指定した結果と全90窓を比較する。意図的に1フレーム遅らせると、テンポ境界付近の実測RMSに差が出る。

同じSource Tickの計画で、処理後のPCM16またはPCM24 WAVを新しいパスに保存できる。保存したPCM16はフレームを直接指定した結果とバイト単位で一致する。保存したPCM24の抜粋も処理後の計測結果と一致する。 [ローパス処理後の試聴を保存する](../../../MUSIC_GENERATION_ENGINE.ja.md#save-the-filtered-audition-as-a-wav)

クライアントは機能の照会時に、インストール済みライブラリがカットオフ変更に対応するかを確認する。Windowsでは旧ライブラリがフィルター付きの保存と事前確認を拒否し、通常の試聴ではPCM16の102857フレームを保存できた。

Source Tickで指定する書き出しの回帰試験では、ローパス処理後、出力確定直前に別のWAVを保存する。クライアントは失敗を報告し、競合したWAVをバイト単位で保持し、一時ファイルを片付ける。

試聴の時刻がサンプルのちょうど中間にあるときは、最も近い偶数フレームに丸める。参考試験では、偶数フレームを直接指定した結果と比較し、同じフレームに重なる変更とWAV終端に丸められる変更の診断も確認する。

5/8フレームの位置から始まる抜粋で、フレーム0、2、8を直接指定した処理とバイト単位で一致した。開始位置を引く前に曲全体での位置を丸めると、異なるPCMになる。

サンプルはProductionのステップレーンを1本解決し、紐付いたDSPグラフで正規化値を変換し、抜粋内の音声フレームのイベントを出力する。WindowsではCのゲインスムーサーで3種類のブロック長のステレオ482フレームがすべて一致した。 [保存済みゲイン計画](../../../MUSIC_GENERATION_ENGINE.ja.md#prepare-portable-gain-events)

同じ変換サンプルは、線形ゲインレーンをテンポ変更点で分け、サンプルフレーム単位のランプに変換する。Windowsではテンポ変更を含む514フレームをSource Tickから独立に計算した結果と比較し、Float32の最大サンプル誤差は1e-7未満だった。

Source Tick 3からランプの途中を抜粋しても、分数の開始位置でのゲインとサンプル位置が保たれる。Windowsでは268フレームを独立計算と照合し、開始位置を先に丸めた場合との差も確認した。

単体WAVツールはインストール済みのPortable DSP Cライブラリでフレーム単位のステップとランプを適用する。Windowsでは異なるブロック長でPCM16とPCM24を照合し、保存済みのスコアから生成した268フレームの計画をPCM24に書き出した。 [フレーム単位のゲイン計画を適用する](../sdk/portable-dsp/README.md#apply-a-frame-gain-plan-to-a-wav)

単体のハイパスWAVサンプルでは、Python、CLI、ローカルMCPから入力のフレーム範囲を指定できます。フィルターは区間より前のサンプルも処理して状態を保持します。Windowsで、選択したPCMが全体処理後の同じフレームと一致しました。 [WAVフィルター](../sdk/portable-dsp/README.md#apply-a-low-pass-to-a-pcm16-or-pcm24-wav)

固定カットオフのローパスも同じ範囲指定に対応しました。Windowsの試験では、ブロック長を変え、3バイト格納のPCM24と32ビット容器に24有効ビットを格納したWAVで両フィルターを比較しました。出力は3バイト格納のPCM24で、全体処理から切り出した同じフレームと一致します。 [WAVフィルター](../sdk/portable-dsp/README.md#apply-a-low-pass-to-a-pcm16-or-pcm24-wav)

固定ローパスとハイパスのプレビューでは、処理前後のピークとRMSを測定できます。フレーム窓とクリップ数は任意です。Python、CLI、ローカルMCPのいずれからも、出力先を指定せずにプレビューできます。 [固定フィルターを出力前に測定](../sdk/portable-dsp/README.md#measure-a-fixed-filter-before-export)

固定フィルターのプレビューで得た入力WAVの識別情報、フィルター種別、カットオフ、フレーム範囲を、書き出し時の必須条件にできます。CLI、Python、ローカルMCPは同じ項目を照合し、出力を公開する直前にも素材が変わっていないことを確認します。

独立したコマンドで、保存した固定フィルターのプレビュー値を入力・出力PCMと照合できます。オプションでインストール済みのCライブラリを使って再レンダーし、ピークとRMSが変わらない音声の変更も含め、WAVの全バイトを比較します。

配布ワークフローではLinux、Windows、macOSで入力WAV、2つの固定フィルターのプレビューと区間出力を保存します。再検証では別にビルドしたライブラリで各出力を検査・比較します。手元のWindowsでは2つのライブラリ間で一致し、GitHub Actionsの結果は未確認です。

Portable DSPのローパス・ハイパスWAV書き出しでは、CLI、Python、ローカルMCPからクリップ時の拒否を指定できます。検査の対象は書き出すフレームだけです。フィルターは区間前のサンプルも処理し、状態を保持します。

同じ書き出しで、PCMの範囲に収めたサンプルのチャンネル別件数を報告できます。丸めた後の値を調べ、実際に書き出すフレームだけを数えます。クリップ時の拒否とは独立して指定できます。

単体のノッチ、バンドパス、ピーキングEQはCLI、Python、ローカルMCPから入力フレーム範囲と両方のクリップオプションを指定できます。区間前のフレームも処理し、フィルターの状態を保持します。

3種類のフィルターの読み取り専用プレビューでは、指定区間と測定窓ごとに量子化PCMのピークとRMSを測定します。クリップ数も指定でき、書き出し時にPCMの範囲に収められるサンプルの件数を確認できます。

3種類のプレビューは、照合付き書き出しに使う識別情報も返せます。処理前にWAV、フィルター種別、中心周波数、Q、該当するゲイン、フレーム範囲を照合します。出力の公開直前にもWAVを確認します。

ゲイン計画のプレビューは処理前後のピークとRMSを測定し、ステップと完了したランプの正確なフレーム位置を示す。Windowsでは処理ブロック長が異なっても計測SVGが一致することを確認した。 [ゲイン計画の音声と実測図](../sdk/portable-dsp/README.md#listen-to-and-measure-a-gain-plan)

フレーズの試聴例では、選んだ1トラックに保存済みのPortable DSPゲインレーンを適用できる。Production Sessionで対象チャンネルを確認し、ドライ音声も書き出せる。 [保存済みのゲインレーンでトラックを試聴する](../../../MUSIC_GENERATION_ENGINE.ja.md#audition-a-track-with-its-saved-gain-lane)

同じトラックの試聴で、保存されたゲインレーンの適用前後のピークとRMSを比較できる。両方の測定は同じ時点に読み込んだスコアから行う。SVGは上段にスコア上の位置、下段にゲインイベントを示す。 [保存済みゲインの処理前後で音量を比較する](../../../MUSIC_GENERATION_ENGINE.ja.md#compare-a-tracks-saved-gain-levels)

ゲイン処理の例では、バインド済みのネイティブAudio Regionを指定して、保存された範囲の素材を処理できる。所属するAudio Trackと、グラフとクリップのサンプルレート・チャンネル数を確認し、切り出したWAVと曲のタイムライン上の範囲を返す。 [録音クリップに保存済みゲインを適用する](../../../MUSIC_GENERATION_ENGINE.ja.md#apply-saved-gain-to-an-audio-region)

ネイティブクリップの小数フレーム配置では、クリップ内の最初の整数フレームから、保存済みの範囲内で素材を補間し、同じ位置でゲインを評価する。処理結果には正確な境界と補間位置を含める。

テンポ変更を含むテストでは、小数フレームに配置したネイティブクリップ内でテンポが変わると、同じ線形ゲインレーンでもサンプルごとの傾きが変わることを検証した。ステレオPCM16の全375フレームが、独立した有理数計算と0.5 PCM単位以内で一致した。

選択したAudio Regionの一部をSource Tickで指定して書き出せる。元のクリップの補間位相を保持し、素材内で実際に読み始めた位置を返す。 [クリップの一部を書き出す](../../../MUSIC_GENERATION_ENGINE.ja.md#export-part-of-a-native-audio-region)

Audio Regionの例では、保存されたクリップゲインをデバイスのゲインレーンより先に適用する。2段の処理の途中もサンプル値を浮動小数点で保持する。 [デバイス処理の前にクリップのゲインを適用する](../../../MUSIC_GENERATION_ENGINE.ja.md#apply-the-recorded-clip-level-before-the-device)

保存済みフェードは、元のクリップのSource Tickに沿って振幅が直線的に変化する形で処理する。テンポ変更をまたぐ場合も、区間書き出しのフェードのレベルは全体を書き出した場合と一致する。 [区間を書き出しても元のフェードを維持する](../../../MUSIC_GENERATION_ENGINE.ja.md#keep-clip-fades-when-exporting-a-selection)

ネイティブクリップの書き出しは、タイムラインの終点と保存された素材の切り出し範囲の終点のうち、先に来る位置で終わる。処理結果は両方の境界と実際の出力終点を返す。 [タイムラインと素材のうち先に終わる位置で止める](../../../MUSIC_GENERATION_ENGINE.ja.md#stop-at-the-earlier-native-clip-endpoint)

Audio Trackの試聴では、通常のネイティブクリップをそれぞれの補間位相、音量、フェードで処理し、浮動小数点で合算する。無音の隙間を含めて保存済みデバイスのゲインを1段適用し、PCM24に書き出す。 [同じトラックのクリップを重ねてからゲインを適用する](../../../MUSIC_GENERATION_ENGINE.ja.md#mix-native-clips-before-the-track-device)

ポストフェーダー試聴では、デバイスゲインの後、PCM24への変換前にチャンネルの音量、パン、ミュートを適用する。ステレオはリニアバランスを使い、モノラルのパンは中央を要求する。 [保存済みフェーダーとパンを反映して試聴する](../../../MUSIC_GENERATION_ENGINE.ja.md#listen-after-the-saved-fader-and-pan)

保存されたトラックオートメーションは、元のスコアの時計でdB音量、パン、段階的なミュートを評価する。プリフェーダーでは同じ区間でデバイスの出力を保持する。 [保存済みのトラックオートメーションを反映する](../../../MUSIC_GENERATION_ENGINE.ja.md#follow-saved-track-automation)

保存済みのセンドは、送信先バスの入力で試聴できる。プリ／ポストフェーダーの位置、センドの音量と有効状態のオートメーション、送信元チャンネルのミュートを反映する。選択したセンドとトラックの直接出力は別経路になる。 [保存済みセンドをバスの入力で試聴する](../../../MUSIC_GENERATION_ENGINE.ja.md#preview-a-saved-send-at-the-bus-input)

1つのAudio Trackから同じバスへ向かう複数のセンドをまとめて試聴できる。有効な各センドを合算してからPCM24へ変換する。 [同じバスへ送るセンドを合算して試聴する](../../../MUSIC_GENERATION_ENGINE.ja.md#combine-sends-at-one-bus-input)

バス入力の試聴では、明示的に選んだ複数のAudio Trackも扱える。各トラックのゲインデバイスとセンド設定を共通の曲のフレーム位置に揃え、信号を合算してからPCM24へ一度だけ変換する。 [複数トラックから同じバスへ送る音を合わせて試聴する](../../../MUSIC_GENERATION_ENGINE.ja.md#mix-sends-from-multiple-audio-tracks)

同じサンプルで、選んだセンドにバスの音量・左右バランス・ミュートを反映して書き出すには、次のオプションを使う `--post-fader`。共通のSource Tickに沿って、合算信号にバスのオートメーションを適用する。送り先のチャンネルに入る前の信号を書き出す。 [複数トラックから同じバスへ送る音を合わせて試聴する](../../../MUSIC_GENERATION_ENGINE.ja.md#mix-sends-from-multiple-audio-tracks)

用途 `--bus-gain-lane` を使うと、合算信号を一つの保存済みPortable DSPゲインデバイスでバスのフェーダー前に処理できる。選択したレーンはそのバスにある唯一のデバイスに結び付き、フレーム位置とチャンネル数はセンドと一致する。 [バスデバイスのサンプル](../../../../examples/sdk/portable-gain-bus-device.ostfp)

用途 `--bus-direct-source` を使うと、選択したバスへ直接出力されるオーディオトラックのフェーダー後の信号が加わる。同じトラックを直接出力とセンドの両方で選ぶと、両経路は一回のゲイン処理を共有する。 [直接出力のサンプル](../../../../examples/sdk/portable-gain-bus-direct.ostfp)

用途 `--master-output` で選んだバスの直接出力先をたどる。マスターは同じチャンネル数で、デバイスチェーンが空のものを使う。両方のチャンネルの設定を適用し、選んだバスからマスターに届いた信号を書き出す。 [マスター出力のサンプル](../../../../examples/sdk/portable-gain-bus-master.ostfp)

同じマスターに直接接続する複数のバスを選んで試聴できる。バスごとにデバイスとフェーダーを適用し、出力のフレーム位置をそろえて合算してからマスター設定とPCM変換を適用する。 [2つのバスのサンプル](../../../../examples/sdk/portable-gain-master-two-buses.ostfp)

複数バスを選ぶマスター試聴では、バス間の保存済み出力先をたどれる。親バスは子バスの出力と選択済みのローカル入力を合算し、自身のデバイスとミキサーで処理する。オーディオトラックからの入力は明示的に選択した経路に限る。 [親子バスのサンプル](../../../../examples/sdk/portable-gain-nested-buses.ostfp)

用途 `--master-gain-lane` を使うと、選んだバスの出力を合算した後、マスター設定の前に保存済みのPortable DSPゲインを一つ適用できる。ゲインレーンはマスターに属し、ミックスとフレーム位置およびチャンネル数が一致する。 [マスターデバイスのサンプル](../../../../examples/sdk/portable-gain-master-device.ostfp)

用途 `--master-track-source` で、マスターへの保存済み直接出力をフェーダー後から取り出せる。単独でも、同じトラックや別のトラックのバス経路と一緒でも試聴できる。 [マスターのルーティング例](../../../../examples/sdk/portable-gain-master-device.ostfp)

モノまたはステレオのデバイスなしトラックは `-` をゲインレーンの代わりに使い、 `--native-sample-rate` に元のWAVのサンプルレートを指定する。保存済みのクリップとミキサーの設定を保ち、デバイス付きトラックと同じフレーム位置で合算できる。 [デバイスなしトラックのサンプル](../../../../examples/sdk/portable-gain-master-native-track.ostfp)

デバイスなしの経路は、Production Sessionと音声素材からPortable DSP文書や共有ライブラリなしで試聴できる。ゲインデバイスを選んだ場合は、出力ファイルを開く前にライブラリが必要になる。 [Production Sessionだけで試聴するサンプル](../../../../examples/sdk/portable-gain-production-only.ostfp)

用途 `--list-mixer-routes` を使うと、書き出さずに保存済みの出力先、センド、素材のサンプルレート、マスターへの候補経路を確認できる。各候補には入力を選ぶ引数と、保存済みミキサーレーンの引数が入る。時間範囲と音声データは書き出し時に検証する。 [ミキサー試聴ガイド](../../../MUSIC_GENERATION_ENGINE.ja.md#mix-sends-from-multiple-audio-tracks)

用途 `--check-mix` をWAVの出力先の代わりに指定すると、実際の書き出しと同じクリップ、PCM範囲、ミキサー経路を検証し、選んだゲインデバイスを初期化できる。音声処理前に予定フレーム数と形式を返す。 [ミキサー試聴ガイド](../../../MUSIC_GENERATION_ENGINE.ja.md#mix-sends-from-multiple-audio-tracks)

事前検証はクリップごとにタイムラインと元のWAVの範囲を返し、正確な分数フレームの開始位置も示す。ミュートで除外したクリップと、ミキサーに入る前にクリップがない区間も確認できる。 [ミキサー試聴ガイド](../../../MUSIC_GENERATION_ENGINE.ja.md#mix-sends-from-multiple-audio-tracks)

同じ事前検証で、選択したミキサー段のチャンネルミュート区間とセンド無効区間を報告する。どちらも書き出しと共通のステップオートメーションを使い、クリップ範囲と同じフレーム位置で示す。 [ミキサー試聴ガイド](../../../MUSIC_GENERATION_ENGINE.ja.md#mix-sends-from-multiple-audio-tracks)

事前検証はクリップ配置と経路の制御を合わせ、選択したトラック、バス、マスターの出力点で信号が届き得る区間を返す。各行にはチャンネル経路と、該当する場合はセンドIDが入る。信号レベルはPCMとゲインにも依存する。 [ミキサー試聴ガイド](../../../MUSIC_GENERATION_ENGINE.ja.md#mix-sends-from-multiple-audio-tracks)

用途 `--measure-output` をトラック、バス、マスターのWAV書き出しに加えると、全チャンネルがゼロのフレーム数、チャンネルごとのPCM絶対ピーク、先頭から最後の非ゼロフレームまでの範囲を報告する。実際にWAVに書いた量子化済みのサンプルを使う。 [ミキサー試聴ガイド](../../../MUSIC_GENERATION_ENGINE.ja.md#mix-sends-from-multiple-audio-tracks)

実測では、同じ出力点に信号が届き得る区間をまとめ、書き出したPCMの非ゼロフレームを区間内外で集計します。区間内にあるゼロフレームの数も表示します。 [ミキサー試聴ガイド](../../../MUSIC_GENERATION_ENGINE.ja.md#mix-sends-from-multiple-audio-tracks)

計測時はヘッダーとパディングを含む完成済みWAVのSHA-256とバイト数を記録するので、コピーしたファイルを計測結果と照合できます。

独立した照合スクリプトは、WAVとJSONだけで、ファイルの同一性、WAVの形式、PCMの計測値をミキサーの書き出しレポートと照合できます。

読み取り専用の照合CLIは、両方のファイル入力、引数の順序、成功結果のスキーマをファイルを開く前に返します。

任意で利用できるローカルMCPアダプターは、照合ツールと同じ成功結果のスキーマを使い、起動時に選択したレポートとWAVを読み取ります。ツールの引数は空のオブジェクトです。

起動時に複数の書き出し結果を登録すると、MCPのツール照会で組のIDが分かり、呼び出し時にそのIDで選べます。

MCPの照合失敗には機械可読な理由が付きます。不正なレポート、ファイルやWAVの形式の不一致、PCM集計や区間内外の集計の不一致を判別できます。

Phraseの試聴では、Coreの先頭を1小節目とするSource Barを指定できます。アプリは有理数のテンポ計算をその小節の先頭からやり直してからサンプルフレームに丸め、指定区間をまたぐノートを拒否します。Windowsでは、テンポ変更を含む6/8の小節を、1ブロック257フレームと4096フレームで処理し、同じ90000フレームのステレオWAVが得られました。 [試聴手順](../../../MUSIC_GENERATION_ENGINE.ja.md#audition-four-composed-bars)

アプリは同じ小節のノートイベントを、ローカルPortable DSP MCPの正弦波ボイスプールへ送れます。WindowsではMCPと直接レンダラーのWAVが完全に一致し、元のScoreと既存WAVを保持しました。選択区間が空の場合は出力を作りませんでした。 [MCPで試聴する例](../../../../examples/sdk/render-phrase-excerpt-mcp.py)

直接試聴とMCPクライアントは、指定した `--display-bar` を保存済みの `timeline.barOrigin` に照らして解決できます。Windowsでは、表示小節番号が0の場合と、小節番号の起点が0以外の場合を確認しました。表示小節番号を指定したネイティブMCPのWAVは、Source Barで指定した直接レンダーの出力と一致しました。 [フレーズ試聴のテスト](../../../../examples/sdk/test_preview_generated_phrase.py)

両方の試聴経路は `--note-velocity` で保存済みのノートベロシティを使えます。各ゲインに `velocity / 127` を掛けます。Windowsではベロシティ1・64・127と未指定の場合を試し、ローカルMCPと直接C ABIで、変更後の90000フレームのWAVが一致しました。既定のWAVの識別情報も保持されました。 [ベロシティ付き試聴](../../../MUSIC_GENERATION_ENGINE.ja.md#audition-four-composed-bars)

両方の試聴経路で `--part` を複数指定し、リード、ベース、ドラムの発音イベントを選べます。Windowsではノートベロシティを有効にしたベースだけの抜粋で、全90000フレームが直接C ABIとローカルMCPで一致しました。全パートのミックスのハッシュは変わりませんでした。 [パート別の試聴](../../../MUSIC_GENERATION_ENGINE.ja.md#audition-four-composed-bars)

MCPの抜粋試聴クライアントは、ボイスプールがPCM24に対応するときに `--sample-bits 24` を指定できます。Windowsではベロシティでゲインを調整したベースだけの抜粋で、全90000フレームのWAVが直接C ABIと一致し、PCM16の量子化刻みより小さいサンプルと抜粋区間の位置を保ちました。既定値はPCM16です。 [PCM24での試聴](../../../MUSIC_GENERATION_ENGINE.ja.md#audition-four-composed-bars)

MCPのフレーズ試聴は、レンダー前に選択区間と出力WAV形式を確認できます。sampleBitsのスキーマでのみ出力幅を示す旧アダプターにも対応します。

MCPのフレーズ試聴では、独立WAV解析ツールで一時試聴を測定し、WAVを保存せずに長さ、ピーク、RMSを取得できます。

フレーズ試聴の一時測定では、区間ごとのピーク、ピークのフレーム位置、RMSを取得できます。区間数は解析ツールの上限に従います。

フレーズの測定結果は、独立WAVプレビューを使って、ピークの棒と区間ごとのRMSの線をSVGに保存できます。

フレーズの区間測定では、サンプルレート、チャンネル数、フレーム数が一致する2つのCoreまたはOSTFPを比較できます。ピークとRMSの差を取得でき、同じ尺度で図示できます。

MCPのフレーズ試聴例では、ローカルWAVサマリーを使い、2つの一時試聴のピークとRMSを範囲全体で比較できる。書き出し結果2件とバージョン付きの比較サマリーを返す。

MCPのフレーズ比較は、ボイスプールを確認した1つの接続で両方の試聴を書き出す。それぞれにプログラムとWAV名を指定する。

フレーズ試聴では、DSPプログラムを変えずにSource Tick境界の正確な相対フレーム位置を照会できます。比較時はスコアごとに対応表を持ちます。

フレーズの測定SVGでは、共通のWAVフレーム尺度にスコアごとのSource Tick境界を表示できます。

フレーズの区間測定結果には、各スコアのテンポマップを使って、測定ピークの正確な分数Source Tickを含められます。

サンプルは処理上限を設けてOSTFP 2.0を開き、Manifestが指定するCoreスコアを試聴できます。Windowsでは、既定以外のManifest内のスコアパスを確認し、スコアのバイト列の改変を拒否しました。MCPで試聴したPCM24のWAVは単体Coreの出力と完全に一致しました。 [OSTFP内のスコアを試聴](../../../MUSIC_GENERATION_ENGINE.ja.md#audition-four-composed-bars)

両方のオフラインPhrase例は、新しい出力先を指定すると、検証済みのルーティング付きOSTFPを保存できる。Windowsでは、JavaScriptとPythonでアーカイブのバイト列が一致し、制作ルーティングと添付ファイルが保持された。生成したプロジェクトのPCM24試聴結果は、抽出したScoreの試聴結果と一致した。 [ルーティング付きPhraseの例](../../../MUSIC_GENERATION_ENGINE.ja.md) · [Generationのインポート先とPhraseの例](../sdk/API_ARCHITECTURE.ja.md#generation-entry-points)

短いノートを選んだときは、試聴処理が共通のアタックとリリースを、換算後の最短ノートのフレーム数に収めます。Windowsでは200フレームのベースノートと、終端後の無音を確認し、直接レンダーとMCPのPCM16が一致しました。3フレーム未満のノートは拒否します。通常のエンベロープに収まる抜粋では、元のWAVの識別情報が保持されました。 [試聴時のエンベロープ](../../../MUSIC_GENERATION_ENGINE.ja.md#audition-four-composed-bars)

両SDKは、公開形式の既存OSTFP 1つに3つのパートを反映できます。ルーティング情報だけを持つProduction文書は任意です。アーカイブと内包Coreの識別情報を別々に照合し、影響を受けるScore・Productionの紐付けを更新して、ミキサー設定と添付を保持します。 [ルーティング付きフレーズの試験データ](../../../../examples/sdk/phrase-routing.ostfp)

2小節の例では、別々の出力先Clipを使って1小節用のAPIを順に呼び出します。新しい候補はそれぞれ、直前に検証したCoreに結び付きます。両方の小節が検証を通過してから、アプリは1つの完成した結果を出力します。 [2小節のCore例](../../../MUSIC_GENERATION_ENGINE.ja.md#sequence-two-phrase-bars)

独立してインストールできるC++版Portable DSPライブラリは、Float32バッファー用のチャンネル連動コンプレッサーにも対応します。検出用のエンベロープをブロック間で保持し、ブロック全体の処理が成功してから出力を返します。 [C++ Portable DSP](../sdk/portable-dsp/README.md#stereo-compression)

独立C++コンプレッサーは、別のモノまたはステレオの検出信号でインターリーブされた処理対象の音量を下げられます。検出入力のレイアウトが変わっても状態を引き継ぎ、不正なブロックでは処理対象のサンプルと検出状態を保持します。 [単体版のサイドチェーン](../sdk/portable-dsp/README.md#standalone-sidechain)

C++コンプレッサーは処理対象と検出信号のチャンネル別バッファーにも対応します。Windowsで同じストリームの途中で形式を切り替え、不正または重複する検出経路で音声と検出状態が維持されることを確認しました。 [チャンネル別のサイドチェーン](../sdk/portable-dsp/README.md#standalone-planar-sidechain)

オプションのC ABI 1でインターリーブ形式とチャンネル別形式のサイドチェーンを利用でき、対応機能IDで判別できます。Windowsではインストール済みライブラリを使うCサンプル、状態の引き継ぎ、不正経路と数値エラーを確認しました。 [Cのサイドチェーン](../sdk/portable-dsp/README.md#c-abi-compressor-sidechain)

単体Pythonコンプレッサーは同じオプション関数を使い、バッファー形式ごとに利用可否を確認できます。Windowsで両形式の処理、バッファーの検証、旧ABI 1ライブラリで通常の圧縮を続けられることを確認しました。 [Pythonのサイドチェーン](../sdk/portable-dsp/README.md#python-compressor-sidechain)

単体WAVコンプレッサーは、サンプルレートとフレーム数が同じ別のWAVを検出信号にできます。WindowsでPCM16・PCM24の混在、ブロック長を変えたときの完全一致、異常時に途中の出力が作られないことを検証しました。 [ファイルによるサイドチェーン](../sdk/portable-dsp/README.md#compress-wav-with-sidechain)

オプションのCLAP例はステレオ主入力と専用のモノ検出入力を公開します。参照ホストでポートの宣言を確認し、上書き処理、ブロック分割、不正な経路を独立C++コンプレッサーと照合します。 [CLAPのサイドチェーン](../sdk/portable-dsp/README.md#clap-sidechain-compressor)

CLAPサイドチェーンはしきい値と比率を物理単位で公開します。参照ホストでサンプル位置での変更、エンベロープの継続、設定の再読込、途中で切れた状態や不正な音声ブロックの拒否を検証します。 [CLAPサイドチェーンの設定](../sdk/portable-dsp/README.md#clap-sidechain-controls)

Windowsの参照ホストは、新しいインスタンスの有効化前に保存したサイドチェーン設定を読み込む。同じステレオ主入力とモノ検出信号を使うと、一括・分割のどちらでも両インスタンスはC++の直接処理とサンプル単位で一致する。

Windowsの参照ホストは、ブロック処理中に同じ曲線を読み込み、処理中のオートメーションで設定が上書きされないことを確認する。連続するブロックでの3 dBと6 dBの減衰および設定値の再取得通知を検証する。

OSTF Toolsの参照サンプルは、読み込んだCLAPコンプレッサーのしきい値と圧縮比を型付きカタログに公開する。Windowsのホストは、検出信号が無音の場合と信号がある場合について、両チャンネルの出力を使ってプレビュー・適用・Undoを検証する。古い提案と分解能に合わない圧縮比は設定を変えずに拒否する。

CLAPサイドチェーンの保存サンプルは、同じミキサーチャンネル上の同じプラグインの2つのインスタンスのうち一方を保存する。保存済みデバイスIDで新しいプロセスにそれぞれを復元してステレオ出力を確認し、スコア、WAV、もう一方の状態をバイト単位で保持する。UndoではOSTFPの原本が戻る。再読込後の検出信号は試験側が渡す。

Windowsの参照ホストは再読込後に、Productionの保存済みサイドチェーン接続を音源チャンネルからたどり、結び付けたモノWAVの1フレームを読み込む。CLAPの実際の検出ポートIDを検証し、不一致は拒否し、未接続のインスタンスには無音を送る。測定範囲はプリフェーダー、ゲイン0 dBの入力。

追加した6つの保存例では、プリフェーダーでの −0.5、ポストフェーダーでその半分になる値、接続ゲインで元の値に戻ることを照合する。CLAPの実出力は両チャンネルで期待値と一致する。ミュート追従が無効ならミュート中の音源からも検出信号が届き、無効化した経路は無音を送る。

リリース試験では、4500フレームの検出リージョンを開き直し、保存区間外のWAVフレームを除外し、一括処理と回復時の127フレーム分割処理を両チャンネルで照合する。Windowsの出力は独立計算したエンベロープと一致し、最後は元の音量に戻る。

PythonのCLAP参考ホストは、ネイティブ再生モードで重なる非ミュートのモノラルPCM16リージョンを合成します。SDKのテンポ積分でソースTickの境界をフレームに変換し、素材またはタイムラインの終端で各切り出しを止め、合計を実際の検出入力へ送ります。参考試験では48 kHzの音声を使い、リージョンゲインは0 dBでフェードはありません。 [ネイティブ再生の検出リージョン試験](../../../../examples/sdk/tools-editing/check_clap_sidechain_parameter.py)

JavaScriptの参考ホストは同じ複数リージョンのOSTFPをTypeScript SDKで開き直し、独立に合成した信号を別のCLAPプロセスの検出入力に送ります。試験では各切り出しのハッシュとタイムライン上の位置、合成した検出信号のハッシュ、ステレオ出力の全3000フレームを照合します。OSTFP、観測したFloat32音声、複数リージョン用の観測記録を書き出します。 [JavaScriptのCLAP再生試験](../../../../examples/sdk/tools-editing/replay-clap-sidechain.mjs)

複数リージョンのディレクトリを検証コマンドに指定すると、書き出した観測記録をオフラインで検証できます。保存済みの経路とネイティブ状態の束縛を解決し、主入力と検出入力を素材の切り出しから再構成して、保存したステレオ音声を参照コンプレッサーの応答と照合します。配布試験では、切り出し位置や検出信号のハッシュの変更、リージョンのミュートを解除して再梱包したプロジェクト、出力音声とそのハッシュを両方変えた記録を拒否します。

```sh
python -B examples/sdk/tools-editing/check_clap_sidechain_evidence.py REPLAY_DIR/native-detector-regions --verify-native-regions
```

OS間の比較では、Linux、macOS、Windowsそれぞれの複数リージョンの成果物を必須にしました。各成果物をオフラインで検証したうえで、保存したプロジェクト内のファイル、切り出しの識別情報と位置、合成後の検出信号の識別情報、ステレオPCMを照合します。報告には単一リージョンの結果も残し、検証済みの複数リージョン入力とOSごとの出力の最大差を追加します。 [OS間の比較](../../../../examples/sdk/tools-editing/compare_clap_sidechain_platforms.py)

テンポ変更の試験では、同じ検出リージョンをソースTick 32から96に配置し、Tick 64で128 BPMから96 BPMへ変えます。48 kHzではどちらもフレーム750から始まり、終端は一定テンポの2250に対し変更ありでは2500です。素材は保存したサンプルレートで再生を続けます。2つの参考ホストとオフラインの検証ツールが全3000フレームを照合し、OS間の比較ジョブでは両方の成果物を必須とします。

端数のある位置では、参考ホストはタイムラインと素材の正確な半開区間に入る整数フレームを出力します。最初の出力は開始位置を切り上げたフレームに置き、素材の正確な端数位置を線形補間します。次のサンプルが保存範囲外なら、範囲が終わるまで最後の有効サンプルの値を使います。観測記録には切り出しのハッシュとともに、境界を正確な分数で、出力フレーム数を整数で記録します。この補間方法は参考ホストの方針です。

両SDKで、保存したネイティブAudio Regionの配置を取得できます。束縛済み素材のサンプルレートにおける正確なタイムライン境界と、保存済みの切り出しを返します。CLAPの参考ホストは、一定テンポ、テンポ変更、端数フレームの試験でこのAPIを使います。 [ネイティブAudio Regionの配置](../sdk/API_REFERENCE.md#read-a-saved-native-audio-region-placement)

一括取得は同じ配置情報を要求順で返します。CLAPの参考ホストは一度の上限付き検索で全検出リージョンの配置を読み、素材のサンプルレートごとに正確な境界位置を計算します。

端数フレームの試験では、ステレオの主入力にもネイティブリージョンの配置を使います。48 kHzでは、保存された素材をフレーム399から1898まで再生し、範囲外は無音です。検出入力は後から始まります。両入力の観測記録に切り出し範囲と合成後のFloat32信号を記載し、オフライン検証ではコンプレッサーの出力に先立ち、主入力の配置を確認します。

ネイティブ観測記録に、2つの入力と出力のサンプルレートおよびチャンネル順を記録します。別の参考アダプターは48 kHz、主入力はステレオの左・右、検出入力はモノラルという要求で、検証済みの端数フレームOSTFPを開き直します。実行ツールは、保存済みのアーカイブ、要求が変更されていないこと、取得したPCMと入力の観測を検証します。左右を逆にした指定は音声処理前に拒否します。 [ネイティブ再オープン用ツール](../../../../examples/sdk/tools-editing/run_clap_sidechain_host.py)

```sh
python -B examples/sdk/tools-editing/run_clap_sidechain_host.py REPLAY_DIR/native-detector-fractional HOST_RUN --native-regions --host-name "CLAP reference" --host-build BUILD_ID --host-adapter node examples/sdk/tools-editing/clap-sidechain-reference-adapter.mjs CLAP_PROBE CLAP_MODULE
python -B examples/sdk/tools-editing/check_clap_sidechain_evidence.py HOST_RUN --verify-native-regions
```

OS間の比較では、各OSのネイティブアダプターで取得した結果も検証します。検証済みの端数フレームの成果物から期待される再オープン要求を再構成し、保存された要求のハッシュと入力の観測を確認して、ステレオPCMを照合します。報告には各OSの要求ハッシュと最大サンプル差を記録します。 [OS間の比較](../../../../examples/sdk/tools-editing/compare_clap_sidechain_platforms.py)

CLAPの配布試験では、ネイティブホスト実行ファイルとモジュールを次の場所に保存する。 `sidechain-replay/reference-binaries`」利用 `--require-reference-binaries` を指定すると、再生記録のサイズとハッシュを照合できる。この照合はホストアダプターの要求とPCM結果とは別に記録される。

44.1 kHzの試験はネイティブWAV素材を使い、CLAP参考コンプレッサーを同じサンプルレートで起動します。主入力の正確な開始位置は367.5フレーム、後から加わる検出リージョンの開始はフレーム735、50 msのリリースは2205フレームです。両参考ホストと別プロセスの再オープン用アダプターがステレオ出力を照合します。このアーカイブの観測記録を48 kHzと記載すると、オフライン検証で拒否されます。OS間の比較では44.1 kHzの再オープン記録も必須とし、Linux・macOS・Windowsで要求、パッケージの内容、ステレオPCMを照合します。

リージョンゲインの試験では、ステレオの主入力と後から重なるモノラルの検出リージョンを、合成前に半分の振幅にします。先に流れる検出リージョンは元のレベルを使います。記録には保存したゲインと元のクロップのハッシュが入ります。オフライン検証では入力を再構成し、別プロセスの再オープン分を含めてコンプレッサーの出力を照合します。

ネイティブのタップ位置試験では、同じ音声リージョンでプリ／ポストフェーダーの出力を比較します。観測記録には、リージョンを合成した音声とルーティング後の検出信号それぞれのハッシュを保存します。オフライン検証ではOSTFPから両方を再構成し、観測記録のタップ位置の改変を拒否して、再オープン後のステレオ出力を照合します。

ネイティブのミュート試験では、送信元チャンネルをミュートしたポストフェーダー経路を再オープンします。followMute を有効にすると検出信号が無音になり、コンプレッサーは主入力をそのまま出力します。無効にすると、送信元をミュートする前と同じ出力になります。両ケースとも元のリージョン合成結果を観測記録に保存し、経路適用後の検出信号を照合します。

無効なネイティブ経路の試験では、送信元チャンネルをミュートせずに経路だけを無効にします。ホストはエフェクトを復元し、経路と実ポートの対応を確認してから、無音の検出信号を渡します。観測記録には元のリージョン合成結果と経路の無効状態を保存し、経路を有効とした記録はオフライン検証で拒否します。

無効なネイティブ検出経路は、保存した素材への束縛がない場合も再オープンできます。観測記録には未束縛の素材IDと無音の検出信号のハッシュを残します。元のパッケージと保存された経路を維持します。同じ経路を有効にした試験では、出力が作られないことを確認します。

ゲイン編集の試験では、WAV素材が未束縛の無効なネイティブ経路で変更をプレビューします。TypeScriptとPythonは同じ内容のパッケージを作ります。確定後は経路ゲインとProductionのハッシュが更新され、未束縛の素材参照は保持されます。保存後とUndo後に再オープンしてもステレオ出力は一致し、Undoで元のパッケージをバイト単位で復元します。

参考実装の再束縛試験では、Production素材が未束縛のOSTFPへ元の検出用WAVを渡します。確認済みのパッケージの識別情報、保存済みのWAVのハッシュ、長さ、音声レイアウトを照合します。保存候補にWAVとManifestの束縛を加え、ProductionとScoreの元のバイトを保持します。Windowsで無効と有効の両経路を照合し、古いプロジェクト、バイトが異なるWAV、束縛済みの素材を拒否します。

TypeScript、JavaScript、Pythonで、OSTFP 2.0.0の未束縛のProduction音声素材を指定し、元のWAVを束縛できます。Musical ExpressionとPortable DSPは、原本のバイト、ProductionとScoreの照合情報、既存の束縛を保持します。埋め込み履歴はプロジェクトと証拠の原本を保持します。CLAPと配布の試験で両SDKの保存候補を照合します。 [API契約](../sdk/API_REFERENCE.md#bind-the-original-production-wav)

配布試験ではプラグインを持たないOSTFPでもステレオ録音を束縛します。選択した音声リージョンの配置、別の素材の未束縛状態、両SDKのメンバー内容を照合します。別のプロジェクト、音声や宣言レイアウトの不一致、二重束縛や出力パスの衝突、アーカイブ上限の超過は拒否します。

明示的な確認オプションを指定すると、編集前のOSTFPを履歴に保存し、新しいWAV束縛を持つManifestに対応するパッケージ証拠を再発行します。試験では元の証拠ZIPを復元し、新しい再現性の判定が未確認であることを照合します。両SDKはJSONの数値表記が異なる場合も同等の証拠文書を作成します。

Windowsの参考例では外部WAVを読み込み、束縛済みOSTFPを新規ファイルに保存し、元のZIPをさらに別の新規ファイルに復元しました。既存の出力先と未知の履歴IDはいずれも拒否されました。ファイルへの書き出しと復元を検証済みです。DAW本体の保存とUndoはホストの改訂を照合する処理で検証する必要があります。

インストール済みのTypeScriptとPython SDKでSQLiteを使い、改訂を照合する保存とUndoも検証します。両SDKで保存済みアーカイブを再度開き、元のバイト列を復元し、遅れて届いた保存やUndoが先に確定した改訂を上書きしないことを確認します。

両SDKで、同じOSTFPに二つのWAVをそれぞれ確認して束縛します。最終版の証拠は両方のWAV束縛を参照します。各履歴IDを指定すると対応するOSTFPをバイト単位で復元できます。

プロジェクトを開き直して、二つのネイティブAudio Regionの配置を一度に読み取ります。試験では各WAVのサンプルレートに基づいてチャンネル、素材内の切り出し、タイムライン上の位置を照合します。二つ目を束縛する前に両リージョンを指定すると、未解決の素材が報告されます。

デバイス不要の試験で、再読込した切り出し範囲から48 kHzの符号付き16ビットステレオPCMを出力します。参考処理はレート変換時に直前のサンプルを保持し、モノラル素材を両チャンネルに配ります。リージョン間の無音を含めて両SDKの出力がバイト単位で一致します。この処理方法は試験用です。

参考ホストが作る試験ではモノラル素材の切り出しだけを短くします。両SDKで変更後のパッケージを再読込し、参考PCMでステレオ部分とその後に続く無音を照合します。二つのWAVと元のパッケージを履歴に保持します。Pythonホストは改訂を照合してこの変更の保存とUndoを検証します。

同じ切り出しを、デバイスを使わないProductionと束縛済みのネイティブPCM WAVを対象としたTypeScriptとPythonの内部処理で保存候補にします。二つの素材フレーム項目だけを変更し、Productionのハッシュを更新し、新しい状態に対応する確認済みパッケージ証拠を再発行します。配布版の試験ではバイト列の保持と復元、変更がない場合、古い編集元、証拠の確認漏れ、長さゼロ、素材範囲外を照合します。

TypeScriptとPythonのパッケージ入口からネイティブAudio Regionの切り出しを準備できます。同じ試験で証拠付きの編集と履歴を追加しない通常のパッケージを検証します。プレビュー、条件付き保存、Undoはホストが管理します。

SQLiteの参考ホストはプレビュー時の改訂とチェックポイントのバイト列で切り出し候補を準備します。プレビューは現在の改訂と保存記録を変更しません。同じプロジェクトの別の切り出しが先に保存された場合は古い確定を拒否し、保存記録を作りません。確定済みの保存を再送すると後続の編集やUndoを上書きせず元の保存記録を返します。

両SDKはネイティブの切り出し時に、資源宣言だけを持つExpressionとDSPのProduction参照ハッシュとManifestの項目を更新します。再読込して同じ共有資源と元のWAVバイト列を照合します。演奏表現レーンがある場合はより広い検討が必要なため拒否します。

複合試験ではManifestのProductionより前に付随文書を宣言します。一度の切り出しで、両SDKはExpressionのハッシュを更新し、Production参照のないDSP文書をバイト単位で保持し、更新された宣言に対応する証拠を再発行します。履歴IDを指定して切り出し前のアーカイブをそのまま復元します。

両SDKで、切り出しと同じ依存関係・証拠の扱いでネイティブAudio RegionをSource Tick単位で移動できます。48 kHzの参考PCMではモノラル部分が11250フレーム目から5625フレーム目に移り、ステレオ部分は完全に保持されます。負の開始と終端が安全なTickの範囲を超える移動を試験で拒否します。

二つ目の移動試験では128 BPMから96 BPMへのテンポ変更をまたぎます。両SDKはネイティブ素材の切り出し範囲を保持し、48 kHzのフレーム位置を同じ分数と丸め後のインデックスで取得します。二つのSQLite参考ホストで、プレビュー、保存、古い確定、Undo、元の保存記録の復元を検証します。

重なりの試験では二つの通常リージョンを同じTick区間に置き、両方のWAVとフェード項目を保持します。両SDKが返すパッケージはバイト単位で一致します。共通のProduction検証がリージョン長を超えるフェード合計を拒否し、Audio Take Groupが管理するプロジェクト内での移動も拒否します。

デバイスを使わない重なりの試験では、開き直した二つのリージョンを、保存済みのTick単位の線形フェードを使って48 kHzで出力します。両方を加算してから一度だけ符号付き16ビットPCMに丸めます。フェードの境界で手計算したサンプルを含め、JavaScriptとPythonの全47ステレオフレームが一致します。サンプルレート変換では直前の素材サンプルを保持します。

可変テンポの試験ではステレオのフェードインの途中で128 BPMから96 BPMに変わります。両参考ホストは各Tick境界の正確なフレーム位置を使い、出力サンプルごとにフェードを評価します。テンポ境界の前後を含め、ステレオPCMの全86フレームがバイト単位で一致します。

有限Visitは元のタイムラインから [0, 1) と [2, 3) を選び、その間に切り替えが生じます。両参考ホストは元のリージョンのオフセットと、切り替え点での小数フレームの再生時刻を使います。保存済みフェードアウトへの入り口を含め、55フレームのPCMがバイト単位で一致します。

二度目のVisitは次のPerformance Tickから同じ二つの素材区間を繰り返します。両SDKは各Visitで同じ素材範囲とネイティブ位相を返します。参考ホストは二つのVisitで出力サンプルクロックを共有するため、繰り返しの先頭の小数フレーム位相は異なります。全110ステレオPCMフレームがバイト単位で一致します。

Audio Take Groupに保存した上書きは、二回目のVisitだけでルームCompを明示的な無音にします。両参考ホストはSDKが返す有効なAudio Regionの区間を使います。最初の55 PCMフレームは通常の繰り返しと一致し、二回目にはステレオ素材だけが残ります。元のルームWAVは束縛とバイト列を保持します。

別の試験では二回目のVisitだけ別のルームCompを選びます。両SDKはそのVisitで束縛済み出力を再生対象とし、Visit外の同じSource Tickでは保存済みの既定値を保持します。両参考ホストのPCMは元の一回目を含む全110フレームで一致し、二つのルームWAVも保持されます。

Windowsのフィクスチャは、確認済みのOSTFPから二回目のVisitの選択候補を作り、元のOSTFPを履歴に保持する。PythonはSQLiteでプレビュー、保存、古い保存の拒否、Undo、古いUndoの拒否、保存結果の再取得を検証する。JavaScriptは候補を開いて履歴を復元し、復元した各メンバーを独自にWAVを紐付けた結果と照合する。Productionの選択を書き込むのはフィクスチャ。汎用SDKライターと独立したDAWでの検証が残る。

TypeScriptとPythonの公開APIは、有限VisitにComp IDまたは明示的な無音を指定する候補を作ります。解除APIは該当する指定を削除し、Audio Take Groupの保存済み選択で再生するようにします。指定のないVisitを解除すると元のアーカイブを返し、別のVisitの指定は保持します。デバイスがなく、素材の宣言だけを含むExpressionやPortable DSPの付随文書があるOSTFPも対象です。SDKは既存のProduction参照のダイジェストを更新し、Productionへの参照を持たない文書と共有素材を保持します。コマンド例は結果ごとに新しいファイルを作成します。

JavaScriptとPythonの参考ホストは、二回目のVisitの明示的な無音を解除する候補をプレビューし、SQLiteで改訂を照合して保存します。Undoはホストが保持していたOSTFPのバイト列を復元します。別のCompを選ぶ編集がすでに保存されている場合、古い保存やUndoでもその編集を保持します。両ホストが各結果を開き直し、一回目の明示的な指定を確認し、既定の選択、無音、別のCompの各再生結果でステレオPCM全110フレームを照合します。独立したDAWでの検証が残ります。

Visit別Compのライターは、明示的なパッケージ証跡の確認情報も受け取ります。対応する付随文書の参照を更新し、元のOSTFPをバイト単位で保存して、更新後のManifestに対して証跡を再発行します。参考ホストで確認済みの編集を2回行い、改訂を照合する保存とUndoを検証しました。各ホストは自分が保存した2つの原本を正確に復元します。両言語で保持対象のメンバーはバイト単位で一致し、再発行された証跡が示す内容も対応します。履歴の識別子は各ホストのアーカイブのバイト列に対応します。

Visit別Compの編集は、組み込みの基本ディメンションを使い、曲全体またはCoreトラックを対象とするSource TickのExpressionレーンを保持します。両SDKでCompの指定と解除の後に、レーンの対象と補間値が一致することを確認します。Productionの対象には別の編集契約が必要です。

Visit別Compの編集は、必須のメイン入力が一つでグラフパラメーターがない、独立したゲイン・FIRのエフェクトやユーティリティも保持します。検証用のFIRはProductionの固定WAVを係数に使い、そのWAVを使うComp出力を繰り返しのVisitで切り替えます。明示的にグラフを実行すると、指定と解除の前後で同じ結果になります。ライターは束縛済みのカーネルを確認し、既存のProduction参照だけを更新します。サイドチェーンとレンダー代替は対象外です。

Visit別Compの編集は、対応グラフを一意に割り当てたAudio Track上の有効なPortable DSPエフェクトも扱えます。参考ホストは保存したトラック、デバイス、グラフ、マスターへの経路を解決します。Visit開始位置に対応する、選択済みのネイティブAudio Regionの1フレームを読み、グラフを明示的に実行します。既定のComp、別のComp、無音、指定解除で、両SDKは期待どおりのサンプルを出力しました。チャンネル幅の合わないスロットは拒否します。ミキサー全体のレンダリングとネイティブプラグイン経路の検証は残ります。

ルーティングの検証では、連続する48 kHzの出力クロックで2回のVisitのルーム信号全体を一度に2タップFIRへ渡します。直接計算した畳み込みと比べて、再生位置が飛ぶ箇所と繰り返しの境目で直前のサンプルが寄与することを確認します。両参考ホストは処理したルーム信号と未処理のステレオトラックをミックスしてからPCM16に量子化し、既定のComp、別のComp、明示的な無音、指定解除の全状態で全110フレームが一致します。1回目のVisitは4つの状態で一致します。この検証は固定入力一つを持つ保存済みの音声トラックエフェクトを対象とします。一般的なミキサールーティングの検証が残ります。

4スロットのAudio Trackを使う検証では、保存された順序でゲイン、ハードクリップ、FIRを処理し、もう一つのゲインデバイスをバイパスします。2回目のVisitでCompを切り替えた後、両SDKで全110フレームのPCMが一致します。ゲインとハードクリップの順序を逆にすると出力が変わり、ゲインゼロのデバイスのバイパスを解除しても出力が変わります。1回目のVisitの一致と各対照結果によって、参考ホストが保存済みの順序とバイパス指定を使うことを確認できます。

4スロットの証跡付きフィクスチャでは、上書き指定の解除をプレビューして保存し、Undoで別のCompを選んでいたOSTFPをバイト単位で復元します。競合する編集が先に保存された場合は、明示的な無音指定が保持されます。SQLiteを使う両参考ホストが各結果を開き直して全110フレームを出力します。再発行した証跡は更新後のDSP文書を参照し、チェーンは同じスロット順、バイパス指定、カーネルWAVを使います。この検証では明示的なメイン入力を一つ使います。

検証用のサイドチェーンは、繰り返すルームトラックを別のAudio Trackのコンプレッサーの検出ポートへ送ります。参考ホストは保存済みのポート束縛、Visit再生の通過条件、束縛済みAudio Region区間を使って入力信号を作ります。両SDKで検出信号の全110フレームが一致します。ポストフェーダーでは信号が半分になり、ミュートへの追従や接続の無効化では入力がゼロになります。明示的な無音指定は2回目のVisitだけをゼロにします。ミュートに追従しない場合はマスター出力へのルートが抑止されても検出信号が残ります。

直列Portable DSPレンダラーには、グラフのポートIDを指定してサイドチェーン信号を一つ渡せます。両SDKで110フレームのVisitのコンプレッサー出力を照合し、任意入力の無音、必須信号の欠落、ポートと入力長の不一致、テールのゼロ、処理上限、非有限の検出フレームを検証します。ホストがサイドチェーン信号を組み立てて渡します。

Visit別のComp編集は、Audio Trackから単一コンプレッサーのPortable DSPグラフに直接送る保存済みのモノラル・ステレオ経路に対応します。ステレオの参考テストでは、2回目のVisitで検出信号のピークが左から右へ移り、出力の左右に同じゲインがかかることを確認します。両SDKで指定を解除して再読込し、48 kHzの全110フレームを照合します。改訂を確認する保存とUndoを検証し、ステレオの検出入力につながるモノラル経路は拒否します。独立したDAWでの適合検証は残っています。

参考ホストは、固定ゲインの挿入エフェクトが保存された検出信号の送信元も再生します。4倍のゲインは両方のタップに反映され、ポストフェーダーでは保存されたチャンネルの0.5倍のゲインもかかります。バイパスすると元の検出レベルに戻ります。参考テストでは、モノラルの全110フレームを照合し、Visitの編集、保存、Undoでインサート、タップ、経路を保持することを確認します。

別の送信元の参考テストでは、保存した順序でゲインとハードクリップを適用し、その後のポストフェーダーから信号を取ります。エフェクトの順序を入れ替えたり、フェーダーを先に適用したりすると、検出信号は変化します。両SDKでモノラルの全110フレームを確認し、2回目のVisitの指定解除、保存とUndoで2スロットのチェーンを保持することを検証します。

検出信号の送信元に置いた2タップのインラインFIRは、再生位置のジャンプと繰り返すVisitの境目をまたいで処理を続けます。2回目のVisitを無音にすると、その最初のフレームだけに前のVisitの成分が残ります。両SDKで検出信号とコンプレッサー出力を直接計算した値と比較し、編集時にカーネルを保持し、依存関係の検証上限を超える係数を拒否します。

同じ2タップのFIRで、Manifestの明示的な束縛をたどって係数ファイルを読めます。両SDKで2回目のVisitの選択、無音、指定解除を試し、インライン係数の場合と検出信号・コンプレッサー出力の全110フレームが一致することを確認します。保存時は係数のバイト列を保持します。束縛の欠落、係数の個数の不一致、非有限の係数は拒否します。

両SDKで、束縛したFloat32 WAVから2フレームを使うFIRを、同じインライン係数の参考値と照合します。使用する範囲はWAVの先頭フレームより後から始まり、編集を保存しても素材全体を保持します。WAVの範囲外、サンプルレートの不一致、チャンネル数の不一致を拒否します。

ステレオWAVの参考テストでは、左右で異なる係数をparallelで割り当て、コンプレッサーが両出力チャンネルに同じゲインを適用することを確認します。同条件のmono-sharedでは、左の検出信号を保ったまま右の検出信号が変わります。両SDKがVisitの編集、保存、UndoでWAVと経路を保持し、ステレオのparallelカーネルにモノラルWAVを使うと編集を拒否します。

側鎖の確認APIから保存した送信元のパンを取得できます。参考ホストはリニアなステレオバランスで、パン中央と+0.5を比較します。パンを設定しても、プリフェーダーにはゲインもパンもかかりません。ポストフェーダーでは中央時の左レベルが半分になり、右は変わりません。Visitの編集、保存、Undoでパンを保持することを確認します。このバランス方式は参考ホストが採用しています。

段階式パンの参考テストでは、再生位置が飛んだ後も各Visitの元のSource Tickで保持値を読みます。最初は保存した+0.5を使い、飛び越えたTick 1の変更によりSource Tick 2では−0.5になります。2回目も同じ切り替えをたどります。両参考ホストがポストフェーダーの検出信号の変化、プリフェーダーの一致、Visit編集・保存・Undo後のレーンの保持を確認します。

同じ検出信号の送信元に段階式のフェーダーとパンを設定しました。フェーダーが半分から等倍に変わると、ポストフェーダーの検出信号の振幅はパンだけを変えた対照ケースの2倍になります。両参考ホストが各Visitでこの変化とプリフェーダー信号の一致を確認します。保存とUndoで両方のレーンを保持します。

線形ゲインとパンの参考テストでは、テンポとVisitの区間から全110出力フレームの小数付きSource Tickを求めます。参考ホストは連続したカーブ上で整数Tickの評価値を補間し、直接計算した値と照合します。再生位置のジャンプ、反復、コンプ編集の保存を通して両方のカーブを保持します。フレームごとの評価方法は参考ホストが採用しています。

別の線形オートメーションの参考テストでは、パンの最初の点より前は保存値を使い、再生位置が飛んだ後はフェーダーの最後の値を保持します。両参考ホストが全110フレームを区間ごとの計算値と照合し、保存とUndoで両レーンを保持します。反復する各Visitも、元のSource Tickに対応する区間を使います。

保存済みOSTFPで、エフェクトを持たない2本のステレオAudio TrackをエフェクトのないBusに直接出力し、そのフェーダー後のミックスを検出器へ送る。WindowsのJavaScript・Python参照ホストは110フレームを照合し、反復区間の指定解除と明示的な無音で同じ保存候補を生成した。片方を無音にしてももう片方の寄与が残る。改訂を確認した保存と元のバイト列へのUndoで経路とWAVを保持し、入れ子のBusは拒否される。 [Fixture](../../../../tools/check_production_wave_binding.py)

同じBusでフェーダー前の信号も供給できる。WindowsのJavaScript・Python参照ホストは、保存されたBusの減衰と右寄りのバランス、および両方のミュート設定で110フレームを照合した。Busのミュートはマスターへの経路を閉じる。接続がソースのミュートに従わない設定なら、検出用ミックスは維持される。反復区間の指定解除を保存・Undoしても、取り出し位置とミュート設定を保持する。

Visit編集APIは検出用Busと、それへ直接入力する2本のAudio Trackの段階式・線形ゲインとパンを保持する。WindowsのJavaScript・Python参照ホストで、元のSource Tickに対応する110ステレオフレームを照合した。入力側の制御は合流前にそのトラックの信号だけに作用し、Busの両方の取り出し位置へ届く。Bus自身の制御はフェーダー後だけに作用する。保存と正確なUndoでは入力レーンとWAVを保持した。この例でコンプレッサーを置いたチャンネルへのオートメーションは拒否される。 [Fixture](../../../../tools/check_production_wave_binding.py)

Windowsの単一エフェクトのフィクスチャでは、一方の入力にクリップ処理をかけてからオートメーションでフェーダーを制御し、Busで合流する。両参照ホストで110ステレオフレームの検出信号とコンプレッサー出力を照合し、処理順を逆にした場合の違いと、バイパス時にエフェクトなしの対照と一致することを確認した。反復区間の指定解除でもグラフを保持し、Undoで元のアーカイブを完全に復元した。同じスロットのtanhサチュレーターは拒否する。

もう一つの例では、左右で係数が異なる2タップのWAVカーネルを、Busへ出力する片方のAudio Trackに紐付ける。両参照ホストで、元の再生位置のジャンプと反復をまたいでFIRの履歴が継続することを確認した。片方を明示的な無音にした反復では、直前のサンプルがもう1フレームだけ残り、もう片方のトラックは鳴り続ける。保存と正確なUndoでWAVのバイト列と紐付けを保持する。紐付けがない場合と、DSPの検査上限を超えるステレオカーネルは拒否される。

Busへ直接出力するトラックでは対応するソースエフェクトを直列に使える。Windowsの両参照ホストで、ゲインの後にハードクリップをかけた場合と逆順の場合で、合流前の信号が異なることを確認した。ゲインをバイパスするとハードクリップのみの対照と一致した。反復区間の指定解除を保存しても両グラフとデバイス順を保持し、Undoで元のアーカイブを復元した。

検出用Bus自体にも同じソースエフェクトを配置できる。Windowsの両参照ホストで、ステレオの合流後、検出信号の取り出し前にハードクリップを適用し、両入力を別々にクリップした場合と区別した。Busのフェーダーとパンはフェーダー後の取り出し位置にだけ作用する。バイパスで未処理の合流信号に戻り、反復区間の指定解除の保存と正確なUndoでグラフと経路を保持する。無関係なBusのエフェクトはこの編集APIでは対応しない。

Visit編集APIは、検出用Busへ直接出力するステレオトラックを3本以上扱える。3入力の例では、3本目は右チャンネルだけに寄与し、ミュートすると2入力の対照と一致する。フェーダー前後の両方と反復区間の明示的な無音で、ほかのトラックの信号が残る。同じBusの異なる取り出し位置を2台のコンプレッサーが参照できる。検査上限を超えた経路は保存候補を作る前に拒否する。

Visit編集APIは検出経路上の入れ子のステレオBusも保持する。Windowsの例では内側のBusが最初の2本をクリップし、ゲイン、パン、ミュートを適用してから、検出用Busが3本目を加える。両SDKでフェーダー前後の取り出し位置、内側のBusの段階式オートメーション、反復区間の明示的な無音、改訂を確認した保存と正確なUndoを照合した。この範囲では循環配線と、入力が1本だけの内側Busを拒否する。

検出経路は有効なステレオSendも受け取れる。Windowsの両参照ホストで、メイン出力を別途マスターへ送るトラックについて、保存されたSendのゲインとフェーダー前後の取り出し位置を照合した。Sendの無効化やソースのミュートは、その検出信号への寄与だけを外す。反復区間の指定解除を保存し、正確にUndoしても、Sendと別のメイン出力を保持する。

Visit編集は、検出経路にあるBusのステップ式ミュートを保持する。Windowsの試験では、元の曲位置が飛んだ後にBusの通常出力が止まる。検出信号は設定に従ってミュートされ、反復の冒頭で再開する。JavaScriptとPythonで110フレームを比較し、改訂を照合する保存と正確なUndoを確認する。

多段Busの試験では、検出用Bus自体をミュートし、 `followMute` をオフにした状態で、上流Busのステップ式ミュートも確認する。上流Busがミュートされる間も検出器には別経路のトラックが届き、反復の冒頭で上流の信号が戻る。Visitの上書きを解除した後も同様に照合し、改訂を確認した保存と正確なUndoを検証する。

Visit編集は、検証済みの検出経路にあるAudio Trackのステップ式ミュートも保持する。Windowsの参照ホストは、元の曲位置のジャンプと反復にわたり、検出ポートへの直接入力を両方のミュート設定で照合し、ミキサー出力とフェーダー前Sendからの信号も照合する。上書きを解除して保存とUndoを行ってもレーンが保たれる。無関係なトラックのミュートレーンは拒否する。

連続したVisitの試験では、ソース区間内にステップ式ミュート点を置く。48 kHzで検出ポートへの直接入力とBus経由の信号は0始まりの24・79フレーム目で切り替わり、55フレーム目でミュートが解除される。Windowsの参照ホストはミュートあり・なしの比較用信号と照合し、Visitの上書き解除後も切り替わりが維持され、正確にUndoできることを確認する。

Windowsの参照ホストでは、トラックがミュートされるのと同じSource Tickで有効になるフェーダー前Sendも検証する。Sendの信号はトラックのミュート解除後に届き、Busへの別入力はその間も残る。110フレームの照合には、最初のVisit、反復、上書き解除後の再生を含め、改訂を確認した保存と正確なUndoを検証する。

Visit編集は、検出経路上のAudio Trackにある、素材を結び付けた通常のネイティブAudio Regionのゲインとミュートを保持する。Windowsの参照ホストは、独立して制御したリージョンと影響を受けない他の2入力を110フレームで照合する。終端の値がリージョンを延長しないこと、保存とUndoでレーンが保たれること、Comp管理下や経路外の対象が拒否されることを検証する。

直接検出入力とソーストラックのFIRエフェクトを使い、Windowsの参照ホストで小数Source Tickの線形リージョンゲインを110ステレオフレーム照合する。FIRの後にゲインを適用した場合にサンプルが異なること、リージョンゲインは終端を含まないこと、別トラックのVisit上書き解除後も検出入力が変わらないことを確認する。

このVisit編集は、素材が結び付いた通常のリージョンを、fit方式かつfollowRateの場合にも扱う。Windowsの参照ホストでは、小数Source Tickを先頭からずれた63フレームの素材範囲へ対応付け、110ステレオフレームの直接検出入力で線形ゲインを比較する。Visitの上書きを解除しても素材範囲と方式が保たれることを確認する。音程を維持するfitと、素材をはみ出す範囲はこの編集で拒否する。

2つのホストが補間したリージョンゲインを独立にdBから振幅へ変換する部分は、言語間で絶対誤差1e-14以内のサンプルを照合する。各ホストは自身のサイドチェーン入力のダイジェストを厳密に確認する。ほかのディテクター試験は従来の照合方法を使い、保存プロジェクト、結び付けたWAV、Undoのバイト列も完全一致で確認する。

Windowsの参照ホストでは、同じ検出元トラックで重なったnativeとfitのリージョンを共通のFIRの前で合流させる。fitをミュートするとFIRへの新しい入力が止まるが、フィルターには前のフレームが残る。nativeは再生を続ける。反復、Visit上書き解除、保存とUndoを照合する。

TypeScriptとPythonのパッケージリーダーは、素材が結び付いたfit Audio Regionのフレームを問い合わせられる。リージョン内の整数Source Tickに対し、元の素材上の正確な分数位置と保存済みの音程方針を返す。Windowsの試験では、切り出しとリージョンの非ゼロ開始位置、除外される終端、両方の音程方針と拒否条件を照合する。

fitのフレーム一括取得は、一度のリージョン探索で整数と分数のSource Tickを変換する。Windowsの参照ホストは110フレームの検出信号の素材位置を求め、試験データで期待するPCM位置と照合する。順序がばらばらでも重複していても入力順を維持する。分数の組が不正、位置が範囲外、検査予算を使い切った場合は、リクエスト全体が失敗する。

PlanのSource Tickを読むAPIは、順序付き有限Visitと保存済みテンポマップから出力フレームを元の曲位置へ対応付ける。Windowsの試験では、テンポとVisitの整数・分数境界、重複や順序を入れ替えた入力、fitリージョンの一括取得へ渡した110フレームを検証する。

ScoreだけのOSTFPを使い、96.100000000000001と96.1のテンポ値を検査する。浮動小数点数に丸めると同じ値になる場合でも、Windowsの参照ホストは異なる分数結果を得る。Visitの順序番号を維持して保存配列を逆順にしても結果は一致する。順序番号の重複は拒否する。

TypeScriptとPythonのfitリージョン一括APIは、Planの出力フレームAPIが返す正確なSource Tickの分数を受け取る。入力と既約分数の結果について、分子・分母それぞれの上限は4096ビット。

nativeリージョンの一括APIは、リージョンの保存された開始位置からのスコア時間を素材のサンプルレートで積分する。切り出し内では正確な素材フレームを返し、リージョンの範囲外や切り出し終了後では空の位置を返す。

nativeリージョンの参照試験は、48 kHzのPlanと紐付けた44.1 kHzのWAVを使い、実際のステレオPCM16を110フレーム読み出す。JavaScriptとPythonで、切り出し終了とVisit反復をまたぐ連続読み出しを、個別に要求した区間の読み出しと比較する。

検出用のソース経路につながるSendは、保存時に無効でも、段階式オートメーションで有効にできる。Windowsの両参照ホストで、ジャンプと反復をまたぐSendの段階式・線形ゲインを照合した。編集APIは有効になる可能性のあるSendとソースを依存関係として検査し、保存と正確なUndoでレーンを保持する。検出経路の外にあるSendのオートメーションは拒否する。

モノラルの検出用Busはモノラル入力を受け取れる。WindowsのJavaScript・Pythonの試験では2本のモノラルWAVを使用し、それぞれの信号とBusの合流結果を照合した。Busのハードクリップとバイパスを使い、フェーダー前後の両方を確認した。反復区間で片方を明示的な無音にしても、もう片方の信号は残る。保存と正確なUndoでWAVと経路を保持する。

Visit編集APIは、モノラルトラックと独立したステレオトラックをステレオの検出用Busにつなぐ配線を保持する。Windowsの参照ホストで、同じプロジェクトの110フレームを、モノラルを左右へ等倍で送る場合と等電力のセンターパンで照合した。ホストのパン則に応じて検出信号は変わる。両SDKは保存と正確なUndoで配線と素材を保持し、ステレオの検出ポートへモノラルを直接つなぐ経路は拒否する。

逆方向のミキサー経路も保持できる。ステレオトラックとモノラルトラックをモノラルの検出用Busへ送る。Windowsの参照ホストで、同じプロジェクトの110フレームを、左右の平均と等電力係数によるダウンミックスで照合した。指定解除と正確なUndoで配線とWAVのバイト列を保持し、モノラルの検出ポートへのステレオ直接接続は拒否する。

証跡付きの保存・Undoの検証には、同じ参照付きFIRグラフを含めます。両参考ホストは、保存後、Undoで戻した原本、競合する編集の各OSTFPを読み直し、同じ入力でFIRを実行します。更新した証跡が編集後のDSP文書を参照することと、Manifestと証跡のダイジェストが一致しても、DSP文書のProduction参照が古ければ再読込が拒否されることを確認します。

リリース試験は、異なる保存開始位置を持つ別々のWAVバインディングから、ステレオ主入力とモノ検出入力を解決する。Windowsのホストは、各切り出し区間、異なるブロックサイズでの出力のサンプル単位の一致、保存済みステレオ主入力への正確な回復を確認する。

JavaScriptとPythonのSDKは同じ保存済み経路とWAV区間を独立に開く。Windowsの試験は両方の切り出し素材を照合し、別々のCLAPプロセスで得た4500フレームすべてのステレオFloat32出力をバイト単位で比較する。

Windowsの参照ホストは、対応するCLAPエフェクトが利用可能な一覧にないときに、保存されたバイパス方針を確認する。プラグインの不在を報告し、主入力をそのままプレビューする。不在時のスコアタイトル編集では2つのWAVとデバイス状態がバイト単位で保持され、サイドチェーン接続も残る。新しいCLAPプロセスは編集後のOSTFPから元の処理音を再現する。

同じ不在時編集と再生の試験を、無音と報告のみのプレビューにも適用する。同じ表示名でIDや形式が異なる候補を一覧に加え、参照ホストは形式とIDの完全一致でレンダラーを選ぶ。保存済みの3つの方針すべてでプラグインの不在を報告する。

CLAPの再生検証セットには、保存したOSTFP、計測したFloat32 PCMと照合記録が入る。独立した検査ツールが保存済みの状態と経路、2つのWAVの切り出し区間、検出信号から計算した応答を照合する。プラグインを起動せずに、外部ホストのステレオPCMも検査できる。

照合ツールは提出されたホスト名、ビルド、入力アーカイブ、PCMの識別情報を新しい記録に残せる。元の入力に照らしてPCMを検査し、プロジェクトの経路復元は未検証と記録する。Windowsの試験は参照ホストの実出力を検査し、別のアーカイブや変更された経路復元の主張を拒否する。

任意のホスト接続記録は、実ポート、送信元チャンネル、デバイス状態と2つのWAV区間を、入力アーカイブと採取PCMに結び付ける。Windowsの参照試験で独立に照合し、異なるポート、送信元、切り出し範囲、デバイスや出力識別情報を拒否する。検査結果には検証セットとの一致と、DAW内部の復元状況がそれぞれ記録される。

保存前後の検証セットは、OSTF Toolsからしきい値と圧縮比を編集し、束縛されたCLAP状態を保存する試験を収録する。新しいプロセスで編集後のOSTFPを開き直し、両方のステレオ出力、接続、入力区間、別インスタンスの状態、ほかのメンバーの保持を照合する。保存後の結果として編集前の記録が渡された場合は拒否する。

ホストの照合記録では、提出された保存済みOSTFPと開き直した後のPCMを検査できる。意図した状態変更と保持された内容をZIPのメンバー順に依存せず比較し、任意の接続記録を提出されたアーカイブに結び付ける。Windowsの参照試験は変更前のPCMと編集対象外のミキサー変更を拒否する。

参照ランナーはアダプターを保存と再読込で別々に起動する。WindowsのJavaScriptアダプターは実際のCLAP試験用モジュールとTypeScript SDKで編集後のOSTFPを書き出し、新たな起動で読み直してステレオPCMと経路の観測を出力する。ランナーは結果を照合し、入力ファイルの変更を拒否する。

Linux、macOS、WindowsのジョブはOSTFPの保存前後の再生、外部キャプチャ、別々のSaveとReopenを共通の配布検査で確認する。macOSとWindowsはLinuxと同じ種類の記録を出力する。共通検査はWindowsでローカル実行済み。

オフライン比較ジョブは各OSの出力を再検査し、保存メンバーと入力の結び付けを比較し、3つの出力のステレオPCM差を計算する。GitHubのLinuxと手元のWindowsでは、各4500フレームがバイト単位で一致した。報告には各OSのネイティブ実行ファイルの識別情報を残す。

TypeScript と Python で、対応範囲内の Production Session の検出入力ゲインを編集できます。Windows の試験では両 SDK が編集したメンバーを照合しました。実 CLAP で約 6.02 dB 下げると検出信号の振幅が半分になり、ステレオ出力は独立計算と一致しました。Score、WAV、ネイティブ状態のバイトを保持し、古い ZIP、異なる送信先、範囲外のゲインは拒否します。 [API契約](../sdk/API_REFERENCE.md#edit-a-saved-sidechain-connection-gain)

ゲイン編集の試験では、同じCLAPエフェクトの別々のインスタンスに検出入力を接続して保存します。2番目を編集しても1番目の接続の項目と無効状態は保持されます。双方を開き直し、1番目の検出入力が無音で、ステレオ出力が元の入力と一致することを確認します。

Windows の参照実装では、実際の検出ポートがモノラルの場合に保存上ステレオと宣言された送信元を音声処理前に拒否します。モノラル WAV が関連付けられ、ポート ID が一致している場合も、宣言されたチャンネル数を照合します。Python、JavaScript、オフラインの証跡検証はいずれも同じ保存ファイルを拒否します。

TypeScript と Python は、保存済みのサイドチェーンをホストから受け取ったネイティブ入力情報と照合します。Windows では CLAP と VST3 を確認しました。macOS の AUv3 参照実装は保存状態を開き直し、モノラル補助入力との一致、ステレオ送信元とメイン入力への誤接続の拒否を確認しました。実際の出力4サンプルも期待値と一致しました。 [ネイティブ入力の照合](../sdk/API_REFERENCE.md#check-a-saved-sidechain-against-a-live-native-input) · [macOS の結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47809251715/job/146595111651)

Windows x64のVST3参照プロセッサーは、再準備後も44.1 kHzと48 kHzのそれぞれで、2通りのブロック分割に対して同一のサイドチェインPCMを出力しました。これらの呼び出し中に、共有Debug CRTとプロセスI/Oの計測で増分は観測されませんでした。対象は参照プロセッサーで、DAWのスケジューリングとデバイス出力は別途計測します。

macOS の AU 再生試験では、異なる開始フレームで切り出したメイン音声と検出信号を使って検証が通過しました。参照検証ツールは、渡された OSTFP から入力範囲を再構成し、保存されたポート照合記録と PCM をオフラインで再検証できます。 [保存済み WAV の検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47810291366/job/146598630208)

macOS で作成した AU の参照キャプチャを取得し、Windows で再検証しました。別プロセスのホスト検証では CLAP アダプターと同じ順序で再読込の引数を渡します。入力 OSTFP の原本、デバイス、ポート、素材範囲、PCM を照合し、記録した結果をオフラインで確認できます。 [AU のキャプチャ成果物](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47811280069/artifacts/16056556104)

別プロセスの実 AU ホストで作った照合結果も Windows でオフライン検証を通過しました。保存ゲインの比較では、CLAP の参照試験と同じ TypeScript と Python の API を使用し、AU の状態と素材範囲を保持します。 [実 AU ホストの成果物](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47812604346/artifacts/16055952336)

保存ゲインの検証ツールは、変更後と元の再読込結果をオフラインで一緒に照合します。Windows の模擬 AU 試験では、異なる TypeScript 出力と、元の再読込結果に差し替えた変更後のキャプチャを拒否しました。 [AU の保存ゲインを検証する](../examples/sdk/tools-editing/README.md#check-an-au-auxiliary-input)

TypeScript と Python は、接続 ID で保存済みのサイドチェーン設定を取得できます。CLAP の参照実装では、タップ位置、ゲイン、ミュート追従に共通の結果を使います。AU の検証ツールでも、保存済みの検出信号を求める際に使用します。 [保存済みサイドチェーン設定](../sdk/API_REFERENCE.md#read-saved-sidechain-controls)

ホストはデバイスIDから、無効な接続も含めて保存済みの経路をProductionの記録順に取得できます。CLAPの再生試験とAUの再オープン用アダプターは、この取得結果から対象デバイスの検出入力への接続を探します。 [デバイスのサイドチェーン接続を探す](../sdk/API_REFERENCE.md#read-saved-sidechain-controls)

macOS で実 AU のゲインを編集し、元のファイルと変更後のファイルを開き直した結果は、Windows の単独検証を通過しました。TypeScript と Python のアーカイブはメンバーのバイトが一致し、変更箇所は指定ゲインと Production のハッシュだけでした。 [実 AU の保存ゲイン成果物](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47814767167/artifacts/16057582836)

任意のローカルPCM16 MCPサーバーは、インストール済みの単体コンプレッサーを公開し、新しいWAV名と処理メタデータを返します。Windowsの標準入出力試験では、異なるブロックサイズでCLIの全出力と一致し、古いライブラリではこの操作が公開されないことを確認しました。 [ローカルPCM16コンプレッサー](../sdk/portable-dsp/README.md#compress-wav-over-mcp)

Portable DSPの単体WAVツールは、左右を連動させたピーク検出の前に検出ゲインを掛けられる。CLI、MCP、保存済み測定の再レンダーで同じ設定を使う。Windowsで、減衰、パックPCM24の検出信号をクリップせず増幅する処理、しきい値と圧縮比の自動化を含む再レンダーを確認した。

[検出入力共有の受入試験](SDK_ADOPTION.md#share-a-saved-detector-between-vst3-and-clap)

スタンドアロンのWAV用サイドチェインでは、変更する項目が異なれば、複数のイベントに同じフレームを指定できる。WAVアダプターはネイティブのコンプレッサーに渡す前にそれらをまとめる。同じフレームで同じ項目が重複した場合は拒否し、測定レポートには入力イベントの件数を保持する。

スタンドアロンのサイドチェイン曲線検査は、同期したWAVと自動化の予定をレンダー前に検査する。CLIはネイティブライブラリ不要。読み取り専用のMCP操作でも同じフレーム範囲、元のイベント件数、統合後の変更フレーム数を返す。

読み取り専用のCLIとMCPの曲線検査は、変更フレームごとに1件へまとめた曲線を返せる。指定されたdB値と省略した項目を保持する。Windowsの参照試験で、返された曲線でレンダーし、出力WAVがバイト単位で一致することを確認した。

読み取り専用のサイドチェイン曲線検査では、両入力WAVと、キー順をそろえた空白なしのUTF-8 JSONで表した元の曲線のSHA-256を取得できる。Windowsで独立に求めたハッシュとの照合、各入力の変更、検査中のWAV変更の拒否を確認した。

スタンドアロンのサイドチェイン曲線レンダーでは、読み取り専用検査のinputIdentitiesを要求できる。CLIとMCPはレンダー前にWAVと元の曲線を照合し、出力を確定する前にWAVファイルの状態を再確認する。Windowsで古くなった入力と確定前に変更された検出WAVを試験した。

スタンドアロンのWAV用サイドチェイン曲線は、しきい値と圧縮比とともに検出ゲインを指定フレームで変えられる。従来のイベントでは直前のゲインが保たれる。Windowsでは、パックPCM24ステレオ検出、ゲインの切り替えと保持、CLI・MCP・保存済み測定からの厳密な再現を確認した。

スタンドアロンのWAV用サイドチェイン自動化では、イベントに変更する項目だけを記述できる。各フレームでは、しきい値・圧縮比・検出ゲインのうち少なくとも1項目が必要。適用される値が同じなら、全項目を明示するイベントと一部を省略するイベントで同じWAVになる。

処理手順のクライアントは、圧縮後のファイルを独立したローカル検査ツールへ渡せます。処理前後の範囲を揃え、チャンネルごとのピークとRMSを返します。WindowsでデコードしたPCMから独立に算出した値と照合し、最後の範囲が短い場合や出力が空の場合も確認しました。 [実測値の比較](../sdk/portable-dsp/README.md#measure-wav-compression)

単体C++ライブラリはインターリーブ形式とプレーナー形式のFloat32バッファーに、先読みなしのサンプルピークリミッターを適用できます。全チャンネル共通のゲインとリリース状態は有効なブロック間で引き継ぎます。Windowsのネイティブ試験とインストール済みライブラリの利用試験は、サンプルの上限、異なるブロックの並び、リセット、無効なブロックの拒否を確認します。 [単体リミッターと設定](../sdk/portable-dsp/README.md#sample-peak-limiter)

両SDKはCore 5.4.0または6.0.0の、前の値を下回らないSource Tick列を、既約分数による正確なフレーム位置と、ちょうど中間なら偶数になるよう丸めたサンプル番号に変換します。保存済みの段階的テンポのBPM表記を使い、ネイティブ音声の位相と同じ方法で積算します。Windowsでは小数のBPM、半フレームの丸め、言語バインディング間でのPortable DSP試聴出力の一致を確認しました。 [Source Tickからフレームへ変換するAPI](../sdk/API_REFERENCE.md#map-core-source-ticks-to-sample-frames)

配布試験は、両言語でインストール済みSDKのSource Frame契約を検査する。Core 5.4の非ゼロ位置、Core 6.0のテンポ変更をまたぐ十進BPMの正確な計算、半フレームの丸め、不正なクロックや上限が含まれる。

共通のSource Frameケースでは、同じCoreのバイト列を4言語の実装に渡します。共通範囲の正確な分数、ネイティブ側で分数の成分が64ビットを超えた場合の拒否、TypeScriptとPythonで丸めた位置が安全な整数の範囲を超えた場合の拒否を照合します。 [共通の試験ケース](../../../../sdk/fixtures/core-source-frame-interop.json)

単体C++のハードクリップは、Float32バッファーにドライブ、処理音の対称な振幅上限、ドライとウェットのミックスを適用します。インターリーブ形式とプレーナー形式を受け付け、ストリーム状態を持たず、非有限サンプルを出力への書き込み前に拒否します。Windows試験では正確な閾値、ブロック分割、インストール済みライブラリからの利用を確認します。 [単体ハードクリップ](../sdk/portable-dsp/README.md#standalone-hard-clip)

単体C++のtanhサチュレーターは、同じ設定とバッファー契約を使い、別のソフトな伝達特性を適用します。Windowsでは伝達特性の出力値、同じビルドでブロック分割を変えた際の完全一致、インストール済みC++ライブラリの利用を検証します。 [単体tanhサチュレーション](../sdk/portable-dsp/README.md#standalone-tanh-saturation)

単体C++ライブラリは、呼び出し元が指定したメモリー上限の範囲内で先読みを行い、ストリーム終端では上限付きで残りのサンプルを取り出せます。Windows試験は、遅延による先頭部分、末尾、ブロック分割、不正入力、リセットを検証します。プラグインからのレイテンシー報告はこの試験の確認範囲外です。 [先読みの例](../sdk/portable-dsp/README.md#standalone-limiter-lookahead)

任意のC ABIは、インターリーブ形式向けの独立リミッターを公開します。インストール済みABIを使うC試験で、先読みなしの設定、先読みを有効にした場合のレイテンシー、残りのサンプルの取り出し、リセットを確認します。WindowsのDLL検証では、追加された3つのエクスポートと、従来のABI版1の26エクスポートすべてを確認しました。 [Cから使うリミッター](../sdk/portable-dsp/README.md#c-abi-sample-peak-limiter)

単体Pythonサンプルはctypesを介して、同じインストール済みライブラリを使います。Windowsでは連続するバッファーをまたぐリリース、リセット、処理途中での数値エラー、リミッター関数を持たない旧版ABI 1ライブラリの扱いを確認します。 [Pythonリミッターの例](../sdk/portable-dsp/README.md#python-sample-peak-limiter)

単体Pythonサンプルは、開始時のレイテンシーを報告し、呼び出し元のFloat32バッファーに残りのサンプルを取り出すこともできます。Windowsでは末尾の一部の取り出し、リセット、不正な容量、先読みなしの処理に対応する旧ABI 1ライブラリを検証します。 [Pythonの先読み例](../sdk/portable-dsp/README.md#python-limiter-lookahead)

WAVリミッターはPCM16量子化後にも振幅上限を適用します。Windowsでは−1 dBFSがPCM16の量子化刻みの間にあるケース、異なるブロックサイズでの出力一致、空や途中で切れた入力、既存ファイルを上書きしないことを検証しました。 [WAVコマンドと記述子](../sdk/portable-dsp/README.md#limit-peak-in-pcm16-wav)

任意のWAV先読みコマンドは、ネイティブ処理の開始遅延を取り除き、末尾に残ったサンプルを使って元の長さを保ちます。Windowsではブロックサイズを変えても出力が完全に一致すること、短い入力、PCM16量子化後も設定した上限を守ることを確認しました。JSON記述子には、正の先読みフレーム数と履歴に必要なバイト数を記載します。 [遅延補正付きWAVコマンド](../sdk/portable-dsp/README.md#limit-wav-lookahead)

任意のローカルMCPサーバーは、対応C ABIを公開しているライブラリでWAVリミッターを検出します。Windowsでは直接CLIと出力バイト列が一致し、古いライブラリではこのツールが公開されないことを確認しました。 [MCPの引数と結果](../sdk/portable-dsp/README.md#limit-wav-over-mcp)

ローカルMCPサーバーは、遅延補正付きのWAV先読みツールを別に検出します。WindowsでCLIとMCPの成果物のバイト列が一致すること、不正なメモリー上限と出力先の扱い、先読みに対応するライブラリと非対応のライブラリで公開される操作が異なることを確認しました。 [先読みのMCP要求と結果](../sdk/portable-dsp/README.md#limit-wav-lookahead-over-mcp)

任意の独立CLAPリミッターは、設定した先読み長をCLAPのレイテンシー拡張で報告します。Windowsのホスト試験では、2つのサンプルレートで48フレームと45フレームを確認し、音声の位置揃えと再アクティブ化も検証しました。独立Validatorでは設定固定のこのプレビューに該当する全検査が通過しました。実運用DAWのレイテンシー補正は未検証です。 [CLAPのレイテンシーとソース](../sdk/portable-dsp/README.md#clap-lookahead-limiter)

CLAP参照ホストの試験は、一定長と不揃いなブロックで先読みリミッターのステレオ出力をサンプル単位で比較します。2つの有効化サンプルレートと、入出力に同じバッファーを使う場合を検証します。

x86-64アダプターはオーディオ処理中だけサブノーマル値をゼロとして扱います。Windowsのホスト試験は、処理に成功したブロックと拒否されたブロックの両方について、スレッドの元の状態に戻ることを確認します。単体でも使えるPortable DSPリミッターには、従来の数値処理の契約が適用されます。

単体C++の音源コンポーネントは、ブロック先頭からの相対位置を持つノートイベントから、正弦波1ボイスをインターリーブまたはプレーナー形式のFloat32にレンダーします。Windowsでは、イベントの順序、ブロックをまたいだアタックとリリース、独立したノートID、並び順を切り替えたときの出力一致を確認しました。 [SineVoice APIと実行例](../sdk/portable-dsp/README.md#standalone-sine-voice)

インストール済みライブラリを使うC++の例では、ステレオ音源を独立したゲインを持つ直接経路とディレイ経路へ送ります。アプリケーションは2経路を加算し、ブロック分割が異なってもFloat32出力が一致することを確認します。 [音源とエフェクトのルーティング](../sdk/portable-dsp/README.md#mix-a-voice-with-delay)

独立した正弦波ボイスとボイスプールは、発音中のノートの周波数を指定のサンプルフレームで変更し、発振器の位相とエンベロープを引き継げます。Windowsで、ボイスごとのルーティング、ブロック分割間の一致、インストール済みライブラリを使うC++例の出力を確認しました。 [正弦波ノートの周波数](../sdk/portable-dsp/README.md#standalone-sine-note-frequency)

Portable DSPのソースZIPは、コミット済みソースから単体で作成できます。アーカイブにはソースのコミット、各ファイルのチェックサム、ビルド手順、MITライセンス、任意のアダプターが入ります。Windowsではリポジトリの外に展開し、ライブラリと独立したC++・Cの利用例をビルドしました。 [単体ビルドとパッケージ作成手順](../sdk/portable-dsp/README.md)

Portable DSPのCMakeパッケージはCoreと任意のC ABIを公開し、必須コンポーネントが不足している場合は設定時に診断します。

Portable DSPのC ABIは、CMakeを使わないクライアント向けにpkg-config情報をインストールします。C ABIの版を照会でき、プレフィックスからの相対配置でヘッダーとリンク用ライブラリを解決できます。

読み込んだPortable DSP C ABIは、`portable_dsp_c_capability_id` で処理、バッファ配置、係数設計、イベントの機能IDを列挙できます。動的ロードでは旧ABI 1に対するシンボル照合を維持し、機能を列挙できない場合は新しいイベント種別の対応を不明として扱います。

正弦波音源のWAV CLIとローカルMCPの例は、音源の種類とイベントの機能IDを読み、ノート単位の即時消音・音量・音程操作を公開します。機能一覧のない旧ABI 1では、従来の独立した音声試験を使います。

Apple向けPortable DSP共有ライブラリは、CMake構成時に公開ヘッダーからCの公開シンボルを生成します。インストール検証では、すべての公開宣言が実際のバイナリで解決できることを照合します。

Portable DSPのC ABIは、単音と複音の正弦波音源をチャンネル別のFloat32バッファに直接出力できます。両関数はインターリーブ出力と同じハンドル状態とイベント時刻を使い、それぞれに対応する機能IDを公開します。

Portable DSPのC ABIの固定ディレイは、`delay-planar` でチャンネル別のFloat32入出力に対応します。同じチャンネルの入力と出力には同じバッファも使えます。インターリーブ処理とチャンネル別処理で同じ遅延履歴を使います。

独立Pythonサンプルの `FixedDelay` は `supports_planar` を公開し、`process_planar` でチャンネル別のFloat32バッファを借用します。旧ABI 1でもインターリーブ処理を使えます。

Portable DSPのC ABIコンプレッサーは、`compressor-planar` でチャンネル別のFloat32バッファを処理できます。チャンネル別処理とインターリーブ処理は左右共通の検出器の状態を共有し、いずれも不正な音声を拒否した場合に出力とエンベロープを保持します。

独立Pythonサンプルの `Compressor` は `process_planar` でチャンネル別のFloat32バッファを借用し、対応の有無を `supports_planar` で示します。旧版のコンプレッサーでも `process` でインターリーブ処理ができます。

Portable DSPのCサンプルピークリミッターはチャンネル別Float32入出力に対応し、CとC++の両方で先読みの末尾をチャンネル別に読み出せます。インターリーブとチャンネル別処理は保留出力と遅延を共有します。末尾を取り出した後に新しい入力を処理するには、どちらの形式でもリセットが必要です。

独立Pythonサンプルのリミッターは `process_planar` でチャンネル別のFloat32バッファを借用します。`LookaheadSamplePeakLimiter.drain_planar` は書き出したフレーム数を返します。旧ABI 1の先読み対応ライブラリでは、従来の `process` と `drain` でインターリーブ処理を使えます。

Portable DSPのC ABIのローパス、バイクアッド、FIRはチャンネル別のFloat32入出力に対応し、形式を切り替えても各チャンネルの履歴を保ちます。バイクアッドとFIRはチャンネル別処理でも、不正なバッファの割り当てと数値エラーを区別します。

独立Pythonサンプルの `OnePoleLowPass`、`Biquad`、`Fir` は `process_planar` でチャンネル別のFloat32バッファを借用し、インストール済みライブラリの対応を確認できます。旧ABI 1でもインターリーブの `process` が使えます。

独立Pythonの処理チェーンは左右のバッファを共有して、ローパスと先読みリミッターを適用します。最初の遅延を補正して末尾も書き出すため、先読みより短い音声も入力と同じフレーム数になります。

単体C++のローパスは、処理呼び出しの間に、メモリーの再確保やチャンネルごとの履歴の消去をせずにカットオフを変更できる。異なるブロック分割でのインターリーブとチャンネル別処理を照合し、範囲外のカットオフを拒否し、リセット後も新しいカットオフを使うことを確認する。 [カットオフの変更例](../sdk/portable-dsp/README.md#change-the-low-pass-cutoff-while-processing-a-stream)

C ABI 1がオプション機能を公開している場合、CとPythonのアプリから準備済みの同じローパスのカットオフを変更できる。Python試験では旧ライブラリの固定カットオフ処理も確認する。 [CとPythonでのカットオフ変更](../sdk/portable-dsp/README.md#change-the-cutoff-through-c-and-python)

WAVのカットオフ変更 [単体WAVツールは入力の指定フレームでカットオフを変更し、境界をまたいでフィルターの履歴を保持する。WindowsではPCM16を異なるブロック長、CLIとMCPで照合し、フレーム0でのpacked PCM24処理も確認した。ローカルMCPはネイティブ関数が存在するときに変更機能を公開する。](../sdk/portable-dsp/README.md#change-the-low-pass-cutoff-at-a-wav-frame)

JSONで複数のカットオフ変更を入力フレームの昇順で指定できる。Windowsでは3回の変更が同じ入力ブロックにある場合も履歴が続き、同じ計画でCLIとMCPの出力バイト列が一致した。フレームに重複がある場合や範囲外の場合は出力しない。 [WAVのカットオフ変更を予定する](../sdk/portable-dsp/README.md#schedule-cutoff-changes-in-a-wav)

単体サンプルは処理前後のピークとRMSの実測値を描き、変更したフレームを正確に示す。Windowsでは異なる処理ブロック長で同じSVGを得た。 [カットオフ変更前後を測定する](../sdk/portable-dsp/README.md#measure-a-cutoff-plan-and-plot-the-result)

インストール済みC++ライブラリの実行例でも、左右別のローパスと先読みリミッターをつなげます。ホストのバッファを使い、リミッターに残る出力を取り出し、複数のブロック長でフレーム位置をそろえた基準処理と照合します。

独立C++ APIからローパスのカットオフとサンプルピークリミッターの上限、リリース、先読みの範囲を型付きで取得できます。準備処理はその範囲に加え、ストリーム構成やメモリ上限を確認します。

インストール済みC++のサンプルは、ホストが選んだサンプルレートで、音声処理の準備前に型付きの設定範囲を表示できます。

C++のリミッターは、選択したストリームと履歴用メモリ上限から、メモリを割り当てずに先読みの最大値を取得できます。準備処理も同じ上限を使います。

C ABI 1のオプション機能 `sample-peak-limiter-lookahead-budget` から、Cホストもメモリを確保せず同じ上限を取得できます。

独立Pythonでも同じ先読み上限を取得できます。オプションのABI 1シンボルがなければ `None`、シンボルがあり先読みを有効にできなければ0です。

WAV処理チェーンは、指定した先読みと履歴用メモリ上限を使い、遅延を補正して出力を作ります。予算に収まることを確認してから出力ファイルを公開します。

独立した比較クライアントも、指定した先読みと履歴メモリの上限で書き出したWAVを、区間比較またはファイル全体の要約で測定できます。

独立したプラナー WAV の CLI と Python サンプルでは、書き出し前に入力を検査し、指定した履歴用メモリで確保できる先読み上限を取得できる。ネイティブの問い合わせが利用できない場合と上限が0フレームの場合を区別する。

任意のローカル MCP アダプターでは、プラナー処理が利用できるときに WAV の先読み上限を読み取り専用ツールで取得できる。設定済みの音声ディレクトリから入力ファイル名を指定すると、CLI と同じ項目を返す。

先読みまたは履歴用メモリの値を明示した場合、比較クライアントは書き出し依頼の前にMCPで上限を照会する。ネイティブの照会が利用できない場合は書き出し側の準備処理で予算を検証する。

WAVの先読み予算の事前確認では、PCMのバイト列を一定量ずつ検査する。書き出し側も同じフレーム長と24-in-32のゼロパディングの検査を適用してから、浮動小数点に変換する。

プラナー WAV の比較では、書き出し前、書き出し後、計測後にローカルのファイル識別子、サイズ、時刻情報を照合する。元ファイルの変化を検出すると比較結果を返さない。

左右別に処理する独立WAVサンプルは、モノラルまたはステレオのPCMをブロック単位でローパスとリミッターに渡します。サンプルレート、チャンネル数、長さは入力と同じです。サンプルピークの上限は−120から0 dBFSまで指定でき、既定値は−6 dBFSです。

左右別に処理するWAVサンプルは、書き出した各チャンネルのピークを整数PCMのフルスケールに対する比率で返します。空の入力では全チャンネルが0になります。

オプションのローカルMCPアダプターは、CLIと同じWAV処理チェーンのスキーマと処理を使います。ツール一覧に表示するには、チャンネル別ローパス、チャンネル別先読みリミッター、末尾取り出しの関数が必要です。結果には新しいWAVのファイル名と、書き出したサンプルのチャンネル別ピークが含まれます。

MCPクライアントのサンプルは、書き出したWAVと入力を別の解析サーバーで比較し、チャンネル別の実測ピークを処理時の報告と照合します。

比較クライアントは解析サーバーが公開する区間数上限に従って長い範囲を分割します。応答の区間が指定範囲を先頭から順に埋めていることを確認し、1つのレポートにまとめます。

左右別WAV処理の比較クライアントは、区間の一覧を省き、ファイル全体のチャンネル別ピークとRMSを返すこともできます。

インストール済みライブラリを使うC++の和音の例では、3つのモノフォニックボイスに異なるノートIDとリリース時間を割り当てます。アプリケーションは各ボイスのステレオ出力を加算し、最後のリリース後に無音になること、ブロック分割が変わっても出力が一致することを確認します。 [独立ボイスを組み合わせる](../sdk/portable-dsp/README.md#mix-three-instrument-voices)

同じC++の和音サンプルは、順序付けたノートイベントをボイスプールに一括で渡す場合と8フレーム、17フレームに分ける場合を、各ボイスの個別合成と比較します。

インストール済みライブラリを使うC++の和音サンプルは、未使用のパスに再生用のステレオPCM16 WAVを書き出せます。試験は別の処理で読み直し、音符とエンベロープの位置、リリース後の無音、再実行時のファイル保持を確認します。

同じ和音サンプルは3バイト格納のPCM24にも対応します。両形式のイベント位置とフレーム数が一致し、PCM16ではゼロに丸められるサンプルがPCM24では保持されることを試験します。

Windowsでは、独立C++とC ABIで書き出した和音のPCM16・PCM24が、全ステレオフレームで量子化の1段階以内で一致した。この比較はLinux・macOS・WindowsのソースZIP検証に含まれる。

和音サンプルは真ん中の音のリニアゲインをフレーム8,192で半分にし、フレーム8,224でE4からF4に変更する。Windowsでは異なるブロック境界を使って両方のPCM形式を比較し、音程が変わるときも位相が連続することを独立した計算と照合した。

ソースZIPの試験では、Linux、macOS、Windowsでインストール済みライブラリを使う独立サンプルに和音WAVとWAVツールの両試験が登録されていることを確認します。

C++の `SineVoicePool` は事前に確保した容量の範囲でノートを割り当てます。アプリがイベントとストレージの上限を指定します。スロットはリリース中も占有されます。呼び出し元は、収まらないブロック全体を拒否するか、割り当てられなかったノートオンだけを破棄して件数を読むかを選べます。Windowsで両方針、再利用、再発音、プレーナー出力、独立ボイスを組み合わせた場合との完全一致を検証しました。 [ボイス割り当てAPI](../sdk/portable-dsp/README.md#sine-voice-pool)

C ABI 1のボイスプールは、インターリーブFloat32で従来の正弦波イベント形式を使います。インストール済みライブラリを使うCの例で、ボイスを使い切った場合、リリース境界での再利用、上限超過の拒否、リセットを確認します。Windows DLLでは従来のABI 1のエクスポートがすべて保持されます。 [Cから使うボイスプール](../sdk/portable-dsp/README.md#c-abi-sine-voice-pool)

任意のPython ctypes例は、既存の正弦波イベント型で同じボイスプールを公開します。Windowsで、単一ボイスのみの旧DLLとの機能差、複数ノートの同時発音、リリース境界での再利用、失敗時に部分適用せずに拒否することを確認しました。 [Pythonのボイスプール](../sdk/portable-dsp/README.md#python-sine-voice-pool)

単体レンダラーは、絶対フレーム位置で記述した同じJSONプログラム内で重なり合うノートイベントを受け付けます。Windowsではブロックサイズを変えてもPCMが完全に一致し、後のブロックで容量を超えた場合にも不完全なファイルを公開しないことを確認しました。 [ポリフォニックWAVの例](../sdk/portable-dsp/README.md#render-sine-voice-pool-wav)

任意のローカルMCPアダプターは、インストール済みCライブラリの機能に応じて、ボイスプールを独立したツールとして公開します。WindowsではCLIとのバイト単位の一致を確認し、単一ボイスのみの旧DLLではツールが公開されませんでした。 [MCPでポリフォニックWAVを生成](../sdk/portable-dsp/README.md#render-sine-voice-pool-over-mcp)

PythonのWAV例は、C ABIの任意の正弦波ボイスと固定ディレイも組み合わせます。2経路を加算してからPCM16への量子化を一度だけ行い、ルーティングの設定を返し、宣言されたプログラムの長さを保ちます。 [単体音源のセンドをPCM16に出力](../sdk/portable-dsp/README.md#render-sine-delay-send-wav)

ローカル標準入出力アダプターは、組み合わせたレンダラーを独立したツールとして公開し、1つのインラインプログラムと上限付きのセンド設定を受け付けます。Windowsのプローブは、記述子の検証、CLIとのバイト単位の一致、ボイスのエクスポートがない旧ライブラリでは公開されないことを確認しました。 [MCPで組み合わせたレンダー](../sdk/portable-dsp/README.md#mix-sine-delay-send-over-mcp)

任意のC ABIは、同じ音源をインターリーブFloat32向けに公開します。インストール済みライブラリを使うC試験で、事前確保したイベント容量、ノートの発音時刻、リセット、ブロック全体の拒否を確認しました。Windowsでは従来のABI 1の29エクスポートをすべて保持し、ボイスの関数を4つ追加しました。 [音源のC ABI](../sdk/portable-dsp/README.md#c-abi-sine-voice)

任意の単体Python例は、ctypesでインストール済み音源をレンダーします。Windowsで、ノートが複数ブロックにまたがる再生、不正イベントのロールバック、パラメーターの上下限、ボイスのエクスポートがない旧ABI 1ライブラリの検出を確認しました。 [Python音源の例](../sdk/portable-dsp/README.md#python-sine-voice)

単体のPCM16 WAVコマンドは、サンプルフレームの絶対位置でノートイベントを記述したJSONプログラムを読みます。処理の入出力の説明はライブラリを読み込まずに表示できます。Windowsではブロック分割を変えたときのバイト単位の一致、プログラムの厳密な検証、途中までの出力を残さないことを確認しました。 [JSONプログラムとWAVコマンド](../sdk/portable-dsp/README.md#sine-voice-program-wav)

任意のローカルMCPアダプターは、ライブラリが音源APIを公開していれば同じプログラムをインラインで受け取ります。Windowsでは直接レンダーとのバイト単位の一致と、2つの旧ABI 1ライブラリではツールが公開されないことを確認しました。 [MCPでノートプログラムを使う](../sdk/portable-dsp/README.md#sine-voice-program-over-mcp)

単体MCPクライアントは、レンダーしたWAVのファイル名を独立したWAV検査ツールに渡せます。音源のメタデータとともに、チャンネル別の実測ピーク、ピーク位置、区間ごとのRMSを返します。 [ノートプログラムのレンダーと検査](../sdk/portable-dsp/README.md#inspect-sine-voice-over-mcp)

任意の独立CLAP正弦波モジュールは、MIDI 1.0のNote OnとNote Offを受け取り、Portable DSPのプレーナー出力を使います。Windowsの参照ホストと独立Validatorは、サンプルレートの取り扱い、MIDIイベントの時刻、ステレオレンダーを確認しました。実運用DAWへの統合は未検証です。 [CLAP正弦波音源](../sdk/portable-dsp/README.md#clap-sine-instrument)

音源は全体のリニア出力ゲインを公開します。ホストはサンプルオフセットでゲインを自動化でき、パラメーターのflushで次のブロックの初期値も設定できます。Windowsではゲイン変更の順序と独立したCLAP状態の保存を試し、途中までの読み書き、新規インスタンスでの復元、不正入力の拒否、オーディオオートメーション中の復元を確認しました。実運用ホストへの統合は未検証です。

別の8ボイスCLAP音源は、インストール済みボイスプールを使い、容量を超えた新規ノートだけを破棄します。Windowsで、音が重なる発音、個別のリリース、9音目の上限、ゲイン状態の復元を確認しました。 [ポリフォニックCLAPプレビュー](../sdk/portable-dsp/README.md#clap-polyphonic-sine-instrument)

任意の計時プローブは、256フレームのバッファーで、インストール済みDSPを直接使う場合とCLAPモジュールを使う場合を比較します。経過時間のパーセンタイルと、バッファーの処理期限を超えた回数を報告します。Windowsの参照ホストでは、一部の呼び出しがこの期限を超えました。 [計測した負荷と計時プローブ](../sdk/portable-dsp/README.md#measure-polyphonic-clap)

<a id="ai-connection-for-ostf-clients"></a>
## OSTFクライアントのAI接続

[AI接続の草案](../../../../spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md)は、DAWと拡張向けに、認可、権限範囲付きの送信、切断、キャンセル、再接続を定義します。TypeScript/JavaScriptとPythonは、内容確認済みのSubmitを扱うマネージャーとGeneration Exchange 1.1アダプターを提供します。先行書き込みジャーナルと読み取り専用のProvider照会により、クライアント再起動後の復旧に対応します。両実装は読み取り前と確定結果の返却前に認可を検査します。JavaScriptのSQLite例はループバックHTTPで新しい権限の付与と取り消し、Provider・スコアの範囲・依頼元の分離を確認します。実Providerの認証とネイティブDAW統合は未検証です。 [APIと例](../sdk/API_REFERENCE.md#resume-an-ai-job-after-restarting-the-client)

JavaScriptの参照通信はステータス照会とキャンセル要求も扱います。同期SQLite書き込みの直前に権限を再検査し、キャンセル要求を確定できるのはワーカーの更新だけであることを確認します。この工程は既存の公開SDK呼び出しに関する統合試験の証跡を追加します。 [参照通信の手順](../../../../examples/sdk/daw-extensions/README.md#check-and-cancel-the-recovered-job)

TypeScript/JavaScriptとPythonのジョブスナップショットは、記録済みのキャンセルフラグを公開します。両方の再起動例では、SQLiteのコミット後に応答を破棄し、キャンセルを再送せずに状態照会でフラグを取得します。 [復旧手順](../../../../examples/sdk/daw-extensions/README.md#recover-after-losing-the-cancellation-reply)

<a id="ostf-interoperability-for-daw-extensions"></a>
## DAW拡張のOSTF相互運用

[外部ファイルと共有セッションの草案](../../../../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md#external-session)はTypeScript/JavaScriptとPythonのプロセス内マネージャーとして実装されています。[参照例](../../../../examples/sdk/daw-extensions/README.md#manage-an-external-session)では、接続ごとの権限、範囲付き同期、古い提案、Undo/Redo、別のSQLite接続からの競合書き込み、単体Coreファイルへの書き出しを試します。JavaScriptのIPC例は、独立した2参加者を接続し、通信チャネルに紐付いた購読、古い応答の拒否、新しいセッションへの明示的な再接続を確認します。形式に対応するビュー生成器、操作ハンドラー、認証済み通信、条件付き書き込みは呼び出し元が用意します。異なる製品間での通信、ネイティブDAW用バインディング、通常のOSTFファイルの安全な置換は継続課題です。 [処理の図解](../../../../examples/sdk/daw-extensions/README.md#connect-independent-participants)

JavaScriptの再起動例では、独立したマネージャープロセスが、前のプロセスがSQLiteに保存したスコアをバイト単位で一致する状態で開きます。新しいセッションは未保存の編集を含めず、古い購読を拒否します。参照試験はスコアのバイト列の復元を確認し、新しいセッション改訂の系列を開始します。 [再起動の図解](../../../../examples/sdk/daw-extensions/README.md#reopen-a-saved-score-after-restarting-the-manager)

同じ例は、別のマネージャーが新しい改訂をSQLiteに保存した場合、古いマネージャーがチェックポイントを上書きできないことも確認します。競合した保存が元のバイト列に戻す場合も同様です。ローカルの編集中の内容と、新しく確定した保存改訂が両方とも保持されます。 [保存競合の図解](../../../../examples/sdk/daw-extensions/README.md#detect-a-save-conflict-between-managers)

JavaScriptとPythonのSQLiteアダプターは、条件付き保存と操作の確定結果を同時に記録できます。両言語の試験は同じ結果の再取得、確定済み操作IDの下で異なる入力を拒否すること、確定結果の記録に失敗したときのロールバックを確認します。JavaScript例は確定済み書き込みの応答を破棄し、読み取り専用の結果照会で元の改訂を取得します。 [保存結果の図解](../../../../examples/sdk/daw-extensions/README.md#confirm-a-save-when-the-reply-is-lost)

言語間のサンプルは、両実装が作成した確定結果を同じSQLiteファイルから読み込みます。どちらの方向でも同じ結果を再取得でき、現在の保存改訂は変わらないことを確認します。 [言語間連携の図解](../../../../examples/sdk/daw-extensions/README.md#read-receipts-across-javascript-and-python)

両SQLite実装では、保持している正確なバイト列の識別情報で保存の確定結果を照会できます。JavaScriptの試験は、単体Coreまたは音声素材付きOSTFPの保存が確定する前と後に、マネージャープロセスを終了します。独立プロセスは元の確定結果を読み取り、結果がない場合を別の書き込み元が同じバイト列を保存した場合と区別し、元のWAVを含む現在のパッケージを開き直します。 [保存中断の図解](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-after-the-ostfp-manager-stops)

`--python` を指定した場合を含め、各SDKは音声素材付きOSTFPのジャーナルを書き、別々の試行で停止します。独立したJavaScriptとPythonの読み取り側で、元の確定結果、現在のアーカイブとWAVの識別情報を含む8件の復旧レポートすべてが一致しました。 [復旧の試験手順](../../../../examples/sdk/daw-extensions/README.md#recover-a-save-after-the-manager-stops)

両実装は別途保持したOSTFP提案を明示的に再送します。条件付きの確定、既存の確定結果、競合、ZIPの欠落、別の有効なZIPを試します。バイト列を取得できない場合や一致しない場合はチェックポイントを保持します。5件すべてのレポートで、現在のアーカイブとWAVの識別情報が一致しました。 [再送の図解](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#retry-with-the-retained-ostfp)

1つの改訂を起点に、別々にジャーナルへ書いた2つの保存要求が同じZIPのバイト列を提案できます。どちらの順で再送しても、確定した操作だけが成功し、後の操作は競合になります。Pythonのオプションを使うと、Pythonを確定側と競合側の両方で試せます。 [再送の図解](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#retry-with-the-retained-ostfp)

[DAW拡張の草案](../../../../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md)では、音源、エフェクト、その他の拡張が任意に実装できるファイル取り込み、プロジェクト読み取り、確定改訂の同期、編集提案を定義します。[読み取りと同期の参照例](../../../../examples/sdk/daw-extensions/README.md)は既存のTypeScript Project Syncと歌詞範囲読み取りAPIを使い、同一プロセス内で権限の異なるビュー、確定とUndo、古い応答、権限の取り消しを検証します。VST3・M4L専用のバインディングとホスト側の編集トランザクションは継続課題です。

<a id="ostf-tools-project-sync"></a>
## OSTF ToolsのProject Sync

[Project Sync仕様](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md)は、Toolウィンドウが表示していない範囲もスナップショットを自動更新する仕組みを定義します。TypeScriptとPythonは、プロセス内での権限範囲付き購読、改訂チェック、遅れて届く応答を拒否して失効したビューを隠すToolクライアントを提供します。Windowsの2つのネイティブ試験インスタンスで、草案のABIを使った通知、スナップショット取得、Undoを確認しました。独立DAWへの統合は未検証です。

Windowsの試験は、ホストに旧接続向けの通知が待機している間に読み取り権限を差し替えるケースも確認します。旧データソースはスナップショット取得を拒否し、新しいToolビューは新しいプロジェクトのセクション改訂に追従します。 [ネイティブの手順と試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#verify-a-queued-notice-across-a-subscription-change)

TypeScript/JavaScriptとPythonは、有効なProject Sync購読を差し替えるホスト操作を提供します。外部セッションのマネージャーは、同じ操作で認可済みの編集ハンドラーも差し替えられます。SQLite例は差し替えを試し、保存・再読込・Undoを通じて古い読み取り、通知、編集提案を拒否することを確認します。 [権限を差し替える例](../../../../examples/sdk/daw-extensions/README.md#replace-the-read-and-edit-grant)

JavaScriptのIPC参照例は、参加者のプロセスが接続したまま購読を差し替えます。別の通信チャネルから新しい購読を利用できないことと、Undo後に届く古い範囲の遅延応答をクライアントが拒否することを確認します。 [独立した参加者の例](../../../../examples/sdk/daw-extensions/README.md#connect-independent-participants)

Windowsの参照例は、共通VST3の提案インターフェースからスケール編集を受け取り、古い提案の再適用を拒否します。2つのネイティブ試験コンポーネントが、SQLiteへ保存したCore編集とUndoに基づくビューを読みます。一方のToolは権限範囲を縮小しても選択済みノートを保持し、もう一方は保存済みのハーモニーとその復元を追跡します。 [保存済み編集とUndoの図解](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-views-from-a-saved-edit-and-undo)

同じWindows試験を、WAVとProduction Sessionを紐付けたOSTFPでも実行します。保存済みScoreとProductionのハッシュを照合し、音声ファイルと制作設定を保持して、Undoで元のZIPを復元します。任意のPython参照ホストを使う場合、両ホストが同じネイティブ提案を取得し、保存する各ファイルのバイト列が同じになり、それぞれのSQLiteへの保存をUndoできます。 [OSTFPでの試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-views-from-a-saved-edit-and-undo)

SQLiteへの競合書き込みがあった場合、OSTFP参照試験は、保存の失敗、再送、ローカルUndoの保存の試行によって新しいチェックポイントが変更されないことを確認します。Project Sync改訂を進めるのはローカルのRedoとUndoだけです。競合と通知の確認には、JavaScriptのホスト側SDKを使います。

JavaScriptとPythonの外部セッションマネージャーは、未保存の変更がないセッション改訂で、検証済みの保存成果物を明示的に読み込めます。SQLite例は未保存の状態での拒否、同じバイト列を読み直したときに変更しないこと、ビュー生成に失敗しても購読側が変わらないこと、新しい基準に対する次回の条件付き保存を検証します。 [再読込の例](../../../../examples/sdk/daw-extensions/README.md#reload-an-externally-saved-score)

TypeScript/JavaScriptのセッションは、アーカイブ全体を複製せずに成果物が完全に一致するかを調べます。再読込でも成果物を変更しない編集でも、管理下のスナップショットを最大64 KiBずつに分けて比較します。Pythonは変更不能なバイト列を直接比較します。

JavaScriptとPythonの音声素材付きOSTFP参照例は、受理した再読込からSQLiteの保存改訂を引き継ぎます。両方で、保存成功、新しい保存改訂で同じバイト列を再読込するケース、その後の競合書き込みを試します。保存済み、未保存のローカル版、競合側の各パッケージについて、ZIP内のファイル名と内容が両実装で一致します。 [OSTFPの保存改訂の試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#reload-an-ostfp-and-carry-its-storage-revision-forward)

両参照例は、後の確定で別のタイトルが保存された後、独立したSQLite接続から、再読込後の最初の保存の確定結果を取り直します。結果を取得しても新しい保存済みパッケージは変わらず、購読側は明示的な再読込後にそのタイトルを取得します。 [保存結果の取得手順](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-a-save-response-after-reload)

両参照例は、ビュー生成に失敗した後の再試行を試します。再読込が成功するまで、プロジェクト改訂、購読中のビュー、条件付き保存用のトークンは従来の状態を保ちます。 [OSTFPの保存改訂の試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#reload-an-ostfp-and-carry-its-storage-revision-forward)

両参照例は別の操作IDで同じバイト列が保存されても、SQLiteに届かなかった元の操作が確定したことにはならないと確認します。再送は競合を返し、Undoでは従来の再読込条件を適用しながら、新しいプロジェクト改訂を公開します。 [保存結果の確認手順](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-a-save-response-after-reload)

両実装で、マネージャーが明示的に確認した破棄と再読込は、確認対象の未保存改訂を置き換えられます。音声付きOSTFPの参照例で、購読を保持し、履歴を消去し、更新されたストレージトークンで条件付き保存ができることを確認します。 [破棄と再読込の例](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

WindowsのVST3試験は、破棄と再読込の前後で、購読権限に応じたOSTFPのスナップショットを使います。2つのインスタンスが古い応答を拒否しました。ノートの閲覧権限をセクションに変更すると、参照ホストは古い接続に対する待機中の通知を破棄し、SDKクライアントは古いスナップショットを拒否します。タイトルの購読は引き続き有効です。次の編集で両Toolが1回ずつ更新され、保存操作だけでは新たなビュー取得は生じません。 [ネイティブVST3の検証](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

保存済みOSTFPを開き直した後、参照例はセクション用Toolを改訂1の新しいセッションに接続し直します。旧セッションで待機していた改訂9の通知は破棄され、最初のToolは元の接続に留まります。 [ネイティブVST3の検証](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

C++の参照ホストには、Toolごとに1つの通知ルーターがあります。ルーターは別のToolのトークンを拒否し、接続の差し替えが拒否された場合は従来の接続トークンを保持し、終了した接続からの通知は破棄します。 [参照ホストのヘルパー](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

Windowsの試験では3つ目のToolを別のOSTFPセッションに接続します。どちらのセッションも他方のプロジェクトからの通知を拒否しました。各Toolは自身の接続を対象とする通知を受け取った場合だけ、ビューを再取得します。 [別プロジェクトでの試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

両OSTFPセッションで編集により2つずつ改訂が生じます。Windowsの試験は、新旧、重複、別プロジェクト、終了済み接続の通知を混在させ、各Toolが最新改訂を1回だけ取得することを確認します。JavaScriptクライアントは最新改訂を待つ間に届く古いスナップショットや別プロジェクトのスナップショットを拒否します。 [異なる通知を混在させる試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

Windowsの試験は、一方のデータソースを改訂2に留めたまま、対応するToolに改訂3を要求させます。別のToolは更新できます。遅れていたデータソースが改訂3に達すると、2回目の改訂3の通知なしで対応するToolが改訂3を読み取ります。 [データソースの遅延試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

ネイティブプローブは続いて、改訂4を待つ間に接続を解除し、同じToolを改訂1の新しいタイトル購読へ接続します。以前のデータソースから新しいスナップショットは届かず、SDKクライアントは終了済みセッションの遅延ビューを拒否します。 [読み取り待ちでの再接続試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

ネイティブToolは差し替え先の購読でも最初の編集通知を受け取り、改訂2を1回だけ取得します。前セッションの遅延通知や、新しい改訂の重複通知で追加の取得は発生しません。 [再接続後の最初の編集](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

Windowsのプローブは、プロジェクト改訂1での権限差し替えの前後に、同じToolから同一のスケール編集提案を取得します。失効した購読の提案が拒否されても、保存内容と通知は変わりません。ホストは差し替え先の提案を受理して保存し、WAVと元のチェックポイントを保持します。 [再接続後の提案](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

両ホスト実装は、終了済み、読み取り専用、書き込み可能のネイティブ接続から得た同一の提案を処理します。読み取り専用の提案は権限差し替えの前後とも適用できず、書き込み可能な購読で取得した提案だけが保存されます。両実装は再送を拒否し、保存したOSTFP内の全ファイルで一致し、保存済みUndoで元のZIPを復元します。 [Undoと再送の検証](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

両実装は、同じ書き込み可能な購読が有効なままでも、ホストがタイトルを編集して改訂が進むと、保留中の提案を拒否します。現在のスコアに対してVST3へ新しく要求すると、同じ提案バイト列が返ります。その新しい応答を適用しても保存済みタイトルを保持します。2回の保存付きUndoで、タイトルだけを変更したZIP、元のZIPの順に復元します。

元のZIPをバイト単位で復元した後でも、一度も適用しなかった改訂1の提案は期限切れのままです。両実装はRedoで2つのチェックポイントを復元し、権限範囲に応じたタイトルとハーモニーのビュー、保存バイト列の完全一致を確認します。

Redoで戻したスケールが未保存の間に、独立したSQLite書き込み元が先に保存を確定します。両ホストは保存とその再送を拒否し、ローカルのバイト列とビューを保持して、先に確定したOSTFPの全ファイルを照合します。 [Redo後の保存競合の図解](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

確認済みの破棄と再読込では、先に確定した保存トークンを採用し、購読を保持して、それまでのUndoとRedoの履歴を消去します。新しいネイティブ提案は両実装で保存でき、保存付きUndoは先に確定したZIPをバイト単位で復元します。

Windowsの2つのVST3試験インスタンスは、JavaScriptとPythonのホストが出した通知と権限範囲付きビューを別々に再生します。44工程の結果は両SDKで一致しました。各インスタンスは、編集の確定・再読込・Undo・Redoのたびに1回だけビューを取得し、拒否された操作や保存では取得しません。

別の再現試験では、待機中の再読込通知より先にスケール編集通知を届け、両方を重複して送ります。各インスタンスは自身の改訂11のビューを1回だけ取得し、途中の改訂は取得しません。

ハーモニーのビューだけが遅れていても、タイトル用Toolは改訂11を取得します。ハーモニー用Toolは古い通知が届いても改訂11を待ち続け、データソースが追いついた時点で追加通知なしに1回だけ取得します。

ネイティブ試験では、取得待ちのハーモニー接続の権限も取り消します。両SDKホストは同じ改訂でセクションの権限を新たに発行し、失効した権限での読み取りを拒否します。ネイティブToolは接続時とUndo後に記録済みのセクションビューを読み取ります。既存のタイトル用Toolは元の権限でプロジェクトの更新に追従します。

競合からの復旧中、同じ改訂のまま編集権限を読み取り専用のセクション権限へ差し替えると、両SDKの例でVST3の未確定のスケール提案が拒否されます。古いハンドラーは呼び出されません。編集中と保存済みの成果物はいずれも保持され、通知は送られません。

未定義の読み取り範囲を指定して差し替えに失敗すると、両方の例で元の権限が残ります。保留中のVST3編集はその権限で一度だけ保存でき、重複した要求は拒否されます。Undoは保存済みのOSTFPをバイト単位で復元します。

ネイティブ試験では、範囲の差し替えが拒否された後もToolの接続を維持します。次の編集確定とUndoで1回ずつビューを取得し、拒否された差し替えと2回の保存では取得しません。

改訂13の編集通知より先に改訂14のUndo通知が届くと、ビューの内容が改訂12と同じでも、Toolは改訂14を1回だけ取得します。遅れて到着した改訂13の通知では追加取得は発生しません。

WindowsのToolは、遅れて到着した改訂13のスナップショットも、復元後の内容を持ちながら改訂13と記された応答も拒否します。正しい改訂と権限を持つスナップショットが届くまで、要求する最低改訂は14のままです。

JavaScriptとPython SDKのクライアントは、タイトル、ハーモニー、セクションについて、古い応答を拒否する同じ検査を直接行います。別の購読から届いた改訂14の応答も拒否されます。自身の改訂14のビューを受理すると更新待ちが解除されます。

Undoが改訂14でバイト単位で同じOSTFPを復元しても、一度も適用していない改訂12のVST3提案は両ホストで拒否されます。同じ権限で取得した新しい提案は改訂15で保存でき、その後のUndoは外部から保存されたZIPを完全に復元します。

編集の準備時に必要なビューが1つでも生成されなければ、両ホストはプロジェクト、保存パッケージ、現在のすべてのビューを保持します。同じ提案IDと元の改訂で再送すると、すべてのビューが揃った時点で1回だけ確定します。

ネイティブ試験では、ビュー生成に失敗したときも、2回の保存時も、ビューを取得しません。両方の試験Toolは編集が成功した改訂15と、Undoの改訂16でそれぞれ1回取得します。

準備済みの再送候補を公開する前に、JavaScript例は進行中の非同期編集を、Python例は同期ハンドラーへの再入を検査します。読み取りは確定済みの改訂だけを返し、公開完了までは別の編集、保存、権限差し替え、Undoを拒否します。

両ホストはUndo・Redo中のビュー生成失敗も試します。失敗した操作では履歴、ビュー、保存内容を保持し、それぞれの再試行で対応する以前のパッケージをバイト単位で保存します。 [ビュー公開と再試行](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#retry-when-an-authorized-view-cannot-be-generated)

Windowsの試験では、失敗した2回の復元とその保存でビューを取得しないことを確認します。各Toolは、再試行でUndo・Redoが成功したときと、その後のUndoで1回ずつビューを取得します。

VST3のベロシティ編集に失敗した後、両ホストはスケールのRedoを実行できる状態を保持します。同じ復元済みZIPを起点にベロシティ編集に成功すると、以前のRedo履歴を消去します。両ホストでベロシティの変更を保存でき、WAVを保持してUndoもできます。

新しい編集履歴の分岐を扱う9工程の試験では、ネイティブToolの一方がタイトルを、もう一方が選択済みノートを読み取ります。編集失敗、Redoの拒否、保存ではビューを読みません。ノートビューは改訂21でベロシティ90を示し、Undo後の改訂22で100に戻ります。

独立したNodeホストは、保存済みのベロシティ編集をSQLiteから直接開きます。パッケージと参照先WAVの識別情報を照合し、両ビューを改訂1で開始し、保存元ホストの購読からの読み取り要求と通知を拒否します。

両SDKは、互いが保存したベロシティ編集を独立プロセスで開き直します。双方向の引き継ぎで、タイトル、選択済みノート、ZIPとWAVの識別情報、SQLiteの保存改訂が一致します。

Windowsのプローブは、独立した2つの読み取りビューを改訂1で再生します。新しい接続ごとに、最初のビュー取得の前後に届く旧改訂21の通知を破棄します。

開き直した各ホストは続いて、改訂2でローカルのタイトルを編集します。タイトルビューは変わりますが、ノートのベロシティは90のままで、WAVとSQLiteの保存済みチェックポイントは変わりません。ネイティブToolは新しい接続で改訂2を各1回取得します。

別の保存経路では、開き直したホストはベロシティ変更のチェックポイントを基準に、タイトル編集を条件付きで保存します。元の両ホストは、ローカルUndo後の古い保存要求を拒否します。独立した読み取り側が保存済みのタイトルとノート、変わっていないWAVを確認します。

元のホストは未保存のUndoを明示的に破棄し、範囲付きの両購読を維持して、新しい保存改訂を採用します。その後でタイトル編集を行うと、両SDKはその改訂を基準に保存します。独立した読み取りとパッケージ内ファイルの比較で、再開後のタイトル、ベロシティ、WAVを確認します。

Windowsの再現試験は元のホストが復旧する経路を扱います。保存や再読込が拒否されても、Toolはローカルビューを維持します。各Toolは改訂25で採用したタイトルとノート、改訂26で行った後続編集のビューを、それぞれ1回ずつ取得します。

開き直したホストは保存の確定結果をSQLiteに記録します。その後に別の保存が行われた場合でも、独立した読み取り側は、元の期待改訂、操作ID、パッケージの正確な識別情報を使って以前の確定結果を取得できます。最新のOSTFPと、そのバイト列を使った照会は別々に確認します。

引き継ぎの際は、書き込み前に提案した成果物の識別情報も記録します。両方の書き込み側は保存を確定し、応答を返さずに終了します。元のホストは保存を再送せず、記録した識別情報で確定結果を取得して編集を再開できます。

同じ書き込み側がSQLiteへの書き込み前に終了した場合、確定結果の照会は該当なしを返し、元のチェックポイントのバイト列と改訂は変わりません。その改訂を基準に明示的に再送すれば確定できます。両SDKでは、独立した書き込み側が同じOSTFPを別の操作IDで保存する場合も確認します。中断した操作には確定結果がなく、以前の保存改訂を基準に再送すると競合になります。

WindowsのOSTFP参照試験は、各SDKの書き込み側がSQLiteのコミットロックを取ろうとしている間、読み取りトランザクションを開いたままにします。既存の読み取り側から見えるのは以前のOSTFPで、新しい確定結果は見えません。新規の読み取りでは、コミット後に新しいパッケージと確定結果がそろうこと、タイムアウトでロールバックされた場合は元のパッケージだけが残ることを確認します。

WALを有効にした別のSQLiteデータベースでは、既存の読み取りトランザクションを開いたままでも両SDKの書き込み側がコミットできます。新しいSDK接続は確定済みOSTFPの正確なバイト列と対応する確定結果を取得します。既存の読み取り側も、以前の読み取りトランザクションを終了すれば両方を取得できます。

WindowsのネイティブProject Sync試験は、Ubuntu CIで作成したnpm・wheelを別環境へインストールしても通過しました。隔離した利用側で、権限範囲内のVST3読み取り、古い通知と提案の拒否、再接続、結果の再取得、単体Coreと音声付きOSTFPの保存済みUndo・Redoの完全復元を確認しました。両実装はWALチェックポイントを開き直し、音声素材を保持しました。別途取得したWindows CIのレポートは、Windowsの利用環境で9工程と出力検査に通過しました。別のソースコミットへのすり替えと、再読込時の出力の1バイト改変は拒否されました。 [インストール済みパッケージ](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47619899099/artifacts/15975421026) · [ネイティブ再現試験のレポート](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47627017220/artifacts/15978450141)

WALモードで意図的に確定結果の挿入を失敗させると、チェックポイントの更新もロールバックされます。既存と新規の読み取り側はいずれも、以前のOSTFPをバイト単位で取得し、新しい確定結果は取得できません。障害を取り除き同じ保存を再送すると、両SDKで保存改訂が1回だけ進みます。

4言語の閲覧版には、操作IDによる読み取り専用の復旧と、既定のロールバックジャーナルとWALで読み取り側から見える内容の違いを検証した結果を掲載しています。 [保存結果とSQLiteの分離](../examples/sdk/tools-editing/README.md#recover-a-lost-save-response-by-operation-id) · [Project Syncホストの再読込と保存競合](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#verify-which-save-committed-after-reopening)

4言語の閲覧版は、新しいVST3とCLAPインスタンスでの復元、共通のOSTFPでVST3状態だけを置き換える操作、過去のUndoが並行した保存と競合した場合に先に確定したチェックポイントを保持するケースも扱います。 [ネイティブ状態の復元手順](../examples/sdk/tools-editing/README.md#restore-state-in-fresh-instances)

同一プロセス内のPython参照クライアントは、権限範囲付きの同じメソッドで、Windows上のVST3・CLAPのゲインを照会して編集します。ホストは提案を確認し、Undo時には確認済みのプロジェクト改訂を照合します。提案を送ったクライアントは、接続中であれば再度書き込んだり確認を表示したりせずにApplyの結果を取得できます。外部通信と再起動後の復旧は、この試験の対象外です。 [ホスト確認付き参照クライアント](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

ホストが管理する子プロセスは、上限付きローカルバイナリーパイプを通じて同じ操作を使えます。WindowsではPythonとNode.jsから同じネイティブVST3・CLAPセッションに接続します。Node.jsはTypeScript SDKで提案を作成し、カタログを解析します。正確なUndo、確定結果の分離、クライアントが送った確認の拒否、承認中のプロセス終了を検証しました。ネットワーク通信と独立DAWへの導入は未検証です。 [ローカルパイプの再現試験](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

参照パイプの `describe` メソッドは、フレームの上限、要求のJSON Schema、提案の交渉方法を、クライアントに与えた権限とは別に公開します。Windowsでは、読み取り専用クライアントはApplyを見つけられますが、ホストは確認を表示する前に編集を拒否します。 [プロトコル機能の照会](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

任意のMCP標準入出力アダプターは、ホストから権限を与えられたクライアントに同じ入力スキーマと検証を使います。独立したJSON-RPCクライアントで、Windowsの両ネイティブ試験モジュール、ホスト確認、構造化された確定結果、Undo、読み取り専用での拒否を検証しました。実運用DAWとホスト型エージェントへの統合は未検証です。 [MCP参照試験](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

WindowsのMCPライフサイクル試験は、ネイティブ書き込み前のキャンセルと切断、編集の確定後に応答がキャンセルされた場合の結果取得、IDとバイト列が同じApply要求の重複実行を確認します。参照実装はネイティブ書き込みやMCP応答の重複を防ぎます。 [キャンセルの再現試験](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

利用側ホストは、MCP参照実装に制御スレッドで動かす処理を渡せます。Windowsの試験は、ネイティブの読み書き、確認、接続終了がそのスレッドで実行されることを確認します。同じライフサイクルの試験は既定のワーカースレッドでも通過します。 [制御スレッドでのライフサイクル試験](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

WindowsのMCP保存試験は、OSTFPチェックポイントの保存機能とともに制御スレッド実行を検証します。条件付き保存の前にキャンセルを検出するとネイティブ側の仮変更を元に戻し、確定後にキャンセルされてもApplyの結果を取得できます。SQLiteの両ジャーナル方式で同じネイティブ状態を開き直せ、Undoで元のアーカイブを完全に復元できます。 [MCPでの保存試験](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

ローカルクライアントとMCPクライアントは、Undoにも操作IDと期待するプロジェクト改訂を指定できます。確定したUndoの応答がキャンセルされた場合は、確定結果の照会と同一要求の再送で以前の結果を取得し、その後に保存した編集を保持します。この結果は元の有効な接続に限定されます。 [Undoの確定結果を取り直す試験](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

macOSの `tools-au-reference` ジョブは、共通参照ホストでカタログの照会、出力音量を25%に変更、新しいApple Multichannel Mixerへ対象値を明示的に再適用、Undoを検証しました。48 kHzのモノラルFloat32をオフラインで確認し、編集直後と再適用後の出力が一致し、Undoで元のサンプルに戻りました。ネイティブのプロパティリストだけを読み込むと、そのミキサーの値は100%のままでした。外部AUと時間指定のオートメーションは未検証です。 [AUの参照試験手順](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) · [macOS音声試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47557949853/job/145792404162)

AU参照試験は、25%のゲインをSource Tick 0のProductionデバイス用の正規化ステップ点としても保存します。macOSでは開き直したOSTFPから期待どおりのサンプルを復元し、製品または許可範囲に含まれるパラメーターが一致しなければ拒否しました。確認範囲は初期値の点で、時刻を指定したAUオートメーションは未検証です。 [macOSのOSTFP試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47558519598/job/145794180770)

元の読み取り側が開いたまま、2回目のタイトル編集を確定します。新しいSDK接続は正確な識別情報で両方の確定結果を照合し、最新のOSTFPを読み取ります。それぞれの結果を、もう一方のパッケージの識別情報で照会すると拒否されます。

別のWALを使ったUndo試験では、開き直した各ホストがタイトルとノートのビューを復元し、以前のチェックポイントとバイト単位で同じOSTFPを保存します。最初の保存と保存付きUndoは操作IDと保存改訂が別々です。元のOSTFPのバイト列が現在のファイルと一致していても、以前の保存改訂を指定した条件付き書き込みは競合します。

開き直したホストはタイトル編集をRedoして、SDKのタイトルとノートのビューを更新し、2つ目のZIPと完全に一致する内容を4番目の操作IDで保存します。4件の確定結果は引き続き読み取れます。Redo後も、2番目の改訂を指定した条件付き書き込みは競合します。

WindowsのVST3試験は、各SDKのWAL試験の記録7工程を、タイトルとノートのToolインスタンスで再生します。各Toolは、オープン、編集、Undo、Redoで1回ずつビューを取得します。3回の保存では追加取得は発生しません。 [WAL保存とTool通知の図解](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-wal-saves-and-follow-undo-and-redo)

通知を遅らせる試験では、データソースの改訂を進めながらUndo通知を保留します。両ToolはRedoが届くまで改訂2のビューを維持し、改訂4を1回取得します。その後に遅れたUndoや重複Redoが届いても、改訂4を保持します。

別のWAL試験では、Redo後にノートのデータソースだけを改訂3に留めます。タイトル用Toolは改訂4をすぐに読み、ノート用Toolは改訂4の要求を保留します。データソースが追いつくと、追加通知なしに改訂4を1回取得します。

同じ試験は、改訂4で期待されるバイト列を含みながら、改訂3と記されたノートビューも返します。Toolはこのビューを拒否し、改訂4の要求を保留したまま、正しいラベルの応答だけを受理します。タイトル用Toolは取得を繰り返しません。

両SDKは改訂4で、ノートの購読を音高だけに限定した購読へ差し替えます。Windows試験では、広い範囲のノート読み取りを待っている間に、ホストが音高データソースを接続します。終了したデータソースには以後の要求が届かず、タイトル用Toolは再取得せずに改訂4のビューを保持します。

既存のタイトル権限で、新しいタイトルを改訂5として公開し、保存できます。ネイティブのタイトル用Toolと音高専用Toolは新しい改訂を各1回読み取ります。保存では対応する確定結果が記録され、追加のビュー取得や終了済みデータソースへの要求は発生しません。

両SDKホストはまず、終了済みの全ノート権限と音高専用の読み取り権限で送った同じタイトル提案を拒否します。編集ハンドラーは呼ばれず、プロジェクト改訂、ビュー、チェックポイント、確定結果は変わりません。その後、既存のタイトル権限で送ると1回だけ確定します。

4言語の閲覧版では、WALの再現試験で遅れて届くUndo通知、読み取り待ちのノート購読を音高専用に差し替える操作、開き直した後に失効済み権限を拒否する手順を扱います。 [WAL通知と権限の再現試験](../examples/sdk/tools-editing/README.md#refresh-wal-views-after-delayed-notifications) · [権限範囲の差し替えと保存競合の図解](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#narrow-a-subscription-and-keep-editing-after-reopening)

4言語のProject Sync閲覧版には、編集を保存するコマンド、ノート購読から音高専用購読への切り替え、ソースの全36図があります。Windowsの試験では、単体Coreの経路に続き、両SDKでOSTFPの経路を実行し、Redo後のベロシティ編集まで確認しました。 [ノート編集と音高専用ビュー](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#keep-note-editing-separate-from-pitch-only-views)

保存後、両ホストは現在のプロジェクト改訂で、認可済みタイトル権限を使って同じ提案を再送します。応答は `SDK.IDEMPOTENCY_CONFLICT` で、新しい確定結果、OSTFPの正確なバイト列、範囲付きビューを保持します。VST3試験では追加のビュー取得は発生しません。

同じタイトル権限でも、新しい提案IDで異なるタイトルを適用できます。両SDKはプロジェクト改訂6を保存し、以前の確定結果を保持しながら、そのOSTFPの正確な識別情報を持つ新しい確定結果を返します。有効な2つのVST3ビューは編集時に1回ずつ更新され、保存中はキャッシュ済みのビューを保持します。

別のSDKを使う独立プロセスは、WALチェックポイントを開き直し、OSTFP、WAV、タイトル編集の確定結果2件を確認します。続いて改訂1からタイトル用と音高専用の購読を開始します。以前の通知と読み取りIDは拒否されます。ネイティブ試験では、新しいToolごとの1回の取得の前後で、以前の接続の通知を破棄します。

開き直したホストは、提案が現在のプロジェクト改訂を指していても以前のタイトル権限を拒否します。同じ提案を新しい権限で送ると、改訂2で1回だけ適用し、再読込時の保存改訂を基準に保存します。2つの新しいネイティブビューは編集時に各1回取得されます。拒否と保存では追加取得は発生しません。

開き直したホストに未保存のタイトル編集がある間に、別プロセスが競合するWAL保存を先に確定します。両SDKホストは競合時にローカル編集と音高専用の権限を保持します。ネイティブToolはローカル編集と明示的な変更破棄・再読込でビューを取得し、保存が拒否されたときは追加取得しません。

ホストは既存の権限で新しいタイトル編集を公開し、再読込で採用した保存改訂を基準に保存します。WAVのバイト列と音高専用ビューは変わりません。編集再開後の保存と競合側の保存では確定結果をどちらも取得でき、拒否された保存の結果は記録されません。

参照試験では、確定結果の挿入を失敗させて、編集再開後の最初の書き込みをロールバックします。ライブ編集と採用したチェックポイントは変わりません。同じ操作IDで明示的に再送すると1回だけ保存され、どちらの試行でもネイティブToolはビューを取得しません。

別のWALチェックポイントでは、ロールバックから再送までの間に独立した保存で保存改訂が進みます。両SDKは古い再送を拒否し、ライブのタイトルビューと音高専用ビューを維持し、競合側のOSTFPと確定結果を変更しません。元の操作には確定結果がありません。

両ホストは古い下書きを明示的に破棄し、その間に保存されたOSTFPを読み直して、新しい編集をその保存改訂を基準に保存します。ネイティブToolは再読込と編集のそれぞれで、許可されたビューを1回ずつ読み、保存時には追加取得しません。

新しい編集をUndoすると、その間に保存されたOSTFPがバイト単位で復元され、新たな確定結果とともに保存されます。元の確定結果も引き続き取得できます。バイト列が同じでも古い保存改訂を指定した書き込みは競合します。ネイティブToolはUndoで1回読み取り、保存時にはキャッシュ済みのビューを保持します。

Redoの結果を保存すると、復旧後の編集のZIPを新しい保存改訂に戻します。同じZIPに対応する2つの確定結果は両方とも有効です。元の編集と同じバイト列でも、条件付き書き込みに元の古い改訂を指定すると競合します。Windowsの試験では、RedoでToolごとに1回取得し、保存では追加取得しません。

両SDKの参照ホストは、Redo後に新しいノート編集権限を使用します。全ノートビューでベロシティが変わり、音高専用ビューには同じ音高だけが残ること、両ホストが保存したOSTFPがバイト単位で一致することを確認します。元のWAVと有効なScoreの紐付けは保持されます。Windowsの試験では編集時に1回更新し、保存時は更新しません。

同じ提案を最初に音高専用の権限で送ると、編集ハンドラーは呼ばれず、チェックポイントは変わらず、確定結果も作られません。Windowsの試験では、拒否時に追加のビュー取得はありません。編集権限を持つクライアントは引き続き同じ提案を適用し、保存できます。

各SDKは相手が保存したベロシティのチェックポイントを独立して開きます。新しいタイトル・音高専用・ノートの購読は改訂1から始まり、保存元セッションの通知と読み取りIDを拒否します。読み取り側は、保存済みノート、WAVの正確なバイト列、Redoとベロシティ編集の保存結果を確認します。

WindowsのVST3参照プローブは、開き直したノートビューと音高専用ビューも再生します。両インスタンスは改訂1を1回だけ取得し、以前の接続から遅れて届いた改訂10の通知を拒否します。

ノートのスナップショットがまだ利用できない間に、新しい音高専用Toolが自身のビューを取得します。ノート用Toolは改訂1を要求し続け、自身のスナップショットが利用可能になった後の更新で1回だけ取得します。

開き直したホストは新しい権限でタイトル編集を保存します。両SDKは同じOSTFPのバイト列を生成し、ベロシティと音声を保持します。再接続したVST3 Toolは通知が重複しても改訂2を各1回だけ取得し、新しい保存結果と以前のベロシティ編集の保存結果をどちらも読み取れます。

同じホストはその編集のUndoを保存し、ベロシティ編集後のOSTFPをバイト単位で復元します。元のベロシティ編集とUndoの確定結果は同一バイト列を指し、保存改訂は異なります。各VST3 Toolはプロジェクト改訂3で1回取得し、保存時にはキャッシュしたビューを保持します。

Redoを保存すると、タイトル変更後のZIPが別の確定結果で保存されます。同じZIPに対応する以前のタイトル改訂を指定した条件付き書き込みは競合し、確定結果を作りません。WindowsのVST3 Toolは両方とも改訂4を1回読み取り、保存時はキャッシュ済みのビューを保持します。

WindowsのVST3は、直接読み込んだ場合と接続した状態での再現試験の両方で、Redo後の新しいベロシティ提案を返します。NodeとPythonは、音高専用の権限を通した提案を拒否し、ノート編集権限を通すと同じ編集済みOSTFPを保存します。ベロシティ65が見えるのはノートビューだけです。元のWAVと以前の確定結果は保持されます。

外部Project Syncチェッカーは、Editing Profileチェッカーとは別に、DAWで実測した証跡を検証します。アダプターのインターフェースは有効な2つの購読、権限範囲の切り替え、旧接続の通知を使った再現試験、保存・Undo・Redo・再読込を扱います。2つの出力についてScoreと紐付いたWAV、ManifestとProductionのハッシュを確認します。チェッカー自体は模擬アダプターで回帰試験済みです。独立DAWでの実行は未検証です。 [外部チェッカー](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

チェッカーは照合済みの出力をそのまま保持し、レポートと参照試験データに照らしてオフラインで再検証します。Windowsの模擬アダプター試験は、改変した出力ハッシュ、レポート側のハッシュも更新して改変した紐付きWAV、埋め込まれた複製と異なるトレースを拒否しました。オフライン合格が示すのは提出物の検証結果です。第三者DAWでの動作を示すには、元の実行とホストの記録も必要です。 [オフライン検証手順](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

WindowsのSDK参照ホストは、実際のEditing Profile VST3のベロシティ提案、2つのTypeScript Project Syncクライアント、SQLite保存を使って、外部チェッカーの全シナリオを実行しました。観測した9工程は検査に通過し、2つの実際のOSTFP出力もオフラインで再検証できました。これは参照ホストでの結果で、独立DAWでの試験は未実施です。 [証跡を出力する参照ホスト](../../../../examples/sdk/tools-editing/project-sync-evidence-host.mjs)

Windows CIはEditing Profileの試験モジュールをビルドし、Linuxでのオフライン検証用にProject Syncレポートと出力を公開します。参照アダプターは、編集プロセスの終了後に新しいプロセスでSQLiteを開き直します。CIで取得・再生した証跡から、新しい購読、保存直後と再読込後のOSTFPのバイト単位の一致、ソースコミットとチェッカーの識別情報を確認しました。 [GitHub Actionsの検証](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47610218587/job/145958325014)

Project Syncトレース版4は、閉じたセッションの編集購読で、開き直したセッションを編集できないことを検証します。どちらのセッションも改訂1から始まります。Windows参考ホストは、現在の保存済みノート値と新しい提案IDを使った提案を拒否し、SQLiteの保存内容と表示中のスコアを保持しました。通知や読み取りも発生しませんでした。実行時の採取とオフライン照合はローカルで通過しました。独立DAWでの実行は今後の検証です。 [再読込後の接続分離を検証する手順](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

トレース版5では、各OSTFP出力のハッシュと、アダプターが読み取った保存改訂を対応付けます。保存、Undo、Redoの保存改訂がそれぞれ異なることを確認し、古い提案、権限外の提案、解除済み接続からの提案を拒否した後に、ファイルのバイト列が同じでも保存改訂が変われば検出します。Windows参考ホストではSQLiteの改訂を読み取りました。検証ツールは、他の保存アダプターが発行した数値以外の改訂も扱えます。 [保存改訂を検証する手順](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

2つの独立した書き込み元は、両方の準備が整った後、同じ操作ID、期待する保存改訂、OSTFPのバイト列を送ります。保存改訂は1回だけ進み、両者は同じ確定済み改訂を受け取ります。同じIDを別の有効なOSTFPのバイト列に使うと、両SDKで `SDK.IDEMPOTENCY_CONFLICT` が返り、チェックポイントと確定結果は変わりません。

準備済みの書き込み元が、共通の新しい操作IDで異なるOSTFPのバイト列を送ると、保存改訂を進めるのは片方だけです。もう一方は同じ診断で失敗します。拒否されたバイト列での確定結果の照会も失敗し、保存されたZIPは先に確定した要求とバイト単位で一致します。

4言語の閲覧版は、WALのロールバック後の再試行、バイト単位で復元する保存付きUndoとRedo、同一操作IDを使う2種類の同時保存試験を扱います。 [同時保存の手順](../examples/sdk/tools-editing/README.md#resolve-concurrent-saves-using-the-same-operation-id)

ローカルNode.jsのIPC例は、独立したエディターとエフェクトの両クライアントが読み取り範囲を保持しながら、古いビューを拒否することを確認します。条件付き保存の後、新しいマネージャーは音声素材付きOSTFPをバイト単位で同じ状態で開き直し、新しい購読を発行します。 [独立した参加者の例](../../../../examples/sdk/daw-extensions/README.md#recover-an-ostfp-with-independent-participants)

任意の言語間試験では、JavaScriptが作ったチェックポイントをPythonで開きます。競合したJavaScriptの保存が先に通ると、Pythonの古い改訂に基づく保存は拒否されます。Pythonはマネージャーの承認を受けて破棄・再読込し、新しい保存改訂を基準に保存します。新しいJavaScriptマネージャーは、確定済みの3件の保存結果、拒否された保存に結果がないこと、タイトルとタイミングのビュー、アーカイブと参照解決したWAVの識別情報を照合します。 [言語間の引き継ぎ](../../../../examples/sdk/daw-extensions/README.md#recover-an-ostfp-with-independent-participants)

<a id="ostf-tools-editing-profile"></a>
## OSTF Tools編集プロファイル

開発中のSDKは、ベロシティ、音階、ノート分割に共通のパッケージ依存関係検査を提供します。参照ホストは、読み込んだOSTFPをToolへの接続前に照合します。ノート分割では、メモリー上で空の提案を使い、元のスコアも検査します。独立したDAWの検証状況は別途記録します。

[編集の相互運用仕様](../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)は、DAWに必要な操作と、保存結果が音楽的に等価となる条件を定義します。参照試験は単体CoreとScoreだけのOSTFPを使い、同じToolをJavaScriptとPythonのホストで実行します。Windows試験は実VST3も動かし、Pythonホストで改訂照合付きのSQLite確定、再読込、Undoを試します。外部アダプター試験は、参照ループバックで適合試験のインターフェースを確認します。第三者DAWでは同じケースを実際の保存・Undo経路で実行する必要があります。

VST3に依存しない発見仕様案には、検索先、記述子、インストールの準備、ローカル許可の参考試験があります。フレーム接続のアダプター試験では、起動拒否と編集、保存とUndoの競合、同じSQLiteを使ったホストの再起動を扱います。第三者DAWでは、実際の検索・起動・プロジェクト編集処理の検証が残っています。 [DAW連携の検証記録](../examples/sdk/tools-editing/README.md#verify-a-daw-integration-against-a-recorded-source-revision)

JavaScriptとPythonの参考アダプターは、1件の編集案を受け取り、ツールの正常終了を確認してから使います。ツールは初期化時に終了応答への対応を宣言できます。従来のツールは入力のEOFで終了します。Windowsでは提案フレームの中断、子プロセスの異常終了、終了要求の拒否、応答IDの不一致、期限切れを検証しました。いずれの失敗でも単体プロジェクトまたは既存のOSTFPの保存状態を保持し、プレビュー・保存・Undoの出力は作成しません。 [フレーム接続アダプターの例](../examples/sdk/tools-editing/README.md#verify-a-daw-integration-against-a-recorded-source-revision)

外部ホスト用の検証ツールでは、両方のファイル形式について終了要求と応答をツール側で保存し、再検証できます。正常時は保存後の編集とUndoを確認します。応答IDの不一致や拒否の場合は元の状態が維持されたかを確認し、SQLiteの検証が有効な場合はチェックポイントも照合します。 [記録の取得・再検証手順](../examples/sdk/tools-editing/README.md#check-a-local-approval-before-starting-the-tool)

<a id="track-freeze"></a>
## トラックフリーズ

[トラックフリーズの草案](../spec/6.0/TRACK_FREEZE_DRAFT.md)は状態検査、フリーズ、解除、レンダー結果の再生を定義します。TypeScript/JavaScriptとPythonは宣言を調べ、紐付いたPCM WAVEを確認し、完全なZIPの書き出しを準備します。両参照ホストは条件付きSQLite保存、再読込、Undoを試し、競合するミキサー設定の保存も扱います。単一リージョンの試験は選択したプリフェーダーPCMサンプルを検証します。MIDI信号経路の試験は音源とインサートの切り替えを確認し、プリフェーダーとポストフェーダーのセンドを測定します。両SDKは再生情報の検査で各センドの保存済み取り出し位置を報告します。ネイティブレンダーと音声デバイスでの再生はホストが担当します。 [MIDI信号経路の試験](../examples/sdk/track-freeze/README.md#follow-a-midi-freeze-through-two-sends)

オフラインDAWキャプチャーチェッカーは、MIDIまたは単一のネイティブ音声リージョンについて、保存アーカイブ6件とWAV 24件を検証します。音声プロファイルは紐付いた元のWAVを解決し、ソースフレームのオフセット、配置、リージョン外の無音をホストのライブキャプチャーとは別に確認します。合成試験は有効な証跡、改変された古いアーカイブ、センドの取り出し位置の誤り、二重再生、ソースオフセットの誤り、解除時のリージョン編集を扱います。独立DAWのキャプチャーは未取得です。 [DAWキャプチャー手順](../examples/sdk/track-freeze/README.md#check-a-daw-capture)

フリーズまたは解除を準備する前に、両SDKは元リージョンで宣言されたフレーム範囲とフェード、メディアの紐付けを確認します。認識できる整数PCM WAVEソースについては、実際のフレーム数、サンプルレート、チャンネル数を保存メタデータと照合します。共通WAV検査ツールは、標準PCMと、整数PCMサブタイプのWAVE_FORMAT_EXTENSIBLEで、有効ビット幅とコンテナ幅が等しいモノラルまたはステレオを受け付けます。 [準備時の制約](../examples/sdk/track-freeze/README.md#stage-a-render-for-conditional-save)

対象チャンネルの有効なPortable DSPスロットについて、グラフとの対応と必要なメディアの紐付けを確認します。真偽値のデバイスオートメーションはこの確認とネイティブ状態の確認の双方で考慮します。検査区間は、フリーズ時はレンダー区間、解除時はライブ再生のタイムラインです。準備処理はPortable DSPのProduction参照の固定値とManifestのダイジェストを更新し、グラフとリソースのバイト列を保持します。 [Portable DSPの依存関係の例](../examples/sdk/track-freeze/README.md#portable-dsp-dependencies)

4言語の閲覧版は、宣言、紐付けたレンダーの検査、保存準備、差し替え、解除、参照ホストのSaveとUndo、MIDIの信号経路、4つのDAWキャプチャープロファイルを扱います。28件の図とコードブロックが原文と一致し、ローカルでPCM 360,000フレームと29件の模擬キャプチャー回帰試験を確認しました。 [日本語ガイド](../examples/sdk/track-freeze/README.md)

JavaScriptとPythonの参照ホストは、フリーズ中の元デバイスのオートメーション編集を拒否します。解除と元デバイスの編集を1改訂で保存し、UndoとRedoできることも確認します。編集可否はホストの操作ハンドラーが判定します。 [フリーズ中の編集の参照試験](../examples/sdk/track-freeze/README.md#edit-a-frozen-track)

任意のオフラインキャプチャープロファイルは、11件のOSTFPチェックポイント、44件のPCM WAV、報告された改訂履歴で同じ編集を検証します。6チェックポイントの基本プロファイルも利用できます。独立DAWでのキャプチャーは未検証です。 [拡張DAWキャプチャー](../examples/sdk/track-freeze/README.md#capture-device-edits-while-frozen)

キャプチャーチェッカーは、どちらのキャプチャー版でも機械可読の試験ケースをDAWアダプターに渡し、出力を検証できます。サブプロセス試験には模擬ファイルを使います。 [アダプターの実行と試験ケースの項目](../examples/sdk/track-freeze/README.md#run-a-daw-capture-adapter)

両SDKは、ホストが新たにレンダーしたWAVEを使い、保存済みのフリーズ1件を明示的に差し替える保存候補を作成します。候補には以前のWAVE、ほかのフリーズ、ミキサー編集が残ります。 [差し替えの保存準備](../examples/sdk/track-freeze/README.md#replace-a-saved-freeze-render)

Node.jsとPythonの参照ホストは、競合する再レンダー保存を比較し、再読込後に古いレンダーのハッシュを拒否します。保存後に選択したWAVを確認し、UndoとRedoでの正確な復元を照合します。 [参照ホストでの差し替えとUndo](../examples/sdk/track-freeze/README.md#save-a-replacement-and-undo-it)

任意の再レンダー用キャプチャープロファイルは、12件のOSTFPチェックポイント、48件のWAV、報告された改訂で同じ手順を検証します。既存のキャプチャープロファイルも利用できます。 [再レンダーのキャプチャー手順](../examples/sdk/track-freeze/README.md#capture-a-replacement-freeze-render)

両SDKは保存済みのフリーズをすべて検査し、1件の保存候補で一括解除できます。レンダー素材、紐付け、ミキサー設定は保持されます。ライブ入力がそろわない場合は操作全体が失敗します。 [全トラックのフリーズ解除](../examples/sdk/track-freeze/README.md#unfreeze-all-tracks-in-one-save)

両参照ホストで、MIDIとオーディオの両トラックをフリーズしたプロジェクトに対し、1回の条件付き保存と1回のUndoを確認します。競合するミキサー保存では両方のフリーズが残り、再試行が成功すると公開パッケージリーダーで開き直せます。 [全トラック解除の保存とUndo](../examples/sdk/track-freeze/README.md#save-all-track-unfreeze-and-undo-it)

任意の全トラック用キャプチャープロファイルは、13件のOSTFPチェックポイント、59件のWAV、報告された改訂でその手順を確認します。分離したオーディオのセンドとマスター出力、別のMIDIプリフェーダー入力を比較します。独立DAWのキャプチャーは未検証です。 [全トラックのキャプチャー手順](../examples/sdk/track-freeze/README.md#capture-all-track-unfreeze)

<a id="match-an-audio-boundary-to-the-tempo-saved-in-the-score"></a>
## スコアに保存したテンポでオーディオの境界を求める

波形を保存済みのスコアに合わせるときは、Coreの元のバイト列を ostfElapsedSourceSampleFrames に渡します。四分音符が480 tick、120.1 BPM、44,100 Hzなら、最初の1 tickは正確に55125/1201フレームです。Rustの elapsed_sample_frames でも同じ分数になります。C++エディターでテンポを編集中なら、編集後の概要を ostfElapsedSampleFrames に渡すと、画面上のテンポで計算できます。

<a id="place-a-selection-on-the-audio-sample-grid"></a>
## 選択区間の長さをオーディオのフレーム数で読む

この曲を44,100 Hzで扱うと、最初の1拍は42,336フレーム、次の1拍は21,168フレーム、合わせて63,504フレームです。最初の1 tickだけなら441/10フレーム（44.1）です。波形上の位置やバッファーの長さを整数で決める時点まで、ホストは端数を保持できます。

## Liteの曲を .ostfl で保存する

6.0系のdevelopでは、新規Liteの曲を `.ostfl` で保存します。5.4の例で使われた `.ostfl.json` も引き続き開けます。変わるのはファイル名だけです。

[D6-112](../spec/6.0/SPECIFICATION.md#lite-filename) · [practice.ostfl](../../../../examples/sdk/practice.ostfl)

<a id="show-the-duration-of-a-selection-in-a-rust-editor"></a>
## Rustエディターで選択区間の秒数を表示する

この例は4分音符あたり960 tickです。最初の1拍は62.5 BPMで0.96秒、次の1拍は125 BPMで0.48秒です。Rustプレビューで2拍を選択すると1.44秒と表示できます。この計算で使う位置は元のスコアのtickです。演奏プランで同じ小節を繰り返した場合、各回の再生位置は別に扱います。

`elapsed_score_seconds(&score, start_tick, end_tick)`

読み込んだScoreOverviewと開始・終了tickを渡します。開始位置のテンポ変更は選択範囲に含まれ、終了位置の変更は次の範囲に適用されます。空の範囲は0秒です。長さがある範囲では開始位置に有効なテンポが必要です。開始と終了の逆転、テンポ列の不正、秒数が有限値に収まらない場合はエラーを返します。

[selection_time.rs](../../../../sdk/rust/examples/selection_time.rs)

<a id="try-a-two-bar-song-in-34"></a>
## 3拍子の2小節を試す

3拍子の2小節を図示し、導入済みの両SDKで展開と逆変換を実行した。復元した演奏データが一致し、Python CLIのレポートは入出力の実バイトに一致した。重複キー、丸められる数値、変更されたID、セクション外のノート長、曲の言語一覧と歌詞の言語の区別を含む追加の9ケースも各SDKで確認した。

[practice.ostfl](../../../../examples/sdk/practice.ostfl)

<a id="keep-the-source-uri-when-the-musician-switches-songs"></a>
## 曲を切り替えても変換元を特定する

JavaScriptのエディターで書き出し中に別の曲を開いても、レポートには書き出し開始時の入出力URIが残ります。ホストがgetterでURIを返す場合も同じです。返ってきたコード進行がどの曲のものかは、レポートの元ファイルのSHA-256で確認できます。

<a id="choose-an-export-by-its-input-file"></a>
## 開いたファイルから書き出し操作を選ぶ

書き出し操作を表示する前に、導入済みSDKの対応宣言を読みます。単体スコアを開いたときはCore用、プロジェクトを開いたときはOSTFP用の宣言を選びます。どちらも入力条件があります。実際のファイルを変換して、レポートを確認してからコード進行を共有できます。

| | `offer.id` | `module / action` |
| --- | --- | --- |
| `.ostf` | `core-song-metadata-to-lite` | `lite / convert` |
| `.ostfp` | `project-song-metadata-to-lite` | `lite / convert` |

<a id="export-four-chords-from-a-score-only-project"></a>
## スコアだけのプロジェクトから4つのコードを渡す

`projectOstfpToLite` · `project_ostfp_to_lite`

バンドに渡したいのはプロジェクト内の4つのコードです。下の例では曲の副題と言語一覧の省略を許可します。返ってくるのはコード進行を含むLiteと、省いた2項目の保存場所を示すレポートです。元データのSHA-256はプロジェクト全体を指します。録音素材や制作文書も含む場合は、元のプロジェクトを保持して拒否レポートを確認します。

<a id="keep-the-original-song-when-a-lite-export-is-refused"></a>
## Liteに書き出せないときに元の曲を残す

変換が拒否されたらLiteCollapseErrorのreportを読みます。sourceは、省略が許可された項目も含む元のCore全体を識別します。lossesの各位置は変換できなかった残りの内容を示し、出力は記録されません。省略指定の誤りやバイト数・イベント数の上限超過は、それぞれの診断で区別できます。

[CoreからLiteへ](../../../guides/ja/score.md#lite-projection)

CoreからLiteへの結果APIは、既存の報告付きで完全変換、部分変換、拒否を返します。インストール後の検証では、各結果と損失位置、Liteデータの一致を確認し、各出力ダイジェストを実際に返ったバイト列と照合します。 [結果APIとサンプル](../sdk/API_REFERENCE.md#core-to-lite-result)

同じ結果APIの契約をOSTFPからLiteへの変換にも使えます。拒否箇所が実際のManifestまたはScoreメンバーを指すこと、入力アーカイブの識別情報が元のバイト列と一致することを確認します。 [OSTFP変換の結果API](../sdk/API_REFERENCE.md#ostfp-to-lite-result)

## 2つの録音の振幅差を照合

束縛の検証引数と比較フレーム数の上限を渡します。各入力にはPCM方式1のRIFF/WAVEファイル全体を渡し、符号付き16ビットまたは3バイト詰め24ビットのリトルエンディアンデコーダーを宣言します。左右のファイルはビット深度が異なっていても比較できます。サンプルレート・チャンネル数・比較フレーム数を一致させ、必要に応じて共通の窓または各入力のフレーム範囲を指定します。

[PCM](../../../guides/ja/audio.md#pcm-depth) · [JSON](../../../../sdk/fixtures/pcm-depth-comparison.json) · [Audio Analysisのインポート先とPCM比較](../sdk/API_ARCHITECTURE.ja.md#audio-analysis-entry-points)

## SDK 0.9.0のハードクリップ

JavaScript・Pythonの両方で2つのDSP文書版から期待どおりのPCMバイト列を得た。各実装で入力8ケースと設定・接続17ケースを検証し、モノラル、ステレオ、クリップ後のディレイも確認した。数値エラー時は完了フレームまでを返す。新しい対応宣言は設定値が固定のハードクリップを対象とする。オートメーションとtanhは未対応。

[PCM](../../../guides/ja/audio.md#hard-clip) · [API](../sdk/API_REFERENCE.md#render-a-serial-portable-dsp-graph)

## ハードクリップの適合試験を準備

導入済みのSDK 0.8.0でステレオの例を開き、2つのDSP文書版と8種類の入力で、JavaScript・Pythonの双方が未対応を返すことを確認した。次の実装と照合するため、期待する出力と数値エラーが最初に起きる位置を記録した。

[PCM](../../../guides/ja/audio.md#hard-clip) · [JSON](../../../../sdk/fixtures/serial-hard-clip.json)

## JavaScriptとPythonでプロジェクトを受け渡す

公開版と開発版の全4組み合わせで、インストール済みのJavaScriptとPythonが同じ7,116バイトのプロジェクトを双方向に復元した。逆順到着と同一区間の再送に成功し、区間欠落、別の要求への応答、内容改変はエラーになった。今回の検証はローカルのパイプでメッセージを受け渡す範囲。実ネットワーク、認証、切断からの復帰は別途検証する。

[Daybreak](../../../guides/ja/workshop.md#exchange)

## Daybreakのスコアと録音を一緒に移行する

開発版のJavaScript・TypeScript・Python SDKは、素材IDごとに全バイトを渡すことで、単体Core 5.4をCore 6.0へ移行できます。変換後もホストは元の素材URIを使えます。

[API](../sdk/API_REFERENCE.md#migrate-a-standalone-score-with-its-recordings) · [Daybreak](../../../OVERVIEW.ja.md#standalone-media)

<a id="check-a-supplied-core-resource-by-id"></a>
## 素材IDを指定して単体Coreの参照を照合する

DAWで録音を差し替える前に、選んだファイルが曲で指定したテイクか確認できます。素材IDで宣言を選び、利用者が選択したファイルの全バイトを渡します。単体Core 5.4.0・6.0.0の4種類の素材に対応します。URIは記録された文字列のまま返し、ファイルやネットワークへのアクセスはホストが管理します。

[API](../sdk/API_REFERENCE.md#check-a-supplied-core-resource-by-id) · [JSON](../../../../sdk/fixtures/core-supplied-resource.json)

## 読み込み時の版の識別

一般のOSTFP読込は第三者が追加した `supplement` と `metadata` を未解釈の文書として列挙し、必須指定を別に報告する。追加文書のハッシュと元ZIPを検査できる。対応する編集操作ごとに、文書の依存を保てるかを確認する。[追加文書の規範](../spec/6.0/NATIVE_MIGRATION_DRAFT.md#任意補足文書)

新規パッケージの作成には `packageScore` / `package_score` を使う。固定5.4と6.0の単体Scoreを同じバイトで格納し、新しいManifestのScoreダイジェスト、ZIP上限、再オープンを検査する。[新規プロジェクトの保存例](../sdk/DEVELOPER_GUIDE.ja.md#自作スコアを新規プロジェクトとして保存する)

両SDKの共通入口で固定版と6.0のScore・OSTFPを開ける。利用側は入力サイズ、メンバー数、展開バイトの上限を指定する。元バイトの保持と呼出後の入力変更からの分離、未知の版と初期草案の診断を共通のケースで検査した。[SDKの使用例](../sdk/DEVELOPER_GUIDE.ja.md)

## Portable DSPの単体C++実行

独立サンプルの `portable_dsp_wav_gain` は、モノラル・ステレオの16ビット整数PCM WAVに線形ゲインを適用し、新しいWAVと機械可読の結果を出力する。Windowsでは出力PCM、結果JSON、クリッピングと入力の上書き拒否を照合した。 [独立WAVサンプル](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)

`--describe` は処理機能、音声形式、ゲインの単位と範囲、結果の版をJSONで返す。Windowsで、定義の上下限を渡したWAV出力と実行結果の版を確認した。

任意のPythonクライアントはWAV CLIの機能を照会し、別プロセスで処理して結果を受け取る。Windowsで、生成したPCMと結果JSONの一致、失敗時のエラーコード、既存ファイルの保持を確認した。 [Pythonクライアントの使い方](../sdk/portable-dsp/README.md#call-the-wav-tool-from-python)

ローカルJSONアダプターは、対応形式とゲインの範囲から入力スキーマを返し、起動時に指定した音声フォルダー内のWAVを処理する。Windowsで日本語ファイル名、処理後のPCM、フォルダー外の参照と上書きの拒否を確認した。 [JSONアダプターの使い方](../sdk/portable-dsp/README.md#use-the-local-json-tool)

任意のMCP標準入出力アダプターは同じゲイン操作を公開する。Windowsの独立JSON-RPCクライアントで、ツール発見、PCM出力、構造化結果とエラーを照合した。 [MCPアダプターの使い方](../sdk/portable-dsp/README.md#connect-a-local-mcp-client)

読み取り専用のWAV解析は、モノラル・ステレオのPCM16からチャンネル別の線形ピークとRMSを返す。WindowsではCLIと独立MCPクライアントで数値と入力ファイルの保持を確認した。 [WAV解析の使い方](../sdk/portable-dsp/README.md#measure-peak-and-rms-in-a-wav-file)

CLI・ローカルJSON・stdio MCPのWAV検査は、指定時に選択範囲の正負のPCM16端点をチャンネル別に数える。Windowsで全体・部分範囲・空範囲と他の検査項目との併用を検証した。 [PCM16端点の件数](../sdk/portable-dsp/README.md#count-pcm16-limit-samples-in-a-wav)

CLI・ローカルJSON・stdio MCPのWAV検査では、指定範囲の左右PCM16サンプルの正規化内積も取得できる。Windowsで同じ波形・逆極性・内積ゼロ・片側無音・モノラル・空範囲を検証した。 [WAVの左右チャンネル比較](../sdk/portable-dsp/README.md#compare-the-left-and-right-channels-of-a-wav)

スタンドアロンの比較JSON・ローカルJSON・stdio MCPで、対応区間ごとに加工前後のステレオ類似度と符号付き差分を取得できる。Windowsで差分−2、内積ゼロ、片側無音やモノラルのnull、末尾の短い区間を確認した。 [区間ごとのステレオ類似度比較](../sdk/portable-dsp/README.md#compare-stereo-similarity-across-aligned-windows)

同じ比較経路で、対応区間ごとに加工前後のMid/Side RMSと符号付き差分を取得できる。Windowsで極性、無音、モノラル、PCM16を整数に丸める前の値を照合した。 [区間ごとのMid/Side RMS比較](../sdk/portable-dsp/README.md#compare-midside-rms-across-aligned-windows)

任意ビルドのC ABIプレビューは、ABI版の照会と、呼び出し元が用意するFloat32バッファーへの固定ゲインを提供する。Windowsでインストール後の独立C利用例、無効な引数でバッファーが変わらないこと、公開シンボルを確認した。 [固定ゲインのC ABI](../sdk/portable-dsp/README.md#call-fixed-gain-through-the-c-abi-preview)

同じC ABIプレビューで、オブジェクトのレイアウトを公開せずに固定ディレイを準備、処理、リセット、解放できる。Windowsの独立C利用例で、ブロック間の履歴、無効なサイズの拒否とリセット後の無音を確認した。 [固定ディレイのC ABI](../sdk/portable-dsp/README.md#process-a-fixed-delay-across-c-audio-blocks)

独立C++ランタイムの1次ローパスは、インターリーブとチャンネル別のFloat32バッファーで各チャンネルの履歴を保持する。Windowsでブロック間のインパルス応答、48 kHzと96 kHzの周波数応答、重なったバッファーの拒否を確認した。 [Float32ストリームの1次ローパス](../sdk/portable-dsp/README.md#filter-a-float32-stream-with-a-one-pole-low-pass)

独立C++ランタイムの2次フィルターは、正規化係数とbinary64の履歴でFloat32を処理する。Windowsでインパルス、分割ブロック、数値範囲外のブロックを拒否した際の状態保持を確認した。 [正規化2次フィルター](../sdk/portable-dsp/README.md#apply-a-normalized-biquad-to-a-float32-stream)

独立C++ランタイムのFIRは、アプリが渡す係数をコピーし、Float32のインターリーブとプレーナーを処理する。Windowsでインストール済みライブラリにリンクした別のC++プロジェクトが、3タップのインパルス応答を照合した。 [固定インパルス応答](../sdk/portable-dsp/README.md#standalone-fir)

オプションのC ABIは、同じ2次フィルターをインターリーブFloat32に適用する。Windowsの独立C試験で、無効なサイズと数値エラーが別の状態コードになり、失敗後のサンプルと履歴が保たれることを照合した。 [C ABIでの2次フィルター](../sdk/portable-dsp/README.md#process-a-normalized-biquad-through-the-c-abi)

独立Python例で、同じC ABIの2次フィルターに正規化係数を渡して処理できる。Windowsでブロック間のインパルス、数値エラーの区別、入力と履歴の保持を確認した。 [Pythonでの正規化2次フィルター](../sdk/portable-dsp/README.md#process-normalized-biquad-coefficients-from-python)

オプションのC ABIで同じ1次ローパスを準備し、インターリーブしたFloat32を処理、リセット、解放できる。Windowsでインストール済みライブラリを使うC例と、既存Pythonゲイン・ディレイへの影響を検証した。 [C ABIでの1次ローパス](../sdk/portable-dsp/README.md#process-a-one-pole-low-pass-through-the-c-abi)

独立Python例は、C ABIの1次ローパスを使って連続ブロックを処理できる。Windowsでインパルス応答、無効なブロックの保持、カットオフの検証、解放を確認した。 [Pythonでの1次ローパス](../sdk/portable-dsp/README.md#filter-consecutive-float32-blocks-from-python)

PCM16 WAVのローパス例は、インストール済みのフィルターを使ってモノラル・ステレオを処理する。Windowsで複数のブロック幅での一致、丸め、既存ファイルの保護を確認した。 [WAVへのローパス処理](../sdk/portable-dsp/README.md#apply-a-low-pass-to-a-pcm16-wav)

対応するC関数を持つライブラリでは、ローカルMCPでWAVのローパスを発見して実行できる。Windowsで新旧DLLの検出を照合し、従来のディレイ専用DLLでもディレイを利用できることを確認した。 [MCPでのWAVローパス](../sdk/portable-dsp/README.md#discover-and-apply-the-wav-low-pass-over-mcp)

ローパスの生成物を別のMCP接続で元のWAVと比較できる。Windowsで加工後の区間別ピークとRMSをPCM16から計算した値に照合した。 [ローパス前後のピークとRMS](../sdk/portable-dsp/README.md#measure-peak-and-rms-changes-after-a-low-pass)

標準ライブラリだけを使用する独立Python例で、インストール済みのC ABIから固定ゲインを呼び出せる。WindowsでABI版の照合、バッファーのレイアウト検査、インプレース処理を確認した。 [Pythonでの固定ゲイン](../sdk/portable-dsp/README.md#call-the-installed-c-library-from-python)

同じPython例から、固定ディレイのハンドルを所有してブロック処理、リセット、解放ができる。Windowsで不正ブロックの拒否、ブロック間の履歴、例外時の解放を確認した。 [Pythonでの固定ディレイ](../sdk/portable-dsp/README.md#keep-delay-state-across-python-blocks)

固定ディレイを使う独立PythonのWAV例は、PCM16をブロック単位で処理し、元の長さと余韻を含む長さを選べる。WindowsでPCM16上下限の保持、短いモノラル入力、空入力、既存出力の保護を確認した。 [PythonでWAVに固定ディレイをかける](../sdk/portable-dsp/README.md#delay-a-pcm16-wav-from-python)

外部クライアントはWAVディレイの機能記述から、必要なABI、入力の単位と既定値、成功時のフレーム集計を取得できる。Windowsでライブラリなしでの機能取得と実際の出力を確認した。 [WAVディレイの機能記述](../sdk/portable-dsp/README.md#discover-the-wav-delay-parameters)

オプションのstdio MCPアダプターで、インストール済みCライブラリのPCM16 WAVディレイを音声フォルダー内のファイルに適用できる。Windowsで独立クライアントを使い、ツール発見、構造化出力、余韻、既存出力の保護を確認した。 [WAVディレイのローカルMCP](../sdk/portable-dsp/README.md#run-the-wav-delay-as-a-local-mcp-tool)

クライアント例で、ディレイが返したファイルをもう一つのMCPツールで検査できる。Windowsで両チャンネルのピーク位置の移動と、空入力のnullを照合した。 [ディレイ後のピーク位置の測定](../sdk/portable-dsp/README.md#measure-the-peak-shift-after-a-delay)

Mid/Sideの最大絶対振幅も区間別に比較できる。Windowsの独立MCP試験と4言語の掲載例で、RMSとピークを同じリクエストで取得し、無音を含む区間で値が異なることを照合した。 [Mid/SideのピークとRMSの比較](../sdk/portable-dsp/README.md#compare-midside-peaks-and-rms-together)

CLI・ローカルJSON・stdio MCPのWAV検査では、左右の和と差を半分にしたMid/SideのRMSも取得できる。Windowsで、丸め前の半刻み、フルスケール近傍、無音、空範囲、モノラルと範囲指定を検証した。 [Mid/Side RMS](../sdk/portable-dsp/README.md#measure-mid-and-side-rms-in-a-wav)

Mid/Sideの最大絶対振幅もCLI・ローカルJSON・stdio MCPで取得できる。Windowsで独立参照の単発ピーク、フルスケール、半刻み、無音、空範囲を照合した。 [Mid/Sideピーク](../sdk/portable-dsp/README.md#measure-mid-and-side-peaks-in-a-wav)

区間幅を指定する場合は、区間ごとのMid/Sideピークも取得できる。Windowsで途中開始、短い最終区間、空範囲の結果とモノラル区間を検証した。 [区間ごとのMid/Sideピーク](../sdk/portable-dsp/README.md#measure-mid-and-side-peaks-across-successive-windows)

同じ区間で丸め前のMid/Side RMSを取得し、ピークと比較できる。Windowsで短い最終区間のRMSと、同じピークでRMSが異なる例を照合した。 [区間ごとのMid/Side RMS](../sdk/portable-dsp/README.md#measure-mid-and-side-rms-across-successive-windows)

CLI・ローカルJSON・stdio MCPは区間ごとのステレオ相似度も取得できる。Windowsで同一波形と逆極性が混在する例、内積ゼロ、片側無音、短い最終区間と空範囲を照合した。 [区間ごとのステレオ相似度](../sdk/portable-dsp/README.md#compare-stereo-similarity-across-successive-windows)

相似度が負の区間だけを切り出してモノラル化するMCP例を、Windowsで出力PCMと入力保持まで照合した。 [逆極性の区間のモノラル試聴](../sdk/portable-dsp/README.md#preview-an-opposite-polarity-window-in-mono)

CLI・ローカルJSON・stdio MCPで区間別にDCオフセットを取得できる。Windowsで正負が相殺する範囲、途中開始、短い区間、モノラルと空範囲を照合した。 [区間ごとのDCオフセット](../sdk/portable-dsp/README.md#measure-dc-offset-across-successive-windows)

偏りのある区間だけを切り出し、DCオフセットを除去して再検査するMCP例を、Windowsで補正PCMと原本の保持まで照合した。 [区間のDCオフセット補正](../sdk/portable-dsp/README.md#center-an-excerpt-with-a-local-dc-offset)

CLI・ローカルJSON・stdio MCPでは、各区間のチャンネル別RMSも取得できる。Windowsでモノラル、左右のレベルの切り替わり、短い最終区間と空範囲を照合した。 [区間ごとのチャンネル別RMS](../sdk/portable-dsp/README.md#measure-per-channel-rms-across-successive-windows)

MCPの例では、ピーク最大の区間とRMS最大の区間を比較し、RMSを基準に波形を切り出せる。Windowsで独立MCP試験と4言語の例を実行し、出力PCMを照合した。 [RMSが最も高い区間の切り出し](../sdk/portable-dsp/README.md#extract-the-window-with-the-highest-channel-rms)

CLI・ローカルJSON・stdio MCPは、各区間でPCM16の上下限に達するサンプル数も取得できる。Windowsで端点に隣接する値を除外し、短い区間・空範囲・モノラルの結果を照合した。 [区間ごとのPCM16端点](../sdk/portable-dsp/README.md#count-pcm16-endpoint-samples-across-successive-windows)

スタンドアロンの比較JSON・ローカルJSON・stdio MCPは、対応区間ごとに加工前後のチャンネル別端点件数と符号付き差分を返す。Windowsで途中開始、1フレームの最終区間、空範囲、上下限の直前の値の除外を照合した。 [区間ごとの件数を比較する](../sdk/portable-dsp/README.md#compare-pcm16-limit-counts-across-aligned-windows)

ゲイン処理前後の端点件数を区間ごとに比較するMCP例では、処理結果のファイル名を比較リクエストへ渡す。Windowsの独立MCP試験と4言語の掲載例で、処理時のクリップ2件と出力で上下限に達した3サンプルを照合した。 [ゲイン処理前後の区間別端点](../sdk/portable-dsp/README.md#compare-pcm16-endpoints-by-window-after-applying-gain)

CLI・ローカルJSON・stdio MCPで区間内のチャンネル別ピーク位置を取得できる。Windowsで正負同値の先着、途中開始、無音、空範囲、PCM16フルスケールの測定を照合した。 [区間ごとのチャンネル別ピーク位置](../sdk/portable-dsp/README.md#find-each-channels-peak-frame-within-a-window)

スタンドアロンの比較JSON・ローカルJSON・stdio MCPで、対応区間ごとに加工前後のピーク位置と符号付き差分を取得できる。Windowsで途中開始、同値の先着、片側が無音の場合のnull、短い最終区間を確認した。 [加工前後のピーク位置の比較](../sdk/portable-dsp/README.md#compare-peak-frame-positions-across-aligned-windows)

MCPの切り出し例では、比較で得た加工前後の左ピークそれぞれを中心に、左右両チャンネルの3フレームを取得する。Windowsの独立MCP試験と4言語の掲載例で出力PCMを照合した。 [加工前後のピークを中心に切り出す](../sdk/portable-dsp/README.md#extract-excerpts-centered-on-both-peaks)

MCP例では、片チャンネルのピーク前後をステレオで切り出し、そのチャンネルだけをモノラルに書き出す。Windowsで出力PCMと原本の保持を確認した。 [片チャンネルのピーク前後の書き出し](../sdk/portable-dsp/README.md#export-the-audio-around-one-channels-peak)

区間ピークを使ってSideが最も強い区間を選び、位置検査から切り出しまでつなぐMCP例もある。Windowsで短い最終区間と出力PCMを照合し、4言語の掲載例を実行した。 [最も強いSideピークの切り出し](../sdk/portable-dsp/README.md#open-an-excerpt-around-the-strongest-side-peak)

同じ検査で、各ピークが最初に現れるファイル先頭基準のフレーム番号も取得できる。Windowsで選択範囲と絶対位置、同値の扱い、無音の `null` を検証した。 [ピークの位置](../sdk/portable-dsp/README.md#find-the-first-frame-of-each-mid-and-side-peak)

MCPの例では、検査で得た位置の前後をファイル範囲内に収めて切り出す。Windowsで先頭・末尾にあるピークを用いた独立MCP試験と4言語の掲載例を実行した。 [ピークの前後を切り出す](../sdk/portable-dsp/README.md#extract-audio-around-a-mid-or-side-peak)

MCPの連携例では、半刻みのMid RMSとモノラル書き出し後のRMSを比較できる。WindowsでPCMの丸めとRMSを照合し、4言語の例を実行した。 [書き出し前後の比較](../sdk/portable-dsp/README.md#compare-mid-with-the-written-mono-wav)

MCPで指定チャンネルを反転し、同じ区間の加工前後の類似度とモノラル出力を比較できる。Windowsの独立MCP試験と4言語の掲載例で、先頭区間の差分2、末尾の無音、両モノラル出力のPCMを照合した。 [極性補正の例](../sdk/portable-dsp/README.md#verify-a-polarity-correction-before-mixing-to-mono)

ゲイン処理をWAV検査で挟むMCP例は、出力でPCM16端点にある3サンプルと、ゲイン処理で実際にクリップした2サンプルを照合する。Windowsで4言語の掲載例を実行した。 [ゲイン処理前後の検査](../sdk/portable-dsp/README.md#inspect-before-and-after-applying-gain)

解析範囲は開始フレームとフレーム数で指定できる。Windowsで処理ブロック境界をまたぐ選択範囲の参照値、終端の空範囲、範囲外指定の拒否を確認した。

同じ解析で区間ごとのチャンネル別ピークを追加取得できる。WindowsのCLIと独立MCPクライアントで末尾の端数、区間とチャンネルの順序、上限を検証した。 [波形プレビュー用データ](../sdk/portable-dsp/README.md#get-peaks-for-a-waveform-preview)

独立Pythonサンプルはその区間ピークをSVGに描く。Windowsでフレーム数に比例する棒の幅、チャンネル別の高さ、掲載図の再生成を確認した。 [描画サンプル](../sdk/portable-dsp/README.md#draw-the-waveform-preview)

同じサンプルで2つの解析結果を共通のフレーム軸と振幅スケールに描ける。Windowsで0.5倍のゲインを適用したPCMと図の高さを照合し、条件が異なる比較入力の拒否を確認した。 [加工前後の比較](../sdk/portable-dsp/README.md#compare-original-and-processed-waveforms)

2つの解析JSONの比較を、区間ごとの加工前・加工後の線形ピークと符号付き差分のJSONとして書き出せる。Windowsで独立したPCMの参照値、入力を逆にした場合、無音区間を照合した。 [ピーク差のJSON](../sdk/portable-dsp/README.md#export-the-peak-differences-as-json)

ローカルJSONとMCPは同じ形式を2つのWAVから直接取得できる。Windowsで読み取り専用の動作、符号付きの差分、MCP出力スキーマと不一致の拒否を検証した。

比較でRMSを指定すると、選択範囲全体のチャンネル別RMSの加工前・加工後・差分を返す。Windowsで独立PCMとの照合、空範囲、MCP出力スキーマを確認した。 [RMS比較](../sdk/portable-dsp/README.md#include-the-change-in-rms-for-the-selected-range)

比較では、各区間の加工前・加工後・差分のRMSも取得できる。Windowsでスタンドアロンの比較JSON、ローカルJSON・MCP、および最後が短い区間の結果を照合した。 [区間別RMS比較](../sdk/portable-dsp/README.md#compare-the-change-in-rms-across-successive-windows)

加工前後の区間比較では、チャンネル別DCオフセットと符号付き差分も取得できる。Windowsで端点間の差分、短い区間、RMSとの併用を照合した。 [区間別DCオフセット比較](../sdk/portable-dsp/README.md#compare-dc-offset-across-aligned-windows)

WAV全体のDC除去を区間別比較につなぐMCP例では、全体平均がゼロになっても局所的な偏りが残る場合を確認できる。Windowsで独立MCP試験と4言語の掲載例が通過した。 [全体のDCを除去した後の比較](../sdk/portable-dsp/README.md#check-local-bias-after-removing-the-whole-file-offset)

MCPのゲイン処理と区間別RMS比較をつなぐ例では、途中からの2・2・1フレームの区間を比較する。Windowsで4言語の掲載例と、出力PCMおよびファイル保持を照合する独立試験が通過した。 [ゲイン処理後の指定範囲の比較](../sdk/portable-dsp/README.md#compare-a-selected-range-after-applying-gain)

独立CLIは指定範囲のPCM16を新規WAVに切り出せる。Windowsで独立した参照WAVとのバイト一致、空範囲、上書きの拒否を確認した。 [PCM16の切り出し](../sdk/portable-dsp/README.md#extract-a-pcm-frame-range-to-a-new-wav)

ローカルJSONとMCPからも指定フォルダー内で切り出せる。Windowsで出力PCM、MCP出力スキーマ、範囲外と上書きの拒否を確認した。

独立CLIはモノラル・ステレオのPCM16 WAVを指定ピークに正規化し、入力・出力の実測ピークとクリップ数を返す。WindowsとUbuntuで参照PCMとの一致、無音、PCM16の正負の上限を確認した。ローカルJSONとMCPでも、設定した音声フォルダー内で正規化して新しいWAVを生成できる。Windowsで両方の入力と結果、出力PCMと上書き拒否を照合した。 [ピーク正規化](../sdk/portable-dsp/README.md#normalize-a-wav-to-a-target-peak)

独立MCPクライアントで、正規化時に返ったファイル名を使って元のWAVと出力を比較し、区間ごとのピークとファイル全体のRMSを照合した。 [前後比較の実行例](../sdk/portable-dsp/README.md#compare-levels-after-normalization)

独立CLIでモノラル・ステレオのPCM16 WAVの先頭・末尾に線形フェードを適用できる。WindowsとUbuntuで4,096フレームの処理境界をまたぐ出力PCM、端点とファイル保持を照合した。ローカルJSONとMCPでも、設定した音声フォルダー内でフェードを適用して新しいWAVを生成できる。Windowsで両アダプターの出力PCMと上書き拒否を確認した。 [WAVフェード](../sdk/portable-dsp/README.md#fade-the-beginning-and-end-of-a-wav)

独立MCPクライアントから、切り出しで取得したファイル名をフェードに渡す組み合わせを確認した。期待PCMと一致し、元のWAVと切り出し結果も保持される。 [切り出しとフェードの実行例](../sdk/portable-dsp/README.md#extract-a-clip-and-fade-its-edges)

独立CLIでステレオPCM16 WAVを左右の平均によるモノラルPCM16 WAVへ変換できる。WindowsとUbuntuでサンプルの打ち消し、丸め、処理境界を含む出力PCMと、サンプルレート・フレーム数を照合した。ローカルJSONとMCPでも変換でき、Windowsでチャンネル数、出力PCMと上書き拒否を確認した。 [ステレオからモノラルへの変換](../sdk/portable-dsp/README.md#convert-a-stereo-wav-to-mono)

独立MCPクライアントから変換結果を解析に渡し、モノラルの区間ピークとファイル全体のRMSを照合した。 [変換後の測定例](../sdk/portable-dsp/README.md#measure-the-mono-wav-after-conversion)

独立CLIのWAV解析で、各チャンネルのDCオフセットを任意で測定できる。WindowsとUbuntuで全体と指定範囲の正負の値、空範囲、PCM16の上限を照合した。ローカルJSONとMCPでは `includeDcOffset` で測定値を要求でき、Windows・Ubuntuでスキーマと通常の解析・ピーク比較を検証した。 [DCオフセット測定](../sdk/portable-dsp/README.md#measure-dc-offset-in-a-wav)

独立CLIでPCM16 WAVのDCオフセットを補正し、別のWAVを作成できる。WindowsとUbuntuでモノラルとステレオの参照PCM、補正前後の実測オフセット、クリップ数と入力保持を照合した。ローカルJSONとMCPでも補正でき、WindowsとUbuntuで出力PCM、再測定と上書き拒否を確認した。 [DCオフセット補正](../sdk/portable-dsp/README.md#center-a-wav-around-zero)

独立CLIで明示したピークしきい値以下の先頭・末尾を切り詰め、残した範囲のPCMと開始フレーム番号を取得できる。WindowsとUbuntuで処理境界、しきい値と等しいフレーム、0フレーム出力、上書き拒否を照合した。ローカルJSONとMCPでも実行でき、両OSでフレーム情報と0フレームWAVの解析を検証した。 [WAVのトリム](../sdk/portable-dsp/README.md#trim-quiet-audio-from-the-ends-of-a-wav)

トリムで取得したファイル名をフェードに渡し、元の開始フレーム番号と出力フレーム数をクライアント側で記録できる。WindowsとUbuntuの独立MCPクライアントで最終PCMとフェード範囲の拒否を照合した。 [トリムとフェードの実行例](../sdk/portable-dsp/README.md#fade-a-trimmed-clip-and-keep-its-source-position)

独立CLIはステレオPCM16 WAVの左または右を選んでモノラルWAVを生成できる。WindowsとUbuntuで参照PCM、空入力、上書き拒否を照合した。ローカルJSONとMCPでも利用でき、両OSで左右の出力を確認した。 [片側チャンネルの書き出し](../sdk/portable-dsp/README.md#export-one-channel-of-a-stereo-wav)

独立CLIはサンプルレートと長さのそろったモノラルPCM16 WAVをステレオに組み立てられる。WindowsとUbuntuで左右の順序、参照PCM、不一致と上書きの拒否を照合した。ローカルJSONとMCPでも利用でき、両OSで左右の取り出しと再結合のPCM一致を確認した。 [ステレオの組み立て](../sdk/portable-dsp/README.md#join-two-mono-wav-files-as-stereo)

独立MCPクライアントで、取り出した左右のファイルを名前とチャンネル情報で対応付け、再結合で元のPCMに戻ることと、入力を交換すると左右が入れ替わることを確認した。 [左右の分離と再結合](../sdk/portable-dsp/README.md#split-and-rejoin-a-stereo-wav-with-mcp)

独立CLIはサンプルレートとチャンネル数が同じPCM16 WAVを再生順につなげられる。WindowsとUbuntuでPCM、つなぎ目、空入力、不一致の拒否を照合した。ローカルJSONとMCPでも利用でき、両OSで切り出し結果からの連結、入力順と空入力を照合した。 [WAVの連結](../sdk/portable-dsp/README.md#append-one-wav-after-another)

独立CLIはPCM16 WAVのフレーム順を反転できる。WindowsとUbuntuで処理境界、チャンネル順と空入力を照合した。ローカルJSONとMCPでも利用でき、両OSでモノラル、ステレオ、空入力の2回反転とファイル保持を確認した。 [WAVの逆再生](../sdk/portable-dsp/README.md#reverse-a-wav-in-time)

独立CLIはPCM16 WAVの先頭と末尾に指定フレーム数の無音を追加できる。WindowsとUbuntuでPCM、元のフレームの開始位置、空入力と上限の拒否を照合した。ローカルJSONとMCPでも利用でき、両OSで追加結果のフレーム情報から元のPCMを取り出せることを確認した。 [WAVへの無音追加](../sdk/portable-dsp/README.md#add-silence-to-the-ends-of-a-wav)

無音追加で返った開始位置と長さを使って、元の音声に含まれていた無音も保持して切り出せる。WindowsとUbuntuの独立MCP試験で切り出しのフレーム情報と元のPCMの一致を確認した。 [MCPの実行例](../sdk/portable-dsp/README.md#recover-the-original-frames-after-adding-silence)

独立CLIはPCM16 WAVの全チャンネル、またはステレオの片側の極性を反転できる。Windowsで左右別の出力PCM、処理境界、飽和数を照合した。 [WAVの極性反転](../sdk/portable-dsp/README.md#invert-the-polarity-of-a-wav)

ローカルJSONとstdio MCPでも同じ極性反転を呼び出せる。Windowsの独立MCP試験で入出力スキーマ、生成PCM、飽和数、入力WAVの保持を確認した。 [WAVの極性反転](../sdk/portable-dsp/README.md#invert-the-polarity-of-a-wav)

MCPで片側の極性反転をモノラル化につなぎ、Windowsで同じ波形の打ち消しとPCM16上限での残差を照合した。 [打ち消しの例](../sdk/portable-dsp/README.md#check-cancellation-after-a-polarity-inversion)

MCPではWAVの解析とゲインの成功結果に出力スキーマが付く。Windowsの独立クライアントで処理結果との一致を確認した。

CLAPの任意サンプルはインストール済みPortable DSPと公式CLAP 1.2.7ヘッダーを使い、ステレオFloat32のゲインをフレーム単位で変更する。Windowsでテストホストが `.clap` をロードし、別出力とインプレースの結果、CLAP状態拡張で保存したゲインの別インスタンスへの復元を確認した。実DAWでの検証、VST3とAUへの接続は後続工程。 [CLAPサンプル](../sdk/portable-dsp/README.md#build-the-optional-clap-gain-effect) · [状態の保存](../sdk/portable-dsp/README.md#save-and-restore-the-clap-gain)

独立した `clap-validator` 0.4.1ではWindowsで32件が通過し、12件が対象外だった。状態のバイト一致と短い入出力、オートメーション、入出力バッファーを確認した。 [独立検証のコマンド](../sdk/portable-dsp/README.md#run-independent-clap-validation)

Windowsのテストホストでは、処理中のブロックと並行してゲインを復元しても、そのブロックのオートメーションが次のブロックの復元値を上書きしないことを確認した。実DAWでのプロジェクト再読込は検証待ち。 [状態復元の検証](../sdk/portable-dsp/README.md#save-and-restore-the-clap-gain)

`GainSmoother` と `Delay` の `process_planar` は、入力配列を保持して別の出力へ書き込める。完全に一致する同一チャンネルの入出力はインプレースとして扱い、部分重複や別チャンネル間の重複は処理前に拒否する。Windowsでインプレースと別出力のサンプル一致を確認した。 [入出力バッファー](../sdk/portable-dsp/README.md#write-to-separate-output-buffers)

`GainSmoother::process_planar` と `Delay::process_planar` はチャンネル別のFloat32配列を直接処理する。Windowsでブロックを分割した入力、途中でのバッファー形式の切り替え、nullチャンネルや形式違反を拒否した後の状態をインターリーブ処理と照合した。 [チャンネル別バッファー](../sdk/portable-dsp/README.md#process-separate-channel-buffers)

`portable_dsp::GainTimeline` はホストの絶対フレームの予定を、各ブロック用の `GainRampEvent` に割り当てる。呼び出し側が出力配列の容量を指定し、不足時は変更なしで必要件数を受け取る。`restore_before` は音声を再処理せず、指定フレーム直前の `GainSmoother` の状態を復元する。Windowsでシーク後と連続再生の一致を確認した。ディレイなどの履歴の復元とプラグイン形式への接続は後続工程。 [予定とブロックの対応](../sdk/portable-dsp/README.md#map-scheduled-gain-to-audio-blocks) · [シーク後のゲイン](../sdk/portable-dsp/README.md#restore-gain-after-a-seek)

`portable_dsp::process_gain_events` はブロック内フレームで固定ゲインを切り替え、最後の値を次のブロックへ引き継ぐ。`portable_dsp::GainSmoother` は同じオフセットの規則で、指定フレーム数の線形振幅ランプをブロックをまたいで処理する。独立したC++アプリから利用できる。ホスト形式ごとのイベント転送は後続工程。 [フレーム単位の変更](../sdk/portable-dsp/README.md#change-gain-at-a-frame-within-a-block) · [ゲインのランプ](../sdk/portable-dsp/README.md#ramp-gain-across-block-boundaries)

`sdk/portable-dsp` は、OSTFを読まずに固定線形ゲインと固定長ディレイをFloat32バッファーへインプレースで適用するC++17ソースプレビュー。公開入口は `portable_dsp::process_gain` と `portable_dsp::Delay`。Windowsでこのディレクトリだけをコピーしてビルド・インストールし、別のCMakeプロジェクトから `PortableDSP::portable_dsp` をリンクした。ステレオのブロック分割で出力と遅延の末尾が一致し、リセットで無音に戻ることを確認した。グラフ実行、楽器、ホスト形式へのアダプターは後続工程。 [単体ビルドとAPI](../sdk/portable-dsp/README.md)

## Portable DSPの音声出力

両SDKで固定・候補の直列ゲイン・遅延グラフを初期状態から実行できる。既知のステレオ信号によるサンプル単位の比較、2フレームのテールと補正量、非有限入力・乗算オーバーフローで中断した際の出力範囲を検査する。固定例04の楽器・複合エフェクト、Production全体の発音・ミックス、パラメーターストリームの実現は残作業。[SDKの実行条件](../sdk/API_REFERENCE.md#render-a-serial-portable-dsp-graph)

## 再現性の観測記録

固定Reproducibility 1.0.0での観測作成は、ローカル素材の保存バイトとJSON値の比較に対応する。条件付きの主張、プロセス再実行、候補版Package Evidenceへの観測再発行は別の経路として追跡する。[観測作成API](../sdk/API_REFERENCE.md#record-a-packaged-equality-observation)

## Expressionの数値処理

固定版と候補版のCoreノートに対して、両SDKは1件の解釈マッピングから実行レポートを作れる。必須レーンの不一致、最高優先順位の競合、重み付き平均、偶数丸めとホストの制約判定を扱う。複数のマッピング、演奏上のVisit、Productionや歌唱への宛先、編集の採用は引き続き個別に追跡する。[対応するAPI](../sdk/API_REFERENCE.md#interpret-a-source-tick-note-velocity)

個々のレーンを読む場合も、固定版と6.0候補のSource Tickを両SDKで扱える。固定例03の線形補間、段階補間、範囲終端、点数上限、誤った基本語彙・点列を共通入力で検査する。[APIと制限](../sdk/API_REFERENCE.md#sample-an-expression-source-lane)

## 固定版交換形式と6.0候補の境界

固定版SDK Contractの17操作は `sdk/SCOPE.json` と `STATUS.json` で追跡する。部分実装には実際に呼び出せる処理がある。たとえば、分散編集の受信側では原本照合、準備、照会、確定、破棄を利用でき、ホストが認可と永続化を担当する。送信側で完全な編集提案を作る処理は、受信側の検査と独立して追跡する。各操作の対応範囲は [SDK Contract対応表](../sdk/API_REFERENCE.md#sdk-contract-coverage) を参照。

候補版の秒数上限比較は、楽譜のSource Tick、有限VisitのPerformance Tick、同梱PCM素材のSource Frameを扱う。Source FrameではProductionの素材IDとパッケージ束縛を解決し、WAVEのフレーム数・チャンネル数・レートとの一致を確認する。対応する符号化は8/16/24/32ビット整数PCMのモノラル・ステレオ。[素材の例](../sdk/DEVELOPER_GUIDE.ja.md#音声素材の末尾から03秒を選ぶ)

生成入力の検査は候補OSTFPのアクティブなPackage Evidence 0.1.0を対象とする。両SDKは、コンテキストのID・原本バイト・完全ZIPの識別子を返し、依存する資源が未解決のときや記録済みZIPと同一でないときには診断を返す。[使用例](../sdk/DEVELOPER_GUIDE.ja.md#生成入力を選び同じファイルで再開する)

候補Expression／DSPは解釈レポートの根拠と代替音源の関係・根拠について固定版の構造を継承する。固定5.4の保存済み代替音源を開くと、両SDKは作者の申告とProductionの選択を個別に返す。実装レポートの再発行と音響比較には各対象に対する実行証拠が必要になる。[継承規則](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md#54の各系列を60候補と併用する場合)

TypeScriptとPythonは固定・第1草案・候補のOSTFPから、一意に宣言されたScoreまたは同梱文書のバイト列をSHA-256で照合して取得できる。候補ExpressionとPortable DSPで未知の名前空間付き拡張がある場合は、この操作で元文書を取得し、Scoreの変更は別途依存関係の確認を要する。[文書取得API](../sdk/API_REFERENCE.md#read-a-declared-ostfp-document)

配布レポート形式版2では、npmとwheelから取得した宣言を個別のJSONとして保存する。この宣言と対応する監査の見つけ方は[開発版配布物の検証手順](RELEASE_POLICY.ja.md)を参照。

TypeScript・Pythonは実行中のSDK自身のImplementation Profile 1.0.0を返す。初期の宣言は単体Lite 1.0.0とCore 5.4.0の双方向変換を扱い、対応範囲と機能IDを取得できる。[APIと対象範囲](../sdk/API_REFERENCE.md#describe-this-implementation)

候補カタログv3では、ホストが同梱の台帳とロックから各固定版の検証に必要な原典を特定できる。Windowsの適合試験はステージングした5.4.0 ZIPから必要なスキーマを直接読み込む。[配布物の構成](../spec/6.0/DRAFT_SCHEMA_BUNDLE.md)

固定版スキーマの適用先を7種類の文書について登録した。候補スキーマの検査ツールは、固定Lite変換APIの実行報告をそのうちの変換報告書の定義で検証する。また、固定版の生成依頼、交換メッセージ、インベントリ、実装プロファイル、Plugin Contextについて構造と版を検査する。SDKが実行できる操作は各APIの対応範囲に従う。[識別子と規範の対応](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md#独立して交換する固定版文書の識別)

## 候補MIDI Take Groupの検査

固定版からの移行時にも両SDKが同じ診断を使用する。無音Compを選択したScoreは候補→固定→草案→候補で元のバイトに戻り、参照切れは単体・OSTFPの移行計画に位置付きで残る。Windowsのソース試験でこの往復と書き込みの拒否を確認した。

TypeScript・Pythonの候補Core検査は固定版のTake Group・Clip Choiceの検査を共用する。Validatorは単体ScoreとManifestのScoreメンバーに同じ規則を適用する。保存された候補クリップと選択中の無音Compを使い、未解決のComp参照、検査量の上限、入力版の扱いを両SDKで検証した。[APIリファレンス](../sdk/API_REFERENCE.md#candidate-midi-take-group-validation) · [診断例](../examples/sdk/validator-diagnostics.ja.md#midiテイクの選択を確認する)

## 候補OSTFPのC++同梱文書照合

C++の明示検証APIで、候補OSTFPのProduction Session、Musical Expression、Portable DSPの版とScore参照を照合し、宣言のあるProduction依存も検査する。WindowsでTypeScript生成の正常例を受理し、Manifestのハッシュを更新してもExpressionの参照改訂が古い例を拒否した。Portable DSPの版不一致とProduction依存不一致は共有候補の拒否ケースで検査する。CI 46263010073のUbuntu・macOSネイティブジョブでは、Pythonが束縛された係数の完全バイトを取得して長さ不一致を拒否し、C++はDeflate再格納版から同じ係数のSHA-256を取得した。明示束縛を欠く入力では、WindowsのTypeScript・Python・C++が文書参照を解決しないことを確認した。CI 46263123489のUbuntu・macOSネイティブジョブも通過し、Rustは素材の存在を確認したうえで束縛済み素材なしを返した。長さとメディア型が同じ別素材への誤束縛はWindowsのTypeScript・Python・C++で拒否を確認した。

## C++の和声読み取り検査

Ubuntu・macOSの候補OSTFP試験で、Chord IDの重複拒否（46243278644）、同じIDをChordとして指定したScale対象の受理とNoteとして指定した場合の拒否（46243354963）、和声Scaleで音程0が欠落した場合の拒否（46243414264）、曲全体のScaleの正常例・ID衝突・音程重複の判定（46243474208）を確認した。和声概要はChord・ScaleのIDとTick区間、記載された音程・綴り付き音名・明示参照を返す。両OSで対象の出力（46243741183）、主音・根音と音程（46243805162）、重複音とnull速度を含むChordボイシング（46243873243）、曲全体のScaleの出力（46243959419）を元の候補Scoreと照合した。複数対象の順序と速度配列省略は両OSで確認済み（46244373067）。同CIで実効Key由来のScaleは調変更時の切替、無調・未知モード・同時刻競合の未解決、後続の調変更による回復を確認した。7モードすべての音程出力を両OSで照合済み（46244442985）。Improvisation Directionの和声Scale参照、範囲内の重複拒否と範囲外の重複受理（46244669035）、曲全体・明示Scale参照（46244741717）を両OSで確認済み。実効Keyの全区間試験（46244803566）も両OSで通過し、終端ちょうどの無調への変更は受理し、区間内へ入る場合は拒否した。一般の和声Scaleの自動選択は未実装。

## C++のTrack Direction読み取り検査

候補OSTFPのUbuntu・macOSネイティブ試験で、phrasingの長さ範囲（46245115825）、vocalFreedomのVoice参照（46245173810）、代替歌詞Phraseの文書所属（46245224766）を確認した。phrasingの列挙値も両OSで確認済み（46245289218）。公開概要の点・区間、演奏ロール・音域とImprovisationパラメーターは両OSで出力照合済み（46245508808、46245577466）。小数オンセット密度を含むphrasingと、代替Phrase列を含むvocalFreedomの出力もUbuntu・macOSで照合済み（46245654255、46245732533）。vendor識別情報の試験は確認中。Directionからのフレーズ生成、歌詞の選択、レンダリングはこの読取の対象外。

## C++のMIDI読み取り検査

候補OSTFPをUbuntu・macOSで検査した。論理バスとモード・MPEゾーン範囲（46242525094）、イベント絶対Tick（46242582254）、Pitch Bend値（46242641234）、Note参照（46242707208）、明示Noteチャンネル（46242779192）が通過した。上側MPEゾーンでメンバーのNoteチャンネルを受理し、マスターを拒否した（46242855732、両OS）。物理ポート割り当てとMIDI再生はこの範囲に含まない。

## 候補Score・Production編集の検証範囲

対象版はCore 6.0.0候補、Manifest 2.0.0候補、同梱する場合はProduction 0.8.0候補。TypeScriptとPythonの開発版SDKについて、実行した操作を示す。

| 操作 | 単体OSTF | OSTFP | 実行した検査 |
|---|---|---|---|
| ベロシティ変更 | 直接Note、複数Clip、指定Compの出力Note | 同じ対象。事前検査でパッケージレビュー要否とZIP識別子を取得 | 選択時と保存時の値を照合し、範囲外Noteと競合を拒否。対応構成で素材、Production参照、ツール状態を保持 |
| スケール追加 | ホスト作成コードを読み、指定範囲に追加 | 同じ提案を保存。参照ホストで競合拒否とUndo | 匿名VST3から取得した提案を両配布SDKで確定・再読込。UndoでZIP原本を復元 |
| ノート分割 | 直接Noteを分割し、追加片を指すHarmony Scale参照を追加 | 対応するProduction、素材および有限Performance Planを保持 | 両配布SDKが互いの出力を再読込しScoreバイトが一致。3つのVisitのComp選択と無音指定を保持し、未解決のDirection差し替えを拒否 |
| Productionホスト拡張 | Productionはパッケージに同梱 | 読み取り、登録、既存データの置換、削除、レビュー済みデータの移行 | 元ZIPと移行先ZIPの識別子を照合し、Scoreを保持。Production参照を持つ依存文書のある構成では更新を拒否 |

製品固有の監査分岐を削除したコミット 0c7b444 では、Ubuntu・macOSの隔離npm・wheel配布監査と配布成果物の照合が通過した。Windowsの匿名VST3による過去のスケール提案試験は sdk-distribution-P8Oao1、有限Visitの追加試験は sdk-distribution-THIOzk に記録している。各操作の対応外の依存は [APIリファレンス](../sdk/API_REFERENCE.md) を参照。 [配布監査 46239525070](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46239525070)

**計画文書 · スタート 0.1.0 · 2026-11-26**

### 固定5.4から継承する系列と候補検査

| 適合性台帳の系列 | 候補の形式・検証範囲 |
|---|---|
| Core・OSTFP Manifest | 候補Core `6.0.0` とManifest `2.0.0`。候補Readerが実メンバーの版、SHA-256、明示素材束縛を照合する。 |
| Production・Audio Model・プラグイン文脈 | 制作 `0.8.0` と継承Audio Modelスキーマ。保存済み参照とローカル状態を検査する。プラグイン実行と音の再現は製品側の別の試験を要する。 |
| Musical Expression・Portable DSP | 候補 `1.1.0` の同梱文書でScore参照と素材束縛を検査する。音響処理や表現の実演は別の適合項目。 |
| 配布セッション | 候補の準備済みスナップショット `0.1.0` のScoreと計画への束縛を検査する。固定0.7のイベント系列とは異なる版結合を持つ。 |
| Generative Music・Reproducibility | 候補の埋込証拠 `0.1.0` と固定資料の履歴保持を検査する。固定プロフィールの全動作を候補の証拠読み取りで表明しない。 |
| Common・Musical Model・Notation・Interchange・Special Tracks | 固定5.4の依存スキーマを候補の公開予定配置に同梱する。読込時の関係検査は系列によって異なる。Interchange 1.0を含む候補単体ScoreはSourceのリソースIDと宣言SHA-256を照合する。両SDKのソース適合試験で参照成立・欠落・ダイジェスト不一致を確認した。候補ReaderはSpecial Tracksの歌詞・ボーカル・コーラス参照、Musical Modelのクロック端点、Notationの譜面上の参照を検査する。クロック端点とSpanアンカーは、両SDKの隔離配布Validatorで単体Score・OSTFPの受理・拒否を確認済み。明示指定と自動判定の診断JSONと終了コードを照合した。 |
| Generation Exchange・Efficient Exchange・Implementation Profile・Lite | 固定の規範・スキーマと系列ごとの実装証拠を適合性台帳で追跡する。候補Core/OSTFPのValidator合格から交換プロトコルやLite変換全体の適合は判定できない。 |

[19系列の適合性台帳](../../../../registry/conformance-inventory.json) · [候補スキーマと固定依存の対応](../spec/6.0/DRAFT_SCHEMA_BUNDLE.md)

固定Distributed Session 0.7の独立履歴検証は、信頼済みの準備済み文書と順序付きイベントを入力とする。両隔離配布SDKで同じ状態・Visit・改訂を導出し、完全バイトが同じ再送を一度だけ受理した。共通チェックポイントの保存バイトは両ソース試験で照合した。候補パッケージ内の準備済み文書と、固定0.7履歴の検証・保存は別のAPI契約で扱う。

ローカルSQLiteの配布試験では、TypeScriptが閉じたDBをPythonで開き直し、Pythonが確定したイベントをTypeScriptで再読込した。ホストが渡す参加者IDと時計アンカーをSDKの検証入力とする。参加者認証、時計同期、通信配送、および製品固有の障害復旧は個別に適合試験を要する。

Rust SDKの素材参照、Score概要、Prepared Session、Package Evidenceの実行済み読取範囲は、適合性台帳の `rustReaderEvidence` の読取証拠を参照。 現在の対応状況は [SDK機能カタログ](../../../../sdk/features/README.ja.md) を参照。

この表では、OSTF 5.4 SDK 契約の実施作業に関する 17 つの概念入門点を図っています。それは実施プロファイルではありませんし、これらのAPIが実行しているという証拠ではありません。方法名は概念的であり、Python、TypeScript、およびその後の結合は、観測可能なセマンティックを維持しながら、言語コンベンションを使用することができます。

対象の [SDK 範囲](../../../../sdk/SCOPE.json) 記録は、Windows x64の実行タイム、Core と Manifest のバージョン、およびインストールされたパッケージ監査でカバーされている制限された操作を観察しました。範囲は、先住民のモジュール合意の要求を記載していません。☆ ☆ ☆ ☆ [開発状況](../../../../STATUS.json) 記録は、これらの監査のケースを超えて動作します。

<a id="1-seventeen-entry-points"></a>
## 1位17 入場点

2026-11-28 ローカル検証は、正式な TypeScript 5.9.3 構築と 45 内蔵出力テスト、36 Python 3.13.9 テストを実行しました。ローカルにインストールされたnpmと車輪構造は、成功したPCM検査ケースと6つの共有CLI診断ケースを含む、両方、ValidatorとConverterの煙テストを通過しました。これらの結果は、実施された行動をカバーし、記録されている。 `STATUS.json`.

両SDKはImplementation Profile 1.0を読み、単一のオファーを照合し、Reproducibility 1.0の主張と観測を解決します。素材のバイト、バイトまたはJSON値の一致、対応するフレーム区間の符号付き16ビット・3バイト詰め24ビットPCM WAVEの最大絶対誤差とRMS誤差を確認します。観測に記録された判定と測定値・測定領域は個別に照合します。依存先のバイトと参照関係、Processと環境の参照、環境の成果物、外部手法・プロトコルのバイトも選択的に検証できます。他のPCMデコーダーと実行時の交渉は開発対象です。

Baseline Special Tracks 1.0 参照検査は両方の SDK で作成され、プロジェクト Core と共に音声所有権チェックを共有し、ステージ OSTFP と単独の Core CLI 認証に導入されます。TypeScript は、文字/音声/コラムの参照、ノートと代替タイトルIDとの衝突、未解決のパフォーマンスノート、および OSTFP ラウンドツアーで正確なスコア保存をチェックします。C++ 候補者 スコア 概要はまた、選択されたコア 声明と Special Tracks ID の衝突を否定します。Ubuntu と macOS CI 46239525070 は、プロフィール ID を再利用した曲の代替タイトルで拒否を確認しました。フォローアップ CI 46239773895 はまた、曖昧なスコア フィールドの同じ ID がどの OS でも概要を変更しないことを確認しました。CI 46240003804 は、衝突する Clip Choice 候補者の ID が拒否されていることを確認し、別々の ID が両プラットフォームで同じ概要を読むことを可能にします。C++の先住民候補者CI 46240211757はまた、UbuntuおよびmacOSのクリップを通じて複数のノートIDを拒否することを確認しました。46240352954, 46240419559 と 46240480301 は、両プラットフォーム上のトラック、クリップ・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラック・トラックC++ CI 46240620609は、Special Tracks 読書パス内の両プラットフォームで Voice-Track ID の衝突を確認した。CI 46240737614 両プラットフォームで特別トラックを搭載した候補者の未解決の明確な音声パフォーマンスノート参照の拒否を確認しました。Ubuntu と macOS では、CI 46241157184 は、リリックの親と調和の参照とポジティブなプロフィールなしのスコアを確認し、CI 46241230316 と 46241314997 は、明確な音声所有権と音声ノートの拒否を確認しました。Ubuntu と macOS の先住民 CI 46241702278 は、フィッチゲートの端点と正常呼吸強度の両方を確認しました。Ubuntu と macOS CI 46241791277 は、文字ブロックが欠席したときに解決されていない音声パフォーマンスの声を拒否することを確認しました。Ubuntu と macOS CI 46241991617 は、最大の安全なクリップエンドティックで認証を受け入れ、1 つのティックを超えて拒否します。相続されたCore ID名称スペースの完全なカバーが開放されます。

ステージ 5.4 OSTFP Validator は現在、Interchange チェックの後、アクティブな Generation Context 比較をリクエストしています。それは、既存のパッケージ制限の下で正確な音楽文書と解決された依存を比較します。このカバーは、親/スナップショットの新鮮さに適用され、Generation Exchange の完全なコンフォーマンスが開きます。

| コンセプト入り点 | 計画段階 | 最初の制限実施 | 関連する行動を広告する前に必要な証拠/行動 |
|---|---|---|---|
| `openProject` | M1 | 部分:コア 5.4.0 メタデータとオリジナルのバイト; ZIP32 と ZIP64 をデータ説明器、Manifest 1.4.0 メンバー ハッシュ、および明確な地元のリソース リンクで結びつける。明らかに閉鎖された形状、認定された補足アイデンティティ、および Unicode 15 ZIP トラック衝突検査が許可されています。リソース宣言、明示的な拘束力の欠陥および再生性リソース依存グラフが著作されています。選択した表現とDSP参照サイトは、地元の強制状態を報告します。DSP参照はまた、直接グラフ検査のための合計長さとサンプルウィンドウメタデータの問題を報告しました。静的携帯デバイスの選択、タップポート、インスタントサイクル、著作出力先祖およびロープラインは、制限されたレポートでカバーされています。生産スロットの所有権、効果/有用性幅および必要なサイドチェーン入力は静的に検査されます。宣言された生産ルートグラフは、未解決のリンクや組み合わせサイクルを報告します。保存されたオーディオ地域の選択は、直接ソースの前提条件を報告し、候補者と非アクティブなコンピュータ出力を分離します。原住民および保留されたレンダー協会チェックは、独立した利用可能性と選択を保有します。Finite Audio Visits は、 Comp 選択、ソースおよび Visit-relative Tick スライス、境界マーク、理想に適合し、先住民のフレーム コードネート、先住民の宣言されたウィンドウの枯<unk>を発見しました。無料のライブオーディオリリースは、通話者が提供する選択入力と明示的に保存された落下をサポートします。生産自動化は、オリジナルソースのTicksで要求され、保存されたオーディオ地域とデバイスの選択と組み合わせて、ローカルプレビューの前提検査のために、制限された出力/送信/サイドチェーンゲート、マスターアクセス可能性、ソロ/ソロセーフソースの選択を含む。限られた最終的な訪問問い合わせは、コンパの選択、オリジナルの段階、およびマッピングされたチックの生産状態を、別々のコアトラックの有効性と組み合わせます。完全な負荷スケジュール、合併されたタイムリービュー状態、広範囲のセマンティックな読み込みが開放されます。 | オリジナルを保持し、サポートされていない家族の組み合わせや資源が欠けていることを診断し、冷凍状態の変異を防止し、暗示的な再生はありません。 |
| `describeCapabilities` | M1 | 両SDKは、独自のLite変換、ソース時計表現サンプル、スピードオファー、連続利益/遅延レダリング、パッケージされた平等観測のための制限されたオファーを発表しています。 | 選択したオファーのファミリー、バージョン、アクション、および制限を実際の入力に対して比較します。 |
| `selectOffer` | M1 → M4 | 1 つの宣言された試合と調査されたオファーのレポート、正確なモジュールとファミリーバージョン、固定Liteの方向、宣言された制限および依存性の利用可能性を選択します。 | ホストの実際のサポート範囲内で追加の機能辞書や生きた外部依存を解決します。 |
| `makeInventory` | M4・Efficient Exchange 1.0.0 | 固定5.4の全プロジェクトと音楽スナップショットから目録とBoundInventory原本を作成する。親から既知の履歴を除く投影も両SDKで提供する。 | 全メンバーと束縛を照合する。投影ではScore・Production・Expression・DSPに所属する素材を保持する。他の役割や履歴に依存し得る拡張は要レビュー。 |
| `readBlobRange` | M4・Efficient Exchange 1.0.0 | TypeScript/Pythonの受信要求とホストの許可済みバイト供給を結び、要求に対応する `blobChunk` を作成する。 | 完全素材の識別・区間・応答長・区間のハッシュを照合する。アクセス権とストレージはホストが管理する。 |
| `readFragment` | M4 | JSONの選択肢をスイッチインベンチャーから説明します。 | 正確に選択された価値観と誠実な無視/依存性のカバー; フラグメントは決して完全なプロジェクトとして隠されません。 |
| `makeProposal` | M4・Efficient Exchange 1.0.0 | 二つの閉じた音楽スナップショットから受信側で再検査できる提案原本を作成する。文書と素材の変更、許可・保護ポインタを照合する。 | 目録は別途受け渡し、必要な素材は完全なバイトで転送する。送信側の差分レシピ作成は未実装。 |
| `stageProposal` | M4 | ホスト権限の下で地元に制限されたステージ。 | 完全に提案された状態を再構築し、待つ/準備/拒否を区別し、取引のアイデンティティを維持し、アクティブな音楽を変わらないままにします。 |
| `queryTransaction` | M4 | 地元の取引/収益店を保有。 | 単音状態、正確な提案のアイデンティティ、明確な終了/未知の結果、質問は決して新しい編集を生み出さない。 |
| `commitProposal` | M4 | 完全に地元のプロジェクトの原子力構成。 | 現在の基盤、範囲および結合を解消し、持続可能な結果をもって一度適用し、古い基盤および複製/衝突するアイデンパシーは明確である。 |
| `discardProposal` | M4 | キャンセル/未定のステージをリリース。 | 適用された状態を無効にしたり、共有されたライブ資産を削除したりし、プロトコルに従って競争や未知の結果を排除したりしない。 |
| `expandLite` | M3 | 正確なLite 1.0 は Core 5.4 マッピングを採用しました。 | 指定ID、デフォルト、チック変換、順序オーダー、セクション/コードおよび欠陥; 発明されたノートの音声または音声タイミングはありません。将来の6.0ターゲットには、独自の定義されたマッピングが必要です。 |
| `collapseToLite` | M3 | 厳格な表現可能なサブセットと明確なプロジェクション/損失モード。 | 方向と損失報告書は、サポートされていない音楽/プロジェクトデータをカバーし、オリジナルの付属を保持することは、プロジェクションを無損にすることはありません。 |
| `interpretExpression` | M4 後 M2 | 1 明確に特定された辞書/マッピングとその数値提案。 | ユニット、スコープ、パフォーマンス訪問、平等優先事項の紛争は、定められたように解決され、隠されたカノニック・ミュージック・リエストや普遍的な感情スケールはありません。 |
| `renderPortableDsp` | M6または別々に選択された後のミリストーン | 初期/ドメインサポートと明確な数値/時間契約でスタートします。 | 現在のサポートされた処理、入力/状態、遅延/タイヤおよび選択されたレンダー; グラフを読むか、保存されたWAVを返すことは、レンダー実施ではありません。 |
| `submitGeneration` | M4 | 正確にサポートされたプロトコル/オファーを1つ提供するための雇用/候補交換クライアント。 | 凍結申請/能力/プロジェクトのアイデンティティ、州およびキャンセル規則、候補者の閉鎖およびホスト採用からの明確な分離。クライアントは地元のAIエンジンではありません。 |
| `recordObservation` | M2 レコード処理; M4/M6 実際の実行統合 | 記録を保存/読み、実際の観察されたデータを受け取る著作権の道を提供します。 | 起源、芸術品、環境、実際の結果は明確である。予想されるフィクション `not-run`呼び出し者は、それらを測定された観察として静かにリラベルすることはできません。 |

オリジナルのSDK契約は、これらのすべての入力ポイントを一つの図書館またはすべてを同時に要求するものではありません。貯蓄/輸出などの追加の異常なアシスタントは、文書化された行動で導入することができる; 彼らは本土契約を変更したり、サポートされていない取引を意味しない。

<a id="2-moduleaction-matrix"></a>
## 2位モジュール/アクションマトリックス

以下は開発優先地図であり、サポートされた能力レポートではありません。原住民の行動は独立している: `read`, `preserve`, `write`, `edit`, `render`, `generate`, `convert`, `exchange`.

| モジュール | 第一役に立つ開発目標 | 独立した仕事を続けること。 |
|---|---|---|
| `basic` | M1は制限インスペクションとオリジナルのビット輸出を開始し、M2は曲参照の認証を開始しました。 | 完全モジュール解釈、正確にサポートされたバージョン、より大きな入力制限。 |
| `midi` | M2 明確なノート/イベント/タイムの解釈およびスコットされた編集 | MIDI 輸入/輸出方向、パフォーマンス実現および音響エンジン選択。 |
| `notation` | 変更していないデータと参照を早い段階で保持し、編集に必要な箇所を解釈する。[MusicXML参照ホスト](../examples/sdk/musicxml-playback/README.md#tempo-import-ostfp-save)は、単体Coreと静的ルーティングのOSTFPで、保存競合、Undo・Redoでの完全な復元、SQLiteの確定結果が一致することを確認する。[複数リージョンの保存例](../examples/sdk/musicxml-playback/README.md#multiple-recordings-save)は、Manifestだけの保存、WAVの差し替え、リージョンの移動の後に再確認できることを検証する。[オフラインDAWキャプチャー検査](../examples/sdk/musicxml-playback/README.md#daw-tempo-capture)は、12 kHzまたは48 kHzでOSTFPの5状態と10個のプリフェーダーWAVを使い、PCMサンプルとRIFF構造を確認する。[診断用試験データと4言語のガイド](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md#diagnostic-fixture)に沿ってUbuntuのdevelop検証を12 kHzと48 kHzで実行し、それぞれのレポートを出力する。ローカルアダプターの実行には `--require-evidence` で保存トレースと2件のタイミング承認を必須にできる。 | 独立DAWでのキャプチャーと音声出力、その他の時間依存のProduction状態、自動MusicXML変換、楽譜表示とレイアウトの実装。 |

TypeScript、JavaScript、PythonのConversion APIは、非圧縮のMusicXML 4.0の冒頭テンポを既存の単体Core 6.0.0に取り込むためのプレビューと候補生成に対応します。配布検査では変換レポート、候補の正確なバイト列、省略箇所を照合します。 [冒頭テンポのAPI](../sdk/API_REFERENCE.md#import-an-opening-tempo-from-musicxml)

インストール済みの両SDKで、同じsound要素にある再生の強弱を厳密変換で拒否し、ペダルの省略を許可した場合はテンポの部分変換候補を返すことを照合します。 [変換手順](../examples/sdk/musicxml-playback/README.md#inspect-the-initial-tempo-before-importing)

TypeScript、JavaScript、Pythonでは、明示的な小節対応を使って単体Coreまたは範囲を限定したOSTFPにMusicXMLの有限反復を取り込めます。静的ルーティングとネイティブPCM録音の共通例では、隔離導入したSDKのプレビューと候補ZIPが一致しました。 [反復取り込みAPI](../sdk/API_REFERENCE.md#import-one-finite-repeat-into-ostfp)

MusicXMLの繰り返しリーダーは、明示された反復記号1組と任意の第1・第2括弧から、有限の再生順を求めます。作例では、その順序がCore Visitで実際に得られるノートの再生位置と一致することを確認します。複数・入れ子の繰り返し、ジャンプ、一部のパートだけに指示がある場合の変換は今後の実装対象です。 [繰り返しの再生順リーダー](../examples/sdk/musicxml-playback/README.md#repeat-order-reader)

MusicXMLのリーダーは、対象のPPQが指定されると、整数tickで正確なCore Visitプランも作ります。和音と装飾音のカーソル処理、声部間のbackupとforward、小節間のdivisions変更、パート間での一致、整数tickにならない長さを拒否する処理を参考実装で検証しています。 [Core Visitの元tick範囲](../examples/sdk/musicxml-playback/README.md#repeat-order-core-visits)

単体Coreの参考実装は、明示されたNotation小節IDとタイムラインのセクションIDを使って、承認済みの繰り返しプランの候補を作ります。元tick範囲と3つの入力ダイジェストを照合し、スコアのほかのバイト列を保ち、Core Visitリーダーで候補を確認します。 [繰り返しのプレビューと候補生成](../examples/sdk/musicxml-playback/README.md#repeat-order-core-stage)
| `vocal` | コア文字、音声、特別トラックの参照を保存します。 | リリック/フォネム編集、外部歌唱エンジン、実際の再合成。 |
| `audio` | ソースバイトや説明書を解読または実行せずに保存します。 | 地域/編集計画の実行、フィッチ作業、ソース隔離および明示的に実行可能なドメイン。 |
| `production` | チャンネル、デバイス、ルート、自動化、非アクティブな選択肢を保存します。 | Routing-aware 編集、Take/Comp 選択、実際のプロセッサ、およびプレイバック。 |
| `generative` | M4 リクエスト/候補読書/書き込み/交換クライアント | プロバイダーの実施、実際の生産、結果評価および認定ホスト採用。 |
| `expression` | 正確な同伴と辞書依存を保つ。 | M4 制限解釈と受け入れられた具体的な編集。 |
| `portable-dsp` | グラフ/リソースと明確な選択を保存します。 | M6 原始/ドメイン、数値条件、および保留・レンダーの選択肢による実行。 |
| `reproducibility` | 主張/観察の区別と正確な証拠のアイデンティティを保存する。 | 実際のレースや比較を記録する場合のみ。 |
| `lite` | M3拡張、その後独立して結びついた崩壊。独立したスコアだけのプロジェクションがすでに作成されています。 | 追加の先住民ターゲットバージョンは、マッピングが定義された後にのみ。 |
| `efficient-exchange` | M4 現地資源/インベンチャー/トランザクションの実施 | ネットワーク輸送アダプター、実装および実際のマルチパーティーの相互作用。 |

無視の仲間を守ることは、セマンティックを確立しない。 `read` そのモジュール。コアの参照を編集するには、UIが1つのノートのみを変更した場合でも同伴者を理解する必要があるかもしれません。その関係がサポートされていない場合、制限されたSDKはデータを静かに削除する代わりに、明確な損失処理で操作を拒否または縮小します。

### 候補Coreの曲名・副題編集と5.4互換投影

| 入力 | TypeScript・Pythonの操作 | 対応条件 |
|---|---|---|
| 単体候補OSTF | 曲名の置換、副題の追加・置換・削除、単体Coreの5.4への投影に対応する。 | SDKの編集では元のSHA-256とバイト長が必要。Converterは入力と出力の識別子を返し、既存出力への上書きを拒否する。投影は固定5.4の対応範囲と再移行の完全一致を要求する。 |
| 候補OSTFP | パッケージ内Scoreの曲名を置換し、副題を追加・置換・削除する。依存する文書の束縛を更新し、対応する素材や文書を5.4へ投影する。 | 操作ごとの依存文書の条件はAPIリファレンスを参照。保存Render、証拠、準備済みセッションには個別の条件がある。 |

候補適合試験では、固定Portable DSP例04の任意補足文書のManifest宣言と完全バイトを、候補編集後と5.4への投影後に照合した。Windowsで両SDKの投影ZIPのSHA-256が一致した。往復テストはUbuntu 24.04とmacOS 15の隔離配布CI 46255458309でも成功した。未対応の任意補足を履歴に退避し、候補から元ZIPを完全復元する経路も両OSの隔離配布CI 46256197194で確認した。退避文書を現在状態の5.4出力から外し、履歴IDを返す対照はWindowsの両SDKで確認した。JSONに改行だけを追加して旧SHA-256を宣言した入力は、両SDKが `SDK.INVALID_MANIFEST` で拒否した。拒否ケースもUbuntu 24.04とmacOS 15の隔離配布CI 46255726775で通過した。

固定Portable DSP例04を用いた配布CLI試験では、同じ候補Scoreへの曲名編集と、副題の追加・置換・削除について、単体OSTFとOSTFPから投影した5.4のScoreを完全バイトで比較する。

<a id="3-capability-record-requirements"></a>
## 3位能力記録要件

操作が実施された場合、実施文書に少なくとも以下の事項を記録し、著作した場合、先住民実施プロファイルを記録する。

| フィールドまたは事実 | 必要な治療 |
|---|---|
| 実施アイデンティティ/バージョン | 実際のコードリリース/構築が説明されている名前。スタートバージョン、仕様バージョン、SDKバージョンは別々に残ります。 |
| 正確な文書ファミリー | 正確にサポートされているバージョンのリスト、ノー `latest`ワイルドカード、あるいは将来の6.0ファミリーを推定する。 |
| 操作 | この範囲内で実施された行動のみを記載します。 `read` 関連しない `edit`, `render` あるいは `generate`. |
| 完全/限られた範囲 | 国家が欠けている構造、変換方向、原始的、ドメイン。ヘルパータイプまたはパルサー骨は完全なモジュールサポートではありません。 |
| 上限・制約 | 関連ユニットにおける運用制限を明らかにし、トランクされた成功の代わりに制限エラーを返します。 |
| 依存関係 | 現在の利用可能/未利用可能/未知のプロセッサ、資産または許可を認定し、権限を与えることなく確認する。 |
| ■一貫したオファー | 実際のところ、国連は協力してきた。消費者は、無関係のオファーを組み合わせることはできません。 |
| 証拠ベース | 用途 `self-declared`, `authored-fixture` あるいは `reported-observation` 実際の基礎に基づいて。ソースファイルだけでは、実行時間の観察を提供しません。 |

SDKカバープラン自体は、規制ではなく、ミリステージを使用しています。 `claims`/`offers` 形状このルートマップを実施プロフィールとしてシリアル化しないでください。標準的なモジュール・コンフォーマンスの要求には、完全に適切な先住民構造とセマンティクスが必要です。

<a id="4-testfixture-design-for-later-work"></a>
## 4位テスト/固定デザイン後期作業

ケースは、実施が違って混乱する可能性のある行動を区別しなければなりません:

1. オリジナルバイト対 JSON 値は、異なるホワイトスペース/オーダーで再現されます。
2. 保存されたオリジナルのアーカイブ対新しいZIPが同等のメンバーの支払いを含む。
3. 変動可能な通話バッファー対変動可能なプロジェクト/リクエストマニュアル。
4. 理解されたフィールド対無形保存された拡張。
5. 完全なプロジェクトと保護された依存症が欠けているフラグメント。
6. 1つ一貫したオファー対不一致能力の連合。
7. 現在のベースは、Expression または DSP が変更された後の古いベースに比べて変更されました。
8. 受付された候補者対ホストプロジェクトに採用された候補者。
9. 計画/予想の観察対実際の収集結果
10. ノートラベルと独立して編集可能なソースコンポーネントとの混合波形。

正確に書かれた 5.4 フィクションをソース材料として使用するが、予想される結果を新しく測定されたパスとして輸入しないでください。後に認定されたチェック、記録言語/実行時間、コード修正、固定アイデンティティ、コマンドおよび結果。未確認指示の下で、同じケースを保存し、実行をマークします。 `not-run` 許可された実施を阻止することなく、

<a id="5-sources-and-version-boundary"></a>
## 5位ソースとバージョン限界

- [SDK契約、セクション2～10](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/SDK_CONTRACT.md)
- [採択された実施プロファイル、セクション3～10](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/IMPLEMENTATION_PROFILES.md)
- [現在のステージ開発計画](DEVELOPMENT_PLAN.ja.md)

SDK は既存の独自の Core 5.4.0 サブタイトル値の未確認のプレビューと置き換えを実施し、バイト準備パスを共有します。サブタイトルの挿入と明確な削除は、無制限の予測と単一のコアと同じ制限されたOSTFP範囲のための書き込みを持っています。両SDKはまた、オリジナルのSHA-256とバイトの長さに固定された独自のタイトル交換と、タイトル作家と同じ結びついた同伴のための未確認のOSTFPサブタイトルプレビューと置き換えを実施します。この操作は、タイトル値トークンの外のすべてのソースバイトを保存し、別々のバイトアーティファクトを返します。プレビューは代替コースを共有し、元と結果のアイデンティティ、以前と提案されたタイトル、変更された指標を報告します。パッケージタイトルは、スコアと生産の消化器に影響を及ぼすインベンチャーを予測し、マニフェストドキュメントの説明者を表示し、レビューが不必要であるときにターゲット消化器を予測するための作家のメンバーの準備を共有します。両方のSDKはまた、プレビューと書き込みの間で保存されたZIP32サイズと出力制限チェックを共有しています。パッケージ編集の前に、パッケージおよび歴史を含む文書は、パッケージ編集の前に検討する必要があります。両方のSDKは、マニフェストのスコア消化を更新し、ZIP32に保存されたエミットを発行する未確認の最小 OSTFPタイトル交換を実施します。資産証明のバージョンは、オリジナルの地元の資産メンバービットと結合記述を保存します。両SDKは、現在の Production 0.7、Expression 1.0、Portable DSP 1.0 の同伴者に対して、未確認のタイトル再結合を実施しています。彼らはサポートされたスコアピン、宣言された表現またはDSP生産ピン、および影響を受けたマニフェスト消化器を更新しています。Opaque 拡張子、Expression レポート、DSP レンダー 代替品、Production Audio Model データは、レビューのみで残ります。

参考文は、その後、 `python tools/bootstrap_baseline.py`」すべての将来の 6.0 の変更は、実際のプロジェクト決定とサポートされたバージョンバージョンに追跡されなければなりません。この計画の存在は、新しい線形形式を定義するものではありません。

両方のSDKは、実質化されたCore MIDI Compの選択で未確認の固定トラックイベント検査を実施します。単一グループメンバーシップの現在のクリップオプションは実施され、無制限です。両方のSDKは、継続的なソース実行前に有効な著作権 CC、プログラム変更およびピッチベンドのための未確認の外部MIDI入力警告を報告し、論理的なバス検索と制限されたチャンネル解像度を保存しました。Entry-Tick コマンドキー診断は、非ターゲットコントロール変更、プログラム変更、ピッチベンドをカバーし、接続と未解決のルートが報告されています。両方のSDKは、解決した論理的なルートでサポートされた入力パラメーターごとに明確に書かれた最終値を示し、結びついた最終キーが解決されていない。SDKの両方とも、入国地点の銀行選択とプログラム変更協会の未確認を報告しています。完全装置状態が残ります。両方のSDKは、固定トラックのための未確認のCore MIDI Compマップパーティションとソース参照チェックを実施します。両方のSDKは、Core Take Group Section anchor 交差点とグループ・ローカル・アシクリック・マザーの参照をチェックします。固定トラックイベントパスは、Core Visit 選択参照を保存し、求められたプランまたは Visit 以外の過剰レベルを含みます。プロデュースオーディオ訪問検査は、同じ保存・超過のカップルとソース・インターバルチェックを共有し、グループ・ローカル・オーディオ・コンパ ID を認証します。Core MIDI and Production Audio Visit inspection share Section anchor and parent Take validation セクションアンカーと親が認証する。両方のSDKは、プロデュースオーディオコンパカバー、地域参照、および生産物質化の存在を検証します。両方のSDKは、Audio Compの移行合金、著名な候補者Tickカバー、ウィンドウオーバーラップ、および出力モードの互換性をチェックします。出力地域の場合、両方の SDK は、出力のすべての過剰が宣言された線形移行と保存された fade-out と fade-in の期間と一致することを確認します。SDK は、候補者と出力フェードの合計とフレームウィンドウを表示されたオーディオソースメタデータに対してチェックし、 rendered outputs を含む。両SDKは、単一の候補者任務を含む移行フリー地域モード出力のための収穫段階の接続を制限した。収穫報告書は、保存された利益とフィード・エンボループの平等を区別し、正確な合理的なフレームエンドポイントを明らかにし、地域のフィールドが表すことができない部分的なフィードを特定します。両方のSDKは、Audio Take の内部で候補者を超越し、Audio Take Group を 1 つの生産チャンネルで超越し、管理されていない地域がグループ範囲を越えることを確認します。SDK は、Core MIDI と Production Audio Visit インスペクションで保存されたライブ ポリシーと選択史の順序を有効化し、Audio Live Resolution が同じ有効性を共有します。Core Visit インスペクションは、グループアイデンティティ、オーナーのトラック ID、および固定再生外でも保存されたアクティブな選択をチェックします。オーディオプレイバックの記録は、Take Groupチャンネルの所有者を無効に報告し、行方不明のアクティブな診断を保持します。両方のSDKは、グループおよびコンパ IDのための限定されたCore Take Group Validatorを展示し、トラックを所有し、アクティブな選択を保存し、最終的な Visit オーバーリードを保存します。Core and Production Validators は、最終訪問とソース範囲のチェックを共有しています。独自のコア認証は、Clip Choiceの選択、候補者の参照、所有権紛争、および制限依存症の診断を報告します。独自の認証は、すべてのコア 5.4 ref タイプの現在の依存を解決します。非現在の依存症は、ライブ参照解像度を必要とせずに保存されます。Fixed Visit Inspection は、共有の Clip Choice 依存症が解決されていない場合にサポートされていない固定トラックに影響を及ぼす依存チェックと報告と同じを使用します。パッケージ Validator レポートは、メンバーパスと JSON Pointers で Production Audio 選択の問題を保存し、保存された Audio Visit override 参照とソース-selector 診断を含みます。コアおよびパッケージの確認器は、保存されたライブポリシー、歴史、セクションアンカーおよび親の診断に指標を追加します。両方の認定者はまた、グループと候補者間隔紛争、欠席または外部候補者、グループを交差する管理されていない材料を報告します。両方の認証者はまた、コンピュータマップの格差、スーパーラップ、グループ外の間隔、および不適切なソースまたは沈黙の参照を報告します。彼らは、物質化された出力の存在と地元の所有権、管理メンバーシップの再利用、保存旗、およびMIDI出力クリップを上回ることをチェックします。Core Validator は、ノートリンクの端点と複数のカップル、独立した出力ノートID、および適切な出力ゲートを明確な Comp 沈黙に対してチェックします。パッケージ Validator は、Audio Comp 移行ウィンドウ、材料化されたオーバーラップ、および Audio Visit インスペクションのフェードチェックを共有します。管理地域のフィードおよびソースウィンドウ診断は、個々の地域または宣言された資産フィールドを指します。パッケージの作物診断は、関連する生産地域を指し、制限された比較証拠を含みます。現実のデコードソースカバーおよび移行収穫関連性はまだ待っている。彼らはまた、各TakeまたはCompの内部でクリップをチェックし、固定トラックのグループをクリップし、管理されていないクリップがグループランキングを交差する。彼らはまた、Core MIDI Comp Note リンクをチェックし、非ゼロ確率のゲートを有効にし、明確な沈黙に対して。完全コンパ出力通信と外部MIDI状態の回復は、残留します。

M3 は、Lite 1.0.0 の論理値拡張が両 SDK で未確認で始まります。Core 5.4.0 タイムライン、ハーモニー、メロディー、および無時間の文字をピンクされたルールに基づいて発行します。両方のSDKはまた、UTF-8の入力を解読し、オリジナルのアーティファクトを保存し、ダブルキーを拒否し、有効なタイミングネットワークに数値回転を拒否します。Opt-in セリアリズムは、制限された Core バイトとソース/出力 アイデンティティを返します。厳格な独立した論理価値崩壊が実施され、無効化されます。厳格な独自のバイト変換は、保存されたソースバイト、制限出力、および両方のアイデンティティを返します。両方のSDKは、理由コードとソースJSONポインターで結びついた構造的発見を示しています。厳格な崩壊は現在、明確に特定されたウラッパーのみプロジェクトIDとリダンダータイトルを持つ限定スコアのみのOSTFPを受け入れる。成功した厳格なバイト変換は、実際のアーティファクトに結びついた実施レポートを発行することができます。制限された拒否レポートと明示的に許可された歌のメタデータプロジェクションは、許可され、未確認されています。総合予測のための完全な損失分析はまだ続きます。

厳格なバイテコラップ構造拒否は、発見された発見のみをカバーする拒否された実施報告書を含むことができます。失敗を破り、制限し、完全な損失の記録がこの道の外に残ります。

OSTFPの厳格な崩壊は現在、マニフェストとスコアの構造拒否の発見を一つの限定レポートで組み合わせ、それぞれの問題がそのソースドキュメントに割り当てられています。候補者の認証の失敗は、スコアの根に厳しい拒否を生み出す可能性があります。正確なソース・ローカル準備診断と損失変換はまだ待っている。

厳格な候補構造は、メーター、ペース、セクションタイミング、コードポジション/ラベル、ノートタイミング/ピッチ/スピードのソースフィールドを指摘しています。他の早期の失敗は、まだ親や根を指摘することができます。許可損失プロジェクションは、以下に明示的に記載されているメタデータに限定されています。

両SDKは、明示的に名付けられた独立した歌のサブタイトルと説明ラインと歌レベルの言語の順序のために、無制限の許可損失プロジェクションを実施します。それはすべての削除されたフィールドを記録し、残りの文書を正確に再拡張する必要があります。一般音楽とOSTFPの損失プロジェクションはまだ待っている。

小さなバイトの拡張と崩壊は、ペースを含む、丸いトリップのデシマルガードを共有します。シリアリゼーションは現在、UTF-8 Unicode を両方のバンドで発行し、バイト制限が暗号化された出力に適用されます。数値はまだ異なります。これらの修正は無効である。

共有Lite開発ベクターは、正確なエクスポートと合理的なタイミング、数値回転拒否、オフネットワークタイミング、複数の解読キー、ユニコード出力、および発行されたUTF-8バイトの長さとその下の1バイトの制限をカバーします。既存のSDKテスト入力ポイントは両方使用します。著者の期待は実現されていない。

Python CLI は、地元の独立した Lite 拡張と厳格な Core 崩壊、オプションの実装レポートファイル、および設定された入力/出力/イベントの制限を示しています。TypeScript SDK は図書館として利用できます。CLIは著作権と非編集。

共有された厳密なコラップス開発ベクターは、カノニカルLiteの生産、完成したレポートの実際のソースおよび生産アイデンティティ、ソースのみ拒否されたレポート、および64検索証拠キャップを記録しています。ピンクされたLiteプロファイルは、崩壊から拡大を区別します。これらのベクターは無効であり、独立したコアをカバーし、パッケージの包装と許可された欠陥はまだ共有ベクターが必要です。

共有開発のケースは、現在、最低限のSTFPアーカイブアイデンティティ、マニフェストとスコアの結論、明確なメタデータ欠陥と拒否をカバーし、未明の欠陥が要求される。TypeScript は、SDK に保存されている ZIP32 出力と Python 作家が標準図書館 ZIP 作家でその入力をカバーします。執行が待っている。

M4 は、Efficient Exchange 1.0.0 インベンチャーを無効にしており、両 SDK でリクエスト検査を行っています。リクエストの包装および支払い負荷を有効にし、オリジナルのバイトを保存し、リクエストを満たさない。Standalone BoundInventory 強制的および宣言されたメンバーのカバー検査は、認定および未確認です。オプションの地元メンバービートは、別々のマニフェストビジョン比較で宣言されたアイデンティティに対してチェックされます。結末点と鍵のユニークさは、マニフェストレベルでチェックされます。SDKは現在、地元のアイデンティティチェックされた文書に資源側の声明を検証し、関連する証拠を報告しています。完全な先住民依存認証および取引業務はまだ続いている。

許可された場合、M3 のローカル検証には、Lite 拡張および厳格な崩壊を共有するフィクションに対して独立してチェックし、成功/拒否レポートのアイデンティティと既存のファイルの保存のために Python CLI をチェックします。著作ベクターは方向幅の合意を確立しません。

Efficient Exchange インベンチャー 応答 コレクションは現在、両 SDK で検証されています。共有の著作ベクトルは、包装と解読バイト、地元の利用可能性と強制証拠、誤った読みやすい値の拒否をカバーします。執行が待っている。

両方のSDKは、明確なバイト範囲のための無制限のEfficient Exchange blobリクエストおよび回答検査を有しています。単一の全範囲のチュンクも全体の消化をチェックします。バッチの組み立ては、過剰な一貫性、完全なカバーおよび最終全体ブロブ消化をチェックします。継続的な転送状態と制限範囲のサービスが待っている。

効率的な交換ローカル範囲の応答の著作権が実施され、無制限です。共有著作のブロブベクターは、オーダーの外に、紛争の上に、欠陥、空っぽのブロブ、および完全な失敗を捕獲します。これらのベクターとSDKテスト入力ポイントの統合はまだ待っている。

共有ブロブの組み立て設定は、現在、SDKテスト入力ポイントの両方を供給しています。両方のSDKは、正確なパスと平らな指標の合成と選択可能な共通エンティティ参照を含む、関連するFragmentRequest合成も検証します。解散と依存性のカバーはまだ待っている。これらの道は無限です。

地元のフラグメント・パイロット構造は、現在、アイデンティティチェックされたスコアと同伴文書への明確な指標をサポートしています。ノード 24.19.0 は、選択、無視、不完全な依存性カバー、および負荷制限を含む 13 のソース実行時間テストを実施しました。タイプチェック、パッケージ検証、Python実行が待っている。

Fragment response envelope inspection and bounded Core Track/Section ID corroboration are authorized in both bondings. フラグメント反応封筒検査と結びついたコアトラック/セクションIDコロボレーションは、両方の結合で認定されています。ノード 24.19.0 ソースタイムテストは、有効な回答と複数の入力拒否を含む 13 件のケースを通過しました。受信者は、返品された値を正確な地元文書と報告書の入力証明書と比較することができます。ローカル生産は、サポートされたコアリソースセレクターの直接関連資産依存をリストします。移行依存症の閉鎖は未定です。

両SDKは、明確に変わらない地元の入力から独立したエフェシティブな交換 BlobRecipe 再構築を実施します。TypeScript ソースの実行は、成功した再構築と欠けている、不適合または過剰な入力をカバーしました。強制提案包装およびバイト強制検査が実施され、サンプルアイデンティティを含み、配達時にレシピ出力メンバーシップの結果を含む。ドキュメントおよび資産説明形状、指標合成および変更メンバー会計が検証されます。提供された正確な文書は、価値レベルの指標スコープに対してチェックされ、マニフェストの強制的な変更は、宣言された変更に割り当てられるためにチェックされます。ネイティブな結びつきセマンティクスとステージングはまだ待っている。

地元の提案資源プレフライトは現在、既存のOSTFPリーダーを通じて完全な先住民の両方のセットを検査し、宣言された資源関連性と正確なマニフェスト平等を含みます。行方不明のアイデンティティや地元のチェックが通過したことを報告しています。ホストの準備状態、持続可能な記録保留、レシピによるステージング、原子のコミットメントはまだ待っている。

地元の提案のプレフライトは現在、呼び出しが提供する完全なコピーソースと文字から欠けている結果のブロブを再構築しています。コピーアイデンティティが欠けていることを報告し、総合的な再建ビット予算を実施しています。ホスト受け入れ、持続可能な保留および原子アプリケーションはまだ待っている。

Efficient Exchange には、両 SDK に in-memory per-caller/service トランザクションストアがあります。無力保存、地元のプレフライトリフレッシュ、明確なホスト受け入れ、ターミナルレコード保存をサポートします。Wire statusRequest/discard parsing と ProposalStatus シリアリズムが実施されます。ステータス受信は現在、モノトニックなアップデートと紛争の転送を確認しています。名スペース関連チェックポイントの輸出と有効な回復が実施されます。ホスト管理の持続可能な書き込み、ローラーバック保護および原子アプリケーションはまだ待っている。

両方のSDKには、内蔵音楽スナップショットの新鮮さ、明確な同期ホスト承認、ターミナル適用状態、および無力な受信を含むメモリエフェシティブ交換参照コミットホストがあります。制限されたコミットリクエストと関連するコミットリクエスト検査とセリアリゼーションが実施されます。共同チェックポイント輸出/復元および明示的に未知の収入回復が実施されます。SQLite アダプターは、条件的な原子チェックポイントの置き換えと不確実な認識の和解を提供します。ホスト統合は信頼できるチェックポイントから公開され、そのストレージを保護しなければなりません; 持続可能なアプリケーション統合はまだ待っている。

### Generation Exchange 1.1 の成果物照合

両SDKは固定5.4.0の要求・候補の ProjectArtifact 記述子と完全ZIPの一致を検査し、既存のOSTFP読み取りへ渡す。要求メンバーのバイト照合を個別に実行できる。Nodeの固定例で確認済み。Python実行、Submit全体、候補文書と依存関係の完全性、ジョブ遷移、採用は未確認または未実装。

固定5.4.0 Submitについて、両SDKでBase64、バイト識別子、インライン値、選択済みメンバーの照合を実装した。Nodeで固定例を確認済み。格納パスの自動選択、要求全体の意味検証、候補との関連付けは残る。

固定5.4.0の候補通知の要求・ジョブ照合、結果コンパニオンと基準・出力の直接リソース解決を両SDKで実装した。推移依存、状態遷移、採用は残る。

固定5.4.0 Candidateの内包OSTFPについて、両SDKでScore・Productionの識別子と既知の直接参照を確認する。固定例12の基準・出力の組をNodeで検証した。出力選択、音楽状態の同一性と依存関係全体の検証は残る。

両SDKで固定5.4.0の候補出力を要求IDに照合し、出力コンテキストのJSON Pointerを解決する。エンティティ、時間範囲、カバレッジ、音楽状態の同一性は引き続き対応対象。

アクティブなコンテキストと候補ZIPの主要音楽文書・直接バインディングの同一性を両SDKで比較する。Submitの同等検査、推移依存全体と出力カバレッジは残る。

両SDKでSubmitのコンパニオンに対する保存要求、選択CapabilityとOffer、基準コンテキストの解決を追加した。完全なCapability適合性と推移依存は残る。

完全カバレッジ宣言のうち、プロジェクト全体または完全一致する純粋なJSON Pointer集合を両SDKで照合する。EntityRef、時間範囲、部分集合と包含照合は未対応。

候補選択のownerなしCore Track・Section参照を両SDKで解決する。追加エンティティ型、owner付き参照、時間範囲は残る。

候補のsource-ticksとorderedFiniteのperformance-ticksについて正の区間を両SDKで検査する。復号フレーム、点、実際の音声は未対応。

source-framesのうち、両SDKでバインド済み整数PCM WAVのフレーム境界を検査する。圧縮音源その他の形式、点の扱いは残る。

基準コンテキストのinsert・continue書き込み対象についてsource/performance tick点を両SDKで照合する。フレーム点と適用時の編集範囲の検証は残る。

候補のCoreおよびProduction EntityRefの対応表を両SDKに追加した。Model、Notation、Audioの参照型と網羅的実行確認は残る。

候補選択のModel・Notation・AudioのEntityRef対応表を両SDKに追加した。推移依存の検査と網羅的な実行確認は残る。

両SDKでinsert・continueの整数PCM WAVフレーム点を照合する。その他の音声形式、適用時の編集範囲検証、EntityRefの推移依存は残る。

要求の条件入力・再現性指定と候補の出力・評価・編集可能性の明示リソースを両SDKで照合する。継続条件など残りの直接参照と推移依存は対応中。

制約・継続状態・選択エンジンの明示リソースを両SDKで照合する。Model・Notation・Audioエンティティからの推移依存は残る。

Audio Modelの選択ルートから主要な直接フィールドをたどる推移依存検査を両SDKに追加した。入れ子フィールド、操作、Model・Notationへの横断は残る。

Audio ModelのEdit Plan操作と主要な入れ子参照の推移依存を両SDKで照合する。Model・Notationの横断、Audioの残りの証拠検査は対応中。

ModelとNotationの主要参照を両SDKで推移照合する。残りの入れ子参照とAudio横断は未完了。

両SDKでNotationの入れ子アンカー・楽器・和声・Performance Plan参照を追加した。Audio横断は対応中。

Audio Objectの型付き参照とModel・Notationを起点とする後続依存を両SDKで照合する。Scoreから再びAudioへ至る推移経路とダイジェスト証拠は残る。

Audio Modelの素材・設定・Render入力・Scoreピンを両SDKで照合する。 固定5.4で保存済みRenderの再発行条件が未指定の場合、Windowsで両SDKと両Converterがレビュー対象のProduction文書を完全バイトで取り出せることを確認した。抽出は上限に従い、Converterは既存の出力先を保護する。完全バイトの抽出と上書き拒否はUbuntu・macOSの隔離配布CI 46258573400でも通過した。同じZIPのレビュー対象外Scoreを指定した場合に出力を作らず拒否する追加対照はWindowsで確認済み。保存Renderの再発行を指定しても未知のProduction拡張が残ると移行計画は保留となる。この対照はUbuntu・macOSの隔離配布CI 46258978642で通過した。保留時の書き出しが計画と同じJSON診断を返すこと、出力先が存在しない場合は新規作成せず、既に存在する場合は内容を保持することをWindowsの両Converterで確認した。

Windowsでは、草案・候補両方のOSTFPで、組み込みSTFT窓と素材IDの併記、およびready編集プランと未解決IDの併記を `SDK.INVALID_MANIFEST` とすることを両SDKで確認した。異常宣言の対照はUbuntu・macOSの隔離配布CI 46257331232でも成功した。Windowsでは正常な候補OSTFPを両SDKで読み込み、原本ZIPと明示束縛されたマスク素材が完全バイトで一致することを確認した。素材窓の明示束縛と係数長の検査はUbuntu・macOSの隔離配布CI 46258004416で通過した。保存Renderの窓入力欠落・SHA-256不一致を拒否する後続の対照はWindowsの両SDKで確認した。 CI 46267371324のUbuntu・macOS隔離配布ではAudio ModelのCLIが5.4と6.0候補を自動判別し、草案Manifestを拒否した。短いSTFT窓による診断とRenderの検査保留も隔離npm・wheelで確認した。 プロファイル横断の依存関係と、音響処理後の再構成の実測は残る。

ネイティブ試作の読取経路では解析区間、仮説選択、推定Object、操作なしのready計画、pre-channel replacement Renderの参照を両SDKで検査する。TypeScriptで解析・計画の受理と古いScoreピンの拒否を確認済み。完全なRender受理とPythonでの動作は未検証。

後続のTypeScript検証で、WAVとProductionリージョンを持つ保存Renderの受理、出力バイトの復元、入力や設定のpin欠落と古い設定SHA-256の拒否を確認した。設定素材の束縛と `dataInputs` の検査は両SDKに実装済みで、Pythonは未実行。

解析プロキシは両SDKで素材、フレーム座標、行列寸法、保存Renderの入力pinを検査する。TypeScriptで読取経路を確認済み。Pythonと音声信号の変換結果は未検証。

非破壊編集計画のgain、pitch-shift、formant-shift、reverse、time-warp、replaceについて両SDKで宣言を検査する。gain・time-warp・replaceの読取経路をTypeScriptで確認した。Python、処理結果、再生は未検証。

曲線とSTFTマスクに対応する編集操作の単位、座標、素材束縛を両SDKで検査する。TypeScriptでpitch-curveとspectral-maskの読取経路を確認した。Pythonと処理結果は未検証。

音源分解の構成波形、選択チャンネル行列、残差、再構成証拠と非線形処理素材の束縛を両SDKで検査する。TypeScriptで読取経路を確認した。PythonとPCMによる再構成は未検証。

エンジン操作、能力要件、プロセッサの自己申告、設定とパラメーター素材のpinを両SDKで検査する。TypeScriptで読取経路を確認した。Python、エンジン実行、代替再生は未検証。

opaque素材、未解決計画、置換Renderの保存選択を両SDKで検査する。TypeScriptで原バイトの保持、同時選択の拒否、ミュートされた未解決Renderの保持を確認した。Python、Visit別の再生とdeltaは未検証。

deltaの元・出力リージョンの一対一対応、宣言グリッドと保存選択を両SDKで検査する。指定した通常位置およびVisit位置でのdelta検査をTypeScriptで確認した。Python、VisitのComp切替を含む全域と信号の加算は未検証。

保存RenderのないAudio Modelの自動移行を両SDKに追加した。TypeScriptで分解と素材の移行、元OSTFPの完全バイト保持、VisitのComp切替による置換競合の拒否を確認した。Pythonと、保存Renderの新しいScoreに対する再発行は未検証。

明示指定による保存Renderの再発行を両SDKに追加した。TypeScriptで新ID、Score pin、履歴への参照と素材の保持を確認した。Pythonと、持ち込まれた履歴参照の独立した認証は未検証。

後続の両SDKで、呼び出し側が指定した上限付きの履歴、移行時のScore・Production、素材束縛を照合できる。TypeScriptで照合成功と改変の拒否を確認した。Pythonと言語間の照合は未検証。

保存Render移行の一括Validatorを両SDKに追加した。TypeScriptで履歴・Production・Manifest素材束縛の診断位置を確認した。Pythonは未実行。

ネイティブAudio Modelの読取検査を両SDKのValidatorから利用できる。素材、範囲と保存Renderの最初のエラーにProductionのパスとJSON Pointerを返す。TypeScriptで診断位置を確認した。Pythonは未実行。

後続の実装で両SDKのValidatorが独立したプロキシ、分解、編集操作の診断をまとめて報告する。依存を検証できない保存Renderは検査対象から外す。TypeScriptで複数の診断とワープアンカー位置を確認済み。Pythonは未実行。

両SDKの試作Validatorは無効なソース、解析、Object、Representationと計画をID単位で追跡し、独立した保存Renderの検査を継続する。TypeScriptで複数の枝と通常の読取を確認した。Pythonは未実行。

保留RenderのID・文書パス・JSON Pointerと、最初に影響を与えた診断を両SDKのValidator結果に含める。TypeScriptで親ソース欠落、循環、無効ソース・Object・Representationからの伝播を確認した。Pythonは未実行。

Audio Model Objectの型付き関連と親・置換系譜を両SDKで検査する。TypeScriptで操作の所有計画、混在循環、欠落した祖先、5.4からの保持移行を確認した。Pythonは未実行。

解析と編集計画の置換系譜も両SDKで検査する。TypeScriptで循環、前任欠落、保留Renderの原因位置、正常な系譜の保持移行を確認した。Pythonは未実行。

保存RenderのないAudio Model付き試作OSTFPのScoreタイトル・副題を両SDKで編集できる。TypeScriptで参照更新、素材と履歴の保持、保存Render付きの場合のManifest題名編集を確認した。Pythonは未実行。

明示指定で保存Renderの再発行と編集前の試作OSTFPの履歴保持を行い、履歴を別の上限で開くAPIを両SDKに追加した。TypeScriptで新旧のScore pinとバイト保持を確認した。Pythonと再発行証拠の独立した照合は未実施。

後続の両SDKでScoreメタデータ編集に伴うRender再発行証拠を個別・一括で照合できる。TypeScriptで一段階の照合と改変の診断を確認した。Pythonと複数段階の自動照合は未実施。

複数段階のRender証拠を、段数と累積バイト量の上限付きで照合するAPIを両SDKに追加した。TypeScriptで2回の編集と5.4移行の連鎖、各上限、途中の改変診断を確認した。Pythonは未実行。

両SDKでScore側からAudioへ戻る型付き参照もたどる。依存の検査結果と必須出力のValidator診断への接続は次工程。

両SDKで照合済み候補の必須出力・依存・素材・コンテキスト診断を出す。状態通番、キャンセル、採用は残る。

両SDKでSubmissionと直近Job Stateの相関と遷移を照合する。候補通知との照合、過去履歴、ポーリングとキャンセルは残る。

両SDKで保持Job Stateと候補公開を照合する。過去順序の保存、ポーリングとキャンセルの応答照合は残る。

両SDKでStatus RequestとJob State応答、直近の同一フェーズの進捗を照合する。キャンセルと過去履歴は残る。

両SDKでキャンセル肯定・終端済み・拒否の応答を照合する。過去のスナップショットとの競合追跡は残る。

保持したGeneration Exchange履歴と候補公開の照合を両SDKに追加した。Capability交渉、診断メッセージ、クライアント統合は残る。

両SDKでGeneration ExchangeのCapability問い合わせ・応答とOfferの基本条件を照合する。必須機能の網羅チェックと診断クライアント統合は残る。

両SDKでGeneration Exchangeの診断通知と履歴をローカルで照合する。Offerの必須機能検査とクライアントの保存連携は対応中。

選択Offerの条件入力・出力・編集・制約の宣言を両SDKで照合する。素材宣言の閉包、言語、長さ、個別機能の評価は残る。

両SDKで広告の設定・環境素材と凍結Submitの宣言・バインディングを照合する。言語と時間上限、機能別適合性は対応中。

両SDKでOfferの言語、一定テンポと整数上限の時間照合、カスタム制約の証拠不足を扱う。可変テンポなどの時間照合は残る。

Offerの可変テンポ区間を両SDKで照合する。有限Visitとフレームの上限は残る。

両SDKで有限Visitとバインド済み整数PCM WAVの単一範囲をOffer上限に照合する。診断の適合表への接続と共通検証例は次工程。

固定例10–13のDiscovery、Submit、候補、履歴、診断、キャンセル競合について、両SDKの回帰テストを追加した。Nodeのソース実行で確認済み。Python実行、TypeScript正式ビルド、提供側永続化は残る。

両SDKで提供側のローカルSubmit冪等性を実装した。永続化されたジョブ状態、候補公開、失効と状態喪失は残る。

両SDKで提供側冪等性台帳のチェックポイントと失効・状態喪失マーカーを扱う。ジョブスナップショットと候補バイトの原子的な共同保存は残る。

提供側の台帳・スナップショット・候補ZIPの共同保存を両SDKに追加した。NodeでSQLite再オープンを確認済み。前回版との遷移制約とPython実行は残る。

共同チェックポイントの前回版との遷移検査を両SDKに追加した。原子的更新と提出・公開応答の提供側連携は残る。

Generation Exchange 1.1の提供側はSubmitの確定保存と再送応答を実装した。Candidate・Job Stateの共同公開、provider側のStatus Request・Cancel処理、実トランスポートと相互運用、TypeScript型検査・Python実行が残る。

提供側の候補通知・結果ZIP・Job Stateの共同公開を両SDKに追加した。提供側の状態照会・キャンセルと実トランスポートは残る。

両SDKの提供側で状態照会と永続キャンセル受付が利用できる。ワーカーの明示的状態遷移、実トランスポート、相互運用は残る。

提供側ワーカーの開始・進捗・終端コミットを両SDKに追加した。NodeのSQLite実行を確認済み。Python・型検査・実トランスポートの相互運用は残る。

Generation Exchangeの操作別監査は `spec/6.0/CONFORMANCE_AND_VERSIONING.md` を参照。Status Replyで返信IDを省略した場合の束縛強度を記録する。M5の移行前検査は次工程。

M5のOSTFP移行前検査を両SDKに追加した。固定5.4.0の現行パッケージと作成した旧版宣言をNodeで確認済み。単体Coreと正式移行は残る。

両SDKの移行前検査を単体Coreに拡張し、旧版Core・OSTFPと依存欠落の回帰例を追加した。移行先のネイティブ形式は策定中。

M5のネイティブ移行契約案と履歴部分スキーマを作成した。試作識別子の一覧は `registry/native-migration-draft-1.json` を参照。両SDKで素材宣言のない単体Coreと、対象範囲のProduction・Expression・DSPを持つパッケージを変換する。DSP固定例の作例文書と保存済み音声の関連付け、Expression固定例の証拠素材を参照しない作例レポートを保持する。他のレンダーの証拠、拡張・実装レポート、他のコンパニオン、Pythonの実行確認は残っている。

両SDKで履歴内の5.4パッケージを独立した上限で開き、Generative MusicとReproducibilityの宣言を取得する。外部束縛の作成・照合と、Manifestの射影に束縛された生成コンテキストおよび未確定の再現性主張のパッケージ内格納を扱う。旧証拠のアクティブ移行、候補・観測のパッケージ内格納は未実装。

試作ManifestまたはScoreの題名変更では、新規IDの明示による生成・再現性文書の再発行に対応する。Score編集では対象範囲のProduction・Expression・DSPを再束縛する。旧ZIPと旧文書を返し、対象外メンバーを完全バイト保持する。アクティブなセッションや証拠を含むコンパニオンを持つScoreの編集には別の契約を要する。

ローカルの試作スキーマを `tools/build_native_draft_schemas.mjs` で組み立てる。継承構造とSDKの操作範囲の差は `spec/6.0/DRAFT_SCHEMA_BUNDLE.md` に記録した。SDKの読み込みには外部Schema検証器を組み込んでいない。

固定例03〜05の移行出力を生成スキーマに照合する独立スクリプトを追加した。現環境ではAjvを取得できず、Draft 2020-12の全面検証は未実施。文書の版と限定されたプロファイル条件はNode.js上で照合した。

両SDKで検証済み外部コンテキストに対する試作生成要求を作成・検証する。結果文書の識別子と単純なNote差分、Manifestの変更、コンパニオンpinの再計算、残るメンバーの同一性を検査する。検査済み候補をローカルの条件付きストアで採用し、採用IDによる再送照合を行う。レポート・レンダーの有効性再確認、Pythonの実行確認は未実装または未検証。

`examples/sdk/draft-adoption.md` に言語間の採用再送サンプルがある。Node.jsで作成と再送を確認した。Pythonから同じSQLiteを開く相互運用確認は未実施。

両SDKでDistributed Sessionの準備済みスナップショットの作成・検証とドラフトパッケージへの格納を行う。有限計画の全VisitのIDとソース範囲、開始位置と計画順の切替、同一時計とUTC時刻の順序、認証済みIDでの開始・停止を検査する。候補への再束縛はVisitごとの全区間を比較する。Visit開始位置と演奏長を保った後続区間だけの移動は拒否することを、CI 46247998990のUbuntu・macOS候補ジョブで両SDKについて確認した。認証自体、ネットワーク転送、時計同期、イベントのパッケージ内格納は未実装。

OSTFP 5.4 Audio Model Validator は、両方の SDK で実装されます。TypeScript ソース スイートは、レンダー ピンとスコット 診断を実施します。Pythonの実行時間検証、全Visit Fallback 認証および音響検証はまだ待っている。

両SDKは、セグメントおよび参加地域の境界線で最終的なプロジェクト Visit Audio Model 選択チェックを実施します。参加地域のステップムートポイントは、選択チェックでサポートされます。音響認証とPythonの実行時間検証はまだ待っている。

両方のSDKのレポートは、RenderとEdit Planのアイデンティティ、ソースTick、半開いたVisitの間隔との訪問選択の紛争を保存しました。TypeScript はまた、 Visit override によって選択された未解決のプランを実行します。検証範囲は選択を保存しています。

Standalone プロジェクト Core to Baseline 5.4 プロジェクションは、前進移行によって再生可能な入力の両方の SDK で実施されます。両SDKは、生産、表現、携帯DSPおよび著作権DSP補足のための現在の制限プロジェクトSTFPプロジェクションを実施しています。適切に保存されたオーディオモデルレンダーは、ベースラインピンで再発行できます。独立して選択されたレンダープロジェクション検証は、正確なZIPの設計を使用し、結果のベースラインメンバーのアイデンティティを比較します。バッチ診断は、提供されたプロジェクトZIPのための単一の再生を共有します。プロジェクトセッションと証拠プロジェクションと完全なプロフィールコンフォーマンスは不完全です。

共有計画のチェックは、選択的、必要、未知および誤った補足申告に両方のSDKを実施します。既知のオプション例は、移住とプロジェクションの両方を通じてバイテ同一である。残りの3つのケースは、元のソースを保有し、パス・スケープの移住ブロッカーを返します。

両方のSDKは、プロジェクトセッションの準備、固定 0.7 イベントポジション、Generation Exchange Performance Tick ランキングのために、各言語内で 1 つの通常のチェックを使用します。このカバー関心事項は、最終訪問通路および範囲解析を注文しました。ソース条項および残りの時計変換作業は、D6-104の下でマップされます。 `spec/6.0/DECISIONS.md`.

10進数で時間を比較するAPIは、OSTF 5.4.0、6.0.0-draft.1、候補6.0.0の有限なVisitを1回扱えます。タイムラインの長さを明示した候補ScoreではSource Tickの選択範囲も使えます。どちらもScoreとOfferの原本バイト列を使います。Source Tickと逆向きのVisitの例で、異なる時計、厳密な一致、丸めると同じbinary64値になる小さな十進値、テンポ変化、128区間の境界を確認します。複数Visitをまたぐ比較は対象外です。

両SDKは、プロジェクト生成、再生性、配布セッションのパートナーのための独立したベースラインプロジェクションブロッカーを報告します。アーカイブ抽出は、ブロックされたメンバーと両SDKのZIPアイデンティティを保存します。遺産の再発はまだ続いています。

両方のSDKの著者は、スタンダル・ディストリビューション 0.7 は、明確な参加者ロスターとプロジェクトされたスコアピンで準備されたスナップショットを撮影しました。ベースラインパッケージプロジェクションの間、明確に準備されたセッションの再解散が実施されます。両方のSDKは、供給されたソースZIPとロスターに対して準備されたセッションプロジェクションを確認します。活発なライフサイクルプロジェクションが続きます。

両方のSDKの著者は、再生可能性 1.0 リソースのみの外部レポートを再生し、ベースラインプロジェクションを確認した後です。Standalone Active Generation 1.1 コンテキスト作家は、閉鎖された音楽スナップショットサブセットのために実施されます。両方のSDKは、別々の結びついたスナップショットを搭載した新しい世代1.1のコンテキストを追加することをサポートしています。2つのSDKは、既存の同僚の積極的な文脈を独立して確認します。訴訟の再解除はまだ続く。

両方のSDKは、ベースラインプロジェクションの間にプロジェクト生成および再生可能性メンバーのオプトインアーカイブをサポートします。外部プロジェクション出身は同じオプションをサポートします。保存されたプロジェクトの証拠は、そのオリジナルの主題に結びついている。

明確な証拠アーカイブは、プロジェクション、レンダーおよび準備セッション検証、外部出身認定を通じてサポートされています。TypeScript ソース スイートは、検証されたプロジェクトされた音楽のスナップショットから新しいベースライン ジェネレーション コンテキストを再開することをカバーしています。

生成されたプロジェクト・マニフェスト・スケジュールは、サポートされた結合の種類、シングルトンアクティブな役割、および関連する所有者の存在を確保します。SDKの読者は、正確なドキュメントパスとリソースリンクを実行し続ける。これらの追加拒否例のための独立したAJVチェックは著作ですが、現在の環境では実行されません。

プロジェクトパッケージ証拠の対象スケジュールは、生成されたマニフェストを参照し、パッケージ証拠の説明者を排除します。読者は、実際に計画されたマニフェストと比較します。TypeScript ソーステストは、再度の証拠を実施し、非ゼロ準備された修正の拒否を行いました。

プロジェクトマニフェスト、歴史、セッションおよび証拠スケジュールは、正確なアイデンティティ制限を共有します。作成されたプロジェクトパスは、読者がユニコードの標準化とアーカイブメンバーシップを実施する間に、論文制限を実施します。TypeScript は ID 長さの限界を実行します。

外部証拠の設計および世代要求/出力スケジュールは、アーティファクト結合構造を共有します。リクエストテキストは、読者とスケジュールの両方で隔離されたスローガットを排除します。AJVチェックに書かれたスケジュールの証人が含まれています。

TypeScript と Python は、Generation が要求する範囲と結果の新鮮さベクターを共有します。TypeScript 実行が終了しました。Pythonの実行が続く。

共有世代の固定は、ノートの限界容器と正確な生産スコア再結合を実行します。それには、自己一貫したピンで置き換えられた資産が含まれ、これがまだノートのみのパッケージ範囲外にあることを確認します。TypeScript はこれらのケースを実行しました。Python は未定です。

両SDKは、提案されたスコアからスコアされた候補者パッケージを実施し、候補者のZIP、出力コンテキスト、結果およびパッケージ範囲検証を返します。TypeScript は、依存生産、表現および DSP ピンをカバーします。Pythonの実行時間カバーはまだ続きます。

TypeScript は、SDK の著名な候補者の採用を SQLite を通じて確認し、容量の高い受信再生とステールベースの拒否を行います。候補者の著作権報告は依存証拠をサポートしなかったし、再審を提出した。Python の採用テストは、著作され、実行されていません。

準備されたセッション再接続は、両SDKのスパックされたノートアップデート中にサポートされます。TypeScript は、新しい Score ピンを確認し、変更された権限を拒否し、Python の実行時間のカバーが待っている。

ノート候補の著作権は、両SDKにおける組み込まれたプロジェクト「世代と再生性証拠」の明確な再編を支持します。TypeScript は、役割と独立した候補者検証の両方をテストします。Pythonの実行が続く。

両SDKは、提案されたスコアの保存されたレンダー依存を検証し、影響を受けたレンダーと以前の出力アイデンティティを報告します。候補者著作権者は、未支援のレンダー代替を拒否します。TypeScript は、プレフライトと拒否をテストし、Python は未確認です。

両SDKは、独立して供給された代替レンダーの結びつきを確認します。両方のSDKは、単一の代替パッケージのサブセットを、生成結果と他のメンバーの正確な保留で確認します。正確な表現とポータブル DSP ピンアップデートは、代替パッケージの検証にサポートされています。確認された単一レンダー代替の明確な採用は、既存の条件チェックポイント契約を使用します。レポート再開、Pythonの実行時間検証および音響チェックはまだ待っている。

リポジトリのノード24ソースランナーは、TypeScriptテストファイルの両方を実行します。コピーラー、宣言、Python、またはスケジュールの合致を確立しない。現在のリリース・レディニティ・オーディションを docs/RELEASE_POLICY.ja.md でご覧ください。

共有インタップベクターは固定移行ファイルと完全な単一レンダー交換採用取引をピンします。TypeScript は Node 24 の下でベクターを実行し、Python は同じバイトを消費しますが、無制限です。

共有インタップテストはまた、ベースラインの逆プロジェクション、固定資産バイト、保存されたレンダーリリース再生をカバーしています。TypeScript はこれらのケースを Node 24 の下で通過しました。Python クロスタイムの確認はまだ待っている。

### Efficient Exchange の再開ケース

[共通ベクトル](../../../../sdk/fixtures/efficient-blob-cases.json) の resume-with-retained-pieces は、検査済みの範囲を保持したまま不足分を追加する経路を扱う。Node 24.19.0 の TypeScript ソーステストで確認した。Python 側にも同じ入力・期待値を組み込んだが、Python ランタイムは利用できず未実行。ストレージをまたぐ再開は未検証。

両SDKに保存済み要求・応答の再検査APIを追加した。TypeScriptでは応答の取り違えの拒否と全体ハッシュの照合を確認した。Pythonは実装済みで実行確認が残る。

固定例04とその検証用派生例で、TypeScriptの要レビュー文書検出、タイトル編集後のScore・Production・DSP・Manifestのダイジェスト連鎖、ZIP長の予測、素材バイト保持を確認した。Pythonにも同じ検証を追加し、実行確認を残す。

固定例04をもとにした同一素材の文書間共有、重複束縛、不整合な素材のテストを両SDKに追加した。TypeScriptのソース実行で確認し、Pythonの実行確認を残す。

Core 5.4 資源行の構造Validatorを両SDKに追加した。TypeScriptで未宣言項目、ポインターのエスケープ、必須項目、元バイト保持を確認した。Python実行とOSTFPメンバーパスを含む集約が残る。

OSTFPからScore資源行の構造診断を取得するAPIを両SDKに追加した。TypeScriptでネストしたScoreメンバーの場所と、ZIP・Scoreの完全バイト保持を確認した。Pythonは実行確認が残る。

OSTFPの資源構造診断の対象にPortable DSP 1.0.0を追加した。TypeScriptでは固定例04とその派生例を実行済み。Python検証と他の同伴文書の対応は残る。

OSTFP資源行の構造診断にMusical Expression 1.0.0を追加した。固定例03と派生例によるTypeScriptの検証を実行済みで、Pythonの実行確認が残る。

固定例09と10に基づくReproducibilityおよびGenerative Musicの資源診断をTypeScriptで確認した。Python実行および入れ子の構造診断が残る。

固定例09・10の派生例で、decodedAudio と extensions の入れ子の診断、ポインターのエスケープ、元ZIP保持をTypeScriptで確認した。Pythonの実行確認が残る。

固定例04の派生例でProduction素材行の用途条件と余分なフィールドをTypeScriptで確認した。Pythonは並行実装とテスト定義を追加し、実行確認を残す。

Manifestの素材・束縛の専用構造診断を両SDKに追加した。TypeScriptで複数違反の集約と元ZIP・Manifestの完全バイト保持を確認した。Pythonの実行確認が残る。

Manifestのルート、Score、同伴文書の基本構造およびScore版に応じたSessionの照合を追加した。TypeScriptでは混在する構造所見の集約を確認済み。Pythonの実行確認が残る。

Manifest構造診断で同伴文書の条件と必要な文書がない束縛を報告する。TypeScriptでGeneration版違いと重複、DSPの同伴文書欠落を確認した。Python実行は未実施。

固定5.4.0 OSTFPの段階別Validatorを両SDKに公開した。TypeScriptで全4段階の診断経路を確認し、Python実行を残す。

両SDKのCLIで固定5.4.0 OSTFPの段階別検査を利用できる。NodeソースCLIの正常出力、ZIP診断、入力エラー、引数を確認済み。Python CLIと配布物経由の動作は未検証。

両SDKのValidator CLIに単体Core 5.4.0の資源構造・Song参照モードを追加した。固定例02と派生例に対するNodeソースCLIは実行済み。Python CLIと配布物は未検証。

Core Take Group検査をCLIおよびOSTFP Validatorに接続した。TypeScriptでネストしたScoreの未解決トラックを確認済み。Pythonおよび固定版の型付き参照の追加診断は残る。

固定5.4.0のInterchange資源参照を単体Core API・CLIとOSTFP Validatorに接続した。TypeScriptで宣言の確認、実バイトの束縛と不足時の拒否を実行済み。Pythonと型付き変換先の検証は残る。

TypeScriptで元資料省略時の断片保持、束縛欠落、Interchange宣言ハッシュの不一致を確認した。Pythonの実行確認は残る。

Interchangeのmapped・estimatedの変換先の型と所有スコープをTypeScriptで検証した。単体CoreでProduction文脈が必要な参照を延期し、OSTFPでは解決できない場合にエラーを返す。Python実行が残る。

両SDKのInterchangeロケータ検査を追加した。TypeScriptでbyteRangeの境界とstale保持を検証した。Python実行は未検証。

両SDKのInterchange変換記録に特徴範囲と損失・出力資源の診断を追加した。TypeScriptで欠落および不一致を検証し、Pythonの実行確認を残す。

固定版InterchangeのSource IDを指定した原本抽出を両SDKに追加した。TypeScriptで正確なバイト・識別子と欠落Source、mapped・omittedの参照診断差を確認した。Python実行は残る。

Converter CLIに保持原本出力を追加した。NodeのソースCLIで完全バイトと出力先の非上書きを確認した。Pythonとパッケージ同梱コマンドの実行は残る。

インストール済み成果物のスモーク検証を追加した。Nodeの実験的トランスパイル経由のnpm tgzをローカルに導入し、Validator・Converterと出力競合を確認した。正式TypeScriptビルドとPython wheelは未検証。

固定例02の単体Core往復と、例09・10・12の証拠再発行の診断・抽出を共通検証に追加した。TypeScriptは実行済みでPythonは未検証。

Generation・Reproducibilityの証拠抽出に資源束縛を追加し、固定例09・10・12で素材の完全バイトをTypeScriptから確認した。Python実行と再発行の手順が残る。

固定例10・12のGeneration Context再発行準備を両SDKに実装した。TypeScriptで元スナップショットと独立上限を照合した。Python実行と新規文脈の作成は残る。

固定例10・12の要求、候補、Context間の対応とスナップショット診断の伝播をTypeScriptで実行確認した。Python実行と新規Contextの作成は残る。

履歴Generation Contextから別IDの外部試作Contextを作成する操作を追加した。TypeScriptでは固定例12からの作成・検証、履歴ZIPのバイト一致、ID再利用拒否を確認した。Python実行が残る。

固定例12で新規文脈と過去の候補を結ぶSDKの来歴検査をTypeScriptから実行した。Python実行は未検証。

移行済みContextを基準とした新規要求について、TypeScriptで固定例12の来歴、Context識別子、新規指示、履歴要求IDの拒否を実行確認した。Python実行が残る。

固定例12の移行済み要求を使った候補作成はExpression報告の再発行を必要とする。TypeScriptで構造化エラーと採用ストアの無変更を確認した。Python実行と報告再発行は残る。

固定例12の候補を、移行元ZIPのExpression報告を保持したままTypeScriptで作成・採用した。Python実行と履歴不一致の追加試験は残る。

固定例12の派生例で履歴報告欠落と改変の拒否を確認した。履歴化した第一候補を採用した後、次の候補でも元ZIPを完全バイトで保持する。TypeScriptのソース経路を実行済み。Python検証は残る。

固定例09のReproducibility履歴化と新規unknown証拠をTypeScriptで検証した。Pythonと共有素材の追加ケースは残る。

固定例09と共有素材を持つ派生例からの元ZIP復元をTypeScriptで実行した。PythonおよびConverter CLI経由の実行は残る。

両SDKのConverterに restore-source を追加した。実験的トランスパイルを使ったインストール済みnpmパッケージで元ZIP復元と非上書きを確認した。正式ビルドとPythonは未検証。

固定例09の計画・明示履歴化・復元をNodeソースCLIで確認した。npmのインストール済み経路では通常移行、既定拒否、復元を確認した。正式ビルドとPythonは未検証。

固定例05のAudio Model派生例で、NodeソースのConverterによる明示的な再発行とSDK出力一致を確認した。Python実行と正式ビルドは未検証。

固定例05の派生例で、NodeソースのConverterから移行Renderを照合し、SDK結果との一致と移行記録のない場合の区別を確認した。Pythonと正式配布物の実行は未検証。

実験的トランスパイルを使ったインストール済みnpm CLIで、Renderの来歴ID不一致、移行記録なし、版違いの診断を確認した。Pythonと正式ビルドは未検証。

固定例05の派生例で3段のRender来歴をNodeソースCLIから照合し、段数上限と未接続の結果を区別した。Pythonと配布物経由の実行は未検証。

実験的トランスパイルを用いたインストール済みnpm CLIで、試作履歴の完全バイト復元、履歴ID不明、既存出力拒否、壊れたRender来歴を検証した。Pythonと正式ビルドは未検証。

### ノート分割の保存

独立試験ホストは候補OSTFPの編集案をSQLiteへ改訂付きで確定し、競合拒否、別プロジェクトの保持、Undo後の再接続によるZIP原本の完全復元を確認した。

公開VST3 IIDを備えた独立試験ツールの分割提案を、隔離TypeScript・Python SDKで5.4と6.0候補のOSTFPへ保存した。両SDKが再読込したScoreはバイト一致し、選択外のNoteと候補のプラグイン状態を保持した。独立ホストで競合の拒否とUndo後の原本一致も確認した。

TypeScript・Pythonの試作APIはCore 5.4.0の単一Clipの直接Noteを対象とする。有限Performance PlanはVisit・Section・Track参照を検査して保持する。Visit PartのplayingRole置換は、同一Trackの交差する区間への参照に限定する。pitchRangeは音域と区間を検査し、improvisationのexplicitScale・songScaleは主音と間隔を検査し、effectiveKeyScaleは区間内の有効な調を解決して維持する。harmonyScalesは時刻付き参照を解決し、区間内の参照先の重複を拒否する。分割対象Noteへの束縛には追加断片のIDを発音順で加える。OSTFP 1.4では、Companionなし、またはProduction 0.7.0のデバイスなしTrack・Audio Track・Bus・Masterルーティングと、参照が解決できる非循環のセンドを許容し、ScoreとProductionのハッシュ参照を更新する。Channel・Sendの検証済みミキサーオートメーションと、明示的なローカル束縛を持つProductionの `other` 素材または `audioSource` 素材は内容を保持する。通常の音声領域は、フレーム範囲と配置を照合して保存する。Compと選択を持たない単純な音声Take Groupは、ミュートと候補の所有・区間を検査して保持する。遷移なしのregions方式Compは、選択状態と出力のフレーム、ゲイン、フェードを検証する。線形遷移がある場合は、出力の和集合とソース区間の一致をValidatorで検査し、遷移窓と交差しない出力と、フェードの向きから候補を一意に特定できる遷移出力は、フレーム・ゲイン・フェードも照合する。線形遷移付きCompは全出力の照合に成功した場合に保存する。レンダー済み出力は、元候補と素材宣言を共用していないことをValidatorで検査する。素材の束縛と再生選択が妥当なら保存時も原本のバイトを保持する。レンダリングの来歴を証明する検査は別工程。Performance Planを保持できるScore編集では、有限Visitの解決と区間の交差を検査し、Visit別の音声Comp指定を保持する。ライブ選択の候補と重み、選択履歴の連番を検査し、履歴上の削除済みComp IDは維持する。Section束縛と親Takeの解決・非循環性を照合し、候補の出自と評価も保持する。明示されたリリースベロシティは分割先すべてに引き継ぐ。明示された確率0・1と、全発音で範囲内の相対ベロシティ偏差も継承する。中間確率、固定トリガーおよび他のCompanion依存は別工程。 [API](../sdk/API_REFERENCE.md) · [共通サンプル](../../../../sdk/fixtures/tool-note-split-cases.json) Core 5.4.0のChordは、一意なID、Tick区間、ラベル、指定されたルート・半音間隔・ベース・ボイシングを検査して保持する。Chordを指すScaleの対象IDは維持する。Core 5.4.0の拡張Directionは、一点のatまたはstartとdurationによる区間、および名前空間付きのparametersを検査して保持する。data内の独自参照は解釈・変換せず、独自ツール側で分割後の適用を判断する。


和声文脈の読み取り "readDraftScaleContext" / "read_draft_scale_context"。和声文脈の読取結果は原本、PPQ、要求区間と、半開区間に交差するChord・Scaleを含む。元の順序と各項目の全フィールドを保つ。区間外を含め同種のID重複と不正な時刻を拒否する。確定時のID検査はScore全体を対象とする。


Production Session 0.7.0では、有効・無効またはバイパス状態を問わず、ネイティブVST3のutilityまたはinstrumentで、Portable DSP・専用オートメーションがないデバイス列を、各IDに一意の所有チャンネルがあり経路検査に合格する場合に保持できる。順序、enabled・bypass、プラグイン記述子と指定されたonUnavailableは維持する。Score編集に伴うツールの再実行やレンダーの再生成は行わない。stateAssetIdがあれば、明示的に束縛されたローカルのpluginStateを原本のバイトで保持する。状態参照が未解決の場合は production-plugin-state-unresolved を報告する。SDKはプラグインをロードせず、発見はホスト側のIID照会で行う。


再オープン時の保存済みデバイス列は channel.deviceIds の順序で取得する。enabled、bypass、プラグイン記述子、onUnavailable、状態素材の解決状況を返し、解決済みのローカル素材だけを元のバイトで取得できる。これは保存時点の値であり、オートメーション適用後の状態は別途評価する。 TypeScriptでは project.inspectProductionDeviceChain(channelId)、Pythonでは project.inspect_production_device_chain(channel_id) を使う。

両方のSDKは、検査されたOSTFPのための読書のみホストインベンチャーを展示します。報告されたバージョンとオリジナルのZIPアイデンティティを含む地元の資産関連を解散した。ベースラインの落下予測証は、同じZIP上の両方のレポートを比較します。SDKのスイートは、外部の声明や無線資源が独立していることを確認する。

両方のSDKは、独立したCore 5.4 Comp出力速度編集で拡張チェックを確認します。編集された出力ノートに依存するには、レビューが必要です。拡張子は、リンクされた情報源と変更されていない情報源のみを参照し、Byte-for-Byte に保存されます。

OSTFP ノートの分割証明書は、Manifest 1.4.0 とCore 5.4.0 と地元の資産をカバーしています。両方のSDKは、分割ソースノートに現在の拡張依存を拒否し、独立した拡張と変わらない資産バイトでパッケージを再開します。組み合わせの生産 0.7.0 固定は、同伴がスコア消化器のみを変更することを確認し、マニフェスト消化器は両方の出力メンバーと一致し、生産資産の結合はまだ同じバイトを解決します。

共有コアスピード証人は、両SDKのプロジェクト移行、編集およびベースラインプロジェクションを通じて依存範囲を含む未知の未確認の拡張子のビット保存を確認します。

ベースライン落下予測の目撃者は、固定ベースラインプロジェクト、移住先住民計画、計画されたベースライン、および各選択した落下のレポートを発行します。両方のSDKがこれらの3つのアーカイブに対してチェックされました。Playbackは無効です。

プロジェクトコンフォーマンスチェックは、SDKのプレフライトAPIsを通じてベースライン例09、10、12を実行し、ブロックされたメンバーパスとソースバイトを正確にチェックします。例09はまた、明確な再生性ファイル移行と正確な歴史回復を確認します。例10と12はまた、明確なアーカイブの移行と正確な回復を確認します。SDKのスイートは、正確に回復した例12アーカイブを使用して、移住した歴史的な候補者のスナップショットに対して新鮮なリクエストを確認します。アクティブ・ジェネレーション・結果証明書の再発は、この確認された道の外に残ります。

## Core歌詞・歌唱参照

TypeScript・PythonのCore参照検査は5.4.0、6.0.0-draft.1、候補6.0.0のローカル歌詞・Voice・VocalPerformanceを対象にする。Special Tracksを持たない入力でも宣言順の文書・Voice IDと原本を返す。歌詞内容の変換や歌唱合成は別操作とする。 [APIリファレンス](../sdk/API_REFERENCE.md)

候補OSTFPの既存Audio Comp選択はTypeScriptとPythonで保存できる。選択解除、既存出力のミュート、Productionハッシュの更新をソースSDKで確認済み。付随文書を持つパッケージの編集とRender生成は未対応。

[オフラインのパラメトリックEQ](../sdk/portable-dsp/README.md#parametric-eq-wav) · モノラルとステレオのPCM16・PCM24に対応。32ビット容器の24ビット音声は3バイト詰めで保存します。メタデータの複製とリアルタイム制御は対象外です。

単体C++例は48 kHzで2組の固定8バンドEQをクロスフェードします。公開SDKとC ABIに変更はありません。

単体C++例は48 kHzで固定設定のステレオディレイとピンポンディレイを処理します。テンポの自動追従とプラグイン化は対象外です。

C++のディレイ例は固定テンポで通常音符、付点音符、三連符に対応します。ホストのクロックやテンポマップは読みません。

単体テープディレイ例は左右共通のワウとフラッター、飽和処理、ローパスフィルターを組み合わせ、フィードバックと混合比を調整できます。固定テンポの実行例で、特定の実機の再現性は評価していません。

単体ステレオコーラス例は生成した和音を48 kHzで処理し、揺れの速さ、深さ、左右の位相差、混合比を指定できます。外部音声の入力とホストの自動制御は未対応です。

C++のフランジャー例は生成した和音に正負のフィードバックと2.5ミリ秒を中心とする可変遅延を適用します。外部WAV入力とホストの自動制御は未対応です。

単体C++のフェイザー例は生成した和音を2・4・6・8段のオールパスフィルターで処理し、正負のフィードバックを指定できます。外部WAV入力とホストの自動制御は未対応です。

トレモロとオートパンは生成した和音を正弦波または三角波で変調します。固定周波数と固定テンポに対応し、ホスト同期と外部WAV入力は未対応です。

48 kHzのC++例はルームとホールの初期反射の時刻と残響の減衰を調節し、生成したフレーズやインパルスを処理します。外部WAV入力とホスト連携は未対応です。

48 kHzのC++プレート例は生成したフレーズとインパルスを左右のオールパスフィルターで拡散します。外部入力と実機の再現は対象外です。

Pythonのオフライン例はC ABI 1を使い、PCM WAVにソフトクリップ、ハードクリップ、非対称クリップを適用します。リアルタイムのホスト連携は未対応です。

Pythonのオフライン例で符号付き量子化とサンプル保持を組み合わせ、WAVの時間軸を保ちます。ネイティブABIとリアルタイムのホスト連携は対象外です。

PythonのダイナミックEQ例はC ABI 1を使い、左右の実効値を基準に1帯域を連動して抑えます。ホストの自動制御と先読みは未対応です。

PythonのWAV例はC ABI 1で3帯域独立のステレオ連動ピーク圧縮とFIR分割の遅延補正を行います。ホストの自動制御は未対応です。

Python のオフライン PCM16/24 WAV 例で左右連動の Noise Gate と下方 Expander に対応した。C ABI の変更はなく、ホストのオートメーションは対象外。

Python のオフライン De-esser は C ABI 1 の FIR とディレイを使い、左右連動で帯域を抑え、取り除いた音だけを書き出せる。

Python のオフライン Transient Shaper は左右連動で立ち上がりと余韻を調整し、クリッピング時は書き出しを中止する。C ABI の変更はない。

Python のオフライン Ducker は同期したサイドチェインWAVの入力処理を再利用し、一定量の減衰と再検出による保持時間の延長に対応した。C ABI の変更はない。

Python のオフライン Stereo Imager は C ABI 1 の FIR とディレイで遅延を補正し、2帯域のステレオ幅を調整する。

Python のオフライン Auto Pan は固定Hzまたは固定BPMでモノラルとステレオのWAVをステレオ出力する。片側だけの音も反対側へ移動できる。

Python のオフライン Auto Wah は左右共通の音量検出でバンドパスフィルターの中心周波数を上下に動かす。C ABI の変更はない。

Python のオフライン Ring Modulator は正弦波または同期したWAVで変調し、原音と混ぜられる。オーバーサンプリングは未対応で、C ABI の変更はない。

Python のオフライン Frequency Shifter は C ABI 1 の FIR とディレイを使い、モノラルまたはステレオのWAVの各成分を一定のHz数だけ移動する。

Python のオフライン Vocoder は C ABI 1 のバイクアッドで、同期したWAV間で18帯域の音量変化を左右連動で移す。

Python のオフライン Granular Delay は順方向または逆方向の粒を重ね、遅れのばらつきを左右で共有し、最大遅延分の余韻を書き出す。C ABI の変更はない。

オフラインの Spectral Freeze は C++17 の SpectrumAnalyzer と Python のWAV処理を組み合わせ、最大30秒間響きを持続させる。ABI の変更はない。

オフラインの Spectral Delay は C++17 と Python のWAV処理を組み合わせ、FFTで分けた3帯域に独立した遅延を設定する。ABI の変更はない。

オフラインの Shimmer Reverb は既存の48 kHzステレオホールに1オクターブ上げた音を送り、C++17 と Python でWAVを処理する。ABI の変更はない。

オフラインの Reverse Reverb は48 kHzのホールと Shimmer を再利用する。追加した先頭フレーム数を返し、元の長さを保つ設定にも対応する。ABI の変更はない。

## 2026-12-18 Keys 0.24.0

[Instrument DSP](../../../../sdk/instrument-dsp/README.md) · C++17 · Windows x64 · テスト合格。WAV 30件が一致。負荷計測18条件の一部で処理期限を超過。次はCPU時間を分けて測定します。

Portable DSPのoffline_reverb.hppは48 kHzの通常リバーブとReverse Reverb、残響のダッキング、v1設定の復元をオフラインで扱う。examples/reverb-consumerの構成後にctest --test-dir check -Vを実行する。実ホストは未検証。

## 2026-12-20 · Instrument DSP 0.25.0-rc.1

[独立した C++17 ソース](../../../../sdk/instrument-dsp/README.md) では INSTRUMENT_KEYS_FAST_SINE と次の例を追加しました。 [最小ホスト例](../../../../sdk/instrument-dsp/minimal_host.cpp). [Windows の検証結果](../sdk/instrument-dsp/FAST_SINE.ja.md) は連続再生12条件と消音 WASAPI 共有出力で確認。期限超過が残り、他 OS・DAW は未確認。内部発振器だけの変更で既存 API と図は同じです。

Portable DSP 2026.12.20-rc.1のReverbPlan.spaceでRoomとPlateを通常と逆方向に選択できる。C++アプリの再ビルドが必要。reverb-consumerで反射時刻とv1設定の復元を確認した。オフライン専用で実ホスト試験は未実施。

## 2026-12-20 · Instrument DSP KeysState 1

[状態交換と再生の検証記録](../sdk/instrument-dsp/STATE_TRANSFER.ja.md) の対象はC++17のスタンドアロンKeys 0.26.0-rc.1のソースです。有効化の前に識別情報と状態の読み戻しを照合します。 [独立コンシューマー](../../../../sdk/instrument-dsp/restore_consumer.cpp) そして、 [writer](../../../../sdk/instrument-dsp/save_host.cpp) には別々のローカルアダプターを使います。この試験はオフライン出力を検証します。任意のネイティブ状態とDAW対応は対象外です。Windowsの共有音声では処理期限超過が残っています。OSTFスキーマとTypeScript・Python APIに変更はなく、既存図は同じ公開範囲を示します。

[Keys 0.26.0-rc.1の公開検証](../../../releases/receipts/Keys-0.26.0-rc.1.json) は、Windows x64の独立ソースコンシューマー、オフライン音声の一致、拒否対照を検証しています。リアルタイム期限の保証と商用DAWでの確認は今後の課題です。

Portable DSP C ABI 1のoffline-reverb-v1で641dae018の48 kHzプラン6件を再現した。別途検証したC++ゲインとメーターは処理期限を保証しない。固定区間とライブ履歴はportable-dsp.loudness/1の44100 Hzと48000 Hzで検証した。

[OSTF Tools · 試聴とMIDIテイク採用](../../../../examples/sdk/tool-session/README.md#ja) · SDK 1.1.27 · 独立環境で11件が通過。試聴の能力照会と2ホストの一括編集・Undoを検証。実DAWと音声は未検証。

Portable DSP rc.5で8秒の無音後のラウドネス検出を44100 Hzと48000 Hzで確認した。C++利用側は再ビルドが必要。DAWの処理期限は未保証。

[エフェクトのホスト例](../../../../examples/sdk/effects-host/README.md#ja)は導入済みのPortable DSP rc.5を使う。44.1 kHzと48 kHzでリセットとイベント欠落のオフライン試験を通過した。WASAPI共有出力は48 kHzで無音にした。実DAWと処理期限は未保証。

[エフェクト用ホストの時計](../../../../examples/sdk/effects-host/README.md#ja)でPortable DSP rc.5利用時のIAudioClock位置とQPCを比較した。Windows共有出力のみ。SDK APIの変更はなく、DAWは未検証。

[ステレオエコーの再開試験](../../../../examples/sdk/effects-host/README.md#ja)でPortable DSP rc.5のゲイン、ディレイ、ラウドネスを組み合わせた。記録の検査5件が通過した。原音の連続性のみを確認し、実DAWと聴感は未検証。

[曲の時間を進めるエコー再開例](../../../../examples/sdk/effects-host/README.md#ja)は導入済みのPortable DSP rc.5と明示した再開位置を使う。44.1 kHzと48 kHzで各8件の境界を検証した。SDK APIの変更はなく、DAWは未検証。

[フィードバックディレイ](../../../../examples/sdk/effects-host/README.md#ja)は導入済みrc.5のDelayを使い、125 msで50%を戻す。末尾4周期を測定。PCM24試聴音はオフライン生成。実DAWの処理期限は未検証。

[反復音のブロック処理](../../../../examples/sdk/effects-host/README.md#ja)で512フレーム未満の端数を次回に引き継ぐ。再開時3回のピークは旧記録と一致。実DAWでの処理期限は未保証。

[連続再生試験](../../../../examples/sdk/effects-host/README.md#ja)で通知待ち、取得、DSP、返却を分けて計測。容量ごとに無音で1回ずつ実施。実DAWと聴感上の音切れは未検証。

[フィードバックディレイの交互試験](../../../../examples/sdk/effects-host/README.md#ja)で6件の実容量と測定順序を照合。実DAWの処理期限は未保証。

[反復音のCPU診断](../../../../examples/sdk/effects-host/README.md#ja)は計測付きの記録を通常の交互試験と分離。OS待機時間は未特定で実DAW未検証。

[反復音の処理別測定](../../../../examples/sdk/effects-host/README.md#ja)でゲイン適用後の波形、反復音、メーター履歴を5回の順序変更で照合。実機の処理期限は判定しない。

[メーター入力と読み出し](../../../../examples/sdk/effects-host/README.md#ja)は44.1 kHzの合成分割と48 kHzの実測分割を使用。状態コピーはオフライン限定。実DAW未検証。

[Ping Pong Delay](../../../../examples/sdk/effects-host/README.md#ja)はオフラインでPCM24比較音を生成し、無音、出力停止、残響のメーター負荷を測定。実DAW未検証。

[Ping Pong Delayのシーク](../../../../examples/sdk/effects-host/README.md#ja)は停止中に原音とゲイン変更を再処理し、後退時は曲頭から復元する。実DAWの処理期限は未検証。

[Ping Pong Delayのループ](../../../../examples/sdk/effects-host/README.md#ja)は原音だけを折り返す。PCM24のオフライン比較用。クロスフェードなし、実DAW未検証。

[ループ中のゲイン変更](../../../../examples/sdk/effects-host/README.md#ja)は入力にのみ適用し、既存の反復音は元のゲインを保持する。オフライン比較限定。

[ゲイン変更の中断](../../../../examples/sdk/effects-host/README.md#ja)は直前のゲインから次の変化を開始し、既存の反復音を保持する。オフライン比較限定。

[旋律の記譜](../../../../examples/sdk/notation-melody/stable.md#melody.ja) · 4/4拍子・8分音符単位の単旋律を作成・差し替え・再読込。タイと休符を含む159例をWindows x64のTypeScriptとPythonで確認。

[和音・複声部などの記譜](../../../../examples/sdk/notation-melody/voices.md#voices.ja) · 1譜表に最大2声部、和音は各声部8音まで。拍子変更、弱起、付点、3連符・5連符を含む72例をWindows x64のTypeScriptとPythonで確認。

[DSPの直列処理の安定範囲](../../../../examples/sdk/serial-dsp/stable.md#serial.ja) · TypeScript・PythonでPortable DSP 1.0.0を初期状態からモノ／ステレオでオフライン処理。Windows x64でSDK 1.1.27と開発版を各50例で確認。ネイティブABIと実時間ホストは対象外。
