<a id="inspect-draft-track-freeze-declarations"></a>
# トラックのフリーズ状態を調べる（草案）

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/track-freeze/README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](README.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/examples/sdk/track-freeze/README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/track-freeze/README.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../../examples/sdk/track-freeze/README.md)



DAWでプロジェクトを開くと、保存時にフリーズされていたチャンネルを表示し、スコアの変更やレンダー宣言の欠落を説明できます。この例では草案形式のProduction JSONを使い、公開形式のミキサー例から有効なスコアのダイジェストを読み取ります。

```mermaid
flowchart LR
    Score["Active Score bytes"] --> Digest["SHA-256"]
    Production["Production JSON with trackFreezes"] --> Check["Inspect draft freeze declarations"]
    Digest --> Check
    Check --> State["Channel, render ID, end tick and issues"]
```

`npm --prefix sdk/typescript run build` でビルドし、`node examples/sdk/track-freeze/inspect.mjs` を実行します。Python SDKをインストールするか、`sdk/python/src` を `PYTHONPATH` に設定して、リポジトリのルートから以下を実行します。

```python
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
from ostf_sdk import inspect_draft_track_freezes

with ZipFile("examples/sdk/mixer-sends/two-sends.ostfp") as package:
    active_digest = sha256(package.read("score.ostf")).hexdigest()
production = Path("examples/sdk/track-freeze/production.draft.json").read_bytes()
inspection = inspect_draft_track_freezes(production, 65_536, active_digest)
print([(record.channel_id, record.end_tick, record.issues) for record in inspection.records])
# [('lead', 3840, ())]
```

この例はフリーズ宣言の検査に既存の録音素材のメタデータを使います。再生前にホストはManifestからレンダー素材をたどり、音声と長さを検証します。

| 問題 | 意味 |
|---|---|
| `stale-score` | フリーズに記録したダイジェストか、Productionが参照するスコアのダイジェストが、指定したスコアのSHA-256と一致しません。 |
| `missing-channel` または `ambiguous-channel` | 対象をProductionのチャンネル1つに絞れません。 |
| `ineligible-channel` | 対象が対応するトラック種別に含まれないか、正のチャンネル数が宣言されていません。 |
| `missing-render-asset` または `ambiguous-render-asset` | レンダーIDからProductionの素材宣言を1つに絞れません。 |
| `invalid-render-declaration` | 宣言に `audioSource` の用途、有効なダイジェスト、または正のチャンネル数・サンプルレート・フレーム数のいずれかが欠けています。 |
| `channel-count-mismatch` | ミキサーチャンネルとレンダー素材が宣言する音声チャンネル数が異なります。 |

TypeScriptをビルドし、Python SDKを利用できる状態で `python examples/sdk/track-freeze/check.py` を実行すると、両SDKに共通のケースを照合できます。[仕様草案](../../../spec/6.0/TRACK_FREEZE_DRAFT.md)

<a id="check-an-embedded-render"></a>
## パッケージ内のレンダーを検証する

```mermaid
flowchart LR
    Project["Draft OSTFP"] --> Binding["Manifest productionAsset binding"]
    Binding --> Wav["Embedded WAVE frame count"]
    Project --> Tempo["Saved tempo and exclusive endTick"]
    Tempo --> Frames["Exact duration × native rate, rounded up"]
    Wav --> Compare["Compare actual and expected frames"]
    Frames --> Compare
```

JavaScriptの `inspectDraftOstfpTrackFreezes(archive, limits)` またはPythonの `inspect_draft_ostfp_track_freezes(archive, limits)` にZIPを渡します。結果には `productionPath` / `production_path`、元のZIP、フリーズごとの宣言とレンダーの問題が入ります。`python examples/sdk/track-freeze/check-bound.py` は、実際のWAVを含む草案形式のZIPを作り、両SDKを比較します。試験区間では128 BPM・960 PPQの3,840 tickが、12 kHzで22,500フレームに相当します。128.001 BPMでも端数を切り上げると22,500フレームです。

| レンダーの問題 | 意味 |
|---|---|
| `unbound-render` | Productionの対象レンダーIDに対応する明示的なManifestのバインディングがありません。 |
| `unsupported-pcm` | ファイルのバイト列が、対応する整数PCM WAVEの範囲に入りません。 |
| `pcm-declaration-mismatch` | 実際のチャンネル数、サンプルレート、フレーム数のいずれかがProductionの宣言と異なります。 |
| `timing-unavailable` | 保存されたタイミングから、この検査の範囲で対象区間を求められません。 |
| `render-length-mismatch` | 実際のフレーム数が、レンダーのサンプルレートで換算して切り上げた長さと異なります。 |

草案APIは、対応する宣言が検査を通過してからレンダーの結果を返します。ZIPが不正かメンバーのハッシュが一致しない場合は、パッケージ検査の段階で失敗します。通常のパッケージ読込には公開済みの構造を使います。

<a id="stage-a-render-for-conditional-save"></a>
## レンダーの条件付き保存候補を作る

