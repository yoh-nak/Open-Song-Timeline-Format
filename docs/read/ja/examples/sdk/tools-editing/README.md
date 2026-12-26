<a id="compare-ostf-tools-edits-in-two-hosts"></a>
# 2つのホストでOSTF Toolsの編集結果を比較する

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/tools-editing/README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](README.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/examples/sdk/tools-editing/README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/tools-editing/README.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../../examples/sdk/tools-editing/README.md)



<a id="try-one-plug-in-parameter-edit"></a>
## プラグインのパラメーターを1つ変更する

Node.jsの実験用ホストはロード済みインスタンスの許可されたパラメーターを列挙します。模擬ボーカルリバーブのミックスを確定すると35%から25%へ変わり、Undoで35%に戻ります。

```mermaid
flowchart LR
    Read["Read 35%"] --> Check["Propose and check 25%"]
    Check --> Apply["Confirm → set and read back 25%"]
    Apply --> Undo["Undo → read back 35%"]
```

SDKの要求エンベロープは改訂1、操作 `set-plugin-parameter`、対象 `plugin-parameter` を使います。入力は `projectId`、`instanceId`、`parameterId`、`baseRevision`、`catalogRevision`、`before`、`after`、`unit` です。確定時にホストが範囲、権限、改訂、値域と現在値を再確認します。確定を行うのはホストで、適用済みの要求を再送すると古い要求として拒否されます。

模擬バックエンドは連続値1個をメモリで保持し、同期的に読み戻せます。Undoは1回分です。後の例で実プラグインと保存済み状態を扱います。

```sh
npm --prefix sdk/typescript run build
node --test examples/sdk/tools-editing/plugin-parameter.test.mjs
python examples/sdk/tools-editing/test_plugin_parameter.py
```

[参照ホスト](../../../../../../examples/sdk/tools-editing/plugin-parameter-host.mjs) · [実行できる確認項目](../../../../../../examples/sdk/tools-editing/plugin-parameter.test.mjs)

両参照ホストで同じ19工程を再生します。共通の要求はバイト単位で一致し、Apply後は25.5%、Undo後は35%を報告します。 [共通ケース](../../../../../../examples/sdk/tools-editing/plugin-parameter-vectors.json)

<a id="apply-the-same-request-to-a-live-vst3"></a>
## 同じ要求を実VST3に適用する

Windows用のVST3試験モジュールとローダーをビルドし、次のブリッジを実行します。両SDKは提案を同じバイト列にエンコードします。Python参照ホストは権限と改訂を照合してから、現在値が一致する場合だけ書き込む要求をローダーへ送ります。ローダーは同じプラグインを動かし続け、変更ごとに出力サンプル4個を確かめます。

```mermaid
flowchart LR
  Request["Identical JavaScript and Python requests"] --> Host["Python host · grant and revision"]
  Host --> VST["VST3 loader · set and read back"]
  VST --> Audio["Audio · 35% → 25.5% → 35%"]
```

試験は権限取り消し後の操作と別インスタンスへの編集を拒否します。別の操作で50%に設定した後、古いUndoを試しても音声は50%を保ちます。Windows用モジュールでは、処理ブロックの先頭で即時にゲインを変えます。プロジェクトファイルとタイムラインのオートメーションは別の試験で扱います。

```powershell
npm --prefix sdk/typescript run build
python examples/sdk/tools-editing/check_native_parameter.py artifacts/ostf-tools-vst3-loader.exe artifacts/curve-editor-fixture.vst3
```

