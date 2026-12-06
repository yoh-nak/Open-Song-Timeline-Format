<a id="ostf-60-アーキテクチャ案--architecture-proposal"></a>
# OSTF 6.0 アーキテクチャ案

[![English](../../../../images/nav/lang-en.svg)](../../../en/spec/6.0/ARCHITECTURE.md) [![日本語](../../../../images/nav/lang-ja.svg)](ARCHITECTURE.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/spec/6.0/ARCHITECTURE.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/spec/6.0/ARCHITECTURE.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../spec/6.0/ARCHITECTURE.md)



**ステータス: 作業提案 · このスタートアップによって本土6.0スケジュールが発行されていません**

## 1. 日本語概要

5.4 の現行 19 スキーマを個別に継承対象として固定する。6.0 開発では、ファイル形式、SDK の内部モデル、実際の音声・生成エンジン、アプリケーションの操作権限を分ける。最初の SDK は既存の 5.4 データを扱い、新しい 6.0 の保存形式が必要かどうかを実装から判断する。

この整理は、音楽情報を別の所有者へ無断で移すものではない。Core、Production、各 Companion の所有関係・参照先・時間・ハッシュに依存する規則は、元のバージョンのまま扱う。

<a id="2-layers-and-responsibility"></a>
## 2位レイヤーと責任

| 層 | 役割 | 初期作業 | 明確な境界線 |
|---|---|---|---|
| 規制情報源と登録 | 正確なファミリー/バージョンアイデンティティ、セマンティック、依存性、変更記録 | すべての19の現在のスケジュールと採択された規制テキストをインデックス | 計画版は、受け入れられた本文版ではありません。 |
| パッケージ・パッケージ I/O | オリジナルのバイト、変えられないリソースアイデンティティ、ZIP/メンバーアクセス制限 | 5.4 `.ostf` OSTFP 1.4 読書/保存 | Parsing はネットワーク、プラグイン、モデル、またはプレイバックを起動しない。 |
| セマンティックアダプター | ID/参考/時間/所有権のルール サポートされた正確な家族 | 基本的、明確で制限された生産/同伴解像度 | サポートされていない必要なコンテンツが表示され、保存されます。 |
| プロジェクト/編集モデル | 凍結されたプロジェクトビュー、別に所有するプロジェクト編集と原子一致の結果 | 1 限定編集後依存性の読み/保存 | 内部の快適性のオブジェクトは、静かに新しいワイヤー形式になることはありません。 |
| オプション作業 | リット変換、表現解釈、交換、生成アダプター、DSP実行 | 1 時点で宣言された行動を追加する | 入力、計画、結果、測定観測は異なる記録を残す。 |
| ホスト統合 | ユーザー/プロジェクト当局、ストレージポリシー、実行環境、UI、再生およびモデル/プラグインの利用可能性 | アダプター 限定および独立ホスト要件 | 即時または能力証明書は、製造当局に届かない。 |

実施は、あらゆる内部クラス構造を使用することができます。同じ観測可能な意味、バージョン化されたデータ、エラーカテゴリは、両方の言語の結びつきに生き残る必要があります。ベースラインSDK契約は、固定ABIではなく概念的です。

<a id="3-nineteen-current-schema-families"></a>
## 3位平成11年 現状の家庭

次の行では、保存されたソースの意味とプロジェクト6.0作業を説明します。彼らは **SDK サポートの要求**」スケジュール URL は、その識別の意味を維持します; 地元の解像度は、それぞれの URL が公にホスティングされていることを意味しません。リンクはベースラインボットストラップの後に利用できます。

