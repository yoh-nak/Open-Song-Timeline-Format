<a id="ostf-tools-editing-interoperability"></a>
# OSTF ToolsのDAW間編集互換仕様

[![English](../../../../images/nav/lang-en.svg)](../../../en/spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md) [![日本語](../../../../images/nav/lang-ja.svg)](OSTF_TOOLS_EDITING_PROFILE.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)



**開発仕様。** DAWとツール向けにOSTF Tools編集プロファイル改訂1を定めます。既存の [OSTF ツール プロジェクト](OSTF_TOOLS_DRAFT.ja.md)を拡張します。公開済みのOSTF 6.0.0 CoreとOSTFPのスキーマや識別子は従来どおりです。

<a id="what-a-daw-promises"></a>
## DAWが保証すること

編集プロファイルへの適合を表明するDAWは、以下の必須操作をすべて実装し、適合するツールが提供する操作を対象プロジェクトに適用できる必要があります。ツールは1つ以上の操作を実装し、対応操作を宣言します。DAWは共通SDKでも独立した実装でも契約を満たせます。OSTFファイルの読み書きへの対応は、編集プロファイルへの適合とは別です。

適合する2つのDAWは、同じプロジェクト、選択、ツールの版と設定で同じ意味の入力をツールに渡し、同じ有効な提案から同等の編集を確定します。結果は保存・再読込後も維持します。選択、権限、確定、Undoはホストが管理します。画面、内部トラック構造、発行したID、シリアライズ方法は、下記の同等性を満たす範囲で異なってもかまいません。

```mermaid
flowchart LR
  a["DAW A: Score + selection"] --> input["Same OSTF editing input"]
  b["DAW B: Score + selection"] --> input
  input --> tool["OSTF Tool"]
  tool --> proposal["Same edit proposal"]
  proposal --> ca["DAW A: validate and commit"]
  proposal --> cb["DAW B: validate and commit"]
  ca --> result["Equivalent saved musical edit"]
  cb --> result
```

複数のToolで表示・参照データを同期するには、 [Project Syncの開発仕様](OSTF_TOOLS_PROJECT_SYNC.md).

<a id="required-operations"></a>
## 必須の編集操作

両ホストとも単体Core 6.0.0と、OSTFP Manifest 2.0.0に含まれるCore 6.0.0を扱います。必須範囲は単体スコアまたはスコアだけを含むパッケージで、選択した1クリップに直接格納された有音程ノート、または指定した和声範囲です。試験用パッケージには編集対象外のトラックやノートも含められます。依存を解決・保持できるホストは、付随文書、有効なTake、Comp出力にも対応できます。非対応の場合はプロジェクトを保持し、理由を示します。

| Operation | Target | ホスト入力と保存結果 |
|---|---|---|
| `edit-note-velocity` | `note-selection` | 選択ノートのIDと現在のアタックベロシティを渡します。未設定はJSONのnullです。提案されたアタックベロシティだけを変更し、その他の値は保持します。 |
| `split-notes` | `note-selection` | 選択ノートのIDと終端を含まないScore Tick区間を渡します。返された発音をクリップ相対の位置と長さに変換します。ピッチと有効状態を維持します。最初の発音には元のノートIDを残し、後続の発音には一意のIDを予約します。発音の提案がないノートは保持します。 |
| `edit-scale` | `harmony-range` | スコアのPPQ、終端を含まない書き込み範囲、その範囲に交差するChordとScaleを保存順で渡します。書き込み範囲に収まり、重複がないと検証したScaleの追加を適用します。既存の宣言は置換・削除しません。 |

画面上の選択を特定の文書・Track・Clip・直接格納されたNoteのID、または和声範囲に対応付けます。候補が複数なら対象を一意に指定します。元スコアのtickとPPQを使います。繰り返し展開後の再生位置、秒数、機器のMIDIチャンネル、画面の行番号は編集対象の識別に使いません。選択ノートは元のClip内の順で渡し、クリック順に応じて要求を変えません。