```mermaid
flowchart LR
    Current["Current OSTFP bytes"] --> Verify["Check render input SHA-256, channel and duration"]
    Render["Host-rendered pre-mixer WAVE"] --> Verify
    Source["Bound original asset, frame window, fades and supported PCM metadata"] --> Verify
    Verify --> Candidate["One draft ZIP with WAV, Manifest binding and freeze record"]
    Candidate --> Host["Host saves conditionally against the original ZIP"]
```

JavaScriptでは `stageDraftTrackFreeze(source, limits, { channelId, renderAssetId, endTick, inputProjectSha256 }, render)` を呼び出します。Pythonでは以下のとおりです。

```python
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
from ostf_sdk import OstfpLimits, stage_draft_track_freeze

path = Path("examples/sdk/mixer-sends/two-sends.ostfp")
source = path.read_bytes()
with ZipFile(path) as package:
    test_render = package.read("assets/phrase.wav")
staged = stage_draft_track_freeze(
    source, OstfpLimits(max_archive_bytes=200_000, max_members=16, max_expanded_bytes=200_000),
    test_render, channel_id="source", render_asset_id="source-freeze", end_tick=3840,
    input_project_sha256=sha256(source).hexdigest(),
)
print(staged.freeze.expected_frame_count)  # 22500
```

この例では既存の試験用WAVで保存候補を作ります。実際の制作ではホストがミキサー入力前の音声をレンダーして渡します。IDにはASCII英数字、アンダースコア、ハイフンを使います。初回のフリーズ候補を作れるのは、演奏プラン、テイクグループ、サイドチェーン経路、Audio Modelが保存されていない直線再生のプロジェクトです。終了位置は選択チャンネルのクリップとオーディオリージョンをすべて含む必要があります。ホストはレンダー結果と元の再生経路の依存関係を検証し、条件付き保存とUndoの登録を行います。

2つの候補作成操作は、元のオーディオリージョンの `sourceStartFrame` と `sourceFrameCount` の合計が素材の宣言する `frameCount` を超える場合、またはフェードがリージョンの長さを超える場合に拒否します。たとえば22,500フレームの素材はフレーム0から22,500フレームを使えます。開始位置をフレーム1にずらすと最大22,499フレームです。素材の範囲を超える場合は候補ZIPを返す前に拒否します。

元の素材が対応する整数PCM WAVEの場合、両方の操作は保存されたフレーム数、サンプルレート、チャンネル数を特定済みの素材のバイト列と照合します。実際には22,500フレームのWAVに22,501フレームを宣言すると、リージョンが宣言の範囲内でも拒否されます。対応範囲外の素材はホストがデコードできることを確認します。

<a id="portable-dsp-dependencies"></a>
### Portable DSPの依存関係

```mermaid
flowchart LR
    Controls["Saved flags and step automation"] --> Slot["Device active during the checked interval"]
    Slot --> Graph["Mapped graph and channel slot"]
    Graph --> Input["Resolve required graph resources"]
    Input --> Change["Stage the freeze or unfreeze in Production"]
    Change --> Pin["Update the DSP document's Production SHA-256"]
    Pin --> Manifest["Update both document digests in Manifest"]
```

SDKは対象区間中のどこかで有効かつバイパスがオフになるデバイスを検査します。保存済みのフラグと、真偽値の `deviceControl` ステップオートメーションを合わせて評価します。tick 0のポイントは保存済みフラグより優先され、同じtickのポイントは同時に適用されます。対象チャンネルで有効なPortable DSPデバイスは、グラフを解決できない場合、スロットの対応が不正な場合、またはグラフのリソースが不足している場合に候補を作れません。必要な係数ファイルには、対応するリソース宣言とManifestのバインディングが必要です。有効なネイティブデバイスで状態素材が宣言されている場合も、対応するバインディングが必要です。

フリーズは `[0, endTick)` を検査します。解除は元の再生タイムライン全体を検査します。正の長さが保存されていなければ、記録済みの制御ポイントをすべて調べます。試験では係数が欠けているデバイスがtick 3840で有効になります。3840で終わるフリーズの候補は作れます。元の再生はその先も続くため、解除ではその係数が必要です。

Productionを変更すると、SDKはPortable DSP文書にあるProductionのダイジェスト参照と、Manifestにある2文書のダイジェストを更新します。グラフ定義と係数のバイト列は維持されます。実際のレンダーとデバイスの実行確認はホストが行います。

`python examples/sdk/track-freeze/check-stage.py` を実行すると、JavaScriptとPythonが作る候補ZIPをバイト単位で比較できます。試験用のMIDIレンダーには合成したPCMを使います。

<a id="replace-a-saved-freeze-render"></a>
## 保存済みのフリーズレンダーを差し替える