| # | 現在の家族 | バゼル版 | 正確なソースシステム | 保存の意味 | 6.0 開発治療 |
|---:|---|---|---|---|---|
| 1 | コアスコア | `5.4.0` | [ostf-5.4.0.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-5.4.0.schema.json) | ソースタイムライン、調和、MIDI/ノート、文字/声、安定したエンティティ、既存の拡張所有権。 | 既存のオーナー/時計を保有する。新しい差別主義者を決定するのは、実際の先住民の変化が明らかになった後にのみ。 |
| 2 | 生産セッション | `0.7.0` | [ostf 生産セッション 0.7.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-production-session-0.7.schema.json) | オーディオソースの資産、地域、ルーティング、デバイス、自動化、Take/Comps、および明確なネイティブ/ポータブルレンダーの選択。 | デバイスのオーダーと1つの選択されたレンダーを保存します。自動エンジンやオーディオインターフェイスの実装はありません。 |
| 3 | 配布セッション | `0.7` | [ostf 配布セッション 0.7.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-distributed-session-0.7.schema.json) | 会議の権威、審査、実施義務及び確立されたメッセージ/州セマンティック。 | 輸送およびSDKアダプターは、セッション当局を置き換えることはできません。新しいバージョンは未分配。 |
| 4 | OSTFP マニフェスト | `1.4.0` | [パッケージ・マニフェスト 1.4.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-package-manifest-1.4.schema.json) | 正確なファミリー組み合わせ、先住民ドキュメントの役割、メンバーバイト、リソースリンク。 | 厳格な先住民 ZIP メンバー/パス/義務ルールを 5.4 に保つ。新しい組み合わせを明確に決める。 |
| 5 | プラグインコンテキスト | `1.4.0` | [ostf-plugin-context-1.4.schema.json を参照](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-plugin-context-1.4.schema.json) | Plugin コンテキストと継承されたサポートされた変異の許可リスト。 | 新しい一般的なSDK操作を通じて変異許可を拡大しないでください。 |
| 6 | 一般原始 | `1.0.0` | [ostf-common-1.0.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-common-1.0.schema.json) | 共有タイプ、安定した識別子および EntityRef ドメインはコア/モデル/ノート/生産/オーディオ。 | これはスケジュールリソースであり、先住民のプロフィール文書ではありません; 根差別者を追加しないでください。 |
| 7 | 音楽モデル | `1.0.0` | [音楽モデル1.0.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-musical-model-1.0.schema.json) | 独立した音楽団体とその核心所有者との関係。 | 現在の組み込まれた配置を保存し、権限のあるノート所有者を複製しないでください。 |
| 8 | 記譜 | `1.0.0` | [ノート1.0.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-notation-1.0.schema.json) | 合理的な評価時間、声、書面/音声関係、演奏された音楽へのリンク。 | ノートをMIDIチックに減らさず、またはパルシングからグラビング/OMRを主張しないでください。 |
| 9 | データ交換 | `1.0.0` | [オストフ・インタバル1.0.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-interchange-1.0.schema.json) | 変換出身、マッピング、正確な表現の間で宣言された損失。 | 新しい移住メタデータを提案する前に、実際の既存のレポート構造を使用します。 |
| 10 | オーディオモデル | `1.0.0` | [オーディオモデル1.0.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-audio-model-1.0.schema.json) | 音声表現、音響オブジェクト、非破壊的な編集計画セマンティック。 | 別々に保存されたプラン、実行可能な編集、ソース隔離および実際のレンダー。 |
| 11 | 特殊トラック | `1.0.0` | [ostf-special-tracks-1.0.schema.json スペシャルトラック](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-special-tracks-1.0.schema.json) | Lyric, vocal and chorus tracks references to canonical lyric/Voice owners. リリック、ヴォーク、コルス・トラックは、カノニック・リリック/Voiceの所有者への参照です。 | キャノニック所有権と明確な4.xプロジェクションを保有し、二重のリリック権威を有しない。 |
| 12 | 生産音楽 | `1.1.0` | [オストフ・ジェネラティブ・ミュージック 1.1.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-generative-music-1.1.schema.json) | 凍結申請、能力/オファー、完全な文脈、候補者、評価および採用史。 | アクティブ・ミュージック・ブロックにExpression/DSPを含み、オリジナルのリクエストと歴史のアイデンティティを保存します。 |
| 13 | 世代交換 | `1.1.0` | [ostf 世代交換-1.1.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-generation-exchange-1.1.schema.json) | 正確なリクエスト/プロジェクト資料、ターミナルステータスおよびキャンセルルルールを含む10のオペレーションの仕事交換。 | 輸送顧客はモデルではない。候補者の出版は、ホストの養子縁組とは異なります。 |
| 14 | 音楽表現 | `1.0.0` | [ostf ミュージカル・エクスペリエンス-1.0.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-musical-expression-1.0.schema.json) | 宣言された辞書、スケール/ユニット、分散曲線、解釈提案、紛争処理。 | 提案/採用の区別と正確な辞書の意味を保ち、普遍的な感情的測定はありません。 |
| 15 | 携帯 DSP | `1.0.0` | [ostf-portable-dsp-1.0.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-portable-dsp-1.0.schema.json) | 15 原始性、タイプ化処理グラフ、パラメーター、時計/状態/リセット、資源および数値セマンティック。 | グラフ読み手と処理エンジンは別々の能力を持っています; 参照エンジンは後で作業です。 |
| 16 | Reproducibility | `1.0.0` | [ostf 再生可能1.0.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-reproducibility-1.0.schema.json) | アーティファクト/環境/プロセスの説明、7つの独立した主張タイプ、実際または非実行の観察。 | 宣言、予想されるフィクション、測定を別々に保ち、歴史/自己ハッシュサイクルを避ける。 |
| 17 | 実施プロフィール | `1.0.0` | [ostf 実施プロファイル-1.0.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-implementation-profile-1.0.schema.json) | 7つの主なモジュール、5つの拡張モジュール、8つの独立したアクション、正確なバージョン、一貫したオファー。 | 限られた真実の主張を使用する; スケールまたは方法名は行動を実行しない。 |
| 18 | OSTF リットル | `1.0.0` | [ostf-lite-1.0.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-lite-1.0.schema.json) | 制限された入力、正確なコア拡張/欠陥/ID/時間および明示的な崩壊損失。 | Current Lite は Core 5.4.0 に拡張され、6.0 拡張ターゲットには別々に特定されたルールが必要です。 |
| 19 | 効率的な交換 | `1.0.0` | [ostf-efficient-exchange-1.0.schema.json を参照](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-efficient-exchange-1.0.schema.json) | 13 作戦 インベンチャー/チュンク/フラグメント/デルタ/ステージ/コミット プロトコル ステールベースおよびリトリー セマンティック | オリジナルのインベンチャー/プロポーズバイトとホストの原子性を保持し、フラグメントを完全なプロジェクトとして扱わないでください。 |

