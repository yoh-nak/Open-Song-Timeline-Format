# OSTF SDK 開発者マニュアル

[![English](../docs/images/nav/lang-en.svg)](../docs/read/en/sdk/DEVELOPER_GUIDE.ja.md) [![日本語](../docs/images/nav/lang-ja.svg)](../docs/read/ja/sdk/DEVELOPER_GUIDE.ja.md) [![Español](../docs/images/nav/lang-es.svg)](../docs/read/es/sdk/DEVELOPER_GUIDE.ja.md) [![简体中文](../docs/images/nav/lang-zh.svg)](../docs/read/zh/sdk/DEVELOPER_GUIDE.ja.md)

[Read the consonant before a note](../docs/guides/en/score.md#phoneme-window) · [Read the lyrics for a selected vocal passage](../docs/guides/en/score.md#lyric-window)

[アプリの用途からSDKを選ぶ（C++・Rustの実行例付き）](../docs/OVERVIEW.ja.md#choose-sdk)

SDK 0.5.0では、同じ曲の中でVisitごとにトラックの固定演奏と無音を選べます。 [2回目の伴奏を休ませる](../docs/guides/ja/score.md#visit-parts)

単体譜面の編集画面にはSource Tick、リピートを含む演奏表示にはPerformance Tickを使う。2回目だけ別Compを使う例を両言語で試せる。 [図と手順](../docs/guides/ja/score.md#visit-note-window)

[図解APIリファレンス / Illustrated API reference](reference/README.md)

[SDK 0.5.0でノートの区間検索を試す](../docs/guides/ja/score.md#note-window) · [APIの引数と戻り値](API_REFERENCE.md#read-a-lite-note-window)

配布版を新しいアプリに組み込む場合は、[画像付きインストール手順](../docs/guides/ja/start.md)または[Codex・Claude Codeの実習](../docs/guides/ja/build.md)から始められます。

[コード譜・ボーカルの受け渡し](../docs/guides/ja/score.md) · [共同制作と生成](../docs/guides/ja/sessions.md) · [音声処理の部分導入](../docs/guides/ja/audio.md)

[MIDI](../docs/guides/ja/score.md#midi-messages) · [JavaScript](../examples/sdk/score-expression/read-midi.mjs) · [Python](../examples/sdk/score-expression/read-midi.py)

## 分散・生成・再現性のある新規プロジェクトを開く

[標準ライブラリだけを使う作成例](../examples/sdk/full_companions.py)を `python examples/sdk/full_companions.py exercise.ostfp` で実行する。未使用の出力名を指定する。元の音楽状態を格納したスナップショットZIPを、生成コンテキストと再現性文書が共有する。各文書に同じ資源ID `base` があるため、参照元の文書パスと種別も指定する。

```python
from pathlib import Path
from ostf_sdk import OstfpLimits, open_project

limits = OstfpLimits(max_archive_bytes=2_000_000, max_expanded_bytes=2_000_000, max_members=16)
project = open_project(Path("exercise.ostfp").read_bytes(), limits)
snapshot = project.resolve_resource("generation.json", "generationResource", "base")
assert open_project(snapshot.copy_bytes(), limits).score.original.copy_bytes() == project.score.original.copy_bytes()
```

上例のZIPに `ostf-validate --auto exercise.ostfp` を実行すると、生成スナップショットの実バイトと所有者別の資源を照合し、再現性文書の参照グラフも検査する。スナップショットのScoreが別の曲に差し替わると、外側の全SHA-256が再計算されていても `generation.json` の `/contexts/0/projectResourceId` に診断を返す。

TypeScriptでは同じ入力に `openProject` と `resolveResource("generation.json", "generationResource", "base")` を使う。上例は元のScoreバイトが一致することを確認する。音源の実行、セッションの権限移譲、生成候補の採用には、それぞれ対応する操作が必要となる。

## 単体スコアとプロジェクトを同じ入口で開く

DAW、Webアプリ、変換器が受け取ったバイトを渡す。戻り値から曲名を取得し、`original` から入力と同じバイトを回収できる。素材を解決するときはOSTFPのハンドルを保持する。例では入力2 MB、展開合計2 MB、100メンバーを上限とする。

```typescript
import { openProject } from "ostf-sdk-development";
const limits = { maxArchiveBytes: 2_000_000, maxExpandedBytes: 2_000_000, maxMembers: 100 };
const opened = await openProject(inputBytes, limits);
const title = ("score" in opened ? opened.score : opened).title;
const savedBytes = opened.original.copyBytes();
```

```python
from ostf_sdk import OstfpInspection, OstfpLimits, open_project
limits = OstfpLimits(max_archive_bytes=2_000_000, max_expanded_bytes=2_000_000, max_members=100)
opened = open_project(input_bytes, limits)
title = (opened.score if isinstance(opened, OstfpInspection) else opened).title
saved_bytes = opened.original.copy_bytes()
```

## 自作スコアを新規プロジェクトとして保存する

[空の6.0スコア](../examples/sdk/empty-score.ostf)は960 PPQ、120 BPM、4/4で、音符と素材のない新規プロジェクトに使える。上の例の `limits` と、このファイルを読んだ `scoreBytes` または `score_bytes` を使い、ホストが管理するプロジェクトIDと表示名を指定する。

```typescript
import { packageScore } from "ostf-sdk-development";
import { writeFile } from "node:fs/promises";
const project = await packageScore(scoreBytes, limits, "song-001", "最初の曲");
await writeFile("song-001.ostfp", project.original.copyBytes(), { flag: "wx" });
```

```python
from ostf_sdk import package_score
project = package_score(score_bytes, limits, "song-001", "最初の曲")
with open("song-001.ostfp", "xb") as destination:
    destination.write(project.original.copy_bytes())
```

Manifestの題名は呼び出し側が指定し、格納されるScoreの題名・完全バイトは元のまま保たれる。5.4のScoreにも同じ手順を使える。追加素材を含んだ既存プロジェクトを保存するときは、そのプロジェクト全体のハンドルを使う。

## Portable DSPでステレオ音声を遅延させる

サンプルOSTFPを `inspectOstfp` または `inspect_ostfp` で開く。ホストが渡す48 kHzのステレオ入力に対して、グラフは振幅を−2倍し、2フレーム遅延させる。次のPython例は1フレームの入力と2フレームのテールを処理する。[入力プロジェクト](../examples/sdk/serial-delay.ostfp)・[グラフの定義](../examples/sdk/serial-delay.dsp.json)

```python
import struct
options = dict(sampleRateHz=48000, channels=2, includeTail=True,
               maxFrames=3, maxNodeSamples=12, maxDelaySamples=4)
result = render_portable_dsp_serial(project, "delayed-inversion", struct.pack("<2d", 1, -0.5), options)
if result["status"] == "complete":
    print(struct.unpack("<6d", result["output"].copy_bytes()))  # (0, 0, 0, 0, -2, 1)
```

TypeScriptでは `await renderPortableDspSerial(project, "delayed-inversion", inputF64le, options)` を使う。入力と出力はともにリトルエンディアンで、フレーム内のチャンネル順を維持する。サンプルの `compensationFrames` は1なので、ホストが曲に配置するときは生出力フレームの位置から1を引く。非有限値が発生したときは `failure` の位置と `completedFrames` を確認する。

## 保存したJSONをバイト単位と値単位で比較する

基準資料を展開し、TypeScriptをビルドした後、次のいずれかをリポジトリのルートから実行する。

```text
node examples/sdk/observe_equality.mjs
python examples/sdk/observe_equality.py
```

固定例09の2ファイルはJSONとして同じ値を表すが、保存バイトは25バイトと36バイトで異なる。例は `different-stored-bytes` を評価し、標準出力に4件のObservationを持つ文書を出す。末尾の `unmet` が今回の実測で、先頭の3件は作者が保存した `not-run` である。元のOSTFPは引き続き参照できる。自分のホストに組み込む際は、実際の観測者とプラットフォームを渡し、結果に添付された元文書のSHA-256と対象プロジェクトを照合する。[使用可能な比較と上限](API_REFERENCE.md#record-a-packaged-equality-observation)

## Expressionのカーブを曲の時計で読む

固定例03を `inspectOstfp` または `inspect_ostfp` で開き、曲頭から15,360 Source Tickのエネルギーを求める。読み取り上限はこのレーンに収録された3点とする。

```ts
const sample = await sampleExpressionSourceLane(project, "energy.main", 15360, 3);
console.log(sample.value, sample.unit); // 0.5 normalized
```

```python
sample = sample_expression_source_lane(project, "energy.main", 15360, 3)
print(sample["value"], sample["unit"])  # 0.5 normalized
```

この値はレーンの点から計算する。64分音符などの音価への換算は不要で、Clip内の位置を渡す場合は先にScore上の位置に直す。終端61,440では値がなく、Scoreの先頭ノートには作者が保存したvelocity 80が残る。計算に使った版は戻り値の `archiveIdentity` と `expressionSha256` で照合できる。[サンプルと境界例](fixtures/expression-source-lanes.json)

### Expressionの値をノートのベロシティへ写す

固定例03では `velocity.main` が曲頭のenergy 0.25を40～120に写す。次の例は、ホストがこの入力のこのノートについて制約を確認し、60の提案を許可した後に使う。実際のホストではレビュー時に保持したダイジェストを使う。

```ts
const permits = request => request.archiveSha256 === reviewedArchiveSha256 &&
  request.trackId === "lite.melody" && request.clipId === "lite.clip.1" &&
  request.noteId === "lite.note.1.1" && request.atTick === 0 && request.velocity === 60;
const { report } = await interpretExpressionVelocity(project, "velocity.main", "measured.1", 3, permits);
console.log(report.evaluations[0].value); // 60
```

Pythonでも同じ審査を行う関数を `interpret_expression_velocity(project, "velocity.main", "measured.1", 3, permits)` に渡す。競合例はInterpretation IDに `velocity.conflict`、総点数上限に4を指定する。同順位の2レーンが異なる値を持つため、結果は `priority-tie`。いずれの計算後もScoreの保存値は80であり、ホストは採用前に入力の鮮度を改めて確認する。[実行ケース](fixtures/expression-velocity.json)

## 編集前後のスナップショットから提案を作る

編集前と編集後の固定5.4 OSTFPを用意します。両方に同じプロジェクトIDを使い、必要な文書と素材を同梱します。履歴を含む親プロジェクトから開始する場合は、先に `projectOstfpMusicalSnapshot`／`project_ostfp_musical_snapshot` で音楽スナップショットを作成します。

固定例08に合わせた入力例は、Scoreの曲名とリビジョンIDの変更を許可し、タイムライン・歌詞・トラックを保護します。入力例の `origin` は `authored-fixture` です。利用者が作成した提案には `user-authored` を指定します。[入力例](../examples/sdk/score-proposal-intent.json)

```js
const intent = await readFile("examples/sdk/score-proposal-intent.json");
const proposal = await makeEfficientProposal(beforeBytes, afterBytes, intent, {
  ...zipLimits, maxInventoryBytes: 10000, maxRecordBytes: 30000,
  maxProposalBytes: 10000, maxMessageBytes: 30000
});
const message = proposal.original.copyBytes();
```

```python
intent = Path("examples/sdk/score-proposal-intent.json").read_bytes()
proposal = make_efficient_proposal(before_bytes, after_bytes, intent, zip_limits,
                                   max_inventory_bytes=10000, max_record_bytes=30000,
                                   max_proposal_bytes=10000, max_message_bytes=30000)
message = proposal.original.copy_bytes()
```

受信側にはメッセージと二つの目録を渡します。TypeScriptでは各目録の `baseInventory.original`・`resultInventory.original`、Pythonでは `base_inventory.original`・`result_inventory.original` から転送用バイトを取得できます。受信側は保持している目録の識別子を再利用でき、不足する素材を要求できます。公開APIは、宣言外の変更や保護された値の変更が見つかると、提案の作成時に診断を返します。

## テンポが変わる区間を秒数上限と比較する

楽譜上の区間にはSource Tickを使います。候補Scoreの原本と、選択済みのOfferのJSON原本を渡してください。次の例では480 Tick目から960 Tick分を選びます。最初の480 Tickは0.48秒、残りは0.24秒なので、上限0.72秒にちょうど収まります。[使用するScore](../examples/sdk/decimal-clocks.candidate.ostf)

```js
const offer = new TextEncoder().encode('{"maxDurationSeconds":0.72}');
const status = compareCandidateSourceDurationLimit(scoreBytes, offer, 50000, { startTick: 480, durationTicks: 960 });
```

```python
status = compare_candidate_source_duration_limit(score_bytes, b'{"maxDurationSeconds":0.72}', 50000,
                                                 start_tick=480, duration_ticks=960)
```

同じ曲の演奏順に沿った区間には `compareDraftVisitDurationLimit`／`compare_draft_visit_duration_limit` を使用し、プランIDとVisit IDを指定します。例の `reversed` プランは速いB区間から始まるため、演奏開始から480 Tickは0.24秒です。

## 音声素材の末尾から0.3秒を選ぶ

固定例 `04-portable-dsp.ostfp` を候補版に移行すると、Productionの `source-audio` は48,000 Hz、48,000フレームの音声です。33,600フレーム目から末尾までは14,400フレームとなります。素材を配置したトラックのテンポにかかわらず、素材自身の時計ではちょうど0.3秒です。

```js
const draft = await migrateOstfpToNativeDraft(originalBytes, limits);
const candidate = await migrateDraftOstfpToCandidate(draft.output.copyBytes(), limits);
const offer = new TextEncoder().encode('{"maxDurationSeconds":0.3}');
const result = await compareCandidateFrameDurationLimit(candidate.output.copyBytes(), limits, offer, 1000,
  { assetId: "source-audio", startFrame: 33600, frameCount: 14400 });
```

```python
draft = migrate_ostfp_to_native_draft(original_bytes, limits)
candidate = migrate_draft_ostfp_to_candidate(draft.output.copy_bytes(), limits)
result = compare_candidate_frame_duration_limit(
    candidate.output.copy_bytes(), limits, b'{"maxDurationSeconds":0.3}', 1000,
    asset_id="source-audio", start_frame=33600, frame_count=14400)
```

両方の結果は `within-limit` です。上限の原本を `0.299999999999999999` に替えると `incompatible` になります。ここで渡すIDはProduction文書内の素材IDです。Manifest側の同梱ファイルのIDは別の参照です。[両言語で使用する入力と期待値](../sdk/fixtures/source-frame-limits.json)

## OSTFP全体を転送する目録を作る

固定5.4のパッケージを読み、各メンバーのパス、長さ、SHA-256を取得できます。生成履歴や元の音声も転送対象に含まれます。固定例 `04-portable-dsp.ostfp` では、8メンバーと2件の素材束縛が照合されます。

```js
const { project, inventory } = await makeFullProjectInventory(packageBytes, limits, 100000, 300000);
const record = inventory.original.copyBytes(); // 送信するBoundInventory
const score = project.readMember(project.scorePath); // 要求に応じて渡す原本
```

```python
result = make_full_project_inventory(package_bytes, limits, 100000, 300000)
record = result.inventory.original.copy_bytes()
score = result.project.read_member(result.project.score_path)
```

最後の2引数は順に、目録本体とBase64を含む送信用レコードの最大バイト数です。目録を後で指定する際は `inventory.inventoryIdentity`／`inventory.inventory_identity` を使います。元のZIPの識別子は `project.original.identify()` で取得できます。参照が未解決の場合や未知の必須文書がある場合は、その原因を解決してから再度作成します。

## 音楽スナップショットを編集の起点にする

固定例10の `contexts/base.ostfp` は、Score、Production、Expression、DSPと2件の素材を含む独立したOSTFPです。次の例では同梱された元のZIPを読み、その全メンバーを編集の起点として登録します。

```js
const source = project.readMember("contexts/base.ostfp").copyBytes();
const snapshot = await makeMusicalSnapshotInventory(source, limits, 100000, 300000);
const host = new EfficientCommitHost(snapshot.inventory, 32);
```

```python
source = project.read_member("contexts/base.ostfp").copy_bytes()
snapshot = make_musical_snapshot_inventory(source, limits, 100000, 300000)
host = EfficientCommitHost(snapshot.inventory, 32)
```

例10の親プロジェクトには生成履歴があるため、親のZIPをこの関数に渡すと `SDK.UNSUPPORTED_FORMAT` になります。

親の現在の演奏状態から編集を始める場合は、まず親を投影します。以前保存した生成コンテキストと現在の演奏状態は別々に扱えます。

```js
const result = await projectOstfpMusicalSnapshot(parentBytes, limits);
const { inventory } = await makeMusicalSnapshotInventory(result.snapshot.original.copyBytes(), limits, 100000, 300000);
```

```python
result = project_ostfp_musical_snapshot(parent_bytes, limits)
inventory = make_musical_snapshot_inventory(result.snapshot.original.copy_bytes(), limits, 100000, 300000).inventory
```

投影で除いたパスを `omittedMemberPaths`／`omitted_member_paths` で確認できます。元ZIPは `result.original` に残ります。リポジトリのルートで `node examples/sdk/musical_snapshot.mjs` を実行すると、固定例10の親、生成したZIP、編集に使う目録の3つの識別子を確認できます。[実行サンプル](../examples/sdk/musical_snapshot.mjs)

## 許可した素材の一部を返す

素材を要求した利用者が読める範囲を、ホスト側で先に決めます。以下の `allowedBlobs` と `allowed_blobs` は、この依頼者に共有を許可した素材だけを含む辞書です。値には完全な素材を保持するSDKの `ByteSequence` を格納します。

```js
const reply = await readBlobRange(requestBytes, "reply-1",
  request => allowedBlobs.get(request.blob.sha256) ?? null,
  { maxBlobBytes: 1048576, maxChunkBytes: 4096, maxMessageBytes: 8192 });
```

```python
reply = read_blob_range(request_bytes, "reply-1",
    lambda request: allowed_blobs.get(request.blob.sha256),
    max_blob_bytes=1048576, max_chunk_bytes=4096, max_message_bytes=8192)
```

応答には、要求された区間のバイト列とそのハッシュが入ります。固定例08では746バイトのScoreから先頭160バイトを返します。SDKは選択区間をコピーする前に、完全なScoreの長さとSHA-256を照合します。

## 生成入力を選び、同じファイルで再開する

候補OSTFPを受け取ったら、Manifestで選んだ生成コンテキストのIDを渡します。初回に得た完全ZIPの識別子を作業記録に保存しておくと、再開時にファイルの差し替えを検出できます。

```js
const input = await inspectCandidateGenerationInput(packageBytes, limits, contextId);
const resumed = await inspectCandidateGenerationInput(reopenedBytes, limits, contextId, input.archiveIdentity);
```

```python
input_view = inspect_candidate_generation_input(package_bytes, limits, context_id)
resumed = inspect_candidate_generation_input(reopened_bytes, limits, context_id, input_view.archive_identity)
```

成功時は `resumed.context` から照合済みの文書バイトを取得できます。元のOSTFPには履歴も含まれる場合があります。外部サービスへ渡す範囲はアプリケーションが別途選びます。

## 保存された代替音源の申告を表示する

5.4の代替音源について作者がどのように申告したかを表示するには、`inspectOstfp` が返す `storedRenderers.alternatives` を使います。Pythonの `stored_renderers.alternatives` でも、各要素の `relationship` と `basis` に同じ値が入ります。たとえば `approximation` と `author-declaration` を「作者が近似と申告」と表示できます。実際に再生対象になっているリージョンは `savedRegionIds`（Pythonでは `saved_region_ids`）で確認します。

## 未知の拡張を含む同梱文書を取り出す

ホストが受け取ったOSTFPのバイト列と読込上限を渡し、Manifestの `documents[].path` を指定します。次の例は `expression.json` が宣言されたパッケージ用です。返されたバイト列には、元の改行、空白、未知の拡張が含まれます。

```js
const result = await readOstfpDocumentBytes(packageBytes, limits, "expression.json");
const expressionBytes = result.member.copyBytes();
```

```python
result = read_ostfp_document_bytes(package_bytes, limits, "expression.json")
expression_bytes = result.member.copy_bytes()
```

Scoreを変更して保存する際は、拡張内の参照も編集に追従するかを確認します。宣言とハッシュが一致した文書を読むだけでは、依存関係の確認は完了しません。[APIと診断](API_REFERENCE.md#read-a-declared-ostfp-document)

能力照会、オフラインDSP、独立ホストの試験コマンドをまとめています。 [第三者向けの導入と受入試験](../docs/SDK_ADOPTION.md)

## SDKの対応機能を取得する

配布試験の成果物を入手している場合は、`verification.json` の `implementationProfiles` に記録された各JSONを開くと、SDKを起動する前にそのビルドの宣言を読めます。規格側のScore・Manifestの版は候補カタログの `wireVersions` で確認できます。[配布物の照合方法](../docs/RELEASE_POLICY.ja.md)

インストールしたSDKに問い合わせると、その実装のID、版、対応する変換方向、入力の制限を取得できます。次の例は単体のLiteとCoreを相互変換するホスト向けです。

```js
import { describeCapabilities, inspectImplementationProfile } from "ostf-sdk-development";
const profile = inspectImplementationProfile(describeCapabilities(), 16384);
const offer = profile.offers.find(item => item.id === "standalone-lite");
for (const claim of profile.claims.filter(item => offer?.claimIds.includes(item.id))) {
  console.log(claim.featureIds, claim.limitations);
}
```

```python
from ostf_sdk import describe_capabilities, inspect_implementation_profile
profile = inspect_implementation_profile(describe_capabilities(), 16384)
offer = next(item for item in profile["offers"] if item["id"] == "standalone-lite")
for claim in profile["claims"]:
    if claim["id"] in offer["claimIds"]:
        print(claim["featureIds"], claim["limitations"])
```

厳密な縮約では、再展開して元のScoreの内容を再現できるかを実データで判定します。ホストは変換時に入力バイト・出力バイト・イベント数の上限を渡し、対象外のScoreでは変換報告書の損失項目を利用できます。[SDK API](API_REFERENCE.md)

同じ照会で `serial-dsp` を選ぶと、対応するPortable DSPの版と、直列ゲイン・整数遅延の制限を取得できます。上の両言語の例で `standalone-lite` を `serial-dsp` に置き換えてください。ホストは `org.ostf.sdk.serial-gain-delay.v1` を理解できる場合に、入力グラフ、サンプルレート、バッファー上限を照合し、レンダリングAPIの結果を確認します。一般のoffer選択で返る `unknown` は、宣言だけでは要求を満たすと判定できない状態です。[レンダリング例](../examples/sdk/serial-delay.dsp.json)

### 複数のofferから選ぶ

リポジトリのルートで次の例を実行すると、固定Liteの縮約を宣言し、その依存関係が利用可能な `local-converter` を選びます。例のプロファイルは説明用です。実運用では利用先から受け取ったプロファイルのバイト列を渡してください。[使用するサンプル](../examples/sdk/implementation-offers.json)

```python
from pathlib import Path
from ostf_sdk import select_offer

profile = Path("examples/sdk/implementation-offers.json").read_bytes()
request = {"requirements": [{"module": "lite", "family": "OSTF-Lite", "version": "1.0.0",
                             "action": "convert", "featureIds": ["lite.collapse"]}]}
result = select_offer(profile, 16384, request)
print(result["selectedOfferId"])
for assessment in result["assessments"]:
    print(assessment["offerId"], assessment["status"], assessment["findings"])
```

この例では展開だけを宣言したofferの状態が `unknown`、外部エンジンが不在のofferが `unavailable` になります。すべての候補で要求の一部が未解決なら、結果の `selectedOfferId` は `None` です。元の宣言は結果の `original` から取得できます。

## Core を読み、原本を別ファイルへ保存する

ルートで基準版を展開し、TypeScript の場合は [SDK README](README.md) のビルド手順を使います。リポジトリのルートで、使う言語のコマンドを選びます。

```powershell
node examples/sdk/preserve_core.mjs reference/ostf-5.4.0/examples/02-expanded-song.ostf preserved-ts.ostf
python examples/sdk/preserve_core.py reference/ostf-5.4.0/examples/02-expanded-song.ostf preserved-py.ostf
```

サンプルは既存の出力を上書きせず、成功時に曲名、版、PPQ を表示します。原本の SHA-256 や長さが必要なら `original.identify()` を使います。例の 16 MiB 上限は SDK の検査上限です。アプリケーションでは入出力を所有するホスト側でも読み込み量を制限してください。

## Lite 1.0.0から候補Coreへ楽曲を渡す

コードを書かない小節は `null` で指定する。たとえば `{"name":"A","bars":4,"chords":["C","G",null,null]}` は最後の2小節にコードイベントを作らない。厳密にLiteへ戻すと同じ4要素が得られる。全小節にコードがない場合、正規出力では `chords` 自体が省略される。[往復試験で使う入力](fixtures/lite-collapse-cases.json)

Liteファイルを保持したまま、固定Core 5.4.0への展開、草案への移行、候補Coreの生成を順に呼び出します。以下はPythonで読み取ったLiteファイルを往復する例です。

```python
from pathlib import Path
from ostf_sdk import (
    convert_core_to_lite, convert_lite_to_core, migrate_core_to_native_draft,
    migrate_draft_core_to_candidate, project_candidate_core_to_baseline,
)

source = Path("reference/ostf-5.4.0/examples/01-song.ostfl.json").read_bytes()
limit = 100_000
fixed = convert_lite_to_core(source, limit, limit, 1000)
draft = migrate_core_to_native_draft(fixed.output.copy_bytes(), limit)
candidate = migrate_draft_core_to_candidate(draft.output.copy_bytes(), limit)
projected = project_candidate_core_to_baseline(candidate.output.copy_bytes(), limit)
lite = convert_core_to_lite(projected.output.copy_bytes(), limit, limit, 1000)
expanded = convert_lite_to_core(lite.output.copy_bytes(), limit, limit, 1000)
assert fixed.original.copy_bytes() == source
assert fixed.output.copy_bytes() == projected.output.copy_bytes() == expanded.output.copy_bytes()
```

TypeScriptでは順に `convertLiteToCore`、`migrateCoreToNativeDraft`、`migrateDraftCoreToCandidate`、`projectCandidateCoreToBaseline`、`convertCoreToLite` を `await` します。Lite側の制限は入力バイト数、出力バイト数、イベント数の順です。固定Coreに戻した後で、厳密なLite変換が拒否された場合は、診断を呼び出し元に返して元のScoreを保持します。

## 呼び出し側で扱う結果

Core の取得結果で UI に曲名や PPQ を表示できます。エラー時は TypeScript の `SdkError.diagnostic.code`、Python の `SdkError.diagnostic.code` を分岐に使います。`SDK.RESOURCE_LIMIT` にはサイズや深さ、`SDK.UNSUPPORTED_FORMAT` には版や対応外の保管方式が該当します。検査失敗時にもホストが保持している入力バイトは変わりません。

OSTFP には `inspectOstfpPrefix` / `inspect_ostfp_prefix` を使用します。結果のスコープは `local-header-prefix` です。Manifest と明示素材束縛の検査には以下のパッケージAPIを使います。

DAWやプラグインでは、解析や I/O を非リアルタイム側で行い、入力サイズの制限と出力先の決定をホストに置きます。保存操作では元の `ByteSequence` を使い、将来の編集処理では変更後の新しい原本を扱います。

[API と診断一覧](API_REFERENCE.md) · [OSTF Tools相互運用草案](../spec/6.0/OSTF_TOOLS_DRAFT.ja.md)

## OSTFPを検査し、原本を保存する

```powershell
node examples/sdk/inspect_ostfp.mjs reference/ostf-5.4.0/examples/04-portable-dsp.ostfp preserved-ts.ostfp score-ts.ostf
python examples/sdk/inspect_ostfp.py reference/ostf-5.4.0/examples/04-portable-dsp.ostfp preserved-py.ostfp score-py.ostf
```

出力は新規ファイルに限定します。最後の出力先を指定するとScoreだけを投影し、省略したファイルメンバーを表示します。SDKの `readMember` にはManifestのメンバーパスを渡します。素材参照には `resolveResource` に文書パス・種別・IDを指定します。Pythonはスネークケースです。ホストはZIP内部の名前を出力先として使用せず、読み取りの上限もホスト側で適用してください。

| 変更点（未実行の確認ケース） | 期待する結果 |
|---|---|
| 中央ディレクトリのCRCだけを変更 | ローカルヘッダーとの照合で失敗 |
| 同じ名前の別表記で `Assets/x.wav` と `assets/x.wav` を登録 | 大小文字の衝突で失敗 |
| 定義済みメンバーとCRCは有効だがManifestの素材SHA-256だけが不一致 | `SDK.INVALID_MANIFEST` |
| 存在する素材に存在しない文書内のリソースIDを束縛 | `SDK.INVALID_MANIFEST` |
| 有効な追加の不透明な補助文書を保持 | 原本と対象メンバーの両方を取得でき、パスが不透明文書一覧に載る |
| 曲の主要歌詞文書IDを未定義のIDに変更 | Scoped Validatorが `SDK.UNRESOLVED_RESOURCE` を返す |

## M1 の確認ケース（実行前の期待値）

| 入力 | 期待値 |
|---|---|
| 固定版 `examples/02-expanded-song.ostf` | 曲名 `A path into the chorus`、PPQ 960、保存されたバイト列は入力と同一 |
| 同じ文書の直後に改行を追加 | 曲情報は同じ。保存されたバイト列には追加した改行が残る |
| 同じオブジェクトで `"title"` と `"ti\u0074le"` を宣言 | `SDK.DUPLICATE_KEY` |
| `ppq` を `960.00000000000001` に置換 | `SDK.NUMBER_RANGE` |
| `version` を `6.0.0` に置換 | `SDK.UNSUPPORTED_FORMAT` |
| 固定版 `examples/03-musical-expression.ostfp` | 先頭2レコードの検査対象。結果からManifestや素材の完全性は判断できない |
| 先頭の `mimetype` を圧縮方式8に置換 | `SDK.INVALID_PACKAGE_HEADER` |

## データディスクリプタの確認用入力（未実行）

以下の例は、シーク不可の出力に格納した小さなOSTFPを作成します。ZIP64オプションではScoreメンバーのローカルサイズ表現とディスクリプタを64ビットにします。この例が作るのはメンバー単位のZIP64です。

~~~powershell
python examples/sdk/author_ostfp_descriptor.py descriptor32.ostfp
python examples/sdk/author_ostfp_descriptor.py --zip64-member descriptor64.ostfp
~~~

既存のinspect_ostfpサンプルで、両入力のScoreが同じ内容で、コピーごとに元ZIPの全バイトが維持されることを確認する想定です。別の確認ケースでは、署名なしの32ビットディスクリプタは12バイト、64ビットは20バイトとし、CRCが署名値と一致しても区別します。サイズやCRCを中央ディレクトリと不一致にすると SDK.INVALID_PACKAGE_HEADER を期待します。

## Manifestと既知の補助文書の確認例（未実行）

固定5.4.0のLiteサンプルを、既存Scoreとは独立した補助文書として格納できます。

~~~powershell
python examples/sdk/author_ostfp_descriptor.py --lite-supplement reference/ostf-5.4.0/examples/01-song.ostfl.json lite-supplement.ostfp
~~~

期待値は、ManifestとLiteの識別子が一致し、source.ostfl が不透明文書一覧に現れ、読み出したメンバーが入力と同じバイト列であることです。補助入力を 02-expanded-song.ostf に替えると、生成されるManifestのSHA-256はその入力に合いますが、実体の形式識別子が違うため SDK.INVALID_MANIFEST を期待します。Manifest直下に宣言外のキーを加えるケースでも同じエラーを期待し、extensions のオブジェクト内に追加した値は原本保持の対象とします。

## Unicodeパスの確認例（未実行）

~~~powershell
python examples/sdk/author_ostfp_descriptor.py --score-path '楽譜/曲.ostf' unicode-score.ostfp
~~~

Unicode 15.0以降の正規化が利用できる環境で、読取結果のScoreパスには 楽譜/曲.ostf がそのまま表示される想定です。比較検査の例では、Straße.wav と STRASSE.wav の両方を同一ディレクトリに置くと衝突し、分解形の e と結合アクセントで構成される非NFC名はパス不正になります。Manifestだけの大文字小文字を変えた場合は、ZIP名との完全一致が失われます。

## 未束縛リソースの確認例（未実行）

~~~powershell
python examples/sdk/author_ostfp_descriptor.py --unbound-resource unbound-resource.ostfp
~~~

両SDKの inspect_ostfp 使用例にこのファイルを渡すと、Score内で宣言された demo-audio が未束縛一覧に出る想定です。明示束縛がないため resolveResource / resolve_resource は SDK.UNRESOLVED_RESOURCE を返し、元ZIPは保存できます。Reproducibilityリソースの依存先を未宣言のIDにした場合や循環させた場合は、SDK.INVALID_MANIFEST を期待します。

## ExpressionとPortable DSPの素材参照（未実行）

固定版の examples/04-portable-dsp.ostfp を inspect_ostfp の例に渡すと、外部FIR係数とProduction側サンプルの参照位置が resourceUses に現れる想定です。確認用に素材束縛だけを外した入力では unbound、素材宣言だけを除き対応する束縛も除いた入力では undeclared、係数の宣言を別種別に替えた入力では wrong-kind を期待します。元のパッケージで実際にどのグラフが再生されるかは別途評価します。

## DSP素材メタデータの確認例（未実行）

inspect_ostfp の例はグラフID一覧と参照ごとの metadataIssues（Pythonの資源参照内では metadata_issues）を表示します。直接素材を確認するには、事前に存在を確認したグラフIDで参照一覧の dspGraphId / dsp_graph_id を絞り込みます。

| 参照と素材の組み合わせ | 期待するメタデータ結果 |
|---|---|
| 係数3個、素材宣言16バイト、Manifest束縛は一致 | coefficient-byte-length。束縛状態は bound |
| グラフ48 kHz、Production素材44.1 kHz | sample-rate |
| モノ共有IRでステレオ素材を指定 | audio-channels |
| 素材総フレーム1000、開始900、長さ100 | 区間の不一致なし |
| 同じ素材で長さ101 | source-frame-range |

音声素材の実際のサンプル値、係数の有限性、再生可能性はこの確認範囲に含めません。

## Productionの選択とDSPグラフの確認例（未実行）

inspect_ostfp の例で固定版 examples/04-portable-dsp.ostfp を読むと、portable選択のデバイスについて portableDeviceDependencies にグラフID、出力側のノード、全素材参照が表示される想定です。

| 入力 | 期待値 |
|---|---|
| enabled:true、bypass:true | 選択中のグラフの素材参照を保持 |
| enabled:false | disabled、処理素材参照は空 |
| 選択グラフ内に出力未接続の素材ノードを追加 | 出力祖先に含まれなくても素材参照には残る |
| グラフの出力に二重接続 | invalid-connections |
| ソース窓 [100,200)、gate-loop [150,201) | sample-loop-range |

SDKは静的な選択を表示します。音声の再生や時間に沿った選択の評価には、別途処理が必要です。

## DSP接続の確認例（未実行）

既存の inspect_ostfp の portableDeviceDependencies から、選択グラフの status を確認します。

| 選択グラフ内の変更 | 期待値 |
|---|---|
| 1チャンネルのスカラー制御出力をgainの音声 inへ接続 | invalid-connections |
| gainの必須 in を省略、または任意 factor のみ未接続 | 前者は invalid-connections。後者は他が有効なら mapped |
| 出力に接続していないノード同士に瞬時循環を作る | instantaneous-cycle |
| 有効な1フレーム遅延を通る同じ帰還 | 他が有効なら mapped |
| delayFrames=0で帰還 | invalid-connections |

この検査の mapped は選択・接続・瞬時巡回の範囲を表します。素材側の結果や実行条件は個別に確認します。

## Productionサイドチェーンの確認例（未実行）

既存の inspect_ostfp 使用例は、機器ごとの portableDeviceDependencies 内に routing 結果を表示します。

| 入力 | 期待値 |
|---|---|
| モノのeffectグラフをステレオのdeviceIdsスロットに置く | slot-width-mismatch |
| デバイスを複数のdeviceIdsに含める | ambiguous-slot |
| 別の非masterのモノチャンネルを有効なモノ必須ポートに配線 | 接続は mapped、対象ポートは不足一覧に現れない |
| 同じ配線を無効化する | 接続は disabled、対象必須ポートは不足一覧に現れる |
| ステレオソースをモノ必須ポートに配線 | width-mismatch、対象必須ポートは不足一覧に現れる |
| 必須ポート名ではなくラベルで配線 | unknown-port |
| 同じポートを二つの接続が対象にする | duplicate-target、対象必須ポートは不足一覧に現れる |
| 任意サイドチェーンを未接続にする | 必須ポート不足の対象外 |

むすびつきが mapped でも未解決素材や実際の信号条件は別途確認します。

## Productionのルーティング確認例（未実行）

inspect_ostfp の使用例は productionRouting を出力します。Productionがなければ null です。報告の edges と issues では、解決した宣言辺と文書内の問題箇所を確認できます。

| 宣言 | 期待値 |
|---|---|
| track → bus → master、循環や参照切れなし | not-detected |
| track → bus の出力と bus → track上のeffect のサイドチェーン | detected。サイドチェーンを無効にしても宣言グラフ上の結果は同じ |
| trackから未宣言チャンネルへのセンド。他に循環なし | unknown-channel と indeterminate |
| サイドチェーン対象デバイスが複数チャンネルに属する | invalid-sidechain-target。対象チャンネルを推定せず、他に循環がなければ indeterminate |

これらは宣言の照合結果です。再生経路や実際の信号可用性の判定には、装置の選択・時間状態・素材の追加検査が必要です。

## 保存時Audio Region選択の確認例（未実行）

inspect_ostfp の使用例は playback を出力します。保存時選択に対する直接ソース素材の範囲を、portableDeviceDependencies の選択中DSP素材と併せて参照できます。

| 宣言 | 期待値 |
|---|---|
| ミュート済みTake候補 | candidate ／ not-required |
| activeCompId のミュートされていない実体化出力 | selected-comp。ソース用途・フレーム範囲・束縛を検査 |
| activeCompId が null のグループでミュート済みのComp出力 | inactive-comp ／ not-required |
| 非選択Comp出力をミュートせず保存 | conflict ／ selection-conflict |
| 選択済みのRegionが素材末尾を1フレーム越える | source-frame-range |

この報告は保存値を使います。Visit・ライブ選択やオートメーションを含む再生前提は今後の作業です。

## 保持レンダーと装置状態の確認例（未実行）

固定版 examples/05-dsp-fallback.ostfp を inspect_ostfp の使用例で読むと、storedRenderers に代替音声とRegionの関連付けが表示される想定です。

| 宣言 | 期待値 |
|---|---|
| native選択で有効な装置が束縛済みpluginStateを参照 | 状態は bound、保存時選択の前提に含む |
| 同じ状態を保持した装置をportable選択にする | 状態を報告するが、保存時nativeの前提から外れる |
| 代替音声は束縛済みで、参照Regionはミュート中 | 音声は bound、savedRegionIds は空 |
| 代替記録と参照Regionが別々の素材を指す | region-asset-mismatch |
| 宣言範囲のTick終端が安全な整数上限を越える | invalid-coverage-range |

比較は宣言と束縛を対象とし、再生や元信号の置き換えは行いません。

## 有限Visitの音声Comp確認例（未実行）

訪問前の保存時検査結果とは別に、既知のPlan IDとVisit IDを指定します。第三引数は交差判定の上限です。

~~~javascript
const visit = pkg.inspectAudioVisit("plan.example", "visit.example", 10000);
console.log(visit.groups, visit.slices);
~~~

~~~python
visit = package.inspect_audio_visit("plan.example", "visit.example", 10_000)
print(visit.groups, visit.slices)
~~~

対応するPlan／Visitを持つ確認入力で、Visitが [0,100) と [200,300) を選択し、通常Regionが [80,220) にある場合、[80,100) と [200,220) の二つのソースTick区間を期待します。Comp上書きがないときは保存時選択を使い、明示のnullではグループの出力を選ばず、候補Regionも追加されません。交差判定上限を超える場合は SDK.RESOURCE_LIMIT を期待します。

## 自由ライブ起動のComp選択例（未実行）

対象グループがcycle方式で候補A、Bをこの順に宣言する場合、0始まりの起動番号2はAに戻ります。

~~~javascript
const selected = pkg.inspectLiveAudioComp("group.example", { launchIndex: 2 });
console.log(selected.compId, selected.regionIds);
~~~

~~~python
selected = package.inspect_live_audio_comp("group.example", launch_index=2)
print(selected.comp_id, selected.region_ids)
~~~

manualでnull／Noneを明示すると無音を選択します。random／weightedではホストの抽選値を unitDraw／unit_draw で渡します。値を渡さない動的選択は理由付きで保存時選択に戻ります。この例は選択結果を返し、再生を開始したり保存時Regionのmuteを書き換えたりしません。

## Visit境界と音声位相の確認例（未実行）

inspectAudioVisit / inspect_audio_visit の segments で、Visit内の開始Tickは0から始まります。ソース [0,100) の直後に [100,200) が来れば continuous、[200,300) が来れば hard-cut を期待します。いずれも第二区間のVisit内開始は100です。

長さ1920 Tick、11025フレーム、開始フレーム0のfit Regionを途中の960 Tickから読むと、phaseの開始分子は "10584000"、分母は "1920" となり、理想位置は5512.5フレームです。元のRegionに対するフェード用オフセットも960 Tickのまま保持します。nativeでは元のフレーム窓が表示され、実際のフレーム位置にはソーステンポの積分が必要です。

## nativeモードのソース位相（未実行）

PPQ 960、120 BPM、48000 Hzで、Region開始から960 Tickのソース位置には "24000"/"1" を期待します。Regionの宣言フレーム窓が [0,24000) なら、この位置からのsliceは exhausted-at-entry です。途中にテンポ変更がある場合は、Region開始からsliceまでにVisitが省略した区間も元のBPMで積分します。

Region開始時のテンポが存在しなければ missing-tempo を期待します。maxChecks には従来の交差判定に加えてテンポ区間の計算も含めます。この結果は宣言上の位相で、デコード済み素材の全長を検証しません。

## Productionオートメーションの確認例（未実行）

~~~javascript
const values = pkg.inspectProductionAutomation(960);
~~~

~~~python
values = package.inspect_production_automation(960)
~~~

例えば静的gainDb=-12、最初の点がTick 960で-6なら、Tick 959では static／-12、960では point／-6 を期待します。後続点がTick 1920で0、linearならTick 1440でlinear／-3です。点より前のopaque deviceパラメータは unresolved-baseline、Region終端のオートメーションは outside-region となります。Visitが中間の点を通らなくても、元レーン全体から値を求めます。

## 指定Tickの再生前提（未実行）

~~~javascript
const snapshot = pkg.inspectPlaybackAt(960);
~~~

~~~python
snapshot = package.inspect_playback_at(960)
~~~

普通RegionのmuteがTick 960で解除される場合、そのTickでは直接ソース素材の検査が行われる想定です。チャンネルmuteは別に表示されます。装置がTick 960で有効化され、バイパス中でも、選択されたportableグラフの素材参照は必要な前提に残る想定です。元パッケージと保存値は変更されません。

## 指定Tickの経路条件の確認例（未実行）

inspectPlaybackAt / inspect_playback_at の routing を確認します。送信元チャンネルがミュートなら通常出力とセンドは muted。センドenabledがオートメーションでfalseになったTickでは disabled です。対象スロットとポートが解決済みで対象装置が有効なportableサイドチェーンの場合、followMute:falseなら送信元がミュートでも passes、trueなら muted を期待します。サイドチェーンは masterPathChannelIds に寄与しません。宣言グラフに循環や不備がある場合、その一覧はnullです。

## Solo／SoloSafeの確認例（未実行）

inspectPlaybackAt / inspect_playback_at の routing.solo を確認します。solo busへつながる唯一のセンドがTick 960で無効になる場合、そのソースは自身のsolo／soloSafeがなければTick 960の選択から外れます。soloSafeのbusだけでは別の上流ソースを選びません。ミュートされたsoloソースは選択一覧に残ってもmaster経路には載りません。条件を通過する側鎖も、上流が未選択なら eligibleSidechainIds に出ません。

## 有限Visitの指定Tickの確認例（未実行）

~~~javascript
const snapshot = pkg.inspectVisitPlayback("plan.example", "visit.example", 100, 10000);
~~~

~~~python
snapshot = package.inspect_visit_playback("plan.example", "visit.example", 100, 10_000)
~~~

ソース [0,100) と [200,300) からなるVisitなら、Visit相対Tick 100は第二区間のソースTick 200を指します。点の直前Visitの値は使わず、ソースTick 200のオートメーションを評価します。上書きされたComp出力には一Tick分の位相が表示されます。明示無音の場合は管理出力を要求せず、普通Regionには独立したmute規則を適用します。Visit終端の指定は SDK.INVALID_ARGUMENT を期待します。

## 有限VisitのCore Track入力（未実行）

inspectVisitPlayback / inspect_visit_playback の scoreTracks / score_tracks を参照します。

| 入力 | 期待値 |
|---|---|
| Track.enabled が省略され、明示Partがfixed | enabledはtrue、fixed-input、実現方針の出典はpart |
| Track.enabledがfalseで同じProductionチャンネルに独立したAudio Regionがある | Core側はtrack-disabled。Regionは自身の選択とミュートで別途評価 |
| 明示PartがなくPlan既定がunspecified | unspecified |
| Partがopen | requires-realization |
| Core Trackに対応するProductionチャンネルがない | channelIdと経路フラグはnull、Coreの状態は引き続き報告 |

この一覧はTrack単位の入力条件です。実際のNote発音やホストのレンダラー動作は含めません。

## fixed Visitのゲート確認例（未実行）

inspectVisitPlayback / inspect_visit_playback の fixedEvents / fixed_events を参照します。ソース [0,100)、[100,200)、[300,400) で発音90・終了350のノートは、ソース100で onset:false、終了200、cut:true を期待します。ソース300で元のノートを再発音しません。ソース100に同じNoteを対象とするMIDI参照があれば target-active、切断後にあれば target-not-active を期待します。

保存時のCompが A、指定Plan／Visitが B を選ぶ場合、B の実体化済み出力Clipのみがグループ内の入力です。B の保存時フラグは保持されます。上書きが明示的に null の場合はグループの候補・出力がすべて入力から外れます。上書きが省略された場合は A の出力を使います。

Clip Choiceの確認例（未実行）。候補 A が Clip 1・2、候補 B が Clip 2・3 を参照し、current のグループが B を選ぶ場合、保存時に有効な Clip 2・3 だけが候補内の発音対象です。選択が null なら三つとも除外し、グループ外の有効Clipは引き続き照会できます。

外部MIDI初期状態の確認例（未実行）。Visitのソース区間が [0,100)、[200,300)、[300,400) で、有効Clipにノート参照のないCCがソース150にある場合、ソース200と300の照会では、入口200とイベント150を示す警告を返します。ソース200に記録したProgram Changeはソース200のイベント一覧に現れます。省略されたチャンネルは null とします。

経路の確認例（未実行）。Trackが `busId:"synth"`、`mode:"singleChannel"`、`channel:3` を持ち、文書に `synth` が一つある場合、チャンネルを省略したCCの警告は元の `channel:null` と、`busStatus:"resolved"`、`effectiveChannel:3` を返します。同じチャンネル番号でも別Busは別経路です。Bus参照先がない場合は `missing` を返します。

入口順序の確認例（未実行）。同じ入口Tick、同じ解決済みBus・チャンネルのCC 0とProgram Changeで、CCの `order` が省略され、Program Changeの `order` が1なら、両方のキーが1となり `tied-key` を返します。Program Changeが2なら、両方が `unique-key` になります。連続結合点を照会した場合も、入口診断は連続区間の最初のTickを参照します。

入口の値の確認例（未実行）。同じ解決済みBus・チャンネルの入口で、CC 7に順序1で値80、順序2で値96を記録すると、CC 7は `explicit` で96を返します。順序2にCC 7をもう一つ記録すると `tied-key` で値はnullです。CC 11が記録されていなければCC 11の行は出ません。Program Changeの値の一覧にはプログラム番号を載せます。

バンクの確認例（未実行）。同一入口Tickと同一Bus・チャンネルで、CC 0が順序1で値5、CC 32が順序2で値9、Program Changeが順序3なら、関連するバンクの上位値5、下位値9を `explicit` で返します。CC 32が省略されれば `missing-bank`、Program Changeと同じ順序3なら `ambiguous-order` です。

Clip重複の確認例（未実行）。同一Takeの [0,100) と [100,200) は隣接するため許容されます。[99,200) に変えると同一Takeでは重複エラーになりますが、別Takeの候補として保存できます。同一Trackでグループが [0,200) のとき、グループ外のClip [190,210) は重複エラーになります。

アンカーと親の確認例（未実行）。グループ [80,120) は Section [0,100) と交差するのでアンカーとして指定できます。[120,200) のSectionは接するだけなので照会エラーです。同じグループの A→B→C は有効ですが、C→A を加えた循環や、別グループのTake IDを親として指定した場合は照会エラーを期待します。

保存済みVisit上書きの確認例（未実行）。固定Trackのグループ [100,200) に対して、別PlanのVisitが [0,100) と [200,300) を選ぶ場合、その上書きはグループと交差しないため照会エラーです。Visitが [190,210) を選び、ローカルCompまたは明示的なnullを指定する場合は参照検査を通る想定です。

Productionの確認例（未実行）。Audio Take Groupが [100,200) にあり、照会するVisitが [0,100) の場合でも、別のVisitに保存された上書きは点検されます。そのVisitが [150,180) を選び、同じAudio Take GroupのComp IDを指定していれば参照検査を通る想定です。存在しないComp IDや、同じPlan／Visitの上書きが二つある場合は照会エラーを期待します。

Audio Take Groupのアンカーと親の確認例（未実行）。[100,200) のグループは [150,220) のSectionをアンカーにできます。Sectionを [200,220) に変更すると接するだけなので照会エラーです。同一グループのTake Aの親にBを指定でき、Bの親をAにすると循環エラーです。

Audio Compマップの確認例（未実行）。[100,200) のグループで、Take T の候補Region Rが [120,180) にある場合、無音 [100,120)、T/R [120,180)、無音 [180,200) の編集マップは区間検査を通る想定です。sourceの末尾を181にするとRの範囲を超えるため照会エラーです。

トランジションの確認例（未実行）。AからBに切り替わるTickが150で、両候補が [140,160) 全体を覆う場合、窓 [140,160) は接続点と候補範囲の検査を通る想定です。窓を [150,160) にすると接続点が始端になるため照会エラーです。`equalPower` を使う場合、出力モードは `rendered` が必要です。

実体化済みフェードの確認例（未実行）。`regions` の宣言窓が [140,160) で、出力Regionが [100,160) と [140,200) の場合、前者の `fadeOutTicks` と後者の `fadeInTicks` がともに20なら重複検査を通る想定です。片方が19、または対応する宣言がない場合は照会エラーです。

素材範囲の確認例（未実行）。長さ60 Tickの候補Regionでフェードイン20・アウト40は許容され、アウト41は照会エラーになります。素材の宣言フレーム数が48000の場合、開始47000・長さ1000は許容され、長さ1001は照会エラーになります。

クロップの確認例（未実行）。開始フレーム0・1000フレームの `fit` 候補が [0,100) を占めるとき、同じ素材とピッチ方針で [20,60) を出力するなら、開始200・長さ400で `exact` を期待します。開始200で長さ1000を流用すると、レートが変わるため `differs` を期待します。

端数とゲインの確認例（未実行）。開始0・100フレームを [0,3) に割り当てた `fit` 候補の [1,2) を切り出すと、理想の開始と終了はそれぞれ100/3と200/3フレームです。候補の `gainDb` が -3、出力が -2 の場合は `gainStatus:"differs"` となります。丸めた値は照会結果から自動で書き戻されません。

フェード包絡の確認例（未実行）。候補が [0,100)、フェードインが20 Tickの場合、[0,40) を切り出してフェードイン20を維持すれば `fadeStatus:"exact"`、[20,40) の出力に新しくフェードインを付ければ `differs`、[10,40) で元のフェード途中から切り出せば `unrepresentable` を期待します。

Audio Takeの区間確認例（未実行）。候補 [100,130) と [130,160) は同一Takeで許容されます。[129,160) に変えると同一Take内の重複エラーです。グループが [100,200) のチャンネルに未所属Region [190,210) があれば、ミュートの有無にかかわらず照会エラーを期待します。別チャンネルの同じ区間はこの検査の対象外です。

選択履歴の確認例（未実行）。削除済みComp `old` を履歴の `sequence:2` に保持し、`sequence:5` に `compId:null` を記録できます。`old` を `liveSelection` の `cycle` 候補に加えたり、履歴の順序を5から2へ戻したりすると照会エラーです。有限Visitでは指定されたVisitの選択を使います。

グループIDと保存時選択の確認例（未実行）。別TrackであってもCore Take Groupの同一IDは重複エラーです。`open` のTrackで `activeCompId` がグループ内に存在しない場合もエラーを期待します。ProductionのBusを所有チャンネルにしたAudio Take Groupは、未選択かつ無音でも `invalid-take-group-channel` の診断対象です。

Validatorの確認例（未実行）。Coreの2番目のグループが1番目とIDを共有し、2番目の `activeCompId` がグループ内に存在しない場合、`validateCoreTakeGroups` / `validate_core_take_groups` は `/takeGroups/1/id` に `duplicate-id`、`/takeGroups/1/activeCompId` に `unresolved-active-comp` を返す想定です。

パッケージValidatorの確認例（未実行）。Production文書の先頭Audio Take Groupで `activeCompId` が未解決なら、文書のManifestメンバーパスと `/audioTakeGroups/0/activeCompId` を持つ `missing-active-comp` を返す想定です。Production文書のないパッケージは `productionPresent:false`（Pythonは `production_present`）で区別します。

Audio Visit上書きの確認例（未実行）。先頭グループの2番目の上書きが参照するVisitで、ソース区間とSection一覧が同時に指定されている場合、Production文書の `/audioTakeGroups/0/visitSelections/1/visitId` に `invalid-visit-source` を返す想定です。

liveポリシーと履歴の確認例（未実行）。最初のCore Take Groupの2番目のlive候補が1番目と同じCompを指す場合、`/takeGroups/0/liveSelection/candidates/1/compId` に `duplicate-live-comp` を返す想定です。2番目の履歴でsequenceが減少していれば、`/takeGroups/0/takeSelectionHistory/1/sequence` に `invalid-history-sequence` を返します。

Sectionアンカーと親TakeのValidator確認例（未実行）。先頭グループが存在しないSectionを指定した場合、Coreでは `/takeGroups/0/sectionId` に `unresolved-section-anchor` を返す想定です。Take A→B→A をこの順序で保存した場合は、循環を閉じるBの `/takeGroups/0/takes/1/parentTakeId` に `cyclic-parent-take` を返します。

区間のValidator確認例（未実行）。最初のCore Takeに [0,100) と [99,200) の候補Clipを指定した場合、後続候補の `/takeGroups/0/takes/0/clipIds/1` に `overlapping-take-candidates` を返す想定です。別Takeの候補同士の重複は許可されます。

CompマップのValidator確認例（未実行）。グループ [0,200) に対してCompが [0,80) と [90,200) を保存している場合、2番目の区間の `/takeGroups/0/comps/0/compRegions/1/startTick` に `comp-map-gap` を返す想定です。同じ区間が別Takeの候補を参照している場合は、`clipId` に `unresolved-comp-source` も返します。

出力のValidator確認例（未実行）。source区間があるCompで `outputClipIds` が空なら、`/takeGroups/0/comps/0/outputClipIds` に `comp-output-presence` を返す想定です。保存時に選択されていないCompの出力Clipが `enabled:true` の場合、該当する出力参照に `saved-material-flag` を返します。

NoteのValidator確認例（未実行）。候補Note S から出力Note A へのリンクを二度保存すると、2番目の `noteLinks` 項目に `duplicate-comp-note-link` を返す想定です。無音 [100,200) に有効な出力ゲート [80,101) が交差すると、出力Clipの該当Noteに `comp-note-in-silence` を返します。

Audio CompのValidator確認例（未実行）。窓 [140,160) に対し保存フェードが19 Tickなら、`/audioTakeGroups/0/comps/0/transitions/0` に `transition-fade-mismatch` を返す想定です。

素材範囲のValidator確認例（未実行）。最初の管理対象Regionで、長さ60 Tickに対しフェードイン20・アウト41を指定した場合、`/audioRegions/0/fadeOutTicks` に `region-fade-total` を返す想定です。素材の宣言フレーム数を超える場合は `/sourceFrameCount` に `region-frame-window-outside-asset` を返します。

元のゲインが -3 dB、出力Region 2のゲインが -2 dBの場合、期待する診断は `/audioRegions/2/gainDb` の `crop-gain-differs` です。端数フレームによる位相差は、両CLIの `cropCheck.idealFrameRange` で確認できます。PythonのSDKからは `crop_check.ideal_frame_range` に開始・終了の順でアクセスします。[100フレームを3 Tickに割り当てた場合の入力と出力](../examples/sdk/validator-diagnostics.ja.md#音声compの端数フレームを確認する)

Core Visit上書きの確認例（未実行）。先頭グループの先頭上書きが存在しないPlanを参照すると、`/takeGroups/0/visitSelections/0/performancePlanId` に `unresolved-finite-visit` を返す想定です。Planは存在し、その中のVisitだけが存在しなければ `/visitId` を示します。

Clip Choiceの確認例（未実行）。currentの先頭グループで存在しない候補を選ぶと、`/clipChoices/groups/0/selectedCandidateId` に `unresolved-clip-choice-selection` を返します。同じグループ内の複数候補がClipを共有することは許容し、Take Group管理下のClipを参照した場合には `clip-choice-take-conflict` を返します。

依存参照の確認例（未実行）。current の `clipChoices.dependencies.refs[0]` が存在しないTrackを指す場合、`/clipChoices/dependencies/refs/0/id` に `unresolved-clip-choice-dependency` を返します。同じデータが stale の場合は参照を保持し、欠落診断は出しません。参照の記述形式と同一組の重複は状態にかかわらず点検します。

ハーモニーと歌詞の確認例（未実行）。current の依存が `type:"chord"` と `id:"c1"` を指定し、`harmony.chords` に `c1` が一つあれば解決します。歌詞の `type:"lyricUnit"` が `lyrics.units` にないIDを指せば `unresolved-clip-choice-dependency` を返す想定です。同じIDが別種別に存在しても、その参照の解決には使いません。

素材と識別情報の確認例（未実行）。`type:"resource"` はCoreの `resources` にあるIDを参照します。`type:"credit"` は `song.credits`、`type:"contributor"` は `contributors` を照会するため、同じ文字列でも型によって参照先を区別します。素材のURIへのアクセスは行いません。

### 独立Coreの曲名変更（確認例は未実行）

TypeScriptでは `await replaceCoreTitle(source, expected, "新しい曲名", limit)`、Pythonでは `replace_core_title(source, expected, "新しい曲名", limit)` を使います。`expected` は編集前に取得した正確な原本のSHA-256とバイト長です。例えば `/song/title` が変わる間も `extensions` の空白、数値の表記、キー順序を保持します。元と同じ曲名なら原本と同じバイト列が返ります。

`previewCoreTitleEdit` / `preview_core_title_edit` で編集前後のSHA-256・バイト長、元と新しい曲名、変更箇所を確認できます。適用時はプレビューの原本識別子を `replaceCoreTitle` / `replace_core_title` に渡します。例えば原本が別の編集で更新された場合は識別子が一致せず、`SDK.STALE_ARTIFACT` になります。同じ曲名なら変更箇所は空で、両方の識別子が一致する想定です。

OSTFPでは `previewOstfpScoreTitleEdit` / `preview_ostfp_score_title_edit` を使います。Production文書付きなら、ManifestとProduction文書の `/score/sha256` およびManifestの対応する `/documents/{index}/sha256` が影響箇所に並ぶ想定です（未実行）。

最小OSTFPでは、プレビューのパッケージ識別子を `replaceMinimalOstfpScoreTitle` / `replace_minimal_ostfp_score_title` に渡します。出力は `mimetype`、`manifest.json`、元のScoreパスの順の保存形式ZIP32です。Scoreの曲名とManifestのScore SHA-256を更新し、独立したManifestの表示名は保持します。

ローカル素材がある場合は `replaceOstfpScoreTitle` / `replace_ostfp_score_title` を使います。例えばScoreがManifestを通じて歌詞資料のローカルファイルに結び付いている場合、編集出力にも同じパス・バイト列・ダイジェスト・バインディングを保持します（確認例は未実行）。

関連文書がProduction 0.7のみの場合も、Audio Modelとホスト拡張がなければ同じAPIを使用できます。Scoreの新しいSHA-256をProductionの `/score/sha256` に反映し、変更後のProductionのSHA-256をManifestの `/documents/0/sha256` に反映します。

固定Visitの依存確認例（未実行）。`current` のClip Choiceが存在しない素材IDに依存しているとき、依存参照のJSON Pointerを `clipChoiceDependencyDiagnostics` に返し、候補Clipを持つ固定Trackを `unsupportedTrackIds` に載せます。Clip Choiceと無関係な固定Trackは引き続き照会対象です。

Compマップの確認例（未実行）。グループが [0,200)、Take T の候補Clip C が [20,100) の場合、無音 [0,20)、T/C [20,100)、無音 [100,200) は区間検査を通る想定です。T/C の終了を101にすると候補範囲を超過し、末尾の無音を削除するとグループ末尾が未被覆になるため、どちらも照会エラーを期待します。

Noteリンクと無音の確認例（未実行）。候補Note S が出力Note A と B にリンクすることは可能です。同じ S–A の組を二度記録した場合や、別Compの出力を参照した場合はエラーを期待します。無音が [100,200) の場合、出力ゲート [80,100) は境界で接するだけですが、[80,101) は無音と交差するためエラーを期待します。

### Generation Exchange 1.1 の固定例

固定5.4.0の `examples/13-generation-exchange.json` の `setup.requestProject` と `setup.resultProject` を、それぞれ対応する元OSTFPのバイトと読み取り上限とともに成果物検査APIへ渡す。要求側は同じ `setup` の `requestBytes.path`、`sha256`、`byteLength` を要求メンバー照合に使う。呼び出し側で許可された方法でバイトを取得する。ZIPを再作成すると内部文書が同じでも元のアーカイブ識別子を失う場合がある。

Submitの照合には固定例 `11-generation-submit.json` と `10-generative-portable-project.ostfp` の元バイトを使い、要求メンバーに `resources/request.json` を指定する。メッセージと復号後の要求にそれぞれ上限を渡す。

固定例13の `candidate` メッセージと `setup.jobId`、照合済みの固定例11のSubmit、元の `12-generation-candidate.ostfp` を候補照合APIへ渡す。戻り値の2つのコンテキストはそれぞれ保存バイトとして利用できる。

候補照合の固定例12では、基準・出力コンテキストの戻り値からそれぞれのScoreと既知の素材参照を確認できる。渡したOSTFP上限は外側と各内包アーカイブに適用される。

固定例13の候補を照合すると、出力選択に `out-expression` と `out-dsp` が現れ、文書ルートのポインターが解決される。必須要求IDの一覧が空であることは、候補が各必須IDを参照していることを示す。

固定例12の結果ZIPと例13の候補通知を照合すると、アクティブコンテキストの比較結果は `match` になる。比較対象は主要音楽文書と直接の論理素材バインディング。

固定例10と11をSubmit APIへ渡すと、基準コンテキストのOSTFPと、親との音楽状態の照合結果を取得できる。

固定例13のExpressionとPortable DSP出力は、選択・対象・カバー範囲のルートポインター集合が一致するため、`coverageStatus` が `corroborated` になる。

固定例12の出力Scoreの `tracks` または `timeline.sections` からIDを選び、`domain: "core"` と `type: "track"` または `"section"` の参照を作ると、対応する候補出力選択で安定IDを照合できる。

ソース長300 tickで、先行Visitが40 tick、次のVisitが20 tickなら、後者のグローバルperformance区間は `[40, 60)`。同じVisitを指定して `startTick: 39` とすると境界を越える。

5フレームのPCM WAVでは `startFrame: 2, frameCount: 3` が素材の末尾までを選ぶ。フレーム数を4にすると範囲外になる。素材は対象コンテキストのProductionバインディングから解決する。

基準Scoreの長さが100 tickの場合、continueの書き込み対象に `source-ticks` の `startTick: 100, durationTicks: 0` を指定すると末尾の点を照合できる。`readContext` や `protected` は書き込み対象を広げない。

Core Note参照では `ownerId` にNoteを含むClipのIDを、Core Clip参照ではClipを含むTrackのIDを指定する。Production素材は `domain: "production", type: "asset"` で出力コンテキストの素材IDを指定する。

`domain: "audio", type: "operation", id: "op", ownerId: "plan-b"` は出力コンテキストのProduction Audio Modelにあるplan-b内で照合する。plan-aに同名の操作があっても、plan-bで一意なら解決できる。

5フレームのバインド済み整数PCM WAVでは、continueの書き込み対象の `startFrame: 5, frameCount: 0` が素材末尾の点になる。素材IDは基準コンテキスト内のProductionのaudioSourceを指定する。

固定例13では2つの候補出力の `resourceIds` が同じ `snapshot-output` を指す。両参照箇所の照合結果はそれぞれ返り、束縛された素材の識別子を出力コンテキストのバイトと比較できる。

制約に `continuity.stateResourceIds` を指定すると、照合結果の `source` は `request` になる。選択エンジンの `configurationResourceIds` はコンパニオンから照合されるため `companion` が返る。

AudioのRenderを選択すると、対応するEdit Planと入力SourceからProduction素材までの照合結果を取得できる。素材が宣言済みでバインディングを持たない場合は `unbound` が返る。

同じ操作IDが複数のEdit Planにある場合、選択時の `ownerId` が対象を決める。波形のSource参照は `waveform.sourceId` として依存結果に現れる。

Notation Eventの `musicalObjectId` からModel Objectをたどり、その `members` が指すCore Trackの解決結果を `scoreDependencies` で確認できる。

Notation Markの `anchor.eventId` と `harmony.coreRefs` は同じ出力コンテキストのNotation EventとCore Chordへ照合される。

Audio Objectの `musicalObjectId` が指すModel Objectと、その `members` にあるCore Trackは、それぞれAudio依存とScore依存の結果から照合できる。

Render入力の `assetSha256` はSourceと束縛素材の両方に一致する必要がある。候補が古いScoreを指す場合は `scoreSha256` の照合結果が `digest-mismatch` になる。

Modelの `members` がAudio Objectを指し、そのAudio Objectが別のModel Objectを指す場合、両側の依存照合結果に後続の参照が現れる。

固定例13の候補を照合し、その戻り値を候補Validatorに渡すと、対応範囲での診断を取得できる。依存診断の `evidenceIndex` は該当出力の依存結果を参照する。

固定例13の最初のSubmissionを固定例11のSubmitに照合し、返されたJob Snapshotを次のJob State照合へ渡す。順序が古いメッセージでは現在状態が保たれる。

固定例13の候補が初回受理より後の公開順序を持つ場合、初回状態との照合では `awaiting-job-state` が返る。候補IDを列挙した状態が届いたら再照合できる。

固定例13の `statusRequest` と対応する `jobState` を、初回受理で保持した状態とともに渡す。カーソルの時点より古い応答は拒否される。

固定例13の早期キャンセルでは、応答の `requested` とJob Stateが後で報告する `cancelled` をそれぞれ扱う。成功済みジョブへの遅いキャンセルでは成功終端が維持される。

固定例13の順序0・1・3を任意の順で保持履歴APIに渡すと、存在する順序だけが整列される。候補照合結果を渡すと公開順序と一覧の整合を確認できる。

固定例13の問い合わせと応答を照合し、固定例11の照合済みSubmitとOfferを比較する。フィルター付き応答に含まれなかったCapabilityの可用性は確定しない。

固定例13の独立診断は要求ダイジェストを照合して履歴と一緒に保持できる。診断にジョブIDがなければ、戻り値でもジョブIDは未指定となる。

要求の音声形式が48 kHzで、選択Offerが44.1 kHzだけを提示する場合、該当する `audioFormat` に不一致が出る。必要な形式を別Offerが提示していても、選択Offerの結果には合算されない。

Capabilityの `engine.configurationResourceIds` に含まれるIDは、広告の `resources` とSubmitのGenerative Music素材宣言・OSTFP束縛の双方に必要になる。

480 PPQ、120 BPMの一定テンポで1920 tickの変換対象は2秒になる。上限1秒では不適合、上限2秒では範囲内となる。テンポが途中で変わる場合は現実装では未確認を返す。

480 PPQで最初の480 tickが120 BPM、次の480 tickが60 BPMなら、全体は1.5秒になる。240 tickから720 tickまでを指定した場合は0.75秒になる。

Offerの時間上限は、有限Visitの指定範囲をソース区間へ投影して検査できる。PCMの範囲では、束縛素材から確かめたサンプルレートを使う。たとえば48,000 Hzで48,000フレームの範囲は1秒となる。

同じ依頼者が同じSubmitを別のメッセージIDや別ロケーターで再送しても、バイト識別子が一致すれば台帳は既存ジョブIDを返す。

台帳を復元するときには同じサービス名前空間を指定する。失効済みジョブの再送には `IDEMPOTENCY_EXPIRED` が返り、状態喪失を記録した台帳では `SERVICE_STATE_LOST` が返る。

固定例13の終端を保存する場合は候補通知と元の結果ZIPも含める。候補一覧を保持しているのに実体が欠けていれば、チェックポイントの書き込み前にエラーになる。

提供側共同チェックポイントを更新する際は現在のストレージ版を渡す。終端後に失効させたジョブは実体の保存から外せるが、冪等性台帳の失効情報は保持する。

提供側は確定応答に含まれるSubmissionを送信できる。保存結果が不明な場合は受理を通知せず、台帳の保持状態を読み直して再送または状態照会につなぐ。

実行中の提供側ジョブの候補通知には次の順序番号を設定する。確定保存の戻り値から候補通知とJob Stateを取得でき、再送時は保持済みの候補と照合する。

ホストで認証した依頼者を提供側ジョブAPIに渡す。初回のキャンセル受付はフラグ付きの実行中または待機中状態を返し、再送で順序番号を進めない。

ワーカーは現在のストレージ版と一つ先の順序番号を持つ完全なJob Stateを渡す。候補一覧の追加とキャンセル要求フラグの更新にはそれぞれ専用APIを使う。

固定例12を移行前検査に渡すと、Generation 1.1.0を含む文書宣言と元ZIPを取得できる。旧版では同じAPIで宣言の一覧を取得でき、`inventoryStatus` が `declared-only` なら文書・素材の束縛は未検証。

単体Coreの移行前検査は、古い版のJSONと未知フィールドを元バイトのまま保持する。現行CoreのSongが存在しない旋律トラックを参照すると、Song参照診断が返る。

### インストール済みCLIのスモーク検証

TypeScript SDKの依存を準備した環境で sdk/typescript の npm run build と npm pack --ignore-scripts を実行する。生成したtgzの絶対パスを指定し、空の一時ディレクトリに npm install --offline --ignore-scripts --no-audit --no-fund で導入する。

Pythonも確認する場合は Python 3.11以上のビルド環境で sdk/python から wheel を生成し、空の仮想環境に python -m pip install --no-index --no-deps でそのwheelを導入する。ビルド依存の setuptools 77.0.3 はパッケージメタデータに固定している。

リポジトリルートで node tools/check_installed_sdk_clis.mjs INSTALLED_NPM_PACKAGE_DIR [VENV_PYTHON] を実行する。第1引数は一時インストール先の node_modules/ostf-sdk-development、第2引数は任意で仮想環境のPython実行ファイル。検査はnpmのbin対象と、指定時はPythonのconsole_scriptsをインストール済み成果物から呼び出す。配布レジストリへの送信は不要。

インストール済みCLIのスモーク検証では、原本抽出に続けて移行済みZIPの restore-source を実行し、元のOSTFPとの完全バイト一致と出力先の非上書きを確認する。

インストール済みCLIのスモーク検証で、存在しないRender履歴ID、移行記録なし、版の違う入力を区別する。異常来歴についてはProductionメンバーパス、JSON Pointer、入力のバイト保持を照合する。

### 共通のツール提案要求を組み立てる

発見記述子を `parseDraftToolDescription` で読み、ホストが実装する操作と利用可能な機能を用意する。例えばホストとツールの双方がクリップ整列の試験操作に対応するときは、次のように要求を生成できる。

```ts
const operation = "example.org/quantize-clip-v1";
const target = "clip-selection";
const host = {
  revisions: [1],
  operations: [{ operation, target, requiredHostFeatures: ["edit-transaction"] }],
};
const input = new TextEncoder().encode('{"clipId":"clip1","startTick":121}');
const request = encodeDraftToolProposalRequest(
  host, toolCapabilities, target, new Set(["edit-transaction"]), operation, input,
);
```

`toolCapabilities` は接続先から得た能力記述子を解析した値。VST3の試作では、`request` のバイトを共通提案IIDの `readToolProposal` に渡す。ツールが返した提案は操作自身のルールで検査し、選択や改訂が現在も一致する場合にだけホストのトランザクションへ渡す。Pythonでは同じ入力を `encode_draft_tool_proposal_request` で処理できる。[共通提案のAPI](API_REFERENCE.md#共通のツール提案要求)

### ノート分割提案からOSTFPの保存候補を作る

[共通サンプル](fixtures/tool-note-split-cases.json)と同じ形式の提案を用意し、選択時に得た元ZIPの識別子、Track／Clip ID、選択Note ID、ホストが予約した新規IDを `writeOstfpNoteSplits`（Pythonでは `write_ostfp_note_splits`）に渡します。分割したNoteの先頭発音は元IDを維持し、明示されたリリースベロシティ、確率0または1、ベロシティ偏差は各発音が引き継ぎます。例えば偏差+50のNoteからベロシティ80の発音を作ると、端点が130になるため保存候補は返りません。ルーティング専用Production 0.7.0がある場合はScoreへの参照も更新されます。TrackからMasterへ直接出力しつつBusへのセンドを置く構成では、Busの出力もMasterへつなげられます。出力やセンドが循環している場合、または参照先が存在しない場合は保存候補を作成できません。Channel・Sendの[オートメーション例](fixtures/tool-mixer-automation.json)も保存できます。再読込した候補を同じScore Tickで評価すると、この例のTick 480ではゲインが−6 dB、センドが無効になります。Productionに添付資料や音声素材を置く場合は、[素材束縛の例](../examples/sdk/ostfp-production-attachment.md)のように素材をZIP内に格納し、Productionの資源IDをManifestの素材IDへ明示的に束縛します。戻り値は保存候補です。現行プロジェクトの改訂を再確認し、ホストのUndo単位で採用してください。

### OSTFPのScoreに含まれる歌詞・歌唱参照を検査する

候補OSTFPを検査した後、得られたScoreの原本バイトを、上限を指定してCore参照検査に渡します。TypeScriptの例では `source` が入力バイト、`packageLimits` がホストのOSTFP上限、`maxScoreBytes` がCore検査の上限です。

```ts
const project = await inspectNativeOstfpCandidate(source, packageLimits);
const vocal = validateCoreVocalReferences(project.score.original.copyBytes(), maxScoreBytes);
console.log(vocal.documentIds, vocal.voiceIds);
```

Pythonでは `inspect_native_ostfp_candidate` が返す `project.score.original.copy_bytes()` を `validate_core_vocal_references` に渡します。5.4.0 OSTFPを対象にする場合は各言語の `inspectOstfp` または `inspect_ostfp` を使います。素材の有無や整合性は明示束縛から確認します。 [参照と素材の規格上の境界](../spec/6.0/CONFORMANCE_AND_VERSIONING.md#歌詞歌唱参照とostfp素材の境界60草案)

### 未解決のVoice参照を移行前に確認する

5.4.0のプロジェクトを移行する前に、`plan-migration` で変換の可否を確認します。たとえば次の入力に存在しないVoiceを指すVocalPerformanceがある場合、Converterは終了コード1と診断 `vocal-references-unverified` を返します。診断の `path` はOSTFP内のScoreパス、`pointer` はそのScore内の修正対象です。

```text
ostf-convert plan-migration input.ostfp
ostf-convert extract-migration-review input.ostfp score.ostf score-review.ostf
```

2行目の `score.ostf` は診断が返したパスに置き換えます。抽出結果は対象メンバーの原本バイトです。出力名は新しいパスを指定します。`sourceIdentity` は元OSTFPを、`identity` は取得したScoreを識別します。

修正を適用する場合は、ホストの編集・保存機能で、意図したVoiceと参照が一致するように編集します。新しいOSTFPのScore宣言・参照・ダイジェストを整合させて保存し、`plan-migration` を再実行します。プランの `eligible` が `true` の場合に、その入力から `migrate-draft` を実行できます。 [移行契約案](../spec/6.0/NATIVE_MIGRATION_DRAFT.md#変換手順と失敗)