<a id="shared-request-and-edit-transaction"></a>
## 共通要求と編集トランザクション

1. **対応操作を合意する。** 操作記述子を交換し、改訂1の共通提案形式を使います。他の改訂も実装している場合でも、このプロファイルでは改訂1を宣言し照合します。ホスト機能 `edit-transaction`を必須とします。既存の `revision`, `operation`, `target` そして、 `input` を使い、操作ごとの入出力形式に従います。搬送方式は独立しており、VST3草案では *IToolProposal* に対応します。方式ごとの発見とパッケージングは別途扱います。旧来の操作別インターフェースも共通経路と並行してサポートできます。
2. **編集案を受け取る。** 要求を、取得した選択と正確なプロジェクト改訂に結び付けます。サイズ照会と本文取得が分かれる場合は同じ設定と入力を使います。適合するツールは同じ設定と同等の入力から同じ意味の編集を提案します。DAWの製品名、クリック順、ホスト固有の状態に依存してはなりません。乱数を使うツールは再現できる設定の中で乱数を制御します。ツールは提案を返し、書き込み権限はホストが持ちます。
3. **提案を検証する。** 操作、ペイロード、所有者、選択、範囲、変更前の値を検査します。ID重複や競合など操作ごとの規則を適用します。古い改訂、未知の必須機能、安全に更新できない参照、選択外の変更は拒否します。不正な提案は部分適用しません。提案の拒否や結果に変更がない場合は、編集もUndo項目も作成しません。
4. **確定して保存する。** 一括確定の直前に改訂を再確認します。同じ意味の変更を実際のCoreスコアに保存します。OSTFPではManifestのスコア識別情報と影響を受ける対応済みの束縛を同じ確定で更新し、未変更の内包ファイルのバイト列は保持します。再読込時はツールに再提案させず、保存した編集結果を復元します。保存に失敗した場合は元のプロジェクトを保持します。
5. **Undoする。** 1回のUndoで、影響を受けた束縛を含む編集全体を直前の保存状態へ戻します。Redoに対応する場合は新たな提案を求めずに確定結果を復元します。キャンセル、不正な提案、古い要求ではデータとUndo履歴を保持します。

<a id="using-the-sdk-from-a-daw"></a>
### DAWにSDKを組み込む

DAWの選択から入力を作り、SDKで共通要求に組み立てます。ツールの応答から得た提案を、範囲付きのCoreまたはOSTFPの書き込みに渡します。DAWは取得した改訂に対して保存候補を確定し、Undoに接続します。内部のトラック構造が異なるDAWでも同じ流れです。

| 目的 | タイトル / JavaScript | Python |
|---|---|---|
| 合意した編集要求を作る | `encodeDraftToolProposalRequest` | `encode_draft_tool_proposal_request` |
| ベロシティ変更の提案を適用する | `writeDraftCoreNoteVelocities` / `writeOstfpNoteVelocities` | `write_draft_core_note_velocities` / `write_ostfp_note_velocities` |
| ノート分割の提案を適用する | `writeDraftCoreNoteSplits` / `writeOstfpNoteSplits` | `write_draft_core_note_splits` / `write_ostfp_note_splits` |
| スケールの提案を適用する | `writeDraftCoreScaleAdditions` / `writeOstfpScaleAdditions` | `write_draft_core_scale_additions` / `write_ostfp_scale_additions` |

各書き込みAPIの対応範囲は [SDK API 参照](../../sdk/API_REFERENCE.md).

<a id="vst3-proposal-results-and-host-persistence"></a>
### VST3の提案結果とホストでの保存

共通VST3提案インターフェースで提案なしと判断できるのは、サイズ照会でツールが辞退したときだけです。インターフェース照会の失敗、サイズ照会成功後のコピー失敗、コピーした長さの不一致は搬送エラーです。いずれの場合もホストはプロジェクトを保持します。共通呼び出しの辞退や失敗を理由に、旧来の操作別インターフェースを使って同じ編集を再試行してはいけません。

