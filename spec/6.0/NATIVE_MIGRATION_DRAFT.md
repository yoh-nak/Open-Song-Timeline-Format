# OSTF 6.0 ネイティブ移行契約案

[![English](../../docs/images/nav/lang-en.svg)](../../docs/read/en/spec/6.0/NATIVE_MIGRATION_DRAFT.md) [![日本語](../../docs/images/nav/lang-ja.svg)](../../docs/read/ja/spec/6.0/NATIVE_MIGRATION_DRAFT.md) [![Español](../../docs/images/nav/lang-es.svg)](../../docs/read/es/spec/6.0/NATIVE_MIGRATION_DRAFT.md) [![简体中文](../../docs/images/nav/lang-zh.svg)](../../docs/read/zh/spec/6.0/NATIVE_MIGRATION_DRAFT.md)

**状態**　6.0の発行前移行規約。`-draft.1` は初期草案用。候補化して検証したCore・Manifest・付随文書の版結合とスキーマURIはD6-101で採用した。固定5.4の資料と独立交換形式は元の版で参照できる。[版結合とスキーマ](CONFORMANCE_AND_VERSIONING.md#候補ostfpの適合性と受入証拠)

## 分散・生成・再現性のアクティブ文書

Manifest 2.0.0は各役割に一文書を割り当てる。D6-103は5.4の分散0.7、生成1.1.0、再現性1.0.0の全構造を、6.0の文書へ次の条件で結び付ける。軽量な準備済みセッション0.1.0またはPackage Evidence 0.1.0も引き続き選択できる。同一役割の両形式を一つのManifestに同時指定すると、アクティブな所有者を特定できないため無効となる。

- 分散0.8のSnapshotとEventは、実Scoreの完全バイトのSHA-256、文書ID、改訂ID、有限Performance Planを指す。参加者、権限、状態改訂、発行者、フレーズの確定、遅延参加の規則は0.7から継承する。新しいScoreへ移るときは権限者が新しいセッションIDと初期状態を発行する。旧セッションのEventの書き換えや再送では新しい権限は得られない。
- Generative Music 1.2.0では実Scoreへのpinと、アクティブな音楽状態を含む履歴なしOSTFPスナップショットを照合する。対象には有効なProduction、Expression、DSPとそれらの必須資源を含む。コンテキスト、要求、候補、採用の権限と鮮度を継承する。以前の版の読み取り専用コンテキストを条件付けに使う場合も元の版と識別を保持する。独立交換のEnvelopeには、その版が定めるペイロードを使用する。
- Reproducibility 1.1.0の処理記録、主張、観測は、その対象、実行環境、資源と比較条件を保持する。旧入力の観測はその対象への証拠として参照できる。新しい対象に実測結果を付けるにはその対象で実際に比較を行う。
- 生成の `generationResource` と再現性の `reproducibilityResource` は、それぞれ該当する完全形式の文書パスに束縛する。同一素材を共有するときも所有文書ごとに束縛を作る。軽量証拠文書は資源レジストリを所有しない。履歴から原本を復元する操作は現在状態の旧版投影とは独立している。

## 版とスコープ

候補のMusical ExpressionおよびPortable DSPは、5.4の名前空間付き拡張を文書ルートに保持できる。DSPグラフの拡張にも同じ契約を適用する。例えば `{"org.example.music":{"version":"1","data":{"noteIds":["n1"]}}}` は構造上有効である。拡張が参照するノートや素材の意味を解決できないホストは、元の文書を保持し、対象に影響する編集や移行を保留する。最初の草案の空マップ制限は、その草案の読み書きに適用する。

ManifestのScoreまたは同梱文書を照合して取り出す操作は、対象の実パスに一意な宣言があり、メンバーのSHA-256が一致することを要求する。選択した文書とZIP原本をバイト単位で保持する。選択外の素材のハッシュ、拡張内部の参照、再束縛の可否は、それぞれの検査で判断する。

固定Core 5.4.0から草案へ移行する際、Scoreに `takeGroups` または `clipChoices` があれば、Converterは継承した選択・参照・素材の整合性を事前に検査する。存在する無音Compは有効な選択であり、そのIDとクリップの状態を保持する。存在しないCompを指す `activeCompId` は `unresolved-active-comp` とし、対象フィールドのJSON Pointerを返す。固定OSTFP 1.4.0ではManifestが指定したScoreに同じ規則を適用し、阻害項目の `path` にそのメンバー名を含める。

診断が残る場合は入力を保持し、移行結果の書き込みを保留する。候補Coreから5.4への逆投影でも、同じ条件で再移行できることを確かめる。両SDKの移行検査は最大100,000回の検査操作を許容し、超過を `SDK.RESOURCE_LIMIT` として記録する。この上限は参照実装の処理限度である。継承スキーマと保存形式に変更はない。[無音Compを選んだ候補Score](../../examples/sdk/midi-take-selection.candidate.ostf)

| 成果物 | 固定5.4 | 第1草案 | 6.0候補 |
|---|---|---|---|
| 単体Score | `format: "OSTF"`, `version: "5.4.0"` | `format: "OSTF"`, `version: "6.0.0-draft.1"` | `format: "OSTF"`, `version: "6.0.0"` |
| パッケージ | `packageFormat: "OSTFP"`, `packageVersion: "1.4.0"` | `packageFormat: "OSTFP"`, `packageVersion: "2.0.0-draft.1"` | `packageFormat: "OSTFP"`, `packageVersion: "2.0.0"` |

ZIPの物理形式、mimetype、パス、メンバーの完全バイト識別子、素材バインディングの所有者は基準版の規則を継承する。試作版のManifestは履歴メンバーの明示と、直前の移行元への参照を追加する。Coreの音楽構造は基準版のルート版制約以外を継承し、各埋め込みProfileの版・所有関係は原典に従う。新しい伴奏・歌声・レンダー・モデルの処理はこの契約で発生しない。

第1版の試作は単体Scoreと、下記の条件を満たすProduction、Expression、Portable DSPを含むパッケージを扱う。正式版での機能継承には下表のアクティブ経路を確定し、対応する新版と検証を追加する必要がある。移行レジストリの `companionVersionTransitions` は各アクティブ役割の継承元と試作で行う操作を記録する。限定再束縛、スナップショットの新規作成、履歴保持と証拠の新規作成を区別する。草案目録では固定版のスキーマファイルも照合できる。

第1版の試作パッケージの `documents` はProduction、Expression、Portable DSP、準備済みDistributed Sessionをそれぞれ最大1件宣言できる。固定例04・05で使う任意の `OSTF-Authored-DSP-Example` 1.0.0は、宣言と実バイトをそのまま保持できる。文書の `format` と `version` が宣言と一致し、`authorship` が `authored-fixture`、`executed` と `verificationPerformed` が `false` であることを検査する。ZIP内のファイルは、予約済みの2メンバー、Score、文書、素材、履歴のいずれかで明示する。履歴ファイルは素材の束縛先にできない。

準備済みスナップショットを格納する場合、Manifestの役割は `distributedSession`、`family` は `OSTF-Draft-Distributed-Session`、`version` は `0.1.0-draft.1` とする。例えば `session/prepared.json` に保存し、文書の実バイトのSHA-256を宣言する。SDKはScoreと履歴の実バイトを維持し、読み込み時もスナップショットのScore pin、計画、Visitと初期状態を再検査する。元のDistributed 0.7のイベントは自動移行せず、元のZIP内に残す。

| 5.4側の所有者 | アクティブ経路の条件 |
|---|---|
| Score・埋め込みModel・Notation・Interchange・Special Tracks | 元のID、単位、タイムライン、参照意味が同じであることを確認する。 |
| Production 0.7、Distributed 0.7 | 新Scoreを明示的に許容するProfileと、すべてのアクティブなScore・Production・状態のpinが必要。 |
| Expression 1.0、Portable DSP 1.0 | 新Scoreに対するProfileの互換宣言、正確なScore・Productionのpinと実素材の束縛が必要。 |
| Generative Music 1.1、Reproducibility 1.0 | 既存アサーションの過去の対象は維持する。新しい音楽状態についてのアクティブな文書は、その状態に対して再発行し束縛する。 |
| Generation Exchange 1.1、Efficient Exchange 1.0 | 過去の要求、候補、在庫、提案、取引は元のワイヤと識別子で保持する。新状態へは新しい交換を行う。 |
| Plugin Context、Implementation Profile、Common、Lite | それぞれ独立版と操作範囲を維持する。試作Coreとの交換、書き込み、展開を行う場合は別途適用範囲を記載する。 |

Distributed 0.7の原典 `schema/ostf-distributed-session-0.7.schema.json` は `snapshot` と `event` の両方に `scoreSha256`、`documentId`、`revisionId`、`performancePlanId` を要求する。元のイベント列は元Scoreと状態改訂を参照したまま履歴に留める。新しいセッションの経路では、新しいScoreを指すスナップショットを明示的に作成し、その権限・有限再生計画・Visitを検査する必要がある。稼働中のセッションの引き継ぎ条件は別途策定する。

`OSTF-Draft-Distributed-Session` `0.1.0-draft.1` は、新規セッションの外部 `snapshot` を表す。利用側がセッションID、権限担当者ID、Performance Plan ID、Visit IDを指定する。SDKはScoreの文書・改訂IDと完全バイト識別子を確定し、該当する `orderedFinite` 計画の全VisitのIDとソース範囲を検査する。Visitの順序とそれまでの範囲長の合計から選択VisitのPerformance Tickを求める。 6.0候補SDKでは、Visit内のソース区間を半開区間として検査する。宣言された `timeline.duration` に終端が一致する区間は有効で、超える区間は無効となる。durationの省略時は追加の終端を設定しない。連続する複数のSection参照は、Source Tickで並べ替えず、指定の順序で演奏位置へ投影する。初期状態は `prepared`、状態改訂は `0`。形状は `native-session-snapshot.draft-1.schema.json` を参照。

候補化や候補保存で準備済みスナップショットのScore参照を更新する場合、元Scoreと更新後のScoreから同じ有限計画を解決する。VisitのIDと序数順、および各区間のソース開始Tick、演奏開始Tick、長さに加え、計画の既定実現方式と各VisitのPart宣言が一致する場合に再束縛できる。表示用の計画名はこの比較に含めない。同じVisit開始位置と総演奏長でも、後続区間のソースが移動していれば再束縛を拒否する。TypeScript・Pythonの候補化処理と生成候補の保存・検証処理は同じ比較を使用する。

試作ライフサイクルは `sessionStarted`、0回以上の `visitChanged`、任意の `sessionStopped` の順とし、新しく受理したイベントごとに状態改訂を1ずつ進める。イベントは `recordType: "event"`、スナップショットと同じ `profile`・`profileVersion`・`sessionId`、`issuerParticipantId`、`eventId`、`baseStateRevision`、`resultStateRevision`、`kind`、直前に受理した文書の完全バイト識別子 `prior` を持つ。受理済みイベントの同一バイト再送では改訂と `prior` を維持する。

イベントの形状は `native-session-event.draft-1.schema.json` で定義する。構造検査を通過したイベントには、SDKで発行者、直前の完全バイト識別子、状態改訂、参加者台帳、有限計画と時計アンカーを照合する。例えば再生中に空の `assignedTrackIds` で割当を解除した後、同一イベントを再送しても、次のVisit切替は最初に受理した解除のバイトを `prior` とし、最後に設定された時計アンカーを基準にする。

0.7へのライフサイクル再発行は、認証済みの台帳付き試作履歴、完全バイトで一致する5.4投影Score、新しいセッションIDを要求する。固定 `ostf-distributed-session-0.7.schema.json` の `event` と `position` に従い、開始とVisit変更についてはUTCアンカーをRFC 3339の日時に変換し、利用側がイベントごとの `uncertaintyMs` を提示する。割当変更と停止については利用側が `effectivePerformanceTick` を提示する。これらの値は欠落時に補わない。受理済みの改訂とイベントIDを新しいセッションの中で保持し、対応する試作原本を出力と一緒に返す。停止のTickは観測の文脈を表す。

受信側の状態イベント照合は、ホストが信頼する権限スナップショットと実際のScoreバイトを使う。0.7のルートにあるセッション、文書、改訂、有限計画、ScoreのSHA-256と、認証済み発行者を照合する。ホストの現在の状態改訂が基点となり、その値から1だけ進む宣言を検査する。イベントの内容による遷移、受理済みIDの再送判定、状態の保存は別工程で扱う。

状態イベントのペイロードは、割当先の参加者とTrack、指定Visit内の累積TickとソースTickの対応、開始・切替地点の有効なテンポを照合する。Visit変更の位置は対象Visitの先頭に一致させる。時刻検査の実装範囲は通常秒のRFC 3339日時とする。固定0.7の再送は、認証とScore pinを確認した後、受理済みIDの完全なJSON値を照合する。等しい値の再送は改訂を消費せず、異なる値と新規の古い改訂は拒否する。再送履歴では認証・一致照合と保存の原子性を別途実装する。

受信APIではホストが、固定したセッションとイベントIDに対応する受理済みバイトを台帳から渡せる。この入力があるときは同じセッション・発行者に属し、既に到達した改訂のイベントであることを照合する。空白やプロパティ順の違いはJSON値の比較に影響しない。結果の `resultStateRevision` は再送時にホストの現在改訂を返し、元の受理記録と今回の入力を保持する。試作イベントの完全バイト再送規則には引き続き完全バイトを用いる。

固定0.7の状態履歴は、信頼済みの位置なし準備スナップショットから検査できる。新規イベントを受理するたび状態改訂を進める。開始は準備中、Visit変更と停止は再生中に限る。Visit変更は同一時計ドメインで累積Tickが増える別のVisitに限る。割当は準備・再生中の参加者台帳を更新し、最後の位置を維持する。停止は最後に検証した位置を保持し、新規状態イベントを拒否する。既受理イベントの同値再送は状態や受理順を変えない。これはローカルな履歴検査であり、保存の原子性はホストの契約に残る。

永続化の設計案では、固定した準備スナップショット、Scoreの識別子、受理したイベントの元バイトを同じチェックポイントに保存する。再開時に履歴を再検証し、保存時にはストレージの版を比較して一括更新する。異なる内容が同じ基点で競合した場合は、保存済みの履歴を読み直して同値再送か競合かを判定し、状態や改訂を黙って置き換えない。ストレージ版と0.7の状態改訂は独立する。

両SDKの試作実装は、ローカル保存用の `OSTFS07` と版バイト1に、長さ付きの元Score、準備スナップショット、受理順のイベントを続ける。各長さは符号なし32ビットのビッグエンディアンとする。保存競合は呼び出し側へ返し、再実行時は現在の履歴を検証する。保存応答が失われた場合は全チェックポイントの長さとSHA-256を読み戻して確定を照合する。この表現はSDK内の試作保存形式である。

空レコード、範囲を超える長さ、未対応の版、受理イベントの重複は保存履歴の構造エラーとする。履歴内のScoreがスナップショットのSHA-256と異なる場合は古い識別子として拒否する。共通の `sdk/fixtures/baseline-session-checkpoint.json` は、日本語を含むScoreと整形済みJSONを元バイトで保持し、準備直後と最初の割当イベントの受理後について期待する全バイト長とSHA-256を示す。

開始と切替の `position` には `visitId`、最初の `sourceTick`、累積 `performanceTick`、`clockId` と非負の整数 `utcEpochMs` が必要となる。切替は固定した有限計画上で現在より後のVisitを許容し、`targetVisitId` と `position.visitId` はそのVisitに一致させる。反復でソースTickが小さくなっても、計画上の順序と累積Tickで前後を判断する。同一の時計を使用し、切替時刻を前の位置の時刻より後にする。停止には `position` を付けない。発行者はホストで認証された権限担当者IDと一致させる。飛ばしたVisitの実行は記録から推定しない。経過時間とテンポの整合、時刻同期、再生エンジンの起動は今後の対象とする。

準備スナップショットには任意で `participants` を記録できる。参加者IDは一意で権限担当者を含み、各Track割当は固定したScore内の一意なTrack IDの配列とする。台帳付きスナップショットでは準備中と再生中の `assignmentChanged` を扱い、`participantId` の既存参加者について `assignedTrackIds` の一覧全体を置換する。空配列は割当解除を表す。このイベントには `position` と `targetVisitId` を置かず、Visit・時計・再生状態を維持する。既存の台帳なし文書は読み取れ、割当変更には台帳が必要となる。台帳付きの準備スナップショットを5.4へ投影するときは、同じ初期台帳を指定する。

## CoreとManifestのスキーマ継承

### 6.0候補の規範の適用順

1. 入力の形式・版の組み合わせを識別してから、対応するスキーマを選ぶ。単体の `OSTF 6.0.0` と、`OSTFP 2.0.0` が指す `OSTF 6.0.0` にこの節を適用する。固定5.4の `OSTFP 1.4.0` と `OSTF 5.4.0` の組み合わせには固定5.4の規則を適用する。草案第1版は個別の版として扱う。
2. 構造制約の原典は、固定5.4のスキーマと、移行台帳の `schemaInheritance` に記録された候補差分である。候補で撤回した草案差分は `candidateRestoresBaseline` に従い、元の5.4制約を適用する。差分の範囲外には継承した構造を適用する。
3. 意味制約は固定5.4の規範本文を継承し、この契約と対応する候補仕様の明示条項を、そこで指定された対象に適用する。スキーマで表せる構造と、所有者・参照先・完全バイト識別などの意味条件の両方を満たす必要がある。SDKの未対応診断は、規格上の不適合とは独立に記録する。
4. 版間変換では、原本の識別子と完全バイトを保持する。アクティブ文書の参照は、変換した実メンバーに対して解決し直す。入力の意味を失う変更が必要な場合はその影響を報告する。例えば5.4 ExpressionにあるScoreのSHA-256を6.0候補Scoreのものとして再利用した入力は、文書の版が候補に合っていても拒否する。

候補配布時の基準URLは `publicSchemaNamespaceProposal` の版付き名前空間とする。候補で作成したスキーマ間の参照はその名前空間に結び、5.4から継承した依存文書の `$id` と完全バイトは維持する。同梱した目録とスキーマだけで当該参照を解決できるものとする。ファイル名、バイト長、SHA-256および参照先の確認方法は [候補スキーマバンドル](DRAFT_SCHEMA_BUNDLE.md#公開予定の配置と仕様の対応) に従う。公開URLへの配備・照合と正式発行は別工程で記録する。

固定5.4.0の `schema/ostf-5.4.0.schema.json` と `schema/ostf-package-manifest-1.4.schema.json` に対する試作の変更位置を `registry/native-migration-draft-1.json` の `schemaInheritance` に列挙する。Coreではスキーマの識別情報と版の定数が変わり、音楽データの構造は継承する。例えば `song` を変更すると継承検査は失敗する。

Manifestでは試作の識別情報、共通のID・パス・長さ制約、文書の役割と束縛、移行履歴を変更する。パスの制約はSDKと試作Schemaで曖昧な解決を避けるために設ける。例えば旧版の保存入力が新しい制約に適合しなければ、移行時に元のパスとバイトを保持し、名前の付け替えや参照の更新は明示的な移行判断を必要とする。

Manifestからのメンバー参照には実名との完全一致を要求する。例えばZIP内が `score.json` の場合、宣言の `Score.json` は構造検査を通過するが両SDKは `SDK.INVALID_MANIFEST` を返す。Unicode 15のケースフォールドは名前の衝突を判定するために使う。

UTF-8で保存したNFCの `café.json` は同一表記で参照できる。アクセントを分解した別表記がZIP名に使われた場合は、読み込み時に正規化して受け入れることなく `SDK.INVALID_PACKAGE_HEADER` を返す。同じZIPにある `Straße.bin` と `STRASSE.bin` も、Unicodeケースフォールド後の名前が衝突するため同じ診断で拒否する。

`music/score.json` の親ディレクトリは暗黙でも、空の `music/` エントリーとして明示してもよい。親と同じ衝突判定キーを持つ通常ファイル（例 `MUSIC`）があれば、パッケージ読み込みは `SDK.INVALID_PACKAGE_HEADER` を返す。

`tools/check_native_draft_schemas.mjs` は固定ファイルの長さとSHA-256を照合し、生成結果の差分と台帳を検査する。差分台帳は列挙した位置の変更を記録する。位置配下の意味、参照先の一致、素材の完全バイト、履歴の独立した読み込み上限はSDK検査と適合性事例で評価する。

### CoreとManifestの原典対応表

下記の要件IDはD6-106で使う開発上の参照名とする。5.4.0のパスは固定配布ZIP内の相対パスであり、差分の適用先は6.0候補に限定する。

| 要件ID | 固定5.4.0の原典 | 6.0候補で適用する規則 | 判定例 |
|---|---|---|---|
| CORE-VERSION | `schema/ostf-5.4.0.schema.json` の `/properties/version/const`、`docs/PACKAGE_AND_MIGRATION.md` §1 | [スキーマ継承](#coreとmanifestのスキーマ継承) の候補版定数を使う。音楽データの構造は継承する。 | 同じScoreデータでも版ごとに対応する構造検査を選ぶ。 |
| MANIFEST-SCORE | `schema/ostf-package-manifest-1.4.schema.json` のScore宣言、`docs/PACKAGE_AND_MIGRATION.md` §1・§5 | [候補の版結合](#版とスコープ) と、アクティブScoreの完全バイト照合を併用する。 | Manifest 2.0.0が5.4.0のScoreをアクティブ宣言する入力を拒否する。 |
| MANIFEST-BINDING | `docs/PACKAGE_AND_MIGRATION.md` §3 | [素材の完全性と束縛](#素材の完全性と束縛) に従い、対象文書、リソース種別、リソースIDと素材を照合する。 | 同名の素材が存在しても、明示束縛がなければ関連付けを導かない。 |
| MANIFEST-SUPPLEMENT | `docs/PACKAGE_AND_MIGRATION.md` §2・§10 | [任意補足文書](#任意補足文書) の適格性と、未対応文書を含む移行時の保持を適用する。 | 未知の必須文書は移行を保留し、原本を回収できる状態に保つ。 |
| MANIFEST-HISTORY | `docs/PACKAGE_AND_MIGRATION.md` §4・§8・§10 | [Manifestの履歴領域](#manifestの履歴領域) で元ZIPを履歴として格納し、[逆投影](#現在の試作ostfpの54への逆投影) と復元の結果を扱い分ける。 | 編集後の題名は逆投影に反映され、元ZIPの復元では移行前のバイトが戻る。 |

例の実行根拠は候補スキーマ監査、両SDKの適合試験、固定Portable DSP例の移行・投影・復元で追跡する。この対応表は既存の規則への索引であり、スキーマや保存版に変更を加えない。

## 有限Visitの順序

再生前提の照会は、Visit Partのロール、照会時点のSource Tickで有効な `playingRole`、Trackの既定ロールの順に適用する。Visit Partが競合する時刻付きロールを上書きするには、同じTrack上の該当Directionを明示的に置換する。置換はそのVisitだけに適用し、他のVisitでは同じソース位置のDirectionを再評価する。ロールの照会は既存Noteの編集や再生成を行わない。

試作Coreへの移行と5.4への投影は、Visitの配列順と各 `ordinal` を保持する。例えば配列内の序数が `[1, 0]` でも、移行は配列を書き換えない。Generation ExchangeのPerformance Tick範囲を解決する場合、序数が連続しないPlanの範囲は未解決とする。

候補への移行と5.4への投影でも、各VisitのPart宣言、Track ID、実現方式、ロール、Direction置換の明示有無と配列値を保持する。例えば、0〜480 Tickの `playingRole` を最初のVisitで置換し、480 Tickから始まる次のVisitで空の置換先を宣言した場合、両者を元のTrackとソース時刻上に保持する。これらの宣言を実演奏へ反映する処理は読込・投影と別に検証する。

Generation Exchange 1.1のSubmit検査では、挿入アンカーが最初のVisitを指していても、後続Visitを含めたPlan全体の序数を検査する。例えば2 Visitの序数が `[1, 0]` なら最初のVisitの起点を解決できるが、`[2, 0]` では同じ起点を `unresolved` と報告する。

固定 `ostf-generative-music-1.1.schema.json#/$defs/PerformanceTickRange` の半開区間と単一Visitの制約を継承する。境界が960 Tickの場合、前のVisitの `[959, 960)` と次のVisitの `[960, 961)` は範囲を解決してOfferの時間上限と比較できる。前のVisitを指定した `[959, 961)` では境界をまたぐため、Offer照合は時間上限の判定を `unconfirmed` と報告する。検査例では1 Tickより短い上限を提示して、解決できた場合の `incompatible` と区別する。

同じVisit内の区間を連結する場合は、選択範囲と重なる部分をソース区間ごとに戻し、各位置で有効なテンポで実時間を積算する。例えば960 PPQで、60 BPMの後方Sectionを先に960 Tick、前方Sectionを120 BPMで480 Tick、240 BPMで480 Tick再生すると、全体は1.375秒になる。上限が1.375秒なら時間上限の指摘はなく、1.3749秒なら `incompatible` となる。このVisitの `[480, 1440)` は0.75秒となる。

試作SDKのOffer照合は、選択範囲に含まれる全ソース区間に開始時点の有効テンポがあることを確認してから時間上限を判定する。最初のテンポ指定が480 Tickなら、0 Tickから始まる区間を含む範囲は `unconfirmed` とする。この判定は区間の連結順によらない。480 Tickから始まる部分範囲には、その時点で有効になるテンポを使用できる。

固定5.4.0のCore `#/$defs/performanceVisit` と `COMPLETE_MANUAL.md` の順序規則を継承する。試作セッション準備と固定0.7イベントの位置検査では、Visitの `ordinal` が0から連続し、重複しないことを確認してから、その順序でPerformance Tickを計算する。例えば配列が `[ordinal: 1, ordinal: 0]` の順でも、最初に再生されるのは `ordinal: 0` のVisitである。欠落、重複、範囲外は `SDK.INVALID_STRUCTURE` を返す。Scoreの原本は保持する。

## 素材の完全性と束縛

資源IDの有効範囲は宣言元の文書である。例えばCoreとExpressionの双方が `bound-resource` を宣言していても、それぞれ別の素材を束縛できる。束縛種別は宣言元の役割と一致させる。Coreのパスに `expressionResource` を指定した場合は、同じIDを持つExpression文書がパッケージ内に存在していても `SDK.INVALID_MANIFEST` を返す。

複数の資源IDは同じ素材IDを参照できる。例えば同じExpression文書の2つの資源が1つのJSON素材を共有する場合、文書パス・束縛種別・資源IDの各組から同じ素材バイトを解決する。同一の組を重複して宣言すると、割り当て先の素材IDが同じでも `SDK.INVALID_MANIFEST` を返す。

Expressionの `resources[]` は、固定1.0.0の `#/$defs/Resource` から `mediaType`、`byteLength`、`sha256` を継承する。例えば `expressionResource` でJSON素材を束縛すると、文書側の媒体型・長さ・SHA-256が素材と一致する場合に実バイトを返す。Expressionの媒体型だけを `text/plain` に変更した場合や、長さを1バイト増やした場合は、構造上有効でも `SDK.INVALID_MANIFEST` を返す。

`coreResource` の解決は、Scoreのメンバーパス、束縛種別、Coreの資源IDの組を使う。例えば `uri: "logical-source.json"` の資源に `media/data.json` の素材を束縛すると、両SDKはその素材の完全バイトを返す。Coreに `sha256` があればManifestの素材と一致させる。異なる場合は、素材自体がManifestと一致していても `SDK.INVALID_MANIFEST` を返す。継承したCoreの `#/$defs/resource` は媒体型と長さを宣言しない。両項目を持つ補助文書の資源は、対応する補助文書の規則で検査する。

素材の完全性検査は、Manifestのパスに対応するZIPメンバーを特定し、その実バイトの長さとSHA-256を宣言に照合する。例えば素材を同じ長さの別内容に差し替え、ZIP側の整合性を保っていても、宣言のハッシュが旧内容のままなら両SDKは `SDK.INVALID_MANIFEST` を返す。素材自体が一致していても、束縛の `resourceId` が対象文書に宣言されていなければ同じ診断を返す。

## 任意補足文書

Manifest 2.0.0では、独立した文書を `supplement` または `metadata` として同梱できる。記述子は固有のID・パス、空でない系列名と版、メンバーのSHA-256を持つ。アクティブProfileの名前をこれらの役割に流用してはならない。固定版のGeneration Exchange、Efficient Exchange、Implementation Profile、Liteは `supplement` に置き、本文の識別子・版も照合する。採用した組み合わせと予約名は移行台帳の `opaqueDocumentRoles` にある。

未知の文書はバイナリでもよい。受け手は完全バイト、記述子、元ZIPを保持できる。`required: true` を理解できない場合は、要求された利用段階への適合を表明できない。変更の影響が分からない編集・移行は対象を示して保留する。一般のSDK読込では保持したパスと、そのうち必須指定のパスを返す。以下に記録した初期草案および限定編集器は、対応する文書の組み合わせだけを扱う。

固定5.4.0の `docs/PACKAGE_AND_MIGRATION.md` とManifest 1.4では、補足文書の役割と識別子を区別する。試作版のアクティブなManifestが受理する補足文書は、任意の `OSTF-Authored-DSP-Example` 1.0.0に限る。例えば `required: false` の文書で、本文の `authorship` が `authored-fixture`、`executed` と `verificationPerformed` がともに `false` なら、移行と5.4への投影で補足文書のバイトとダイジェストを保持する。本文の識別子も宣言と一致させる。

6.0はこの既知のDSP作例の受理条件を継承する。対応する曲名編集と5.4投影では、元の記述子と作例の完全バイトを維持する。DSP作例を必須にした場合や本文条件を満たさない場合は拒否する。例えば本文の `executed` が `true` であれば、SHA-256が本文と一致していても作例としては受理できない。本文のSHA-256はZIPから展開した完全バイトで照合する。末尾の改行を変更して宣言のSHA-256を更新していなければ、候補Readerは `SDK.INVALID_MANIFEST` を返す。

未知ファミリー、またはこの識別条件を満たさない補足文書があれば、移行計画は元ZIPと補足文書を保持し、対象パスに `draft-companion-unsupported` を報告する。必須と指定された不透明文書には `required-opaque-document` を報告する。例えば宣言上は既知で本文が `{` の場合、宣言の構造だけはスキーマを通過する。本文の適格性を判断する両SDKは移行を拒否する。移行レビュー抽出は、これらのブロッカーの対象メンバーの元バイトと、元ZIPの識別子を取得できる。複数の対象診断が同じパスを指す場合は、計画の先頭の該当診断を付けて一度だけ抽出する。抽出上限は取り出すメンバーの合計バイト数に適用する。

明示的に選択した任意補足文書は、互換移行時に元の5.4 ZIP内の履歴として保持できる。選択は大文字小文字を含めてManifestのパスと一致し、役割が `supplement` の任意文書でなければならない。移行先からそのアクティブ記述子とメンバーを除き、元ZIPを完全バイトで履歴に格納する。ほかの文書が共有する素材は移行先にも維持する。草案から6.0候補へ変換するときは、退避した文書をアクティブな `documents` に戻さず、元ZIPを保持する。候補からの明示復元は、補足文書の未解釈データを含む5.4 ZIPの完全バイトを返す。現在状態の5.4投影では、履歴内の補足文書を現在の出力へ復活させない。必須の不透明文書はこの方法では退避できず、移行を保留する。

候補OSTFPからの元ZIP復元では、`migration.sourceHistoryId` の履歴エントリーを選び、`kind: "project"`、`formatVersion: "1.4.0"` と完全バイト識別子を照合する。履歴ZIPを別の上限で開き、固定Core 5.4.0を含むパッケージとして検査してから元バイトを返す。候補の現在の編集は、復元したZIPには適用されない。

## Manifestの履歴領域

候補OSTFPに格納した候補版のスナップショットは、`kind: "project"`、`formatVersion: "2.0.0"` の履歴IDで選ぶ。復元処理は外側を検査し、選択したZIPの長さとSHA-256を照合した後、内側を独立したZIP上限で候補OSTFPとして検査する。返すのは格納済みZIPの完全バイトである。元の5.4移行元の復元、5.4への投影、ホストのUndo適用はそれぞれ別の操作とする。

チェックポイントを追記するときは、入力ZIPの完全バイトを新しい履歴IDとパスで格納する。既存のScore・文書・素材・履歴メンバーを保持し、Manifestの新しい履歴行を照合する。埋込証拠がある場合、Manifestを変更するとその対象も変わるため、各証拠役割の新IDが明示された場合は、更新後の履歴宣言を証拠の対象に含めて再発行する。追記と再発行は一つの出力に反映し、出力全体が読み込めることを確認して返す。

`migration` を宣言する場合は `history` が必要であり、`sourceHistoryId` が指す項目は履歴内に存在しなければならない。例えば `history: []` と `migration: {"sourceHistoryId":"missing-source"}` の組は構造検査を通過するが、両SDKのパッケージ読み込みは `SDK.INVALID_MANIFEST` を返す。開発時の共通入力は `tools/check_native_draft_schemas.mjs` が組み立てる。検査コマンドの第3引数にPython実行ファイルを指定すると、同じZIPをPython SDKでも照合する。

`history` は任意の配列、`migration` は任意のオブジェクトとする。移行で作ったパッケージには両方を置き、`migration.sourceHistoryId` が直前の元パッケージを表す履歴レコードを指す。

例えば `history/source.ostf` を `kind: "core"` として保存できる。その履歴のIDを `migration.sourceHistoryId` に使うと、構造検査を通過しても両SDKは `SDK.INVALID_MANIFEST` を返す。移行元として指定できる種類は `project` である。

履歴レコードの `id` は履歴集合内で一意。 `path` はZIP内の相対メンバー、`sha256` と `byteLength` はその実バイトの識別子、`kind` は `core`、`project`、`generation-message`、`efficient-message` のいずれか。 `formatVersion` は保存対象の実際の版を記録する。 `project` は完全ZIPを指す。 `path` はアクティブなScore、文書、素材、他の履歴と重複できない。すべての履歴メンバーにも通常のZIP検査とSHA-256・バイト長の照合を適用する。これらの不一致や存在しない移行元IDは、履歴内のZIPを開く前に外側のパッケージ読取で拒否する。

履歴メンバーはパッケージ内のアクティブOwnerや素材レジストリへ登録しない。参照を調べる場合は、受け手が選んだ対象だけを別の上限で開く。履歴のZIPを自動的に展開したり、内包するジョブを再送したりしない。新しいパッケージが自身を履歴として参照することはできない。

原本復元に渡す履歴ZIPのアーカイブ長・展開長・メンバー数の上限は、外側のOSTFPを開く上限から独立する。例えば固定例03を移行後にManifestの題名だけを変更すると、復元結果は変更前の固定ZIPとバイト単位で一致する。5.4への投影は変更後の題名を出力し、省略した履歴IDを報告する。履歴の復元上限を下げると、同じ外側のOSTFPを開ける場合でも復元は `SDK.RESOURCE_LIMIT` を返す。

履歴レコードのパスは通常のメンバー名の規則に従う。予約済みの `mimetype` と `manifest.json` も含め、パスの衝突には継承したUnicode 15の比較キーを使用し、実バイトの照合には完全一致するメンバー名を使用する。例えば候補のアクティブScoreが `score.json` なら、履歴パスの `SCORE.JSON` は衝突として拒否する。別々のパスを持つ履歴でも、同じ履歴IDを共有できない。外側のZIPと履歴の包摂関係の確認はパッケージの検証責務とし、履歴フィールドの検査は入れ子の形式や版を検査しない。

例えば、履歴を `project` と宣言し、実バイトの長さとSHA-256が一致していれば、通常の読み込みでは履歴メンバーを保持する。明示的な5.4原本復元では、履歴の宣言版が1.4.0以外なら `SDK.UNSUPPORTED_FORMAT`、宣言が1.4.0でも内側のZIPが別版なら `SDK.INVALID_MANIFEST`、メンバーがZIPとして開けなければ `SDK.INVALID_PACKAGE_HEADER` を返す。履歴を省略する現在状態の投影では、これらのメンバーを展開せず、対象の履歴IDを報告する。この区別は候補版にも適用する。例えば履歴が1.4.0を宣言して実体が2.0.0の場合、外側の候補Readerは履歴の完全バイトを保持し、履歴復元だけが版の不一致を報告する。

`migration.sourceHistoryId` が参照する `project` は変換前のZIPの完全バイトである。元のZIP内にある履歴を個別のネイティブ履歴へ作り直す必要はない。既存の要求・候補が別の外部成果物に依存する場合は、その利用可能性を別途記録する。

## 変換手順と失敗

5.4.0のScoreにSpecial Tracksがなく、Coreの歌詞・歌唱参照に不整合がある場合、移行前検査は "vocal-references-unverified" を報告する。パッケージでは対象のScoreパスと参照診断を返す。参照フィールドを特定できる場合は実際のJSON Pointerを返す。適格性が確認できるまで変換を保留し、入力の完全バイトを保持する。例えば、Voice台帳にないIDをVocalPerformanceが指す入力は、版文字列を書き換えて移行しない。


パッケージの初期移行判定では、Manifestの `documents` にある全宣言を対象外として報告する。任意の未知文書も含め、6.0での扱いが未定の宣言を移行時に脱落させないためである。履歴メンバーのバイト照合は、呼び出し側が上限付きで取り出したメンバーに対して行い、履歴全体の構造および参照の検査と併用する。

1. 移行前検査で元のバイトと版、必須の依存を確認する。未知の必須Owner、解決できない素材、アクティブで新版が未定義のProfileがある場合は、その位置と原因を報告する。
2. 新しいScoreを別のバイト列として作り、音楽のID、時計、単位、未知の任意データを維持する。アクティブな意味へ影響する変更は対応を明記する。
3. 新しいアクティブ文書に必要なpinを依存順で計算する。同じ内容の素材は元バイトとダイジェストを維持し、書き直したScore・文書には新しいダイジェストを付ける。
4. 旧Scoreとそのpinを持つ文書や通知を、新しいpinへ書き換えて過去の記録として保存することはできない。移行元履歴は元バイトをそのまま保持する。
5. 完成した新しいZIPを検査し、新しい全体識別子と移行報告を得てから利用側へ渡す。入力ZIPを上書きしない。未対応のアクティブ意味を履歴へ退避するだけで、互換移行の成功としない。

単体Scoreの移行元バイトは、作成したScoreとは別の成果物に保持する。パッケージ化する場合は上記の履歴規則を使う。逆方向の出力は、基準版で各Ownerの意味とpinを表せるか個別に検査する。

Production 0.7にAudio Model 1.0.0があり、保存Renderが空か未指定の場合、そのAudio Modelと素材束縛が試作の検査を通れば移行対象とする。例えば解析と音源分解を持つProductionでは外側の版とScore pinを更新し、Audio Modelのトークンと素材は元のまま保持する。

保存Renderの移行には明示指定を要する。元のScore、計画、素材pin、リージョンが試作検査を通り、計画がreadyで、元Renderに拡張がなければ新記録を発行できる。アクティブなScoreの変更は版トークンに限定し、出力素材と編集計画を維持する。新記録は旧IDと重複しないID、新ScoreのSHA-256、`stored-output-only` を持つ。例えば旧IDが `migration-render-1` の場合、新ID候補を `migration-render-2` に進める。

Renderの既存 `extensions` 構造を使い、`org.ostf.render-migration` の版 `1.0.0` に `sourceHistoryId`、`productionPath`、`renderId`、`scoreSha256` を記録する。参照先の履歴は元の完全ZIPであり、元Renderとpinを変更しない。この記録が示すのは既存の音声を再利用した移行であり、別の処理系による音響上の再現性は未検証のままとする。履歴参照は利用側が上限を指定して開く。

移行証拠の照合は、現行Productionの指定Renderを起点とし、参照する履歴IDをManifestの直前移行元と比較する。開いた元ZIPから試作Writerと同じ規則でScoreとProductionを再構成し、両文書の完全バイト識別子とProduction素材束縛ごとのSHA-256・長さを比較する。例えばRenderの注記だけを変更してManifestのSHA-256を更新した場合も、現在の文書は元の移行出力との照合に失敗する。成功時は元Render IDと履歴・出力素材の識別子を返す。

Validatorは明示されたRender移行証拠を対象に、直前の元ZIPを独立した上限で一度だけ開く。診断には対象メンバーとJSON Pointerを含める。移行参照の値はProductionの拡張フィールド、履歴ZIPの問題はManifestの履歴エントリー、文書全体のバイト差はその文書のルートを指す。

単体移行の試作範囲は、Core 5.4.0として読み込め、Songの旋律・歌詞参照を解決でき、`resources` が空のScoreとする。素材宣言がある場合は、解決の証拠を扱えるパッケージ経路または将来の単体素材解決契約を必要とする。単体の試作読取は素材解決とは独立して元バイトを保持する。変換結果には元と出力の完全バイト識別子を付ける。

## アクティブコンパニオン移行の設計案

5.4.0の `schema/ostf-production-session-0.7.schema.json` はScoreの `formatVersion` を `5.4.0` に固定する。`schema/ostf-musical-expression-1.0.schema.json` と `schema/ostf-portable-dsp-1.0.schema.json` には `productionSha256` がある。正しい順序は、Scoreの完全バイトを確定し、新しいScore pinを持つProductionを確定し、続けてProductionに依存するExpressionとDSPを確定してから、各メンバーを指すManifestのダイジェストを更新することとする。たとえばDSPがProduction素材を参照するとき、旧Productionのダイジェストは元ZIP内に保持し、アクティブなDSPは移行後のProductionに束縛する。

`OSTF-Production-Session` の試作版は `0.8.0-draft.1` とする。元版0.7.0の構造を引き継ぎ、`profileVersion` と `score.formatVersion` の定数を試作版に置き換える。Manifestの文書宣言も同じ版と実バイトのSHA-256を使う。Scoreの文書IDと改訂ID、ProductionのパスとID、素材束縛は保持する。`audioModel` はSource・Object・waveform記述の読み込みに対応し、元版からの自動移行は引き続き個別に検討する。空でない `hostExtensions` は試作対象外とする。`portableDspGraphId` がある場合は、対応するグラフの存在とDSPのProduction pinを要求する。

`OSTF-Musical-Expression` と `OSTF-Portable-DSP` はそれぞれ `1.1.0-draft.1` とする。元版1.0.0の構造を引き継ぎ、版とScore pinを更新する。`productionSha256` が宣言されている場合は、移行後のProductionのSHA-256に更新する。文書宣言の配列順は維持する。Expressionの `extensions` とDSPの文書・グラフ拡張は別途検討を要する。

Expressionのレポートは、固定例03のように `basis: "authored-fixture"` で証拠素材を参照しない場合、試作移行で保持できる。レポートIDが一意であり、参照先のInterpretationとそのLaneを解決でき、各Mappingに評価1件が対応し、評価の寄与LaneがInterpretationの入力Laneに含まれることを検査する。レポートとInterpretationのバイトは維持し、提案値はScoreへ適用しない。実装レポートや証拠付きレポートは、元の実行対象と証拠の由来を保証する別の移行契約を必要とする。

DSPの `renderAlternatives` は、`relationship: "unassessed"` かつ `basis: "authored-fixture"` の関連付けを保持できる。Production pin、デバイス、グラフ、チャンネル、Region、Tick範囲、束縛された音声素材を検査し、既存の保存選択と音声バイトを維持する。固定例05の `retained-region` は移行後も保存選択に残る。変換によってレンダリングや音響等価性の主張は発生しない。

他のコンパニオンの経路では、さらに各新版の識別子と許容組み合わせを定める。保存済みレンダーや生成アサーションの意味が新版でも維持されるかを判断できない場合、元ZIPを保持し、アクティブ移行の阻害要因として報告する。

### コンパニオンの原典対応表

固定5.4.0の役割と参照の原典は `docs/PACKAGE_AND_MIGRATION.md` §2・§3・§5 と各役割の固定スキーマにある。候補でアクティブな六つの役割の版は、移行台帳の `companionVersionTransitions` と候補Manifest・ペイロードの定数で照合する。

| 役割 | 固定5.4.0の版 | 6.0候補の版 | 候補で確認する意味条件 |
|---|---|---|---|
| `productionSession` | Production Session 0.7.0 | Production Session 0.8.0 | アクティブScoreの版と完全バイト識別子を照合し、リソースを宣言された束縛で解決する。 |
| `expression` | Musical Expression 1.0.0 | Musical Expression 1.1.0 | Score pinと、ある場合はProduction pinを現行メンバーと照合する。固定例03の保持条件は上記のレポート規則に従う。 |
| `dsp` | Portable DSP 1.0.0 | Portable DSP 1.1.0 | Score・Production pinと素材参照を照合し、固定例04・05の保持条件を適用する。 |
| `distributedSession` | Distributed Session 0.7 | Prepared Distributed Session 0.1.0 | 準備済み状態を候補Scoreに束縛する。固定0.7の既存セッションの移行可否は[版とスコープ](#版とスコープ)に従う。 |
| `generation` | Generative Music 1.1.0 | Package Evidence 0.1.0 | 過去の生成要求・結果は元の対象に結び付けて保持する。候補の証拠文書を作成する場合は現在の対象を明示する。 |
| `reproducibility` | Reproducibility 1.0.0 | Package Evidence 0.1.0 | 過去の主張と観測を元の対象に結び付けて保持する。候補の証拠文書は現在の対象を示し、保存だけでは実行結果を表明しない。 |

例えば、候補のProductionとExpressionがそれぞれ構造検査を通過していても、Expressionの任意のProduction pinが旧版の完全バイトを指す場合は、アクティブな候補パッケージとして意味検査に失敗する。対応表は既存の候補規則への索引であり、版や保存形式を追加しない。

### 生成と再現性の証拠

Generative Music 1.1.0の `contexts` は `projectResourceId` と `scoreSha256` を持ち、必要に応じて `productionSha256` も持つ。固定例10の要求は元コンテキストを、固定例12の候補は元コンテキストと出力コンテキストを参照する。移行後に外側のScore pinだけを更新すると、過去の要求や候補と現在の状態が混同される。要求を新状態に適用する場合は、新しいコンテキストを確定して新しい要求を明示的に作成する。過去の候補や評価は元の対象に保持する。

新しい閉じたコンテキストを作成する設計では、固定5.4.0の `COMPLETE_MANUAL.md`「3.2 History-free context snapshot」の依存条件を継承する。スナップショット内の宣言済み素材は内部バインディングで解決し、`externalAssets` は省略するか空とする。親の任意外部素材の記述子は親に保持する。固定例10では、内側だけに任意外部素材を加えて外側のSHA-256と長さを更新した場合にも、閉じたコンテキストとして扱えない。元の照合記録と移行元ZIPは保持できる。

Reproducibility 1.0.0の `claims[].subject` と任意の `reference` は証拠の対象を表す。固定例09の `observations` も元の主張に結び付く。新状態について主張する場合は、新しい対象を明示し、その対象に対する証拠を得る。以前の主張や観測を履歴で閲覧しても、新しい状態での検証結果は変わらない。

試作SDKは両文書を含むパッケージのアクティブ移行に `draft-evidence-reissue-required` を返す。履歴に格納された元パッケージは、利用側が `project` レコードのIDと別のZIP上限を指定した場合にのみ開く。元のManifest 1.4.0を確認し、そのパッケージの文書パスと束縛のスコープ内で証拠へアクセスできる。入れ子のパッケージから要求を送信したり、現在のパッケージに候補を適用したりする処理は発生しない。

### 新状態の束縛を作成する試作プロファイル

パッケージ内の試作文書 `OSTF-Draft-Package-Evidence` `0.1.0-draft.1` は、役割 `generation` と `reproducibility` をそれぞれ最大1件宣言できる。`subject` は、Manifestの `documents` からこのファミリーの記述子だけを取り除いたJSONオブジェクトとする。残る記述子の順序、Score、素材、束縛、履歴などの値を照合する。文書の `id` はManifestの記述子と一致させる。自分と他方の証拠文書の記述子を射影から外すため、生成文書と再現性文書をどちらの順でも追加できる。例えばDistributed Sessionを先に追加したパッケージでは、その記述子は両文書の対象に含まれる。対象の値を変更する場合は証拠文書を新しく作成する。Schemaは `native-package-evidence.draft-1.schema.json` を参照。

このパッケージ内文書は対象を記録するものであり、生成文書には要求や候補を格納せず、再現性文書の `assertion` は `unknown` とする。元の5.4の実行・候補・観測は元の成果物と履歴に維持する。

Manifestの `title` を変更する試作処理では、格納済みの各証拠文書に未使用のIDを明示して再発行する。変更後のManifestから対象を再構成し、証拠文書のパスを維持しながらManifestの文書IDとダイジェストを更新する。Scoreと他のZIPメンバーは元バイトを維持する。結果とともに編集前の完全ZIPと旧証拠文書の完全バイトを返す。例えば `context-bound` から `context-reissued` への再発行は、新しいパッケージの題名に対応する。Scoreの `song.title` も変更する場合は別の操作を要する。

Scoreの `song.title` を編集する操作では、既存の文字列トークンだけを置き換え、Manifestの題名を維持する。Score、Production、Productionを参照するExpression・DSP、Manifestの順でダイジェストを確定し、更新後のManifest射影から証拠文書を再発行する。Scoreの文書ID・改訂ID、履歴と素材は維持する。準備済みDistributed Session、Expressionレポート、保存済みレンダーや拡張など、元の識別子への参照を別途確認する必要がある文書があれば編集を拒否する。元ZIPを保持したまま、新ZIPを読み直してから返す。

試作Scoreの副題は文字列で追加または置換し、明示的なnullで削除できる。タイトルと同じ参照更新と証拠再発行を行う。保存RenderがないAudio Modelは検査済みの文書として保持し、Productionの外側のScore参照を更新する。保存Renderを含む場合、Manifestの題名編集でScoreとProductionの完全バイトおよびRender履歴参照を保持できる。埋め込み証拠がなければ新しい証拠文書IDの指定は空とする。

保存Render付きのScoreタイトル・副題変更は明示的な再発行指定を要する。対象は検査済みのready計画のRenderとし、Renderの拡張は試作のRender移行・Score編集の由来記録に限る。旧記録は編集前の完全ZIPに保存し、そのZIPを `kind: "project"`、`formatVersion: "2.0.0-draft.1"` の履歴メンバーに追加する。既存の `migration.sourceHistoryId` は元の移行を指したままにする。

新しいRender IDは編集前ZIPのSHA-256と連番を使って生成し、既存IDとの衝突を避ける。新しいScoreのSHA-256と `stored-output-only` を記録する。拡張 `org.ostf.render-score-edit` の版 `1.0.0` は `sourceHistoryId`、`productionPath`、`renderId`、旧Scoreの `scoreSha256`、編集対象の `field`（`title` または `subtitle`）を持つ。出力素材の再生成は発生しない。編集後も現行の参照が解決できることを読取検査で確認する。旧ZIPを開く際は別のZIP上限を使う。

再発行証拠の照合では、宣言されたフィールドだけを編集前Scoreに適用し、現行Scoreと完全バイト識別子が一致することを求める。同じ再発行規則でProductionを再構成し、元Render ID、旧Score pinを含めた完全バイト識別子とProduction素材束縛を比較する。例えばタイトルと副題を同時に変更したものをタイトル編集1件として記録した場合は照合に失敗する。既存履歴レコードと移行元参照の保持も検査する。

複数段階の照合は指定のRenderから直前の履歴へ順に進み、段数、履歴ZIPの累積サイズ、累積展開量の上限を適用する。例えばタイトル編集と副題編集の後に5.4の移行元へ戻る場合は、編集2段階、移行1段階として照合する。5.4への到達、由来リンクのない記録での終了、中断を区別する。中断時は照合済みの段階と、中断位置の文書パス・JSON Pointerを返す。

ローカル試作 `OSTF-Draft-Evidence` `0.1.0-draft.1` は、指定したパッケージの外部文書とする。形状は `native-evidence.draft-1.schema.json` を参照。呼び出し側は新しいIDと `generation-context` または `reproducibility-claim` を明示する。試作SDKはZIPを再検査し、外側の完全ZIPとScoreのSHA-256およびバイト数を `subject` に記録する。完全ZIPを対象にすることで、Production、Expression、DSP、素材と束縛を含む具体的な成果物を指定する。同じ音楽内容で再圧縮した成果物も別の対象となる。対象ZIPの内部メンバーへの格納には、自己参照しない別の識別方法を必要とする。

任意の `historicalSource` は対象ZIP内の `project` 履歴レコードのIDと完全バイト識別子を記録する。元ZIPを根拠資料として閲覧する手掛かりであり、新しい対象への実行証拠は追加しない。たとえば固定例10を履歴に含む試作ZIPから生成コンテキストを作る場合、`subject.artifact` は現在のZIP、`historicalSource.artifact` は固定例10の完全ZIPを指す。再現性の主張には初期値 `assertion: "unknown"` を設定する。要求、候補、主張の根拠・観測を発行するアクティブプロファイルは別途定義を要する。

検証は外部文書と対象ZIPそれぞれに指定された上限を適用する。JSONの重複キーを拒否し、順序や空白を除いた文書の値を再計算された束縛と照合する。未知フィールド、許可されていない主張値、ZIP・Score・履歴識別子の不一致は検証に失敗する。成功時も受領したJSONの元バイトを保持する。

### アクティブな要求と結果の設計案

候補OSTFPを生成入力として調べるホストは、Manifestの `generation` ロールと呼出側が選んだIDでアクティブなコンテキストを特定する。Package Evidence 0.1.0の `generation-context` とその `subject`、Score・同梱文書・素材の束縛を検査し、既知の資源または必須文書に未解決の依存関係があれば入力の確定を保留する。履歴内の同名文書と `reproducibility` ロールは選択対象外である。

受理したホストは、コンテキスト文書と外側のOSTFPそれぞれの完全バイトのSHA-256・長さを記録できる。同じ入力で作業を再開するときは、元のOSTFPの識別子を指定して再検査する。例えばManifestの末尾改行だけが変わっても、同一アーカイブを必要とする要求には `SDK.STALE_ARTIFACT` を返す。これはローカルの入力検査であり、送信する履歴・素材の選択、生成の実行、結果の採用はそれぞれ別の操作で扱う。

生成要求の入力には、検証済みの `generation-context` と新規の要求IDを用いる。5.4の `baseContextId` と編集範囲の契約を引き継ぎ、指定された対象だけを書き込み可能とする。保護対象と閲覧専用の近傍コンテキストは適用可能範囲を広げない。時計、Tick範囲、対象IDと参照資産は現在のコンテキストで解決する。送信前に同一コンテキストのバイト識別子を再確認する。

外部Context証拠の作成・検証は、試作ZIPとScore、および指定された履歴メンバーの識別子を照合する。要求の基点または結果として使う段階で、試作SDKはさらに外部素材、未束縛の宣言、解釈できない必須文書、未解決の素材使用を検査する。例えば任意外部素材が残るZIPでも識別子を記録できるが、その証拠を使った要求や結果は `SDK.UNRESOLVED_RESOURCE` になる。照合は履歴ZIPの識別子を含めて行い、現在の成果物の内部依存に適用する。ワイヤ形状や版番号は変えない。

`OSTF-Draft-Generation-Request` `0.1.0-draft.1` の形状は `native-generation-request.draft-1.schema.json` を参照。`baseContext` はコンテキストIDと受領JSONの完全バイト識別子を持つ。最初の実装では、`scope` に既存Core Track 1件、Score Tick時計と実ScoreのPPQ、半開区間 `[startTick, startTick + durationTicks)` を記録する。終点は最大安全整数以下とする。既存ノートの最後の位置から編集可能な終端を推定しない。たとえば `lite.melody` Trackに対する `startTick: 0` と `durationTicks: 480` はTick 480を含まない。要求の検証は、生成結果の編集範囲検査とは別に行う。

結果は要求IDと元コンテキストの識別子を保持し、出力コンテキストを別に宣言する。候補の受領、出力パッケージの照合、編集範囲の検査、採用をそれぞれ明示する。固定例12にある評価および再現性の主張は、それぞれが指す元の成果物に残す。新しい候補への主張には、該当する出力と根拠を新規に対応付ける。試作外部文書が作成または検証できることから、生成の実行や候補の採用は推論しない。

試作結果文書 `OSTF-Draft-Generation-Outcome` `0.1.0-draft.1` は、要求、元コンテキスト、出力コンテキストそれぞれのIDと完全バイト識別子を持つ。元・出力パッケージを個別に検査し、それぞれに対してコンテキストを照合する。元と出力のコンテキストIDは異なり、パッケージの完全バイト識別子も異なる。要求のJSONを整形し直すと識別子は変わる。Schemaは `native-generation-outcome.draft-1.schema.json` を参照。

採用前の差分検査では、同じIDを持つ前後のTrack、Clip、Noteを照合する。最初の実装対象は、変更前後で同じ位置と長さを持つClip内のNote編集とする。NoteのScore Tick範囲はClip開始TickとNoteのClip内開始Tickを加算して求める。追加は新しい範囲、削除は古い範囲、更新は両方の範囲が、要求の半開区間に完全に含まれることを確認する。たとえばNoteが `[320,560)` にある場合、`[0,480)` ではそのNoteを変更できない。Scoreの他のTrack、時計、Timeline、参照先と他のパッケージメンバーに対する変更には、対応する検査契約が必要となる。結果文書の照合だけでは、この差分検査を通過したことにはならない。

試作のScore差分検査では、非負のClip内開始位置と正のTick長、整数MIDIピッチ、任意のノートオンベロシティを持つNoteの追加・削除・更新に対応する。変更されないNoteの詳細フィールドは保持する。Clipの範囲外に出るNote、変更対象に詳細フィールドがあるNote、存続するNoteの相対順序変更は、この検査の対象外とする。検査結果はScoreに限定し、他のZIPメンバーやManifestの差分には別の検査を必要とする。

試作のパッケージ差分検査では、前後のメンバーパス集合とScoreのパスを一致させる。ManifestではScoreと対象コンパニオンのダイジェストだけが変わり得る。対象コンパニオンは、受領前の文書からScore pinと既存のProduction pinだけを書き換えて作れる完全バイト列と照合する。その他のメンバーは、素材、履歴、追加文書を含め元のバイト識別子を維持する。アクティブコンパニオンがあるときのNote追加・削除や、レポートまたは保存済みレンダーがあるときのNote変更には、依存を更新する追加契約を必要とする。

採用時は利用側が明示的に選んだ候補について、パッケージ差分検査を完了し、現在のZIPの識別子が検査済みの元ZIPの識別子と一致することを確認する。永続ストアの現在値の比較と候補への切替は同じ原子的操作で行う。別の変更が先に反映された場合は候補を適用せず、現在値に対する検査をやり直す。同じ採用要求の再送は、同じ元・候補・結果文書の識別子である場合に限り、既存の適用結果を返せる。

両SDKのローカル実装は、既存の条件付きチェックポイントストアを使う。チェックポイントは4バイトのビッグエンディアンのヘッダー長、`OSTF-Draft-Adoption-1` を示すJSONヘッダー、完全ZIPから成る。ヘッダーに採用IDと元ZIP・候補ZIP・結果文書の識別子を含む。ストアの名前空間はプロジェクトごとに確保し、初期化は未作成時だけ許容する。比較した現在値のストア改訂を指定してチェックポイント全体を更新する。確認応答が途絶えた場合は保存内容を読み直す。保存を確認できないときは `unknown` を返し、同じ操作中に書き込みを再送しない。

第1版のパッケージ変換器は、Scoreの版文字列の位置をJSONとして特定する。Scoreのそれ以外のバイトと素材は保持する。Manifestでは版、Scoreのダイジェスト、履歴と移行元参照のみを変更する。試作出力にはstored ZIP32を使う。サイズやメンバー数が呼び出し側の上限に収まらない場合は出力を返さない。履歴の保存先は既存メンバーとの衝突を避けて選ぶ。

## 照合例

固定例10の元ZIPは21,793バイトで、SHA-256は `314929837f4ab1940016f8d1416d0f1395e8f410bbc7064a97aec007f5781873`。これを履歴メンバーとして保持した場合、履歴の識別子は同じ値となる。固定例10にはアクティブな5.4コンパニオンがあるため、上の初期試作範囲でそのまま移行できると判定しない。対応する新Profileとpin規則を確定して検証する必要がある。

## 単体Coreの5.4への逆投影

Special Tracksを含むScoreは、試作移行の入力時と5.4への逆投影時に、継承した歌詞文書・Voice・VocalPerformance・Chorusの参照と、対応範囲内のCore ID衝突を検査する。宣言順とIDは維持し、衝突の修復やVoice割当の推測は行わない。OSTFPの移行履歴から元の完全ZIPを復元できる。

試作移行の事前判定は、ScoreのSpecial Tracks検査に失敗した場合、元のバイト識別子とパッケージ検査結果を保持し、ScoreパスとSDK診断を移行阻害要因に含める。

固定5.4.0のCoreスキーマと参照意味に戻せる試作Scoreを対象とする。SDKは5.4候補に既存の移行前検査と順方向移行を適用し、入力試作Scoreが完全バイトで再現される場合に限り出力する。例えばルートversion文字列が通常表記なら他のJSONトークンを保持する。順方向移行では再現できない試作版のエスケープ表記は未対応とする。5.4側の版文字列は正準の5.4.0となり、過去の5.4原本で使われた版の表記までは復元しない。権威ある元ZIPの取り出しと、現在の複数文書を旧版で利用するための逆投影は個別に扱う。後者では文書と素材の束縛を再構成し、旧版で表現できない機能を診断する必要がある。スキーマ変更はない。

## 現在の試作OSTFPの5.4への逆投影

固定5.4.0のManifest 1.4.0と、アクティブなProduction 0.7.0・Expression 1.0.0・Portable DSP 1.0.0の束縛を使う。例えばExpressionのproductionSha256は投影後のProductionの完全バイトを指す。SDKはScore、文書、Manifestの該当版とハッシュを更新し、素材と任意の対応済み補足文書を完全バイトで保持する。試作固有の履歴と移行参照は投影先に含めず、履歴IDを結果で報告する。元の試作ZIPは結果に保持する。試作生成・再現性証拠がある場合は既定で拒否する。試作のpreparedセッションは参加者表を明示した場合に再発行できる。出力は5.4パッケージ読取と既存の移行適格性検査に通す。継承スキーマの変更はない。

固定5.4.0 COMPLETE_MANUAL §9 AUDIO-RENDER-01 に従い、readyの計画を持つ保存Renderを投影後のScoreのSHA-256に再束縛する。入力・出力・設定の素材は元の束縛とバイトを保持する。新しいRender IDとstored-output-onlyを付け、org.ostf.render-baseline-projection 1.0.0 のdataに sourceArchive（元試作ZIPのSHA-256とbyteLength）、productionPath、renderId、scoreSha256 を記録する。例えば編集済みScoreのRenderを投影すると、来歴のscoreSha256は試作Score、Render本体のscoreSha256は5.4 Scoreを指す。既知の移行・Score編集来歴は正確な試作ZIPに残る。未知のRender拡張やreadyでない計画は拒否する。5.4の拡張形状を利用し、スキーマ変更はない。

独立照合では、呼び出し側が渡した試作ZIPの完全バイト識別子を最初に確認し、その後にRender参照と関連素材を比較する。SDKは提供されたZIPに対して逆投影を再実行し、5.4側のメンバー集合と各メンバーの完全バイト識別子を照合する。素材の束縛を含むManifestも照合する。例えばZIPメンバーの並べ替えは受理し、投影後にManifestの題名や素材を変えた場合は該当パスを返す。双方に別々のZIP上限を適用する。来歴からのZIP取得や保存音響の検証は行わない。

一括照合は同一の供給元ZIPを指す投影来歴を対象とする。来歴別の元ZIP識別子を調べ、逆投影結果との比較を共有する。例えばPCMを差し替え、5.4パッケージ内のハッシュだけを整合させても、元ZIPの逆投影を再現できないため照合は成立しない。照合は来歴の検証であり、5.4スキーマに変更を加えない。

### 同梱文書の逆投影を阻む条件

#### 役割別の変換診断

事前検査では次の阻害理由を文書パス付きで返す。Writerが未解決の阻害理由により変換を中止する場合、SDKは `SDK.UNSUPPORTED_FORMAT` を返す。既に読込段階で検出した構造不一致や参照切れには、その段階の診断を適用する。

| 役割 | 操作と条件 | 事前検査の阻害理由 |
|---|---|---|
| `productionSession` | 5.4からの移行で、保存Renderや未知拡張に追加の判断が必要 | `draft-production-review-required` |
| `expression` / `dsp` | 5.4からの移行で、現在の限定再束縛では解釈できない拡張や保存済み結果がある | `draft-companion-review-required` |
| `distributedSession` | 固定0.7の文書を対応する準備済みスナップショットへ変換する条件を満たさない | `draft-companion-unsupported` |
| `distributedSession` | 5.4への逆投影に必要な準備済みセッションの再発行条件が未指定 | `distributed-session-state-projection-required` |
| `generation` / `reproducibility` | 固定5.4の証拠を現在のManifestへ移行するための明示指定がない | `draft-evidence-reissue-required` |
| `generation` | 5.4への逆投影で、候補証拠の元バイトを別途保持する指定がない | `generation-subject-reissue-required` |
| `reproducibility` | 5.4への逆投影で、候補証拠の元バイトを別途保持する指定がない | `reproducibility-subject-reissue-required` |

例として、Manifest上の証拠メンバーのハッシュが正しく、証拠の `subject` が以前のManifestを指す場合は `SDK.STALE_ARTIFACT` を返す。現在の対象に対する再発行が必要になる。上表の阻害理由はTypeScriptとPythonの変換事前検査に対応し、Rustの読取APIは候補証拠の対象不一致を同じ診断で報告する。 保存Renderで `draft-production-review-required` を返した場合、レビュー抽出は対象Production文書の完全バイトと元ZIPの識別子を返す。抽出では再発行を行わず、抽出上限は要求した文書の完全バイトに適用する。 Renderの明示再発行が許可するのは、対応する保存出力の再束縛までとする。未知のProductionホスト拡張が併存する場合は独立のレビュー条件を適用し、同じProductionパスで保留する。

固定0.7の実行イベントを持つ5.4パッケージでは、レビュー用の抽出結果に、固定Scoreを含む元ZIPとイベント文書の完全バイトを保持する。例えば `sessionStarted` のUTCアンカーや状態改訂を読み替えて、6.0候補の準備済みスナップショットとして採用することはできない。固定イベントの再生や複数時点のイベント列の再構成を行う場合は、固定0.7側の契約と元のイベント履歴に従う。

試作生成・再現性の証拠はManifestの射影を対象にする。固定5.4.0の schema/ostf-generative-music-1.1.schema.json と schema/ostf-reproducibility-1.0.schema.json に基づく能動的な証拠に変換するには、投影後の対象に対する根拠と明示的な再発行が必要。固定5.4.0の schema/ostf-distributed-session-0.7.schema.json のスナップショットにはScoreの文書・改訂IDとハッシュがあり、試作のprepared状態から旧版状態への写像と、投影後のScoreに対する束縛を同時に確定する必要がある。

事前検査は一つのZIPに三種の文書が入っていれば、Manifestの順に三件の阻害理由を返す。例えば generation-subject-reissue-required は生成文書のパス・版・元の記述子位置を含む。これは同梱文書の役割に関する検査で、全体の変換可否はWriterが別途検査する。スキーマ変更はない。両SDKは投影できない文書を、元ZIPの完全バイト識別子、元のManifest位置、各文書の完全バイト列と識別子を伴う保全用の結果として返せる。例えば同じパッケージに生成・再現性証拠があれば、両文書を元の順序で列挙し、文書バイトの合計に指定上限を適用する。旧版文書の再発行は別途明示する。

Distributed 0.7の固定スキーマはpreparedにpositionを要求しない。両SDKの独立発行APIは、明示された参加者ID、種類、担当Track一覧から参加者表を作る。試作の権限者が参加者表に存在すること、担当TrackがScoreに存在すること、試作スナップショットとScoreが束縛されることを確認する。5.4 Scoreはルート版だけを変更した予期バイト列に一致させる。そのSHA-256を新規prepared文書に記録する。例えば二番目のVisitを選択した試作状態の開始情報はAPI結果に返す。positionと時計情報の無い旧版文書にはVisit位置を追加しない。元文書と元ZIPの識別子を結果に保持し、スキーマ変更は行わない。5.4 OSTFPへ同梱する場合は既存の文書ID、パス、役割を維持し、ManifestのfamilyをOSTF-Distributed-Session-0.7、versionを0.7とする。文書のSHA-256と投影後Scoreとの束縛を5.4 Readerで再検査する。例えば session/prepared.json の試作文書は同じパスの0.7文書へ置き換え、元の文書バイトは結果の元ZIPで保持する。参加者表の明示が無い場合は事前検査と同じ阻害理由を返す。独立照合では、呼び出し側が元ZIPと参加者表を別々に与える。両SDKは再発行を含む逆投影を再実行し、5.4 ZIPの各メンバーとManifestを完全バイト識別子で照合する。例えば参加者の担当Track一覧が異なると、セッション文書のパスで不一致を報告する。Renderの来歴照合だけを呼び出した場合、再現に使う参加者表は5.4文書から読むため、独立に指定した参加者表との一致を確認するにはセッション照合を使用する。

### 5.4逆投影の外部来歴

候補OSTFPから5.4への投影では、Manifest 1.4が受理する `onMissing: "warn"` の外部素材を宣言のまま維持する。素材を取得せず、未解決の状態と認可要件を維持する。 `onMissing: "fail"` の欠落は読込時に拒否し、他の投影条件も適用する。初期草案の投影と5.4からの移行の対応範囲は従来どおりとする。

固定 schema/ostf-reproducibility-1.0.schema.json のResourceを用い、逆投影の再現照合後に元試作ZIPをsource、5.4 ZIPをoutputとして外部報告に記録する。outputのdependenciesはsourceを指す。両リソースは別々の明示URIと完全バイト識別子を持ち、報告のScore pinは投影後のScoreを指す。例えばpreparedセッションを含む場合は元の参加者表も再現照合に用いる。実行、観測、再現性主張は追加しない。報告をZIP外に置くことで報告自身のハッシュ参照を避ける。継承スキーマは変更しない。

固定 schema/ostf-generative-music-1.1.schema.json のContextは、過去の生成・再現性・交換履歴を含まない音楽状態のsnapshot-projectを要求する。両SDKの発行経路は対象ZIPを独立に開き、Score・Production・Expression・Portable DSPに限定した同梱文書と完全束縛を確認する。外部Context文書には新規ID、明示URI、ZIP全体の識別子、Scoreと必要なProductionのハッシュを記録する。例えば元ZIPと同じ音楽内容を再圧縮すると、Contextのリソースハッシュは別の値になる。旧要求・候補・採用は発行せず、スキーマ変更はない。明示の証拠保全付き逆投影では、指定したバイト上限内で、生成・再現性証拠の記述子とメンバーを5.4出力から外す。例えば evidence/claim.json の完全バイトと識別子、Manifest位置を結果に保持し、元ZIPも返す。他の文書のトークンや素材は従来の逆投影規則に従う。外部来歴の発行、Render個別・一括照合、準備済みセッション照合でも同じオプションで再現する。生成コンテキストを再発行する場合は、照合した直後の5.4出力を保存し、それを独立したスナップショットとして親OSTFPに同梱する。例えば旧生成証拠は元ZIPに残り、親の新規1.1生成文書は検査済みの5.4音楽状態を指す。

同梱APIは、親のScore、Production、Expression、Portable DSPと素材束縛をスナップショットと比較し、新規に文書・素材・generationResourceの記述子を追加する。例えば generation/snapshot.ostfp は元のスナップショットZIPを完全バイトで保持する。別のスナップショットを持つ場合は音楽状態の一致を確認する。既存の生成文書があれば拒否し、過去の要求や候補を上書きしない。出力は再読込して資源を解決し、同じ音楽状態か確認する。スキーマ変更はない。既存の生成文書についてもactiveContextIdとprojectResourceIdを確認し、解決したsnapshot-project ZIPのScore、Production、音楽文書と素材を照合する。例えばgenerationResourceの束縛が無い場合は生成文書の /contexts/0/projectResourceId に診断を返す。生成文書が無いパッケージはabsentを返す。外側ZIPの構造エラーはSDKエラーになり、スナップショットには別の上限を適用する。検査はアクティブな音楽コンテキストに限る。

### Note候補の保存Render依存

AUDIO-RENDER-01に従い、Note変更後のScoreへ旧Renderのpinをそのまま付け替えない。事前検査は元ZIP・新旧Score・旧出力素材の識別子とRenderのscoreSha256位置を返す。例えばdeltaの出力素材が元ZIPに残っていても、Scoreが異なれば現在の候補に対する有効性を示す根拠にはならない。候補作成は対象Renderを示して拒否する。メタデータ編集や版移行の場合の既存契約は個別に適用する。新Score向けに別途供給されたRenderの取り込みには、新しいScore pin・出力素材の所有者と完全バイト・再生条件を検査する契約が必要。

別途供給された代替Renderは、元と候補をそれぞれの上限内で開いて照合する。候補Scoreは呼び出し側が指定した変更後の完全バイトと一致する必要がある。Productionパス、計画、音声・設定入力のpin、対象region、モードと段を維持する。新Render IDは元Render群と重複せず、新出力は元と異なる素材IDおよび完全バイト識別子を持つ。例えば旧deltaに対する新deltaを検査できる。旧バイトのpinだけを更新したケースは拒否する。この検査は選択Renderの束縛を対象とする。候補全域の差分、音響的妥当性、採用の認定は別途行う。

代替Renderのパッケージ差分は、完全バイトを束縛した生成要求・結果と、範囲内のNote更新を前提とする。許容する変更は、単一RenderのID・Score pin・出力Source、出力regionの素材ID、新しい出力資源・Source・束縛の各1件、ProductionとManifestの対応ハッシュに限る。旧素材・旧Source・他の既存メンバーは保持する。例えばProduction.notesも変更した候補は、すべてのハッシュが整合していても拒否する。ExpressionとPortable DSPは、既存のScore・Productionハッシュ欄だけを更新する再束縛を許す。例えばPortable DSPのproductionSha256には、代替Renderと新素材を含むProductionの完全バイト識別子を使う。その他の文書バイトが再現結果と一致することを確認し、既存レポートや代替レンダーを持つ文書は対応範囲外とする。代替Renderの明示採用は、パッケージ差分を検査した後に、元ZIPと現在のチェックポイントの一致を確認する。新旧Render IDを元・候補・Outcomeの完全バイト識別子とともに受領記録へ保存する。同一IDの同一記録は再試行でき、古い元からの新規採用は競合を返す。

Reproducibility文書を明示的に履歴へ移す試作経路では、文書、元の束縛、素材を元ZIPに保持する。試作版の現行集合には共有素材を維持する。新対象の外部証拠には新しいIDとunknownを使い、旧観測を再発行しない。

元パッケージの完全バイト復元は migration.sourceHistoryId を起点とし、履歴識別子と独立したZIP上限を照合する。共有素材を現行集合に残した派生テストでも、履歴に保存された元ZIPの完全バイトを返す。

試作移行の plan-migration は計画だけを返し、migrate-draft は同じ条件で移行可能な場合に新しい成果物を作る。選択できる履歴化は文書パスで明示し、移行元の当時の観測・主張を履歴として扱う。

試作ConverterのAudio Render再発行は明示オプションを必要とする。移行の可否はSDKの限定条件に従い、保存済み出力バイトおよび元ZIPを再発行記録から追跡できる。

移行済みRenderのCLI照合では、記録がない場合と保存済みバイトの来歴が検証できた場合を区別する。検証は保存された成果物と履歴を対象とし、エンジンによる再現を主張しない。

Render来歴のCLIは個々の履歴ZIPと累積読取を制限する。固定版に到達しない場合も、照合済みの段および停止位置を報告し、再レンダーの結果として扱わない。

## 固定5.4.0の証拠文書を含む移行例

固定例09（Reproducibility）と固定例10・12（Generation）では、通常の移行事前検査は対象文書のパス付きで `draft-evidence-reissue-required` を報告する。元ZIPは完全なまま保持される。固定例09では、呼び出し側が `reproducibility.json` の履歴保存を明示して移行できる。草案ZIPのアクティブ文書からそのパスを除き、履歴からは元ZIP全体をバイト単位で復元できる。例10・12では、選択した `generation.json` を同じ方法で元ZIPの履歴に保存できる。履歴に移した文書だけが束縛していた素材はアクティブ集合から除き、アクティブ文書と共有する素材は維持する。履歴から復元した固定例12の候補出力を対象として新しいContextと要求を作成できる。新しい要求は候補出力のスナップショットを移行した成果物に結び付け、元の親パッケージ・候補・要求の識別情報は来歴として保持する。実行結果をアクティブな証拠として再発行するには、新しい対象に対する観測が必要となる。

## 独立したCore拡張を保持する限定編集

Core 5.4.0の `extensions` 宣言を維持する。ベロシティの限定編集を挟んだ試作Coreへの移行と5.4への逆投影では、未知の名前空間のうち依存範囲が `none` で状態が `unverified` の作例について、JSONエスケープや指数表記を含む元の拡張バイトを保持する。未知の拡張の意味や、その拡張が依存する対象を編集した場合の安全性は、この往復から判定できない。

候補OSTFPの限定曲名編集と5.4への投影でも、この条件のCore拡張は元のJSON表記を維持する。適合例では、指数表記とUnicodeエスケープを持つCore拡張を、Manifestで宣言した未束縛のバイナリ素材と同じ候補に含める。ScoreとManifestの識別子が更新された後も、両方の元バイトが保持されることを確認する。

候補の曲名・副題を実際に変更する場合、`status: "current"` かつ `dependencies.scope: "document"` のCore拡張があれば、単体OSTF・OSTFPともに `SDK.UNSUPPORTED_FORMAT` として依存の確認を求める。拡張本文を維持したまま新しいScoreでその有効性を確認できないためである。同じ値の再指定は元バイトを返す。依存範囲の形状は固定5.4のCoreから継承し、スキーマは変更しない。

固定5.4のCoreルート拡張が使う `legacy33/$defs/ref` は、曲名・副題フィールドを参照対象として定義していない。例えば `scope: "objects"` が既存Trackだけを参照する場合、曲名・副題の限定編集はTrackと拡張本文を保持する。そのTrack自体を変更する操作では、別途その依存を確認する。

試作の直接Clipベロシティ編集で値が変わる場合、`status: current` かつ `dependencies.scope: document` のCore拡張があれば、文書全体に対する主張を維持できる根拠が必要になる。両SDKの限定Writerはその拡張のJSON Pointerを診断に含めて編集を拒否する。読み取りによる原本保持は可能。`dependencies.scope: objects` の現在有効な拡張については、固定Coreの型とIDで各参照を一意に解決する。変更するNoteと、そのClipおよびTrackを編集の影響範囲とする。全参照がその範囲外のNote・Clip・Track、または編集で変更しないSection・Chordであれば、拡張を元バイトのまま保持する。いずれも一意に解決できることを要し、参照の不足・曖昧さ、影響範囲との交差、その他の参照種別はレビューが必要と診断する。固定Core 5.4.0の限定Note分割でも同じ条件を適用する。最初の断片が元Note IDを引き継いでも、分割前のNoteへの依存はレビューを要求する。分割の対象外と確認した拡張の内容は元バイトのまま保持する。明示選択したComp出力のベロシティ変更では、対象出力Noteへの依存はレビューを要求する。変更が及ばない元TakeのNoteだけに解決する参照は、Note Linkが両者を結んでいても、その参照と拡張のバイトを保持する。Manifest 1.4.0の限定OSTFP保存経路でも、Scoreを再束縛して再読込した際に同じScore出力を得る。独立したローカル素材は元バイトで保持する。Production Session 0.7.0のルーティングとミキサー自動化を含む作例では、ProductionのScoreハッシュだけを書き換え、ManifestにScoreとProduction両方の新しいハッシュを記録する。Productionからの素材束縛は維持する。

固定5.4互換パッケージでのNote分割の適合例は、変更しないNote・Section・Chordを同時に参照するCore拡張を含む。再読込したScoreが単体分割から得た期待バイトと一致し、ManifestのScoreとProductionの識別子、Productionから取得した素材を照合できることを確認する。

## 固定版コンパニオンの未知拡張を含む移行

Production 0.7.0の `hostExtensions` と、Expression 1.0.0・Portable DSP 1.0.0の文書ルート `extensions` に未知の名前空間がある場合、固定版で読み出した文書と元ZIPを保持する。草案への限定再束縛は、拡張の動作や新しいScoreとの関係を検証できるまで対象パス付きで保留する。ExpressionとDSPの文書ルート、およびDSPグラフの拡張欄が空オブジェクトの場合は、未知のデータが存在しないため移行と逆投影でその欄を保持できる。素材束縛や別文書のハッシュが正しくても、この条件は適用する。固定例03・05から派生した適合試験は固定版スキーマに通る拡張を用いる。候補版がホスト拡張を読み取れる場合でも、固定5.4から草案を経由する標準移行は `draft-production-review-required` を返す。レビュー抽出は文書パス・原本バイト・元ZIPの識別子を返す。所有ホストはScoreのID・改訂・タイムライン範囲・外部状態の依存を確認した上で、候補側の同じ依存が成立することを確認する。所有ホストがレビュー済みペイロードを登録する際は、元の固定OSTFP 1.4と候補OSTFP双方のSHA-256と長さ、および元拡張の名前空間と版を指定する。SDKは元拡張が一意に存在することを確認し、候補で同じ組が未登録の場合に限り、候補の拡張追加規則に従う。

レビュー用の抽出操作は、限定再束縛の確認が必要な元コンパニオンの完全バイトとSHA-256・長さ、および元ZIPの識別子を返す。抽出上限は対象文書の合計に適用し、ZIP検査の上限とは独立に扱う。抽出した文書は元ZIPからの保存資料であり、新Scoreへの束縛や草案への移行を発生させない。
### M5の再束縛対象と版候補

| 形式の段階 | Manifestの版 | パッケージ内Scoreの版 |
|---|---|---|
| 固定5.4 | 1.4.0 | 5.4.0 |
| 第1草案 | 2.0.0-draft.1 | 6.0.0-draft.1 |
| 6.0候補 | 2.0.0 | 6.0.0 |

候補の読込では、Manifestが `packageFormat: "OSTFP"` と `packageVersion: "2.0.0"` を宣言し、Score記述子と実ファイルがともに `OSTF` 6.0.0を示すことを要求する。記述子のSHA-256は実ファイルと一致しなければならない。Manifest単体のスキーマ検査はZIP内部のScore本体を検査しない。パッケージの読込では、SHA-256が一致する場合もScoreの `format` と `version` を実ファイルから読んで照合する。固定5.4と第1草案は対応する読込経路を使用する。履歴として保持する旧版は、アクティブなScoreの版結合には加えない。

素材束縛の参照元は `documentPath`、`resourceKind`、`resourceId` の組で識別する。パスはManifestに宣言された綴りと大文字小文字で照合し、その文書が宣言した該当種類のリソースだけを解決する。同一の参照元の重複束縛は拒否する。異なる文書の参照元は同じ素材を共有できる。候補OSTFPの5.4投影でScoreのリソースを保持する場合、パッケージ内のローカル束縛を解決し、ScoreがSHA-256を宣言していれば実バイトと照合する。単体Core投影ではパッケージの束縛を利用できない。参照先の `assetId` は同じManifestの素材宣言を指し、素材ファイルの長さとSHA-256を照合する。例えばExpressionの語彙リソースは、Production文書に同じIDを指定しても解決できない。

パッケージ内の素材を直接取得できても、文書からの参照が成立したことにはならない。例えばPortable DSPが係数を宣言し、同じURI・長さ・SHA-256の素材が同梱されていても、`dspResource` の明示束縛がなければ文書参照の解決は未成立とする。パッケージの構造読込、文書からの素材解決、参照が必須となる処理の実行可否は、それぞれの操作で検査する。素材解決のAPIは未成立を呼出し元に示す。具体的な戻り値や診断コードはSDKのAPI契約に従う。

既知の文書から参照されない素材も、`assets` に宣言されたメンバーなら、長さ・SHA-256を照合して完全バイトで保持する。対応範囲の曲名編集と5.4投影では、この素材に新しい束縛を付けない。予約メンバー、Score、文書、素材、履歴のいずれにも該当しないZIPメンバーがあれば、候補Readerはパッケージを拒否する。

候補Manifestのアクティブ文書は、以下の版の組み合わせを使用する。各文書の完全バイトのSHA-256は記述子と一致し、本体のプロファイル名と版も記述子と一致しなければならない。文書を旧版に差し替えて記述子のハッシュを更新した場合も、版の不一致は残る。

| 役割 | 固定5.4の系列・版 | 候補ファミリー | 候補版 | 適用する規則 |
|---|---|---|---|---|
| `productionSession` | `production` 0.7.0 | OSTF-Production-Session | 0.8.0 | 素材、編集とホスト状態の意味を継承し、Scoreの版と完全バイト参照を再束縛する。 |
| `expression` | `musical-expression` 1.0.0 | OSTF-Musical-Expression | 1.1.0 | 語彙とマッピングの意味を継承し、Scoreと宣言済みProduction参照を照合する。 |
| `dsp` | `portable-dsp` 1.0.0 | OSTF-Portable-DSP | 1.1.0 | DSPグラフと依存の意味を継承し、Score・Production参照と素材を照合する。 |
| `distributedSession` | `distributed` 0.7 | OSTF-Prepared-Distributed-Session | 0.1.0 | 準備済みスナップショットを候補Scoreに束縛する。固定0.7のイベント列は元の履歴に保持する。 |
| `generation` | `generative-music` 1.1.0 | OSTF-Package-Evidence | 0.1.0 | 元の要求・候補は履歴に保持し、新しいManifestに対する `generation-context` を作成する。 |
| `reproducibility` | `reproducibility` 1.0.0 | OSTF-Package-Evidence | 0.1.0 | 元の主張は履歴に保持し、新しいManifestに対する `reproducibility-claim` は `assertion: "unknown"` とする。 |

各アクティブ役割は同じパッケージに最大1件とする。`generation` と `reproducibility` はファミリーを共有するが、別の役割として数える。型と版の照合点は [候補スキーマの配置表](DRAFT_SCHEMA_BUNDLE.md#公開予定の配置と仕様の対応)、固定版の原典は [適合性台帳](../../registry/conformance-inventory.json) の各系列に示す。

Core 6.0.0とOSTFP Manifest 2.0.0の組み合わせでは、Production Session 0.8.0、Musical Expression 1.1.0、Portable DSP 1.1.0を再束縛先の候補とする。系列名は固定5.4から継承する。例えばProduction 0.7.0のScore pinは5.4.0に固定されているため、新しいScoreと組み合わせる場合はProduction 0.8.0の候補スキーマで版とScore pinを検査する。同じパッケージのExpressionとDSPにProductionのダイジェストがある場合は、新しいProductionの完全バイトから再計算する。元の文書と識別情報は移行履歴で回収できるようにする。

準備済みスナップショットの候補は `OSTF-Prepared-Distributed-Session` 0.1.0。草案から移す際は、文書ID・改訂IDとVisitの計画および座標を照合した上で、候補ScoreのSHA-256とバイト長に更新する。例えば状態改訂0の準備済みスナップショットは同じ計画・Visitの候補Scoreに再束縛できる。稼働中の状態や既存Distributed Session 0.7のイベント列をこの経路で移行することはできない。参加者名簿を省略した準備済みスナップショットも許容し、同じScoreから同じVisit経路を得る。名簿を明示する場合は1人以上を記載し、`authorityParticipantId` に一致する参加者を含める。

GenerationとReproducibilityの埋込証拠の候補は `OSTF-Package-Evidence` 0.1.0。草案ZIP全体を履歴に追加し、両方の証拠記述子を除いた候補Manifestを新しい対象にする。再発行したReproducibilityの主張は `unknown` とする。この処理は生成や再現の実行を伴わない。

保存Renderと埋込証拠を同時に再発行するときは、同一入力の草案ZIPを一つの履歴メンバーとして保持する。証拠の対象には、その履歴と再発行済みProductionの記述子が含まれる。証拠の内容を変更して記述子のハッシュを更新した場合でも、候補Manifestから得る対象と一致しなければ、Readerは `SDK.STALE_ARTIFACT` を返す。

`node tools/build_native_draft_schemas.mjs NEW_DIRECTORY --candidate-rebind` で、この再束縛範囲のローカル候補スキーマを生成できる。ManifestはProduction、Expression、DSP、準備済みDistributed Session、Generation・Reproducibilityの埋込証拠と任意補足を扱う。候補には公開IDを付けない。

両SDKの候補変換は草案OSTFPを検査した後、Score、Production、Productionを参照する文書、Manifestの順に版とハッシュを更新する。既存の素材・履歴・対応する補足文書は完全バイトで保持し、変換前の外側ZIPも結果に返す。候補版のReaderで書き出したZIPを再検査する。候補の版が未確定のアクティブ文書は診断を返す。

保存Renderの再発行は明示的に有効にする。草案ZIP全体を新しいproject履歴として保持し、Renderに新規ID、候補ScoreのSHA-256、`stored-output-only` を設定する。音声と入出力参照を保持する。`org.ostf.render-candidate-migration` 1.0.0には履歴ID、元Productionパス、元Render ID、元Scoreのハッシュを記録する。元の拡張は履歴に残り、未知のRender拡張を含む場合は変換を拒否する。完全一致の検証では選択した履歴を独立したZIP上限で開き、再発行を実行して候補ZIP全体の識別子を比較する。

固定例03（Expression）、04（Portable DSP）、05（DSP fallback）と、例03に両証拠を追加した例は、両SDKで同じ候補ZIPを生成した。

TypeScript SDKの開発ビルド後、`node tools/check_native_candidate_schemas.mjs NEW_DIRECTORY AJV_2020_MODULE_PATH` で、候補Core・Manifestと3種のコンパニオン文書の構造を検査できる。検査ツールはSDKのZIP入出力を使い、読み戻した譜面と文書の実バイトをManifestのSHA-256と照合する。文書のSHA-256が正しくても、古いScoreやProductionへの参照を持つ例は拒否する。候補版SDKの公開ReaderやWriterの検証は別工程とする。
Expression素材の適合例では、文書パスと資源IDからManifestの素材IDを解決し、ZIP内の素材の長さとSHA-256を、素材宣言と文書の資源宣言の両方に照合する。別文書に同じ資源IDがあっても、その文書を代用しない。
両SDKの単体Core候補変換は、5.4への投影と草案への再移行で入力の完全バイトを再現できるCoreを対象とする。変換は最上位の版トークンを更新し、原本と出力のバイトおよび識別子を返す。候補Coreの検査はメタデータとSong参照を対象とする。OSTFPの候補変換はこの操作に含まれない。

候補Coreから5.4への投影は、草案の版を経由して既存の5.4適合範囲を検査する。例えば候補版の値がUnicodeエスケープを使っており、版トークンの置換で再現できない場合は完全バイト保存を保証できないため拒否する。
候補OSTFPのScore副題は文字列で追加・置換し、明示的なnullで削除する。曲名編集と同じ再束縛を行い、素材と履歴を維持する。埋込証拠、準備済みセッション、保存Renderを含む候補は、この経路での値の変更を拒否する。

検査済みの候補OSTFPに保存済みと同じ曲名または副題を指定した場合、変更対象がないため元ZIPの完全バイトを返す。再束縛や履歴追加は行わない。副題が存在しない場合の削除は単体・パッケージともに `SDK.UNSUPPORTED_FORMAT` とする。草案の証拠再発行操作には引き続き実際の変更が必要となる。

単体の候補OSTFの副題は文字列で追加・置換でき、明示的なnullで既存副題を削除できる。副題編集でも元バイトの識別子を照合する。

同じ候補Scoreのバイト列に同じ副題編集を適用した場合、単体の編集結果と候補OSTFPに保存するScoreのバイト列は一致する。候補OSTFPの保存では、変更後のScoreに対して依存文書の束縛を別途更新する。

単体の候補OSTFで曲名を編集する場合、読み込んだ元バイトのSHA-256と長さが編集対象の識別子となる。識別子が一致する場合は `/song/title` の文字列トークンだけを置き換え、候補版の識別子と他のバイトを保持する。同じ文字列を指定した場合は元バイトを返す。この操作で候補OSTFP内のScoreを編集する場合は、パッケージ用の手順で依存文書の束縛も更新する。

候補OSTFPの5.4投影は、現行Scoreと対応するProduction・Expression・DSPの参照を5.4向けに更新する。素材を完全バイトで維持し、5.4 Manifestに格納できない履歴は省略IDを返す。例えばタイトル編集後の候補を投影すると5.4のScoreに編集済みタイトルが残る。移行前のZIPを取得する操作は履歴の復元として扱う。埋込証拠の保持を明示する場合、5.4出力から証拠記述子を除き、証拠の元バイトと識別情報を別途返す。上限は両証拠の合計バイト数に適用する。準備済みセッションは参加者一覧を明示して0.7の準備済みスナップショットへ投影する。元のVisitと座標は投影結果のアンカーとして返す。保存Renderは全記録が同じ再発行履歴を指し、その草案履歴から候補ZIPのSHA-256と長さを再現できる場合に投影する。保存音声を維持し、候補ZIPを出典とする新しい stored-output-only 記録を発行して5.4のScoreへ再束縛する。後編集した候補は完全一致検査で拒否する。5.4出力を検証する場合は候補の完全ZIPを指定し、Render来歴の出典識別子を照合したうえで投影を再実行する。5.4側はManifestと全メンバーの識別子で比較するため、ZIP内の順序が異なっていても検証できる。