```mermaid
flowchart LR
    Current["Current frozen OSTFP and its SHA-256"] --> Stage["Stage a replacement for one channel"]
    Render["New pre-fader WAVE"] --> Stage
    Stage --> Next["Candidate selects the new WAVE"]
    Stage --> Keep["Retain the old WAVE, source and other freezes"]
    Next --> Save["Host compares current ZIP and saves once"]
```

フリーズ済みチャンネルには `stageDraftTrackRerender(source, limits, request, render)` または `stage_draft_track_rerender(source, limits, render, *, channel_id, render_asset_id, end_tick, input_project_sha256)` を使います。現在のプロジェクトから元の音源とデバイスチェインをたどり、初回と同じプリフェーダー位置で再レンダーします。フリーズ済みZIPのSHA-256と新しいレンダー素材IDを渡します。

```python
from ostf_sdk import stage_draft_track_rerender

current = staged.output.copy_bytes()
replacement = stage_draft_track_rerender(
    current, OstfpLimits(max_archive_bytes=200_000, max_members=16, max_expanded_bytes=200_000),
    test_render, channel_id="source", render_asset_id="source-freeze-2", end_tick=3840,
    input_project_sha256=sha256(current).hexdigest(),
)
print(replacement.freeze.declaration.render_asset_id)  # source-freeze-2
```

単体で動くこの例は、フリーズ例の試験用PCMを再利用します。実際のホストは新たにレンダーしたWAVEを渡します。候補はフリーズ記録1件を配列内の元の位置で差し替え、新しいWAVEへのバインディングを追加します。旧WAVEとそのバインディング、現在のミキサー設定、他のフリーズは保持します。ZIPとメンバーのハッシュが有効で、元の再生入力を解決できれば、以前のWAVEをデコードできない場合でも差し替えられます。候補を1回の条件付き保存と1回のUndoで扱います。

<a id="stage-an-unfreeze"></a>
## フリーズ解除の候補を作る

```mermaid
flowchart LR
    Saved["Frozen OSTFP with current mixer settings"] --> Review["Check current ZIP digest and saved live inputs"]
    Review --> Candidate["Remove only the selected freeze record"]
    Candidate --> Host["Apply through the host's conditional Save"]
    Candidate --> Retained["Keep render WAV, bindings and other freezes"]
```

現在保存されているアーカイブを `stageDraftTrackUnfreeze(source, limits, channelId, expectedProjectSha256)` に渡します。上のPythonの例に続ける場合は、以下を使います。

```python
from ostf_sdk import stage_draft_track_unfreeze

frozen = staged.output.copy_bytes()
restored = stage_draft_track_unfreeze(
    frozen, OstfpLimits(max_archive_bytes=200_000, max_members=16, max_expanded_bytes=200_000),
    channel_id="source", expected_project_sha256=sha256(frozen).hexdigest(),
)
print(restored.removed.channel_id)  # source
```

照合には確認済みの最新ZIPのダイジェストを使うため、フリーズ後のミキサー編集を維持できます。最後の記録を削除すると、結果から任意の `trackFreezes` フィールド全体がなくなります。レンダーへのManifestのバインディングは保持します。すでにライブ再生のチャンネルでは入力をそのまま返し、削除済みの記録は返しません。適用前に、ホストは元の音源とデバイスチェインを実行できることを確認します。

`check-stage.py` は、1件だけ解除して他の記録を保持すること、元の音声がなければ解除を拒否すること、保存済みレンダーがデコード不能でも解除時に素材を保持できることも検証します。

<a id="unfreeze-all-tracks-in-one-save"></a>
## 1回の保存で全トラックのフリーズを解除する

```mermaid
flowchart LR
    Input["Current frozen OSTFP"] --> Check["Check the original inputs of every frozen track"]
    Check --> Candidate["One candidate ZIP with all freeze records removed"]
    Check --> Failure["A required input is missing: keep the current ZIP"]
    Candidate --> Save["Host's conditional Save and one Undo step"]
```

`stageDraftTrackUnfreezeAll(source, limits, expectedProjectSha256)` または対応するPython APIで、保存済みの全フリーズを一括解除します。候補は旧レンダーWAVと現在のミキサー設定を保持し、記録を消去すると `trackFreezes` フィールドを削除します。記録が初めからなければ、候補は元のZIPとバイト単位で一致し、削除した記録の一覧は空です。

```python
from ostf_sdk import stage_draft_track_unfreeze_all

current = staged.output.copy_bytes()
all_live = stage_draft_track_unfreeze_all(
    current, OstfpLimits(max_archive_bytes=200_000, max_members=16, max_expanded_bytes=200_000),
    expected_project_sha256=sha256(current).hexdigest(),
)
print([row.channel_id for row in all_live.removed])  # ['source'] in the fixture
```

`check-stage.py` は同一プロジェクト内のMIDIとオーディオをフリーズして、両SDKが同じZIPを返し、古いWAVと後続のミキサー編集を保持することを確認します。1トラックでも元の入力を使えなければ、全トラックの解除候補は返りません。ホストはライブ再生の可否を確認し、候補を1回のトランザクションで保存します。

