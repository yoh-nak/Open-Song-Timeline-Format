<a id="ostf-sdk-api-reference"></a>
# SDK操作別APIリファレンス

[![English](../../../images/nav/lang-en.svg)](../../en/sdk/API_REFERENCE.md) [![日本語](../../../images/nav/lang-ja.svg)](API_REFERENCE.md) [![Español](../../../images/nav/lang-es.svg)](../../es/sdk/API_REFERENCE.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/sdk/API_REFERENCE.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../sdk/API_REFERENCE.md)



[全体図と仕様分野別API索引](../../../OVERVIEW.ja.md)

<a id="manage-a-shared-ai-connection"></a>
## 共通のAI接続を管理する

用途 `AiConnectionManager` をDAW、プラグインホスト、補助アプリの信頼済み制御処理で使います。一つの管理役が、別々の許可を持つ複数の呼び出し元を扱えます。まず承認を取得し、提供元の能力を確認します。アダプターは認証、ネットワークやローカル実行、Generation Exchangeのメッセージと成果物の検査を担当します。

| Method | 必要な入力と結果 |
| --- | --- |
| `connect` | 認可済みの呼び出し元・提供元・接続先・認証主体・範囲・操作・バイト上限・有効期限（Unixミリ秒）とアダプターを渡します。新しいローカル接続IDを返し、音楽データは送信しません。 |
| `submit` | 呼び出し元、有効な接続、承認済み依頼ID・範囲ID・操作と、不変の [保持された不変バイト列](#byte-and-identity-apis)。依頼ID、ジョブID、状態番号、状態を返します。呼び出し元が渡せるのは、この範囲と送信先に対して承認済みのバイトだけです。 |
| `disconnect` | 接続を所有する呼び出し元と接続IDを渡します。その接続を失効させ、途中の応答も無効にします。提供元のジョブは続く場合があります。 |
| `status` | 所有する呼び出し元、元の提供元と範囲への有効な認可済み接続、既知の依頼IDを渡します。ジョブIDが判明していれば、それも渡して既存のジョブを探します。新しい依頼は送信しません。 |
| `cancel` | 識別情報は `status`に加え、取消に対応するアダプターを使います。状態 `cancelled` が取消を確定します。それ以外の状態では取消は未確定です。 |

提供元のコールバックは非同期です。TypeScript／JavaScriptの入力フィールドは `clientId`, `providerId`, `endpointId`, `principalId`, `scopeId`, `operations`, `maxBytes` そして、 `expiresAtMs`。Pythonでは対応するsnake_caseのフィールドを使います。 `submit(request)` は承認済みの依頼フィールドとバイト列を受け取ります。任意の関数 `status(requestId, knownJobId)` そして、 `cancel(requestId, knownJobId)` は既存のジョブだけを操作します。アダプターは状態を返す前にメッセージの識別情報、呼び出し元の許可、エラーを検証します。ジョブIDなしで依頼を照会できない場合は、再送せず失敗を返します。

ジョブの状態には真偽値の項目を含められます。項目名は `cancellationRequested` / `cancellation_requested`。Generation Exchangeのアダプターは提供元に保存された値を返します。trueなら取消受付済みです。ジョブの状態 `cancelled` で取消確定を表示します。受付を確認できないアダプターでは、この項目を省略できます。取消の応答を失ったときは、新しい認可で接続して `status` を呼び出すと、取消を再送せずに記録済みの値を取得できます。 [取消応答を失った場合の例](../../../../examples/sdk/daw-extensions/README.md#recover-after-losing-the-cancellation-reply)

アプリは認証済みの呼び出し元IDを渡し、管理役オブジェクト自体をプラグインに公開しません。範囲IDは、アプリが定めたプロジェクトインスタンスと許可済みデータ範囲を表します。管理役がIDとバイト上限を照合し、アプリが範囲内のデータを用意して承認を求めます。古い、別の依頼に属する、期限切れ、矛盾する応答は `SDK.STALE_ARTIFACT`。重複送信には `SDK.IDEMPOTENCY_CONFLICT`。アダプターが提供しない操作には `SDK.UNSUPPORTED_FORMAT`。依頼や応答が不正な場合は `SDK.INVALID_ARGUMENT` あるいは `SDK.INVALID_STRUCTURE`。状態とジョブの照会記録は管理役の有効期間中、メモリに保持します。候補のバイト、永続化された復帰、提供元の認証はそれぞれの連携が担当します。 [草案と図解](../../../../spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md#ai-connection-diagram) · [模擬提供元を使う例](../../../../examples/sdk/daw-extensions/README.md#connect-to-a-mock-ai-provider)

<a id="bind-an-ai-connection-to-generation-exchange"></a>
### AI接続をGeneration Exchangeにつなぐ

用途 `createGenerationExchangeAiAdapter` / `create_generation_exchange_ai_adapter` を使い、検査済みのGeneration Exchange 1.1 Submit一件と認可済みの範囲をAI接続管理役につなぎます。渡すのは [検査済みSubmitの結び付き](#generation-exchange-11-project-artifacts)、メッセージサイズ上限、認証済み経路に結び付いた非同期の交換関数、新しいメッセージIDの割り当て関数を渡します。範囲と承認済みバイトは検査済みSubmitと完全一致させます。管理役に渡すのはSubmitメッセージ全体です。操作名は合意済みの許可に含まれます。

アダプターはメッセージを一度送り、検査処理でSubmission・状態・取消を依頼ハッシュとジョブIDに照合します。再接続時は同じアダプターで受理済みジョブを照会します。状態応答が示すまで、取消は保留になることがあります。確定を示す状態は `cancelled`。取消が拒否された場合は `SDK.INVALID_ARGUMENT` 。ジョブの状態を含まない検証済み診断には `SDK.UNRESOLVED_RESOURCE`。応答が一致しない場合は `SDK.STALE_ARTIFACT`.

Submitを試みたもののローカルに受理の記録がない場合、任意のコールバック `recoverSubmission` / `recover_submission` は次の操作時に元のSubmitを受け取ります。 `status`。保存済みまたは復元したSubmissionを返し、一致がなければ空の結果を返します。 `readGenerationProviderSubmission` / `read_generation_provider_submission` を提供元で使い、認証済みの依頼者と完全一致するSubmitバイトを基に、保存済み状態を再取得したSubmissionとして返します。提供元の関数はチェックポイントの読み取りだけを行います。クライアントは元のメッセージと受理応答を照合し、ジョブを確認してから通常の状態照会と取消を許可します。一致がなければ `SDK.UNRESOLVED_RESOURCE`。復帰は通常のSubmitと別の経路にして、新しいジョブが作られないようにします。

提供元の認証、承認済みOSTFPの準備、候補の公開、クライアント再起動後の復帰は、アプリまたは提供元が担当します。 [実行できる参照提供元](../../../../examples/sdk/daw-extensions/README.md#exercise-generation-exchange-with-a-local-provider)

<a id="resume-an-ai-job-after-restarting-the-client"></a>
### クライアント再起動後にAIジョブへ復帰する

任意の非同期コールバック `recordAttempt` / `record_attempt` を渡す先は `submit` を、再起動後も引き継ぐ必要があるジョブに使います。trueを返す前に記録を条件付きで保存します。呼び出し元IDと依頼IDが記録の固有キーです。falseまたはエラーの場合、依頼は送信されません。経路、範囲、操作、正確なバイト列の識別情報を記録します。認証情報、接続ID、音楽のバイト列は含みません。

再起動後、同じ経路で新たに認可を得て、承認済みの元のバイト列を取得します。次に呼び出すのは `resume` に、依頼と信頼できる保存記録を渡します。アダプターは読み取り専用の復帰に対応する必要があります。範囲、認証主体、バイト列が異なれば拒否します。既存ジョブが見つからなければ保留します。再確認に使うのは `status`。新しいジョブを自動作成しないでください。

信頼できる永続保存先、新しい認可、承認済みバイト列の保持はアプリが担当します。プロセスをまたいだ重複送信を防ぐ必要がある依頼は、毎回この記録を使います。 [再起動の実行例](../../../../examples/sdk/daw-extensions/README.md#resume-after-a-client-process-restart)

提供元の復帰経路では、認証済みの認可から依頼者を特定します。照会関数に `authorize` を渡すと、保存先を読む前と応答を返す直前に認可を確認できます。TypeScript／JavaScriptでは非同期コールバックも使えます。Pythonでは同期コールバックをキーワード引数として渡します。真偽値の true が返ったときだけ照会を続けます。失効または期限切れの場合は次のエラーを返します `SDK.STALE_ARTIFACT`。通信層は許可された範囲を確認し、応答を送る直前にも認可を確認します。 [認証付き復帰の例](../../../../examples/sdk/daw-extensions/README.md#authenticated-recovery-over-http)

<a id="generate-four-bars-of-harmony-offline"></a>
## オフラインで4小節のコード進行を生成する

`generateHarmony` そして、 `generate_harmony` は単体Core 6.0.0のバイト列、120文字以内の要求ID、小節頭のSource Tick、音名を指定した主音、バイト上限を受け取る。保護範囲は最大128件。3/4・4/4・6/8のうち同じ拍子に収まる4小節に、1小節1つずつコードを置く。各言語のオフラインHarmonyの例で `--waltz` を指定すると、960 PPQで1コードあたり2880 Source Tickになる。Cメジャーの既定の進行はC・F・G・C。任意のHarmonyProviderはキー、PPQ、範囲、入力の識別情報を受け取り、4つの全音階の度数とエンジンの識別情報を返す。

480 PPQの4/4イントロに続き、Tick 1920から6/8に変わる場合、 `--mixed-meter` は4つのコードを1920・3360・4800・6240に置く。次の拍子は範囲に含まれない終端のTick 7680から始められる。選択開始までの拍子変更は小節境界に置く。Providerには6/8と1小節1440 Tickが渡る。採用時はテンポと拍子の宣言をすべて保持する。

`--six-eight` の例では6/8拍子を固定します。コードは各小節の8分音符6つ分を占め、960 PPQでは2880 Source Tickです。

SDKはHarmonyProviderに固定の `meter`（`"3/4"`、`"4/4"`、`"6/8"`）を渡します。960 PPQでどちらも1小節2880 tickになる3/4と6/8も区別できます。旧SDKの候補では `meter` を省略でき、指定されている場合は適用時に入力スコアの値と照合します。

`materializeHarmonyCandidate` と `materialize_harmony_candidate` は元のバイト列と許可済み要求を再確認し、新しいスコア、元のバイト列、検査結果、検証済み候補を返します。更新するのは `harmony.chords` だけです。保護区間、既存コードとの重なり、不正な調・拍子、重複ID、古い入力、未確認の `generation` や `extensions` があれば適用できません。ファイルの保存は呼び出し側が担当します。例では `packageScore` または `package_score` でCoreをZIP化し、開き直します。

![960 PPQでCメジャーの4つのコードをSource Tick 0から15360に配置する図。](../../../images/workshop/ja/offline-harmony.svg)

[JavaScript](../../../../examples/sdk/offline-harmony.mjs) · [Python](../../../../examples/sdk/offline-harmony.py)

任意の `ending` に `tonic`（I）、`dominant`（V）、`plagal`（IV–I、自然短音階ではiv–i）を設定できます。組み込みProviderの変格終止はCメジャーでC–Am–F–C、A自然短音階でAm–F–Dm–Amです。`--plagal-ending` で試せます。SDKはどのProviderでも生成時と適用時に度数を照合し、条件に反すると `SDK.INVALID_STRUCTURE` を返します。省略時は組み込みがC–F–G–Cを返し、独自Providerはダイアトニックな任意の度数で終われます。

`seed` は0〜4294967295の整数で、指定した終止形から再現可能な進行を選びます。Cメジャーで `--plagal-ending --seed 4` はC–Dm–F–Cになります。組み込みのシード付き進行のエンジンバージョンは `2` です。SDKは独自Providerにもシードを渡し、採用候補の確認時に同じ値を照合します。生成したコードは既存のCoreフィールドに保存します。

| 要求 | Cメジャーの組み込み進行 | 用途 |
| --- | --- | --- |
| `ending: "tonic"` | C · F · G · C | フレーズを終える |
| `ending: "dominant"` | C · Am · Dm · G | 次のフレーズへつなぐ |

`--dominant-ending` を指定すると、最後のコードがCへつながる進行と、各コードのSource Tick位置が表示されます。

`mode: "minor"` は自然短音階、`mode: "harmonic-minor"` は第7音を半音上げた和声短音階です。どちらも音名で指定した主音を使い、記録済みの短調を保持します。対象と重なるHarmony Scaleの音程は、選んだ音階と一致する必要があります。`--minor --dominant-ending` はAm–F–Bdim–Em、`--harmonic-minor --dominant-ending` はAm–F–Bdim–Eになります。

承認済み候補をCore 6.0のOSTFP 2.0に適用するには `materializeOstfpHarmonyCandidate` または `materialize_ostfp_harmony_candidate` に、ZIPのバイト列とSHA-256、バイト長、要求、候補、上限を渡します。SDKはZIPとスコアの識別情報を照合し、スコアとManifestのダイジェスト、および互換性のあるProduction Session内のスコア参照を更新します。添付素材のバイト列は保持します。入力が古い場合は `SDK.STALE_ARTIFACT`、有効なAudio Modelや個別確認が必要な付随文書には `SDK.UNSUPPORTED_FORMAT` を返します。ホストは返された `ByteSequence` を保存前に確認できます。

```mermaid
flowchart LR
    ZIP["Original OSTFP SHA-256 + byte length"] --> Score["Update harmony.chords"]
    Candidate["Candidate with source Core identity"] --> Score
    Score --> Pins["Refresh Production and Manifest hashes"]
    Pins --> New["New OSTFP bytes · same attachments"]
```

どちらの例でも `--existing-project` を付けると[ルーティング付きプロジェクト](../../../../examples/sdk/harmony-routing.ostfp)を使えます。

<a id="generate-a-melody-in-an-existing-clip"></a>
## 既存クリップにメロディーを生成する

`generateMelody` または `generate_melody` にCore 6.0のバイト列、メロディートラックIDと空のクリップID、小節頭のSource Tick、MIDIルート音、バイト上限を渡します。3/4、4/4、6/8の対象小節全体を1つの構造化された三和音が覆う必要があります。組み込みProviderは4分音符でルート、第3音、第5音を弾き、4/4では第3音をもう一度弾きます。独自Providerは1拍につき `chordPitches` のインデックスを1つ返します。3/4では `beatsPerBar: 3`（Pythonは `beats_per_bar`）です。単体例は `--waltz` で実行できます。

`--six-eight` では組み込みProviderがルートと第5音を付点4分音符で演奏します。PPQは偶数です。独自Providerは `meter: "6/8"`、`beatsPerBar: 2`、`beatTicks`（Pythonは `beats_per_bar`、`beat_ticks`）を受け取り、2つの音高インデックスを返します。

`materializeMelodyCandidate` または `materialize_melody_candidate` は元の入力、対象クリップ、候補、保護区間を検査し、対象の `notes` だけにノートを追加した別のCoreを返します。古いCoreには `SDK.STALE_ARTIFACT`、空でないクリップ、非対応クリップ、要確認の状態には `SDK.UNSUPPORTED_FORMAT` を返します。例ではSourceクロック上のノートを開き直します。

[JavaScript](../../../../examples/sdk/offline-melody.mjs) · [Python](../../../../examples/sdk/offline-melody.py) · [入力とタイミングの図](../../../MUSIC_GENERATION_ENGINE.ja.md#first-melody-generator)

`melody-routing.ostfp` のCoreから候補を生成し、ZIPの正確な識別情報、上限、要求、候補を `materializeOstfpMelodyCandidate` または `materialize_ostfp_melody_candidate` に渡します。新しいZIPは保存前に開き直します。SDKは両方の識別情報を照合し、ルーティングだけを持つProduction Sessionのスコア参照とManifestのダイジェストを更新し、添付のバイト列を保持します。Expression、DSP、Audio Model、プラグイン状態は要確認です。`--existing-project` で実行できます。[OSTFP例](../../../../examples/sdk/melody-routing.ostfp)

<a id="generate-a-bass-phrase-in-an-existing-clip"></a>
## 既存クリップにベースフレーズを生成する

`generateBass` または `generate_bass` にCore 6.0のスコア、空のメロディークリップ、3/4・4/4・6/8の小節頭のSource Tick、MIDIルート音を渡します。組み込みProviderはルートを2拍、第5音を1拍、4/4ではさらにルートを1拍弾きます。3/4の `beatsPerBar: 3`（Pythonは `beats_per_bar`）では2つの音高インデックスを返します。独自Providerは各枠でルートか第5音を選びます。`materializeBassCandidate` または `materialize_bass_candidate` は元のバイト列と候補を確認し、対象の `notes` だけを更新した別のCoreを返します。古い入力、保護区間、ノートの重なりのエラーはMelodyと同じです。

`--six-eight` ではルートと第5音を付点4分音符2つで弾きます。PPQは偶数です。独自Providerは `meter`、`beatsPerBar: 2`、`beatTicks`（Pythonは `beats_per_bar`、`beat_ticks`）を受け取ります。

[JavaScript](../../../../examples/sdk/offline-bass.mjs) · [Python](../../../../examples/sdk/offline-bass.py) · [ベースの入力とタイミング](../../../MUSIC_GENERATION_ENGINE.ja.md#first-bass-generator)

<a id="generate-a-drum-pattern-in-an-existing-clip"></a>
## 既存クリップにドラムパターンを生成する

`generateRhythm` または `generate_rhythm` に単体Core 6.0、ドラムトラックと空クリップのID、割り当て済み `kitId`、相異なる3つのSound Slot ID、3/4・4/4・6/8の小節頭のSource Tickを渡します。PPQは4の倍数です。組み込みProviderはバックビートと8分音符のクローズドハイハットを生成します。独自Providerは8分音符ステップとスロット番号（0〜2）の重複しない組を選びます。3/4では `beatsPerBar: 3`（Pythonは `beats_per_bar`）、ステップ0〜5で最大18打。4/4では0〜7で最大24打です。結果は `soundSlotId` を使います。`materializeRhythmCandidate` または `materialize_rhythm_candidate` は元のバイト列、キット、対象範囲、候補を確認し、別のCoreを返します。

固定6/8ではキックを8分音符ステップ0、スネアを3、クローズドハイハットを全6ステップに置きます。Providerは `meter: "6/8"` を受け取り、0〜5を使います。`--six-eight` で実行できます。

[JavaScript](../../../../examples/sdk/offline-rhythm.mjs) · [Python](../../../../examples/sdk/offline-rhythm.py) · [リズムのグリッドと入力](../../../MUSIC_GENERATION_ENGINE.ja.md#first-rhythm-generator)

<a id="generate-and-apply-one-three-part-phrase"></a>
## 3パートのフレーズを生成して適用する

生成と採用の関数のインポート先は `ostf-sdk-development/generation` あるいは `ostf_sdk.generation`。例ではCoreから生成後のノートを読み取る。

`generatePhrase` または `generate_phrase` に、3/4・4/4・6/8の同一小節にある別々のトラックへの3要求を渡します。`--waltz` ではメロディー3音、ベース2音、ドラム9打を読み直します。要求IDはパートごとに持ち、任意のMelody・Bass・Rhythm Providerで対応パートだけを差し替えられます。候補は3結果を同じ元Coreに結び付けます。`materializePhraseCandidate` または `materialize_phrase_candidate` は3つすべてを検証し、別のCoreを1つ返します。古い入力、パートの拒否、バイト上限超過では編集全体が中止されます。

単体の `--six-eight` と `--mixed-meter` の各例ではメロディー2音、ベース2音、ドラム8打を読み直します。PPQは4の倍数が必要です。`--mixed-meter` では4/4のイントロに続く6/8の1小節で、3パートともSource Tick 1920に始まります。選択は有効な拍子の小節頭から始めます。この例のTick 3360のように、選んだ小節の範囲に含まれない終端では拍子を変更できます。

`--existing-project` で `phrase-routing.ostfp` に候補を適用できます。元のZIPの識別情報、上限、要求、候補を `materializeOstfpPhraseCandidate` または `materialize_ostfp_phrase_candidate` に渡します。SDKはCoreとZIPを照合し、ProductionとManifestのダイジェストを更新し、別のZIPを返します。ミキサーの3経路と添付素材を保持します。Audio Model、Expression、DSP、プラグイン状態を含むプロジェクトは要確認です。[OSTFP例](../../../../examples/sdk/phrase-routing.ostfp)

`--waltz --existing-project` はルーティング付き3/4の例を使います。両SDKで同じ6219バイトのプロジェクトを開き直し、マスターへの3経路と添付素材が保持されることを確認しました。[ルーティング付き3/4プロジェクト](../../../../examples/sdk/phrase-routing-waltz.ostfp)

[JavaScript](../../../../examples/sdk/offline-phrase.mjs) · [Python](../../../../examples/sdk/offline-phrase.py) · [フレーズの入力とタイミング](../../../MUSIC_GENERATION_ENGINE.ja.md#first-phrase-generator)

<a id="share-an-external-ostf-session"></a>
## 外部OSTFセッションを共有する

用途 `ExternalOstfSession` は、DAWのOSTF連携を介さず複数の拡張機能が外部Coreを確認・更新するとき、信頼済みの管理役で使います。参加者ごとに購読と、読取を許可した範囲だけのビューを割り当てます。呼び出し側はファイルを開く際に形式を検査し、範囲に応じたビューと、対象・範囲を検証して安全に全体を返す処理を提供します。管理役がインスタンス固有のIDを割り当て、参加を認可し、無効化や切断を通知します。

| API | 入力と結果 |
| --- | --- |
| Constructor | セッションインスタンス固有のID、開いた成果物の不変バイト列、同期的にビューを作る関数、保存先に結び付いた任意の書き込み処理を渡します。現在と保存済みの改訂は1から始まります。 |
| `join`, `read`, `notice`, `leave` | 管理役が範囲と信頼済みの処理を割り当てます。ビューと通知はProject Syncの契約に従います。購読が失効するとアクセスできなくなります。 |
| `apply` | 明示的な確定後、購読、正確な基準改訂、固有の提案ID、操作名と上限内のバイト列を渡します。操作成功で変更後の完全なバイト列を得た場合に、新しいビューを公開します。 |
| `undo`, `redo`, `exportSnapshot` / `export_snapshot` | UndoとRedoは新しい改訂を公開します。別名保存用の書き出しは現在の正確なバイト列と改訂を返し、保存先は変更しません。 |
| `save`, `savedRevision` / `saved_revision` | 保存では、最後に保存した正確なバイト列と新しい成果物を渡します。原子的な条件付き置換が成功したときだけtrueを返します。失敗時は基準バイト列と保存済み改訂を保持します。 |
| `close` | セッションを終了し、購読を失効させてUndo履歴を破棄します。開き直すときは新しいセッションIDが必要です。 |

状態は一つのプロセスにあります。Pythonでは呼び出しを直列化します。TypeScript／JavaScriptでは非同期の処理と保存を扱い、その実行中は重なる状態変更を拒否します。音声処理のコールバックでI/Oを行わないでください。古い改訂、終了した購読、条件付き保存の失敗には `SDK.STALE_ARTIFACT`。適用済みの提案IDを現在の改訂で再送すると `SDK.IDEMPOTENCY_CONFLICT`。条件付き書き込みが設定されていなければ `SDK.UNSUPPORTED_FORMAT`。未許可の操作、変更なし、Undo履歴が空の場合は `SDK.INVALID_ARGUMENT`。取込や別名保存には既存の読み書き機能を使えます。保存先を変える場合は、単体ファイルの素材パスとOSTFPの結び付きを保持します。 [契約と図解](../../../../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md#external-session) · [実行例](../../../../examples/sdk/daw-extensions/README.md#manage-an-external-session)

<a id="reload-a-saved-artifact"></a>
### 保存した内容を読み直す

用途 `reloadSaved` / `reload_saved` は、別の管理役が保存し、セッションに未保存の改訂がない場合に使います。管理役は同じ保存先から取得した内容を検証し、確認したセッション改訂と一緒に渡します。古い改訂や未保存の状態では次のエラーを返します `SDK.STALE_ARTIFACT`。保存先の読み取りや保存側の改訂トークンは、アダプターが管理します。

変更があれば新しい成果物を作業改訂と保存済み改訂の両方に採用します。許可済みのビューを更新し、旧履歴のUndo・Redoを消去します。未保存の変更がなく、バイト列が同じ場合は改訂も履歴も変わりません。再読込はストレージへの書き込みや購読IDの変更を伴いません。[図と実行例](../../../../examples/sdk/daw-extensions/README.md#reload-an-externally-saved-score)

<a id="discard-local-edits-and-reload"></a>
### ローカル編集を破棄して再読込する

管理側で対象のローカル改訂の破棄を明示的に確認してから、TypeScript/JavaScriptの `discardAndReloadSaved(expectedRevision, artifact)` またはPythonの `discard_and_reload_saved(expected_revision, artifact)` を使います。現在のプロジェクト改訂と、同じストレージから検証済みの成果物を渡します。作業履歴を置き換えるとUndo・Redoを消去し、採用した保存済み改訂を返します。外部保存済みのコピーとバイトが同じでも未保存の改訂は置き換えます。管理側は成功時のみストレージのトークンを採用します。古い改訂は `SDK.STALE_ARTIFACT`、呼び出し側で所有するバイト列以外は `SDK.INVALID_ARGUMENT` です。ビュー生成に失敗するとローカル編集と保存済み改訂を維持します。[図とOSTFP例](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

<a id="replace-a-project-sync-subscription"></a>
### Project Syncの購読を差し替える

用途 `replaceSubscription` / `replace_subscription` は、参加者の読み取り範囲を変更するときに使います。 `ProjectSyncHost` そして、 `ExternalOstfSession` は、有効な購読IDと新しい範囲を受け取り、現在のスナップショットを新しい購読で返します。共有セッション管理役には、新しく許可した編集ハンドラーも渡せます。編集ハンドラーを省略すると読み取り専用になります。

差し替えが成功したら、旧クライアントのビューを破棄し、返されたスナップショットから新しいクライアントを開始します。旧購読からの読み取り、通知取得、編集適用は拒否されます。指定した範囲が存在しないときは次のエラーになります `SDK.INVALID_ARGUMENT` 。この場合、旧購読は有効なままです。終了済みの購読を指定したときは次のエラーになります `SDK.STALE_ARTIFACT`。差し替えの成否にかかわらずアクセスを止める場合は、旧購読を明示的に取り消してください。権限の切り替えでプロジェクトや保存済みの改訂は変わりません。 [図解と実行例](../../../../examples/sdk/daw-extensions/README.md#replace-the-read-and-edit-grant)

読み取り範囲は文字列で指定します。配列やオブジェクトを渡すと同じ引数エラーになり、それまでの読み取りと編集の権限は使い続けられます。

<a id="read-after-a-project-sync-notice"></a>
### Project Syncの通知を受けて読み取る

Project Syncの通知は、空でない購読IDを持つオブジェクトです。現在の購読に対する通知には、正の安全な整数で表した改訂番号も必要です。不正な引数を渡すと、現在のスナップショットや保留中の読み取りを維持したまま、次のエラーを返します。 `SDK.INVALID_ARGUMENT`。他の購読に対する通知と、切断後に届いた通知は無視します。 [Project Syncの実行例](../examples/sdk/tools-editing/README.md#refresh-background-harmony-after-a-commit)

読み直しが保留中なら、 `ProjectSyncClient.accept`にホストのスナップショットを渡します。Pythonでは `ProjectSyncSnapshot`を使います。TypeScriptでは対応するオブジェクトを受け取ります。応答の形式、保留中の改訂番号、ビューのいずれかが不正な場合は `SDK.INVALID_ARGUMENT` を返し、保留中の読み直しは維持されます。別の購読宛ての応答や必要な改訂より古い応答はfalseを返します。読み直し完了後や切断後の応答もfalseを返します。

<a id="send-two-channels-to-one-bus"></a>
## 2つのチャンネルから同じバスへ送る

メロディーと録音から同じパラレルバスへ送れます。センドIDは、無効なセンドも含めてミキサー全体で一意にします。同じIDが現れると、後から現れたセンドの位置を duplicate-send-id で示します。

[two-sends.ostfp](../../../../examples/sdk/mixer-sends/two-sends.ostfp) · [JavaScript](../../../../examples/sdk/mixer-sends/read.mjs) · [Python](../../../../examples/sdk/mixer-sends/read.py)

<a id="match-an-audio-boundary-to-the-tempo-saved-in-the-score"></a>
## スコアに保存したテンポでオーディオの境界を求める

波形を保存済みのスコアに合わせるときは、Coreの元のバイト列を ostfElapsedSourceSampleFrames に渡します。四分音符が480 tick、120.1 BPM、44,100 Hzなら、最初の1 tickは正確に55125/1201フレームです。Rustの elapsed_sample_frames でも同じ分数になります。C++エディターでテンポを編集中なら、編集後の概要を ostfElapsedSampleFrames に渡すと、画面上のテンポで計算できます。

Core 5.4.0または6.0.0で、開始位置 startTick（含む）、終了位置 endTick（含まない）、サンプルレート sampleRateHz（1～768000 Hz）を指定します。有効な空区間は0/1です。C++プレビューはtick 0から始まるテンポマップ全体を検査します。選択区間の十進テンポは、正規化した係数が符号なし128ビット、10の指数が−38～38の範囲に収まる必要があります。各区間と累計の既約分数は分子・分母がそれぞれ符号なし64ビットです。演算範囲を超えると SDK.RESOURCE_LIMIT になります。

<a id="place-a-selection-on-the-audio-sample-grid"></a>
## 選択区間の長さをオーディオのフレーム数で読む

この曲を44,100 Hzで扱うと、最初の1拍は42,336フレーム、次の1拍は21,168フレーム、合わせて63,504フレームです。最初の1 tickだけなら441/10フレーム（44.1）です。波形上の位置やバッファーの長さを整数で決める時点まで、ホストは端数を保持できます。

`elapsed_sample_frames(&song, start_tick, end_tick, sample_rate_hz)`

Coreの原本バイト、開始tick（含む）、終了tick（含まない）、サンプルレート（1～768000 Hz）を渡します。RustプレビューはCore 5.4.0と6.0.0のJSONに書かれた十進テンポを直接読みます。既約分数の分子と分母は各64ビット符号なし整数に収まる必要があります。十進係数、10の累乗、中間の積は128ビット符号なし演算の範囲で扱います。検査対象はスコアの時計です。演奏プランで区間を反復する場合も元のスコア上の位置を使います。

正当な空区間は0/1になります。区間の逆転や不正なサンプルレートはSDK.INVALID_ARGUMENT、テンポ位置の順序違反や範囲外のテンポ（0以下または1000超）はSDK.INVALID_STRUCTURE、計算の上限超過はSDK.RESOURCE_LIMITです。

C++の概要APIはBPMをdoubleで保持し、その格納値に対する正確なフレーム数を返します。480 PPQ・44100 Hz・120.1 BPMの1 tickでは、C++の概要からは64651283713228800/1408547695956241、Rustで原本を読むと55125/1201です。120 BPMならどちらも735/16です。

<a id="show-the-duration-of-a-selection-in-a-rust-editor"></a>
## Rustエディターで選択区間の秒数を表示する

この例は4分音符あたり960 tickです。最初の1拍は62.5 BPMで0.96秒、次の1拍は125 BPMで0.48秒です。Rustプレビューで2拍を選択すると1.44秒と表示できます。この計算で使う位置は元のスコアのtickです。演奏プランで同じ小節を繰り返した場合、各回の再生位置は別に扱います。

`elapsed_score_seconds(&score, start_tick, end_tick)`

読み込んだScoreOverviewと開始・終了tickを渡します。開始位置のテンポ変更は選択範囲に含まれ、終了位置の変更は次の範囲に適用されます。空の範囲は0秒です。長さがある範囲では開始位置に有効なテンポが必要です。開始と終了の逆転、テンポ列の不正、秒数が有限値に収まらない場合はエラーを返します。

[selection_time.rs](../../../../sdk/rust/examples/selection_time.rs)

<a id="migrate-a-standalone-score-with-its-recordings"></a>
## 録音を添えて単体スコアを移行する

旧版の曲を開くエディターは、移行後も同じ録音をスコアの横に置けます。開発版のこのAPIは、変換に対応する曲について、単体のCore 5.4.0を読み取り、Core 6.0.0を返します。

同じ移行関数は次の入口からインポートできる `ostf-sdk-development/conversion` あるいは `ostf_sdk.conversion`.

`migrateCoreWithSuppliedResources(source, suppliedResources, maxScoreBytes, maxResourceBytes, maxTotalResourceBytes)` · `migrate_core_with_supplied_resources(source, supplied_resources, max_score_bytes, max_resource_bytes, max_total_resource_bytes)`

スコアの全バイトと、宣言された各素材IDにファイル全体のバイト列を対応させたマップを渡します。末尾の3引数はスコア、素材1件、全素材の順の上限バイト数で、すべて必須です。同じURIを共有するIDも1件ずつ合計します。

スコアの上限は入力ファイル全体と最終出力に適用します。入力が上限ぴったりでも、出力が上限に収まれば移行できます。素材にはファイルごとの上限と全素材の合計上限があります。

移行結果には、元のスコアと変換後のスコアのバイト列、および両方の識別情報が入ります。素材は宣言順に並び、各行に元のURI、任意の宣言SHA-256、実測した識別情報、受け取ったバイト列のコピーが入ります。ハッシュ未指定なら、実測値は今回受け取ったテイクを識別します。ファイルの選択と、相対URIを保てる場所への保存はホストが行います。

`migration`, `resources[]` · `resourceId`, `uri`, `declaredSha256`, `identity`, `bytes`

素材の欠落、余分なID、上限超過、ハッシュを指定した録音の不一致は、移行エラーになります。同じURI文字列を持つ2つのIDには同じ内容が必要です。スコア自体にも既存の移行条件が適用されます。

- `SDK.UNRESOLVED_RESOURCE` — `resourceId`
- `SDK.INVALID_ARGUMENT` — `suppliedResources`
- `SDK.STALE_ARTIFACT` — `sha256`, `uri`
- `SDK.RESOURCE_LIMIT` — `maxScoreBytes`, `maxResourceBytes`, `maxTotalResourceBytes`
- `SDK.INVALID_STRUCTURE` — `resources[]`
- `SDK.UNSUPPORTED_FORMAT` — `version`

[JavaScript](../../../../examples/sdk/workshop/upgrade-with-media.mjs) · [Python](../../../../examples/sdk/workshop/upgrade-with-media.py) · [Daybreak](../../../OVERVIEW.ja.md#standalone-media)

<a id="check-a-supplied-core-resource-by-id"></a>
## 素材IDを指定して単体Coreの参照を照合する

DAWで録音を差し替える前に、選んだファイルが曲で指定したテイクか確認できます。素材IDで宣言を選び、利用者が選択したファイルの全バイトを渡します。単体Core 5.4.0・6.0.0の4種類の素材に対応します。URIは記録された文字列のまま返し、ファイルやネットワークへのアクセスはホストが管理します。

`inspectSuppliedCoreResource(source, resourceId, supplied, maxScoreBytes, maxResourceBytes)` · `inspect_supplied_core_resource(source, resource_id, supplied, max_score_bytes, max_resource_bytes)`

引数はスコアのバイト列、素材ID、選んだファイルのバイト列、スコアの上限、素材の上限の順です。上限の単位はバイトです。結果にはスコアと素材それぞれのSHA-256とバイト数が入ります。呼び出し後に入力バッファを書き換えても、返された素材の内容は保持されます。

結果には選んだID、種類、URIが入ります。宣言ハッシュが入っていれば、実バイトとの一致を確認済みです。宣言ハッシュを省略した場合も実測ハッシュは取得できますが、その録音を作者が意図したかは判定できません。宣言と実バイトの不一致、IDの欠落・重複、宣言の不備、未対応版、バイト数の超過は以下の診断で確認できます。

`resourceId`, `kind`, `uri`, `declaredSha256`, `scoreIdentity`, `identity`, `bytes`

- `SDK.UNRESOLVED_RESOURCE` — `resourceId`
- `SDK.INVALID_STRUCTURE` — `resources[]`
- `SDK.STALE_ARTIFACT` — `sha256`
- `SDK.UNSUPPORTED_FORMAT` — `format`, `version`
- `SDK.RESOURCE_LIMIT` — `maxScoreBytes`, `maxResourceBytes`

[JavaScript](../../../../examples/sdk/workshop/inspect-resource.mjs) · [Python](../../../../examples/sdk/workshop/inspect-resource.py) · [Daybreak](../../../OVERVIEW.ja.md#standalone-media)

[C++](cpp/README.md) · [check_recording.cpp](../../../../examples/sdk/check_recording.cpp) · [Rust](rust/README.md) · [check_recording.rs](../../../../sdk/rust/examples/check_recording.rs)

<a id="inspect-draft-track-freeze-declarations"></a>
## トラックのフリーズ状態を調べる（草案）

`inspectDraftTrackFreezes(source, maxByteLength, activeScoreSha256)` または `inspect_draft_track_freezes(source, max_byte_length, active_score_sha256)` で、フリーズ記録があるチャンネルを調べます。Production JSONのバイト列、読み取りのバイト上限、別途取得した有効なスコアの小文字SHA-256を渡します。元のProduction、記録ごとの `[0, endTick)`、素材ID、スコアと入力ZIPのダイジェスト、宣言の問題が結果に入ります。各チャンネルIDと素材IDは一意に解決できる必要があります。記録の一覧が空なら保存済みフリーズはありません。

無効な入力ダイジェストは `SDK.INVALID_ARGUMENT`、読み取り上限は `SDK.RESOURCE_LIMIT`、対象外のプロファイルは `SDK.UNSUPPORTED_FORMAT`、不正または重複した記録はJSON Pointer付きの `SDK.INVALID_STRUCTURE` です。問題の一覧が空なら、検査した宣言は一致しています。埋め込み素材とタイミングには以下の草案OSTFP検査を使います。[実行例と問題一覧](../examples/sdk/track-freeze/README.md)

<a id="check-the-embedded-render-in-a-draft-freeze-project"></a>
## フリーズ草案の埋め込みレンダーを検査する

`inspectDraftOstfpTrackFreezes(source, limits)` と `inspect_draft_ostfp_track_freezes(source, limits)` はCore 6.0.0のOSTFP 2.0.0で草案フィールドを読み取ります。元のZIPと通常の `OstfpLimits` を渡します。元のアーカイブをそのまま保持し、ManifestからProductionを見つけ、各宣言の検査とレンダー検査を別々に報告します。

対象はモノラルまたはステレオの8、16、24、32ビットの埋め込みRIFF整数PCM WAVEです。宣言メタデータをWAVEヘッダーと照合し、保存済みの段階的テンポから求めた正確な時間を素材のサンプルレートでフレームに換算して切り上げ、実フレーム数と比較します。区間はSource Tick 0から保存済みTimelineの長さ以内です。紐付けなし、PCMのデコード不可、タイミングの不一致はフリーズごとに記録します。アーカイブやハッシュの不整合はパッケージ検査で失敗します。再生、レンダー、再有効化、前段入力の有効性は別途確認します。[埋め込みレンダーの試験](../examples/sdk/track-freeze/README.md#check-an-embedded-render)

<a id="stage-an-externally-rendered-track-freeze"></a>
## ホストでレンダーしたフリーズの保存候補を作る

TypeScript/JavaScriptでは `stageDraftTrackFreeze(source, limits, request, render)`、Pythonでは `stage_draft_track_freeze(source, limits, render, *, channel_id, render_asset_id, end_tick, input_project_sha256)` を使います。現在のOSTFP、レンダーに使ったZIPのダイジェスト、対象ミキサーチャンネル、未使用のASCIIレンダーID、範囲に含まない終端Source Tick、ミキサー直前でホストがレンダーしたWAVを渡します。元のZIP、草案の完全な出力と再読込した検査結果を返します。

入力ダイジェスト不一致は `SDK.STALE_ARTIFACT`、無効な終端、使用済みID、フリーズ済みチャンネルは `SDK.INVALID_ARGUMENT`、レンダーの長さやチャンネル数が不正なら `SDK.INVALID_STRUCTURE` です。候補ZIPにも展開バイト数、圧縮バイト数、メンバー数の上限が適用されます。元の入力ZIPを条件に、ホストが出力全体を保存します。[対応範囲、実行例、上限](../examples/sdk/track-freeze/README.md#stage-a-render-for-conditional-save)

<a id="replace-an-existing-freeze-render"></a>
## 保存済みのフリーズレンダーを差し替える

`stageDraftTrackRerender(source, limits, request, render)` または `stage_draft_track_rerender(source, limits, render, *, channel_id, render_asset_id, end_tick, input_project_sha256)` を使います。要求と結果の形は初回と同じです。入力ダイジェストは元の音源チェインのレンダーに使った現在のフリーズ済みZIPを指します。対象の記録をその位置で差し替え、新しいWAVEを紐付け、以前のWAVEと他のフリーズを保持します。

既存のフリーズと未使用の素材IDが必要です。条件を満たさない場合は `SDK.INVALID_ARGUMENT`、入力ZIPが変わっていたら `SDK.STALE_ARTIFACT` です。レンダー、元入力、アーカイブの検査は初回と同じです。ホストは差し替え結果全体を条件付きで保存します。[差し替えの実行例](../examples/sdk/track-freeze/README.md#replace-a-saved-freeze-render)

参照ホストは提案の適用時に取得済みの入力ダイジェストを使い、保存時にストレージ改訂を再確認します。再読込は新しいWAVを選び、Undo・Redoは差し替え前後のZIPを完全に復元します。[参照ホストの条件付き差し替え](../examples/sdk/track-freeze/README.md#save-a-replacement-and-undo-it)

<a id="stage-an-unfreeze-without-deleting-the-render"></a>
## レンダーを保持したままフリーズ解除候補を作る

`stageDraftTrackUnfreeze(source, limits, channelId, expectedProjectSha256)` または `stage_draft_track_unfreeze(source, limits, *, channel_id, expected_project_sha256)` に確認済みの現在のZIPのダイジェストを渡します。結果は記録1件を削除し、Productionのダイジェストを更新し、レンダー素材と紐付け、ミキサー設定、他の記録を保持します。すでにライブ再生なら `removed` は `null` / `None` で、出力は元のZIPと完全に一致します。

ZIPの変更は `SDK.STALE_ARTIFACT`、対象チャンネルがない、元音声の紐付けや有効なデバイスの状態を取得できない場合は `SDK.UNRESOLVED_RESOURCE`、不適格または曖昧なチャンネルは `SDK.INVALID_STRUCTURE` です。パッケージとハッシュが有効なら壊れたレンダーも保持できます。ホストはチャンネルを再有効化できることを確認してから条件付き保存します。[解除と素材の保持](../examples/sdk/track-freeze/README.md#stage-an-unfreeze)

両候補生成APIは元音声リージョンの範囲やフェード指定が不正なら `SDK.INVALID_STRUCTURE` を返します。オフセット、長さ、フェードのtickと、紐付けた素材の宣言フレーム数を使います。対応する整数PCM WAVEは実フレーム数、サンプルレート、チャンネル数も照合します。その他の音声をデコードできるかと、元のデバイスチェインを再開できるかはホストが確認します。

対象チャンネルのデバイスが操作区間のどこかで有効かつバイパスされていなければ、選択レンダラーの保存済み依存関係が必要です。保存フラグに真偽値の `deviceControl` を重ね、同じtickの変更は一緒に適用し、終端は含めません。フリーズはレンダー区間、解除は元のタイムライン全体を検査し、正の長さがなければ全制御点を確認します。Portable DSPのグラフや紐付け、宣言されたネイティブ状態がなければ `SDK.UNRESOLVED_RESOURCE` です。成功時はProductionに加えて既存のPortable DSP `productionSha256` とManifestの対応ダイジェストを更新します。[Portable DSP依存関係](../examples/sdk/track-freeze/README.md#portable-dsp-dependencies)

ホストは許可済みの1回の `ExternalOstfSession.apply` で解除と元入力の編集をまとめられます。ハンドラーが現在のZIPから解除候補を作り、元入力の編集を適用・検証し、完全な結果を返します。1回のUndoで編集前のフリーズ済みZIPに完全復元できます。[参照ホストの操作と失敗例](../examples/sdk/track-freeze/README.md#edit-a-frozen-track)

<a id="unfreeze-all-tracks-in-one-candidate"></a>
## 全トラックのフリーズ解除候補を一度に作る

Core 6.0.0のOSTFPに `stageDraftTrackUnfreezeAll(source, limits, expectedProjectSha256)` または `stage_draft_track_unfreeze_all(source, limits, *, expected_project_sha256)` を使います。単一解除と同じ元入力の検査を全記録に行い、`original`、`output`、保存順の全 `removed` 記録を返します。記録がなければ元のZIPと空の一覧またはタプルを返します。

再生時の入力が取得できない場合や古い入力ダイジェストの場合は呼び出し全体が失敗します。成功時は旧レンダーとミキサー編集を保持します。出力は1回の条件付き保存で適用します。[全トラック解除の例](../examples/sdk/track-freeze/README.md#unfreeze-all-tracks-in-one-save)

参照ホストでは候補全体を1つの改訂で適用し、保存時に永続化済みの改訂と照合します。Undoを1回行うと両方のフリーズ記録が復元されます。[条件付き保存とUndo](../examples/sdk/track-freeze/README.md#save-all-track-unfreeze-and-undo-it)

<a id="check-a-wav-delivered-with-a-core-file"></a>
## Coreと一緒に受け取ったWAVの照合

ホストで選んだWAVのバイト列からSHA-256を取得し、スコアで選択した音声素材のハッシュと照合します。スコアのハッシュが省略されているときは照合先が未指定になります。Daybreakの例では、サイズが同じで音の異なる2つの録音を確認できます。

`identifyBytes(source, maxByteLength)` · `identify_bytes(source, max_byte_length)` · [Daybreak](../../../OVERVIEW.ja.md#standalone-media) · [JavaScript](../../../../examples/sdk/workshop/check-recording.mjs) · [Python](../../../../examples/sdk/workshop/check-recording.py)

<a id="read-the-midi-messages-under-a-held-note"></a>
## D4を伸ばしている間のMIDI操作を読む

開発版SDKでは、Coreの指定クリップに記録されたMIDI操作を点で表示できます。CC11はエクスプレッション、チャンネルATはチャンネル全体への圧力、キー別ATには対象のキー番号が入ります。ピッチベンドの中央は8192で、何音分動くかは音源の設定で決まります。

`readCoreMidiEventWindow(source, trackId, clipId, startTick, endTick, maxInputBytes, maxChecks)` / `read_core_midi_event_window(source, track_id, clip_id, start_tick, end_tick, max_input_bytes, max_checks)`

単体Core 6.0.0のバイト列、トラックID、クリップID、開始位置、終了位置、入力バイト数上限、探索回数上限を渡します。位置は元のスコアの非負の安全な整数tickで、開始を含み、終了を含みません。空区間は空リストです。各行から元のクリップ内の符号付き位置、絶対位置、ID、種別とMIDI保存値を取得できます。記録があればチャンネル、対象ノートID、順序も付きます。

対象はcontrolChange（CC 0〜119）、channelMode（120〜127）、programChange（0〜127）、channelPressure、polyPressure（キー番号付き）、pitchBend（value14は0〜16383）です。元スコアの位置とorderで整列し、orderの省略は1として比較します。両方が同じなら表示用に配列順を保ちます。ミュート中も指定クリップに記録された点を読みます。区間前の保持値、実機への送信、演奏順の展開、Clip Choicesは対象外です。

SDKの診断コードで、引数や保存フィールドの不正、参照切れ、上限超過、未対応のClip Choicesを区別できます。

[Core](../../../../examples/sdk/score-expression/hold-the-d.ostf) · [JavaScript](../../../../examples/sdk/score-expression/read-midi.mjs) · [Python](../../../../examples/sdk/score-expression/read-midi.py)

<a id="map-core-source-ticks-to-sample-frames"></a>

<a id="map-saved-source-ticks-to-sample-frames"></a>
## 保存済みのSource Tickをサンプルフレームに変換する

`readCoreSourceFramePositions(source, sourceTicks, sampleRateHz, maxInputBytes, maxChecks)` / `read_core_source_frame_positions(source, source_ticks, sample_rate_hz, max_input_bytes, max_checks)`

Core 5.4.0または6.0.0のバイト列、非減少順のSource Tick、1〜768000 Hzのサンプルレート、バイト上限、処理上限を渡します。テンポはTick 0から始まります。SDKは元の10進BPM表記で段階的テンポを積分します。各結果はSource Tick、十進文字列で表す既約分数、最も近い偶数丸めの整数サンプルフレームを含みます。重複Tickも結果内の位置を保持します。すべてのTickを元のタイムラインクロックで扱います。

要求の引数不正とテンポデータの不正は別の診断を返します。検査、精度、安全なフレーム数の上限を超えると `SDK.RESOURCE_LIMIT` を返し、部分結果は返しません。

C++とRustのプレビューは経過フレーム数を、分子と分母が符号なし64ビット整数の既約分数として返します。tick 0から始まる区間は、この位置取得APIと同じ区間を計算します。プレビューは `SDK.RESOURCE_LIMIT` を返します。これは既約分数の分子または分母がその範囲を超えた場合です。TypeScriptとPythonは精度と処理量の上限内でその分数を十進文字列として返せます。丸めた位置も返し、安全な整数の範囲に収まる必要があります。プレビューの整数丸めは呼び出し側が行います。 [共通の試験ケース](../../../../sdk/fixtures/core-source-frame-interop.json)

[JavaScript](../../../../examples/sdk/preview-pitch-bend.mjs) · [Python](../../../../examples/sdk/preview-pitch-bend.py)

<a id="read-the-consonant-before-a-note"></a>
## ノートより先に始まる子音を読む

SDK 0.7.0は両言語に音素の読み取り操作1件とイベント型1件を追加します。既存の呼び出しとファイルに移行作業はありません。規格はOSTF 6.0.0、C++・Rustは既刊のプレビュー範囲です。

`readCorePhonemeWindow(source, voiceId, clipId, startTick, endTick, maxInputBytes, maxChecks)` / `read_core_phoneme_window(source, voice_id, clip_id, start_tick, end_tick, max_input_bytes, max_checks)`

単体Core 6.0.0のバイト列、声部ID、その声部のトラックにあるクリップID、Source Tickの開始・終了、入力バイト数上限、探索回数上限を順に渡します。選んだ保存済みクリップを読み取るため、未採用のテイクも確認できます。

[3800, 3960) を選ぶと両方の音素が返ります。各行には完全な区間、クリップからの符号付きオフセット、音素の表記体系と記号、歌詞ユニットIDが入り、記録されていればノートID・名前空間・順序も入ります。クリップ開始にオフセットを足した値がスコア上の開始位置です。

結果はスコア上の開始順です。同じ開始位置に順序を指定する場合は、全イベントに異なる値が必要です。全件で省略した場合は表示用にファイル内の並びを保ち、発音順は未確定です。歌詞に読み方があっても、音素の時刻を記録していないクリップでは空の一覧が返ります。

区間は0以上の安全な整数で開始≦終了、探索回数とバイト数の上限も0以上の安全な整数です。引数不正、データ不正（同時刻順序の矛盾を含む）、参照先欠落、上限超過、未対応のClip Choicesは別々の診断になります。対象は作者が記録した音素時刻です。

[JavaScript](../../../../examples/sdk/phoneme-window/read.mjs) · [Python](../../../../examples/sdk/phoneme-window/read.py)

<a id="read-the-lyrics-for-a-selected-vocal-passage"></a>
## 選んだ区間のノートと歌詞を読む

歌唱エディターでサビを開き、どの音をひとつの音節で歌うか表示できます。この例ではD4からF4まで「Ah」を伸ばし、次のE4には歌詞がありません。

`readCoreLyricWindow(source, trackId, startTick, endTick, maxInputBytes, maxChecks)` / `read_core_lyric_window(source, track_id, start_tick, end_tick, max_input_bytes, max_checks)`

単体Core 6.0.0のバイト列、トラックID、Source Tickでの開始・終了、入力バイト数の上限、探索回数の上限を順に渡します。開始を含み終了を含まない区間に重なるノートは、元の開始・終了位置を保ちます。

4800〜6720 tickを選ぶとF4とE4が返ります。対応グループにはD4とF4の両方が残るため、F4が「Ah」の続きだと表示できます。歌詞の文字列はユニットIDで引きます。ユニット数とノート数は異なる場合があります。

この読み取りは元のタイムラインの保存済みCompを使います。Clip Choicesは未対応です。不正な区間、参照先の欠落、上限超過はSDKの診断で区別できます。発音の推定と歌声の生成は歌唱エンジンが担当します。

SDK 0.6.0は両言語に読み取り操作1件と結果型2件を追加します。既存の呼び出しはそのまま使えます。OSTF 6.0.0の公開済みフィールドとC++・Rustプレビューの対応範囲は従来どおりです。

[JavaScript](../../../../examples/sdk/lyric-window/read.mjs) · [Python](../../../../examples/sdk/lyric-window/read.py)

<a id="read-a-finite-visit-note-window"></a>
## 最後の訪問ノートウィンドウを読む

**SDK 0.4.0 から** このリクエストを使用して、パフォーマンスオーダーピアノロールを収録し、別の保存された Comp を使用する繰り返しセクションを含む。既存のソースウィンドウ API を使用して、ノートを書面で表示します。 [イラストされた例](../../../../examples/sdk/visit-note-window/repeat.ostf) · [演奏順の図](../../../images/api/ja/visit-notes.svg)

`readCoreVisitNoteWindow(source, planId, startTick, endTick, maxInputBytes, maxChecks)` そして、 `read_core_visit_note_window(source, plan_id, start_tick, end_tick, max_input_bytes, max_checks)` は6個の必須引数を取ります。単体Core 6.0.0のバイト列、一意なプランID、演奏区間の開始tickと終了tick（いずれも非負の安全整数で、開始 ≤ 終了）、入力バイト数の上限、走査回数の上限を指定します。対象や上限は暗黙に補いません。プランはorderedFiniteで少なくとも1回のVisitを持ち、各VisitにParts配列が必要です。SDK 0.5.0ではトラックごとの演奏内容を指定でき、明示したPartがプランの既定値に優先します。 `fixed` トラックは有効なノートと保存または訪問によって選択された Comp を使用します。A `silent` トラックはノートを発行しませんし、訪問はまだその全期間を消費しています。ひとつ `unspecified` デフォルトは、各スコアトラックが各訪問に解決されたパーツを持っている場合に使用できます。

各 CoreVisitNote には Visit ID、オリジナルのソース ティックを含む CoreWindowNote、およびパフォーマンス スタート/エンド ティックが含まれています。結果は半開いた問い合わせを超え、完全に実行されたゲートを保持します。彼らは実行された攻撃によって分類され、その後、リンク上のトラック/クリップ/ノートのオーダーを著作権化します。A Visit に付属するソースセクションがサポートされます。距離、後ろ向きのジャンプ、または新しい Visit は、前のゲートを切り落とします。無期限の入り口で背を握ることは、新たな攻撃を生み出さない。条件付きノートは、偶然の引用なしにその確率を維持します。訪問の選択は、保存されたコンピュータを超え、グループを含む明確なゼロの沈黙を超え、その保存された出力クリップを使用する欠席の超音を超えています。スピードと壁時計の秒は、両方のチックコードに影響を及ぼさない。

空の選択と曲を超える選択は、入力をチェックした後に空のリストを返します。無効な引数、誤ったノート、ID、通常の訪問またはチックの過流、バイト/ワークの限界が枯<unk>し、サポートされていないエディション、プラン、またはクリップオプションはSDK診断を高める。オープンパーツまたは未確認のトラックは、選択したプランのどこでも指定されていないデフォルトが表示されます。 `SDK.UNSUPPORTED_FORMAT`求められた窓の外にも。部分リストは返されません。失われた部分のトラックが上昇 `SDK.UNRESOLVED_RESOURCE`」複数の結びつき、不適切なモードと不一致なプレイのRole 交換が上昇する `SDK.INVALID_STRUCTURE`. [トラックレストの例](../../../../examples/sdk/visit-note-window/rest-on-repeat.ostf) · [Diagram](../../../images/api/ja/visit-parts.svg)

結果は、限られた読書プロジェクションです。セクセンサーを実行したり、生産ルーティングを適用したり、供給されたバイトを変更したりしない。 [タイトル / JavaScript](reference/typescript/score.md#readcorevisitnotewindow) · [Python](reference/python/score.md#read_core_visit_note_window)

[言語別の図解APIリファレンス](../../../../sdk/reference/README.ja.md)

<a id="read-a-core-note-window"></a>
## コアノートウィンドウを読む

ステンダルコア 6.0.0 スコアバイトを接続する `readCoreNoteWindow` あるいは `read_core_note_window`」スコアのPPQと半オープンソースのチック範囲を使用します。独立したバイトと作業の制限を提供し、その後選択的なトラックとクリップIDを提供します。クリップフィルターには、その持つトラックが必要です。未解決のフィルターアップ `SDK.UNRESOLVED_RESOURCE`」空っぽの間隔は、入力を確認します。

読者は保存された MIDI Take Groups をチェックし、アクティブ Comp の実質化された出力を含む、有効なトラック、クリップ、ノートを使用します。確率ゼロのノートが失われます。他の確率は、偶然の値を引き出さずに返します。結果はトラック/クリップ/ノートの注文とピックアップを含む完全なゲートを保存します。ラインは、MIDI フィッチまたは音声スロットを特定します。Live Take セレクション、別々の Clip Choices およびパフォーマンスオーダーのレンダリングは、このリクエストの外です。 [スコアと実行可能な例](../../../../examples/sdk/core-note-window) · [イラストされた選択](../../../../sdk/reference/README.ja.md)

<a id="read-a-lite-note-window"></a>
## ちょっとしたノートウィンドウを読む

TypeScript、JavaScript、Pythonの安定化 このクエリは、Lite 変換と別々の SDK 契約です。 編集者は、元の入力を保持しながら、ピアノロールのビューポートを重ねるすべてのフルノートゲートを読むことができます。 [SDKの互換性範囲](../../../../sdk/SCOPE.json)

`readLiteNoteWindow(source, startTick, endTick, maxInputBytes, maxEvents)` / `read_lite_note_window(source, start_tick, end_tick, max_input_bytes, max_events)` （SDK 0.2.0）。入力は単体 Lite 1.0.0 の UTF-8 バイト列です。既存の上限付き展開処理で文書全体が検査を通過してから結果を返します。イベント数の上限は曲全体のセクション、出力するコードイベント、ノートの合計に適用します。

結びついた `lite-note-window` オファー宣言 `org.ostf.sdk.lite-note-window.v1`」ホストは使用前にその制限をチェックします。オファーチェッカーが戻ってくる。 `unknown` この強制的な主張と、 `unsupported` 基本的な要請

注文される供給、非負 safe-integer ソースはでチェックします 960 PPQ. ウィンドウが終わる前に起動したときに、ノートは非空のウィンドウと一致し、その端はウィンドウが起動した後です. ノートの先頭または末尾のWindowsは、彼らがその門に触れるとき、そのノートを除外します. 空のウィンドウ、サイレントスパン、そして曲を超えてウィンドウは空のリストを戻します full-input 検証. 各一致の行は完全な絶対開始および排他的な端、拡大されたノートおよびクリップを運びます IDs, MIDI ピッチおよび任意速度(で従って下さい) JavaScript, `None` Python で)結果は著名なノートオーダーを保持します。IDは、この特定の拡張のための地元です。操作は、パフォーマンス処理の前に保存されたドアを読み取ります。範囲のエラー使用 `SDK.INVALID_ARGUMENT`誤解または過剰な文書は、Lite Reader の診断を保持します。

[JavaScript 例](../../../../examples/sdk/note-window/read.mjs) · [Python 例](../../../../examples/sdk/note-window/read.py) · [イラストされた例](../../../guides/ja/score.md#note-window)

**SDK 0.1.0** · [操作による検証](../docs/SDK_COVERAGE_PLAN.md)

[すべての公開名称およびソース宣言のアルファベットインデックス](PUBLIC_API_INDEX.md)

<a id="standalone-core-migration-and-transaction-receipts"></a>
### Standalone Core 移住と取引の収入

`inspectNativeCoreCandidate` / `inspect_native_core_candidate` バイト制限の下で標準6.0スコアを読む。 `migrateDraftCoreToCandidate` / `migrate_draft_core_to_candidate` サポートされたファーストドラフトスコアを変換し、オリジナルのバイトを保存します。既存の承諾請求に基づく取引の場合、 `makeEfficientCommitResult` / `make_efficient_commit_result` 限定レセプションを書く。 `inspectEfficientCommitResult` / `inspect_efficient_commit_result` 関連性、結果性、予想されたインベンチャーアイデンティティを確認する。ホストは、実際のコミットメントの結果を提供します。

<a id="inspect-the-active-generation-snapshot"></a>
### アクティブな世代のスナップショットをチェック

OSTFP 2.0.0 マニュアルを参照 `inspectEditionOstfp` / `inspect_edition_ostfp` 独立したZIPの制限 `inspectEditionGenerationContext` / `inspect_edition_generation_context`」結果報告 `match`, `absent`あるいは `invalid`」試合はZIPのスナップショットを特定し、実際のスコア、生産、表現、DSP、および所有資源の結合を比較します。サポートされていない必要なセマンティックまたはメンバーパスとJSONポインターでステールスナップショット返回診断。再生性グラフ検査は 1.0.0 および 1.1.0 を受け入れる。

<a id="edition-companion-resources"></a>
### エディション 同伴資源

返品されたパッケージ `openProject` あるいは `open_project` 分散セッション 0.8 スナップショットとイベント、生成音楽 1.2.0 および再生性 1.1.0 を読むことができます。所属のメンバーパス、リソースタイプおよび地元IDを送信する `resolveResource` あるいは `resolve_resource`」利用 `readMember` あるいは `read_member` 正確な情報源文書一般読者はマニフェスト所有権とピンをチェックします。より狭い編集サポートの返還による操作 `SDK.UNSUPPORTED_FORMAT` これらのプロフィールについて [複数オーナーの実例](../../../../examples/sdk/full_companions.py)

<a id="open-a-score-or-project"></a>
### スコアまたはプロジェクトを開く

`await openProject(source, limits)` そして、 `open_project(source, limits)` 呼び出しが提供されるバイトとOSTFPの制限を取る。帰ってくるA `CoreInspection` 単一のスコアまたは1つの `OstfpInspection` パッケージのために。両手は、完全な入力を保有する。 `original`」パッケージの場合は、スコアを通して読む。 `score` パッケージマニュアルを通じて資源を解決する。

エディション 6.0 パッケージでは、一般読者は第三者の追加およびメタデータ文書を展示します。 `opaqueDocumentPaths` / `opaque_document_paths`」返品マニュアルを通じて宣言されたメンバーを読み、その正確なバイトを取得します。コンサート `requiredOpaqueDocumentPaths` / `required_opaque_document_paths` 応援のレベルを要求する前に、専門の移住と編集入力ポイントは、より狭い文書組み合わせを受け入れ、戻ることができます。 `SDK.UNSUPPORTED_FORMAT`.

`await packageScore(source, limits, projectId, title)` そして、 `package_score(source, limits, project_id, title)` 新しく保存されたZIP32プロジェクトに独自のスコアを組み込む。Manifest プロジェクト ID と Nonempty プロジェクト タイトルを提供し、曲のタイトルが空いている場合を含む。結果は `OstfpInspection` 完全なアーカイブを通じて `original` 未変更の入力バイトを通して `score.original`」3 会員は `mimetype`, `manifest.json` そして、 `score.ostf`。Core 5.4.0ではManifest 1.4.0、Core 6.0.0ではManifest 2.0.0を使い、出力を呼び出し側の制限で再度開きます。追加文書、素材、バインディングは空で開始します。Scoreの資源参照の意味は保持され、未束縛の資源はパッケージリーダーが報告します。 [ホワイトスコア](../../../../examples/sdk/empty-score.ostf)

バイト制限は、フォーマットの選択前に適用されます。2 ZIP サインバイトから始まる入力 `PK` ZIP リーダーを制限する。残りの入力は、Core JSON Reader を通過します。Core 5.4.0 と 6.0.0 と Manifest 1.4.0 と 2.0.0 の組み合わせは、既存のエディション特定の検査を選択します。誤ったコンテンツ、サポートされていないバージョン、データが欠けているか、無限の制限が、適切なSDK診断を引き起こします。明示的に編集されたプロジェクトの読者は、実験ファイルのために利用可能である。

<a id="core-group-first-note"></a>

<a id="read-the-first-note-through-the-core-imports"></a>
### Coreのインポート先から最初のノートを読む

サンプルのOSTFPを開き、内部のCore 6.0スコアを調べます。区間にはtick 0が入り、終端のtick 960は含まれません。どちらの例もMIDI音高69を表示します。パッケージ読取で保持されたスコアのバイト列を使います。

```javascript
import { readFile } from "node:fs/promises";
import { openProject, readCoreNoteWindow } from "ostf-sdk-development/core";

const input = await readFile("examples/6.0/a-path-into-the-chorus.ostfp");
const limits = { maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 16 };
const project = await openProject(input, limits);
if (!("score" in project)) throw new Error("Expected an OSTFP package");
const notes = readCoreNoteWindow(project.score.original.copyBytes(), 0, 960, 65536, 1000);
console.log(notes.map(note => note.pitch));
```

```python
from pathlib import Path
from ostf_sdk.core import OstfpInspection, OstfpLimits, open_project, read_core_note_window

data = Path("examples/6.0/a-path-into-the-chorus.ostfp").read_bytes()
limits = OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=16)
project = open_project(data, limits)
if not isinstance(project, OstfpInspection):
    raise ValueError("Expected an OSTFP package")
notes = read_core_note_window(project.score.original.copy_bytes(), 0, 960, 65536, 1000)
print([note.pitch for note in notes])
```

<a id="render-a-serial-portable-dsp-graph"></a>
### シリアルポータブル DSP グラフをリリース

レンダー関数のインポート先は `ostf-sdk-development/rendering` あるいは `ostf_sdk.rendering`。パッケージのルートからも同じレンダー関数を呼べる。

[安定したオフラインスコープとパッケージ再生](../examples/sdk/serial-dsp/stable.md#serial) · ポータブルDSP 1.0.0. バージョン 1.1.0 はスコープ付けされます。

`renderPortableDspSerial(project, graphId, inputF64le, options)` (アシンク)と `render_portable_dsp_serial(project, graph_id, input_f64le, options)` アクティブなポータブル DSP 1.0.0 または 1.1.0 の同伴から明示的に選択されたグラフを実行します。すべての呼び出しは、再設定、有効、無回転で始まります。供給中間フラット64小エディアンバイト、正確な `sampleRateHz`1か2か `channels`そしてボレアン `includeTail`。グラフと同じレートでデコードしたフレームをメイン入力に渡します。静的なゲイン、整数ディレイ、ハードクリップとtanhのサチュレーション、バイクワッド、FIR、リミッター、コンプレッサーを接続できます。

ゲイン、ディレイ長、バイクアッドの個別係数を検査した際に返る `SdkError.pointer` は、保存されたグラフとノードのインデックスに基づいて該当フィールドを指します。ディレイ履歴が容量を超えた場合も、そのディレイ長を指します。2つの分母係数の組み合わせで不安定になる場合はバイクアッドのノード全体を指します。使用中のPortable DSP文書で、そのフィールドを持つノードのIDを確認できます。欠落フィールドの場合は、本来あるべき位置を示します。既存のエラーコードと文言は共通です。

サイドチェインや直列経路の検証では、選択したPortable DSP文書内の入力フィールドや接続をポインターで特定できます。接続が欠けている場合は接続配列を指します。呼び出し側が渡した検出ストリームのエラーには、呼び出し引数内の位置を返します。任意の検出ストリームを省略すると、その検出入力には無音を渡します。

オフラインレンダラーは保存済みの構造を拒否すると、該当するグラフ、入力、ノード、接続へのJSON Pointerを返します。不正なノードID、重複ノード、チャンネル幅の不一致、未対応フィールドを含みます。未知フィールドが一つならエスケープしたフィールド名を、複数ならそのフィールドを含むオブジェクトを指します。

検出入力のマトリクスには、数値の単位ゲイン係数と数値の入力幅が必要です。厳格なパラメーター検証では、どちらにも不正な真偽値を入れて拒否されることを確認します。

エラーの位置は、レンダー要求を起点にしたオプションのJSON Pointerです。グラフID、指定したサンプルレートやチャンネル幅、サイドチェイン入力やそのポートIDを指すことがあります。呼び出し側は診断を記録するときに、要求したグラフIDとパッケージ内のメンバーの識別情報を付けられます。

`algorithm: "hard-clip"` · `drive` · `ceiling` · `mix`

driveは入力振幅の倍率（0～64）、ceilingは処理音の振幅上限（0より大きく16以下）です。mixは処理音を混ぜる割合で、0が原音、1が処理音だけです。原音を混ぜると出力がceilingを超えることがあります。mixが0でも計算がオーバーフローすると、直前の完全なフレームまでを返します。

[PCM](../../../guides/ja/audio.md#hard-clip) · [OSTFP](../../../../examples/sdk/serial-hard-clip.ostfp) · [JavaScript](../../../../examples/sdk/render-hard-clip.mjs) · [Python](../../../../examples/sdk/render-hard-clip.py) · [Portable DSP 第8.3節](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/PORTABLE_DSP.md#83-saturator)

`algorithm: "tanh"` · `serial-dsp-tanh`

固定設定のtanhでは、driveを掛けた入力をceilingで割り、tanhに通してからceilingを掛けた値がウェット信号です。driveは0〜64、ceilingは0より大きく16以下、mixは0〜1です。除算が非有限値になると、mixが0でも該当フレーム・チャンネルで失敗します。tanh関数の許容絶対誤差は2⁻⁴⁸で、PCMの最下位ビットは数学ライブラリに依存します。

[PCM](../../../guides/ja/audio.md#soft-saturation) · [OSTFP](../../../../examples/sdk/serial-tanh.ostfp) · [JavaScript](../../../../examples/sdk/render-tanh.mjs) · [Python](../../../../examples/sdk/render-tanh.py)

`kind: "biquad"` · `b0` · `b1` · `b2` · `a1` · `a2`

デコード済みPCMに、固定の正規化係数で2次フィルターを適用します。係数5つはすべて有限で、分母の極は単位円の内側に置きます。チャンネルごとにゼロ履歴から開始し、規定順でfloat64演算を行い、非正規化数となった積や途中結果を正のゼロにします。係数が無効なら `SDK.INVALID_STRUCTURE`. 数値エラーなら、最初に失敗したフレーム、チャンネル、ノードを報告し、その直前までの完全なフレームを返します。 `includeTail` は宣言された `tailFrames` の間、ゼロ入力を処理します。

[インパルス応答](../../../guides/ja/audio.md#biquad) · [OSTFP](../../../../examples/sdk/serial-biquad.ostfp) · [グラフJSON](../../../../examples/sdk/serial-biquad.dsp.json) · [JavaScript](../../../../examples/sdk/render-biquad.mjs) · [Python](../../../../examples/sdk/render-biquad.py)

`kind: "fir"` · `kernel.kind: "inline"` · `kernel.coefficients`

FIRはチャンネル別のゼロ履歴から始め、1〜262,144個の有限な係数を遅れの小さい順に適用します。インライン係数と係数リソースは全チャンネルで共有します。 `kernel.kind: "resource"` では、DSP文書のManifestで明示した束縛から指定数を読みます。 `coefficientCount` 個のリトルエンディアンbinary64値を読みます。束縛がなければ `SDK.UNRESOLVED_RESOURCE`。リソースの種類や長さが違う場合や係数が非有限の場合は `SDK.INVALID_STRUCTURE`.

処理量は、テールを含む出力1サンプルについてFIRの1タップを1単位とし、ほかのノードは1サンプルを1単位とします。履歴の上限には、現在の入力を含め、FIRのタップ数×チャンネル数を加算します。float64の丸めと非正規化数の規則に従って直接積和を行います。

[FIRのインパルス応答](../../../guides/ja/audio.md#inline-fir) · [OSTFP](../../../../examples/sdk/serial-inline-fir.ostfp) · [グラフJSON](../../../../examples/sdk/serial-inline-fir.dsp.json) · [JavaScript](../../../../examples/sdk/render-inline-fir.mjs) · [Python](../../../../examples/sdk/render-inline-fir.py)

[係数リソースの図解](../../../guides/ja/audio.md#resource-fir) · [binary64の係数を含むOSTFP](../../../../examples/sdk/serial-resource-fir.ostfp) · [係数リソースのグラフJSON](../../../../examples/sdk/serial-resource-fir.dsp.json)

`kernel.kind: "audioAsset"` · `assetId` · `startFrame` · `frameCount` · `channelMapping`

参照先のProduction Sessionから、符号なしPCM8、符号付きPCM16、3バイトのPCM24、整数PCM32、IEEE Float32 WAVの指定範囲を読みます。実際のレート、チャンネル数、範囲は素材の宣言と一致する必要があります。mono-shared は1つのモノラル応答を共有し、parallel は各チャンネルの応答を対応させます。PCM8は `(value - 128) / 128`で変換します。符号付き整数値は `2 ** (bits - 1)`。IEEE Float32の有限な振幅は1を超えていてもそのまま読みます。選択範囲にNaNや無限大があれば `SDK.INVALID_STRUCTURE`。拡張WAVの有効ビット数は保存幅と一致する必要があります。対応外のエンコーディングには `SDK.UNSUPPORTED_FORMAT`.

[WAVの読み取り範囲の図](../../../guides/ja/audio.md#wav-fir) · [WAV素材入りOSTFP](../../../../examples/sdk/serial-wav-fir.ostfp) · [グラフJSON](../../../../examples/sdk/serial-wav-fir.dsp.json) · [JavaScript](../../../../examples/sdk/render-wav-fir.mjs) · [Python](../../../../examples/sdk/render-wav-fir.py)

[PCM24の例と比較](../../../guides/ja/audio.md#wav24-fir) · [PCM24素材付きOSTFP](../../../../examples/sdk/serial-wav24-fir.ostfp)

[整数PCM32の例](../../../guides/ja/audio.md#wav32-fir) · [PCM32素材付きOSTFP](../../../../examples/sdk/serial-wav32-fir.ostfp)

[IEEE Float32の例](../../../guides/ja/audio.md#float32-fir) · [Float32素材付きOSTFP](../../../../examples/sdk/serial-wav-float-fir.ostfp)

[PCM8の例](../../../guides/ja/audio.md#pcm8-fir) · [PCM8素材付きOSTFP](../../../../examples/sdk/serial-wav8-fir.ostfp)

`maxFrames` 原料の結果を制限し、選ばれた尾も含む。 `maxNodeSamples` はフレーム数×チャンネル数×各ノードの処理単位の合計を制限します。 `maxDelaySamples` はディレイとFIRの履歴を合わせた上限です。入力、出力、履歴はそれぞれ8,388,608サンプルが上限です。上限超過や未対応のグラフは処理前にエラーを返します。結果には入力とOSTFPの識別情報、DSP文書のダイジェスト、フレーム数、補償フレーム数、不変のfloat64le出力が入ります。 `output`」原料フレーム n をプレゼンテーションフレーム n−補償フレームに置く。数値失敗の回復 `status: "partial"`失敗したフレーム/チャンネルとノード(入力のためのゼロ)、完成したフレームのみ。この操作は、生産混合またはデバイス自動化に関係なく選択されたグラフを提供します。 [結合プロジェクト](../../../../examples/sdk/serial-delay.ostfp) そして、 [読みやすいグラフ](../../../../examples/sdk/serial-delay.dsp.json)

直列のサンプルピークリミッターは、両チャンネルに同じゲインを適用します。サンプルの最大絶対値で減衰を決め、リリースでは時間とともにゲイン1へ戻ります。即時反応にするにはlookaheadFramesを0にし、ceilingDbとreleaseFramesを指定します。上限の対象はサンプル値です。[ステレオ両チャンネルに同じゲインを適用する](../../../guides/ja/audio.md#sample-peak-limiter)

先読みがLフレームの場合、n−Lのサンプルを出力し、n−Lからnまでの全チャンネルの最大振幅でゲインを決めます。正の先読みではリミッター1個あたりL × channels + 2 × (L + 1)をmaxDelaySamplesに計上します。先読みゼロの履歴は0です。tailFramesとcompensationFramesはグラフで明示します。includeTailを有効にすると指定の末尾区間をゼロ入力で処理します。

直列コンプレッサーは、検出用チャンネルのサンプルの絶対値のうち最大値を使います。検出ポートへのエッジがない場合は、自身の入力を使います。attackFramesとreleaseFramesで振幅を平滑化し、thresholdDb、ratio、kneeDb、makeupDbから一つのゲインを適用します。時間はグラフのフレーム数、ゲインはdBです。 [コンプレッサーで左右の音量バランスを保つ](../../../guides/ja/audio.md#linked-compressor)

グラフが宣言するサイドチェイン入力を、コンプレッサーの検出ポートに接続します。モノラルの側鎖からステレオコンプレッサーへ接続する場合は、同じレベルのまま左右に複製するマトリクスを保存グラフに明示します。どちらのSDKでも、下のオプションキーで正確なポートIDと、リトルエンディアンのインターリーブFloat64バイト列を渡します。検出入力は宣言どおりのチャンネル数を使い、モノラルまたは主入力と同じ幅にできます。フレーム数とサンプルレートは主入力と揃えます。Productionの配線はレンダラー呼び出し前にホストが解決します。

```javascript
const result = await renderPortableDspSerial(project, "key-comp", mainF64le, {
  sampleRateHz: 48000, channels: 1, includeTail: false,
  maxFrames: 110, maxNodeSamples: 220, maxDelaySamples: 0,
  sidechain: { portId: "detector", inputF64le: detectorF64le },
});
```

任意のサイドチェーン入力を省略するとゼロを使います。必須入力を省略した場合は `SDK.UNRESOLVED_RESOURCE`。ポートIDまたはフレームのバイト数が一致しない場合は `SDK.INVALID_ARGUMENT`。テール中は両方の入力をゼロにします。サイドチェーンに接続したコンプレッサーごとに、各出力フレームの各チャンネルに1単位を追加し、 `maxNodeSamples`。検出信号に非有限のサンプルがあると、コンプレッサーのノードID、フレーム、チャンネルを示し、異常より前の完全なフレームを返します。指定した検出信号のポート、SHA-256、バイト数は `sidechainIdentity`.

[JavaScriptの参考実装](../../../../tools/check_production_wave_binding.mjs) · [Pythonの参考実装](../../../../tools/check_production_wave_binding.py)

[単体のFloat32バッファを処理するC++コンプレッサー](portable-dsp/README.md#stereo-compression) · [ステレオコンプレッサーのC ABI](portable-dsp/README.md#c-abi-compressor) · [PCM16 WAVにコンプレッサーをかける](portable-dsp/README.md#compress-pcm16-wav)

<a id="record-a-packaged-equality-observation"></a>
### 平等観測のパッケージを記録

`recordPackagedEqualityObservation(project, claimId, actor, maxTotalResourceBytes)` (アシンク)と `record_packaged_equality_observation(project, claim_id, actor, max_total_resource_bytes)` 固定 OSTFP で有効な再生性 1.0.0 要求を測定します。新鮮な供給 `observationId` そして、 `environmentId`現実の `observer`, `operatingSystem` そして、 `architecture` 内 `actor`」SDK は現在の UTC 時間、その名前とバージョン、ボーレンの測定、および検査されたリソースのIDを記録します。バイト予算は、セレクターの申請前に必要な完全な分離地元事業者および資源をカバーします。

この操作は、無条件の保管ビットとJSONセマンティック平等を承認します。それは、平等検証によってサポートされている先住民のセレクターを使用します。証拠の欠如、あるいは不適切な条件、依存性、プロセス関連の主張は、測定された結果を妨げる。返品値には、入力アーカイブのアイデンティティ、レポートパスと消化器、および分離された先住民が含まれています。 `environment` そして、 `observation` ホストが保存するための記録。バイトの違いは測定 `unmet` 結果 [ノード例](../../../../examples/sdk/observe_equality.mjs) そして、 [Python 例](../../../../examples/sdk/observe_equality.py)

<a id="sample-an-expression-source-lane"></a>
### サンプル エクスプレッシャー ソースライン

`sampleExpressionSourceLane(project, laneId, atTick, maxPoints)` (アシンク)と `sample_expression_source_lane(project, lane_id, at_tick, max_points)` インスピレーションされたOSTFPのアクティブなエクスプレッシャーの同伴を読み取る。結果は、アーカイブ、エクスプレッションメンバー、SHA-256、ライン、サイズ名スペースとバージョン、ユニット、著作目、ソースティックを特定します。彼女の `value` バイナリー64曲線サンプルは、ローン範囲内または外のゼロ(Python)です。 `None`)ターゲットセレクターはまだ著者に属しています。サンプルは、特定のノートがそのセレクターに属しているかどうかを確認する前に先行します。

読者は選択された曲線全体をチェックし、要求された点数後のポイントを含む。予算の割り当ては、受講者の予算に合致する(`SDK.RESOURCE_LIMIT`)欠席のライトは `SDK.UNRESOLVED_RESOURCE`」不一致な基本スケールと歪んだ曲線が与える `SDK.INVALID_STRUCTURE`」パフォーマンス時計、カスタマイズまたは外部カリブレーションの辞書、連合辞書アイデンティティ、無情な表現拡張は追加のサポートが必要です。 [共有テストベクター](../../../../sdk/fixtures/expression-source-lanes.json)

<a id="interpret-a-source-tick-note-velocity"></a>
### ソースタックノートスピードの解釈

`interpretExpressionVelocity(project, interpretationId, reportId, maxPoints, permits)` (アシンク)と `interpret_expression_velocity(project, interpretation_id, report_id, max_points, permits)` 音楽表現の解釈を結びつける一つのマッピングを評価する。それは、その効果的なスタート時にClipとNote IDによってコアノートをターゲットにする必要があります。新しいレポートIDを提供します。1次元の16インラインベース・スピーカー線を選択し、曲に分けられ、またはコア・トラックと呼ばれます。ポイント予算は、すべての選択されたラインに適用されます。すべての3つの紛争ポリシー、必要線先性、ステップと線形ノード、拒否およびクラップ、および回転さえ適用されます。追加の目的地、時計、辞書の意味は別々の実施を必要とします。

同期ホストの呼び返しを受け取る `archiveSha256`, `trackId`, `clipId`, `noteId`, `atTick` 提案された `velocity`」保護とハードコア、生産および世代の制限をチェックした後にのみこの値に適用されます。否定収益 `protected-or-strict-constraint`」紛争には数値の価値がない。返品オブジェクトは、アーカイブおよび表現メンバーを特定し、分離されたものを含みます。 `report` ベースで `implementation-report`」レポートを保存するか、ノートエディットを採用することは別々のホスト操作です。 [交差点ケース](../../../../sdk/fixtures/expression-velocity.json)

<a id="inspect-an-active-generation-input"></a>
### アクティブ・ジェネレーション・インポートをチェックする

`inspectCandidateGenerationInput(source, limits, contextId, expectedArchive?)` そして、 `inspect_candidate_generation_input(source, limits, context_id, expected_archive=None)` 候補者 OSTFP を開き、そのアクティブな Generation Package Evidence 0.1.0 を確認し、知られているパッケージリソース依存性を確認します。彼らはプロジェクト、コンテキストの正確なバイト、IDとパス、完全なバイトアイデンティティ、および範囲を返します。 `candidate-generation-input`」欠けているアクティブなコンテキスト、無線資源、または未解決の外部資産は、 `SDK.UNRESOLVED_RESOURCE`」返品されたアーカイブのアイデンティティを後期検査で提供して変更された入力を検出します(`SDK.STALE_ARTIFACT`)検査は地元で行われます。

<a id="read-a-retained-dsp-alternative"></a>
### 保存されたDSPの代替品を読む

固定 5.4 パッケージで製造するには、 `inspectOstfp` / `inspect_ostfp` また、救われた者を示す。 `relationship` そして、 `basis` それぞれの検査されたポータブルDSPでは、代替品を提供します。例えば、 `approximation` とのこと `author-declaration` 著者のグラフと保存されたオーディオの間の関連性を説明します。同じ順位で `savedRegionIds` / `saved_region_ids` 保存されたプレイバックの選択から。未知の関係または基本収益 `SDK.INVALID_MANIFEST`.

<a id="read-a-declared-ostfp-document"></a>
### OSTFP宣言書を読む

`readOstfpDocumentBytes(source, limits, path)` そして、 `read_ostfp_document_bytes(source, limits, path)` 無形のアーカイブ(`original`)、正確に選択されたドキュメントバイト(`member`(そのマニフェスト) `declaration`パッケージとスコアバージョン、および範囲 `declared-document-bytes`。パスはScoreまたは文書の宣言と完全に一致する必要があります。ZIPリーダーは通常の上限、ヘッダー整合性、CRCを検査し、抽出時に該当する宣言のSHA-256を照合します。対応するManifest/Scoreの組み合わせは1.4.0/5.4.0、2.0.0-draft.1/6.0.0-draft.1、候補2.0.0/6.0.0です。

明らかにされていない道は、 `SDK.UNRESOLVED_RESOURCE`」行方不明のメンバー、消化不一致または選択されたルートのために紛争するオーナーが与える `SDK.INVALID_MANIFEST`」結果は未解釈の拡張子が含まれる可能性があります。文書を編集または再結びつける前に、関連するセマンティック検査を使用します。

この参照は、バイト所有権およびコアおよびOSTFP検査APIの制限をカバーしています。OSTF 6.0 は、第 17 コンセプト SDK 契約の操作の真実化または完了を宣言しません。SDK 1.0 前に公開名称と署名が変更される可能性があります。

<a id="describe-this-implementation"></a>
## この実施を説明する

`describeCapabilities(): Uint8Array` ・Python `describe_capabilities() -> bytes` 実行プロファイル 1.0.0 の UTF-8 バイトを、実行バンドに返します。すべての通話は、同じ声明のために同じコンテンツを提供します。呼び出し者は、変換要請を結びつけるときにバイトとその消化を維持することができます。この2つのバンドには別々の実装IDがあり、SDKのセマンティック版を使用しています。

オファー `standalone-lite` 宣言制限 `convert` Lite 1.0.0 と Core 5.4.0 に適用されます。特徴IDは、 `lite.expand` そして、 `lite.collapse`」制限は、サポートされた独自の入力と通話者が提供する予算を説明します。主張の基礎は、 `self-declared`」ホストが読む `moduleVersion`, `featureIds` そして、 `limitations` プロフィール検査官が返還した請求について。 [両言語の例](DEVELOPER_GUIDE.ja.md#sdkの対応機能を取得する)

以下のオファーは、それぞれ自発的に宣言された限られた請求を持ちます。機能IDはプレフィックスを使用します。 `org.ostf.sdk.`」SDKの関連作業を呼び出す前に、請求の制限をチェックします。

| 提供機能 | プレフィックス後の機能 | ファミリーとバージョン | 行動と観測可能な生産 |
|---|---|---|---|
| `lite-note-window` | `lite-note-window.v1` | OSTF リート 1.0.0 | メロディーノートをソースティックで読む。 |
| `expression-source` | `source-lane.v1` | Musical Expression 1.0.0, 1.1.0 | 1 Tick でソース時計線値を読む。 |
| `expression-velocity` | `velocity-proposal.v1` | Musical Expression 1.0.0, 1.1.0 | 離脱速度提案または紛争報告書を提出する。 |
| `serial-dsp` | `serial-gain-delay.v1` | ポータブル DSP 1.0.0、1.1.0 | 静的な利益チェーンと完全な遅延のためのレンダーサンプル。 |
| `serial-dsp-hard-clip` | `serial-hard-clip.v1` | ポータブル DSP 1.0.0、1.1.0 | 固定ハードクリップを単独で、またはゲイン・ディレイと直列にレンダリングする。 |
| `serial-dsp-tanh` | `serial-tanh.v1` | ポータブル DSP 1.0.0、1.1.0 | 固定設定のtanhサチュレーターで処理した信号と原音を混ぜます。 |
| `serial-dsp-biquad` | `serial-biquad.v1` | ポータブル DSP 1.0.0、1.1.0 | 正規化係数とチャンネル別の履歴で、固定の2次フィルターを処理します。 |
| `serial-dsp-inline-fir` | `serial-inline-fir.v1` | ポータブル DSP 1.0.0、1.1.0 | 共有インライン係数とチャンネル別の履歴でFIRの直接畳み込みを行います。 |
| `serial-dsp-resource-fir` | `serial-resource-fir.v1` | ポータブル DSP 1.0.0、1.1.0 | Manifestに束縛した有限のリトルエンディアンbinary64係数でFIRを処理します。 |
| `serial-dsp-pcm16-fir` | `serial-pcm16-fir.v1` | ポータブル DSP 1.0.0、1.1.0 | 束縛したPCM16 WAVの指定範囲を共有またはチャンネル別のFIRに使います。 |
| `serial-dsp-pcm24-fir` | `serial-pcm24-fir.v1` | ポータブル DSP 1.0.0、1.1.0 | 束縛した3バイトPCM24 WAVをFIRに使います。全ビットが有効な拡張PCMにも対応します。 |
| `serial-dsp-pcm32-fir` | `serial-pcm32-fir.v1` | ポータブル DSP 1.0.0、1.1.0 | 束縛した符号付き整数PCM32 WAVをFIRに使います。全ビットが有効な拡張PCMに対応します。 |
| `serial-dsp-float32-fir` | `serial-float32-fir.v1` | ポータブル DSP 1.0.0、1.1.0 | 束縛したWAV区間から、拡張浮動小数点形式も含む有限なIEEE Float32のFIR係数を読みます。 |
| `serial-dsp-zero-lookahead-limiter` | `serial-zero-lookahead-limiter.v1` | ポータブル DSP 1.0.0、1.1.0 | 先読みゼロでステレオのサンプルピークを抑えます。 |
| `serial-dsp-lookahead-limiter` | `serial-lookahead-limiter.v1` | ポータブル DSP 1.0.0、1.1.0 | 上限内の正の先読みを使い、全チャンネル共通のサンプルピークリミッターでレンダーできます。 |
| `serial-dsp-internal-detector-compressor` | `serial-internal-detector-compressor.v1` | ポータブル DSP 1.0.0、1.1.0 | 自身の入力を検出に使う固定設定の左右共通コンプレッサーをレンダリングします。 |
| `serial-dsp-pcm8-fir` | `serial-pcm8-fir.v1` | ポータブル DSP 1.0.0、1.1.0 | 束縛したWAVの指定範囲から符号なしPCM8のFIR係数を読みます。 |
| `observed-equality` | `equality-observation.v1` | 再生可能 1.0.0 | 固定 OSTFP に保存されたバイトまたは JSON 値等式の独立した観察を書く。 |

<a id="selecting-a-declared-offer"></a>
## 宣言されたオファーを選択

`selectOffer(source, maxByteLength, request)` そして、 `select_offer(source, max_byte_length, request)` 変えられないプロフィールを読み、文書の順序でそのオファーをチェックします。その結果、捕獲者を含む。 `original`で、The `selectedOfferId` (または) `null` / `None`)と、その `assessments` 検討されたオファーについて選挙は最初に止まる。 `declared-match`」それぞれの評価には、オファーID、状態、位置を含む発見が含まれています。

依存関係の診断では、targetId が依存先IDを、profilePointer が元のプロファイルJSONにある availability の位置を示します。依存先の配列を並べ替えても、既存の path は変わりません。例えば配列のインデックス1は /dependencies/1/availability と報告されます。

各要件供給 `module`, `family`, `version` そして、 `action`」オプション `moduleVersion` 相続モジュール契約の欠陥 `1.0.0`」オプション `featureIds` 異なる不正識別者である。これらの分野も適用されます。 `checkImplementationOffer` そして、 `check_implementation_offer` 単一のオファーで、完全な固定Lite変換主張は、両方の標準方向をカバーします。限られた主張は、範囲が解決されていない。宣言されたプライベート機能 翻訳者収益なし `feature-semantics-unchecked`」ホストはこれらの発見を検証し、実行前に自分のドメイン知識を適用することができます。 [4位 示例](../../../../examples/sdk/implementation-offers.json)

<a id="candidate-midi-take-group-validation"></a>
## 候補者 MIDI Take Group 認証

`validateCandidateCoreTakeGroups(source, maxByteLength, maxChecks)` (TypeScript) と `validate_candidate_core_take_groups(source, max_byte_length, max_checks)` (Python) 候補者の Core 6.0.0 スコアを検証します。結果は、キャプチャされたコアバイト、範囲を含みます。 `core-take-group-identities` そして、同じ Take Group と Clip Choice の診断と固定 5.4 認証器と同じです。各発見にはコードとJSON Pointerが含まれています。チェック・リミットの削減 `SDK.RESOURCE_LIMIT`● 異なるバージョンのアップデートを宣言する入力 `SDK.UNSUPPORTED_FORMAT`.

たとえば、一 `activeCompId` 生産グループに含まれる名称がありません。 `unresolved-active-comp` その分野で。候補のCLI認証は、独立したスコアとSTFPマニフェストによって特定されたスコアのチェックを実行します。JSON は、スコアのメンバーパスを含み、パッケージ入力と `null` スタンダード入力 [候補のスコア例](../../../../examples/sdk/midi-take-selection.candidate.ostf)

OSTFP 2.0のValidatorがManifestで指定されたスコアを読み取った後、その内容を拒否した場合は、Manifest上のメンバーパスを `errorMemberPath`に記録します。Voiceへの参照先が存在しない場合は、その項目のJSON Pointerも `errorPointer`に記録します。Python APIでは `error_member_path` でメンバーパスを、 `error_pointer` でJSON Pointerを取得できます。

固定 5.4.0 移行リストは、これらのチェックをスコアに適用します。 `takeGroups` あるいは `clipChoices`」検査 `blockers` で `inspectCoreMigrationSource` / `inspect_core_migration_source`」OSTFP 1.4.0 入力の場合、 `planNativeOstfpMigration` / `plan_native_ostfp_migration` スコアメンバーパスとフィールド指標の両方を運ぶ。解決されていない保存されたコンピュータは、プロジェクトを書くのを妨げます。解決された静かなコンピュータは、移住を通じてそのIDを保持します。

<a id="candidate-ostfp-history-snapshot"></a>
## 候補者 OSTFP 歴史のスナップショット

`restoreCandidateHistorySnapshot(source, limits, historyId, historyLimits)` / `restore_candidate_history_snapshot(source, limits, history_id, history_limits)` 外部候補者アーカイブを有効にし、独立した歴史の限界の下で選ばれた候補者ZIPを再開する。オリジナルの外部バイト、選択した歴史ID、正確に保存されたZIP、およびそのバイトアイデンティティを返します。

`appendCandidateHistorySnapshot(source, limits, historyId, path)` / `append_candidate_history_snapshot(source, limits, history_id, path)` 新しい歴史IDとメンバーパスに保存された入力アーカイブを含む有効な候補者 OSTFP を構築します。オリジナルのアーカイブ、出力アーカイブ、そのアイデンティティ、および歴史IDを返します。内蔵証拠を含むパッケージの場合、使用 `appendCandidateHistorySnapshotAndReissueEvidence(source, limits, historyId, path, newIds, maxDocumentBytes)` / `append_candidate_history_snapshot_and_reissue_evidence(source, limits, history_id, path, new_ids, max_document_bytes)`」すべてのアクティブな証拠役割に1つの新しいIDを提供します。結果には、代わった証拠バイトと有効な出力が含まれます。チェックポイントを復元すると、オリジナルの証拠を含む入力アーカイブが返されます。

<a id="candidate-ostfp-manifest-title-and-evidence"></a>
## 候補者 OSTFP マニフェスト タイトルと証拠

`replaceCandidatePackageTitleAndReissueEvidence(source, limits, title, newIds, maxDocumentBytes)` / `replace_candidate_package_title_and_reissue_evidence(source, limits, title, new_ids, max_document_bytes)` OSTFP候補のマニフェストタイトルを変更する。すべての組み込まれた証拠の役割に1つの新しいユニークなIDを提供します。ドキュメントビートの制限は、再発行された証拠メンバーごとに適用されます。

結果には、オリジナルおよび有効な出力ファイルが含まれています。各 `reissued` 入力には、役割、メンバーパス、古いおよび新しいID、新しいバイトアイデンティティ、およびオリジナルの証拠バイトが含まれます。スコアとその他のメンバーは、正確なバイトを保持します。未変更のタイトルまたは不完全なIDマップが拒否されます。返還されたものを保存 `output` バイトは編集を続ける。

<a id="byte-and-identity-apis"></a>
## ビートとアイデンティティ APIs

| TypeScript | Python | 意味 |
|---|---|---|
| `SDK_VERSION` | `SDK_VERSION` | `0.1.0`」Python は配布版を表示する。 `__version__ = "0.1.0"`. |
| `ByteSequence.capture(source, maxByteLength)` | `ByteSequence.capture(source, max_byte_length)` | オリジナルコンテンツを変えられないまま保管し、明確なバイト制限を適用した後。 |
| `sequence.byteLength` | `sequence.byte_length` | テキストの長さやオーディオフレームの数に関係なく、完全なバイト数。 |
| `sequence.copyBytes()` | `sequence.copy_bytes()` | TypeScript は新鮮な変換可能なバイト順序を返します; Python は変換不可能な順序を返します。 `bytes`」また、保存されたコンテンツへの変動可能なアクセスも提供しません。 |
| `sequence.copyRange(offset, length, maxResultBytes)` | `sequence.copy_range(offset, length, max_result_bytes)` | 地元限定バイトコピー、インターバル `[offset, offset + length)`. |
| `await sequence.identify()` | `sequence.identify()` | SHA-256 と保存されたスナップショットの正確な完全なバイト数。 |
| `await identifyBytes(source, maxByteLength)` | `identify_bytes(source, max_byte_length)` | 入力を捕まえ、それからそれを識別する。 |

TypeScript 入力はローカル・リアムです。 `Uint8Array` 通常の視点によるサポート `ArrayBuffer`ビートの割引と長さを含む。ノードバッファーは、通常のローカルストレージによってサポートされる場合、これらの条件を満たします。共有または外国領域の保管は、意図的にこの初期範囲を超えています。オリジナルのコンテンツは、返却された消化が待つ前に同期的に捕獲されます。

Python は正確に認めます。 `bytes` そして、 `bytearray`文書を暗号化したり、任意のバッファー輸出業者を受け入れることはありません。 `bytes` 内容は内部で再利用される可能性があるので、それは変わらない。バイトレイは変換不可能なバイトに変換されます。呼び出しは、キャプチャ中に同期の変更を防ぐ; この API は、共有メモリ同期の原始性を提供しません。

数値は全体でなければならない。 `0..9007199254740991`」Python booleans は、実際の数値セキュアインテガーのための JavaScript の要件と一致する計算として拒否されます。要請された捕獲制限は、コピーする前にチェックされます。完全なソース以外の範囲は拒否され、Python/JavaScriptのスリッキング行動は静かにそれに触れるべきではありません。最終的にゼロの長さの範囲が許可されます。範囲出力制限は、すでに保存されている完全なスナップショットではなく、返品されたコピーを制限します。

これらのルーチンは完全なバイトコピーを割り当て、オペレーティングシステムの割り当ての失敗は可能である。これらはストリーミング読者、パッケージ解析器、または無制限のリソースの保証ではありません。JavaScript Web Crypto と Python hashlib はハッシュを実施します; 暗号原始的なものはここで再実装されません。

<a id="identity-value"></a>
## アイデンティティ価値

TypeScript の結果は、凍結されたオブジェクトです。

```json
{
  "sha256": "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad",
  "byteLength": 3
}
```

この例では、正確なバイトを特定します。 `61 62 63` ヘクサデシマルでこれはSTFプロジェクトではありません。

Pythonが凍結したものを取り戻す `ArtifactIdentity(sha256, byte_length)` データ対象 `identity.as_dict()` 新しい単純辞書を返す `byteLength` TypeScript の結果と交換する。メディアタイプ、ロケーター、所有権、権威、フォーマット有効性、またはオーディオ編集性は、消化から引き出されません。

JSON ホワイトスペース、オーダーおよびエクスポートはオリジナルのバイトの一部となります。同等のJSON値は異なるアイデンティティを持つことができます。将来の高レベルのAPIは、セマンティック平等と明示的に指定されたカノニック表現から別々にオリジナルのバイトアイデンティティを保持しなければなりません。

<a id="core-and-ostfp-inspection"></a>
## コアとOSTFP検査

| TypeScript | Python | 適用範囲 |
|---|---|---|
| `replaceOstfpScoreTitle(source, expected, title, limits)` | `replace_ostfp_score_title(source, expected, title, limits)` | スコアのタイトルとマニフェストスコアの消化を置き換え、宣言された地元の資産バイトと強制的な説明を保存します。外部資産や不透明なマニフェストメタデータなしのパッケージをサポートし、サポートされているプロデュース 0.7、エクスプレッション 1.0、ポータブル DSP 1.0 同伴をサポートしています。彼らのスコアピン、宣言された表現とDSP生産ピン、およびマニフェストドキュメントの消化を更新します。プロデュースオーディオモデルデータ、ホスト拡張子、エクスプレッションレポート、DSPレンダーの代替品および曖昧な拡張子は、レビューが必要です。ZIP32またはオリジナルのバイトが変更されていないタイトルで保存されていることを返します。TypeScript はアシンクロンです。 |
| `replaceOstfpScoreSubtitle(source, expected, subtitle, limits)` | `replace_ostfp_score_subtitle(source, expected, subtitle, limits)` | OSTFP で既存の Score サブタイトルを、タイトル作家と同じ同伴および生産制限の下に置き換える。オリジナルのパッケージのアイデンティティを必要とし、地元の資産や結合を保存します。TypeScript はアシンクロンです。 |
| `previewOstfpScoreSubtitleEdit(source, subtitle, limits)` | `preview_ostfp_score_subtitle_edit(source, subtitle, limits)` | 同じ影響を受けた消化指標、レビューパス、およびパッケージタイトルプレビューと同様に保存されたZIP32出力評価でスコアサブタイトルプレビューを返します。既存のサブタイトルが必要です。TypeScript はアシンクロンです。 |
| `replaceMinimalOstfpScoreTitle(source, expected, title, limits)` | `replace_minimal_ostfp_score_title(source, expected, title, limits)` | 3 メンバーの OSTFP で ZIP32 に保存され、文書、資産、結合、または曖昧なマニフェストデータはありません。パッケージのアイデンティティは一致する必要があります。スコアタイトルトークンを置き換え、マニフェストスコアの消化をします。変更されていないタイトルがオリジナルのバイトを返します。TypeScript はアシンクロンです。 |
| `previewOstfpScoreTitleEdit(source, title, limits)` | `preview_ostfp_score_title_edit(source, title, limits)` | パッケージのアイデンティティ、スコアプレビュー、影響を受けた消化指標、およびレビューを必要とするルートを返します。No-op 予報には、空の影響とレビューリストがあります。それぞれの影響には、検査が不必要である場合、結果的なターゲット消化(Sha256 / resulting_sha256)が含まれます。そうでなければ、属性はTypeScriptとNoneで欠けています。レビューパスがない編集の場合、プレビューは保存された ZIP32 バイトの長さを報告し、ZIP32 を超えるか設定された出力制限(ストレード Zip32ByteLength / stored Zip32ExceedsLimits、 stored_zip32_byte_length / stored_zip32_exceeds_limits)を表示します。ZIP分割とCRC計算は、書き込み時にのみ発生します。TypeScript はアシンクロンです。 |
| `previewCoreTitleEdit(source, title, limit)` | `preview_core_title_edit(source, title, limit)` | オリジナルと結果のバイトアイデンティティ、以前と提案されたタイトルを返し、JSON Pointersを変更します。No-op 予測は、平等なアイデンティティと空っぽの指標リストを返します。TypeScript はアシンクロンです。 |
| `replaceCoreTitle(source, expected, title, limit)` | `replace_core_title(source, expected, title, limit)` | 新しいスタンダードコア 5.4.0 ビットを返し、単なるバイトを置き換える `/song/title` 価値のトークン `expected` オリジナルのSHA-256とバイトの長さです。対立増加 `SDK.STALE_ARTIFACT`」TypeScript の呼び出しは無同期です。 |
| `replaceCoreSubtitle(source, expected, subtitle, maxByteLength)` | `replace_core_subtitle(source, expected, subtitle, max_byte_length)` | 単体 Core 5.4.0 の /song/subtitle にある文字列を置き換えます。原本の識別情報が必要です。字幕フィールドが存在しない場合は未対応です。TypeScript 版は非同期です。 |
| `addCoreSubtitle(source, expected, subtitle, maxByteLength)` | `add_core_subtitle(source, expected, subtitle, max_byte_length)` | タイトルトークンの後に欠席のサブタイトルを入力します。オリジナルのアイデンティティが必要です。既存のサブタイトルがエラーを引き起こします。 |
| `removeCoreSubtitle(source, expected, maxByteLength)` | `remove_core_subtitle(source, expected, max_byte_length)` | 既存のシートサブタイトルと隣接するコマを削除します。オリジナルのアイデンティティが必要です。欠席のサブタイトルはサポートされていません。 |
| `previewCoreSubtitleAddition(source, subtitle, maxByteLength)` | `preview_core_subtitle_addition(source, subtitle, max_byte_length)` | 欠けているサブタイトルを追加する予定。以前の値のゼロ/ノーを報告します。 |
| `previewCoreSubtitleRemoval(source, maxByteLength)` | `preview_core_subtitle_removal(source, max_byte_length)` | 既存のサブタイトルを削除する予定です。結果値のゼロ/ノーを報告します。 |
| `addOstfpScoreSubtitle(source, expected, subtitle, limits)` | `add_ostfp_score_subtitle(source, expected, subtitle, limits)` | 欠けているスコアサブタイトルと更新プログラムを追加し、STFPの消化リンクをサポートしています。 |
| `removeOstfpScoreSubtitle(source, expected, limits)` | `remove_ostfp_score_subtitle(source, expected, limits)` | 既存のスコアサブタイトルと更新プログラムを削除し、OSTFPの消化結合をサポートします。 |
| `previewOstfpScoreSubtitleAddition(source, subtitle, limits)` | `preview_ostfp_score_subtitle_addition(source, subtitle, limits)` | 欠けているスコアサブタイトルを入力するパッケージの影響を報告し、影響を受けた消化器、レビューコース、ZIP32出力サイズおよび利用可能な場合の制限を含む。 |
| `previewOstfpScoreSubtitleRemoval(source, limits)` | `preview_ostfp_score_subtitle_removal(source, limits)` | 既存の Score サブタイトルを削除するために同じパッケージの影響を報告します。結果のサブタイトルは null / none です。 |
| `previewCoreSubtitleEdit(source, subtitle, maxByteLength)` | `preview_core_subtitle_edit(source, subtitle, max_byte_length)` | 以前と提案された値、オリジナルと結果のアイデンティティ、価値が異なるときに変更された指標を返します。代替ルールを著者と共有する。TypeScript はアシンクロンです。 |
| `inspectCore(source, maxByteLength)` | `inspect_core(source, max_byte_length)` | スタンダロン OSTF コア 5.4.0帰還 `format`, `version`, `title`, `ppq` そして、 `original`. |
| `inspectOstfpPrefix(source, maxByteLength)` | `inspect_ostfp_prefix(source, max_byte_length)` | 最初の2つのZIPの地元記録を名称によって認識し、保存されたミモタイプをチェックします。帰還 `scope: "local-header-prefix"` そして、 `original`. |

両方のAPIsは、変えられない検査記録を返します。 `original` Aは `ByteSequence` を受け取った入力全体に適用します。Core検査では厳密なUTF-8、JSON構文、デコード後のキー重複、ルートで許されるフィールド、タイトルの型、PPQ、必須の配列型を確かめます。その他のフィールドと拡張内容は原本のバイト列に保持し、解析した可変オブジェクトは公開しません。JSONの入れ子は64コンテナ、数値トークンは128文字までです。オーバーフロー、ゼロ以外の値のアンダーフロー、安全整数の上限を超える値、整数への丸めは拒否します。詳細なスキーマ、楽曲の意味や資源参照は別途検査します。

ZIP プレフィックス検査はオフセットゼロから始まり、その長さが地元のヘッダーにある保存されたミミタイプをサポートします。明示的な負担、中央ディレクトリ、CRC、メンバーパス、拡張制限および資源結合は、この入力ポイントの範囲外です。この結果は、マニフェスト版または完全性の主張を持ちません。

| コード | 意味 |
|---|---|
| `SDK.INVALID_JSON` | 無効なUTF-8、JSON合成または主導ボム。 |
| `SDK.DUPLICATE_KEY` | JSON オブジェクトは、デコードされたメンバー名を繰り返します。 |
| `SDK.NUMBER_RANGE` | 数値範囲または完全精度チェックが失敗した。 |
| `SDK.INVALID_STRUCTURE` | チェックされたコアフィールドが欠け、根に明らかにされていないか、間違って書かれたか、ランキングされているか。 |
| `SDK.UNSUPPORTED_FORMAT` | 異なるコアファミリー/バージョンまたはサポートされていないミミタイプの旗。 |
| `SDK.INVALID_PACKAGE_HEADER` | チェックされたSTFPのプレフィックスが歪んだり、折りたたみされたりします。 |

[開発者マニュアル](DEVELOPER_GUIDE.ja.md)

<a id="manifest-and-member-inspection-scoped-validation-and-projection"></a>
## マニフェストとメンバー検査、発見認証およびプロジェクション

| TypeScript | Python | 結果 |
|---|---|---|
| `await inspectOstfp(source, limits)` | `inspect_ostfp(source, limits)` | 適用範囲 `manifest-member-bindings` Manifest 1.4.0 と Active Core 5.4.0 を搭載。 |
| `inspection.inspectPreparedSessionRoute()` | `inspection.inspect_prepared_session_route()` | 確認された準備されたスナップショットのプランID、Visit ID、ゼロベースのアンカーインデックス、および最終スコアルートを返します。パッケージがサポートされていない場合にゼロまたはノーで返信します。 |
| `inspection.readMember(path)` | `inspection.read_member(path)` | 確認されたファイルメンバーの不変な正確なバイト、 `mimetype` あるいは `manifest.json`. |
| `inspection.resolveResource(documentPath, resourceKind, resourceId)` | `inspection.resolve_resource(document_path, resource_kind, resource_id)` | 正確な現地の資産バイトは、明確な結びつきのために。失われたメンバーまたは強制的な上昇 `SDK.UNRESOLVED_RESOURCE`. |

たとえば、定められたコレクションを決定する。 `dsp.json` トップと共に `("dsp.json", "dspResource", "coefficients")`」すべての3つの価値観は、マニフェストの結びつきを選択します。資産のメンバーが直接ZIPパスを使用し、トップルが結びつかないときに成功する可能性があります。SHA-256 が関数申告と異なるメンバーに対する強制点がある場合、候補者パッケージ検査はそれを拒否する。 `SDK.INVALID_MANIFEST`.
| `validateCandidateAudioTakeGroups(source, limits, maxChecks?)` | `validate_candidate_audio_take_groups(source, limits, max_checks=100000)` | Audio Take Group の選択と Crop Audit は、Core 6.0.0 で OSTFP 2.0.0 の候補者に実行されます。固定読者と同じ診断形状と限界を使用します。 |
| `validateOstfpAudioTakeGroups(source, limits, maxChecks?)` | `validate_ostfp_audio_take_groups(source, limits, max_checks=100000)` | 適用範囲 `ostfp-audio-take-group-selection`」レポート 生産ドキュメントパス、JSON Pointer、診断コードおよび主体ID、別々の生産存在の旗を持つ。オプション作業は、デフォルトを100,000まで制限します。認証者はまた、最初の移行、出力過剰、またはオーディオコンピュータによるフェード失敗、または不適切な地図メタデータが検査を妨げる場合の前提診断を報告します。管理地域ごとに最初のファードまたはフレームメタデータ発行は、その影響を受けたフィールド、または宣言された資産フレームコントを指します。共有資産フィールド診断は、デドプリクションされています。生産地域またはその得点Dbフィールドを指し、cropCheck(Python:crop_check)を運ぶ。段階の違いは、フレクションフレーム回転を反映する可能性があります。保存された上回りは、複数のカップル、未解決の最終訪問またはコンプス、不適切なソースセレクター、および不介入のランキングを報告します。保存されたライブポリシー、歴史、セクションアンカー、親取る、インターバルを取る、コンピュータマップと実質化された出力診断は同じ作業制限を使用します。構造パッケージのエラーと作業制限のエラーは、SDKのエラーに残ります。 |
| `validateCoreTakeGroups(source, byteLimit, maxChecks)` | `validate_core_take_groups(source, byte_limit, max_checks)` | 適用範囲 `core-take-group-identities`」グループID、オーナーのトラック参照、ローカルコンパ ID、保存されたアクティブ選択、ライブポリシー、選択史、セクションアンカー、親の取る、インターバル所有権とコンパマパーティション、ソース選択、および物質化された出力存在、所有権と保存された旗、ノートリンク、適切な出力ゲートは明確な沈黙を交差し、保存された最終訪問上線、およびClip Choice選択と所有権紛争。クロスグループクリップのメンバーシップは未解決の解釈として報告され、ステールまたは未確認の参照が保存されます。範囲および複数の依存性の参照は、すべてのClip Choiceの状態にチェックされます。現在のオブジェクト依存症は、資源、音声スロット、ドラムキット、クレジット、貢献者、フレーズライブラリ、生成、起源および集合相互作用を含むすべてのCore 5.4 refタイプの保存されたタイプおよびIDによって解決されます。構造的およびリソース制限の欠陥は、SDKのエラーを引き起こします。 |
| `validateCoreSongReferences(source, limit)` | `validate_core_song_references(source, limit)` | 適用範囲 `core-song-references`」主な/注文したメロディートラックID、主なリリック文書、ターゲットIDのユニークさ、主なメンバーシップをチェックします。 |
| `validateCoreVocalReferences(source, limit)` | `validate_core_vocal_references(source, limit)` | 適用範囲 `core-vocal-references`。Core 5.4.0、6.0.0-draft.1、候補6.0.0にあるローカルのLyrics文書・Voice、Voiceの所属、VocalPerformanceの参照を、Special Tracksの有無にかかわらず確認します。文書とVoiceのIDを宣言順に返し、原本バイト列を保持します。候補のCore・OSTFPリーダーはSpecial Tracksプロファイルがなくても未解決の歌唱参照を拒否します。 |
| `validateCoreSpecialTrackReferences(source, limit)` | `validate_core_special_track_references(source, limit)` | 適用範囲 `core-special-track-references`」5.4 コアで地元の文字、音声およびコアの参照、音声所有権および音声パフォーマンスのターゲットをチェックします。インデックスされたコア宣言、ノートや訪問を含む特別トラックIDをチェックします。正確なコアバイトを保持します。 |

ステージ OSTFP 認証および独立したコア CLI レポート 特別トラック 失敗 `special-tracks` グループチェックの後。ベースライン 5.4.0 では、スペシャル トラックなしのスコアにおける危険なコア 音声参照が報告されます。 `core-vocal-references`」成功した認証は、交代に続きます。失敗した OSTFP レポートは、正確な入力アーカイブと検証されたプロジェクトを保存します。

ID 衝突メッセージは、JSON Pointer のコア宣言を識別します。チェックされた声明には、フレーズテンプレートとインスタンス、プレゼンテーションの役割、クリップ選択のグループや候補者が含まれます。テンプレートローカルノートや参照は、コア広範囲の声明を入力しません。
| `projectOstfpToScore(inspection)` | `project_ostfp_to_score(inspection)` | 正確な出力スコア、別々のオリジナルのパッケージ、無視されたファイルメンバーパス、未解決の外部資産IDを含む明確なスコアのみのプロジェクション。 |

必須 `OstfpLimits` フィールドは `maxArchiveBytes`, `maxMembers`, `maxExpandedBytes` (Python は Snake_case を使用しています。メンバー数には、ディレクトリ、ミメタイプ、マニフェストが含まれています。拡張制限は、すべてのメンバーの宣言されたサイズを合計し、それぞれのインフレされたメンバーは、その宣言された長さを正確に生成しなければなりません。これらの予算は、呼び出し者がバイトバッファーを供給した後に適用されます。TypeScript には Web Crypto と コンプレッシャーされたメンバーのための原料デフライト デコーダーをホストする必要があります。

結果は、 unbound リソースの声明を unbound リソース(Python: unbound_resources)としてリストします。それぞれの変換可能な入力は、ドキュメントパス、リソースタイプ、リソースIDを指定します。これらのエントリーには、明確な包装関連性はありません。彼らの住民は決して捕らえられず、彼らの欠席だけでは、いかなる操作も彼らを必要としているかどうかを確立することはできません。読者はまた、各ドキュメント内のユニークさ、URIの存在、家族特定のタイプまたは目的、必要なバイトメタデータ、および失われたターゲット、複製、サイクルのための再生可能なリソース依存グラフをチェックします。

結果はまた、選択されたExpression と Portable DSP の参照サイトのリソースUses (Python: resource_uses) を報告します。エントリーは、ソースドキュメントとJSON Pointer、ターゲットドキュメント(またはゼロ)、リソースタイプ/ID、および状態を示す:制限、無制限、未確認、誤った種類、欠けている生産または欠けている生産ピン。これらは参照観察です。明らかに矛盾する生産ピンを持つ入力は、まだ検査が失敗しています。結びつきとは、ターゲットが明確に確認されたマニフェストの結びつきを持っていることを意味します。DSP 参照には、dspGraphId と metadataIssues (Python: dsp_graph_id と metadata_issues) が含まれます。dspGraphIds / dsp_graph_ids で明示的に選択された ID によってフィルタリングして、グラフの直接リソースの必要性を検証し、リソース参照がないグラフを含む。表現リフとレンダー代替リフはゼログラフIDを持っています。メタデータ出力コードは、コエフェシント・ビット・長さ、サンプル・レート、オーディオ・チャンネル、ソース・フレーム・範囲およびサンプル・ロップ・範囲です。これらは、バイトが無制限である場合でも、ターゲット宣言に合致することに対して、サポートされた利用サイトでの声明を比較します。同等のコンテンツ、デコードメディア、グラフの選択、過渡閉鎖、または処理準備を証明しない。作成されたすべてのグラフは、非アクティブなグラフを含むスキャンされます。

結果には、ポータブルデバイス依存症(Python: portable_device_dependencies)が含まれています。各項目には、デバイスID、グラフID、著作権が有効/バイパスの旗、状態、グラフリソースの使用、出力先駆者ノードIDが含まれています。マッピングとは、グラフ、役割、生産ピン、結末点のトラックが合意することを意味します。障害のあるデバイスは処理依存症を報告しません。過剰に有効なデバイスは、すべての記録されたグラフリソースの使用を保持します。欠けているグラフ、役割の不一致、欠けている生産ピン、無効な接続、即時サイクルは別々に報告されています。インスペクションは、入力とノードの信号の種類と幅、名称と要求されたポート、エンドポイントのユニーク性、単一オーディオ出力、および入力端を明確に有効な遅延ノードに切断した後のアシクラシティをチェックします。このチェックには、出力から切り離されたノードが含まれています。前任者リストは決して選択されたグラフのリソース使用を送信しません。実行スケジュールや一時自動化は生成されません。マップされたグラフはルーティングレポートを持っています。チャンネルデバイスと効果/有用性スロット幅を通じてユニークな所有権をチェックします。それは、正確なターゲットPortIdによって各著作サイドチェーンを報告し、利用できない端点、複数のターゲット、同じチャンネルまたはマスターソース、非効果のターゲット、およびルーティング結果で不適切に宣言された幅を否定します。有効な有効な接続が欠けている必要なグラフサイドチェーンポートは、欠けているRequiredSidechainPortIds(Python: missing_required_sidechain_port_ids)に表示されます。オプションの無接続サイドチェーンは表示されません。ルーティングは声明のみを検証し、ムート、タップ信号、ルーティングサイクル、自動化を評価しない。

現在の生産文書が存在する場合、生産ルーティング(Python: production_routing)は、宣言されたチャンネル依存グラフを報告します。エッジは通常の出力、送信、サイドチェーンを区別し、それぞれの端点と著作権が有効な旗を含む。問題は、生産に関連するJSONポインターとコードを持ちます。グラフには障害のある送信やサイドチェーンが含まれています 基礎トポロジーが書かれているため。解決された端の確認されたサイクルが先行する; サイクルが発見されていないが、ルーティング問題が存在する場合、サイクルステータスは未定です。地元のポート検証、タップ評価、遅延補償、チャンネル自動化評価、ライブプレイバックプランは実行されません。

プレビューレポートには、保存されたデフォルト選択のための直接プロダクションオーディオ地域の前提条件が記載され、プロダクションが欠席した場合はゼロです。通常の不変な地域と保存された Comp の物質化された出力は、トラックチャンネル所有権、オーディオソースタイプ、宣言されたソースフレーム範囲および明確なパッケージ結合のためにチェックされます。異常な地域、候補者と非アクティブなコンポーネントの出力は、この限られた視点のために必要とされていないように保存され、報告されます。選挙紛争や欠席の声明が報告されている。これを読んで、ポータブルDeviceDependencies を選択した DSP リソースに加えて。訪問/ライブオーバーレイヤー、チャンネルおよび地域自動化、効果的なルーティング、解コードバイト、およびすべての過渡性プレイバック依存症は、レポート外に残ります。

生産が存在するとき、ストレージRenderers(Python: stored_renderers)の報告は、プラグイン州資産と保存されたレンダー協会を宣言しました。原住民の状態は、プラグインの説明と資産の目的と明確な包装内結合をチェックします. 必要BySavedSelectionは、有効な原住民のデバイスの宣言された状態、有効な欠落したデバイスを含む有効な原住民の状態に適用されます. 携帯的に選択されたデバイスの保存された原住民の状態は、そのDSP依存症から別々に報告されます。プラグインは充電されません。保存された選択肢は、生産ピン、デバイス/グラフ/ソースチャンネルの参照、セキュアカバーコード、オーディオソースリンクおよび地域ソースIDをチェックします。代替レコードは、再生を可能にしたり、抑制したり、置き換えたりすることはありませんし、レポートはタイミングカバー、音響等式、または実際のレンダーの利用可能性を証明しません。

inspectAudioVisit(planId、visitId、maxChecks) (Python: inspect_audio_visit) は、正確に注文した1つを検証します。それは、Take Group ID、選択した Comp IDまたはnull、および選択源(保存または訪問)、および資格のある通常の地域および選択された物質化出力のためのソース Tick スライドを交差して返します。各スライスはその地域、ソース資産、ゼロベースのソースセグメントインデックス、半オープンソースのTickインターバルを指定します。呼び出しは、グループ/セグメントと地域/セグメントの交差点とスピード統合ステップを maxChecks で制限します。通話は、保存された旗とオリジナルのパッケージを変更されないままにします。それは、不一致に保存された地域の選択、未解決または過剰なソースセグメント、および要求された訪問に対する曖昧かつ不透明な過剰を拒否する。フリーライブポリシー、コアトラック実現、生産自動化、フレーム/ファード変換、またはDSPは適用されません。

inspectLiveAudioComp(groupId、オプション) (Python: inspect_live_audio_comp(group_id、 **オプション))は、持続状態なしで1つの自由打ち上げを解決します。サポートされたモードは固定、手動、サイクル、ランダム、重量です。デフォルトまたは欠けているライブセレクションが固定されています。マニュアル Comp ID (または null/None for silence)、ゼロベースのリリースインデックス、または通話者が提供する統一ユニットDraw in [0.1] を指定します。欠けているリリースインデックス/ダウンロードまたは不利用手順 Comp は、落下の理由で保存された選択を返します。障害のある著名な候補者、不適切な通話者の値と不一致に保存された地域選択の診断を高める。返品された物質化された地域IDは、それらを許可または開始しません。API は、ランダムな引き出しを作成したり、最終的な Visit オプションを変更したりしません。

有限Visitの結果には、元の範囲、0を起点とするVisit相対範囲、visit-entry・continuous・hard-cutの進入マーカーを持つ区間も含まれます。continuousは同じVisit内で元の位置が隣接していることを示します。各リージョン断片にはVisit相対範囲と元のリージョン内のオフセット・長さが入り、設定済みフェードの入力座標を保ちます。fit時のphaseは、デコード後の正確なフレーム位置を共通分母と開始・終了の分子の文字列で示します。native時はリージョン開始位置から元のスコアのテンポを積分し、Visitが飛ばした時間も含めます。ProductionのaudioSourceのレートと有効なテンポマップがあれば、両座標の既約分数と窓の枯渇状態を返します。nativeのphaseとCompの切り出し検査は元Coreの正確な10進BPM表記を使い、中間の既約分子と分母は4096ビットまでです。メタデータ・初期テンポの欠落、不正または未整列のテンポマップ、精度上限は別々のphase状態です。枯渇は宣言上のリージョン範囲と照合し、デコードや断片の切り詰めはせず、エンベロープゲイン、実サンプルの丸め、伸縮、音声出力も行いません。

inspectProductionAutomation(sourceTick) (Python: inspect_production_automation(source_tick)) は、各著作の生産ラインを1つのオリジナルのスコアティックで評価します。結果ラインは、静的、ポイント、線形、持つ、未解決のベースラインまたは外部地域の状態で、ラインと正確なターゲットを特定します。最初のポイントの前に、タイピングされた静的属性が利用可能なときに使用され、不透明なデバイスパラメーター値はゼロ/未解決となります。地域線は、半開生活の外で無活性です。マネジメント・トレイ/コンプ地域はターゲットにならない。歪んだ線、曖昧なターゲット、ドメイン外の値、複数のポイント/ターゲットが診断を引き起こす。明確なデバイスポイントは、プラグインパラメーターの可用性がホストに残されている標準化された宣言です。リクエストは、Ticksの間でステータスを持ち込んでおり、イベントを発行したり、地域を変更したりしない。

inspectPlaybackAt(sourceTick) (Python: inspect_playback_at) は、保存された Comp セレクションに保存された Source-Tick 自動化を置き換えずに保存された旗を変更します。著作生涯には、Tick、その有効なRegionと持つチャンネルのムートフラッグが含まれ、適切な非ムート地域のための直接オーディオソースチェックが含まれています。チャンネルムートは別々に報告されているので、サイドチェーンはまだソースを消費する可能性があります。それはまた、効果的なデバイスが有効/バイパースの旗と再評価されたポータブルDSPと宣言された先住民の前提条件を返します。許可されたバイパスデバイスは、その前提条件を維持します。ルーティングサブレポートは、指定された許可国旗とラベルを保有し、それぞれの解決された端が、障害のある、変形された、または未解決の求められたチックに通過します。それは、有効な自動化とソースムートを聴く端に送信することを適用し、サイドチェーンに追跡とターゲットデバイスの有効性を適用します。ポータブルサイドチェーンゲートには、地図化されたスロットとポートが必要です; 国内のポートの利用可能性は解決されていません。サイドチェーンはマスターPathChannelIdsに貢献することはありません、それは地元の門の後で可能なマスターパスをリストし、無効またはサイクル宣言のためにゼロです。ルーティングレポートには、宣言されたルーティングが利用可能である場合のソロサブレポートが含まれています。それは選択されたソースチャンネル、それらのサブセットは、ムートの後にマスターするための聴覚可能なパスと、地元で通過するサイドチェーンと選択されたアップストリームソースを含む。ソロバスアクセスは出力とミット前に送信を有効にします; サイドチェーンは決してソースを選択しません。報告書は、実際のタップ信号、Visit/live overrides、ソースフレームの枯<unk>、レンダーの利用可能性、出力の聴力を評価しません。

フェーダーがセンドに効くかは、センド経路の `tapPoint`（Pythonは `tap_point`）で確認できます。保存された `preFader` から値を取得し、無効なセンドでも読めます。通常の出力経路にはセンド分岐位置がありません。[MIDIのフリーズとセンドの例](../examples/sdk/track-freeze/README.md#follow-a-midi-freeze-through-two-sends)

inspectVisitPlayback(プランId、訪問Id、訪問Tick、maxChecks)(Python: inspect_visit_playback)は、生産再生検査と一つの最終的な訪問関連のTickを組み合わせます。求められたチックは訪問の内部でなければならず、その終了を除く。訪問結果には、セグメントマップ、グループ選択の交差点、および求められた位置に1タックスライドが含まれています。プレイバックの結果は、自動化およびローカルルーティングを含む、地図化されたオリジナルソースTickを使用します。明示的な Visit Comp オーバーラインは、このリクエストのための管理された出力の適用性のみを置き換えます。地域選択のラベルはまだ保存された分類を特定し、効果的なムートとソースの前提条件の状態は上昇を反映します。通常の地域のムートは自動化の対象となります。スコアトラック(Python: score_tracks)の記録レポート トラックの有効性、明確な訪問部分またはプランの落下実現、オプションの生産トラックチャンネルの結合、および知られているときにソロ/マスター・パス・フラッグ。障害のあるコアトラックは、生産オーディオ地域を変更しない。fixedEvents / fixed_events レポートには、アクティブな著作のノートゲートとMIDI 参照が含まれています。ゲートには、ソース攻撃/リリース、起動、切断、条件旗が含まれています。障害のあるクリップ/ノートおよび確率ゼロノートは除外され、確率は決してサンプルされません。ターゲット MIDI イベントは、アクティブ、条件、または非アクティブのターゲットゲートを特定します。固定コアトラックは、保存された選択または正確なプラン/ビジット上線から材料化されたコンピュータクリップを使用し、沈黙のための明示的なゼロを含みます。候補者クリップは排除され、保存された旗は保存されます。クエリは、メンバーの所有権、間隔、保存されたフラッグ、出力コンプスの存在をチェックします。それは、タック内の候補のクリップを超え、コンピ内の出力クリップを超え、同じトラックのグループを超え、グループを交差する管理されていないクリップをチェックします。接近半開口は許可されています。オプションセクションアンカーはユニークに解決し、Takeグループを交差しなければなりません。オプションの親は、同じグループで解決しなければならず、その先祖はアサイクルでなければなりません。検証された固定トラックの場合、保存されたすべてのコア・タック・グループの過剰列は、ユニークな最終計画/訪問カップルを指定し、グループの範囲を実際の選択されたソースセグメントと交差し、同じグループにコンパを指定するか、ゼロを指定する必要があります。求められたカップルだけが報告されたイベントに影響を与える。Core Visit インスペクションはまた、すべての Core Take Group をユニークなグループ ID、有効なオーナー トラックおよびグループローカルで保存されたアクティブ Comps または明示的な null のためにチェックします。プロデュースオーディオプレビューインベントは、Audio Visit またはライブ解像度の前に不適切なTake Groupチャンネルと未解決のアクティブ Comp IDを保存します。保存されたライブポリシーの候補者は、現在の現地コンプスを別々に参照し、モード特定の重量ルールを満たす必要があります。選択の歴史は、順序値を大幅に増加させる必要があり、削除された Comp ID を保持することができます。ライブポリシーも歴史も最終的な訪問選択を提供しない。Audio Visit インスペクションは、グループローカル Audio Comp ID を含む、すべての保存された Production Audio Take Group オーバーラインを確認します。別の Visit で過剰に表示されることは、求められたオーディオスライスに影響を及ぼさない。Audio Take Group Section Anchors は、ユニークに解決し、グループを交差する必要があります。親取は、サイクルなしで同じオーディオ取るグループ内で解決しなければなりません。1 オーディオタック内の地域の候補者間隔は、分離する必要があります。同じチャンネルでは、Audio Take Groupのラインは分離されなければならず、管理されていない地域は、変動された場合でも、そのラインの外に留まる必要があります。Audio Visit インスペクションは、非アクティブ Comps を含むすべての Production Audio Take Group のオーダーされた、完全な Audio Comp マップもチェックします。ソースセグメントは、いわゆるTakeのオーディオ地域と一致し、その間隔に合う必要があります。完全に沈黙したコンピュータは、生産量が空っぽで、移行はありません。移行ウィンドウは、異なるソース候補者の間の結合を厳密に含み、候補者と隣接する選択スペースの両方に適応し、分離する必要があります。単なる rendered 出力は、equalPower または customRendered 移行を可能にします。出力地域の場合、各上層は正確に1つの宣言された線形移行と一致しなければならず、出力と入力の下層は上層の長さと同じである。すべての宣言されたウィンドウには、適合するスーパーラップが必要です。コンピュータ候補者および出力地域は、レンドされた出力を含む、Takeグループに適合し、地域内で総フード期間を維持し、宣言されたオーディオソースフレームカウント内でポジティブなフレームウィンドウを選択する必要があります。これらのチェックはメタデータを使用します。Audio Visit cropChecks (Python: crop_checks) は、地域モードのコンピュータの出力に対して正確かつ異なる、または未解決のレポートを報告します。1つのソースの選択に含まれる移行フリー出力は、その候補者と比較されます:フィットは正確な段階と速度の比率を使用し、先住民は統合されたフレームポジションと枯<unk>の限界を使用します. 異なる報告は理想的な比較から違いを報告します. gainStatus (Python: gain_status) 別々に保存された候補者と出力の得点を比較します. idealFrameRange (Python: ideal_frame_range) は、TypeScript の名称フィールドと Python の注文されたカップルとして、計算可能なときに正確な数値と名称列として理想的なスタートと終わりを示しています。1 以外の名称は、分割端点を示す。 fadeStatus (Python: fade_status) は、候補者の完全なランプまたはフラットスペースが出力地域フィールドによって表される場合、正確または異なるレポートを報告します. 不代表的な意味では、収穫はオリジナルのランプの一部のみを含みます. 不解決した意味では、収穫は検査された単一候補、移行のない範囲の外にあります。レポートは、回転ルールを割り当てたり、 rendered output または audio decoding を証明したりしません。検査された各コアMIDIコンパマップは、欠陥や過剰な欠陥なしに、著作命令でそのグループをカバーする必要があります。それぞれのソースエリアは、いわゆるTake内の参照クリップに合致する必要があります。沈黙の地域には、源の参照はありません。オプションのノートリンクは、関連するグループおよび Comp の候補者および出力ノートに、ユニークなソース/出力カップルで解決しなければなりません。非ゼロ確率のノートゲートは、明示的な沈黙を交差する必要はありません。これらのチェックは既存のイベントパス予算を共有します。現在のClip Choice は、保存された Clip フラッグの下で有効である選択された候補者のクリップのみを認めます。ゼロはすべてのメンバーを排除します。グループ内の共有クリップは、選択した候補者をフォローします。非現在の選択、未解決のClip Choice依存症、または複数のグループメンバーシップによって影響を受けたトラックは、サポートされていないTrackIds(Python: unsupported_track_ids)で報告されます。Clip、Note、MIDI、Clip Choice、Core Take Groupのスキャンはイベントパス予算を共有し、オーディオパスから別々にします. midiEntryWarnings(Python: midi_entry_warnings)は、現在の継続的なソースの実行開始前に、適切なクリップで無ターゲットコントロール変更、プログラム変更およびピッチベンドを報告しています。それぞれの警告は、以前のイベントを特定し、入力タックと著作チャンネルを実行し、チャンネルが無視された場合にゼロを指定します。警告は、潜在的に未解決の外部MIDI状態を示しています. busId と busStatus (Python: bus_id と bus_status) は、論理的なバス参照とその宣言の状態を報告します: 解決され、未解明、欠けている、または曖昧です. effectiveChannel (Python: effective_channel) は、著作されたイベントチャンネルを使用し、単一チャンネルモードで無視されたチャンネルを相続し、イベントと単一チャンネルトラックが異なる場合、または利用可能なチャンネルがない場合、ゼロです。プログラムの変更とPitch Bendは、現在の継続的な実行の入り口に保存されています。各行には、イベントルーティング、CC番号が適用される場合、保存されたMIDI値、および効果的なオーダーキー(デフォルト1)が含まれます。同じ解決されたバスとチャンネルの繰り返しキーが結びついている。バスの解像度やチャンネルが欠けているのは、未解決のルートです。midiEntryState (Python: midi_entry_state) は、解決されたバス、チャンネル、パラメーターごとに最高の注文キーで値を報告します。各コントローラーは別々のパラメーターです。複数が同じパラメーターで最も高いキーを共有する場合、その状態は関連鍵であり、その値はゼロです。報告書は、サポートされたサブセットの入力イベントに限定されています。midiEntryState でプログラムの変更は、保存されたプログラム番号を指定します。別々の midiEntryPrograms (Python: midi_entry_programs) は、解決されたルート上のプログラムの変更をサポートする各エントリーと、同じルート上の CC 0 と CC 32 の最新エントリーを報告します。欠けているバイトはゼロです。同じキー銀行の書き込み、同じバイトの最新の書き込み、または関連するプログラムの変更は、曖昧な注文を生み出します。このような紛争のない欠席のバイトは、失われた銀行を生み出します。物理的な港のマッピング、状態の過剰、デバイスのイニシアチブ化およびMIDI転送は、リクエストの外に残ります。

Visit playback レポートの各トラックには、Role をプレイし、RoleSource をプレイする(Python: play_role and play_role_source)が含まれています。情報源は訪問部分、方向、トラック、またはゼロです。Role override validation は現在の Visit ソース インターバルを使用しています。この報告書は、既存のノートやMIDIイベントを無効にします。

結果が保たれる `original`, `score`スコアパス、ファイルメンバーパス、曖昧で必要な曖昧なドキュメントパス、未解決の外部資産ID。オリジナルのZIPスナップショットを使用して、未変更のアーカイブを保存します。オプションの不透明な文書とそのタイトルはオリジナルに残ります。必要不可欠な文書は別々に表面されているので、通話者はセマンティックを必要とする操作を中止することができます。外部資産は決して捕獲されない。外部 `warn` 記述は未解決として表面されている。 `fail` 描写者上昇 `SDK.UNRESOLVED_RESOURCE`.

ZIP サポートは、単ディスク ZIP32 と限定 ZIP64 をカバーし、ストレージおよび原料 Deflate、ASCII または明示的に標識された UTF-8 NFC メンバーの名前は、パーセント サインなし、オプション ディレクトリ エントリー、および未署名または署名のデータ デスクリプター。ZIP64 サポートには、固定端記録およびメンバーの追加フィールド 0x0001 が含まれています。CRCとサイズはディレクトリと一致する必要があります。他の追加フィールド、ZIP64拡張可能なデータセクター、非ASCII暗号化の遺産、ユニコードパス追加フィールド、暗号化されたエントリーおよびマルチディスクアーカイブは、この制限された読者以外に残ります。軽重のプレフィックスのみのAPIには、まだサイズの地元のミミタイプヘッダーが必要です。Unicode パスは、Unicode 15.0.0 レパートリーに限定されています。Python SDK はまた、Unicode 15 の組み合わせクラスの追加機能を提供することによって、Python 3.11 の Unicode 14 の標準化データベースをサポートします。衝突キーは、NFD パスの完全な既定の Unicode 15.0.0 ケースフィールドの NFC です。マニフェスト検索は正確に解読されたルートを使用し、地元の名前は中央ディレクトリバイトと一致する必要があります。不確実なルート、ヘッダーの不一致、CRCの不一致、欠席または追加ファイルメンバーは拒否されます。アクティブ・パートナーバージョンと利用可能なスコア/プロダクションピンと明確な資産関連がチェックされます。マニフェストリーダーは、閉鎖された根と描写オブジェクト、必要なフィールド、オプションフィールドタイプ、役割/バージョンおよびサポートされた組み合わせのローカルリンクをチェックします。それは、オブジェクト評価のメタデータと拡張子内で任意のメンバーを受け入れる。Generation Exchange 1.0/1.1、Efficient Exchange 1.0、Implementation Profile 1.0、Lite 1.0 では、宣言された追加の役割/バージョンと正確な付費差別カップルをチェックします。これらの支払い負担は、結果として無視されます。JSON スケジュールの一般的な認証は、古い組み合わせ、完全な同伴/補足スケジュール、音楽セマンティック、完全な依存性の閉鎖が開かれています。

`SDK.INVALID_MANIFEST` SHA-256を含む拒否された説明形態および契約チェック、長さ、ピンおよび強制不一致をカバーします。 `SDK.INVALID_PACKAGE_HEADER` また、中部/地元のZIP構造およびCRCの故障をカバーしています。 `SDK.UNSUPPORTED_FORMAT` この読者以外の有効または未確認の物理的なバージョンおよびバージョンをカバーします。

<a id="local-diagnostics"></a>
## 地元診断

`SdkError` 展示 `diagnostic.code` そして、 `diagnostic.message` は両言語版で使用できます。メッセージには上限を設けた引数の説明が入り、素材の中身は含みません。コードはSDK内の診断用です。OSTFの通信プロトコルとは別に定義しています。

| コード | 現在の意味 |
|---|---|
| `SDK.INVALID_ARGUMENT` | 無効な入力タイプ、無効/非輸送数、またはコピーできない入力ビュー。 |
| `SDK.RESOURCE_LIMIT` | 入力、出力、JSONの深さ、または数点の長さは検査制限を超える。 |
| `SDK.OUT_OF_BOUNDS` | 要求された間隔は、完全に保存された入力の外です。 |
| `SDK.UNSUPPORTED_BUFFER` | TypeScript ソースは、サポートされているローカル ArrayBuffer 範囲外のバックアップストレージを使用します。 |
| `SDK.CRYPTO_UNAVAILABLE` | 選択したホスト SHA-256 API は利用できず、または完了しません。 |

Pythonはサポートされていないバッファーエクスポートを拒否 `SDK.INVALID_ARGUMENT`それは決して一般的なメモリビジョンを認めず、その後共有メモリの原子性を保証することを主張します。これらの強制特性入力差は、認められた同一バイトのアイデンティティを変えるものではありません。

<a id="sdk-contract-coverage"></a>
## SDK 契約カバー

表は、TypeScriptとPythonで利用可能な観測可能な作業を説明します。活動グループは、 [SCOPE.json](../../../../sdk/SCOPE.json) 部分的なサポートを、まだ著作権または執行コースを必要とする作業から区別する。各APIのアーティファクトおよびバージョン制限が適用されます。

| 5.4 SDK 契約の概念的運用 | 利用可能なコースまたは残りの作業 |
|---|---|
| `openProject` | Core と OSTFP の読者は、オリジナルのバイトを保存し、宣言されたメンバー、サポートされた役割、および結びつきを検証します。サポートされたバージョンの組み合わせと認証の深さは入力点によって異なります。 |
| `describeCapabilities` | Lite、Expression、Portable DSP、およびReproduccibilityの6つの限定オファーを発表しています。他の作業には、別々の能力証明が必要です。 |
| `selectOffer` | 1 つのオファー内で正確に宣言された要件をチェックします。実行時間依存、プライベート辞書、世代オファー解像度はホスト責任を残しています。 |
| `makeInventory` | 著者は閉じた `full-project` あるいは `musical-snapshot` 5.4 OSTFP を固定した相応の記録。 |
| `readBlobRange` | Efficient Exchange 1.0.0 request/reply path を実施し、ホストが許可した無変なフルブロブを使用します。ホストはアクセスポリシーとストレージアダプターを提供します。 |
| `readFragment` | `resolveEfficientFragment` 地元の選択と明確な欠陥を、包装されたリストに返します。直接依存症は、結びついたコアリソースのために報告することができます。過渡閉鎖は不完全である。 |
| `makeProposal` | `makeEfficientProposal` 著者は固定 1.0.0 を提案し、2 つの閉じたスナップショットの実際のドキュメントのスコープをチェックします。送信者は、確認された2つの記録を別々に配達し、欠けている完全なブロブを転送します。 |
| `stageProposal` | `checkEfficientProposalResources` そして、 `EfficientTransactionStore.retain/refresh/accept` 地元の入力を再構築し、チェックし、欠けているバイトを報告し、ホスト決定を維持します。ホストは、ストレージ、容量および権威ポリシーを提供します。 |
| `queryTransaction` | トランザクションストアのリクエストは、正確なアイデンティティまたは消化によって状態を維持しました。欠席または不適合の記録は、 `SDK.STALE_ARTIFACT`」終了期限はターミナル状態として保存することができます。 |
| `commitProposal` | `EfficientCommitHost.commit` 現在の記録を比較し、保存された収入を再編します。ホストは当局を供給し、原子はそのプロジェクトのライブストレージに書きます。 |
| `discardProposal` | ホストは、キャンセルされた場合に正確に保存された取引を終了することができます。応用およびその他のターミナル結果が保存されます。ブロブの生涯はホストに属する。 |
| `expandLite` | 選択した Lite/Core バージョンの正確なタイミング/デフォルト/ID 拡張。 |
| `collapseToLite` | Lite サブセットを超えるデータに対する明確なプロジェクションおよび損失レポート。 |
| `interpretExpression` | スコア時計に1つのノートスピードマッピングを評価します。評価されたプロジェクトに結びついた実施報告書を返し、関与線と未解決の紛争を含む。 |
| `renderPortableDsp` | リセット状態から、グラフと同じレートのモノラルまたはステレオfloat64leフレームに、固定ゲイン、整数ディレイ、ハードクリップ、tanh、2次フィルター、インラインFIRを直列で適用します。 |
| `submitGeneration` | Fixed Generation Exchange 1.1 インスペクションを提出し、プロバイダーチェックポイントのAPIsは、仕事を認め、再生し、キャンセルし、候補者を公開します。ホストは、認証された輸送と発電機を提供します。 |
| `recordObservation` | 著者は、地元のリソースリンクを含む無条件の固定 1.0.0 請求のための本物の測定バイト保存および JSON 同等性の観察。 |

現行の6.0要件は、決議案と実施作業によって決定されます。相続された概念名は追跡性を提供し、単一のクラス階級を規定するものではなく、それぞれの言語がそれぞれの機能を同時に実施することを要求するものではありません。

<a id="future-verification-supplied-here"></a>
## 将来の検証はこちらから

2つの固定知的反応バイトベクターが結合によって共有されます。TypeScript テストソースは、さらに、視聴オフセット、変異隔離を傾いている消化器を通して、共有サポートの拒否をカバーしています。両方のテストソースは、呼び出しの変異、JSONの改正後の意味のあるバイット差、歪んだ制限、ゼロ長さの端線、リソースの回転、およびオフボンドコピーをカバーしています。

これらのテストファイル、例、マニュアル、または構築指示のコマンドは、このスタートを作成する際に実行されていません。彼らはスケジュールコンフォーマンス、パッケージ保全、エンド・トゥ・エンド・インタラペラティビリティ、オーディオ行動、または生産準備を確立しない。プロジェクトの進歩/証拠ファイルに実際の将来の結果を記録し、適用される開発作業が実行するときに記録します。

<a id="lite-expansion"></a>
## 少し拡大

`expandLite(value, maxEvents)` (TypeScript) と `expand_lite(value, max_events)` (Python) パルセッド JSON 論理値 Lite 1.0.0 を新鮮な Core 5.4.0 オブジェクトに認証し、拡張します。イベント制限は、セクション、発行されたコードイベント、ノートを数える。無効な価値観は道を報告する。バイト API を使用して、オリジナルの JSON 暗号化と数値文字をチェックします。

`expandLiteBytes(source, maxByteLength, maxEvents)` そして、 `expand_lite_bytes(source, max_byte_length, max_events)` 正確な小さなバイトを保存する `original` 拡張論理文書を返す。 `core`」複数のキーチェックを含む UTF-8 JSON リリーダーを再利用し、ペースとノートタイミングを含むラウンドトリップで十数値が変更される数値レクセムを拒否します。宣言されたLiteタイミングネットワークは別々にチェックされます。コアバイトが必要なときに別々の変換入力ポイントを使用します。

`convertLiteToCore(source, maxInputBytes, maxOutputBytes, maxEvents)` そして、 `convert_lite_to_core(source, max_input_bytes, max_output_bytes, max_events)` オリジナルと出力バイトの順序をSHA-256とバイトの長さで返します。TypeScript はアシンクロンです。出力 JSON プレリングは、結合の間で異なる可能性があります。アイデンティティは実際に返還されたバイトを記述します。レポートの位置を通過して、変換レポートを要求します。

`collapseToLite(value, maxEvents)` そして、 `collapse_to_lite(value, max_events)` 5.4.0 ロジック値を認めます。彼らは再拡張がすべてのJSONデータを再生する場合にのみ、カノニックLite 1.0.0を返します、IDやランキングオーダーを含む。アーティファクトアイデンティティのための独立したバイト変換入力ポイントまたはパッケージスコアのために下のOSTFP入力ポイントを使用します。

`convertCoreToLite(source, maxInputBytes, maxOutputBytes, maxEvents)` そして、 `convert_core_to_lite(source, max_input_bytes, max_output_bytes, max_events)` オリジナルのコアバイト、シリアル化されたLiteバイト、およびSHA-256およびバイト長さの両方のアイデンティティを返します。コア数は、デシマル値を変更せずにパルシングとシリアリズムを生き延びなければなりません。TypeScript はアシンクロンです。

厳格な崩壊が上昇 `LiteCollapseError` 構造的な拒否について。保存する `SDK.UNSUPPORTED_FORMAT` 展覧会 `pointer` (RFC 6901 ソースの位置、根の空白) と `reason` (外部サブセット、ソースメンバー、行方不明メンバー、順序長さ、または異なる値)既存のフィールドは、最初の問題を説明します。問題収集では、64件の発見を報告し、トルクされた結果は、追加の発見が検出されたことを示しています。早期変換の失敗は、完全な比較を防ぐことができます。JSON パーシング、候補者の認証およびリソース制限の失敗は既存の SDK エラーを維持します。

候補のスコアでは、まずそれを固定コアにプロジェクトし、その後、そのアーティファクトのURIを厳格なLiteコンバーターに提供します。プロジェクトされたスコアのサブタイトルは、 `unsupported-field` 発見 → `/song/subtitle` 拒否された報告書。ソースハッシュは、予想される5.4.0バイトを特定します。プロジェクションの結果は、編集された候補者を別々に保管します。 [ラウンドツアー](DEVELOPER_GUIDE.ja.md#lite-100から候補coreへ楽曲を渡す)

`convertOstfpToLite(source, limits, wrapperProjectId, maxOutputBytes, maxEvents)` そして、 `convert_ostfp_to_lite(source, limits, wrapper_project_id, max_output_bytes, max_events)` 厳密に、マニフェストとスコアのタイトルと一致する有効なスコアのみのOSTFPを崩壊させる。パス `null` タイプスクリプトまたは `None` Python では、プロジェクト ID が生き残る必要がある場合。コンバーターが報告 `identity-change` で、 `manifest.json`'s `/projectId`」合致IDを提供するのは、通話者がそれが配布可能なウラッパーメタデータであることを知っている場合にのみ。拒否者は、マニフェスト、スコア、または個々の同伴を特定する。 `documentPath` / `document_path`」ソースアイデンティティは、オリジナルのアーカイブをカバーしています。

すべての3つのLite byte変換器は、オプションレポートの位置を受け入れます。パス `{sourceUri, outputUri}` 最後のタイプスクリプトの論点として、または `locations=LiteConversionLocations(source_uri, output_uri)` Python で成功した結果は、 `report`OSTF-Lite-Conversion-Report 1.0.0の実施報告書。SDK は、実際のアイデンティティとともに URI 線を記録し、その場所にアクセスせずに記録します。バイトの崩壊入り点から構造的な拒否の場合、LiteCollapseErrorはソースのURIが提供されるときに拒否されたレポートを持ち込む。それは正確なソースを特定し、失われたエントリーに問題をマップし、出力アーティファクトを無視します。

OSTFP拒否の問題は、それぞれ文書の道を運ぶことができます。レポートは、マニフェストとスコアの両方の発見を同じアーカイブからリストし、最初のエピソードを記述する既存のトップレベルのエラーフィールドが含まれています。Lite 認証が失敗する候補者は、より具体的なソースの位置が利用できない場合、ソースの根に報告されます。2 メロディック・トラックのレポートを含むスコア `multiple-tracks` で、 `/tracks`」厳格な再拡張が文書、文句、単位または調整順の長さを変更すると、発見は使用します。 `lyrics-structure` あのアレースの指標。

厳格な崩壊の間、候補者チェックはペース、メーター、セクションランジ、コードポジションおよびラベル、ノートタイミング、ピッチおよびスピードのためのソース位置を提供します。欠けている値は、その含まれるオブジェクトに位置しています。

固定 OSTFP が スコア タイトルとは異なる マニフェスト タイトルを保管する場合、拒否されたレポートには、 `unsupported-field` のために `manifest.json` で、 `/title`」音楽の損失は、実際のスコアメンバーパスを使用します。書面部分記録 `notation-data` で、 `/notation`」MIDI コントロールイベント記録 `midi-expression` 彼らのために `midiEvents` アレイ報告書は、完全な入力アーカイブを特定し、出力アーティファクトを無視します。

`projectCoreToLite(source, maxInputBytes, maxOutputBytes, maxEvents, omitSongFields, locations)` そして、 `project_core_to_lite(source, max_input_bytes, max_output_bytes, max_events, omit_song_fields, locations)` 既存の歌のメタデータフィールド:サブタイトル、説明、または言語の明確な選択を受け入れる。歌レベルの言語アレイは、文書のリリック言語から分離されています。すべての無視されたフィールドは、必要な許可損失レポートに記録されます。残りのコア値は、厳格な回転比較を通過する必要があります。結果は元のソースバイトを保存します。

変換が拒否されたらLiteCollapseErrorのreportを読みます。sourceは、省略が許可された項目も含む元のCore全体を識別します。lossesの各位置は変換できなかった残りの内容を示し、出力は記録されません。省略指定の誤りやバイト数・イベント数の上限超過は、それぞれの診断で区別できます。

JavaScriptのエディターで書き出し中に別の曲を開いても、レポートには書き出し開始時の入出力URIが残ります。ホストがgetterでURIを返す場合も同じです。返ってきたコード進行がどの曲のものかは、レポートの元ファイルのSHA-256で確認できます。

[CoreからLiteへ](../../../guides/ja/score.md#lite-projection)

`projectOstfpToLite` · `project_ostfp_to_lite`

プロジェクトのバイト列、アーカイブの上限、破棄を許可するプロジェクトID、出力バイト数とイベント数の上限、省略するSong項目、入出力のURIを指定します。指定項目はスコアに存在する必要があります。成功時はレポートが元のアーカイブとLite出力を識別し、省いた項目ごとにスコアのメンバーパスとJSONポインターを返します。IDや曲名の不一致、追加の素材・バインディング・制作文書がある場合は変換を拒否します。

[rehearsal.ostfp](../../../../examples/sdk/lite-projection/rehearsal.ostfp)

書き出し操作を表示する前に、導入済みSDKの対応宣言を読みます。単体スコアを開いたときはCore用、プロジェクトを開いたときはOSTFP用の宣言を選びます。どちらも入力条件があります。実際のファイルを変換して、レポートを確認してからコード進行を共有できます。

| | `offer.id` | `module / action` |
| --- | --- | --- |
| `.ostf` | `core-song-metadata-to-lite` | `lite / convert` |
| `.ostfp` | `project-song-metadata-to-lite` | `lite / convert` |

<a id="core-to-lite-result"></a>

<a id="handle-a-core-to-lite-result"></a>
### CoreからLiteへの変換結果を扱う

`convertCoreToLiteResult(source, maxInputBytes, maxOutputBytes, maxEvents, locations, omitSongFields?)` そして、 `convert_core_to_lite_result(source, max_input_bytes, max_output_bytes, max_events, locations, *, omit_song_fields=None)` は単体CoreからLiteへの既存の変換処理を使います。既定は厳密な往復検査です。省略を許可するSong項目は空でない一覧で渡します。完全変換と部分変換にはLite候補と変換報告が付きます。拒否では拒否報告を返し、候補はありません。引数違反、不正な入力、上限超過は対応するSDKエラーになります。報告の位置情報は呼び出し側が成果物の識別に使います。 [JavaScript 例](../../../../examples/sdk/lite-projection/result.mjs) · [Python 例](../../../../examples/sdk/lite-projection/result.py)

両SDKは同じ内容のLiteデータを生成しますが、数値の表記は異なる場合があります。報告の出力ダイジェストは、そのSDKが返したバイト列と照合します。

<a id="ostfp-to-lite-result"></a>

<a id="handle-an-ostfp-to-lite-result"></a>
### OSTFPからLiteへの変換結果を扱う

`convertOstfpToLiteResult` そして、 `convert_ostfp_to_lite_result` は同じ結果契約をプロジェクトアーカイブに適用します。アーカイブのバイト列と上限、省略を許可するラッパーのプロジェクトID、出力バイトとイベントの上限、成果物の位置を指定します。ラッパーIDを指定しない厳密変換では、プロジェクトの識別を保持できるかを確認します。Song項目の省略を許可する場合はラッパーIDが必要です。拒否の項目にはメンバーパスとJSON Pointerが入ります。入力の識別情報は元アーカイブ全体を対象とします。 [JavaScript 例](../../../../examples/sdk/lite-projection/result.mjs) · [Python 例](../../../../examples/sdk/lite-projection/result.py)

<a id="conversion-worker"></a>
<a id="host-conversion-worker-v1--branch-preview"></a>
## ホストコンバージョンワーカーv1・ブランチプレビュー

Run `python -m ostf_sdk.conversion_worker` 1つの機能クエリまたは1つのプレビューと決定のためのプライベートバイナリパイプの上に。 利用条件 `exchange::call(std::istream&, std::ostream&, const std::string&, const Bytes&) -> Reply` バンドルしたC++20の例から、UTF-8メタデータと生のスコアバイトを交換します。 ホストは、同じ結果を採用する前に、トラックを選択し、損失を承認します。 [フレーム、オプション、エラーコード、制限、キャンセル](../examples/sdk/conversion-host/README.md#wire) · [クライアントのインストール](../examples/sdk/conversion-host/README.md#en) · [Cases](../../../../examples/sdk/conversion-host/cases.json). 既存の CLI 構文の変更はありません。 SDK バージョン文字列の独自にプローブプロトコルの可用性。 編集可能なボーカルスコアの使用のため [声-import-v1](../examples/sdk/conversion-host/README.md#voice-input) SVP 113、VSQX 4 または USTX 0.6 から コア 6.0.0 空のオプション. レビュー `report.notPreserved` 受付の前に。 ルートプロファイルを一致して、組み込みを選択 `voices-v1` 任意との輸出 `voiceIds` あるいは [部品選定](../examples/sdk/conversion-host/README.md#voice-parts) フォロー `parts` オプション `primaryTrackId`」利用 `report.lanes` 出力線をマップして、ソーストラックや音声をマップします。 DAWprojectが選ぶために [編集可能なアレンジ JSON](../../../../examples/sdk/conversion-host/arrangement.json) フォロー `arrangement@1` ↔ `dawproject@1.0`. インポートオプション `resolveNotes: true` メモループと共有ノートを拡張します。 のために [ミキサーとオーディオループ計画](../examples/sdk/conversion-host/README.md#mix-loop)、点検して下さい `report.mixer` リクエストとリクエスト `resolveAudioLoops: true` とのこと `normalizeAudio: true` 繰り返されるため `report.audioWindows` クリップごとのエントリ。 元のループは保持されます。 [resolveClipTiming](../examples/sdk/conversion-host/README.md#clip-timing) 共有音声参照を拡大し、再生の境界を計算します。 PlayStop と 2 番目のプレースメント。 編集可能なWarpsパススルーのオプションを省略します。 インスペクト `report.clipTiming` そして任意 `warp` 各正規化ソースウィンドウで。 DAWprojectの輸出使用のため [renderClips](../examples/sdk/conversion-host/README.md#clip-render) PCM24 WAV として利益、ループおよびフェードとトリムされたオーディオを埋め込む。 各クリップインデックスをソースWAV消化器に結合し、レビュー `report.renderedClips` 受付前に。 オプションを省略すると、通常のエクスポートが保存されます。 のために [ビートベースのレートワープ、フェーズ、ピッチ範囲、ピッチ保存](../examples/sdk/conversion-host/README.md#clip-warp) 輸出ルートを最初に調査して下さい。 選択した各編集には、 `warp` そして、 `pitchRanges`. 欠落したオプションのプロセッサーが返されます `unsupported` とのこと `STRETCH_REQUIRED`. 同じプロトコルがサポートする `musicxml@4.0` そして、 `mxl@4.0` ↔ `ostf@6.0.0`、印刷物だけ `score-pdf@1` 出力および [SMF 0/1 イベント交換](../examples/sdk/conversion-host/README.md#midi). 新しいワーカープロファイルのサポート [スコアレベル SMF](../examples/sdk/conversion-host/README.md#score-midi) 選択可能な重複の方針を使って、 [ChordProエクスポート](../examples/sdk/conversion-host/README.md#chordpro) そして、 [オーディオアセット変換](../examples/sdk/conversion-host/README.md#pcm) 任意DAWprojectの可聴周波normalizationを使って。 [OSTFPスコアのみ操作](../examples/sdk/conversion-host/README.md#packaged) 宣言されたエディションのペア、オプションの直接変換と全階の鮮度チェックを使用します。 ザ・オブ・ザ・ザ・ [大きい媒体のプロフィール](../examples/sdk/conversion-host/README.md#large) C++ オーバーロードを追加 `exchange::call(in, out, json, bytes, true)` SHA-256チェック付きZIPを別々に組み込まれたオーディオをチェックします。 ホストレンダリングされたステレオのサンプルのために、使用して下さい [レンダリングされたオーディオv1](../examples/sdk/conversion-host/README.md#render) 専用パイプに `python -m ostf_sdk.render_worker`. リビジョン、フレームカウント、サンプルレート、ターゲット、品質、および連続フロート32ブロックを供給します。 ワーカーは、チェックされたエンコードされたプレビュー、警告、ハッシュ、決定ステータスを返します。 比較する `presentationFrames` そして、 `decodedFrames` プレーバック前にアカウントにアカウントをオンにする `trailingFrames`.

<a id="convert-vocal"></a>
<a id="vocal-project-exchange--python-cli-preview"></a>
## Vocalプロジェクト交換・Python CLIプレビュー

用途 `ostf-convert convert-vocal SOURCE TARGET --preview`, JSON のレビュー, 実行 `ostf-convert convert-vocal SOURCE TARGET --approve TOKEN` 利用する `approval` 値。 例えば、SVP から USTX に中間のコアファイルなしで melody を s に転送します。 [インストールと再生](../examples/sdk/vocal-cli.md#guide). 既存の `note_exchange.py` 例は引数を保持します。 出力オプションは新しいコマンドには適用されません。

2つの異なる拡張機能を使用する `.ostf` (中心6.0.0.0)、 `.svp`, `.vsqx`, `.vpr`, `.ustx`, `.vsq` そして、 `.ust`. LibreSVIP 2.9.3を別々にインストールし、信頼できる入力とプラグインのみを使用します。 各ファイルは4つのMiBの4つです。 ZIP入力により、最大128名と16名が拡大しました。 1〜8個のモノフォニックトラックを1〜2048ノートごとに1〜8回、最大1000 BPM、4/4、480 PPQで最大10万のティックで一定のテンポにします。 USTはシングルトラックです。 VSQ と UST のエクスポートでは Shift_JIS の歌詞が必要です。 VSQX 出力は default_lang_id 0 を使用します。

レポートv1()`vocal-notes/1`)はフォーマット、コーデック版、トラック、ノート、tempo、メートルを識別します、 `ppq`, `generatedSourceNames` そして、 `generatedTargetNames` （トラック番号は1始まり）、 `notPreserved`, `projectionChecked` そして、 `written`. 承認バインド `sourceSha256`2つのフォーマット、レポートスコープ、損失および損失 `projectionSha256` テンポ、メートルおよび発注される上 per-track メモ 開始、終了、ピッチ、歌詞. 解読後、タイミングと平等がチェックされます。. 元のコーデックのomissionsは検出できません. ランダム IDs そして、 ZIP タイムスタンプはコール間で変更する可能性があります. 保存レポートの使用 `outputSha256` 実際のファイルの場合。 プレビューは、一時的なファイルを使用して、宛先を非接触に残します。

0 の出口は JSON の 2 は不正確な構文、診断を 1 報告します。 `SDK.INVALID_ARGUMENT` フォーマットの組か階段承認をカバーして下さい。 `SDK.UNSUPPORTED_FORMAT` 未利用可能なコーデック、サポートされていない入力と失敗した再生をカバーします。 `SDK.RESOURCE_LIMIT` カバー特大入力。 `CLI.OUTPUT_EXISTS` そして、 `CLI.IO` シグナルは、競合やI/Oエラーを保存します。 既存の目的地を交換しないでください。

<a id="dawproject"></a>
<a id="score-workspace--python-cli-preview"></a>
## スコアワークスペース・Python CLIプレビュー

`ostf-score-edit init|status|preview|apply|undo|export` 1つのコア6.0.0またはスコアのみのOSTFPプロジェクトのプライベートSQLiteコピーで動作します。 開発ホイールは、コミットする前に選択、リビジョン、提案、承認された出力をチェックします。 以前のバイトは、再起動後に1 Undoで使用可能です。 [引数および診断](python/README.md#score-workspace--python-cli-preview) · [Example](../examples/sdk/tools-editing/README.md#compare-score-edits)

<a id="dawproject-10-notes--python-cli-preview"></a>
## DAWproject 1.0 ノート・Python CLI プレビュー

開発 SDK を使用して、Core 6.0.0 の配列を新しい DAWproject ファイルに移動したり、ノート クリップから新しいコア スコアを作成したりします。 [両方の方向を実行](../examples/sdk/dawproject-cli.md#en). 以前の例は、独自の引数で利用できます。 解放された車輪かホストの統合は含んでいます。

- `ostf-convert export-dawproject FILE.ostf --preview`
- `ostf-convert export-dawproject FILE.ostf OUTPUT.dawproject --approve TOKEN`
- `ostf-convert import-dawproject FILE.dawproject --preview`
- `ostf-convert import-dawproject FILE.dawproject OUTPUT.ostf --approve TOKEN`

合格する前にJSONレポートを確認する `approval` TOKEN のフィールドです。 ユーザ ID ではなく、ソース、候補、レポートをバインドします。 どちらのステップも、候補を再開し、タイトル、トラックの注文と名前、テンポ、メートル、期間、ピッチ、ノート境界と速度を比較します。 レポートv1には `profile` (`dawproject-notes/1`), `sourceSha256`, `outputSha256`, `projectionChecked`, `written`、追跡し、ノートの計算、 `durationTicks`, `ppq`, `tempo`, `meter`, `notPreserved` そして、輸出で、 `defaultedVelocityCount` (デフォルト) 100). クリップレイアウト、オリジナル IDs, 歌詞, チューニング, リリース速度, オーディオと自動化はありません round-trip.

各ファイルと非圧縮それぞれ XML 会員限定 4 MiB. 詳しくはこちら project.xml そして、 metadata.xml 貯えられたか、または膨脹させる ZIP 受付中. チャンネルを使用する 0、トラックごとの1つの完全なビート クリップ、 1–8 薬のトラックの 1–2048 ノート, 4/4, まで一定のテンポ 1000 BPMまで、 10 数百万のダニで 480 PPQ. ビートの小数点は、18th小数点のほとんどの半分単位でティックグリッドとは異なる可能性があります。. インポートのデフォルトでは、インポートされたメモにタイトルを欠く。

終了 0 は JSON を返します。 2番出口は悪い引数を示します。 出口1はstderrの診断を、を含む報告します `SDK.INVALID_ARGUMENT` 変更された承認のため、 `SDK.UNSUPPORTED_FORMAT` サポートされていない投影のため、 `SDK.RESOURCE_LIMIT` 特大入力のため、 `CLI.OUTPUT_EXISTS` あるいは `CLI.IO`. 承認されたコマンドだけが新しいファイルを作成します。

<a id="import-musicxml"></a>
<a id="musicxml-interchange-documented-develop-profile"></a>
## MusicXML インターチェンジ(ドキュメント開発プロファイル)

`ostf-convert import-musicxml FILE.musicxml OUTPUT.ostf` スタンドアローンコアを作成する 6.0.0 不圧縮から UTF-8 score-partwise 4.0 ドキュメントと 1–8 既存のスコアを供給しないで整列された部品. 利用する [ピアノ例](../examples/sdk/musicxml-playback/roundtrip.md) クロススタッフの表示で2手フレーズを交換します。 既存のスコアに編集するための既存のプレビュー/ステージ操作は、個別の互換性範囲を維持します。

利用条件 1–64 測定、部分ごとの1つの固定正分の価値、初期のメートルおよびテンポ、完全な声をとの発注して full-measure 音声のバックアップ 2、壊れるまたは treble/bass ピアノとピアノ SDK リズムグリッド. 初期ピックアップは、暗黙測定を使用します 0. 所要時間は正確に変換する必要があります 480 PPQ. 入力および出力は限られます 1 MiB. 再生する IDs、クリップ レイアウト、部分 ID そして、 XML フォーマットは異なる場合があります. チェック済み re-export 正規化に一致しなければなりません XML 構造体. 輸入業者は、単一のピッチを分割したり、測定中の8つの異なるピッチのコードを円滑にしたりすることができます。 SDK グリッド. 8時間、四半期、半数のメモをドート double-dotted 四半期と半数のメモがサポートされています. サブディビジョンのために、それぞれ `dot` 属性なしで空にしなければなりません。 `type` または前の点。 ドット数とベース値の値は、正確な持続時間と一致しなければなりません。 正確な合計の長さ、ピッチ、音声、スタッフ、ステム、アタックの歌詞をチェックします。 インポートレポートは、 `splitNoteCount`、すべての部品(既存の関係のためのゼロ)を渡る元のノートの割れ目の数。 オリジナルの彫刻は保存されません。 選択されたメンバーは、同じオンセットと期間のピッチ順を昇順にする必要があります。 各会員は別々にカウントされます `splitNoteCount`. Lyricsは独自のピッチの初期セグメントにとどまります。 不等なゲートや不連続の書面による値が拒否されます。 それぞれの声に分けてグループ化しておくことができます。 輸入業者が使用する `stage_notation_rests` スペルが自動スコアと異なるギャップのみ。 パートあたり最大1024のカスタムレストは、タプルトビートの外側の1つの測定の範囲内で120-tickグリッドで開始する必要があります。 審査された休符グループで得点をエクスポートできるようになりました。 Tupletsと既存の関係はまだ一致する表記を必要としています。 強烈な休符タイプ、ドット、サポートされていないマーキングは拒否されます。 代替の表記, 歌詞の拡張子, 繰り返します, レイアウトや競合する部分の時計は、有効なMusicXMLのためにも拒否を引き起こすことができます.

[合唱インターチェンジ](../../../../examples/sdk/musicxml-playback/choir-input.musicxml) ノートアタックで各プレーンライクをマークして書かれたイベントにマップします。 `notation.lyrics` マッチング `lyrics` ユニット、アライメント、音声。 別々のドキュメント、音声、および連結フレーズは、トラックとパスごとに生成されます。 デフォルト verse 番号は 1 です。 非空白のテキストコンポーネントは、 syllabic 値とシンプルな言語タグを持つことができます。 線名と上/下配置はオプションです。 編集時に一貫してビューを更新します。 アタックで重複番号を複製し、ネクタイ、エクステンションライン、phonemeオーバーライドと矛盾する参照の継続歌詞は変換を拒否します。

書き出しの歌詞がなければ輸出者はまた受け入れます SDK 1つのexplicitボーカルボイスと音楽プロフィール lyric-bearing トラック、 1 つの文書および 1 つの連結された句ごとの声および一直線的な単位ごとの一直線に並べられたノート. トラックの順序で声を供給し、 units/alignments ノートの注文. 出力は verse を使用します 1. 再生のインポート IDs 歌詞を書いたり、歌詞を追加したり. このサブセットでは、発音とタイミングフィールドを分離できません。

対象 [アンサンブル取引所](../../../../examples/sdk/musicxml-playback/ensemble-input.musicxml), リスト パーツ に score-part 異なる順序 IDs. 同じメートルの地図、積み込みおよび測定の長さを使用して下さい. 最初の部分はテンポを供給します. 他の部品は同じ印を繰り返すかもしれません. エクスポートは一度に書きます. 複数の部品のためにレポートは加えます `parts`、部分ごとの測定を数え、声および輸入された足袋を合計して下さい. 生成された中心 IDs 使用方法 `p1:`, `p2:` など、トラック、クリップ、メモ、記法の参照のために。 グループ化された注文と再エクスポート用のIDを保存します。 強烈な結合か時計は転換を停止します。

成功すると、JSON レポートには、以下のエクスポート ID とカウントフィールドが含まれます。 `operation` = `import-musicxml`, `staves`, `regenerated` そして、 `projectionChecked`. 同じ終了コードとノーオーバーライト動作が適用されます。 サポートされていない表記のリターン `SDK.UNSUPPORTED_FORMAT` または Authoring の診断のような `SDK.INVALID_ARGUMENT`. このインポートコマンドとバインドされたライターが開発中です。

<a id="single-score-mxl"></a>
### シングルスコア MXL

`ostf-convert export-mxl FILE.ostf OUTPUT.mxl` チェックされたMusicXMLエクスポートをラップします。 `ostf-convert import-musicxml FILE.mxl OUTPUT.ostf` コンテンツでZIPを検出します。 両方とも1つのレポートを、と保ちます `container` は順に `mxl` そして、 `musicXmlSha256` 内部のXMLのため。 ソースと出力ダイジェストは、常に実際のファイルを識別します。 ZIPとスコアは、それぞれ1つのMiBに限定されています。 保存されたか、または膨脹させた記入項目、UTF-8を使用して下さい `META-INF/container.xml` ほとんどの16 KiB、1つのローカルルートスコアとオプションで `mimetype`. 追加リソース、安全なパス、重複エントリ、悪い CRCs 未サポートの圧縮は失敗します `SDK.UNSUPPORTED_FORMAT`. CLI は新しいファイルのみを書きます。 詳しくはこちら [再生ケース](../../../../sdk/python/tests/test_musicxml_container.py).

<a id="export-pdf"></a>
<a id="export-a-treble-melody-to-pdf-documented-develop-profile"></a>
## PDFに反発するメロディーをエクスポート(文書化開発プロファイル)

`ostf-convert export-pdf FILE.ostf OUTPUT.pdf` 印刷およびレポートのための新しいA4ベクトルのスコアを書く前にページ数、相互参照のオフセットおよびEOFを点検して下さい `structureChecked: true`. 任意で開発のPythonのパッケージを使用して下さい `pdf` 追加の。 [スコア、出力および限界](../examples/sdk/score-pdf/README.md#en). 元の入力は変更されません。

入力は1つのMiBのほとんどです。 SDKフィールドオーダー、シングルトレブルボイスA3〜C6、480 PPQ、1〜64バー、3/4または4/4でSDKメロディーを供給します。 認定ブリッジのシングルトラック4/4プロファイルにマッチする記法のない候補は、元のコアデータと比較してのみ再構築されます。 その綴り、休符、ページブレイクは変更できます。 これは、認識を検証したり承認したりしません。 和弦、小冊子、繰り返し、16代、未サポートのテキストまたはレイアウトは拒否されます。 ローカル埋め込み可能な TrueType フォントを経由して使用 `OSTF_PDF_FONT` 非 ASCII テキスト (デフォルトでは Windows の Meiryo ) の場合。

入出力 0 プリント JSON と `reportVersion` 1, `operation` = `export-pdf`, `pages`, `measures`, `notationRebuilt`, `sourceSha256` そして、 `outputSha256`. 出口1はSDKの診断を、を含む報告します `SDK.UNSUPPORTED_FORMAT` PDF のサポートを欠落させる、または `CLI.IO` / `CLI.OUTPUT_EXISTS`. 2 を終了すると、誤った引数が示されます。 オーバーライトなし。 既存の変換コマンドは追加を必要としません。

<a id="export-musicxml"></a>
<a id="export-an-sdk-score-to-musicxml-stable-python-cli-contract"></a>
## SDK のスコアを MusicXML にエクスポートします。(Stable Python CLI 契約)

`ostf-convert export-musicxml FILE.ostf OUTPUT.musicxml` (develop Python CLI). これにより、ノテーションエディタでSDKメロディーを開くことができます。 [事例・マイグレーションノート](../examples/sdk/musicxml-playback/export.md)

コマンドは、SDKフィールドオーダーのCore 6.0.0 SDKのメロディまたはピアノプロファイルを1～64まで受け付け、480 PPQ、1〜8はそれぞれ1〜2の音声で1〜2個の部分を合わせます。 MIDIピッチ12〜127。 SDK のレイアウトと表記のバインディングをキープします。 カスタム非空白のタイトル (最大256文字、制御なし) および 1つの初期BPM (0, 1000)] 定員6名までとなります。 ノート、コード、ネクタイ、ドット、レスト、ビート・ローカル・トリップレット、クエントアップレット、ピックアップ、メーターの変更はSDKメロディー・グリッドに従います。 [グループ化されたタプレットとビーム](../examples/sdk/musicxml-playback/roundtrip.md#grouped-beams) 開発中の Python CLI は、前方および後方ホックを含む、一次および二次ビームを数えられたサポートします。 Chordsは最初のメンバーにビームを運びます。 インポートは、プライマリブレイクを再構築し、再エクスポートの両方のレベルをチェックします。 未処理のビームと明示的なOSTFマニュアルタイの分割リクエストは、保存前にSDK.UNSUPPORTED_FORMATを返します。 自動タイはサポートされます。 [サイレントピックアップ](../examples/sdk/musicxml-playback/roundtrip.md#pickup-reader) 明示的な値で残りの値を記述して、暗黙の測定をスキップする読者の最初のアタックを保存します。 イヤーリーSDKのピックアップレストは、再エクスポート時に受け付け、正規化されます。 インポート-musicxml (XML または MXL) では、 [省略されたピックアップの声](../examples/sdk/musicxml-playback/roundtrip.md#mixed-pickup) バックアップや転送なしで初期の暗黙測定で1つの明示的に番号付けされたボイスのみ、後続の測定で2つのボイスを完了します。 オプションの addPickupRests 配列は、1 回の補完あたり 1 エントリ 1 つを 1 つずつリストします。 1 つまたは 2) と whileTicks (480 PPQ). 音声または部品間での不等なピックアップ期間は、保存前にSDK.UNSUPPORTED_FORMATを返します。 のために [一人のスタッフに2つの声をかける](../examples/sdk/musicxml-playback/roundtrip.md#tied-pickup), import-musicxml 投げられたノートの欠落した茎の指示をから満たして下さい SDK プロジェクト. オプション addedStemCount フィールドカウントは、全ての部品にステム要素を投入(ゼロ時に省略). 比類のない明示的な茎またはタイのリターン SDK.UNSUPPORTED_FORMAT 節約の前に. コマンドはメトロノームマークと音のテンポを作成します。. インテリア IDs そして、 JSON フォーマットは交換されません。

保存する前に、 CLI 生成されたバイトを再オープンし、曲、タイムラインを比較します。 per-voice 各アタックのピッチやゲート、イベントの注文、休符、スタッフの割り当て、タイ、タプレット、テキスト. ソース IDs コアにローカル. 出力と再構成されたスコアの両方が適合しなければならない 1 MiB. 検証できない候補は、目的地の作成前に拒否されます. これは、再再生チェックなしで以前に書かれた入力を拒否することができます. XSD バリデーションは開発テストで、ランタイムの依存性ではありません。

0番出口を出て、新しいUTF-8 MusicXML 4.0ファイルとJSONレポートを書いています。 `reportVersion` 1, `operation`, `musicXmlVersion`, `measures`, `voices`, `sourceSha256`, `outputSha256` 添加物 `projectionChecked: true`. 複数のレポートも含まれます。 `parts`. 利用側は未知のレポートフィールドを無視する必要があります。 1 出口のレポートの無効な入力、 `SDK.RESOURCE_LIMIT`, `SDK.UNSUPPORTED_FORMAT`, `CLI.IO` あるいは `CLI.OUTPUT_EXISTS` 既存のファイルを交換することなく。 2番出口は、誤った引数を意味します。 既存のコマンドは変更されません。 このコマンドは、公開された1.1.27パッケージから非公開です。

<a id="import-an-opening-tempo-from-musicxml"></a>
## MusicXMLの冒頭テンポを取り込む

[安定した輸入契約と移行](../examples/sdk/musicxml-playback/stable-import.md). 開発は、選択した四半期ノートBPMとステージング前に保存された再生テンポをチェックします。 値は数値で、(0,1000)]. 最大上昇の上の選択されたテンポ `tempo-out-of-range`. 欠落、非数値、または範囲外に保存されたBPMの上昇 `invalid-tempo-map`.

TypeScript、JavaScript、PythonのConversionグループを使います。入力は非圧縮のUTF-8 MusicXML 4.0 score-partwise（1 MiB以下）と既存のOSTF Core 6.0.0（8 MiB以下）です。表示用メトロノーム記号がある場合は対応する冒頭小節のNotation IDを渡し、記号を追加する場合は未使用の記号IDも指定します。

```ts
import { previewMusicXmlInitialTempo, stageMusicXmlInitialTempo } from "ostf-sdk-development/conversion";

const location = { measureId: "opening-measure", markId: "imported-tempo" };
const preview = await previewMusicXmlInitialTempo(xmlBytes, coreBytes, location);
const result = await stageMusicXmlInitialTempo(xmlBytes, coreBytes, {
  ...location,
  expectedSourceSha256: preview.sourceSha256,
  expectedBaseSha256: preview.baseSha256,
});
```

```python
from ostf_sdk.conversion import preview_musicxml_initial_tempo, stage_musicxml_initial_tempo

location = {"measure_id": "opening-measure", "mark_id": "imported-tempo"}
preview = preview_musicxml_initial_tempo(xml_bytes, core_bytes, **location)
result = stage_musicxml_initial_tempo(
    xml_bytes, core_bytes,
    expected_source_sha256=preview["sourceSha256"],
    expected_base_sha256=preview["baseSha256"],
    **location,
)
```

2つのハッシュは、プレビューしたXMLと編集対象のCoreを識別します。候補の作成時には同じ小節IDと記号IDを使います。入力を保持し、アプリが確認して保存できる候補を返します。再生BPMはSource Tick 0に、表示用テンポはNotationに入ります。候補の十進数表記は保持されます。

選択したディレクション内の `sound` 要素にある再生の強弱やペダルなどの指示は `sound-content-not-imported`として報告します。 `typeChild` が0なら、位置は要素そのものを指します。厳密変換では省略を拒否します。省略を許可すると、同じ診断とともに部分変換候補を返します。

TypeScript／JavaScriptのSHA-256計算にはWeb Cryptoを使います。インストール済みパッケージの例はNode.jsで実行します。

Implementation Profileには `musicxml-opening-tempo` があり、機能IDは `org.ostf.sdk.musicxml-opening-tempo.v1`です。範囲を限定した宣言にMusicXML 4.0とOSTF Core 6.0.0を挙げ、 `maxProjectBytes` をCoreの上限に使います。XMLの上限は宣言の本文に記載します。この機能IDを知るアプリは冒頭テンポの取り込みを案内できます。汎用のoffer照会では限定された範囲に対して `unknown` と返し、Coreが上限を超える場合は `unsupported`.

| Outcome | 意味 |
| --- | --- |
| `complete` | 冒頭テンポの対象範囲内に報告された省略がなく、候補があります。 |
| `rejected` | 選択したテンポ指示内に省略があり、厳密モードでは候補を返しません。 |
| `partial` | `allowOmissions: true` をTypeScript／JavaScriptで、または `allow_omissions=True` をPythonで指定すると、同じ省略箇所をレポートに記録した候補を受け取れます。 |

`MusicXmlTempoError.code` で、入力形式、上限、入力の変更、編集の競合を識別できます。例は `unsupported-document`, `tempo-outside-scope`, `source-changed`, `base-changed`, `playback-conflict`そして、 `notation-conflict`。Coreが不正な場合は既存の `SdkError`. [実行例と試験データ](../examples/sdk/musicxml-playback/README.md#generate-and-reopen-a-core-candidate)

<a id="import-one-finite-repeat-from-musicxml"></a>
### MusicXMLの有限の反復を取り込む

プレビューはMusicXML 4.0と既存の単体Core 6.0スコアを読み込みます。各MusicXML小節と、対応するNotationの小節およびCoreのセクションを結ぶJSONを渡します。MusicXmlRepeatPreviewには照合した時間範囲、Performance Plan候補、３入力の識別情報が入ります。

```python
from ostf_sdk.conversion import preview_musicxml_repeat, stage_musicxml_repeat

preview = preview_musicxml_repeat(xml_bytes, score_bytes, mapping_bytes, plan_id="from-musicxml")
result = stage_musicxml_repeat(
    xml_bytes, score_bytes, mapping_bytes, plan_id="from-musicxml", accepted=preview,
)
```

TypeScriptとJavaScriptでは `previewMusicXmlRepeat(xml, score, mapping, { planId })` そして、 `stageMusicXmlRepeat(xml, score, mapping, { planId, accepted })` をConversionから呼び出します。入力はUint8Arrayで、プレビューの上限はXMLと小節対応が各1 MiB、Coreが8 MiBです。

小節範囲とVisitの順序を確認してから候補を作ります。適用時に承認済みのプレビューを再計算します。書式に関する診断があれば、既定では候補を返しません。診断を確認して `allowOmissions: true` タイプスクリプトやJavaScriptで、または `allow_omissions=True` をPythonで指定すると、同じ診断を含む一部変換の結果を取得できます。設定前に診断を確認してください。同一の保存済みプランがあればCoreのバイト列は維持されます。入力や確認内容の変更、対応外の演奏順には診断コード付きのMusicXmlTempoErrorを返します。 [小節対応と実行例](../examples/sdk/musicxml-playback/README.md#repeat-order-core-stage)

<a id="import-one-finite-repeat-into-ostfp"></a>
### 1つの有限反復をOSTFPへ取り込む

両SDKはCore 6.0を含むOSTFP 2.0を受け取ります。上限はアーカイブ16 MiB、展開後16 MiB、256メンバーです。追加先はスコアのみのプロジェクト、または静的ルーティングのProduction Sessionを1つ持つプロジェクトです。TypeScriptとJavaScriptでは `previewMusicXmlOstfpRepeat(xml, packageBytes, mapping, { planId })` そして、 `stageMusicXmlOstfpRepeat(xml, packageBytes, mapping, { planId, accepted, allowOmissions })` をConversionとルートから呼び出せます。候補作成前に変更するメンバーとアーカイブの識別情報を確認します。候補は束縛した全素材のバイト列を保持します。

渡す `reviewRecordings: true` をTypeScript／JavaScriptで、または `review_recordings=True` を指定すると、束縛したネイティブPCM WAVE録音をレビューできます。TypeScriptとJavaScriptはモノラルまたはステレオのPCM WAVEに対応します。レビューには、各Visitのソースフレーム範囲とその位置が含まれます。Fit再生、フェード、ピッチ方針、Comp、オートメーション、その他の付随文書は個別の確認が必要です。

```python
from ostf_sdk.conversion import preview_musicxml_ostfp_repeat, stage_musicxml_ostfp_repeat

preview = preview_musicxml_ostfp_repeat(
    xml_bytes, package_bytes, mapping_bytes, plan_id="from-musicxml", review_recordings=True,
)
# Review the member changes and recording windows before staging.
result = stage_musicxml_ostfp_repeat(
    xml_bytes, package_bytes, mapping_bytes, plan_id="from-musicxml",
    review_recordings=True, accepted=preview,
)
```

ConversionResultにはアーカイブ、同梱Coreのパスと識別情報、XML、小節対応、変更予定のメンバーが入ります。候補がある場合はoutputにその識別情報が入ります。この操作にも同じ省略方針が適用されます。同じプランが保存済みで候補を返せる場合は、元のアーカイブのバイト列を返します。 [実行できるOSTFPの例](../examples/sdk/musicxml-playback/README.md#repeat-order-ostfp-stage)

<a id="efficient-exchange-request-inspection"></a>
## 効率的な交換要請検査

`projectOstfpMusicalSnapshot(source, limits)` そして、 `project_ostfp_musical_snapshot(source, limits)` 変えられない親を返す。 `original`検査者たち `snapshot` OSTFP、そして無視されたメンバーパス。固定 5.4 プロジェクションは、生成および再生可能性の記録、保存された交換メッセージ、それらの結合、およびこれらの記録に独占的に結びついている資産を削除します。音楽的な結びつきは、歴史が同じ資産IDを使用している場合でも、その資産を保有します。SDKは、返品する前に、結果パッケージとすべてのミュージカルバンドをチェックします。すでに閉鎖され、サポートされている歴史のない入力は、正確なZIPバイトを保持します。未所有資産、外部資産および追加の同伴役割は、レビューが必要です。Nonempty Manifest メタデータまたは未知の音楽拡張子は、ストリップストーリーの前にレビューを必要とします。

`makeMusicalSnapshotInventory(source, limits, maxInventoryBytes, maxRecordBytes)` そして、 `make_musical_snapshot_inventory(source, limits, max_inventory_bytes, max_record_bytes)` 既存の歴史のない固定 OSTFP を現地の取引ホストと接続します。検査結果は、受験者を含む。 `project` そして、確認された `inventory`」すべての資産は、スコアに結びついたもの、またはサポートされた生産、表現、またはDSP所有者を持つ必要があります。歴史的な親、追加の仲間、あるいは不動産の資産は、別々のプロジェクションを必要とします。生まれつきの生産、再生可能性、または交換史を宣言する受信スナップショットインベンチャーは、検査中に拒否されます。

`makeFullProjectInventory(source, limits, maxInventoryBytes, maxRecordBytes)` そして、 `make_full_project_inventory(source, limits, max_inventory_bytes, max_record_bytes)` 帰還 `project` そして、 `inventory` マニフェスト 1.4.0 / スコア 5.4.0 パッケージのための閉鎖。オリジナル OSTFP が利用可能 `project.original`」BoundInventoryのバイトは、 `inventory.original` そして、内蔵インベンチャーバイトには独自のアイデンティティがあります。この2つの制限は、それぞれ内記録と結合記録全体に適用されます。各コースは元のメンバーによってサポートされています。オプション不透明文書の使用 `application/octet-stream`」必要な不透明な文書、外部資産申告および未解決の結合は、この操作を妨げます。

`readBlobRange(requestBytes, replyId, resolve, { maxBlobBytes, maxChunkBytes, maxMessageBytes })` そして、 `read_blob_range(request_bytes, reply_id, resolve, *, max_blob_bytes, max_chunk_bytes, max_message_bytes)` 正確返事 `blobChunk` 返信バイトホスト通話は、オリジナルの包装とバイト範囲を含む検証されたリクエストを受け取ります。通話を認定通話者とその許可された資源に結びつける。変えられないものを返す `ByteSequence` 完全なブロブを許可する場合、または `null` / `None` 未利用または未許可のコンテンツTypeScript はまた、アシンクロンな呼び出しの返信を受け入れる。

リクエストの制限、全サイズおよび暗号化された回答サイズは、解決者を呼び出す前にチェックされます。否定した見通しが `SDK.UNRESOLVED_RESOURCE`限界を超えると、 `SDK.RESOURCE_LIMIT`,および要求された完全なアイデンティティと不一致のバイトが与える `SDK.INVALID_STRUCTURE`」合致するチンクハッシュだけでは、完全なブロブを許可または識別することはできません。返信されたメッセージをオリジナルの要請に対して確認する `restoreEfficientBlobChunk` / `restore_efficient_blob_chunk`.

`inspectEfficientInventoryRequest(source, maxByteLength)` そして、 `inspect_efficient_inventory_request(source, max_byte_length)` 制限された Efficient Exchange 1.0.0 リクエストを検証し、保存されたソース バイト、関連性およびプロジェクト ID、オプション リクエスト 消化および宣言された制限を返します。拡張子はオリジナルのバイトで保存されます。他の業務は、この入門点によってサポートされていません。インベンチャー検索、出版、または輸送活動を行わない。

`inspectBoundInventory(source, maxRecordBytes, maxInventoryBytes)` そして、 `inspect_bound_inventory(source, max_record_bytes, max_inventory_bytes)` 独自のエフェティブな交換ボーンドインベントリー記録をチェックします。彼らは、カノニックベース64、長さ、消化および読みやすいJSONの等式をチェックし、オリジナルの記録と解読されたインベンチャーバイトを保存し、宣言されたメンバーパスと説明者のアイデンティティを検証します。TypeScript 機能は無同期です。ByteSequence 値への正確なメンバー ルートのオプションマップは、地元の可用性チェックを可能にします。マニフェストのアイデンティティに合致すると、JSONビュー比較が続きます。結果は、欠席、確認、アイデンティティ・ミスチャー、またはメンバーごとに明らかに見た目・ミスチャーを報告します。明示的な結末点と複数の結末キーが検証され、アイデンティティチェックされた地元文書はまた、先住民資源の種類、ID、メタデータのための結末証拠を提供します。合致した声明は、資産バイトが提供されたことを意味しません; メンバーの利用可能性は別々に報告されます。

`inspectEfficientInventoryResponse` そして、 `inspect_efficient_inventory_response` 同じメッセージ/デコードバイトの制限とオプションの地元メンバーと同じインベストリップの応答カバーを受け入れる。彼らは、オリジナルおよび別々のデコードインベストリートの封筒を inventoryBytes / inventory_bytes に保存します。返信には、そのメッセージIDと選択肢の inReplyTo 関連性が表示されます。

`inspectEfficientBlobRequest` / `inspect_efficient_blob_request` 半開いたバイトの間隔を、通話者が提供するメッセージとチャンクの制限の下で検証します。 `inspectEfficientBlobChunk` / `inspect_efficient_blob_chunk` 正確に要求された範囲とブロブのアイデンティティ、オプション回答関連性、カノニックベース64およびチューンディーゲストを確認します。TypeScript chunk インスペクターは無同期です。両方ともオリジナルの封筒を保持し、チャンク検査はデコードされたバイトも返します。assembleEfficientBlob / assemble_efficient_blob を使用して、全ビットおよびチンコントの制限の下で検査された部分を組み合わせる。オーダー外のパーツと同一のスイッチが受け入れられます。欠陥、紛争、不適切なアイデンティティ、間違った最終消化は、部分的なブロブを返すことなく拒否されます。空っぽのブロブには、まだ検査された空っぽのチューンが必要です。

`makeEfficientBlobChunk` / `make_efficient_blob_chunk` 著者は、呼び出しが提供する無変なフルブロブと検証されたリクエストからの回答。要求された範囲がコピーされる前に、完全なブロブアイデンティティが一致する必要があります。呼び出しが提供されるチャンクとメッセージバイトの制限が適用され、回答はリクエストIDと実際の範囲消化を記録します。輸送やキャッシュ検索は行われていません。

`inspectEfficientFragmentRequest` / `inspect_efficient_fragment_request` メッセージとセレクター数値の制限、インベンチャーアイデンティティ、JSON Pointer シンタックス、選択目的、およびオプション EntityRef 構造を検証します。検証されたリクエストを地元の選択の解決者に送信します。

`resolveEfficientFragment` / `resolve_efficient_fragment` 返品限定 UTF-8 フィードバイトは、地元のスコアまたは同伴 JSON から選択され、検証されたリストによって特定されます。各セレクターは、正確な値または欠陥を生み出します。団体の協定および依存性リストはまだ続いている;要求された依存性はほとんど不完全である。

`inspectEfficientFragmentResponse` / `inspect_efficient_fragment_response` 反応包装の関連性、正確な負荷バイトの長さ、収納およびメンバーの結合、および選択者ごとに1つの入力または無効を検証します。依存性の閉鎖は、送信者の宣言された状態として報告されます。ローカル解像度は、コア 5.4.0 トラックとセクション ID を正確な収集ポジションで確認できます。

`verifyEfficientFragmentValues` / `verify_efficient_fragment_values` 応答の入力を正確な地元文書と、不適切な文書や不適切な値を含む選択者による証拠を報告する。地元の生成は、選択されたコアリソースオブジェクトの直接資産依存を、相応したインベンチャー強制証拠でリストすることができます。依存症の閉鎖を不完全に報告する。

`reconstructEfficientBlobRecipe` / `reconstruct_efficient_blob_recipe` 独自の BlobRecipe JSON バイト、入力/出力 バイトおよびセグメントの制限、および SHA-256 キーの地図を変更できない地元のブロブを取る。完全なコピーソースアイデンティティ、文字通りセグメントアイデンティティ、合計長さおよび最終SHA-256をチェックし、正確に再構築されたバイトを返します。TypeScript はアシンクロンです。提案も実施されず、実施されていない。

`inspectEfficientProposal` / `inspect_efficient_proposal` プロポーズの封筒とその別々に解読されたボウンドプロポーズバイトを保持します。彼らは、正確な提案の長さ、SHA-256と読みやすい値をチェックし、提供されたスナップショットと提案のピンに匹敵し、レシピ出力アイデンティティを検証し、結果の記録が存在するときに確認します。偽の可用性旗は、関連するチェックが実行されなかったことを意味します。入門点は、変換範囲、レシピの再構築、ステージ、または提案の適用を確認しません。

提案された検査は、描写の役割の変更、古い/新しい消化要件、ユニークなルート、および許可/保護された指標合成を確認します。両方のスイッチインベストが利用可能になると、メンバーの変更会計をチェックし、マニフェストメタデータを保護します。メンバーChangesChecked / メンバー_changes_checked フィールドは、このカバーを記録します。オプション前/後地元のドキュメントマップは、実際のJSON範囲チェックを可能にします. documentScopes / document_scopes は、未利用の入力を報告します。明らかな結びつきの変更は、宣言された文書または資産の変更に属しなければなりません; 生じる先住民の結びつきのセマンティックな承認はまだ待っている。

`checkEfficientProposalResources` / `check_efficient_proposal_resources` 地元のプレフライトを実行します。明示的に保存されたインベンチャー、ハッシュキーの不変なブロブとOSTFPの制限の地図を提供します。正確なアイデンティティの欠如は、待機資源を生み出します。完全な入力は、メモリ内で制限された OSTFP 認証およびドキュメント範囲検査に再利用されます。現地検査の結果は、現地の証拠のみである。失われた結果のブロブは、正確に保存されたコピーソースや文字から再構築することができます。欠けているコピーソースは正確なアイデンティティによって報告され、再構築された出力は同じ提案でコピーソースとして再利用されません。ホストの受け入れと持続可能なステージはまだ待っている。

`EfficientTransactionStore` 単一ホストによって選択された認証通話とサービス名スペースのための限定、メモリ内記録を保存します。同一のリトランディングは、保存されたスナップショットを返します。 `refresh` 新しい証拠を記録し、地元のスナップショットが変更された場合にのみ順序を進めます。地元の完成は待機ホストを使用し、ホストは明示的に準備への移行を受け入れるよう呼びかけます。ターミナルスナップショットは、そのアイデンティティを保有し、保留制限に対して計算します。この店には持続可能な持続性、輸送、または関連作業はありません。

`makeEfficientProposal(baseArchive, resultArchive, intentBytes, limits)` そして、 `make_efficient_proposal(base_archive, result_archive, intent_bytes, limits, *, max_proposal_bytes, max_inventory_bytes, max_record_bytes, max_message_bytes)` 同じプロジェクトの完全な固定 5.4 ミュージカル スナップショットを撮影します。TypeScript では、ZIP 制限 オブジェクトに 4 つの camelCase 制限を追加します。SDKは、UTF-8の意図とデコードされた提案を提案制限と結びつける。意図は必要 `messageId`, `transactionId`, `idempotencyKey`・提案 `id`, `origin`, `documents` そして、 `assets`オプションを許可し、 `description`」変更はそれぞれ正確なメンバーを指定します。 `path` そして、 `operation` (追加、削除、または置き換え)文書の変更も必要 `allowedPointers` そして、 `protectedPointers`」SDKは、提供されたスナップショットから古いおよび新しいハッシュを取得し、先住民の記録とJSONの変更をチェックします。返品された検査には、不変な提案の包装が含まれています。 `original`, 結びついた提案バイトと両方の確認されたインベンチャー。両方の記録を受信者に渡すか、同じ保存された記録を再利用する。空っぽのレシピリストが含まれています。要請に応じて欠けている完全なブロブを送信します。主人公はステージを振り回し、コミットします。 [例の意図](../../../../examples/sdk/score-proposal-intent.json)

`inspectEfficientTransactionRequest` / `inspect_efficient_transaction_request` statusRequest をチェックし、封筒を削除します。queryDigest / query_digest を使用して、正確に保存された提案を見つける。ホストによる承認されたディスカルドのみが店の移行を呼びかけなければなりません。 `makeEfficientProposalStatus` / `make_efficient_proposal_status` 保存された線状態を、選択的な回答関連性でシリアリズムします。地元の待機ホスト段階は真剣化できないし、拒否されたスナップショットにはケーブル診断コードが必要です。

`inspectEfficientProposalStatus` / `inspect_efficient_proposal_status` 受信状態の包装を保存および確認します。 `advanceEfficientProposalStatus` / `advance_efficient_proposal_status` 同じ取引と提案に結びついた2つの検証された状態を比較する。彼らは、より新しい視野を維持し、古い反応や同一の転送を無視し、同じ順序で紛争するコンテンツまたはターミナル状態からの移行を拒否します。

明確なホスト名スペースで構築された場合、EfficientTransactionStoreは制限されたチェックポイントを輸出し、予想される名スペースと一致してそれを回復します。復元は、正確な提案アイデンティティ、アイデンパシーキー、ステータスセクション、ターミナル状態を保存します。事前に準備された記録は、準備に戻る前に新鮮なプレフライトと受け入れを必要とします。ホストはチェックポイントを原子的に保存し、最新の信頼コピーをアップロードする責任があります。

`EfficientCommitHost` 1 プロジェクトと認証された名称スペースのための同期内メモリ参照ホストです。それは、コミットする前に解読された音楽のスナップショットメンバーと結びつきを比較し、ホストの権威/依存性チェックを必要とし、完全な結果と同力な受信をメモリに掲載します。適用された状態はターミナルです。この参照ホストは、事故耐久収入を提供しません。別々のコミットワイヤーAPIsは、提案を提出せずにリクエストを検証し、受信を検証または真実化します。

`inspectEfficientCommitRequest` / `inspect_efficient_commit_request` 約束の要請とその取引、提案およびアイデンパシーの鍵を保持する。関連するコミットメント結果検査員とシリアリザーは、予想される結果の収納の消化を必要とします。適用されたレシピは、その正確な結果を特定し、未知のレシピには、結果不明の診断が含まれなければならない。受け取った処理は、生活状態を変えることはありません。

EfficientCommitHost チェックポイントおよび復元パッケージは、保存された取引、収入およびアクティブなインベンチャーのアイデンティティを制限されたストレージ記録に挿入します。復元には、正確なアクティブ・インベストと予想されるトランザクション名スペースを必要とし、両方向で適用された収入のカバーをチェックする。回復は、欠けている鍵のための明確な未知の結果を返します。ホストに最新の信頼されたチェックポイントを原子的に押し付け、充電します; SDK はそれをディスクに書かない。

`saveEfficientCheckpoint` / `save_efficient_checkpoint` 条件付きで1つの共同チェックポイントを名スペースと以前のストレージ修正によって公開します。不確実な認定により、彼らは一度再読し、正確に提案されたバイットで新しい修正のみを受け入れる。そうでなければ、退職なしに未知の報告をします。具体的な SQLite アダプターは、オプションの Node サブパスとして利用できます。 `./storage/sqlite` ちなみにPython `SqliteEfficientCheckpointStorage`.

<a id="sqlite-save-receipts"></a>
### SQLiteの保存記録

TypeScriptとJavaScriptでは、応答が途切れた保存を照合するときに、読み取った改訂番号とバイト列を一組として保持します。バイト列の一致は現在の保存内容を確認するために使います。個別の操作を確認する場合は、その操作IDに対応する保存記録を照合します。

SQLiteで特定の保存を確認できるようにするには、操作IDを第4引数として渡します。対象メソッドは `replace`。SQLiteはチェックポイントと保存記録を同時に確定します。後で照会する場合に備え、名前空間、直前の保存先の改訂、書き込む不変のバイト列、操作IDを保持してください。

SQLiteアダプターは確定前に保存記録を読み直します。記録が欠けているか、保存した改訂と一致しない場合は保存をロールバックし、`SDK.INVALID_STRUCTURE` を返します。

結果を受け取る前に管理役が停止する可能性がある場合は、書き込む前に名前空間、保存先の基準改訂、操作ID、保存予定のバイト列の識別情報を記録します。再起動後の照会には、元のバイト列の代わりにこの識別情報を使えます。SHA-256とバイト列の全長が必要です。 [管理役を再起動する例](../../../../examples/sdk/daw-extensions/README.md#recover-a-save-after-the-manager-stops)

呼び出し `readSaveReceipt` / `read_save_receipt` に、この4つの値を渡します。記録が一致すれば、後続の保存があっても元の保存改訂を返します。記録がなければ保存結果は未確認です。確定済みの同じ操作IDに異なる基準改訂やバイト識別情報を渡すと、次のエラーを返します `SDK.IDEMPOTENCY_CONFLICT`。確定済みの操作を同じ内容で繰り返すと、再度書き込まずに保存記録を返します。保存記録は過去の確定を示します。現在の改訂はチェックポイントから取得してください。 [図と実行例](../../../../examples/sdk/daw-extensions/README.md#confirm-a-save-when-the-reply-is-lost)

Node.js 22.x ラインでは、このオプションアダプターのデフォルトインボックスは 22.13.0 またはそれ以降で必要です。 `node:sqlite` 許可Python アダプターは、Python を構築する必要があります。 `sqlite3`」文書化されたパッケージの実行時間のターゲットと配布チェックによって実行される正確な実行時間は、 [SDK 範囲](../../../../sdk/SCOPE.json). [Node.js SQLite モジュールの歴史](https://nodejs.org/download/release/latest-jod/docs/api/sqlite.html)

<a id="python-midi-session-preview"></a>
### Python MIDIセッションプレビュー

`ostf_sdk.midi_session` エクスポート `Session`, `Snapshot`, `Selection`, `LISTEN` そして、 `EDIT`」利用 `Session.prepare` そして、 `Session.validate` ツールの返信を検査します。 ユーザーの確認の後で、 `Session.apply` いずれかのルートのオーディションイベントまたはホストのコミットされたスナップショットを返します。 `Session.undo`. [署名、コールバック、制限](python/README.md#midi-session-preview) · [独立した利用側](../examples/sdk/tool-session/README.md#installed-midi-session)

<a id="optional-ostf-tools-discovery-draft"></a>
### オプション OSTFツール発見プロジェクト

対象の [Pythonの交渉契約](python/README.md#tools-negotiation) 新鮮な辞書およびリストまたはリストの保証 `None` 両方を通して `ostf_sdk` そして、 `ostf_sdk.tools`.

対象の [安定したタイプスクリプト交渉契約](typescript/README.md#tools-negotiation) インポートパスで純粋な選択関数をカバーします。 既存の Draft のスペルを保持します。 ディスカバリー、トランスポート、および実行は、独自の成熟度を保持します。

`draftVst3ToolDiscoveryId` / `DRAFT_VST3_TOOL_DISCOVERY_ID` 実験的発見インターフェイスを特定します。 `negotiateDraftTool` / `negotiate_draft_tool` デコードされた能力宣言を受け入れ、ユニークな使用可能な運用IDで最高の共有レビューを返します。 `null` / `None` どちらの交差点も空っぽです。アダプターは、インターフェイスの発見後、解コードされた宣言を提供します。VST3の先住民発見は、さらなる実施を必要とします。 [ツール計画](../spec/6.0/OSTF_TOOLS_DRAFT.ja.md)

タイプスクリプト `DraftVelocityHost` メモリでの単一取引の参照です。電話 `select(noteIds)`その後、 `stage(selection, changes)` とのこと `{noteId, before, after}` 価値観利用 `null` 未定のオリジナルのスピード電話 `commit(transaction)` 完全なバッチを採用するには、 `discard(transaction)` 放棄するか、または `undo()` 最後の国を復活させる。ホストは手荷物の所有者であり、鉄鋼修正を拒否します。持続可能なストレージ、プロジェクトファイルの書き込み、先住民プラグインの統合にはホストアダプターが必要です。

C++ プロジェクトヘッダーは、 `IToolDiscovery` そして、 `readToolDescription`」ホストはコンポーネントを供給し、交渉前に返還されたJSONを有効化します。C++ テストは、プロセス内のコンポーネントのモックを実行します。 [C++ 作成指示](cpp/README.md)

`writeDraftCoreNoteVelocities(source, maxByteLength, {trackId, clipId}, selectedNoteIds, changes)` / `write_draft_core_note_velocities(source, max_byte_length, *, track_id, clip_id, selected_note_ids, changes)` 独立したCore 5.4.0、6.0.0-draft.1または6.0.0候補の出力を直接クリップノートのために準備します。Python 認定 `DraftVelocityChange(note_id, before, after)`」両方のSDKは、オリジナルの値をチェックし、オリジナルと編集されたバイトセクションを返し、結果を再開します。ホストは予定されたベースを供給し、生産量を節約します。TakeGroup の解像度とパッケージ ピン アップデートは別々の操作です。

候補OSTFPの単一Clip編集では TypeScript の末尾引数に `{ candidate: true }`、Python に `candidate=True` を指定します。候補Readerで再度開けるZIPを返します。複数Clipでは同じ候補指定を一括保存APIに渡します。Comp出力の保存にも同じ候補指定を渡します。指定したTake GroupとCompが所有する出力ClipのNoteだけを更新できます。

`writeOstfpNoteVelocities` / `write_ostfp_note_velocities` OSTFP 1.4 アーカイブ、予想される完全なアイデンティティ、ZIP 制限、同じ直接のクリップの選択と変更を取ります。パッケージパスは、地元の資産とオプション 生産 0.7.0 のスコアを受け入れ、デバイスフリー トラック、オーディオ トラック、バスおよびマスター チャンネル、アシクル出力/送信 ルートを搭載しています。無効なルート参照またはサイクルは、理由で検討する必要があります。 `production-routing-invalid`」スコアハッシュ、生産依存性、そのマニフェストの消化を再開し、バイトを返す前に結果のZIPを再開します。同じ範囲でチャンネルと送信ミクサーの自動化は、無論の所有者、有効なライン、有効なポイントと同様に受け入れられます。自動化、フリーテキスト 生産ノート、および明示的に空っぽのデバイスリストはバイトを保持します。目的の生産資産 `other` あるいは `audioSource` それぞれの場所が明確に保有されている場合 `productionAsset` パッケージ検査官による承認オーディオソースの場合、作家はメンバーを解読せずに宣言されたサンプルフィールドをチェックします。トラックまたはオーディオトラックチャンネルの通常のオーディオ領域は、Tickポジション、ソースフレームウィンドウ、フェード、およびプレイバック設定を保持します。著者はまた、空っぽのコンピュータリストとゼロアクティブな選択を含むミュートオーディオの限定グループを保存します。候補者の所有権と間隔をチェックする。それはまた、正確なソース比較を含む線形移行を含む保存された地域モードコンップを保存します。出力間隔は、すべてのソース選択を正確にカバーし、沈黙を隠す必要があります。それぞれの出力は、候補者のフレーム、勝利、失敗に合致しなければなりません。保存されたレンダーモードコンプスは、有効な出力参照と別々に候補者とレンダー資産を結びつけることによって保存することができます。この道は、既存のオーディオを再生することなく保存します。保存された最終訪問の過剰は、プラン、訪問、選択したコンピュータが解決し、訪問がグループを交差するときに保存されます。ゼロの過剰は明確な沈黙を残す。ライブ選定ポリシーと保存された選定歴史は、構造、現在の候補者参照、重量、および歴史の順序の増加をチェックした後に保存されます。歴史的 Comp ID は、削除された記録を参照することができます。Audio Take Group Section Anchors は、ユニークに解決し、グループを交差する必要があります。親取参照はサイクルなしでグループ内で解決しなければなりません; 構造および評価範囲のチェックの後、起源および評価メタデータが保存されます。節約はプレイバックをリリースしたり、歴史を追加したりしない。オーディオ・テイク・グループ認証のレポート `rendered-output-reuses-source-asset` 受付したコンピュータ出力がそのグループからの候補者資産を名付けるとき。曖昧な移行任務または不正確なフレーム、利益またはフェードの比較は、節約を防ぐ。オーディオ・テイク・グループ認証のレポート `transition-output-coverage` 移行を含む地域モードコンピュータが、そのソース選択肢を超える範囲の間隔または拡張がある場合。1 つのソース 選択の外部の移行ウィンドウの出力は、フレーム コレクション、利益および失敗のためにまだチェックされています。ウィンドウを横切る結果は、フードの方向と宣言された拡張が左または右の候補者をユニークに特定する場合にも比較されます。他の目的や欠けている結びつきは、検討が必要です。他の同伴構成には、別々のレビューが必要です。

同僚のレビューが書き込みをブロックすると、 `OstfpVelocityEditReviewError` 保存する → `SDK.UNSUPPORTED_FORMAT` 診断と追加 `reviews` マニフェストの順序で。各ページに書類が含まれています(`documentPath` / `document_path`役割と理由の検討。固定例で保存されたレンダー 05 adds `dsp-retained-render` 隣に `dsp-graph`」ブロックされた書き込みは編集パッケージを生成しない。

`inspectOstfpVelocityEditScope(source, limits)` / `inspect_ostfp_velocity_edit_scope(source, limits)` OSTFP 1.4 の制限された、読みのみ検査を実施します。パス `{ candidate: true }` 第三のタイプスクリプトの論点として、または `candidate=True` Python で OSTFP の候補者に正確なアーカイブアイデンティティ、マニフェストレベルを返す。 `packageReviewRequired` / `package_review_required` フラッグと同様の注文された同伴のレビューは、作家によって使用されます。アイデンティティを書き込み作業に移す。著者は独立して選択、オリジナルのスピード値、現在のアーカイブバイトをチェックします。

ベロシティ変更、音階の追加、ノート分割を依頼する前に、次の共通パッケージ検査を使います。ベロシティ専用APIと同じく、元のパッケージの識別情報、確認要否、文書ごとの理由を返します。パッケージを読むオプションは書き込み処理と揃えてください。書き込み前の処理に取得した識別情報を渡すと、途中で変更されたプロジェクトを拒否できます。選択範囲や提案内容は書き込み側で個別に検査されます。

```text
TypeScript / JavaScript  inspectOstfpToolsEditScope(source, limits, { candidate: true })
Python                   inspect_ostfp_tools_edit_scope(source, limits, candidate=True)
```

提案された編集を収集したホストの場合、保守的な保存流は次のとおりです。

```ts
const scope = await inspectOstfpVelocityEditScope(openedBytes, limits);
if (scope.packageReviewRequired || scope.reviews.length > 0) {
  showReview(scope);
} else {
  const edited = await writeOstfpNoteVelocities(
    currentBytes, scope.archiveIdentity, limits, target, selection, changes,
  );
  persistEditedArchive(edited);
}
```

ホストのレビューチェックを使用して、返還されたアーカイブを継続する際に、後で同期の変更に対処します。 `currentBytes` 読みました。

TypeScriptとJavaScriptでは、対象・選択したノートID・ベロシティの値・ZIP上限を `writeOstfpNoteVelocities` の呼び出し時点で取り込みます。Promiseが処理中に呼び出し元のオブジェクトを変更すると、その変更は次の呼び出しに反映されます。

<a id="generation-exchange-11-project-artifacts"></a>
### 1.1 プロジェクトアーティファクト

`inspectGenerationProjectArtifact(descriptor, source, limits)` / `inspect_generation_project_artifact(descriptor, source, limits)` プロジェクトアーティファクトの説明器を確認し、制限されたパッケージ検査の前にオリジナルの完全な OSTFP ZIP アイデンティティをチェックします。結果は、アーカイブのアイデンティティとパッケージ検査を別々に示す。URIは無関心です。 `verifyGenerationRequestMember(artifact, path, sha256, byteLength)` / `verify_generation_request_member(artifact, path, sha256, byte_length)` 保存されたメンバーは、独立した正確なチェックの後に返します。形状の誤り使用 `SDK.INVALID_STRUCTURE`・不適切な使用 `SDK.STALE_ARTIFACT`」これらのAPIは、アーカイブと選択されたメンバーのアイデンティティをカバーします。提出認証および候補依存の閉鎖が待っている。

`inspectGenerationSubmitBinding(message, maxMessageBytes, maxRequestBytes, projectSource, limits, requestPath)` そして、 `inspect_generation_submit_binding` デコードされたリクエストアイデンティティ、インラインのリクエスト JSON 値、独立して取得されたリクエストプロジェクトで正確に選択されたメンバーを確認します。結果は、オリジナルのメッセージと解読されたリクエストバイトを保存します。完全なリクエストスケジュールの有効化、同伴の選択、依存性の閉鎖はまだ待っている。

`inspectGenerationCandidateBinding` / `inspect_generation_candidate_binding` 確認された提出と予想される職業IDとの出版を関連付け、結果アーカイブと保存された候補者/申請者をチェックし、オリジナルの出版物、結果アーカイブ検査、順序、および保存されたコンテキストバイトの両方の順序を返します。順序の進歩、ナストショットの閉鎖と採用は別々の操作に残ります。

候補者も強制化 `baseContext` そして、 `outputContext` (`base_context`, `output_context` Python で) OSTFP の制限された検査として。スコアとオプションの生産ピンを検証し、先住民の生産/再生可能性の同伴を拒否し、未解決の知られている音楽資源の使用、外部資産、および必要な曖昧な文書を拒否します。出力選択、歴史だけの不透明なデータ、完全な過渡閉鎖はまだ有効化を必要としています。

候補者強制報告 `outputSelections` そして、 `missingRequiredOutputIds` (`output_selections`, `missing_required_output_ids` Python で)選択状態は、生産文脈における全プロジェクトまたは純粋な JSON Pointer 選択の解像度を説明します。必要なIDは、候補者の出力がそれらを名付けていない場合に特に欠けています。カバーと受け入れには追加チェックが必要です。

候補者 強制展示 `activeContextStatus` (`active_context_status` Python で)比較には、スコア、生産、表現およびポータブルDSPの説明と直接論理的資産関連が含まれています。 `match`, `mismatch` あるいは `unsupported`」それは、移行的な閉鎖または養子縁組の資格を確立するものではない。

提出義務は、保存されたリクエスト、選択された能力/オファーおよびベースコンテキストおよび暴露を解決します。 `baseContext` そして、 `activeContextStatus`」候補者も強制化 `baseContextStatus`音楽・ステータス対サミットベースの比較。Python は snake_case の名前を使用しています。

出力選択の証拠は、 `coverageStatus` (`coverage_status` Python で) `corroborated` 完全な主張をカバーし、合致のグラノラリティ、欠陥なし、選択、宇宙およびカバーされた連合のための平等に解決されたセレクターセット。他の主張は `unverified`」この証拠は、音楽の質や受け入れを表すものではありません。

出力選定証明書は、 `entities`」Core Track と Section の参照は、所有者がいない場合にのみ解決され、関連する ID がスコア コレクションでユニークである場合。欠けている/曖昧な参照は解決されず、他のエンティティタイプまたは所有者のスコープはサポートされていません。カバーは、指標とサポートされたエンティティの平等に解決された混合物をコロボラ化することができます。

出力選定証明書は、 `ranges`」ポジティブなソース・チックの間隔は、宣言されたタイムライン期間に対してチェックされます。パフォーマンスチックの間隔は、世界的な計画時計に「訪問」と呼ばれる内部に適合する必要があります。フレームドメインとポイントアンカーはサポートされていません。

ソースフレームは、フォーマットタグ1、1または2チャンネル、サンプルごとに8/16/24/32ビットを含むRIFF/WAVE統合PCMオーディオソース資産をサポートしています。SDKは、フレームの範囲をチンクサイズから引き出し、調和をブロックし、生産宣言をチェックします。この操作は、サンプル値をデコードまたは提供しません。他のフォーマットやポイントアンカーはサポートされていません。

展覧会 `scopeAnchors` (`scope_anchors` Python では、ゼロ長さの入力の証拠を含む。ソースティック、パフォーマンスティック、およびサポートされた完全なPCM WAVフレームオフセットは、ベースコンテキストとその調整範囲内で書面可能な入力/継続的なターゲットでのみ解決されます。最終枠の限界はポイントとしてサポートされます。ゼロ長さの候補者の出力はまだ解決されていない。

コア・プロダクション・エンティティ・レジストリは、候補生産の選択証明書にサポートされています。Nested Core リファレンスは登録所有者を必要とし、複数の entity ID は未解決となります。生産参照は、同じ文脈で保存された同伴を使用します。モデル、ノターション、オーディオドメインはサポートされていません。

候補者選択証明書はまた、登録されたモデル、ノターション、オーディオのエンティティタイプを 1.0.0 ブランドプロファイルで解決します。Notation は共有 ID 名称スペースとオプションの notation ドキュメント所有者を使用します。オーディオオペレーティングアイデンティティは編集プランに分類されます。決議には存在と所有者の契約が定められ、移行依存と執行は分離される。

応募者・応募者展示 `resourceBindings` (`resource_bindings` Python で) サポートされた明確な Generation リソース フィールドのために。それぞれの発見は、そのJSON Pointer と ID を提供し、レポートは結びついた、無結びついた、または未解説され、結びついたエントリーに変えられないバイトを暴露します。結果は、直接の参照とそのマニフェストの結びつきをカバーします。

リソース接続には制限パラメーター、継続性状態、選択されたエンジンの構成と環境が含まれます。☆ ☆ ☆ ☆ `source` フィールドは、各指標の根を特定します。 `request`, `candidate` あるいは `companion`.

候補者選挙が展示 `audioDependencies` (`audio_dependencies` Python では、登録されたオーディオモデルリンクを参照します。検索は、ソース、フィールド、ターゲット、および解像度の状態を特定し、操作のための編集計画IDを所有することも含まれます。旅行には、選択された業務と登録されたナストソースと資産リンクが含まれています。Snapshot 検索はローカルであり、繰り返しスコットされたノードが一度訪問されます。証拠リンクとクロスプロフィール依存症は不完全です。

出力選定展示 `scoreDependencies` (`score_dependencies` Python では、サポートされたモデルとノターションのリンクのために。それぞれの入力は、ソース、フィールド、オプションアレージインデックス、およびタップされたターゲット解像度を特定します。繰り返しのモデルまたはノタションノードは、出力ごとに1回通過します。発見は、SDKによって実施された登録フィールドをカバーしています。

スコア依存の証拠はまた、登録されたノートフィールドに従います。フィールド名には、ナストされた場所が含まれています。 `grace.anchorEventId` そして、 `harmony.coreRefs`.

オーディオ依存症の発見は、 `targetDomain` (`target_domain` Python で)オーディオオブジェクト `relatedEntities` そして、 `musicalObjectId` 同じ生産文脈に反対する。解決されたモデルとノートリンクは、依存性の結果をスコアするのに役立ちます。

オーディオ依存の証拠はまた、宣言されたソース、レンダー入力、レンダースコア、エンジン構成SHA-256ピンとマニフェスト関連アイデンティティを比較します。発見は、予想および実際のSHA-256値と返品をもたらすことができます。 `digest-mismatch` 矛盾について。波形分析や再構築測定は行われていません。

サポートされたスコアとオーディオ依存のリンクは両方向に横断されます。訪問された識別子と所有する操作IDは、通路を通して出力ごとに保存され、クロスプロフィールサイクルが終了し、発見がソースの端を維持します。

`validateGenerationCandidate(binding)` / `validate_generation_candidate(binding)` 検査された候補からローカル診断を返します。 必要な出力、コンテキスト予測の問題、リソースバインディング、出力選択およびカバレッジの検索、および未解決の依存関係を含みます。 ザ・オブ・ザ・ザ・ [安定した診断契約](../examples/sdk/generation-validation/README.md#validation) コード、重度、所有者、注文、ゼロベースの証拠の参照を修正します。 証拠のインデックスは、関連する保存された結果に対処します。 診断なしの結果は、これらのチェックにスコープ付けされ、採用を認めません。

`inspectGenerationSubmission` / `inspect_generation_submission` 検証されたサブスクリプションに提出回答を結びつける。 `inspectGenerationJobState` / `inspect_generation_job_state` 完全な状態を保存された現在のスナップショットと比較し、先進、ステールまたは再生、保存バイトを返します。候補者アーティファクトのコロボレーションと歴史的連続紛争の追跡はまだ待っている。

`correlateGenerationCandidate` / `correlate_generation_candidate` 検査を受けた候補者と保留された雇用状態との比較。それはリストまたは待っている仕事の状態を返し、仕事、正確なリクエストと出版の紛争を検出します。同じ候補者の事前配達は、不可変な候補者価値と結果アーカイブチェックのために提供することができます。

`inspectGenerationStatusReply` / `inspect_generation_status_reply` Status Request と Job State 回答を結び、元のリクエストを保存し、スナップショットを受け取ります。仕事のスナップショットは、選択的に有効化された進歩を示す; 同じ段階で継続的に提供されたレコードは、単位と総を維持し、完成した単位を減らすことはできません。

`inspectGenerationCancellationReply` / `inspect_generation_cancellation_reply` キャンセルとキャンセルに関連しています。それは、要求と受信のスナップショットを保存し、要求された、すでにターミナルおよび拒否を有効化し、仕事の状態と同じ進歩、ストールおよび再生ルールを使用します。

`inspectGenerationJobHistory` / `inspect_generation_job_history` 順序で保存されたスナップショットを確認し、平等な配達が崩壊し、段階の歴史をチェックし、提供された出版物と関連付けています。現在の候補者のIDを提供された出版証明書なしで報告し、保存されたオリジナルの封筒を保存します。

`inspectGenerationCapabilities` / `inspect_generation_capabilities` 発見の封筒を保存し、関連付けます。 `correlateGenerationOffer` / `correlate_generation_offer` 広告された容量を凍結したサブスクリプションと比較し、選択されたオファーの機能、モード、および計算をチェックします。フィルターされた欠陥は未確認です。広告は、就職を受け入れることから分離されています。

`compareDraftVisitDurationLimit` / `compare_draft_visit_duration_limit` で草案の10進比較を明示的に選択します。OSTF 5.4.0、6.0.0-draft.1、または候補6.0.0のScore JSONの原本バイト列と、次の項目を含む選択済みOfferオブジェクトのJSON原本バイト列を渡します。 `maxDurationSeconds`」バイトの天井は両文に別々に適用されます。選択した半開い範囲は、単一の最終訪問に含まれる必要があります。そのスタートは、計画的なパフォーマンスティック軸にあり、前回の訪問の長さを通常の順序で含みます。スコアが無視するとき `timeline.duration`最終的な Visit ソースの範囲が比較ウィンドウを定義します。宣言された期間は有効であり、源の範囲を結びつける必要があります。訪問が複数のセクションを選択する場合、比較は著者によって使用されます。 `sourceSectionIds` 各セクションで独立してソースペースを注文し、適用します。結果は `within-limit` あるいは `incompatible`」この API は寿命のみを評価します。発見、能力のアイデンティティ、およびサミットコロボレーションは上記のGeneration ExchangeインスペクションAPIを使用します。

`compareCandidateSourceDurationLimit(scoreBytes, offerBytes, maxDocumentBytes, { startTick, durationTicks })` そして、 `compare_candidate_source_duration_limit(score_bytes, offer_bytes, max_document_bytes, *, start_tick, duration_ticks)` 6.0.0 スコアの Source Tick 軸を使用します。ポジティブ・長さ半開い範囲は、その明確な範囲に合わなければならない。 `timeline.duration`」この範囲内のBPMの変化は、正確な十数値の合計を分割します。欠けている限界または欠けている効果的なスピード収益 `SDK.UNRESOLVED_RESOURCE`」128 インタバルと 2048 ビットのアリスメティック ラインは、ソース ティック ラインにも適用されます。

`await compareCandidateFrameDurationLimit(archiveBytes, limits, offerBytes, maxDocumentBytes, { assetId, startFrame, frameCount })` そして、 `compare_candidate_frame_duration_limit(archive_bytes, limits, offer_bytes, max_document_bytes, *, asset_id, start_frame, frame_count)` OSTFP 2.0.0 生産資産の候補者の時計を使用します。ドキュメント・ローカルIDと半オープン範囲を無効に記入します。パッケージリーダーは、結合をチェックし、消化します。RIFF/WAVE レーダーは、製造宣言に対してフレーム数、チャンネル、サンプルレートをチェックします。比較では、フレーム数とソースサンプル率の割合を減らし、文字通り十数値の限界を使用します。未解決のID、矛盾するPCMメタデータ、または範囲外のエンドポイントの収益 `SDK.UNRESOLVED_RESOURCE`」サポートされていないオーディオコードの収益 `SDK.UNSUPPORTED_FORMAT`」パッケージ検査のエラーが広がります。

```ts
const status = compareDraftVisitDurationLimit(scoreBytes, offerBytes, 100_000, {
  performancePlanId: "plan", visitId: "visit", startTick: 0, durationTicks: 960,
});
```

```python
status = compare_draft_visit_duration_limit(
    score_bytes, offer_bytes, 100_000,
    performance_plan_id="plan", visit_id="visit", start_tick=0, duration_ticks=960,
)
```

他のスコアフォーマットまたはバージョンアップ `SDK.UNSUPPORTED_FORMAT`」未解決の訪問範囲または欠けているスタートペースが上昇する `SDK.UNRESOLVED_RESOURCE`」欠けているか不適切な限界の増加 `SDK.INVALID_STRUCTURE`」バイトまたはインターバル数制限を超える `SDK.RESOURCE_LIMIT`正確なアリシュメティックの限界を超えて、 `SDK.NUMBER_RANGE`」オリジナルの数値トークンを使用して、その十数値を保存します。

`inspectGenerationDiagnostic` / `inspect_generation_diagnostic` 世代交換の診断通知を読み取る。 `inspectGenerationClientJob` / `inspect_generation_client_job` 調和した歴史と提供された診断通知を返し、オリジナルのバイトを保存します。仕事IDなしの通知は、いかなる仕事にも隠されず、州の進歩には提供されたスナップショットが必要です。

オファーの関連性には、不適切なコンディションタイプ、出力タイプ、グラノラリティ、正確なオーディオフォーマット、編集方法および機能バージョン、および制限タイプのためのJSON Pointerの発見が含まれます。必要な発見の収益 `incompatible`優先順位は独立して見える。これは、エンジンによる履行ではなく、宣言された機能をチェックします。

関連性の返品 `resourceIds` (`resource_ids` Python では、エンジン構成および環境リソースが凍結されたサミットに結びついていることを広告します。発見は、参照記述が欠けていることを否定する。関連性は、種類、メディアタイプ、消化器およびバイトの長さを比較し、同じアイデンティティのための異なる位置を可能にします。

オファーの発見は、未確認の声明と不一致を区別します。言語は、例に敏感なタグマッチを使用します。長さ比較は、既存の全プロジェクト、単一ソースチック、最終訪問、および十分なタイミング証拠を備えた完全なPCM WAVフレームスコープをサポートします。カスタマイズされた制限サポートは、名付け機能を未確認に残します。

`GenerationSubmissionLedger` 登録は、ホスト承認された申請のためのサインリンクを提出します。それは、オリジナルのリクエストを使用して、地元の受け入れ、再生または紛争の決定を返し、アーカイブアイデンティティを要求します。記憶状態は、状態の喪失後の持続可能な名称スペースを表すために使用されるべきではありません。

主催者レジャーが発表 `checkpoint`, `restore`, `expire` そして、 `markStateLost` (Python) `mark_state_lost`)チェックポイントバイトには、名称スペース、指紋、アライアス、終了マーク、国家損失旗が含まれています。ホストは持続可能な保存および回復を提供します; このチェックポイントだけでは、仕事のスナップショットや候補バイトが含まれていません。

`saveGenerationProviderCheckpoint` / `save_generation_provider_checkpoint` 検証および編集されたレコードを一つ、レジャーおよびすべての活発な雇用証明書を含む。 `restoreGenerationProviderCheckpoint` / `restore_generation_provider_checkpoint` 正確なソースメッセージやZIPをリクエストし、リストされていない出版物を拒否します。代替はまた、モノトニックな歴史、保存されたアイデンティティ、変えられない出版物、および正確に予想される持続可能な修正に対して終了をチェックします。

`commitGenerationProviderSubmit` / `commit_generation_provider_submit` 予想されるストレージ修正に対して承認された提出を記録し、承認または再生の包装を確認された書き込みの後にのみ返します。拒否は、新しい仕事なしで電線反応をもたらします。紛争と未知の結果は、答えをもたらさない。欠席の修正は、明確に新しいストレージ名スペースを提供するためです。

`commitGenerationProviderCandidate` / `commit_generation_provider_candidate` 候補者と次の実施職の状態を予想される一つの修正で定めます。過去に発表された不可変な候補者は再演できる。新鮮な出版物は、書き込みが確認された後にのみ電線バイトを返します。

`respondGenerationProviderJob` / `respond_generation_provider_job` Status Request and Cancel for the requester authenticated by the host. ホストによって認証されたリクエストの状態およびキャンセルを処理します。保留状態を提供し、先行者を診断し、承認する前に最初の許可されたキャンセルリクエストを実施します。繰り返しの要請はその順序を維持します。

`commitGenerationProviderJobState` / `commit_generation_provider_job_state` 信頼できる従業員の次の完全なスナップショットを確認し、実行します。既存のキャンセルおよび候補会員権を保有し、ノーオップ増加および最終再編を拒否し、オリジナルの雇用状態を確認された手紙または同等の再編のみに暴露します。

ステータス回答 検査の展示 `replyBinding` (`reply_binding` Python で)返信 ID が付属する `message-id`● 無返信 ID が与えられます。 `job-and-cursor` 仕事の後、要求消化とクルサーチェック。提供された不適合IDは拒否されます。

`inspectOstfpMigrationSource` / `inspect_ostfp_migration_source` 正確なZIPとそのアイデンティティ、物理的なメンバーパス、プロフィールおよび資産申告、および移住ブロッカーを保持します。マニフェスト 1.4.0 / スコア 5.4.0 メンバーを結びつける証拠を宣言された単なる記録から別々にサポートしたラベルです。この API はターゲット形式のアーティファクトを生成しません。

`planNativeOstfpMigration` / `plan_native_ostfp_migration` 検査報告書を承認し、プロジェクト1の有効性、オリジナルのアーカイブ、その歴史的アイデンティティ、提案されたターゲットバージョンおよびブロッカーの両方を返します。例えば、ベースライン例10は、 `draft-companion-unsupported` それぞれの追加マニフェスト・ドキュメントについて。適用性は、プロジェクトプランナーにのみ適用され、変換されたバイトを生成しません。

`matchesMigrationHistoryMember` / `matches_migration_history_member` 結びつきの比較 `ByteSequence` SHA-256 と byte の長さを使用して予想されるアイデンティティを有する。TypeScript は約束を返します。マニフェスト構造、道路衝突、歴史参照は別々の認証を必要とします。

`validateNativeOstfpHistory` / `validate_native_ostfp_history` パルセッド・プロジェクト1 マニフェスト、ZIP メンバーの名前のバイトに限定された地図、および以前解決されたアクティブメンバーのパス。認証された歴史入力とオプションソースIDを返します。保存名、ユニコード衝突キー、正確なメンバーのアイデンティティ、およびソース参照をチェックします。 `project` 入り口通話者はZIPとアクティブマニフェスト認証を提供します。APIは、内蔵プロジェクトを開くことはありません。

`inspectNativeOstfpDraft` / `inspect_native_ostfp_draft` これらのチェックは、制限されたZIP検査、プロジェクトコアメタデータ検査、および相続地元の資産および強制検査と組み合わせます。サポートされた生産を受け入れる `0.8.0-draft.1`, 表現および携帯 DSP `1.1.0-draft.1` 仲間たち移行は、スコアピン、プロダクションピン、およびマニフェストの説明をそれぞれ更新します。検査は、正確な外部、スコアおよび歴史バイトを保持し、歴史レポートを明らかにします。

`migrateOstfpToNativeDraft` / `migrate_ostfp_to_native_draft` オリジナル 5.4 パッケージ バイトと OSTFP 制限を受け入れる。資格とスコア・ソングの参照をチェックし、地元の資産バイトを保存し、オリジナルのZIPを歴史に保存し、保存されたZIP32出力を再開します。計画、正確な生産バイトとアイデンティティ、およびプロジェクト検査を返します。移住を要求する前に、個々のブロッカーとその位置を取得するためにプランナーを使用します。

ベースライン DSP 例 04 と 05 は、バイト・フォー・バイトで運ばれた選択肢の著作された例文書でこの API を実行します。Example 05 はまた、選択した保存されたオーディオ関連性を保存し、移行後に同じオーディオバイトを解決します。

ベースライン 表現例 03 は、著作された提案と紛争報告書を保存します。移行は、スコアの音楽価値観とレポートコンテンツを無効に残しながら、解釈、マッピングおよびライン参照をチェックします。

`inspectDraftHistoryProject` / `inspect_draft_history_project` 検証されたプロジェクトパッケージ、1つの歴史IDと独立したZIP制限を取ります。歴史的な OSTFP 1.4.0 プロジェクトでは、歴史の入力、ベースライン移住ソースの記録、および生成音楽または再生性プロフィールの声明を返します。アクセスドキュメントバイトおよび資産関連は、利用可能なときに返還された歴史検査を通じて行います。この操作は、申請を再編したり、候補者を採用したり、証拠を再編したりしない。

`authorDraftEvidence` / `author_draft_evidence` プロジェクトはSTFPバイト、ZIPの制限、新しいID、タイプ、およびオプションでプロジェクト歴史IDを提案します。JSON 互換性のある外部リンクを返し、現在のパッケージおよびスコアアイデンティティを含み、要求された場合に別々の歴史的アイデンティティを返します。A `reproducibility-claim` 始まる → `assertion: "unknown"`.

`attachDraftPackageEvidence` / `attach_draft_package_evidence` OSTFPのメンバーとして、世代の文脈または未知の再生可能性の主張を追加し、結果を再開します。内蔵の主体は現在のマニフェストに対してチェックされ、証拠の2つの説明者を削除した。内蔵証明書を追加する前に、他のアクティブな文書、資産および結合を設定します。

`replaceDraftPackageTitleAndReissueEvidence` / `replace_draft_package_title_and_reissue_evidence` マニフェストのタイトルとその影響を受けた内蔵証拠のみを変更する。既存の証拠の役割ごとに新しい、ユニークなドキュメントIDを提供します。結果には、オリジナルのZIP、再開出力ZIP、古い証拠ビット、およびそれぞれの代替アイデンティティが含まれます。

`replaceDraftScoreTitleAndReissueEvidence` / `replace_draft_score_title_and_reissue_evidence` 代わりに編集 `song.title`アップデートは、同伴のピンと影響を受けた証拠をリリースするためにサポートされています。復帰路線を報告する。パッケージに埋め込まれた証拠がない場合に、空のIDマッピングを提供します。アクティブなセッションまたは証拠を伴う同伴で、別々のレビューを必要とし、作業をブロックします。

`setDraftScoreSubtitleAndReissueEvidence` / `set_draft_score_subtitle_and_reissue_evidence` タイトル編集者と同じ論点を受け入れる、サブタイトルストリックまたはゼロ / なしで。シートがサブタイトルを追加または置き換え、ゼロ / なしがそれを削除します。スコアタイトルとサブタイトルの編集は、保存されたレンダーなしでオーディオモデルを保存します。保存されたレンダーを持つパッケージの場合、マニフェストタイトルエディターはスコアとプロダクションのバイトを保持し、証拠を無効にする。また、埋め込まれた証拠がない場合に空のIDマッピングを受け入れる。

Score タイトルまたはサブタイトル エディションには、適切な保存されたレンダーが含まれ、明示的に通過します。 `{ reissueAudioRenders: true }` タイプスクリプトまたは `reissue_audio_renders=True` Python で結果は `renderHistoryId` OSTFPの正確な事前編集プロジェクトを特定します。新しいレンダーレコードはその歴史にリンクし、出力バイトを保存します。利用 `inspectDraftHistorySnapshot(view, historyId, limits)` / `inspect_draft_history_snapshot(view, history_id, limits)` 別々のZIP制限で開く。

`verifyDraftAudioRenderScoreEdit(view, renderId, historyLimits)` / `verify_draft_audio_render_score_edit(view, render_id, history_limits)` 選択したスコアメタデータのリリースを事前に編集されたスナップショットに対して確認します。それは、レンダーIDと歴史的および出力バイトのアイデンティティを返します。 `validateDraftAudioRenderScoreEdits(source, limits, historyLimits)` / `validate_draft_audio_render_score_edits(source, limits, history_limits)` 単一の限定歴史で宣言されたリリースを監査し、メンバーパスとJSON Pointersをレポートします。これらのAPIは、編集ステップを1つ検証します。

`inspectDraftAudioRenderProvenance(view, renderId, limits)` / `inspect_draft_audio_render_provenance(view, render_id, limits)` 結果は、順次のスコア編集と移行を通じて選択されたランダムを追跡します。ストーリーごとに ZIP 制限を提供し、合計ホップ、アーカイブ ビット、拡張 ビット 制限を追加します。結果は、確認されたホップ、歴史のバイトの使用、および状態を報告します。 `baseline`, `unlinked` あるいは `incomplete`」不完全な結果には、失敗したホップインデックス、レンダーID、診断位置が含まれています。積み重ねのアーカイブバイトは、認められた歴史ZIPを数え、積み重ねの拡張バイトは、開いた歴史メンバーバイトを数える。すでに開かれたスタートパッケージは、これらの歴史予算の外にある。

`verifyDraftEvidence` / `verify_draft_evidence` プロジェクトパッケージバイト、ZIP制限、受信UTF-8証拠バイト、独立した証拠バイト制限を取る。それは、パッケージから正確に受け取った文書と再生された結合を返します。パッケージ、スコア、歴史のアイデンティティ、または主張が不適切に確認されない。

`authorDraftGenerationRequest` / `author_draft_generation_request` プロジェクトパッケージバイト、正確な生成コンテキストJSON、ドキュメント制限、新しいリクエストID、指示と半開いたスコアティックの間隔で1つのコアトラックを受け入れる。 `verifyDraftGenerationRequest` / `verify_draft_generation_request` 正確に受け取ったリクエストバイトと確認された結合を返します。コンテキストバイトや時計を変更すると、検証が失敗する。

`authorDraftGenerationOutcome` / `author_draft_generation_outcome` 検証された要請を別の生産パッケージと文脈に結びつける。 `verifyDraftGenerationOutcome` / `verify_draft_generation_outcome` 収益バイトと再計算された結合を返します。APIsは、パッケージ/コンテキストカップルと正確なリクエストバイトの両方を必要とします。検証の範囲はアーティファクトアイデンティティです。編集範囲の検証と採用には、別々の操作が必要です。

`verifyDraftGenerationNoteScope` / `verify_draft_generation_note_scope` 結びついた結果を確認し、その後、スコアのみの違いをチェックします。それは追加、削除および更新したシンプルノートを要求されたトラックとティックの間隔内で報告します。注記のスパニー `[320,560)` 拒否されたA `[0,480)` 要請。結果は、他のパッケージメンバーの違いを確認したり、候補者を受け入れることもできません。

`verifyDraftGenerationPackageScope` / `verify_draft_generation_package_scope` また、パッケージメンバーセット、マニフェスト値、正確な同伴の消化回結、変更されていないメンバーのアイデンティティをチェックします。ノートの変更、リバウンドパス、結果バイト、そしてその後の条件付き採用作業のための正確なベースと候補者のアイデンティティを返します。

`initializeDraftAdoption` / `initialize_draft_adoption` 検査された現在のプロジェクトを未使用のチェックポイント名スペースにのみ挿入します。 `readDraftAdoption` / `read_draft_adoption` 既存のZIPおよび養子縁組の収入を返します。 `adoptDraftGenerationCandidate` / `adopt_draft_generation_candidate` 安定した採用ID、パッケージ範囲検証と限定チェックポイントストアと同じ入力を取得します。それは原子的にZIPと受信を公開し、同じ前の受信またはレポートを再現します。 `conflict` あるいは `unknown`」既存のSQLiteチェックポイントアダプターは、ストアを提供することができます。

対象の [採択案例](../examples/sdk/draft-adoption.md) TypeScript を使用してチェックポイントを作成し、発行された ZIP と JSON バイトを使用して Python から同じ採用を再編します。

`authorDraftSessionSnapshot` / `author_draft_session_snapshot` 著者は、準備された修正ゼロのスナップショットをSTFPプロジェクト、当局参加者のID、最終的なパフォーマンスプラン、選択した訪問から作成します。 `verifyDraftSessionSnapshot` / `verify_draft_session_snapshot` スコアと訪問の接続を有効にし、受信したスナップショットビートを保存します。確認結果には、 Visit ordinal によって注文された Visit Segments (Python: visit_segments) が含まれています。各行は Visit ID とすべてのソースおよびパフォーマンスのスタート ティックおよびセグメント 期間を、著名なソースの順序でリストします。Snapshot と Event ワイヤー フィールドは変わらない。APIsはプレイバックや正確な参加者をスタートさせない。

読み取る `anchor` 選択した訪問の出発位置。利用 `visitSegments` あるいは `visit_segments` スコアに戻るパフォーマンス時計のタックをマップするには、セクション間でジャンプした後も含まれます。セグメントは半開口の間隔をカバーする `performanceStartTick` を通して `performanceStartTick + durationTicks` (独占)セグメント内のチックの場合は、その割引を追加します。 `performanceStartTick` に `sourceStartTick`.

スタンダード スコア バイト、使用 `inspectScorePerformancePlanRoute(source, maxBytes, planId)` あるいは `inspect_score_performance_plan_route(source, max_bytes, plan_id)`」結果には、計画ID、デフォルト実現、訪問開始、すべてのプロジェクトセグメント、および `visitParts`」両方の入力ポイントは、Core 5.4.0 とCore 6.0.0 をサポートしています。各部品リストは、その訪問内の著作命令に従います。役割過剰はタイミングのみを置き換えることができます。 `playingRole` 同じトラックで、訪問ソースセグメントを交差する方向。質問は、無視され、明示的に空っぽの代替リストを保存します。

5.4 検証されたまたは候補の OSTFP 検査、電話 `inspectPerformancePlanRoute(planId)` あるいは `inspect_performance_plan_route(plan_id)` 確認されたスコアメンバーについての同一レポート。内容パッケージは変わらない。呼び出しは、生産または準備されたセッションを提供する必要はありません。

```ts
const verified = await verifyDraftSessionSnapshot(packageBytes, zipLimits, snapshotBytes, 4096);
const visit = verified.visitSegments.find(row => row.visitId === verified.anchor.visitId);
for (const segment of visit?.segments ?? []) {
  console.log(segment.sourceStartTick, segment.performanceStartTick, segment.durationTicks);
}
```

```python
verified = verify_draft_session_snapshot(package_bytes, zip_limits, snapshot_bytes, 4096)
visit = next(row for row in verified.visit_segments if row["visitId"] == verified.anchor["visitId"])
for segment in visit["segments"]:
    print(segment["sourceStartTick"], segment["performanceStartTick"], segment["durationTicks"])
```

`attachDraftSessionSnapshot` / `attach_draft_session_snapshot` 準備済みのスナップショット説明器と正確なスナップショットメンバーを OSTFP プロジェクトに追加します。新しいドキュメントIDと未使用のZIPパスポートを提供する `session/prepared.json`」この機能は、再開した後、改訂されたZIPを返し、内蔵のスナップショットを再確認します。

原住民のプロジェクトパッケージの読者は、生産、表現およびDSPの根とスコアピンフィールドセットを相続的にチェックします。それはまた、無期限の生産チャンネルの順序と文書IDをExpressionとDSPに必要とします。

原生のプロジェクト コア読み込みは、タイムラインフィールドセット、セクション Tick 制限、ペース範囲、メーター 値、および追加の beat-group 金額をチェックします。パッケージリーダーはまた、生産チャンネルをチェックし、フィールドを送信し、トラックチャンネルのためのコアトラック接続を解決します。これらのチェックは、共有コアリーダーを介して独自のパッケージデザインスコアに適用されます。

プロジェクトコアリーダーはまた、基本的なトラック、クリップ、ノートフィールド、独占的なピッチ/サウンドスロット選択、サウンドスロット参照、ノートMIDIランジをチェックします。ネガティブ・クリップ・ローカル・ノートとMIDI・イベント・スタートセットは、絶対のスコア・スタートセットが非ネガティブである場合に保存されます。読者は論理的なMIDIバス、リリックと音声の所有権、フォネームと曲線のターゲット、およびリリック、音声とコアの声明をチェックします。完全なMIDIメッセージの認証と音声曲線評価は別々に残ります。

プロジェクトの読者はまた、ノタションの所有権と選択されたクロス参照、およびインターチャンソースグラフとリソースの消化をチェックします。包装された保存されたソースと不透明なフラグメントは、正確なコアリソースの結合を必要とします。読書は、参照されたURIやソースロケーターを評価するものではありません。

マッピングまたは推定された交換ターゲットおよびノートの配置ターゲットは、ドメイン、タイプ、IDおよび適用される所有者によって解決されます。スタンダードインスペクションは、生産団体を包装された読者に渡します。ノート イベント エディング と 正確な 合理的な 測定 アンカー は 再生または スコア ノート を 編集 せずに チェック されます。

プロジェクトリーダーはまた、ノタションイベントの範囲と恩恵・アンチャーサイクルをチェックし、提案または確認された音楽モデル関係の最終点を解決します。時計所有権、PPQ、サンプルレート、最終計画の出来事、および合理的なタイムマップアンカーの減少が厳しく増加していることがチェックされています。拒否され、固く、矛盾する関係は、その元のバイトを保有します。インスペクションはタイムマップを評価したり、エクストラポレートしたりしない。

OSTFP 5.4 では、OstfpAudioModel(ソース、制限)または_ostfp_audio_model(ソース、制限)を有効にします。結果範囲はostfp-5.4オーディオモデルです。追加の有効なレンダーソースピンは、必要な依存性閉鎖を伴うことができます。ピン消化不適合は SDK.STALE_ARTIFACT を使用します。サポートされたカップルの外のデルタレイアウトを含むいくつかのプロトタイプ検査制限は、SDK.UNSUPPORTED_FORMAT を使用します。空っぽのリストとは、実施されたチェックが発見を生み出さなかったことを意味します。見る The [OSTFP オーディオモデル例](../examples/sdk/ostfp-audio-model.md).

プロジェクトパッケージの読み手は、オーディオモデルソース、オブジェクト、波形、曲線、STFTマスクおよび曖昧な表現サブセットをチェックします。ソースSHA-256と結びついた生産資産と比較し、フレームとチャンネルランジをチェックします。正確なオーディオ資産は、下のオーディオ資産を通じて利用可能である。 `resolveResource`」DraftAudioModel(ソース、制限)または validate_draft_audio_model(ソース、制限)を使用して、生産メンバーパスとJSON Pointersでオーディオモデルの発見を報告します。Core 6.0.0 の候補者 OSTFP 2.0.0 では、使用する `validateCandidateAudioModel(source, limits)` あるいは `validate_candidate_audio_model(source, limits)`」STFTの支払い負荷の発見は、代表団に指摘 `assetId` マスクや `stft/windowAssetId` ウィンドウのために。認証器は、独立したプロキシ、解体および編集作業の故障を収集します。不適切なソース、分析、オブジェクト、表現または編集作業のデファーは、依存するデファーをチェックします。認証は独立したレンダーをチェックし続ける。DeferredRenders(Python の Deferred_renders)の各エントリーは、Deferred Render を特定し、BlockedBy (Blocked_by) で最初のブロック診断を実行します。直行検出の失敗は診断に現れます。他のパッケージ検査エラーは、SDKエラーを引き起こします。分析範囲、仮説の選択、推定オブジェクトリンク、タイプ化された関連するエンティティ、オブジェクト線形が検証されます。オーディオ作業は、彼らの名付け編集計画の範囲内で解決します。サイクルまたは欠けているオブジェクト、分析または編集計画の先駆者は、依存するレンダーを排除します。スーパーセッションリンクは歴史的アイデンティティを保存し、アクティブなプランの入力声明を明確に残します。準備された計画は、利益、フィッチ・シフト、フォーマン・シフト、逆転、タイム・ウォープ、代替、フィッチ・クルーブ、利益・クルーブ、スペクトル・マスク、エンジン・オペレーティングの確認をサポートします。読者は、プロセッサの声明と行動特定の要件を保存し、保存されたパラメーターとエンジン構成ピンをチェックします。サポートされていない読書要件は、保留ポリシーの下でのみ受け入れられます。それは曲線源とユニット、STFTテネザーサイズ、負荷バイト、コエフェンダーの限界、および関連するデータパインをチェックします。読者は、ターゲット仮説、ワルプアンカー、代替サンプルレート、および保存されたソース依存を確認します。未解決の計画は、明示的に記載されている欠けているオブジェクトIDを保存します。解決されていない計画の売り手は、地域の変動自動化なしに変動された通常の生産地域を必要とします。アクティブに保存された代替出力は、沈黙の覆われた地域と完全な結合出力選択を必要とします。デルタ出力は、宣言されたサンプルネットワーク上の合致先住民オリジナル、ユニット出力得点、出力欠陥なしを必要とします。Playback and Performance Visit inspection recheck は、要求された Tick で選択を表します。シグナルサミットと全ビザ検証はまだ待っている。レンダーレコードは、現在のスコア、プランのオーディオ入力依存点、生産地域に対してチェックされます。読者は、ローカルに参照されたエンジン構成の結合と宣言されたハッシュをチェックします。Render dataInputs は、レンダーエンジンによって使用される構成とその計画に基づく分析によってピンする必要があります。読者は、アフィン・プロキシ・コーディネート、直接母親線形、チャンネル・マトリックスの次元を確認した。分析を消費するレンダーは、両方のソースをピンにする必要があります。解体検査は、解釈および波形の参照、サンプル率、選択チャンネルマトリックス、残留ユニーク性、生産者再建証明書および結合非線形プロセス資産をカバーします。設計移行は、プロトタイプのチェックが通過したときに保存されたレンダーなしでベースラインオーディオモデルドキュメントをサポートします。オーディオモデルのトークン、結合資産、正確なソースZIPを保存します。保存されたレンダーはデフォルトでレビューが必要です。TypeScript で { reissueAudioRenders: true } または reissue_audio_renders=True で Python で、互換性のあるレコードの再編を要求します。新しいレンダーレコードは、スコアのプロジェクトを結びつけ、保存出力のみを宣言し、正確な歴史的なZIPでオリジナルのレコードを参照します。verifyDraftAudioRenderMigration(見る、レンダーする、歴史の限界)または verify_draft_audio_render_migration(見る、レンダーする、歴史の限界)を使用して、正確な移住源に対して選択されたリリースをチェックします。検証人は、移行出力スコアと生産アイデンティティとチェックされた生産結合を比較します。旧と新のレンダーIDと歴史と出力バイテのアイデンティティを返します。「DraftAudioRenderMigrations(ソース、制限、歴史制限)」または「Draft_audio_render_migrations(ソース、制限、歴史制限)」を有効化して、一つの通話で発表されたすべての旅行を検証します。結果は、メンバーパスとJSON Pointersで確認された記録と診断をリストします。アクティブ OSTFP を開く構造エラーは SDK エラーを引き起こします。PCM、プロキシ処理、オペレーティング実行および再生に対する再構築の測定はまだ待っている。

`evaluateDraftCoreTimeMap` / `evaluate_draft_core_time_map` そして、 `evaluateDraftOstfpTimeMap` / `evaluate_draft_ostfp_time_map` 明示的に選択された有効な地図を、合理的な入力の減少を使用して評価する。彼らはソースとターゲット時計IDとTypeScriptとしての正確なコーディネートを返します。 `bigint` パイロットまたはPython `Fraction`」両端点も含まれています。地図と外線のコードは拒否されます。パッケージ API でオーディオ時計を含む地図を評価します。

`verifyDraftSessionLifecycle` / `verify_draft_session_lifecycle` 準備されたスナップショットを確認し、制限されたスタート、注文された訪問変更、停止イベントに続きます。それは、通話者認証の権限IDを必要とし、正確な先駆者のバイトを確認し、各ポジションの最終計画を使用します。訪問の変更は、後期の訪問をターゲットにし、その正確なスタートアンカー、1時間ID、および増加するUTCアンカーを使用することができます。受け入れられたイベントバイトの正確な撤回は、停止後も無力です。異なるバイトの返金で受け入れられたIDを再利用する `SDK.IDEMPOTENCY_CONFLICT`」結果は、出身状態と各受け入れられたオリジナルのイベントを一度、受け入れの順序で含む。数値とバイトの制限は、退会を含むすべての提供されたイベントに適用されます。

Snapshot Authoringはオプションを受け入れる `participants` ロスターひきこもりで、 `assignmentChanged` 1名の参加者を置き換える。 `assignedTrackIds` 準備や遊びの状態。ポジションや訪問フィールドは持っていません。ライフサイクルの結果には、更新されたロスターが含まれています。準備されたベースラインプロジェクションは、プロジェクトのスナップショットが1つを宣言したときに同じ初期ロスターを必要とします。

`inspectNativeCoreDraft` / `inspect_native_core_draft` プロジェクト1 コアメタデータと歌の参照をチェックし、正確な入力バイトを保持します。 `migrateCoreToNativeDraft` / `migrate_core_to_native_draft` 5.4.0 コアは、認証された歌の参照と空のリソースリストを含む結びついた独立したコアを受け入れる。結果には、正確なバイテの順序、SHA-256とバイテの長さ、再開されたプロジェクト検査の両方が含まれています。たとえば、単一のスコアをオープンで変換する。 `extensions` 価値はその価値とそのオリジナルの暗号化を保存します。

`inspectCoreMigrationSource` / `inspect_core_migration_source` 独自のコアバイトを保存し、宣言されたバージョンを特定し、リソース宣言やブロッカーを報告します。5.4.0 インポートがサポートされ、メタデータ検査とスコットされた歌の参照認証が受信されます。リソース・ロジャーは、それらを解決したり捕獲したりすることなく保存されます。

<a id="saved-audio-model-selection-across-a-finite-visit"></a>
### 最終訪問を通じて保存されたオーディオモデルの選択

プロジェクト OSTFP ビューでは、VisitAudioModel(planId、visitId、maxChecks、maxIntervals)または validate_visit_audio_model(plan_id、visit_id、max_checks、max_intervals)を確認してください。結果は、チェックされた間隔数と、TypeScript の名称としての Visit end Tick と、Python のトップルとしての独占的な Visit end Tick を提供します。チェックは、訪問セグメントの境界線と参加地域の開始と終了を使用します. maxChecks は、限界比較および各基礎訪問検査に適用されます。インターバルキャップはポイント評価を制限します。参加者のステップムートポイントは、間隔の境界線を貢献します。アクティブなレンダーと参加者のムートラインは、選択チェックを失敗します。選択の紛争は、AudioModelPlaybackError、SDK.INVALID_STRUCTURE エラーを原因選択の紛争、未解決の計画、または参加者の変換自動化で引き起こします。これは、RenderId、editPlanId、SourceTick、TypeScriptの間隔、およびPythonの関連する snake_case フィールドを含みます。Python の間隔は (plan_id、 visit_id、 start_tick、 end_tick) です。直接点検は、間隔なしで同じ発見を報告します。チェックは、保存された選択とリソースの利用可能性をカバーします。見る The [訪問例](../examples/sdk/ostfp-audio-model.md).

<a id="standalone-draft-core-to-54"></a>
### ステンダルネ・プロジェクト コア 5.4

プロジェクトDraftCoreToBaseline(ソース、maxByteLength)または project_draft_core_to_baseline(ソース、max_byte_length)を呼びます。出力は、既存の前進移行チェックによって受け入れられ、ビートごとにプロジェクト入力バイトを再生することができる限定されたコア 5.4 候補者です。結果には、アーティファクトのアイデンティティと5.4出力の検査が含まれています。SDK.UNSUPPORTED_FORMAT をリリースする不再生可能なプロジェクト。

<a id="draft-ostfp-to-54"></a>
### プロジェクト OSTFP 5.4

プロジェクトDraftOstfpToBaseline(ソース、制限)または project_draft_ostfp_to_baseline(ソース、制限)を使用します。サポートされたパートナーは、生産、エクスプレッション、ポータブルDSPおよび著名なDSPサプリメントです。資産は正確なバイトを保有します。結果には、オリジナルおよび出力アーティファクトのアイデンティティ、ベースライン検査および無視HistoryIds(無視_history_ids)が含まれています。承認可能な保存されたオーディオモデルレンダーは、新しいID、ベースラインスコアピン、および保存出力のみで再発行されます。org.ostf.render ベースラインプロジェクションの拡張子は、正確なソースデザイン、生産メンバー、以前のレンダーおよび以前のスコア消化を特定します。未知の拡張子または未準備の計画を持つデジタル証明書およびレンダーは、SDK.UNSUPPORTED_FORMATをアップします。見る The [プロジェクト例](../examples/sdk/draft-core-baseline-projection.md).

BaselineAudioRenderProjection(baselineBytes、baselineLimits、 renderId、 draftBytes、 draftLimits)または verify_baseline_audio_render_projection(baseline_bytes、baseline_limits、 render_id、 draft_bytes、 draft_limits)を使用して選択したレンダープロジェクションを再生します。再演は、ZIPメンバーの順序に関係なく、すべてのベースラインメンバーのアイデンティティとマニフェストを比較します。結果には、ZIPアイデンティティとRender IDの両方が含まれています。メンバーの違いは、SDK.STALE_ARTIFACTと影響を受けたメンバーパスで上昇します。候補者 OSTFP ソースの場合、候補者Source: true (TypeScript) または candidate_source=True (Python) を単一レンダー確認器またはバッチ認証器に移動します。内蔵証拠の場合、プロジェクション証拠のビット制限も通過します。

BaselineAudioRenderProjections(baselineBytes、baselineLimits、 draftBytes、 draftLimits)または validate_baseline_audio_render_projections(baseline_bytes、baseline_limits、 draft_bytes、 draft_limits) を使用して、すべてのプロジェクション宣言を 1 つの ZIP プロジェクトに対して検証します。結果には、確認された記録と診断が含まれています。再生とメンバー比較が共有されます。パッケージの不一致は、レンダー記録の確認を妨げます。

プロジェクション前に inspectDraftOstfpBaselineCompanions(ソース、制限)または inspect_draft_ostfp_baseline_companions(ソース、制限)を使用して、サポートされていないアクティブなパートナーの役割をリストします。それぞれのブロックにはコード、役割、バージョン、メンバーパス、マニフェスト指標が含まれています。空っぽのリストは、同伴の役割がこのチェックを通過したことを示しています。作家はまだプロジェクションの残りをチェックしています。

extractDraftOstfpBaselineBlockedCompanions(ソース、制限、 maxExtractedBytes)または extract_draft_ostfp_baseline_blocked_companions(ソース、制限、 max_extracted_bytes)を使用して、ソース ZIP アイデンティティと各メンバーのアイデンティティを含むブロックされたメンバーバイトを保存します。抽出されたメンバーバイトの合計制限は、ZIP制限から分離されます。SDK.RESOURCE_LIMIT をリリースします。結果は、アーカイブ抽出物です。

著作者BaselinePreparedSession(ソース、制限、スナップショット、ベースラインScore、参加者、maxDocumentBytes)または author_baseline_prepared_session(ソース、制限、スナップショット、ベースライン_score、参加者、 max_document_bytes)を使用して、独自のディストリビューション 0.7 準備されたスナップショットを生成します。参加者記録は参加者ID、タイプおよび割り当てTrackIdsを使用します。プロジェクトの権限を含み、正確に計画されたスコアからトラックIDを使用します。結果は、入力アイデンティティとソース Visit anchor をポジションのない出力から別々に保管します。ベースラインプロジェクションの間に再発行されたスナップショットをパッケージするには、TypeScript で { 準備セッション: { 参加者, maxDocumentBytes } } を通過するか、または準備_session= BaselinePreparedSessionProjection(参加者, max_document_bytes) で Python で。これには、付属の草案を準備するセッションが必要です。プロジェクションの結果には、再発行されたセッションとそのソースアンカーが含まれています。

`projectDraftSessionLifecycleToBaseline` / `project_draft_session_lifecycle_to_baseline` プロジェクトパッケージ、制限、参加者のスナップショット、イベントの順序、正確に計画されたスコア、文書の制限、認証された権威、新しいセッションID、および証拠記録を受け入れる。供給 `{eventId, uncertaintyMs}` スタートと訪問の変更、および `{eventId, effectivePerformanceTick}` 任命と停止。受け入れられたイベントごとに、オリジナルのバイトと別々の0.7 レコードが表示されます。正確な退職は1つの出力イベントを生み出します。欠けている証拠は、 `SDK.UNRESOLVED_RESOURCE`未知の出来事の証拠は無効である。

`inspectBaselineSessionStateEvent` / `inspect_baseline_session_state_event` 固定 0.7 ステータスイベントの包装および付加負荷を正確なスコア、信頼できる当局のスナップショット、認証された当局ID、およびホストの現在のレビューに対してチェックします。タイムスタンプ検査は、オフセットと通常の秒で RFC 3339 日程時間をサポートします。再生には、ホストは、同じセッションとイベントIDの下で見たオリジナルのイベントバイトを、その受け入れられたイベントのログに提供することができます。認証とピンチェックの後、同じJSON値が戻ります。 `replayed: true`現在の改正と両方のイベントビット順序が変わらない。受け入れられたIDの返品下の異なる JSON コンテンツ `SDK.IDEMPOTENCY_CONFLICT`」呼び出しは、国家アプリケーションと持続可能な保管を所有しています。

`verifyBaselineSessionStateHistory` / `verify_baseline_session_state_history` 正確なスコアバイト、信頼できる位置のない準備されたスナップショット、注文を受けたイベント、制限、ドキュメントごとにバイトキャップ、および認証された当局IDを取得します。それは、ライフサイクルの状態、レビュー、最後の知られている位置、およびトラックの任務を引き出します。オリジナルのスナップショット、スコア、および各イベントの最初に受け入れられたバイトを、受け入れの順序で返します。同等の再生は、停止に続くことができます。停止後の新しい州イベント、後向訪問の変更、時計ドメインの変更は拒否されます。この機能は、供給された状態または外部ストレージに変更はありません。

`initializeBaselineSessionHistory`, `readBaselineSessionHistory`そして、 `commitBaselineSessionStateEvent` (Python snake_case) 使用する `EfficientCheckpointStorage` 名称スペースと明確なストレージバイト制限。イニシアチブは、正確なスコアと準備されたスナップショットバイトを記録します。コマンドは保存された歴史と到着するイベントを確認し、その後、ストレージの修正に条件付きチェックポイントを置き換える。認定JSON返品 `replayed` 書き込みなし。失われた比較と交換の回収 `conflict`文句の不明な書き込みが戻ってくる。 `unknown` 正確なレビューが成功を証明しない限り。読者は保存されたレコードを再確認し、音楽状態のレビューをストレージレビューから別々に展示します。

破損したフレーム、空っぽのレコード、未知のチェックポイントバージョン、複製された受け入れられたレコードが失敗する。 `SDK.INVALID_STRUCTURE`」保存されたスコアがスナップショットピンに反対するチェックポイントは、 `SDK.STALE_ARTIFACT`」読者とコミットは、これらのチェックポイントを書き出す前に拒否します。

操作後 `unknown`同じ名称スペースを再開し、承諾を報告する前に保存された歴史をチェックします。必要に応じて、オリジナルのイベントバイトを取り戻します。正確に受け入れられた転送が返ってくる。 `replayed` チェックポイントバイトとストレージ修正の両方を無効にします。異なるイベントまたは新しく暗号化されたパイロットを持つリトリーは、別々の入力であり、適切なイベントおよび修正チェックを通過する必要があります。通話者は、認定参加者と時計証明書を提供します。製品特定の認証、時計同期および配達保証には、別々の証拠が必要です。見る [配布セッションコンフォーマンス](../spec/6.0/CONFORMANCE_AND_VERSIONING.md#distributed-sessionのホスト境界と適合証拠).

ベースラインビット、ベースラインの制限、デザインビット、デザインの制限、準備されたセッション(ベースラインビット、ベースラインの制限、デザインの制限、デザインの制限、デザインの制限、デザインの制限、デザインの制限、デザインの制限、デザインの制限、デザインの制限、デザインの制限、デザインの制限、デザインの制限、デザインの制限、デザインの制限、デザインの制限、デザインの制限、デザインの制限、デザインの制限、デザインの制限、デザインの制限、デザインの制限、デザインの制限、デザインの制限、結果は、ソースとプロジェクトセッションアイデンティティ、ZIPアイデンティティ、プロジェクトスコアアイデンティティ、ソース Visit anchor を提供します。メンバーの違いは、影響を受けた道を特定します。

著作権を使用BaselineProjectionProvenance(baselineBytes、baselineLimits、draftBytes、draftLimits、入力)または author_baseline_projection_provenance 同じ2つのアーカイブと名付けレポートID、draft URI、draft URI、bytes limit、およびオプションの準備されたセッションオプション。外部レポートには、予想されたスコアピンと正確なZIPリソースが含まれています;再生の違いはSDK.STALE_ARTIFACTを上昇させます。

著者BaselineGenerationContext(ソース、制限、入力)または author_baseline_generation_context(ソース、制限、 ...)を使用して、独自の Generative Music 1.1 コンテキストを発行します。ドキュメントID、コンテキストID、スナップショット URI、出力バイト制限を指定します。受け入れられたスナップショットサブセットには、解決されたリソースを備えたスコア、プロデュース、エクスプレッション、ポータブル DSP ミュージカルオーナーのみが含まれています。結果は、正確なスナップショットとそのアイデンティティを保持します。

接続を使用するBaselineGenerationContext(parentBytes、 parentLimits、 snapshotBytes、 snapshotLimits、入力)または同じ2つのアーカイブと制限を持つ接続_baseline_generation_context。文脈の著作入力に加えて、ドキュメントメンバーパス、スナップショットメンバーパス、およびマニフェストアセットIDを提供します。SDKは既存の世代の同伴を拒否し、スナップショットが書き直す前と再開後の両親音楽状態と一致していることを確認します。

BaselineActiveGenerationContext(ソース、制限、スナップショット制限)または validate_baseline_active_generation_context(ソース、制限、スナップショット_limits)を使用して、既存の 5.4 パッケージを検証します。結果は試合、欠席、無効を区別する。無効な結果には、ドキュメントパスとJSON Pointerが含まれています。SDK エラーを起動する親のためのアーカイブオープンエラー。

OSTFP Validator は同じチェックを実行します。 `generation-context` インターチャンは、マニフェストが世代の同伴を宣言する時をチェックする。それは、呼び出しのZIP制限を別々にナストされたスナップショットに適用し、結果を返します。 `memberPath`, `pointer`そして、 `keyword` (SDK診断コード)固定 5.4.0 例 10 および 12 この段階で実践します。パッケージは、一世代の同伴者なしで終了。 `interchange` 前段階で発見が報告されていない場合

未解決のマニフェスト・マニフェスト・マニフェスト・マニフェスト `onMissing: "warn"` パッケージ検査で表示されます。比較では、スコア、プロデュース、エクスプレッション、DSPの所有者の結びつきを使用して音楽依存を確立します。これらの所有者は内部バイトが必要です。Generation Exchange で共有されたスナップショットチェックには、欠席または空席が必要です。 `externalAssets` すべての宣言されたスナップショットリソース、アクティブなグラフ使用なしのリソースを含むすべての内部リンク。

原産地の証拠について、 `verifyDraftEvidence` / `verify_draft_evidence` アイデンティティをチェックする。要請および結果認証および検証は、各基準および出力パッケージにおける内部資源解析を必要とします。未解決のオプション外部説明は、身分証明書で許可され、拒否されます。 `SDK.UNRESOLVED_RESOURCE` 同じパッケージが要求または結果のために使用される場合。

逆プロジェクション中に明確なアーカイブを提供するには、TypeScript の maxArchivedEvidenceBytes または Python の max_archived_evidence_bytes を提供します。プロジェクト生成および再生可能性の証拠は、その後、ZIP 5.4 から排除され、そのオリジナルのバイトおよびブロッカーメタデータを archivedEvidence または archived_evidence に保管されます。同じ限界を外部のプロジェクションに移し、その変革を再現することを許可する。

選ばれた、バッチしたレンダープロジェクションの検証は、作家と同じプロジェクションオプションを受け入れる。準備されたセッションプロジェクション検証官は、その明確な参加者ロスターとともに、証拠アーカイブバイット制限も受け入れます。新しい世代のコンテキストを追加する前にベースラインプロジェクションをチェックする、なぜなら付属が親のメンバーセットを変更しているからです。

使用する authorDraftGenerationCandidate(ベース、制限、リクエスト、提案スコア、入力) または author_draft_generation_candidate 同じベースアーティファクト、リクエスト、および提案スコア。新鮮な出力コンテキストと出力IDを追加し、ドキュメントバイト制限を提供します。結果には、候補者のZIP、コンテキストおよび結果バイト、パッケージ範囲検証が含まれます。呼び出しはスコア編集を提供し、返品されたアイテムを別々の採用APIに移行することができます。

保存されたオーディオモデルレンダーまたは保存されたレポートを含むスコアの変更には、別々の再検討が必要です。サポートされたノートの更新プログラムには、組み込まれたパッケージ証拠を含む、TypeScript の証拠アイドまたは Python の証拠_ids を通過し、既存の証拠の各役割を新しいドキュメント ID にマップします。結果は、証拠メンバーの道を維持し、新しい主題を結びつける。サポートされたノートアップデートのために、著者は新しいスコアアイデンティティに準備されたセッションを再結び、その権威、計画、訪問、文書/レビューIDを保存します。パッケージスペース検証は同じスナップショットを再生します。候補者の著作権は、再発行が必要であり、利用できない場合に、SDK.UNSUPPORTED_FORMATと影響を受けたメンバーコースを報告します。採用には、生産物としての候補者ZIPとコンテキストと返還された結果を既存のチェックポイントAPIに送信します。

inspectDraftCandidateRenderDependencies(ソース、制限、提案スコア)または inspect_draft_candidate_render_dependences を使用して、ノート候補者を承認します。変更されたスコアの場合、結果リストは、レンダーID、ピン位置、事前の出力資産のアイデンティティ、およびスコアの両方のアイデンティティを保存します。オリジナルのアーカイブは、結果に残ります。

使用 verifyDraftCandidateRenderReplacement(ソース、ソースLimit、候補者、候補者Limit、提案スコア、以前のRenderId、代替RenderId)または verify_draft_candidate_render_replacement を確認して、独立して提供された代替レンダーをチェックします。両方のアーカイブが開く必要があり、候補者は正確に変更されたスコアを含み、代わりにプラン、入力ピン、カバー範囲を別の出力資産とバイトで保存する必要があります。結果は、比較されたアーティファクトのアイデンティティを記録します。

verifyDraftRenderReplacementPackageScope(ベース、出力、制限、リクエスト、結果、maxDocumentBytes、以前のRenderId、代替RenderId)または verify_draft_render_replacement_package_scope を使用して、さらに限定されたノートとレンダーパッケージのデルタを確認します。成功した結果には、代替義務、ノート変更、正確な結果のアイデンティティが含まれます。検証は、Expression and Portable DSP の正確な Score and Production ピンアップデートをサポートし、メンバーのパスワードを再起動で返します。同伴報告書の再開および採用は、この作業の外にある。

adoptDraftRenderReplacementCandidateまたは adopt_draft_render_replacement_candidateを使用して、通常の候補者の採用と同様のチェックポイントの引数を有し、以前および代替のレンダーIDを使用します。受信には renderReplacement と選択したID が追加されます。出版は、同じ条件チェックポイントの書き込みとリトリルルールを再利用します。

### 保存済みチャンクの再検査

TypeScript の restoreEfficientBlobChunk と Python の restore_efficient_blob_chunk は、保存済みの要求バイト、応答バイト、メッセージ上限、チャンク上限を受け取り、検査済みチャンクを返す。既存の要求・応答検査と同じ診断が適用される。完全な blob が必要な場合は、復元済みの範囲と新着の範囲を組み立てAPIへ渡す。

### Core 5.4 資源行の構造診断

validateCoreResourceStructure と validate_core_resource_structure は、Coreの完全バイトとバイト上限を受け取る。結果の core.original に元バイト、diagnostics に該当箇所のJSON Pointerと構造規則名を返す。診断件数がゼロの場合はCore資源行の構造を通過したことを示す。外部素材の取得やCore全体の適合判定には別の確認が必要。

### OSTFPのScore資源行の構造診断

validateOstfpCoreResourceStructure と validate_ostfp_core_resource_structure は、OSTFPの完全バイトとZIP検査上限を受け取る。パッケージ検査を通過した場合は、元ZIPとScoreを含む検査結果に加え、ManifestのScoreパス、JSON Pointer、規則名を各診断で返す。例えば music/main.ostf にある最初の資源行に byteLength を書くと /resources/0/byteLength に additionalProperties が付く。

### OSTFPのCoreとPortable DSP資源行の構造診断

validateOstfpResourceStructure と validate_ostfp_resource_structure は、固定5.4.0 OSTFPのScore、Portable DSP 1.0.0、Musical Expression 1.0.0、Reproducibility 1.0.0、Generative Music 1.1.0、Production Session 0.7.0を対象とし、元アーカイブを含む検査結果と、各所見のメンバーパス・JSON Pointer・構造規則を返す。固定例04のDSP資源行に name を加えた派生例では、dsp.json の /resources/0/name に additionalProperties が付く。ZIP・Manifest・束縛の既存検査に失敗した場合はエラーを返す。

段階検査の資源ステージでは、Reproducibilityの dependencies 内で文字列IDが重複すると、配列の位置に uniqueItems を報告する。文字列以外の値については、それぞれの要素の位置に type を報告する。

Reproducibilityの decodedAudio は必須情報と数値範囲を検査する。ReproducibilityとGenerative Musicの extensions は名前空間と各項目の version・data を検査する。data 内のベンダー固有項目は元バイトに保持する。

Production素材行では /assets 以下を診断する。audioSource に必要なサンプリング項目と、他用途では許可されない同項目を、固定版の定義に従って検査する。

### OSTFP Manifest 1.4.0 素材・束縛の構造診断

validateOstfpManifestAssetStructure と validate_ostfp_manifest_asset_structure は、ZIP制限付きで assets、bindings、externalAssets の構造所見を返す。結果には元のZIPと manifest.json の完全バイトおよび診断箇所が含まれる。ハッシュ・束縛解決・パスの意味制約は通常のパッケージ検査で確認する。外部URIにはアクセスしない。

### OSTFP Manifest 1.4.0の構造診断

validateOstfpManifestStructure と validate_ostfp_manifest_structure は、ルートの基本構造、Scoreと同伴文書の記述子、Score版に対応するProduction／Distributedの組み合わせ、素材・束縛の所見を集約する。元ZIPとmanifest.jsonの完全バイトを返す。同伴文書の役割と版、Score版ごとの利用条件、対象の同伴文書が必要な束縛も診断する。包内の実メンバーとの照合には通常のOSTFP検査を使う。

### OSTFPの段階別Validator

validateOstfp と validate_ostfp は、zip、manifest、members、resources の順に検査する。stage は到達した最終段階を示し、構造所見を diagnostics に、検査途中のSDKエラーを error に返す。取得したZIP、Manifest、パッケージ検査結果は original、manifest、project から参照できる。入力の取得に失敗した場合や引数が不正な場合はエラーを送出する。resources に到達して所見がない場合は、このAPIが扱う範囲の確認が完了したことを示す。

段階別Validatorに take-groups を追加した。既存のCore Take Group検査を上限100000件で呼び、所見にはScoreパス、ポインター、診断コードを返す。

### Interchange元資料の参照

validateCoreInterchange と validate_core_interchange は固定Core 5.4.0のInterchange 1.0.0の宣言参照を検査し、元Coreと保持対象資源IDを返す。URIは取得しない。段階別OSTFP Validatorは interchange 段階で保持対象の coreResource 束縛を確認する。

Interchange断片の束縛がない場合、段階別Validatorはエラーに資源IDとScoreパスを含める。元資料バイトを保存しない宣言でも、断片として登録された資源の束縛は必要となる。

Interchangeのmapped・estimatedの変換先は型と所有スコープを含めて解決する。単体Coreの結果の deferredTargets（Pythonは deferred_targets）は、Production文脈を必要とするポインターを列挙する。単体CLIはこれを requires-production-context と報告する。stale・unresolvedの記録は保持される。

Interchangeはロケータ構造と数値座標を検査する。OSTFPでは取得できる元資料のバイト長と現在有効な byteRange を照合する。セレクターの評価やMIDIイベントの読取は行わない。

InterchangeではsemanticSubsetが申告した特徴と損失・対応記録の一致、損失記録の元資料ID、保存出力の資源IDと束縛を検査する。byteIdenticalの保存出力は保持原本のSHA-256と一致する必要がある。

### OSTFP Interchange原本の抽出

extractOstfpInterchangeOriginal と extract_ostfp_interchange_original はOSTFPの完全バイト、ZIP上限、Source IDを受け取り、保持宣言と束縛を確認する。結果は原本バイト、資源ID、メディア型、SHA-256と長さを含む。出力は呼び出し元が管理する。損失記録の mapped・approximated は現行の型付き変換先を解決する。

extractOstfpMigrationEvidence と extract_ostfp_migration_evidence は、固定5.4.0 OSTFPの移行計画と、再発行が必要なGeneration・Reproducibility文書のパス、元バイト、識別子を返す。resources に宣言のURI・型・識別子・依存IDを列挙する。各 binding は確認済みの素材ID、パス、完全バイトを含み、未束縛の場合は null になる。URIは取得しない。

planOstfpGenerationReissue と plan_ostfp_generation_reissue は、移行前のContext ID、過去のactive指定、束縛済みスナップショットの識別子と診断を返す。外側のOSTFPと内側のスナップショットに別々のZIP上限を指定する。過去の指定は履歴として返す。

再発行準備の requests と candidates は履歴における要求の基準Contextと、候補の基準・出力Contextを参照する。スナップショットの診断は関連する要求・候補にも反映される。候補の要求・文脈との対応は来歴の記録として扱う。

authorMigratedGenerationContext と author_migrated_generation_context は、元OSTFP・選択する履歴Context・新規IDを受け取り、検査済みの音楽スナップショットを試作版へ移行して外部Contextを返す。履歴ZIPの完全バイトは移行結果に含まれる。外部文書のバイト上限を独立して指定する。

inspectMigratedGenerationLineage と inspect_migrated_generation_lineage は、元OSTFP、試作OSTFP、新規Context文書、過去の候補IDと基準／出力の区分を受け取る。外部Contextの全バイトを検査し、元スナップショットから試作移行を再実行して識別子を照合する。結果は過去と新規の識別子を含む来歴で、候補の採用操作とは独立している。

authorMigratedGenerationRequest と author_migrated_generation_request は、元候補と新しい試作Contextの来歴を照合してから、指定されたTrack・Tick範囲・指示で新規要求を作成する。過去の要求のIDは再使用できない。結果は要求の完全バイトと識別子、外部の来歴を含む。

DraftCandidateReportReissueError は候補作成時の SDK.UNSUPPORTED_FORMAT の一種で、再発行が必要な文書パスと reports または renderAlternatives の該当フィールドを返す。候補や採用結果は生成されない。

候補作成の archiveExpressionReports（Pythonは archive_expression_reports）で文書パスを指定すると、試作移行の元ZIPに同じ authored-fixture 報告が確認できるExpression文書に限り、旧報告を候補の現行集合から外せる。検証結果には該当パスを返す。元ZIPは保持し、新規報告は生成しない。

authorMigratedReproducibilitySubject と author_migrated_reproducibility_subject は、選択した旧Reproducibility文書を元ZIPとともに履歴化し、新IDの外部試作証拠を作成する。新しいassertionはunknown。旧観測は元ZIPに残り、他の文書が使う素材は現行集合に保持される。

restoreDraftMigrationSource と restore_draft_migration_source は、試作パッケージが指す固定5.4.0の移行元OSTFPを、独立したZIP上限で再検査して完全バイトと識別子を返す。試作パッケージへの編集を反映する逆変換とは異なり、履歴に記録された時点のZIPを復元する。

restoreDraftHistorySnapshot と restore_draft_history_snapshot は試作OSTFPの履歴IDを指定し、検査済みの試作履歴ZIPと識別子を返す。呼出側は外側と内側のZIP上限を指定できる。

例えば、`restoreDraftHistorySnapshot(currentBytes, limits, historyId, historyLimits)` で、選択した編集前のOSTFP 2.0.0-draft.1の完全バイトを取得できる。単体Coreの履歴、宣言版が1.4.0の履歴、試作版を宣言して実際には基準版のZIPを含む履歴は `SDK.UNSUPPORTED_FORMAT` になる。

内側のZIPは、アーカイブの長さ、メンバーの展開後バイト数の合計、メンバー数をそれぞれ `historyLimits` と照合する。各値が上限と等しい場合は許容し、いずれかが超過すると `SDK.RESOURCE_LIMIT` を返す。外側のZIPには引き続き `limits` を適用する。
<a id="implementation-profile-10-declarations"></a>
### 実施プロフィール 1.0 宣言

`validateReproducibilityGraph(bytes, maxBytes)` / `validate_reproducibility_graph(bytes, max_bytes)` 地元の参照と依存性グラフを標準レポート 1.0.0 でチェックします。たとえば、固定例09はこのAPIを使用して検証され、著作の固定と正確なオリジナルのバイトを保持することができます。結果には、記録計算と解決されたプロセス参照が含まれています。呼び出し者は、完全な資産バイトを別々にチェックしたり、選択した観察を再計算したりすることができます。

`validateOstfp` / `validate_ostfp` また、このチェックは、資源構造認証後のパッケージレポートにも適用されます。解決されていない最初の観察の主張参照の場合、結果はその主張を特定します。 `reproducibility-graph` ステージ、レポートのメンバーコース、および `/observations/0/claimId`」グラフ幅の失敗は、全メンバーのための空の指標を使用することができます。オリジナルのアーカイブとオープンプロジェクトはまだ利用可能です。

単体グラフの検証器に正の数を第3引数として渡すと、その件数まで診断を収集します。設定される項目は `truncated` 限界を超える別の発見に出会うとき。デフォルトは最初のエラーを投げ出します。無効なJSON、サポートされていないプロフィールバージョン、および誤ったレジストリはまだ投げ捨てています。パッケージ認証器は、最大32の発見を収集し、追加します。 `SDK.RESOURCE_LIMIT` 診断が多くなった場合

マニフェスト 1.4 は、アクティブな再生性レポートを許可します。このレポートのリソースサイクル発見は、他のグラフ発見と同様のパッケージ予算を使用します。厳格なパッケージリーダーは、充電中にサイクルリソースグラフを拒否します。

パッケージの有効化に成功した場合、TypeScriptが返信します。 `evidenceAvailability.unbound` そして、 `truncated`Pythonが戻ってくる。 `unbound_evidence` そして、 `unbound_evidence_truncated`」これらのフィールドは、マニフェスト義務なしで32の宣言された生殖能力リソースを記述しています。CLI 発行 `evidenceAvailability` 入場がある場合アドバイザー入力は、成功した出力コードを保持します。Validator はリソース URI を開くことはありません。

`inspectPackagedObservationAvailability(profileBytes, maxProfileBytes, claimId, evidenceIndex, project, memberPath, maxReportBytes, options?)` / `inspect_packaged_observation_availability` レポート `bound` あるいは `unbound` それぞれの選択された資源にパッケージメンバーから付属した観察を使用し、デフォルトでリソース依存を追跡します。直接チェックのみの使用 `{ includeDependencies: false }` タイプスクリプトまたは `include_dependencies=False` Python でプロセスおよび観測環境資源はオプトインに留まります。A `bound` 結果は、解決されたマニフェストの結びつきを示す。

`recomputePackagedObservation` / `recompute_packaged_observation` パッケージとレポートの選択に加えて、素材ごとと合計のバイト上限を指定します。保存バイトの一致、JSON値の一致、符号付き16ビットまたは3バイト詰め24ビットのPCM WAVE間の最大絶対誤差・RMS誤差を調べられます。入力のビット深度は個別に選べます。PCM比較では正のフレーム数上限を指定します。対象素材にManifestの束縛がない場合、その全バイトを指定する引数は `externalResources` TypeScript オプションまたは `external_resources` Pythonキーワードとして地図は、選択された、無線リソースIDのみを受け入れる。パッケージと外部バイトは両方の制限を共有し、レポートの保存されたアイデンティティに対してチェックされます。結果は、消費された外部IDをリストする。 `externallySuppliedResourceIds`」単なる比較のため、セット `includeDependencies: false` あるいは `include_dependencies=False`.

収集モードは、不適切な依存の入力の場所を報告します。 `/resources/0/dependencies/0` そして、 `/processes/1/dependsOnProcessIds/0`」サイクルに有効な端はまだチェックされています。サイクルを含むすべての強く接続されたコンポーネントは、最大16のメンバーIDを持つ1つの検索を実現します。サイクル発見は、参考発見と同じ予算を共有します。返品されたプロセスラインは、地元のチェックが成功したエントリーのみをカバーします。無効な発見リストは、まだ不適切なグラフを示しています。

`inspectImplementationProfile(source, maxByteLength)` / `inspect_implementation_profile(source, max_byte_length)` 正確な入力バイトと地元の主張、オファー、および依存の概要を返します。それは、各コレクション内のユニークなID、地元のリンク、正確なファミリーバージョン、制限された制限、および特定の観察の観察または外部レポート参照の存在をチェックします。証拠は記録型で返します。完全なスケジュール認証、証拠論文解析および能力交渉は、このAPIの範囲外です。

それぞれのオファーは、 `effectiveLimits`, `emptyLimitIntersections`そして、 `requiredDependencies`」数値制限は、最も低い宣言された上限を使用します。サンプル率とオーディオチャンネルは、分類されたセットの交差点を使用して計算します。どこにでも欠けているサイズが残っている。各次元に記載されている `emptyLimitIntersections` 合致価値がない。依存性とは、オファーの独自の依存性とその参照主張の依存性であり、IDによって分解されます。利用可能性の値は、提供された文書から来ています。オファー分析は、入力当たり100万チェックに限定されています。

`inspectImplementationProfileEvidence(profileBytes, maxProfileBytes, claimId, evidenceIndex, reportBytes, maxReportBytes)` / `inspect_implementation_profile_evidence` 呼び出しが提供するバイトに対して選択された参照をチェックします。A 再生性 1.0 請求収益 `claim-reference`●観察結果 `observation-reference` 宣言された基礎、地位および関連する請求IDを有する。外部報告の成果 `artifact-only` なぜなら、その記録名スペースには別々の読者が必要だからです。両方の入力バイトセクションが保存されます。この API は、アーティファクト バイト アイデンティティとローカル レコード 解像度を確認します。観察の状態は報告の主張である。

`verifyImplementationObservationBindings` / `verify_implementation_observation_bindings` 同じ証拠の選択、原始バイトにリソースIDの地図、およびリソースと合計バイトの制限を取る。観察によると、 `met` あるいは `unmet`直接主体、選択肢の参照、請求要求および観察証拠資源をチェックし、同じIDを複製します。それぞれのSHA-256と長さを確認し、バイトを保存します。また、観察者、タイムステンプの存在、環境参照もチェックしています。セレクター評価、移行依存性、測定再計算および観察者の信頼は、このAPIの範囲外です。

`recomputeImplementationObservationEquality` / `recompute_implementation_observation_equality` 同様の論点を取って、独立して評価する。 `bytes-equal` あるいは `json-value-equal`」ビート比較は、全体的なアーティファクトとビートランジをサポートします。JSON 比較は、総値、JSON ポインター、およびローカル ID をサポートします。戻ってくる `computedStatus` 別々から `observedStatus`さらに、 `matchesReportedStatus`」保存された結果のビート請求は、第二のリソースなしで提供された対象とその完全なアイデンティティに比べることができます。サポートされていない基準または曖昧なセレクターがSDKエラーを生成します。

平等とPCMの再計算は、オペラを比較する前に追加の証拠検証を要求することができます。最後の TypeScript オプション オブジェクトを通過する、例えば、 `{ includeDependencies: true, includeObservationEnvironmentResources: true }`たとえば、Pythonキーワードの関連する論点、 `include_dependencies=True, include_observation_environment_resources=True`」プロセスリソースオプションは独立して選択可能です。すべての選択された資源は、同じバイト予算を共有します。

結果は `measurementConsistency` 観測の合計メトリックを別々にチェックする `matchesReportedStatus`」1 ボーレンの測定が可能 `match` あるいは `mismatch` 具体的な価値をもって他の結果は、 `missing` (メトリックに合わない) `invalid` (誤った収集または誤った単位または価値タイプ) `ambiguous` (複数のマッチメトリック)合致する測定は、矛盾する ⁇ の状態と共存することができる。

<a id="compare-bound-pcm-audio"></a>

`recomputeImplementationObservationPcm` / `recompute_implementation_observation_pcm`

比較とPCM監査のAPIのインポート先は `ostf-sdk-development/audio-analysis` あるいは `ostf_sdk.audio_analysis`. [JavaScript 例](../../../../examples/sdk/pcm-depth/compare.mjs) · [Python 例](../../../../examples/sdk/pcm-depth/compare.py)

素材の紐付け検証に必要な引数と正のフレーム上限を渡します。両方の完全なRIFF/WAVEを指定し、それぞれ符号付き16ビットまたはパック済み24ビットのリトルエンディアンを指定します。標準PCMと、有効ビット数と格納ビット数が同じ整数PCMのWAVE_FORMAT_EXTENSIBLEに対応します。両側のビット深度は異なっても構いません。フレーム数、サンプルレート、チャンネル数は揃えます。共通の比較範囲か両側のフレーム指定で範囲を制限できます。

`wave-pcm-comparison` · `decodedAudio.decoderDescription` · `pcmWaveS16leDecoder` / `PCM_WAVE_S16LE_DECODER` · `pcmWaveS24leDecoder` / `PCM_WAVE_S24LE_DECODER`

結果は正規化振幅での最大絶対誤差またはRMS、比較したフレーム数・チャンネル数、サンプルレートです。測定記録の整合性検査では、記録済みの値・単位・比較範囲も照合します。

ピーク差は最も大きなサンプル差を示し、RMSには大音量の後に続く小さな差も反映されます。両方の入力を符号付き24ビットの共通目盛りに変換し、差の二乗を整数で正確に合計します。RMSは合計をbinary64に変換し、サンプル数で割った値の平方根を8,388,608で割って求めます。同じサンプル対の順序を変えても結果は一致します。

`computedValue` · `measurementConsistency` · [PCM](../../../guides/ja/audio.md#pcm-depth)

シェアステレオサンプル `sdk/fixtures/pcm-observation-comparison.json` 2つのフレームを48000Hzで比較する。最大絶対エラー 0.5 と RMS エラー 約 0.3535533905932738 を表示します。最大エラー容量 0.5 収益 `met`.

同じ固定 `mixedPackage` ケースリンク `reference-a` パッケージに含まれ、完全なWAVEバイトを供給します。 `reference-b` 外部資源地図を通じて共有バイト制限は104とフレーム制限は2許可最大エラー再計算です。バイト制限103、フレーム制限1または変更された参照がSDKエラーを生成します。

対象の `mixedPackage.offsetRms` 例は、外部参照フレーム0と対象フレーム1を比較します。1 フレーム RMS エラーは 0.375 で、レポートの測定に合致します。比較には、1 のフレーム制限と 104 のバイット制限が必要なので、両方の完全な WAVE アイテムがフレームを選択する前に確認されます。

2つの有効なウィンドウと異なる長さの収益 `SDK.UNSUPPORTED_FORMAT`」確認された流れの収益を超えるウィンドウ `SDK.UNRESOLVED_RESOURCE` レポート関連エラー指標例えば、 `/claims/0/reference/selector/window` 最初の請求の参照選択者を特定する。

検証されたPCMオペレーターは、サンプル率とチャンネル数と同じでなければなりません。48kHzのステレオ主題は、44.1kHzのステレオ参照レポートと両方のレートをパイアードします。48kHzのモノレファレンスは、チャンネルの不一致を報告します。2 診断用 `SDK.UNSUPPORTED_FORMAT`.

異なる割合、チャンネル数、または選択されたフレーム数を有する確認されたオペランダの場合、キャッチ `PcmComparisonUnavailableError`サブクラスは、 `SdkError`」保存する `verifiedEvidence` (`verified_evidence` Python では、オリジナルのバイトと宣言された観測状態を含みます。☆ ☆ ☆ ☆ `mismatch` フィールドハンドル `field`, `subject`そして、 `reference`」パッケージ API はまた、外部 ID をリストします。 `externallySuppliedResourceIds` (`externally_supplied_resource_ids`)例外には、計算された比較状態や値はありません。

呼び出し `error.toAuditRecord()` タイプスクリプトまたは `error.to_audit_record()` Python で JSON 互換性のある地元レコードを取得します。バージョン1は、レポートアイデンティティ、請求と観察ID、オリジナルの報告の状態とベース、確認されたリソースID、外部リソースID、および不一致を保存します。内蔵されたソースバイトや計算された測定は含まれず、オリジナルの観察を無変更にします。

`verifyPcmAuditRecord` / `verify_pcm_audit_record` パルセッド監査、オリジナルのレポートバイト、レポートバイト制限、その後リソースバイトマップと個々の総合制限を取る。報告のアイデンティティと観測メタデータをチェックします。すべてのリストされたリソースは、監査のアイデンティティと上記報告書の声明の両方に合致しなければなりません。結果はスケープを使用する `pcm-audit-listed-identities`」監査の資源リストの不一致性と完全性は、このチェックの外にある。

正確なリソースセットチェックのために、使用する `verifyPcmAuditScope` / `verify_pcm_audit_scope` に、解析済みの監査結果、プロファイルのバイト列と上限、プロファイルの主張IDと証拠のインデックス、元のレポート、リソース検証用の引数をこの順に渡します。任意で指定できるバージョン1の `evidenceScope` フィールド記録は、依存性、プロセス、観測環境資源が含まれているかどうか。検証人はこれらの保存された旗を使用し、明確な選択肢に矛盾することを拒否します。フィールドなしの古いレコードの場合は、オリジナルのオプションを通過してください。 `includeDependencies: true` パッケージAPIのデフォルト依存範囲について。結果利用 `pcm-audit-selected-identities` 効果的なものを含む `evidenceScope`」比較そのものはこのチェックの外に残っている。

`verifyPackagedPcmAuditOrigins(audit, project, memberPath, maxReportBytes)` / `verify_packaged_pcm_audit_origins` レポートのアイデンティティとリストされたリソースの声明がパッケージと一致し、記録された外部IDがマニフェストの結びつきなしにリストされたリソースであることを確認する。スペースを返す `pcm-audit-package-origins` それぞれのリソースの強制的な状態。監査が含まれている場合 `packageIdentity`また、完全なアーカイブのSHA-256と長さをチェックします。パッケージされた比較の故障には、このピンがデフォルトで含まれています。同等のリパックを介して結合をチェックするための監査を保存するには、ピンを無視します。 `toAuditRecord({ includePackageIdentity: false })` あるいは `to_audit_record(include_package_identity=False)`」他の監査検証器を使用して、外部バイトまたは選択された範囲の完全性を確認します。

<a id="verify-packaged-pcm-audit"></a>

TypeScript、JavaScript、およびPython用の安定したパッケージ化されたPCM監査契約。 ハンドオフOSTFPを再オープンするエンジニアは、保存された比較のために提供されたオーディオファイルが、元のレポートによって識別される同じアーティファクトであることを確認することができます。 [SDK 範囲](../../../../sdk/SCOPE.json)

`verifyPackagedPcmAudit` / `verify_packaged_pcm_audit` 起源と選択範囲のチェックを組み合わせる。監査、プロフィールバイトおよびプロフィールバイト制限、プロフィール請求IDおよび証拠インデックス、オープンプロジェクト、レポートメンバーパスおよびレポートバイト制限、その後リソースごとに、総合バイト制限を記入します。無制限資源の供給を通じて `externalResources` あるいは `external_resources`」結果はスケープを使用する `pcm-audit-package-evidence` そして、検証されたアイデンティティ、有効な証拠の規模および起源の細部を含んで下さい。 この操作は、比較結果が非入力のままです。 アーカイブピンによる監査では、バイト固有の再梱包を拒否します。 `SDK.STALE_ARTIFACT`. そのピンのない監査は、レポート、バインディング、リソースのアイデンティティが同意したときに再梱包を確認することができます。

認証CLIは同じチェックを通して表示します。 `--pcm-audit`」ポット `--scope direct` あるいは、コマ分離の選択 `dependencies`, `process`そして、 `environment` 監査ファイルの前に、範囲を明確に指定する。保存された範囲は、いかなる明確な選択にも同意しなければならない。CLI は、外部のバイトを、明示的に提供された地元ファイルの論点からのみ読み取ります。成功した JSON 出力には SDK の結果が含まれています。 `auditVerification`.

共有PCMフィクション `mixedPackage.auditScope` 3つの国旗が残っている。それは、比較プロセスのパラメーターリソース、その依存性、および観測環境に属する構成リソースを含みます。これらのIDのいずれかを削除すると、 `SDK.UNRESOLVED_RESOURCE` 保存された範囲を確認する。

対象 `identified-method` あるいは `human-protocol`完全な方法またはプロトコルアーティファクトをその基準のリソースIDに従って提供し、強制確認者を呼び出す。返還した `externalCriterion` 方法単位、比較と限界、あるいは人間の問題を持ち歩く。人間のプロトコルは、 `human-decision` ベースメソッドレポートについて、 `reportedMethodMeasurement` 内部計算のみを説明します。たとえば、3ポイントの指定値が3点の範囲を満たす。 `greater-or-equal`」このチェックは、報告された値を使用し、方法をアーティファクトに曖昧に残します。

最後に渡る `true` タイプスクリプトまたは `include_dependencies=True` Python では、アクセス可能なリソース依存グラフを確認します。結果の範囲は、 `implementation-observation-transitive-bindings`」含む `directResourceIds` それぞれの結びつき `dependencies`」たとえば、主題とプロトコルが一つの保存状態に依存している場合、そのIDの下で1回の状態バイトを提供します。検証人はその長さを総合限に1回計算し、両方の依存性リンクを報告します。

請求または観察がプロセスを名付けた場合、検証人も返信します。 `provenance` プロセス、環境およびソフトウェアID、参照されたランダムストリーム、依存プロセスID、リソースIDを含むライン。別の環境でのみ利用可能なソフトウェア ID は、解像度が失敗します。これらの行のリソースエントリーは、地元の宣言解散を証明します。完全な結果が残る。 `bindings`.

トップページ > パス `includeDependencies` 続く → `true` のために `includeProcessResources`」パイソン、パス `include_process_resources=True`」返還した `processResourceIds` プロセスに含まれるIDをリストする `bindings`」参照プロセスによって使用される種子は、その宣言されたリソースIDの下で供給される必要があります。両方のオプションが有効である場合、種子およびその他のプロセスに由来する資産も依存度の根として役立ちます。共有資産は、同じバイト予算に対して1回計算します。TypeScript の第三のオプションボーリーを使用して、独立して観測環境を選択するか、Python で_observation_environment_resources=True を含む。たとえば、プロセスなしのレポートでは、保存された環境構成とその依存性をTypeScript旗(真実、偽り、真実)で確認することができます。結果は観察EnvironmentResourceIdsです。環境のない人間の決断には、空っぽのリストがあります。

`checkImplementationOffer(source, maxByteLength, offerId, request)` / `check_implementation_offer` 1 つのオファー ID と 1 つまたは複数のリクエストを取る `{module, family, version, action}` ラウンドとオプション `limits`」それぞれのラインは、そのオファーに1つの主張と一致する必要があります。数値の要請値は必要とされる計算; 要請は、サポートされるべきすべての値をリストします。結果報告 `unsupported`, `unavailable`, `unknown`あるいは `declared-match`結果は、その前例の順序で、総合状態について。単にテキスト制限された主張、無視された要求の制限、またはまだ解決する必要がある世代のオファーは、未知の発見を生み出します。宣言された試合は、実行時間の可用性、確認された証拠、または実行許可を確立しない。

```js
const profile = inspectImplementationProfile(profileBytes, 16_384);
const declaredOffer = profile.offers.find(offer => offer.id === "basic-reader-offer");
```
<a id="vst3-ostf-tools-descriptor-decoding"></a>
### VST3 OSTF ツール デコード

`parseDraftToolDescription(bytes)` / `parse_draft_tool_description(bytes)` 発見インターフェイスから得られた UTF-8 バイトを、65,536 バイトの制限で解除します。JSONと修正、運用、ターゲットおよび要件機能フィールドをチェックします。返還された能力を、 `negotiateDraftTool` / `negotiate_draft_tool` ホストの能力、ターゲットおよび利用可能な機能。

`parseDraftVelocityChanges(bytes)` / `parse_draft_velocity_changes(bytes)` JSON を制限したアレートを解除する `[{"noteId":"n1","before":60,"after":72}]`」削除された変更をホストのスケジュールに移動したり、既存の選択および修正情報とともにルートを保存したりします。

### 共通のツール提案要求

`encodeDraftToolProposalRequest(host, tool, target, features, operation, inputBytes)` / `encode_draft_tool_proposal_request(...)` は、現在の対象と利用可能な機能で合意できた操作をUTF-8 JSON要求にする。入力JSONは呼出側が用意し、そのバイトを保持する。交渉が成立しない場合は `SDK.INVALID_ARGUMENT`、囲みを含む要求が65,536バイトを超える場合は `SDK.RESOURCE_LIMIT` を返す。

`parseDraftToolProposalRequest(bytes)` / `parse_draft_tool_proposal_request(...)` は、改訂、操作ID、対象種別、入力の4フィールドを検査する。操作固有の入力検証、権限確認、編集確定は利用先が扱う。生成したバイトはC++の `readToolProposal` に渡せる。[共通提案搬送の試作仕様](../spec/6.0/OSTF_TOOLS_DRAFT.ja.md#共通提案搬送の設計方針)

<a id="note-split-editing"></a>
### 分割編集

`parseDraftNoteSplits(bytes, selectedNotes)` / `parse_draft_note_splits(...)` ホスト所有者に対する議案の分割をチェック `{noteId,startTick,endTick}` 間隔それは注文、非超越、制限とスピードをチェックし、ノーオップとして空っぽのストライキリストを残します。ホストの修正および編集処理のための提案データを返します。 [共有例](../../../../sdk/fixtures/tool-note-split-cases.json)

`stageDraftNoteSplits(bytes, selectedNotes, expectedRevision, currentRevision, reservedIds, newNoteIds)` / `stage_draft_note_splits(...)` 修正を確認し、ノートIDを割り当てます。既存および持続可能なIDを提供する `reservedIds` そして、それぞれの脳卒中のための新鮮なIDは、グループ内の最初の後です。返済されたプランは、最初のストライキでソースIDを保存し、No-opグループを無視します。ホストはまだ参照を確認し、編集を継続します。

`writeDraftCoreNoteSplits(source, expectedIdentity, maxBytes, trackId, clipId, selectedIds, proposal, newNoteIds)` / `write_draft_core_note_splits(...)` prepares an edited standalone Core 5.4.0, 6.0.0-draft.1 or 6.0.0 candidate for the basic direct-Note subset. It derives the selected intervals from the pinned Score, checks new IDs against Score Notes, and updates the selected Note rows and any Harmony Scale targets that refer to them. Finite Performance Plans with valid source selectors and Track parts are retained; a Visit Part may replace an explicitly named playingRole Direction on the same Track if it intersects the Visit. Conflicting timed roles must be explicitly replaced. Valid pitchRange Directions are retained without transposing the selected notes; the writer checks interval overlap, pitch bounds and any declared instrument range. It also preserves improvisation Directions that use an explicit scale, the declared Song scale, or a recognized effective tonal Key throughout the direction interval. Key changes at the exclusive end do not affect eligibility. Timed Harmony Scales are preserved if their references resolve and referenced scales do not overlap within the Direction. A Scale targeting a split Note retains the original target and gains each additional fragment ID immediately after it, in stroke order. The Scale timing is unchanged. It does not quantize pitches to that scale. Each generated stroke inherits explicit release velocity, probability 0 or 1, and the relative velocity deviation. Omitted attributes stay omitted. Fractional probability and any resulting velocity endpoint outside 1–127 are outside the supported scope. The host still owns its revision guard and persistence. Companions and richer Note or Score references are outside this write path. Core 5.4.0のChordは、一意なID、Tick区間、ラベル、指定されたルート・半音間隔・ベース・ボイシングを検査して保持する。Chordを指すScaleの対象IDは維持する。Core 5.4.0の拡張Directionは、一点のatまたはstartとdurationによる区間、および名前空間付きのparametersを検査して保持する。data内の独自参照は解釈・変換せず、独自ツール側で分割後の適用を判断する。

候補者 OSTFP、パス `{ candidate: true }` タイプスクリプトまたは `candidate=True` Python で候補読者は、同じ同伴のレビュールールに従って保存されたZIPを再開します。見る The [候補者分割例](../examples/sdk/candidate-note-split.md) TypeScript と Python で

`writeOstfpNoteSplits(source, expectedIdentity, limits, trackId, clipId, selectedIds, proposal, newNoteIds)` / `write_ostfp_note_splits(...)` OSTFP 1.4 に同じサブセットを適用し、オリジナルのアーカイブアイデンティティを使用します。それはスコアの消化を新鮮にし、地元の資産を保存します。ルーティングのみの生産セッション 0.7.0 で、それはまた、生産スコアの結びつきとマニフェストドキュメントの消化を新鮮にします。他の同伴国は別々の審査を必要とします。

TypeScriptとJavaScriptのノート分割・スケール追加は、CoreとOSTFPのどちらでも、呼び出し時点の変更案のバイト列を保存処理に使います。ノート分割では選択と新規ノートID、OSTFPの保存ではZIP上限も呼び出し時に取り込みます。変更案の上限は65,536バイトです。

`resolveDraftVelocityScope(notes, startTick, endTick, defaultVelocity, selectedNoteIds?)` / `resolve_draft_velocity_scope(...)` アクティブ・トレイクからノートを受け入れる、 `id`絶対スコア `startTick` オプション `velocity`」解決した半開い範囲を Chord、Section、Take に提供します。明確な選択は範囲を狭め、空っぽになる可能性があります。結果は、欠けている著作価値を保有する。 `before: null` そして供給 `effectiveVelocity` 個別に処理する。

`resolveDraftVelocityTargetRange(bytes, maxBytes, kind, id, bounds?)` / `resolve_draft_velocity_target_range(...)` は Core 5.4.0、6.0.0-draft.1、または候補 6.0.0 で、IDを指定した Chord または Section の範囲を Score の tick に解決します。任意の境界を指定すると重なる範囲を返します（TypeScript では `{startTick, endTick}`Python はカップルを使います。リフレッシュリフレッシュが戻ってくる `null` / `None`」ホストは、アクティブを取るものを別々に供給します。

`resolveDraftVelocityOwnerSpans(startTick, endTick, spans)` / `resolve_draft_velocity_owner_spans(...)` ホストが提供する所有権のスペースを要求された範囲と交差し、注文した分割を返します。たとえばスペイン `[0,480)` AとAと `[480,960)` B 収益を取得 `[240,480)` そして、 `[480,720)` ある要請のために、 `[240,720)`」各スペースが含まれています。 `trackId`, `clipId` そして、 `takeId`」要請内にある欠陥や欠陥は拒否されます。

`resolveDraftVelocityCompSpans(trackId, regions, startTick, endTick)` / `resolve_draft_velocity_comp_spans(...)` ホストによって選択されたCore Compの注文地図 `compRegions` これらの所有権のスペイン。沈黙の地域を含む要求された範囲が戻ります。 `SDK.UNRESOLVED_RESOURCE`」ホストは、この API を呼び出す前に Comp とそのソース リファレンスを選択し、チェックします。

`resolveDraftCoreVelocityCompSpans(source, maxBytes, maxChecks, groupId, compId, startTick, endTick)` / `resolve_draft_core_velocity_comp_spans(...)` Core 5.4.0 と相続された Core 5.2.0 Take グループ レイアウトを受け入れる。それは、明示的に選択された Comp をプロジェクトする前に、Take Group の認証を制限します。未解決の Take/Clip 参照は、範囲が返却されるのを妨げます。Core 5.2.0 では、これが単なる Comp の読み取りです。Core と OSTFP は、書く APIs が文書化されたサポートされたバージョンを保有しています。

`inspectDraftCoreCompNoteLinks(source, maxBytes, maxChecks, groupId, compId)` / `inspect_draft_core_comp_note_links(...)` 選択したコンポーネントの有効化を返す `noteLinks` トラック、Take Group、Comp ID を搭載。リンクは明確に表示 `sourceNoteId` そして、 `outputNoteId` カップルホストのオーナーと修正チェックを使用して、ステージ変更を開始する前に。

`resolveDraftCoreCompOutputNotes(source, maxBytes, maxChecks, groupId, compId, noteIds)` / `resolve_draft_core_comp_output_notes(...)` 明示的に選択されたノートを Comp's で検索する `outputClipIds` トラック、クリップ、ノートID、著作スピードを返す(`before`)それは、Compインスペクションと同じコアバージョンを承認し、選択した出力クリップをリンクされたソースクリップから別々に保ちます。

`writeDraftCoreCompOutputVelocities(source, expectedIdentity, maxBytes, maxChecks, groupId, compId, selectedNoteIds, changes)` / `write_draft_core_comp_output_velocities(...)` 独自のCore 5.4.0候補者を準備し、選択された Comp の出力ノートに限定されます。保存されたアクティブ Comp、出力がフラッグ、リンクされたソースノート、および他のすべてのスコアバイトを可能にします。主催者は返還された候補者を承認します。

`writeOstfpCompOutputVelocities(source, expectedIdentity, limits, maxChecks, groupId, compId, selectedNoteIds, changes)` / `write_ostfp_comp_output_velocities(...)` オリジナルの OSTFP 1.4 アーカイブアイデンティティと同じ Comp 選択契約を使用します。それは既存のスピード同伴のレビューを適用し、サポートされたルーティングのみのスコアピンを更新します 生産とマニフェスト。

`resolveDraftVelocityOwnerNotes(startTick, endTick, spans, owners, defaultVelocity)` / `resolve_draft_velocity_owner_notes(...)` それぞれの分割を、それに合致するノートソースと組み合わせる。各源は持っている `trackId`, `clipId`, `takeId`, `notes` オプション `selectedNoteIds`」結果は、その所有権とスコットされたノートの隣の間隔を維持します。ホストはこれらのアイデンティティを使用して、書き込み可能なクリップのための編集を準備します。

`planDraftVelocityClipEdits(candidates, targets, proposals)` / `plan_draft_velocity_clip_edits(...)` グループは、CoreとOSTFPのバッチ作家によって受け入れられた編集記録に提案を分散させた。各ホストが提供するターゲットマップは、オーナーが `targetTrackId` そして、 `targetClipId`」各提案は、所有者と一つの提案を結びつける。 `change`」ノートIDは目的地と共有する必要があります。欠けているターゲット、範囲外のノート、ステール値、または繰り返し目的地ノートブロックの計画。

対象の [採択 固定](../../../../sdk/fixtures/tool-adopted-velocity-cases.json) セクションをテック480でタックスイッチを通してホスト範囲で交差するモデル。2回目のクリップは、480点から始まりますので、その地元のノートスタートは320点でスコア800点として範囲解像度に移行されます。TypeScript および Python ツールテストでは、この固定を使用して範囲解像度、オーナーの選択、編集計画、および OSTFP の再開を接続します。

`writeDraftCoreVelocityBatch(source, expectedIdentity, maxBytes, edits)` / `write_draft_core_velocity_batch(...)` 個別のトレック/クリップオーナーごとに1個の編集を使用して1個の独立したコア候補者を準備します。各編集は、選択したノートIDと変更を提供します。失敗したクリップエディットは候補者を出さない。

`writeOstfpVelocityBatch(source, expectedIdentity, limits, edits)` / `write_ostfp_velocity_batch(...)` オリジナルの OSTFP 1.4 アーカイブアイデンティティと同じ編集を受け入れる。候補者 OSTFP パス `{ candidate: true }` タイプスクリプトまたは `candidate=True` Python で作家は単一クリップの同伴レビューを再開し、それぞれの編集をチェックし、選択した読者と共に生じるZIPを再開します。どのクリップでも、ステンレスアーカイブのアイデンティティまたはステンレス値は、完全なバッチを拒否します。

TypeScriptとJavaScriptのCore・OSTFPの一括編集とComp出力の編集は、呼び出し開始時に入力の識別情報、選択と変更案、OSTFPの場合はZIP上限も確定します。Promiseの待機中にアプリが選択や次の編集案を変更しても、先に開始した保存結果には影響しません。

VST3 ホストの場合、C++ SDK `readVelocityProposal` これらのバイトは、IIDの提案草案から引き出されます。手続きを交渉した後、Snapshotを提供します。 `[{"noteId":"n1","before":60}]`. [Windows フィクションと配布チェック](cpp/README.md)

`parseDraftScaleAdditions(bytes, startTick, endTick)` / `parse_draft_scale_additions(bytes, start_tick, end_tick)` ホストが所有する半オープン スコア ティック 範囲に対して限られた、追加のみ スケール 負荷をチェックします。ホストはまだ現在のスコアとレビューをチェックし、交渉する前にチェックします。

`stageDraftScaleAdditions(bytes, startTick, endTick, expectedRevision, currentRevision, existing)` / `stage_draft_scale_additions(...)` (現在のスコアの完全なリストのスケールの位置を承認する)`id`, `start`, `duration`)それは、ステール修正、現在のスケールに対してIDを複製し、上昇する追加を拒否します。作業は、ホストが監査の監視下で行うためにチェックされた追加を返します。

確定候補を作る前に、既存Scaleの空・欠落・重複IDと不正な時刻を構造エラーとして拒否する。

対象の `DraftOstfpScaleHost` プロデューサーは同じ候補者を選択します。トランザクション履歴を通じて選択およびスケジュールのための1つのフォーマットを使用し、Undoは正確なオリジナルアーカイブを復元します。

6.0.0 候補者には、スケールコンテキストリーダーと独立した作家が直接候補者コアを受け入れる。同様の提案を継続するために、候補者 OSTFP、通過 `{ candidate: true }` に `writeOstfpScaleAdditions` あるいは `candidate=True` に `write_ostfp_scale_additions`.

`writeDraftCoreScaleAdditions(source, expectedIdentity, maxBytes, startTick, endTick, proposal)` / `write_draft_core_scale_additions(...)` 選択したスコアの正確なアイデンティティをチェックし、有効な追加を追加します。 `harmony.scales` 単体の Core 5.4.0、6.0.0-draft.1、または候補 6.0.0 の文書が対象です。原本、編集後のバイト列、再読込時の検査結果を返します。リビジョンを確認したうえでの保存はホストが担当します。

`writeOstfpScaleAdditions(source, expectedIdentity, limits, startTick, endTick, proposal)` / `write_ostfp_scale_additions(...)` OSTFP 1.4 ファイル全体のアイデンティティを使用します。スケールを適用し、マニフェストスコアの消化を更新し、地元の資産バイトを保存し、結果を再開します。オプションルーティングのみ 生産 0.7.0 は、スピードを節約するように同じ狭い同伴範囲を使用します。著者はそのスコア消化と関連するマニフェスト文書消化を更新します。他の同伴、外部資産、マニフェストメタデータおよび拡張子はこの範囲を超えています。

`inspectOstfpProductionHostExtension(source, limits, namespace, version)` / `inspect_ostfp_production_host_extension(...)` 合致生産を参照 `hostExtensions` 支払い呼び出しは、アプリケーション所有の名称スペースとバージョンを提供します。 `org.example.host` そして、 `1.0`」結果には、パルセッドの負荷とプロダクションメンバーおよびアーカイブの正確なバイトが含まれます。失われた試合が復帰。 `null` / `None`」パイロットは応募データです。パス `{ candidate: true }` タイプスクリプトまたは `candidate=True` Python でプロダクション候補を検証する候補読者は、継承された拡張封筒を有効にし、メンバーバイテを保存します。

`replaceCandidateProductionHostExtension(source, expectedIdentity, limits, namespace, version, payload)` Python 同等式 `replace_candidate_production_host_extension` JSON オブジェクトを既存でユニークに特定された候補者拡張子に置き換える。呼び出しは、正確なベースアーカイブアイデンティティとUTF-8 JSON バイトを提供します。著者はデータとマニフェスト・プロダクションの消化だけを変更し、その後パッケージを再開します。 `addCandidateProductionHostExtension` / `add_candidate_production_host_extension` 新しい名称スペース/バージョンカップルを追加し、複製を拒否します。 `removeCandidateProductionHostExtension` / `remove_candidate_production_host_extension` 既存のカップルを取り除き、支払い負担を取ることなく。最後のアイテムが削除されたときに、空っぽのライトが残ります。生産消化依存症、内蔵証拠および保存されたオーディオモデルレンダーは別々のレビューを必要とします。スコア変更の書き込みとプロジェクションは、支払い負荷が存在するときに別々のレビューを必要とします。

`transferReviewedProductionHostExtension` / `transfer_reviewed_production_host_extension` 固定 OSTFP 1.4 ソース、そのレビューされたアイデンティティ、候補者のターゲット、そのレビューされたアイデンティティ、制限、名称スペース、バージョン、ホストレビューされた JSON ビートを取得します。両方のZIPはそれぞれのアイデンティティと一致する必要があります。情報源は延長を宣言しなければならず、候補者はそれを新しい入力として受け入れなければならない。ホストは支払い負担とその適用性を決定します。

結果は `inspectionScope` / `inspection_scope` は、 `package` OSTFP 1.4と候補者パスについての認定見る The [ホスト拡張編集例](../examples/sdk/candidate-production-host-extension.md)」OSTFP 1.1.0 で Core 5.1.0 と Production 0.4.0 では、 `legacy-production`」このパスは、結びついたZIPとスコアと生産の消化器、バージョン、スコアの結びつきをチェックします。完全パッケージ認証および編集/保存サポートは別々に残ります。




和声範囲の読み取り "readDraftScaleContext" / "read_draft_scale_context"。和声文脈の読取結果は原本、PPQ、要求区間と、半開区間に交差するChord・Scaleを含む。元の順序と各項目の全フィールドを保つ。区間外を含め同種のID重複と不正な時刻を拒否する。確定時のID検査はScore全体を対象とする。


Production Session 0.7.0では、有効・無効またはバイパス状態を問わず、ネイティブVST3のutilityまたはinstrumentで、Portable DSP・専用オートメーションがないデバイス列を、各IDに一意の所有チャンネルがあり経路検査に合格する場合に保持できる。順序、enabled・bypass、プラグイン記述子と指定されたonUnavailableは維持する。Score編集に伴うツールの再実行やレンダーの再生成は行わない。stateAssetIdがあれば、明示的に束縛されたローカルのpluginStateを原本のバイトで保持する。状態参照が未解決の場合は production-plugin-state-unresolved を報告する。SDKはプラグインをロードせず、発見はホスト側のIID照会で行う。


再オープン時の保存済みデバイス列は channel.deviceIds の順序で取得する。enabled、bypass、プラグイン記述子、onUnavailable、状態素材の解決状況を返し、解決済みのローカル素材だけを元のバイトで取得できる。これは保存時点の値であり、オートメーション適用後の状態は別途評価する。 TypeScriptでは project.inspectProductionDeviceChain(channelId)、Pythonでは project.inspect_production_device_chain(channel_id) を使う。


ベロシティ提案の空配列は変更なしを表す。ホストは書き出しやUndo登録を行わず、改訂番号を進めない。

VST3ホストからのScale提案取得には、C++の `readScaleProposal` と `IScaleProposal` を使用する。要求には `readDraftScaleContext` または `read_draft_scale_context` で取得したPPQ、区間、コード、スケールを渡す。`encodeDraftScaleContext` または `encode_draft_scale_context` はこの5項目だけをUTF-8 JSONにし、65,536バイト超を拒否する。返却バイトはホストでステージし、Score保存には別途、原本の識別子と改訂を照合する。 [VST3連携手順](cpp/README.md)

TypeScriptとPythonの `DraftOstfpScaleHost` は、単一OSTFP向けのインメモリ参照実装です。`select` で和声文脈を取得し、`stage` で提案を検証して保存候補を準備し、`commit` で採用します。`discard` で保留候補を破棄できます。`undo` は採用前のアーカイブ全体を復元し、改訂を進めます。Pythonでは `select` の結果の `context` に和声文脈、`commit` や `undo` の結果の `archive` にアーカイブがあります。永続ストレージへの書き出しと復旧は呼び出し側が管理します。


### Portable DSPフォールバック置換の候補検査

verifyDraftDspFallbackReplacement／verify_draft_dsp_fallback_replacement は、原本OSTFP、原本のSHA-256と長さ、作成済み候補OSTFP、読み取り上限、代替IDを受け取る。対象代替、対応するProduction領域、新規ローカル音声と明示束縛、関連するハッシュだけを更新した候補を受理する。新旧素材のメディア型、サンプルレート、フレーム数、チャンネル数、宣言済み長さは一致させる。成功時は候補バイトと新素材の識別子を返す。永続化直前の競合照合と保存はホストが管理する。

ストレージへの確定には adoptDraftDspFallbackReplacement／adopt_draft_dsp_fallback_replacement を使用する。既存のDraft Adoptionチェックポイントを初期化してから確定IDと同じ原本・候補を渡す。検証後にストレージの改訂で比較交換し、プロジェクトと確定受領記録を一括保存する。再送では同じ受領記録を返し、同一IDを異なる候補に使うと SDK.IDEMPOTENCY_CONFLICT を返す。受領記録の dspFallbackReplacement.alternativeId は置換対象を表す。生成採用の outcome はこの操作には存在しない。

<a id="ostfp-host-inventory"></a>
## OSTFP ホストインベント

`await inspectOstfpHostInventory(project)` / `inspect_ostfp_host_inventory(project)` 5.4 合致した本土草案または候補者パッケージ検査の結果を取得します。報告書には、オリジナルのZIPアイデンティティ、保存されたマニフェストと同伴のバージョン、資産説明、正確なメンバーパスとアイデンティティを含む地元の結びつきが含まれています。試合関連 `documentPath`, `resourceKind`そして、 `resourceId` 一緒に。無制限の資源、未解決の外部資産ID、および必要な曖昧な文書は、レポートに表示されます。 `externalAssets` URIとオプション消化を含む保存された外部説明者をリストし、デフォルトを空のリストにリストします。検査はこれらのURIを指示しません。欠けている外部記述 `onMissing: fail` このAPIが実行される前にパッケージ検査によって拒否されます。歴史を含む先住民パッケージの場合、レポートには history.sourceHistoryId と history.entries も含まれています。それぞれの入力は、保存されたコース、タイプ、バージョン、SHA-256およびバイトの長さを持ちます。インベンチャーは、ネズミのZIPを開くことはありません。API は保存された状態を説明し、ホストサポートの決定とメディアの解読を呼び出しに残します。

一覧取得と外部素材の照合は、検査済みManifestの関連しないメタデータに高精度の値があっても使えます。呼び出し元は引き続き元のアーカイブのバイト列を参照できます。

`preflightEditionOstfp` / `preflight_edition_ostfp` は複数の外部素材の阻害要因を `findings`で、対象素材のIDとManifest内の位置も返します。ホストは再試行の前に、欠落したファイル、ハッシュの不一致、未宣言のIDをまとめて表示できます。素材の確認に失敗すると読み込みと試聴は拒否されます。原本のバイトは保持できます。 `inspectEditionOstfp` / `inspect_edition_ostfp` と版別のバリデーターは引き続き最初の拒否を返します。 [共通の引き継ぎサンプル](../docs/SDK_ADOPTION.md#open-a-project-with-authorized-external-bytes)

`validateEditionOstfp` / `validate_edition_ostfp` 最初のエラーの特定されたターゲットを次のように明示します。 `errorTargetId` (任意)または `error_target_id` (`None` 未使用時)。 開始のpreflightはこの同じ価値をとして使用します `findings[].targetId`. 重複するマニフェスト結合レポート `SDK.INVALID_MANIFEST` 後列の `/bindings/<index>` ポインタ、対象のリソースIDで。 以前に公開された拒絶と元のアーカイブ保存はまだ適用されます。 [ビンディング診断契約](PROJECT_BINDING_DIAGNOSTICS.ja.md)

開封時検査では、外部素材の権限宣言が欠落または不正な場合に SDK.INVALID_MANIFEST を返し、対象素材IDと /externalAssets/<index>/authorizationRequired を示します。ハッシュが一致する素材を指定しても、その宣言は無効です。ホストは検証済みスコアの概要を読み取り、元のアーカイブを保持できます。

外部素材IDが重複するか、同梱素材にも割り当てられている場合、開封時検査は外部宣言のid項目にSDK.INVALID_MANIFESTを返します。診断の原因から、外部IDの重複と同梱素材との衝突を区別できます。検証済みスコアの概要と元のアーカイブは保持できます。

`ostf::preflightOstfpExternalAssets(archive, supplied, maxManifestBytes, maxMemberBytes, maxSuppliedBytes)` はC++プレビューの `OstfpExternalAssetAssessment`を返します。ZIPの検査結果と、ホストが選択したファイルのバイト列を渡します。ローカルのメンバーを照合したうえで、外部素材の診断をManifest順に、未宣言の入力IDを入力順に返します。ホストは外部素材を使った再生を案内する前に結果を確認できます。このプレビューは素材の同一性を確認します。 [C++読込API](../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp)

`validation::preflight_ostfp_external_assets(archive, supplied, max_manifest_bytes, max_member_bytes, max_supplied_bytes)` は `Result<OstfpExternalAssetAssessment, ByteError>` を返します。ZIPの検査結果と、外部素材IDとバイト列の組のスライスを渡します。診断の順序は共通で、素材の紐付けの前に、アーカイブと渡された素材のSHA-256を確認します。 [Rust読込API](../../../../sdk/rust/src/manifest.rs)

`ostf_package_c_abi_version()` で、オプションのCパッケージライブラリのABIの版を確認できます。 `ostf_package_preflight_external_assets_v1` は、バイト数を制限したアーカイブ、呼び出し元が利用を許可した素材のバイト列、ホストの上限値を受け取ります。呼び出し元のバッファにUTF-8のレポートを書き込みます。バッファが足りない場合は必要なバイト数を返し、既存のバイトを保持します。OKはレポートが取得できたことを示します。ホストは再生前に診断を確認します。 [Cヘッダー](../../../../sdk/cpp/include/ostf/package_c.h)

Package C ABI 1の任意関数 `ostf_package_check_archive_sha256_v1` は、ホストが指定したローカル素材を開く前に、原本バイト列を前回のレポートの小文字SHA-256と照合する。戻り値は `OSTF_PACKAGE_C_OK` が一致、 `OSTF_PACKAGE_C_STALE_ARTIFACT` が不一致を示す。ZIP内部は解析しない。一致後は同じ不変のバイト列を開封プレビューに渡す。 [Cヘッダー](../../../../sdk/cpp/include/ostf/package_c.h)

<a id="recheck-a-reviewed-archive-in-package-c"></a>
#### Package Cで評価済みアーカイブを再検査する

ハッシュ照合済みのスコアで版や形式が適合しない場合、Package Cの開封関数は実際のスコアメンバーの /version または /format に SDK.UNSUPPORTED_FORMAT を返します。埋め込みスコアの版の不一致を manifest.json の /score/version と SDK.INVALID_MANIFEST で処理していたクライアントは、新しい位置とコードにも対応してください。Manifestの宣言版に問題がある場合は、引き続きManifest上の位置を返します。

任意の関数 ostf_package_preflight_reviewed_opening_v1 は、アーカイブのSHA-256照合と開封をPackage C ABI 1の一度の呼び出しで行います。評価済みの64バイトの小文字ハッシュを渡します。一致すると従来の開封報告を返します。不一致では /originalIdentity/sha256 にSDK.STALE_ARTIFACTを返し、原本のバイト列は保持できます。ZIPの展開と素材の内容検査は省略されます。

[Cヘッダー](../../../../sdk/cpp/include/ostf/package_c.h) · [受入試験例](../../../../examples/sdk/test_package_c_reviewed_opening.py)

<a id="package-c-detailed-report"></a>

安定した `ostf_package_preflight_opening_v1` そして、 `ostf_package_preflight_reviewed_opening_v1` パッケージC ABI 1バッファとエラー契約を共有します。 それぞれの操作のために、使用して下さい `status` そして、 `reason` ホストが次の検証をしなければならないかを決める。 [安定的なレポート分野](../../../../sdk/SCOPE.json) · [独立した再生](../../../../examples/sdk/test_package_c_reviewed_opening.py) JSON レポートは、宣言された OSTFP と スコア バージョンと、各操作のステータスと理由を追加します。 `preserve: ready` は呼び出し側が原本をバイト単位で保持できることを示します。 `readScore: ready` 境界スコアの概要を覆います。 完全な版の読書、編集、保存されたaudioのプレビュー、オフラインのレンダリングおよび実時間実行はそれぞれ自身の点検を要求します。 サポートされていないバージョンのペアとブロック資産の検索は、それらの操作を防止します。 発信者は許可されたバイトだけを供給し、元のアーカイブをリトライするために保持します。 オプションの外部資産が欠落している場合、開口部レポートには、 `unresolved-external-asset` をManifestのパスとJSON Pointer付きで返します。この警告があっても、検査範囲内のスコア概要を読めます。渡されたバイト列が宣言済みSHA-256と一致しないときは、任意素材であっても開封を停止します。

パッケージ C ABI 1は含んでいます `retainedAudioCandidates` 境界リーダーが検証された制作セッションとポータブルですべての選択肢を識別することができるとき、その開口部報告 DSP ドキュメント. エントリーは、代替、デバイス、グラフ、境界オーディオアセット、保存領域を特定します。 IDs. 保存地域 IDs グループ メンバーシップとミュート フラグが同意したときに保存されたアクティブな Comp の材料化された出力を含める. 未解決の会員または未知のプロフィールは、フィールドの不在を残すことができます. Compセグメントのタイミングとオーバーライドの訪問が必要 edition-level チェック. 候補レポート `assetStatus: bound` そして、 `relationship: unassessed`. 保持されたレンダーの入力対象を確認し、使用前にオーディオをデコードします。 省略されたリストは、C が完全な在庫を確立しなかったことを意味します。 運用状況は、次のホストチェックを管理します。

開封時の検査では、保存済みテイクグループの所属を確定できず、保持レンダー候補一覧を省略した理由を確認できます。重複参照は conflicting-region、参照先リージョンの欠落は missing-region、採用コンプの欠落は missing-active-comp、グループの所属先として使えないチャンネルは invalid-take-group-channel を返します。所見には照合済みProduction文書のパス、参照のJSON Pointer、リージョンまたはテイクグループのIDが入ります。エディションの読込とレンダーにはそれぞれ別の検査があります。

リージョンの重複参照、所属チャンネルの不一致、保存済み選択とミュート設定の矛盾には conflicting-region を返します。診断の位置は、該当する参照またはリージョンの mute フィールドです。

保持レンダーが参照するリージョンの mute が欠落しているか真偽値でない場合、C・Python・JavaScriptは同じProductionメンバー、項目、リージョンIDで SDK.INVALID_MANIFEST を返します。エディション読込、編集、試聴、レンダーはブロックされます。検証済みのスコア概要とOSTFP原本は利用できます。

ホストはOSTFP確認時に記録したSHA-256を、JavaScriptではexpectedArchiveSha256、Pythonではexpected_archive_sha256で渡せます。SDKはZIPを解析したり提供素材を調べたりする前に、取り込んだ原本のハッシュを照合します。差し替えがあれば実際の原本識別情報を保持し、/originalIdentity/sha256にSDK.STALE_ARTIFACTを返します。ホストが新しい原本を確認するまで、開封は拒否されます。

readScore の準備ができたら、C レポートのスコアオーバービューをパッケージ化できます。 このフィールドには、検証済みのスコアメンバーパス、フォーマットバージョン、ソングタイトル、PPQ、バイトIDが含まれています。 スコアが検証に失敗したときにフィールドは不在です。

Package Cの開封レポートでは、外部素材の欠落や不一致でOSTFP全体を開けない場合も、範囲を限定したスコア概要を参照できます。対応する版の組み合わせ、同梱バイトの照合、スコアの検査に通ることが必要です。スコアの検査にも失敗した場合は、両方の問題を報告し、原本を保持します。

別のローカルメンバーの検証に失敗した場合も、C開封プレビューは独立したスコア概要を読めると判定できる。宣言済みSHA-256とスコア構造を照合したバイト列だけを使う。スコア自体が不正なら概要の読込も止まり、メンバーの問題が残る間は全体の読込、編集、試聴、レンダリングを止める。

アーカイブと各ファイルのハッシュを照合した後、検査範囲内でスコアを読み取れない場合は、宣言された格納先を示す診断を返して処理を止めます。報告には原本の識別情報が残るため、呼び出し側はバイト列を保持し、修正後に再試行できます。 宣言されたファイルがSHA-256照合に失敗すると、開封の報告にZIP内のパス、不一致の診断、原本の識別情報が入ります。ホストが修正済みのアーカイブを開くまで、読込と実行は停止します。

ZIPの構造が正常でも、メンバーのSHA-256が宣言と一致しない場合、manifestPointerがmanifest.json内のハッシュ欄を示します。memberPathはZIP内のメンバーを示し、文書や素材にIDがあればtargetIdで返します。

埋め込み素材のsizeBytesが有効な値でも、実際のメンバーの長さと異なると、長さの不一致を報告します。報告には素材ID、ZIP内のパス、ManifestのsizeBytes欄の位置が入ります。sizeBytesとSHA-256が両方異なる場合は、sizeBytesを先に報告します。

付随文書やメタデータが必須で、その意味を解釈できない場合、opaque-required-documentが文書ID、ZIP内のパス、Manifestのrequired欄を返します。スコアの確認と原本の保持は引き続き可能です。編集、保存済み音声の試聴、オフラインレンダー、リアルタイム実行の可否に確認が必要な場合は、required-companion-semantics-requiredを返します。ホストは対象操作に必要な文書の意味を確認してから続行します。

ネイティブ開封プレビューは、Production Session 0.8.0のプロファイルと、チャンネル一覧が空でない配列かどうかも確認します。検査で不備が見つかるとプロジェクト全体の操作を停止し、検証済みのスコア概要は引き続き読み取れます。付随文書の全検証はエディションのリーダーで行います。

Production Session 0.8.0が古いスコア版やハッシュを参照する場合、プレビューは制作文書と参照フィールドの位置を返します。原本をそのまま保持でき、個別に検証されたスコア概要も読み取れます。

OSTFP 2.0.0のPortable DSP 1.1.0について、ネイティブ開封プレビューは記録された制作文書のSHA-256を、照合済みの制作文書と比較します。不一致の場合はDSP文書のパス、ID、参照フィールドを示します。グラフ全体と実行の検証は別途行います。

ネイティブの開封プレビューは、Musical Expression 1.1.0に記録された制作セッションのSHA-256も照合します。参照が古い場合はプロジェクト全体の開封を止め、Expression文書のパス・ID・該当フィールドを返します。スコア概要は参照でき、原本は保持されます。

ネイティブの開封プレビューは、Portable DSPとMusical Expressionのスコア参照を、照合済みスコアの版とSHA-256と比較します。不一致の診断では付随文書のID、格納先、該当する参照フィールドを返します。原本は保持され、スコア概要を引き続き確認できます。

付随文書にスコアの文書IDまたは改訂IDが記録されている場合、開封レポートは同梱スコアと照合します。不一致の診断には付随文書のID、格納先、該当するスコア識別フィールドが含まれます。C APIのスコア概要は参照でき、原本は保持されます。

`inspectSuppliedOstfpExternalAsset(project, assetId, source, maxByteLength)` / `inspect_supplied_ostfp_external_asset(project, asset_id, source, max_byte_length)` 承認後、ホストが既に取得したバイトを受け入れる。パッケージアイデンティティ、資産ID、キャプチャされたバイト、そのアイデンティティを返します。宣言されたSHA-256は合致するか、呼び出しが上昇する必要があります。 `SDK.STALE_ARTIFACT`」ゼロ `declaredSha256` つまり、マニフェストは検証するための消化を提供しなかった。パッケージコンテンツ、リンク、未解決のIDは保存された値を保持します。

<a id="archive-baseline-generation-during-migration"></a>
## アーカイブ ベースライン 移住中の世代

渡す `{ archiveGenerationPath: "generation.json" }` に `planNativeOstfpMigration` そして、 `migrateOstfpToNativeDraft`あるいはパス `archive_generation_path="generation.json"` 彼らのPythonの同等のもの。コースは、チェックされたマニフェストで世代文書を選択する必要があります。プロジェクトの草案は、ZIPの正確な基盤を歴史として保存し、選択した宣言、その結びつき、およびアクティブパッケージからアーカイブされた文書にのみ結びついた資産を取り除きます。共有資産が保有されている。既存の歴史を再開するAPIを使用して、元のベースラインプロジェクトを再開します。

<a id="author-a-request-from-an-archived-generation-candidate"></a>
### アーカイブされた世代候補者の要請を書く

移住史のオリジナルパッケージを復元します。新鮮なコンテキストを作成するために選択した結びついたスナップショットを移行し、そのスナップショットに対してリクエストを書きます。例えば、復元されたパッケージで歴史的な候補者の出力については、

```ts
const restored = await restoreDraftMigrationSource(archive, archiveLimits, baselineLimits);
const source = restored.output.copyBytes();
const fresh = await authorMigratedGenerationContext(source, baselineLimits, snapshotLimits, {
  sourceContextId: historicalOutputContextId,
  contextId: "fresh-output",
  maxDocumentBytes: 4096,
});
const issued = await authorMigratedGenerationRequest(
  source, baselineLimits, fresh.migration.output.copyBytes(), snapshotLimits,
  fresh.context.copyBytes(), 4096,
  { candidateId: historicalCandidateId, contextRole: "output", snapshotLimits },
  { id: "fresh-request", trackId, startTick, durationTicks, instruction },
);
```

新しく移転したスナップショットからトラックと範囲を提供します。SDKは、新しい要請とその明確な歴史的線形を返します。固定例 12 チェックは、新しいコンテキストアイデンティティを確認し、歴史的なリクエスト ID を再利用して TypeScript で拒否されることを確認します。

固定ベースラインを抽出し、TypeScript SDKを構築した後、 [歴史・候補の概要](../../../../examples/sdk/generation_from_history.mjs) とのこと `node examples/sdk/generation_from_history.mjs`」復元されたアーカイブとリクエストの結びつきをチェックし、候補者編集APIに決定的な1ノート編集を提出し、アーティファクトアイデンティティとアーカイブされたExpressionレポートパスを印刷します。候補者は、ホストによる明確な採用決定のための利用可能である。

オプションアルゴリズムは、インストールされたSDK入力ポイントを選択します。オフラインディストリビューションチェックはこの論点を使用して、新しくインストールされたnpmアーカイブに対して同じ例を実行し、その出力を保存します。 `verification.json`.

Direct Clip スピードは、値を変更すると、現在の文書に基づくコア拡張子を拒否します。 `SDK.UNSUPPORTED_FORMAT`」エラーは拡張名スペースを指します。同じチェックは、パッケージ作家が直接のクリップ作家に委任する場合にも適用されます。現行のオブジェクト拡張子では、すべての参照が影響を受けていないノート、クリップ、またはトラックにユニークに解決される場合に書き込みがサポートされます。変更されたノートとそれらが含まれているクリップとトラックは、未解決またはサポートされていない参照と同じレビュー診断を引き起こします。結合されたコア 5.4 ノート シェルターは、最初のフレームで再利用されるノートを含む、分割される各ソース ノートに対して同じチェックを使用します。

<a id="extract-baseline-companions-for-migration-review"></a>
## 移住レビューのためのベースライン同伴を抽出

用途 `extractOstfpMigrationReviewCompanions(source, limits, maxExtractedBytes)` あるいは `extract_ostfp_migration_review_companions(source, limits, max_extracted_bytes)` ベースライン移住プレフライトによる生産または同伴のレビューに掲げられた正確なメンバー、サポートされていないサプリメントを含む、必要な曖昧な文書、およびスコアに掲げられたスコアを取得する。 `vocal-references-unverified`」結果には、オリジナルのZIPとそのアイデンティティ、ブロッカーおよびメンバーの正確なバイトとアイデンティティ、および抽出されたメンバーの合計長さが含まれます。抽出制限はZIP検査制限から独立しています。限界を超える上昇 `SDK.RESOURCE_LIMIT`」証拠再発決定は、既存の証拠APIを通じて利用可能です。移行計画者および著者は、ZIPの正確なソースの歴史に1つの選択肢の追加を明示的に保存するために、ArchiveOptionalSupplementPath(TypeScript)またはarchive_optional_supplement_path(Python)を受け入れます。必要な添加物は不適切です。
候補OSTFPの公開Readerは `inspectNativeOstfpCandidate` / `inspect_native_ostfp_candidate`。Core 6.0.0、Manifest 2.0.0、候補版のProduction・Expression・DSPと対応する任意補足を対象とし、ZIP・素材・履歴を既存の上限と照合する。入力ZIPとメンバーの原本バイトは検査結果から参照できる。
候補変換は `migrateDraftOstfpToCandidate` / `migrate_draft_ostfp_to_candidate`。対応する草案OSTFPとZIP上限を受け取り、原本、候補出力、両方の識別子、候補Readerの検査結果を返す。対応範囲はProduction・Expression・DSPと任意補足の再束縛。保存Renderは `reissueAudioRenders: true` / `reissue_audio_renders=True` で、元ZIPを履歴に保持した上で保存出力として再発行する。
保存Renderの再発行を検証するには `verifyCandidateAudioRenderMigration` / `verify_candidate_audio_render_migration` に候補ZIP、外側の上限、草案の履歴ID、内側の上限を渡す。選択した草案を再変換し、候補ZIP全体のSHA-256と長さを照合する。再梱包や後編集を含む出力は完全一致の対象外。
候補OSTFPのReaderと移行APIは `OSTF-Prepared-Distributed-Session` 0.1.0 の準備済みスナップショットを扱う。移行時に計画、Visit、Scoreの文書IDと改訂IDを照合し、候補Scoreのバイト識別子に更新する。
候補OSTFPの移行APIは、GenerationとReproducibilityの埋込証拠を `OSTF-Package-Evidence` 0.1.0として再発行する。元の草案ZIPを履歴に保持し、新しい証拠は証拠記述子を除いた候補Manifestに結び付ける。再現性の主張は `unknown` となる。
単体の候補Coreの副題は `setCandidateCoreSubtitle(source, expectedIdentity, subtitle, maxByteLength)` / `set_candidate_core_subtitle(source, expected_identity, subtitle, max_byte_length)` で追加・置換できる。`null` /`None` は既存副題の削除を指定する。処理前に入力のSHA-256と長さを照合する。

単体の候補Coreのタイトル編集は `replaceCandidateCoreTitle(source, expectedIdentity, title, maxByteLength)` / `replace_candidate_core_title(source, expected_identity, title, max_byte_length)`。候補Coreの版を明示的に検査し、元バイトのSHA-256と長さが一致する場合に `/song/title` の値だけを書き換える。同一タイトルでは元バイトを返し、別のリビジョンは `SDK.STALE_ARTIFACT` で拒否する。

候補OSTFPのScoreタイトル変更は `replaceCandidateScoreTitle(source, limits, title)` / `replace_candidate_score_title(source, limits, title)` を使う。原本、再保存した候補ZIP、再束縛したメンバーパスを返す。Scoreと依存文書のSHA-256を更新し、素材・履歴を完全バイトで保持する。埋込証拠、準備済みセッション、保存Renderを含む候補に対するこの編集は未対応。
候補OSTFPの元ZIP復元は `restoreCandidateMigrationSource(source, limits, historyLimits)` / `restore_candidate_migration_source(source, limits, history_limits)`。宣言された移行元を独立したZIP上限で検査し、元ZIPの完全バイト、識別子、履歴IDを返す。

単体候補Coreの5.4投影は `projectCandidateCoreToBaseline(source, maxByteLength)` / `project_candidate_core_to_baseline(source, max_byte_length)`。固定5.4の対応範囲にあり、草案経由で候補へ再変換して原本を完全再現できる場合に、5.4の出力と原本の識別子を返す。CLIは `ostf-convert project-candidate-core CANDIDATE.ostf OUTPUT`。
候補OSTFPの副題は `setCandidateScoreSubtitle(source, limits, subtitle)` / `set_candidate_score_subtitle(source, limits, subtitle)` で追加・置換する。`null` /`None` は削除を指定する。曲名編集と同じ依存文書の再束縛と素材・履歴の保持条件を適用する。

曲名・副題を変えても、Manifestの編集対象外のJSONは元の表記を保持する。例えば、メタデータに保存された十進数はSHA-256の更新時にも丸めずに保持する。

保存済みと同じ曲名・副題を指定すると、検査後に元のZIPを返し、`rebound` を空にする。副題が存在しない単体OSTF・候補OSTFPで削除を指定すると `SDK.UNSUPPORTED_FORMAT` を返す。

単体OSTF・候補OSTFPともに、現在有効な文書全体依存のCore拡張がある場合は、曲名・副題の値の変更を `SDK.UNSUPPORTED_FORMAT` で拒否する。

埋込証拠、準備済みDistributed Session、保存Audio Model Renderのいずれかを持つ候補で副題を変更すると、`SDK.UNSUPPORTED_FORMAT` を返す。Converterはこの場合に保存先を作成せず、入力と既存の束縛を保持する。

候補OSTFP全体の5.4投影は `projectCandidateOstfpToBaseline(source, limits)` / `project_candidate_ostfp_to_baseline(source, limits)`。現行Scoreと対応するProduction・Expression・DSPを固定5.4の版と束縛に変換し、素材を完全バイトで保持する。Scoreに素材参照がある場合は候補OSTFP内のローカル束縛を解決し、Scoreが宣言するSHA-256も照合する。出力から省略した履歴IDと、履歴を含む候補原本を返す。埋込証拠は `maxArchivedEvidenceBytes` / `max_archived_evidence_bytes` を指定した場合に、上限内で5.4出力とは別に原本バイトと識別情報を返す。準備済みセッションは `preparedSession` / `prepared_session` に参加者一覧と文書上限を指定した場合に0.7へ投影する。保存Renderは共有の草案履歴から候補ZIPを完全再現できる場合に投影する。5.4側のRender識別子とScore pinを更新し、保存音声は完全バイトで保持する。

プロジェクト OSTFP 候補者への移行 6.0 は、スコアを確認する際に検証されたパッケージの明確なマニフェストの結びつきを通じてコアリソースを解決します。Standalone Core 移行は、この変換のために、自コンテナスコアを必要とし続けています。


### 保存済みAudio Compの選択

候補OSTFP向けの `writeCandidateAudioCompSelection(source, expected, limits, groupId, compId)` と `write_candidate_audio_comp_selection(source, expected, limits, group_id, comp_id)` は、更新済みアーカイブを `ByteSequence` で返す。対象と版、依存関係の制限は [保存規則](../spec/6.0/PACKAGE_READER_BOUNDARIES.md#候補ostfpの保存済みaudio-compを選択する) を参照。

例えば、確認済みの候補OSTFPを保持する `project` から、グループ `group` の選択を解除する。結果を保存するまで、元のファイルは変更されない。

```ts
const updated = await writeCandidateAudioCompSelection(
  project.original.copyBytes(), await project.original.identify(), limits, "group", null,
);
```

保存前に `inspectCandidateAudioCompSelection(source, limits, groupId, compId)` または
`inspect_candidate_audio_comp_selection(source, limits, group_id, comp_id)` を呼ぶと、元のZIPの識別子、Productionパス、現在のComp ID、影響を受けるRender参照を取得できる。各参照にはRender ID、Region IDとJSON Pointerが含まれる。書込には、Render参照の一覧が空であり、かつManifestや付随文書に対する個別レビューのフラグが偽であることが必要。取得したZIP識別子は書込の `expected` に渡せる。

影響を受ける保存Renderを退役させる場合、TypeScriptでは第6引数に `{ renderIds: ["saved-render"], historyId: "comp-review" }`、Pythonでは `retire_render_ids=("saved-render",), retirement_history_id="comp-review"` を指定する。対象には検査で報告された全Render IDを一度ずつ指定する。元ZIPと音声素材を保持する。出力の制約は[退役手順](../spec/6.0/PACKAGE_READER_BOUNDARIES.md#影響を受ける保存renderの明示的な退役)を参照。

固定OSTFP 1.4.0／Core 5.4.0には `writeOstfpAudioCompSelection(source, expected, limits, groupId, compId)` または `write_ostfp_audio_comp_selection(source, expected, limits, group_id, comp_id)` を使用する。戻り値は同じ版のOSTFPの `ByteSequence`。Audio Modelを含む場合は固定版Validatorで入出力を照合する。保存Renderに影響する変更とRender退役はこのAPIの対応範囲外。

固定版で保存前の検査を行うには、`inspectOstfpAudioCompSelection(source, limits, groupId, compId)` または `inspect_ostfp_audio_comp_selection(source, limits, group_id, comp_id)` を使用する。返されるRender参照と元ZIP識別子は固定版の書込判定に対応する。候補版と同様に、この検査は保存済みパッケージを変更しない。

<a id="identify-a-recording-chosen-by-the-user"></a>
## 利用者が選んだ録音を照合する

`auto info = ostf::inspectSuppliedCoreResource(score, resourceId, supplied);`

`let info = inspect_supplied_core_resource(&score, resource_id, &supplied)?;`

スコアと選択したファイルをそれぞれ上限付きでByteSequenceに取り込み、素材IDを指定します。元のバイトは呼び出し側で保持できます。戻り値には双方のバイト数とSHA-256（各32バイト）、宣言されたID・種類・URI・任意のハッシュが入ります。未登録のIDはSDK.UNRESOLVED_RESOURCE、宣言の不備やIDの重複はSDK.INVALID_STRUCTURE、ハッシュ不一致はSDK.STALE_ARTIFACTです。

C++はスコアと素材それぞれのバイト数と小文字の16進ハッシュをArtifactIdentityで返します。スコアにハッシュがなければdeclaredSha256はstd::nulloptです。呼び出し前に各入力をそれぞれの上限で取り込みます。

[C++](cpp/README.md) · [check_recording.cpp](../../../../examples/sdk/check_recording.cpp) · [Rust](rust/README.md) · [check_recording.rs](../../../../sdk/rust/examples/check_recording.rs)

<a id="replace-saved-vst3-or-clap-state"></a>

<a id="replace-saved-plug-in-state"></a>
## 保存済みのプラグイン状態を差し替える

TypeScript、JavaScript、Python 用の安定した OSTFP ステートストレージ契約。 ホストは、プリセットの編集のバイトをステージングし、候補を再オープンし、Undoの以前のアーカイブを保持することができます。 ネイティブな状態のアプリケーションと再生は、独自のチェックを持っています。 [SDK 範囲](../../../../sdk/SCOPE.json)

`replaceOstfpPluginState(source, expected, limits, channelId, deviceId, pluginFormat, pluginId, state)` は `Promise<ByteSequence>`、Pythonの `replace_ostfp_plugin_state(source, expected, limits, channel_id, device_id, plugin_format, plugin_id, state)` は `ByteSequence` を返します。元ZIPの正確な識別情報、保存済みのチャンネルとデバイスのID、`vst3`・`clap`・`au` の形式、保存されている正確なプラグインID、ホストが取得した空でないネイティブ状態を渡します。

書き込み処理はProduction文書が1つあるOSTFP 2.0.0の候補を作ります。デバイスには専用のローカル `pluginState` 紐付けが必要で、ダイジェストと長さを宣言します。SDKは状態メンバー、両方のダイジェストと長さの宣言、ManifestのProductionダイジェストを更新し、結果を開き直します。他のメンバーと紐付けの記述は保持されます。状態が同一なら元のZIPを返します。

元の ZIP が変わっている場合は `SDK.STALE_ARTIFACT`. 異なるプラグイン ID または空の状態の yields `SDK.INVALID_ARGUMENT`. 欠落した装置か州の結合の収穫 `SDK.UNRESOLVED_RESOURCE`. 共有状態、他の仲間の依存関係、歴史、外部資産、または不透明生産の依存関係は、別々のレビューと収率を必要とします `SDK.UNSUPPORTED_FORMAT`. ホストは、書き込みを承認し、ネイティブ状態をキャプチャし、コミットとUndoを所有しています。 [アーカイブ再生とネイティブリファレンス例](../examples/sdk/tools-editing/README.md#replace-one-saved-device-state)

既存のAAXデバイスは保存済みのProductionデータとして読み取れます。同じパッケージ内の対応デバイスを編集しても、AAXの形式宣言と関連付けられた状態バイト列は保持されます。このAPIでAAXの状態を直接置き換えるとSDK.INVALID_ARGUMENTを返します。 [保持の検証](../../../../examples/sdk/tools-editing/check_opaque_plugin_state.py)

<a id="assess-native-restore"></a>

<a id="assess-native-restoration-before-applying-state"></a>
## 状態を適用する前に、ネイティブ復元を評価

安定したプラグイン API `assessOstfpNativeRestore(project, request)` そして、 `assess_ostfp_native_restore(project, request)` 保存された機器が復元できないか、ホストが次をチェックする必要がある理由をDAWショーにします。 検査されたOSTFPおよび要求を要求に渡して下さい `expectedArchiveSha256`, `channelId`, `deviceId` そして観察される `renderer`. マッチ無しで完了したスキャンは明示的に使用します `null` または Python `None`.

- `blocked` アーカイブ、デバイス、レンダラー、状態のチェックを失敗し、理由と結果を含むと報告する `code`, `pointer`, `targetId` そして、 `cause`.
- `requires-check` ホストにネイティブな状態を適用するか、宣言されたバージョンが異なるか、欠落している場合、または最初にレンダラーバージョンを確認するように要求します。 結果は、アーカイブのアイデンティティと検証済みのレンダラーと保存された状態のアイデンティティを運ぶ。
- 誤ったリクエストが増加する `SDK.INVALID_ARGUMENT`. 保存された状態のメタデータを返す前に、スタイルアーカイブは拒否されます。

ホストは、レンダラーの観察を提供し、状態を適用して復元を検証し、読み戻りや再生をチェックします。 [互換性スコープ](../../../../sdk/SCOPE.json) · [独立した再生](../../../../examples/sdk/check-native-restore-preflight.py)

<a id="read-saved-sidechain-controls"></a>
## 保存済みサイドチェーン設定を読む

用途 `project.inspectProductionSidechain(connectionId)` 、Python では `project.inspect_production_sidechain(connection_id)` で次の型 `OstfpProductionSidechain`を取得できます。変更できない結果には、送信元チャンネルと保存済みの幅・ゲイン・パン・ミュート、送信先チャンネル・デバイス・ポート、接続ゲイン・タップ位置・ミュート追従・有効状態が含まれます。

デバイスのサイドチェーン欄を表示するには `project.inspectProductionSidechains(deviceId)` 、Python では `project.inspect_production_sidechains(device_id)`。変更できない一覧には、無効な接続も含めてProductionの記録順で返します。既知のデバイスに保存済みの接続がなければ、空の配列またはタプルを返します。不正なIDを渡すと `SDK.INVALID_ARGUMENT`。デバイスが見つからない場合や、Productionのルーティングを解決できない場合は `SDK.UNRESOLVED_RESOURCE`。各接続は単一接続を取得するAPIと同じ条件で検証します。

ポストフェーダーの検出信号を準備するには、保存したゲインとパンを使います。パンを取得するには、TypeScriptの `sourcePan` またはPythonの `source_pan`を読みます。保存するパンの範囲は−1から+1です。パンが宣言されていない場合、TypeScriptではフィールドを省略し、Pythonでは `None`を返します。どちらのタップも送信元のデバイスチェーンの後にあります。チャンネルのゲインとパンがかかるのはポストフェーダーだけで、パンの計算はホストが行います。再生時のオートメーションと実際のネイティブポートはホストが別途確認します。不正なIDでは `SDK.INVALID_ARGUMENT` が返ります。経路を解決できない場合や循環がある場合は `SDK.UNRESOLVED_RESOURCE`。保存済みの設定が無効な場合、読み取り時に `SDK.INVALID_STRUCTURE` を返します。 [参考ホストのテスト](../../../../tools/check_production_wave_binding.py)

<a id="read-a-saved-native-audio-region-placement"></a>
## 保存したネイティブAudio Regionの配置を読む

呼び出し `project.inspectNativeAudioRegionPlacement(regionId, maxChecks)` 、Python では `project.inspect_native_audio_region_placement(region_id, max_checks)` で次の型 `OstfpNativeAudioRegionPlacement`。所有チャンネルとProduction文書、束縛された音声素材、宣言済みのサンプルレート、素材フレームの開始位置と数を返します。開始と終端は、そのサンプルレートで元のスコアの時刻を表します。終端は範囲に含みません。各端にはソースTick、分子と分母の正確な文字列、最も近いサンプル位置を含みます。中間の場合は偶数側に丸めます。

128 BPM・960 PPQのスコアで検出リージョンがTick 33から始まる場合、48 kHzでの正確な開始位置は12375/16フレームです。ホストは分数から補間位置を決め、文書パスと素材IDで音声を解決できます。ネイティブ再生の保存時配置を取得し、ミュート中のリージョンも読み取れます。有効な選択、ミュート、フェードはホストで適用します。

リージョンの検索とテンポの積分に処理量の上限を適用します。引数が不正な場合は `SDK.INVALID_ARGUMENT`、リージョンや束縛済み音声素材を解決できない場合は `SDK.UNRESOLVED_RESOURCE`、フィット再生のリージョンには `SDK.UNSUPPORTED_FORMAT`。時刻、サンプルレートのメタデータ、切り出し範囲が不正な場合は `SDK.INVALID_STRUCTURE`。処理量または精度の上限に達した場合は `SDK.RESOURCE_LIMIT`.

用途 `project.inspectNativeAudioRegionPlacements(regionIds, maxChecks)` 、Python では `project.inspect_native_audio_region_placements(region_ids, max_checks)` を呼び出すと、複数のネイティブリージョンの配置を取得できます。変更できない結果には重複IDも含まれ、要求順で返ります。SDKはリージョンを一度の走査で検索し、共通の処理量上限のもと、サンプルレートごとに各境界を一度だけ積分します。空の要求には空の結果を返します。解決不能または未対応のリージョンがあると、要求全体が失敗します。

用途 `project.inspectNativeAudioRegionFrames(regionId, sourceTicks, maxChecks)` あるいは `project.inspect_native_audio_region_frames(region_id, source_ticks, max_checks)` を使うと、紐付けられたnative素材の切り出し内で正確なフレーム位置を取得できる。整数Tick、分数のペア、Planの出力フレームAPIが返す正確な分数を渡せる。返却順は入力順で、重複も保持する。保存された切り出しの開始フレームから、素材固有のサンプルレートでスコアのテンポマップを積分する。終了点を含まないリージョン範囲の外か、素材の切り出し終端以降では `null` （JavaScript）または `None` （Python）が返る。再生対象の選択、フェード、ゲイン、リサンプリングはホストが適用する。

参照例では、48 kHzのPlan出力フレーム79は44.1 kHzの素材フレーム143483/2560に対応する。出力フレーム31は切り出しの終端より後に当たる。Visitを反復すると、元のSource Tickから再び読み出す。両APIで分子・分母の上限は4096ビット。リージョン検索、要求位置、テンポ積分には呼び出し側が指定した検査上限を使う。

途中から再生またはレンダーするブロックでは、出力の絶対フレーム番号をPlanに渡し、得られたSource Tickをnativeの切り出しの照会に使う。PCM16の参照実装では、分数位置の整数部分に当たる素材サンプルを読み、空の位置では無音を書き込む。順不同に取得したブロックのサンプル列は、連続読み出しの対応区間と一致する。 [PCM照合の実行例](../../../../tools/check_production_wave_binding.py)

<a id="read-the-source-frame-of-a-fit-audio-region"></a>
## fit Audio Regionの素材フレームを読む

用途 `project.inspectFitAudioRegionFrame(regionId, sourceTick, maxChecks)` あるいは `project.inspect_fit_audio_region_frame(region_id, source_tick, max_checks)` を使うと、保存されたfitリージョンの波形カーソルやリサンプラーの位置を求められる。終端を含まないリージョン範囲内の整数Source Tickを指定する。素材フレーム5から始まる62フレームを3 Tickに割り当てた場合、開始から1 Tick後は77/3フレームになる。

読み取り専用の `OstfpFitAudioRegionFrame` は、リージョンとチャンネルのID、Production文書のパス、結び付いた素材のID、問い合わせたSource Tick、既約分数の分子と分母を10進文字列で返す。保存済みの `pitchPolicy` の値は `followRate` あるいは `preserve`。サンプリングと音程処理はホストが決める。読み取りではパッケージのバイト列を変更しない。

```ts
const phase = project.inspectFitAudioRegionFrame("take-region", 2, 64);
console.log(phase.sourceFrame.numerator, phase.sourceFrame.denominator);
```

```python
phase = project.inspect_fit_audio_region_frame("take-region", 2, 64)
print(phase.source_frame.numerator, phase.source_frame.denominator)
```

検査上限はリージョンの探索に適用する。引数が無効な場合やTickが範囲外の場合は `SDK.INVALID_ARGUMENT`。リージョンが見つからない場合や素材の結び付けがない場合は `SDK.UNRESOLVED_RESOURCE`。nativeリージョンでは `SDK.UNSUPPORTED_FORMAT`。無効なタイミングや音程方針、素材範囲を超えた切り出しでは `SDK.INVALID_MANIFEST`。探索の上限に達すると `SDK.RESOURCE_LIMIT`. [実行できる参考テスト](../../../../tools/check_production_wave_binding.py)

<a id="map-several-fit-playback-positions-in-one-lookup"></a>
### 複数のfit再生位置を一度の探索で変換する

呼び出し `project.inspectFitAudioRegionFrames(regionId, sourceTicks, maxChecks)` あるいは `project.inspect_fit_audio_region_frames(region_id, source_ticks, max_checks)`。Source Tickには非負の安全な整数、安全な整数のペア、またはPlanの出力フレームAPIが返す正確な分数を指定できる。同じ切り出し例で3/2、2、3/2を渡すと、素材フレーム46/3、77/3、46/3がこの順で返る。

渡す `point.sourceTick` （JavaScript）または `point.source_tick` （Python）をfitリージョンの一括APIへ直接渡す。分子は非負、分母は正で、どちらも標準形のASCII十進文字列で表す。各値の上限は4096ビット。不正な入力は `SDK.INVALID_ARGUMENT`。既約分数にした素材フレーム位置が精度上限を超える場合は `SDK.RESOURCE_LIMIT`.

```ts
const frames = project.inspectFitAudioRegionFrames("take-region", [[3, 2], 2, [3, 2]], 64);
```

```python
frames = project.inspect_fit_audio_region_frames("take-region", [(3, 2), 2, (3, 2)], 64)
```

読み取り専用の結果は、各位置について既約分数の分子と分母を文字列で返す。共通の検査上限には、調べたリージョンの数と要求した位置の数が含まれる。空の要求には空の結果を返す。不正な組や範囲外の位置が一つでもあれば、要求全体が失敗する。保存された音程方針や素材の識別子も必要な場合は、位置を一つだけ指定するAPIを使う。

<a id="map-plan-output-frames-to-source-positions"></a>
## Planの出力フレームを元の曲位置へ対応付ける

用途 `project.inspectPlanSourceTicks(planId, outputFrames, sampleRateHz, maxChecks)` あるいは `project.inspect_plan_source_ticks(plan_id, output_frames, sample_rate_hz, max_checks)`。順序付き有限Performance Planの開始を基準に、0始まりの安全な整数のフレーム番号を指定する。SDKはVisitの順序番号とソース区間の並びに従い、指定のサンプルレートで保存済みテンポマップを積分する。境界に正確に一致する位置は次の区間に属する。Planの終端は含まない。

読み取り専用の `OstfpPlanSourceTick` は出力フレーム、Visit ID、0始まりの区間番号と元のSource Tickを返す。Source Tickは既約分数の分子・分母を文字列で表す。入力順と重複を維持し、Visitの長さを区間ごとに丸めずに累積する。分数はfitリージョンの素材位置の取得やホストでのオートメーション評価に使える。

```ts
const positions = project.inspectPlanSourceTicks("fade-plan", [24, 55], 48_000, 128);
```

```python
positions = project.inspect_plan_source_ticks("fade-plan", [24, 55], 48_000, 128)
```

参照試験では、出力フレームが最初のVisitではSource Tick 1009/500、反復では1/75に対応する。引数が無効な場合やフレームが範囲外の場合は `SDK.INVALID_ARGUMENT`。有限Planやテンポマップが欠落または無効なら `SDK.INVALID_STRUCTURE`。検査や精度の上限を超えた場合は `SDK.RESOURCE_LIMIT`。空のフレームリストには空の結果を返す。 [実行できる参考テスト](../../../../tools/check_production_wave_binding.py)

この時刻取得APIは、ScoreだけのOSTFPでも使える。Scoreに書かれた10進BPM値を正確に読む。JSON配列の保存順にかかわらず、Visitの順序番号で再生順が決まる。

<a id="check-a-saved-sidechain-against-a-live-native-input"></a>
## 保存済みサイドチェーンと実際のネイティブ入力を照合する

呼び出し `project.inspectNativeSidechainBinding(connectionId, port)` 、Python では `project.inspect_native_sidechain_binding(connection_id, port)` を呼び出します。実際の入力を示す `OstfpNativeSidechainPort` を渡します。プロジェクト内のデバイス ID、ネイティブ形式、プラグイン ID、ポート ID、正の整数のチャンネル数を指定します。ホストは観測したポートに対応する保存上の ID を渡し、デバイスやバス構成の変更後に再確認します。ポートは正確な ID で照合します。

結果は `matched`, `disabled`, `device-mismatch`, `port-mismatch` あるいは `width-mismatch` のいずれかです。保存済みのネイティブレンダラーとプラグインの識別情報、ポート ID と送信元のチャンネル数、接続の有効フラグの順に確認します。入力に不備がある場合は `SDK.INVALID_ARGUMENT` が返ります。そのデバイス宛ての接続が見つからない場合、Production の経路を解決できない場合、または循環がある場合は `SDK.UNRESOLVED_RESOURCE` が返ります。SDK は受け取ったメタデータを照合します。ポートの発見・有効化、音声変換・処理はホストが担当します。

参照試験では実際の CLAP、VST3、AUv3 の入力を使います。各形式のポートの対応付けはホストアダプターが渡します。 [CLAP の再現](portable-dsp/README.md#try-the-optional-clap-sidechain-compressor) · [VST3 の再現](../examples/sdk/tools-editing/README.md#check-a-live-vst3-auxiliary-input) · [AUv3 の再現](../examples/sdk/tools-editing/README.md#check-an-au-auxiliary-input)

<a id="edit-a-saved-sidechain-connection-gain"></a>
## 保存済みのサイドチェーン接続ゲインを編集する

`replaceOstfpSidechainGain(source, expected, limits, connectionId, targetDeviceId, gainDb)` は `Promise<ByteSequence>` を返します。Python の `replace_ostfp_sidechain_gain(source, expected, limits, connection_id, target_device_id, gain_db)` は `ByteSequence` を返します。元の ZIP の正確な識別情報、保存済みの `sidechainConnections[].id` そして、 `targetDeviceId`、および −120〜+24 dB の有限値を渡します。

たとえばコンプレッサーの検出入力へのゲインを約 6.02 dB 下げると、検出信号の振幅は半分になります。この API は `gainDb` と Manifest にある Production のハッシュを更新した候補を作り、読み直して検証します。接続の有効状態、信号の取り出し位置、デバイス状態を保ち、ほかのメンバーもバイト単位で保持します。ゲインが保存済み値と同じ場合は元の ZIP を返します。保存と Undo はホストが担当します。 [参照試験](portable-dsp/README.md#try-the-optional-clap-sidechain-compressor)

元の ZIP が変わっている場合は `SDK.STALE_ARTIFACT` が返ります。ゲインが無効か送信先が異なる場合は `SDK.INVALID_ARGUMENT` が返ります。接続の欠落・重複、経路の未解決、循環がある場合は `SDK.UNRESOLVED_RESOURCE` が返ります。この API は、付随文書が Production だけの OSTFP 2.0.0 に対応します。ほかの付随文書、履歴、外部素材、Audio Model、解釈できないホスト拡張がある場合は `SDK.UNSUPPORTED_FORMAT`.

選択した接続の保存済みゲインが無効な場合は、次の診断が返ります。 `SDK.INVALID_STRUCTURE`.

<a id="bind-the-original-production-wav"></a>
## 元のProduction WAVを束縛する

TypeScriptとJavaScriptでは `bindOstfpProductionWave(source, expected, limits, resourceId, assetId, memberPath, wav)` を呼び出し、戻り値は `Promise<ByteSequence>`。Pythonでは `bind_ostfp_production_wave(source, expected, limits, resource_id, asset_id, member_path, wav)` を呼び出し、戻り値は `ByteSequence`。確認済みZIPの識別情報、保存済みProduction素材ID、新しいManifest素材IDとメンバーパス、元のPCM WAVEのバイト列を渡します。

保存済みのSHA-256、長さ、サンプルレート、フレーム数、チャンネル数を照合します。Productionと任意のMusical Expression・Portable DSPを持つOSTFP 2.0.0に、WAVとManifestの束縛を追加します。既存のメンバーと束縛を保持します。プレビュー、条件付き保存、Undoはホストが管理します。

OSTF Package Evidence文書がある場合は、末尾の任意引数に `ProductionWaveEvidenceReview` オブジェクトをTypeScriptで指定するか、Pythonではキーワード引数 `review=ProductionWaveEvidenceReview(...)`。新しい履歴IDとパス、証拠の各ロールに新しいID、証拠文書ごとのバイト上限を指定します。保存候補には編集前のアーカイブをそのまま履歴に収め、パッケージ単位の証拠宣言だけを再発行します。再現性の判定は未確認です。既存の生成結果と測定済みの再現性の主張はこの操作の対象外です。確認内容の指定がなければアクティブな証拠を持つパッケージは拒否されます。

参考例ではWAVを束縛したOSTFPと編集前の履歴を別々のパスに保存します。確認用のJSONの `historyId` は、 `before-bind`として、TypeScript SDKをビルドした後、リポジトリのルートから以下を実行します。パッケージのProduction素材のメタデータと一致するWAVを指定してください。

```sh
node examples/sdk/tools-editing/bind-production-wave.mjs original.ostfp bound.ostfp take pkg-take recordings/recovered.wav take.wav review.json
node examples/sdk/tools-editing/bind-production-wave.mjs --restore-history bound.ostfp restored.ostfp before-bind
```

どちらのコマンドも新しい出力先が必要です。復元したファイルには元のOSTFPのバイト列が入ります。DAWでは、復元をホストの改訂を照合する保存とUndoの処理に接続します。

確認後にアーカイブが変わると `SDK.STALE_ARTIFACT`。素材が存在しないか、すでに束縛されている場合は `SDK.UNRESOLVED_RESOURCE`。音声の不一致、素材IDの重複、メンバーパスの衝突では `SDK.INVALID_ARGUMENT`。パッケージのパスや上限に関するエラーは既存のZIP診断を使用します。 [参考例](../../../../examples/sdk/tools-editing/bind-production-wave.mjs)

<a id="stage-a-native-audio-region-crop"></a>
## ネイティブAudio Regionの切り出しを準備する

`stageOstfpNativeAudioRegionCrop(source, expected, limits, regionId, sourceStartFrame, sourceFrameCount, maxChecks, review?)` は `Promise<ByteSequence>` を返します。Python の `stage_ostfp_native_audio_region_crop(source, expected, limits, region_id, source_start_frame, source_frame_count, max_checks, *, review=None)` は `ByteSequence`。利用者が確認したOSTFPの識別子を使います。開始は0から数え、フレーム数は正の整数で、いずれも元のWAVのフレーム単位です。ZIP上限は入力と保存候補に適用し、配置の検査上限は各検査に適用します。

デバイスを使わないProductionで束縛済みのネイティブPCM WAVを扱います。資源宣言を持ち、語彙、レーン、グラフの一覧が空のExpressionとPortable DSPでは、既存のProduction参照ハッシュを更新します。それ以外の付随文書、Audio Take Groups、Audio Model、オートメーション、ホスト拡張にはより広い編集契約が必要です。タイムラインの配置とWAVのバイト列を保持します。変更がなければ入力と同じバイト列を返します。アクティブな証拠にはWAV束縛と同じ確認内容を指定します。編集前のアーカイブを履歴に残し、変更後の候補に対応する証拠を作ります。

クロップ、移動、Visit Compの編集では、ProductionのSHA-256を更新するときも編集対象外のManifestメタデータの十進表記を保持します。

編集元の識別子が古い場合は `SDK.STALE_ARTIFACT`。リージョンまたは束縛を解決できない場合は `SDK.UNRESOLVED_RESOURCE`。切り出し範囲が不正または素材範囲外の場合は `SDK.INVALID_ARGUMENT`。対象外の依存関係がある場合は `SDK.UNSUPPORTED_FORMAT`。上限を超えると `SDK.RESOURCE_LIMIT`。ホストは保存候補を開き直して配置をプレビューし、現在の改訂と照合して確定した変更にUndoを結び付けられます。

どちらのエディタも、保存されたプロダクションオーディオレイアウトでPCM WAVを比較し、候補を返す前に、no-opを含む。 競合するフレーム数または宣言されたチャンネル数の収量 `SDK.INVALID_STRUCTURE` 生産資産分野へのポインタを持ちます。 異なるサンプルレートでWAVは、既存のサポートされていないフォーマット診断を使用します。 [契約の編集と再再生](AUDIO_CLIP_EDITING.ja.md)

```sh
node examples/sdk/tools-editing/bind-production-wave.mjs --crop bound.ostfp cropped.ostfp room-region 3 3 crop-review.json
```

[参考例](../../../../examples/sdk/tools-editing/bind-production-wave.mjs)

<a id="stage-a-native-audio-region-move"></a>
## ネイティブAudio Regionの移動を準備する

`stageOstfpNativeAudioRegionMove(source, expected, limits, regionId, startTick, maxChecks, review?)` は `Promise<ByteSequence>` を返します。Python の `stage_ostfp_native_audio_region_move(source, expected, limits, region_id, start_tick, max_checks, *, review=None)` は `ByteSequence`。確認したOSTFPの識別子と新しい0以上のSource Tickを指定します。リージョンの長さ、チャンネル、素材フレームの範囲、WAVのバイト列を保持します。依存関係、証拠確認、上限の扱いは切り出し操作と共通です。

開始が負数、小数、安全な整数の範囲外の場合や、終端が安全なSource Tickの範囲を超える場合は `SDK.INVALID_ARGUMENT`。現在と同じ開始位置なら元のバイト列を返します。保存候補を開き直して新しいサンプル位置をプレビューし、ホストが確認時の改訂を照合して保存しUndoを記録します。

通常のAudio Regionは重なっても構いません。保存済みのフェード長と素材範囲を保持します。不正なフェードは `SDK.INVALID_STRUCTURE` と該当項目のポインターを返します。Audio Take Groupはこの編集の対象外です。保存候補にクロスフェードは追加しません。

```sh
node examples/sdk/tools-editing/bind-production-wave.mjs --move bound.ostfp moved.ostfp room-region 240 move-review.json
```

[参考例](../../../../examples/sdk/tools-editing/bind-production-wave.mjs)

<a id="stage-or-clear-an-audio-take-group-selection-for-one-visit"></a>
## 特定のVisitのAudio Take Groupの選択を指定・解除する

`stageOstfpAudioVisitCompSelection(source, expected, limits, groupId, planId, visitId, compId, maxChecks, review?)` そして、 `clearOstfpAudioVisitCompSelection(source, expected, limits, groupId, planId, visitId, maxChecks, review?)` 帰還 `Promise<ByteSequence>` を返します。Python の `stage_ostfp_audio_visit_comp_selection(source, expected, limits, group_id, plan_id, visit_id, comp_id, max_checks, *, review=None)` そして、 `clear_ostfp_audio_visit_comp_selection(source, expected, limits, group_id, plan_id, visit_id, max_checks, *, review=None)` 帰還 `ByteSequence`.

確認済みのOSTFPのバイト列と識別子、Audio Take Group ID、有限Performance Plan ID、Visit IDを渡します。グループのSource Tick範囲は指定したVisitと重なる必要があります。同じグループのComp IDを指定すると、そのCompの出力を使います。明示的に無音にする値はJavaScriptで `null` 、Pythonで `None` です。解除APIは該当する項目を削除し、そのVisitをTake Groupに保存された選択で再生するようにします。一つのVisitを編集しても、別のVisitの指定、Take Groupの保存時選択、スコア、WAVは保持します。同じ内容を再指定するか、指定のないVisitを解除すると、元のアーカイブのバイト列を返します。

変更されたオーバーライドが無効な Comp を選択した場合、SDK は、選択したVisit の出力スライスがオーディオ結合を解決していることを確認します。 また、保存された Comp を明らかにするためにオーバーライドをクリアするカバーもあります。 欠けている結合の収穫 `SDK.UNRESOLVED_RESOURCE` メッセージ内のアセット ID と Comp の出力領域リストへのポインタ。 ほかの Comp 媒体が不在である間、明示的な沈黙の選択を段階的にすることができます。 正しいWAVを結合した後、新しいアーカイブのアイデンティティを再試行します。 [契約の編集と再再生](TAKE_COMP_EDITING.ja.md)

対象は、一つのProduction Sessionと任意のPortable DSP・Expression付随文書を含むOSTFPです。Expressionは、組み込みの基本ディメンションを使い、曲全体または既存のCoreトラックを対象とするSource Tickレーンを含められます。SDKはレーンの対象と範囲を確認し、その記述を保持します。Portable DSPは、必須のメイン入力が一つでグラフパラメーターがないゲイン、ハードクリップのサチュレーション、固定カーネルのFIRを含められます。対応グラフはAudio Trackに一意に割り当てた有効なPortable DSPエフェクトとして使用できます。ネイティブプラグインの状態は対象外です。SDKは保存済みのデバイス順とバイパス指定を保持し、グラフを実行せずにルーティングとカーネルの束縛を検査します。既存のProduction参照と対応するManifestのダイジェストを更新します。参照を持たない文書と束縛済みの素材は元のバイト列を保持します。Expressionの解釈・レポート・Productionの対象、未対応のDSPルーティングやグラフ、未対応の付随文書、Audio Model、その他のオートメーション、ホスト拡張を含む場合は `SDK.UNSUPPORTED_FORMAT`。確認済みのOSTFPの識別子と一致しない場合は `SDK.STALE_ARTIFACT`。Compが見つからない場合、グループがVisitの範囲と重ならない場合、DSPカーネルの依存素材を解決できない場合は `SDK.UNRESOLVED_RESOURCE`。引数や保存済みの構造が不正な場合は `SDK.INVALID_ARGUMENT` あるいは `SDK.INVALID_STRUCTURE`。ZIPの上限は両方のアーカイブに適用されます。 `maxChecks` は各検証とVisit照会の作業量を制限します。上限を超えると `SDK.RESOURCE_LIMIT`。候補をプレビューに使えます。改訂を確認した保存とUndoはアプリケーションが管理します。

検出器へ直接つながるソースと、対応するソース経路上のAudio TrackおよびBusで、段階式・線形のチャンネルゲインとパンに対応する。編集時はレーンを保持し、レーンと点をそれぞれ検査上限に数える。出力位置ごとに元のSource Tickで評価する。最初の点より前は保存済みのチャンネル値を使い、飛ばしたSource Tickに段階変化があった場合もその値を保持する。参照ホストは各フレームの小数部を含むSource Tickで、整数Tick間の線形変化を補間する。上流チャンネルの制御は次のBusで合流する前に反映され、検出用Busの両方の取り出し位置に届く。検出用Bus自身のゲインとパンが入るのはフェーダー後だけ。他の対象のオートメーションは編集時に拒否する。

Visit編集は、対応する検出経路内のBusにあるステップ式ミュートを保持する。各Source Tickで、上流Busの実効ミュートをミキサーの出力経路に適用する。検出ポートにつないだBusでは、実効ミュートが通常出力に適用され、検出信号にも適用する条件は `followMute` が真の場合。ジャンプや反復のたびに元のSource Tickからミュートを評価する。

たとえば2本のトラックが上流Bus、3本目が検出用Busに直接入る場合、上流Busのミュートで検出ミックスから最初の2本が除かれる。 `followMute` を無効にすると、検出用Bus自体がミュートされても検出器には3本目のトラックが届く。 [実行可能な参照テスト](../../../../tools/check_production_wave_binding.py) で元の曲位置のジャンプとVisitの反復を照合する。

対応する検出経路のAudio Trackもステップ式ミュートの対象にできる。ミュートが有効になると、通常出力とSendからの信号がミックスに入らなくなる。トラックを検出ポートへ直接つないでいる場合は、接続のミュート設定に従う。Visitの選択を解除または変更するときも、編集APIはオートメーションレーンを保持する。

連続したVisit内のミュート点では、区間の入口と同じくSource Tickから値を求める。参照ホストは、対応するソース位置がミュート点に達する最初の出力フレームから新しい値を適用する。反復の開始が出力サンプル時刻の間にあっても、反復時は元のソース位置を使う。

検出経路のトラックにある通常のAudio Regionでは、ネイティブ再生で素材が結び付いていれば、ゲインとミュートのレーンを保持できる。リージョンの終端を含まない範囲で、チャンネルのエフェクトやミキサー処理より先に適用する。トラックを検出ポートへ直接つないだ場合も同じ。Visit編集はリージョン、オートメーション点、元の素材を保持する。Comp出力とTake候補にリージョンのオートメーションは設定できない。

Audio Regionのゲインが時間とともに変わり、ソーストラックにFIRエフェクトがある場合、各フレームを元のSource Tickに対応付けてゲインを求め、エフェクトへの入力に適用する。線形レーンはデシベルで補間してから振幅の倍率に換算する。参照ホストは曲位置のジャンプと反復にわたり、検出入力を照合する。

Visit編集は、素材を結び付けた通常のリージョンがfit方式かつfollowRateの場合にも、オートメーションを保持する。ホストは終端を含まないSource Tick範囲を選択した素材フレーム範囲に線形に対応付け、同じSource Tickでリージョンゲインを適用する。試験では小数の素材フレームを切り捨てる。サンプリングやリサンプリングの方法はホストが決める。音程を維持するfitは今回の編集対象外。

検出元トラックで通常のリージョンが重なる場合は、リージョンごとの制御を各信号に適用し、合流してから共通のチャンネルエフェクトへ送る。片方をミュートすると、そのリージョンからの新しい入力が止まる。チャンネルエフェクトは過去の入力による信号を返すことがあり、他のリージョンの信号は届き続ける。

コンプレッサーを1つ含むグラフでは、明示したマトリクスでモノラルのサイドチェイン信号を同じレベルのまま左右に複製し、ステレオの検出ポートへ送れます。主入力と同じ幅の検出信号は直接接続できます。ミックスや検出器への入力経路がない別のAudio Trackからフェーダー前後のいずれかで供給できる。各デバイススロットには固定ゲイン、ハードクリップ、固定係数FIRのいずれか1ノードを持つ有効なグラフを配置できる。モノラルまたはステレオの検出用Busは、Audio TrackまたはBusから、メイン出力か、保存状態またはオートメーションで有効になるSendを通じて2経路以上の信号を受け取れる。上流の各Busも2経路以上を受け取る。ミキサーの入力では、モノラルまたはステレオのソースをモノラルまたはステレオのBusにつなげる。元のAudio Trackにはミックスや検出器からの入力経路がない。この経路はフィードバックと入力サイドチェーンを対象外とする。経路上の各チャンネルは検査上限の範囲で対応エフェクトを直列に使用できる。各Busは入力を合流した後でエフェクトを処理する。上流Busからはフェーダー後の信号を出力経路へ送る。編集APIはデバイス順、バイパス、検出器との接続、取り出し位置、ミュート設定を保持する。検出器への両方の取り出し位置はエフェクト通過後で、フェーダー後は検出側チャンネルのフェーダーとパンも反映する。範囲外の経路では `SDK.UNSUPPORTED_FORMAT`。必要な検出器に有効な接続がなければ `SDK.UNRESOLVED_RESOURCE`を返す。参照ホストは選択したVisitから検出器用PCMを組み立て、直列レンダラーに渡す。 [実行できる参考テスト](../../../../tools/check_production_wave_binding.py)

チャンネル数が異なるミキサー経路では、編集APIはチャンネル数、ゲイン、パンの意図を保持する。チャンネルの割り当て、ダウンミックス、パン則はホストが適用し、再現できない場合はその旨を報告する。Production Session §22.3ではパン則をホストに委ねている。検出器への直接接続では、グラフ入力とのチャンネル数の一致が必要となる。 [継承元の仕様](../../../../baseline/OSTF_5.4.0_GitHub_Release.zip)

同じSource TickでSendが有効になり、送信元チャンネルがミュートされると、両方の値が効く。ミュートを解除するまでそのSendの信号は検出器へ届かない。検出用Busへの別経路からは信号が届き続ける。

Sendは保存されたフェーダー前または後の位置で信号を分け、Send自身のゲインを適用する。メイン出力は独立して保持する。ソースをミュートするかSendを無効化すると、その寄与は外れる。検出ソース経路につながるSendでは、段階式・線形のゲインと段階式の有効状態を編集時に保持する。再生では元のSource Tickを使う。保存時に無効でも有効になる可能性のあるSendは、保存候補の作成前に依存関係として検査する。無効のままのSendはセッションに保持し、入力経路数には数えない。

FIRの係数はVisitの依存関係の検証上限に数えます。検出信号の送信元では、インライン係数、Manifestで束縛した素材のリトルエンディアンbinary64係数、または束縛したProduction WAVの明示的な範囲を使えます。WAVを参照するグラフはProduction Sessionのダイジェストを指定します。レート、チャンネルの割り当て、フレーム範囲は保存した素材とWAVヘッダーに一致する必要があります。束縛が欠けている場合は `SDK.UNRESOLVED_RESOURCE`。宣言したタップ数とバイト数が一致しない場合、WAVの範囲に矛盾がある場合、または係数に非有限値がある場合は `SDK.INVALID_STRUCTURE`。参考ホストは一回の呼び出しで隣り合う出力フレーム間のFIR状態を保ちます。再生元の位置が飛ぶ箇所やVisitの境目も含みます。別のレンダーを開始する場合は、履歴をゼロから始めます。

Bus入力の並列ステレオWAVカーネルは、左右の両チャンネル分をDSPの依存関係検査上限に数える。参照例ではFIRがトラックのフェーダーとBusでの合流より前に動作する。編集対象のVisitで片方のトラックを明示的な無音にしても、もう片方の信号は残る。

有効なパッケージ証跡がある場合は、WAV束縛と同じ確認情報を渡します。新しい履歴IDとメンバーパス、証跡の役割ごとの新規ID、証跡文書ごとのバイト上限を指定します。候補は元のOSTFPを履歴に保存し、更新後のManifestに対して証跡を再発行します。確認情報がない場合は `SDK.UNSUPPORTED_FORMAT`。IDが不足している場合や既存のIDを再利用した場合は `SDK.INVALID_ARGUMENT`。確認済みの編集で変更がなければ、元のバイト列を返します。コマンド例では最後の引数に確認情報のJSONを指定できます。

```sh
node examples/sdk/tools-editing/bind-production-wave.mjs --visit-comp bound.ostfp alternate.ostfp room-group fade-plan fade-repeat alternate-comp
node examples/sdk/tools-editing/bind-production-wave.mjs --visit-silence alternate.ostfp silent.ostfp room-group fade-plan fade-repeat
node examples/sdk/tools-editing/bind-production-wave.mjs --clear-visit-comp silent.ostfp restored.ostfp room-group fade-plan fade-repeat
```

[参考例](../../../../examples/sdk/tools-editing/bind-production-wave.mjs)

<a id="tools-plugin-group-example"></a>

<a id="inspect-tool-operations-and-plug-in-parameters"></a>
## Toolの対応操作とプラグインのパラメーターを調べる

SDKのインストール後に、リポジトリのルートから共通の試験データを読みます。Toolsの入口ではノートのベロシティー編集にリビジョン2を選びます。Pluginの入口ではCLAPの試験データからウェットミックスの値25.5%を読みます。

```javascript
import { readFileSync } from "node:fs";
import { negotiateDraftTool } from "ostf-sdk-development/tools";
import { parseDraftToolParameterCatalog } from "ostf-sdk-development/plugin";

const fixture = name => JSON.parse(readFileSync("sdk/fixtures/" + name + ".json", "utf8"));
const { host, tool } = fixture("tool-negotiation-cases");
const agreement = negotiateDraftTool(host, tool, "note-selection", new Set(["edit-transaction"]));
const catalog = parseDraftToolParameterCatalog(Buffer.from(JSON.stringify(fixture("tool-parameter-catalog").catalog)));
console.log(agreement?.revision, catalog.parameters[0].value);
```

```python
import json
from pathlib import Path
from ostf_sdk.plugin import parse_draft_tool_parameter_catalog
from ostf_sdk.tools import negotiate_draft_tool

def fixture(name):
    return json.loads(Path("sdk/fixtures", name + ".json").read_bytes())

roles = fixture("tool-negotiation-cases")
agreement = negotiate_draft_tool(roles["host"], roles["tool"], "note-selection", {"edit-transaction"})
catalog = parse_draft_tool_parameter_catalog(json.dumps(fixture("tool-parameter-catalog")["catalog"]).encode())
print(agreement["revision"], catalog["parameters"][0]["value"])
```

<a id="read-a-typed-plug-in-parameter-catalog"></a>
## 型付きプラグインパラメーターのカタログを読む

`parseDraftToolParameterCatalog(source: Uint8Array): DraftToolParameterCatalog` と `parse_draft_tool_parameter_catalog(source: bytes) -> DraftToolParameterCatalog` は、ホストの草案カタログを1つ検証します。各行にID、名前、操作権限、数値・真偽値・選択肢の定義があります。読める行は現在値を含みます。数値には単位があり、ネイティブの線形区間も宣言できます。意味情報は任意で、出典を記録します。

入力は上限65,536バイトのUTF-8 JSONオブジェクト1つです。不正な定義域、アクセスフラグ、値、改訂、重複IDはJSON Pointer付きの `SDK.INVALID_STRUCTURE` になります。入力超過、重複JSONキー、数値表現エラーには共通のJSON診断を使います。パーサーが読み取るのは説明と現在値です。値の適用やオートメーションの予約はホストの許可とアダプターを必要とします。

[実行時の契約](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) · [実機と共通の実行例](../examples/sdk/tools-editing/README.md#read-a-typed-parameter-catalog)

<a id="read-a-global-mix-inventory"></a>
## Global Mixの一覧を読む

パイプまたはMCPの成功応答に含まれるinventoryオブジェクトを、UTF-8のJSONとして `parseDraftGlobalMixInventory(source: Uint8Array): DraftGlobalMixInventory`に渡します。たとえばボーカルトラック、ロード済みのEQ、マスターまでの経路を、同じプロジェクト改訂の画面に表示できます。

入力の上限は131,072バイトです。トラックとインスタンスのIDの一意性、カタログの同一性と値、トラックおよび外部入出力の参照を検証します。不整合にはJSON Pointer付きのSDK.INVALID_STRUCTUREを返します。JSONキーの重複や不正な数値は共通のJSONパーサーが報告します。ホストが許可した部分ビューを受け付けます。編集時のアクセス権と改訂の鮮度はホストが確認します。

`parse_draft_global_mix_inventory(source: bytes) -> DraftGlobalMixInventory` が対応するPython APIです。両SDKで埋め込みカタログを一覧全体の131,072バイトの上限内で検証します。単体カタログを読むAPIの上限は65,536バイトです。

[共通フィクスチャ](../../../../sdk/fixtures/tool-global-inventory.json) · [TypeScriptの使用例](../../../../sdk/typescript/tests/tool-global-inventory.test.mjs) · [Python 例](../../../../sdk/python/tests/test_tool_global_inventory.py)

<a id="select-global-mix-parameter-targets"></a>
## Global Mixのパラメーターを選ぶ

TypeScriptではselectDraftGlobalMixParameters、Pythonではselect_draft_global_mix_parametersに検証済みの一覧を渡します。指定した条件をすべて完全一致で照合します。トラックID・種別・宣言済みの役割、直接の接続先、インスタンスID、形式、製品、プラグインの種別、意味IDと情報源、パラメーターの型と単位を指定できます。条件が空の場合は許可済みカタログ内のパラメーターを列挙します。

たとえばマスターに直接つながるボーカルトラックから、単位がdBのゲインを選べます。writableOnlyを指定すると、読み取りと書き込みの権限が両方ある対象を選びます。結果は対象IDとプロジェクト・カタログの改訂を返します。後で編集するときは、ホストが権限と改訂を再確認します。

```ts
const selection = selectDraftGlobalMixParameters(inventory, {
  trackType: "audio", roleId: "vocal", routesToTrackId: "main",
  semanticId: "gain.level", unit: "dB", writableOnly: true,
});
```

宣言がなければ条件に一致しません。ルーティング条件は、表示できるトラック間の直接接続に一致します。該当する対象がなければ空の配列を返します。未知のフィルターや無効な値はSDK.INVALID_ARGUMENTとして報告します。

[共通の絞り込み試験データ](../../../../sdk/fixtures/tool-global-inventory.json)

<a id="preview-global-mix-batch-changes"></a>
## Global Mixの一括変更をプレビューする

TypeScriptではpreviewDraftGlobalMixBatch、Pythonではpreview_draft_global_mix_batchを使い、revision 1、operationがset-global-mix-parameters、targetがglobal-mixの復号済み提案を検証します。プロジェクトIDと改訂、理由、任意の根拠文字列、1〜256件の変更を渡します。各変更はトラック、インスタンス、形式、プラグイン、パラメーター、カタログ改訂、変更前後の値を指定します。数値にはパラメーターの公開単位を使います。同じインスタンスとパラメーターの組を重複して指定すると拒否します。

全体の判定と対象別の判定を要求順に返します。全体が拒否された場合も、検証を通過した対象に加えて、権限不足、改訂の不一致、値や単位の不適合があった対象を確認できます。失敗した対象の変更前後の値は省略します。ホストは現在の許可済み一覧を使い、プレビューでは値やUndo履歴を書き換えません。検証を通った応答は今後のApplyに先立つ確認に使えます。

[TypeScriptでの一括処理の例](../../../../sdk/typescript/tests/tool-global-batch.test.mjs) · [Pythonでの一括処理の例](../../../../sdk/python/tests/test_tool_global_batch.py) · [参考実装の接続方法](../examples/sdk/tools-editing/README.md#preview-a-global-mix-batch)

<a id="check-a-typed-plug-in-parameter-proposal"></a>
## 型付きプラグインパラメーターの提案を検証する

`checkDraftToolParameterProposal(catalog, request, block?): DraftToolParameterDecision` と `check_draft_tool_parameter_proposal(catalog, request, block=None) -> DraftToolParameterDecision` は、復号済みの草案提案をホストの現在の許可済みカタログと照合します。通信データは `parseDraftToolParameterCatalog` と `parseDraftToolProposalRequest`、またはPythonの対応APIで読み取ります。対象 `plugin-parameter` は `set-typed-plugin-parameter`（即時編集）、`automate-typed-plugin-parameter`（階段状変化）、`ramp-typed-plugin-parameter`（線形ランプ）に対応します。

ホストが直接組み立てた要求の改訂番号は数値の1で指定します。真偽値を指定すると、両SDKで `invalid-proposal` が返ります。

オートメーションには、ホストが発行した `id` と4,294,967,295以下の正の `frameCount` を持つ `DraftToolParameterBlock` を渡します。オフセットは0から `frameCount` 未満の整数サンプルフレームで、狭義の昇順にします。数値にはカタログの単位が必要です。真偽値と選択肢IDは定義された型を使い、単位を省きます。

線形ランプは `offline-linear-render` を合意し、ブロックにホストの `linearParameterIds` を渡します。そこに掲載された数値パラメーターで、読取とオートメーションの両方が許可されたものだけが対象です。`{"frameOffset":508,"durationFrames":8,"value":25}` はフレーム516でカタログ単位の25に達します。512フレームのブロックで使うならホストが次のブロックへ継続できる必要があります。長さは `[1, frameCount]` の整数フレームで、ランプは重ねられません。検証のみではレンダーやファイル変更を作りません。[線形ランプの契約](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#linear-ramps-in-an-issued-block)

| 結果 | Condition |
| --- | --- |
| `invalid-proposal`, `wrong-target` | 操作・入力・対象が不正か、別のプロジェクトまたはプラグインインスタンスに属します。 |
| `denied` | パラメーターが存在しない、読み取れない、または書込・オートメーションの必要な許可がありません。ホストは改訂を報告する前に確認します。 |
| `stale`, `catalog-changed` | プロジェクトやカタログの改訂が変わったか、`before` が現在値と異なります。 |
| `invalid-value`, `stale-block`, `invalid-point` | 単位・値が定義域外、ブロックがない・一致しない、またはポイントの構造やオフセットが不正です。 |
| `checked`, `unchanged` | 提案が検証を通過したか、即時編集を適用しても現在値が変わりません。 |

`checked` は検証結果です。実行前にホストが編集を確認し、現在の権限とネイティブ値を照合し、確定とUndoを管理します。[契約草案](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#typed-edit-proposal-reference) · [実行できる検証例](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

<a id="replace-a-saved-device-automation-point"></a>
## 保存済みデバイスオートメーションのポイントを差し替える

`replaceOstfpDeviceAutomationPoint(source, expected, limits, laneId, atTick, value): Promise<ByteSequence>` と `replace_ostfp_device_automation_point(source, expected, limits, lane_id, at_tick, value) -> ByteSequence` は、数値のデバイスステップレーンにある既存ポイント1点の変更候補を作ります。元ZIPの正確な識別情報、レーンID、整数Source Tick、[0, 1]の正規化値を渡します。

他のProductionトークン、スコア、他のメンバーのバイト列を保持し、ManifestのProductionダイジェストを更新して開き直します。同じ値を指定すると元のZIPを返します。不正な引数は `SDK.INVALID_ARGUMENT`、異なる元ZIPは `SDK.STALE_ARTIFACT`、レーンやポイントの欠落は `SDK.UNRESOLVED_RESOURCE`、未対応のレーン構造・付随文書構成・Production依存は `SDK.UNSUPPORTED_FORMAT` です。許可、確定、Undoはホストが担当します。[保存・音声・Undoの例](../examples/sdk/tools-editing/README.md#edit-and-undo-a-saved-device-automation-point)

<a id="insert-a-saved-device-automation-point"></a>
## 保存済みのオートメーションに点を挿入する

`insertOstfpDeviceAutomationPoint(source, expected, limits, laneId, atTick, value): Promise<ByteSequence>` と `insert_ostfp_device_automation_point(source, expected, limits, lane_id, at_tick, value) -> ByteSequence` は、数値のデバイスステップレーンに新しいポイント1点を追加する候補を作ります。元のOSTFP ZIPの識別情報、レーンID、非負整数のSource Tick、[0, 1]の正規化値を渡します。tickの昇順で挿入し、他のProductionトークンとメンバーを保持します。ManifestのProductionダイジェストを更新し、開き直してポイントを確認します。

使用済みtickや不正な引数は `SDK.INVALID_ARGUMENT`、異なる元ZIPは `SDK.STALE_ARTIFACT`、レーンの欠落は `SDK.UNRESOLVED_RESOURCE`、未対応のレーン、付随文書構成、依存関係は `SDK.UNSUPPORTED_FORMAT` です。アーカイブとJSONの上限は適用されます。空きtickなら保持中の値と同じでもポイントを挿入します。条件付き保存とUndoはホストが管理します。[ネイティブ再生とUndoの例](../examples/sdk/tools-editing/README.md#insert-a-saved-device-automation-point)

<a id="remove-a-saved-device-automation-point"></a>
## 保存済みのオートメーション点を削除する

`removeOstfpDeviceAutomationPoint(source, expected, limits, laneId, atTick): Promise<ByteSequence>` と `remove_ostfp_device_automation_point(source, expected, limits, lane_id, at_tick) -> ByteSequence` は、数値のデバイスステップレーンから既存ポイント1点を削除する候補を作ります。元OSTFP ZIPの正確な識別情報、レーンID、非負整数のSource Tickを渡します。ポイントと区切り1つを削除し、ManifestのProductionダイジェストを更新して開き直します。他のポイントのトークンとメンバーの内容は保持します。

削除したtickでは、前のポイントの値を次まで保持します。先頭を削除した場合、次の先頭までは `unresolved-baseline` となります。唯一のポイントを削除するか引数が不正なら `SDK.INVALID_ARGUMENT`、レーンやポイントがなければ `SDK.UNRESOLVED_RESOURCE`、異なる元ZIPは `SDK.STALE_ARTIFACT`、未対応のレーン構造・付随文書構成・依存関係は `SDK.UNSUPPORTED_FORMAT` です。条件付き保存とUndoはホストが管理します。[ネイティブ削除の再現試験](../examples/sdk/tools-editing/README.md#remove-a-saved-device-automation-point)

<a id="native-melody-editing"></a>
## 単旋律の楽譜編集

OSTF 6.0.0の単体スコアを作成するか、前回の出力とバイト単位で一致するスコアの旋律全体を置き換えます。省いた音は削除されます。Undo用に原本を保持し、保存前に競合を確認してください。他のスコア、JSONの整形、手動変更は受け付けません。

ト音記号の五線1段、初期設定は4/4拍子、1〜64小節、120 BPM、480 PPQに対応します。各声部にMIDI音高0〜127の音を240 tick刻みで最大512音入力できます。作成時と再読込時に和音を有効にすると、同じ声部で開始と終了が一致する異なる高さの2〜8音をまとめます。下声を指定すると独立したリズムを2トラックで重ねられます。毎回、両声部の全音を渡してください。既存の下声を省略するとエラーになり、空の配列を渡すと下声を休符に置き換えます。既存OSTFPの直接編集は対象外です。

[安定した単一声の契約](../examples/sdk/notation-melody/stable.md) · デフォルト4/4の8つの格子。 [安定的なコード、声、メートルおよびリズム](../examples/sdk/notation-melody/voices.md). 開発アドオン [部分的なコードの関係](../examples/sdk/notation-melody/voices.md#partial-chord) 両方の言語で。 chords が有効になっていると、異なるピッチは、最も長いメンバーがバリンで終わる前に終わることがあります。 以前のオフバーリリースと、そのボイスリターンSDK.INVALID_ARGUMENTでアタックをオーバーラップします。 SDK 1.1.27 は、等しいエンドティックを要求します。

[`stageNotationMelody`](../../../../examples/sdk/notation-melody/edit.mjs) · [`stage_notation_melody`](../../../../examples/sdk/notation-melody/edit.py)

~~~javascript
const notes = [60, 64, 67].map((pitch, i) => ({
  id: ["root", "third", "fifth"][i], pitch, startTick: 1440, endTickExclusive: 2400
}));
const major = stageNotationMelody(2, notes, undefined, true).copyBytes();
notes[1].pitch = 63;
const minor = stageNotationMelody(2, notes, major, true).copyBytes();
~~~

~~~python
notes = [CoreNotePlacement(name, 1440, 2400, pitch)
         for name, pitch in [("root", 60), ("third", 64), ("fifth", 67)]]
major = stage_notation_melody(2, notes, allow_chords=True).copy_bytes()
notes[1] = CoreNotePlacement("third", 1440, 2400, 63)
minor = stage_notation_melody(2, notes, major, allow_chords=True).copy_bytes()
~~~

~~~javascript
const upper = [{ id: "lead", startTick: 1440, endTickExclusive: 1920, pitch: 77 }];
const lower = [{ id: "pedal", startTick: 960, endTickExclusive: 2880, pitch: 55 }];
const duet = stageNotationMelody(2, upper, undefined, false, lower).copyBytes();
const rests = stageNotationMelody(2, upper, duet, false, []).copyBytes();
~~~

~~~python
upper = [CoreNotePlacement("lead", 1440, 1920, 77)]
lower = [CoreNotePlacement("pedal", 960, 2880, 55)]
duet = stage_notation_melody(2, upper, lower_voice=lower).copy_bytes()
rests = stage_notation_melody(2, upper, duet, lower_voice=[]).copy_bytes()
~~~

~~~text
voices.ostf   0               1920            3840
voice         | C5  D5  E5  F5 | E5  D5  C5------ |
lower-voice   | rest--- G3---- ⌒ G3---- C4------ |
voice       → melody / clip
lower-voice → lower / lower-clip
lowerVoice? / lower_voice = CoreNotePlacement[]
IDs: unique across both voices. Reserved in two-voice mode: lower, lower-clip.

node examples/sdk/notation-melody/voices.mjs
python examples/sdk/notation-melody/voices.py

triad.ostf     1440       1920       2400
Notation         [ G4   ] ⌒ [ G4   ]
                 [ E4   ] ⌒ [ E4   ]
                 [ C4   ] ⌒ [ C4   ]
Core             [======= 67 =======)
                 [======= 64 =======)
                 [======= 60 =======)

allowChords / allow_chords = false → true

measureCount / measure_count = 1..64
notes = CoreNotePlacement[]   [startTick, endTickExclusive)
id = [A-Za-z0-9][A-Za-z0-9._:-]{0,95}   unique, except melody / clip
source? = exact previous bytes (<= 1 MiB)
-> ByteSequence
SDK.INVALID_ARGUMENT = grid / range / ID / overlap
SDK.UNSUPPORTED_FORMAT = nonmatching score

node sdk/typescript/node_modules/typescript/bin/tsc -p sdk/typescript
python examples/sdk/notation-melody/edit.py
~~~

<a id="piano-grand-staff"></a>
## ピアノ大譜表

ピアノ大譜表に左右各1声を記録します。両手の全ノートと、反対の五線に表示する音のIDを毎回すべて指定します。空のID一覧で標準の配置に戻せます。タイで結ばれた音符はまとめて移り、担当する手、トラック、音高、演奏時刻は変わりません。各手で旋律編集と同じ時間単位の和音を扱えます。再読込できるのはSDKの旋律・大譜表編集で生成したバイト列と一致するスコアです。単体スコアを返します。描画と既存OSTFPの直接編集は対象外です。

[`stagePianoScore`](../../../../examples/sdk/notation-melody/piano.mjs) · [`stage_piano_score`](../../../../examples/sdk/notation-melody/piano.py)

[選択されたピアノノートを移動するか、またはビームを分割し、再度結合して下さい](../examples/sdk/notation-melody/staff.md) レビューされたスコアハッシュを使って. スタッフの移動は再生を受け入れます IDs または恵みを含むイベントを記述する. ザ・オブ・ザ・ザ・ `inspect_beams(source)` ヘルパーと `inspect` 各イベントの Source Tick、ボイス、スタッフ、利用可能なアクションまたは拒否の理由とレビューされたスコアハッシュをリストします。 追加の対策の配列は、オープンソースのTick範囲、アクティブのわずかな長さ、ピックアップ、ショートファイナル測定、および右小節線を独立して報告します。 [メートルのコンテキスト](../examples/sdk/notation-melody/staff.md#rest-meter) 測定器として利用できる inspect_rest_splits そして、 inspect_rest_joins. そのメートルの目的はnumerator、denominatorを報告します、 printedBeats そして有効な源のティック(at)。 [筆記キーと固定クローム](../examples/sdk/notation-melody/staff.md#rest-key) キーSignature(nullまたは署名された5番目とat)と、ClefsByStaff(署名と行のスタッフID)として各測定に表示します。 スコア内のクロームの変更は、UNSUPPORTED_SOURCE を返します。 [Transposition](../examples/sdk/notation-melody/staff.md#rest-transposition) writeToSounding (null または diatonic の手順、chromaticSemitones と octaveChange) を追加し、各測定に SoundingKeySignature を追加します。 どちらのスタフも1つの固定積分間隔を使用します。 音の五分の平文の五分+ 7×クロマチックセミトーン - 12×ダイアトニック、enharmonicノーマライゼーションなし。 両方とも、キーが指定されていない場合もnullで、Tickで同じことを共有します。 [ティーやスタッフの移動](../examples/sdk/notation-melody/staff.md#rest-linked-notes) linkNotes は、優しさを除いた両方の声全体の測定のために、現れます。 各tiedまたはdisplacedセグメントレポートイベントId、再生ノートId、ボイスId、homeStaffId、表示スタッフIdと隣接したtieFromEventIdとtieToEventId(オープンエンドでnull)。 空のリストは、そのようなセグメントを意味しません。 [チョルドセレクション](../examples/sdk/notation-melody/staff.md#chord-selection) check.chordGroups は、概要と両方の残りのクエリで使用します。 各主要なコードセグメントは、chordGroup、sourceTick、ボイスId、homeStaffId、mixedStaves、すべてのメンバー(eventId、NoteId、 staffId)を報告します。 同時ボイスは別々にとどまります。 空の配列は、コードは表示されません。 [マニュアルのタイ](../examples/sdk/notation-melody/staff.md#manual-ties) 使用方法 edit_tie(ソース) expected_sha256, note_id, source_tick, アクション) → バイトまたは preview_tie 同じ引数で → dict. 再生を渡す ID、絶対源のティックおよび split-note または join-note. インスペクト manualSplits 所有権について. プレビューレポート tieBefore, tieAfter と 両方 ハッシュ. 1つのリクエストを削除すると、ネクタイを残すことができます. 文章の尊重 IDs 編集後。 [inspect_ties(ソース) event_id) → 予測](../examples/sdk/notation-melody/staff.md#inspect-ties) リストは、選択したバーの 1 つのプリンシパル ノートの分岐点やjoin-note のプレビューと除外された位置を検証しました。startTick と endTickExclusive は、再生ノートをバインドします。メジャーStartTick および checkEndTickExclusiveは、スキャンをバインドしました。 ManualNoteIds は、コード メンバーによる現在のリクエストをリストします。 リクエスト無しのネクタイは自動です。 [ビームと恵みの保存](../examples/sdk/notation-melody/staff.md#tie-attachments) Python の例の tie の検査、プレビュー、編集に適用されます。 失われた第一次ビームはBEAM_BREAK_CONFLICTを収穫します。 GRACE_ANCHOR_CONFLICT が変更された猶予アタッチメントの収量。 開発SDKは、プライマリブレイクを直接保持できるようになりました。 Python の例では、猶予オーナーシップも確認し、SDK 1.1.27 をサポートします。 ビーム編集は、書かれたイベントを1つ使用し、関連のないカットを保持します。 [書かれた休符を分割する](../examples/sdk/notation-melody/staff.md#split-rest) とのこと `split_rest` あるいは `preview_rest_split` 絶対ソースティックで。 [隣接する休符を結合](../examples/sdk/notation-melody/staff.md#join-rests) とのこと `join_rests` あるいは `preview_rest_join` 2つ以上のイベントを使用する IDs 1つの声で測定して下さい。 [分裂位置を点検して下さい](../examples/sdk/notation-melody/staff.md#inspect-rest-splits) とのこと `inspect_rest_splits(source, event_id)` 注文済み Source Ticks、残り値、点数、除外値の両方を取得する。 [結合可能な休符を調べる](../examples/sdk/notation-melody/staff.md#inspect-rest-joins) とのこと `inspect_rest_joins(source, event_id)`. これにより、検証済みの候補、除外、およびレビューされたリビジョンを単一のレストに返します。. その他休符やビームカットは保存されます。. ザ・オブ・ザ・ザ・ preview_beam ヘルパーと --preview オプション レポート変更グループ、ホックの指示と source/candidate ハッシュ. Python リファレンス例、新しいものはありません。 SDK 輸出。

~~~javascript
const score = stagePianoScore(2, right, left, ["inner:c"], source).copyBytes();
~~~

~~~python
score = stage_piano_score(2, right, left, ["inner:c"], source).copy_bytes()
~~~

~~~text
piano.ostf      0               1920            3840
G2   right      | E4 G4 C5 B4   | A4 G4 [E4 G4] |
     inner:c    |       C4----- ⌒ C4---         |  left / lower
F4   left       | C3--- G2----- ⌒ G2--- C3----- |

measureCount / measure_count = 1..64  (default 4/4, 120 BPM, 480 PPQ)
right / left = CoreNotePlacement[]   0..512 per hand, 240 / 120 ticks, 1..8 pitches
crossStaffNoteIds / cross_staff_note_ids = string[]   unique, 0..1024
source? = exact previous score bytes, 1 MiB limit
-> ByteSequence
SDK.INVALID_ARGUMENT = duplicate or unknown ID, overlap within a hand, range or grid
SDK.UNSUPPORTED_FORMAT = nonmatching source

node examples/sdk/notation-melody/piano.mjs
python examples/sdk/notation-melody/piano.py
~~~

<a id="dotted-rhythms"></a>
## 付点と複付点

旋律とピアノの編集で付点を有効にすると、120 tick刻みで入力できます。小節内の残りの音の長さが付点音価と一致するときにまとめます。付点八分音符は八分音符の境界から、付点・複付点の四分音符と二分音符は拍頭から使います。休符に付点は付きません。再読込時は付点または十六分音符があればこのモードを引き継ぎ、それ以外は240 tick刻みが既定です。無効に戻すと従来のグリッドに合う音はタイで表し、合わない入力は拒否します。

~~~javascript
const notes = [{ id: "held", startTick: 0, endTickExclusive: 1440, pitch: 60 }];
const tied = stageNotationMelody(1, notes).copyBytes();
const dotted = stageNotationMelody(1, notes, tied, false, undefined, true).copyBytes();
const piano = stagePianoScore(1, notes, [], [], undefined, true).copyBytes();
~~~

~~~python
notes = [CoreNotePlacement("held", 0, 1440, 60)]
tied = stage_notation_melody(1, notes).copy_bytes()
dotted = stage_notation_melody(1, notes, tied, dotted=True).copy_bytes()
piano = stage_piano_score(1, notes, [], [], dotted=True).copy_bytes()
~~~

~~~text
Source Tick    0          480         960       1440
dotted=false   [        half         ]⌒[quarter  )
dotted=true    [             half ·              )
Core           [             C4                  )

dots     eighth    quarter     half
1           360        720     1440
2             —        840     1680

node examples/sdk/notation-melody/rhythm.mjs
python examples/sdk/notation-melody/rhythm.py
~~~

<a id="triplets-and-quintuplets"></a>
## 三連符と五連符

トラックごとに指定した1拍（480 tick）を、八分音符2個分の三連符または十六分音符4個分の五連符に分けます。1音分の長さはそれぞれ160 tickと96 tickです。空きは休符で埋め、和音は同じ位置にまとめます。持続音はタイで結び、再発音させません。連符一覧を省略すると既存の指定を維持します。変更時は全指定を渡し、すべて外す場合は空の一覧を渡します。変更後のグリッドに合わない音、同じトラックの同一拍への重複指定、入れ子、その他の比率は拒否します。

~~~javascript
const beats = [["melody", 0, 3], ["lower", 0, 5]];
const data = stagePianoScore(1, right, left, [], undefined, false, beats).copyBytes();
~~~

~~~python
beats = [("melody", 0, 3), ("lower", 0, 5)]
data = stage_piano_score(1, right, left, [], tuplets=beats).copy_bytes()
~~~

~~~text
tuplets = [(track, startTick, actual), ...]   0..512
track = melody (upper / right) | lower (lower / left)
startTick = 480 × beatIndex    actual = 3 | 5
SDK.INVALID_ARGUMENT = track / beat / duplicate / ratio / off-grid
SDK.UNSUPPORTED_FORMAT = changed source

tuplets.ostf        0                             480
melody    3:2       | C5+E5   | rest    | G5      | E5
lower     5:4       | C3  | E3  | G3  | B3  | C4  | C3

node examples/sdk/notation-melody/tuplets.mjs
python examples/sdk/notation-melody/tuplets.py
~~~

<a id="key-signatures-and-spelling"></a>
## 調号と音名の編集

SDKの楽譜編集で生成したスコアに、調号と音名をまとめて指定します。最初の小節を0とし、調号を変更する小節を昇順に並べます。正の数はシャープ、負の数はフラットの個数です。音名を指定したい音だけ英字を渡すと、MIDI音高からオクターブと変化量が決まります。臨時記号は同じ小節・五線・オクターブ・音名の中で声部を越えて有効です。タイの継続音は音名を保ち、臨時記号を繰り返しません。その後のノート編集ではIDと音高が変わらない音の表記を保ちます。両方の一覧を空にすると元の表記規則に戻ります。

[`stageNotationSpelling`](../../../../examples/sdk/notation-melody/spelling.mjs) · [`stage_notation_spelling`](../../../../examples/sdk/notation-melody/spelling.py)

~~~javascript
const score = stageNotationSpelling(source, [[0, 1], [1, -1]], [["held", "D"]]).copyBytes();
~~~

~~~python
score = stage_notation_spelling(source, [(0, 1), (1, -1)], [("held", "D")]).copy_bytes()
~~~

~~~text
spelling.ostf        0     480   960   1440   1920   2400   2880   3360
fifths               +1                     | -1
written              F♯    F♮    F     D♭   ⌒ D      D♭     B♭     B♮
MIDI                 66    65    65    61─────────   61     70     71

source = SDK .ostf bytes (<= 1 MiB)
keys = [(measure, fifths)]  0-based, -7..7
names = [(noteId, step)]  A..G, double flat .. natural .. double sharp
-> ByteSequence
SDK.INVALID_ARGUMENT = unknown ID, duplicate, impossible spelling or invalid key order
SDK.UNSUPPORTED_FORMAT = nonmatching score
node examples/sdk/notation-melody/spelling.mjs
python examples/sdk/notation-melody/spelling.py
~~~

<a id="meter-changes-in-notation"></a>
## 楽譜の拍子変更

メロディとピアノの場合、測定値の3倍の測定値、数値、減衰器をゼロから順に通過. Omitメーターで作成する 4/4 または前のマップを保持する. ノートは絶対ティックを保持します. ノートが失敗したスコアを短くする. タプレットは四半期のビートを分割します 3/4 または 4/4. 開発実績 SDKs 受付も承っております [2番目のグループを完了](../examples/sdk/notation-melody/voices.md#grouped-tuplets) 支えられた8つのノートのメートルの完全な棒で。 絶対グループ開始を指定します。 サブディビジョン内のオフセットは、そのグループに相対的です。 3次元のグループと8次元のバーがSDK.INVALID_ARGUMENTを返します。 公開SDK 1.1.27は、これらの新しいプレースメントを受け入れません。 のために [5/8 および 7/8 再グループ化](../examples/sdk/notation-melody/staff.md#beam-regroup) 固定バラインを使って、 stageNotationMelody / stage_notation_melody そして、 stagePianoScore / stage_piano_score 既存の第一次ビームを自動的にregroupを開発して下さい. Within-beat 声とソースのティックに従うブレイク. 代表的なブレイクリターン SDK.INVALID_ARGUMENT で /notation/spans. 既存のビームか手動割れ目なしで、要求自動ビーム明示的に。

[`stageNotationMelody`](../../../../examples/sdk/notation-melody/meters.mjs) · [`stage_notation_melody`](../../../../examples/sdk/notation-melody/meters.py)

~~~javascript
const meters = [[0, 3, 4], [1, 6, 8]];
const score = stageNotationMelody(2, notes, undefined, false, undefined, false, [], meters);
~~~

~~~python
score = stage_notation_melody(2, notes, meters=[(0, 3, 4), (1, 6, 8)])
~~~

~~~text
meters.ostf   3/4        6/8       9/8          12/8            4/4
tick          0          1440      2880         5040            7920       9840
1/8           [••][••][••] [•••][•••] [•••][•••][•••] [•••][•••][•••][•••] [••][••][••][••]
meters = [(measure, numerator, denominator), ...]  0 <= measure < measureCount
stageNotationMelody / stagePianoScore  meters?, pickupTicks?
stage_notation_melody / stage_piano_score  keyword argument
SDK.INVALID_ARGUMENT = invalid order, unsupported meter, incompatible tuplet or note range
node examples/sdk/notation-melody/meters.mjs
python examples/sdk/notation-melody/meters.py
~~~

<a id="pickups-and-additive-meters"></a>
## 弱起小節と変拍子のグループ指定

旋律とピアノのスコアでは、5/8を3＋2、7/8を2＋2＋3にまとめます。5/8・6/8・7/8・9/8・12/8では、分子と合計が一致するように8分音符を2個または3個ずつに分け、その並びを指定できます。指定した並びを拍子記号と連桁の自動生成に使います。

弱起を小節数に含め、先頭を第0小節とします。長さは冒頭の完全な小節より短い240 tickの正の倍数で指定し、拍の末尾に合わせます。次の完全な小節を第1小節と表示します。再編集時に長さを省くと弱起を維持し、0を指定すると解除します。弱起内に連符は指定できません。

[`stageNotationMelody`](../../../../examples/sdk/notation-melody/pickup.mjs) · [`stage_notation_melody`](../../../../examples/sdk/notation-melody/pickup.py)

~~~javascript
const meters = [[0, 5, 8, [2, 3]], [2, 7, 8, [3, 2, 2]]];
const score = stageNotationMelody(3, notes, undefined, false, undefined, false, [], meters, 480);
~~~

~~~python
meters = [(0, 5, 8, [2, 3]), (2, 7, 8, [3, 2, 2])]
score = stage_notation_melody(3, notes, meters=meters, pickup_ticks=480)
~~~

~~~text
pickup.ostf   0      1            2
tick          0      480          1680           3360
1/8           [••] | [••][•••]  | [•••][••][••] |
meters = [(measure, numerator, denominator, groups?), ...]
pickupTicks / pickup_ticks = 0 | 240 × k
SDK.INVALID_ARGUMENT = invalid groups, pickup length or tuplet in pickup
node examples/sdk/notation-melody/pickup.mjs
python examples/sdk/notation-melody/pickup.py
~~~

<a id="multi-measure-rests"></a>
## 長休符（多小節休符）

全声部が全小節休符の小節を2小節以上まとめます。先頭を0と数え、開始位置と終了小節の次の位置を指定します。範囲は重ねず記譜順に並べ、調号や拍子の変更、反復や跳躍の位置で区切ります。弱起と短縮した最終小節は対象外です。範囲内に音符や休符を手動で配置する前に長休符を解除します。

開発版SDKでは長休符の候補を追加できます。通常の読み込みは保存済みの範囲だけを返します。true を指定すると、全声部が休む完全な小節が2つ以上続く区間を、まとめられる最長の範囲で加えます。保存済みの区切りは維持されます。一覧を確認してから編集を適用してください。読み込みだけではスコアは変わりません。

公開仕様 OSTF 6.0.0 は長休符の表示を保証しません。公開 SDK 1.1.25 は開発仕様 D6-113 を読み、旧拡張を再編集時に移行します。SDK 1.1.26 の開発作業版では旧形式を保ち、移行を明示します。公開仕様向けの書き出しでは、表示の損失を許可した場合だけ各小節の休符に戻します。

[`exportNotationMultiMeasureRests`](../../../../examples/sdk/notation-melody/multi-rests.mjs) · [`export_notation_multi_measure_rests`](../../../../examples/sdk/notation-melody/multi-rests.py) · [`stageNotationMultiMeasureRests`](../../../../examples/sdk/notation-melody/multi-rests.mjs) · [`readNotationMultiMeasureRests`](../../../../examples/sdk/notation-melody/multi-rests.mjs) · [`stage_notation_multi_measure_rests`](../../../../examples/sdk/notation-melody/multi-rests.py) · [`read_notation_multi_measure_rests`](../../../../examples/sdk/notation-melody/multi-rests.py)

~~~javascript
const proposal = readNotationMultiMeasureRests(source, true);
const part = stageNotationMultiMeasureRests(source, proposal).copyBytes();
const groups = readNotationMultiMeasureRests(part);
~~~

~~~python
proposal = read_notation_multi_measure_rests(source, include_suggestions=True)
part = stage_notation_multi_measure_rests(source, proposal).copy_bytes()
groups = read_notation_multi_measure_rests(part)
~~~

~~~text
native-multi-rests.ostf
                   0  | 1    2    3    4 | 5
                   C4 |        4         | G4
                      |  ├────────────┤  |
source = exact SDK notation melody or piano score bytes
ranges = [(startMeasure, endMeasureExclusive), ...]  0..32
0 <= startMeasure < endMeasureExclusive <= measureCount <= 64
includeSuggestions = false / include_suggestions = False
SDK.INVALID_ARGUMENT = non-boolean suggestion option
stage → ByteSequence     read → ordered ranges (empty when absent)
notation.spans[]   kind = other    code = ostf:multi-measure-rest
start = bar:1 @ 0/1   end = bar:4 @ 4/1
exportNotationMultiMeasureRests(source, target, allowDisplayLoss = false)
export_notation_multi_measure_rests(source, target, allow_display_loss = False)
target = "d6-113" (explicit migration) | "ostf-6.0.0" (ungroup)
result = [ByteSequence | null (Python None), diagnostics]
diagnostics = [] | ["OSTF.MULTI_MEASURE_REST_DISPLAY_LOSS"] even when approved
SDK.INVALID_ARGUMENT = unknown target or non-boolean consent
multi-rests.ostf (legacy) → native-multi-rests.ostf (D6-113)
SDK.INVALID_ARGUMENT = invalid range, nonempty or partial bar, hidden change or navigation
SDK.UNSUPPORTED_FORMAT = noncanonical score or unsupported extension
node examples/sdk/notation-melody/multi-rests.mjs
python examples/sdk/notation-melody/multi-rests.py
~~~

<a id="split-and-combine-rests"></a>
## 休符の分割と結合

声部と0から数えた小節番号を選び、小節先頭からの位置と長さをティックで指定します。1行が休符1つです。隣り合う区間を別々の行にすると休符を分割でき、長い休符1つにまとめることもできます。分母が8の拍子では、各休符を拍のまとまりの中に収めます。

手動指定は一括で置き換えます。空のリストで自動配置と全小節休符に戻ります。指定区間に音符や連符を入れる前に該当する指定を外してください。既存のスコアは変換不要です。旧版のSDKでは手動配置した休符を含むスコアを編集できない場合があります。

[`stageNotationRests`](../../../../examples/sdk/notation-melody/rests.mjs) · [`stage_notation_rests`](../../../../examples/sdk/notation-melody/rests.py)

~~~javascript
const part = stageNotationRests(source, [["lower",0,0,720], ["lower",0,720,720]]).copyBytes();
~~~

~~~python
part = stage_notation_rests(source, [("lower", 0, 0, 720), ("lower", 0, 720, 720)]).copy_bytes()
~~~

~~~text
rests.ostf    6/8   1   2   3   4   5   6
lower               𝄽·          𝄽·
offsetTicks         0           720         1440
source = exact SDK notation melody or piano score bytes
rests = [(track, measure, offsetTicks, durationTicks), ...]  0..1024
track = melody | lower     measure = 0..63
offsetTicks = 0, 120, 240, ...   480 PPQ
durationTicks = 120 | 240 | 360 | 480 | 720 | 840 | 960 | 1440 | 1680 | 1920
result = ByteSequence
SDK.INVALID_ARGUMENT = invalid row, duration, grid, target, overlap, tuplet or group crossing
SDK.UNSUPPORTED_FORMAT = noncanonical score
node examples/sdk/notation-melody/rests.mjs
python examples/sdk/notation-melody/rests.py
~~~

<a id="split-a-written-note-without-another-attack"></a>
## 再発音せずに楽譜上の音符を分割する

Coreの音符IDと音符の開始からのティック数を指定します。四分音符を480ティックとし、音符の内側にある十六分音符の刻みか、既存の連符の区切りを選びます。同じ声部の和音は一緒に分割します。拍子に合わせて追加のタイが付くことがあります。

[開発SDK動作と1.1.27比較](../examples/sdk/notation-melody/staff.md#direct-tie-beams). プライマリビームは、セグメントのリナンバーを横断して、音声と絶対的なソースのティックに従います。 手動割れ目によって現在、 [メートルおよび積み込みは編集します](../examples/sdk/notation-melody/staff.md#beam-rebar) フォローする stageNotationMelody / stage_notation_melody そして、 stagePianoScore / stage_piano_score 変更されたビートにグループ化し、保存可能 within-beat ブレーク. もしも表現できない場合は、 SDK.INVALID_ARGUMENT で /notation/spans 初期の競合ティックと音声を識別. 要求された分割されたリストの収量を存続させることができないブレイク SDK.INVALID_ARGUMENT ポインタを使って/notation/spans. 恵みの前後には、プリンシパルアタックとリリースに従う. スプリット API 署名は変更されない. 開発中、 [部分的なコードの編集](../examples/sdk/notation-melody/staff.md#partial-chord-beams) とりあえず stageNotationMelody / stage_notation_melody または stagePianoScore / stage_piano_score 筆記イベントを存続させ、第一次ビーム会員を保持する IDs グループを識別するとき. 接続を解除する新しい最初のヘッドはもはや壊れません. 手動の分割オフセットは、選択した再生ノートに厳密に残さなければなりません。SDK.INVALID_ARGUMENT).

手動の分割位置は一括で置き換えます。空のリストで自動分割に戻ります。継続音の位置をなくす前に、その位置の注意喚起の臨時記号を外してください。既存スコアの変換は不要です。旧版のSDKでは手動分割を含むスコアを編集できない場合があります。

[`stageNotationSplits`](../../../../examples/sdk/notation-melody/splits.mjs) · [`stage_notation_splits`](../../../../examples/sdk/notation-melody/splits.py)

~~~javascript
const part = stageNotationSplits(source, [["held:0", 480], ["held:0", 1440]]).copyBytes();
~~~

~~~python
part = stage_notation_splits(source, [("held:0", 480), ("held:0", 1440)]).copy_bytes()
~~~

~~~text
splits.ostf       0      480      960     1440     1920
Core              F♯4 ──────────────────────────────┤
Notation          ♩ ───── ♩ ────── ♩ ────── ♩
source = exact SDK notation melody or piano score bytes
splits = [(noteId, offsetTicks), ...]  0..1024
0 < offsetTicks < durationTicks    integer, 480 PPQ
result = ByteSequence
SDK.INVALID_ARGUMENT = missing note, duplicate split, invalid grid, range, row or dependent target
SDK.UNSUPPORTED_FORMAT = noncanonical score
node examples/sdk/notation-melody/splits.mjs
python examples/sdk/notation-melody/splits.py
~~~

<a id="courtesy-accidentals"></a>
## 注意喚起の臨時記号

Coreの音符IDでタイの先頭、装飾音IDで個々の装飾音を指定します。臨時記号は括弧なし、丸括弧、角括弧から選べます。異名同音の書き換えや移調に合わせて記号が変わり、再生音は変わりません。

小節線をまたぐタイには、Coreの音符IDと継続先の小節番号を指定します。先頭の小節を0とし、弱起があれば弱起を0と数えます。手前の音符の分割が変わっても指定した小節の先頭に記号が残ります。継続音がなくなる編集の前には指定を外してください。従来の3項目の指定も使えます。

小節内でタイの継続音を指定するときは、小節先頭からのティック数を末尾に加えます。四分音符は480ティックです。省略すると小節先頭を指定します。その位置に指定した音符の継続音が必要です。音符の分割を変えて継続音がなくなる場合は、先に記号の指定を外してください。

すべての礼儀の印を一緒に取り替えて下さい。 空のリストは自動表示を元通りにします。 ターゲットを外す前にサインをクリアします。 開発にあたっては、有効なノートIDがSDK.INVALID_ARGUMENTを/notation/eventsで再生ID、ゼロベース測定、480 PPQでオフセットする際の欠落したtiedの継続が、その測定値の範囲内で行われます。 ザ・オブ・ザ・ザ・ [ピアノ例](../examples/sdk/notation-melody/staff.md#partial-chord-anchors) COURTESY_ANCHOR_CONFLICTはタイの点検か適用の間に報告します。 重複したリクエストは無効です。 開発する [メートルおよび積み込みは編集します](../examples/sdk/notation-melody/staff.md#courtesy-rebar) フォローする stageNotationMelody / stage_notation_melody そして、 stagePianoScore / stage_piano_score 再生ノートで保存したタイサインを解決 ID そして絶対源のティック. 未踏の継続または編集されたスコアのリターンを超えたターゲット SDK.INVALID_ARGUMENT で /notation/events. 明示的な礼儀の要求はまだ使用していません zero-based 測定およびローカル ダニ. スキーマやシグネチャの変更はありません。. 既存のスコアは変換を必要としません。

[`stageNotationCourtesyAccidentals`](../../../../examples/sdk/notation-melody/courtesy.mjs) · [`stage_notation_courtesy_accidentals`](../../../../examples/sdk/notation-melody/courtesy.py)

~~~javascript
const courtesy = [["note","n0","plain"], ["grace","run2","parentheses"], ["note","n4","bracket"]];
const part = stageNotationCourtesyAccidentals(source, courtesy).copyBytes();
~~~

~~~python
courtesy = [["note","n0","plain"], ["grace","run2","parentheses"], ["note","n4","bracket"]]
part = stage_notation_courtesy_accidentals(source, courtesy).copy_bytes()
~~~

~~~text
courtesy.ostf    n0        run2 → n3    | n4
                 ♮C4       (♯)F4 → G4   | [♮]F4
source = exact SDK notation melody or piano score bytes
tied-courtesy.ostf    F♯4 ── | (♯)F4 ──── | [♯]F4
measure                0     | 1          | 2
courtesy = [["tie","held:0","parentheses",1], ["tie","held:0","bracket",2]]
node examples/sdk/notation-melody/tied-courtesy.mjs
python examples/sdk/notation-melody/tied-courtesy.py
within-bar-courtesy.ostf   F♯4 ─── (♯)F4 ─── [♯]F4
offsetQuarter              0/1      1/3       2/3
offsetTicks                0        160       320
courtesy = [["tie","held:0","parentheses",0,160], ["tie","held:0","bracket",0,320]]
node examples/sdk/notation-melody/within-bar-courtesy.mjs
python examples/sdk/notation-melody/within-bar-courtesy.py
courtesy = [(target, id, enclosure) | ("tie", coreNoteId, enclosure, measure[, offsetTicks]), ...]  0..1536
measure = 0..63, offsetTicks = nonnegative integer (default 0), existing tied continuation only
target = note | grace     enclosure = plain | parentheses | bracket
result = ByteSequence
SDK.INVALID_ARGUMENT = missing or duplicate target, invalid row, enclosure or list size
SDK.UNSUPPORTED_FORMAT = noncanonical score
node examples/sdk/notation-melody/courtesy.mjs
python examples/sdk/notation-melody/courtesy.py
~~~

<a id="grace-notes-before-and-after-a-note"></a>
## 前打音と後打音

Coreの音符IDを指定すると、タイでつないだ最初の音符の前、または最後の音符の後に装飾音を置けます。主音の前後それぞれで入力順に並び、基準の音符と同じ譜表、声部、小節内位置を使います。

装飾音を一括で置き換え、空のリストですべて外せます。表示音価や斜線にかかわらず拍を消費せず、Coreの再生音符も変わりません。演奏時の時間配分はホストが決めます。

装飾音を含む楽譜では、小節ごとに調号を基準として、譜表とオクターブごとに記譜音の臨時記号を判定します。同じ時刻では、直前の音の後打音、次の音の前打音、次の主音の順に読みます。タイの継続音では臨時記号を付け直しません。旧版の装飾音付きスコアも読み込め、次の編集で新しい表示になります。

[`stageNotationGraceNotes`](../../../../examples/sdk/notation-melody/grace.mjs) · [`stage_notation_grace_notes`](../../../../examples/sdk/notation-melody/grace.py)

~~~javascript
const graces = [["lead","n0","before",62,"eighth",false], ["run1","n3","before",64,"16th",true],
  ["run2","n3","before",66,"16th",true], ["tail","n6","after",59,"32nd",false]];
const part = stageNotationGraceNotes(source, graces).copyBytes();
~~~

~~~python
graces = [["lead","n0","before",62,"eighth",False], ["run1","n3","before",64,"16th",True],
  ["run2","n3","before",66,"16th",True], ["tail","n6","after",59,"32nd",False]]
part = stage_notation_grace_notes(source, graces).copy_bytes()
~~~

~~~text
grace-accidentals.ostf
              D4 → C4(n0)    E4 F♯4 → G4(n3)    C4(n6) → B3
order         0              0  1                        0
source = exact SDK notation melody or piano score bytes
graces = [(id, principalCoreNoteId, placement, soundingMidi, value, slash), ...]  0..512
id = [A-Za-z0-9][A-Za-z0-9._:-]{0,95}   placement = before | after
soundingMidi = integer 0..127    slash = boolean
value = quarter | eighth | 16th | 32nd    durationQuarter = 0/1
result = ByteSequence
SDK.INVALID_ARGUMENT = missing principal, duplicate grace ID, invalid fields or list size
SDK.UNSUPPORTED_FORMAT = noncanonical score
node examples/sdk/notation-melody/grace.mjs
python examples/sdk/notation-melody/grace.py
~~~

<a id="slurs-ornaments-and-pauses"></a>
## スラー、装飾記号と休止記号

SDKで作成した旋律やピアノのスコアでCoreの音符IDを使います。各スラーにIDを付け、最初の音の開始位置から同じ声部の後の音の終了位置までを結びます。スラーは入れ子にしたり、五線をまたいだりできます。タイは別に保持します。スラーごとに自動配置、上側、下側を選べます。

装飾記号は音の開始位置に、フェルマータ、ブレス、カエスーラはタイでつないだ最後の音符の終了位置に付きます。記号とスラーの一覧を一緒に置き換えます。空の一覧を2つ渡すと、この操作で付けた記号とスラーだけを解除できます。強弱記号、ヘアピン、演奏ノートは維持されます。装飾音の鳴らし方や休止の長さはホストが決めます。

[`stageNotationPhrasing`](../../../../examples/sdk/notation-melody/phrasing.mjs) · [`stage_notation_phrasing`](../../../../examples/sdk/notation-melody/phrasing.py)

~~~javascript
const part = stageNotationPhrasing(source, [["n2", "trill"], ["n6", "fermata"]],
  [["rise", "n0", "n3", "above"], ["fall", "n4", "n6", "auto"]]).copyBytes();
~~~

~~~python
part = stage_notation_phrasing(source, [("n2", "trill"), ("n6", "fermata")],
    [("rise", "n0", "n3", "above"), ("fall", "n4", "n6", "auto")]).copy_bytes()
~~~

~~~text
phrasing.ostf   n0    n1    n2    n3  | n4    n5    n6
                ╭──────────────────╮  | ╭────────────╮
                            tr      , |       ∽     𝄐
                C4    D4    E4    G4  | F4    E4    C4
                p     <────────── f   ──────>       mp

source = exact SDK notation bytes
symbols = [(noteId, code), ...]  0..2048
code = trill | turn | inverted-turn | mordent | inverted-mordent | shake | fermata | breath | caesura
slurs = [(id, from, to, placement), ...]  0..1024
id = [A-Za-z0-9][A-Za-z0-9._:-]{0,95}   placement = auto | above | below
result = ByteSequence
SDK.INVALID_ARGUMENT = missing notes, duplicate symbols, IDs or endpoint pairs, invalid code, placement or range
SDK.UNSUPPORTED_FORMAT = noncanonical score
node examples/sdk/notation-melody/phrasing.mjs
python examples/sdk/notation-melody/phrasing.py
~~~

<a id="dynamics-articulations-and-hairpins"></a>
## 強弱記号、アーティキュレーションとヘアピン

SDKで作成した旋律やピアノのスコアで、Coreの音符IDを使って記号とヘアピンの一覧を置き換えます。強弱記号とアーティキュレーションは音符の最初の発音位置に付きます。ヘアピンは同じ声部で指定した後の音符の開始位置まで伸びます。両端に同じIDを指定すると、タイの継続音を含む1音の終わりまで伸びます。

同じ声部の同時刻には強弱記号を1つ指定できます。ヘアピンは端点を共有できますが、同じ声部では重ねられません。音符を削除する前に、その音符に付けた記号を外します。空のリストを2つ渡すと強弱記号、アーティキュレーション、ヘアピンだけを解除できます。ベロシティと発音時間は変わりません。演奏への反映方法はホストが選びます。

[`stageNotationMarks`](../../../../examples/sdk/notation-melody/marks.mjs) · [`stage_notation_marks`](../../../../examples/sdk/notation-melody/marks.py)

~~~javascript
const part = stageNotationMarks(source, [["n0", "p"], ["n3", "f"], ["n3", "accent"]],
  [["n0", "n3", "crescendo"]]).copyBytes();
~~~

~~~python
part = stage_notation_marks(source, [("n0", "p"), ("n3", "f"), ("n3", "accent")],
                            [("n0", "n3", "crescendo")]).copy_bytes()
~~~

~~~text
marks.ostf     n0    n1    n2    n3  | n4    n5    n6
                      ·           >  |              —
               C4    D4    E4    G4  | F4    E4    C4
               p     <────────── f   ──────>       mp
tick           0     480   960   1440  1920  2400  2880
source = exact SDK notation bytes
marks = [(noteId, code), ...]   0..2048
dynamic = pppp ppp pp p mp mf f ff fff ffff sfz fp
articulation = staccato staccatissimo tenuto accent strong-accent detached-legato
hairpins = [(from, to, crescendo | diminuendo), ...]   0..1024
result = ByteSequence
SDK.INVALID_ARGUMENT = unknown note or code, duplicate, reversed, cross-voice or overlapping span
SDK.UNSUPPORTED_FORMAT = noncanonical source
node examples/sdk/notation-melody/marks.mjs
python examples/sdk/notation-melody/marks.py
~~~

<a id="dc-ds-fine-and-coda"></a>
## ダ・カーポ、ダル・セーニョ、フィーネとコーダ

SDKで作成した旋律やピアノのスコアで、小節線に戻りの指示を1か所設定します。弱起を含めて小節を0から数えます。戻る指示と復帰後の停止位置には直後の小節番号を、セーニョとコーダには移動先の小節番号を指定します。セーニョを省くと曲頭に戻ります。停止位置を省くと最後まで演奏し、停止位置だけならフィーネ、コーダも指定するとTo Codaになります。

反復は戻る指示の位置までに完了させます。戻った後は反復を行わず、1番括弧を飛ばします。フィーネとTo Codaは戻った後だけ有効です。戻る指示を解除しても反復は残り、反復を解除しても戻る指示は残ります。

[`stageNotationJump`](../../../../examples/sdk/notation-melody/jump.mjs) · [`stage_notation_jump`](../../../../examples/sdk/notation-melody/jump.py)

~~~javascript
const part = stageNotationJump(source, 5, 3, 1, 5).copyBytes();
const gates = readCoreVisitNoteWindow(part, "notation-repeat", 0, 15360, 200000, 10000);
~~~

~~~python
part = stage_notation_jump(source, 5, 3, 1, 5).copy_bytes()
fine = stage_notation_jump(part, 6, 2).copy_bytes()
original = stage_notation_jump(part, 0).copy_bytes()
~~~

~~~text
jump.ostf       1    2       3        4    5             6
index           0    1       2        3    4             5
                     Segno   To Coda       D.S. al Coda  Coda
notation-repeat 1 → 2 → 3 → 4 → 5 → 2 → 3 → 6

source = exact SDK notation bytes
jumpAfter / jump_after = 1..measureCount   (0 alone clears)
returnStop / return_stop = 0 | segno < stop < jumpAfter
segno = null / None (D.C.) | 0..jumpAfter-1 (D.S.)
coda = null / None | jumpAfter..measureCount-1 (requires stop)
result = ByteSequence
SDK.INVALID_ARGUMENT = invalid bounds, repeat after jump or return point in skipped ending
SDK.UNSUPPORTED_FORMAT = noncanonical navigation or playback plan
node examples/sdk/notation-melody/jump.mjs
python examples/sdk/notation-melody/jump.py
~~~

<a id="repeats-and-alternate-endings"></a>
## 反復記号と1番・2番括弧

SDKで作成した旋律やピアノのスコアで反復区間をまとめて置き換えます。小節番号は0から数え、終了位置の小節は範囲に含めません。重ならない区間を昇順に指定し、演奏回数は合計2〜8回とします。括弧を使う場合は、1回目に1番括弧まで演奏し、2回目は共通部分から2番括弧に進みます。

反復を再生するには有限の演奏プランを使います。元の音符は楽譜の順に保持されます。連続する小節を一つのVisitにまとめ、跳躍時に持続音を切ります。移動先より前に始まった音は鳴らし直しません。反復の入れ子には未対応です。

[`stageNotationRepeats`](../../../../examples/sdk/notation-melody/repeats.mjs) · [`stage_notation_repeats`](../../../../examples/sdk/notation-melody/repeats.py)

~~~javascript
const part = stageNotationRepeats(source, [[1, 3, 2, 2, 4]]).copyBytes();
const gates = readCoreVisitNoteWindow(part, "notation-repeat", 0, 11520, 200000, 10000);
~~~

~~~python
part = stage_notation_repeats(source, [(1, 3, 2, 2, 4)]).copy_bytes()
gates = read_core_visit_note_window(part, "notation-repeat", 0, 11520, 200000, 10000)
~~~

~~~text
repeats.ostf       1  |: 2  [1. 3 :| [2. 4 ] 5
source index       0     1      2        3   4
notation-repeat    1 → 2 → 3 → 2 → 4 → 5
performance tick   0  1920 3840 5760 7680 9600

source = exact SDK notation bytes
repeats = [(start, stop, passes), ...] | [(start, stop, 2, first, after), ...]
common [start, first)   1. [first, stop)   2. [stop, after)
result = ByteSequence   64 measures × 8 passes maximum
SDK.INVALID_ARGUMENT = overlap, invalid bounds or pass count
SDK.UNSUPPORTED_FORMAT = noncanonical score, inconsistent navigation or plan
node examples/sdk/notation-melody/repeats.mjs
python examples/sdk/notation-melody/repeats.py
~~~

<a id="closing-measures-and-barlines"></a>
## 終止小節と小節線

SDKで作成した旋律またはピアノのスコアで、終止小節の頭からの長さを指定します。完全な小節より短い240 tickの正の倍数を指定し、0で拍子どおりの長さに戻します。弱起と終止小節は別の小節にします。既定の小節線は終止線です。各クリップとタイムラインの終端を更新し、音符の位置と長さは維持します。

連符は単純拍子の完全な拍に配置します。音符や連符が新しい終端を越える編集は拒否します。以後の編集でも終止小節の長さと小節線は維持されます。既存のスコアに移行作業は不要です。

[`stageNotationEnding`](../../../../examples/sdk/notation-melody/ending.mjs) · [`stage_notation_ending`](../../../../examples/sdk/notation-melody/ending.py)

~~~javascript
const closed = stageNotationEnding(source, 720).copyBytes();
const restored = stageNotationEnding(closed, 0, "regular").copyBytes();
~~~

~~~python
closed = stage_notation_ending(source, 720).copy_bytes()
restored = stage_notation_ending(closed, 0, "regular").copy_bytes()
~~~

~~~text
ending.ostf   5/8 (3+2)   PPQ 480
tick          0       480          1680    2400
1/8           [••]  | [•••][••]  | [•••]  ║
source = exact SDK notation bytes
finalBarTicks / final_bar_ticks = 0 | 240 × k
rightBarline / right_barline = regular | light-light | light-heavy (default)
result = ByteSequence
SDK.INVALID_ARGUMENT = invalid length, barline, overlapping pickup, note or tuplet beyond end
SDK.UNSUPPORTED_FORMAT = noncanonical score
node examples/sdk/notation-melody/ending.mjs
python examples/sdk/notation-melody/ending.py
~~~

<a id="beams-by-beat"></a>
## 拍ごとの連桁

3/4と4/4では四分音符、6/8・9/8・12/8では付点四分音符を1拍として、8分音符と16分音符をまとめます。休符と声部の境界で連桁を切り、和音は一つの位置として扱います。分割したい位置の先頭の記譜イベントIDを重複なく指定します。空のリストで自動生成に戻せます。Coreの演奏ノートは変わりません。

[`stageNotationBeams`](../../../../examples/sdk/notation-melody/beams.mjs) · [`stage_notation_beams`](../../../../examples/sdk/notation-melody/beams.py)

~~~javascript
const split = stageNotationBeams(source, ["event:n2:0"]).copyBytes();
const auto = stageNotationBeams(split).copyBytes();
~~~

~~~python
split = stage_notation_beams(source, ["event:n2:0"]).copy_bytes()
auto = stage_notation_beams(split).copy_bytes()
~~~

~~~text
beams.ostf      0    120  240  360     480   840   (PPQ 480)
auto            [n0   n1   n2   n3]    [n4    n5]
event:n2:0      [n0   n1] [n2   n3]    [n4    n5]
beamLevel 2     [n0   n1] [n2   n3]          ←n5

source = exact SDK notation score bytes
breakBefore / break_before = 0..4096 distinct event IDs inside automatic groups
result = ByteSequence, OSTF 6.0.0, Notation 1.0.0
SDK.INVALID_ARGUMENT = unknown, duplicate or redundant break
SDK.UNSUPPORTED_FORMAT = noncanonical notation
node examples/sdk/notation-melody/beams.mjs
python examples/sdk/notation-melody/beams.py
~~~

<a id="transposing-instruments"></a>
## 移調楽器の記譜音と実音

パート全体に、記譜音から実音への音程を指定します。以前の設定は置き換わります。音名の移動数と半音数にオクターブ分は含めません。既存の調号とタイの継続音も更新します。調号がない場合は補いません。Coreの演奏ノートは変わりません。その後の音名編集では記譜上の音名と調号を指定します。すべて0にすると実音表記に戻ります。音名指定ではダブルシャープとダブルフラットも使えます。調号がシャープまたはフラット7個を超える場合や三重以上の変化記号が必要な場合は拒否します。

[`stageNotationTransposition`](../../../../examples/sdk/notation-melody/transpose.mjs) · [`stage_notation_transposition`](../../../../examples/sdk/notation-melody/transpose.py)

~~~javascript
const bb = stageNotationTransposition(source, -1, -2).copyBytes();
const concert = stageNotationTransposition(bb, 0, 0).copyBytes();
~~~

~~~python
bb = stage_notation_transposition(source, -1, -2).copy_bytes()
concert = stage_notation_transposition(bb, 0, 0).copy_bytes()
~~~

~~~text
transpose.ostf   0     480   960   1440   1920   2400   2880   3360
written          D4    F♯4   A4    B4    ⌒ B4     C5     A4     G4
sounding         C4    E4    G4    A4    ⌒ A4     B♭4    G4     F4
Core MIDI        60    64    67    69─────────    70     67     65

source = exact SDK notation score bytes (<= 1 MiB)
diatonic = -6..6    chromatic = -11..11    octaveChange / octave_change = -2..2 (0)
sounding MIDI = written MIDI + chromatic + 12 × octaveChange
abs(7 × chromatic - 12 × diatonic) <= 7
B♭ = (-1, -2, 0)   E♭ alto = (-5, -9, 0)   B♭ tenor = (-1, -2, -1)
-> ByteSequence
SDK.INVALID_ARGUMENT = unsupported interval, signature or spelling
SDK.UNSUPPORTED_FORMAT = nonmatching score
node examples/sdk/notation-melody/transpose.mjs
python examples/sdk/notation-melody/transpose.py
~~~

<a id="stage-existing-core-midi-event-values"></a>
## 既存のCore MIDIイベントの値のステージ

Pythonを使う `ostf_sdk.core.stage_core_midi_event_values` 保存されたコントローラーレーンを読んだ後。 SDK は候補を返す `ByteSequence` スタンドアローンコアのデータ 6.0.0. ホストはレビューされたスコアを供給します SHA-256、トラックおよびクリップ IDs, a half-open ソースティック範囲、選択したイベント IDs そして、古くから提案された価値観. Python 機能スナップショットは、読み取り操作から別々にこの編集をリストします。 `core-midi-value-staging`.

`changes` 地図の安定したでき事 IDs へ へ に へ ? `(before, after)` 整数タプル。 発信者は、ソースと候補のサイズを制限します。 `max_input_bytes` イベントクエリをバインドする `max_checks`. 操作は最も多くで受け入れます 1024 選択する IDs そして、 1024 1つのクリップで変更します。

| 保存コアイベントタイプ | フィールド変更 | Range |
|---|---|---|
| `controlChange` | `value` | 0–127 |
| `programChange` | `program` | 0–127 |
| `pitchBend` | `value14` | 0–16383, 中心 8192 |
| `channelPressure`, `polyPressure` | `value` | 0–127 |

数値トークンのみが置換されます。 イベントの位置、チャンネル、注文、コントローラ番号、ピッチ、ノートリンクはそのままにとどまります。 Bank Select は CC 値として変更できます。そのため、編集時に関連するプログラムの変更を見直します。 既存のイベントで動作する。 ルーティングやノートのアイデンティティの変更, イベントのインサートと削除, チャンネルモードの編集とパッケージの更新には、別の要件があります.

作家は、選択または範囲、無効な値、ステープルバイトまたは古い値を超えて編集を拒否し、依存関係を宣言する未読の拡張子を除外します。 ホストは、候補を保存する前に、同じプロジェクトリビジョンを検証します。 詳細はこちら [ヘッドレスワークフローと実行可能な例](HEADLESS_DAW.ja.md).

<a id="plan-a-playback-frame-block"></a>
## 再生フレームブロックを計画する

Pythonを使う `ostf_sdk.core.plan_transport_block` 注文した再生スパンを計算するには、次のブロックを埋めます。 各スパンは開始フレームおよびフレームの計算の組です。 `TransportBlock` サイレントフレームカウント、次のフレーム、次の再生フラグも付与します。 スパンとサイレンは、リクエストされたブロックを埋めます。

フレームは、任意のスコアの繰り返しとジャンプが拡大した後、ホストの再生クロックを使用します。 求めるためには、新しい位置を供給して下さい。 再生停止すると、ブロック全体がサイレントであり、カーソルは供給された位置にとどまります。 再生カーソルはプロジェクト終了時に止まり、残りの出力はサイレントです。 エンドがブロック境界で一致したときに、ハーフオープンループは、その端に到達したときにラップします。 ループ終了時またはループ終了後の起動位置は、プロジェクト終了まで再生します。

方法は1から4096までの安全な非負の整数フレームそして必須のスパンの帽子を受け入れます。 変形した間隔か入力は上がります `SDK.INVALID_ARGUMENT`. スパンキャップを抜く `SDK.RESOURCE_LIMIT` 部分的なブロックを返す前に。 オーディオI/O、機器ノートのライフサイクルとDSP状態の復元は、ホストに属しています。

[日本語のデザインと再生](TRANSPORT.ja.md) · [実行可能な Python フィクスチャー](../../../../examples/sdk/check_transport_block.py)

<a id="read-the-core-tempo-and-meter-map"></a>
## コアテンポとメーターマップを読みます

Python `ostf_sdk.core.read_core_tempo_meter_map(source, max_input_bytes, max_points)` immutable を返す `CoreTempoMeterMap` スタンドアローンコア 5.4.0 または 6.0.0 バイトから。 注文したマップは Source Tick 0 から始まります。 各ポイントは記録されたティックで有効です。 2つのマップで時間を変更することは独立しています。

- `CoreTempoPoint` クォーターノートBPMを正確に削減します。 numerator と denominator は小数の整数文字列なので、保存された decimal はバイナリフローティングポイントの近似になりません。
- `CoreMeterPoint` numerator、denominator、オプションのビートグループを公開します。 グループは、デノミネーター単位で測定され、数字に合計されます。 メーターの変更とグループが保存されたノートタイムスタンプをシフトしません。
- 地図はPPQおよび許可された任意持続期間およびバー番号の起源を含んでいます。 利用条件 `read_core_source_frame_positions` そして、 `read_core_source_tick_positions` 同じ書かれたテンポ時計の正確な変換のために。

ポイントの制限は、マップを一緒にカバーします。 API は、誤字または重複入力の結果を返す前に診断を返します。 パッケージ化されたスコアのために、OSTFPを点検し、元のスコアのバイトを渡して下さい。 詳細はこちら [テンポとメーターマップガイド](TEMPO_METER_MAP.ja.md) そして、The [実行可能な備品](../../../../examples/sdk/check_core_tempo_meter_map.py).

<a id="stage-direct-core-note-edits"></a>
## 段階の直接中心のノートの編集

Python `ostf_sdk.core.stage_core_note_edits` 選択したノートのマッピングを取る IDs いずれかの交換 half-open 源のティック ゲート `(start, end)` あるいは `None` 削除のため. 呼び出し側は、レビューされたコアを渡します SHA-256、トラックおよびクリップ IDs, 認定ノート選択, バイトの制限とチェック予算. 最重要情報 64 ノートは選択できます. 結果は非適用です `ByteSequence` スタンドアローンコア6.0.0の候補。

新しいゲートは元のクリップおよび保存されたタイムラインの持続期間に合う必要があります。 編集は、他のノートデータとその許可された注文を保存します。 no-op は元のバイトを返します。 ホストはコミットとUndoを所有しています。 変更された消化器は増加します `SDK.STALE_ARTIFACT`, 有能な選択ノートの上昇 `SDK.UNRESOLVED_RESOURCE`、およびサポートされていないスコアの依存関係の上昇 `SDK.UNSUPPORTED_FORMAT`. 歌詞、MIDIイベントレーン、スケール、テイクグループ、記法およびパフォーマンスプランは、編集前に独自の依存チェックが必要です。

[ヘッドレスワークフロー](HEADLESS_DAW.ja.md#direct-note-edits) · [実行可能なテスト](../../../../examples/sdk/tools-editing/check_direct_note_edits.py)

<a id="piano-roll-tools"></a>

<a id="piano-roll-tools--python-cli-preview"></a>
## ピアノロールツール・Python CLIプレビュー

スコアワークスペースの露出 `tool-describe` そして、 `tool-request` 交渉された読み込みと不変なリクエストのスナップショット。 コンセプト `preview` そして、 `apply` リビジョン-boundの提案を受け付けます。 `place-notes`, `edit-note-gates` そして、 `edit-midi-event-values`. [運営契約と参考ツール](../examples/sdk/tools-editing/README.md#piano-roll-tools)

<a id="managed-project-sync"></a>
### マネージド・プロジェクト・シンク

Python開発プレビュー [ostf_sdk.project_sync](python/README.md#managed-project-sync-preview) スコープされた背景のリフレッシュと1つのメモリ内Undo/RedoレベルのためのProjectSession、ProjectViewおよびサブスクリプションを公開します。 [インストールされたホストとJSの再生](../examples/sdk/tools-editing/README.md#managed-project-sync). 持続性および独立した DAWs 別のまま。

<a id="stored-project-sync"></a>
### ストアド・プロジェクト・シンク

Python開発プレビュー [StoredProjectSession](python/README.md#stored-project-sync-preview) 条件付き SQLite は、ProjectSession にリロードを保存し、確認したリロードを追加します。 [2つの接続と失われた応答](../examples/sdk/tools-editing/README.md#stored-project-sync). 自動マージ、未保存の編集または独立したDAW検証のプロセスクラッシュの回復はありません。