5つの内蔵の先住民プロファイル(音楽モデル、ノターション、交換、オーディオモデル、特別トラック)は、実際の内蔵所有者を保有しています。彼らの実施プロファイルファミリー名は根を追加しない `profile` その物体にフィールド。共通は共通のスケジュールリソースです。配布は、正確に既存のものを使用する。 `OSTF-Distributed-Session-0.7` アイデンティティ; 便利性のため、一般的なプロファイル/バージョンカップルに再書き込みされません。

<a id="4-three-identities-stay-separate"></a>
## 4位3 アイデンティティが分離

| 識別情報 | 何を識別するか | 影響 |
|---|---|---|
| エンティティアイデンティティ | 特定のノート、リリックユニット、クリップ、採取、リソース宣言またはその他の所有者 | 同等の値または同一のバイトは、別々のエンティティを合併しない。 |
| アーティファクトアイデンティティ | 正確なオリジナルドキュメント、資産、リクエスト、インベンチャー、またはZIPバイト | JSON を変換したり、ZIP を再圧縮したりするとバイトアイデンティティが変わります。 |
| 音楽国家アイデンティティ | 完全なアクティブオーナー、説明者アイデンティティと本物のリソースの閉鎖は、先住民のスナップショットルールに従って | 表現/DSP の変更は、スコアが変わらない場合でも要求を停止させることができます。 |

プロジェクト全体は、生産、転送、再生の歴史を保存することができます。ネイティブ・ストーリーフリー・ミュージカル・スナップショットには、実際のスコア、オプション・プロダクション、アクティブ・エクスプレッション/DSP、そして本物のミュージカル・リソースが含まれています。インスペクションフラグメントは、完全なプロジェクトでも、完全なミュージカルスナップショットでもありません。

SDKはこれらの見解を明確に模範化するべきである。新しく包装された同等のプロジェクトのために古いアーカイブの消化器を再利用する必要はなく、それらを先住民契約が排除する音楽的な変化としてのみ歴史を追加する必要もない。未知の必要な依存症は、完全なスナップショットを作成するために投げ捨てられません。

<a id="5-time-and-value-representation"></a>
## 5位時間と価値の表現

Retain Core integer ticks and PPQ, clip-local versus source-global coordinates, performance-plan visits, notation rational durations and audio sample frames. レタイン・コア・インテーガー・ティックとPPQ、クリップ・ローカル対ソース・グローバル・コーディネート、パフォーマンス・プラン・ビュー、ノートの合理的な期間、オーディオ・サンプルフレーム。変換には、ソース契約が許可する明確なマッピングおよび回転ポリシーが必要です。すべての時計をフラワーポイント秒またはグローバル4/4タイムラインに正常化しないでください。

演奏表現やDSPの値には、単位と尺度を明示します。正規化した意図の値をベロシティ・ゲイン・物理量として扱うには変換が必要です。MIDI音高、調律、音響上の基本周波数F0、表示する音名や記譜音高には、変換方法と対象範囲を指定します。どの場合にも使える単一の `pitch` 財産はこのスタートによって導入されます。

JSON Schemaの構造宣言は、契約の一部に過ぎません。クロスドキュメントのピン、閉鎖、範囲、フレームメタデータおよびステータス移行には、セマンティックな論理が必要です。1つの層のエラーは、別の層で成功した空の結果として隠されるべきではありません。