<a id="save-and-undo-in-a-reference-host"></a>
## 参照ホストで保存とUndoを検証する

```mermaid
flowchart LR
    Edit["Confirm freeze or unfreeze"] --> Stage["Stage complete OSTFP"]
    Stage --> Save["Compare SQLite checkpoint revision and save"]
    Save --> Reopen["Reopen through another connection"]
    Reopen --> Select["Read either the original or the frozen pre-fader input"]
    Save --> Undo["Undo restores the preceding ZIP"]
```

TypeScriptをビルドし、Python SDKを利用できる状態で `python examples/sdk/track-freeze/check-host.py` を実行します。Node.jsとPythonの参照ホストは一時SQLiteプロジェクトを開き、`ExternalOstfSession` から草案の操作を適用します。保存のたびに別接続で保存済みOSTFPと確定記録を読み取ります。フリーズ中にゲインを変更し、別の書き込み側が先に保存する競合を起こします。解除の失敗時に確定記録は作られず、先に保存されたプロジェクトを維持します。明示的な再読込後は先に保存されたゲインを保持して解除します。1回のUndoでフリーズ済みZIPを完全に復元します。

参照ホストの音声経路は `two-sends.ostfp` の単一リージョンを使います。試験用レンダーは同じフレームに異なるPCMサンプルを持ちます。ミキサーに入る前に入力を1つ選び、各段階のサンプル、選択素材、保存ゲインを記録します。両ホストで観測値と保存ZIPのダイジェストを照合します。この試験では保存済みの音声素材を使い、実DAWでの再生とプラグインの実レンダーは別に検証します。

<a id="save-all-track-unfreeze-and-undo-it"></a>
### 全トラックのフリーズ解除を保存しUndoする

```mermaid
flowchart LR
    Both["MIDI and audio both frozen"] --> Stage["Stage all-track unfreeze as one revision"]
    Stage --> Conflict["Competing fader Save keeps both frozen"]
    Conflict --> Retry["Reload and apply to the current ZIP"]
    Retry --> Save["One Save: both tracks live"]
    Save --> Undo["One Undo: both tracks frozen again"]
    Undo --> Redo["One Redo: both tracks live again"]
```

参照ホストではオーディオチャンネルがフリーズ済みの状態で、MIDIチャンネルにも試験用WAVを追加します。両方の解除をプロジェクトの1改訂として公開します。保存前に別のSQLite接続で読むと、保存済みの2件のフリーズが見えます。先にフェーダー変更が保存されると、一括解除の保存は失敗し確定記録も作られません。再読込後は以前のZIPダイジェストを拒否し、先に保存されたプロジェクトのダイジェストを受け付けます。

保存が成功するとストレージの改訂が1つ進みます。公開仕様の読込機能でOSTFPを開き直すと両トラックがライブ再生に戻り、保持された2つのWAVを参照できます。Undoはフリーズ記録を2件含む競合側のZIPを完全に復元し、Redoは両トラックがライブ再生のZIPを完全に復元します。JavaScriptとPythonは、一括解除の新規4件を含む保存チェックポイント16件を比較します。

<a id="save-a-replacement-and-undo-it"></a>
### 差し替えを保存しUndoする

```mermaid
flowchart LR
    Old["Saved freeze with its original WAV"] --> Stage["Stage a replacement using the current ZIP digest"]
    Stage --> Conflict["Competing fader Save wins"]
    Conflict --> Reload["Reload winner; refuse the old render digest"]
    Reload --> Save["Stage from the current ZIP and save once"]
    Save --> Reopen["Reopen and select the new WAV"]
    Reopen --> Undo["Undo restores the original WAV selection"]
    Undo --> Redo["Redo restores the replacement ZIP"]
```

参照試験では差し替え候補を作る間に、別接続がフェーダー変更を保存します。差し替えの保存は競合に負け、確定記録は作られません。再読込後も以前のZIPダイジェストを持つ提案は拒否されます。次の提案に再読込後のダイジェストを使うと、改訂が1つ公開されます。ホストが条件付き保存するまでは、別接続からは先に保存されたプロジェクトが見えます。

保存済みプロジェクトを開き直すと、先に確定したフェーダー値と両WAVのバインディングを維持したまま、プリフェーダーで新しいWAVを選びます。試験素材の同じフレームに正負が反対のサンプルを入れて、選ばれた入力を識別します。UndoとRedoはそれぞれ操作前と操作後のZIPを完全に復元します。

<a id="edit-a-frozen-track"></a>
### フリーズ中のトラックを編集する

```mermaid
flowchart LR
    Frozen["Saved freeze"] --> Gain["Change the fader"]
    Gain --> Keep["Save with the same freeze WAV"]
    Frozen --> Device["Change pre-fader device automation"]
    Device --> Refuse["Refuse a device-only edit"]
    Device --> Confirm["Confirmed unfreeze and device edit"]
    Confirm --> Stage["Stage both changes in one OSTFP"]
    Stage --> Save["Publish one revision and save"]
    Stage --> Fail["Edit fails: keep the original freeze"]
    Save --> Undo["One Undo restores the frozen ZIP"]
```