[Windows試験モジュールのビルド手順](../../../sdk/cpp/README.md#windows-native-module-smoke-test)

<a id="compare-the-live-vst3-and-clap-gain-controls"></a>
## 実VST3とCLAPのゲイン操作を比較する

新規タイプのカタログを使用して、提案されたゲイン変更を確認します。 SDK は、ターゲット、リビジョン、読み取り、書き込み、付与、現在の値、ドメインを確認します。 ホストは確認とネイティブディスパッチを所有しています。 既存のSDKの署名は変更されません。

同期参照アダプタを適用するとUndoのために、正確な観察値を返す必要があります。 `applied`. 欠落、誤型、または異なる値が生成される `reopen-required`. 既に書き込まれている可能性があります。 再試行の前に装置を再開し、点検して下さい。 参照ホストは、成功レシートを発行したり、この場合のリビジョンを事前に発行しません。 Python セッションは、Project Sync と Revokes クライアントのハンドルを閉じます。

- 日本語 — 適用時とUndo時に、返された値の型と内容を照合します。結果が不明な場合はセッションを開き直し、現在値を確認してから再試行してください。
- Español — Al aplicar o deshacer se comprueban el tipo y el valor devuelto. Si hay dudas, vuelva abrir la sesión y 相談 el valor antes de reintentar.
- 简体中文 — 应用和撤销时均检查返回值的类型和内容。结果不确定时，请重新打开会话并读取当前值后再重试。

TypeScript をビルドした後、実行 `python tools/check_selected_velocity.py --operation immediate`. インストールされたパッケージは、すべての16の助成金の組み合わせと組み合わせごとの5つの決定をチェックします。 参照テストは、 Apply と Undo の間に無効な読み込みバックを注入することもできます。

独立Portable DSPのCLAPゲインモジュールとテストホストをビルドします。出力されたホストの実行ファイルとゲインモジュールのパスを `$ClapHost` と `$ClapGain` に設定し、同じブリッジで両形式を試します。

```powershell
python examples/sdk/tools-editing/check_native_parameter.py artifacts/ostf-tools-vst3-loader.exe artifacts/curve-editor-fixture.vst3 --clap $ClapHost $ClapGain
```

両フィクスチャーで共通のGain IDを、それぞれのネイティブのパラメーターIDに対応させます。適用前・適用後・Undo後は37.5%・25%・37.5%で一致し、適用結果も同じです。CLAPはパーセントを線形ゲインに変換し、ステレオ処理ブロックの先頭へパラメーターイベントを送ります。25.5%をFloat32のゲインから正確に読み戻せないため、CLAPの試験ではこの値を拒否します。VST3単体の試験は25.5%も扱います。

両方のネイティブセッションで、後から手動で設定した50%が古いUndoで上書きされないことを確認します。この比較は、試験モジュールへの即時書き込みを扱います。OSTFPへの保存とProject Syncの再生は[型付きパラメーター編集の保存](#saved-typed-parameter)を参照してください。

WindowsのVST3・CLAPとmacOSのAUv3の参照試験は、同じクライアント手順を使います。1台を選んで25%への変更をプレビューし、確定と再送で同じ結果を読み取り、Undoで元の値に戻します。もう一方のデバイスは元の設定と音声を保ちます。上のWindowsコマンドか、SDK配布試験のAUv3ジョブで再現できます。

同じ参照セッションで2形式を試すには、macOSで `check_mixed_native_parameter.py --au AU_PROBE --clap CLAP_PROBE CLAP_MODULE` を実行します。SDK配布ワークフローの `tools-au-clap-reference` がビルドする試験用モジュールを使います。Windowsでは `--au AU_PROBE` を `--vst3 VST3_PROBE VST3_MODULE` に置き換えます。クライアントはデバイスごとに編集とUndoを行い、レンダー結果の全サンプルを各デバイスの期待値と照合して、もう一方のデバイスの内部状態が変わっていないことを確認します。`--pipe` を加えると、ローカルJSON接続を使って別のPythonプロセスでクライアントを実行します。ホストは承認済みのApplyとUndoを処理する前、およびクライアント終了時に実プラグインのPCMを確認します。

macOSの2デバイスでOSTFPの保存・再読込・Undoを確認するには、`--au-clap-fixture --host-adapter python3 examples/sdk/tools-editing/au_clap_checkpoint_adapter.py AU_PROBE CLAP_PROBE CLAP_MODULE` を `check_parameter_checkpoint.py` に渡します。両デバイスの割り当てを含む保存チェックポイントの記録を取るには、ワークフロージョブにある完全なコマンドを使います。

適用後に元の提案を新しい要求IDで再送すると `stale` が返り、操作結果は作成されません。同じ要求IDを別の有効な提案に使うと `request-id-conflict` が返り、元の操作結果は保持されます。確定改訂、音声、Undoも照合します。

同じ試験を別のPythonプロセスからローカルJSONパイプで実行できます。上記と同じ4つの試験用ファイルを `check_parameter_pipe.py` に渡し、成功した適用とUndoだけが承認を求め、各デバイスに書き込むことを確認します。

パイプ試験では、クライアントの25%への提案が承認待ちの間に、選択したデバイスを12.5%へ変更します。ホストが承認しても適用は `stale` を返します。新しい値を保持し、別デバイスと確定改訂が変わらず、拒否された提案の操作結果やUndoが作られないことを照合します。AUv3では両デバイスのレンダー結果も比較します。

Undoの応答を受け取れなかった場合は、結果を照会するか、元のUndoと同じ要求ID・プロジェクト改訂を再送します。ホストは確定済みの結果を返し、承認や書き込みを繰り返したり、改訂を進めたりすることはありません。

別のホストを試すには、操作可能なインスタンスが2つあるテスト専用プロジェクトを開きます。各インスタンスで、読み書き可能なパーセント単位のゲインが25%を受け付け、初期値は25%以外である必要があります。`gain.linearMultiplier` が付いた項目を使うか、`--gain-id INSTANCE PARAMETER` で指定します。`--host-adapter` の後ろにホストの実行ファイルと引数を並べます。変更の承認はホストが行います。チェッカーはクライアントから見える結果とカタログ値の復元を確認します。音声と保存状態はホスト側で別途確認します。

```console
python examples/sdk/tools-editing/check_parameter_pipe.py --host-adapter HOST_EXECUTABLE HOST_ARGUMENTS
```

DAWなしでチェッカーを試すには、TypeScript SDKをビルドして下のJavaScriptゲイン試験を起動します。ホストは2台分のFloat32出力を照合し、各デバイスでApplyとUndoが1回ずつ実行されたことを確認します。

```console
npm --prefix sdk/typescript run build
python examples/sdk/tools-editing/check_parameter_pipe.py --host-adapter node examples/sdk/tools-editing/parameter-pipe-host.mjs
```

チェッカーはインスタンスの照会前に、ホストの `proposalCapabilities` から提案の改訂1と、`plugin-parameter` を対象とする `set-typed-plugin-parameter` 操作を照合します。ApplyとUndoにはホスト確認が必要です。ホストはこの契約と併せて別の操作や改訂も宣言できます。

チェッカーは各カタログを検証します。読み取り権限がない項目の値はカタログから省略します。Apply、応答の再取得と再送、Undoの後は両インスタンスでプロジェクト改訂が一致する必要があります。JavaScript参照ホストに `--include-unreadable-parameter` を渡すと、値を読み取れない項目を同じカタログに加えて試せます。

1つの接続で権限が異なる場合を試すには、公開されている片方を `--read-only-instance INSTANCE` で指定します。両方のゲインは読み取れます。読み取り専用側ではPreviewとApplyが拒否され、保存の応答記録やプロジェクト改訂が変化しないことを確認します。続いて、読み取り専用側の値を保持したまま、もう片方を編集してUndoします。

```console
python examples/sdk/tools-editing/check_parameter_pipe.py --read-only-instance backing --host-adapter node examples/sdk/tools-editing/parameter-pipe-host.mjs --read-only-backing
```

macOSのAUv3パラメーターツリー試験でも、2つの実インスタンスに同じ権限検査を実行します。`copy` を読み取り専用とし、`mix` を編集してUndoします。ホスト確認の時点とUndo後に、両方のPCMを照合します。

編集を試す前に、チェッカーはホストが宣言した編集提案の対応機能を検証します。応答はフレーム上限内に収まる完全なUTF-8のJSONオブジェクトである必要があります。キーの重複や、JSONで許可されていない数値定数がある応答は拒否します。

保存して開き直す試験は、下のコマンドで実行できます。専用の一時JSONを使い、新しいホストプロセスで2台のゲイン、プロジェクト改訂、音声を照合します。再読込後は古い提案を拒否し、操作結果の再照会は元の接続に限られます。

```console
python examples/sdk/tools-editing/check_parameter_checkpoint.py
```

別のホストで再起動を試すには、`--host-adapter HOST_EXECUTABLE HOST_ARGUMENTS` を渡します。チェッカーは `--checkpoint` と `--reopen` を付けて起動し、カタログからプロジェクトとゲインのIDを取得し、アダプターが報告する実測PCMを照合します。JavaScriptの試験ホストは `--alternate-identity` でプロジェクトID、パラメーターID、開始改訂を変えて検証できます。

```console
python examples/sdk/tools-editing/check_parameter_checkpoint.py --host-adapter node examples/sdk/tools-editing/parameter-pipe-host.mjs --alternate-identity
```

macOSのAUv3保存アダプターは、実Audio Unitの試験プログラムを起動し、プラグイン状態をOSTFPに入れてSQLiteに保存します。SDK配布試験のAUv3手順で試験プログラムをビルドしてから、下のコマンドを実行します。開き直すたびにProject Syncのセッションが新しくなり、保存したゲインと音声が復元されます。

```sh
PYTHONPATH=sdk/python/src python3 examples/sdk/tools-editing/check_parameter_checkpoint.py --au-fixture --host-adapter python3 examples/sdk/tools-editing/au_parameter_checkpoint_adapter.py AU_PARAMETER_TREE_PROBE
```

<a id="verify-vst3-clap-checkpoints"></a>

Windowsでは、上のフィクスチャー手順でVST3ローダーとCLAPホスト試験プログラムを用意します。2つの試験プログラムとゲインモジュールのパスを渡すと、保存、再読込、Undoの出力を各チャンネル4サンプルずつ照合できます。

配布SDKでこの試験を実行するときは、OSTF_TEST_INSTALLED_PYTHONに隔離インストールしたwheelのディレクトリを、OSTF_TEST_INSTALLED_NPMに隔離インストールしたnpmパッケージのディレクトリを指定します。ネイティブアダプターはwheelを使い、JavaScriptの参照ホストと状態の読み取り処理はnpmを使います。

```powershell
python examples/sdk/tools-editing/check_parameter_checkpoint.py --vst3-clap-fixture --host-adapter python examples/sdk/tools-editing/vst3_clap_checkpoint_adapter.py VST3_PROBE VST3_MODULE CLAP_PROBE CLAP_MODULE
```

実VST3・CLAPのコマンドで `vst3_clap_checkpoint_adapter.py` の直後に `--direct-ostfp` を追加すると、指定先にOSTFPをそのまま保存します。保存改訂と操作結果は隣接するSQLiteの記録ファイルに保持します。開き直すときはOSTFPを読み、記録とバイト単位で一致してからプラグインを復元します。2ファイルは一緒に使います。この試験は書き込みを1プロセスに限定します。通常の再読込では内容の不一致を拒否します。編集やUndoの保存が中断した場合は `--direct-ostfp --reopen --recover-publication` を指定して開きます。手元のファイルが保存直前の記録と一致し、現在の保存改訂に対応する受付結果がある場合に限り、ファイルを書き出します。

macOSでは `au_parameter_checkpoint_adapter.py` の直後に同じ `--direct-ostfp` を追加できます。AUv3のUndo中断試験は `python3 examples/sdk/tools-editing/test_direct_checkpoint_publication.py --native-au AU_PARAMETER_TREE_PROBE` で実行します。

初回保存の中断にも同じ復旧操作を使えます。末尾が `.initial` の一時ファイルが、確定済みの初回保存記録と一致した場合に書き出します。一時ファイルとSQLiteの記録は一緒に保管します。初回保存が完了すると一時ファイルは移動されるため、後から削除したOSTFPはこの操作では復元できません。

Windowsの実プラグイン試験では、UndoをSQLiteに確定した直後にファイルの書き出しを中断します。元の要求と再送の両方で再読込が必要になることを確認し、復旧したOSTFPをバックトラックのゲイン変更前のファイルとバイト単位で照合します。再起動したホストは両トラックのPCMを復元し、前のセッションの編集を拒否して、新しい受付結果とUndo履歴で開始します。

`--host-adapter` より前に `--evidence FILE --host-build LABEL` を指定すると、要求・応答、実測PCM、SHA-256の識別情報を新規JSONファイルに出力します。アダプタースクリプトやプラグインの識別情報も残すには `--identify LABEL FILE` を追加します。試験が失敗すると証跡は作成されません。ネイティブ試験では、SQLiteファイルとその中のOSTFPの識別情報を別々に記録します。

```console
python examples/sdk/tools-editing/check_parameter_checkpoint.py --evidence checkpoint-trace.json --host-build javaScript-fixture
```

`--verify-evidence FILE` を使うと、ホストを起動せずに証跡を再検証できます。操作の要求・応答、PCM、保存したOSTFPの識別情報を試験の期待値と照合します。証跡と一緒に受け取った入力ファイルは、記録時と同じラベルを `--identify LABEL FILE` に渡して照合できます。

証拠の採取に `--source-commit`を使った場合は、そのコミットとバイト単位で同じチェッカーで照合してください。WindowsでスクリプトがCRLFに変換されている場合は、公開ソースZIPに収録されたチェッカーを使えます。

外部ホストが独自のインスタンスIDを使う場合は、`--host-adapter` より前に `--instance-ids LEAD_ID BACKING_ID` を指定します。ホストのカタログにある、互いに異なり再起動しても変わらないIDを使います。試験信号を識別するPCMのキーは `lead` と `backing` のままにします。試験記録はIDの対応を保持し、オフライン検証で使用します。以前の記録は既定の `lead` と `backing` を使います。

ホストが試験対象のゲインに `gain.linearMultiplier` を付けていない場合は、対象ごとに `--gain-id INSTANCE PARAMETER` を `--host-adapter` より前に指定します。たとえば `--gain-id lead level-a --gain-id backing level-b` は、ホストが公開した2つのIDを選びます。対象はパーセント単位で読み書きできるゲインです。記録にIDの対応を保存し、再起動後の照合と `--verify-evidence` によるオフライン検証に使います。

ネイティブの保存試験の証跡は改訂6です。各ホストプロセスで提案を送る前に `list-instances` を取得し、対象デバイスをカタログと照合します。改訂6では最初のApplyと保存失敗の試験にもこの確認を追加しました。改訂1〜5の証跡は当時の要求順で照合します。JavaScript試験の証跡は改訂2です。

新しいホストプロセスで最初のApplyを送る前に、2台のカタログが同じプロジェクトと想定したインスタンスを指し、開始時の改訂とゲイン値を返すことを確認します。不一致があれば編集を送信する前に試験を止めます。

保存済みチェックポイントを開き直した直後と、Undo後の結果を開き直した直後にも、2台のカタログを照合します。次の確定結果の照会や編集を送る前に、セッションID、改訂、保存済みのゲイン値を検証します。試験記録の要求順序は同じです。

アダプターの実行時のJSON応答とオフラインの試験記録を同じカタログ規則で検証します。JSONキーの重複、未対応のカタログ、別インスタンスの応答があれば、次の要求を送らずに停止します。

試験用の接続に2台だけの表示を許可した場合は `--require-instance-scope` を指定します。最初の照会と再起動後の編集セッションで、`list-instances` はその2台のIDだけを返す必要があります。`--verify-evidence` でも、改訂2以降の証跡に記録された一覧を検査できます。

同じ保存済みOSTFPを途中で保存せず2回開きます。1回目にプレビューした提案は、保存内容が同じで実行時の改訂も1から始まる2回目のプロセスで `wrong-target` になります。revision 4では両方の起動を記録し、拒否された適用、操作結果の不在、PCM、利用可能なOSTFPの識別情報を、最後に確定した保存版とオフラインで照合します。

Previewと別セッションでの再試行に先立ち、2台のカタログが想定したデバイスと開始時のプロジェクト改訂を示し、保存済みゲイン値を保持していることを確認します。2つ目のセッションのプロジェクトIDが新しい場合に、再試行へ進みます。過去のレポートは記録された要求順序で照合します。

OSTFPへの保存を確認する場合は、`--evidence` または `--verify-evidence` に `--require-saved-ostfp` を追加します。各段階でアーカイブの観測が必要です。実ファイルに保存する段階では、SQLiteに格納する場合は `medium: "sqlite"`、OSTFPを直接保存する場合は `medium: "file"` と報告します。チェッカーはプロセス終了後、指定先にある空でない保存ファイルの識別情報を記録します。直接保存の場合は最後に報告されたOSTFPと照合します。保存失敗時は指定先にファイルが残らないこと、最初の適用でアーカイブが変わり保存改訂が1つ進むことも確認します。既定モードでは、OSTFPの識別情報を含まない音声と通信の記録も検証できます。

`--require-saved-ostfp` と `--require-device-bindings` を併用すると、実行時に直接保存された各OSTFPをSDKの閲覧機能で開きます。読み取ったバイト列を報告済みのハッシュと照合し、各デバイスを保存済みProductionのチャンネルから解決します。プラグイン形式、製品ID、紐付いたネイティブ状態を検証します。この適合試験の上限はZIPが16 MiB、メンバーが1,000件、展開したデータが64 MiBです。オフライン照合は記録された識別情報と応答順序を確認します。

チェックポイントをSQLiteに保存するネイティブアダプターでは、`--require-saved-ostfp` と `--require-device-bindings` に `--artifacts DIR` を加えると、OSTFPの書き出しを保存して検証できます。アダプターは `--export-ostfp PATH` を受け取り、その段階を終えた後で、最後に保存したOSTFPのバイト列を新規ファイルへ書き出します。意図的に保存を失敗させる段階を除く6段階に、それぞれ段階名のファイルを用意します。`--verify-evidence` とともに同じ `--artifacts DIR` を指定すると、保存バイト列、デバイスの紐付け、記録されたプロトコルをオフラインで検証できます。

最初のApply前と2回目のApply直後のネイティブ状態を確かめるには、`--require-device-isolation` を追加します。その段階では、最終結果の書き出しに加えて、アダプターに `--export-ostfp-observation PHASE PATH` が渡ります。チェッカーは両デバイスの紐付いた状態のバイト列を比較し、編集対象の状態だけが変わることを確認します。オフライン検証にも同じフラグと `--artifacts DIR` を指定します。

Windowsの配布ワークフローはVST3とCLAPの試験用モジュールをビルドして保存とUndoの厳密試験を行い、`windows-tools-checkpoint` をアップロードします。JSONを再検証するにはその成果物をダウンロードします。元の4つのバイナリがある場合は、`--identify` で `vst3-probe`、`vst3-module`、`clap-probe`、`clap-module` の識別情報を照合できます。

macOSのワークフローも `macos-tools-checkpoint` を公開します。別のLinuxジョブが両方の記録をダウンロードし、プラグインを開かずに再検証します。`--verify-evidence` に `--expect-fixture au` または `--expect-fixture vst3-clap` を指定すると、対象のネイティブ試験を明示できます。

macOSのAUv3／CLAP混在試験でも中間のOSTFPを2個書き出します。`macos-au-clap-checkpoint` の `exports` ディレクトリに計8個を収録し、Linuxのジョブで両デバイスの保存状態の変化をオフラインで検証します。

macOSでは、同じAUv3製品を2インスタンス読み込む試験にも8ファイルの照合を適用します。2台は保存済みのチャンネルIDとデバイスIDで区別します。同一製品の2台を同じチャンネルに置いた模擬OSTFPでは、紐付けの入れ替えも検査します。

<a id="effect-roots"></a>
<a id="find-vst3-and-clap-in-selected-folders"></a>
### 選択したフォルダにVST3とCLAPを見つけます

不足している効果を取付けた後、ホストの絶対的な信頼できるローカル根をスキャンして下さい
制御ねじに。 `scan_effect_roots(roots)` リターン `EffectScan` なし
モジュールを実行します。 ホストは、それが信頼する正確な候補を決定します。
承認されたレコードからゼロアーグメントワーカー工場にマッピングを渡す。
あなただけの [inventory](#effect-discovery) ステップは労働者を始めます。

```python
from effect_roots import scan_effect_roots

scan = scan_effect_roots(installation_roots)
if scan.issues:
    raise ValueError(scan.issues)
approved = {item: factory_for(item.path) for item in scan.candidates if host_approves(item)}
inventory = scan.inventory(approved)
result = host.recover("lead", inventory, expected_revision=reviewed_revision)
```

| Stage | ホストの観察 |
| --- | --- |
| Scan | 根を重ねるなど、1つのパスごとの1つの候補。 バンドルは1つの候補です。 |
| Approve | 各レコードは、パス、フォーマット、および長さプレフィックスされた相対ファイル名、サイズ、コンテンツの SHA-256 ダイジェストをバインドします。 |
| プローブと負荷 | 各ワーカーが始まる前にチェックを外します。 変更されたファイルには、新しいスキャンと承認が必要です。 |
| Recover | ライブ形式と製品IDを一致させます。 成功の後に助成金を更新します。 |

スキャンはリンクとWindowsのポイントを分離します。 不完全なスキャンは作成できません
在庫。 制限は 64 ルーツ、16,384 ディレクトリエントリ、16 ディレクトリレベルです。
各ルート、および候補4,096の子孫、深さ24および512 MiBを含む。
安定したローカルディレクトリを使用します。 ダイジェストチェックは同時変更を防ぐことができません
検証とロードの間。 ホストはコードの信頼のために責任を負います、
チェック、パーミッション、ワーカーの分離の署名。

- 日本語　指定フォルダーを探索して候補を列挙します。ホストが許可した候補だけを読み込み、内容が変わっていたら再探索と再許可を求めます。
- Español Se enumeran las Carpetas メディカダス. ソロ se cargan candidatos autorizados. Si cambia el contenido, vuelva a buscar y autorizar.
- 简体中文　只扫描指定目录并加载宿主授权的候选项。内容变更后须重新扫描和授权。

```sh
export PYTHONPATH=sdk/python/src
python3 examples/sdk/tools-editing/check_effect_roots.py "$VST3_PROBE" "$VST3_MODULE" "$CLAP_PROBE" "$CLAP_MODULE"
```

<a id="effect-discovery"></a>
<a id="find-saved-effects-in-the-host-inventory"></a>
### ホストの在庫で保存された効果を見つける

効果が欠落している間ホストは混合されたVST3/CLAPのプロジェクトを開けることができます
取付けの後で再試して下さい。 信頼される、ホスト認証された工場だけを渡して下さい。 詳しくはこちら
工場は引数をとりず、コンテクストマネージャーを新しいワーカーに戻します。
ホストは各候補を一度プローブし、フォーマットと製品 ID を再度チェックします。
各スロットをロードするとき。 プロジェクトからのパスは実行されません。

```python
inventory = EffectInventory(authorized_factories)
with open_discovered_session(store, bindings, inventory, views, allow_instance, allow_parameter) as host:
    print(inventory.failures, host.unresolved)
    if "lead" in host.unresolved:
        revision = host.sync.project_revision
        updated = EffectInventory(rescan_authorized_factories())
        result = host.recover("lead", updated, expected_revision=revision)
        if result == "recovered":
            print(host.session.list_instances())
```

| Observation | 結果 |
| --- | --- |
| プローブ失敗 | 工場のラベルおよび例外のタイプ `inventory.failures` |
| ゼロか複数の厳密なマッチ | `not-found` あるいは `ambiguous` |
| 労働者は、異なるアイデンティティを開始または報告することはできません | `load-failed` あるいは `identity-changed` |
| 1つの検証済みのマッチ、現在のリビジョン | `recovered` 新規セッションとプロジェクト同期 |

未解決のスロットフォロー [不当な効果の処理](#missing-effects). ステープル
修正は RuntimeError を上げます。 保存された状態のエラーの propagate. 成功のアップデート
すべてのアクセス助成金。 コンテキストで、所有するすべての労働者とサブスクリプションを閉じます。
ホストは、ディスカバリー候補を調達し、どのコードが信頼されるかを決定します。
この例では、システムディレクトリや認証を列挙しません。 third-party DAWs.

- 日本語　許可済みの候補を調べ、形式と製品IDが一意に一致する機器だけを復旧します。重複や読み込み時の製品変更は報告し、未接続のまま保持します。復旧後は接続を再許可します。
- Español ソロ se recupera una coincidencia única de formato e identificador entre los candidatos autorizados. Los duplicados o cambios de identidad quedan 罪 conectar. Renueve los permisos tras recuperar el efecto.
- 简体中文　仅在已授权候选中格式和产品标识唯一匹配时恢复。遇到重复项或加载时标识变化则保持离线。恢复后须重新授权。

```sh
export PYTHONPATH=sdk/python/src
python3 examples/sdk/tools-editing/check_discovered_effects.py "$VST3_PROBE" "$VST3_MODULE" "$CLAP_PROBE" "$CLAP_MODULE"
```

[macOS 15 明示的な置換と欠損効果の検証](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/51041607490/job/157590904846)

<a id="missing-effects"></a>
<a id="open-ostfp-with-unavailable-effects"></a>
### 利用できない効果でOSTFPを開く

ワーカーがロードできない場合は、パス `None` そのインスタンスでexplicitを提供
`DeviceBinding` すべてのスロットのエントリ。 インスペクト `session.unavailable_effects` にほんご
信頼できるホスト制御の糸。 各不変なレポートは、インスタンス、チャネル、
デバイス、フォーマット、製品、保存状態アセット、SHA-256、およびファイルの実際の
`on_unavailable` 好み。 ユーザに欠落したDSPを報告します。 フォールバック音が無くなる
レンダリングされる。 デバイスを見逃すと、パラメータの付与や製造されたゲイン値はありません。
プロジェクトビューは、元のデータを保持します。 無効または非アクティブバインディングは例外を発生させます
プロジェクトを開くとき。 デバイスのバインディングが外部に変化しなくなった場合、リオープンします。

```python
session, sync = open_saved_plugin_session(
    project_id, {"lead": None, "backing": backing}, store, views,
    allows_instance, allows_parameter, bindings=bindings)
for effect in session.unavailable_effects:
    print("DSP unavailable", effect.device_id, effect.plugin_id, effect.on_unavailable)
session, sync = session.replace_saved_instance(
    "lead", None, loaded_worker, expected_revision=sync.project_revision)
```

| Windows と macOS リファレンスラン | 利用可能な制御 | 保存されたリビジョン |
| --- | --- | --- |
| リード欠落, バックイングを編集, やり直し、再び編集 | Backing | 1 → 4 |
| ワーカーなしでリオープン | None | 4 |
| 間違ったプロダクトIDを取除き、そして鉛を元通りにして下さい | Lead | 4 |
| すべての助成金を回復し、更新する | Both | 4 |

各成功 [replacement](#saved-replacement) 新鮮な助成金が必要です。
境界状態のアクティブ効果のみがカバーされます。 参照テストは欠落を注入します
ワーカーと演習は、両方のネイティブフォーマットですべての3つの保存された好みを保存します。
回復後に各デバイスの状態とステレオPCMを比較します。

- 日本語　読み込めない機器は保存状態と指定を保持し、ホストが利用不可と報告します。他の機器は編集可能です。復旧のたびに接続を再許可します。代替音声は生成しません。
- Español El anfitrión アナファ デ カダ efecto ausente y conserva su estado y likeencia. パーマイト編集者 los demás y renueva los permisos tras cada recuperación. genera オーディオ sustitutivo はありません。
- 简体中文　宿主报告缺失的效果器并保留其状态和偏好。其他设备仍可编辑。每次恢复后均需重新授权，不生成替代音频。

```sh
export PYTHONPATH=sdk/python/src
python3 examples/sdk/tools-editing/check_unavailable_effects.py clap "$CLAP_PROBE" "$CLAP_MODULE"
python3 examples/sdk/tools-editing/check_unavailable_effects.py vst3 "$VST3_PROBE" "$VST3_MODULE"
```

<a id="saved-replacement"></a>
<a id="replacing-one-worker-in-a-saved-ostfp-session"></a>
### 保存されたOSTFPセッションで1人のワーカーを置き換える

ホストが保存された状態から他の状態から効果を再ロードする必要があるとき、これを使用してください。
ワーカーはオープンします。 コントロールスレッドで、返されたセッションを呼び出します。
`open_saved_plugin_session` 現行のワーカーと別々に準備
同じフォーマットおよびプロダクトのための労働者。

```python
session, sync = session.replace_saved_instance(
    "lead", old_worker, new_worker, expected_revision=catalog["projectRevision"])
```

ホストは、ワーカーの寿命を所有しています。 成功の後に退職した労働者を閉じます。 成功を収める
handoff は、古いプロジェクト Sync を閉じ、 **すべて すべて** クライアントの付与。 購読と助成金
返されたセッションと同期を使用して再びアクセスします。 保存されたリビジョンは変更されません。
新しいセッションは、新しいアイデンティティと空のUndo履歴でリビジョン1から始まります。
スタレリビジョンとコンフリクトは、ランタイムエラーを発生させます。 読み込みまたは検証エラー
プロパゲート。 失敗は候補を破棄し、元のセッションをリフレッシュします。
この単一ライターの据え付け品は装置結合およびプロダクトを変更し続けます。

| Operation | 保存されたリビジョン | セッションリビジョン |
| --- | --- | --- |
| リードの編集 | 2 | 2 |
| OSTFPからリードをリロード | 2 | 1 |
| 両方のデバイスを編集し、取り消し | 6 | 5 |
| 両方を再起動し、古い提案を拒否する | 6 | 1 |

- 日本語　保存済みの同じ製品を再読込し、もう一方の機器を維持します。切替後は全接続を再許可します。準備中に別の編集が保存された場合、その編集とUndoを保持して切替を拒否します。
- Español Se recarga el mismo producto 罪 cerrar el otro dispositivo. Se renuevan todos los permisos. Si se Guarda otra edición durante la carga, se cancela la sustitución y se conserva la opción de shacer esa edicion.
- 简体中文　从存档重新加载同一产品，另一设备保持运行。切换后所有连接均须重新授权。若加载期间保存了其他编辑，宿主拒绝切换并保留该编辑及其撤销记录。

```sh
export PYTHONPATH=sdk/python/src
python3 examples/sdk/tools-editing/check_saved_replacement.py clap "$CLAP_PROBE" "$CLAP_MODULE"
python3 examples/sdk/tools-editing/check_saved_replacement.py vst3 "$VST3_PROBE" "$VST3_MODULE"
```

<a id="live-replacement"></a>
<a id="live-vst3-and-clap-replacement"></a>
### ライブVST3およびCLAPの取り替え

`ReferencePluginSession.replace_live_instance(instance_id, expected_backend, replacement, *, expected_revision)`
信頼できるホスト制御スレッドで実行します。 現在のスロット ID、正確なバックエンドオブジェクトを渡して下さい、
別の準備されたバックエンドと最後の観察されたプロジェクトリビジョン。 あなただけの
`replaced` 結果はルーティングを転送し、新しいリビジョンを返します。 ホストの所有物
両方の寿命。 成功の後に退職されたバックエンドを閉じます。 拒絶反応は、
再試行する前に、現在のバックエンドとカタログを更新します。 新規クライアントの付与を使用する
交換用。 この例では、永続的なレイアウト、プロジェクト同期、
グローバルなミックス取引とリアルタイムコールバック。

| プロジェクトの修正 | 参照ホストの観察 |
| --- | --- |
| 1 → 2 | リードゲインを編集し、2番目の変更をプレビューします。 |
| 2 → 3 | 同一の状態に置換します。 既存の顧客は鉛アクセスだけを失います。 新規のクライアントであっても、古い提案を申請したり、古い編集を解除したりすることはできません。 |
| 3 → 7 | バックアップを編集し、元に戻す。 ネイティブ状態とPCM出力の両方が、独自のベースラインにマッチします。 |

- 日本語　ホストが同じスロットの機器を差し替えると、旧接続からはその機器だけが消えます。再許可後も旧提案とUndoは使えません。保存や同期を伴わない参照ホストで両方の音声と状態の復元を確認します。
- Español Al sustituir un efecto, los クライアント pierden acceso ソロ a esa ranura. 非permiso nuevo tampoco 許可します reutilizar la propuesta ni deshacer el cambio anterior. Se comprueban ambos estados y señales 罪 persistencia ni sincronización.
- 简体中文　替换效果器后，原连接仅失去该槽位的访问权。重新授权也不能应用旧提案或撤销旧编辑。参考宿主在无持久化和同步的会话中验证两路音频及状态恢复。

ウィンドウズ x64 [ウィンドウズCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/51011253238/job/157487863558)

一致するプローブ実行可能とモジュールで、リポジトリのルートから各フィクスチャを実行します。

```sh
export PYTHONPATH=sdk/python/src
python3 examples/sdk/tools-editing/check_live_replacement.py clap "$CLAP_PROBE" "$CLAP_MODULE"
python3 examples/sdk/tools-editing/check_live_replacement.py vst3 "$VST3_PROBE" "$VST3_MODULE"
```

<a id="clap-pair"></a>
<a id="clap--two-instances-on-one-channel"></a>
### CLAP・1つのチャネル上の2つのインスタンス

[macOS 15 検証](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50995616050) · [Windowsのワークフロー](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50995616241) · [Source](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/49cea713cdf3694324d4dffdf06a24982a3f07fc)

Windowsのx64ローカルランも一緒に渡しました `--direct-ostfp` プローブパスの前に。 各Windowsは独立して8つの保存されたOSTFPの観察を再生しました。 2つのチェックは、独立したワーカープロセスを使用して、永続性と共有モジュール分離のための1つのネイティブプロセスを使用します。

同じゲインエフェクトを2台使い、片方の変更とUndoがもう片方の音声と保存状態に影響しないことを調べます。実DAWと市販プラグインは未検証です。

同じゲイン効果の2つのインスタンスを使用する. 1つのプロセスは編集の後でステレオのサンプルそして状態、逆の編集をテストし、破壊を兄弟姉妹化します. ザ・オブ・ザ・ザ・ OSTFP アダプターは2つの独立した労働者プロセスを使用します. 2つのデバイスをチェックする IDs 1つの共有されたプロダクションチャネルで再起動. 外部リンク DAWs 商業・商業 plug-ins 未検査のまま。

Dos instancias del mismo efecto de ganancia comparten un canal. Se comprueban el オーディオ estéreo y el estado por separado en un proceso. Dos procesos verifican la reapertura de OSTFP y la función deshacer.

同一通道上的两个增益效果器实例分别保存状态。在同一进程检查双声道音频及状态隔离，另用两个独立进程检查 OSTFP 重开和撤销。

| Action | リードゲイン | バックイングゲイン |
|---|---:|---:|
| 開く | 75% | 50% |
| 鉛を適用する | 25% | 50% |
| 裏付けを適用 | 25% | 25% |
| Undo バックイング | 25% | 50% |

CLAPの利益モジュールを造り、 `portable_dsp_clap_test` の応答を保存し、 `sdk/portable-dsp/examples/clap`. Python 3.12でリポジトリのルートから実行します。 PROBE と MODULE を実行可能かつモジュールパスに設定し、未使用のディレクトリを証拠に使用します。

```sh
"$PROBE" "$MODULE" --gain-pair
export PYTHONPATH=sdk/python/src
checker=examples/sdk/tools-editing/check_parameter_checkpoint.py
set -- --require-saved-ostfp --require-device-bindings --require-instance-scope --require-device-isolation --artifacts pair-exports
python3 "$checker" --clap-pair-fixture "$@" --host-build "CLAP pair" --evidence pair.json \
  --host-adapter python3 examples/sdk/tools-editing/clap_pair_checkpoint_adapter.py "$PROBE" "$MODULE"
python3 "$checker" --verify-evidence pair.json --expect-fixture clap-pair "$@"
```

ペアは、編集前に混合された製品、予期しない形式、エイリアスデバイスまたは異なるチャネルを拒否します。 VST3およびCLAPの組合せのための混合された備品を使用して下さい。

Windowsでは、`--vst3-pair-fixture` と `vst3_pair_checkpoint_adapter.py VST3_PROBE VST3_MODULE` を使用すると、同じVST3製品の2インスタンスを保存済みProductionの同一チャンネルで検査できます。混在試験と同じアーカイブとデバイス状態の検証オプションを使い、試験記録の照合時は `--expect-fixture vst3-pair` を指定します。

CIは `--source-commit` でソースの完全なSHAを記録します。ローカルで同じ検証を行うには、記録されたコミットをチェックアウトし、`--verify-evidence` に完全なSHAを指定します。検証ツールは期待するSHAと自分自身のファイル識別情報を記録と照合します。以前の記録はこの指定を省いて検証できます。

保存済みデバイスを照合するには `--require-device-bindings` を追加します。参照ホストは、選択した各インスタンスの `savedDevice.channelId` と `savedDevice.deviceId` を一覧で返します。2台は異なる保存済みデバイスを指し、再起動後も対応が変わらない必要があります。同じ製品を同一チャンネルに2台挿すこともできます。

```console
python examples/sdk/tools-editing/check_parameter_checkpoint.py --verify-evidence checkpoint-trace.json
```

<a id="check-saved-devices-in-an-independent-host"></a>
<a id="run-the-saved-device-check-against-a-daw-adapter"></a>
#### 保存先の照合をDAWアダプターで実行

VST3・CLAP試験では、チェックポイントのパスに専用のDAWプロジェクトを用意し、lead側にモノラルのVST3ゲイン、backing側にステレオのCLAPゲインを配置します。初期値は順に75%と50%です。チェッカーはカタログのIDで各ゲインを指定し、25%に変更します。参照試験と同じ入力信号を使い、マスター処理の前にDAWの各経路からPCMを取得します。

```text
lead     [ 1, -0.5,  0.25, 0]
backing  [ 1, -0.5,  0.25, 0] (L)
         [-1,  0.5, -0.25, 0] (R)
```

ホストのインスタンスIDと、保存済みチャンネル・デバイスのIDを分けます。接続が始まるたびに実プロジェクトから `savedDevice` を解決し、編集を受け付ける前に現在の一覧を返します。実際に観測した状態から `OSTF_PCM` と `OSTF_SAVED` を標準エラーに出力します。実行時とオフラインの検査で、同じID・PCM・保存改訂・アーカイブのハッシュを照合します。

```console
python examples/sdk/tools-editing/check_parameter_checkpoint.py --vst3-clap-fixture --require-instance-scope --require-device-bindings --require-saved-ostfp --evidence daw-checkpoint.json --host-build DAW_BUILD --host-adapter HOST_EXECUTABLE HOST_ARGUMENTS
python examples/sdk/tools-editing/check_parameter_checkpoint.py --verify-evidence daw-checkpoint.json --expect-fixture vst3-clap --require-instance-scope --require-device-bindings --require-saved-ostfp
```

この手順が検査するのは、2台のゲイン経路とその保存状態です。独立DAWの相互運用結果を示すときは、実測証跡と一緒に、試したDAWのビルド、アダプター、プラグイン、試験プロジェクトを記録します。

[Portable DSPのCLAPサンプルをビルドする](../../../sdk/portable-dsp/README.md#build-the-optional-clap-gain-effect)

<a id="control-vst3-and-clap-from-one-client"></a>
<a id="use-one-client-for-vst3-and-clap"></a>
### 1つのクライアントからVST3とCLAPを操作する

同じ `--clap` コマンドで、1つのプロジェクトセッションに両フィクスチャーを開きます。クライアントは見えるインスタンスを列挙し、型付きカタログを読み、編集をプレビュー・確定し、ゲインを読み戻して対象をUndoします。どちらの形式にも同じ提案エンベロープを使います。試験では両方のゲインを25%にし、Undoで各インスタンスの元の状態バイト列を復元します。編集対象外のデバイスの状態は維持します。プロジェクト改訂は共有されるため、別インスタンスの変更でも古い提案は失効します。非公開のインスタンス、別インスタンス宛ての要求、書き込み権限取り消し後のUndoを拒否します。

各試験アダプターは線形ゲインの意味を `semantic.id: gain.linearMultiplier`、`source: adapter`、`unit: percent` で宣言します。クライアントはこの情報で許可済みカタログから操作対象を探し、戻されたパラメーターIDを提案に使います。ネイティブ値への変換は各アダプターが行います。意味情報を提供できない操作項目では省略できます。

両デバイスが条件に合う場合は、編集案を作る前にクライアントが対象インスタンスを選びます。列挙ではどちらの状態もプロジェクト改訂も変わりません。読み取り専用クライアントはこの手順から提案を作れません。

プレビュー後に、アダプターのカタログIDを `gain` から `output-gain` に付け替えるケースを試します。実プラグインとネイティブIDは同じままです。カタログ改訂が変われば `catalog-changed`、旧IDが権限の対象外なら `denied` となり、書き込みは発生しません。アダプターも適用直前に改訂を照合するので、ホストでの照合後に変更があった場合も検出できます。クライアントは新しいカタログを読んで再提案し、適用とUndoを確認します。

62.5%への編集を確定した後でパラメーターを付け替えます。古いカタログでUndoを要求しても、ネイティブ状態とプロジェクト改訂は変わりません。新しい提案で12.5%に変更し、そのUndoで両形式の62.5%の状態をバイト単位で復元します。

同じ試験で編集側、ミキサー、読み取り専用クライアントを開き、1つのプロジェクト改訂を共有します。編集側には1台、ミキサーには両方のデバイスが見えます。両方の書き込み可能なクライアントが同じVST3に同じ要求IDを使っても、自分の確定結果だけを取得できます。各クライアントは、自分の編集のうち現在Undoできる最新のものを取り消せます。制限付きの編集側を切断すると、その接続からの列挙、カタログ、提案、確定結果、Undoへのアクセスが失効します。ミキサーは両デバイスの読み取りと編集を続けられます。

各クライアントをProject Syncの購読に結び付けます。ホストがVST3の編集側を曲名だけの購読に変更すると、以前の接続では列挙、編集、確定結果の回収、Undoができなくなります。新しく接続しても旧接続の確定結果は取得できません。別のクライアントは購読を続け、確定したゲインを読み、CLAPデバイスを編集できます。確定改訂の公開はホストの制御経路で行います。

ApplyとUndoは通常の結果を返す前に確定したゲインを公開します。プレビュー、古い提案、確定結果の再取得ではビューを作り直しません。一時的にビューを取得できなかった場合、クライアントには実機への適用が済み、公開が保留されていることを伝えます。次の編集確定を受け付ける前に公開を再試行します。

実機の読み取り中にクライアントが切断すると、カタログの応答を破棄し、プレビュー・Apply・確定結果の回収・Undoを拒否します。拒否した書き込みは実機の状態とプロジェクト改訂を保持します。信頼されたホスト側のUndoは引き続き使えます。Windowsの両形式の試験は、Apply直前の2回目も含め、読み取りの直後に切断を起こします。

JSONパイプのアダプターは、受信したフレームを処理する前と、ホストが書き込む直前に、渡された接続状態を確認します。どちらかの時点で切断を検知した場合は、要求を破棄してクライアントの権限を閉じます。切断前に確定した編集はそのまま表示されます。新しい接続から現在のプロジェクトは読めますが、旧接続の処理結果を取得したり、そのUndoを使ったりすることはできません。

Project Syncの公開が保留されている間に、確定した要求と同じID・バイト列を再送すると、適用済みの結果と `sync: pending` が返ります。再書き込みは発生しません。新しい編集の確定とUndoの確定は公開を待ちます。公開後は同じ確定結果を保留表示なしで取得できます。

Pythonの参照実装 `ReferenceParameterClient` は、クライアントをホストが許可した範囲に紐付けます。`list_instances()` と `read_catalog(instance_id)` で操作対象を調べます。`preview_change(instance_id, proposal)` が検査した提案バイト列を、`apply_change(instance_id, proposal)` はホスト側の確認処理に渡します。確認を断ると `confirmation-declined` が返ります。承認後もホストが権限と提案を再検査します。`undo_change(instance_id)` もホストに確認を求め、確認対象のプロジェクト改訂を前提にします。確認中に別の編集が確定すると、そのUndoは `stale` になります。`close()` でこのクライアントの権限を終了します。`--clap` の再現試験は、両形式の実プラグインでこのローカル操作を確認します。

適用の応答を失った場合は、`apply_change` に呼び出し元が決めた `request_id` を渡し、同じ接続中に `read_change_receipt(instance_id, request_id)` で結果を照会します。確定時の改訂と値は、その後にUndoしても確認できます。照会に伴う確認、再適用、ビュー通知はありません。`sync: pending` は編集が確定し、ビューの公開が保留中であることを示します。同じIDと同じバイト列での再試行では確定結果を返し、バイト列が異なる場合は `request-id-conflict` を返します。別のクライアントからは照会できず、元のクライアントも読み取りか書き込みの権限を失ったり接続を閉じたりすると照会できなくなります。

ローカルのパイプ接続では、クライアントを別プロセスで実行します。同じ実プラグインを指定し、`python examples/sdk/tools-editing/check_parameter_pipe.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE` を実行します。ホストはバイナリのパイプ2本でクライアントを起動し、接続に1つの権限を割り当てます。UTF-8のJSONを1行ずつ交換し、改行込みで1行128 KiBまで受け付けます。`method` と、操作に必要な `instanceId`、`requestId`、元の提案をJSON文字列として渡します。操作は `list-instances`、`read-catalog`、`preview-change`、`apply-change`、`read-change-receipt`、`undo-change` です。変更を確認するのはホストです。上限を超えた行や途中で途切れた行を受け取ると接続を閉じます。ホストが起動したプロセスが確認中に終了した場合は、書き込み前に権限が失効します。これはローカル接続の参照プロトコルです。

参照パイプとMCPはインスタンス一覧の応答スキーマを公開します。一覧には参照できるインスタンスのID、ネイティブ形式、プラグインIDが入ります。空の一覧も正常な応答です。外部チェッカーは、このスキーマを公開しない旧ホストにも対応します。

参照試験のクライアントは、編集を要求する前に各カタログのインスタンスID、ネイティブ形式、プラグインIDが一覧と一致することを確認します。2台を使う試験では、開始時の両カタログのプロジェクトと改訂番号も照合します。

このコマンドは、同じホストに Node.js の別プロセスを接続して、同じ編集を再現します。先に `sdk/typescript` で `npm run build` を実行します。Node.js は TypeScript SDK で両形式の型付きカタログを読み、提案を組み立てます。Python と Node.js は同じプロジェクトで操作ID `gain` を使いますが、権限と確定結果は接続ごとに管理されます。Node.js側の試験では、同じバイト列を再送すると自分の確定結果が戻り、異なるバイト列では競合になり、Undoで両形式のネイティブ状態が戻ることを確認します。

新しい接続では `{"method":"describe"}` から始められます。応答に `ostf-tools-parameter-pipe` の識別子、`revision`、`maxFrameBytes` と、`methods[].inputSchema` に各操作のリクエストを表すJSON Schemaが入ります。`hostConfirmation` は新しい編集にホストの確認が必要な操作を示します。`proposalCapabilities` はSDKのTools機能交渉に渡せます。ここで取得するのは接続方式の仕様です。各プラグインの現在の権限は、インスタンスを列挙してカタログから確認します。読み取り専用のクライアントには `apply-change` の入力も公開されますが、そのクライアントからの編集はホストが拒否します。

任意のMCP標準入出力アダプターは、これらの操作を `ostf_*` ツールとして公開します。ツールの入力スキーマは参照パイプの契約から作り、リクエストの検証も共用します。[任意のMCP依存関係](../../../../../../sdk/portable-dsp/examples/standalone/requirements-mcp.txt) がある環境で `python examples/sdk/tools-editing/check_parameter_mcp.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE` を実行すると、別プロセスのJSON-RPCクライアントがツールを発見して呼び出します。参照ホストが実プラグインを読み込み、権限を付与し、適用とUndoを承認するか判断します。アダプターはその結果を構造化データで返します。この検証は付属の試験ホストとローカルの標準入出力を使用します。 [MCPツール仕様](https://modelcontextprotocol.io/specification/2025-11-25/server/tools)

MCPの権限試験では、1つの接続から実VST3と実CLAPの両方を表示します。読み取り専用のCLAPへのPreviewとApplyを拒否したあと、VST3の編集とUndoを行います。プロジェクトの改訂が進んでも、CLAPのパラメーターとプラグインの内部状態が保持されることを検証します。

別のMCP試験では、ホストの承認中に機器を書き込み可能から読み取り専用に切り替えます。Applyの承認中に切り替えると、書き込み、改訂、応答記録、Undoは発生しません。Undoの承認中に切り替えると、確定済みの編集と改訂が保たれます。どちらの場合も、機器の値は引き続き読み取れます。

承認中に手動でデバイスの値を変えると、クライアントは `isError: true` と `structuredContent.status: "stale"` を受け取ります。テキストにも同じ結果が入ります。両方のカタログを再度読み、拒否した提案の適用結果とUndoが作成されていないことを確認します。

```mermaid
flowchart LR
    Agent["MCP client"] -->|"tools/list · tools/call"| Adapter["MCP stdio adapter"]
    Adapter -->|"OSTF Tools"| Host["OSTF Tools host"]
    Host --> VST3
    Host --> CLAP
```

`python examples/sdk/tools-editing/check_parameter_mcp_lifecycle.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE` で、取り消しと要求が重なった場合を確認できます。ホストがプラグインへの書き込み前に取り消しや切断を検知すれば、その書き込みは行いません。変更の確定後に取り消しが届いた場合は、確定済みの変更が残り、同じ接続からApplyの結果を照会できます。取り消されたMCP要求への応答を重複して返すことはありません。同じ操作IDと同じ提案バイト列を持つ要求が重なった場合は、両方に同じ確定結果が返ります。 [MCPの取り消し仕様](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/cancellation)

DAWへの組み込み時は、`serve_parameter_mcp` に `run_on_host(operation, is_cancelled)` を渡せます。この関数は `operation()` をDAWの制御スレッドへ渡し、処理後に結果を返します。ホストの確認画面は `is_cancelled()` を参照し、取り消された要求の確認を閉じられます。アダプターはネイティブ書き込み前に取り消しを確認し、接続終了時の処理も同じ制御スレッドへ渡します。専用の参照制御スレッドを使った試験は `python examples/sdk/tools-editing/check_parameter_mcp_lifecycle.py --scheduled VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE` で実行できます。

`python examples/sdk/tools-editing/check_parameter_mcp_saved.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE` で、同じホスト制御スレッドを使い、OSTFPへの保存まで確認できます。SQLiteのロールバックジャーナルとWALで試験します。保存候補を作った後、保存を開始する前にホストが取り消しを検知すると、プラグインを元に戻し、直前のアーカイブを保ちます。保存の確定後に取り消しても、確定したアーカイブは残り、同じMCP接続から結果を照会できます。新しいインスタンスで両形式とも25%に復元され、スコアとWAVは元のバイト列と一致します。Undoの保存を開始する前に取り消すと、保存済みの編集が残り、Undoを確定すると編集直前のOSTFPと完全に同じバイト列が戻ります。

MCPの保存試験では、適用の保存に失敗して元に戻せない場合に、ホストプロセスを再起動します。開き直したセッションは最後に保存したOSTFPを読み込み、失敗した書き込みの成功記録は見つからず、閉じたセッション宛ての提案を拒否します。新しいセッション向けに作った提案は同じ保存済みOSTFPを基準に保存とUndoを実行できます。

中断したUndoにも固有の保存記録の識別情報があります。Undoが確定していなければ、新しいホストはその前に確定した適用と保存済みOSTFPを保持します。適用の成功記録は保存ストアに残りますが、閉じたMCPセッションのどちらのリクエストIDも新しい接続には引き継がれません。

適用を保存した後、その応答が返る前に別の保存が入ることがあります。MCP参照ホストは両方の保存に対応する正確な成功記録を保持します。古いネイティブ状態へ戻せない場合は再オープンが必要です。先の適用のUndoでは後から保存された状態を上書きできません。

ネイティブ状態を元に戻せてもプロジェクトの再オープンが必要な場合、参照ホストは最後に公開したカタログを保持し、そのプロジェクトのすべてのインスタンスで新しい書き込みとプレビューを拒否します。開き直せば最新の保存済みデータを読み、その改訂に対する提案を作れます。

保存を伴う編集では、参照ホストがApplyやUndoを確定する直前にも権限を確認します。保存候補の作成中に書き込み権限が取り消された場合、プラグインの内部状態を元に戻し、保存済みOSTFPのバイト列、改訂、ホストのUndo履歴を保ちます。

SQLiteにUndoの準備記録が書かれた後、編集が確定する前に権限を取り消すケースも検証します。対応する保存の応答記録ができるまで、その準備記録を使ってUndoすることはできません。ホストが書き込み権限を戻すと、改訂が同じままであれば同じリクエストを確定できます。

VST3のMCP提案が承認待ちの間に、同じホストの別クライアントがCLAPのゲインを50%から12.5%に変更して確定します。MCPの提案は `stale` となり操作結果は作られません。CLAPの操作結果は確定したクライアントに残ります。保存済みCLAPを開き直すと12.5%が再現され、そのクライアントのUndoで編集直前のOSTFPがバイト単位で復元されます。

Undoの応答を回収したい場合は、`undo-change` に `instanceId` と `requestId`、取り消したい編集が確定した時の `projectRevision` を渡します。Undoが確定した後、同じ接続でその操作IDを `read-change-receipt` に渡すと結果を照会できます。同じIDと改訂を再送しても後で確定した編集には触れず、元のUndoの結果を返します。異なる改訂やApplyに同じIDを使うと `request-id-conflict` になります。保存が確定しなかったUndoには照会結果がありません。`instanceId` だけを渡す従来のUndoも使えます。

macOSでは `xcrun clang++ -std=c++17 examples/sdk/tools-editing/au_mixer_probe.cpp -framework AudioToolbox -framework CoreFoundation -o /tmp/ostf-au-mixer` で試験ホストをビルドし、`PYTHONPATH=sdk/python/src python3 examples/sdk/tools-editing/check_au_mixer.py /tmp/ostf-au-mixer` を実行します。Apple標準のMultichannel Mixerを開き、音量パラメーターを列挙し、OSTF Toolsで100%から25%に変更します。ネイティブ状態をプロパティリストに保存し、新しいインスタンスでそのゲインが復元されたかを報告します。対象を特定した保存済みパラメーター値を新しいインスタンスへ再適用する経路も照合します。Undoで100%に戻します。試験対象はOS標準Audio Unitの制御経路です。 [Apple Multichannel Mixer](https://developer.apple.com/documentation/audiotoolbox/kaudiounitsubtype_multichannelmixer)

同じAU試験では48 kHzのモノラルFloat32の固定信号をオフラインで処理します。初期状態、25%に変更した後、新しいミキサーに保存値を再適用した後、Undoした後のサンプルを照合します。macOSの実測では512フレームのブロックを4回処理した後、入力 `[0.5, -0.25, 0.125, -0.5]` に対する25%時の出力は `[0.125, -0.0625, 0.03125, -0.125]` でした。再適用後は変更直後と一致し、Undo後は初期出力に戻りました。 [Apple AudioUnitRender](https://developer.apple.com/documentation/audiotoolbox/audiounitrender%28_%3A_%3A_%3A_%3A_%3A_%3A%29)

AUの試験では、曲の開始時のゲインをOSTFPにも保存します。Productionの `automation[]` でAUデバイスとスコープ付きのパラメーターIDを指定し、Source Tick 0に数値のステップ点を置きます。25%のゲインは正規化値 `0.25` として保存します。OSTFPを開き直してプラグインとパラメーターの識別子を確認し、新しいミキサーに保存値を適用します。このサンプルが保存するのは曲頭のオートメーション点です。ネイティブ状態は任意で、この例では `stateAssetId` を指定しません。

AUの時刻指定試験では、保存したSource Tick 16のゲイン25%を読み直し、48 kHzのサンプル375に対応付けます。ネイティブ試験ではレンダー直前にイベントを渡し、AudioToolboxの戻り値、実際にPCMが変化した最初のサンプル、即時のステップ変化からのずれを記録します。

Apple標準のMultichannel Mixerはイベントを受理し、読み戻しは25%でした。音声はサンプル376から徐々に変化し、サンプル375で切り替わる波形と比べるとブロック内の137サンプルが異なりました。このミキサーでサンプル単位の正確なステップ再生は確認できませんでした。 [macOSの測定結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47559121591/job/145796031956)

イベントを1回予約し連続4096サンプルを測ると、サンプル1536から測定末尾までPCMは絶対誤差0.000001以内で25%の期待波形と一致しました。 [macOSの追加測定](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47559359603/job/145796785973)

このAU参照例の共通カタログでは即時ゲイン変更を許可しています。共通の提案検証は25%への即時変更を受け付け、サンプル375を指定した同じ変更を拒否します。

同じプロセス内で登録するAUv3の試験用ユニットも、共通ホストで操作します。下位32ビットが同じ2つのアドレスを使い、`9007199254740993` のゲインだけを変更してUndoし、`1` のゲインが変わらないことを確認します。試験範囲はパラメーター操作です。

Node.jsのクライアントはTypeScript SDKでAUv3カタログを読み、即時変更の提案をPython参照ホストへ返します。ホストはPython SDKで作成した提案と内容を照合し、Node.jsから受け取った提案を対象のゲインに適用します。

同じ試験では、製品ID、アドレス、初期値が一致するインスタンスを2個開きます。最初のインスタンス宛ての提案をもう片方へ適用すると拒否されます。もう片方の値は変わらず、最初のインスタンスの確定結果やUndoも現れません。

AUv3の試験では、48 kHz・モノラルFloat32の固定入力を2つのインスタンスに通します。プレビュー中はいずれの出力もゲイン75%です。確定で対象の出力が25%になり、Undoで75%に戻ります。もう片方の出力は75%のままです。

AUv3のOSTFP試験では、同じ64ビットのパラメーターアドレスを別々のProductionデバイスのSource Tick 0に保存します。mix側の点を25%に変更してOSTFPを開き直し、対応するインスタンスに適用します。もう片方の保存値と出力は75%のままです。

別のAUv3試験では、fullStateForDocumentをバイナリのプロパティリストとして取得し、OSTFPのデバイス状態素材から同じバイト列を読み戻します。新しいプロセスで状態を渡し、保存した2つのパラメーターとオフラインPCM、もう片方の出力を照合します。

同じ状態置換APIは形式 `au` にも対応します。AUv3試験では選択したデバイスに紐付く状態素材だけを差し替え、TypeScriptとPythonが返したOSTFP全体をバイト単位で照合してから、別プロセスで対象を復元します。

AUv3の保存試験ではSQLiteのDELETEとWALを使います。別の接続からApply後のOSTFPを確認し、Undo後は元のOSTFPとバイト単位で照合します。参照ホストはProject Syncビューの生成時に両方のデバイスをレンダーし、保存された改訂ごとにPCMを確認します。

中断試験では、音声が25%になりUndo計画が保存された後にApplyを止め、音声が75%に戻った後にUndoを止めます。直近の確定済み音声に戻り、保存済みOSTFPと確定結果を保持した状態で、同じ要求IDを再試行します。

AUv3の保存試験では、別の接続で確定した改訂と保存記録を確認した後、SQLiteからの応答が失われる状況も模擬します。ホストは保存記録からApplyとUndoの結果を復旧します。同じ要求IDを再送しても、OSTFPの保存改訂と両方の音声出力は変わりません。

任意のMCP依存関係を入れた環境で python examples/sdk/tools-editing/check_saved_au_mcp.py AU_PARAMETER_TREE_PROBE を実行すると、別プロセスからAUv3の保存ホストを検証できます。MCPクライアントは確定後にApplyとUndoの応答を中断し、同じ接続で確定結果を読んで要求を再送します。

AUv3の保存を伴うMCP試験では、2つ目のインスタンスも読み取り専用で表示します。編集が拒否されたときに承認要求や応答記録が作られず、1つ目の保存とUndoを通じて2つ目のパラメーター値、内部状態、音声が保たれることを検証します。

AUv3のMCP試験では、編集したインスタンスへのアクセスを取り消し、もう片方は引き続き照会できることを確認します。新しいサーバーは同じSQLiteの保存内容を新しいプロジェクトIDで開きます。新しい接続に以前の確定結果とUndoは引き継がれず、以前の提案は対象プロジェクトが異なるため拒否されます。

別のAUv3試験では、Source Tick 16に保存したゲイン点を48 kHzのサンプル375に予約します。512サンプルすべてと次のブロック、もう片方の出力を照合します。この試験にはユニット固有の予約APIを使い、共通編集カタログは即時編集を公開します。

AUv3のオフライン参照ホストは、確認済みのゲインアドレスに1ブロック分の時刻指定を許可できます。確認の前後で共通提案を照合します。古いブロック、未許可のアドレス、範囲外の点、取り消された権限ではレンダーを実行しません。有効な提案は許可を1回使ってPCMを返します。

Node.jsのクライアントは許可済みAUv3カタログとホスト発行のブロックを読み、TypeScript SDKで時刻指定提案を作って検証します。PythonホストはPython SDKで作った提案と照合し、Node.jsの提案を使って実ユニットを1回レンダーします。

AUv3の2点試験では、OSTFPのSource Tick 8と16を読み、187.5サンプルを偶数の188へ丸め、もう片方の375は正確な値を使います。ゲインは75%、25%、50%の順に変わります。同じ位置、逆順、上限超過の点を拒否し、ネイティブ試験も予約前に点の一覧をすべて検証します。

連続する2ブロック目は、AUv3のパラメーターツリーから読み戻した50%で始まります。古い75%を前提とした提案を拒否し、次のOSTFPの点を曲頭からのサンプル516と1008に対応付け、87.5%と12.5%に切り替えます。2ブロックすべての音声と、もう片方の出力を照合します。

AUv3の境界試験はSource Tick 512でテンポが変わります。曲頭からのサンプル511を最初のブロックの末尾、512を次のブロックの先頭に置いて照合します。別の入力ではSource Tick 512と513が偶数丸めにより同じサンプル512に重なるため、予約前に拒否します。

AUv3固有のランプ試験ではサンプル508からゲインを変え、516で25%に到達します。最初のブロック末尾は56.25%、次の先頭は50%です。レンダーの呼び出しをまたいでランプを保持し、もう片方の出力も確認します。この試験は共通のステップ提案とは別の経路です。

AUv3の保存ランプ試験ではOSTFPからProductionの線形ゲインを読み取ります。一定テンポでは1本のランプを使います。サンプル512でテンポが変わる例では、そこで区間を分けて2本にし、元のSource Tick上のゲイン曲線を再現します。サンプル位置に端数がある端点は予約前に拒否します。

別のテンポ変更試験では、曲頭からのサンプル506と510にランプを予約します。両方が同じブロックで始まり、最後のランプは512で終わります。予約前に一覧全体を検証し、ブロック外の開始位置や重なるランプは拒否します。

AUv3の例では、線形ゲインをステップ変更とは別に許可します。ホストはオフライン処理の1ブロックに対して対象パラメーターを許可し、開始位置・長さ・到達値を確認して、承認後にレンダーします。連続するランプとテンポ変更位置で分割したランプの両方を、OSTFPに保存されたカーブと照合します。

ホストが照会を有効にした接続では、ローカルパイプの read-timed-offer またはMCPの ostf_read_timed_offer を呼び出せます。たとえば、許可されたクライアントは、48 kHz・512フレームのブロックでリードのゲインに線形ランプを2点まで指定できると分かります。ブロックが失効するとホストは空のオファーを返します。test_timed_offer.py で照会を検証できます。AUv3のMCP再現試験では別プロセスから同じ照会を行います。

preview-timed-render でランプ案を検査し、render-timed でオフラインのPCMを要求します。MCPでは ostf_preview_timed_render と ostf_render_timed を使います。どちらもオファーを照会した接続から呼び出します。ホストが確認後に一度だけレンダーを開始します。AUv3の再現試験では512サンプルすべてを照合し、別インスタンスや再送では同じブロックを使えないことを確認します。

WindowsのVST3とCLAPのゲイン試験でも、ステップ操作に同じローカルパイプの契約を使います。形式ごとに check_native_automation.py を実行すると、フレーム1と3のゲイン変更、25%の保持値、別接続と再送を拒否する動作を確認できます。

VST3とCLAPのフィクスチャを指定して check_timed_step_mcp.py を実行すると、別プロセスのMCPクライアントからステップ操作を再現できます。照会、プレビュー、ホストの拒否、承認後の1回のレンダー、再送の拒否を検証します。VST3はモノの4サンプル、CLAPは2チャンネル分の各4フレームを返します。

PCM配列を読む前に audioFormat を確認します。CLAPのステレオ例では、planar はチャンネル0の4サンプルの後にチャンネル1の4サンプルが続く並びです。interleaved では1フレームごとにチャンネル順でサンプルが並びます。サンプル数が合わない場合や有限数でない値がある場合は、ホストがエラーを返します。

時間指定の各操作では、ローカルパイプの記述とMCPのツール一覧が同じ outputSchema を公開します。クライアントはサンプルを読む前に、オファーやレンダー結果の構造を検証できます。別プロセスのVST3・CLAP MCP試験で、公開スキーマと実際の応答を照合します。

PCMが1件の応答に収まらないときは、レンダー結果に audioArtifact が返ります。read-timed-audio または ostf_read_timed_audio でバイト範囲を読み出し、結合後にSHA-256を照合します。サンプルの並び順は audioFormat で確認できます。check_timed_audio_mcp.py を実行すると、別プロセスから1秒分のステレオPCMを取得する試験を再現できます。

レンダー完了後に応答を受け取れなかったら、元のインスタンスIDとブロックIDで、同じ接続から read-timed-audio-result または ostf_read_timed_audio_result を呼び出します。MCP試験では元の応答を取り消し、音声IDを照会し直して、再レンダーせずに全バイトを照合します。

check_timed_audio_mcp.py にAUv3のパラメーターツリープローブを渡すと、49152フレームのモノ音声を検証できます。試聴には96個のネイティブブロックがあり、冒頭付近と末尾付近でゲインを変えます。クライアントが回復したPCMを全バイト照合し、ホストはもう一方のプラグインのゲインが初期値のままであることを確認します。

インストール済みのPortable DSP C ABIライブラリを、check_timed_audio_mcp.py の --portable-dsp に指定します。ステレオ音声を3区間に分けて固定ゲインを適用し、元のMCP応答を取り消した後に768000バイトすべてを照合します。独立ライブラリの既存C ABIを使います。

独立例の portable_dsp_gain_timeline を check_timed_audio_mcp.py の --portable-ramp に指定します。DSPのブロック境界をまたぐ2本の連続したランプを処理し、MCP応答を取り消した後に768000バイトすべてを照合します。

Portable DSPのランプ再現試験に --dsp-block-frames 511 を指定すると、処理ブロック幅を変更できます。回復したPCMは512フレームの場合と一致します。独立例では1、257、1024、48000フレームでも全体の音声が一致することを確認します。

<a id="clap-value-rescan"></a>
<a id="read-a-clap-value-notification"></a>
### CLAPの値更新通知を確認する

CLAPのテストホストとゲインモジュールをビルドし、値更新の試験を実行します。有効な状態を復元すると、実機が `CLAP_PARAM_RESCAN_VALUES` を1回通知します。参照ホストは新しい値を読み、カタログ改訂とプロジェクト改訂を維持します。復元前にプレビューした提案は、前提としていた現在値と合わなくなったため `stale` が返ります。新しい値で編集してUndoすると、復元直後の状態に全バイト一致で戻ります。失敗した復元では通知は発生しません。

```powershell
python examples/sdk/tools-editing/check_native_parameter.py --clap-value-rescan $ClapHost $ClapGain
```

<a id="clap-metadata-rescan"></a>
<a id="read-a-clap-metadata-notification"></a>
### CLAPのメタデータ更新通知を確認する

`portable_dsp_metadata_clap_fixture` をビルドし、そのモジュールのパスを指定します。最初の有効な復元で `Gain` が `Recalled gain` に変わり、メタデータと値が同時に通知されます。参照ホストは名前を読み直し、カタログ改訂のみを進めます。ゲインが同じでも古い提案は拒否されます。2回目の復元は値だけを通知します。新しい提案のApplyとUndoで、元の状態バイト列を復元します。

```powershell
python examples/sdk/tools-editing/check_native_parameter.py --clap-metadata-rescan $ClapHost $MetadataFixture
```

<a id="vst3-metadata-rescan"></a>
<a id="read-a-vst3-title-notification"></a>
### VST3のパラメーター名変更通知を確認する

Windows用フィクスチャーを `-DOSTF_VST3_METADATA_FIXTURE` 付きでビルドします。最初の有効な状態復元でコントローラーは `IComponentHandler::restartComponent(kParamTitlesChanged)` を呼びます。参照ホストは表示名 `Recalled gain` を読み直し、カタログ改訂のみを進めて古い提案を拒否します。新しい提案でApplyとUndoを行うと状態を全バイト復元します。

```powershell
clang++ -std=c++17 -static -shared -DOSTF_VST3_METADATA_FIXTURE -I sdk/cpp/include -isystem $vstSdk sdk/cpp/tests/tools_vst3_fixture.cpp -o artifacts/vst3-metadata.vst3
clang++ -std=c++17 -static -municode -I sdk/cpp/include -isystem $vstSdk sdk/cpp/tests/tools_vst3_loader_win.cpp -o artifacts/vst3-metadata-probe.exe
python examples/sdk/tools-editing/check_native_parameter.py --vst3-metadata-rescan artifacts/vst3-metadata-probe.exe artifacts/vst3-metadata.vst3
```

<a id="multi-metadata-rescan"></a>
<a id="verify-device-scoped-catalog-updates"></a>
### 通知を出したデバイスだけのカタログを更新する

2つのメタデータ試験用モジュールを1つの参照プロジェクトで開きます。名前の変更通知は、通知元のデバイスのカタログだけを更新します。もう一方でプレビュー済みの提案はそのまま適用できます。その編集を確定すると共有のプロジェクト改訂が進み、古いプロジェクト改訂で準備した提案は失効します。

```powershell
python examples/sdk/tools-editing/check_native_parameter.py --multi-metadata-rescan artifacts/vst3-metadata-probe.exe artifacts/vst3-metadata.vst3 $ClapHost $MetadataFixture
```

`PluginSessionAttachment.poll_catalog_changes()` の初回は、現在読み取れるカタログを返します。次回以降は、読み取れるパラメーター・値・権限が変わったカタログと、読み取れなくなったカタログのIDを返します。比較するのは読み取り可能な項目なので、プロジェクト改訂だけではカタログ更新は発生しません。購読の差し替えや切断で古い照会は終了し、再接続時はその時点で許可されているカタログから読み始めます。

デバイスの読み取りが失敗した場合は `unavailable` を返し、最後に成功した結果を次の比較の基準にします。途中まで読めたカタログは返さず、再試行で保留中の変更を反映できます。読み取り中に購読が失効した場合は `closed` を返し、新しい接続ではその時点で許可されたカタログを基準にします。

<a id="restore-state-in-fresh-instances"></a>
### 新しいインスタンスで状態を復元する

`--clap` を指定すると、Apply後の両形式のネイティブ状態を取得して1つのOSTFPに保存します。Productionの各デバイスは `stateAssetId` で `pluginState` の素材を参照します。Manifestは素材をZIP内のメンバーに紐付け、ダイジェストとサイズを記録します。Coreは公開例から全バイト同じ内容を格納します。

```mermaid
flowchart LR
  Apply["Apply 25%"] --> Save["Capture native bytes"]
  Save --> File["OSTFP · Production → Manifest → state member"]
  File --> Open["Reopen in both SDKs → check loaded plug-in ID"]
  Open --> Check["Compare gain, samples and recaptured bytes"]
```

JavaScriptとPythonでパッケージを開き直し、デバイスごとの状態バイト列を照合します。参照ホストはロードしたプラグインIDを確認し、読み出したバイト列だけで新しいインスタンスを25%に復元します。束縛の入れ替えや欠落、メンバーのダイジェスト不一致は復元前に拒否します。破損した状態や別形式のネイティブ状態を渡しても、復元したゲインは保たれます。`--clap` を省くと、別の状態ファイルを使ってVST3だけで25.5%を検証します。独立DAWでの復元は未検証です。

<a id="replace-one-saved-device-state"></a>
### 保存済みデバイスの状態を1つ差し替える

インストール済み SDK 回帰カバー VST3, CLAP そして、 AU アーカイブは、不透明フィクスチャーバイトで書き込みます. チェックします。 different-length 取り替え、厳密な no-op ZIPs、会員および結合の保存、固定および不一致させた要求、不足分装置および共有された状態の拒否. ホストは、ネイティブアプリケーションを別々に練習します。 [インストールされたアーカイブの回帰](../../../../../../examples/sdk/tools-editing/check_opaque_plugin_state.py)

同じ試験で、62.5%にしたVST3の状態を追加で取得します。各SDKは元のZIPの同一性と保存済みプラグインのIDを照合して差し替え候補を作ります。両方のZIPは全バイト一致します。新しいインスタンスに復元すると、VST3は62.5%、CLAPは25%です。スコア、対象外のWAV、CLAPの状態メンバーは元のバイト列を保ちます。

古いZIPの識別子や異なるプラグインIDは拒否します。変更がなければ元のZIPをそのまま返します。バイト数が違う状態は中身を解釈せずに差し替え候補に入れ、関連する宣言を更新します。候補の確定とUndoはホストが担当します。 [API契約](../../../sdk/API_REFERENCE.md#replace-saved-vst3-or-clap-state)

<a id="save-and-undo-with-a-competing-writer"></a>
### 保存競合とUndoを照合する

同じ試験をSQLiteのロールバックジャーナルとWALで実行します。参照ホストは保存前に元のZIPと編集候補ZIPの識別子を保持します。編集したZIPの保存と確定記録の追加は同じトランザクションで行い、新しいプロセスはその記録から準備済みUndoを実行できるかを判断します。

```mermaid
flowchart LR
  Base["1 · Original"] --> Apply["2 · Save VST3 edit"]
  Apply --> Undo["3 · Restore original ZIP"]
  Undo --> Other["4 · Independent CLAP save wins"]
  Other --> Rebase["5 · Fresh VST3 save"]
  Rebase --> Latest["6 · Later CLAP save"]
  Latest --> Reject["Older Undo leaves revision 6 intact"]
```

Undoを再試行すると、改訂を進めずに元の確定記録が返ります。保存競合に負けた編集にはUndoを実行できません。改訂3を開き直すと両方が25%に戻り、改訂6ではVST3が62.5%、CLAPが25%になります。同じ改訂なら、どちらのジャーナル方式でもZIPは全バイト一致します。

<a id="refresh-authorized-plug-in-views-in-another-tool"></a>
### 別のToolで許可されたプラグイン情報を更新する

両SDKのProject Syncホストで、検証済みのSQLiteチェックポイント8工程を再生します。編集側はCLAPの選択を維持しながら、許可されたバックグラウンドビューでVST3ゲインの25%から62.5%への変化と、Undoによる25%への復元を読みます。もう一方のToolにはVST3のビューだけを渡します。ゲイン値は、実機で観測した保存状態の同一性と照合しています。

```mermaid
flowchart LR
  Commit["Committed change / Undo"] --> Notice["Notice · subscription and revision"]
  Notice --> Editor["Editor · CLAP selected, VST3 view refreshed"]
  Notice --> Watcher["Watcher · authorized VST3 view"]
  Revoke["Narrow editor grant"] --> Score["New subscription · score title only"]
```

通知は購読IDと改訂を持ちます。通知を受けたToolは、自分に許可されたビューを読み取ります。拒否された書き込みは新しい通知を発行しません。編集側の閲覧範囲をスコアの曲名だけに替えた後、古い購読は読み取りもポーリングもできません。その購読向けの遅延応答や重複通知で現在のビューが置き換わることもありません。これは保存済みネイティブ状態を使ったプロセス内の再生で、保存項目の追加はありません。

<a id="replay-the-parameter-views-through-vst3"></a>
### VST3経由でパラメーターのビューを再生する

[ネイティブのビルド手順](#verify-the-native-project-sync-binding)に従ってWindowsのProject Syncプローブと、`OSTF_TOOLS_PROFILE_FIXTURE` を有効にしたVST3モジュールをビルドします。パスを `$SyncProbe` と `$SyncFixture` に設定します。

```powershell
python examples/sdk/tools-editing/check_native_parameter.py artifacts/ostf-tools-vst3-loader.exe artifacts/curve-editor-fixture.vst3 --clap $ClapHost $ClapGain --vst3-sync $SyncProbe $SyncFixture
```

各SDKから8組のビューを出力し、実VST3 Toolの試験用インスタンス2個で再生します。応答のバイト列、古い改訂の応答、権限縮小前にキューに入った通知を照合します。重複通知や保存拒否で追加の読み取りは発生しません。独立DAWでの試験は未実施です。

<a id="read-a-typed-parameter-catalog"></a>
### 型付きパラメーターカタログを読む

制御を表示するには、ホスト認証パラメータ1(最大65,536 UTF-8バイト)を1つ読みます。 パラメータ ID を使用して選択します。 名前および選択のラベルは繰り返すかもしれません。 読み込みアクセスのみで現在の値を表示します。 書き込み、自動化、モジュレーションは独立した助成金です。

SDK は構造とドメインを検証します。 値を表示する前に、返されたインスタンスと製品が検出とプロジェクトに対して確認し、現在のリクエストに対するリビジョンを行います。 否定された管の応答(`null`) は有効な空のパラメーターリストと異なる。 不一致の返信は破棄されなければなりません。 編集を行う前に再読み込みします。 SDK 1.xは、既存のシグネチャと診断を保持します。 移行は必要ありません。

- 日本語 — 同一製品を複数開いたときも、取得先のインスタンスIDと製品情報を照合します。読取権限がない項目は値を表示しません。
- Español — Compruebe la instancia y el producto aunque haya varias copias. Oculte el valor 罪 permiso de lectura.
- 简体中文 — 即使打开同一产品的多个实例，也要核对实例 ID 和产品信息。没有读取权限时不显示值。

TypeScript をビルドした後、実行 `python tools/check_selected_velocity.py --operation catalog`. 122 組の Windows x64 の場合、3 つのタイプ、すべての 16 のアクセスの組合せ、アイデンティティの不一致および UTF-8 境界をカバーします。 下の図は、まだ数値アダプターを記述しています。 ボオランと選択のカバレッジは、備品から来ます。

同じネイティブ試験で、Apply前・Apply後・Undo後のゲインをJavaScriptとPythonで読み取ります。VST3の正規化値とCLAPの線形ゲイン比は、両アダプターともパーセントでクライアントに示します。

```mermaid
flowchart LR
  VST["VST3 · normalized"] --> Catalog["Authorized gain · percent"]
  CLAP["CLAP · ratio"] --> Catalog
  Catalog --> Tool["Tool · domain, permission and current value"]
```

両パーサーは真偽値と選択肢の行も共通フィクスチャーで検証します。ネイティブ試験は即時の数値ゲイン編集を扱い、オートメーションやモジュレーションの権限は宣言しません。 [カタログの契約](../../../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) · [SDK API](../../../sdk/API_REFERENCE.md#read-a-typed-plug-in-parameter-catalog)

<a id="check-a-live-vst3-auxiliary-input"></a>
## VST3 の実際の補助入力を照合する

Windows のローダーは、新しいインスタンスに保存済み状態を復元してから VST3 のバスを取得します。このモジュールのメイン入力は0番のモノラル、補助入力は1番のモノラルです。両バスの表示名は同じで、参照アダプターはクラス ID、バスの役割と番号、実際のチャンネル数で照合します。 `vst3-input.1` という対応付けは、この参照アダプターの設定です。

両 SDK は保存済みのモノラル検出接続を照合し、ステレオ送信元はチャンネル数の不一致として扱い、メイン入力を接続先として拒否します。別のネイティブ処理で、補助信号がかかった4サンプルを比較します。従来のゲイン用モジュールでも既存のモノラルパラメーター試験を実行します。

Windows の VST3 参照ターゲットは、 [C++ 作成指示](../../../sdk/cpp/README.md#windows-native-module-smoke-test)に従ってビルドします。TypeScript SDK もビルドし、生成した3つのファイルを指定して比較を実行します。

```console
cmake --build BUILD_DIR --config Release --target ostf_vst3_fixture_probe ostf_vst3_sidechain_fixture ostf_vst3_gain_fixture
npm --prefix sdk/typescript run build
python examples/sdk/tools-editing/check_vst3_sidechain_binding.py VST3_PROBE VST3_SIDECHAIN_MODULE VST3_GAIN_MODULE
```

<a id="check-an-au-auxiliary-input"></a>
## AU の補助入力を照合する

AUv3 の補助入力版は2つの入力バスを宣言します。保存済み状態を復元してから、実際のバス番号とチャンネル数を取得します。この参照ホストは入力0をメイン音声に使い、入力1を保存上の検出ポートに対応付けて SDK に渡します。 [Apple の入力バス配列](https://developer.apple.com/documentation/audiotoolbox/auaudiounitbusarray?language=objc)

macOS の比較試験では、モノラルの検出入力を照合し、ステレオの送信元やメイン入力の ID を拒否します。接続が一致した場合、ホストは保存済みの素材の紐付けをたどり、メイン音声と検出信号の WAV から4サンプルずつ読みます。2つのリージョンは異なるソースフレームから始まり、切り出し範囲の外にもサンプルがあります。ホストは選択した範囲だけを AU に渡し、出力4サンプルを比較します。実行前に検証用プログラムと TypeScript SDK をビルドしてください。

```console
xcrun clang++ -std=c++17 -fobjc-arc -Wall -Wextra -Werror examples/sdk/tools-editing/au_parameter_tree_probe.mm -framework AudioToolbox -framework AVFoundation -framework Foundation -o au-probe
npm --prefix sdk/typescript run build
python3 examples/sdk/tools-editing/check_au_sidechain_binding.py ./au-probe
```

追加 `--evidence-directory AU_EVIDENCE` を指定して、開いた OSTFP、モノラル Float32 PCM、ポートの照合記録を保存できます。オフライン検証ではプロジェクトを開き直し、保存済みデバイス状態と検出入力の紐付けを確認してから、2つの入力範囲と出力音声のハッシュを比較します。この検証は参照試験を対象とし、照合記録にはホストが使用したポートが載ります。

```console
python3 examples/sdk/tools-editing/check_au_sidechain_evidence.py AU_EVIDENCE
```

別のホストを検証するには、参照成果物を指定して次のコマンドを使います。アダプターは `reopen`、入力 OSTFP のパス、PCM と照合記録の出力パス、保存済みのチャンネル ID とデバイス ID を受け取ります。OSTFP を読み取り専用で開き、2つの出力ファイルを書きます。検証ツールはホストの照合結果を保存し、後で保存済みファイルから再検証できます。

```console
python3 examples/sdk/tools-editing/run_au_sidechain_host.py AU_EVIDENCE HOST_RUN --host-name "AU reference host" --host-build BUILD_ID --host-adapter python3 examples/sdk/tools-editing/au_sidechain_reference_adapter.py ./au-probe
python3 examples/sdk/tools-editing/run_au_sidechain_host.py AU_EVIDENCE HOST_RUN --verify
```

同じコマンドに DAW 用のアダプターを指定できます。アダプターは DAW で観測した入力と取得した PCM を渡します。照合結果には、この参照試験との一致が記録されます。

保存ゲインの比較では、TypeScript と Python で同じ編集を用意します。検出入力を約 6.02 dB 下げると振幅が半分になります。ZIP のメンバーを照合し、編集済みのアーカイブと元のアーカイブをそれぞれ新しい AU インスタンスで開き直します。プラグイン状態と2つの WAV の切り出し範囲のバイトは保持されます。

```console
python3 examples/sdk/tools-editing/check_au_saved_sidechain_edit.py ./au-probe AU_EVIDENCE AU_GAIN_EDIT
python3 examples/sdk/tools-editing/check_au_saved_sidechain_edit.py AU_EVIDENCE AU_GAIN_EDIT --verify
```

オフライン検証では、TypeScript と Python が出力したアーカイブを比較し、Production と Manifest の変更箇所、2つの PCM キャプチャと素材の識別情報を照合します。元の参照成果物と、保存した編集試験のディレクトリを指定します。

<a id="check-typed-proposals-before-dispatch"></a>
## 型付き提案を適用前に照合する

JavaScript SDKをビルドし、Python SDKをインポートできるようにします。たとえばローカルSDKをインストールするか、`PYTHONPATH` に `sdk/python/src` の絶対パスを設定します。ルートで `python examples/sdk/tools-editing/test_typed_parameter_gate.py` を実行します。両SDKは即時提案23件とブロック内オートメーション提案26件を照合します。数値・真偽値・選択肢、対象の不一致、権限の取り消しや不足、古い改訂、単位や現在値の不一致を試します。

ホストが直接組み立てた要求の改訂番号は数値の1で指定します。真偽値を指定すると、両SDKで `invalid-proposal` が返ります。

```mermaid
flowchart LR
  Tool["Tool proposal"] --> Gate["Host · check IDs, grants, revisions and values"]
  Catalog["Current authorized catalog"] --> Gate
  Gate --> Checked["checked · wait for confirmation"]
  Gate --> Rejected["Rejected · skip dispatch"]
```

共通試験では、実機に送る前の検証結果を比較します。[WindowsのVST3・CLAP試験](#compare-the-live-vst3-and-clap-gain-controls)では両SDKから同じ要求を `ReferenceParameterHost.typed_proposal` に渡します。ホストは実機の状態から許可済みカタログを作り、現在値を照合してから書き込み、同じ経路でUndoします。未公開ID、単位違い、取り消した権限、古い要求は拒否します。両ゲインは37.5%から25%に変わります。その後、CLAPはFloat32で正確に表せない25.5%を実機への適用時に拒否します。前のゲイン・改訂・状態バイト列を保持し、Undoで37.5%を復元します。 [提案の草案](../../../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#typed-edit-proposal-reference)

確定する編集では任意の `request_id` を提案のバイト列と一緒に渡せます。参照ホストはカタログ読み取り、Apply、Undoを順に処理します。最初の書き込みを止めて2件送ると、同内容の再試行は元の結果を取得し、内容が違えば競合になります。応答を失っても同じIDとバイト列で元の適用結果と改訂を回収でき、Undo後も再書き込みはありません。同じIDでバイト列が異なれば `request-id-conflict`、権限を取り消した場合は結果を公開する前に `denied` を返します。成功結果はセッション中にメモリで保持します。

接続したクライアントごとに `caller_scope` を発行できます。クライアントは要求IDを指定し、信頼されたホストはローカル範囲のハンドルを渡して双方に共通する権限を適用します。同じIDを別々の範囲で使えます。片方を解除するとそのカタログと確定記録にアクセスできなくなり、もう一方は有効です。既定の範囲はホスト内の呼び出しに使います。

`ParameterAttachment` は呼び出し元の範囲をProject Syncの既存購読に結び付けます。切断すると両経路が閉じます。購読をスコアのみに切り替えたりプロジェクトを閉じたりすると、古いパラメーター経路は失効します。接続し直すと新しい範囲と固有の確定記録を使います。ここではアクセスの有効期間を扱い、パラメーター改訂と保存したProject Syncビューは別の試験で扱います。

<a id="saved-typed-parameter"></a>
<a id="save-a-typed-parameter-edit-and-publish-the-committed-view"></a>
## 型付き編集を保存し、確定した値を同期する

Windows用のVST3とCLAPのゲイン試験モジュールで、[型付き編集の検証器](../../../../../../examples/sdk/tools-editing/check_saved_typed_parameter.py)を実行します。参照ホストは稼働中のデバイス1台と、改訂を照合して更新するOSTFPチェックポイントを扱います。デバイスの状態を読み取って保存候補を作り、Undoを準備し、ZIPへの保存を確定してからProject Syncの改訂を公開します。監視側は保存された状態の記録から新しいゲインを読み取ります。もう一方のデバイスは25%を保ち、Undoで元のZIPが全バイト復元されます。プレビュー、単位の誤り、古い要求、確定済み結果の再取得では、新しい改訂は発行されません。

```mermaid
flowchart LR
    Apply["Typed Apply or Undo"] --> Native["Live gain and native state"]
    Native --> Save["Commit OSTFP checkpoint"]
    Save --> Notice["Project Sync notice"]
    Notice --> Watcher["Second client reads the saved gain"]
```

リポジトリのルートから実行します。[Windowsのビルド手順](../../../sdk/cpp/README.md#windows-native-module-smoke-test)に沿って現行のVST3ローダーとフィクスチャーをビルドし、`$VstHost` と `$VstGain` に指定します。検証器はローダーを `--fixture --parameter-session` で起動します。`$ClapHost` と `$ClapGain` には上でビルドしたCLAPテストホストとゲインモジュールを指定します。

```powershell
python examples/sdk/tools-editing/check_saved_typed_parameter.py $VstHost $VstGain $ClapHost $ClapGain
```

型付き編集の保存準備中に、別プロセスがSQLite経由で両デバイスへの変更を確定するケースも検証します。競合に負けた編集は実機のゲインと状態バイト列を元に戻し、先に確定したチェックポイントを保持します。Applyの確定記録、Undo、通知は作りません。ホストがその保存を読み直すまで、監視側は最後に公開された改訂を読み続けます。

先に確定したチェックポイントを読み直すと、対象の実機は保存済みの37.5%に戻り、改訂4が一度だけ公開されます。もう一方は保存済みの50%を保ちます。新しい提案を改訂5として適用でき、Undoでは改訂6を公開して先に確定したZIPを全バイト復元します。この参照ホストがその場で読み直せるのは次の保存改訂1件です。複数の改訂を取りこぼしたときはプロジェクトを開き直します。

保存の確定前に中断するケースと、保存は確定したものの応答が途切れるケースを試します。確定前の中断では実機の状態を元に戻し、通知もUndoも作りません。確定後に応答を失った場合は、元の改訂、ZIPの同一性、操作IDがすべて一致する確定記録を読みます。SQLiteや実機へ再度書き込むことなく、確定した改訂を返してビューを一度だけ公開します。

Undoの保存応答を失った場合も、同じ方法で確定記録を照合します。別プロセスからUndoの改訂を取得でき、元のApplyの確定記録も引き続き取得できます。復元したZIPは一度だけ公開されます。

応答を回収する前に別プロセスが新しいチェックポイントを保存した場合、古い確定記録は履歴として残ります。ホストは新しいZIPを保持し、上書きされた改訂を通知することなく、実機を直前の状態に戻します。編集を続けるにはプロジェクトを開き直します。

検証器は新しいネイティブプラグインプロセスで最新のSQLiteチェックポイントを開き、新しいProject Syncインスタンスを開始します。ビューの改訂は1から始まり、保存の基準はSQLiteの改訂8です。古いインスタンスからの要求は拒否します。ApplyとUndoではそれぞれビュー改訂2・3を公開し、保存改訂9・10を記録します。Undoは開き直した時点のZIPを全バイト復元します。

検証器はSQLiteに保存したZIPを出力し、JavaScriptのProject Syncで再生します。実機を使ったPythonセッションとJavaScriptで、Apply、Undo、失敗、別の保存に追い越されたケース、新しいセッションを通じて、ZIPの同一性、表示ゲイン、改訂番号、通知の配信が一致します。

`--vst3-sync $SyncProbe $SyncFixture` を渡すと、両言語で生成したビューを実VST3 Tool 2個にそのまま送り、ネイティブ検証器で全17段階を確認できます。再オープン時に両方の購読を差し替え、旧購読から遅れて届いた通知や、要求した改訂より古い応答は拒否します。編集が拒否された場合や通知が重複した場合に、追加のビュー読み取りは発生しません。 [検証器のビルド](#replay-the-parameter-views-through-vst3)

<a id="save-both-devices-in-one-ostfp"></a>
<a id="save-both-devices-in-one-ostfp-checkpoint"></a>
### 2台のデバイスを同じOSTFPに保存する

上のコマンドで、1つのプロジェクトにVST3とCLAPを開きます。VST3を50%で保存してもCLAPは25%を保ちます。次にCLAPを37.5%で保存しても、先に保存したVST3はそのままです。CLAPの直近の編集をUndoすると、直前のZIPを全バイト復元します。スコアとWAVのバイト列は一致し、両SDKで同じ状態参照を読み取れます。再オープンすると同期改訂は1から始まり、次の保存でSQLiteの保存改訂が続きから進みます。

```mermaid
flowchart LR
    A["Open · VST3 25% / CLAP 25%"] --> B["Save VST3 · 50% / 25%"]
    B --> C["Save CLAP · 50% / 37.5%"]
    C --> D["Undo CLAP · restore preceding ZIP"]
    D --> E["Reopen · VST3 50% / CLAP 25%"]
```

同じVST3製品を1本のトラックに2つ挿す試験では、チャンネルとデバイスのIDで各インスタンスを識別します。2つ目の編集だけをUndoすると直前のZIPが全バイト復元され、1つ目の保存値は保たれます。両SDKは2つの状態参照を別々に読み取ります。同じ保存先に2個の実機インスタンスを割り当てた場合は、両方とも変更する前に拒否します。

<a id="reload-an-external-multi-device-save"></a>
### 別プロセスが保存した複数デバイスの状態を読み直す

別のNodeプロセスで次のOSTFPを保存します。再読込時に1台目の復元が成功した後、2台目が保存状態を拒否するようにします。ホストは両方を復元前に戻し、従来のProject Syncビューを維持します。再試行で両方の復元に成功したときに、改訂を一度だけ公開します。その後の編集とUndoで、外部プロセスが保存したZIPを全バイト復元できることを確認します。

1台目と2台目の復元の間に、別のNodeプロセスがさらに新しいZIPを保存するケースも試します。ホストは追い越された再読込を破棄して実機を前の状態に戻し、前の同期ビューを維持します。保存改訂を2件取りこぼしたため、最新のZIPを新しいProject Sync識別子で開き直します。その保存改訂から新しく編集でき、Undoは最新のZIPを全バイト復元します。

実機が元の状態への復元も拒否した場合、ホストは現在のセッションを終了します。Project Syncを購読しているかどうかにかかわらず、既存の接続からの検出、カタログ照会、提案、結果の再取得、Undoが失効します。保存済みのZIPは維持されます。開き直すと新しい識別子で両デバイスが復元され、編集を再開できます。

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

VST3またはCLAPでは、形式、モード（`switch` または `choice`）、プローブ、モジュールを指定して `check_saved_discrete_parameter.py` を実行します。AUv3では、ビルドしたAUパラメーターツリーのプローブを指定して `check_au_parameter_tree.py --saved-discrete` を実行します。

<a id="apply-and-undo-a-boolean-clap-switch"></a>
## CLAPの真偽値を適用してUndoする

Portable DSPのCLAPサンプルを `BUILD_TESTING=ON` でビルドします。`portable_dsp_clap_test` と `portable_dsp_switch_clap_fixture.clap` を指定し、`python examples/sdk/tools-editing/check_native_switch.py CLAP_HOST SWITCH_MODULE` を実行します。試験用スイッチには専用のCLAP IDと保存状態ヘッダーがあり、ネイティブ値0と1を段階値として公開します。カタログではToolにJSONの真偽値を公開します。

```mermaid
flowchart LR
  A["true · pass stereo audio"] -->|Confirm false| B["false · silence"]
  B -->|Undo| C["true · original samples and state bytes"]
  B -->|Save and reopen| D["fresh instance · silence"]
```

両SDKが同じ提案を検査します。ホストは確認後に適用します。真偽値に数値の0を渡した提案、書き込み権限が失効した提案、古い改訂に基づく提案は拒否します。実プラグインの試験では各段階でチャンネルごとに4サンプルを確認します。

VST3で同じ提案を試すには、[Windows用フィクスチャー](../../../sdk/cpp/README.md#windows-native-module-smoke-test) を `-DOSTF_VST3_SWITCH_FIXTURE` 付きで別名のモジュールにビルドします。ローダーは通常のオプションでビルドし、`python examples/sdk/tools-editing/check_native_switch.py --vst3 VST3_HOST SWITCH_MODULE` を実行します。VST3のスイッチには専用のクラスID、`stepCount: 1`、専用の保存状態ヘッダーがあります。ローダーはモノラル4サンプルを確認します。

<a id="apply-and-undo-a-clap-choice"></a>
## CLAPの選択肢を適用してUndoする

Portable DSPのCLAPサンプルを `BUILD_TESTING=ON` でビルドします。`portable_dsp_clap_test` と `portable_dsp_choice_clap_fixture.clap` を指定し、`python examples/sdk/tools-editing/check_native_switch.py --clap-choice CLAP_HOST CHOICE_MODULE` を実行します。

| 提案ID | 表示名 | CLAPのネイティブ値 | ゲイン |
|---|---|---:|---:|
| `double-level` | Double | 2 | 200% |
| `muted-level` | Muted | 0 | 0% |
| `unity-level` | Unity | 1 | 100% |

アダプターは表示順にかかわらずIDで選択肢を解決します。両SDKは表示名 `Double`、未定義のID、数値の `2` を提案値として拒否します。確認後に出力ゲインは2倍になり、Undoで元のサンプルと状態バイト列に戻ります。無音の選択肢も適用し、保存した2倍の状態を新しいインスタンスで復元します。

VST3では [Windows用フィクスチャー](../../../sdk/cpp/README.md#windows-native-module-smoke-test) を `-DOSTF_VST3_CHOICE_FIXTURE` 付きで別名のモジュールにビルドします。再ビルドしたローダーを指定して `python examples/sdk/tools-editing/check_native_switch.py --vst3-choice VST3_HOST CHOICE_MODULE` を実行します。VST3の正規化位置は `0`、`0.5`、`1` で、`stepCount: 2` です。同じ提案IDで無音、等倍、2倍のゲインを選択します。

<a id="check-a-block-automation-proposal"></a>
## ブロック単位のオートメーション提案を照合する

SDK 1.xは1つのリビジョン1のステップまたは線形ランプの提案を承認されたカタログおよびホストissuedブロックから点検します。 フレームのオフセットは厳密に内で増加しなければなりません `[0, frameCount)`. Ramps は、明示的に有効な数値パラメータを必要とします。 期間は、ブロックの長さまで正の整数です。 ランプは、次のブロックで終了する場合があります。 ホストは、リクエスト全体で優れたイベントを追跡します。

A `checked` 結果は、さらなるレビューを許可します。 参照ホストは、ブール付与を要求し、別々に確認し、ハンドオフコールバック後にアクセス、ブロックIDおよびカタログを再確認します。 期限切れまたは交換されたオファーのリターン `stale-block`. 呼び出されたアクセスのリターン `denied`. オーディオをディスパッチします。 SDK のシグネチャや決定書の発行は変更されません。

- 日本語 — 音声処理の直前に参照権限、自動制御の許可、対象ブロックを再確認します。ブロックをまたぐランプの管理はホストが担当します。
- Español — Antes de procesar オーディオ se revisan el bloque y los permisos de lectura y automatización. El anfitrión gestiona las rampas entre bloques.
- 简体中文 — 处理音频前重新检查目标块、读取和自动化权限。跨块渐变由宿主管理。

TypeScript をビルドした後、実行 `python tools/check_selected_velocity.py --operation block` インストールされたパッケージに対して。 ペアリングされたテストはフレームの位置、ブロックの長さおよびステップまたはランプの持続期間の900の組合せをカバーします。 ネイティブのオーディオは、オフラインの手順をカバーします。

共通テスト `python examples/sdk/tools-editing/test_typed_parameter_gate.py` では、両SDKで26件の提案を照合します。ホストが指定した4フレームのブロックでは、オフセット0〜3が有効です。例ではフレーム0で25.5%、フレーム3で50%に設定します。ポイントを受け付ける前に、プロジェクトとカタログの改訂、現在値、ブロックID、明示的なオートメーション権限を照合します。

| フレームオフセット | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| 提案するゲイン（%） | 25.5 | 25.5 | 25.5 | 50 |

参照試験では、フレーム4、重複や順序違いのオフセット、範囲外の値、失効したブロックIDを拒否します。この試験は提案の判定を照合します。 [仕様草案](../../../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#block-scoped-automation-proposal-reference)

CLAPのゲイン用フィクスチャーにも同じ判定を使います。`portable_dsp_clap_test` と `portable_dsp_gain_clap.clap` を指定して `python examples/sdk/tools-editing/check_native_automation.py CLAP_HOST GAIN_MODULE` を実行します。確定した提案は100%から始まり、フレーム1で50%、フレーム3で25%に変わります。試験は処理開始時のゲインを確認し、ネイティブイベントを2件送り、左右それぞれの4サンプルを取得します。

| サンプルフレーム | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| 左の出力 | 1 | 0.5 | 0.5 | 0.25 |
| 右の出力 | −1 | −0.5 | −0.5 | −0.25 |

プレビュー、失効した権限、使用済みブロックIDの再利用では追加のレンダーが発生しないことも確認します。実プラグインの現在のゲインと合わない要求は拒否します。

VST3では [Windows用フィクスチャー](../../../sdk/cpp/README.md#windows-native-module-smoke-test) を `-DOSTF_VST3_AUTOMATION_FIXTURE` 付きで別名のモジュールにビルドします。ローダーもビルドし直して `python examples/sdk/tools-editing/check_native_automation.py --vst3 VST3_HOST GAIN_MODULE` を実行します。2点を1本のVST3パラメーターキューで受け取ります。モノラル出力はCLAPの左チャンネルと一致します。2点目が範囲外なら、元のサンプルとゲインが保たれます。

<a id="render-a-saved-device-automation-lane"></a>
## 保存したデバイスオートメーションを再生する

上記2形式の試験モジュールを使い `python examples/sdk/tools-editing/check_saved_automation.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE` を実行します。元のネイティブ状態と2本のProductionステップレーンを含むOSTFPを作成します。各レーンはネイティブのパラメーターIDを使います。正規化範囲の上限は、VST3で100%、CLAPで200%のゲインに相当します。保存した正規化値がそれぞれ異なっていても、提案するゲインは一致します。

48 kHz、24,000 PPQのスコアで、Source Tick 2に120 BPMから240 BPMへのテンポ変更があります。両SDKでOSTFPを開き直し、保存した点を評価し、丸め前後のフレーム位置を比較します。4フレームのブロックはサンプル0から始まります。

| Source Tick | 0 | 1 | 4 | 6 |
|---|---:|---:|---:|---:|
| 絶対サンプルフレーム | 0 | 1 | 3 | 4 |
| このブロックでの役割 | 開始時ゲイン | 50% | 25% | 次のブロック |

両形式で、最初のブロックの各フレームのゲインが一致します。別の保存レーンでは、フレーム2と2.5が丸め後に重なります。このレーンは適用前に拒否します。対象は絶対サンプル0に明示的な初期値がある数値のステップレーンです。 [仕様草案](../../../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#block-scoped-automation-proposal-reference)

後続ブロックの処理計画も両SDKで照合します。開始位置より前の最後のゲインを引き継ぎ、ブロック内の点から絶対開始位置を引いてオフセットを求めます。開始位置と同じ点はオフセット0の変更です。点がないブロックではゲインが続き、提案は不要です。

| 絶対開始フレーム | 開始直前のゲイン（%） | ブロック内の変更（オフセット → ゲイン%） |
|---:|---:|---|
| 0 | 100 | 1 → 50, 3 → 25 |
| 1 | 100 | 0 → 50, 2 → 25, 3 → 0 |
| 2 | 50 | 1 → 25, 2 → 0 |
| 4 | 25 | 0 → 0 |
| 5 | 0 | なし |
| 8 | 0 | なし |

各形式の同じインスタンスで、0・4・8から始まる隣接ブロックを再生します。各ブロックの開始前に、直前から引き継いだゲインを確認します。絶対フレーム4の点で、第2ブロックは最初のサンプルから無音になります。イベントがない第3ブロックも無音です。

| 絶対開始フレーム | VST3モノラル・CLAP左の出力 | 終了時のゲイン（%） |
|---:|---|---:|
| 0 | 1, 0.5, 0.5, 0.25 | 25 |
| 4 | 0, 0, 0, 0 | 0 |
| 8 | 0, 0, 0, 0 | 0 |

第2ブロックの現在ゲインを誤って100%とした場合は、第1ブロックを処理した後に両形式で拒否します。

同じ試験で絶対サンプル2にシークします。準備用のインスタンスが保存済みのネイティブ状態を開き、レーン上の保持ゲイン50%を設定して状態を書き出します。再生用インスタンスは処理前にその状態を復元します。VST3のモノラル出力とCLAPの左出力は `0.5, 0.25, 0, 0` です。未準備のインスタンス、元の100%の状態、別形式の状態は再生前に拒否します。今回の対象は信号履歴を持たないゲインです。信号履歴を持つエフェクトでは、別途シーク時の状態を再現する手順が必要です。

<a id="edit-and-undo-a-saved-device-automation-point"></a>
## 保存済みのオートメーション点を変更してUndoする

先ほどのVST3試験モジュールを `-DOSTF_VST3_AUTOMATION_FIXTURE` 付きでビルドし、`python examples/sdk/tools-editing/check_saved_automation_edit.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE` を実行します。両SDKはVST3のステップレーンでSource Tick 4の正規化値を0.25から0.125へ変更する候補を作ります。両方のパッケージを開き直し、対象外のメンバーが全バイト一致することと、VST3の音声が12.5%、CLAPが元の25%であることを確かめます。

```mermaid
flowchart LR
  Original["OSTFP · VST3 point 0.25"] --> Staged["Stage point 0.125 · update digest"]
  Staged --> Saved["Host commits · reopen revision 2"]
  Saved --> Undo["Fresh process · Undo restores original ZIP"]
```

ホストは元の改訂と一致するときにSQLiteへ保存を確定します。チェックポイントを開き直した後でも、Undoで元のZIPを全バイト復元し、VST3のゲインを25%に戻せます。 [API契約](../../../sdk/API_REFERENCE.md#replace-a-saved-device-automation-point)

TypeScriptとPythonは同じ保存編集をネゴシエートし、同じ提案をエンコードします。ホストは許可されたレーンとTick、基準の改訂、ZIPのダイジェスト、点の変更前の値を照合してから候補を作り、確定時に権限を再確認します。候補を作った後の権限取り消しと、確定前に別のCLAPレーンの保存が先に入る場合を試します。競合に負けた提案には確定記録もUndoもありません。 [操作の契約](../../../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#negotiating-a-persisted-edit)

<a id="insert-a-saved-device-automation-point"></a>
## 保存済みのオートメーションに点を挿入する

同じ検証器でVST3レーンのSource Tick 2に0.125を挿入します。両SDKが作る試験用ZIPは一致し、サンプルフレーム2でVST3のゲインが0.5から0.125に変わります。CLAPの出力はそのままです。Undoは元のZIPと音を復元します。別のCLAP編集が先に保存された場合は古いZIPを拒否し、新しいZIPに挿入してからUndoしても相手のレーンが保たれることを確認します。

[SDK API](../../../sdk/API_REFERENCE.md#insert-a-saved-device-automation-point)

<a id="remove-a-saved-device-automation-point"></a>
## 保存済みのオートメーション点を削除する

[オートメーションの検証器](../../../../../../examples/sdk/tools-editing/check_saved_automation_edit.py)はSource Tick 1の点を削除します。VST3とCLAPはサンプルフレーム1・2で直前のゲインを保ち、フレーム3で既存の点を適用します。他方のレーンと対象外のZIPメンバーは元のバイト列を保ちます。別の試験で先頭と末尾の点を削除し、参照できる初期値がない場合を照合します。残った最後の1点の削除は拒否されます。

ホストの保存済みUndoで、ZIPの元のバイト列とVST3の音声を復元します。 [SDK API](../../../sdk/API_REFERENCE.md#remove-a-saved-device-automation-point)

<a id="request-an-insertion-at-an-empty-source-tick"></a>
### 空いているSource Tickへの挿入を提案する

Toolは `insert-saved-device-automation-point` を、ホスト機能 `saved-automation-insert` と `edit-transaction` を使ってネゴシエートします。確認済みのレーン、Source Tick、ZIPのハッシュ、改訂を指定し、空きを `before: null`、正規化した新しい値を `after` に入れて提案します。検証器は両SDKのエンコードを比べ、プレビュー、権限取り消し、適用、ZIPを正確に復元するUndoを試します。候補作成後に別の保存が同じTickを埋めたとき、元の提案は競合で拒否され、Undoも発行されません。最新の改訂で再提案しても、点があるため `occupied-point` が返ります。

再ビルドしたWindowsのプロファイル試験モジュールを使い、`--vst3-tool $VstHost $VstFixture` を渡すと、共通のVST3提案インターフェース経由で挿入を依頼できます。応答のバイト列は両SDKのエンコードと一致します。Toolは対象外のレーンや数値の `before` を拒否します。ホストは照合を通った提案だけを適用して保存します。

Project Syncで13個のチェックポイントを照合します。VST3の監視側は、空きTickで `null`、挿入後に `0.125`、Undo後に `null` を読みます。競合する挿入が先に確定すると `0.375` になります。CLAPの編集側は選択を維持しながら、権限のある値をバックグラウンドで読みます。プレビューや拒否時は、双方とも最後に公開した改訂のままです。`--vst3-sync` で、実VST3 Tool 2個が両SDKの範囲限定ビューをそのまま再生します。

<a id="request-removal-of-a-saved-device-point"></a>
### 保存済みの点の削除をToolから提案する

参照VST3 Toolは `remove-saved-device-automation-point` を宣言し、確認済みの正規化値を `before`、削除の指定を `after: null` に入れて返します。削除確定前に別の保存が点を0.5から0.75へ変更すると、ホストは0.75を保持して古い提案を拒否します。再確認した提案で削除を確定でき、そのUndoでは競合に勝ったZIPを全バイト復元できます。

<a id="sync-removal-of-a-saved-device-point"></a>
<a id="synchronize-removal-and-undo"></a>
### 削除とUndoを同期する

上の保存編集コマンドに `--vst3-tool` と `--vst3-sync` を両方指定すると、各SDKのチェックポイント12件を実VST3 Tool 2個で再生できます。保存した削除は `null` として現れ、Undoで点が戻ります。別の編集が先に確定した場合は `0.75` が見えます。CLAPの編集側は選択を維持します。プレビュー、権限取り消し、古い提案や競合した提案、最後の点の削除拒否で追加の読み取りは発生しません。

<a id="request-a-saved-point-edit-from-vst3"></a>
## VST3のToolから保存済みの点の編集を提案する

Windowsでは保存編集コマンドに `--vst3-tool TOOL_LOADER TOOL_FIXTURE` を追加します。[VST3ローダーとプロファイル試験モジュールのビルド手順](#run-the-windows-vst3-comparison)を使います。ホストは操作を検出し、プロジェクト、改訂、ダイジェスト、レーン、Tick、現在の値を送ります。実VST3の試験モジュールは現在値の半分を提案します。応答のバイト列は両SDKでエンコードした提案と一致します。

ホストはToolから返されたコンテキストが要求と一致するか確認し、その応答で権限、保存、音声、Undoを試します。試験モジュールはCLAPレーンへの要求を断り、ホストは基準の改訂が差し替えられた応答を拒否します。ZIPを書き込めるのはホストです。

同じコマンドで、CLAPの競合編集が先に保存された後に、VST3へ再提案を求める手順も試します。ホストは古い提案を破棄し、現在の改訂とZIPのダイジェストで新しい提案を取得します。

| 保存改訂 | 確定した操作 | VST3ゲイン | CLAPゲイン |
|---:|---|---:|---:|
| 1 | プロジェクトを開く | 25% | 25% |
| 2 | 別のCLAP編集が先に保存される | 25% | 12.5% |
| 3 | 新しいVST3提案を確定する | 12.5% | 12.5% |
| 4 | VST3の編集をUndoする | 25% | 12.5% |
| 5 | Undo後のVST3提案を確定する | 12.5% | 12.5% |

改訂4では改訂2のZIPを全バイト復元します。ZIPのダイジェストが一致しても、改訂2で発行した提案は古いため拒否されます。CLAPの音声が保持されていることを実モジュールで確認し、両SDKで権限内のProject Syncビューを照合します。

<a id="sync-saved-automation-after-commit"></a>
## オートメーションを保存確定後に同期する

SDK 1.xは1つのプロダクションセッションコンパニオンでサポートされているOSTFPで1つの数値デバイスステップポイントをサポートしています。 ID で車線をアドレスし、非負の安全な整数ソース ティックを使用します。 空のダニだけをインサートします。 既存のポイントのみを交換または削除します。 値の範囲は 0 から 1 までです。 最後のポイントを取り除くことは拒否されます。 最初のポイントを外した後、次の点前のベースラインは未解決です。

作家は候補のバイトを返す。 ZIP ID のストールを拒絶し、変更されていない置換に元のバイトを保存します。 参照ホストは、正確なUndoの後に保存されたリビジョンをチェックします。 boolean のみ `true` 保存または付与許可を確認します。 与えられた文字列または数字を指定したホストは、明示的なブールを渡す必要があります。 SDK のシグネチャは変更されません。

- 日本語 — 追加は空いている位置、変更・削除は既存の点が対象です。保存の承認と書込権限には真偽値を使います。Undoで元の内容に戻っても古い提案は再利用できません。
- Español — Inserte en un ダニ libre y cambie o borre un punto 存在. booleanos の para checkar y autorizar を使用します。 トラスのdeshacer debe renovar la propuesta。
- 简体中文 — 只能在空刻度插入，修改和删除须指定现有点。确认和授权使用布尔值。撤销后须重新提交新提案。

TypeScript をビルドした後、実行 `python tools/check_selected_velocity.py --operation points` 設置された車輪およびnpmのパッケージのため。 テストは、すべての3つの編集のために完全なZIPバイトを比較し、非ブーランの付与を拒否し、SQLiteを再オープンし、正確なUndoをチェックします。 不透明な備品の状態を使用します。 ネイティブチェックは、音声と通知を個別に測定します。

同じ編集の再生手順では、SQLiteに確定したチェックポイントを両SDKのProject Syncホストへ読み込みます。編集側はCLAPの選択を保ったまま、バックグラウンドのビューでVST3のSource Tick 4の点を読みます。

| チェックポイント | VST3監視側の値 | 編集側の閲覧範囲 | 通知された改訂 |
|---|---:|---|---|
| オープン・プレビュー・編集拒否 | 0.25 | 両方のレーン | なし |
| 編集を確定 | 0.125 | 両方のレーン | 2 |
| 閲覧範囲を絞り、古い要求を拒否 | 0.125 | スコアの曲名 | なし |
| Undoを確定 | 0.25 | スコアの曲名 | 3 |

別の再生試験では、先に確定したCLAPの編集が1回だけ通知され、競合に負けたVST3編集から追加の通知が出ないことを確認します。古い応答、解約済みの購読ID、重複通知は拒否されます。この試験でSDKのホストとクライアントは参照プロセス内で動きます。

Windowsでは保存編集コマンドに `--vst3-sync SYNC_HOST SYNC_FIXTURE` を追加します。[Project Sync ABIプローブとプロファイル試験モジュール](#verify-the-native-project-sync-binding)をビルドします。プローブは各SDKの7段階の記録2組を、実VST3 Tool 2個で再生します。ビューの正確なバイト列、更新の原因となった改訂、閲覧範囲を絞った後の旧参照先の失効、遅延した改訂応答の拒否を検証します。保存競合の記録では、負けた保存とUndo後の古い再試行による読み取りはありません。新しく確定した改訂では読み取りが発生します。

次のコマンドで、VST3の提案と同期の両方を一度に確認できます。PowerShell変数には、各ビルドで出力された実行ファイルとモジュールのパスを指定します。

```powershell
python examples/sdk/tools-editing/check_saved_automation_edit.py $VstHost $VstAutomation $ClapHost $ClapGain `
  --vst3-tool $ToolLoader $ToolFixture --vst3-sync $SyncHost $SyncFixture
```

<a id="compare-score-edits"></a>
## スコア編集の結果を比較する

<a id="score-workspace--python-cli-preview"></a>
### スコアワークスペース・Python CLIプレビュー

開発ホイールをクリーンなPython 3.11+環境にインストールします。 次のPowerShellの例では、サポートされているCore 6.0.0ファイルを含む新しいディレクトリを使用します。 `song.ostf`. 準備する `velocity.json` 提案された変更を使って. この例では、現在名前付きノートに速度があると仮定します 100. 実際の使用 IDs スコアからの価値を。

```json
[{"noteId":"lite.note.2.1","before":100,"after":90}]
```

```powershell
$opened = ostf-score-edit init edits.sqlite song.ostf | ConvertFrom-Json
$editArgs = @('edits.sqlite', 'edit-note-velocity', 'velocity.json',
              '--track', 'lite.melody', '--clip', 'lite.clip.2', '--note', 'lite.note.2.1',
              '--base', $opened.base)
$review = ostf-score-edit preview @editArgs | ConvertFrom-Json
$review | ConvertTo-Json -Depth 8
```

確認後 IDs, 値と候補の消化前後, 元の保存、エクスポート、復元する次のコマンドを実行します.

```powershell
$saved = ostf-score-edit apply @editArgs --approve $review.approval | ConvertFrom-Json
ostf-score-edit export edits.sqlite changed.ostf --base $saved.base
$restored = ostf-score-edit undo edits.sqlite --base $saved.base | ConvertFrom-Json
ostf-score-edit export edits.sqlite restored.ostf --base $restored.base
```

| 観察段階 | Revision | Velocity | 宇都宮店 |
|---|---:|---:|---|
| 開いてプレビュー | 1 | 100 | No |
| 申請と再オープン | 2 | 90 | Yes |
| 解禁と再オープン | 3 | 100 | No |

- 日本語 — 開発版Python CLIで、原本を変更せずに作業用のSQLiteへ保存します。確認した提案だけを適用し、再起動後も直前の1回を元のバイト列に戻せます。取り込み後に原本を別途変更しても作業版には反映されません。
- Español — La CLI preliminar de Python Guarda una copia en SQLite. ラ・プロピッチェスタ・アンテス・デ・ペリサラを見直します。 アル ボルバー abrir puede deshacer el último cambio y recuperar los バイト オリジナル. ラコピア es インディペンデント デル archivo importado.
- 简体中文 — 开发版 Python CLI 将工作副本保存在 SQLite 中。确认提案后再应用。重新打开后仍可撤销最近一次修改并恢复原始字节。副本与导入的原文件相互独立。

[コマンドの参照と制限](../../../sdk/python/README.md#score-workspace--python-cli-preview) · [独立コンシューマー](../../../../../../examples/sdk/tools-editing/check_save_contract.py)

Run `python tools/check_selected_velocity.py --operation save` リポジトリのルートから、ホイールをビルドしてインストールし、実際のコマンドを実行します。 6つのWindows x64のケースは、コアとスコアのみOSTFPで速度、分割、スケールをカバーします。 各レースは2つの作家を争い、階段の拒絶、再開されたコンテンツとバイトの解明のUndoを検証します。 速度ケースは、失敗したSQLite書き込みをシミュレートします。 公開された 1.1.27 ホイールと JavaScript リファレンス ホストは、この CLI を提供していません。

<a id="adding-scales--stable-sdk-1x-contract"></a>
### スケールの追加・安定SDK 1.x契約

リビジョンを使用する 1 `edit-scale` とのこと `harmony-range` タイムされたスケールを上に加えるために
既存のコード。 ザ・オブ・ザ・ザ・ [Python](../../../sdk/python/README.md#scale-additions)
そして、 [TypeScript](../../../sdk/typescript/README.md#scale-additions) パッケージルート
カバーは支えられた中心 5.4.0 および 6.0.0 のスコアおよびスコアだけ OSTFP のプロジェクト。
公開のドラフト名や戻りタイプの滞在を想定しています。

スコアティック 480 から 960 までの選択のために、コードは 470 から始まります
500で終わると、文脈に現れます。 以下の提案はAマイナーを追加します。
完全な選択のため。 480 で終わるか、960 で始まる既存のスケール
触れないまま。

```json
[{"id":"profile.scale","start":480,"duration":480,"tonic":{"step":"A","alter":0},"intervals":[0,2,3,5,7,8,10]}]
```

| Step | 結果 |
| --- | --- |
| 読み、エンコード | 保存された順序でPPQ、半開いた範囲および交差のコードおよびスケールの配置を戻して下さい。 |
| Parse | 非空の配列を要求して下さい、独特 IDs、必要なダニおよび範囲内の肯定的な持続期間. トーニックは整数変化を伴うA-Gです −2 へ へ に へ ? 2. インターバルは異なる整数 0–11 以下を含む 0. |
| Stage | ライブリビジョンと既存のスケールの配置を確認してください。 隣接する間隔は許可されます。 1 tick の重複は、バッチを拒否します。 |
| Write | ソースのアイデンティティ、コードのプレースメント、新鮮なチェック IDs. 既存のスコアトークンを維持し、提案順序で付く. ホストはコミットとUndoの前に再び新鮮さをチェックします。 |

文字または数字で始まる1〜128のASCII文字の新鮮なIDを使用してください。
続いて文字、数字、 `._:-`. Writersは現在、既存の予約を受け付けています `id`
スコア全体で参照を含むフィールド、オパクをスキップする
`extensions` ペイロード。 競合IDは、新しい提案が必要です。
用途 `SDK.INVALID_ARGUMENT` 無効な範囲またはリビジョンを診断するには、
`SDK.INVALID_STRUCTURE` 無効なプレースメント、重複またはIDの競合のため、
`SDK.STALE_ARTIFACT` 変更されたリビジョンまたはソースのため、 `SDK.RESOURCE_LIMIT`
コンテキストや提案が65,536 UTF-8バイトを超える場合。

この契約は、追加をカバーしています。 交換、削除、キー変更、
依存する文書、輸送、DAW ストレージは、別のスコープを持っています。
トランザクションフローが変更されていないため、既存の比較図が適用されます。

- 日本語　指定範囲と重なるコードとスケールを保存順で読みます。例では480ティックから960ティックの直前までイ短調のスケールを追加します。既存区間との境界は共有できます。1ティックでも重なる場合や、使用済みIDを指定した場合は一括で拒否します。
- Español Se leen los acordes y escalas que cruzan la selección en el orden Guardado. Se añade la menor desde el ダニ 480 hasta el 960, 罪 incluirlo. Se アドマイト el コンタクト entre extremos. 未 solapamiento o un ID ocupado rechaza el lote.
- 简体中文　按保存顺序读取与选区相交的和弦和音阶。示例在第 480 至 960 刻度之间添加 A 自然小调，不含终点。区间可以相邻。若有重叠或标识已占用，拒绝整批添加。

対象の [インストールされたSDKチェック](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/51268778704) Windows Server 2022 と Ubuntu 24.04 で Python 3.12 と Node 22.13.1 を渡しました。 Windows x64 は別の VST3 参照の比較を渡しました。

以下を実行します。 [Pythonコンシューマー](../../../../../../examples/sdk/tools-editing/check_scale_contract.py) そして、 [ノードコンシューマー](../../../../../../examples/sdk/tools-editing/scale-contract.mjs)
新鮮なパッケージに対して SDKs.

```sh
npm --prefix sdk/typescript run build
python tools/check_selected_velocity.py --operation scale
```

<a id="selected-note-velocity--stable-sdk-1x-contract"></a>
### ノート速度・安定したSDK 1.x契約を選択

用途 `edit-note-velocity` リビジョン1 `note-selection` コードを柔らかくしなくてもコードを柔らかくする
メモを移動します。 この契約はカバーします [Python](../../../sdk/python/README.md#selected-velocity)
そして、 [TypeScript](../../../sdk/typescript/README.md#selected-velocity) パッケージのルートのための
サポートされている 5.4.0 または 6.0.0 コアとスコアのみで 1 つのトラックとクリップの直接メモ
OSTFPの入力。 既存のドラフト関数名を保持します。 オプションツール
トランスポート、コンプ、レゾリューション、複数のクリップ、外部依存関係、および
各DAWの持続とUndoの実装は独立したスコープを持っています。

| 入力またはアクション | 結果 |
| --- | --- |
| ユニークを選択 IDs あらゆる順序で | ホストはクリップ順にメモを送信します。 提案はサブセットを変更することがあります。 |
| `[{"noteId":"n1","before":60,"after":70},{"noteId":"n2","before":null,"after":50}]` | 60を70に置き換え、n2がアタック速度がなかった場合にのみ50を追加してください。 |
| 変更されていない値、を含む `6.00e1` → 60 | 元の数値のスペルを保持します。 全く変更されていない提案はホストのUndoの記入項目を作成しません。 |
| ミスや曖昧なトラックやクリップ | `SDK.UNRESOLVED_RESOURCE` |
| 選択を空にしたり、選択を複製したり、選択されたノートを未知に使用したり、選択または空の編集を変更したりする | `SDK.INVALID_ARGUMENT` |
| 統計速度または不一致のアーカイブのアイデンティティ | `SDK.STALE_ARTIFACT` |
| 重複した提案 ID、無効なアタック速度、または1〜127の外側の偏差エンドポイント | `SDK.INVALID_STRUCTURE` |
| 提案は65,536 UTF-8バイトよりも大きい | `SDK.RESOURCE_LIMIT` |

候補を返す前に、すべての変更を検証します。 バイトを外で保存する
編集ポリシーによって許可されていないデータを含む変更されたスコアトークン。 ザ・オブ・ザ・ザ・
ホストは、プロジェクト ID とリビジョンをコミットで再びチェックします。 競争の編集
コミットやUndoを防止します。 保存時にアーカイブピンが更新されます。 Undoは復元します
参照ホストの元のバイト。 既存の発信者は重複を削除する必要があります
おすすめ商品 IDs 投稿前. ファイル名やファイルのマイグレーションは不要です。

- 日本語　SDK 1.xでは、1つのクリップに直接含まれる選択音符の発音ベロシティを保証します。元値がない場合は `null` を指定し、変更後の値と偏差適用後の値を1～127に収めます。1件でも不一致なら全体を拒否し、変更しない音符の表記を保持します。
- Español El SDK 1.x garantiza la edición de la velocidad de ataque de notas Directas de un クリップ. 利用条件 `null` si falta el valor previo. El valor y el resultado con desviación deben quedar entre 1 y 127. 反対のコンボrechaza todo el lote y se conserva la escritura de los valores intactos.
- 简体中文　SDK 1.x 保证编辑单个片段直接包含的所选音符起音力度。原值缺失时使用 `null`。新值和加上偏差后的值都须在 1–127 之间。任一冲突都会拒绝整批修改，未变更的数值保留原始写法。

以下を実行します。 [独立した利用側](../../../../../../examples/sdk/tools-editing/check_velocity_contract.py) そして、その
[ノードカウンターパート](../../../../../../examples/sdk/tools-editing/velocity-contract.mjs) 新鮮なパッケージ付き SDKs.

```sh
npm --prefix sdk/typescript run build
python tools/check_selected_velocity.py
```

Windowsのx64ローカル点検および [Windowsサーバー2022およびUbuntu 24.04のパッケージのテスト](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/51262367328) カバー 147 言語ごとの中心の箱、
22 組のホストのシナリオと 16 個のプレランチの拒否. 認証しない
公開パッケージ。 下記の図は、選択したノートにも適用されます。
リクエストとトランザクションのシーケンスが変更されていないため、契約は変更されません。

<a id="compare-the-three-reference-operations"></a>
### 3つの参照操作を比較する

JavaScriptとPythonの例は同じ試験用Toolを動かします。各ホストは同じスコアと選択範囲から要求を作り、SDKで応答を検証します。編集を確定して保存ファイルを開き直し、Undoで元のバイト列を復元します。選択を逆のクリック順で受け取っても、各ホストは保存されたクリップの順に並べ直します。

```mermaid
flowchart LR
  js["Node.js host"] --> request["Revision 1 JSON request"]
  py["Python host"] --> request
  request --> tool["One test tool"]
  tool --> reply["Proposal"]
  reply --> result["Commit → reopen → Undo in both hosts"]
```

リポジトリのルートで、TypeScript SDKのビルドに必要なツールを用意してから、次のコマンドでビルドと比較を実行します。PythonホストはこのチェックアウトのSDKソースを読み込みます。

```sh
npm --prefix sdk/typescript run build
python examples/sdk/tools-editing/check.py
```

| 操作 | 開き直した後に確かめる結果 |
|---|---|
| ベロシティー変更 | 選択範囲の先頭ノートのベロシティーが100から90に変わります。他のフィールドとノートは保たれます。 |
| ノート分割 | Score Tick 30720に置かれたクリップで、ノートをクリップ相対位置0と960の2音に分割し、間に空白を残します。1音目は元のIDを保持し、2音目にはホストごとに異なるIDが付きます。 |
| スケール追加 | 選択の手前から続くAmを読み取り、選択範囲 `[480, 960)` にAマイナーのスケールを追加します。 |

各結果を期待するスコアと照合します。要求と提案のJSONを値で比較し、Manifestで固定された参照とUndo後のバイト列を確認します。編集が失敗する場合やToolが提案を辞退する場合も両方のファイル形式で試します。作業対象は[デモ](../../../../../../examples/6.0/a-path-into-the-chorus.ostf)の一時コピーです。歌詞の参照を除いてスコアのみの入力を作ります。

移植可能な試験では、標準入出力で通信する別プロセスとしてToolを実行します。両ホストとも単一書き込みで管理し、確定前に別の改訂を入れて競合が拒否されることを確かめます。実DAWでは、このトランザクションをDAWの原子的な保存と画面のUndoに接続します。この比較が対象とするのは保存データです。

<a id="refresh-background-harmony-after-a-commit"></a>
## 編集確定後に背景の和声を更新する

SDK 1.xは、シリアル化されたインプロセスポーリングを保証します。 それぞれのオープンプロジェクトを一意の ID に与えます。 ポイル `notice` 最後から **募集職種** 送信者でもリビジョン。 逃した投票を繰り返します。 オンリーワン `notify`, 古いスナップショットを隠して使用 `read` そして、 `accept` リフレッシュする。 新しい通知は、最小限の許容リビジョンを上げます。 クライアントをクローズ解除します。

コミット後の完全承認されたビューを公開します。 キャプチャの発生時にコミットまたは閉鎖を補う `SDK.STALE_ARTIFACT`. スコープの変更セットが上昇する `SDK.INVALID_ARGUMENT`. ネザーの失敗は拒否されたビューを公開します. 署名の移行は必要ありません。. 持続性および外的な DAWs この保証の外にあります。

- 日本語 — 依頼元も最後に受理した改訂から再照会します。通知がまとめて届いても最新の表示だけを採用します。
- Español — El emisor también コンサルタント デド ラ ビュルティマ revisión aceptada. Si se agrupan avisos, ソロ se muestra la vista realizada.
- 简体中文 — 发起方也从上次接受的版本开始查询。合并通知后只显示最新视图。

TypeScript をビルドした後、実行 `python tools/check_selected_velocity.py --operation sync` 取り付けられた車輪およびnpmのtarballをテストするため。 各利用側は、逆注文で返信し、競合する出版物ですべての24の通知の注文をチェックします。

2つの例は、ホストで同じスケール編集を行います。ノートを表示するToolは選択を維持したまま更新後の和声を読み取ります。ノートだけの読み取り権限、別のプロジェクト、古い提案、通知の集約、Undoも試します。ProjectSyncClientへの応答を遅らせ、必要な改訂を受け取った後にだけ新しいビューが公開されることを確かめます。

```sh
node examples/sdk/tools-editing/project-sync.mjs
python examples/sdk/tools-editing/project_sync.py
```

両ホストで編集確定とUndoの改訂が一致します。クライアントは古い応答と別の購読に対する応答を拒否します。

実行例では、更新待ちのクライアントに不正な通知を渡し、保留中の購読と改訂が維持されることを確認します。その後、正しい応答でビューを更新します。

不正なスナップショット応答が来ても、保留中の読み直しは維持されます。参照例では不正引数の診断を確認し、その後に正しいスナップショットでビューを更新します。別の購読宛て、読み直し完了後、切断後の応答は無視されます。

実行例では、権限の置き換え時に未知の範囲名、オブジェクト、配列を拒否します。既存の購読では、許可されたスケール編集とUndoを続けられます。インストール済みSDKのパスを指定すると、npmとwheelを使って試せます。

| プロジェクト改訂 | 背景の和声 | ノートの選択 |
|---:|---|---|
| 1 | 元の和声 | 最初の選択 |
| 2 | Aマイナーのスケール `sync.scale` | 選択を維持 |
| 3 | Undoで元の和声を復元 | 選択を維持 |

<a id="run-the-windows-vst3-comparison"></a>
## Windowsで実VST3を使って比較する

<a id="selected-note-splitting--stable-sdk-1x-contract"></a>
### 選択されたノートの分割・安定したSDK 1.xの契約

対象の [Python](../../../sdk/python/README.md#selected-split) そして、
[TypeScript](../../../sdk/typescript/README.md#selected-split) パッケージルート
サポートリビジョン1 `split-notes` とのこと `note-selection`. 直接メモを1つに使用して下さい
サポートされているコアのクリップ 5.4.0 または 6.0.0 スコアまたはスコアのみ OSTFP プロジェクト.
提案を運ぶ1つの方法のテストの下のVST3の据え付け品。 ディスカバリー、ネイティブ
トランスポート、再生、DAWのストレージおよびUndoは別々の契約です。

スコアティック30720で始まるクリップのために、持続的なノートを2つに分けて下さい
ギャップでアタックする。 ホストは2番目のIDを供給します。 `new.1`.

```json
[{"noteId":"n1","strokes":[
  {"startTick":30720,"endTick":31200,"velocity":72},
  {"startTick":31680,"endTick":32640,"velocity":88}
]}]
```

| 結果 | クリップ相対的な開始 | Duration | Attack |
| --- | ---: | ---: | ---: |
| n1 | 0 | 480 | 72 |
| Gap | 480 | 480 | — |
| 新規.1 | 960 | 960 | 88 |

選択されたユニークな使用 IDs 整数と整数 half-open スコアティック間隔. ストローク
元の間隔のギャップに触れるか、または残すかもしれません。 最初は保持します
ソースID。 追加のストロークごとに1つの異なる未使用のIDを予約する
グループがリバースクリップ注文に到着しても、提案順序。 ASCIIを使う
文字または数字を最初に、文字、数字、または `._:-`最大128文字。
ピッチ、有効な状態、解放の速度および支えられた偏差を達成して下さい。
省略されたグループ、空のストローク、または同じ単一のストロークは、
オリジナルノートバイト。 潜在速度は明示的な値とは異なる。
既存の名前とシグネチャは有効です。 ID のシーケンスを渡して下さい、決してベール ストリング。

| 注入された入力 | Diagnostic |
| --- | --- |
| 分離または変更されたソースのアイデンティティ | `SDK.STALE_ARTIFACT` |
| 重複選択、間違ったIDカウントまたは新しいIDを占有する | `SDK.INVALID_ARGUMENT` |
| 不明な所有者または選択の外側に注意してください | `SDK.UNRESOLVED_RESOURCE` |
| オーバーラップ、ゼロ持続時間、範囲外ストロークまたはアタック1〜127外 | `SDK.INVALID_STRUCTURE` |
| 互換性のない保持偏差、サポートされていない参照または属性 | `SDK.UNSUPPORTED_FORMAT` |
| 65,536 UTF-8バイト以上の提案 | `SDK.RESOURCE_LIMIT` |

候補をコミットする前に、完全な編集を検証します。 ホストチェック
コミットし、Undoの前に再び新鮮さ。 レビュー 歌詞, 参照を取る
それぞれに従属する文書。 ザ・オブ・ザ・ザ・ [独立した利用側](../../../../../../examples/sdk/tools-editing/check_split_contract.py)
そして、 [ノードリーダー](../../../../../../examples/sdk/tools-editing/split-contract.mjs) 240 tick のすべての内部カットを比較します。
注意、逆順グループ、無接触のメモ、無効なバッチの拒否。

- 日本語　1クリップ内の選択音符を、元の区間を越えない複数の音符に分割します。先頭のIDと音高・有効状態を保ち、後続にはホストが重複しないIDを割り当てます。区間の重なりや古い提案があれば一括で拒否します。
- Español Divida notas de un クリップ dentro de sus インターバルトス オリジナル. Se conservan la altura, la activación y el プライマー ID. El anfitrion asigna los demás. 非 solapamiento o una revisión obsoleta impide aplicar el lote.
- 简体中文　在一个片段内按原音符的时间范围进行分割。保留音高、启用状态和首个标识，其余标识由宿主分配。发生重叠或版本过期时拒绝整批修改。

```sh
npm --prefix sdk/typescript run build
python tools/check_selected_velocity.py --operation split
```

対象の [インストールパッケージチェック](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/51266137916) Windows Server 2022 と Ubuntu 24.04 で Python 3.12 と Node 22.13.1 を渡しました。 以下のネイティブテストは、Windows x64で別途検証されています。

<a id="native-windows-reference-test"></a>
### ネイティブWindowsリファレンステスト

LLVM-MinGW、VST3 SDKヘッダー、jsoncons 1.5.0を用意します。`$vstSdk` と `$jsoncons` にはそれぞれのインクルードディレクトリを指定し、先にTypeScript SDKをビルドします。

```powershell
New-Item -ItemType Directory -Force artifacts/tools-vst3-profile | Out-Null
clang++ -std=c++17 -O2 -static -shared -DOSTF_TOOLS_PROFILE_FIXTURE -I sdk/cpp/include -isystem $vstSdk -isystem $jsoncons sdk/cpp/tests/tools_vst3_fixture.cpp -o artifacts/tools-vst3-profile/editing-profile.vst3
clang++ -std=c++17 -O2 -static -municode -I sdk/cpp/include -isystem $vstSdk sdk/cpp/tests/tools_vst3_loader_win.cpp -o artifacts/tools-vst3-profile/probe.exe
python examples/sdk/tools-editing/check.py --vst3 artifacts/tools-vst3-profile/probe.exe artifacts/tools-vst3-profile/editing-profile.vst3
```

ローダーはビルドしたモジュールを開いて共通の提案インターフェースを呼び出します。各操作とファイル形式で、編集成功、確定前の古い改訂、Undo前の競合編集、Toolの辞退、ホスト機能の不足を確認します。Pythonホストは確定後とUndo後にSQLiteを開き直します。検証器は保存改訂を照合し、別のプロジェクトが保たれることを確認します。JavaScriptホストはファイルの置換を使います。

<a id="verify-the-native-project-sync-binding"></a>
## 実VST3のProject Syncを検証する

上記のWindows用モジュールをビルドしたら、同期試験をビルドして実行します。同じVST3モジュールから2個のコンポーネントを開き、接続、編集確定、Undo、切断後のビューを確認します。

```powershell
clang++ -std=c++17 -O2 -static -I sdk/cpp/include -isystem $vstSdk sdk/cpp/tests/tools_project_sync_vst3.cpp -o artifacts/tools-vst3-profile/project-sync-abi.exe
& ./artifacts/tools-vst3-profile/project-sync-abi.exe artifacts/tools-vst3-profile/editing-profile.vst3
```

上のビルド後に、まず単体OSTFの試験を実行します。次に音声付きOSTFPでPythonとの比較も実行します。

配布SDKで比較するには、OSTF_TEST_INSTALLED_NPMとOSTF_TEST_INSTALLED_PYTHONに証跡採取用ホストと同じ隔離インストール先を指定します。書き込みと再読込のワーカーにも同じ指定が引き継がれます。

```powershell
node examples/sdk/tools-editing/project-sync-saved.mjs artifacts/tools-vst3-profile/project-sync-abi.exe artifacts/tools-vst3-profile/probe.exe artifacts/tools-vst3-profile/editing-profile.vst3
node examples/sdk/tools-editing/project-sync-saved.mjs artifacts/tools-vst3-profile/project-sync-abi.exe artifacts/tools-vst3-profile/probe.exe artifacts/tools-vst3-profile/editing-profile.vst3 --ostfp python
```

仕様にある `project-sync-saved.mjs` を実行し、保存済みのOSTFまたはOSTFPでVST3の動作を比較します。音声付きのケースでは、再読込後に2個のToolが曲名と選択したノートを読みます。一方のToolをセクションの購読へ切り替えると、ホストは前の接続からキューに残っていた通知を破棄します。曲名を読むToolの購読は継続します。 [コマンドと確認結果](../../../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-views-from-a-saved-edit-and-undo)

ネイティブの例はToolごとに1個の[参照通知ルーター](../../../../../../sdk/cpp/tests/tools_project_sync_reference_host.hpp)を使います。通知をキューに入れる時点で接続を識別できる情報を付け、ホストの制御経路で配信します。データソースへの権限はホストが管理し、Toolを解放する前に明示的に切断します。別のOSTFPに3個目のToolを接続し、通知が混ざってもプロジェクトをまたがず、各Toolが自分の最新改訂を1回だけ読み取ることを確認します。 [接続と通知の図](../../../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

音声付きのケースでは、改訂1の同じVST3インスタンスから、解除済み・読み取り専用・書き込み可能の3つの接続で同一のスケール提案を取得します。最初の2つは権限の検査で拒否されます。別の曲名編集で改訂が進むと、保留中の書き込み提案も古くなります。ホストは現在のスコアで再提案を求め、曲名の変更を保ったまま保存します。Python実行ファイルも指定すると、両参照ホストが同じVST3応答を別々のSQLiteファイルに適用し、保存ZIPの全メンバーと、Undoで復元した両方のチェックポイントのバイト列を照合します。 [提案の流れ](../../../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

元のバイト列を完全に復元しても、改訂1の保留提案は拒否されます。Redoは曲名だけを編集したチェックポイントと、曲名とスケールを編集したチェックポイントを順に復元します。それぞれを保存すると、前回保存したバイト列と一致します。

同じコマンドから `project-sync-writer.mjs` を別プロセスで起動します。このプロセスが新しい曲名を保存する間、元のセッションには未保存のRedoが残っています。保存と再試行は競合を報告し、新しい保存済みパッケージと編集中の曲名・和声のビューを両方保持します。

次にセッションは確認済みのローカル改訂を明示的に破棄し、保存済みパッケージとそのストレージトークンを採用します。新しいVST3要求で外部の曲名を保ったままスケールを復元し、Undo後に保存すると外部が保存したZIPと全バイト一致します。

同じ試験でJavaScriptホストのビューと通知を、実VST3 Tool 2個で再生します。Python実行ファイルを指定すると、独立したPython試験の記録を取り、記録された各段階の通知とビューを両SDKで比較してから、そのビューも別に再生します。プローブは各ビューと読み取り回数を検証します。

プローブは、キューに残っている再読込の通知より先に、スケール編集の通知を配信します。Toolがスケール編集後のビューを取得すると、重複や遅延した通知による2回目の読み取りは発生しません。

プローブは曲名データソースの改訂を進める一方、和声を再読込時の改訂に留めます。一方の試験では、和声が追加通知なしで新しい改訂に追いつきます。もう一方では応答待ちの接続を解除し、同じ改訂でSDKが記録した新しいセクション購読へToolを接続します。接続前後とも古い通知が破棄され、Undo時は新しい接続でセクションのビューを読みます。

復旧試験では、ネイティブのスケール提案を保留したまま、編集権限をセクションの読み取り専用権限に置き換えます。どちらの権限で送っても、編集処理が始まる前に拒否されます。別の有効な権限で要求すると、同じ編集を保存できます。

Undoで外部のチェックポイントを復元した後、ホストは未定義の読み取り範囲への変更を試みます。変更は失敗し、元の権限は保留中のネイティブ提案を適用できます。適用が1回だけ行われること、再送が拒否されること、Undoで元に戻ることを確かめます。

プローブは失敗した切り替えの間もネイティブ接続を保持し、続く編集とUndoで、許可されたビューを各1回だけ読み取ることを検証します。

<a id="handle-delayed-notifications-and-retry-undo"></a>
### 遅延通知を処理してUndoを再試行する

プローブは編集通知をUndo後までキューに留めます。閲覧範囲のJSONが改訂12と同じでも、Toolは改訂14を1回だけ要求し、遅れて届いた編集通知は無視します。

データソースが改訂13を返した場合、Toolは改訂14の要求を保留します。改訂13の応答に以前の編集データが入っていても、復元後と同じバイト列が入っていても、扱いは同じです。

JavaScriptとPythonの試験では、これらの応答をSDKの同期クライアントにも直接渡します。クライアントは、改訂が最新でも別の購読への応答なら無視し、自分の購読の最新ビューを1回だけ受け入れます。

ホストは未確定のVST3提案を保ったまま編集とUndoを行います。元のZIPのバイト列が戻っても、その提案の改訂は古いままです。現在の改訂から新しく要求した提案は同じ内容を返し、既存の権限で適用して保存できます。

最初の試行では、サンプルがセクションのビューを返しません。ホストは既存のビューを改訂14に保ち、通知を出しません。すべてのビューを返せるようになった後、同じ提案を1回だけ確定し、保存とUndoを行えます。

プローブは、ビューの生成に失敗したときは読み取りがなく、再試行の成功時とUndo時には各Toolが1回ずつ読むことを確認します。2回の保存では読み取りは増えません。

参照ホストは再試行の候補を準備する間も、購読中のビューを読み取ります。JavaScriptの処理の実行中やPythonの処理に再入したときには、2件目の編集、保存、権限の差し替え、Undoが拒否されます。最初の編集はその後、通常どおり確定します。

同じサンプルで、UndoとRedoの初回もセクションのビューを省きます。その後すべてのビューを返せるようにすると各操作を再試行でき、保存によって対応するOSTFPが全バイト復元されます。

Windowsのプローブは、失敗した切り替えでも保存でもビューが読み取られないことを確認します。改訂16・17への再試行と、改訂18へのUndoがそれぞれ成功すると、接続中の各Toolがビューを1回ずつ読みます。

<a id="open-the-saved-velocity-edit-in-a-new-process"></a>
### 保存したベロシティー編集を別プロセスで開く

分岐の試験では、スケール編集をUndoした後、別のVST3ベロシティー編集を試みます。ビュー生成が不完全なら以前のスケール編集をRedoできます。同じ復元済みのZIPから新しいベロシティー編集を確定すると、ノートが100から90に変わり、以前のRedo項目が消えます。保存後もWAVはそのままです。

プローブは曲名と選択ノートの購読を使って編集の分岐を再生します。確定した改訂ごとに1回だけ読み取り、編集の失敗、古いRedoの拒否、プロジェクトの保存による追加の読み取りは発生しません。

編集側でベロシティー変更をUndoする前に、`project-sync-reopen.mjs` が別のNodeプロセスでチェックポイントを開きます。新しい購読でノートと曲名を報告し、関連付けられたWAVを確認します。旧セッションの通知と読み取り要求は拒否され、SQLiteの保存改訂はそのままです。

Pythonを指定すると、独立したPythonの読み取りプロセスがJavaScriptの保存データを、Nodeの読み取りプロセスがPythonの保存データを開きます。どちらの方向でも、ビューとデータの同一性を照合し、旧権限の要求が拒否されることを確認します。

Windowsのプローブは返された曲名とノートのビューへ2個のToolを接続し、最初の新しい読み取りの前後で旧通知を送ります。新しい接続はそれぞれ改訂1を1回だけ読みます。

開き直した両ホストで曲名をローカル編集し、更新したビューを改訂2として報告します。各Toolは自分のビューを1回読みます。ノートはベロシティー90を保ち、WAVは一致し、SQLiteには先に保存したチェックポイントが残ります。

参照試験では、開き直したホストから保存改訂を照合して書き込む場合も確認します。元のホストが古い保存改訂を使ってUndoを保存しようとすると失敗します。別のプロセスが、開き直したホストの保存済みパッケージから曲名・ノート・WAVを読み取ります。

元のホストはローカルのUndoを確認して破棄し、先に確定したチェックポイントと保存改訂を採用します。曲名とノートの既存購読に改訂25が届き、その後の曲名編集は改訂26として保存されます。

VST3プローブは、拒否された保存と再読込で現在の曲名・ノートのビューが保たれることを確認します。確定した再読込と後続の曲名編集では、各Toolがそれぞれ1回ずつ読み取ります。

<a id="recover-a-lost-save-response-by-operation-id"></a>
### 操作IDから保存結果を回収する

開き直したプロセスは、保存改訂を照合して確定するSaveに操作IDを記録します。次の曲名変更が保存された後も、読み取り側は書き込みをせずに以前の保存結果を取得できます。以前の操作IDと最新のパッケージを組み合わせて照会すると、同一性の検査で拒否されます。

試験では保存前に候補の同一性を特定し、確定後に応答だけを途切れさせます。ホストは読み取り専用の確定記録の照会で結果を回収し、保存済みOSTFPから作業を続けます。

SQLiteへの書き込み前にも処理を中断します。照会しても確定記録は見つからず、保存改訂とバイト列は元のままです。明示的に再試行すると、準備済みのパッケージが1回だけ確定します。

別のチェックポイントでは、別プロセスが同一のOSTFPを異なる操作IDで保存します。保存を確定した側の記録だけが存在し、中断された操作の確定記録は見つかりません。以前の保存改訂で再試行しても、先に確定した改訂とZIPはそのままです。

<a id="verify-sqlite-save-and-read-isolation"></a>
### SQLiteの保存中に読み取り側から見える状態を確かめる

Python実行ファイルを指定したWindowsのOSTFPコマンドでは、NodeとPythonの各書き込み処理が確定する境界も確認します。読み取りトランザクションが開いている間、書き込み処理は確定に必要なSQLiteロックを取得できません。読み取りを終了すると、新しい読み取りで更新済みのOSTFPと確定記録を確認できます。書き込みがタイムアウトするまで読み取りを継続すると、以前のOSTFPが保存されたまま、新しい確定記録は作られません。両方のケースを既定のロールバックジャーナルで試します。

別のSQLiteデータベースをWALモードに設定すると、既存の読み取りトランザクションを開いたままでも両SDKの書き込み処理がそれぞれ確定します。保存直後にSDKの別接続で読むと、更新後のOSTFPとその確定記録を取得できます。元の読み取りトランザクションには以前のファイルが見え、新しい確定記録は見えません。その接続も新しい読み取りを開始すれば、新しい改訂が見えます。

WALの試験では、初回Saveの確定記録の追加を中断する試験用トリガーも使います。両方の読み取り側から元のOSTFPが見え、新しい確定記録はありません。トリガーを削除して同じSaveを再試行すると、改訂が1回進み、対応する確定記録が作られることを確かめます。

最初の読み取りを開いたまま、別の操作IDで2つ目の曲名を保存します。新しい接続は2件の確定記録を個別に取得し、2つ目のパッケージを現在のOSTFPとして読みます。確定記録の間でパッケージの同一性を入れ替えた照会は拒否されます。

別のWALチェックポイントでは、開き直した各ホストが曲名編集を保存し、Undoを3件目、Redoを4件目の操作として保存します。1回目の保存とUndoのOSTFPは全バイト一致し、2回目の保存とRedoも一致します。試験では4件の確定記録を確認し、Undo後とRedo後のどちらでも、同じバイト列を持つ以前の改訂に基づく書き込みが競合になることを検証します。

このコマンドは、再ビルドしたプローブの `--wal-sync` モードで、各SDKが記録したWALの7段階を再生します。2個のVST3インスタンスで曲名とノートのビューを照合し、接続、編集、Undo、Redoの各時点で1回ずつ読み取ることを確認します。その間に行うSaveで読み取り回数は増えません。

<a id="refresh-wal-views-after-delayed-notifications"></a>
### 通知が遅れたときにWALのビューを更新する

同じモードの2つ目の再生では、ToolがRedoを読むまでUndoの通知を保留します。各Toolは待っている間は前のビューを維持し、改訂4を1回だけ読みます。遅れて届いたUndoと重複したRedoの通知が届いても、そのビューを維持します。

3つ目の再生では、曲名を読むToolがRedoの改訂4を読む間、ノートのソースをUndoの改訂3に留めます。プローブはノートの読み取りが2回保留され、3回目でも期待したバイト列に古い改訂が付いていれば保留のままであることを確認します。正しい改訂を持つ応答が届いたときだけ読み取りが完了します。新しい通知は送りません。

別の再生では、SDKのノート購読を差し替えた後に記録した、音高だけのビューを使います。プローブはノート全体を読む要求が保留中のまま、新しいソースを接続します。キューに残った通知は破棄され、以前のソースが新しい改訂に追いついた後も追加の要求は届きません。曲名のビューは改訂4を維持します。

同じ再生で既存の権限を使って後続の曲名編集を適用し、保存します。有効な両Toolは改訂5で1回ずつ更新されます。音高を読むToolの範囲は音高だけのままで、保存による追加の読み取りはありません。

<a id="apply-an-edit-after-changing-project-sync-grants"></a>
### Project Syncの権限変更後に編集を適用する

その編集の前に、両ホストが同じ提案IDと内容を、失効したノート購読と音高の読み取り専用購読の両方から送ります。どちらも編集処理を呼ぶ前に拒否され、改訂4と確定記録、各Toolの読み取り回数を保持します。曲名への既存の編集権限を使うと同じ提案を適用できます。

保存が確定した後、現在のプロジェクト改訂と曲名の有効な編集権限を使い、適用済みの提案を再送します。両SDKは `SDK.IDEMPOTENCY_CONFLICT` を返します。保存済みの確定記録とOSTFPは保持され、Windowsでの再生でも追加のビュー読み取りはありません。

拒否の後、新しい提案IDで別の曲名を送ります。参照試験は新しく保存されたOSTFPと2件の曲名編集の確定記録を照合します。両方のToolがプロジェクト改訂6を1回ずつ読み、保存操作で読み取りが増えることはありません。

次に各SDKが別プロセスで、もう一方のSDKのWALチェックポイントを開きます。曲名と音高だけの新しい購読はプロジェクト改訂1から始まり、保存済みZIPと直近2件の確定記録はそれぞれの保存改訂を保持します。最初のVST3読み取りの前後で旧接続の改訂6の通知を再送しても、追加の読み取りはありません。

開き直したプロセスは同じ曲名提案をプロジェクト改訂1で2回送ります。最初は失効した権限を使い、次は新しい権限を使います。最初の要求は編集も新しい確定記録も発生せず拒否されます。新しい権限で改訂2に適用し、開き直したときの保存改訂に対して保存します。両Toolは編集で1回ずつ更新され、保存では読み取りません。

別の書き込み側が同じチェックポイントを基に別の曲名を先に保存します。開き直したホストの古いSaveは失敗し、編集中のローカル変更はメモリに、先に確定したOSTFPはストレージに残ります。未保存の編集があるまま通常の再読込をすると拒否されます。明示的に破棄して再読込すると、各Toolが新しい改訂を1回ずつ読み、音高だけのビューは許可範囲を保ちます。

先に確定したOSTFPを再読込した後、新しい曲名編集をそのチェックポイントの保存改訂に対して保存します。試験は元のWAVをバイト単位で比較し、先に確定した保存と再開後の保存の確定記録を照合します。各Toolは編集時に1回読み取り、保存時には現在のビューを保持します。

<a id="recover-a-wal-save-after-rollback-and-retry"></a>
### WALで失敗した保存を再試行する

再開後の最初のSaveでは、確定記録を追加する途中で試験用トリガーが失敗を起こします。編集中の変更は表示されたままになり、保存済みチェックポイントも保たれ、新しい確定記録は作られません。トリガーを外して同じSaveを再試行すると、保存改訂が1つだけ進みます。

別の再生では `--wal-sync-retry-conflict` を使います。確定記録の追加を巻き戻した後、再試行より先に別プロセスが異なるOSTFPを保存します。両SDKは古いSaveを拒否し、別プロセスが保存したOSTFPと確定記録を保持します。ローカルの編集は表示されたままで、追加の読み取りはありません。

この試験では続けて、ローカルの変更を明示的に破棄し、先に保存されたチェックポイントを開き直して曲名を再編集します。新しいSaveはそのチェックポイントの保存改訂を使い、失敗した再試行には引き続き確定記録がありません。

Undoを保存すると、競合中に別プロセスが書いたZIPを全バイト復元します。その保存とUndoの確定記録を、それぞれの操作IDと期待する改訂で個別に照会します。現在のZIPが同じバイト列でも、以前の保存改訂を使った書き込みは競合します。

Redoを保存すると、編集後のZIPを全バイト復元します。競合時の保存、編集、Undo、Redoの確定記録を個別に照合し、同じZIPを保存した以前の編集改訂に基づく書き込みは拒否されることを確認します。

<a id="reopen-the-saved-velocity-edit"></a>
### 保存したベロシティー編集を開き直す

Redo後に別のノート編集側が選択ノートのベロシティーを変更します。両SDKは編集側ビューの新しい値を照合します。音高だけを読むToolには、引き続き同じ音高だけが見えます。試験は両方の保存済みZIPを比較し、紐付けられたWAVをバイト単位で照合し、Redoの保存改訂を使って新しいSaveの確定記録を取得します。

試験はまず同じ提案を音高だけの購読から送り、編集処理が呼び出されないことを確認します。ホストは保存済みのRedoを保持し、新しい通知を出しません。その後、権限を持つ編集側が同じ提案IDと内容を使って編集を適用します。

もう一方のSDKが別プロセスで最後のチェックポイントを開き直し、新しい購読範囲を改訂1で読みます。旧セッションのIDと通知は拒否されます。読み取り側は保存したベロシティー、同じ音高とWAV、Redoとベロシティー変更の確定記録を確認します。

WindowsのVST3再生は、読み取り側が開き直した後に記録したノートと音高だけのビューを使います。2つのインスタンスは改訂1を1回ずつ読み、以前の接続からキューに残っていた改訂10の通知を拒否します。

プローブは最初のノートのスナップショットを、2回の読み取り要求の間、保留します。音高だけを読むToolは初回の要求でビューを受け取って保持します。ノートを読むToolはスナップショットが利用可能になった時点で追加通知なしに1回だけ読みます。

開き直したプロセスは曲名を編集し、ベロシティー編集のチェックポイントに対して保存します。新しいVST3インスタンスはそれぞれ改訂2を1回読みます。試験は新しいZIPを期待した結果と比較し、新しいSaveと以前のベロシティー編集の確定記録を確認します。

同じプロセスがUndoを保存し、ベロシティー編集のチェックポイントを全バイト復元します。両VST3インスタンスは改訂3を1回読み、保存時はビューを維持します。元のベロシティー編集、曲名編集、Undoの確定記録を個別に確認します。

同じプロセスでRedoを保存します。両インスタンスは改訂4を1回読み、保存で追加の読み取りは発生しません。曲名編集時のZIPと全バイト一致すること、Redoの確定記録があること、同じZIPを持つ以前の曲名改訂に基づく書き込みが競合することを確認します。

次に実VST3コンポーネントが、現在のベロシティー75を65に変える提案を返します。両SDKは音高だけの権限では提案を拒否し、ノートの編集権限では1回だけ適用します。両方が保存したOSTFPは全バイト一致し、元のWAVも保たれます。再生中の接続済みコンポーネントも同じ提案を返し、両方のビューは改訂5へ1回ずつ進みます。

<a id="resolve-concurrent-saves-using-the-same-operation-id"></a>
### 同じ操作IDを使う保存の競合を処理する

同じコマンドは準備済みの2つの保存プロセスを同時に開始します。操作ID、基準改訂、候補OSTFPが同じ場合、書き込みは1回で、両プロセスに同じ保存改訂が返ります。次に各実行環境から同じIDで別の有効なOSTFPを送り、`SDK.IDEMPOTENCY_CONFLICT` が返ることと、先に保存されたバイト列と確定記録が維持されることを照合します。

新しいチェックポイントでは、同じ操作IDを付けた異なるOSTFPで2つのプロセスを同時に開始します。成功する保存は1件だけです。保存されたZIPと確定記録は成功した要求に対応し、負けた方のバイト列で確定記録を照会しても拒否されます。

<a id="run-a-third-party-host-adapter"></a>
## 第三者DAWのアダプターで検証する

上記のWindowsビルドを使います。アダプターのオプションの後に、作業用プロジェクトファイル、試験ケースのJSON、出力ディレクトリの3引数を受け取るコマンドを実装します。出力先はケースごとに新しいディレクトリです。渡されたプロジェクトだけを操作します。

```powershell
python examples/sdk/tools-editing/check.py --vst3 artifacts/tools-vst3-profile/probe.exe artifacts/tools-vst3-profile/editing-profile.vst3 --host-adapter PATH_TO_ADAPTER.exe --host-build "DAW name and exact build" --evidence artifacts/daw-tools-evidence.json --artifacts artifacts/daw-tools-artifacts
```

3つの試験用パスより前にアダプターの引数を渡すには、値ごとに `--adapter-arg VALUE` を指定します。ケースのJSONから `operation`、`target`、`noteIds`、`startTick`、`endTick`、`mode`、`native` を読みます。`native` の2つのパスは支給されたローダーとモジュールを指します。DAWへの組み込みを検証するには、DAW自身の経路でそのモジュールを使います。ローダーは比較用です。

| ケース | 操作と期待される結果 |
|---|---|
| `commit` | 提案を確定してDAWで保存し、開き直してからUndoを1回実行します。`committed-and-undone` を返します。 |
| `stale` | 候補を準備した後、`concurrent` にある有効な競合プロジェクトを反映します。古い候補を拒否し、`stale` を返します。 |
| `undo-conflict` | Toolの編集を保存して開き直し、`concurrentUndo` の競合プロジェクトを反映してからUndoを試します。新しいプロジェクトを保ち、`undo-stale` を返します。 |
| `decline` | 渡された選択を使い、要求を記録します。モジュールが提案を辞退したら `declined` を返します。 |
| `unavailable` | 必須のホスト機能を省き、操作が適用可能として提示されないことを確認します。提案インターフェースを呼び出さずに `unavailable` を返します。 |

実際に要求を送った場合は `request.json`、提案を受け取った場合は `proposal.json` に記録します。編集を保存する2ケースでは、実際に保存されたプロジェクトを `saved.ostf` または `saved.ostfp` として出力し、開き直した後に取り出したスコアを `reopened.ostf` に保存します。最後のプロジェクト状態を作業ファイルに書き出します。検証器は楽曲データ、パッケージ内の束縛、対象外のメンバーを照合します。分割でできた2音目は、一意であれば別のIDを使えます。

標準出力に、観測結果とホストのUndo履歴件数を含むJSONオブジェクトを1件出力します。件数は編集を試みる前、試みた後、Undo後の順で、対象プロジェクトのToolによる編集だけを数えます。編集の確定後にUndoが成功した場合は次の形式になります。

```json
{"status":"committed-and-undone","undoDepth":[0,1,0]}
```

すべてのケースに合格したときだけ、検証器はレポートを書き出します。検証器、アダプターの実行ファイル、VST3バイナリーをSHA-256で識別し、ホストのビルド名、入力、観測結果を記録します。独立DAWでの動作を示すには、DAW側の実行記録も保管します。

追加 `--artifacts` で新しいディレクトリを指定すると、両方の入力プロジェクト、要求・提案の原本、保存・再読込したスコア、最終出力を保持する。保持先のパスには試験ケース名が入る。レポートとディレクトリを一緒に保管する。検証に使用するファイルだけを保持し、各ファイルの上限は4 MiB。オフライン検証では展開後のアーカイブにも同じ上限を適用する。Pythonのネイティブ参照実行ではSQLiteの行を直接確認する。

```powershell
python examples/sdk/tools-editing/check.py --verify-evidence artifacts/daw-tools-evidence.json --artifacts artifacts/daw-tools-artifacts
```

オフライン検証ではレポートのハッシュを照合し、2ホストが記録したJSONを値として比較する。保存したプロジェクトと再読込したスコアを期待する編集結果と比較し、最終出力とアダプターが報告したUndo件数も確認する。第三者DAWの検証記録として使う場合は、DAW側の編集トランザクション記録も出力先と一緒に保管する。

実行時と再検証時の両方で、元のスコアと試験ケースの選択範囲から期待する要求を組み立てる。意図的に無効な提案も含め、ケースごとの期待値と提案を照合する。比較では配列順を保持し、JSONの重複キーは拒否する。

<a id="check-a-preview-that-is-cancelled-before-apply"></a>
### 適用前に取り消したプレビューを検証する

追加 `--require-preview` を実行時に指定すると、操作とファイル形式の組ごとにプレビュー専用のケースが加わる。 `mode: "preview"`ではDAWのプレビュー機能で提案を用意し、候補を `preview.ostf` あるいは `preview.ostfp`に出力し、プレビュー中に実際に保存されている作業プロジェクトを `preview-working.ostf` あるいは `preview-working.ostfp`に出力する。プレビューを取り消し、状態として `previewed`を返す。プレビュー前、プレビュー中、取り消し後のTool編集のUndo件数を報告する。3件数は一致する必要がある。最終出力とプレビュー中の保存ファイルは原本とバイト単位で一致し、候補には期待する編集が入っていることを確認する。

```powershell
python examples/sdk/tools-editing/check.py --require-preview --evidence artifacts/preview-evidence.json --artifacts artifacts/preview-artifacts
python examples/sdk/tools-editing/check.py --require-preview --verify-evidence artifacts/preview-evidence.json --artifacts artifacts/preview-artifacts
```

このオプションは上記の外部アダプター実行にも使える。従来のケースだけを実装しているアダプターでは省略する。オフラインでの照合は報告されたUndo件数と出力ファイルで行う。DAWでの試験記録をまとめる場合は、ホストのプレビューと保存処理の記録も保持する。

<a id="check-apply-from-an-observed-preview"></a>
### プレビューを適用した結果を検証する

追加 `--require-preview-apply` を指定すると、操作とファイル形式の組ごとに適用試験を追加する。 `mode: "preview-apply"`では取り消し試験と同じプレビューファイルを出力する。この時点で `previewUndoDepth` を記録し、ホストで適用、保存、再読込、Undoを行う。結果として `committed-and-undone` と、通常どおり3個の `undoDepth` の観測値を返す。プレビュー中は作業プロジェクトとUndo件数を保持する。保存・再読込したスコアにはプレビューした編集が入る。アダプターは2つ目の分割ノートに適用時に一意のIDを付けられる。参照ホストは候補のバイト列をそのまま保存する。

```powershell
python examples/sdk/tools-editing/check.py --require-preview --require-preview-apply --evidence artifacts/preview-apply-evidence.json --artifacts artifacts/preview-apply-artifacts
python examples/sdk/tools-editing/check.py --require-preview --require-preview-apply --verify-evidence artifacts/preview-apply-evidence.json --artifacts artifacts/preview-apply-artifacts
```

SDK配布CIでは、この移植可能なEditing Profile試験をLinuxとmacOSで実行する。各環境でレポートと出力をアップロードする。別のLinuxジョブが、チェックアウトした検証ツールで両方を照合し、ホストを起動せず再検証する。

<a id="run-an-external-adapter-over-standard-io"></a>
### 標準入出力で外部アダプターを実行する

Omit `--vst3` を省略すると、外部アダプターは標準入出力で試験用Toolを使う。ケースJSONの `stdioTool`に、試験用JavaScript Toolの入口パスが入る。Node.jsで起動し、 `describe` で能力を確認する。提案を求めるときは試験モードを引数に指定し、共通要求の原本を標準入力へ渡す。応答が空なら提案の辞退として扱う。候補、保存済みプロジェクト、Undoの観測は他のアダプター試験と同じ。標準入出力の試験には不正な提案、競合する提案、変更がない提案も含む。

```bash
python3 examples/sdk/tools-editing/check.py --host-adapter "$(command -v python3)" \
  --adapter-arg examples/sdk/tools-editing/host.py --host-build "Python SDK reference adapter (fixture)" \
  --require-preview --require-preview-apply --evidence artifacts/stdio-adapter.json --artifacts artifacts/stdio-adapter
python3 examples/sdk/tools-editing/check.py --require-preview --require-preview-apply \
  --verify-evidence artifacts/stdio-adapter.json --artifacts artifacts/stdio-adapter
```

用途 `--require-undo-conflict` を標準入出力の実行・オフライン検証コマンドに指定すると、古いUndoの試験を追加する。競合するプロジェクトは `concurrentUndo` にある。Tool編集を保存・再読込してから、このファイルを保存する。元のTool編集に対するUndoを試み、最終プロジェクトを出力する。検証では `undo-stale`、新しいプロジェクト、Tool編集のUndoエントリが1件残ることを確認する。VST3の試験にはこのケースが含まれている。Linux、Windows、macOSのCIでは標準入出力でも有効にする。

渡す `--adapter-arg=--sqlite` をPython参照アダプターに渡すと、作業中のプロジェクトをSQLiteに保存する。アダプターはプレビューの状態をデータベースから読み、書き込み、保存、再オープン、Undoでデータベースを開き直す。ApplyとUndoは書き換え前に保存済みの改訂を比較する。最後に参照試験で照合できるように、保存済みの状態を作業ファイルへ出力する。Linux、Windows、macOSのCIで標準入出力の検証にこの構成を使う。

用途 `--require-sqlite-checkpoint` を使う場合に `--artifacts` を指定すると、閉じた `host.sqlite` ファイルを保持する。オフライン再検証でも同じオプションを指定する。保存された改訂とプロジェクトのバイト列を照合し、別プロジェクトの行が維持されていることを確認する。3環境ともアップロード前に再検証し、別のLinuxジョブで全環境のダウンロードを照合する。

新しい検証記録の作成時や再検証時に --source-commit で完全なGitコミットSHAを指定できます。再検証ではコミットと検証スクリプトのハッシュ、標準入出力ではJavaScriptの参考Toolのハッシュも照合します。コミット記録がない従来の証跡は、このオプションを省略して照合できます。

スクリプトで起動するホストには、--host-adapter でインタープリターを、--adapter-script で起動ファイルを指定します。スクリプトはインタープリターの最初の引数になり、アダプター用の引数が後に続きます。証跡には両方のファイルのハッシュが入ります。再検証でスクリプトを照合するときも --adapter-script を指定します。スクリプトのハッシュがない従来の証跡を照合するときは、このオプションを省略します。

標準入出力の実行と再検証に --require-capability-refusal を付けると、2種類の非対応Toolを試せます。一方は共通リビジョンがなく、もう一方は要求した操作を異なる対象に対して宣言します。単体CoreとOSTFPの両方で、編集要求を送る前に止まり、元のプロジェクトのバイト列とUndo件数を保持できるかを照合します。

標準入出力の検証に --stdio-tool python を追加すると、Python製Toolで同じケースを実行できます。この参照試験では、stdioToolCommand に検証側がローカルのインタープリターとスクリプトを指定します。ホストは describe またはケース名を末尾に付け、同じ契約で要求と編集案をやり取りします。JavaScriptの既存ケースは引き続き stdioTool を使います。オフライン検証ではToolがPython版かどうかとハッシュを照合できます。

ローカルのToolスクリプトを参照ホストで試すには、インタープリターとスクリプトを指定します。Toolは最初のスクリプト引数として describe またはシナリオ名を受け取ります。参照試験の操作に対応し、指定された編集案を標準出力に返す必要があります。証跡にはスクリプトとインタープリターのハッシュが入ります。再検証では、ホストもToolも起動せずにスクリプトを照合できます。

```sh
python examples/sdk/tools-editing/check.py --tool-interpreter INTERPRETER --tool-script TOOL --source-commit SOURCE_COMMIT --evidence artifacts/external-tool.json --artifacts artifacts/external-tool
python examples/sdk/tools-editing/check.py --tool-script TOOL --source-commit SOURCE_COMMIT --verify-evidence artifacts/external-tool.json --artifacts artifacts/external-tool
```

標準入出力の検証を比較するには、各実行の report.json と exports ディレクトリをそれぞれ同じフォルダーに置きます。比較コマンドは各記録を検証し、ホストやToolを起動せずに要求、提案、スコアの内容、Undoの結果を比較します。JSONオブジェクトのキー順と、分割時に新しく割り当てるノートIDの文字列には差があっても構いません。両方の記録は同じテストケースを対象にします。

```sh
python examples/sdk/tools-editing/compare_stdio_evidence.py FIRST_CAPTURE SECOND_CAPTURE
```

--require-descriptor-rejection を指定すると、両ホストが不正な記述子を編集要求の送信前に拒否することを検証できます。試験用Toolはリビジョン配列の位置に文字列を返します。成功時は SDK.INVALID_STRUCTURE を返し、プロジェクトのバイト列とUndo件数が維持され、要求・提案・プレビュー・保存ファイルが生成されません。

--require-description-evidence と --artifacts を指定すると、各ホストが受け取ったdescribe応答をそのまま description.json に保存できます。再検証ではハッシュを照合し、記録されたリビジョン・操作対象・必須のホスト機能から編集できる条件だったかを判定します。拒否したケースも、構造が不正な記述子を含めて応答を保持します。

事前照合の実行例は、ホストとToolの既存の能力JSONを読みます。双方がリビジョン2に対応していても、指定した操作をEditing Profileのリビジョン1で評価します。記録済みのdescribe応答を --runtime-description で渡すと、事前と実行時の判定を比較できます。コマンドが開くのは指定したJSONだけです。事前判定は目安で、編集の提案を要求できるかは接続時の合意で決まります。

```sh
python examples/sdk/tools-editing/preflight_editing_profile.py examples/sdk/tools-editing/preflight-host.json examples/sdk/tools-editing/preflight-tool.json --operation edit-note-velocity --target note-selection --host-feature edit-transaction
```

--require-advertised-recheck を指定すると、共通リビジョンがないケースで、編集可能と表示された事前の宣言と接続後のdescribe応答を保存できます。試験では事前の宣言はリビジョン1のベロシティ編集に対応しますが、実行時のToolはリビジョン2だけを提供します。両ホストが編集要求を送らず、ファイルとUndoを保持することを照合します。記録には advertised-description.json と description.json が入ります。

--runtime-description と --check-runtime-subset を組み合わせると、実行時能力を事前の宣言の範囲内に絞る案を試せます。追加したリビジョン、追加した操作と対象の組、取り除いたホスト要件を報告し、重複する組は拒否します。requestEligible が真になるのは、絞り込み条件を満たし、選択した操作について実行時の合意も得られた場合です。リビジョン1を取り下げること自体は絞り込みとして有効ですが、Editing Profileの要求は送れません。

--require-advertised-expansion を指定すると、この草案のルールを両参照ホストで試せます。実行時のToolは宣言済みのベロシティ編集に加えて、未宣言のスケール編集も提供します。ホストは提案を要求する前に capability-mismatch を返し、プロジェクトとUndoを保持します。対照試験ではリビジョンを絞りつつリビジョン1を維持し、ベロシティ編集を適用・Undoできることを確認します。

参考ホストは、事前の能力ファイルを最大65,537バイトまで読み取る。必須項目の欠落、64 KiBを超える宣言、操作と対象の組の重複をToolの起動前に拒否する。TypeScript SDKのビルド後に test_advertised_host_gate.py を実行すると、両方のホストと両方のプロジェクト形式を検証できる。試験用のToolは能力照会を含むすべての呼び出しを記録する。

正常な事前宣言でも、リビジョン1で選択中の操作と対象が一致し、必要なホスト機能が利用できることが条件となる。対応しない場合は prelaunch-unavailable を返し、Toolを起動せずに宣言の元のバイト列を保持する。提案を要求する前に実行時の能力も照合する。

同じ試験では、事前照合を通過した後の3種類の応答を確認する。必須ホスト機能の取り下げと未宣言リビジョンの追加では capability-mismatch を返す。ホストが満たせない条件を追加した場合は unavailable を返す。3種類とも両ホストが2つの能力宣言を保持し、describe だけを送る。

<a id="plan-search-roots-for-the-discovery-draft"></a>
### 発見仕様案の検索先を組み立てる

[OSTF Toolsの発見・インストール仕様案](../../../docs/OSTF_TOOLS_DISCOVERY_INSTALLATION_DRAFT.ja.md)

オフラインの参考例は、ホストが解決したパスからユーザー標準、登録した追加先、システム共通の順に検索先を示す。ファイルシステムへアクセスせず、パス名を比較する。実際のフォルダの探索や、シンボリックリンクなどが指す同一フォルダの重複排除はスキャン時に行う。

```sh
python examples/sdk/tools-editing/plan_discovery_roots.py linux --home /home/demo --additional /work/tools
```

Windowsではホストが解決したLocalAppDataとProgramDataを指定する。macOSではユーザーのホームディレクトリを指定する。test_plan_discovery_roots.py は3つのOSを模した入力を使う。

<a id="scan-temporary-roots-for-draft-tool-descriptors"></a>
### 一時フォルダからToolの記述子を探す

このスキーマは、対象環境を指定して検索するときの ostf-tool.json の構造を示します。ホストは、元のJSONバイト、フォルダ名とTool ID・版の一致、操作と起動先のキーの重複、選択した実行ファイルの配置も確認します。例にはWindowsとLinuxのパッケージ内相対パスを載せています。 [起動前記述子の草案スキーマ](../../../../../../examples/sdk/tools-editing/ostf-tool.schema.json) · [記述子の記入例](../../../../../../examples/sdk/tools-editing/ostf-tool.example.json)

python examples/sdk/tools-editing/scan_discovery_layout.py ROOT に検索先の絶対パスを優先順で渡す。参考例は toolId/version/ostf-tool.json を列挙し、Manifestの版、Tool ID、配布版を確認する。読めない検索先や不正な記述子を報告して走査を続ける。結果はレビュー用の一覧であり、能力の照合、版の選択、起動は別の工程で行う。

python examples/sdk/tools-editing/test_scan_discovery_layout.py -v で一時フォルダを使った探索を検証できる。シンボリックリンクの試験にはOSがリンクの作成を許可していることが必要。

--platform windows --arch x86_64 を追加すると、能力宣言と framed-json-stdio-v1 の起動候補を確認できる。対応する候補がない記述子も、起動候補を null として一覧に残る。候補のパスはパッケージ内の通常ファイルを指す必要がある。記述子とファイルの属性だけを読み、実行ファイル自体は開かない。

<a id="resolve-a-saved-tool-reference"></a>
### 保存済みTool参照を解決する

保存済み参照のスキーマには、Tool IDとインスタンスID、Editing Profileの改訂、必要な操作、任意の設定が含まれます。版は完全一致で指定するか、下限を含み上限を含まない範囲で指定します。ホストは範囲の順序と、インストール済みの配布物が条件を満たすかを確認します。選択したローカルパスと起動許可はホストのローカル設定に保存します。 [保存済み参照の草案スキーマ](../../../../../../examples/sdk/tools-editing/ostf-tool-reference.schema.json) · [保存済み参照の記入例](../../../../../../examples/sdk/tools-editing/ostf-tool-reference.example.json)

草案の参考例は、保存したTool ID、版の条件、設定スキーマ、必要な操作を一覧と照合する。互換候補がある最上位の検索先を優先し、その検索先の最大の互換版を選ぶ。選んだ版と同順位の候補の同一性を確認できない場合は競合を返す。配布物が見つからない場合も参照と設定のファイルはそのまま保持される。

```sh
python examples/sdk/tools-editing/select_discovered_tool.py REFERENCE_JSON examples/sdk/tools-editing/preflight-host.json ROOT --platform windows --arch x86_64 --host-feature edit-transaction
```

edit-transaction を追加するだけでインストール済み配布物が適合する場合、選択処理は host-feature-unavailable を返し、起動候補を返しません。配布物がない場合や版が非互換の場合は unavailable を返します。Pythonの初期化チェックも、必要なホスト機能なしで候補を渡された場合はフレームの送信を止めます。

最も優先される互換版が複数の検索先にある場合、完全な版文字列と、上限付きで計算した配布物の指紋が一致すれば、優先する検索先を自動選択します。配布物の内容が違う場合、同じ優先度でビルド文字列が異なる場合、または内容を検証できない場合は競合として扱います。選択後にはローカルの起動許可を照合します。

<a id="check-a-local-approval-before-starting-the-tool"></a>
### Toolを起動する前にローカル許可を照合する

python examples/sdk/tools-editing/test_discovered_tool_approval.py -v を実行する。試作では選択したTool ID、配布版、起動候補、配布物内相対パスとSHA-256の上限付き目録をローカル許可に結び付ける。記述子が変わった場合は再スキャンし、実行ファイル、同梱ライブラリ、既定設定のバイト列が変わった場合は再許可を求める。両参考ホストの試験では、それぞれのTool起動前に照合する。

プロジェクト参照は持ち運べる形式とし、許可はホストが別に供給する。発行元の認証と、起動中に配布物が変更される場合のOS側の対策は草案の判断事項。

両参考ホストは、起動前に同じ照合処理で保存済みの版条件と許可済み配布物の内容を再確認します。Pythonホストは照合処理を直接呼び出し、JavaScriptホストは試験用Toolに使うローカルのPythonで呼び出します。記述子の変更時には再スキャン、実行ファイルの変更時には再許可が必要で、保存済みの版条件に合わない場合は起動を拒否することを試験で確認します。

参考実装の起動診断を使って、ホストの案内を決めます。host-feature-unavailable は編集確定機能がないこと、reference-incompatible は候補が保存済み参照に適合しないことを示します。rescan-required は記述子の変更、approval-required はローカル許可が必要な状態、package-unavailable は現在の配布物を検証できない状態です。ローカル許可は検査した配布物の内容を記録します。配布元の本人性の確認と、検査から起動までの間の差し替えをOSで防ぐ方式は、個別に検討します。

外部コマンドを参考ホストと比較するには、python examples/sdk/tools-editing/check_draft_startup_adapter.py に --host-adapter、--host-build、--evidence を指定します。アダプターの最後の3引数は作業中のプロジェクト、試験ケースのJSON、出力フォルダです。試験ケースには選択済みTool、保存済み参照、ローカル許可が入ります。各拒否は connection-failed と起動診断、undoDepth を返します。単体CoreとOSTFPで5種類の拒否を照合し、全ケースが通ったら報告書を出力します。参考アダプターでの実行では、試験用実装を明記し、検証手順を確認します。実際のDAW内部の動作を示すには、そのDAW自身の記録を使います。

同じアダプター試験で、各ファイル形式について成功する preview-apply ケースも実行します。Toolは保存済みのベロシティ設定を使って編集を提案します。committed-and-undone とプレビュー時のUndo件数を返し、要求、提案、プレビュー、プレビュー中の未変更プロジェクト、保存済みプロジェクト、再読込したスコアを出力フォルダに書き出します。検査器は各結果を検証し、Undoでプロジェクトが元のバイト列に戻ったことを確認します。

2言語の比較を再現するには、--host-adapter にPython実行ファイルを、--adapter-script に examples/sdk/tools-editing/host-framed-adapter.py を指定します。PythonアダプターはPythonのフレーム接続と既存のPython Editing Profileホストを使います。検証ツールはその結果をJavaScript参考ホストと比較します。

1件の提案を受け取る参考アダプターは `shutdown` を、 `result.shutdownAcknowledgement: true` と初期化時に宣言したツールへ送信します。ツールは同じ要求IDと `status: "ok"`を返します。終了応答の宣言を省略した場合、または `false` の場合、従来のツールと同様に入力のEOFを使います。アダプターはツールの入力を閉じ、プレビューや適用に渡す前に正常終了を確認します。終了応答がない場合や拒否された場合、応答IDが不一致の場合、提案が途中で途切れた場合、異常終了した場合の状態は `connection-failed`。終了応答と子プロセスの終了には合わせて2秒の期限があります。失敗時はプロジェクトのバイト列、既存のSQLite保存状態、Undoの深さを保持します。

`--require-shutdown` を追加すると、CoreとOSTFPでツール側の終了要求と応答を記録して検証できます。要求IDが一致する正常応答では、プレビュー・適用・再読込・Undoを確認します。応答IDが違う場合や拒否された場合は、プロジェクトの元のバイト列、Undo履歴が空であること、プレビューや保存された編集が存在しないことを確認します。SQLiteの検証が有効な場合は、元のチェックポイントと別のプロジェクトも照合します。記録にはツールが受け取った要求と用意した応答が含まれます。DAWが編集を適用した時点は、DAW自身のトランザクションログで確認します。

オフライン検証で採取OSを照合する場合は `--require-capture-platform Windows`, `--require-capture-platform Linux` あるいは `--require-capture-platform Darwin`で指定します。照合は採取時と別のOSでも実行できます。採取OSを記録する前の報告書も、このオプションを省略すれば再照合できます。

--evidence と一緒に --artifacts に新しいフォルダを指定すると、入力プロジェクト、ホストの観測値、Toolの起動マーカー、各ケースの出力を保存します。ホストやToolを起動せずに検証するには、同じフォルダを --artifacts に、報告書を --verify-evidence に指定します。検証ツールは起動診断、要求・提案、プレビューと保存済みプロジェクト、再読込したスコア、Undo後の原本一致を再確認します。Undo件数にはホストの観測値を使います。

ホスト内のSQLiteでプロジェクトを管理するPython参考アダプターを試すには、--adapter-arg=--sqlite と --require-sqlite-checkpoint を指定します。試験では、Undo後の書き出しファイルがデータベースと一致し、同じデータベース内の別プロジェクトが保持されることを確認します。--verify-evidence に --require-sqlite-checkpoint を併用すると、オフラインでも同じ確認を必須にできます。

--require-conflicts を追加すると、確定前とUndo前に別の保存が入るケースを検証します。試験ケースのJSONは concurrent または concurrentUndo で別の保存のプロジェクトを指定します。確定時に競合した場合は stale、Undo時に競合した場合は undo-stale を返します。最終書き出しは別の保存と一致し、Undoに失敗した場合は既存のUndo項目を保持します。オフライン検証でも保存しておいた競合入力と最終書き出しを照合します。

--require-conflicts と --require-restart を指定すると、各競合の後に新しいホストプロセスを起動します。新しいプロセスは同じ保存済みTool参照とローカル許可を使います。--require-sqlite-checkpoint を指定すると、アダプターは reopenSqlite で指定された既存のデータベースを開き直し、新しいプロジェクトの書き出しと一致することを確認します。検証ツールは再起動前後のデータベースを比較し、新しい確定とUndoで改訂番号が進み、新しいプロジェクトのバイト列が保持されることを確認します。

<a id="verify-a-daw-integration-against-a-recorded-source-revision"></a>
### 記録したソースの版でDAW連携を検証する

DAWのスキャン、Toolとの接続、プロジェクトの編集処理は段階を分けます。スキャンは記述子の一覧と診断を返します。利用者が互換性のある配布物を選び、ホストがローカル許可を確認してから接続します。確定時はDAW自身の改訂番号、保存、Undoを使います。

```mermaid
flowchart LR
    A[ostf-tool.json] --> B[toolId / version]
    B --> C[local approval]
    C --> D[initialize]
    D --> E[Editing Profile proposal]
    E --> F[Preview]
    F --> G[Apply / Save / Reopen]
    G --> H[Undo]
```

新しく連携を実装する場合は、次の3段階で同じ試験を実行します。

1. DAWのスキャナーを使い、順序付きの検索先、発見時の診断、選択したTool IDと版を記録します。候補がない場合と候補が競合する場合を確認し、許可後に明示選択で再試行します。
2. 実行時に合意した能力と、実際に送受信した要求と提案を記録します。プロジェクトのTool参照と設定は再読込しても持ち運べる形で保持します。選択したパスと起動許可はホストのローカル設定に置きます。
3. DAW自身のプロジェクトモデルでプレビュー、確定、再読込、Undoを試します。別の保存が入った場合は、古い確定やUndoを試しても新しいプロジェクトを保持します。書き出し結果と共にホストの改訂とトランザクションの記録を保存します。

<a id="reproduce-the-reference-reports"></a>
### 参考実装の報告書を再現する

TypeScript SDKをビルドしてから、リポジトリのルートで実行します。実行するたびに新しい報告書のフォルダを作り、Python参考アダプターとJavaScript参考ホストを比較します。

```powershell
$repoCommit = (git rev-parse HEAD).Trim()
$python = (Get-Command python).Source
$run = Join-Path 'artifacts' ('ostf-tools-handoff-' + [guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $run | Out-Null
$report = Join-Path $run 'report.json'
$exports = Join-Path $run 'exports'
$harness = 'examples/sdk/tools-editing/check_draft_startup_adapter.py'
$checks = @('--require-sqlite-checkpoint', '--require-conflicts', '--require-restart',
  '--require-discovery', '--require-discovery-refusals', '--require-explicit-choice',
  '--require-renewed-approval', '--require-identical-copies', '--require-initialize-trace')
& $python $harness --host-adapter $python --adapter-script examples/sdk/tools-editing/host-framed-adapter.py `
  --host-build 'Python SQLite reference adapter (fixture)' --adapter-arg=--sqlite `
  --source-commit $repoCommit --evidence $report --artifacts $exports @checks
if ($LASTEXITCODE) { throw 'Reference adapter run failed' }
& $python $harness --source-commit $repoCommit --verify-evidence $report --artifacts $exports `
  --verify-adapter-executable $python --adapter-script examples/sdk/tools-editing/host-framed-adapter.py @checks
if ($LASTEXITCODE) { throw 'Reference evidence verification failed' }
```

別のPCで再検証する場合は、記録したコミットを変更のない状態でチェックアウトします。第三者DAWの報告書を作る場合は、そのDAWのアダプターコマンドと実際のビルド名を指定します。SQLiteの任意チェックは、アダプターが参考チェックポイントのスキーマを使う場合に指定します。アダプターのハッシュ、DAWのビルド情報、ホストのログを report.json と exports と一緒に保存します。

使用するもの `--require-initialize-trace`を指定すると、主な編集ケースの初期化要求と応答を試験用Toolが保存する。再検証では要求ID、ホストの提示能力、Toolの識別情報、合意した操作、設定スキーマ、記録のハッシュを照合する。従来の報告は、この条件を指定せずに再検証できる。

渡す `--verify-adapter-executable` あるいは `--adapter-script` をオフライン検証に渡すと、対応するローカルファイルのSHA-256を報告と照合します。検証時はファイルを読み取るだけです。実行時の試験では、前後でアダプターの実行ファイルとスクリプトをバイト単位でハッシュ化します。別のプラットフォームでこの照合を行うには、元のファイルのコピーが必要です。フラグを省略すると、ローカルのアダプターを照合せずに保存済みの試験結果を検証できます。

両方の参照ホストで隔離インストールを使うには、 `OSTF_TEST_INSTALLED_NPM` にインストール済みnpmパッケージのディレクトリを、 `OSTF_TEST_INSTALLED_PYTHON` にwheelのインストール先を指定します。記録と再検証で同じ環境変数を使います。指定されたインストール先が見つからない場合、参照ホストは失敗します。

報告には各参照SDKの読み込みモードを記録する。インストール済みSDKの場合はパッケージ名、版、ファイル一覧と内容のSHA-256も記録する。npmの指紋の対象は `package.json` そして、 `dist/`. Pythonの指紋の対象は `ostf_sdk/` のうちバイトコードキャッシュを除いたファイルとする。 `--verify-reference-packages` を収録時と同じ環境で指定すると、オフライン検証で照合できる。この指定を省けば以前の報告も再照合できる。

報告書の作成と再検証の両方で --source-commit にチェックアウトの完全なコミットIDを指定します。報告書は検証ツール、フレーム接続の参考ホスト、起動時の照合処理、試験用Toolのハッシュを記録します。これらのソースの改行はCRLFからLFにそろえてハッシュを計算します。CIではチェックアウトのコミットを使い、報告書と保存ファイルをEditing Profileの成果物に含めます。

--require-discovery を追加すると、選択済み候補の代わりに、順序付きの検索先と保存済みTool参照をアダプターに渡します。選択したTool ID、版、検索先の順位、候補数を discoverySelection に記録します。検証ツールは、最初に適合した検索先で最大の互換版が選ばれ、その後に起動・編集・保存・再読込・Undoが行われることを確認します。

--require-discovery-refusals を追加すると、Toolが見つからない場合と、同じ優先度の互換ビルドが2つある場合を試験します。アダプター自身が検索し、診断は unavailable または conflict を返します。保存済みのインスタンスID、結果、候補数を discoveryResolution に記録します。検証ツールは保存済み参照とプロジェクトが保持され、Toolの起動、出力、Undoの追加がないことを確認します。

--require-discovery-refusals と --require-explicit-choice を指定すると、競合時にホストで確認済み配布物を選ぶ経路を検証できます。ローカルの preferredDescriptor は現在適合する候補を指定します。ホストは起動前にローカル許可を照合します。指定した候補が非互換または見つからない場合は selection-unavailable を返します。プロジェクトは元の保存済みTool参照を保持します。

--require-explicit-choice と --require-renewed-approval を指定し、許可後に選択済みの実行ファイルを変更するケースを検証します。元の許可では approval-required を返し、起動を見送ってプロジェクトを保持します。次の試行では変更後の配布物に対する許可を使い、同じ保存済み参照で編集とUndoを完了できることを確認します。

第三者DAWで検証する場合は、DAW自身の記述子スキャン・起動許可・プロセス起動を行い、実行時に能力を合意できるか確認します。その上でDAW自身のプレビュー・保存・再読込・Undoを使い、DAWのビルド情報とトランザクション記録を報告書と一緒に残します。コマンド試験では報告された選択と書き出し結果を照合します。OS用インストーラーと配布元の本人性は、それぞれ別の検証が必要です。

--daw-executable と --daw-log を一緒に指定すると、DAWの実行ファイルと操作ログが起動検証報告に結び付きます。DAW本体の実行ファイルを指定し、アダプターが検証終了までに書き出すログを指定します。検証器は実行前後で実行ファイルを照合し、新規作成または更新された空でないログを確認します。オフラインで再照合する場合は、保存したファイルに対して同じ二つのオプションを指定します。ハッシュは指定したファイルを特定します。DAWの操作は、操作ログと書き出した結果を照合して確認します。

--require-identical-copies を追加すると、2か所の同一配布物と、優先順位の低い方だけを変更した場合を比較できます。同一なら優先する検索先を選び、編集を完了します。内容が異なる場合は conflict を返し、プロジェクト、保存済み参照、Undoを保持します。

<a id="stage-and-publish-a-tool-in-a-discovery-root"></a>
### 検索先でToolを準備して公開する

python examples/sdk/tools-editing/test_publish_staged_tool.py -v を実行します。参考インストーラーは準備ディレクトリでパッケージを検証し、確認済みの内容を照合してから同じToolフォルダ内の版ディレクトリへ移します。スキャンは準備中のパッケージを除外します。対応するインストーラーは配置用ロックを共有します。テストでは、内容の変更、同じ版の既存配置、ロック、別ルートの準備ディレクトリを扱います。実機インストーラーとの統合と停電時の耐久性は未検証です。

インストールが中断したら、 `inspect_publication` に元のルート、Tool ID、版、準備先のパス、対象環境、確認済みパッケージの識別情報を渡します。 `ready-to-publish` は一致する準備ディレクトリを示し、 `published` は一致する配置済みのコピーを示します。 `conflict` は両方のパスが存在するか、残ったパッケージの内容が変わったことを示します。 `missing` は両方のパスが存在しない状態です。 `publication-busy` は処理中のロックまたは旧方式のマーカーがある状態です。確認はパッケージを移動せず、ファイルシステムや検証のエラーを呼び出し元へ返します。

対応するインストーラーは同じ場所にロック用ファイルを保持し、処理中はOSのファイルロックを取得します。プロセス終了後は、ロック用ファイルを削除せずに準備中または配置済みのパッケージを照合できます。別プロセスを版ディレクトリへの移動直前と直後に終了させて内容を照合し、ロック中に別プロセスの取得を拒むことも検証します。書き込み先を共有する前に、関係するインストーラーをすべて更新してください。対象Toolに旧方式のマーカーが残っている場合は処理を保留します。切り替え前に旧方式のインストーラーを停止してください。

同じ試験で、確認済みのインストール版を検出対象から外す処理も検証します。インストーラーは公開時と同じロックを取得し、内容を再確認してから同じToolフォルダ内の検出対象外ディレクトリへ移動します。検出時はその版が表示されず、後で整理するためのファイルは残ります。完全一致の参照は利用不可になり、互換範囲なら残っている版を選べます。移動に失敗した場合は元の場所から引き続き検出され、参照を保持したまま再試行できます。

保持したパッケージの内容が確認済みのバイトと一致する場合、参考インストーラーで元の検索ルートへ復元できます。公開時と同じロックを使い、同じ版の配置が空いていることを確認します。保存済みの固定版参照が再び解決され、元のローカル承認も復元したパッケージに一致します。内容の変更、ロックの使用中、同じ版の既存配置、別ルートからの復元は拒否されます。標準入出力の試験では、復元したToolで単体CoreとOSTFPを編集し、Undoします。

<a id="initialize-a-tool-over-draft-framed-stdio"></a>
### フレーム付き標準入出力でToolを初期化する

2つの参考ホストの試験を実行する前にTypeScript SDKをビルドする。

python examples/sdk/tools-editing/test_draft_stdio.py -v を実行する。試験ホストは保存参照を解決したあと、一時パッケージの独立したPython Toolを明示的に起動する。初期化の応答ID、接続版、選択したToolの識別情報、実行時の能力、設定スキーマを照合する。試験用Toolはヘッダーと本体を複数回に分けて送り、不正フレームと応答期限も検証する。

初期化後、ホストはSDKの要求バイト列と保存設定をベロシティの提案要求に埋め込む。既存のEditing Profileホストで、単体CoreとOSTFPのプレビュー取消、適用、再読込、Undoを確認する。提案辞退や誤った応答IDでは、プロジェクトとUndo履歴が保持される。

試験では、まず配布物を一時フォルダにコピーし、検索で候補が返らないことを確認します。配布物を検査して公開し、保存済み参照から選んだ配布物の内容が同じローカル許可に一致することを確認します。両ホストは公開先のフォルダから実行ファイルを起動します。

試験は同じToolと保存参照をPythonとJavaScriptの参考ホストに渡す。それぞれが独立したフレーム処理で試験用プロセスを起動する。両形式でSDK要求と提案のバイト列、編集後のスコアと保持されるパッケージ内ファイル、プロジェクトとUndoの結果を照合する。

再インストールの試験では、元の一時インストールを外し、保存済み参照が未解決になることを確認します。同じ配布物を別の検索先に入れ直し、保存済み設定と元のローカル許可を使って編集を再開します。両ホストで単体CoreとOSTFPの確定・再読込・Undoを照合します。

JavaScript参考ホストは、選択済み候補として渡されたToolでも、起動前に edit-transaction を再確認します。試験では、編集を確定できるホストから候補を渡し、その機能がない受け取り側で、起動やスコア・Undoの変更が発生しないことを確認します。

<a id="preserve-an-unresolved-tool-reference-during-a-project-save"></a>
### プロジェクトを保存しても未解決のTool参照を保持する

TypeScript SDKをビルドしたあと、python examples/sdk/tools-editing/test_saved_reference_persistence.py -v を実行する。単体CoreとOSTFPのタイトル編集を保存し、試験用の参照ファイルとともに別フォルダで再読込する。Toolが未導入または非互換でも、両SDKの編集で設定や未知の項目を含む参照のバイト列が保持される。

試験用OSTFPでは任意の不透明なメタデータ文書にも参照を保持できる。両方の刊行版リーダーは文書原本を返す。両方の候補版タイトルライターはそのパッケージの保存を拒否し、原本のバイト列を保持する。パッケージ文書の役割と書き込み契約は草案の採択時に決める。

<a id="check-a-standalone-score-and-its-companion"></a>
### 単体Scoreと参照の付随文書を照合する

どちらの付随文書案も同じ instances 配列を使います。単体Coreの付随文書はスコアそのもののSHA-256で結び付けます。OSTFPの付随文書は、格納先のManifestのプロジェクトIDで結び付け、独自のダイジェストを持つ任意のmetadata宣言を通して読み込みます。ホストは設定を使う前にインスタンスIDの一意性と結び付けを検査します。例は配布済みデモ A path into the chorus に対応します。OSTFPの例は参考試験のパッケージに入れるJSONメンバーです。 [付随文書の草案スキーマ](../../../../../../examples/sdk/tools-editing/ostf-tool-companion.schema.json) · [単体Coreの記入例](../../../../../../examples/sdk/tools-editing/ostf-tool-companion-standalone.example.json) · [OSTFPサンプル](../../../../../../examples/sdk/tools-editing/ostf-tool-companion-ostfp.example.json)

付随文書の検査では、形式に対応する結び付けのフィールドを1つ受け付けます。保存済み参照の版範囲の順序、必要な操作、設定を指定した場合の値は、候補選択と同じ処理で検査します。無効なインスタンスは配列内の位置を報告します。有効な未知のフィールドと設定値はそのまま保持します。

python examples/sdk/tools-editing/check_reference_binding.py SCORE REFERENCE に対象パスを明示する。試験用の付随文書は scoreSha256 で参照を単体Scoreの正確なバイト列に結び付ける。2ファイルの組を移動・改名しても一致し、Scoreを差し替え・編集すると score-mismatch を返して設定の適用を保留する。

単体Coreのライターでは、新しいScoreと更新したハッシュを一緒に確定するか、保存が中断された場合に復旧してから設定を紐付ける必要がある。OSTFPでは、内容のハッシュを持つ既知の任意Manifest文書とし、無関係なScore編集で参照のバイト列が変わらない案とする。現在の不透明メタデータの試験が、この案で扱う書き込み制約を示している。ファイル名と文書の役割は草案の判断事項。

読み取り専用の復旧診断には --previous OLD_SCORE OLD_REFERENCE と --intended NEW_SCORE NEW_REFERENCE を追加する。保存しておいた2組はいずれもハッシュ照合を通る必要がある。片方だけが新しく、もう片方が保存前のままなら、差し替えが必要なファイルを表示する。想定外のバイト列は競合として扱う。実際に復旧を適用するライターでは、両方の現在ファイルをロックして再確認する必要がある。

python examples/sdk/tools-editing/test_draft_reference_checkpoint.py -v で、ホスト内のSQLiteに保存する方式を試せる。ホストはScoreと参照文書を一つのチェックポイント改訂に格納する。再接続、操作IDによる保存の再送、競合する保存、古い改訂からのUndo、現在の改訂からのUndoによる原本の復元を検証する。このチェックポイントから持ち運び用の2ファイルを書き出す方法は草案の別の判断事項。

python examples/sdk/tools-editing/test_draft_reference_export.py -v で、ホストが管理する新規フォルダへの書き出しを検証できる。試作ライターは書き出す改訂と両方のハッシュを保持し、再試行で不足ファイルを補い、両方の確認後に完了印を作る。試作リーダーは完了印と両ファイルを照合してから組を返す。どちらかのファイルの書き出し後の中断、完了フォルダのコピー、内容の競合、チェックポイントの変更を試験する。停電時の耐久性と既存の出力先への書き出しは別の設計と検証が必要。

<a id="bind-the-ostfp-companion-to-the-package"></a>
### OSTFPの付随文書をパッケージに結び付ける

python examples/sdk/tools-editing/test_ostfp_reference_binding.py -v を実行する。既存の刊行版リーダーが、試験用メンバーを宣言済みハッシュと照合する。草案リーダーは参照文書の projectId をManifestと照合する。無関係なScore編集で同じ参照を保持でき、別IDのパッケージへコピーされた文書は未解決のままになる。

この対応付けを確認するため、元のScoreと曲名変更後のScoreからそれぞれ試験パッケージを組み立てる。新しいプロジェクトIDで意図的に複製する場合は、設定を引き継ぐかを明示的に決める。

互換性試験では、metadata配下の試験用 OSTF-Tool-References familyと新しい toolReferences roleを比較する。両方の刊行版リーダーはmetadataを開き、不透明な文書としてバイト列を保持する。新しいroleは拒否する。requiredを指定すると、現行リーダーでは未解決の必須文書として扱う。

草案では、任意のmetadataに専用familyを持たせることを提案する。将来のライターではfamily、プロジェクトID、メンバーのハッシュを確認し、無関係なScore編集で参照の原本を保持できる。現行のタイトルライターは試験したパッケージの保存を拒否し、原本を保持する。familyと書き込み契約は草案段階。

候補版と公開用配置のManifestスキーマは、metadataの試験用familyを受け入れ、新しい toolReferences roleを拒否する。required の指定は構文上許可されている。提案するToolプロファイルでは、未導入Toolの設定もパッケージで運べるよう、required false を条件にする。

曲名編集の最初の契約では、宣言したfamily・versionに合う既知の付随文書が一件だけあり、任意のmetadataで、プロジェクトIDとメンバーのハッシュが一致することをライターの条件とする。文書のバイト列と宣言を保持し、編集したScoreのハッシュを更新する。範囲外の不透明文書には現行の書き込み方針を適用する。今回の試験は公開済みスキーマとライターの挙動を維持する。

| Manifestの宣言 | 現在の規格リーダー | 現在の候補版の曲名ライター |
| --- | --- | --- |
| `metadata`, `required: false` | 未解釈メンバーのバイトを保持 | パッケージを拒否 |
| `metadata`, `required: true` | バイトを保持し、未解決の必須メタデータとして報告 | パッケージを拒否 |
| `toolReferences` ロール | Manifestを拒否 | パッケージを拒否 |

python examples/sdk/tools-editing/check_ostfp_reference.py PROJECT --plan-title-write で草案の保持条件を確認できます。draft-companion-eligible の場合は保持するメンバーのパスとダイジェストを報告します。このコマンドはスコアとZIPを読み取るだけです。別の未解釈文書、参照の重複、必須メタデータ、プロジェクトIDの不一致、ダイジェストの不一致がある場合は条件を満たしません。現在のライターはこれらの試験用パッケージを引き続き拒否します。

python examples/sdk/tools-editing/check_ostfp_reference.py PROJECT --prepare-companion INSTANCES_JSON を実行すると、保存済みTool参照の配列からメンバーと任意のmetadata宣言を準備できます。出力はメンバーの文字列 memberUtf8、その宣言、入力パッケージの sourceSha256 です。ダイジェストはメンバー文字列をUTF-8として検証し、提案はその入力パッケージに結び付けます。既存の参照文書、使用中のパス、重複するインスタンスIDは拒否します。OSTFPの内容はそのままです。

python examples/sdk/tools-editing/check_ostfp_reference.py SOURCE_OSTFP --verify-companion PROPOSAL_JSON COMPOSED_OSTFP を実行すると、準備したメンバーと別に組み立てたパッケージを照合できます。元のパッケージと提案した宣言・メンバーのバイトが一致し、Manifest以外の既存メンバーの内容が保持されることを確認します。Manifestの差分は宣言を末尾に追加した分だけです。両パッケージは読み取り専用で開きます。

Run `python examples/sdk/tools-editing/check_ostfp_reference.py SOURCE_OSTFP --verify-title-edit TITLE EDITED_OSTFP` を実行し、編集後のパッケージと、SDKが単体Coreに対して生成する曲名変更を照合します。スコアの曲名の値とManifest内のスコアのダイジェストだけが変わり、Tool付随文書と他のメンバーが保持されることを確認します。両方のOSTFPは読み取り専用です。

曲名編集の事前確認と照合は、Manifestの文書がTool付随文書だけの場合に使えます。Production Sessionなどの既知の付随文書を含むプロジェクトでは、 `additional-companion-document` を事前確認で返し、曲名編集の照合対象から外します。他に不透明な文書がある場合は、 `additional-opaque-document` という診断を使います。参照テストでは、現行の両SDKが草案のTool付随文書を含むパッケージの曲名書き込みを次のコードで拒否することも確認します。 `SDK.UNSUPPORTED_FORMAT`.

<a id="check-the-adapter-command-with-the-reference-host"></a>
### 参照ホストでアダプターコマンドを確認する

Node.js参照ホストを使って、アダプターの起動と検証レポートの出力を確認します。この試験はフィクスチャーを使い、レポートに参照ホストのビルドを記録します。実行ごとに新しいレポートのファイル名を指定します。

```powershell
$NodeHost = (Get-Command node).Source
$ReferenceHost = (Resolve-Path examples/sdk/tools-editing/host.mjs).Path
python examples/sdk/tools-editing/check.py `
  --vst3 artifacts/tools-vst3-profile/probe.exe artifacts/tools-vst3-profile/editing-profile.vst3 `
  --host-adapter $NodeHost --adapter-arg $ReferenceHost --host-build "Node.js reference host (fixture)" `
  --evidence artifacts/daw-tools-reference-evidence.json --artifacts artifacts/daw-tools-reference-artifacts
```

<a id="verify-project-wide-reopening-from-an-external-host"></a>
### 外部ホストのプロジェクト再オープンを検証する

書き込み可能なプラグインを2つ持つ試験用プロジェクトを使います。最初のインスタンスへの有効な編集を保存した後、応答を返す前に第三の値を含む新しい改訂を保存します。ネイティブの復元が成功する条件で、以下のMCP呼び出しを記録し、各段階で保存ストアの最新OSTFPを書き出します。

| 段階 | MCP呼び出し順 |
| --- | --- |
| 再オープン待ち | 旧ホストの順序は、最初のインスタンスへのread_catalog、apply_change、read_change_receipt、read_catalogと、もう一方へのread_catalog、preview_change、apply_changeです。 |
| 再オープン後 | 新しいホストの順序は、最初のインスタンスへのread_catalog、read_change_receipt、undo_changeと、もう一方へのread_catalogです。両方の応答記録の照会と再オープン後のUndoには最初のApplyのリクエストIDを使います。 |

trace.jsonにはkindとしてostf-tools-mcp-reopen-gate、versionとして1を使います。hostBuildの正確な値、インスタンスIDごとのchannelIdとdeviceIdをまとめたdeviceBindings、blockedとreopenedの観測を記録します。各観測のcallsにはtool、arguments、replyを、ostfpにはsha256とbyteLengthを入れます。replyにはMCPのstructuredContentを使い、tool名のostf_は省略します。

```powershell
python examples/sdk/tools-editing/check_project_reopen_gate.py trace.json blocked.ostfp reopened.ostfp
```

チェッカーは両デバイスとアーカイブ内の状態の紐付け、最新OSTFPのバイト単位の一致を照合します。トレースはホストが実際に返した応答の記録です。DAWの保存競合と音声動作を実証するときは、ホスト側のトランザクション記録と音声の測定結果も添えます。

Windowsの参照試験でcheck_parameter_mcp_saved.pyに--reopen-evidence DIRECTORYを渡すと、SQLiteのジャーナルモードごとに手本となるトレースと2つのOSTFPを書き出します。

<a id="verify-recovery-after-the-host-closes-the-session"></a>
### 閉じたMCPセッションからの復旧を検証する

同じ2デバイスの保存競合を作り、ネイティブ状態を元に戻せずホストがセッションを閉じる条件で試験します。トレースのフィールドはそのままに、kindをostf-tools-mcp-closed-sessionにします。旧接続の呼び出しはblockedに記録し、reopenedとチェッカーは上と同じ形式を使います。

旧接続で最初のインスタンス、もう一方の順にカタログを読み、最初のインスタンスにApplyします。その応答記録を照会し、インスタンス一覧を取得し、両カタログを同じ順で読みます。次にもう一方でプレビューと適用を試し、最初のインスタンスに最後の公開改訂と新しいリクエストIDでUndoを要求します。

チェッカーは、セッション停止後の空の一覧、nullのカタログ、応答記録の照会・プレビュー・適用・Undoの拒否を確認します。新しい接続では、プロジェクトの新しい識別子、維持されたデバイスの識別子、最新の値、OSTFP書き出しの一致を照合します。参照試験では、ジャーナルモードごとの証跡ディレクトリにclosed/を作り、閉じた場合のサンプルを入れます。

中断した編集が一度も保存されず、別の保存も入らなかった場合は、kindをostf-tools-mcp-interrupted-saveにして閉じたセッションと同じ順に呼び出します。編集前のOSTFPをoriginal.ostfpとして書き出し、その識別情報をoriginalOstfpに記録します。チェッカーに--original-ostfp original.ostfpを渡すと、3つのOSTFPを元のデータと照合し、再オープン後の値が編集前と一致することを確認します。参照試験では、各ジャーナルモードのinterrupted/に証跡を書き出します。

<a id="verify-a-fresh-apply-and-undo-after-reopening"></a>
### 再オープン後の適用とUndoを検証する

新しいセッションで、再オープン後のカタログを使って有効な提案を作ります。適用、応答記録の照会、両カタログ、Undo、応答記録の照会、両カタログの順に記録します。カタログは編集対象を先に読みます。これらの呼び出しをretryに入れ、書き出したファイルの識別情報をappliedOstfpとundoneOstfpに記録します。チェッカーは、適用で対象デバイスの保存状態が変わり、もう一方を保持し、Undoで再オープン直後のOSTFPをバイト単位で復元したことを確認します。

トレースにretryがある場合は--retry-ostfp applied.ostfp undone.ostfpを渡します。Windows参照試験はinterrupted/にこの拡張記録をoriginal.ostfpと一緒に書き出します。

```powershell
python examples/sdk/tools-editing/check_project_reopen_gate.py trace.json blocked.ostfp reopened.ostfp --original-ostfp original.ostfp --retry-ostfp applied.ostfp undone.ostfp
```

再試行の試験では、OSTFPのメンバーパスと対象デバイスの状態の紐付けを保持します。適用によって更新できるのは対象の状態ファイル、Manifest、Production Sessionです。チェッカーはスコアや録音素材を含む残りのメンバーの元のバイト列を照合します。

ManifestとProduction Sessionでは、対象の状態ファイルのハッシュとバイト数、およびそれに伴うManifest内のProduction Sessionのハッシュだけを更新できます。JSONの空白やオブジェクトのキー順は変わってもかまいません。チャンネル設定、バインディング、その他の値は保持します。

<a id="verify-project-sync-in-the-same-daw"></a>
### 同じDAWでProject Syncを検証する

同じVST3 Toolを2つ開きます。検証器はアダプターに音声付きOSTFPと、`mode: "project-sync"`、ネイティブローダーとモジュールのパス、ベロシティーの編集対象を渡します。アダプターはDAWの操作経路を使い、指定された出力先に `project-sync.json`・`saved.ostfp`・`reopened.ostfp` を書き出します。

```powershell
python examples/sdk/tools-editing/check_project_sync.py --vst3 artifacts/tools-vst3-profile/probe.exe artifacts/tools-vst3-profile/editing-profile.vst3 --host-adapter PATH_TO_ADAPTER.exe --host-build "DAW name and exact build" --evidence artifacts/daw-project-sync-evidence.json
```

実行コマンドに `--artifacts artifacts/daw-project-sync-exports` を追加すると、観測した記録と2つのOSTFPを新しいディレクトリに保存できます。DAWを起動せずに再検証するには、そのディレクトリと最初の報告書を指定します。検証器は3ファイルのSHA-256を照合し、報告書内の記録が `project-sync.json` と一致することを確認してから、Project SyncとOSTFPの検証を再実行します。

保存したScore、Production Session、Manifestの十進数の値を正確に照合します。128.5と128.5000のように同じ値の表記は受理します。ベロシティを編集するこの試験では、わずかなテンポの変化も意図しない変更として検出します。

トレースと報告には解釈が一意なJSONが必要です。キーの重複や、読み込み時に値が変わる数値がある場合は拒否します。観測したノートの位置がゼロなら0と0.0を同じ値として照合します。真偽値は拒否します。

```powershell
python examples/sdk/tools-editing/check_project_sync.py --verify-evidence artifacts/daw-project-sync-evidence.json --artifacts artifacts/daw-project-sync-exports
```

DAWは独自のテストランナーでトレースとチェックポイントのファイルを書き出し、そのディレクトリをオフライン取り込みに渡すこともできる。同じ試験入力で照合し、報告の取り込み方式を次の値で示す。 `captureMode: "imported-exports"`。DAWのビルド名は実行担当者が指定します。報告には照合した書き出しファイルの識別情報が入ります。

```powershell
python examples/sdk/tools-editing/check_project_sync.py --from-exports --artifacts artifacts/daw-project-sync-exports `
  --host-build "DAW name and exact build" --evidence artifacts/daw-project-sync-imported.json `
  --require-storage-revisions --require-native-wire
```

DAWの実行ファイルとトランザクションログの識別情報を同じ報告に記録するには、 `--host-evidence HOST_EXECUTABLE TRANSACTION_LOG` を記録または取り込みの際に追加します。オフライン検証では同じファイルを指定し、ハッシュを照合します。DAWで実行した記録とホスト側のトランザクションログも書き出しファイルと一緒に保管してください。

実行時のアダプターは、終了前に内容のある取引ログを作成または更新します。既存のエクスポートを取り込む場合は、保存済みの空でないログとエクスポートを照合できるよう、その識別情報を記録します。ログにあるDAW内の操作を、トレースと保存済みプロジェクトに照らして確認してください。

採取・取り込み・再照合時に構造化DAWログの内容を検証するには、--host-evidenceに--require-host-transactionsを追加します。形式名はOSTF-Tools-Project-Sync-Host-Transactions、版は1です。JSONにはformat、version、hostBuild、eventsを含めます。hostBuildには--host-buildと同じビルド名を指定します。ログは65,536バイト以内とし、Project Syncトレース版5を使います。

8つのイベントを表の順に記録します。各イベントにはstageとDAW側の整数のprojectRevisionを含めます。edit、stale、denied、retiredにはproposalIdとoutcomeを追加します。editの後の各イベントでは、exportにファイル名、storageRevisionに保存リビジョン、sha256に書き出しファイルのハッシュを記録します。

| Stage | チェックポイントの書き出し |
| --- | --- |
| `edit` | — |
| `save` | `saved.ostfp` |
| `undo` | `undone.ostfp` |
| `stale` | `stale.ostfp` |
| `denied` | `denied.ostfp` |
| `redo` | `redone.ostfp` |
| `reopen` | `reopened.ostfp` |
| `retired` | `retired.ostfp` |

DAW自身の編集と保存の経路からイベントを採取します。検査ではホストログをアダプターのトレースと書き出しファイルに照合します。hostTransactionAuditをオフラインで再照合できるよう、元のログと実行ファイルをレポートと一緒に保管します。

取引ログ照合を有効にしたライブ採取では、ケースにpathとhostBuildを含むhostTransactionsが渡されます。アダプターは終了前にそのパスにログを書き出します。参照アダプターは編集プロセスで編集と保存の結果を、新しいプロセスで再読込と旧購読の拒否を記録します。ログは新規作成するため、未使用のパスを指定してください。

同じ証跡検証をSDKの参照ホストで試すには `project-sync-evidence-host.mjs` を使います。実VST3が編集提案を生成し、2つのSDKクライアントが許可されたビューを取得します。保存と再読込にはSQLiteのOSTFPを使います。上のビルド手順で作ったネイティブローダーと編集プロファイルの試験用VST3を指定します。

アダプターは一つのNode.jsプロセスで編集と保存を行います。そのプロセスの終了後、別のプロセスがSQLiteの保存内容を読み、ノートと音程のビューを新しく購読して、再読込したOSTFPを書き出します。参照アダプターは保存時と再読込後のOSTFPがバイト単位で一致することも確認します。

参照ホストで実行する場合は、OSTF_TEST_INSTALLED_NPM に隔離インストールしたnpmパッケージのディレクトリを、OSTF_TEST_INSTALLED_PYTHON にwheelのインストール先を指定します。Nodeアダプターと子プロセスはインストール済みJavaScript SDKを、検証器はインストール済みPython SDKを使います。実行報告にはnpmのSQLiteストレージを含む指定パッケージのハッシュを記録します。再照合時に同じインストール先と --verify-reference-packages を指定すると、記録したハッシュを照合できます。

```powershell
$NodeHost = (Get-Command node).Source
$SyncHost = (Resolve-Path examples/sdk/tools-editing/project-sync-evidence-host.mjs).Path
python examples/sdk/tools-editing/check_project_sync.py --vst3 artifacts/tools-vst3-profile/probe.exe artifacts/tools-vst3-profile/editing-profile.vst3 `
  --host-adapter $NodeHost --adapter-script $SyncHost --host-build 'SDK reference with native VST3 proposal' `
  --evidence artifacts/reference-project-sync.json --artifacts artifacts/reference-project-sync-exports
```

構造化ログを採取する場合は、参照ホストの実行コマンドに以下のオプションを追加します。

```powershell
--host-evidence $NodeHost artifacts/reference-project-sync-transactions.json --require-host-transactions --require-native-wire
```

用途 `--adapter-script` をインタープリターでアダプターを起動する場合に使います。報告では実行ファイルとスクリプトを別々に記録します。オフライン検証時に指定する `--verify-adapter-executable`, `--adapter-script` そして、 `--verify-native LOADER MODULE` は、ローカルファイルを実行せずに記録済みのハッシュと照合します。実行時の試験では、報告の公開前に同じファイルを再確認します。保存済みの報告は、これらのオプションを省略しても検証できます。

Windowsの tools-vst3-project-sync ジョブはEditing ProfileのVST3試験素材をビルドし、報告、トレース、検証済みOSTFP 7件を windows-project-sync-evidence として保存します。Linuxの tools-checkpoint-evidence ジョブは、保存改訂の検証を有効にしてオフラインで再検証します。

実行時とオフライン再検証の両方で --require-history を指定すると、トレースのバージョン2を検証します。従来の出力に undone.ostfp、denied.ostfp、redone.ostfp が加わります。UndoとRedoの直後は保存して書き出し、拒否の直後は再保存せずUndoの保存結果を書き出します。Undoで元のベロシティに戻ること、拒否後にファイルが完全に一致すること、Redoと再読込で編集後のベロシティに戻ることを照合します。

実行とオフライン再検証で --require-stale を指定すると、保存履歴の照合を含むトレースのバージョン3を使用します。Undo後、編集権限のある接続から、改訂1の元のベロシティ提案を新しい提案IDで送ります。stale-revision を記録し、再保存せずに stale.ostfp を書き出します。検証ツールは、この段階で通知と読み取りがないことを確認し、stale.ostfp と undone.ostfp をバイト単位で照合します。

実行時の採取とオフライン再検証の両方で --require-reopen-isolation を指定すると、トレース版4を使います。ホストが改訂1で再開したら、旧エディターの購読IDと新セッションの改訂1を使い、保存済みベロシティを90から80に変える新しい提案を送ります。retired 段階に stale-subscription を記録し、再保存せずに既存の保存内容を retired.ostfp として出力します。検証ツールは追加の通知や読み取りがないことを確認し、retired.ostfp と reopened.ostfp をバイト単位で比較します。

実行時の採取とオフライン再検証で --require-storage-revisions を指定すると、トレース版5を使います。checkpoints オブジェクトでは、各OSTFPのファイル名をキーに、出力元の保存内容を読んだときの revision と sha256 を記録します。revision は前後に空白のない1〜256文字の文字列です。以前の保存とバイト列が一致する場合も、保存が成功するたびに新しい値を使います。保存、Undo後の保存、Redo後の保存の改訂はそれぞれ異なります。stale と denied はUndo後の保存改訂を保持します。再読込ではRedo後の保存改訂とバイト列を保持し、古い接続からの提案を拒否した後も再読込時の保存改訂を保持します。検証ツールは値が一致するかを比較するため、ホスト独自の保存改訂方式を使えます。

CIでの記録と再検証では、`--source-commit` に完全なGit SHAを渡します。オフライン検証は、出力ファイルとともに、記録されたコミットと検証スクリプト自体のSHA-256も照合します。以前の報告書はこのオプションを省略して再検証できます。

渡す `--require-native-wire` を記録時と再検証時に指定すると、VST3の記述子・要求・提案の元のJSONファイルが必須になる。検査は記述子で機能を合意し、要求を試験入力のノートと照合して、応答がトレースの確定済み編集と一致することを確認する。JSONファイルは出力したOSTFPと一緒に保存する。オフラインではホストを起動せずに証拠を調べる。

状態を持つToolでは `--vst3-state CLASS_ID FILE` で記録時にコンポーネントの状態を復元し、再検証時に識別子を照合する。 `--single-note` はToolが設定を選択中の全ノートに適用する場合に、記録時に指定する。隣のノートは選択外の比較対象になる。

編集の検証器と同じ末尾の引数や、必要に応じて `--adapter-arg` を使います。保存時に `saved.ostfp`、DAWで開き直した後に `reopened.ostfp` を出力します。検証器はスコア、紐付けたWAV、ManifestとProduction Sessionのダイジェストを照合します。

| 段階 | 改訂 | 観測内容 |
|---|---|---|
| `open` | 1 | 別々の購読を使い、両方のToolがベロシティー100を読みます。 |
| `edit` | 2 | 編集権限で提案を適用します。両方に通知が届き、ベロシティー90を読みます。 |
| `narrow` | 2 | 監視側の購読を音程だけに切り替え、音程77を読みます。 |
| `late` | 2 | 古い購読の通知と応答を再送しても、現在の購読では何も起こりません。 |
| `save` | 2 | 実際に保存したプロジェクトを出力します。通知も再読込も発生しません。 |
| `undo` | 3 | 両方に通知が届きます。編集側はベロシティー100、監視側は音程77を読みます。 |
| `denied` | 3 | 新しい提案IDで音程だけの権限から編集を試みます。通知も再読込も発生しません。 |
| `redo` | 4 | 両方に通知が届きます。編集側はベロシティー90、監視側は音程77を読みます。 |
| `reopen` | 1 | 保存したプロジェクトを開き直し、新しい購読で両方のビューを読みます。 |

記録は `{"traceVersion":1,"stages":[...]}` から始めます。各段階に `stage`、`revision`、`subscriptions` で `editor` と `observer` のID、`notices` と `reads` の配列を記録します。通知には `subscriptionId` と `projectRevision` を入れます。読み取りにはさらに `minimumRevision` と `view` を入れます。ビューには選択したスコア上のノートを含む `{"notes":[...]}` または `{"pitch":77}` を入れます。最初の取得も、その段階の改訂での読み取りとして記録します。動作がなければ配列は空です。`late` では `replayed.notice` と `replayed.reply` に旧購読のIDと改訂を入れ、応答には元の `view` も入れます。`edit` と `denied` では、`attempt` に送信側の `subscriptionId`、`proposalId`、返された `proposal`、観測した `outcome`（`committed` または `not-authorized`）を記録します。

検証器は提出された実行記録と、出力ファイル、フィクスチャー、検証器、アダプター、ローダー、Toolのハッシュを保管します。外部DAWでの動作を示すには、実際のDAWでの実行と元の記録が必要です。編集プロファイルの報告書と一緒に保管します。

保存時と再オープン時の両方の出力を、現行版のSDKリーダーで開けることも確認します。実行時の記録とオフラインでの再検証で、OSTFPのZIP配置と文書の結び付けを検査します。この試験では各出力について、アーカイブと展開後のサイズをそれぞれ100万バイト、項目数を64件に制限します。

OSTFPがアーカイブサイズの上限を超えた時点で読み込みを止めます。SDKが展開サイズの上限内でパッケージを検証してから、メンバーを比較します。素材を差し替えてダイジェストを更新しても、元の素材とバイトが異なれば照合は失敗します。

[OSTF Tools編集プロファイル](../../../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)
<a id="inspect-a-mixed-format-project-inventory"></a>
### 複数形式のプロジェクト一覧を調べる

python examples/sdk/tools-editing/test_global_mix_inventory.py -v を実行する。Python参考実装は一つのプロジェクトスナップショットからトラック、プラグイン配置、ルーティング、許可済みParameter Catalogを結び付ける。フィクスチャにはInstrument、Audio、Return、Bus、Masterの各トラック、VST3・CLAP・AUの識別子、並列経路と循環を含む。限られた権限で閲覧すると対象外のトラック、機器、経路は現れない。カタログが一致しないと一覧の返却を拒否する。フィクスチャはネイティブプラグインを読み込まず、ホストの情報を供給する。

任意のパイプメソッド read-global-plugin-inventory は引数を取らない。ホストがレイアウトを取得でき、接続に一覧の閲覧権限を与えた場合に公開する。応答は単一のプロジェクト改訂に対応する権限内の一覧、または権限拒否や取得不可の状態を返す。別プロセスの試験では既存のパラメーター操作の前後とUndo後に一覧を読み、個別カタログと照合して他の機器の値が維持されることも確認する。

記述子は既存の単一インスタンス用カタログを含む自己完結型のJSON Schemaを公開する。改訂の一致とカタログの結び付けは、別途意味上の検証が必要。パラメーターパイプの検証ツールに --require-global-inventory を指定し、--serve-native-inventory のフィクスチャを使うと、公開スキーマを検証し、ApplyとUndoの前後にVST3とCLAPの現在値を照合できる。参考ホストがAudio、Instrument、Return、Bus、Masterのトラックを供給し、ネイティブアダプターが機器のパラメーター値を提供する。

任意のMCPアダプターは、同じ一覧を読み取り専用ツール ostf_read_global_plugin_inventory として提供する。引数には空のオブジェクトを渡す。出力はパラメーターパイプと同じスキーマに従い、ホストが一覧の閲覧を許可した接続で利用できる。ネイティブMCP試験ではApplyとUndoの前後で個別カタログと照合し、制限付き接続で対象外のトラックと経路が表示されないことを確認する。

一覧のトラックには、IDとuser、host、scoreのいずれかの情報源を持つtrackRoleを含められる。トラック全体に適用される役割が明示されている場合にホストが供給する。時刻で変わる演奏上の役割はScoreで扱う。入出力ポートはオーディオまたはMIDIを示し、オーディオではチャンネル数も指定できる。経路の片側または両側にポートIDを指定でき、参照先が該当トラック内にあり、入出力方向が正しいことを検証する。両端のポートを指定した場合はメディア種別が一致する必要がある。未指定の役割とポートは応答から省略する。

閲覧可能なプラグインには、情報源と、取得できたメーカー・製品名・バージョンを含められる。後続の操作ではロード済みインスタンスIDを使う。stateCapabilitiesはホストアダプターが不透明な状態を取得・復元できるかを示す。各フラグは任意で、falseは未対応を確認した場合に使う。一覧は状態バイト列や操作権限を公開しない。ネイティブ試験はフラグを公開する前に状態取得と復元を確認する。製品名などは参考ホストのフィクスチャ設定から供給する。

経路一覧は、許可されたマイク入力、モニター出力、MIDI接続などをexternalEndpointsで示せる。ホストはプロジェクト内で使う端点IDを発行し、トラックとは別に閲覧を許可する。経路はホスト入力にsourceExternalEndpointId、ホスト出力にdestinationExternalEndpointIdを使える。少なくとも片側はトラックで、表示するには両端の権限が必要。トラック側のポートを指定でき、両端のメディア種別が分かる場合は一致を照合する。外部端点の権限がない応答は従来どおりトラック間の経路を返す。

<a id="preview-a-global-mix-batch"></a>
### Global Mixの一括案をプレビューする

パラメーターパイプではpreview-global-mix-batch、MCPではostf_preview_global_mix_batchに提案文字列を渡します。一覧の閲覧を許可された接続で使える読み取り専用メソッドで、記述子は応答スキーマを公開します。参考例では別トラックの2台のEQをプレビューし、改訂とUndo履歴が変わらないことを検証します。ネイティブMCP試験ではVST3の対象は検証を通過しますが、閲覧専用CLAPの対象を含む一括案は拒否され、両機器の値が維持されます。

<a id="apply-and-undo-a-global-mix-batch-in-the-reference-host"></a>
### 参考ホストでGlobal Mixを一括適用・Undoする

python examples/sdk/tools-editing/test_global_mix_transaction.py -v を実行します。参考ホストは、状態を正確に取得・復元できる同期型の機器アダプターで一括操作を有効にします。確認後に提案を再検証して適用し、読み戻しを照合して一つのプロジェクト改訂を公開します。その改訂と編集後の状態が一致している間は、操作した接続から1回のUndoを承認できます。

書き込みや読み戻しの検証に失敗した場合は、変更を試みた機器の状態を復元します。復元できない場合は、該当するインスタンスを報告してセッションを閉じます。Windowsの試験用VST3・CLAPでは、一括Applyの後に1回のUndoで元の状態バイト列に戻ることを確認しました。保存とリアルタイム音声処理は別工程です。

デバイスの状態バイトを取得できない場合、Apply・Undo・チェックポイントの再読込は書き込み前に device-state-unavailable を返します。Undoは新しい改訂を通知する前に、対象デバイスすべての復元後の状態バイトを照合します。失敗時はロールバック後に取得済みの全デバイス状態を再検査し、不一致が残れば rollback-incomplete を返して編集セッションを閉じます。

参考クライアントはApplyとUndoで要求IDを受け付け、同じ接続で確定結果を読み取れます。Applyの再送は元の提案と同じバイト列を、Undoの再送は同じ期待改訂を指定します。同じIDで内容や操作を変えると競合になります。結果を返す前にホストが現在の権限を再確認します。Project Syncへの公開待ちでも確定結果は取得できます。ロールバックした操作には確定結果が残らず、再試行できます。

参考ホストで一括操作を有効にし、一覧の参照を許可すると、パイプとMCPがApply、Undo、確定結果の照会をJSONスキーマ付きで公開します。Applyには提案の文字列とrequestIdを渡します。UndoにはApplyが確定したprojectRevisionと、Undo用のrequestIdを渡します。確定結果の照会にはrequestIdだけを使い、承認は不要です。ホストは各変更を承認し、確定前に権限を再確認します。別プロセスから再現するには、任意のMCP依存関係を入れ、python examples/sdk/tools-editing/check_global_mix_batch_transport.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE を実行します。

| Operation | パラメーターパイプ | MCP |
| --- | --- | --- |
| Apply | apply-global-mix-batch | ostf_apply_global_mix_batch |
| Undo | undo-global-mix-batch | ostf_undo_global_mix_batch |
| Receipt | read-global-mix-batch-receipt | ostf_read_global_mix_batch_receipt |

SQLiteのDELETEとWALでOSTFP保存を検証するには、python examples/sdk/tools-editing/check_global_mix_batch_saved.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE を実行します。最初の試験は2台の再読込と、別プロセスによる元のアーカイブへの復元を確認します。次の試験は保存を有効にしたプロセス内の一括操作ホストを使います。ライブの改訂と確定結果を公開する前に、両機器の状態を保存します。ApplyとUndoでは、保存応答の消失時に対応するSQLiteの確定記録から結果を回収します。確定前の失敗では両機器の状態を復元します。保存結果を確認できない場合はセッションを閉じ、ホストが保存済みアーカイブを開き直せるようにします。この一括操作専用の構成では機器単位の書き込みは未対応です。

check_global_mix_batch_transport.py に --saved を付けると、パイプとMCPから保存付きホストを検証できます。別のSQLite接続が先に新しいOSTFPを保存するため、次の一括操作は条件付き保存に失敗します。ホストは両機器を直前のライブ状態に戻し、原因がsave-staleのrolled-backを返します。先に保存されたアーカイブと改訂は維持されます。ライブ状態への再読込は別の操作です。

ホストの制御処理で reconcile_saved_checkpoint を呼ぶと、直後の保存済み改訂を読み直し、以前の一括Undoを破棄します。ホストは復元した両機器の状態を確認し、保存済み改訂の識別情報を再照合してからライブの改訂を進めます。復元に失敗した場合は試行した変更を取り消し、取り消しが不完全ならセッションを終了します。再読込に成功した場合はProject Syncで1つの改訂を公開します。通知が保留中のときは、次の編集を受け付ける前に flush_project_sync で再試行します。保存付き一括操作の試験では、権限の異なる2つのProject Sync参照先でこれを確認します。

別のMCPクライアントから保存付きApplyとUndoをキャンセルするには、python examples/sdk/tools-editing/check_global_mix_mcp_cancellation.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE を実行します。SQLiteの確定前にキャンセルすると、両機器のライブ状態と直前のアーカイブが維持され、確定結果は残りません。確定後のキャンセルでは新しいアーカイブが有効なままです。元の接続から確定結果の照会や追加書き込みを伴わない再送ができます。

カタログの公開やProject Syncの購読前に SavedGlobalMix.reopen を使います。新しい ReferencePluginSession には新しいプロジェクトインスタンスIDを渡し、SQLiteの保存名前空間は引き継ぎます。セッションを開く前に、同じ保存済み改訂から両機器を復元します。python examples/sdk/tools-editing/check_global_mix_batch_reopen.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE を実行すると、新しいMCPホストでの状態復元、新規購読、以前のセッションの編集案の拒否を確認できます。一括操作の確定結果とUndoは現在のセッション内で使えます。再読込後のApplyとUndoは保存済みアーカイブを基準に動作します。

<a id="read-an-effect-chain"></a>
### エフェクトチェーンを照会

一覧が返したtrackIdとprojectRevisionを使い、パイプの read-effect-chain またはMCPの ostf_read_effect_chain を呼びます。参照権限のあるエフェクトが、インスタンスID、プラグインID、バイパス状態とともに順番どおり返ります。effectsが空の場合、この接続から参照できるエフェクトはありません。非表示や存在しないトラックの応答はいずれもdeniedです。参照可能なトラックに異なる改訂を指定するとstaleが返ります。supportedOperationsは、この接続で利用できるチェーン編集操作の一覧です。現在の参考ホストでは空です。

<a id="preview-an-effect-chain-reorder"></a>
### エフェクトチェーンの並べ替えをプレビュー

提案をJSON文字列にして、パイプの preview-effect-chain またはMCPの ostf_preview_effect_chain に渡します。草案の共通形式はrevisionが1、operationがreorder-effect-chain、targetがeffect-chainです。inputにはprojectId、projectRevision、trackIdと、インスタンスIDのbefore・after配列を入れます。2つの配列は同じエフェクトIDを重複なく含みます。ホストは現在のチェーン全体の順序を確認し、checkedまたはunchangedを返します。接続から全エフェクトを参照できない場合はdeniedを返します。プレビューに成功してもライブのチェーンと改訂は変わりません。

プロセス内の ReferencePluginSession には、直列化されたホストの制御処理で取得済みのレイアウト全体を変更する replace_effect_layout を渡せます。アダプターはレイアウトの確定後にTrueを返し、書き込み前の比較で一致しなかった場合は書き込まずFalseを返します。apply_effect_chain と undo_effect_chain には、トラックごとの allows_effect_reorder 権限とホストの承認が必要です。ホストは読み戻した全体を照合し、不一致なら前のレイアウトへ戻します。復元に失敗するとセッションを終了します。ApplyとUndoはそれぞれ1つの改訂を公開します。参考試験で検証したのはメモリ内のレイアウトです。

パイプでは apply-effect-chain、undo-effect-chain、read-effect-chain-receipt を使います。MCPでは ostf_apply_effect_chain、ostf_undo_effect_chain、ostf_read_effect_chain_receipt を使います。対象トラックの supportedOperations で reorder の有無を確認します。ApplyにはproposalとrequestId、Undoには確定済み編集のprojectRevisionと新しいrequestIdを渡します。照会にはrequestIdを渡します。再送では提案のバイト列またはUndoの改訂、そして要求IDを最初と同じにします。任意のMCP依存関係を導入し、python examples/sdk/tools-editing/check_effect_chain_mcp.py を実行すると、外部クライアントから再現できます。

<a id="save-the-new-order-in-ostfp"></a>
### 新しい順序をOSTFPへ保存

python examples/sdk/tools-editing/check_saved_effect_layout.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE を実行します。参考実装は1トラックのエフェクトのインスタンスIDを、Productionチャンネルに保存されたデバイスIDに対応付けます。チャンネルのdeviceIdsを変更し、Manifest内のProductionのダイジェストを更新します。ネイティブ状態、ルーティング、スコア、WAVは保持されます。Undoは直前のアーカイブ全体を復元します。別のSQLite接続が先に保存した場合は、古い改訂からのApplyよりその保存を優先します。試験では保存された順序とバイト列の一致を確認します。新しい順序での音声処理は別工程です。

保存を伴う編集ではアダプターを commit_effect_layout として渡し、保存内容の準備後、SQLiteへ書き込む直前にホストの確認処理を呼び出せるようにします。別のMCPクライアントからApplyとUndoをキャンセルして確認するには、python examples/sdk/tools-editing/check_saved_effect_mcp_cancellation.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE を実行します。確定前なら、アーカイブとライブの順序は直前の改訂に留まります。確定後なら、元の接続から確定結果を回収でき、再送による追加の書き込みも発生しません。

新しいライブセッションを開く前に SavedEffectLayout.reopen で保存済みのエフェクト順と、それに対応するネイティブ状態を復元します。保存先の名前空間は引き継ぎ、プロジェクトインスタンスIDは新しくします。python examples/sdk/tools-editing/check_saved_effect_reopen.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE を実行すると、別々のMCPホストを使った試験を再現できます。再起動後の接続では復元したチェーンに対して新しい並べ替えとUndoができます。以前の提案は終了したインスタンスを対象とし、確定結果とUndoは以前の接続に属します。

<a id="preview-inserting-a-host-offered-effect"></a>
### ホストが提供するエフェクトの挿入をプレビュー

有効にしたホストは capture_effect_insert_candidates で候補を提供し、クライアントにはトラックとプラグインに対する allows_effect_insert 権限を設定します。trackIdとprojectRevisionを指定し、パイプの list-effect-insert-candidates またはMCPの ostf_list_effect_insert_candidates を呼び出します。応答にはcatalogRevisionと、許可された各候補の形式、プラグインID、表示名が含まれます。

revision 1、operationがinsert-effect、targetがeffect-chainの提案を preview-effect-insert または ostf_preview_effect_insert に送ります。inputにはprojectId、projectRevision、catalogRevision、trackId、既存の全エフェクトのインスタンスIDを順に並べたbefore、formatとpluginIdを含むpluginを指定します。afterInstanceIdは既存エフェクトのIDで、先頭に挿入する場合はnullです。checked応答はエフェクト間の挿入位置を返します。外部からのプレビューはチェーンを変更しません。

<a id="apply-an-insertion-inside-the-reference-host"></a>
### 参考ホスト内で挿入を適用

カタログ項目に対応する信頼できる生成処理を stage_effect_insert に渡し、ライブのレイアウトを書き換える処理も用意します。新しいインスタンスIDはホストが発行します。生成処理はバックエンドと破棄用コールバックを持つStagedEffectを返します。クライアントが apply_effect_insertion を呼ぶと、ホストは承認と候補の再確認を行い、バックエンドの識別情報と読み戻した順序を確認してから新しい改訂を公開します。元の状態へ戻せたことを確認してから、作成途中のエフェクトを破棄します。復元を確認できない場合はセッションを閉じ、復旧をホストアダプターに任せます。ネイティブ機器での例は python examples/sdk/tools-editing/check_native_effect_insert.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE で再現できます。

挿入を要求したクライアントは、確定済みの改訂を指定して undo_effect_insertion を呼べます。ホストは挿入後のレイアウトを確認し、元の順序に戻して読み戻した後、接続済みのクライアントから新規インスタンスを取り除いてバックエンドを解放します。Undoを取り消した場合は挿入したエフェクトが動作中のままで、再試行できます。ネイティブ試験では、挿入とUndoの前後で既存VST3の状態バイト列が一致することを確認します。

<a id="insert-and-undo-from-an-external-client"></a>
### 外部クライアントから挿入とUndoを行う

対応ホストとトラック権限があるとき、パイプでは apply-effect-insert、undo-effect-insert、read-effect-insert-receipt を使います。MCPでは ostf_apply_effect_insert、ostf_undo_effect_insert、ostf_read_effect_insert_receipt を使います。対象トラックの supportedOperations に insert が必要です。ApplyにはproposalとrequestIdを渡し、成功するとホストが発行したinstanceIdが返ります。Undoには確定済みのprojectRevisionとUndo用のrequestIdを渡します。確定結果の照会にはrequestIdを指定します。同じ要求IDと同じ提案バイト列またはUndoの改訂を指定すれば、最初の結果を回収できます。別プロセスの試験は、任意のMCP依存関係を入れてネイティブ挿入例を --mcp 付きで実行します。

<a id="save-an-inserted-effect-and-undo-in-ostfp"></a>
### 挿入したエフェクトをOSTFPに保存しUndoする

python examples/sdk/tools-editing/check_native_effect_insert.py --saved VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE を実行します。Pythonの参考ホストは1本のトラックをProductionチャンネルに対応付けます。承認後、機器の新しい順序と状態を1回の条件付きSQLite書き込みで保存します。Manifestで状態リソースとパッケージ内のバイト列を結び付けます。Undoは元のOSTFPを完全に復元し、追加したインスタンスを解放します。この例では保存応答の消失、保存の競合、ルーティング・スコア・WAVの維持を確認します。

--saved の再現試験は、ローカルのVST3とCLAPの試験モジュールを使って別のMCPホストも起動します。保存した形式とプラグインIDをローカルで許可された項目と照合し、OSTFPからCLAPのゲイン75を復元します。新しい接続から同じエフェクト順とインスタンスIDを確認できます。元の編集案、確定結果、Undoは以前のセッションに属します。

同じ再現試験で、4個のFloat32サンプルをゲイン50%のVST3に通します。挿入後はモノ出力をゲイン75%のCLAPの左右両方へ渡します。入力が-0.5なら、挿入前は-0.25、挿入後と再読込後は左右それぞれ-0.1875、Undo後はモノの-0.25になります。

python examples/sdk/tools-editing/check_saved_effect_mcp_cancellation.py --insert VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE を実行すると、別のMCPクライアントから挿入とUndoの保存前後でキャンセルできます。保存前にキャンセルした場合はパッケージが変わらないことを確認し、保存後の場合は確定結果を回収します。SQLiteのDELETEとWALの両方で再現します。

<a id="preview-removal-of-an-existing-effect"></a>
### 既存エフェクトの削除をプレビューする

python examples/sdk/tools-editing/check_saved_effect_layout.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE を実行します。Pythonの参考ホストは、effect-chain を対象に、projectId、projectRevision、trackId、instanceId と現在の順序 before を含む remove-effect の提案を受け付けます。接続には削除をプレビューする権限とチェーン全体の閲覧権限が必要です。参考試験では、参照のあるVST3について automation と sidechain が返ります。無効状態のサイドチェーンも検出します。参照のないCLAPについては、削除後の並びを返します。プレビューではプロジェクトの内容は変わりません。対応するProduction文書1件が対象です。

同じ試験で保存アダプターと、参考ホスト内のクライアントの両方を確認します。apply_effect_removal には提案のバイト列を、undo_effect_removal には適用済みのプロジェクト改訂を渡します。どちらもホストの承認が必要です。アダプターは削除を準備する前に参照を再確認し、すべての状態ファイルと対応付けを保持します。ホストはインスタンスを稼働中の一覧から外し、操作元の接続からのUndoに備えて保持します。Undoで同じインスタンスと元のパッケージを復元します。

ホストが削除時の参照検査を有効にしている場合は、パイプの preview-effect-remove とMCPの ostf_preview_effect_remove を利用できます。どちらも提案の文字列を受け取り、同じ読み取り専用プレビューを返します。

書き込みを有効にしたホストでは、パイプの apply-effect-remove、undo-effect-remove、read-effect-remove-receipt を使用します。MCPでは ostf_apply_effect_remove、ostf_undo_effect_remove、ostf_read_effect_remove_receipt を使用します。削除には proposal と requestId を、Undoには projectRevision と requestId を渡します。同じ要求IDと完全に同じ提案テキストまたはUndo改訂で再送すると、処理を繰り返さず最初の結果を取得できます。確定結果は権限を維持している操作元の接続から取得できます。

キャンセル試験では、同じ4つのネイティブ試験用パスを指定し、check_saved_effect_mcp_cancellation.py --remove を実行します。SQLiteのDELETEとWALで、削除とUndoを確定前後にキャンセルします。

保存付きのネイティブ挿入試験では、MCPからCLAPを削除し、VST3のファクトリーだけを持つ別プロセスで保存結果を開きます。CLAPの状態素材を元のまま保持し、残ったVST3のゲインとモノPCMが復元されることを確認します。

<a id="piano-roll-tools"></a>

<a id="piano-roll-tools"></a>
## ピアノロールツール

Python スコアワークスペースと別の参照ツール交換リビジョン 1 スタンドアローンコア 6.0.0 クリップの JSON.

```mermaid
sequenceDiagram
  participant H as Workspace host
  participant T as OSTF Tool
  participant S as SQLite score
  T->>H: Operation descriptor
  H->>T: Request with revision and selected data
  T->>H: Proposal with request SHA-256
  H->>H: Validate and show preview for approval
  H->>S: Apply approved change and record Undo atomically
  S-->>H: Saved revision for reopen or Undo
```

| Operation | Target | ホストの選択 | ツール提案 |
|---|---|---|---|
| `read-piano-roll` | `piano-roll-range` | 追跡、クリップおよびソース ティック ウィンドウ | 読むだけ。 ウィンドウ内のメモと保存されたMIDIイベントをインターセプトします。 |
| `place-notes` | `empty-note-clip` | 窓と窓 host-reserved 注意: IDs | `{noteId,startTick,endTick,pitch}` それぞれの新しいノートに。 1つの空、非重複のゲートが付いている有効なメス クリップ。 |
| `edit-note-gates` | `note-selection` | ウィンドウと選択したノート IDs | `{noteId,startTick,endTick}` あるいは `{noteId,delete:true}` 変更されたメモごとに。 ノートIDは、重複したピッチを区別します。 |
| `edit-midi-event-values` | `midi-event-selection` | ウィンドウと選択した保存イベント IDs | `{eventId,before,after}` CC、PC、ピッチ曲げ、チャンネル圧力またはポリフォニック圧力。 位置、種類、住所を保持します。 |

用途 `ostf-score-edit tool-describe` ホストの記述子のため。 保存されるツール記述子のため `TOOL.json`, コール `ostf-score-edit tool-request DB OP --base BASE --track TRACK --clip CLIP --ticks START END --tool-description TOOL.json`. 繰り返し追加 `--new-id`, `--note` あるいは `--event` 対応する編集のため。 編集は必要です `edit-transaction`. 読み取り操作は独自の機能を持ち、書き込みトランザクションを入力することはありません。

返された `request` 文字列は、正確なUTF-8 JSONエンベロープをエンコードします。 再販することなく、そのバイトを送信します。 コンセプト `input` ワークスペースを運ぶ `base`, `selection: {trackId,clipId,startTick,endTick,ids}` そして関連性 `notes` あるいは `midiEvents` 配列と IDs 保存された値. ウィンドウは half-open. A ノート `startTick` そして、 `endTick` 元のゲートを保って下さい。 新しく変更されたゲートは、サポートされたクリップと同様に、ウィンドウ内で収まる必要があります。 元のゲートがウィンドウを交差させ、そのIDが明示的に選択されている場合は、メモが削除される場合があります。

返信ファイルには、 `{requestSha256,changes}`消化器が元の要求を覆うところ、 `changes` コンテンツ 1–64 表の異なる行. ホストは、すべての予約済みノートを供給します IDs. リクエストを返し、それぞれにリクエストを返す 65,536-byte 制限なし. 編集のために、呼出し `preview DB OP REPLY.json` そして、 `apply DB OP REPLY.json` 同じ選択、記述子および基盤を使って。 追加でプレビューを要求します。 `--approve TOKEN`. ホストはトランザクション内のリクエストと候補を返し、検証します。 不一致の要求、ステープルベースまたはステープル MIDI 値の収量 `SDK.STALE_ARTIFACT`. 必須操作、過剰選択、および無効なペイロードフィールドは保存前に拒否されます。 変更されていない候補はUndoのステップを作成しません。 ツールは、このプロトコルを介してパスまたはワークスペースアクセスがありません。

```sh
python -B examples/sdk/tools-editing/check_piano_roll_tools.py sdk/python/src
```

スクリプトは、ホストとツールのプロセスを分離し、選択とリビジョンチェックを行い、すべての5つの編集可能なMIDIイベントタイプ、再オープン後の永続的な出力を検証します。 Python CLI プレビューはスタンドアローンコアをカバーします。 依存症注記 編集、OSTFP編集、ネイティブプラグイン輸送、外部DAW検証は独立した受諾要件を持っています。

<a id="managed-project-sync"></a>
## マネージド・プロジェクト・シンク

TypeScript SDK をビルドした後、リポジトリのルートから実行します。

```sh
npm --prefix sdk/typescript run build
python tools/check_selected_velocity.py --operation sync --no-build-isolation
```

[Python ホスト](../../../../../../examples/sdk/tools-editing/managed_sync.py) · [JavaScript クライアント](../../../../../../examples/sdk/tools-editing/managed-sync-client.mjs) · [API](../../../sdk/python/README.md#managed-project-sync-preview) · [独立したネイティブリファレンス](#verify-the-native-project-sync-binding)

| Revision | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| Host | 開く | スケールの追加 | Undo | Redo | Undo | 新しい編集 |
| Score | A | B | A | B | A | B |

**EN** 開発ホイールは、調和編集時に選択したノートを保持します。 メモを絞り込むと、スケール選択が低下します。 別のJSクライアントは、リビジョン3にスキップし、遅延されたリビジョン2を拒否します。 スコアのバイトが再び一致しても、ホストはリビジョン1を拒否します。 1つのインメモリーUndoレベル。 外的なDAWかディスク回復はテストしませんでした。

**日本語** 開発版wheelでは和声の変更後も選択中の音符を維持し、音符だけに権限を絞るとスケールの選択が外れます。別プロセスのJSクライアントは改訂3を受け取ると遅れて届いた改訂2を拒否します。スコアが元に戻っても改訂1の提案は失効します。Undoはメモリ上の1段階です。外部DAWや保存障害の復旧は対象外です。

**ES** La selección de notas se conserva al editar la armonía. アルリミッタラヴィスタはノタス・セ・ピエデ・ラ・セシオン・デ・エスケーラです。 El Cliente JS rechaza la revisión 2 tardía tras la 3. ラ・レビシオン1カドゥカ・ウンク・コシダン・ロス・バイト。 アンナ・オペラシオン・デ・シャサー・エン・メモリア, 罪 DAW externo ni recuperación en disco.

**中文** 编辑和声后保留所选音符。权限缩小到音符时取消音阶选择。独立 JS 客户端收到修订 3 后拒绝迟到的修订 2。即使内容恢复原样，修订 1 的提案也已过期。仅支持内存中的单步撤销，未验证外部 DAW 或磁盘恢复。

<a id="stored-project-sync"></a>
## ストアド・プロジェクト・シンク

以下を実行します。 [管理されたプロジェクト同期コマンド](#managed-project-sync) 実行する
[SQLite の利用側](../../../../../../examples/sdk/tools-editing/stored_sync.py) インストールされたPython開発ホイールに対して。
[APIと回復ルール](../../../sdk/python/README.md#stored-project-sync-preview) · [レシート参照例](#recover-a-lost-save-response-by-operation-id)

| ストレージのリビジョン | 1 | 2–3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- |
| Writer | Create | その他のウィンドウ | 返信を失った後の再試行 | 取り消し, 返信が失われた | その他のウィンドウ | ホストを再オープン |
| 保存されたスコア | Original | Original | Edited | Original | Edited | Original |

**EN** 競合する保存は、ローカルの編集をメモリに保存します。 バージョンを破棄する前に、両方のバージョンを確認してください。 リビジョン5のレシートの再生はリビジョン6を上書きできません。 未保存の編集は、セッションを閉じることができません。

**日本語** 保存が競合しても編集中のスコアはメモリに残ります。破棄する前に両方の内容を確認してください。改訂5の保存結果を再照会しても改訂6は上書きされません。未保存の編集はセッションを閉じると失われます。

**ES** ウン・コンチェルバ・ラ・エリシオン・ローカル・エン・メモリア。 アンバサダーバージョンのAntes de descartarlaを見直します。 コンサルター・エル・レシボ・デ・ラ・レビシオン 5 ノーソブレーション・ラ 6. 罪を犯す罪のガードル・セピエデン・アル・サーラー・ラ・セシオンを失って下さい。

**中文** 保存冲突时，本地编辑保留在内存中。放弃前请核对双方版本。重查修订 5 的保存回执不会覆盖修订 6。关闭会话后未保存的编辑将丢失。
