<a id="開発引き継ぎ記録"></a>
# 開発・検証の引き継ぎ記録

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS.md) [![日本語](../../../images/nav/lang-ja.svg)](PROGRESS.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../PROGRESS.md)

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

| 記録番号（最古が1） | 記録日 | このページの最初の見出し |
|---|---|---|
| [3701–3724](PROGRESS-038.md) | 2026-12-20 | 2026-12-20 OSTFPの操作別判定と復元を公開SDKで照合 |
| [3601–3700](PROGRESS-037.md) | 2026-12-19 – 2026-12-20 | 2026-12-20 · mano から「あの」への声帯音源と音量 |
| [3501–3600](PROGRESS-036.md) | 2026-12-17 – 2026-12-19 | 「かさ」と「かざ」の短い子音 |
| [3401–3500](PROGRESS-035.md) | — | 受け渡し資料を開く前に審査済みOSTFPを照合 |
| [3301–3400](PROGRESS-034.md) | — | 2つのDAWで同じOSTF由来のTuning設定を再検証 |
| [3201–3300](PROGRESS-033.md) | — | 保存済みゲインの変化点とフィルター・ディレイの処理順を検証 |
| [3101–3200](PROGRESS-032.md) | — | WASAPIのパケット時刻で欠落と波形差を区別 |
| [3001–3100](PROGRESS-031.md) | — | CLAPサイドチェインのコールバックを3つのレートで計測 |
| [2901–3000](PROGRESS-030.md) | — | WAVと処理設定をプレビューと照合して書き出す |
| [2801–2900](PROGRESS-029.md) | — | AAXを操作対象から外し、保存済みデータを保持することを検証 |
| [2701–2800](PROGRESS-028.md) | — | CLAP削除後のOSTFPをVST3だけで再読込 |
| [2601–2700](PROGRESS-027.md) | — | CoreとTool参照をホスト内で同じ改訂として保存 |
| [2501–2600](PROGRESS-026.md) | — | Linuxで他のOSのサイドチェインを再生する |
| [2401–2500](PROGRESS-025.md) | — | モノラルトラックからステレオBusへの経路をVisit編集で保持する |
| [2301–2400](PROGRESS-024.md) | — | SDKからサイドチェーンの接続ゲインを保存する |
| [2201–2300](PROGRESS-023.md) | — | Portable DSPのC音源をチャンネル別バッファに直接レンダーする |
| [2101–2200](PROGRESS-022.md) | — | 進捗アーカイブ014の全100件を4言語の索引に掲載 |
| [2001–2100](PROGRESS-021.md) | — | プロジェクトのクリップIDを使って4小節を生成する |
| [1901–2000](PROGRESS-020.md) | — | WindowsとmacOSの保存記録をLinuxで再検証する |
| [1801–1900](PROGRESS-019.md) | — | 24ビットWAVのDCオフセットを除去する |
| [1701–1800](PROGRESS-018.md) | — | 6/8の八分音符にキックとスネアを置く |
| [1601–1700](PROGRESS-017.md) | — | 独立C++アプリでサイン波の単音音源を使う |
| [1501–1600](PROGRESS-016.md) | — | ゲイン処理でクリップした件数を出力WAVの端点件数と比較する |
| [1401–1500](PROGRESS-015.md) | — | 録音リージョンのテンポ変更を確認した記録を検証 |
| [1301–1400](PROGRESS-014.md) | — | 和声の読み取り元が遅れても曲名側を更新 |
| [1201–1300](PROGRESS-013.md) | 2026-11-30 | プロジェクト内の基準音と外部テイクを照合 |
| [1101–1200](PROGRESS-012.md) | — | MIDIテイクの参照切れを移行前に報告 |
| [1001–1100](PROGRESS-011.md) | — | 保存Renderの再発行と未知拡張のレビューを区別 |
| [901–1000](PROGRESS-010.md) | — | C++ Direction概要でvocalFreedomの設定と候補を取得 |
| [801–900](PROGRESS-009.md) | 2026-11-29 | 固定5.4.0のValidatorでも歌唱参照を検査 |
| [701–800](PROGRESS-008.md) | 2026-11-29 | 2026-11-29 — Rust SDKのExpression・Generation・Reproducibility素材参照 |
| [601–700](PROGRESS-007.md) | 2026-11-28 – 2026-11-29 | 2026-11-29 — 候補Production付きOSTFPの限定ベロシティ保存を検証 |
| [501–600](PROGRESS-006.md) | 2026-11-28 | 2026-11-28 — 候補Renderの履歴検証CLI |
| [401–500](PROGRESS-005.md) | 2026-11-28 | 2026-11-28 — 音声TakeのSection束縛・派生・出自・評価を保持 |
| [301–400](PROGRESS-004.md) | 2026-11-27 – 2026-11-28 | 2026-11-28 — 試作OSTFPの素材の完全性と参照先を照合 |
| [201–300](PROGRESS-003.md) | 2026-11-27 | 2026-11-27 — Interchangeの型付き変換先 |
| [101–200](PROGRESS-002.md) | 2026-11-27 | 2026-11-27 — M5のDistributed Session開始・停止検証 |
| [1–100](PROGRESS-001.md) | 2026-11-26 – 2026-11-27 | 2026-11-27 — M3のLite変換の数値検査とUTF-8出力の統一 |