参照ホストは、ゲイン変更、元のデバイスの有効化レーン編集、解除とデバイス編集をまとめた操作に、別々の権限を与えます。デバイス単体の編集では、フリーズ中の音源に対する変更を拒否します。複合操作は解除候補にデバイス編集を適用し、完成した候補を1つだけ `ExternalOstfSession.apply` に返します。レーン編集に失敗すると、解除候補はハンドラー内に留まります。どちらの拒否でも現在の改訂、保存済みZIP、通知状態を維持します。

複合操作でレーンの変更に成功すると、新しい改訂が条件付き保存に先行します。再開した元の経路では試験用の極性反転エフェクトをサンプルに適用し、保存済みのフェーダー値を維持します。1回のUndoでフリーズ済みZIPを完全に復元し、Redoで編集済みのライブZIPを復元します。デバイス編集を拒否する2ケースをJavaScriptとPythonで照合します。この例では各操作の編集方針を担当ハンドラーが適用します。

<a id="follow-a-midi-freeze-through-two-sends"></a>
## MIDIフリーズを2つのセンドで比較する

```mermaid
flowchart LR
    Notes["Core notes"] --> Instrument["Test instrument"]
    Instrument --> Insert["Test insert"]
    Insert --> Pick{"One pre-fader input"}
    WAV["Bound freeze WAV"] --> Pick
    Pick --> Pre["Pre-fader send"]
    Pick --> Fader["Track fader"]
    Fader --> Post["Post-fader send"]
    Pre --> Bus["Parallel bus"]
    Post --> Bus
    Bus --> Master["Master"]
    Fader --> Master
```

同じTypeScriptビルドとPython SDKを使い、`python examples/sdk/track-freeze/check-signal.py` を実行します。参照ホストは決定的なオシレーターと1サンプルのエコーでノートをPCMに変換します。MIDIトラックをフリーズし、関連付けたWAVをデコードして、プリフェーダーの360,000サンプルすべてを比較します。フリーズ中は両プロセッサーを停止し、解除すると保存順に戻ります。下げたフェーダー値は維持されます。

フレーム1で対象トラックの寄与をPCMのサンプル値で測定します。両センドのゲインは固定で、バスとマスターのゲインは1です。

| 段階 | プリフェーダーセンド | ポストフェーダーセンド | マスターへの寄与 |
|---|---:|---:|---:|
| ライブ再生 | 1920 | 1920 | 7680 |
| フリーズ済み | 1920 | 1920 | 7680 |
| フリーズ済み、フェーダーのゲインは半分 | 1920 | 960 | 4800 |
| フリーズ解除、フェーダーのゲインは半分のまま | 1920 | 960 | 4800 |

JavaScript SDKが、無効なオーディオセンドを含め保存済みの分岐位置を同じように報告し、出力経路には分岐位置がないことも確認します。信号はPythonの参照ホストでモデル化します。改訂を照合する保存とUndoは、上のSQLiteの例で扱います。

<a id="check-a-daw-capture"></a>
## DAWで採取したファイルを照合する

`check-daw-capture.py` でDAWか自動化アダプターの出力を検証します。インストゥルメントとインサートを各1つ有効にした決定的なMIDIトラック、またはデバイスを含まずネイティブのリージョンが1つあるオーディオトラックを選びます。トラックの出力をゲイン1のマスターに直結し、2つの有効なセンドは同じマスターに送るゲイン1のバスへつなぎます。センドのゲインはどちらも半分（約−6.0206 dB）で、一方はプリフェーダー、もう一方はポストフェーダーです。パンを中央に設定し、対象トラックの寄与だけを採取します。

```mermaid
flowchart LR
    Live["live: save original"] --> Freeze["frozen: freeze, save, reopen"]
    Freeze --> Mix["mixed: halve fader and save"]
    Mix --> Stale["stale: reject unfreeze based on frozen ZIP"]
    Stale --> Unfreeze["unfrozen: reload, unfreeze and save"]
    Unfreeze --> Undo["undo: undo unfreeze and save"]
```

図の6段階それぞれで `<stage>.ostfp` と4つのWAVを採取します。ファイル名は `<stage>-pre-fader.wav`、`<stage>-pre-send.wav`、`<stage>-post-send.wav`、`<stage>-master.wav` です。元の処理チェインまたはフリーズ音声を選んだ後のミキサー入力、各センドゲイン適用後の信号、マスターへの寄与を記録します。全ファイルでフレーム0の位置と区間を揃えます。ディザ、正規化、対象経路での追加処理、無関係な音声を無効にします。無音やクリッピングを避けるため、ライブ再生時のピークを128〜16,000 PCM単位にします。