共用プロジェクトストレージを使うホストは、想定した改訂との照合と置換を一括で行います。編集済みファイル全体を事前に準備してもかまいません。Undoでは、確定済みの改訂を確認してから直前の状態を復元し、新しい編集を上書きしないようにします。照合に失敗した場合は現在の改訂を保持します。

<a id="what-must-match-across-daws"></a>
## DAW間で一致すべき編集結果

確定後と再読込後のCoreを比較します。同じ既存IDのノートの位置、長さ、ピッチ、ベロシティ、有効状態と、追加したスケールのID、区間、主音、音程間隔が一致する必要があります。分割で発行する新規IDは、既存IDが最初の発音に残り、新規ID同士を1対1に対応させて参照をすべて保てる場合に異なってもかまいません。編集対象外の音楽データと、未変更のパッケージ内ファイルのバイトも照合します。ZIPの圧縮、JSONの空白、画面表示は比較の対象外です。再生音は音源とレンダリング環境に依存します。

対象の [ベロシティの試験例](../../../../../sdk/fixtures/tool-velocity-core-cases.json) では、値60を70に変え、未設定だったノートに50を加えます。 [ノート分割の試験例](../../../../../sdk/fixtures/tool-note-split-cases.json) では、1つのノートを間隔の空いた2つの発音に分け、選択中の別のノートを保持します。両ホストには同じ入力、設定、ツールのビルドを使います。

<a id="conformance-and-rollout"></a>
## 適合条件と採用手順

適合を表明する前に、独立した2つのDAWまたは試験ホストで同じツールのビルドを使い、全必須操作を規定範囲と両形式で検証します。確定・再読込・Undo・変更なしの提案に加え、古い改訂、競合、選択外編集の拒否を確かめます。非対応の操作が適用可能として提示されないことを確認します。ホスト、ツール、使用したSDK、対象版と結果を記録します。発見や呼び出しに加え、変更後の実際のスコアを照合します。

対象の [2ホストでの参照試験](../../examples/sdk/tools-editing/README.md) では、JavaScriptとPythonの各SDKを使い、要求の準備、検証、確定、再読込、Undoを別々に実装しています。両ホストは改訂1の共通提案契約で同じ試験用Toolを実行します。JSONオブジェクトのキー順や空白は結果の同等性に影響しません。配列の順序には意味があります。スケールの応答には1件以上の追加が必要なので、追加がない場合は搬送経路で提案なしを返します。

Windowsの参照試験では、実VST3の共通提案IIDを使います。JavaScriptホストはローカルファイル、Pythonホストは改訂を照合するSQLiteストレージを使います。両者で同じ保存結果を確認し、Undoで元のバイト列を復元します。今回の入力はスコアのみです。実製品のDAWへの組み込みと、より多くのプロジェクト依存を扱う場合は別途検証が必要です。既存のインターフェースと公開済みのプロジェクトのバイト列は維持します。

<a id="independent-daw-integration-evidence"></a>
### 独立DAWの検証記録

独立DAWでの適合を示すには、そのDAWのプロジェクトモデル、実際の保存・再読込、Undo履歴に接続したアダプターで試験します。これらの操作は自動化できます。参照ホストで実際の操作を代用した結果は実DAWの適合証拠に使えません。参照ホストを折り返す試験は、試験用インターフェースの確認に使います。

対象のプロジェクトとToolのビルド識別情報、要求と提案の観測、保存と再読込の結果、Undo件数を保管します。組み込み試験の合格は実行した操作と入力範囲に適用します。不正な提案や選択外の提案、DAWが追加対応を表明する依存関係は別のケースでも検査します。 [外部ホストの試験手順](../../examples/sdk/tools-editing/README.md#run-a-third-party-host-adapter).
