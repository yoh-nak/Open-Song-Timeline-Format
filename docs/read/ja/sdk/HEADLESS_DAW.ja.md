# 画面を持たないDAW機能とピアノロール編集

[![English](../../../images/nav/lang-en.svg)](../../en/sdk/HEADLESS_DAW.ja.md) [![日本語](../../../images/nav/lang-ja.svg)](HEADLESS_DAW.ja.md) [![Español](../../../images/nav/lang-es.svg)](../../es/sdk/HEADLESS_DAW.ja.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/sdk/HEADLESS_DAW.ja.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../sdk/HEADLESS_DAW.ja.md)


DAWのピアノロール、OSTF Tool、編集画面を持つインストラメント、外部スクリプトは、同じCoreスコアのノートIDとMIDIイベントIDを使えます。DAWは画面と操作方法を選び、SDKはデータの読取、変更候補の作成、検証を担当します。ホストが書込み権限、プロジェクトの改訂、保存、Undoを管理します。

## DAWの操作と保存先

| DAWの操作 | Coreの保存先 | SDKで使える範囲 |
|---|---|---|
| ピアノロールの範囲表示 | `tracks[].clips[].notes[]` | Pythonの `read_core_note_window` で音高と元の発音区間を参照 |
| ノートの入力 | `notes[].start`、`duration`、`pitch` | Pythonの `stage_core_note_placements` で空のメロディークリップへの入力をプレビュー |
| ノートの移動・長さ変更・削除 | `notes[].start`、`duration`、ノートID | Pythonの `stage_core_note_edits` で、単体Core 6.0.0の直接ノートを編集するプレビュー |
| 発音ベロシティ編集・ノート分割 | `notes[].velocity`、`notes[]` | Python・TypeScriptの Editing Profile r1。選択ノートを照合して候補を作成 |
| CC | `midiEvents[]` の `controlChange` | コントローラー番号を維持し、値 0～127 を編集 |
| PC | `programChange.program` | プログラム番号 0～127。Bank SelectのCC 0とCC 32との組合せはホストがプレビューで確認 |
| ベンド | `pitchBend.value14` | 0～16383、中心は8192。セントへの換算は音源側のベンドレンジに従う |
| アフタータッチ | `channelPressure.value`、`polyPressure.value` | 値 0～127。チャンネル単位とキー単位を区別し、既存の `targetNoteId` は保持 |

後半4行はPythonの `read_core_midi_event_window` で参照し、`stage_core_midi_event_values` のプレビューで既存イベントの値を編集します。イベントの `start` はクリップ相対Tickです。APIの選択範囲はスコア上の Source Tick の半開区間 `[start, end)` で指定します。反復展開後の再生位置や音声フレームは、再生を受け持つホストが別に解決します。

## 順番に検証できる編集経路

```mermaid
flowchart LR
  A["DAWのピアノロール / OSTF Tool / プラグイン / 外部スクリプト"] --> B["ホストが選択・権限・改訂を確定"]
  B --> C["SDKでノートとMIDIイベントを参照"]
  C --> D["IDと変更前後の値で提案"]
  D --> E["SDKが検査し保存候補を生成"]
  E --> F["ホストでプレビュー・確定・Undo"]
  F --> G["再読込して結果を照合"]
  G --> H["必要な次の操作を選ぶ"]
  H --> C
```

Toolsやプラグインで上図の提案を渡すには、対象操作の対応をホストと相手の双方で確認し、プロジェクトID、改訂、Track・Clip ID、選択イベントIDをホスト側で固定します。ノートのベロシティ編集・分割には既存のEditing Profile r1を使えます。MIDIイベント値のPython編集は今回のSDKプレビューで、Toolsの接続契約とは独立して実行できます。共通Transportでこの編集を公開する際は、専用の操作IDと改訂を追加し、対応を明示した接続でのみ有効にします。プラグインのリアルタイムMIDI入出力やパラメーター操作には、別の能力と適合試験が必要です。

接続仕様の草案では、操作 `edit-midi-event-values` と対象 `midi-event-selection` を交渉し、既存の提案Transportを使います。ホストが選択と改訂を既存の編集セッションに結び付けます。ツールから受ける変更行は、たとえば次の形です。