<a id="6-native-package-preservation"></a>
## 6位パッケージ保全

OSTFP 1.4 では、最初の未圧縮を保持します。 `mimetype` 正確なバイトを持つメンバー `application/vnd.ostf-project+zip`その後、 `manifest.json`毎回、次回の支払いが1回発表される。アクティブスコアとその実際の道からすべての説明者/リソースの結びつきを解決する; 従来のフィルネームは権威ではない。

保存作業は、触れていないオリジナルのバイトと曖昧なデータを保持します。意図的な再書き込みは、影響を受けたすべての先住民ピンの新しいバイトと更新を生み出します。ソースアーカイブと新しい結果は、まだ区別可能です。必要な未知のセマンティックは、ビートが保存される場合でも、忠実な完全な編集を防ぐことができます。

将来のパッケージバージョンの変更には、すべての先住民の家族の組み合わせ、メンバーのルール、リソースの役割、および古い読者の行動を指定する必要があります。新しいパッケージ版はここでは選ばれません。

<a id="7-sdk-api-organization"></a>
## 7位SDK API 組織

17 ベースラインの概念入り点は、5つの作業グループを構成します。

| グループ | 入場ポイント | 実施命令 |
|---|---|---|
| プロジェクト/能力 | `openProject`, `describeCapabilities`, `selectOffer` | まず、読書/保存の制限コース、次に正確な主張 |
| 探検/インスペクション | `makeInventory`, `readBlobRange`, `readFragment` | 正確な先住民資源とバイトアイデンティティ処理の後 |
| 取引変更 | `makeProposal`, `stageProposal`, `queryTransaction`, `commitProposal`, `discardProposal` | ・一貫したスナップショットとスケープルールの後 |
| 変換/解釈 | `expandLite`, `collapseToLite`, `interpretExpression` | 最初に少し; 特定のマッピングのみの表現解釈 |
| エンジン/証拠 | `renderPortableDsp`, `submitGeneration`, `recordObservation` | 実際の依存性と誠実な記録を持つ別々のオプションモジュール |

TypeScript/Python パッケージは、実行している操作のみを示すことができます。17 成功回復の場を生み出さないでください。同等の観察可能なセマンティックは目的であり、同じ方法のスプレーや例外機械は必要ありません。強制特定の状態、アシンクキャンセルおよびエラーの詳細は、同じ結果を保存しなければなりません。

<a id="8-proposed-source-layout"></a>
## 8位提案されたリリース

オプション [OSTF ツール プロジェクト](OSTF_TOOLS_DRAFT.ja.md) 上記の交渉能力と取引の変換限界を使用します。最初の結びつきは、VST3コンポーネントの発見です。ホストの採用とファイルコンフォーマンスは、独立して進歩することができます。

用途 `spec/6.0/` 著作権決定と新文書について、 `registry/` メタデータ開発について、 `sdk/` 言語の実施と、 `reference/ostf-5.4.0/` 生成された単なる読書ベースライン抽出のみ。テスト/サンプルを宣言されたソースバージョンと結びつける。SDK エラーを修正するために生成されたベースラインファイルを編集しないでください。

独立したパッケージバージョンでは、SDKを別のリポジトリに追加することを可能にします。このアーキテクチャでは、新しいリモートレポジトリ、別々のアカウント、特定のIDE、または消費アプリケーションの再書き込みを必要とするものはありません。

<a id="9-first-architecture-decision-checkpoint"></a>
## 9位ファーストアーキテクチャ決定チェックポイント

最初のサポートされた 5.4 読み/保存/編集スライスが存在した後、具体的な曖昧さまたは代表的な制限を記録する [DECISIONS.md](DECISIONS.md)」提案された電線の変更ごとに、影響を受けた所有者、正確な古い/新しい意味、変換方向、表現できないデータ、必要な資源、最小の有用な例を特定します。

改名または再編されたソースフォルダーは、先住民のフォーマットが変更される必要があるという十分な証拠ではありません。すべての必要な改善が実施のみである場合、有効な 5.4 ストレージを保持し、6.0 開発プログラムを継続しながら明確にその結論を記録します。

<a id="10-baseline-sources"></a>
## 10位ベースソース

- [5.4 マスター・スペクション](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/SPECIFICATION.md)
- [SDK契約](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/SDK_CONTRACT.md)
- [パッケージと移住](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/PACKAGE_AND_MIGRATION.md)
- [Conformance](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/CONFORMANCE.md)
- [機械読みやすい計画](../../../../../registry/specification-plan.json)
