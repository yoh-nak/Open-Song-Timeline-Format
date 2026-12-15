<a id="ostf-sdk-開発者マニュアル"></a>
# SDK developer manual

[![English](../../../images/nav/lang-en.svg)](DEVELOPER_GUIDE.ja.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/sdk/DEVELOPER_GUIDE.ja.md) [![Español](../../../images/nav/lang-es.svg)](../../es/sdk/DEVELOPER_GUIDE.ja.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/sdk/DEVELOPER_GUIDE.ja.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../sdk/DEVELOPER_GUIDE.ja.md)



[Read the consonant before a note](../../../guides/en/score.md#phoneme-window) · [Read the lyrics for a selected vocal passage](../../../guides/en/score.md#lyric-window)

[Choose an SDK for your app and try the C++ and Rust examples](../../../OVERVIEW.md#choose-sdk)

SDK 0.5.0 lets you choose whether a track plays a pinned take or rests on each Visit of the same song. [Mute the accompaniment on the second pass](../../../guides/en/score.md#visit-parts)

On the editing screen of a single score, use Source Tick, and Performance Tick for play display including repits. The second time I can try different comp examples in both languages. [Chart and Procedure](../../../guides/en/score.md#visit-note-window)

[Illustrated API reference](../../../../sdk/reference/README.md)

[Try searching the note area with SDK 0.5.0.](../../../guides/en/score.md#note-window) · [The API argument and return value.](API_REFERENCE.md#read-a-lite-note-window)

If you want to integrate the distribution version into a new application,[Images with the installation procedure.](../../../guides/en/start.md)or[Codex and Claude Code.](../../../guides/en/build.md)You can start from.

[Delivery of code spacecraft.](../../../guides/en/score.md) · [collaboration and creation.](../../../guides/en/sessions.md) · [Introduction of Audio Processing.](../../../guides/en/audio.md)

[MIDI](../../../guides/en/score.md#midi-messages) · [JavaScript](../../../../examples/sdk/score-expression/read-midi.mjs) · [Python](../../../../examples/sdk/score-expression/read-midi.py)

<a id="分散生成再現性のある新規プロジェクトを開く"></a>
## Opening a new, distributed and reproductive project.

[Use only a standard library.](../../../../examples/sdk/full_companions.py)The `python examples/sdk/full_companions.py exercise.ostfp` and execute it. Identify the unused output name. Snapshot ZIP that has stored the original music status, is shared by the generated context and reproductive document. The same resource ID for each document. `base` Therefore, the reference document pass and type are also specified.

```python
from pathlib import Path
from ostf_sdk import OstfpLimits, open_project

limits = OstfpLimits(max_archive_bytes=2_000_000, max_expanded_bytes=2_000_000, max_members=16)
project = open_project(Path("exercise.ostfp").read_bytes(), limits)
snapshot = project.resolve_resource("generation.json", "generationResource", "base")
assert open_project(snapshot.copy_bytes(), limits).score.original.copy_bytes() == project.score.original.copy_bytes()
```

The ZIP. `ostf-validate --auto exercise.ostfp` After running, the production snapshot’s real job and the owner’s other resources are combined, and the reference graph of reproductive documents is also checked. If the snapshot score is replaced by another song, all external SHA-256 is re-calculated. `generation.json` The `/contexts/0/projectResourceId` Returning the diagnosis.

TypeScript in the same entry. `openProject` and `resolveResource("generation.json", "generationResource", "base")` to use. The above example is to verify that the original score byte coincides. The execution of the sound source, the transfer of authority for the session, and the adoption of the producing candidate, each requires appropriate operations.

<a id="単体スコアとプロジェクトを同じ入口で開く"></a>
## Open a single score and project at the same entrance.

DAW, Web Applications, and Converter will deliver the jobs received. Get the name from the return value.`original` You can recover the same work from entrance. When resolving the asset, keep the OSTFP controller. For example, the maximum entrance is 2 MB, the total extension is 2 MB, and 100 members.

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

<a id="自作スコアを新規プロジェクトとして保存する"></a>
## Save your self-made scores as a new project.

[The 6.0 scores.](../../../../examples/sdk/empty-score.ostf)The 960 PPQ, 120 BPM and 4/4 are available for new projects without note and asset. The above example. `limits` I read this file. `scoreBytes` or `score_bytes` Use to specify the project ID and display name that the host manages.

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

The title of the Manifest is specified by the calling party and the title and full bit of the Score stored will be kept original. The 5.4 score can be used in the same procedure. When saving an existing project with additional asset, use the entire project manager.

<a id="portable-dspでステレオ音声を遅延させる"></a>
## Portable DSP delays stereo sound.

Examples of OSTFP. `inspectOstfp` or `inspect_ostfp` and open. In comparison with the host’s 48 kHz stereo input, the graph doubles the vibration width and delays two frame. The following Python example processes the entries of one frame and two frame tells.[The entrance project.](../../../../examples/sdk/serial-delay.ostfp)and[Definition of graph.](../../../../examples/sdk/serial-delay.dsp.json)

```python
import struct
options = dict(sampleRateHz=48000, channels=2, includeTail=True,
               maxFrames=3, maxNodeSamples=12, maxDelaySamples=4)
result = render_portable_dsp_serial(project, "delayed-inversion", struct.pack("<2d", 1, -0.5), options)
if result["status"] == "complete":
    print(struct.unpack("<6d", result["output"].copy_bytes()))  # (0, 0, 0, 0, -2, 1)
```

by TypeScript. `await renderPortableDspSerial(project, "delayed-inversion", inputF64le, options)` to use. Input and output are both small-indyans, keeping the channel order within the frame. The sample. `compensationFrames` It is one, so when the host places the song, it pulls one from the position of the output frame. When unlimited values occur. `failure` The position and `completedFrames` to verify it.

<a id="保存したjsonをバイト単位と値単位で比較する"></a>
## Compare the saved JSON by byte and value units.

After deploying the standard material and building TypeScript, run one of the following from the root of the repository.

```text
node examples/sdk/observe_equality.mjs
python examples/sdk/observe_equality.py
```

Two files in fixed example 09 represent the same value as JSON, while the saved byts differ in 25 bytes and 36 bytes. The example is `different-stored-bytes` Evaluate and issue a document with four Observations on the standard output. The end. `unmet` In this case, the first three of these works were kept by the author. `not-run` and is. The original OSTFP can continue to be referred. When integrating into your host, give the real observer and platform and match the target project with the original document attached to the results SHA-256 .[Usable comparison and maximum limit.](API_REFERENCE.md#record-a-packaged-equality-observation)

<a id="expressionのカーブを曲の時計で読む"></a>
## Read the expression curve with the song clock.

The fixed case 03. `inspectOstfp` or `inspect_ostfp` Open and search for the energy of 15,360 Source Tick from the curve. The limit of reading is three points recorded in this line.

```ts
const sample = await sampleExpressionSourceLane(project, "energy.main", 15360, 3);
console.log(sample.value, sample.unit); // 0.5 normalized
```

```python
sample = sample_expression_source_lane(project, "energy.main", 15360, 3)
print(sample["value"], sample["unit"])  # 0.5 normalized
```

This value is calculated from the point of Lenin. There is no change to the sound price, such as 64-minute note, and if you transfer the position within the clip, then replace it to the position above the score. In the end 61,440 there are no values, and the first note of the score remains the speed 80 that the author has saved. The version used for calculation is a return value. `archiveIdentity` and `expressionSha256` I can fit.[Examples and boundaries.](../../../../sdk/fixtures/expression-source-lanes.json)

<a id="expressionの値をノートのベロシティへ写す"></a>
### Write the expression value to note’s velocity.

The fixed case 03. `velocity.main` The energy of the curve is 0.25 to 40-120. The following example is that the host verifies the limitations on this note in this entry and uses it after allowing 60 suggestions. The real hosts use the digest that they have kept during review.

```ts
const permits = request => request.archiveSha256 === reviewedArchiveSha256 &&
  request.trackId === "lite.melody" && request.clipId === "lite.clip.1" &&
  request.noteId === "lite.note.1.1" && request.atTick === 0 && request.velocity === 60;
const { report } = await interpretExpressionVelocity(project, "velocity.main", "measured.1", 3, permits);
console.log(report.evaluations[0].value); // 60
```

Python is the same test. `interpret_expression_velocity(project, "velocity.main", "measured.1", 3, permits)` I give it. The competition is interpretation ID. `velocity.conflict`Set up a maximum of 4 points. Due to the same level of two runs have different values, the result `priority-tie`and Even after any calculation, the score is stored at 80 and the host will check the brightness of the input before the recruitment.[Execute Case](../../../../sdk/fixtures/expression-velocity.json)

<a id="編集前後のスナップショットから提案を作る"></a>
## Make a Snippshot before editing.

Fixed 5.4 OSTFP before and after editing. Use the same project ID for both and pack the necessary documents and assets. If you want to start with a parent project including history, first. `projectOstfpMusicalSnapshot`／`project_ostfp_musical_snapshot` Create a music snapshot.

Fixed example 08 input examples allow the change of the score song name and revision ID and protect the timeline, lyrics and track. The entry example. `origin` and `authored-fixture` is . The proposals made by the user. `user-authored` I designate them.[The entry example.](../../../../examples/sdk/score-proposal-intent.json)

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

The recipient receives a message and two directories. TypeScript has a list. `baseInventory.original`and`resultInventory.original`In Python. `base_inventory.original`and`result_inventory.original` You can get a transfer job. The recipient can reuse the ID of the catalog that is kept and request the asset that is missing. Public API returns the diagnosis at the time of making the proposal when changes outside the declaration or changes in protected values are found.

<a id="テンポが変わる区間を秒数上限と比較する"></a>
## Comparing the range of time change to the maximum number of seconds.

Use Source Tick for the area. Please give the original of the candidate Score and the JSON original of the selected Offer. In the following example, you will choose from 480 Tick to 960 Tick points. The first 480 Tick is 0.48 seconds and the remaining is 0.24 seconds, so the upper limit is just 0.72 seconds.[Use of Score.](../../../../examples/sdk/decimal-clocks.candidate.ostf)

```js
const offer = new TextEncoder().encode('{"maxDurationSeconds":0.72}');
const status = compareCandidateSourceDurationLimit(scoreBytes, offer, 50000, { startTick: 480, durationTicks: 960 });
```

```python
status = compare_candidate_source_duration_limit(score_bytes, b'{"maxDurationSeconds":0.72}', 50000,
                                                 start_tick=480, duration_ticks=960)
```

In the same area of the same song. `compareDraftVisitDurationLimit`／`compare_draft_visit_duration_limit` Use and specify the Plan ID and Visit ID. the example. `reversed` The plan starts from the fast B zone, so 480 Tick is 0.24 seconds from the start of playing.

<a id="音声素材の末尾から03秒を選ぶ"></a>
## Select 0.3 seconds from the end of the sound asset.

The fixed example. `04-portable-dsp.ostfp` If you are moving to the candidate version, the production `source-audio` It has a 48,000 Hz and 48,000 frame sound. From the 33,600 frame to the end it will be 14,400 frame. Despite the pace of the track that has set the asset, the asset is just 0.3 seconds on its own clock.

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

The results of both. `within-limit` is . The original top. `0.299999999999999999` to replace it. `incompatible` will be. The asset ID is the asset ID in the Production document. The ID of the same-packed file on the Manifest side is a different reference.[Input and expectations in both languages.](../../../../sdk/fixtures/source-frame-limits.json)

<a id="ostfp全体を転送する目録を作る"></a>
## Create a directory to transfer the entire OSTFP.

Read the fixed 5.4 package and get the pass, length, SHA-256 of each member. The production history and original sound are also included in the transfer object. The fixed example. `04-portable-dsp.ostfp` Then, 8 members and 2 asset bonds will be combined.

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

The last two arguments are the maximum byte number of transfer record, including the catalogue console and Base64. When you list the list later. `inventory.inventoryIdentity`／`inventory.inventory_identity` I use it. The original ZIP ID. `project.original.identify()` You can get it. If the reference is unresolved or if there is an unknown mandatory document, it will be created again after the cause is resolved.

<a id="音楽スナップショットを編集の起点にする"></a>
## Music snapshots to the beginning of editing.

The fixed example 10. `contexts/base.ostfp` It is an independent OSTFP, including Score, Production, Expression, DSP and two assets. In the following example, read the original ZIP packed and register all its members as the starting point of editing.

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

For example, the parent project has a production history, so the parent’s ZIP is transferred to this function. `SDK.UNSUPPORTED_FORMAT` will be.

If you start editing from your parents' current play status, first project your parents. The previously stored production context and current play status can be treated separately.

```js
const result = await projectOstfpMusicalSnapshot(parentBytes, limits);
const { inventory } = await makeMusicalSnapshotInventory(result.snapshot.original.copyBytes(), limits, 100000, 300000);
```

```python
result = project_ostfp_musical_snapshot(parent_bytes, limits)
inventory = make_musical_snapshot_inventory(result.snapshot.original.copy_bytes(), limits, 100000, 300000).inventory
```

Except for the project. `omittedMemberPaths`／`omitted_member_paths` I can check it. The former ZIP. `result.original` I will stay. In the Route of Repository. `node examples/sdk/musical_snapshot.mjs` When running, you will be able to check the fixed case 10 parents, the generated ZIP, and the three identifiers of the directory used for editing.[Execute the sample.](../../../../examples/sdk/musical_snapshot.mjs)

<a id="許可した素材の一部を返す"></a>
## Return a part of the authorized asset.

The extent to which the user requires the asset can read is first determined by the host side. The following `allowedBlobs` and `allowed_blobs` It is a dictionary containing only the asset that has been allowed to share with this client. SDK to keep the full asset. `ByteSequence` We will store it.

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

The answer includes the bits line between the requested area and its hash. In fixed case 08, the first 160 bytes are returned from a 746 byte score. The SDK complies with the full score length and SHA-256 before copying the selection range.

<a id="生成入力を選び同じファイルで再開する"></a>
## Select Create input and re-open with the same file.

Once the candidate receives the OSTFP, it will give the ID of the generated context selected in Manifest. When you save the full ZIP ID that you first obtained in your work record, you can detect the file replacement when re-starting.

```js
const input = await inspectCandidateGenerationInput(packageBytes, limits, contextId);
const resumed = await inspectCandidateGenerationInput(reopenedBytes, limits, contextId, input.archiveIdentity);
```

```python
input_view = inspect_candidate_generation_input(package_bytes, limits, context_id)
resumed = inspect_candidate_generation_input(reopened_bytes, limits, context_id, input_view.archive_identity)
```

When Success `resumed.context` You can get a documented job. The original OSTFP may also include history. The extent to the external service is selected by the application separately.

<a id="保存された代替音源の申告を表示する"></a>
## Showing a declaration of the stored alternative sound source.

5.4 To show how the author declared about alternative sound sources,`inspectOstfp` I return it. `storedRenderers.alternatives` I use it. by Python. `stored_renderers.alternatives` But for each element. `relationship` and `basis` The same value is included. For example, `approximation` and `author-declaration` You can see it as "Author is approximate and declared". In fact, the region is re-established. `savedRegionIds`in Python. `saved_region_ids`I will verify.

<a id="未知の拡張を含む同梱文書を取り出す"></a>
## Remove documents with unknown extensions.

The host receives the OSTFP’s byte line and the download upper limit, the Manifest. `documents[].path` I designate them. The next example is `expression.json` The package was announced. The returned byte line includes original modifications, emptiness, and unknown extensions.

```js
const result = await readOstfpDocumentBytes(packageBytes, limits, "expression.json");
const expressionBytes = result.member.copyBytes();
```

```python
result = read_ostfp_document_bytes(package_bytes, limits, "expression.json")
expression_bytes = result.member.copy_bytes()
```

When changing and saving the score, make sure that the references in the extension also follow the editing. Only by reading the declaration and the document that has been consistent with Hash, the confirmation of the dependence relationship will not be completed.[Fire and Diagnosis](API_REFERENCE.md#read-a-declared-ostfp-document)

Commands for capability inquiry, offline DSP and independent host tests. [Third-party adoption and acceptance](../docs/SDK_ADOPTION.md)

<a id="sdkの対応機能を取得する"></a>
## Get the SDK function.

If you have received the results of the distribution exam,`verification.json` The `implementationProfiles` When you open each JSON recorded in, you read the statement of the building before you start the SDK. The standard page’s Score Manifest version is in the candidate catalogue. `wireVersions` I can check it.[Method of distribution.](../docs/RELEASE_POLICY.ja.md)

When you contact the installed SDK, you can get the implementation ID, version, corresponding conversion direction, and input limit. The following example is for hosts that convert single Lite and Core.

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

In a rigorous cutting, it is determined by real data that you can re-implement and reproduce the original score content. The host passes the maximum number of entering and output byte events during conversion, and the non-subject Score can access the loss items in the conversion report.[SDK API](API_REFERENCE.md)

in the same photo. `serial-dsp` If you choose, you can get the corresponding Portable DSP version and the limit of straight line gene and full number delays. Examples of both languages above. `standalone-lite` The `serial-dsp` Please replace it. The host is `org.ostf.sdk.serial-gain-delay.v1` If you can understand, match the input graph, sample rate, and buffer top limits and check the results of the rendering API. Return to the General Offer. `unknown` It is not possible to determine that the declaration alone meets the requirements.[Rendering examples.](../../../../examples/sdk/serial-delay.dsp.json)

<a id="複数のofferから選ぶ"></a>
### Choose from multiple offers.

The following example is performed on the repository routes, declaring the reduction of the fixed Lite and the dependence relationship is available. `local-converter` I choose them. Examples of profiles are for explanation. Please send the byte line of the profiles you received from the user.[The sample used.](../../../../examples/sdk/implementation-offers.json)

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

In this example, the offer has only been announced. `unknown`There is no external engine. `unavailable` will be. If all of the candidates are not resolved, the results will be `selectedOfferId` and `None` is . The original statement is the result. `original` You can get from.

<a id="core-を読み原本を別ファイルへ保存する"></a>
## Read the core and save the original in a different file.

The standard version of the root, if typecrypt is [SDK README](README.md) Use the building procedure. In the repository route, select the command of the language you use.

```powershell
node examples/sdk/preserve_core.mjs reference/ostf-5.4.0/examples/02-expanded-song.ostf preserved-ts.ostf
python examples/sdk/preserve_core.py reference/ostf-5.4.0/examples/02-expanded-song.ostf preserved-py.ostf
```

The sample does not list the existing output, and when successful, it shows the song name, version, and PPQ. If you need the original SHA-256 or length. `original.identify()` I use it. For example, the 16 MiB upper limit is the test upper limit for SDK. In the application, limit the download volume to the host side that owns I/O.

<a id="lite-100から候補coreへ楽曲を渡す"></a>
## It will deliver the song from Lite 1.0.0 to the candidate Core.

No bar code. `null` to designate it. For example, `{"name":"A","bars":4,"chords":["C","G",null,null]}` It does not create the last 2 bar codec event. You can get the same four elements that are strictly returned to Lite. If there is no code in all bars, the output is regular. `chords` They are ignored themselves.[Use of entrance in the return exam.](../../../../sdk/fixtures/lite-collapse-cases.json)

Keeping the Lite file, call for fixed Core 5.4.0 implementation, transition to the draft, and candidate Core generation in order. Here is an example of the Lite file that you read in Python.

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

TypeScript is in order. `convertLiteToCore`、`migrateCoreToNativeDraft`、`migrateDraftCoreToCandidate`、`projectCandidateCoreToBaseline`、`convertCoreToLite` The `await` I will. The limit on the Lite side is the number of input byts, output byts, and the number of events. After returning to fixed core, if the rigorous Lite conversion is refused, return the diagnosis to the call source and keep the original score.

<a id="呼び出し側で扱う結果"></a>
## Treatment on the calling side.

Core results can show the song names and PPQ in the UI. The error is TypeScript. `SdkError.diagnostic.code`by Python. `SdkError.diagnostic.code` We use it for division.`SDK.RESOURCE_LIMIT` size and depth,`SDK.UNSUPPORTED_FORMAT` This includes versions and non-reservation methods. Even when the test fails, the entrance bits that the host keeps are not changed.

The OSTFP. `inspectOstfpPrefix` / `inspect_ostfp_prefix` I use it. The scorpion result. `local-header-prefix` is . Manifest and explicit asset binding testing uses the following package API.

In DAW and plugins, you do analysis and I/O in the non-real-time side, putting the limit of input size and output point decisions on the host. The conservation operations are. `ByteSequence` Use and future editing processing will handle the new original after changes.

[API and diagnosis.](API_REFERENCE.md) · [OSTF Tools Interoperability Projects](../spec/6.0/OSTF_TOOLS_DRAFT.ja.md)

<a id="ostfpを検査し原本を保存する"></a>
## Check the OSTFP and save the original.

```powershell
node examples/sdk/inspect_ostfp.mjs reference/ostf-5.4.0/examples/04-portable-dsp.ostfp preserved-ts.ostfp score-ts.ostf
python examples/sdk/inspect_ostfp.py reference/ostf-5.4.0/examples/04-portable-dsp.ostfp preserved-py.ostfp score-py.ostf
```

The output is limited to new files. When you specify the last output point, it only projects the Score and shows the missed file members. of SDK. `readMember` I will give you the Manifest membership passport. The asset is viewed. `resolveResource` Identify the document pass, type ID. Python is a snake case. The host does not use the name within the ZIP as an output point, and the reading limit is also applied on the host side.

| Change point (unrealized case confirmation) | The results I expect. |
|---|---|
| Change the CRC in the Central Directory. | Failure with the local header. |
| with the same name in other words. `Assets/x.wav` and `assets/x.wav` registered. | Failure in a small letter. |
| Defined members and CRC are valid but only Manifest’s asset SHA-256 is incompatible. | `SDK.INVALID_MANIFEST` |
| Connect the resource ID in a document that does not exist in an existing asset. | `SDK.INVALID_MANIFEST` |
| Maintain valid additional untransparent support documents | You can get both the original and the target members, and the passport is listed on the untransparent document list. |
| Main lyrics of the song change the document ID to an undefined ID | The Scoped Validator `SDK.UNRESOLVED_RESOURCE` I return it. |

<a id="m1-の確認ケース実行前の期待値"></a>
## Confirmation case for M1 (pre-execution expectations)

| entrance | The expectation value. |
|---|---|
| The fixed version. `examples/02-expanded-song.ostf` | The song name `A path into the chorus`PPQ 960, the stored byte line is the same as the input. |
| Add a change immediately after the same document | The song information is the same. In the stored byte line there will be added modifications. |
| in the same object. `"title"` and `"ti\u0074le"` to declare. | `SDK.DUPLICATE_KEY` |
| `ppq` The `960.00000000000001` replaced by | `SDK.NUMBER_RANGE` |
| `version` The `6.0.0` replaced by | `SDK.UNSUPPORTED_FORMAT` |
| The fixed version. `examples/03-musical-expression.ostfp` | The first two records are tested. The results do not determine the integrity of Manifest and asset. |
| The first. `mimetype` Replace the compression method 8. | `SDK.INVALID_PACKAGE_HEADER` |

<a id="データディスクリプタの確認用入力未実行"></a>
## Confirmation of the data discript (not performed)

The following example creates a small OSTFP stored in the shake unnecessary output. In ZIP64 option, the local size expression and screenplay of the Score members is 64-bit. This example is created by the membership unit ZIP64.

~~~powershell
python examples/sdk/author_ostfp_descriptor.py descriptor32.ostfp
python examples/sdk/author_ostfp_descriptor.py --zip64-member descriptor64.ostfp
~~~

In the existing inspect_ostfp sample, it is assumed that both input score is in the same content and the entire byte of the original ZIP is ⁇ ined for each copy. In another confirmation case, the 32-bit discript without signature is 12 bytes, the 64-bit is 20 bytes, and it distinguishes even if the CRC matches the signature value. If the size and CRC are incompatible with the central directory, we expect SDK.INVALID_PACKAGE_HEADER.

<a id="manifestと既知の補助文書の確認例未実行"></a>
## Confirmation of Manifest and known assistant documents (not executed)

Fixed 5.4.0 Lite sample can be stored as a separate subsidiary document from the existing Score.

~~~powershell
python examples/sdk/author_ostfp_descriptor.py --lite-supplement reference/ostf-5.4.0/examples/01-song.ostfl.json lite-supplement.ostfp
~~~

The expected value is that the Manifest and Lite ID coincide, and the source.ostfl appears on a list of untransparent documents and is the same byte line as the members who read it enter. If you replace the sub-input to 02-expanded-song.ostf, the SHA-256 of the Manifest generated will match the input, but we expect SDK.INVALID_MANIFEST because the form identifier in the entity is different. In the case of adding a key outside the declaration directly under Manifest, the same error is expected, and the value added to the object of extensions is subject to the original retention.

<a id="unicodeパスの確認例未実行"></a>
## Unicode Pass confirmation (not running)

~~~powershell
python examples/sdk/author_ostfp_descriptor.py --score-path '楽譜/曲.ostf' unicode-score.ostfp
~~~

In an environment that is available with Unicode 15.0 or later, it is expected that the score pass in the reading results will display the track/song.ostf. In the comparative test example, if both Straße.wav and STRASSE.wav are placed in the same directory, the non-NFC name composed of a distorted e and associated accent will be passed. If you change the small letters of the Manifest only, the full consistency with the ZIP name will be lost.

<a id="未束縛リソースの確認例未実行"></a>
## Confirmation of unbinded resource (not performed)

~~~powershell
python examples/sdk/author_ostfp_descriptor.py --unbound-resource unbound-resource.ostfp
~~~

If you transfer this file to both SDK's inspect_ostfp use case, it is expected that the demo-audio declared within the Score will be on an unbinded list. Because there is no explicit link, resolveResource / resolve_resource returns SDK.UNRESOLVED_RESOURCE and the original ZIP can be saved. If you’ve made the dependence of the Reproducibility resource an unannunciated ID or circulated it, we expect SDK.INVALID_MANIFEST.

<a id="expressionとportable-dspの素材参照未実行"></a>
## Expression and Portable DSP asset (not running)

If you transfer the fixed version of examples/04-portable-dsp.ostfp to the example of inspect_ostfp, the external FIR factor and the reference location of the Production sample is expected to appear in resourceUses. In the entries that have removed only asset bonds for confirmation unbound, in the entries that have removed only asset declaration unbound, in the entries that have removed only asset declaration undeclared, in the entries that have replaced the declaration of the factor to a different type, we expect wrong-kind. It is separately assessed which graphs will actually be played in the original package.

<a id="dsp素材メタデータの確認例未実行"></a>
## DSP asset metadata confirmation (not running)

The example of inspect_ostfp shows a graph ID list and metadataIssues (metadata_issues in Python's resource reference) for each reference. To verify the direct asset, limit the reference list dspGraphId / dsp_graph_id with a pre-confirmed graph ID.

| The combination of reference and asset. | Expected metadata results. |
|---|---|
| 3 factors, asset declaration 16 bytes, Manifest bonds consistent | Coefficient byte length. The condition is bound. |
| Graph 48 kHz, Production asset 44.1 kHz | sample-rate |
| Select the Stereo Asset in Share Items. | audio-channels |
| Asset total frame 1000, start 900, length 100 | There is no conflict between the areas. |
| The same asset with length 101 | source-frame-range |

The actual sample value of the audio asset, the limitation of the factor, and the playability are not included in this confirmation range.

<a id="productionの選択とdspグラフの確認例未実行"></a>
## Production selection and DSP graph confirmation (not running)

If you read the fixed version of examples/04-portable-dsp.ostfp in the example of inspect_ostfp, it is assumed that the portableDeviceDependencies device with a portable selection will display a graph ID, the output side nodes, and all asset references.

| entrance | The expectation value. |
|---|---|
| enabled:true、bypass:true | Keep a reference to the asset of the chart in choice. |
| enabled:false | disabled, processing asset reference is empty |
| Add an unconnected asset nod in the chart. | Unless included in the output ancestors, the asset remains in reference. |
| Double connection to the graph output. | invalid-connections |
| Source window [100,200), gate-loop [150,201) | sample-loop-range |

SDK shows static choices. Reproduction of sound and evaluation of choices according to time requires separate processing.

<a id="dsp接続の確認例未実行"></a>
## Confirmation of the DSP connection (not running)

In the portableDeviceDependencies in the existing inspect_ostfp, check the status of the chart.

| Change in the chart. | The expectation value. |
|---|---|
| 1 channel scalar control output gain sound in to connect | invalid-connections |
| The gain must be missed in, or only the arbitrary factor is unconnected. | The first is invalid-connections. The latter is mapped. |
| Not connected to the output nodes create instant cycles between each other. | instantaneous-cycle |
| Active 1 frame delay passing the same return. | If it works, mapped. |
| DelayFrames = 0 to return | invalid-connections |

This test mapped represents the range of selection, connection and instant round. The results and conditions of the asset side are checked individually.

<a id="productionサイドチェーンの確認例未実行"></a>
## Production side chain confirmation (not performed)

An existing inspect_ostfp use case shows routing results within portableDeviceDependencies for each device.

| entrance | The expectation value. |
|---|---|
| Placing the object’s effect graph in the stereo DeviceIds slot. | slot-width-mismatch |
| Incorporate the device into multiple DeviceIds. | ambiguous-slot |
| Connect another non-master mono channel to the required port of active objects | Connection is mapped, the target ports are not listed in the missing list. |
| Disable the same line. | Connection is disabled, the target port must appear in a list of shortcomings. |
| Stereo source to the necessary port. | width-mismatch, the objective ports must appear in a list of shortcomings. |
| Not a port name, but a label. | unknown-port |
| The same port is connected to two connections. | duplicate-target, the target ports are displayed in a list of shortcomings |
| Unconnect any side chain. | Except for the lack of port. |

The mapped but unresolved asset and real signals are checked separately.

<a id="productionのルーティング確認例未実行"></a>
## Routing confirmation of production (not performed)

Examples of use of inspect_ostfp will exit productionRouting. Without production, it is zero. In the edges and issues of the report, you can check the problem points in the addressed statement and the document.

| Declaration | The expectation value. |
|---|---|
| track → bus → master, cycle or no reference. | not-detected |
| track → bus output and bus → track effect side chain | and detected. If you disable the side chain, the result on the declaration graph is the same. |
| Send from track to no announced channel. No other circle. | Unknown Channel and Indeterminate |
| Side chain devices belong to multiple channels. | Invalid sidechain target. No target channel and no other cycle. |

This is the result of the declaration. To determine the reproduction pathway and the actual signal availability, it requires additional testing of the device’s selection, time status and asset.

<a id="保存時audio-region選択の確認例未実行"></a>
## Confirmation of the Audio Region option when saved (not running)

The use of inspect_ostfp is the output of playback. You can view the range of direct source asset for the time-save selection along with the DSP asset in the choice of portableDeviceDependencies.

| Declaration | The expectation value. |
|---|---|
| Move to take candidates. | candidate ／ not-required |
| ActiveCompId's unmuteed realistic output | The Selected Comp. Source use, frame range and binding check. |
| ActiveCompId is mutated into a group of null. | inactive-comp ／ not-required |
| Unoptional comp output without mute. | conflict ／ selection-conflict |
| The selected region exceeds the end of the asset by one frame. | source-frame-range |

This report uses the storage value. Playing conditions, including Visit Live choices and automation, are the future work.

<a id="保持レンダーと装置状態の確認例未実行"></a>
## Confirmation of the render and device status (not performed)

If you read the fixed version of examples/05-dsp-fallback.ostfp in the use example of inspect_ostfp, it is assumed that the storedRenderers will display an alternative sound and the association of the Region.

| Declaration | The expectation value. |
|---|---|
| The native choice of the active device is bound pluginState see | The condition is bound, including the prescription of the choice of time storage. |
| Select the device that has the same condition. | Reporting the state, but removed from the presumption of conservation. |
| The alternative sound is bound, see the region is in mute. | The sound is bound and the SavedRegionIds is empty. |
| Alternative records and reference Regions indicate separate assets. | region-asset-mismatch |
| Declaration range Tick ends exceed the secure total number maximum. | invalid-coverage-range |

The comparison is subject to declaration and binding, and does not replace the reproduction or original signals.

<a id="有限visitの音声comp確認例未実行"></a>
## Limited Visit Audio Comp Confirmation (not running)

In addition to the test results before the visit, specify the known Plan ID and Visit ID. The third argument is the upper limit of the cross-section.

~~~javascript
const visit = pkg.inspectAudioVisit("plan.example", "visit.example", 10000);
console.log(visit.groups, visit.slices);
~~~

~~~python
visit = package.inspect_audio_visit("plan.example", "visit.example", 10_000)
print(visit.groups, visit.slices)
~~~

In the confirmation entries with the corresponding Plan/Visit, if Visit chooses [0,100) and [200,300] and the Region is normally in [80,220, then expect two sourceTick areas in [80,100) and [200,220]. When comp is not written, use the time option to save, the output of the group will not be selected in the clear null and the candidate Region will not be added. If the cross-section limit exceeds, we expect SDK.RESOURCE_LIMIT.

<a id="自由ライブ起動のcomp選択例未実行"></a>
## Free Live Start Comp Options (not running)

If the target group declares candidates A and B in this order in a cycle mode, the start number 2 of 0 starts returns to A.

~~~javascript
const selected = pkg.inspectLiveAudioComp("group.example", { launchIndex: 2 });
console.log(selected.compId, selected.regionIds);
~~~

~~~python
selected = package.inspect_live_audio_comp("group.example", launch_index=2)
print(selected.comp_id, selected.region_ids)
~~~

In the manual, select null/none. In random/weighted, the host’s selection value is transferred in unitDraw/unit_draw. Dynamic choices that don’t give a value will return to the save time choices with reason. This example returns the selection results, does not start playing or change the region mute when stored.

<a id="visit境界と音声位相の確認例未実行"></a>
## Visit limits and voice position examples (not performed)

In the segments in inspectAudioVisit / inspect_audio_visit, the StartTick in Visit begins with 0. If the source [0,100] comes immediately after [100,200] continuous, and if the source [200,300] comes, hard-cut is expected. Each of the 2nd areas of Visit starts at 100.

If you read the length of 1920 Tick, 11025 Frame, Start Frame 0 fit Region from 960 Tick on the way, the starting molecule of the phase will be "10584000" and the divider will be "1920" and the ideal position is 5512.5 Frame. The feed offset for the original Region will also remain 960 Tick. In native, the original frame window is displayed, and the actual frame position requires the accumulation of the source pace.

<a id="nativeモードのソース位相未実行"></a>
## Native mode source positioning (not running)

With PPQ 960, 120 BPM, 48000 Hz, we expect "24000"/"1" to the source position of 960 Tick from the beginning of the Region. If the region’s Declaration Frame window [0,24000), the slice from this position is exhausted-at-entry. If there is a pace change on the way, the areas missed by Visit from the beginning to the slice will also be accumulated in the original BPM.

If the region does not exist at the beginning time, we expect missing-tempo. MaxChecks also includes the calculation of the tempo range in addition to the conventional cross-section. This result is on the declaration position and does not verify the full length of the decoded asset.

<a id="productionオートメーションの確認例未実行"></a>
## Confirmation of Production Automation (not performed)

~~~javascript
const values = pkg.inspectProductionAutomation(960);
~~~

~~~python
values = package.inspect_production_automation(960)
~~~

For example, if the static gainDb=-12 and the first point is 6 with Tick 960, then the point is 6 with Tick 959, and the point is 6 with Statistic/-12 and 960. The latter point is 0 in Tick 1920 and linear point is linear/-3 in Tick 1440. The opque device parameters ahead of the point are unresolved-baseline, and the region end automation is outside-region. Even if the Visit does not pass through the middle point, it requires a value from the entire former rail.

<a id="指定tickの再生前提未実行"></a>
## Replay of the specified Tick (not executed)

~~~javascript
const snapshot = pkg.inspectPlaybackAt(960);
~~~

~~~python
snapshot = package.inspect_playback_at(960)
~~~

If a normal Region mute is dismantled with Tick 960, it is assumed that the Tick will directly test the source asset. The channel mute will be displayed. The device is activated with Tick 960 and even during the Bypass, the asset reference for the chosen portable graph is expected to remain the necessary condition. The original package and storage values will not be changed.

<a id="指定tickの経路条件の確認例未実行"></a>
## Confirmation of the route conditions for the specified Tick (not performed)

Check the routing for inspectPlaybackAt / inspect_playback_at. If the transmission channel is muted, the output and send are usually muted. In the automated Tick, that is false by sendenabled, it is disabled. If the target slot and port are resolved and the target device is active on a portable side chain, followMute:false is the transmitter that passes or mutes, and true is the muted. The side chain does not contribute to masterPathChannelIds. If there is a circle or failure in the declaration chart, the list is zero.

<a id="solosolosafeの確認例未実行"></a>
## Examples of Solo/SoloSafe confirmation (not running)

Check the routing.solo for inspectPlaybackAt / inspect_playback_at. If the only send that connects to a solo bus is disabled with Tick 960, the source will be excluded from the choice of Tick 960 without your own solo/soloSafe. Only the soloSafe bus does not choose any other top source. Mutuated solo sources remain in the list of options, but are not listed on the master route. The side chain that passes the conditions does not appear in eligibleSidechainIds if the upstream is not selected.

<a id="有限visitの指定tickの確認例未実行"></a>
## Examples of confirmation of the specified Tick for Limited Visit (not running)

~~~javascript
const snapshot = pkg.inspectVisitPlayback("plan.example", "visit.example", 100, 10000);
~~~

~~~python
snapshot = package.inspect_visit_playback("plan.example", "visit.example", 100, 10_000)
~~~

For the source [0,100) and [200,300), Visit relative Tick 100 refers to the source Tick 200 between the second zone. Directly before the point, the Visit values are not used and the source Tick 200 automation is assessed. The comp output above will show a point of one Tick. In the case of explicit noise, it does not require management output, and a separate mute rule applies to the ordinary Region. The visit end is specified in SDK.INVALID_ARGUMENT.

<a id="有限visitのcore-track入力未実行"></a>
## Enter the Limited Visit Core Track (not running)

See scoreTracks / score_tracks for inspectVisitPlayback / inspect_visit_playback.

| entrance | The expectation value. |
|---|---|
| Track.enabled is missed and the part is fixed. | Enabled is true, fixed-input, and the source of the implementation policy is part |
| Track.enabled is false and the same Production channel is independent Audio Region. | The core side is track-disabled. The region is distinguished by its own choice and mouth. |
| Not specified Planning is unspesified. | unspecified |
| Part is open. | requires-realization |
| There is no production channel that supports Core Track. | ChannelID and road flag are zero, and the state of Core continues to report. |

This list is the entry conditions for Track units. It does not include real Note pronunciation or host rendering action.

<a id="fixed-visitのゲート確認例未実行"></a>
## Fixed Visit Gate Confirmation (not executed)

See fixedEvents / fixed_events for inspectVisitPlayback / inspect_visit_playback. Notes for output 90 and end 350 in Source [0,100], [100,200], [300,400] are expected to be onset:false, end 200, andcut:true in Source 100. Not re-expressing the original note in Source 300. If the source 100 has a MIDI reference to the same Note, target-active and after cutting, target-not-active is expected.

If the storage time is Comp A and the specified Plan/Visit chooses B, only the realised output clips of B are entries within the group. The flag will be kept during the storage of B. If the above is clearly null, all group candidates and output will be excluded from the entrance. If the above text is missed, use the output of A.

Confirmation of Clip Choice (not running). If the candidate A is Clip 1, Clip 2, Clip 2 and Clip 3 and the current group chooses B, only the Clip 2 and Clip 3 valid at the time of storage will be subject to expression within the candidate. If the option is null, all three will be excluded, and the active Clip outside of the group will continue to be viewed.

External MIDI initial status confirmation (not run). If Visit’s source range is [0,100], [200,300], [300,400] and CC with no note reference to the active clip is in source 150, the source 200 and 300 screens will return the warning showing entrance 200 and event 150. Program Change, which is recorded in Source 200, appears on the Source 200 event list. The missed channel is null.

Examples of the path (not performed) The track. `busId:"synth"`、`mode:"singleChannel"`、`channel:3` Keep it in the documents. `synth` If there is one, the CC warning that has missed the channel is the original. `channel:null` and`busStatus:"resolved"`、`effectiveChannel:3` I return it. On the same channel number, the other bus is a different route. If the bus has no reference. `missing` I return it.

Confirmation of the entry order (not performed). The same entrance Tick, the same solved bus channel CC 0 and Program Change, CC `order` It is missed and program change. `order` If you have one, the two keys will be one. `tied-key` I return it. If the program changes two, both. `unique-key` will be. Even if you see a sequential link point, the input diagnosis will refer to the first Tick between the sequential areas.

Examples of confirmation of the entry value (not performed). On the same solved bus channel entrance, CC 7 records the value of 80 in order 1, and the value of 96 in order 2, CC 7 records the value of 96. `explicit` I return the 96. In order 2, you will record another CC 7. `tied-key` The value is zero. If CC 11 is not recorded, the CC 11 line will not come out. The program Change value list contains the program number.

Bank confirmation (not performed) On the same entrance Tick and the same bus channel, CC 0 is in order 1 with value 5, CC 32 is in order 2 with value 9, Program Change is in order 3, the relevant bank's top-level value 5 and lower-level value 9 `explicit` I will return it. If CC 32 is missed. `missing-bank`The program change is the same as program change. `ambiguous-order` is .

Confirmation of Clip Repeat (not performed). The same Take [0,100) and [100,200) are permitted to be adjacent. If you change to [99,200), the same Take will have a repeated error, but it can be saved as a candidate for another Take. When a group is [0,200] in the same Track, the Clip [190,210) outside of the group is repeated error.

Anker and parents confirmed (not executed). The group [80,120) is crossed by Section [0,100), so it can be specified as anker. [120,200] Section is only matching because it is a viewing error. A→B→C of the same group is valid, but if you have added C→A cycles or other group Take ID as parents, you will expect a check error.

The list of signed (not executed) signs. For a fixed Track group [100,200], if the other Plan's Visit [0,100) and [200,300] are selected, it is a viewing error because it does not cross the group. If Visit chooses [190,210) and specifies a local Comp or explicit null, it is supposed to pass the reference test.

Proof of production (not performed) Even if the Audio Take Group is in [100,200] and the Visit to view is [0,100], the above recorded in another Visit will be checked. If the Visit chooses [150, 180] and specifies the same Audio Take Group’s Comp ID, it is supposed to pass the reference test. If there are no Comp ID or two the same Plan/Visit lists, you will expect a viewing error.

Audio Take Group’s anchor and parents confirmation examples (not run). A group of [100,200] can anchor the Section of [150,220]. If you change Section to [200,220], it is a viewing error. Take A to the parents of the same group and B to the parents of the same group is a cycle error.

Confirmation of Audio Comp Map (not running). If in a group of [100,200] the candidate for Take T is Region R [120,180], the editing maps for the noise [100,120), T/R [120,180), and noise [180,200) are supposed to pass the area test. When the end of the source is 181, it is a lighting error because it exceeds the range of R.

Examples of transition confirmation (not performed). If the Tick switching from A to B is 150 and both candidates cover the whole [140,160], the window [140,160) is expected to pass the test of the connection point and the candidate range. If the window is [150, 160] it is a lighting error because the connection point starts.`equalPower` If you use the output mode. `rendered` I need it.

Examples of confirmed feeds (not performed).`regions` If the declaration window is [140,160] and the output region is [100,160) and [140,200], the first `fadeOutTicks` and the latter. `fadeInTicks` If you are 20 years, you will be able to submit a repeated test. If one of the sides 19 or no declaration to respond, it is a viewing error.

The asset range (not executed) is confirmed. In the Long 60 Tick Candidate Region, FedIn 20 Out 40 is permitted and Out 41 will be a viewing error. If the asset’s declaration frame number is 48,000, start 47,000 and length 1000 are permitted, and length 1001 will be a lighting error.

Confirmation of the Crop (not performed) Start Frame 0 to 1000 Frame. `fit` When the candidate occupies [0,100] and with the same asset and pitch policy [20,60], start 200 and length 400. `exact` I expect it. If you start 200 to 1000, the rate will change. `differs` I expect it.

Ends and genes are confirmed (not executed). I assigned the starting 0.100 frame to [0.3] `fit` If you cut the candidate [1,2], the ideal start and end are 100/3 and 200/3 frame each. The candidate. `gainDb` If the output is -2 `gainStatus:"differs"` will be. The rounded value will not be automatically returned from the results of the viewing.

Confirmation of the Fed package (not performed). If the candidate is [0,100] and the FedIn is 20 Tick, cut [0,40] and keep the FedIn 20. `fadeStatus:"exact"`If you have a new feed in the output of [20,40] `differs`[10:40] If you cut off from the original feed. `unrepresentable` I expect it.

Audio Take area confirmation (not running). Candidates [100,130) and [130,160) are accepted with the same Take. [129,160) is a repeated error within the same Take. If the group has a Region [190,210) not belonging to the [100,200] channel, we expect a viewing error despite the absence of mutes. The same area of the other channels is outside of this test.

Examples of the selection history (not performed). Removed from Comp. `old` to history. `sequence:2` to keep it,`sequence:5` to `compId:null` You can record it.`old` The `liveSelection` The `cycle` Adding the candidate or returning the history order from 5 to 2 is a viewing error. In Limited Visit, you use the specified Visit option.

Confirmation of group ID and selection when stored (not running). The same ID of the Core Take Group is a duplicate error.`open` in track. `activeCompId` If there is no error within the group. The Audio Take Group, which owned the Production's Bus Channel, is unselected and no-sound. `invalid-take-group-channel` It is the diagnosis subject.

Validator confirmation (not performed) The second group of Core share ID with the first and the second. `activeCompId` If you do not exist within the group,`validateCoreTakeGroups` / `validate_core_take_groups` and `/takeGroups/1/id` to `duplicate-id`、`/takeGroups/1/activeCompId` to `unresolved-active-comp` I think I will return.

Confirmation of the Validator package (not running). Production documentation in the Audio Take Group. `activeCompId` If it is not resolved, the Manifest Member Pass. `/audioTakeGroups/0/activeCompId` Have it. `missing-active-comp` I think I will return. Packaging without production documentation. `productionPresent:false`Python is `production_present`I distinguish them.

Audio Visit (not performed) If the first group's second upper letter references to Visit, the source area and section list are specified simultaneously, the Production document `/audioTakeGroups/0/visitSelections/1/visitId` to `invalid-visit-source` I think I will return.

Live policy and history confirmation examples (not executed). If the first Core Take Group's second live candidate points to the same Comp as the first,`/takeGroups/0/liveSelection/candidates/1/compId` to `duplicate-live-comp` I think I will return. If the second sequence is reduced,`/takeGroups/0/takeSelectionHistory/1/sequence` to `invalid-history-sequence` I return it.

Section anchor and parent Take Validator confirmation (not run). If you specify a Section that does not exist, Core `/takeGroups/0/sectionId` to `unresolved-section-anchor` I think I will return. Take A→B→A in this order, close the cycle by B. `/takeGroups/0/takes/1/parentTakeId` to `cyclic-parent-take` I return it.

Validator confirmation for the area (not running). If you specify the candidate clip of [0,100) and [99,200] to the first core take, then the subsequent candidate will be `/takeGroups/0/takes/0/clipIds/1` to `overlapping-take-candidates` I think I will return. Reproduction of other Take candidates is permitted.

Validator confirmation for Comp map (not running). If the Comp has saved [0,80] and [90,200] for the group [0,200] in the second range of the `/takeGroups/0/comps/0/compRegions/1/startTick` to `comp-map-gap` I think I will return. If the same area is referring to another Take candidate,`clipId` to `unresolved-comp-source` I will return it too.

Validator output confirmation example (not running). There is a source area in the comp. `outputClipIds` If it is empty,`/takeGroups/0/comps/0/outputClipIds` to `comp-output-presence` I think I will return. Not selected at the time of storage. `enabled:true` In the case of the output. `saved-material-flag` I return it.

Validator confirmation of the Note (not running). After you save the link to the output Note A two times from the candidate Note S, the second `noteLinks` to the subject. `duplicate-comp-note-link` I think I will return. When the output gate [80,101) is crossed to the noise [100,200] the output clip's corresponding Note. `comp-note-in-silence` I return it.

Validator confirmation for Audio Comp (not running). If the storage feed is 19 Tick to the window [140,160],`/audioTakeGroups/0/comps/0/transitions/0` to `transition-fade-mismatch` I think I will return.

Validator confirmation for the asset range (not running). If you first administered in the Region, you specified a feed in 20 out 41 for the length of 60 Tick,`/audioRegions/0/fadeOutTicks` to `region-fade-total` I think I will return. If the number of asset declaration frame exceeds `/sourceFrameCount` to `region-frame-window-outside-asset` I return it.

If the original gene is -3 dB, and the output region 2 gene is -2 dB, the expected diagnosis is `/audioRegions/2/gainDb` The `crop-gain-differs` is . Difference between the end-number frame is both CLI. `cropCheck.idealFrameRange` I can check it. The SDK of Python. `crop_check.ideal_frame_range` Access in the beginning and end order.[If you assign 100 frame to 3 Tick, input and output.](../examples/sdk/validator-diagnostics.ja.md#音声compの端数フレームを確認する)

The Core Visit is not executed (not executed). If you see a plan that does not exist on the top of the group,`/takeGroups/0/visitSelections/0/performancePlanId` to `unresolved-finite-visit` I think I will return. The plan exists, and the Visit only does not exist. `/visitId` I show you.

Confirmation of Clip Choice (not running). If you choose a candidate not present in the current group,`/clipChoices/groups/0/selectedCandidateId` to `unresolved-clip-choice-selection` I return it. Multiple candidates in the same group are allowed to share the clip and if they have viewed the clip under Take Group management. `clip-choice-take-conflict` I return it.

Examination of the dependency (not performed). of current. `clipChoices.dependencies.refs[0]` If there is no track,`/clipChoices/dependencies/refs/0/id` to `unresolved-clip-choice-dependency` I return it. If the same data is stale, keep the reference and no diagnosis is made. The description form of the reference and the same set of reproductions are checked regardless of the state.

Examples of Harmony and Lyrics confirmed (not executed). Depending on current. `type:"chord"` and `id:"c1"` to designate it,`harmony.chords` to `c1` If there is one, it will be solved. by lyrics. `type:"lyricUnit"` and `lyrics.units` If you do not indicate ID. `unresolved-clip-choice-dependency` I think I will return. Even if the same ID exists in different types, it is not used to solve that reference.

Asset and identification information (not executed).`type:"resource"` The core. `resources` See the ID.`type:"credit"` and `song.credits`、`type:"contributor"` and `contributors` In order to view, the same line of letters distinguish the reference point by type. We do not have access to the URI of the asset.

<a id="独立coreの曲名変更確認例は未実行"></a>
### Change the name of the Independent Core (confirmation is not executed)

by TypeScript. `await replaceCoreTitle(source, expected, "新しい曲名", limit)`In Python. `replace_core_title(source, expected, "新しい曲名", limit)` I use it.`expected` It is the accurate original SHA-256 and the job manager obtained before editing. for example `/song/title` As long as it changes. `extensions` Keep the emptiness, the list of numbers, the key order. If the original name is the same, the original line returns the same.

`previewCoreTitleEdit` / `preview_core_title_edit` You can check the SHA-256 byte length before editing, the original and new song names and changes. When applicable, identify the original preview. `replaceCoreTitle` / `replace_core_title` I will give it. For example, if the original is updated in another edition, the ID does not match.`SDK.STALE_ARTIFACT` will be. If the same song name changes the point is empty and the two identifiers are supposed to match.

in the OSTFP. `previewOstfpScoreTitleEdit` / `preview_ostfp_score_title_edit` I use it. Production documentation, Manifest and Production documentation `/score/sha256` I will respond to the Manifest. `/documents/{index}/sha256` It is believed to have an impact (not performed).

In the minimum OSTFP, the preview package identifier. `replaceMinimalOstfpScoreTitle` / `replace_minimal_ostfp_score_title` I will give it. The output. `mimetype`、`manifest.json`The original Score Pass conserve format is ZIP32. Updates the Score song name and the SHA-256 score for Manifest, and keep the independent Manifest display name.

If you have a local asset. `replaceOstfpScoreTitle` / `replace_ostfp_score_title` I use it. For example, if the score is linked to the local file of the lyrics material through Manifest, the editing output also keeps the same pass byte line and digest bonding (confirmation does not run).

Even if the related document is only Production 0.7, the same API can be used without the Audio Model and the host extension. Score's new SHA-256 in Production `/score/sha256` Reflects and modify the SHA-256 of Production. `/documents/0/sha256` I reflect it.

Confirmation of the dependence on a fixed Visit (not executed).`current` When the clip choice is dependent on an asset ID that does not exist, add to the JSON Pointer reference. `clipChoiceDependencyDiagnostics` Back to and fixed track with candidate clip. `unsupportedTrackIds` I will post it. Fixed Track, unrelated to Clip Choice, remains subject to viewing.

Confirmation of the Comp Map (not executed). If the group is [0,200] and the T's candidate Clip is [20,100), the no-sound [0,20], T/C [20,100, and no-sound [100,200) are expected to pass the area test. If the end of T/C is 101, it exceeds the candidate range, and if the end is removed, the group end will not be covered, so both of you expect a viewing error.

Note link and no-sound confirmation examples (not run). It is possible to link the candidate Note S output to Note A and B. If you’ve recorded the same S-A group twice or refer to the output of a different Comp, you’ll expect an error. If the noise is [100,200], the output gate [80,100) will only touch on the boundary, but [80,101) will expect error because it crosses with noise.

<a id="generation-exchange-11-の固定例"></a>
### Generation Exchange 1.1

Fixed 5.4.0 `examples/13-generation-exchange.json` The `setup.requestProject` and `setup.resultProject` It is transferred to the results test API with each corresponding OSTFP’s bits and reading upgrades. The request is the same. `setup` The `requestBytes.path`、`sha256`、`byteLength` Ask for membership. Get employment in the way permitted by the calling side. If you re-create the ZIP, the internal document may lose the original archive ID.

Submit is a fixed example. `11-generation-submit.json` and `10-generative-portable-project.ostfp` Ask for your former employment, ask for members. `resources/request.json` to designate it. We give up a maximum limit to each message and request after discount.

The fixed 13th. `candidate` The message and `setup.jobId`The 11th Submit, the first submit. `12-generation-candidate.ostfp` Submit the candidate to the API. Two contexts of return values each can be used as a storage byte.

In the fixed example 12 of the candidate license, you can check each score and known asset references from the return value of the standard and output context. The OSTFP top limits are applied to the external and internal package archives.

If you are a candidate for the 13th edition, you will be able to choose the output. `out-expression` and `out-dsp` When it appears, the document root point will be solved. The list of mandatory IDs is empty indicates that the candidate is referring to each mandatory ID.

If the results of fixed example 12 coincide with ZIP and example 13 candidate notification, the comparison of the active context results are: `match` to be. The comparison is aimed at main music documents and direct logical asset bonding.

By passing fixed examples 10 and 11 to the Submit API, you can obtain the standard context of the OSTFP and the music status with your parents.

Fixed Expression 13 and Portable DSP output are compatible with the selection, target and cover range of rootpointers.`coverageStatus` and `corroborated` to be.

12 output scores. `tracks` or `timeline.sections` Select the ID,`domain: "core"` and `type: "track"` or `"section"` When making a reference, you can match the stable ID with the corresponding candidate output choice.

If the source length is 300 tick, the previous Visit is 40 tick, and the next Visit is 20 tick, the latter is the global performance zone. `[40, 60)`and Select the same Visit. `startTick: 39` So we cross the boundaries.

5 frame PCM WAV. `startFrame: 2, frameCount: 3` Choose to the end of the asset. If the frame number is 4 it will be out of the range. Asset is solved by the Production binding in the target context.

If the standard score length is 100 tick, the continue is written. `source-ticks` The `startTick: 100, durationTicks: 0` If you are determined, you can identify the end point.`readContext` and `protected` It does not extend the scripture.

The Core Note. `ownerId` The ID of the Clip containing Notes, in the Core Clip reference, specify the ID of the Track containing the Clip. The Production Asset. `domain: "production", type: "asset"` Identify the asset ID of the output context.

`domain: "audio", type: "operation", id: "op", ownerId: "plan-b"` It is in line-b within the production audio model of the output context. If plan-a has the same name operations, plan-b can be solved.

5 Frame Binding Full Number in PCM WAV, Continue's Writing Objects `startFrame: 5, frameCount: 0` It is the end of the asset. Asset ID specifies the AudioSource for Production within the standard context.

The 13th edition has two candidates. `resourceIds` The same. `snapshot-output` to indicate. The combination of the two reference points can be returned each and compared with the bits of the output context of the identifiers of the binding asset.

to restrictions. `continuity.stateResourceIds` If you indicate the result. `source` and `request` to be. Choose the engine. `configurationResourceIds` To be connected by the companion. `companion` and returns.

Selecting the Audio Render, you can get the matching results from the corresponding Edit Plan and input Source to the Production asset. If the asset is declared and you have no bonding. `unbound` and returns.

If the same operating ID is in multiple Edit Plan, then when you choose `ownerId` It determines the objective. Reference to the source. `waveform.sourceId` It appears as a result of dependence.

Notation Event `musicalObjectId` The model object, and that. `members` This is the solution of Core Track. `scoreDependencies` I can check it.

Notation Mark. `anchor.eventId` and `harmony.coreRefs` It is linked to the same output context’s Notation Event and Core Chord.

The Audio Object `musicalObjectId` The model object and that. `members` Core Track can be matched by audio dependency and score dependency.

Render entrance. `assetSha256` It must be compatible with both Source and Binding Asset. If the candidate indicates an old score. `scoreSha256` The result is. `digest-mismatch` to be.

The model. `members` If the Audio Object points to an Audio Object and the Audio Object points to a different Model Object, then a subsequent reference will appear on both sides of the dependency.

If you match the candidate of fixed case 13 and give its return to the candidate Validator, you can get a diagnosis in the range of response. Dependency diagnosis. `evidenceIndex` The result of the output dependency.

The first Submission of Fixed Example 13 is attached to the Submit of Fixed Example 11 and the returned Job Snapshot is transferred to the next Job State Example. The order of the old message is kept in the current state.

If the candidate of the fixed case 13 has a public order after the first acceptance, in accordance with the initial status. `awaiting-job-state` and returns. If the candidate is listed, you can re-enroll.

The fixed 13th. `statusRequest` and respond. `jobState` It is delivered with the status that was held at first reception. An older response than the time of Carson is rejected.

In case of early cancellation, the answer is fixed. `requested` Job State will report later. `cancelled` Treat each of them. Late cancellation to successful jobs will keep the end of success.

If you transfer the order of fixed example 13 to the storytelling API in any order, the order that exists will only be arranged. If you submit the results of the candidate list, you can verify the public order and the integration of the list.

Compare Questions and Answers of Fixed Exam 13 and compare Submit and Offers of Fixed Exam 11. The availability of Capability not included in the filter response is not confirmed.

Independent diagnosis of fixed case 13 can be kept in line with the demanding digest. Without a Job ID for the diagnosis, the return value will not be specified.

If the request's audio format is 48 kHz and the option Offer only presents 44.1 kHz, it shall be applicable. `audioFormat` There is disagreement. Even if the form required is submitted by another Offer, it will not be combined with the results of the Offer.

The Capacity `engine.configurationResourceIds` The ID is included in advertising. `resources` Submit’s Generative Music Asset Declaration and OSTFP binding will be required by both sides.

With a fixed pace of 480 PPQ and 120 BPM, the 1920 tick conversion objects will be 2 seconds. The upper limit is not suitable in one second, and the upper limit is within 2 seconds. If the pace changes in the way, the actual installation returns uncertain.

If the first 480 tick is 120 BPM and the next 480 tick is 60 BPM, the total will be 1.5 seconds. If you specify from 240 tick to 720 tick, it will be 0.75 seconds.

The time limit of the offer can be projected and checked into the source area for the specified range of Limited Visit. In the PCM range, we use the sample rate verified from the binding asset. For example, at 48,000 Hz, the range of 48,000 frame is one second.

Even if the same client returns the same Submit with a different message ID or locator, the account returns the existing job ID if the byte ID coincides.

When restoring the booklet, specify the same service name space. Untold to send the job back. `IDEMPOTENCY_EXPIRED` He returned and recorded his loss. `SERVICE_STATE_LOST` and returns.

If you save the end of fixed example 13, you will also include the candidate notification and the original result ZIP. If you have a failure to keep the list of candidates, it will be a mistake before writing the checkpoint.

When the provider update the joint checkpoint, it will deliver the current storage version. The job that is disabled after the end can be removed from the preservation of the entity, but the disabled information in the equality bookbook is retained.

The provider can send a Submission included in the confirmed response. If the storage results are unknown, not inform the receipt and read the status of the booklet and link to the re-send or status report.

The candidate notification of the provider’s job is set by the following order number. You can obtain a candidate notification and Job State from the fixed reserve return value, and the return time will match the reserve candidate.

The host certified client is transferred to the provider’s Job API. The first cancellation receipt returns the flag-based running or waiting status and does not advance the order number with re-selling.

Workers will deliver a full Job State with the current storage version and one-to-one order number. Adding the candidate list and update the cancel request flag each uses a dedicated API.

If the fixed case 12 is passed to the pre-transition test, you can obtain a document declaration and an original ZIP, including Generation 1.1.0. In the old version, you can get a list of statements with the same API.`inventoryStatus` and `declared-only` The bond of the asset is not verified.

The single core pre-transition testing keeps the old JSON and unknown fields as the original byte. If you see a melodic track that does not exist in the current Core Song, the Song Reference Diagnosis returns.

<a id="インストール済みcliのスモーク検証"></a>
### Installed CLI smoke verification.

In a typeScript SDK dependence environment, run sdk/typescript’s npm run build and npm pack --ignore-scripts. It specifies the absolute path of the generated tgz and introduces npm install --offline --ignore-scripts --no-audit --no-fund into the empty temporary directory.

If Python is also verified, it will generate wheel from sdk/python in Python 3.11 or higher build environments and introduce the wheel with python -m pip install --no-index --no-deps in an empty virtual environment. Build-based setuptools 77.0.3 is fixed on the package metadata.

In the repository, run node tools/check_installed_sdk_clis.mjs INSTALLED_NPM_PACKAGE_DIR [VENV_PYTHON]. The 1st argument is the temporary installed node_modules/ostf-sdk-development, and the 2nd argument is the arbitrary and virtual environment Python run file. The test is the npm bin object and, when specified, calls Python's console_scripts from the results installed. Do not send to the distribution registry.

In the installed CLI smoke verification, after the original extract, the transferred ZIP restore-source is executed and the original OSTFP is fully byte consistency and the output is not written.

Installed CLI's smoke verification, distinguishes non-existing Render history ID, no transition record, and different versions of entries. For the unusual history, the product membership pass, JSON Pointer, and the input byte retention are combined.

<a id="共通のツール提案要求を組み立てる"></a>
### Create a common tool proposal.

Discover the description. `parseDraftToolDescription` Read and provide operations and available features that hosts implement. For example, when both the host and the tool respond to a clip series test operation, the following requests can be generated.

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

`toolCapabilities` Analyze the capacity described by the connection. In the test of VST3,`request` Joint Job Proposals for ID. `readToolProposal` I give it. The proposals returned by the tool will be checked in accordance with the rules of operation and passed to the host's transaction only if the selection or modification is currently consistent. In Python, the same input. `encode_draft_tool_proposal_request` can be processed.[A common API proposal.](API_REFERENCE.md#共通のツール提案要求)

<a id="ノート分割提案からostfpの保存候補を作る"></a>
### Create an OSTFP preservation candidate from the note split proposal

[Common samples.](../../../../sdk/fixtures/tool-note-split-cases.json)Prepare the same form of suggestions and select the previous ZIP ID, Track/Clip ID, Select Note ID, and the new ID booked by the host. `writeOstfpNoteSplits`in Python. `write_ostfp_note_splits`I give it. The first pronunciation of the divided Note retains the original ID and the expressed release velocity, probability 0 or 1, and the velocity deviation each pronunciation takes over. For example, when you make a speed 80 pronunciation from the deviation+50 Note, the saved candidate will not return because the end point is 130. If you have a routing dedicated Production 0.7.0, references to the score will also be updated. With the configuration that puts the sand to the Bus directly from Track to Master, the bus output can also be connected to the Master. If the output or sand is circulating, or if there is no reference point, you cannot create a save candidate. by Channel Send.[Automatic examples.](../../../../sdk/fixtures/tool-mixer-automation.json)They can also be saved. If you rate the re-download candidate with the same Score Tick, this example's Tick 480 will have a gene -6 dB and the SAND will be disabled. If you put attachments or audio assets in Production,[Examples of asset binding.](../examples/sdk/ostfp-production-attachment.md)As well as storing the asset within the ZIP, the Production resource ID is explicitly bound to the Manifest asset ID. The return value is the preserved candidate. Check the current project modifications again and employ in the host's Endo unit.

<a id="ostfpのscoreに含まれる歌詞歌唱参照を検査する"></a>
### Check the lyrics and song references included in the OSTFP score.

After examining the candidate OSTFP, the original score byte will be assigned to the core reference test. For example, TypeScript. `source` to enter the job,`packageLimits` The host’s OSTFP limit.`maxScoreBytes` It is the core test.

```ts
const project = await inspectNativeOstfpCandidate(source, packageLimits);
const vocal = validateCoreVocalReferences(project.score.original.copyBytes(), maxScoreBytes);
console.log(vocal.documentIds, vocal.voiceIds);
```

in Python. `inspect_native_ostfp_candidate` I return it. `project.score.original.copy_bytes()` The `validate_core_vocal_references` I will give it. 5.4.0 OSTFP is subject to each language. `inspectOstfp` or `inspect_ostfp` I use it. The asset’s integrity is confirmed by a clear bond. [Reference and asset standards.](../spec/6.0/CONFORMANCE_AND_VERSIONING.md#歌詞歌唱参照とostfp素材の境界60草案)

<a id="未解決のvoice参照を移行前に確認する"></a>
### Check the unresolved Voice reference before moving.

Before moving the project to 5.4.0,`plan-migration` Check the possibility of conversion. For example, if there is a VocalPerformance that refers to the Voice not present in the following input, the Converter diagnoses end code 1 and `vocal-references-unverified` I return it. Diagnosed by `path` The Score Pass in the OSTFP.`pointer` This is the subject of the modification in the score.

```text
ostf-convert plan-migration input.ostfp
ostf-convert extract-migration-review input.ostfp score.ostf score-review.ostf
```

2nd line. `score.ostf` Replace the diagnosed path. The outcome is the original job of the target member. The output name specifies a new path.`sourceIdentity` The former OSTF.`identity` Identify the score you have received.

If you apply the amendment, edit it in the host's editing and storage function to match the intended Voice with the reference. Integrate and save the new OSTFP’s Score Declaration, Reference and Digest.`plan-migration` I will run it again. The plan. `eligible` and `true` In this case, from the entrance. `migrate-draft` can be executed. [The transition contract.](../spec/6.0/NATIVE_MIGRATION_DRAFT.md#変換手順と失敗)