```json
[
  {"eventId": "expression-1", "before": 48, "after": 80},
  {"eventId": "bend-1", "before": 8192, "after": 10240}
]
```

ホストは行の重複、範囲外のID、改訂の変化を検査し、選択を返した時点のスコアに対して候補を作ります。検証済みの候補は同じ改訂への1回のトランザクションとして確定し、Undo後も新しい改訂を通知します。上記の操作IDと対象IDは草案です。参照例は既存の機能交渉と共通の提案エンベロープを再利用し、同一プロセス内の試験用Toolを呼びます。

### 画面なしで再現する

リポジトリのルートで以下を実行します。参照例がCC、PC、ベンド、チャンネル・ポリ両方のアフタータッチを更新し、保存・再読込・Undoと拒否ケースを確認します。

```sh
python -B examples/sdk/tools-editing/check_headless_midi_edit.py sdk/python/src
```

[実行できる参照例](../../../../examples/sdk/tools-editing/check_headless_midi_edit.py) · [APIリファレンス](API_REFERENCE.md#stage-existing-core-midi-event-values) · [機能別の成熟度](../../../../sdk/features/maturity.ja.md#area-midi-editing) · [Editing Profileの参照実装](../examples/sdk/tools-editing/README.md)

<a id="direct-note-edits"></a>

### ノートの移動・長さ変更・削除

`stage_core_note_edits` にはレビュー済みのSHA-256、Track・Clip ID、ホストの選択ノートID、変更内容を渡します。変更はノートIDをキーにし、移動と長さ変更は `(開始, 終了)` のSource Tick、削除は `None` で指定します。終了Tickは発音区間に含みません。新しい区間は同じクリップと曲の範囲に収めます。

SDKは1クリップの最大64ノートを検査し、変更候補を返します。残すノートのID、音高、ベロシティ、順序を保持します。たとえば同じ音高が重なるノートも、IDで別々に編集できます。歌詞、MIDIイベント、スケール、Take・Comp、演奏計画やその他の未対応な参照を含むスコアは拒否します。ホストが候補を確認し、保存とUndoを管理します。

```sh
python -B examples/sdk/tools-editing/check_direct_note_edits.py sdk/python/src
```

[ノート編集API](API_REFERENCE.md#stage-direct-core-note-edits) · [再現試験](../../../../examples/sdk/tools-editing/check_direct_note_edits.py)

### 次の実装と受入条件

1. 同じ入力と拒否条件をTypeScriptでも再現し、草案を実際のTools接続で検証する。独立した2つのホストで確定・再読込・Undoの結果を比較する。
2. ノート編集をTypeScriptで再現し、歌詞やノート単位の表現、TakeやCompを保持できる範囲を検証する。MIDIイベントの追加・移動・削除も個別に検証する。
3. OSTFPの確定では付属文書と素材への影響を再検査し、変更した参照とダイジェストを整合させる。再生やレンダーは保存結果とは別に検証する。

操作ごとに参照、候補作成、保存・Undo、ホスト接続、実時間動作の証拠を機能カタログに記録します。画面がなくても同じ条件で繰り返し試験できるため、DAWやToolで見つかった不一致をSDKの回帰試験に戻せます。

<a id="piano-roll-tools"></a>

## OSTF Toolsからピアノロールを操作する

Python SDKの `ostf-score-edit` は、Toolsの記述子から操作を合意し、指定した単体Coreの1クリップの範囲を渡します。ノートと保存済みMIDIの参照、空クリップへのノート入力、選択ノートの移動・長さ変更・削除、既存のCC・PC・ピッチベンド・チャンネル／ポリフォニックアフタータッチの値変更を利用できます。

Toolから返るのは編集提案です。ホストは選択ID、ソースTick、スコアの版を照合し、確認された提案を保存します。保存済みの原本へ戻すUndoもホストが管理します。利用できる範囲はPythonのプレビューです。

[操作ID・JSON形式・動作確認手順](../examples/sdk/tools-editing/README.md#piano-roll-tools)