| トラック | 元のスコアの区間 | 12 kHz・モノラルPCM16の採取サイズ |
|---|---|---:|
| MIDI（既定） | `[0, 61440)` | 360,000フレーム |
| オーディオ（`--track-kind audio`） | 128 BPM・960 PPQ固定で `[0, 3840)` | 22,500フレーム |

MIDIでは128 BPM・960 PPQなど、採取時間に合うテンポとPPQを設定します。オーディオはミュート解除、ゲイン1、整数フレーム境界のリージョンと、関連付けた12 kHzモノラルPCM16素材を使います。検証器はManifestから `sourceAssetId` を解決し、`sourceStartFrame` から `sourceFrameCount` サンプルを読んで `startTick` に配置します。リージョン前後は無音とし、復元信号をミキサー入力と関連付け済みのフリーズWAVと比較します。たとえばtick 640から2560 tickのリージョンは、素材のフレーム1500から読んでも出力の `[3750, 18750)` を占めます。

```mermaid
flowchart LR
    Region["Audio region · sourceAssetId"] --> Binding["Manifest binding"]
    Binding --> Slice["Original WAV · frames 1500–16499"]
    Slice --> Timeline["Pre-fader frames 3750–18749"]
    Silence["Silence before and after region"] --> Reference["22,500-frame reference"]
    Timeline --> Reference
    Reference --> Compare["Compare captured PCM"]
    FreezeWav["Bound freeze WAV"] --> Compare
    Captures["Live, frozen and unfrozen captures"] --> Compare
```

`stale` の段階ではフェーダー変更を保存済みの状態で、`frozen.ostfp` の改訂を使って解除を確定しようとします。保存済みプロジェクトが変わっていないことを記録します。次に再読込して最新改訂で解除し、Undoを1回実行します。`stale` と `undo` のアーカイブは直前に保存した `mixed` とバイト単位で一致する必要があります。

```sh
python examples/sdk/track-freeze/check-daw-capture.py PATH_TO_CAPTURES --channel melody --host-build "DAW and adapter build" --evidence verification.json
python examples/sdk/track-freeze/check-daw-capture.py PATH_TO_AUDIO_CAPTURES --channel source --track-kind audio --host-build "DAW and adapter build" --evidence audio-verification.json
```

検証器はフリーズの改訂、関連付け済みWAV、スコアと元のメンバー、想定したミキサー編集を確認し、全フレームで両センドとマスターを比較します。個別の丸めで最大2 PCM16単位の差を許容します。すべて通過した後、照合ファイルのSHA-256を記録します。実ホストの操作に基づく採取はアダプターの責務です。検証器が確認するのはファイルの整合性であり、採取元はファイルだけからは確定できません。自動テストは合成ファイルを使います。

再検証するときは、保存した報告と、記録時と同じチャンネル・プロファイルのオプションを指定します。音声とプロジェクトを改めて検査し、各ファイルのSHA-256を記録値と照合します。アダプターへの要求が記録されていれば、それも照合します。

```sh
python examples/sdk/track-freeze/check-daw-capture.py PATH_TO_AUDIO_CAPTURES --channel source --track-kind audio --verify-evidence audio-verification.json
```

採取結果をDAWのビルドに紐づけるには、報告の作成時と再検証時に `--host-evidence DAW_EXECUTABLE TRANSACTION_LOG` を指定します。チェッカーは指定された両方のファイルのSHA-256を記録し、照合します。 `--source-commit COMMIT` に完全なGit SHAを指定すると、ソース改訂を記録し、再検証時に同じ改訂とチェッカーを要求できます。DAW、操作ログ、採取結果の対応は採取者が指定します。

<a id="capture-device-edits-while-frozen"></a>
### フリーズ中のデバイス編集を採取する

どちらのトラックでも `--device-edit DEVICE_ID` を追加できます。対象デバイスには遅延のない極性反転を使い、最後のインサートに置きます。デバイスは無効、バイパスはオフで始め、tick 0に `false` の真偽値ステップ `deviceControl.enabled` を1点置きます。MIDIでは有効なインストゥルメントが先頭、オーディオでは極性反転だけを使います。

```mermaid
flowchart LR
    Base["undo · saved frozen ZIP"] --> Denied["Device-only edit rejected"]
    Denied --> Failed["Unfreeze + invalid edit rejected"]
    Failed --> Edit["Unfreeze + enable insert saved"]
    Edit --> Undo["One Undo restores frozen ZIP"]
    Undo --> Redo["One Redo restores edited ZIP"]
```

基本手順の `undo` から続け、追加の各段階でOSTFPと同じ4つのWAVを採取します。拡張手順の合計はOSTFP 11点、WAV 44点です。

| 追加段階 | 採取するもの |
|---|---|
| `edit-denied` | フリーズを解除せずインサートを有効にしようとします。変わっていないフリーズ済みプロジェクトを採取します。 |
| `compound-failed` | 真偽値を文字列にするなど、不正なレーン編集を含む複合操作を確定します。変わっていないフリーズ済みプロジェクトを採取します。 |
| `compound-edit` | 1回の操作でフリーズ解除と既存の有効化ポイントの `true` 設定を行います。保存し、ライブ再生のプロジェクトと極性反転した信号を採取します。 |
| `compound-undo` | Undoを1回実行して保存し、復元されたフリーズ済みZIPと元の信号を採取します。 |
| `compound-redo` | Redoを1回実行して保存し、復元されたライブ再生のZIPと極性反転した信号を採取します。 |

