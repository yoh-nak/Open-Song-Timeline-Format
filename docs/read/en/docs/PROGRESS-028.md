<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-028.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-028.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-028.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-028.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../PROGRESS.md)


[Score layout 0.1.0-rc.1 preview](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[All entries](PROGRESS.md) · 2701–2800

<a id="clap削除後のostfpをvst3だけで再読込"></a>
## Reopen the OSTFP with only VST3 after removing CLAP

A separate Windows process received only the VST3 fixture paths and opened the OSTFP after CLAP removal. It restored the VST3 gain of 50% and mono output, and left the saved revision unchanged. The CLAP state asset retained its original bytes. Undo on the original MCP connection restored the exact OSTFP. These changes are local.

<a id="エフェクト削除とundoを保存前後でキャンセル"></a>
## Cancel effect removal and Undo around the save

The Windows MCP test cancelled CLAP removal and Undo just before and just after the save. In both SQLite DELETE and WAL modes, cancelling before save preserved the file and chain, and cancelling after save allowed the original result to be recovered without another edit. Undo restored the original OSTFP and native state. Next, reopen the saved project in a fresh host without the removed plug-in. These changes are local.

<a id="パイプとmcpから削除undoを再送"></a>
## Replay effect removal and Undo over pipe and MCP

The Windows reference host tested removal and Undo of an existing CLAP over the pipe and from a separate MCP process. Replaying a request returned the original result, and a changed proposal with the same request ID was rejected. Another connection and a revoked connection could not read the receipt. Undo restored an exact OSTFP. Next is MCP cancellation before and after saving. These changes are local.

<a id="承認したエフェクト削除を参考ホストに反映"></a>
## Apply an approved effect removal in the reference host

The Windows Python reference host removed an approved CLAP from the saved chain and active catalogue. Revoking access before commit prevented the removal. Undo on the originating connection restored the same CLAP ID and state. Apply and Undo each advanced Project Sync by one revision, and Undo restored the exact OSTFP. The pipe and MCP removal previews passed. Next, connect the write operations and receipt replay. These changes are local.

<a id="既存エフェクトをostfpから外しundoで復元"></a>
## Remove an existing effect from OSTFP and restore it with Undo

The Windows reference save adapter removed the dependency-free CLAP from its channel slot and device list. The native state files and Manifest asset registrations were retained. Save rechecked references and preserved the VST3 automation and sidechain. Tests verified a lost save response, a competing save and byte-exact OSTFP restoration on Undo. Next, connect host confirmation and live instance management. Formal release remains on hold.

<a id="既存エフェクトの削除前に参照を検査"></a>
## Check references before removing an existing effect

The Windows reference host reported automation and a disabled sidechain targeting VST3 as blockers for removal. It previewed the remaining order for a CLAP without those references. It rejected a chain with hidden devices, a stale order and a revision superseded by another connection. The preview preserved OSTFP and native device state. Next, implement conditional save and Undo for a dependency-free effect. Formal release remains on hold.

<a id="エフェクト挿入の前後とundo後のpcmを比較"></a>
## Compare PCM around effect insertion and Undo

The Windows reference host processed the same four samples through VST3 at 50% gain. After saving the CLAP insertion, it duplicated the VST3 output to both inputs of CLAP at 75% gain and verified that every output sample was 0.375 times the input. Reopening in a fresh MCP host produced the same values. Undo restored the original mono output. Next, inspect dependent data before removing an existing effect. Formal release remains on hold.

<a id="エフェクト挿入とundoを保存前後でキャンセル"></a>
## Cancel effect insertion and Undo around the save

An independent MCP client on Windows cancelled CLAP insertion and Undo immediately before and after saving. Before the save, the revision, chain and OSTFP stayed the same and no receipt was recorded. After the save, the originating connection recovered the receipt and replay did not repeat the edit. The test passed in SQLite DELETE and WAL modes. Next, compare native audio before insertion, after insertion and after Undo. Formal release remains on hold.

<a id="保存した挿入エフェクトを新しいmcpホストで復元"></a>
## Restore a saved inserted effect in a fresh MCP host

A separate Windows MCP host restored the effect order and instance ID from the saved OSTFP. The CLAP gain returned from its startup value of 100 to the stored value of 75. The reference host checks the format and plug-in ID against locally approved pairs. The earlier proposal, receipt and Undo were unavailable to the new connection. Next is MCP cancellation before and after the save. Formal release remains on hold.

<a id="挿入したエフェクトをostfpに保存しundo"></a>
## Save an inserted effect and undo it in OSTFP

The Windows reference host saved a CLAP inserted after a VST3, including its order in Production Session, native state and Manifest binding. The Score, WAV, existing device state and routing were preserved. Undo restored the original OSTFP byte for byte. The test also covered a lost save reply and a competing save. Next, reopen the package in a fresh MCP host and restore the inserted device with an approved factory. Formal release remains on hold. [Reproduction steps](../examples/sdk/tools-editing/README.md#save-an-inserted-effect-and-undo-in-ostfp)

<a id="パイプとmcpからエフェクトを挿入しundo"></a>
## Insert and Undo an effect over the pipe and MCP

Approval created one CLAP instance and Undo removed it. Resending the same request returned the original instance ID and revision without creating it again. Other connections and those with revoked grants could not read the receipt.

<a id="挿入のundoで追加したエフェクトを取り外す"></a>
## Remove the added effect with insertion Undo

The reference host released only the inserted CLAP after reading back the original order. Its catalog disappeared for connected clients and the VST3 state bytes were unchanged. A readback failure restored the inserted chain so Undo could be retried.

<a id="参考ホストでネイティブclapを挿入"></a>
## Insert a native CLAP effect in the reference host

The host issued an instance ID for an approved proposal and published the revision after reading back the chain. The Windows reference host inserted CLAP after VST3. A readback mismatch restored the original chain and disposed of the staged CLAP.

<a id="挿入候補の取得とエフェクト挿入プレビューを追加"></a>
## Add effect insertion catalog discovery and preview

The host offers effects by format and plug-in ID. The preview checks the current chain, project revision and catalog revision. Tests covered inserting first or after an existing effect. Creating a new effect instance is the next milestone.

<a id="新しいmcpホストでエフェクト順と状態を再読込"></a>
## Reload the effect order and state in a fresh MCP host

The saved OSTFP restored the effect order and VST3 and CLAP states. A new connection could reorder and Undo without prior proposals or receipts. If a device failed to restore, the host restored the devices already touched and aborted startup.

<a id="エフェクト順の保存前後でmcpキャンセルを検証"></a>
## Verify MCP cancellation around an effect-order save

An external MCP client cancelled a reorder and its Undo. Before commit, OSTFP and the live order were preserved. After commit, the original connection recovered the receipt. The replay passed in SQLite DELETE and WAL modes.

<a id="エフェクトの並べ替えをostfpへ保存"></a>
## Save effect reorders in OSTFP

The VST3 and CLAP reorder was stored in Production Session. Reopening and Undo passed with SQLite DELETE and WAL. The Score, WAV and plug-in state members were preserved, and Undo restored the original OSTFP. A save from another connection took precedence when it committed first.

<a id="パイプとmcpから並べ替えundo確定結果を扱う"></a>
## Reorder, undo and read receipts over the pipe and MCP

When writes are enabled, external clients can request a confirmed reorder or Undo. Resending the same request returns the committed result to the originating connection without applying it again. Other connections and connections that lost access receive no receipt. The test uses an in-memory layout.

<a id="参考ホストでエフェクトの並べ替えとundoを検証"></a>
## Verify effect reorder and Undo in the reference host

After host approval, the reference host swapped the existing effects among their slots and restored the original chain with Undo. A readback mismatch triggered restoration. If restoration failed, the connection closed. The check ran in the in-process reference host.

<a id="エフェクトの並べ替え案を適用前に検証"></a>
## Validate an effect-chain reorder before applying it

The host checks the proposal's instance IDs and previous order against the complete chain at the requested revision. It rejects the proposal when any effect is hidden by the connection's grants. The read-only preview was verified over the pipe and MCP.

<a id="外部接続からエフェクトチェーンを照会"></a>
## Read the effect chain from an external connection

The pipe and MCP return authorized effects in order at the requested revision. A request for a different revision is rejected as stale. The reference host offers no chain editing operations.

<a id="再読込の途中で新しいostfpが保存された場合を検証"></a>
## Verify a newer OSTFP save during reload

During VST3 and CLAP restoration, another connection saved a newer revision. The reference host rolled back the restore on both devices, skipped the intermediate Project Sync notice and preserved the newer saved OSTFP.

<a id="再起動したmcpホストで保存済みの一括変更を復元"></a>
## Restore saved batch changes in a restarted MCP host

A separate MCP host process restored VST3 and CLAP from OSTFP before starting new Project Sync subscriptions. It rejected the previous session's proposal and retained no prior receipt or Undo. A fresh batch and its Undo were reflected in the saved archive.

<a id="保存前後のmcpキャンセルを一括applyとundoで検証"></a>
## Verify MCP cancellation before and after saving batch Apply and Undo

Cancellation before commit restored VST3 and CLAP to their prior states and preserved the OSTFP and revision. After commit, the originating connection could look up the receipt. Neither Apply nor Undo repeated a write on retry.

<a id="保存済みの次の改訂を両機器へ再読込"></a>
## Reload both devices from the next saved revision

The Windows reference host reloaded the OSTFP saved by a separate connection into VST3 and CLAP. Two scoped Project Sync readers received the same revision. A device restoration failure rolled back the live mix. A publication failure could be retried while retaining the reloaded state.

<a id="保存付きのパイプとmcpで一括操作と競合を検証"></a>
## Verify saved batch operations and conflicts over the pipe and MCP

Separate processes ran batch Apply and Undo and checked saved native VST3 and CLAP states on Windows. When another connection saved first, the later batch restored both live devices and preserved the winning OSTFP. The next step reloads the newer saved state into both devices.

<a id="global-mixの一括applyとundoをostfp保存に接続"></a>
## Connect Global Mix batch Apply and Undo to OSTFP saving

The reference host saves both device states before publishing the live revision. On Windows, VST3 and CLAP recovered their original state after a pre-commit interruption. SQLite receipts recovered lost responses after a save. The host closes the session when it cannot verify the save outcome. The next check covers the saved host over the pipe and MCP.

<a id="global-mixの一括変更を1つのostfp改訂に保存"></a>
## Save a Global Mix batch to one OSTFP revision

Both native VST3 and CLAP states from one batch Apply were saved together and loaded into fresh instances. In both SQLite DELETE and WAL modes, Undo from a separate process restored the original OSTFP byte for byte and a retry did not advance its revision. The reference test runs the save after Apply. The next step connects persistence to the host's batch Apply.

<a id="パラメーターパイプとmcpでglobal-mixを一括操作"></a>
## Apply a Global Mix batch over the parameter pipe and MCP

A separate process changed VST3 and CLAP together on a reference host with writes enabled. Retries and receipt lookups caused no extra writes. One Undo restored the original state bytes of both devices. The next check covers saving and reopening OSTFP. [Reference host replay instructions](../examples/sdk/tools-editing/README.md#apply-and-undo-a-global-mix-batch-in-the-reference-host)

<a id="global-mixの一括applyとundoの再送で確定結果を返す"></a>
## Return committed Global Mix results on Apply and Undo retries

The same connection can resend an identical request and recover its committed result. Different content under an existing request ID reports a conflict. The host withholds results from other connections or connections that lost access.

<a id="参考ホストでglobal-mixの一括applyとundoを検証"></a>
## Verify Global Mix Apply and Undo in the reference host

After confirmation the reference host rechecks grants and revision and commits the changes together. If the operation fails, it restores the original state bytes and reports devices that could not be restored. Windows VST3 and CLAP fixtures passed a batch Apply and a single Undo.

<a id="typescriptでもglobal-mixの一括編集案をプレビュー"></a>
## Preview Global Mix batches with TypeScript

TypeScript and Python use shared fixtures to compare each target decision and the batch result. The cases include mismatched targets, units, revisions and grants.

<a id="global-mixの一括編集案をプレビュー"></a>
## Preview a Global Mix batch edit

A single proposal can name multiple targets and check before and after values, units, grants and revisions per target. Pipe and MCP previews leave values, project revision and Undo history intact.

<a id="global-mix-controlでパラメーターの対象を絞り込む"></a>
## Filter Global Mix Control parameter targets

TypeScript and Python can filter by track type, declared role, direct destination, product, parameter semantic ID and unit. The selection carries target IDs and project and catalog revisions.

<a id="python-sdkでglobal-mix-controlの一覧を検証"></a>
## Validate Global Mix Control inventory with the Python SDK

Python and TypeScript read the same inventory fixtures and return the same JSON Pointers for inconsistent IDs, routes and catalogs. Embedded catalogs are covered by the overall inventory size limit.

<a id="typescript-sdkでglobal-mix-controlの一覧を検証"></a>
## Validate Global Mix Control inventory with the TypeScript SDK

Clients can validate pipe or MCP snapshots for duplicate IDs, project and catalog revision binding, and track and external routing references.

<a id="global-mix-controlの経路一覧に外部入出力を追加"></a>
## Add external I/O to Global Mix Control routing

Microphone inputs and monitor outputs can be represented as endpoints independent of tracks. A route is visible when both its endpoint and its track are visible. External endpoints distinguish audio and MIDI.

<a id="global-mix-controlにプラグインの製品情報と状態操作の対応状況を追加"></a>
## Add plug-in product information and state capabilities to Global Mix Control

Available manufacturer, product name and version are returned with their source. State capture and restore are reported independently. State bytes are omitted. Windows VST3 and CLAP fixtures captured, restored and checked their state.

<a id="global-mix-controlにトラックの役割とポートを追加"></a>
## Add declared track roles and ports to Global Mix Control

The inventory includes declared roles and their sources, track input and output ports and the ports used by each connection. Roles are supplied by the host. Port references are checked against the track and direction.

<a id="global-mix-controlの一覧をmcpから読み取る"></a>
## Read Global Mix Control inventory through MCP

The optional MCP tool returns the same schema and authorized inventory as the parameter pipe. Windows VST3 and CLAP tests verified results before and after Apply and Undo and omitted tracks and routes outside the grant.

<a id="global-mix-controlの応答スキーマを実機器で検証"></a>
## Verify the Global Mix Control reply schema with live devices

The inventory reply schema incorporates the existing Parameter Catalog. On Windows, the inventory was compared with the direct VST3 and CLAP catalogs before and after Apply and Undo, including values, grants and revisions. Track placement and routing came from the reference host fixture.

<a id="global-mix-controlの一覧を動作中の参考ホストから取得"></a>
## Read Global Mix Control inventory from a running reference host

The reference host provides an optional read method. A subprocess client checked consistent revisions and parameter values before and after an existing parameter edit and Undo. The host applies both plug-in and track grants.

<a id="global-mix-controlのトラック横断一覧を試作"></a>
## Prototype the project-wide Global Mix Control inventory

The Python reference joins tracks, plug-in chain order, connections and existing Parameter Catalogs at one project revision. The fixture checks multiple formats, return, bus and master tracks, parallel paths, a routing cycle and per-connection visibility.

<a id="インストーラー終了時にostf-toolの配置ロックを解放"></a>
## Release the OSTF Tool installation lock when the installer exits

The reference installer uses an operating-system file lock. An independent process cannot operate while the lock is held. When the owning process exits, the next installer can check staged and installed copies. A legacy marker still blocks the operation.

<a id="ostf-toolの配置直前と直後のプロセス終了を検証"></a>
## Verify installer process exit immediately before and after an OSTF Tool is installed

A separate process exited immediately before and immediately after moving the package to its version directory. On Windows both cases retained discovery of the older version, and only the second exposed the new version. The lock remained in both cases. The test removed the lock in its isolated root after the writer had exited, then checked the package contents.

<a id="ostf-toolのインストール中断後に配置状態を照合"></a>
## Inspect OSTF Tool installation after an interruption

The example checks the reviewed package identity and distinguishes a ready stage, an installed copy, a conflict, absent copies and an existing lock. It moves no package files and keeps existing locks in place. All nine installer example tests passed on Windows.

<a id="検出対象から外したostf-toolの版を復元"></a>
## A retained package can be restored to the same discovery root when it matches the original review. Exact project references and local approvals work again. Restoration refuses packages from another root, changes to the reviewed content and attempts to overwrite an installed version.

Restore a Tool version retired from discovery

<a id="確認済みのostf-toolを検出対象から外す参考実装"></a>
## Reference installer removes a reviewed OSTF Tool from discovery

Check the selected version's content and remove it from discovery while retaining its files. A project pinned to the exact version treats it as unavailable, while a version range can resolve another compatible version. Existing project references and settings are preserved.

<a id="project-syncの記録をアダプターとvst3の実ファイルに照合"></a>
## Match Project Sync records to the adapter and VST3 files

The sync test compares SHA-256 fingerprints before and after running the DAW adapter executable, script, VST3 loader and Tool. When verifying the retained report and OSTFP files, the same files can be supplied to check their hashes again.

<a id="ostf-toolsの起動編集記録をアダプターの実体と照合"></a>
## Match OSTF Tools startup and editing evidence to the actual adapter files

Discovery, connection, editing and Undo reports record SHA-256 fingerprints of the adapter executable and script after checking that they match before and after the run. When reviewing the report and retained files later, a verifier can check a local adapter without starting it.

<a id="ノッチバンドパスピーキングeqの設定を出力前に照合"></a>
## Match notch, band-pass and peaking EQ settings before export

Previews can record the WAV and filter settings for comparison at export. The renderer checks the center frequency, Q, peaking EQ gain, frame range and WAV SHA-256. It also checks whether the source changed before publishing the output.

<a id="ノッチバンドパスピーキングeqで書き出し前に測定"></a>
## Preview notch, band-pass and peaking EQ before export

Measure peak and RMS for the three filters without creating a WAV. The CLI, Python and local MCP accept a frame range, measurement windows and optional clipping counts.

<a id="ノッチバンドパスピーキングeqでwavの範囲出力に対応"></a>
## Add WAV range exports to notch, band-pass and peaking EQ

Three filters now accept output ranges through the CLI, Python and local MCP. They process the preceding source frames to retain filter history. They can also report or refuse clipping in the selected output.

<a id="フィルターのwav書き出しでクリップ数を報告"></a>
## Report clipping counts in filtered WAV exports

A low-pass or high-pass export can report how many samples were clamped to the PCM range on each channel. For PCM16 and PCM24, the count includes only samples that cross the signed range after rounding. The same samples trigger refusal when that option is enabled.

<a id="クリップするwavの書き出しを停止するオプションを追加"></a>
## Add an option to stop WAV exports that would clip

Low-pass and high-pass WAV exports can stop if a sample in the output range would exceed the PCM range. The default still clamps samples to the PCM range. The preview can report how many samples would clip.

<a id="3-osの固定フィルター出力を配布検証で照合"></a>
## Compare fixed-filter WAV outputs from three operating systems

The distribution workflow records the same stereo source, fixed-filter previews and output WAVs on Linux, Windows and macOS. A separately built Linux library replays each output and compares the complete WAV bytes. On the local Windows machine, both installed libraries reproduced each other's output.

<a id="保存した固定フィルターのプレビューを別プロセスで検証"></a>
## Verify a saved fixed-filter preview in another process

A saved preview JSON file and the input and output WAVs can be used to recalculate peak and RMS for the selected range and each window. An installed Portable DSP library can replay the same settings and verify every byte of the output WAV.

<a id="固定フィルターのプレビューとwav書き出しを照合"></a>
## Match a fixed-filter preview to the WAV export

A preview can return the input WAV SHA-256, filter, cutoff and frame range for comparison at export. The destination is left unpublished if the source or settings differ, and the writer checks again for source changes immediately before publishing.

<a id="portable-dspの固定フィルターで処理前後の音量を測定"></a>
## Measure levels before and after a fixed Portable DSP filter

Fixed low-pass and high-pass previews report the input and processed peak and RMS, plus clipping counts, before writing audio. The CLI and local MCP take a frame range and measurement windows, and the filter also processes the audio before the selected range.

<a id="portable-dspの固定ローパスで範囲出力を追加し2種類のpcm24を照合"></a>
## Add fixed low-pass range output and compare both PCM24 encodings

Fixed-cutoff low-pass can now export selected frames through Python, the CLI and local MCP. Windows tests ran low-pass and high-pass on packed PCM24 and PCM24 in a 32-bit container. The CLI and MCP outputs matched the same three frames of a full render.

<a id="portable-dspのハイパスでwavの指定範囲を書き出し"></a>
## Export a WAV frame range with Portable DSP high-pass

The standalone CLI, Python and local MCP can export selected frames from a high-pass filtered WAV. Processing the preceding frames makes the output match the same selection taken from a full render.

<a id="project-syncのostfp出力を上限内で読み取って照合"></a>
## Read and compare Project Sync OSTFP exports within the limits

The checker limits how much it reads from external adapters' OSTFP exports. The SDK enforces the expanded size limit before the checker compares the inspected members. Windows tests verified rejection of oversized archives, excessive expansion and changes to audio bytes even after updating the digests. The VST3 reference run and offline replay both passed.

<a id="project-syncの保存結果をostfpリーダーでも検証"></a>
## Validate Project Sync exports with the OSTFP reader

The current SDK OSTFP reader also verifies the saved and reopened exports after their member contents have been compared. An export fails if it violates the ZIP layout even when its member contents match. The Windows VST3 reference host passed all nine stages and both exports, and the retained evidence passed offline verification.

<a id="曲名編集の照合対象をtool付随文書だけのostfpに限定"></a>
## Limit the OSTFP title witness to packages with only a Tool companion

Packages containing Production Session or another document alongside the Tool companion are outside the witness that checks changes to the title and Score digest alone. The published production example verifies this exclusion. The current TypeScript and Python writers also reject input containing the draft Tool companion.

<a id="tool参照を保持したostfpの曲名編集を照合"></a>
## Verify an OSTFP title edit that preserves the Tool reference

The read-only check compares the original OSTFP, the requested title and the edited OSTFP. The Score must match the title-only edit produced by the existing standalone Core SDK writer, and the Manifest must differ only in the Score SHA-256. The check also verifies that the Tool companion and all other members retain their contents.

<a id="ostfpへのtool付随文書の追加を読み取り専用で照合"></a>
## Verify an OSTFP Tool companion addition without modifying it

The new check compares the source package, prepared companion proposal and composed package. It verifies that the Manifest only appends the proposed declaration, the companion bytes match the proposal and existing members are preserved.

<a id="ostfpの草案tool付随文書とmanifest宣言を生成"></a>
## Prepare a draft OSTFP Tool companion and Manifest declaration

An existing package and a list of saved references can now produce a companion with the project ID and an optional metadata declaration. The declaration digest matches the generated UTF-8 JSON bytes, and the preview records the source package SHA-256.

<a id="ostfpのtool参照を保持した曲名編集の条件を比較"></a>
## Compare title-edit conditions for preserving an OSTFP Tool reference

The table compares readers and writers. A read-only check tests the proposed preservation conditions for a title edit. An unsupported companion, duplicate references, a different project ID or a bad digest fail the check.

<a id="保存済みtool参照を単体coreとostfpで同じ規則で検査"></a>
## Validate saved Tool references consistently in standalone Core and OSTFP

Candidate selection and companion readers now share validation. Standalone Core and OSTFP reject reversed version ranges, absent required operations and missing settings values for the same reasons, while retaining valid unknown settings.

<a id="単体coreとostfpのtool付随文書を同じ草案で比較"></a>
## Compare standalone Core and OSTFP Tool companions in one draft

Two companion examples match the published demo. Standalone Core uses the Score SHA-256, while OSTFP uses the document bytes verified by the Manifest and the package project ID. Tests confirmed that neither binding associates the reference with a different Score or project.

<a id="保存済みtool参照の草案スキーマと記入例を追加"></a>
## Add a draft schema and example for saved Tool references

The JSON structure covers portable Tool IDs, version constraints, operations and targets, and settings. The example selects a compatible version. Save and reopen tests for standalone Core and OSTFP preserve unknown settings and the reference when the Tool is missing.

<a id="起動前記述子の草案スキーマと記入例を追加"></a>
## Add a draft schema and example for the prelaunch descriptor

A JSON Schema and sample Tool descriptor help third-party installers and DAWs create and inspect the same descriptor. The scan checks its structure, the ID and version against the directory, duplicate operations and entry points, and the executable location.

<a id="外部dawアダプター試験で同一コピーと変更コピーを比較"></a>
## Compare identical and changed Tool copies in the DAW adapter test

When two locations have the same package, the test launches from the preferred search root and checks edit, reopen and Undo. If only the package in the lower-ranked root changes, the test checks that discovery reports a conflict and withholds launch.

<a id="内容が同じtoolの複製を自動選択で一つとして扱う"></a>
## Treat identical Tool copies as one for automatic selection

When multiple search roots contain the same Tool ID and complete version string, the selector uses the preferred root if package fingerprints match. It reports a conflict when contents differ, when the inventory exceeds its bounds, or when the descriptor changed after scanning.

<a id="第三者daw向けにtool連携の検証手順をまとめる"></a>
## Gather Tool integration verification steps for independent DAW developers

Added a diagram connecting discovery, local approval and editing through the Editing Profile. The guide includes commands to generate and replay reference evidence and lists the records needed to verify actual Save and Undo in an independent DAW.

<a id="選択したtoolが変わったら再許可を求める"></a>
## Changing the executable after an explicit choice blocks launch under the original approval. After reviewing and approving the changed package, the host resumes edit, Save, reopen and Undo with the same saved reference.

Changing a selected Tool requires renewed approval

<a id="tool候補の競合をホストで明示的に解消"></a>
## Resolve conflicting Tool candidates with an explicit host choice

The host can now choose a compatible candidate when packages with the same Tool ID and version conflict. The saved version constraint and reference are preserved, and the host checks the chosen package against local approval before editing.

<a id="toolが未導入または候補が競合する場合は起動を見送る"></a>
## Withhold launch when the Tool is missing or its candidates conflict

The external adapter discovery test now covers a missing Tool and conflicting compatible builds with equal precedence. For standalone Core and OSTFP, it distinguishes the diagnostics and checks that the project and saved reference are preserved without a launch or new Undo entry.

<a id="dawアダプター側でtoolを発見して編集を確定"></a>
## Discover a Tool in the DAW adapter and apply an edit

The external adapter test now supplies search roots and a saved reference so the adapter selects the candidate. For standalone Core and OSTFP, it selects a compatible version in the preferred root, then checks launch, edit, reopen and Undo.

<a id="dawアダプターの検証記録をソースの版に結び付ける"></a>
## Link DAW adapter evidence to its source revision

The external adapter report can now record the source commit and fingerprints of the reference implementation and checker. Verification rejects a different commit or changed reference sources. The guide also records which steps must be performed and recorded by the DAW.

<a id="再起動後に同じsqliteプロジェクトを開いて編集"></a>
## After a conflict, the SQLite reference adapter reopens the same database in a new process. The test verifies that it continues from the revision left by the conflict, advances through a fresh Apply and Undo, and preserves the unrelated project.

Reopen the same SQLite project after a host restart

<a id="競合後にホストを再起動し保存済みtool参照で編集を再開"></a>
## Restart the host and resume editing with the saved Tool reference

A new test opens the newer revision left by a conflict in a separate host process. For standalone Core and OSTFP, it uses the same Tool reference and local approval for a fresh edit and checks that Undo restores the revision that survived the conflict.

<a id="toolの編集確定とundoが別の保存と競合する場合を照合"></a>
## Compare competing saves before Tool Apply and Undo

The external adapter test now covers saves made before applying a Tool edit and before Undo. For standalone Core and OSTFP, both the file-based reference host and the SQLite reference adapter must preserve the newer revision.

<a id="sqliteで管理するプロジェクトの保存とundoを照合"></a>
## The Python reference adapter saves OSTF Tool edits to a host-local SQLite database and uses the same database for reopen and Undo. For standalone Core and OSTFP, the test verifies the restored project, final revision and an unrelated project in the same database.

Check Save and Undo for projects stored in SQLite

<a id="dawアダプター試験を保存済みファイルから再検証"></a>
## Recheck the DAW adapter test from retained artifacts

The report can now be retained with the inputs, host observations, edit requests and proposals, and the files after Save, reopen and Undo. Offline verification checks the report against the files and expected edits without launching the host or Tool.

<a id="pythonとjavascriptの参考ホストを外部コマンドで比較"></a>
## Compare the Python and JavaScript reference hosts through an external command

The Python reference host now uses the external adapter command contract. Both implementations were compared on standalone Core and OSTFP for five startup refusals and for preview, Apply, reopen and Undo after a successful launch.

<a id="dawアダプター試験でtool起動からundoまでを照合"></a>
## Compare Tool startup through Undo in the DAW adapter test

The new case launches an approved Tool and changes the selected note velocity using saved settings. For standalone Core and OSTFP, it checks the original project during preview, the Score after Apply and reopen, and the original bytes after Undo. It records hashes of the requests, proposals and project outputs.

<a id="dawアダプター試験でtool起動時の診断を記録"></a>
## Record Tool startup diagnostics in the DAW adapter test

The new test compares the diagnostics and Undo counts of an external host command with the reference host. It runs five startup refusals on standalone Core and OSTFP and checks the working file bytes, the Tool launch marker and the presence of output.

<a id="toolの起動見送り理由を診断コードで返す"></a>
## Report why Tool startup was withheld with diagnostic codes

Before launch, the reference hosts distinguish an incompatible version, a changed descriptor, a package needing renewed approval and a package that could not be verified. A DAW can use these codes to offer separate actions for rescanning and renewing approval.

<a id="toolの版条件と配布物を起動直前に再確認"></a>
## Recheck the Tool version constraint and package before launch

The Python and JavaScript reference hosts share a resolver that checks the saved version constraint and local approval before launching a Tool. Tests confirmed that launch is withheld when the version is incompatible, the descriptor has changed, or the executable differs from what was approved.

<a id="javascript参考ホストがtool起動前に編集機能を照合"></a>
## The JavaScript reference host checks editing capabilities before launching a Tool

The JavaScript reference host checks its ability to commit edits even when another host selected the candidate. With that capability missing, tests on standalone Core and OSTFP confirmed no process launch, edit request, project change or new Undo entry.

<a id="編集を確定できないホストでtoolの起動候補を返さない"></a>
## Withhold the Tool launch candidate when the host cannot commit edits

The reference host detects the package and reports when the only missing capability is the ability to commit edits. It returns no launch candidate and sends no initialization request. Tests confirmed that the saved reference remains intact and that a host with the required capability can select the same package.

<a id="toolを別の検索先へ入れ直して編集を再開"></a>
## Resume editing after reinstalling the Tool in another discovery root

Removing the original installation left the saved reference unresolved. Reinstalling the same package in a different root restored editing with the saved settings and original local approval. Both reference hosts compared Apply, reopen and Undo for standalone Core and OSTFP.

<a id="インストールしたtoolで編集保存undoを照合"></a>
## Compare edit, save and Undo with an installed Tool

The test publishes a package reviewed in a staging directory and selects it using a saved Tool reference. The Python and JavaScript reference hosts each start the same package and compare preview, Apply, reopen and Undo for standalone Core and OSTFP.

<a id="同じ検索先でtoolの新版を準備して公開"></a>
## Stage and publish a new Tool version in the same discovery root

The reference installer validates the package in a temporary folder within the selected search root and moves it to the version directory in a single step. Tests confirmed that scans skip staged versions, publication rejects packages changed after review, and an existing version is preserved.

<a id="toolの起動許可を配布物の内容と照合"></a>
## Check launch approval against the Tool package contents

The prototype checks host-local approval using the selected entry point and the relative paths and SHA-256 digests of regular package files. A changed descriptor requires a rescan. Changing the executable, a bundled library or default settings requires approval again. Both reference-host launch fixtures now perform this check.

<a id="tool参照の文書宣言を60のmanifestスキーマに照合"></a>
## Check the Tool reference declaration against the 6.0 Manifest schema

The same test document was declared as existing metadata and with a new role. Both the candidate schema and the public schema layout were checked. The comparison records validation and byte preservation conditions for title edits using the optional metadata approach.

<a id="ostfpのtool参照を格納する文書種別の互換性を比較"></a>
## Compare OSTFP companion descriptors for Tool references

Both current SDKs can open a test package carrying Tool references as an unknown metadata family. They reject a test package with a new role. The draft records an optional metadata document with a dedicated family as the compatibility proposal.

<a id="ostfpのtool参照をプロジェクトidと文書ハッシュで照合"></a>
## Match OSTFP Tool references with the project ID and document digest

The OSTFP fixture stores the project ID in its test metadata. A package with an edited Score title and the same project ID still resolves the reference. The test detects both a reference carried to another project and a document digest mismatch. The dedicated role and write contract remain in draft.

<a id="新規フォルダへのcoreとtool参照の書き出しを再開"></a>
## Resume exporting Core and its Tool reference into a new folder

Export both files from one checkpoint and mark completion only when both match the intended bytes. The example resumes after one file has been written and reports a conflict while retaining any unexpected file.
