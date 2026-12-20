<a id="開発引き継ぎ記録"></a>
# 開発・検証の引き継ぎ記録

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-005.md) [![日本語](../../../images/nav/lang-ja.svg)](PROGRESS-005.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-005.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-005.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../PROGRESS.md)


[五線・小節位置検出 0.1.0-rc.1 プレビュー](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[記録一覧](PROGRESS.md) · 401–500

## 2026-11-28 — 音声TakeのSection束縛・派生・出自・評価を保持

Production Session 0.7.0の音声Take GroupのSection参照と、候補のparentTakeId、origin、ratingsをOSTFP 1.4共通Score保存で保持する。既存のSection・派生参照検査を使い、SectionとGroupの区間が交差し、候補の親が同じGroupに存在し、派生が循環しないことを照合する。出自は保存された情報として扱い、評価は0〜1を検査する。仕様、API、使用例を更新した。

TypeScriptビルドと58件、Python 47件が合格した。ベロシティ編集後にSection、派生元、出自、評価を含むProductionをScoreハッシュ以外のバイトごと維持し、未解決Section・親Takeの自己循環・範囲外評価を拒否した。配布物の再構築とStudio実製品の往復は未実施。

次工程ではCore 5.4.0のPerformance Planが指定するVisitと演奏方式を、Note Splitterの既存入力制限と突き合わせる。Performance Plan付きScoreのNote Splitter対応は未完了。

## 2026-11-28 — 音声Compのライブ選択と履歴をScore編集後も保持

Production Session 0.7.0のライブポリシーと選択履歴をOSTFP 1.4共通Score保存で保持する。既存の選択検査を再利用して、モード、現在参照可能な候補、重み、重複、履歴連番を検査する。過去に削除されたComp IDは履歴で保持する。保存は抽選を実行せず、履歴を追加しない。規格草案、API、使用例を更新した。

TypeScriptビルドと58件、Python 47件が合格した。重み付き選択を持つ例で、ベロシティ編集の前後に同じ抽選入力が同じ選択結果を返し、削除済みCompを含む履歴とProductionのScoreハッシュ以外のバイトが維持された。重複連番と存在しないライブ候補を拒否した。配布物の再構築とStudio実製品での往復は未実施。

次工程として、音声Take GroupのSectionアンカー解決と候補の親IDを検査する既存監査箇所を確認した。Section束縛と候補の派生・評価情報を保持できる範囲を検証する。

## 2026-11-28 — OSTFPの有限Visit別音声Comp選択をScore編集後も保持

Production Session 0.7.0の保存済みvisitSelectionsを、Performance Planを保持できるOSTFP 1.4のScore編集で扱う。既存の有限Visit診断を再利用して、Plan・Visit・Compの解決、重複、グループとの範囲交差を検査する。音声Take Groupの保存済み採用状態とVisit別の指定を維持し、素材や選択を再生成しない。仕様、API、使用例を更新した。

TypeScriptビルドと58件、Python 47件が合格した。同じScore区間を再生する3つのVisitで、明示的な無音、Groupの保存済み採用、明示的なComp指定がベロシティ編集と再読込の後も区別され、レンダー素材は同じバイトで解決できた。存在しないVisitへの参照は保存時に拒否した。現在のNote SplitterのCore保存範囲はPerformance Planを含まない。配布物とStudio実製品の往復は未実施。

次工程として、ライブ選択のモードと履歴の連番を検査する既存SDKコードを確認した。ライブ選択と履歴の参照をScore編集時に保持できる範囲を定める。

## 2026-11-28 — OSTFPのレンダー済み音声CompをScore編集後も保持

Production Session 0.7.0のrendered方式CompをOSTFP 1.4の共通Score保存経路に追加した。出力の参照、配置とフレーム範囲、候補素材との分離、ローカル束縛、採用とミュート状態を既存検査で照合する。レンダーと候補の素材、出力設定、採用状態、遷移記録を維持し、Score・Productionハッシュ参照を更新する。保存時に音声は再生成しない。規格草案、API、使用例を更新した。

TypeScriptビルドと58件、Python 47件が合格した。ノート分割後の再読込で再生検査結果と候補・レンダー両方のWAVバイトが一致し、候補素材の再利用を保存時に拒否することを確認した。音声の来歴・音響的同等性、配布物の再構築、Studio実製品での往復は未検証。

次工程として、音声Take GroupのVisit選択、ライブ選択、選択履歴が保存済みCompと別の状態として定義されることを確認した。既存のVisit診断を使い、Score編集後もVisit IDと個別の採用を維持できる範囲を定める。

## 2026-11-28 — レンダー済みCompの候補素材再利用を診断

固定5.4.0資料の音声Comp実体化規則に従い、Production Session 0.7.0のrendered方式Compで、出力が同じグループ内の候補素材宣言を直接再利用する場合に両SDKのValidatorが rendered-output-reuses-source-asset を報告する。診断は当該出力参照を指す。仕様、API、使用例を更新した。

TypeScriptビルドと58件、Python 47件が合格した。同一素材IDを指定する例で診断が出て、候補と出力に別々のローカルWAVを束縛するとこの診断が出ないことを確認した。音声再生成、配布物の再構築、Studio実製品での往復は未実施。

次工程では、保存時に元Scoreの更新だけで候補の素材、Compの選択、遷移の記録、レンダー済み素材を維持できる範囲を定める。既存の素材束縛と構造検査を利用する。素材の分離はレンダリングの来歴や音響的な等価性を証明しない。レンダー済みComp付きScore編集の保存は引き続き未対応。

## 2026-11-28 — 線形クロスフェード付き音声Compの検証と保存

Production Session 0.7.0のregions方式Compで、遷移出力をフェードの向きから左右の候補へ対応付けた。宣言された延長範囲内に収まり候補が一意であれば、フレーム対応、ゲイン、遷移用フェードと残る元フェードを照合する。割り当てが競合する出力は未解決とし、元フェードと同じ側の遷移が重なる場合は再現を確認できないと診断する。

次工程として、出力範囲の過不足がなく、全出力のフレーム・ゲイン・フェードを正確に照合できる線形遷移をOSTFP 1.4の共通Score保存経路に追加した。線形遷移の記録と音声素材は原文のバイトを保持する。規格草案、API、使用例を更新した。

TypeScriptビルドと58件、Python 47件が合格した。クロスフェードの片側のゲインだけを−3 dB変更すると差異が報告され、保存を拒否する。正確に対応する例ではノート分割・再読込後もTick 920の再生検査結果とWAVのバイトが一致した。次は実体化済みレンダー出力と来歴の扱いを別途検討する。レンダリング、配布物の再構築とStudio実製品の往復は未実行。

## 2026-11-28 — クロスフェード外の音声Comp出力を個別に照合

遷移のあるProduction Session 0.7.0のregions方式Compでも、一つのソース選択に収まり、遷移窓と交差しない出力について、両SDKが素材フレーム、ゲイン、フェードを照合する。出力と窓は半開区間として扱う。規格草案、API、対応範囲を更新した。

TypeScriptビルドと58件、Python 47件が合格した。遷移後の第3区間の出力だけを−3 dBに変えると crop-gain-differs を報告し、等しいゲインでは報告しないことを確認した。

次工程では、遷移窓に重なる出力を隣接する左右の候補へ対応付け、素材フレームと遷移用フェードを検査する。遷移窓を横切る出力のフレーム対応、遷移付きCompの保存、配布物の再構築、Studio実製品での往復は未実施。

## 2026-11-28 — 音声Compの線形遷移を含む出力範囲を検証

Production Session 0.7.0のregions方式CompのValidatorで、既存のクロスフェード窓・重複・フェード検査に加え、出力区間の和集合がソース選択を過不足なく覆うことを両SDKで確認する。重複は一度だけ数える。欠落やソース範囲外への出力を transition-output-coverage として報告する。規格草案とAPI・対応範囲を更新した。

TypeScriptビルドと58件、Python 47件が合格した。40 Tickの宣言済みクロスフェードを含む例で、完全な出力範囲には新しい診断を出さず、クロスフェード手前の1 Tick欠落を報告することを確認した。

次工程として、既存の切り出し検査が遷移付きCompで候補ごとのフレーム対応を未解決にする箇所を確認した。保存に進む前に、遷移窓で伸ばされた各出力を元候補へ対応付け、素材フレームとゲイン、遷移用フェードを照合する。遷移付きCompの保存、配布物の再構築、Studio実製品での往復は今回未実行。

## 2026-11-28 — OSTFPの複数区間Compの出力と無音を保持

Production Session 0.7.0の遷移なしregions方式Compについて、複数のソース・無音区間をOSTFP 1.4の共通Score保存で扱えるようにした。出力をTick順に照合し、ソース区間を過不足なく覆うことを要求する。既存のフレーム対応、ゲイン、フェード、選択とミュートの検査は引き続き適用する。草案、API、使用例を更新した。

TypeScriptビルドと58件、Python 47件が合格した。Note分割の前後で保存済みCompの再生検査結果が一致し、Tick 920の無音区間開始から音声領域が空になることと、ソース区間を途中までしか覆わない出力を拒否することを確認した。配布物の再構築とStudio実製品での往復は今回未実行。

次工程として、既存の線形遷移検査では出力の重複区間と両側のフェードを照合することを確認した。遷移を許容する場合は、過不足の判定に宣言済みの重複を組み入れ、各出力のフレーム対応の検証を維持する必要がある。レンダー済み出力は引き続き別工程。

## 2026-11-28 — OSTFPの単一区間Compの出力と選択を保持

Production Session 0.7.0の保存済み音声Compを、単一区間・regions方式・遷移なしに限ってOSTFP 1.4の共通Score保存に追加した。Comp区間と出力がグループ全体を覆い、候補を選ぶ場合は独立した出力を1件、無音区間では0件とする。既存の切り出し検査を使い、候補と出力のフレーム、ゲイン、フェードが一致すること、および選択とミュートが整合することを要求する。規格草案、API、使用例を更新した。

TypeScriptビルドと58件、Python 47件が通過した。Note分割の前後で選択Comp出力と候補の再生検査結果が一致し、ゲインの異なる出力は保存を拒否した。音声レンダリング、配布物の再構築、Studio実製品での往復は今回未実行。

次工程として既存のComp検査を確認した。切り出し検査は出力ごとのフレーム対応を評価する。複数区間へ対応するには、それに加えて各ソース区間が出力群で過不足なく覆われ、無音区間に出力が置かれないことを保存前に確認する。複数区間、遷移、レンダー済み出力は今回の保存経路の範囲外。

## 2026-11-28 — OSTFPの未採用音声Take候補をScore編集後も保持

Production Session 0.7.0でComp一覧が空、activeCompIdがnullの音声Take Groupを、OSTFP 1.4の共通Score保存経路に追加した。既存の選択・区間監査を再利用し、所有チャンネル、ミュート、半開範囲、候補間とグループ間の重複、候補IDを検査する。Section束縛、Visit・ライブ選択、選択履歴、派生元または評価を持つ候補はこの範囲に含めない。規格草案、API、使用例を更新した。

TypeScriptビルドと58件、Python 47件が通過した。Note分割後の再読込で録音領域が candidate のまま残り、再生検査結果が編集前と一致することを確認した。グループから1 Tickはみ出す候補は候補参照を指す診断で拒否した。配布物の再構築とStudio実製品での往復は今回未実行。

次工程として、既存SDKが実体化されたComp出力を候補領域と別に解決し、フレーム切り出しと出力重複を検査する箇所を確認した。保存時のComp維持は、有効な出力参照、切り出しと選択の検査を揃えてから拡張する。Comp出力付きの保存と保持レンダーの適用性は未対応。

## 2026-11-28 — OSTFPの単独音声領域をScore編集後も保持

Production Session 0.7.0のTrackまたはAudio Trackの単独音声領域を、OSTFP 1.4の共通Score編集経路に追加した。ローカル素材への束縛、半開Tick区間、ソースフレーム範囲、フェード、再生モードとピッチ方針を検査する。音声領域と素材のバイトは維持し、Score・Productionのハッシュ参照を更新する。草案、マニュアル、API、使用例を更新した。

TypeScriptビルドと58件、Python 47件が通過した。両SDKでノート分割の前後にTick 799・800・920・1040で同じ再生検査結果を得た。1フレームの素材に2フレームを要求する領域は拒否した。音声レンダリング、配布物の再構築、Studio実製品での往復は今回未実行。

次工程では、管理対象の音声領域をSDKがcandidate・selected-comp・inactive-compに分類する箇所と、Compのフレーム切り出し検査を確認した。Take/Comp付きの保存に進むには、保存済みの選択と候補全体の参照整合性を維持できる範囲を決める。保持レンダーの適用性は別途評価する。

## 2026-11-28 — OSTFPの未使用音声素材をScore編集後も保持

Production Session 0.7.0の未使用audioSourceを、デバイスや音声領域等のないOSTFP 1.4共通Score保存経路に追加した。固定スキーマのサンプリング宣言を検査し、明示的なローカルManifest束縛を既存の素材照合で解決する。宣言と格納バイトの保持を扱い、音声のデコードは行わない。草案、API、マニュアル、素材例を更新した。

TypeScriptビルドと58件、Python 47件が通過した。1フレームのモノラルWAVを持つ入力でNote分割のScoreが単体編集と一致し、再読込後も同じ音声バイトを解決できることと、サンプルレート0の宣言を拒否することを検証した。配布物の再構築とStudio実製品での往復は今回未実行。

次工程として固定スキーマのaudioRegionsとSDKのinspectPlaybackを確認した。通常領域はScore全体のTick座標と素材のフレーム範囲を参照する。保存範囲を広げる際は、編集前後で同じ領域と再生時刻を選ぶことを確認し、Take/Comp管理下の領域と保持レンダーは引き続き別途評価する。音声領域付きの保存は未対応。

## 2026-11-28 — OSTFPのProduction添付資料をScore編集後も保持

Production Session 0.7.0の `purpose: "other"` 素材を、再生依存のないOSTFP 1.4の共通Score編集経路で許可した。Productionの宣言フィールドを確認し、Manifest 1.4の同一文書内の `productionAsset` 束縛を既存の素材検査で解決する。別用途と明示束縛のない素材は事前照会で区別する。Score・Productionのハッシュ参照を更新し、素材の宣言・束縛・バイトを保持する。草案、API、マニュアル、素材束縛例を更新した。

TypeScriptビルドと58件、Python 47件が通過した。添付資料を持つNote分割、Scale追加、ベロシティ保存の再読込、および束縛を除いた同一ZIP構成の拒否を確認した。配布物の再構築とStudio実製品での往復は今回未実行。

次工程として、固定Production 0.7.0スキーマで `audioSource` が復号後のサンプルレート、フレーム数、チャンネル数とメディア型を要求することを確認した。次は未使用の音声素材に限定して宣言とローカル束縛の検査範囲を定める。音声領域や保持レンダーの適用性は別に評価する。

## 2026-11-28 — OSTFPのミキサーオートメーション付きScore保存

Production Session 0.7.0 のChannel・Sendオートメーションを、OSTFP 1.4の共通Score書き込みで保持できるようにした。両SDKはレーン・対象・ポイントの許可フィールドと既存評価器による参照解決・値域・順序を検証する。デバイス等のターゲットは対象外。次工程として、同じProductionの自由記述と明示的な空のデバイス一覧も保持対象に追加した。新しいスキーマや移行は不要。

TypeScriptビルドと58件、Python 47件が通過した。共通サンプルで再読込前後のTick 480の値が一致し、ゲイン−6 dB・センド無効であること、存在しないセンドの指定を拒否すること、ProductionのScoreハッシュ以外を維持することを確認した。配布物の再構築とStudio実製品の往復は今回未実行。

次はProductionのasset宣言を扱う。固定スキーマの purpose は pluginState、renderedAudio、audioSource、other を区別する。保持レンダーの適用性を継承する経路には使わず、再束縛を検討する最初の候補は再生から参照されないローカル other 素材とする。対応前にManifest束縛と素材同一性の照合が必要。

## 2026-11-28 — OSTFPのScore編集でBusとセンドを保持

Production Session 0.7.0の既存スキーマと固定5.4.0資料の出力・センド規則を照合した。OSTFP 1.4の共通Score編集経路を広げ、デバイスなしのTrack・Bus・Masterに対し、ScoreのTrack参照、センドの形状、出力とセンドの参照解決および非循環性を照合する。Note分割、Scale追加、ベロシティ保存で共通の再束縛を使う。ProductionはScoreハッシュ以外のバイトを保ち、ManifestはScoreとProductionのハッシュを更新する。参照不備と循環は事前照会で production-routing-invalid として報告する。

TypeScriptビルドと58件、Python 47件が通過した。TrackからBusへのプリフェーダーセンドを持つ例で再読込とバイト保持を検証し、Busの自己循環と存在しない出力先を拒否した。配布物とStudio実製品の往復は今回未実行。

次工程ではProduction 0.7.0の automation と両SDKの評価器を確認した。channel/send は維持されるIDを対象にできるが、device・deviceControl・audioRegion はこの保存範囲の外にある。同じSend IDが複数チャンネルにあると評価器で対象があいまいになる。保存範囲を広げる際は、レーンの形状と一意な所有者を検査し、Score Tickを維持したまま再読込した候補で評価値を比較する。オートメーション付きの保存は未対応。

## 2026-11-28 — Note Splitterの確率とベロシティ偏差

Core 5.4.0のNote分割で明示的な確率0・1と相対ベロシティ偏差を両SDKが引き継ぐ。省略は維持する。中間の確率、元ベロシティがない偏差、いずれかの発音で端点が範囲外になる提案は拒否する。OSTFP 1.4でも同じScore書き込みを使用する。草案、API、マニュアル、回帰用の例を更新した。

次工程として、固定5.4.0のPortable DSP §13と固定例05を精査した。保持レンダーのソース区間が同じでも編集後の発音を表すとは限らないため、既存のCompanion拒否を根拠付きで明記し、両SDKで固定例03〜05の拒否を回帰検証した。次は参照付きProductionの中から、レンダー等に依存しない保存範囲を特定する。

TypeScriptビルドと58件、Python 47件が通過した。配布物の再構築とStudio実製品の往復は今回未実行。

## 2026-11-28 — Production Session付きOSTFPのNote Splitter保存

Core 5.4.0の直接Note分割を、Track・MasterルーティングのみのProduction Session 0.7.0を持つOSTFP 1.4にも適用できるようにした。両SDKで既存のCompanion検査と再束縛を共用し、Production内のScore参照とManifest内のScore・Production SHA-256を更新する。分割先には元Noteの明示的なリリースベロシティを引き継ぎ、省略も維持する。草案、API資料、開発者マニュアル、対応範囲を更新した。

TypeScriptビルドと対象13件、Python対象11件が通過した。再読込、素材バイトの維持、Production内のハッシュ以外の内容が同一であること、Studioホスト拡張付きProductionの拒否、リリースベロシティ0の継承を確認した。本工程で配布物検証とStudio実製品の往復は実行していない。次はNoteの確率とベロシティ偏差の意味を定め、参照付きProductionを別工程で扱う。

## 2026-11-28 — OSTFP 1.4のNote Splitter保存

両SDKに、CompanionなしのOSTFP 1.4で単体CoreのNote分割を適用する公開APIを追加した。元ZIPの識別子を照合し、ManifestのScoreハッシュを更新してローカル素材を維持する。TypeScriptビルドと対象13件、Python対象11件が通過した。分割後のScoreが単体Coreの保存結果と一致し、古いZIP識別子とCompanion文書付きの入力を拒否することを確認した。

オフライン配布検査では、npm配布物とPython wheelを隔離インストールした。両SDKが互いの分割済みOSTFPを再読み込みし、Scoreの完全バイトが一致した。次はルーティング専用Productionを付けた場合の再束縛とNote属性の継承規則を検討する。Studio製ツールとの実製品往復は未検証。

## 2026-11-28 — 単体CoreのNote Splitter保存候補

TypeScriptとPythonに単体Core 5.4.0の保存候補を生成するAPIを追加した。元ScoreのSHA-256と長さを照合し、指定Clipの選択Noteの範囲をScoreから求める。先頭発音に元IDを、追加発音に検査済みの新規IDを設定する。対象は依存のない基本的な直接Noteとし、対象Noteの偏差やScoreの歌詞・和声・Take Group・拡張などを伴う場合は対応外として扱う。

TypeScriptビルドと対象13件、Python対象11件が通過した。元Noteのピッチを維持し、選択Noteの置換箇所以外のバイトが一致することと、ベロシティ偏差付きNoteを拒否することを確認した。次は、この限定範囲をCompanionなしのOSTFP 1.4へ接続し、素材の保持と配布SDK間の往復を確認する。Studioとの実製品往復は未検証。

## 2026-11-28 — Note Splitterの改訂照合とID割り当て

TypeScript・Python SDKに、提案を選択時の改訂と照合し、最初の発音に元Note IDを残す確定候補の作成APIを追加した。追加発音にはホストが予約した新規IDを提案順に割り当てる。既存・予約済みIDとの衝突やID数の不一致を拒否する。空の発音一覧は確定候補から除外する。仕様とAPIリファレンスを更新した。

TypeScriptビルドと対象12件、Python対象10件が通過した。元IDの維持、古い改訂、既存・選択IDとの衝突、ID不足を確認した。次は単一Clipの安全に保存できる範囲を定め、属性と参照を保持できる保存経路を実装する。Scoreの書き込みと実製品との往復は今回の検証範囲外。

## 2026-11-28 — Note Splitterの発音提案契約

Studioの `NoteSplitPlan.h` と `SectionToolEdits.cpp` を参照し、生成済みの発音とホストが保持する元Note区間の照合をOSTF Tools草案に記載した。TypeScript・Pythonに最大65,536バイトのJSON提案を検査する公開APIを追加した。順序、重複、元Noteの範囲、ベロシティ、選択IDを検査し、空の発音一覧は変更なしとした。

TypeScriptビルドと対象12件、Python対象10件が通過した。共通例で発音間の空白と終端一致を受理し、選択外ID、重複区間、元区間の超過、範囲外ベロシティを拒否した。次は保存前の改訂照合、新規Note IDと既存参照の維持規則を詰める。発音の生成、Score書き込みとStudio製品の往復は今回の検証範囲外。

## 2026-11-28 — 非採用Compの出力NoteをOSTFPへ保存

両SDKで、明示したCompの出力Note編集をOSTFP 1.4のCompanionレビュー付き保存につないだ。元ZIPの識別子を照合して、最終ScoreからManifestと対応するルーティング専用Productionの参照を更新する。OSTF Tools草案とAPIリファレンスに掲載した。

TypeScriptビルドと全56件、Python全45件が通過した。非採用Compを編集した合成OSTFPを開き直し、単体保存の期待Scoreとの完全バイト一致、Productionの所定のハッシュ更新、古いZIP識別子の拒否を確認した。TypeScriptの初回試験でテスト変数の名前重複を修正し、全件を再実行した。次工程としてStudioの `NoteSplitPlan.h` と `SectionToolEdits.cpp` のNote Splitter境界を確認した。次は選択スナップショットと分割後の発音を受け渡す契約を進める。実製品の編集往復は未検証。

## 2026-11-28 — 非採用Compの出力NoteをCoreへ保存

両SDKに、ホストが指定したCompの出力Noteだけにベロシティ変更を適用する単体Core 5.4.0の公開APIを追加した。元Scoreの識別子を照合し、既存の一括保存経路で選択と変更前の値を検査する。SDK APIリファレンスとOSTF Tools草案に、採用状態を変えずに保存する契約を追加した。

TypeScriptビルドと対象11件、Python対象9件が通過した。合成例では非採用Compの出力Noteの値が60から74になり、変更した値以外のファイルバイトは一致した。再読み込み後の値を確認し、採用CompのNoteを非採用Compの編集対象として渡した場合は拒否した。次はOSTFP 1.4のCompanionレビュー付き保存に接続する。実製品との編集往復は未検証。

## 2026-11-28 — 明示指定したCompの出力Note所有者

Studioの `SectionToolEdits.cpp` では非採用Compの投影から候補を作り、編集時にもComp IDを渡す。両SDKに、指定Compの `outputClipIds` 内で選択Noteを解決し、Track・Clip・Note IDと元ベロシティを返すAPIを追加した。ソースNoteへの書き戻しは行わず、非採用Compも明示IDで読み取る。草案とAPIリファレンスを更新した。

TypeScriptビルドと対象11件、Python対象9件が通過した。合成例でソースNoteの誤指定を拒否した。StudioのCore 5.2.0試験例では、採用 `compA` の `n4` を `outA`、非採用 `compB` の `n6` を `outB` として両SDKが照合し、元値はいずれも95だった。次は保存対応版で、非採用Compを編集しても採用状態とソースNoteが保持されることを検証する。実製品との編集往復は未検証。

## 2026-11-28 — CompのソースNoteと出力Noteの明示リンク

両SDKに、Core 5.2.0／5.4.0の選択Compに宣言された `noteLinks` を取得する公開APIを追加した。既存の上限付き Take Group 検査でリンクの両端を照合し、リンクの宣言順を保持する。SDKはリンクを使って書き込み先を自動選択しない。OSTF Tools草案とAPIリファレンスを更新した。

TypeScriptビルドと対象11件、Pythonの対象9件が通過した。Studioの `03-midi-take-comp.ostf` の `compA` で `n1 → n4` と `n3 → n5`、`compB` で空の一覧を両SDKが返した。合成例で存在しない出力Noteへのリンクを拒否した。次はStudioの `SectionToolEdits.cpp` が非採用Compを投影して編集候補を作る経路と、実際の書き込み先を照合する。実製品の往復は未検証。

## 2026-11-28 — StudioのCore 5.2コンピング例を限定読み取り

Core 5.2.0のComp参照解決に、既存の上限付きTake Group検査を再利用した。Studioの `tests/fixtures/ostf52/03-midi-take-comp.ostf` で、両SDKが明示指定した `compA` の `[0,1920)`／`[1920,3840)` と、`compB` の `[0,3840)` を一致して解決した。後者は保存時の採用Compと異なる明示指定を検証した。旧版はこの読み取り経路に限定し、保存対象版は変更していない。

TypeScriptビルドと全56件、Python全45件が通過した。次はCompの出力NoteとソースNoteの対応を、Studioの編集準備と突き合わせる。現行Studio保存物の `globalTools` や実製品の編集往復は未検証。

## 2026-11-28 — CoreのComp選択と参照を検査して編集範囲を取得

TypeScriptとPythonに、Core 5.4.0のScoreバイトとホストが指定したTake Group・Comp IDから編集所有区間を返すAPIを追加した。既存の上限付きTake Group検査を再利用し、未解決のTake・Clip参照などを含む場合は編集範囲の作成を拒否する。契約をOSTF Tools草案とSDK APIリファレンスに掲載した。

TypeScriptビルドと対象11件、Pythonの対象9件が通過した。正しい二つのComp source区間と、存在しないClipを指す場合の拒否を合成Coreで確認した。Studioの `tests/fixtures/ostf52/03-midi-take-comp.ostf` はCore 5.2.0であり、今回の5.4.0経路の検証には使っていない。次は旧例との差を照合し、現行Studioが保存したCompまたは `globalTools` 入りの成果物を検証する。

## 2026-11-28 — Core Compの採用区間を編集所有者へ変換

StudioのScore Comp選択とCoreの `compRegions` を照合し、ホストが選択したCompのsource区間をTrack・Clip・Takeの所有区間へ変換するAPIを両SDKに追加した。共通試験例をComp Region形式に変更し、Section範囲、候補抽出、編集計画、Core/OSTFP再読み込みまでの経路に接続した。無音区間をまたぐ要求は編集先が未解決として拒否する。

TypeScriptビルドと対象11件、Pythonの対象9件が通過した。次は実Studioが保存したCoreから、選択CompとTake・Clipの参照を照合する。今回の区間は合成例で、Studio製品での往復と `globalTools` を含む現行保存例の検査は未実施。

## 2026-11-28 — Studio旧デモのProduction拡張読み取り

OSTFP 1.1.0／Core 5.1.0／Production 0.4.0専用の読み取り経路を両SDKに追加した。ZIP、Score・Productionのハッシュと版、ProductionのScore参照を検査し、結果を `legacy-production` として区別する。旧形式全体の検証と書き込みは今回の範囲外とした。

Studioの `examples/demo-songs/first-light-vector.ostfp` で両SDKが同じProduction SHA-256とStudioホスト拡張を報告した。実例に `globalTools` はなく、合成OSTFP 1.4の件数1とは別の結果として記録した。TypeScriptビルドと対象11件、Python対象9件が通過し、Productionのハッシュ不一致も拒否した。次は現行形式で `globalTools` を含むStudioの保存例と実コンピング情報を検証する。

## 2026-11-28 — Studio保存例の版確認とホスト拡張の照合ツール

Studio作業フォルダー内でManifestを読めたOSTFP 159件を調査した。OSTFP 1.4.0でStudioホスト拡張を含む例と、`globalTools` が非空の例は見つからなかった。たとえば `examples/demo-songs/first-light-vector.ostfp` は `org.ostf.studio` 版1.0の拡張を含むが、OSTFP 1.1.0／Core 5.1.0だった。

`tools/check_studio_host_extension.mjs` を追加し、TypeScript・Pythonで同じファイルを検査して拡張の有無、Productionの完全バイト識別子、ツール件数を照合できるようにした。合成OSTFP 1.4.0では件数1で一致し、上記のStudio例は両SDKで `SDK.UNSUPPORTED_FORMAT` になった。次は現行Studioから対象形式の保存例を得て、ホスト拡張とコンピングを検証する。実製品の往復は未検証。

## 2026-11-28 — AI開発ツール向けのDAW・OSTF Tools共通ガイド

GitHubの両言語のREADMEとSDK READMEから、`docs/AI_DEVELOPMENT_GUIDE.ja.md` にたどれるようにした。DAW本体、対応ホスト、ツールプラグインの開始手順を分け、CodexやClaude Codeなどに渡せる依頼例と適合確認を記載した。SDKとサンプルは現行リポジトリで共通管理する。正式配布物が揃った段階で、対応版の取得、インストール、Core・OSTFPの読み取り、VST3検証を実行した画面を追加する。今回は文書のリンク先を確認し、SDK動作の再検証と配布用画面の撮影は行っていない。

## 2026-11-28 — Studio Productionホスト拡張の読み取り

前回の `hostData` はStudio実装内の変数名だった。OSTFPに保存されるフィールドはProductionの `hostExtensions` で、Studioは `org.ostf.studio` の版 `1.0` に `data.globalTools` を格納する。両SDKに、名前空間と版からペイロードを取得し、Production文書とZIPの元バイトも返す読み取り専用APIを追加した。

TypeScriptビルドと対象11件、Pythonの対象9件が通過した。合成したStudio形式の `globalTools` を読み取り、元文書・ZIPの完全バイト、異なる版の未検出と、依存未確認の拡張を含むScale保存の拒否を確認した。次はStudio自身が保存した実例と実コンピング情報で照合する。プラグイン状態の再適用と実製品の保存往復は未検証。

## 2026-11-28 — ルーティング専用Productionを伴うScale追加保存

両SDKで、ベロシティ保存で検証済みのCompanion検査と再束縛をScale保存にも適用した。Track・Masterのみのルーティング専用Production 0.7.0では、ScoreのハッシュとManifestのProduction文書ハッシュを更新し、その他のProductionバイトと素材を保持する。SDK APIリファレンスとOSTF Tools草案を更新した。

TypeScriptビルドと全56件、Python全45件が通過した。合成Productionのバイトとハッシュを照合し、固定例03〜05では対象外のCompanionによる拒否を確認した。次工程として、Studioの `src/ui/OstfpPreview.cpp` で `globalTools` がProductionの名前空間付き `hostData[].data` に保存・復元されることを確認した。次はこのデータの保持を両SDKで検証する。実製品の保存往復は未検証。

## 2026-11-28 — 採用Takeの候補からOSTFP再読み込みまでの共通試験

`sdk/fixtures/tool-adopted-velocity-cases.json` にStudioの所有区間を模した試験例を追加した。Section範囲の解決、Clip内Tick 320からScore Tick 800への変換、採用Takeの選択、プレビューの所有者から直接Clipへの書き込み先対応を経て、両SDKでCore・OSTFPの一括保存を検査する。選択外Noteとパッケージ内の素材の保持も確認する。

TypeScriptビルドと全56件、Python全45件が通過した。次はStudioの実コンピング情報を試作APIへ対応付け、Scale保存でルーティング専用Productionを再束縛できる条件を精査する。今回の共通例は合成データで、Studio製品と第三者DAWの往復は未検証。

## 2026-11-28 — 採用Takeの提案をClip一括編集に変換

両SDKに、所有者付きの選択候補と提案をホストが指定した直接Clip書き込み先へ振り分けるAPIを追加した。同じ書き込み先の変更を一件のClip編集にまとめ、候補にないNote、元値の不一致、書き込み先の欠落、同じ宛先Noteの重複を拒否する。試作では書き込み先でも同じNote IDを要求し、既存のCore/OSTFP一括保存が実際の所有と元値を再照合する。

TypeScriptビルドと対象11件、Pythonの対象9件が通過した。異なるTakeの同じNote IDを異なるClipに振り分け、一方の宛先を省略した場合と両方を同じ宛先Noteに向けた場合を拒否した。次はStudioに近い採用Takeの実例を用い、候補解決から保存・再読み込みまでを一続きの適合試験にする。実製品との往復は未検証。

## 2026-11-28 — 採用Takeの所有区間と編集候補Noteの照合

両SDKで、採用区間をTrack・Clip・Takeの組に対応するNote一覧と照合し、始端順の編集候補を返すAPIを追加した。Note ID、発音開始Tick、変更前の値と計算用の値を既存の範囲解決APIで取得し、所有者と区間を結果に保持する。仕様とAPIリファレンスに組み込み手順を記載した。

TypeScriptビルドと対象11件、Pythonの対象9件が通過した。同じNote IDが別Takeにある場合も元値が混同されないこと、一覧の欠落や重複を拒否することを確認した。次は候補と書き込み可能な直接Clipの対応を検証し、Studioの採用Takeから一括保存候補まで接続する。実製品の編集往復は未検証。

## 2026-11-28 — 採用Takeをまたぐ編集範囲の分割

Studioの `src/ui/SectionToolEdits.cpp` が採用区間の切り替わりを扱う経路を参照した。ホストが渡したTrack・Clip・Takeの所有区間から、要求範囲を半開区間ごとに分割するAPIを両SDKに追加した。区間内の欠落・重複は診断を返す。OSTF Tools草案とAPIリファレンスに例を記載した。

TypeScriptビルドと対象11件、Pythonの対象9件が通過した。入力順に依存しない分割、両端の切り詰め、切替TickのNoteが次の区間にだけ入ること、欠落と重複の診断を確認した。次はStudioの採用Take情報からこの入力を作り、区間ごとのNote一覧を一括保存APIのClip所有者へ接続する。実製品のコンピング・保存往復は未検証。

## 2026-11-28 — Chord・Sectionのベロシティ編集範囲

固定Core 5.4.0の `$defs/chord`、`$defs/section` とStudioの `src/ui/SectionToolEdits.cpp` を参照した。両SDKでChord・SectionのIDからScore Tick範囲を解決し、任意の編集可能範囲と交差させる公開APIを追加した。OSTF Tools草案とSDK APIリファレンスに契約を記載した。

TypeScriptビルドと対象10件、Pythonの対象8件が通過した。Section全体、Chordとホスト範囲の交差、終端を含めないNote抽出、交差なし、重複IDを照合した。次工程の調査で、Studioは採用区間をまたぐ場合に複合ターゲットを返すことを確認した。次はこの範囲を明示的なTakeとClip所有者に対応付ける。実製品との往復は未検証。

## 2026-11-28 — 複数ClipのOSTFPベロシティ保存

両SDKにOSTFP 1.4一括保存APIを追加した。既存のCompanionレビューと元ZIP照合を通し、全Clipの変更を検証してから最終Scoreの識別子をManifestに反映する。ローカル素材を保持し、保存候補を再検査する。OSTF Tools草案とAPIリファレンスへ対応範囲を記載した。

TypeScriptビルドと全54件、Python全43件が通過した。2つのClipの変更を再オープンし、元の素材と期待するScoreの完全バイトを照合した。元ZIPの不一致と2つ目のClipの元値不一致を拒否した。次工程としてStudioの `src/ui/SectionToolEdits.cpp` を確認した。ChordはScore内のIDとstart/duration、Sectionは選択したSectionのTick範囲に対応する。複数の採用Take区間が交差する場合があるため、範囲解決と採用Takeの選択は別に検証する。実製品との往復は未検証。

## 2026-11-28 — 複数Clipのベロシティ編集候補

TypeScriptとPythonに、選択時のCore完全バイト識別子を照合し、複数のTrack/Clip所有者の直接Noteを一つの候補にまとめるAPIを追加した。各Clipは既存の明示選択・元値検証を通る。同じ所有者の重複や途中の失敗は、候補を返さず拒否する。OSTF Tools草案とAPIリファレンスを更新した。

TypeScriptビルドと対象9件、Pythonの対象7件が通過した。2つのClipの編集、変更済みScoreでの再試行、2つ目のClipの元値が異なる場合、同じClipの重複を照合した。Pythonの初回実行で未定義の戻り値型参照を検出し、型注釈の遅延評価で修正した。次はOSTFPの保存経路へ接続し、StudioのChord・Section区間と照合する。実製品でのUndoと複数Clip保存の往復は未検証。

## 2026-11-28 — Studio向けベロシティ編集範囲の解決

Studioの `src/ui/TrackTools.cpp` で使う発音開始TickとTake選択に合わせ、ホストが解決した半開のScore Tick区間と明示選択から、編集候補を返すAPIを両SDKに追加した。未設定の元値はnullで保持し、計算用の既定値は引数で指定する。仕様とAPIリファレンスを更新した。

TypeScriptビルドと対象8件、Pythonの対象6件が通過した。始端の受理、終端の除外、空の明示選択、別Takeの未知IDの拒否、元値nullと計算値96の分離を確認した。Chord・Section自体の区間解決はホストの責務とした。次は複数Clipへまたがる提案の一括確定と、Studio側の区間対応を検証する。実製品での編集往復は未検証。

## 2026-11-28 — OSTFP 1.4のScale追加保存

両SDKに、元ZIPの識別子を照合してScaleを追加し、ManifestのScore SHA-256を更新する公開APIを追加した。既存の再梱包・再検査経路を利用し、ローカル素材を保持した。Companion文書を持つ入力は、依存の更新規約を策定するまで拒否する。外部素材、Manifestのメタデータ・拡張にも既存のScore編集制限を適用する。

TypeScriptビルドと全52件、Python全41件が通過した。再オープンしたScoreと素材の完全バイト、古いZIP識別子の拒否とルーティング専用Productionを伴う入力の拒否を確認した。次工程としてStudioの `src/ui/TrackTools.cpp` を調査し、発音開始Tick、編集中のTake、プロジェクトと改訂の扱いを開発計画へ追記した。Studioの計算用の既定値96と、元値の未設定を保持する共通APIの照合を進める。実製品の往復は未検証。

## 2026-11-28 — 利用先優先のAPI順序とCoreへのScale保存

Studioのコミット `d6cb481` と作業ツリーを調査した。Scale同期とNote・Chord・Section・Take別ベロシティ編集を先行対象とし、ノート分割、グローバル・オーディオスコープ、OSTFP内のグローバルツール状態は実装中のAPI候補としてM6開発計画に記録した。利用先の実装済み・実装中の操作を先に進める。

TypeScriptとPythonに単体CoreのScale保存APIを追加した。元ScoreのSHA-256と長さを確認し、`harmony.scales` への挿入箇所以外のバイトを保持する。PythonではJSON数値の内部表現を整数へ正規化し、追加するScaleのバイト列を両SDKで揃えた。TypeScriptビルドと全52件、Python全41件が通過した。次はOSTFPのScale保存、Studioが利用するベロシティ対象範囲、実装中のツール状態との照合を進める。Studio製品との往復は未検証。

## 2026-11-28 — Scale追加提案の改訂・競合検査

TypeScriptとPythonに、ホストが保持する改訂と現在のScale配置一覧を使って追加候補を検査する公開APIを追加した。既存IDとの衝突と、追加を含む区間重複を拒否する。既存Scale同士の関係は変更しない。OSTF Tools草案とSDK APIリファレンスに、確定時の改訂確認も記載した。

TypeScriptビルドと対象7件、Pythonの対象5件が通過した。接する区間は受理し、1 tickの重複、ID衝突、改訂の不一致を拒否した。次はCoreの元バイトを保持する保存経路と、保存時の改訂ガードを実装する。Scaleの実ファイルへの適用とVST3経由の製品往復は未検証。

## 2026-11-28 — Scale Editorの和声範囲と追加提案

固定Core 5.4.0の `schema/ostf-5.4.0.schema.json` の `$defs/scale` と `spelledPitchClass` を参照した。書き込み可能な半開Tick区間と、その区間に重なる和声文脈をホストが渡す試作契約をOSTF Tools草案に記載した。TypeScriptとPythonの公開APIで、標準Scaleの必須項目だけを持つ追加配列の形式と範囲を検査する。Coreの継承スキーマは変更していない。

TypeScriptビルドと対象7件、Pythonの対象5件が通過した。区間終端に一致するScaleを受理し、1 tickの範囲超過、主音の間隔0を含まない配列、重複IDを拒否した。次は、現在の改訂・既存Scaleや参照との競合をホスト側で照合し、追加を確定する経路を実装する。置換・削除、個別targets、VST3経由のScale提案、実製品の編集往復は未実装または未検証。

## 2026-11-28 — ベロシティ提案を取得するVST3試作ABI

OSTF Tools草案に改訂1の提案用IID、選択スナップショットのJSON、ホスト所有の出力バッファ規則を追加した。C++ SDKの `readVelocityProposal` と匿名Windows VST3を実装した。最小ホストでは想定する選択で2件の提案を取得し、別の選択では `kResultFalse` を確認した。

LLVM-MinGWで匿名モジュールとホストを再構築した。オフライン配布検査は終了コード0で、両SDKがネイティブVST3から得た提案を検査し、保存したOSTFとOSTFPを相互に再読み込みしてScoreの完全バイトを照合できた。実製品Velocity Shaperでの接続、DAWのUndo、Scale Editorの提案契約および実製品往復は残作業。

## 2026-11-28 — ベロシティ提案の試作JSON契約

OSTF Tools草案に、Note ID・変更前の値・変更後の値を持つ、最大65,536バイトの変更配列を定めた。TypeScriptとPythonに公開デコーダーを追加した。重複するNote IDやツールが追加した改訂情報を拒否し、ホストが保持する選択と改訂は既存の確定経路で照合する。SDK APIリファレンスに使用例を記載した。

TypeScriptのビルドと全51件、Pythonの全40件が通過した。匿名Windows VST3を指定したオフライン配布検査でも、両SDKがJSON提案をデコードし、OSTFとOSTFPを相互に再読み込みできた。次はこのデータ契約を運ぶVST3の編集インターフェースと、対応Studioビルドでの編集往復を検証する。

## 2026-11-28 — Windows VST3プローブのロード・初期化診断

`sdk/cpp/tests/tools_vst3_loader_win.cpp` のロード、初期化、終了処理を明示的な呼び出しに置き換えた。従来はアサーション無効時にこれらの処理が省略され得た。ロードやライフサイクルの失敗を非対応プラグインの結果と区別し、OSTF Tools草案とC++ SDK READMEに記載した。

LLVM-MinGWとJUCE 9.0.5同梱のVST3ヘッダーで `NDEBUG` ビルドを行った。匿名モジュールは対応1件・通常1件で成功し、存在しないモジュールはWindowsエラー126と終了値4を返した。既存のStudio製Scale EditorとVelocity Shaperはロードできたが、共通IID照会で引き続き `tresult 1` を返した。次の実製品検証には共通IIDを公開するStudioビルドが必要となる。編集提案のVST3経由の受け渡しは未検証。

## 2026-11-28 — 配布SDK間のベロシティ編集往復

`tools/check_installed_sdk_clis.mjs` で、インストール済みのPython SDKにも同じScore、OSTFP 1.4、試験用提案を渡し、両形式を保存した。TypeScriptとPythonで相互に相手の出力を開き、Scoreの完全バイトが期待値に一致することを確認した。OSTFP保存時は両SDKで保存前照会の識別情報を使用した。

匿名Windows VST3プローブを指定したオフライン配布検証は終了コード0だった。能力交渉と既存の配布CLI検査も通過した。試験範囲をOSTF Tools草案とC++ SDK READMEに追記した。次はStudio製ツールで共通IIDの応答を確認する。実製品が提出する提案、スケール編集、第三者DAWとの往復は未検証。

## 2026-11-28 — 匿名VST3の操作交渉からホスト側保存まで

`tools/check_installed_sdk_clis.mjs` に、匿名Windows VST3の記述子で能力交渉した後、共通のベロシティ編集提案をTypeScriptホストから適用する検査を追加した。OSTF単体とOSTFP 1.4を保存し、再オープンしたScoreが両方とも期待した完全バイトに一致した。OSTFPでは保存前照会の識別情報を保存APIに渡した。OSTF Tools草案とC++ SDK READMEに、ホストが試験用提案を供給することを記載した。

匿名プローブを指定したオフライン配布検証が通過した。両SDKで能力交渉と既存CLIを検証し、保存往復はTypeScriptのインストール環境で実行した。実製品ツールがVST3経由で提案を提出する経路、スケール編集、およびStudioとの往復は未検証。次は共通IIDを公開するStudioビルドで発見を確認する。

## 2026-11-28 — インストール済みSDKでのVST3能力交渉

`tools/check_installed_sdk_clis.mjs` に、Windowsの匿名VST3プローブが返した記述子を両SDKへ渡す配布検査を追加した。npm配布物とwheelをオフラインで再構築して隔離インストールし、両SDKで改訂1の選択ノート向けベロシティ操作の合意と、`edit-transaction` がない場合の非適格を確認した。既存の配布CLI検査も通過した。再実行方法をC++ SDK READMEに記載した。

Studio側の調査では現行ソースに共通IIDの公開を確認できなかった。この工程はOSTFリポジトリ内で実施した。次はStudio側で共通IIDを公開するビルドを用意し、操作交渉と編集往復を確認する。

## 2026-11-28 — VST3能力記述子のSDK検証

TypeScriptとPythonに、発見で受け取った能力記述子をUTF-8 JSONとしてデコードし、65,536バイト上限、改訂と操作・対象・必須機能の型を検査する公開APIを追加した。既存の能力交渉に検査済みデータを渡せる。OSTF Tools草案とSDK APIリファレンスに契約を記載した。

TypeScriptビルドと対象6件、Python 3.13.9の対象4件が通過した。Windowsの匿名VST3プローブが出力した記述子をTypeScriptで検証し、改訂1の選択ノート向けベロシティ編集を交渉できた。実製品の共通IID実装、再ビルドおよび編集往復は未確認。次はStudio側の対応ビルドで同じ経路を検証する。

## 2026-11-28 — VST3プラグイン側の記述子応答

C++ SDKに `writeToolDescription` を追加し、共通IIDで取得したインターフェースから能力記述子を返す手順を、OSTF Tools草案と `sdk/cpp/README.md` に記載した。必要サイズの照会、容量不足時の無書き込み、正確な長さのコピー、引数・サイズの拒否をインプロセス試験で確認した。LLVM-MinGWとJUCE 9.0.5同梱ヘッダーで匿名VST3を再構築し、Windowsホストがツール1件と通常コンポーネント1件を識別した。

次は別リポジトリのStudio製VST3コンポーネントで共通IIDと記述子応答を接続する。今回の試験は匿名モジュールを対象とし、Studio製品の再ビルド、操作交渉、編集往復は未実施。

## 2026-11-28 — VST3発見診断の段階別表示

`sdk/cpp/include/ostf/tools_vst3_draft.hpp` とWindowsプローブで、IID照会、記述子のサイズ取得、コピーを区別できるようにした。IID照会時の `kNoInterface` は通常の非対応とし、記述子取得中に同じ値が返る場合は取得エラーとする。この扱いをOSTF Tools草案に記録した。

LLVM-MinGWとJUCE 9.0.5同梱VST3ヘッダーでC++インプロセス試験とWindowsプローブをビルドした。インプロセス試験と匿名の実ロード試験は通過した。既存のWindows版Scale EditorとVelocity Shaperは、両方とも記述子取得の前の `queryInterface` で `tresult 1` を返した。Studioの現行ソースではScale Editorの既存ProjectScales用IIDが確認できた。次はStudio側のVST3アダプターに共通IIDを公開する経路を用意し、対応ビルドで操作交渉と編集往復を検証する。

## 2026-11-28 — Windows版StudioツールのIID照会

`sdk/cpp/tests/tools_vst3_loader_win.cpp` を改修し、VST3ファクトリのオーディオクラスを列挙して共通IIDを照会できるようにした。`--fixture` では試験用のツール1件と通常コンポーネント1件を引き続き要求する。Studio側の既存LLVM-MinGWとJUCE 9.0.5同梱VST3ヘッダーでビルドし、試験用モジュールが通過した。

ローカルのWindows版Scale EditorとVelocity Shaperはどちらもファクトリからオーディオクラスを生成できた。共通IIDで記述子を取得する処理は両方で `tresult 1` を返し、ツールとして検出できなかった。次はStudio側コンポーネントが草案のIIDを公開する経路を照合し、対応ビルドで操作交渉と編集往復を確認する。実製品編集は未検証。

## 2026-11-28 — Deflate圧縮した履歴スナップショット

`tools/check_native_draft_schemas.mjs` に、Python標準ライブラリでScoreだけをDeflate圧縮したOSTFP 2.0.0-draft.1の履歴例を追加した。両SDKで圧縮済みZIPの完全バイトと識別子を復元し、ZIP全体、展開後の合計、メンバー数の各上限で、等値の受理と1単位不足時の拒否を確認した。生成スキーマ、Ajv 2020、Python 3.13.9を指定した共通検証は終了コード0だった。D6-103に圧縮時の数え方を記載した。

次工程の調査で、Studio側にWindows版Scale EditorとVelocity ShaperのVST3バンドルがあることを確認した。現行の最小ホストは試験用の2クラス構成を固定で要求する。実製品バンドルのクラスを列挙して共通IIDを照会できるようにしてから、発見と編集往復を検証する。実製品バンドルのロードと編集往復は未実施。

## 2026-11-28 — 試作履歴スナップショットのZIP上限

`tools/check_native_draft_schemas.mjs` に、試作OSTFP 2.0.0-draft.1の履歴スナップショットを対象とした上限試験を追加した。外側の制限値を固定し、両SDKで内側ZIPの全体バイト数、展開後の合計バイト数、メンバー数の実測値を上限に指定すると復元できた。それぞれの上限だけを1下げると `SDK.RESOURCE_LIMIT` になった。D6-103とSDK APIリファレンスに境界条件を記載した。

生成スキーマ、Ajv 2020、Python 3.13.9を指定した共通検証は終了コード0だった。今回の履歴ZIPはstoredの試験例で、次は圧縮メンバーを含む履歴に同じ条件を適用する。実製品DAWとStudio製ツールの往復は未検証。

## 2026-11-28 — 履歴スナップショット復元の拒否条件

`tools/check_native_draft_schemas.mjs` の両SDK共通検証で、単体Core、OSTFP 1.4.0と宣言した履歴、試作版と宣言して実際は基準版ZIPを含む履歴を、スナップショット復元APIが `SDK.UNSUPPORTED_FORMAT` で拒否することを確認した。対応済みの試作ZIPは完全バイトで復元でき、対象外の履歴も外側のパッケージを開いた段階で保持できる。D6-103とSDK APIリファレンスを更新した。

生成スキーマ、Ajv 2020、Python 3.13.9を指定した共通検証は終了コード0だった。次は試作スナップショット復元のZIP上限を境界値で照合する。実製品DAWとStudio製ツールの往復検証は未実施。

## 2026-11-28 — D6-103履歴復元の形式・版対応表

`spec/6.0/DECISIONS.md` に、固定OSTFP 1.4.0の移行元とOSTFP 2.0.0-draft.1のスナップショットの復元経路を記録した。`tools/check_native_draft_schemas.mjs` に、同じ試作ZIPを両SDKのスナップショットAPIで完全バイト復元し、移行元用APIでは拒否する事例を追加した。生成スキーマ、Ajv 2020、Python 3.13.9を指定した共通検証は終了コード0だった。

次はスナップショットAPIに対する種別違いと版違いの拒否例を直接検証する。実製品DAWとStudio製ツールでの往復は未検証。

## 2026-11-28 — SDK配布物の保存前照会とD6-103履歴照合

`tools/check_sdk_distribution.mjs` でnpmとwheelを再構築し、隔離環境にオフラインでインストールした。Node 24.19.0、TypeScript 5.9.3、Python 3.13.9、setuptools 77.0.3を使用した。両SDKの公開APIで、同じOSTFP 1.4から同一のSHA-256・長さと空のレビュー結果を取得した。Validator、PCM監査、抽出、移行、Render監査、復元および既存出力の保護も配布CLIで通過した。初回は既存ビルド依存の読み取り制限、次は追加テストのPython上限引数の順序で失敗した。アクセスを承認済みの実行に切り替え、上限はキーワード引数に修正して再実行した。

`sdk/API_REFERENCE.md` とStudio連携仕様に保存前照会の使用例とホストによる書き込み時の改訂確認を記載した。D6-103は、外側の履歴識別子の検査と、復元時の内側ZIPの独立した形式・版・上限検査を明文化した。次は復元経路ごとの対応版と適合テストの対応表を詰める。実製品DAWとStudio製ツールの往復検証は未実施。

## 2026-11-28 — OSTFPベロシティ編集の保存前照会

`spec/6.0/OSTF_TOOLS_DRAFT.ja.md` と `sdk/API_REFERENCE.md` にOSTFP 1.4の保存前照会を追加した。TypeScriptの `inspectOstfpVelocityEditScope` とPythonの `inspect_ostfp_velocity_edit_scope` は、保存と共通のCompanion判定を使い、アーカイブ識別情報、Manifest全体の再確認フラグ、文書ごとの理由を返す。保存時には対象選択と変更前の値を再検証する。

TypeScriptのビルドと全50件、Pythonの全39件が通過した。ルーティング専用の合成例と固定5.4.0例03〜05のレビューを照合した。`spec/6.0/STUDIO_INTEROPERABILITY.ja.md` にホスト側の使用手順を追加した。次はインストール済み配布物からの公開API確認とD6-103の履歴資料の照合を進める。実製品DAWとStudio製ツールの往復検証は未実施。

## 2026-11-28 — OSTFPベロシティ編集を阻む文書の診断

固定5.4.0の例03・04・05と `docs/PACKAGE_AND_MIGRATION.md` のRenderer代替の規則を参照した。両SDKの保存APIが `SDK.UNSUPPORTED_FORMAT` とともに、確認が必要な文書・役割・理由をManifest順に返すようにした。例03のExpression、例04のデバイス・Audio Region・DSP、例05の保持レンダー代替と補足文書を共通ベクトルで照合した。

TypeScript 5.9.3のビルドと対象5件、Python 3.13.9の対象3件が通過した。対応済みのルーティング専用Productionは従来どおり保存できることも確認した。配布物の再構築、既存レンダーの再発行・再レンダリング、実製品VST3の検証は未実施。

次は診断を保存前の読み取り専用照会で取得できるか検討し、Studioで説明と確定操作を分離できるようにする。

## 2026-11-28 — OSTFPベロシティ編集でルーティング専用Productionを再束縛

固定5.4.0のProduction 0.7.0のScore参照を確認した。両SDKのOSTFP 1.4編集経路で、TrackとMasterのみ、デバイス・センドや他のCompanionを持たないProductionに対応した。変更後のScore SHA-256をProductionに反映し、変更したProductionのSHA-256をManifestに更新する。素材は同一バイトを保持する。

同じ構成の合成例でProductionのScore pin以外のバイトと素材を保持することを両SDKで確認した。固定例03・04・05ではExpression、Portable DSP、保持Renderer代替を伴う構成を拒否した。例04・05は試験の展開上限を固定例に合わせて再実行した。TypeScript 5.9.3のビルドと全50件、Python 3.13.9の全39件が通過した。次はProductionの実行時デバイスと既存レンダー、ExpressionとDSPについて、更新の可否と必要な証拠を明確にする。

## 2026-11-28 — トップREADMEを英語・日本語で提供

既定表示のREADMEを英語化し、日本語版 `README.ja.md` と相互にリンクした。既存の支援先とGitHub Issuesへ進めるリポジトリ内のSVGボタンを両ページの冒頭に配置した。

## 2026-11-28 — GitHubトップREADMEを規格開発の案内に更新

OSTF 6.0の策定中であることと、API・SDKの並行開発をREADMEに記載した。現行の規格草案、SDK資料、Studio連携資料への導線を整備し、OSTF Studioと同じBuy Me a Coffeeの支援先と、OSTFリポジトリの公開Issuesへの問い合わせリンクを掲載した。

## 2026-11-28 — CompanionのないOSTFP 1.4へ選択ベロシティを保存

両SDKで既存のパッケージ編集経路を使い、CompanionのないOSTFP 1.4の選択Clip Noteにベロシティ変更を書き出すAPIを追加した。元ZIPの識別子、対象Noteの元値、出力のScore SHA-256を照合し、素材の実バイトを保持する。出力ZIPを読み直して返す。元ZIPの識別子が古い場合と、再束縛条件が未確定のCompanionを持つ場合を拒否する。

共通Core例からパッケージを組み立て、編集済みScoreの期待値、ManifestのScore pin、素材、古い原本の拒否を両SDKで確認した。固定例03でCompanionの拒否を確認した。TypeScript 5.9.3のビルドと全50件、Python 3.13.9の全39件が通過した。実製品VST3、OSTFP 6.0試作、配布物の再構築は未実施。

次はProduction、Expression、Portable DSPのどの条件で演奏の変更が依存データに影響するか、固定例ごとに整理する。D6-103の履歴再発行の証拠整理も継続する。

## 2026-11-28 — 単体Coreベロシティ編集をPythonに実装

Pythonにも、選択された直下Clip Noteの元値・ベロシティ範囲・deviationの終点を照合し、対象トークンだけを更新する公開APIを追加した。TypeScriptとPythonで共通の入力・期待出力を使い、5.4.0と6.0試作の完全バイト、5.4.0のファイル保存と再読み込み、古い元値での再適用拒否を確認した。未選択Noteの指数表記を保存する。Node 24.19.0のTypeScript対象4件とPython 3.13.9の全38件が通過した。

OSTFPの保存ではScoreからアクティブ文書へ依存pinを再照合する条件を草案に記録した。次は既存のパッケージ編集処理を参照し、対応できるCompanion構成から確定と再束縛を検証する。TakeGroup、実製品VST3、Studio実機と配布物の再構築は今回未実施。

## 2026-11-28 — 選択ベロシティを単体Coreに保存して読み戻す

Studio固有メタデータを使わないCore例を用い、TypeScriptに直下Clip Noteのベロシティを書き出す処理を追加した。対象Track・Clip・Noteと元値を照合する。指定済みの値はトークンの置換、未指定の値は標準フィールドの挿入で更新し、未選択ノートの指数表記を含む他のバイトは保持する。

TypeScript 5.9.3のビルドと全49件が通過した。固定5.4.0の出力を一時ファイルへ保存して読み戻し、試作Coreの出力も比較した。元値の古い再適用を拒否した。Pythonの対応、実製品VST3、第三者DAW実機、TakeGroup・OSTFPの保存、配布物の再構築は未実施。

次はPythonでも同じCore編集結果を生成する経路と、OSTFPでScore変更時に依存pinを照合する条件を整理する。D6-103の履歴再発行も残っている。

## 2026-11-28 — Windowsの最小ホストで試験用VST3を実ロード

StudioをリンクしないC++の試験モジュールとWindowsローダーを追加した。Clang 23.1.6とJUCE 9.0.5に同梱されたSteinbergヘッダーで別々に静的リンクし、ローダーからWindowsモジュールを開いて `GetPluginFactory` を呼んだ。ファクトリーの2クラスを生成し、共通IIDに対応する1クラスから候補宣言を取得し、通常クラスを除外した。参照解放・アンロードまで通過した。

試作の発見ABIの確認であり、DAWのバンドル検索、演奏バス、VST3経由の編集・Undo、実製品の動作、配布物の再構築は未実施。次は第三者Scoreの標準Coreへの編集確定・保存往復を独立した入力で検証する。D6-103の履歴再発行の証拠整理も残っている。

## 2026-11-28 — OSTF ToolsのVST3発見ABIをC++で試作

`sdk/cpp/include/ostf/tools_vst3_draft.hpp` に試作IID、`FUnknown` の呼出規約に従う発見インターフェース、上限付きのホスト側読み取り処理を実装した。UTF-8能力宣言の上限、バッファの所有、サイズ照会、容量不足時の扱いを草案にも記載した。

Clang 23.1.6とJUCE 9.0.5に同梱されたSteinbergヘッダーで、Studio本体をリンクせずC++17の試験をビルド・実行した。成功時のコピー、長さの不一致、65536バイト超過、未対応IID、参照解放を確認した。初回の動的リンクでは実行時DLLが不足したため、静的リンクで再実行した。VST3モジュールの実ロード、実製品の編集確定、配布物の再構築は未実施。

次は試験用VST3モジュールと最小ホスト間の発見、それから第三者作成Scoreの編集・保存往復を確認する。D6-103の履歴再発行の証拠整理も残っている。

## 2026-11-28 — OSTF Toolsの能力交渉を両SDKで照合

Pythonの公開入口に能力交渉と試作IIDを追加した。TypeScript側は同じ操作IDを一度返すよう変更し、草案とStudio連携仕様を更新した。最大共通リビジョン、対象範囲、ホストの必要機能、重複操作ID、共通版の欠落を共通JSONの6ケースで照合した。TypeScript 5.9.3の正式ビルドと対象3件、Python 3.13.9の対象1件が通過した。ネイティブVST3、Pythonの編集トランザクション、配布物の再構築は未実施。

次はC++の発見ABIと、第三者作成Scoreの編集結果の保存往復を進める。D6-103の履歴再発行の証拠整理も残っている。

## 2026-11-28 — Studio向け連携仕様と対応状況を公開ブランチに収録

`spec/6.0/STUDIO_INTEROPERABILITY.ja.md` を追加した。固定5.4と6.0試作の識別、SDK版、操作別の実装・検証範囲、Studio側が使用コミットと実際の結果を記録する書式をまとめた。Studio統合方針から参照できる。SDK実装とStudio側のソースは変更していない。

## 2026-11-28 — OSTF Toolsの選択ベロシティ編集を参照実装

固定5.4.0の `SDK_CONTRACT.md` の提案・確定とCoreのvelocity・velocityDeviationを参照し、TypeScriptに1 Takeを扱うインメモリホストを追加した。ホスト所有の選択、基準改訂、元値、保持するdeviationの終点を検査して保留し、確定時に再度改訂を照合する。1回のUndoで確定バッチを戻す。

TypeScript 5.9.3でビルドし、能力選択と編集の対象テスト2件が通過した。未選択ノート、別ホスト、競合、無効な終点、取消済み・消費済みハンドルを拒否した。ネイティブVST3、Python、永続化、Scale編集、実製品の往復は未検証。

次はC++の発見ABIとPythonの共通契約実装、および第三者Scoreを使った保存往復を進める。D6-103の履歴再発行の証拠整理も残っている。

## 2026-11-28 — 第三者DAWとStudio製ツールの受け入れ条件

第三者DAWが新規作成したOSTF・OSTFPで、Studio本体を介さず実製品のScale EditorとVelocity Shaperを直接使用する試験をM6に追加した。曲の作成元やStudio固有メタデータに依存しない。コードから確定したスケールをStudioで読み戻す試験、ベロシティ確定とUndo、OSTFPのツール構成の再オープンを定義した。実製品と無名のネイティブVST3の試験は未検証。今回の変更は仕様と受け入れ条件であり、動作確認済みなのは既存TypeScriptモックの能力選択まで。

## 2026-11-28 — OSTF Toolsの任意契約をM6へ追加

Studio側の `docs/OSTF_TOOLS.ja.md` を照合し、`spec/6.0/OSTF_TOOLS_DRAFT.ja.md` に能力交渉、VST3共通IIDの試作、選択編集と演奏処理、ホストの確定・Undo、Production Sessionの保存方針を記載した。固定5.4.0のSDK契約にある提案と確定の境界を使用する。TypeScript参照実装に試作IIDと能力選択を追加し、Studio非依存のモックホストでIID照会、版・操作・対象・必須機能の選択、未対応クラスの除外を検証した。TypeScriptのビルドと対象テスト1件が通過した。

次は編集トランザクションを共通契約に接続し、VST3のC++ ABIヘッダー、実バイナリの最小ホスト試験、Pythonでの対応範囲を段階的に整備する。ネイティブVST3での発見・確定・Undoは未実装、未検証。D6-103のGeneration・Reproducibility再発行の証拠整理は継続項目として残す。

## 2026-11-28 — 履歴ZIPを明示的に開く際の形式・版検査

例03からの移行結果に、識別子が実バイトと一致する非ZIP、宣言版と内部版が異なるZIP、復元対象外の版として宣言したZIPをそれぞれ格納した。両SDKは外側のパッケージを読み込み、アクティブ状態の5.4投影で省略した履歴IDを報告した。明示的な原本復元ではそれぞれ `SDK.INVALID_PACKAGE_HEADER`、`SDK.INVALID_MANIFEST`、`SDK.UNSUPPORTED_FORMAT` を返した。

Node 24.19.0、Python 3.13.9、Ajv 8.17.1の共通検査を実行した。SDK本体と配布物に変更はない。次はD6-103の残作業から、履歴へ退避したGeneration・Reproducibilityをアクティブ状態へ再発行できる条件を、利用可能な固定例と対応付ける。

## 2026-11-28 — 履歴ZIPの独立した上限と原本復元・投影を照合

固定5.4.0例03の移行結果でManifestの題名だけを変更し、同じOSTFPを両SDKに渡した。復元結果は固定例03と完全バイトで一致した。5.4への投影は現在の題名を保持し、出力Manifestから履歴と移行参照を外して、対象の履歴IDを報告した。外側の上限を維持したまま、履歴ZIPのアーカイブ長・展開長・メンバー数の各上限を個別に下げると、両SDKとも復元を `SDK.RESOURCE_LIMIT` で拒否した。

Node 24.19.0、Python 3.13.9、Ajv 8.17.1の共通検査を実行した。SDK本体と配布物に変更はない。次は、ハッシュと長さが正しい履歴メンバーでも、入れ子の形式や版の検証が必要となる操作を比較する。

## 2026-11-28 — D6-103の継承・所有・履歴・投影の対応付け

固定5.4.0の `docs/PACKAGE_AND_MIGRATION.md`、試作Manifestの差分台帳、既存の移行・投影・原本復元の実測をD6-103に対応付けた。Core単体を履歴に保存する例、そのIDを移行元に誤指定する例、履歴とアクティブ名がケースフォールド後に衝突する例を共通検査に追加した。Ajv 8.17.1は3件とも構造を受理した。Node 24.19.0とPython 3.13.9の両SDKはCore履歴を受理し、後者2件を `SDK.INVALID_MANIFEST` で拒否した。SDK本体と配布物の変更はない。

次は履歴内のZIPを開く際の独立した上限と、原本の復元・現在状態の投影を混同しない検査を共通入力で確認する。

## 2026-11-28 — 十進時間比較の対応版と正式採用条件

D6-104とSDKリファレンスに、対応版、数値の解釈、既存Generation Exchange 1.1との互換性を記録した。両SDKの公開試作APIは固定5.4.0と `6.0.0-draft.1` のScoreを扱い、別形式や未確定の正式版文字列 `6.0.0` は `SDK.UNSUPPORTED_FORMAT` で拒否する。正式版識別子が確定した時点で対応する検査例を追加する。

両SDKの共通検査で2つの対応版の受理と、別形式・未対応版の拒否を確認した。TypeScriptのビルドと45件、Pythonの36件、Ajv 8.17.1を含む共通検査が通過した。配布物の再構築は未実施。

次はD6-103の採用判断に向け、試作Manifestの履歴とアクティブな文書の責務、5.4への投影条件、検証済みの証拠を整理する。

## 2026-11-28 — 十進Visit時間比較の公開試作API

`compareDraftVisitDurationLimit` と `compare_draft_visit_duration_limit` をパッケージの公開入口に追加した。Scoreと選択済みOfferの原本、文書ごとのバイト上限、有限Visit・範囲を指定する。D6-104とSDK APIリファレンスに呼び出し例と診断を記載した。既存の固定Generation Exchange 1.1の相関・時間判定は従来どおり。

Node 24.19.0、TypeScript 5.9.3、Python 3.13.9、Ajv 8.17.1で、TypeScriptのビルドと45件、Pythonの36件、共通検査が通過した。同じ十進境界入力で試作と既存照合の判定差を確認し、公開入口の文書サイズ上限と上限フィールド欠落も検査した。

setuptools 77.0.3でPython wheelを、固定TypeScriptでnpm配布物を再構築し、隔離環境へオフラインでインストールした。両配布物の公開十進APIで0.96秒ちょうどの判定が通り、既存の配布CLI検査も成功した。配布物の識別情報はローカルの `artifacts/sdk-distribution-wB0YGq/verification.json` にある。

次はD6-104の十進比較について、公開試作の対応範囲と正式版で継承する互換性条件を整理する。

## 2026-11-28 — 厳密なVisit分割のテンポ境界と件数上限

固定5.4.0の区間切替時のテンポ再評価に沿い、十進時間比較のVisit経路に6つの共通入力を追加した。複数テンポの実時間0.97秒と上限直下、後半区間の開始テンポ欠落、最初のテンポ指定と同時に始まる部分範囲、128区間と129区間の境界について両SDKの判定が一致した。TypeScriptは選択範囲に最初に適用されるテンポを二分探索するよう改善した。

TypeScriptのビルドと45件のテスト、Pythonの36件、Ajvを含む共通検査が通過した。既存の公開Offer照合への接続と配布物の再構築は未実施。

次は試作SDKで十進比較を明示的に選択する契約を策定し、既存の固定1.1 APIと区別できる呼び出し経路を実装する。

## 2026-11-28 — Visitとテンポマップを十進時間比較に接続

両SDKの内部試作で、ScoreのJSON検査を一度行い、元数値トークンの読み取りを再利用するようにした。固定5.4.0の有限VisitとGeneration 1.1の半開区間の規則に沿い、単一Visit内のPerformance Tick範囲からソース区間を選び、テンポ境界ごとに分割して厳密積算へ渡す処理を実装した。

両SDKの共通入力で、Visit全体の1.21秒、上限直下、部分範囲の0.605秒、Visit境界をまたぐ入力の拒否を確認した。TypeScriptの正式ビルドとAjvを含む共通検査を実行した。言語別の全テスト、配布物の再構築、公開Offer APIとの接続は未実施。

次はVisit内のテンポ変更、開始テンポの欠落、分割後の区間数超過をこの経路で個別に検証する。

## 2026-11-28 — 複数テンポ区間の厳密な時間積算

両SDKのD6-104試作を、選択済みの複数テンポ区間の時間積算に拡張した。最大128区間とし、既約の累計分子・分母と最終比較の交差積を2048ビットに制限した。共通入力で1.21秒の上限ちょうど、上限直下、累計の数値上限超過、区間数超過を検証した。TypeScriptの正式ビルドとAjvを含む共通検査を実行した。公開Offer APIの挙動と配布物は変更しておらず、言語別の全テストはこの工程では未実施。

次は複数回のJSON検査をまとめ、選択済み区間を一般のVisitとテンポマップから導く処理との接続を検討する。

## 2026-11-28 — 単一テンポ区間の厳密な時間比較

D6-104の試作として、TypeScriptとPythonのGeneration Exchange内部に、選択済みの単一テンポ区間の実時間を元のJSON数値から整数比で比較する処理を追加した。2048ビットを超える比較は `SDK.NUMBER_RANGE` を返す。既存の公開Offer比較は引き続き従来の数値解釈を使う。

固定Generation 1.1に基づく6入力で、両SDKの試作結果が独立した十進有理数演算と一致した。過大な交差積に対する両SDK共通の拒否例も通過した。TypeScript 5.9.3のビルドと45件、Python 3.13.9の36件、およびAjv 8.17.1を含む共通検査が通過した。配布物の再構築は未実施。

次は複数テンポ区間の積算にこの方式を広げ、累積演算の上限と診断を検証する。

## 2026-11-28 — 元のJSON数値を取得する十進比較基盤

D6-104の十進比較に向け、TypeScriptの `json.ts` とPythonの `_json.py` に、元のJSONから指定先の数値を整数比に変換する内部処理を追加した。既存JSON検査を経由し、スケールの上限を検査する。両SDKの共通入力で小数・指数表記、文字列・欠落パス、過大なスケールの6ケースを実行した。TypeScriptのビルドと共通検査を実行した。公開Offer APIへの接続と配布物の再構築は未実施。

次はこの整数比を用いて、単一区間の試作時間上限比較と、積算結果が演算上限を超える場合の診断を実装する。

## 2026-11-28 — Offerの十進数比較と既存SDKの互換性を評価

公開Offer照合と独立した十進有理数演算を、固定5.4.0のGeneration 1.1を基にした6入力で比較した。Node 24.19.0、Python 3.13.9、Ajv 8.17.1の共通検査が通過した。上限 `0.96` と、0.3 BPMで上限200秒の2例は、厳密な十進演算で上限ちょうどになり、現行両SDKでは `incompatible` となった。残り4例は一致した。

D6-104に既存1.1 APIの挙動を維持する判断と、試作6.0側で厳密比較を導入する場合の条件を記録した。SDK本体と配布物に変更はない。次は元のJSON数値トークンを限定して取得する処理と、数値演算の上限・診断の設計を進める。

## 2026-11-28 — 分数BPMとOffer上限の数値境界を照合

固定5.4.0の `docs/COMPLETE_MANUAL.md` の時間演算とGeneration 1.1の `#/$defs/EngineOffer/properties/maxDurationSeconds` を参照した。187.5 BPMで750 Tickの0.25秒と隣接するbinary64上限、および62.5 BPMで960 Tickの24/25秒を挟む2つのbinary64上限を、公開Offer照合で比較した。Node 24.19.0、Python 3.13.9の両SDKで5ケースが一致し、Ajv 8.17.1を含む共通検査が通過した。

十進表記 `0.96` が現行SDKで同じ表記の数学的な秒数より小さい上限となる事例をD6-104に記録した。SDK本体や配布物は変更していない。次はBPMと上限の十進数解釈を採る場合の既存挙動と互換性を、同じ入力で比較する。

## 2026-11-28 — テンポが欠けたVisit区間のOffer判定を統一

固定5.4.0の `docs/COMPLETE_MANUAL.md` の区間切替時のテンポ再評価を参照した。従来は、既知の区間が先に上限を超えると、後続区間のテンポ欠落を調べる前に `incompatible` を返し得た。両SDKは選択範囲に含まれる全区間の開始テンポを先に照合し、不明区間を含む場合は連結順によらず `unconfirmed` を返す。形式と公開APIの変更はない。

テンポが不明な区間が先頭・後方にある2件と、最初のテンポ指定と同じTickから始まる部分範囲を、両SDKの公開APIで確認した。Node 24.19.0、TypeScript 5.9.3、Python 3.13.9、Ajv 8.17.1で、TypeScriptビルドと45件のテスト、Pythonの36件、共通検査が通過した。配布物の再構築は未実施。

次は分数テンポを含む時間上限の精度と、両SDKの数値境界を照合する。

## 2026-11-28 — Offerの実時間をVisit内の複数ソース区間で照合

固定5.4.0の `docs/COMPLETE_MANUAL.md` のVisit連結・区間ごとのテンポ再評価と、Generation 1.1の半開区間を参照した。ソース順と逆の2区間を連結し、片方にテンポ変更を含めた例を公開Submit・Offer照合に追加した。Node 24.19.0とPython 3.13.9の両SDKで全体の1.375秒と部分範囲の0.75秒が上限と等しい場合に時間上限の指摘がなく、全体の上限を1.3749秒へ下げると `incompatible` となった。Ajv 8.17.1で試作Coreの構造を含む共通検査が通過した。SDK本体と配布物の変更はない。

次はソース区間の先頭でテンポを解決できない場合の判定を、固定規格と公開Offer照合で確認する。

## 2026-11-28 — Generation Exchangeの半開区間とVisit境界の検証

固定5.4.0の `schema/ostf-generative-music-1.1.schema.json#/$defs/PerformanceTickRange` の半開区間を参照した。公開SubmitとOffer照合の共通入力に境界の3件を追加した。Node 24.19.0とPython 3.13.9の両SDKで、Visit終端に接する範囲と次のVisitの始端から始まる範囲は、1 Tickより短い時間上限に対して `incompatible` となった。Visit境界をまたぐ範囲は `unconfirmed` と報告した。Ajv 8.17.1を含む共通検査が通過した。SDK本体と配布物に変更はない。

次はVisit内の複数セグメントとテンポ切り替えを含む範囲で、実時間の積算とOffer上限の境界を照合する。

## 2026-11-28 — D6-104の継承条項と両SDKのVisit検査を整理

固定5.4.0のCore有限Visit、文書別資源束縛、Generation Exchange 1.1のアンカーについて、継承元・検証済み挙動・残作業をD6-104に対応付けた。両SDKでは有限Visitの序数チェックを共通の検証コードに移し、試作セッション準備、固定0.7イベント位置検査、Generation Exchange範囲解決から利用するようにした。ファイルの構造と公開APIは変更していない。

TypeScript 5.9.3のビルド、TypeScript 45件、Python 36件が通過した。Node 24.19.0、Python 3.13.9、Ajv 8.17.1の共通検査で、公開Submitの連続序数の解決と欠番の未解決を再確認した。配布物はこの変更後に再構築していない。

次はGeneration Exchangeの非ゼロPerformance Tick範囲がVisit境界に接する場合と、境界をまたぐ場合の固定規格とSDKの判定を比較する。

## 2026-11-28 — Visit順序修正後のオフライン配布検査

`tools/check_sdk_distribution.mjs` をNode 24.19.0、TypeScript 5.9.3、Python 3.13.9、setuptools 77.0.3で実行した。npmアーカイブとPython wheelを再構築し、隔離環境にオフラインでインストールした。両CLIでValidator、PCM監査、抽出、移行、Render監査、復元、既存出力の非上書きを確認した。ローカルの `artifacts/sdk-distribution-UzNTIV/verification.json` に配布物の識別情報がある。

次はD6-104の時間・参照の採用判断に向け、固定5.4.0からの継承条項と、実装・検証を終えた範囲を対応付ける。

## 2026-11-28 — Generation Exchangeの公開Submit検査でVisitの欠番を照合

固定5.4.0例10・11を基に、Visitを2件持つScoreのスナップショット、Requestと親OSTFPを作り、変更したバイトの識別情報を再計算した。同じZIPとSubmitをTypeScriptとPythonの公開APIに渡した。配列順の序数が `[1, 0]` のとき、序数0のVisitの挿入アンカーは `resolved`。後続Visitだけを序数2に変更すると、同じアンカーを両SDKが `unresolved` と報告した。Node 24.19.0、Python 3.13.9、Ajv 8.17.1の共通検査が通過した。SDK本体の変更と配布物の再構築はない。

次はVisit順序修正を含むnpmとPython wheelを構築し、隔離環境にインストールしたCLIの検査を再実行する。

## 2026-11-28 — Visit序数をCore移行とGeneration Exchangeで照合

固定5.4.0 Coreの連続するVisit序数の規則に合わせ、両SDKのGeneration ExchangeがPerformance Tick範囲を解決する際、Plan内のVisit数以上の序数を拒否するようにした。これにより、既存の欠落・重複検査と合わせて連続する序数だけを使う。

配列順と序数順が異なる5.4 Coreを共通入力として、両SDKで6.0試作への移行と5.4への投影を実行した。配列順と序数を維持し、投影元の5.4バイトを完全に復元した。TypeScriptの正式ビルドと45件、Pythonの36件、およびAjvを含む共通検査が通過した。Generation Exchangeの範囲検査に対する専用の拒否ケースと配布物の再構築は未実施。

次はGeneration Exchangeの公開APIを経由して、序数に欠番がある入力で範囲が未解決となることを両SDKで照合する。

## 2026-11-28 — セッションのVisit順序を固定Coreと整合

固定5.4.0の `#/$defs/performanceVisit` と `docs/COMPLETE_MANUAL.md` の連続序数・順序規則を参照した。両SDKの試作セッション準備と固定0.7イベント位置検査は配列順を使っていたため、`ordinal` の欠落・重複・範囲外を拒否し、序数順で位置を計算するよう修正した。パッケージの一般読み込みに新しい検査は追加していない。

TypeScriptの正式ビルドと45件のテストが通過した。その後に追加した序数の拒否3件もTypeScriptの対象テストで通過した。Pythonは拒否例を含む36件が通過した。双方の既存セッションテストで配列順を入れ替え、従来の座標の期待値を維持した。例の追加Visitにも序数を付け、Ajvによる固定0.7イベントの再発行検査を含む共通検査が通過した。配布物の再構築は未実施。

次は他のPerformance Tick計算経路と、世代間の移行で序数を保持する条件を照合する。

## 2026-11-28 — 同じ資源IDを持つCoreとExpressionの束縛を照合

固定5.4.0の `docs/PACKAGE_AND_MIGRATION.md` の文書別資源束縛を参照した。CoreとExpressionに同名の資源IDを宣言し、別々の素材を持つ試作OSTFPを組み立てた。両SDKがそれぞれの素材の完全バイトを返した。CoreのパスにExpression用の束縛種別を付けると、Ajv 8.17.1はManifestの構造を受理し、Node 24.19.0とPython 3.13.9のSDKは双方とも `SDK.INVALID_MANIFEST` で拒否した。SDK本体と配布物に変更はない。

次は、以前の共通入力で判明したVisitの `ordinal` の欠落について、固定Coreスキーマ、試作セッション準備、旧版の読み込みと検証の境界を確認する。

## 2026-11-28 — 共有素材と束縛の重複を照合

固定5.4.0の `docs/PACKAGE_AND_MIGRATION.md` に沿って、異なるExpression資源IDから同一の素材を解決する場合と、同じ束縛を2回記録する場合の共通入力を追加した。Node 24.19.0とPython 3.13.9の両SDKは共有素材の完全バイトを両IDから返し、重複を `SDK.INVALID_MANIFEST` で拒否した。Ajv 8.17.1を含む検査が通過した。SDK本体の変更はない。

次は同一資源IDを別の文書や異なる役割で使用したときの束縛スコープを確認する。

## 2026-11-28 — Expression資源の媒体型と長さを照合

固定5.4.0のExpression 1.0.0スキーマ `#/$defs/Resource` と例03を使用した。例03の移行結果から、正しい資源束縛、文書側の媒体型だけが異なる束縛、文書側の長さだけが異なる束縛を組み立てた。Ajv 8.17.1は3件のExpression文書の構造を受理した。Node 24.19.0とPython 3.13.9の両SDKは正しい束縛で素材の完全バイトを返し、残り2件を `SDK.INVALID_MANIFEST` で拒否した。SDK本体と配布物の変更はない。

次は複数資源から同じ素材を参照する場合と、同じ資源への束縛の重複を照合する。

## 2026-11-28 — Core資源束縛の解決とSHA-256照合

固定5.4.0 Coreの `#/$defs/resource` と素材束縛規則を比較した。CoreのURIとZIP内の素材パスが異なる共通ZIPで、両SDKの解決APIが同じ完全バイトを返した。CoreのSHA-256だけを変更すると、両SDKは `SDK.INVALID_MANIFEST` を返した。Node 24.19.0、Python 3.13.9、Ajv 8.17.1で確認した。SDK本体は変更していない。

生成CoreをAjvに通した際、従来の検査用Visitに必須の `ordinal` がないことが分かった。検査用入力を修正し、構造検査を通した。SDK側のVisit必須項目の網羅性は別途確認する。

固定Coreの資源形状には媒体型と長さがないため、次は両項目を持つExpression資源で文書側の値と素材の照合を検証する。