`device-edits.json` の `stages` 配列に `undo` と上の5段階を順に記録します。各行に `stage`、`outcome`、`projectRevision`、`storageRevision`、保存ZIPの `projectSha256` を入れます。`outcome` は `undo` が `baseline`、次の2段階が `rejected`、最後の3段階が `saved` です。改訂は任意の非負整数から開始でき、拒否時は変わらず、操作と保存が成功するごとにそれぞれ1つ進みます。アダプターは実際のホスト操作から値を記録します。

```sh
python examples/sdk/track-freeze/check-daw-capture.py PATH_TO_CAPTURES --channel source --track-kind audio --device-edit polarity --host-build "DAW and adapter build" --evidence edit-verification.json
```

検証器は複合操作が既存の有効化ポイントだけを変更し、フリーズ記録を削除し、フェーダー値とレンダー素材を保持したことを確認します。両センドとマスターの極性を全フレームで比較します。拡張手順は改訂記録のSHA-256を含む証跡バージョン2、基本の6段階はバージョン1を出力します。

<a id="run-a-daw-capture-adapter"></a>
### DAW採取アダプターを実行する

検証器はDAWアダプターを起動し、同じ実行でその出力を検証できます。空の採取フォルダーか、既存フォルダー直下の新規フォルダーを選び、DAWでは専用の試験プロジェクトを使います。

```sh
python examples/sdk/track-freeze/check-daw-capture.py capture-audio --track-kind audio --channel source --device-edit polarity --host-adapter adapter.py --host-build "DAW and adapter build" --evidence audio-verification.json
```

```mermaid
flowchart LR
    Checker["Checker writes case.json"] --> Adapter["Adapter runs the DAW's operations"]
    Adapter --> Export["OSTFP checkpoints, WAVs and optional trace"]
    Export --> Verify["Checker verifies the captures"]
    Verify --> Evidence["Evidence with file hashes"]
```

検証器は実行ファイルを起動し、`.py` の場合は現在のPythonを使います。`--adapter-arg` は1件ずつ渡し、その後に生成済み `case.json` と出力フォルダーの絶対パスを渡します。アダプターは出力を直接そのフォルダーに書き、採取完了後に正常終了します。失敗時はゼロ以外で終了します。既定のタイムアウトは900秒で、`--adapter-timeout` で変更できます。

| ケースの項目 | アダプターへの入力 |
|---|---|
| `mode`, `captureVersion` | `track-freeze` と、基本・デバイス編集・差し替え・一括解除の採取バージョン |
| `trackKind`, `channelId`, 任意の `deviceId` | 準備する試験素材、対象のProductionチャンネルとインサート |
| `sourceInterval`, `pcm` | スコアのtick区間、時間基準、PCM採取設定 |
| `stages`, `stems` | 照合段階の順序と段階ごとの4つの出力名 |
| `deviceEditTrace` | 拡張改訂記録のファイル名 |
| `rerenderTrace`, `rerenderWinnerGain` | 差し替え用の改訂記録名と、競合で先に保存するフェーダーの線形ゲイン |
| `allTrackUnfreeze` | MIDIチャンネル、独立したMIDI採取区間とステム、改訂記録名、先に保存するオーディオフェーダーのゲイン |

アダプターは実DAWで記載の操作を行い、観測した各チェックポイントと信号を出力します。検証器は出力を保持し、アダプターと要求のハッシュを証跡に記録します。アダプターや検証が失敗した場合、証跡レポートは出力されません。オフラインでは採取済みフォルダーを指定できます。

<a id="capture-a-replacement-freeze-render"></a>
### 差し替えたフリーズレンダーを採取する

基本のMIDIまたはオーディオ手順に `--rerender` を追加します。デバイス編集は別に実行します。元のフリーズWAVが選ばれ、フェーダーのゲインが半分の `undo` から、新しいレンダーを作ります。保存を試みる前に別の書き込み側でフェーダーをゲイン4分の1に下げて保存します。

```mermaid
flowchart LR
    Base["Original frozen ZIP · half gain"] --> Winner["Competing Save · quarter gain"]
    Winner --> Refuse["Old Save and old input digest rejected"]
    Refuse --> Replace["Save replacement based on winning ZIP"]
    Replace --> Undo["Undo restores winning ZIP"]
    Undo --> Redo["Redo restores replacement ZIP"]
```

元の音源は全工程で決定的にします。フェーダーは後段にあるため、両レンダーのPCMは同一でも構いません。検証器は4つの信号を比較し、報告された選択素材IDで両WAVを区別します。

