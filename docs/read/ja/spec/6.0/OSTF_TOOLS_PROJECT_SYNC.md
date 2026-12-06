<a id="ostf-tools-project-synchronization"></a>
# OSTF Toolsのプロジェクト同期

[![English](../../../../images/nav/lang-en.svg)](../../../en/spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md) [![日本語](../../../../images/nav/lang-ja.svg)](OSTF_TOOLS_PROJECT_SYNC.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md)

**開発仕様。** Project Syncのrevision 1は、[Editing Profile](OSTF_TOOLS_EDITING_PROFILE.md)と併用できる任意の実行時機能です。同期を提供すると宣言するにはホストとToolの両方が対応している必要があります。契約は搬送方法から独立しています。以下の任意のVST3接続では専用インターフェースを使います。Core、OSTFP、Plugin Contextのファイル形式は変わりません。

<a id="update-every-open-tool"></a>
## 開いているToolをすべて更新する

現在のプロジェクト状態はDAWが管理します。編集をプロジェクトに確定したら、同じプロジェクトを購読中のすべてのToolに新しい改訂を知らせます。編集元のToolも、変更箇所が表示・選択範囲外のToolも対象です。DAWは編集全体の確定後に通知します。メモリ上で確定した編集も、その時点で通知できます。

Toolは読み取りを許可されたプロジェクトビュー全体を自動で読み直します。例えば、ベロシティ編集Toolの画面が選択ノートだけを表示していても、内部で使う和声データは更新します。通知だけで表示範囲、選択、編集権限は変わりません。読み取り範囲が狭いToolも通知を受け、許可された範囲を取得します。通知によって読み取り・編集の権限が増えることはありません。

```mermaid
flowchart LR
  a["Tool A · edit harmony"] --> commit["DAW · commit project revision 42"]
  commit --> an["Tool A · refresh its view"]
  commit --> bn["Tool B · refresh authorized background data"]
  bn --> view["Tool B · keep selected notes on screen"]
```

<a id="runtime-messages"></a>
## 実行時のメッセージ

ホストはToolのインスタンス、開いているプロジェクトのインスタンス、読み取り権限の組に対し、不透明な購読IDを割り当てます。プロジェクトを開き直す場合や読み取り権限が変わる場合は、新しく購読します。曲IDやファイル名を開いているインスタンスの識別子の代わりに使えません。同期用の改訂はホストが割り当てる正の安全整数で、UndoやRedoを含む確定のたびに1つ進みます。データが以前の状態に戻っても改訂は戻りません。値の範囲を使い切る前に、ホストは元の改訂系列を閉じ、新しいプロジェクトインスタンスIDと購読を設定します。これはプロトコル改訂と別で、Coreファイルへの保存は不要です。

| Exchange | 必要なデータと動作 |
|---|---|
| Subscribe | 購読登録、権限の設定、初回スナップショットの取得を一括で行い、同時に確定した変更を取りこぼさないようにします。 |
| プロジェクト更新 | 購読IDと新しいプロジェクト改訂を送ります。通知は以前のビューが古いことを示します。変更データや対象オブジェクトのIDは含めません。 |
| 最新スナップショットの読み取り | Toolは購読IDと、把握している最低限の改訂番号を渡します。ホストはその改訂以上の整合した読み取り許可範囲の全体を返します。返せない場合は、再取得が必要か、購読が終了したかを伝えます。 |
| Close | Toolまたはプロジェクトを閉じた場合や、読み取り権限が変わった場合に購読を無効化します。遅れて届いたメッセージは破棄し、再接続時は新しい購読でスナップショットを取得します。 |

次の通知が示すのは確定した改訂です。データは別途読み取ります。搬送経路ではビューと購読・改訂の対応を保持します。大きなビューを分割して読む場合は、固定した1つのスナップショットから取得します。プロジェクト全体を既存の提案バッファーに収める必要はありません。

```json
{"subscriptionId":"sub.velocity","projectRevision":42}
```

<a id="ordering-and-pending-proposals"></a>
## 通知の順序と保留中の提案

1. ホストは途中の通知を最新の改訂にまとめられますが、Toolがバックグラウンドにいても最新の改訂を届けます。Toolは新しい通知を受けたらキャッシュを古い状態として扱い、画面が選ばれるのを待たずに更新します。重複や古い通知は無視します。途中の改訂が飛んでも、完全なスナップショットを取り直せば同期できます。接続が切れた間は、ビューを更新するまでプロジェクトに依存する処理を止めます。
2. 通知された最新の改訂以上で、完全な読み取り許可範囲のスナップショットを受け取ってから、共有ビューを一括で入れ替えます。古い改訂や別の購読に属するスナップショットは破棄します。選択を維持するときは安定IDで対象を解決し、削除済みの対象は選択から外すか、存在しないことを表示します。Tool固有の操作設定や未確定の下書きは保持できます。
3. 自分の選択範囲が変更されていなくても、以前の改訂を基にした保留中の提案は失効します。ホストは確定時にプロジェクトのインスタンスと改訂を照合します。Toolは更新済みのビューから、既存の確定ルールに従って提案を作り直せます。読み直しただけで保留中の提案が適用されることはありません。
4. Tool、DAW本体、その他の経路から確定された編集を、表示中のトラックにかかわらず通知します。UndoやRedoにも新しい改訂を割り当て、同じ経路で通知します。プレビュー、辞退、拒否、変更なしの操作や保存では、改訂を進めず通知も送りません。通知は編集ロックを解除した後、オーディオコールバックの外にあるホストの制御経路で順番に処理します。

<a id="using-the-sdk-in-the-tool"></a>
### Tool側でSDKを使う

許可された初回スナップショットからProjectSyncClientを作ります。制御経路で通知を渡し、取得待ちになったら指定された購読と最低改訂をホストに渡して読み取ります。取得した応答はクライアントに戻します。さらに新しい通知が届くと取得に必要な改訂が更新されます。古いビューと切断後のビューは現在データとして取り出せません。画面に直前の表示を残すことはできますが、最新のプロジェクトデータとして処理してはいけません。

通知が重複しても新しい読み取りは発生しません。遅れて届いた応答を採用できるのは、現在の購読に属し、最後に把握した改訂以上の場合だけです。再接続時は新しい購読と初回スナップショットを使ってクライアントを作り直します。I/Oの実行、タイムアウト、編集確定時の最終照合はホスト側が扱います。

TypeScriptとPythonのホストは、直列化された制御経路で有効な購読を置き換えられます。ホストはスナップショットを発行する前に新しい読み取り範囲を検証します。置き換えに成功すると旧購読を終了し、プロジェクト改訂は維持します。Toolは返されたスナップショットから新しいクライアントを作ります。 [読み取りと編集の権限を置き換える図と例](../../../../../examples/sdk/daw-extensions/README.md#replace-the-read-and-edit-grant)

<a id="vst3-binding"></a>

## VST3の接続仕様

実験的な[C++宣言](../../../../../sdk/cpp/include/ostf/tools_project_sync_vst3_draft.hpp)では、読み込み済みのToolコンポーネントが1つの任意インターフェースを公開します。ホストは編集機能とは別にこのインターフェースを発見し、1つの購読に結び付く読み取り専用ソースを渡します。購読が終了または失効すると、そのソースは無効になります。ホストが新しいソースを接続すると、Toolはソースを置き換えて以前のスナップショットをすべて破棄します。nullのソースを渡すと接続を解除します。

接続と変更通知はホストの制御経路で行います。Toolは受け取った最新改訂を控え、通知の呼び出しが戻った後に取得を予約します。画面が選ばれるのを待つ必要はありません。接続時は改訂1以上の初回取得を予約します。取得に成功すると、読み取り元は同じ改訂から複数回読み出せる、不変なUTF-8 JSONビューの参照を渡します。購読が変わったら以前のビューは破棄します。ビューの形は読み取り権限で決まり、スコア全体の読み取りが許可された場合は、確定したCore JSONの原本バイト列を返します。

接続が成功した場合はnullでない読み取り元の参照を保持します。解除時に参照を解放し、プロジェクトを閉じる場合も解除できます。取得成功時は所有権付きのビュー参照を1つ返し、再試行または失敗時はnullを返します。失効した読み取り元への取得はホストが拒否します。ビューは正の安全整数の改訂と安全整数のバイト数を返します。要求範囲をすべてコピーするか、書き込まずに失敗します。呼び出し側は長さを検査し、上限超過や不完全なビューを拒否します。ホストは待機中の通知を現在の接続と対応付け、以前の接続の通知はToolを呼ぶ前に破棄します。接続状態の変更、通知、取得は順に処理し、オーディオコールバックで呼び出さず、例外をABI境界の外に出しません。ホストはコンポーネントを解放する前に接続を解除します。

<a id="implementation-and-conformance"></a>
## 実装と適合性

同じプロジェクトで2つのToolを開き、別のプロジェクトでもう1つのToolを開きます。片方で和声、もう片方でノートを表示してスケールの編集を確定します。ノート側のToolが選択を維持しながら、更新された和声を背景データから読めることを確認します。Undo、古い提案の保留、通知の集約や遅延、再接続、制限された読み取り権限も試します。別プロジェクトには通知が届かず、権限を越えたデータを取得できないことも確認します。

TypeScriptとPythonのSDKは、プロセス内のProject Syncホストを提供します。DAWは読み取り権限ごとの不変ビューを用意し、制御経路で各呼び出しを順番に処理して通知を取得します。購読側が把握する改訂を進めるまで、通知は取得できます。実際の確定と通知取得の実行はDAWが管理します。両SDKの参照例では同じスケール編集とUndoを使います。Windowsでは匿名の実VST3を2インスタンス開き、通知後に両方が編集済みとUndo後のビューを取得できることを確認しました。ABIは試作段階です。独立DAWでの相互運用は未検証です。

<a id="read-views-from-a-saved-edit-and-undo"></a>
### 保存した編集とUndoのビューを読む

[ネイティブのビルド手順](../../examples/sdk/tools-editing/README.md#verify-the-native-project-sync-binding)に従い、Windowsの同期試験、提案ローダー、試験用VST3をビルドします。TypeScript SDKをビルドしたら、次のコマンドを実行します。

```powershell
node examples/sdk/tools-editing/project-sync-saved.mjs artifacts/tools-vst3-profile/project-sync-abi.exe artifacts/tools-vst3-profile/probe.exe artifacts/tools-vst3-profile/editing-profile.vst3
```

参照ホストはCoreから選択範囲の和声を読み、共通の提案インターフェースで試験用VST3にOSTFのスケール追加を依頼します。提案を適用してCoreスコアをSQLiteに保存します。別の接続でその保存時点を開き、一方のToolの取得範囲を選択ノートに絞り、Undoで元のバイト列を復元して保存します。同じVST3モジュールの2インスタンスが、草案段階のProject Sync接続を通じて、それぞれのビューを受け取ります。提案ローダーと同期試験には別々のインスタンスを使います。

`--ostfp` を付けると、[2系統のセンドを使うプロジェクト](../../../../../examples/sdk/mixer-sends/two-sends.ostfp)で同じ試験を実行できます。SDKはManifestとProduction SessionにあるスコアのSHA-256を更新し、その後でManifestにあるProduction SessionのSHA-256を更新します。録音のバイト列、素材の紐付け、オーディオリージョン、ミキサーの設定は保持されます。UndoはOSTFPのZIP全体をバイト単位で復元します。VST3インスタンスには、許可されたスコアのビューだけが届きます。

Pythonの参照ホストも実行するには、`--ostfp` の後ろにPythonの実行コマンドを指定します。

```powershell
node examples/sdk/tools-editing/project-sync-saved.mjs artifacts/tools-vst3-profile/project-sync-abi.exe artifacts/tools-vst3-profile/probe.exe artifacts/tools-vst3-profile/editing-profile.vst3 --ostfp python
```

Pythonホストは同じVST3モジュールに提案を求め、別のSQLiteデータベースを開きます。検証ツールは両ホストの要求、提案のバイト列、保存したZIP内の各ファイルの正確なバイト列を比較します。UndoではPythonとJavaScriptのホストがそれぞれ自分のデータベースで元のZIPを復元します。ネイティブのProject Sync試験は、JavaScriptホストが読み直したビューを使います。

OSTFPでの試験では、別のSQLite書き込みも再現します。別の書き込みのあとに保存を試みると失敗し、元のホストが保持するファイルと最後に保存した改訂は変わりません。保存を繰り返しても通知は出ません。メモリ内のUndoは通常どおり改訂を一度進めます。そのUndoを古い保存改訂で書き込もうとしても、別プロセスが保存したパッケージは維持されます。

```mermaid
sequenceDiagram
    participant Host as SDK reference host
    participant P as VST3 proposal instance
    participant Store as SQLite
    participant A as Tool A
    participant B as Tool B
    Host->>P: Request edit for the selected harmony
    P-->>Host: Scale addition proposal
    Host->>Store: Save and reload Core with the added scale
    Host-->>A: Notify revision 2, then narrow to the selected note
    Host-->>B: Notify revision 2, read the saved harmony
    Host->>Store: Undo, save and reload the original Core
    Host-->>A: Revision 3, read the same selected note
    Host-->>B: Revision 3, read the restored harmony
```

<a id="reload-an-ostfp-and-carry-its-storage-revision-forward"></a>
### OSTFPを読み直して保存改訂を引き継ぐ

同じ `--ostfp` の試験で、別のSQLite接続が保存した曲名の変更を読み直します。セッション管理側は、SDKが再読込を受理した後にだけ、その読み取りで得た保存改訂を採用します。バイト列が同じで保存改訂だけが新しい場合も、その改訂を採用し、プロジェクトの更新通知は送りません。再読込後に別の書き込みが確定すると、次の保存で競合を検出し、手元の編集と新しいOSTFPの両方を保持します。

```mermaid
sequenceDiagram
    participant Manager as Session manager
    participant Store as SQLite
    participant Writer as Other writer
    Manager->>Store: Read OSTFP bytes and storage revision
    Note over Manager: If view projection fails, keep the current view and save baseline
    Note over Manager: On successful retry, adopt the revision read with the package
    Writer->>Store: Commit a newer revision
    Manager->>Store: Save using the revision accepted at reload
    Store-->>Manager: Conflict, keep the newer OSTFP
    Note over Manager: Keep the unsaved local edit
```

`--ostfp` の実行にPythonの実行ファイルを追加すると、Python SDKでも再読込と書き込み競合の手順を繰り返せます。参照試験では、途中の外部保存、管理側の保存、手元で未保存の編集、最後の外部保存の4つのスナップショットについて、ZIP内の全メンバーを比較します。

両方の例で最初の再読込時にビューの生成を失敗させます。現在のプロジェクト改訂、購読中のビュー、条件付き保存に使うトークンはそのままです。外部のパッケージもSQLiteに残ります。次の保存では、再試行して読み直しに成功したときに採用した保存改訂を使います。

JavaScriptとPythonの試験では、保存済みのパッケージ、手元の未保存版、競合相手が保存したパッケージの全ZIPメンバーを照合します。

再読込時にビューを生成できなければ、再試行が成功するまで既存のプロジェクト改訂と保存条件を維持します。

<a id="recover-a-save-response-after-reload"></a>
### 再読込後に保存の応答を取り戻す

JavaScriptとPythonの例では、再読込後の最初の保存をSQLiteが確定し、直接の応答は破棄されます。セッション管理側が保存結果を確認する前に、別の接続が異なる曲名を保存します。管理側は自分の操作ID、期待していた保存改訂、書き込んだ正確なバイト列で結果を照会します。保存結果にはその操作が確定した改訂が記録されています。現在の保存改訂と新しい曲名はSQLiteに残り、明示的に再読込すると購読側にも新しい曲名が表示されます。

```mermaid
sequenceDiagram
    participant Manager as Session manager
    participant Save as SQLite write connection
    participant Other as Other SQLite connection
    Manager->>Save: Save the OSTFP against the revision read at reload
    Note over Save: Commit the package and receipt together
    Save--xManager: Save response lost
    Other->>Save: Save a different title at a newer revision
    Manager->>Other: Look up operation ID, prior revision and written bytes
    Other-->>Manager: Return the original operation's revision
    Manager->>Save: Read the latest package for explicit reload
    Save-->>Manager: Return the newer package and revision
```

参照試験は、要求がSQLiteに届かなかった場合も検証します。別の書き込み側が同じZIPを異なる操作IDで確定します。最初の操作を照会しても保存結果はなく、古い保存改訂を条件に再送すると競合になります。セッションは手元の保留中の編集を保持し、どちらの操作でも同期通知を送りません。Undoで元のバイト列を新しいプロジェクト改訂として復元します。既存の再読込条件として、セッションは引き続き自身の保存改訂を基準にしている必要があります。

```mermaid
sequenceDiagram
    participant Manager as Session manager
    participant Store as SQLite
    participant Other as Other writer
    Manager-xStore: Save operation A never arrives
    Other->>Store: Save identical OSTFP as operation B
    Manager->>Store: Read the receipt for operation A
    Store-->>Manager: No receipt for A
    Manager->>Store: Replay operation A with the old storage revision
    Store-->>Manager: Conflict
    Note over Manager: Keep the working version pending
```

<a id="recover-after-the-ostfp-manager-stops"></a>
### OSTFPの管理プロセスが停止した後に復旧する

独立プロセスを使う例では、セッション管理側が操作ID、期待する保存改訂、SHA-256、バイト長をSQLiteに記録します。その後、条件付き保存の前か、SQLiteが確定してからセッションが結果を受け取るまでの間に終了します。新しい管理プロセスは、元の操作の保存結果と現在のパッケージを別々に読みます。元の保存結果があっても、その後の書き込みで現在のZIPは変わり得ます。別の書き込みが同じZIPを保存しても、元の操作の保存結果がなければその操作は未確認のままです。どちらの場合も、開き直したパッケージに紐付いたWAVは保持されます。

```mermaid
sequenceDiagram
    participant First as First manager
    participant Store as SQLite
    participant New as Restarted manager
    First->>Store: Record operation ID, expected revision and ZIP identity
    opt Save reaches SQLite before the process exits
        First->>Store: Commit OSTFP and receipt together
    end
    New->>Store: Look up the original operation in the journal and receipts
    Store-->>New: Original save revision or unconfirmed
    New->>Store: Read the current OSTFP
    Note over New: Open the current title and check the bound WAV
```

`--python` を指定すると、JavaScriptとPythonのそれぞれが保存中に停止する書き込み側になります。8つのケースすべてで、両言語の独立した読み取り側が、元の保存結果、現在の保存改訂と曲名、現在のZIPと紐付くWAVの識別情報について同じ結果を返します。

[保存復旧の例を実行する](../../../../../examples/sdk/daw-extensions/README.md#recover-a-save-after-the-manager-stops)

`--python` を付けると、JavaScriptとPythonがそれぞれ保存する側になって停止します。別の管理役が保存する前後で、両言語の独立プロセスが復旧結果を照合します。

<a id="retry-with-the-retained-ostfp"></a>
### 保持したOSTFPで保存を再試行する

保存候補の正確なZIPを別途保持している場合は、そのダイジェストとバイト長を事前記録と照合して、元の操作を明示的に再試行できます。元の操作IDと期待していた保存改訂を渡します。候補がないか識別情報が記録と異なる場合は、書き込みを要求する前に停止します。独立したJavaScript・Pythonプロセスで5種類の結果が一致し、現在のZIPと紐付くWAVを照合します。

```mermaid
sequenceDiagram
    participant Manager as Restarted manager
    participant Store as SQLite
    Note over Manager: Verify the retained ZIP against the journal
    alt Proposal missing or identity differs
        Note over Manager: Stop before requesting a write
    else Proposal matches
        Manager->>Store: Replay the original operation and expected storage revision
        alt Prior Save has a receipt
            Store-->>Manager: Original receipt, keep the current ZIP
        else Prior revision is still current
            Store-->>Manager: New receipt, commit the retained ZIP once
        else A different Save advanced the revision
            Store-->>Manager: Conflict, keep the newer ZIP
        end
    end
```

参照試験では、異なるIDと個別の事前記録を持つ2つの保留操作も検証します。両方の操作は同じ基準改訂とバイト単位で同じZIPを使います。両方の再試行順を試し、先に確定した操作には保存結果を返し、もう一方は競合になります。確定した操作を再送すると同じ保存結果が返り、保存改訂は進みません。

同じZIPを保持した2つの未確認操作を再試行すると、先に確定した操作だけに保存記録が付き、もう一方は競合になります。

別の操作が同じOSTFPを保存しても、元の保存結果は未確認のままです。Undoは新しいプロジェクト改訂を発行するため、現行SDKの再読込条件は引き続き適用されます。

<a id="discard-local-edits-and-reload-the-stored-ostfp"></a>
### 手元の編集を破棄して保存済みOSTFPを読み直す

セッション管理側は、作業中のプロジェクト改訂を確認し、その手元の編集履歴を破棄することを明示的に確定します。その改訂と、接続先のストレージから読み取って検証したOSTFPを `discardAndReloadSaved` または `discard_and_reload_saved` に渡します。置き換えに成功すると、既存の購読に新しいビューを公開し、従来のUndo・Redo履歴を消去し、同じ読み取りで得た保存トークンを引き継ぎます。古いプロジェクト改訂を渡した場合やビューの生成に失敗した場合は、セッションを維持します。次回の保存では引き継いだトークンを使います。

```mermaid
sequenceDiagram
    participant Admin as Session manager
    participant Store as SQLite
    participant Session as OSTF SDK session
    participant Clients as Subscribed tools
    Admin->>Store: Read and verify the externally saved OSTFP
    Admin->>Admin: Confirm discarding the reviewed local revision
    Admin->>Session: Discard and reload with that project revision and the stored bytes
    Session-->>Clients: New saved revision after successful replacement
    Admin->>Store: Save a later edit against the token from the accepted read
```

`--ostfp` の例は、両SDKで、古い改訂を使った確認、ビュー生成の失敗、作業中のバイト列が保存済みパッケージと同じ場合の置き換え、履歴の消去、次の条件付き保存を検証します。

Windowsのネイティブプローブは、確定した再読込の前後に取得した曲名と選択ノートのスナップショットを使います。2つの試験用Toolは古い改訂の応答を拒否し、それぞれの既存の読み取り範囲で新しい改訂を要求します。曲名は変わりますが、選択ノートのバイト列は同じです。繰り返し読み取るとキャッシュ済みのビューを使います。

再読込後の改訂で、参照ホストは同じToolインスタンスのノート権限をセクション権限に置き換えます。旧接続で待機していた通知を破棄し、古い読み取り元は新たな取得を拒否します。SDKクライアントも、失効した購読から遅れて届いたスナップショットを拒否します。セクション権限で読み取りはできますが、曲名は変更できません。

次に曲名を編集すると、それまでの曲名購読と、置き換え後のセクション購読の両方に1つの改訂を通知します。2つのToolはそれぞれ1回取得します。その後の条件付き保存ではプロジェクト改訂は進まず、新たな同期通知もありません。保存したOSTFPを開き直すと、編集後と同じ曲名とセクションのビューを得られます。

続いてセクションToolの接続を解除し、新しいセッションで保存済みOSTFPを開き直して接続します。新規購読は改訂1から始まります。ホストは旧接続で待機していた改訂9の通知を破棄します。古い読み取り元は取得を拒否し、曲名Toolは自身の接続を維持します。

```mermaid
sequenceDiagram
    participant Host as Windows reference host
    participant Title as Title Tool
    participant Notes as Note Tool
    Host-->>Title: Confirmed reload revision
    Host-->>Notes: Confirmed reload revision
    Note over Title,Notes: Earlier revision replies are rejected
    Title->>Host: Read the title at the new revision
    Notes->>Host: Read the selected notes at the new revision
    Host-->>Title: Restored title
    Host-->>Notes: Same notes, new revision
    Host-->>Notes: Replace the note grant with a section grant
    Note over Host,Notes: Drop the notice queued on the revoked attachment
    Host-->>Title: Send one new revision for the next edit
    Host-->>Notes: Send the next revision to the section grant
    Note over Host,Notes: Save persists that revision without a new notice
    Host-->>Notes: Reopen the saved OSTFP and attach a new subscription at revision 1
    Note over Host,Notes: Discard the old session's queued revision-9 notice
```

別プロセスのNode.js IPC例では、エディターとエフェクトが個別に購読します。再読込が確定すると両方が更新され、旧プロジェクト改訂の待機中ビューは破棄されます。新しい管理プロセスが、その後の編集で保存したパッケージを開き直し、新規購読を発行します。

```mermaid
sequenceDiagram
    participant Editor as Editor process
    participant Manager as Session manager
    participant Effect as Effect process
    participant Reopened as New manager process
    participant Python as Python manager process
    participant Competing as Competing JavaScript manager
    Editor->>Manager: Submit a title edit
    Note over Manager: Save conflicts, then manager confirms discard and reload
    Manager-->>Editor: New revision on the existing title subscription
    Manager-->>Effect: New revision on the existing timing subscription
    Note over Editor,Effect: Drop queued views from the previous revision
    Manager->>Reopened: Next edit saved, then new manager opens the same archive
    Note over Reopened: Issue fresh subscriptions at session revision 1
    opt Optional Python manager
        Reopened-->>Python: Same saved SQLite checkpoint
        Note over Python: Check the ZIP, WAV and original Save receipt
        Competing-->>Python: Save a newer revision to the shared SQLite file
        Note over Python: Stale Save fails, manager confirms discard and reload
        Note over Python: Save a new title against the reloaded revision
        Python-->>Reopened: A fresh JavaScript manager opens the Python save
        Note over Reopened: Check the new ZIP, unchanged WAV and receipts
    end
```

[独立プロセスで参加する例を実行する](../../../../../examples/sdk/daw-extensions/README.md#recover-an-ostfp-with-independent-participants)

プロセス間通信の実行例では、別プロセスのエディターとエフェクトが再読込後も購読を継続し、古い応答を拒否します。次の保存後は、新しい管理プロセスでパッケージを同じバイト列のまま開きます。

Windows VST3の参照試験では、再読込後に一方のToolの閲覧範囲を選択ノートからセクション情報に切り替えます。以前の接続から遅れて届いた通知は破棄し、曲名を読むToolは元の購読を継続します。保存だけでは追加取得は起きません。

保存済みのOSTFPを開き直すと、新しい購読は改訂1から始まります。Windowsホストは旧セッションの保留通知を破棄し、曲名を読むToolは独立した元の接続を維持します。

<a id="route-native-notices-by-attachment"></a>
### ネイティブ通知を接続ごとに振り分ける

C++の参照ホストはToolごとに1つの通知ルーターを持ちます。通知をキューに入れる際、改訂に現在の接続トークンを付けます。配信時までトークンが一致している場合だけToolを呼び出します。別のTool、失効済みの接続、未接続時のトークンが付いた通知は破棄されます。接続変更が拒否されると既存トークンは維持されます。ホストが読み取り元の権限を管理し、制御経路で処理を直列化し、Toolの解放前に接続を解除します。

```mermaid
sequenceDiagram
    participant Queue as Host control queue
    participant A as Tool A router
    participant B as Tool B router
    Queue->>A: Deliver a notice stamped before A changed grants
    A-->>Queue: Drop the old stamp
    Queue->>A: Deliver a notice stamped for B
    A-->>Queue: Drop the other Tool's stamp
    Queue->>B: Deliver B's notice on its unchanged grant
    B-->>Queue: Forward to Tool B
```

音声付きOSTFPの試験では、別のOSTFPセッションに3つ目のVST3 Toolを接続します。両セッションが改訂3に達し、ホストは有効な通知と、遅延・重複・別セッションの通知を混ぜて送ります。表示範囲のバイト列が同じ場合も、有効な各Toolは自分の改訂3を一度だけ取得します。その後に改訂2の通知が遅れても再取得は起きません。元の接続の曲名Toolは現在のビューを維持します。

```mermaid
sequenceDiagram
    participant Queue as Mixed control queue
    participant A as Reopened OSTFP Tool
    participant B as Unrelated OSTFP Tool
    Queue-->>A: Revision 3, then delayed revision 2
    Queue-->>B: Revision 3, then duplicate revision 3
    Note over Queue,B: Drop foreign and retired stamps
    A->>Queue: Capture own revision 3 once
    B->>Queue: Capture own revision 3 once
```

セクションToolが改訂3を要求した時点で、その読み取り元を改訂2に留める試験も行います。早すぎる読み取りではビューを返さず、別プロジェクトの更新は続きます。遅れて届いた改訂2の通知で、待機中の最低改訂3は変わりません。読み取り元が改訂3に達すると、改訂3の通知を受け直さなくても次の読み取りが成功します。

次の読み取りは、同じ読み取り元の改訂4を待ちます。待機中にホストがToolの接続を解除し、改訂1から始まる曲名の購読を開きます。ネイティブホストは古い通知を破棄し、失効した読み取り元は改訂4に達しても新しい取得を拒否します。JavaScriptの参照クライアントは、新しい購読で編集を待つ間に届いた旧購読のスナップショットを拒否します。

プローブは、置き換え後の接続でJavaScriptの管理プロセスが最初に行った編集も読み取ります。旧セッションから改訂4の通知が再度遅れて届いても、新しい改訂2のビューの取得は一度きりです。他の2つのToolは再取得しません。

```mermaid
sequenceDiagram
    participant Tool
    participant Host as Reference host
    Tool->>Host: Request section view at revision 4
    Host-->>Tool: Current source is behind
    Host-->>Tool: Detach and open a new title subscription
    Note over Host,Tool: Drop retired notices and replies
    Tool->>Host: Read new title at revision 1
    Host-->>Tool: First edit on the new subscription at revision 2
    Tool->>Host: Read revision 2 once
```

[C++参照ホストの補助コード](../../../../../sdk/cpp/tests/tools_project_sync_reference_host.hpp)

<a id="apply-an-edit-proposal-after-reconnecting"></a>
### 再接続後に編集提案を適用する

Windowsの実VST3フィクスチャーは、失効済み、読み取り専用、書き込み可能な各接続に同じスケール提案を返します。各要求のプロジェクト改訂は1で、和声の文脈も同じです。ホストは応答を要求時の購読に結び付けます。失効済みと読み取り専用の提案は、書き込みも改訂通知も行わずに拒否します。編集権限を追加すると新しい権限が発行されるため、保留中の読み取り専用の提案は引き続き拒否されます。ホストは書き込み可能な購読で取得した提案だけを適用します。

書き込み可能な提案を承認する前に、参照ホストが曲名を変更して改訂2を保存します。和声ビューと購読IDが一致していても、改訂1の提案は失効します。拒否は保存済みチェックポイントと通知状態を変えません。VST3へ現在のScoreを使って改めて要求すると同じ提案バイト列が返り、ホストは改訂2を基準に適用できます。

参照試験では採用済みの提案IDを現在の改訂でもう一度送ります。Undoの前後どちらでも拒否されます。Undoごとに新しいプロジェクト改訂が公開されます。1回目のUndoの保存では曲名だけを変更したチェックポイント、2回目では元のOSTFPをバイト単位で復元します。Pythonの実行ファイルを指定すると、両ホストが同じネイティブ応答を独立したSQLiteファイルで処理し、保存したZIPの全メンバーを比較します。

改訂5で復元した元のZIPは改訂1と同じバイト列です。それでも承認時には最新のプロジェクト改訂を使うため、保留中の改訂1の提案は使えません。Redoは改訂6と7を公開し、曲名と和声のビューを順に復元します。Redo後に保存した各ZIPのバイト列は、対応する以前のチェックポイントと一致します。

```mermaid
sequenceDiagram
    participant Tool as Windows VST3 Tool
    participant Host as Reference host
    participant Store as SQLite
    Host->>Tool: Request scale proposal under old subscription at revision 1
    Tool-->>Host: Return proposal bound to old subscription
    Host->>Tool: Reconnect with a read-only subscription
    Tool-->>Host: Return identical proposal bytes
    Note over Host: Reject proposals under the retired and read-only subscriptions
    Host->>Tool: Replace the grant and request a proposal under the writable subscription
    Tool-->>Host: Return proposal bound to the writable subscription
    Host->>Store: Change the title and save revision 2
    Note over Host: Reject the pending proposal from revision 1
    Host->>Tool: Request a new proposal from the revision 2 score
    Tool-->>Host: Return identical payload bytes for the fresh request
    Host->>Store: Apply and save the new scale with the edited title
    Note over Host: Reject repeated proposal application
    Host->>Store: Undo and save the exact title-only ZIP
    Host->>Store: Undo again and save the exact original ZIP
    Note over Host: Reject the never-applied revision 1 proposal at revision 5
    Host->>Store: Redo and save the exact title-only ZIP at revision 6
    Host->>Store: Redo and save the exact title and scale ZIP at revision 7
```

<a id="handle-a-competing-save-after-redo"></a>
### Redo後に競合した保存を処理する

改訂8でUndoして保存した後、Redoでスケールが作業中の改訂9に戻ります。別プロセスが同じSQLiteのキーに対し、保存改訂を照合して別の曲名を保存します。元のホストで保存と再試行を行うと、保存の競合が返ります。ホストは作業中のパッケージと購読中の2つのビューを改訂9に保ちます。最後に保存した作業改訂は8のままで、失敗した操作から通知は発生しません。先に保存されたパッケージは維持され、JavaScriptとPythonの試験でZIP内のファイルが一致しました。

ホストは未保存のままの再読込と、古い改訂8に対する破棄の承認を拒否します。改訂9の破棄を明示的に承認すると、保存済みパッケージをプロジェクトの改訂10として取り込みます。購読を維持し、以前のUndoとRedoの履歴を消去します。取り込んだ保存トークンに対して新しいVST3の提案を保存し、外部で変更された曲名とWAVが残ることを確認します。Undoして保存すると、外部のZIPがバイト単位で元に戻ります。

```mermaid
sequenceDiagram
    participant H as Original host
    participant S as SQLite
    participant W as Independent writer
    participant T as Both subscribed Tools
    H->>T: Redo publishes working revision 9
    W->>S: Conditionally save a different title
    H->>S: Save or retry with the old storage token
    S-->>H: Storage conflict
    Note over H,T: Keep working revision 9 and both current views
    H->>S: Read after explicit approval to discard revision 9
    S-->>H: Return the winning OSTFP and its storage token
    H->>T: Publish revision 10 on the existing subscriptions
    H->>T: Publish the fresh edit at revision 11
    H->>S: Save a fresh edit with the adopted storage token
```

Windowsの参照試験では、JavaScriptとPythonのホストが別々に記録したビューを、複数のVST3インスタンスが読みます。44段階すべてで改訂、通知、解析したJSONの値が一致しました。各インスタンスは接続時に1回、確定したRedo・再読込・編集・Undoごとに1回ビューを取得します。操作の失敗や保存では取得回数は増えません。

試験では改訂10の再読込通知を、改訂11のスケール編集が確定するまで待たせます。それぞれのToolは先に改訂11を受け取り、自分の改訂11のビューを一度だけ取得します。古い通知や最新の通知の再送が届いても、そのビューを維持します。

別の試験では、和声の読み取り元が改訂10の間に、曲名の読み取り元が改訂11に到達します。曲名のToolはすぐ更新します。和声のToolは改訂10の通知が再度届いても改訂11を待ち、読み取り元が追いついた時点で、追加の通知を待たずに改訂11を取得します。

読み取り待ちの和声の接続を解除する試験もあります。解除した読み取り元は必要な改訂に追いついても読み取りを拒否します。両SDKのホストは同じプロジェクト改訂11でセクションの購読を発行し、新しい接続用のビューを記録します。ホストは旧購読による読み取りを拒否し、クライアントは旧購読に対する待機中の通知と応答を無視します。ネイティブ側の振り分け処理は旧接続の改訂10と11の通知を破棄します。Undoでは新しいセクションと既存の曲名のビューが改訂12に更新されます。

復旧後のスケール編集に先立ち、改訂10で編集権限も検証します。VST3のスケール提案が待機中に、編集可能な和声の購読を読み取り専用のセクション購読に切り替えます。両ホストは旧購読からの提案と、読み取り専用の購読から送った編集の両方を拒否します。編集処理は呼ばれず、成果物は変わらず、通知も出ません。スケールを適用するには、ホストが編集権限のある購読で提案を取り直します。

Undoで改訂12に外部のパッケージを復元した後、参照ホストは編集可能な和声の購読を未定義の範囲へ切り替えようとします。両SDKは変更を拒否し、元の購読と編集処理を維持します。待機中の提案は元の権限で一度だけ適用でき、保存しても外部の曲名とWAVが残ります。その後のUndoは、以前に保存したパッケージをバイト単位で復元します。

Windowsの試験では、切り替えが拒否されても既存の接続を維持します。改訂13の編集と改訂14のUndoで、権限のある各ビューを一度ずつ取得します。切り替えの拒否と2回の保存では、取得回数は増えません。

別の試験では、待機中の改訂13の編集通知より先に、改訂14のUndo通知を届けます。各Toolは、ビューが改訂12とバイト単位で同じでも改訂14のビューを一度取得します。Undo通知の再送や遅れて届いた編集通知による追加の取得はありません。

Windowsの試験では、遅れて届いた改訂13のビューに続いて、復元後のデータを含む改訂13の応答も送ります。Toolは両方を拒否し、最低改訂14を維持します。正しい改訂14のビューが届くと受け入れます。

JavaScriptとPythonのクライアント試験では、曲名・和声・セクションの各クライアントが、別の購読の改訂14の応答も拒否します。読み取り待ちの間は最新のスナップショットを取得できません。現在の購読に対する改訂14の応答だけが、読み取りを完了させます。

<a id="retry-when-an-authorized-view-cannot-be-generated"></a>
#### 許可済みのビューを生成できない場合に再試行する

ホストは、改訂12で受け取った2つ目のスケール提案を未適用のまま、編集とUndoを実行します。改訂14では保存済みOSTFPの内容が改訂12のものとバイト単位で一致し、元の購読も有効です。両ホストは作業改訂が進んでいるため、待機中の提案を適用前に拒否します。改訂14でVST3に提案を取り直すと、同じペイロードが返ります。取り直した編集は改訂15で保存でき、Undoすると外部のZIPをバイト単位で復元できます。

新しい提案の初回適用では、参照ホストがセクションのビューを生成できない状態を再現します。ホストは改訂14、既存のすべてのビュー、作業中と保存済みのOSTFPを維持し、提案は未確定です。すべての範囲のビューを生成できる状態で同じ提案IDを改訂14に対して再試行すると、一度だけ確定します。その後の再送は拒否されます。

```mermaid
sequenceDiagram
    participant H as Host
    participant V as Authorized view generator
    participant T as Both attached Tools
    H->>V: Prepare the edit against revision 14
    V-->>H: Sections view is missing
    Note over H,T: Keep revision 14, existing views and saved OSTFP
    H->>V: Retry the same proposal ID against revision 14
    V-->>H: All authorized views are ready
    H->>T: Publish revision 15 once
    H->>V: Prepare Undo of revision 15
    V-->>H: All Undo views are ready
    H->>T: Publish the restored views at revision 16
```

ビューを生成できなかった間も、Windowsの2つのVST3インスタンスは改訂14のビューを維持します。再試行に成功した改訂15とUndoした改訂16で、それぞれ一度ずつ取得します。

参照例では、編集処理が戻る直前の変更候補を検査します。JavaScriptの非同期処理中とPythonの同期処理への再入時に、読み取りが確定済みの改訂14を返すことを確認します。最初の編集を処理する間は、次の編集、保存、権限の切り替え、Undoを実行できません。編集処理が戻り、すべてのビューが揃うと、ホストは改訂15を公開し、その改訂を保存できます。

UndoとRedoは、履歴の項目を移す前に、権限のあるすべてのビューを公開する必要があります。参照例では、どちらも最初の実行時にセクションのビューが欠けます。両ホストは作業改訂と保存済みOSTFPを維持し、通知を出しません。再試行に成功すると改訂16と17で対応するZIPを復元して保存でき、さらにUndoすると逆方向の履歴項目が残っていることを確認できます。

試験では、UndoとRedoに失敗しても稼働中の各VST3 Toolは最後に取得したビューを維持します。改訂16・17・18で復元が確定するたびに一度だけ取得します。復元したパッケージを保存しても追加の取得はありません。

ホストはUndo後の新しい編集も検証します。改訂18では、一部のビューを生成できないためVST3のベロシティ提案が失敗します。元のスケールは改訂19でRedoでき、Undoすると改訂20で同じ保存時点に戻ります。その後、新しい提案を適用すると、改訂21で選択ノートのベロシティが100から90になります。ここで以前のスケールはRedoできなくなり、ベロシティ編集をUndoすると改訂22でチェックポイントがバイト単位で復元されます。

この分岐の9段階を、曲名用Toolと選択ノート用Toolで再現します。ノートのビューでは改訂21の直前までベロシティが100で、改訂21で90になります。スケールのRedoが拒否されたときと保存時も90のままで、改訂22で100に戻ります。Toolは、ノートのベロシティが変わらないスケールのRedoとUndoも含め、確定した改訂ごとに一度取得します。

保存元のホストがUndoする前に、別の参照ホストがSQLiteから保存済みのベロシティ編集を直接開きます。開き直したホストは改訂1で独自の曲名とノートの購読を開始します。保存済みノートと参照先のWAVを照合し、以前のプロジェクトの購読IDを拒否して、SQLiteの保存改訂を維持します。

相互検証では、JavaScriptが保存したOSTFPを別のPythonプロセスで読み、Pythonが保存したOSTFPを別のJavaScriptプロセスで読みます。両方で保存済みアーカイブと参照先のWAVの識別情報を確認し、許可範囲の曲名とノートの値が一致します。

Windowsの試験では、それぞれが独立に記録した改訂1のビューに曲名とノートのToolを接続します。以前の接続で待機していた改訂21の通知を最初の取得の前後に届けても、振り分け処理が両方を破棄します。両Toolは新しいビューを一度ずつ取得し、以前の読み取り元には新しい要求が届きません。

開き直したホストは作業中の曲名も変更し、改訂2を報告します。ネイティブのToolは新しい接続で一度ずつ取得します。曲名が変わってもノートのベロシティは90のままで、紐付いたWAVの内容も一致します。SQLiteに保存済みのチェックポイントはそのままです。

<a id="verify-which-save-committed-after-reopening"></a>
#### 再読込後にどの保存が確定したか確認する

条件付き保存の試験では、保存済みのベロシティ編集を復元し、開き直したホストが、読み取ったSQLiteの保存改訂を条件に曲名の変更を保存します。元のホストのUndoは、手元の作業改訂24になります。SQLiteの保存改訂が進んでいるため、元のホストの保存は拒否されます。手元のUndoはメモリに残り、保存拒否による追加通知はありません。別の読み取りプロセスは、保存済みOSTFPに新しい曲名、元のベロシティ90、同一のWAVが含まれることを確認します。

元のホストでは、確認した改訂24のUndoを明示的に破棄できます。先に確定したOSTFPを読み込み、その読み取りで得た保存改訂を引き継ぎます。既存の曲名とノートの購読に改訂25が届き、以前のUndo・Redo履歴が消えます。改訂26で行った新しい曲名編集は、引き継いだ保存改訂を条件に保存できます。両SDKは選択ノートとWAVを保持します。

ネイティブの試験では、接続し直さずに元の購読を確認します。別ホストの保存、古い保存要求、拒否された再読込はいずれもビューの取得を生じさせません。改訂25で再読込を確定したときと、改訂26で曲名を編集したときに、両方のビューを一度ずつ更新します。確定した再読込でベロシティ90に戻るまで、ノートのビューには手元のUndoの結果が表示されます。

開き直したホストの条件付き保存は、同じSQLiteトランザクションで操作の確定記録を残します。元のホストがさらに別の曲名を保存したあとでも、独立したプロセスが、以前の操作ID、期待していた保存改訂、そのときのOSTFPの正確な識別情報を使って記録を照会できます。以前に確定した保存改訂と現在の保存内容は、別々に報告されます。現在のバイト列を使って以前の操作を照会すると識別情報が一致せず、保存内容は変わりません。

元のホストは、保存を行う前に、保存予定のOSTFPの正確な識別情報を準備します。書き込みプロセスはこれを照合し、パッケージと確定記録を保存した後、応答を送らずに終了します。元のホストは、保持した識別情報、操作ID、期待していた保存改訂を使って記録を照会します。パッケージを再送せずに確定を確認し、その保存時点を引き継ぎます。

書き込む前に中断する試験では、同じ応答待ちの時点で、SQLiteに条件付き書き込みが届く前にプロセスが終了します。元のホストの照会では記録が見つからず、保存改訂とバイト列は以前の保存時点に一致します。同じ操作ID、保存予定の識別情報、期待していた保存改訂を使って明示的に再試行します。

別の試験も同じOSTFPから始めます。最初の書き込みプロセスが書き込む前に終了した後、別プロセスが正確に同じバイト列を独自の操作IDで保存します。確定記録があるのは2つ目の操作だけです。最初の操作を元の保存改訂で再試行すると競合が返り、先に確定した保存改訂とZIPを維持します。

```mermaid
sequenceDiagram
    participant Host as Host awaiting Save A
    participant Store as SQLite
    participant Writer as Independent writer B
    Note over Host: Save A stops before writing
    Writer->>Store: Save byte-identical OSTFP using operation B
    Store-->>Writer: Commit the OSTFP and receipt B
    Host->>Store: Look up operation A
    Store-->>Host: No receipt for A
    Host->>Store: Retry A against the old storage revision
    Store-->>Host: Conflict
    Note over Store: Preserve the revision, OSTFP and receipt from B
```

SQLiteの参照試験では、別の書き込みプロセスが変更済みOSTFPと確定記録をコミットしようとしている間、既存の読み取りトランザクションを維持します。読み取り側には以前の保存バイト列が見え、処理中の操作の記録は見えません。書き込みがタイムアウトする前に読み取りを終了すると、新たな読み取りで新しいOSTFPと、同じ保存改訂に対応する確定記録を取得できます。書き込みがタイムアウトしてロールバックした場合、新たな読み取りでは元のOSTFPが見え、記録はありません。Windows上のSQLiteのロールバックジャーナルを使い、両SDKで書き込みを実行します。

参照試験は、同じ操作ID、期待する保存改訂、OSTFPの正確なバイト列を渡した2つのプロセスも開始します。先に書き込みを確定した側が保存改訂を一度進め、もう一方には確定記録からその改訂が返ります。確定後に同じIDで別の有効なOSTFPを送ると `SDK.IDEMPOTENCY_CONFLICT` が返り、保存済みパッケージと記録は維持されます。

```mermaid
sequenceDiagram
    participant A as Prepared writer A
    participant Store as SQLite
    participant B as Prepared writer B
    Note over A,B: Both submit operation X with the same OSTFP and expected revision N
    A->>Store: Commit operation X
    Store-->>A: Saved at N+1 and receipt recorded
    B->>Store: Submit the same operation X
    Store-->>B: Return saved revision N+1 from receipt X
    B->>Store: Submit a different OSTFP under X
    Store-->>B: SDK.IDEMPOTENCY_CONFLICT
    Note over Store: Preserve revision N+1, the saved OSTFP and receipt X
```

未使用の操作IDを共有し、それぞれ異なる有効なOSTFPを用意した2つの書き込みプロセスを同時に開始する試験もあります。最初に成功したトランザクションで操作IDとそのバイト列が結び付き、もう一方には `SDK.IDEMPOTENCY_CONFLICT` が返ります。保存済みZIPは成功した要求のものとバイト単位で一致します。もう一方の要求のバイト列で確定記録を照会しても、同じ競合が返ります。

```mermaid
sequenceDiagram
    participant Reader as Existing read connection
    participant Store as SQLite
    participant Writer as Independent writer
    Reader->>Store: Hold a read transaction at revision N
    Writer->>Store: Write edited OSTFP and receipt, then wait to commit
    Reader->>Store: Read again in the same transaction
    Store-->>Reader: Existing read sees revision N and no new receipt
    alt Reader finishes before the write timeout
        Reader->>Store: End the read transaction
        Store-->>Writer: Commit both at revision N+1
        Reader->>Store: Read the latest checkpoint and receipt
        Store-->>Reader: Fresh read sees the edited OSTFP and its receipt
    else Writer times out while the reader still holds its transaction
        Store-->>Writer: Commit fails and the writer rolls back
        Reader->>Store: End the read transaction and read again
        Store-->>Reader: Fresh read sees revision N and no new receipt
    end
```

```mermaid
sequenceDiagram
    participant Host as OSTF host
    participant Store as SQLite
    participant Writer as Separate writer process
    participant Tools as Title and harmony Tools
    Host->>Store: Save the title-only checkpoint at project revision 8
    Note over Host: Redo the scale at working revision 9
    Writer->>Store: Save a different title against the same checkpoint
    Host->>Store: Try Save with the previous storage revision
    Store-->>Host: Conflict
    Note over Tools: Keep the two revision 9 views without capturing again
    Note over Host: Keep local title and scale views at revision 9
    Note over Store: Keep the external title and its WAV
    Host->>Store: With confirmation for revision 9, read the winning ZIP and adopt its storage token
    Note over Host: Publish revision 10 and request a fresh scale proposal
    Host-->>Tools: Notify revision 10
    Tools->>Host: Capture each current scoped view once
    Host->>Store: Apply the new proposal and save with the adopted token
    Host->>Store: Undo and save the exact external ZIP again
```

```mermaid
sequenceDiagram
    participant Host as OSTF host
    participant Tools as Title and harmony Tools
    Note over Host: Queue the reload notice for revision 10
    Host-->>Tools: Deliver scale edit notice for revision 11
    Host-->>Tools: Deliver delayed revision 10 and duplicate revision 11
    Tools->>Host: Request revision 11 for each scope
    alt Both sources are ready
        Host-->>Tools: Return both revision 11 views
    else Harmony is still at revision 10
        Host-->>Tools: Return title at revision 11 and keep harmony pending
        Host-->>Tools: Deliver another older notice
        Note over Host: Harmony source catches up
        Tools->>Host: Retry pending harmony read at revision 11
        Host-->>Tools: Return harmony at revision 11
    end
    Host-->>Tools: Deliver revision 10 again
    Note over Tools: Keep revision 11 without further reads
```

```mermaid
sequenceDiagram
    participant Host as Reference host
    participant Harmony as Tool waiting for harmony
    participant Title as Existing title Tool
    Host-->>Harmony: Notify revision 11 while harmony is at 10
    Host-->>Title: Return title at revision 11
    Host->>Harmony: Revoke the harmony read grant and disconnect
    Note over Host,Harmony: Refuse old reads and drop queued harmony notices
    Host->>Harmony: Attach a new sections grant at revision 11
    Harmony->>Host: Read the sections from the new grant
    Host-->>Harmony: Notify Undo at revision 12 under the new grant
    Host-->>Title: Notify Undo at revision 12 under the existing grant
```

```mermaid
sequenceDiagram
    participant Host as OSTF host
    participant Tool as VST3 Tool
    Host->>Tool: Request scale proposal under editable harmony grant
    Tool-->>Host: Pending scale proposal for revision 10
    Note over Host: Replace harmony grant with read-only sections at revision 10
    Tool->>Host: Submit captured proposal
    Host-->>Tool: Reject expired grant before edit handler
    Tool->>Host: Submit edit through the sections grant
    Host-->>Tool: Reject operation without edit permission
    Host->>Tool: Request a fresh proposal under an authorized grant
```

```mermaid
sequenceDiagram
    participant Tool as VST3 Tool
    participant Host as OSTF host
    participant Store as SQLite
    Tool-->>Host: Pending proposal under harmony at revision 12
    Note over Host: Reject unknown scope and keep harmony grant
    Note over Tool: Keep the existing view at revision 12
    Tool->>Host: Submit the proposal under the existing grant
    Host->>Store: Apply and save revision 13
    opt Edit notice arrives before Undo
        Host-->>Tool: Notify edit and refresh once
    end
    Host->>Store: Undo and save the exact external ZIP at revision 14
    Host-->>Tool: Notify Undo at revision 14
    opt Edit notice was delayed
        Host-->>Tool: Deliver queued revision 13 notice
        Host-->>Tool: Return late revision 13 replies
        Tool->>Host: Reject the replies and retry at revision 14
    end
    Host-->>Tool: Return the authorized revision 14 view
    Tool->>Host: Submit an unapplied proposal from revision 12
    Host-->>Tool: Reject the stale proposal
    Host->>Tool: Request a fresh proposal at revision 14
    Tool-->>Host: Return the same scale payload
    Note over Host: Incomplete sections view prevents applying the first attempt
    Note over Tool: Keep the revision 14 view
    Tool->>Host: Retry the same proposal at revision 14
    Note over Host: Candidate ready while published views stay at revision 14
    Tool->>Host: Read during the in-flight edit
    Host-->>Tool: Return the committed revision 14 view
    Note over Host: Refuse a second edit, Save, grant replacement and Undo
    Host->>Store: Save the fresh edit at revision 15
    Host-->>Tool: Publish edit revision 15 once
    Host->>Store: Undo and save revision 16
    Host-->>Tool: Publish Undo revision 16 once
```

```mermaid
sequenceDiagram
    participant Host as Reference host
    participant Views as Scope projector
    participant Store as SQLite
    participant Tools as VST3 Tools
    Host->>Views: Attempt Undo at revision 15
    Views-->>Host: Sections view is missing
    Note over Host: Keep revision 15 and the Undo entry
    Host->>Views: Retry Undo with every view available
    Host-->>Tools: Notify revision 16 and refresh each view once
    Host->>Store: Save the original ZIP at revision 16
    Host->>Views: Attempt Redo with a missing sections view
    Note over Host: Keep revision 16 and the Redo entry
    Host->>Views: Retry Redo with every view available
    Host-->>Tools: Notify revision 17 and refresh each view once
    Host->>Store: Save the edited ZIP at revision 17
    Host-->>Tools: Notify the next Undo at revision 18
```

```mermaid
sequenceDiagram
    participant Host as Reference host
    participant Tool as VST3 Tool
    participant History as Edit history
    Tool->>Host: Propose velocity edit after scale Undo
    Host-->>Tool: Reject edit because a view is missing
    Host->>History: Redo the scale, then Undo to the same checkpoint
    Tool->>Host: Propose the velocity edit again
    Host->>History: Commit new edit and clear previous Redo
    Host-->>Tool: Publish velocity 90
    Host->>History: Undo the velocity edit
    Host-->>Tool: Publish restored velocity 100
```

```mermaid
sequenceDiagram
    participant Editor as Saving host
    participant Store as SQLite
    participant Reader as Independent host
    Editor->>Store: Save OSTFP with note velocity 90
    Reader->>Store: Read the saved checkpoint
    Store-->>Reader: Return OSTFP and storage revision
    Note over Reader: Verify note and WAV, issue title and note grants at revision 1
    Editor-->>Reader: Deliver a notice from the original subscription
    Note over Reader: Reject the old subscription
    Note over Reader: The VST3 replay drops the old attachment notice and captures each new view once
    Note over Reader: Edit the title locally and publish revision 2 on the new grants
    Note over Store: The saved OSTFP remains unchanged
```

```mermaid
sequenceDiagram
    participant Original as Original host
    participant Store as SQLite
    participant Reopened as Reopened host
    participant Reader as Independent reader
    Note over Original,Reopened: Prepare and retain the exact proposed identity
    opt Writer exits before SQLite receives the write
        Original->>Store: Look up the retained operation
        Store-->>Original: No receipt, previous checkpoint intact
        Original->>Reopened: Explicitly retry the same operation
    end
    Reopened->>Store: Save title against the observed velocity checkpoint
    Note over Reopened: Exit without returning the Save response
    Original->>Store: Confirm the commit by read-only receipt lookup
    Note over Original: Undo locally at project revision 24
    Original->>Store: Attempt Save against the older storage revision
    Store-->>Original: Reject the stale Save
    Reader->>Store: Open the new saved checkpoint
    Store-->>Reader: Return new title, velocity 90 and the same WAV
    Original->>Store: With explicit discard approval, read the winning package and token
    Note over Original: Publish project revision 25 to the existing subscriptions
    Original->>Store: Save a later title at project revision 26
    Reader->>Store: Look up the reopened host's earlier Save receipt
    Store-->>Reader: Return the earlier storage revision
    Note over Reader: Read the latest OSTFP separately
```

<a id="read-wal-saves-and-follow-undo-and-redo"></a>
#### WALモードで保存結果を読み、UndoとRedoを追う

WALの参照試験では、SQLiteの読み取りトランザクションが開いている間に別のプロセスが保存を確定します。既存のトランザクションには以前のOSTFPが見え、新しい確定記録は見えません。新しいSDK接続は確定したOSTFPを開き、同じ保存改訂の確定記録を照合できます。元の読み取り側でも、トランザクションを終了してから読み直すと確定済みの状態を取得できます。

参照試験では確定記録を書き込むときに意図的に障害を起こします。トランザクションが失敗すると、既存の読み取り側と新しいSDK接続のどちらでも、元のOSTFPが見え、新しい確定記録はありません。障害を取り除き、同じ操作を同じ期待保存改訂で再試行します。この再試行で保存改訂が一度進み、対応する確定記録が残ります。

書き込み側は、最初の読み取りトランザクションが終わる前に、別の曲名をもう一度保存します。新しいSDK接続から最新のOSTFPを読み、2回分の確定記録を、それぞれの操作ID、期待した保存改訂、対応するZIPの正確な識別情報で照合できます。別のパッケージの識別情報を使うと照合に失敗します。既存の読み取りトランザクションは、終了するまで元のOSTFPを読み続け、どちらの新しい確定記録も見えません。

```mermaid
sequenceDiagram
    participant Reader as Existing read connection
    participant Store as SQLite in WAL mode
    participant Writer as Independent writer
    participant Fresh as Fresh SDK connection
    Reader->>Store: Open a read transaction at revision N
    opt Inject a receipt-write failure
        Writer->>Store: Write the edited OSTFP and attempt to insert the receipt
        Store-->>Writer: Receipt insertion fails
        Writer->>Store: Roll back the transaction
        Fresh->>Store: Read the checkpoint and look up the receipt
        Store-->>Fresh: Previous OSTFP at N, no new receipt
        Note over Store,Writer: Remove the fault and retry the same operation
    end
    Writer->>Store: Save the edited OSTFP and receipt together
    Store-->>Writer: Saved at revision N+1
    Fresh->>Store: Read the checkpoint and look up the receipt
    Store-->>Fresh: Edited OSTFP and receipt at N+1
    Writer->>Store: Save a second title under a new operation ID
    Store-->>Writer: Saved at revision N+2
    Fresh->>Store: Read the latest OSTFP and verify each receipt by identity
    Store-->>Fresh: Latest OSTFP at N+2 and matching receipts at N+1 and N+2
    Reader->>Store: Read again in the original transaction
    Store-->>Reader: Previous OSTFP at N, neither new receipt
    Reader->>Store: End the transaction and read again
    Store-->>Reader: Latest OSTFP at N+2 and both receipts
```

別のWAL試験では、曲名編集を保存したあと、開き直した同じホストでUndoを実行し、以前のOSTFPとその許可範囲のビューをバイト単位で復元します。ホストは最新の保存改訂を条件に、新しい操作IDでUndoを保存します。最初の保存とUndo後の保存はOSTFPの識別情報が一致しますが、確定記録が示す操作と保存改訂はそれぞれ異なります。以前の保存改訂を条件にした書き込みは競合になり、復元した保存内容を維持します。

Redoで2番目のOSTFPをバイト単位で復元し、次のプロジェクト改訂で曲名とノートのビューを公開します。ホストは4つ目の操作IDでRedoを保存します。2回目の保存とRedo後の保存ではOSTFPの識別情報が一致し、それぞれに固有の保存改訂があります。参照例では4つの確定記録をすべて照合し、2回目の保存改訂を条件とした新しい書き込みを拒否します。

```mermaid
sequenceDiagram
    participant Host as Reopened host
    participant Store as SQLite in WAL mode
    Note over Store: OSTFP A saved at revision N with receipt A
    Host->>Store: Save revised title as OSTFP B
    Store-->>Host: Revision N+1 and receipt B
    Note over Host: Undo restores the exact OSTFP A and its scoped views
    Host->>Store: Save Undo against revision N+1 with a new operation ID
    Store-->>Host: Revision N+2 and Undo receipt for the same OSTFP A
    Host->>Store: Try a new write against revision N
    Store-->>Host: Conflict, keep revision N+2 and OSTFP A
    Note over Host: Redo restores the exact OSTFP B and its scoped views
    Host->>Store: Save Redo against revision N+2
    Store-->>Host: Revision N+3 and Redo receipt for the same OSTFP B
    Host->>Store: Try a new write against revision N+1
    Store-->>Host: Conflict, keep revision N+3 and OSTFP B
```

Windowsの参照試験では、両SDKが記録したWALの7段階を、2つの実VST3インスタンスで再現します。曲名のToolは、編集後の曲名、Undo後の元の曲名、Redo後の編集後の曲名を表示します。選択ノートのToolは、ノートの内容が同じ改訂でも、許可範囲のビューを読み取ります。それぞれ接続・編集・Undo・Redoで一度ずつ取得し、3つの状態をそれぞれ保存しても取得回数は変わりません。

別の試験では、読み取り元がプロジェクト改訂3に進んでも、Undoの通知を待たせます。両Toolは改訂2を表示したままです。先にRedoが届くと、各Toolは改訂4を一度取得します。遅れて届いたUndoや重複したRedoで、ビューも取得回数も変わりません。

```mermaid
sequenceDiagram
    participant Host as VST3 reference host
    participant Tools as Title and note Tools
    Note over Tools: Display revision 2
    Note over Host: Queue the Undo notice for revision 3
    Host-->>Tools: Deliver the Redo notice for revision 4
    Tools->>Host: Read their authorized views at revision 4 once
    Host-->>Tools: Deliver the delayed Undo and a duplicate Redo
    Note over Tools: Keep revision 4 without another read
```

さらに別の試験では、曲名側はRedoの改訂4を取得できる一方、ノートの読み取り元はUndoの改訂3のままです。曲名のToolはすぐに取得します。ノートのToolは改訂4を要求し、読み取り元が応答できるまでは出力を変えず、読み取り元が追いついたときに一度取得します。ホストは追加の通知を送りません。

プローブは、改訂4で期待されるノートと同じバイト列を含む、改訂3と記されたビューも返します。この応答では出力は変わらず、改訂4の要求は保留されたままです。改訂番号が正しい応答を受け取ると読み取りが完了します。曲名のToolの取得回数は変わりません。

```mermaid
sequenceDiagram
    participant Title as Title Tool
    participant Host as VST3 reference host
    participant Notes as Note Tool
    Host-->>Title: Notify Redo at revision 4
    Host-->>Notes: Notify Redo at revision 4
    Title->>Host: Read title at revision 4
    Host-->>Title: Title at revision 4
    Notes->>Host: Request notes at revision 4
    Host-->>Notes: Note source is still at revision 3
    Note over Host: Note source advances to revision 4
    Notes->>Host: Retry and verify the returned revision
    Host-->>Notes: Revision 3 reply with identical note bytes
    Note over Notes: Keep the request for revision 4 pending
    Notes->>Host: Retry the pending read
    Host-->>Notes: Notes at revision 4
```

<a id="narrow-a-subscription-and-keep-editing-after-reopening"></a>
#### 購読範囲を絞り、再読込後も編集を続ける

購読を切り替える試験では、読み取り待ちのノート全体の接続を、改訂4で音程専用のビューに置き換えます。新しいビューには選択ノートの音程だけが含まれます。振り分け処理は旧接続で待機していた通知を破棄し、Toolは新しい読み取り元から一度取得します。旧読み取り元が必要な改訂に追いついても、新しい要求は届きません。既存の曲名Toolは改訂4を維持し、取得回数も変わりません。

既存の曲名購読には編集権限が残ります。その後の曲名編集で改訂5を公開すると、稼働中の両Toolは許可されたビューを一度ずつ取得し、範囲を狭めたビューには引き続き音程だけが含まれます。保存では新しいOSTFPと確定記録を残し、ビューの追加取得はありません。旧接続には影響しません。

その編集に先立ち、参照試験では解除済みのノート購読と、現在有効な読み取り専用の音程購読から同じ提案を送ります。ホストは編集処理を呼ぶ前に両方を拒否します。改訂とビュー、保存済みOSTFPのバイト列、以前の確定記録はそのままです。ネイティブのToolはどちらの拒否でも追加取得しません。その後、編集権限のある曲名購読で同じ提案IDを一度適用できます。

権限のある購読で保存したあと、両SDKのホストは、確定済みの提案を現在のプロジェクト改訂と同じ曲名の権限で再送します。ホストは編集処理を呼ぶ前に `SDK.IDEMPOTENCY_CONFLICT` を返します。直近の確定記録とOSTFPは維持され、両Toolとも追加のビューを取得しません。

続いて同じ曲名の権限で、新しい提案IDを使って別の曲名を適用し、改訂6を保存します。稼働中の両Toolは許可されたビューを一度ずつ取得します。音程専用ビューは許可範囲を維持し、今回の保存は新しい確定記録を残します。以前の記録も引き続き照会できます。

もう一方のSDKで動く独立プロセスが、保存されたOSTFPを開き直し、紐付いたWAVと直近2件の確定記録を照合します。新しい曲名・音程専用の購読はプロジェクト改訂1から始まります。以前の読み取りIDや改訂6の通知は、新しい接続のものではありません。参照ホストが旧通知を取得の前後に届けても、ネイティブの各Toolは新しい読み取り元から一度だけ取得します。

開き直したホストには、現在のプロジェクト改訂を指定しながら、以前のセッションの権限を使った曲名提案も届きます。ホストは編集処理を呼ぶ前に拒否します。同じ提案を新しい曲名の権限で送ると、プロジェクト改訂2で適用され、再読込時の保存改訂を条件に保存できます。曲名と音程専用のToolは有効な編集で一度ずつ取得し、拒否や保存で取得回数は増えません。

その後、開き直したホストが手元の曲名編集を保持している間に、別プロセスが異なるOSTFPを保存します。開き直したホストの条件付き保存は競合になり、通常の再読込は編集の破棄を拒否します。明示的に破棄して読み直すと、先に保存されたOSTFPとその保存改訂を採用し、音程専用の権限を維持して以前のUndo履歴を消去します。ネイティブの各Toolは手元の編集と再読込で一度ずつ取得し、保存の拒否では取得しません。

既存の曲名の権限で、新しい編集をプロジェクト改訂5として公開します。再読込で採用した保存改訂を条件に保存します。確定したOSTFPはWAVをバイト単位で保持し、音程専用ビューも同じ内容です。先に確定した保存と再開後の保存は、それぞれ別の確定記録を持ちます。拒否された保存には記録がなく、再開後の保存でもビューの追加取得はありません。

試験では、再開後の最初の保存で確定記録の書き込みを失敗させます。トランザクション全体がロールバックし、再読込で採用したOSTFPとその確定記録はそのまま残ります。現在の編集はプロジェクト改訂5に保持され、失敗した操作の記録はありません。障害を除去し、同じ操作を採用済みの保存改訂に対して再試行すると、一度だけ保存されます。どちらの試行でも新しいプロジェクト改訂は通知されません。

別の保存時点を使った試験では、ロールバックと再試行の間に別プロセスが保存を確定します。元の操作の確定記録はありません。再試行は元の保存改訂を条件にするため、競合が返ります。手元の編集はプロジェクト改訂5に残り、別プロセスのOSTFPと確定記録もそのままです。両Toolとも追加のビューを取得しません。

明示的に破棄して読み直すと、間に確定した保存をプロジェクト改訂6として採用し、古いUndo履歴を消去します。新しい曲名編集を改訂7として公開し、読み直した保存改訂に対して保存します。曲名と音程専用のビューは、再読込と編集で一度ずつ更新されます。間に確定した保存と新しい保存には別々の確定記録があり、拒否された再試行には引き続き記録がありません。

改訂7の編集をUndoすると、改訂8で間に保存されたOSTFPをバイト単位で復元します。そのUndoを保存すると、独自の確定記録が作られます。同じバイト列に対する以前の確定記録も元の保存改訂で有効です。その古い保存改訂を条件とした書き込みは競合になります。

Redoでは、元のWAVを含む改訂7のOSTFPを、改訂9でバイト単位で復元します。Redoを保存すると別の確定記録が作られ、以前の記録も残ります。OSTFPが同じでも、以前の編集を保存した時点の改訂を条件とした書き込みは競合になります。両ToolはRedoに対して一度取得し、その後の保存では追加取得しません。

```mermaid
sequenceDiagram
    participant Host as VST3 reference host
    participant Notes as Note Tool
    participant Title as Title Tool
    Note over Notes: Full-note read for revision 4 is pending
    Note over Title: Already displaying revision 4
    Host->>Notes: Replace the source with a pitch-only grant
    Host-->>Host: Discard queued notice from retired source
    Notes->>Host: Read the newly authorized view once
    Host-->>Notes: Only the selected pitch at revision 4
    Note over Title: Keep the existing view without another read
    Notes->>Host: Submit the title proposal under the retired grant and the pitch-only grant
    Host-->>Notes: Refuse both and keep revision 4
    Title->>Host: Submit the next authorized title edit
    Host-->>Title: Notify revision 5
    Host-->>Notes: Notify revision 5 for the pitch-only scope
    Note over Title,Notes: Each Tool reads once, and Save adds no read
    Title->>Host: Resend the applied proposal ID at revision 5
    Host-->>Title: SDK.IDEMPOTENCY_CONFLICT
    Title->>Host: Submit a different title with a fresh proposal ID
    Host-->>Title: Publish revision 6 and save under a new operation ID
    Host-->>Notes: Notify revision 6 for the pitch-only scope
    Note over Host: Reopen the saved OSTFP in an independent session
    Host->>Title: Attach a fresh title source at revision 1
    Host->>Notes: Attach a fresh pitch-only source at revision 1
    Host-->>Host: Discard revision-6 notices for the former attachments
    Title->>Host: Submit an edit at project revision 1 with the retired grant
    Host-->>Title: Refuse the retired grant
    Title->>Host: Submit the same edit through the fresh title grant
    Host-->>Title: Publish project revision 2 and save against the reopened storage revision
    Host-->>Notes: Notify revision 2 for the pitch-only scope
    Title->>Host: Edit the title again at project revision 3
    Note over Host: An independent writer saves a different title
    Title->>Host: Try saving with the previously bound storage revision
    Host-->>Title: Conflict, keep the local edit
    Title->>Host: Confirm discard and reload of revision 3
    Host-->>Title: Publish the winning title at revision 4
    Host-->>Notes: Publish the same pitch-only scope at revision 4
    Title->>Host: Submit a new title edit and save against the adopted storage revision
    Host-->>Title: Publish revision 5, then roll back the first Save on receipt failure
    Host-->>Notes: Publish revision 5 for the existing pitch-only scope
    alt Storage revision still matches
        Title->>Host: Retry the same Save after clearing the fault
        Host-->>Title: Record the resumed Save, keep project revision 5
    else Another writer commits first
        Title->>Host: Retry the same Save against the original storage revision
        Host-->>Title: Refuse the stale Save and keep the local edit
        Title->>Host: Confirm discard and reload of revision 5
        Host-->>Title: Publish the intervening title at revision 6
        Title->>Host: Apply a new title and save against the adopted storage revision
        Host-->>Title: Publish revision 7 and record the new Save
        Title->>Host: Undo and save the exact intervening OSTFP with a new operation ID
        Host-->>Title: Publish revision 8 and record the Undo Save
        Title->>Host: Redo and save the exact edited OSTFP with another operation ID
        Host-->>Title: Publish revision 9 and record the Redo Save
    end
```

<a id="keep-note-editing-separate-from-pitch-only-views"></a>
#### ノート編集と音程専用ビューを分ける

別のノートエディターが、プロジェクト改訂10で選択ノートのベロシティを変更します。音程専用Toolは許可範囲のビューを更新します。そのビューに含まれるのは、変化していない音程だけです。エディターは変更後のベロシティを読み取ります。Redoで得た保存改訂を条件に、新しい操作の確定記録を残して保存し、紐付いたWAVのバイト列を維持します。

参照例では先に同じ提案を音程専用の購読から送ります。両ホストは編集処理を呼ぶ前に拒否します。作業中の改訂9、保存済みの状態、既存のビューは維持され、通知も確定記録も作られません。権限のあるノートエディターは、後から同じ提案IDを使えます。

別SDKで動く新しいプロセスが、ベロシティを保存した時点を開きます。新しい購読はプロジェクト改訂1から始まり、前のプロセスから届く通知を無視し、以前の読み取りIDを拒否します。新しいノートのビューには保存したベロシティ、音程専用ビューには同じ音程が入ります。WAVと2件の保存確定記録も一致します。

Windowsの試験では、再読込したノートと音程専用のビューに試験用VST3を2インスタンス接続します。各インスタンスは改訂1を一度だけ取得します。読み取りの前後に旧接続で待機していた改訂10の通知を届けても拒否されます。ノート側には保存したベロシティが届き、音程専用側には音程だけが届きます。

新しいノートの読み取り元で改訂1をまだ取得できない間も、音程専用Toolは先に表示できます。ノートのToolは改訂1の要求を保留し、取得できるようになった時点で読み取ります。新しい変更通知は不要です。

開き直したホストは、新しい曲名編集の権限で曲名を変え、ベロシティ変更を保存した時点の改訂を条件に保存します。両VST3 Toolは改訂2を一度ずつ取得し、ノートと音程の値は維持されます。改訂2の通知を再送しても追加取得はありません。保存済みOSTFPのWAVと以前のベロシティ保存の確定記録は保持されます。

曲名の編集をUndoすると、ベロシティ変更を保存した時点のOSTFPがバイト単位で復元されます。両VST3 Toolは改訂3を一度ずつ取得します。Undo後の保存は独自の確定記録を作り、新しいプロジェクト通知は送りません。以前のベロシティ保存とこのUndo後の保存は、同じバイト列を異なる保存改訂として保持します。

Redoは曲名を編集したOSTFPをバイト単位で復元します。両Toolは改訂4を一度ずつ取得し、保存しても取得済みのビューを維持します。バイト列が同じでも、以前に曲名を保存したときの改訂を条件に書き込むと競合します。曲名の保存とRedoには別々の確定記録があります。

Redoのあと、参照ホストは接続中のWindows VST3に、選択ノートのベロシティを75から65に変える提案を求めます。両SDKのホストは、音程専用の権限で送った同じ提案を編集処理の前に拒否します。ノートの編集権限で送ると一度だけ適用され、保存するOSTFPにはWAVが残ります。改訂5で、ノート側はベロシティ65を、音程専用側は変化していない音程を取得します。拒否と保存では更新は発生しません。

```mermaid
sequenceDiagram
    participant Editor as Note editor
    participant Host as Reference host
    participant Pitch as Pitch-only Tool
    participant Store as SQLite checkpoint
    Pitch->>Host: Submit the velocity proposal at revision 9
    Host-->>Pitch: Reject the edit under the read-only grant
    Editor->>Host: Change the selected note velocity at revision 9
    Host-->>Editor: Revision 10 with the changed velocity
    Host-->>Pitch: Notify revision 10
    Pitch->>Host: Read the authorized view
    Host-->>Pitch: Same pitch
    Host->>Store: Save revised OSTFP with byte-identical WAV
    Store-->>Host: Separate receipt based on the saved Redo
    Note over Host,Store: The other SDK reopens the checkpoint
    Host-->>Pitch: New VST3 attachment reads only pitch at revision 1
    Note over Editor: The new note view is still pending
    Host-->>Editor: A later refresh reads the saved velocity at revision 1
    Note over Host: The reopened host edits the title
    Host-->>Editor: Read the same note at revision 2
    Host-->>Pitch: Read the same pitch at revision 2
    Host->>Store: Save the title edit against the velocity checkpoint
    Note over Host: Undo restores the original title and the saved velocity
    Host-->>Editor: Read revision 3 once
    Host-->>Pitch: Read revision 3 once
    Host->>Store: Save the restored OSTFP under a separate receipt
    Note over Host: Redo restores the title edit
    Host-->>Editor: Read revision 4 once
    Host-->>Pitch: Read revision 4 once
    Host->>Store: Save Redo under a separate receipt
    Editor-->>Host: Propose the new note velocity
    Host-->>Pitch: Refuse the same edit through the pitch-only grant
    Host-->>Editor: Accept through the note grant and publish revision 5
```

`--python` を付けると、Pythonの編集中に別のJavaScript管理役が先に保存します。Pythonは競合を検知し、明示的な破棄と再読込の後、新しい改訂を条件に保存します。新しいJavaScript管理プロセスがZIP、変更されていないWAV、3件の保存記録と、拒否された操作の記録がないことを確認します。

<a id="verify-a-queued-notice-across-a-subscription-change"></a>
### 購読を切り替えたときの待機中の通知を検証する

Windowsの参照ホストは、キュー内の通知に、その通知を発行した接続を記録します。試験では改訂4の不変ビューを保持したまま読み取り元を失効させ、セクションのビューが改訂1から始まる新しいプロジェクトに接続します。ホストは待機中だった改訂4の通知を破棄します。Toolは新しいプロジェクトのセクションを読み、そのプロジェクトの改訂2の通知を受けて再取得します。 [ネイティブ参照試験のビルドと実行](../../examples/sdk/tools-editing/README.md#verify-the-native-project-sync-binding)

```mermaid
sequenceDiagram
    participant Host as Host control queue
    participant Tool as VST3 Tool
    Note over Host: Old attachment has a revision 4 notice waiting
    Host->>Tool: Attach the new project's section source
    Note over Host: Drop the queued notice for the old attachment
    Tool->>Host: Capture the new project's section view
    Host-->>Tool: New project revision 1
    Host->>Tool: Notify new project revision 2
    Tool->>Host: Refresh the section view
```

<a id="check-an-external-daws-project-sync-trace"></a>
### 外部DAWのProject Sync記録を検証する

外部ホストの検証ツールは、音声を含むOSTFPとネイティブToolのパスをアダプターに渡します。アダプターは試験の編集を実行し、DAWで観測した記録と、保存時・再読込時の両パッケージを書き出します。検証ツールは通知先と改訂、ノート全体と音程だけのビュー、失効済み購読での再送、両方のZIP出力を参照シナリオと比較します。レポートと一緒に、DAW側で実際に記録したデータを保持します。 [外部DAW用Project Sync検証を実行する](../../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

```mermaid
flowchart LR
    Fixture["OSTFP with WAV and test selection"] --> DAW["DAW adapter and two VST3 instances"]
    DAW --> Trace["Notices and authorized reads"]
    DAW --> Packages["Saved and reopened OSTFP"]
    Trace --> Check["Check the evidence"]
    Packages --> Check
    Check --> Report["Report with trace and file hashes"]
```