| 追加段階 | 採取するもの |
|---|---|
| `rerender-winner` | 別の書き込み側が先に保存した、元のフリーズとゲイン4分の1のプロジェクト。 |
| `rerender-save-conflict` | 最初の差し替え保存が拒否された後の、先に保存されたプロジェクト。 |
| `rerender-stale` | 再読込後に古い入力ダイジェストが拒否され、変わっていない同じプロジェクト。 |
| `rerender-saved` | 先に保存されたZIPを基に、新規レンダーIDで両WAVを保持した差し替え結果。 |
| `rerender-undo` | Undoを1回実行して保存した、先に保存された側のZIP。 |
| `rerender-redo` | Redoを1回実行して保存した差し替え後のZIP。 |

各段階でOSTFPを1つと標準のWAVを4つ書き出します。`rerender.json` の `stages` に `undo` と上の6段階を順に記録します。各行はデバイス編集記録と同じ改訂・プロジェクトSHA-256に加え、`selectedRenderAssetId` を含みます。`undo` は `baseline`、2件の拒否は `rejected`、他は `saved` です。保存済みチェックポイントの改訂を記録します。競合側の保存と各成功保存では両カウンターを1つ進め、拒否では維持します。拒否2件と `rerender-saved` に `inputProjectSha256` を入れます。前者は `undo`、後者は `rerender-winner` のZIPダイジェストを使います。

```sh
python examples/sdk/track-freeze/check-daw-capture.py capture-rerender --track-kind audio --channel source --rerender --host-adapter adapter.py --host-build "DAW and adapter build" --evidence rerender-verification.json
```

OSTFP 12点、WAV 48点、差し替え記録を検証して証跡バージョン3を出力します。既存の手順はバージョン1と2を出力します。

<a id="capture-all-track-unfreeze"></a>
### 全トラックのフリーズ解除を採取する

`--track-kind audio` と `--all-track-unfreeze MIDI_CHANNEL_ID` を使います。決定的なモノラルMIDIトラックもあるプロジェクトで基本のオーディオ手順を実行し、オーディオがフリーズ中でMIDIがライブの、最後の `undo` から続けます。

```mermaid
flowchart LR
    Audio["Audio freeze saved"] --> Both["Add the MIDI freeze"]
    Both --> Conflict["Competing mixer Save keeps both freezes"]
    Conflict --> Live["Reload and save both tracks live"]
    Live --> Undo["Undo restores both freezes"]
    Undo --> Redo["Redo restores the all-live ZIP"]
```

| 追加段階 | 採取するもの |
|---|---|
| `batch-frozen` | `undo.ostfp` のMIDIトラックをフリーズし、両フリーズを保存します。オーディオフェーダーのゲインは半分のままです。 |
| `batch-winner` | 一括解除を準備し、別の書き込み側で両フリーズを維持したままオーディオフェーダーをゲイン4分の1で保存します。 |
| `batch-conflict` | 一括解除の保存が拒否された後、先に保存されたZIPを採取します。 |
| `batch-stale` | 再読込し、古いZIPのダイジェストを再送して、変わっていないZIPを採取します。 |
| `batch-live` | 先に保存されたZIPに一括解除を適用して保存し、両トラックのライブ再生を採取します。両レンダーを保持します。 |
| `batch-undo` | Undoを1回実行し、両トラックがフリーズ済みのZIPを保存します。 |
| `batch-redo` | Redoを1回実行し、両トラックがライブ再生のZIPを保存します。 |

追加の各段階で、対象オーディオトラックのOSTFPと標準のWAVを4つ、MIDIチャンネルの `<stage>-midi-pre-fader.wav` を出力します。MIDI区間は128 BPM・960 PPQの元のスコアで `[0, 61440)` tick、12 kHzモノラルPCM16で360,000フレームです。オーディオは22,500フレームのままです。MIDI音源を決定的にして、ライブとフリーズを比較します。

`all-track-unfreeze.json` の `stages` に `undo` と続く7段階を記録します。通常の結果、改訂、プロジェクトSHA-256に加え、`selectedRenderAssetIds` にフリーズ済みチャンネルと素材IDの対応を入れます。`undo` ではオーディオだけ、両フリーズ中は2チャンネル、両ライブ時は空です。`batch-conflict` と `batch-stale` は `rejected`、`undo` は `baseline`、他は `saved` です。両拒否と `batch-live` に `expectedProjectSha256` を入れます。拒否時は `batch-frozen`、成功時は `batch-winner` のダイジェストを使います。

```sh
python examples/sdk/track-freeze/check-daw-capture.py capture-all --track-kind audio --channel source --all-track-unfreeze melody --host-adapter adapter.py --host-build "DAW and adapter build" --evidence all-track-verification.json
```

OSTFP 13点、WAV 59点、改訂記録を照合して証跡バージョン4を出力します。公開仕様のリーダーで全トラックがライブのZIPを開き、保持された2つのWAVと、Undo・Redo後のZIPの完全一致を確認します。他の採取手順も利用できます。
