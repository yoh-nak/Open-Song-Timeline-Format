# OSTF SDK API reference

[![English](../docs/images/nav/lang-en.svg)](../docs/read/en/sdk/API_REFERENCE.md) [![日本語](../docs/images/nav/lang-ja.svg)](../docs/read/ja/sdk/API_REFERENCE.md) [![Español](../docs/images/nav/lang-es.svg)](../docs/read/es/sdk/API_REFERENCE.md) [![简体中文](../docs/images/nav/lang-zh.svg)](../docs/read/zh/sdk/API_REFERENCE.md)

[全体図と仕様分野別API索引 / Ecosystem map and API areas](../docs/OVERVIEW.md)

## Manage a shared AI connection

Use `AiConnectionManager` in the trusted control process of a DAW, plug-in host, or companion application. One manager can serve several callers, with a separate authorized grant for each caller. Obtain consent and negotiate provider capabilities first. The adapter owns provider authentication, the network or local runtime, and validation of Generation Exchange messages and artifacts.

| Method | Required inputs and result |
| --- | --- |
| `connect` | Authorized client, provider, endpoint, principal, scope, supported operations, byte limit, expiration (Unix milliseconds), and adapter. Returns a fresh local connection ID. It sends no music data |
| `submit` | The caller, active connection, and an approved request ID, scope ID, operation and immutable [owned byte snapshot](#byte-and-identity-apis). Returns a provider job snapshot with request ID, job ID, sequence and state. The caller must supply only bytes approved for this scope and destination |
| `disconnect` | The owning caller and connection ID. Revokes that connection locally, including replies still in flight. Existing jobs can continue at the provider |
| `status` | The owning caller, an authorized active connection to the original provider and scope, and the known request ID. Asks the adapter to identify the existing job, passing the job ID when known. No new submission is issued |
| `cancel` | The same identity inputs as `status`, plus a provider adapter that supports cancellation. A returned state of `cancelled` confirms it. Other states do not mean the job was cancelled |

Provider callbacks are asynchronous. In TypeScript/JavaScript, the input fields are `clientId`, `providerId`, `endpointId`, `principalId`, `scopeId`, `operations`, `maxBytes` and `expiresAtMs`. Python uses the equivalent snake_case fields. `submit(request)` receives the approved request fields and bytes. Optional `status(requestId, knownJobId)` and `cancel(requestId, knownJobId)` only act on existing jobs. Adapters must verify message identity, caller permissions and any errors before returning a normalized job snapshot. An adapter unable to look up a request with no known job ID reports failure without re-submitting.

Job snapshots can include a boolean `cancellationRequested` / `cancellation_requested`. The Generation Exchange adapter returns the provider's recorded value. A true value means the provider recorded the request. Use the job state `cancelled` to show confirmed cancellation. Adapters without cancellation evidence can omit the field. If the cancellation reply was lost, reconnect with a fresh grant and call `status` to recover the recorded value without issuing another cancellation request. [Lost cancellation reply example](../examples/sdk/daw-extensions/README.md#recover-after-losing-the-cancellation-reply)

The application supplies authenticated caller identities and must not expose the manager object directly as a plug-in capability. A scope ID represents an application-defined project instance and authorized data range. The manager checks its identity and the byte bound. The application creates the scoped payload and prompts for approval. Old, foreign, expired or conflicting replies are rejected with `SDK.STALE_ARTIFACT`, duplicated submissions with `SDK.IDEMPOTENCY_CONFLICT`, and unavailable adapter operations with `SDK.UNSUPPORTED_FORMAT`. Invalid requests and replies report `SDK.INVALID_ARGUMENT` or `SDK.INVALID_STRUCTURE`. State and job lookup records live in memory for the lifetime of the manager. Candidate bytes, persistent recovery and provider authentication belong to their respective integrations. [Draft and diagram](../spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md#ai-connection-diagram) · [Mock-provider examples](../examples/sdk/daw-extensions/README.md#connect-to-a-mock-ai-provider)

### Bind an AI connection to Generation Exchange

Use `createGenerationExchangeAiAdapter` / `create_generation_exchange_ai_adapter` to give the AI connection manager a transport for one inspected Generation Exchange 1.1 Submit and one authorized scope ID. Supply an [inspected Submit binding](#generation-exchange-11-project-artifacts), the allowed message size, an asynchronous exchange callback already bound to the authenticated route, and an allocator for fresh wire message IDs. The scope and approved immutable payload must match the inspected Submit byte for byte. The manager payload is the complete Submit envelope. The operation label belongs to the manager's negotiated grant.

The adapter sends that envelope once and uses the existing inspectors to correlate the Submission, status and cancellation replies to the correct request hash and job ID. Keep the same adapter across reconnection to poll the accepted job. An acknowledgement can be pending until a later status reply reports `cancelled`. A denied cancellation raises `SDK.INVALID_ARGUMENT` and a validated diagnostic without a job snapshot raises `SDK.UNRESOLVED_RESOURCE`. A mismatched response raises `SDK.STALE_ARTIFACT`.

When the Submit was attempted but no acceptance is available locally, the optional `recoverSubmission` / `recover_submission` callback receives the original Submit during `status`. It returns the stored or reconstructed Submission, or an empty result if there is no retained match. Use `readGenerationProviderSubmission` / `read_generation_provider_submission` at the provider to retrieve the current durable snapshot as a replayed Submission, keyed by the authenticated requester and exact Submit bytes. The provider function only reads its checkpoint. The client validates the receipt against the original message and updates the job identity before allowing ordinary status or cancellation. An absent match reports `SDK.UNRESOLVED_RESOURCE`. Keep recovery separate from the normal Submit path so it cannot start a job.

Provider authentication, staging the approved OSTFP, candidate publication and recovery after restarting the client are application or provider responsibilities. [Runnable reference providers](../examples/sdk/daw-extensions/README.md#exercise-generation-exchange-with-a-local-provider)

### Resume an AI job after restarting the client

Pass an optional asynchronous `recordAttempt` / `record_attempt` callback to `submit` for jobs that must survive a restart. Store the record conditionally before returning true. Use the client ID and request ID as the unique journal key. Returning false or raising an error prevents submission. The record contains the route, scope, operation and exact payload identity. Credentials, connection IDs and music bytes are excluded.

After restart, get a fresh grant for the same route and recover the original approved bytes. Call `resume` with the request and its trusted journal record. The adapter must support read-only recovery. A different scope, principal or payload is rejected. If no job is found, keep it pending for review. Check again with `status`. Do not create a second job automatically.

The host owns trusted durable storage, fresh authorization and preservation of the approved request bytes. Use the journal on every submission that must be safe against retries across processes. [Restart exercise](../examples/sdk/daw-extensions/README.md#resume-after-a-client-process-restart)

On a provider recovery route, derive the requester from the authenticated grant. Pass `authorize` to the provider lookup to check the grant before reading storage and again before returning. The TypeScript/JavaScript callback can be asynchronous, while Python takes a synchronous keyword-only callback. Only a result of true allows the lookup to continue. Revocation or expiry reports `SDK.STALE_ARTIFACT`. The transport must enforce scope and recheck authorization before sending the receipt. [Authenticated recovery example](../examples/sdk/daw-extensions/README.md#authenticated-recovery-over-http)

## Generate four bars of harmony offline

`generateHarmony` and `generate_harmony` take standalone Core 6.0.0 bytes, a request ID of at most 120 characters, a bar-aligned Source Tick, a spelled tonic and a byte limit. A request may name up to 128 protected ranges. Each chord fills one bar in a selection of four complete bars within the same 3/4, 4/4 or 6/8 meter span. Run either offline Harmony example with `--waltz` to display 2880 Source Ticks per chord at 960 PPQ. The default recipe proposes C, F, G and C in C major. An optional HarmonyProvider receives the key, PPQ, range and input identity and returns four diatonic degrees and its engine identity.

With a 4/4 intro at 480 PPQ and a 6/8 declaration at Tick 1920, `--mixed-meter` starts the four chords at 1920, 3360, 4800 and 6240. The next meter can begin at the exclusive end, Tick 7680. Earlier meter changes through the selected start must lie on whole-bar boundaries. The provider receives 6/8 and 1440 ticks per bar. Adoption preserves all tempo and meter declarations.

The `--six-eight` example saves a fixed 6/8 signature. Each chord covers six eighth notes, so its length is 2880 Source Ticks at 960 PPQ.

The SDK supplies the fixed source `meter` (`"3/4"`, `"4/4"`, or `"6/8"`) to HarmonyProvider. For example, at 960 PPQ the Provider can tell a 3/4 waltz from a 6/8 bar even though both report 2880 ticks per bar. Candidates from earlier SDKs may omit `meter`. A supplied value must agree with the source when the candidate is materialized.

`materializeHarmonyCandidate` and `materialize_harmony_candidate` recheck the exact input and authorized request, then return a new Score, its original bytes, inspection and verified candidate. The only change is to `harmony.chords`. Protected ranges, existing chords in range, invalid key or meter, duplicate IDs, stale input and unreviewed `generation` or `extensions` prevent materialization. File publication belongs to the caller. The example wraps the new Core with `packageScore` or `package_score` and reopens it.

![Four C-major chords occupy 0 to 15360 Source Tick at PPQ 960.](../docs/images/workshop/offline-harmony.svg)

[JavaScript](../examples/sdk/offline-harmony.mjs) · [Python](../examples/sdk/offline-harmony.py)

Set the optional `ending` to `tonic` (I), `dominant` (V) or `plagal` (IV–I, or iv–i in natural minor). The last option produces C–Am–F–C in C major and Am–F–Dm–Am in A natural minor with the built-in Provider. Try `--plagal-ending` in either example. The SDK checks the required degrees at generation and materialization for every Provider. A conflicting candidate returns `SDK.INVALID_STRUCTURE`. When omitted, the built-in recipe still gives C–F–G–C in C major and a custom Provider may end on any diatonic degree.

Set `seed` to an integer from 0 to 4294967295 to select a repeatable recipe for the requested ending. In C major, `--plagal-ending --seed 4` gives C–Dm–F–C. The built-in seeded recipes identify themselves as engine version `2`. The SDK passes the seed to custom Providers and checks the same seed when preparing a candidate for adoption. It stores the resulting Chords through the existing Core fields.

| Request | Built-in progression in C major | Use |
| --- | --- | --- |
| `ending: "tonic"` | C · F · G · C | Close the phrase |
| `ending: "dominant"` | C · Am · Dm · G | Lead into the next phrase |

Add `--dominant-ending` to either example above to list a progression whose last chord leads back to C. The example prints the chords and their Source Tick positions.

Set `mode: "minor"` to generate in natural minor, or `mode: "harmonic-minor"` to raise the seventh degree. Both modes use the spelled tonic and retain the authored minor Key. An intersecting Harmony Scale must match the selected intervals. Try `--minor --dominant-ending` for Am–F–Bdim–Em or `--harmonic-minor --dominant-ending` for Am–F–Bdim–E.

To apply an approved candidate to an existing OSTFP 2.0 with Core 6.0, pass the archive bytes and their SHA-256 and byte length to `materializeOstfpHarmonyCandidate` or `materialize_ostfp_harmony_candidate`, along with the request, candidate and limits. The SDK checks both the archive identity and the Score identity. It updates the Score and Manifest digests and the Score pin in a compatible Production Session. Bound attachments retain their original bytes. A stale input returns `SDK.STALE_ARTIFACT`. An active Audio Model or a companion that requires separate review returns `SDK.UNSUPPORTED_FORMAT`. The returned `ByteSequence` can be reviewed before the host saves it.

```mermaid
flowchart LR
    ZIP["Original OSTFP SHA-256 + byte length"] --> Score["Update harmony.chords"]
    Candidate["Candidate with source Core identity"] --> Score
    Score --> Pins["Refresh Production and Manifest hashes"]
    Pins --> New["New OSTFP bytes · same attachments"]
```

Run either example with `--existing-project` to use the [routing project](../examples/sdk/harmony-routing.ostfp).

## Generate a melody in an existing clip

Use `generateMelody` or `generate_melody` with Core 6.0 bytes, the existing melodic track and empty clip IDs, a bar-aligned Source Tick, a MIDI root pitch and a byte limit. One structured triad must cover the selected 3/4, 4/4 or 6/8 bar. The built-in provider plays root, third and fifth in quarter notes, then the third again in 4/4. A custom provider returns one index from `chordPitches` per beat. For 3/4, its context sets `beatsPerBar: 3` (`beats_per_bar` in Python). Run either standalone example with `--waltz`.

With `--six-eight` the built-in provider plays the root and fifth as two dotted-quarter Notes. PPQ must be even. A custom provider receives `meter: "6/8"`, `beatsPerBar: 2` and `beatTicks` (Python `beats_per_bar` and `beat_ticks`) and returns two pitch indices.

`materializeMelodyCandidate` or `materialize_melody_candidate` rechecks the exact input, selected clip, candidate and protected ranges. Only the selected `notes` array gains new entries. The output is a separate Core artifact. A stale Core returns `SDK.STALE_ARTIFACT`. An occupied or unsupported clip or a required review returns `SDK.UNSUPPORTED_FORMAT`. The examples reopen the generated notes on the Source clock.

[JavaScript](../examples/sdk/offline-melody.mjs) · [Python](../examples/sdk/offline-melody.py) · [Input and timing diagram](../docs/MUSIC_GENERATION_ENGINE.md#first-melody-generator)

Open `melody-routing.ostfp` and generate a candidate from its embedded Core. Pass the exact archive identity, limits, request and candidate to `materializeOstfpMelodyCandidate` or `materialize_ostfp_melody_candidate`. Reopen the new archive before saving it. The SDK checks both identities, updates the routing-only Production Session’s Score reference and the Manifest digests, and preserves bound attachments byte for byte. Expression, DSP, Audio Model and plug-in state require separate review. Run either example with `--existing-project`. [OSTFP example](../examples/sdk/melody-routing.ostfp)

## Generate a bass phrase in an existing clip

Use `generateBass` or `generate_bass` with a Core 6.0 Score, an empty melodic Clip, a Source Tick aligned to a 3/4, 4/4 or 6/8 bar and the MIDI root. The internal provider plays the root for two beats and the written fifth for one beat. In 4/4 it closes with another beat on the root. In 3/4, the Provider context gives `beatsPerBar: 3` (`beats_per_bar` in Python) and expects two pitch indices. A caller-supplied provider chooses root or fifth for each slot. `materializeBassCandidate` or `materialize_bass_candidate` checks the original bytes and candidate before returning a separate Core. Only the chosen `notes` array changes. The same errors as Melody apply to stale input, protection and overlapping notes.

With `--six-eight`, Bass plays the root and written fifth in two dotted-quarter slots. PPQ must be even. A custom Provider receives `meter`, `beatsPerBar: 2` and `beatTicks` (Python `beats_per_bar` and `beat_ticks`).

[JavaScript](../examples/sdk/offline-bass.mjs) · [Python](../examples/sdk/offline-bass.py) · [Bass timing and input](../docs/MUSIC_GENERATION_ENGINE.md#first-bass-generator)

## Generate a drum pattern in an existing clip

Use `generateRhythm` or `generate_rhythm` with standalone Core 6.0, the ID of a drum Track and empty Clip, the `kitId` assigned to the track, three distinct Sound Slot IDs and a Source Tick aligned to a 3/4, 4/4 or 6/8 bar. PPQ must be divisible by four. The built-in Provider produces a backbeat and eighth-note closed hats. A custom Provider chooses distinct pairs of eighth-note step and slot index (0–2). In 3/4 the context sets `beatsPerBar: 3` (`beats_per_bar` in Python), steps run 0–5 and the maximum is 18 hits. In 4/4, steps run 0–7 and the maximum is 24. The result uses `soundSlotId`. `materializeRhythmCandidate` or `materialize_rhythm_candidate` checks the original bytes, kit, scope and candidate before returning a separate Core.

With fixed 6/8, the built-in pattern places kick at eighth-note step 0, snare at step 3, and closed hat at all six steps. A Provider receives `meter: "6/8"` and uses steps 0–5. Run either Rhythm example with `--six-eight`.

[JavaScript](../examples/sdk/offline-rhythm.mjs) · [Python](../examples/sdk/offline-rhythm.py) · [Rhythm grid and input](../docs/MUSIC_GENERATION_ENGINE.md#first-rhythm-generator)

## Generate and apply one three-part phrase

Import the generation and materialization functions from `ostf-sdk-development/generation` or `ostf_sdk.generation`. The example uses Core to read the resulting notes.

Use `generatePhrase` or `generate_phrase` with the three part requests on distinct Tracks in the same 3/4, 4/4 or 6/8 bar. The `--waltz` example rereads three melody notes, two bass notes and nine drum hits. Each part has its own request ID. Supply an optional Melody, Bass or Rhythm Provider to replace just that part. The candidate binds all three results to the same original Core. `materializePhraseCandidate` or `materialize_phrase_candidate` verifies all three before returning one detached Core. A stale input, rejected part or output over the byte limit halts the whole edit.

The standalone `--six-eight` and `--mixed-meter` examples each reread two melody notes, two bass notes and eight drum hits. PPQ must be divisible by four. With `--mixed-meter`, all three parts start at Source Tick 1920 in a 6/8 bar after a 4/4 intro. The bar must start on the active meter's grid. A meter change is allowed at its exclusive end, Tick 3360 in this example.

Run either example with `--existing-project` to apply the candidate to `phrase-routing.ostfp`. Pass the original archive identity, limits, request and candidate to `materializeOstfpPhraseCandidate` or `materialize_ostfp_phrase_candidate`. The SDK checks the original Core as well as the ZIP, updates the Production and Manifest digests and returns one detached archive. The three mixer routes and bound attachment are preserved. Projects with Audio Model, Expression, DSP or plug-in state require separate review. [OSTFP example](../examples/sdk/phrase-routing.ostfp)

Run either offline Phrase example with `--waltz --existing-project` to use the routed 3/4 sample. Both SDKs reopened the same 6219-byte project, preserved the three mixer routes to master and retained the bound attachment. [Routed 3/4 project](../examples/sdk/phrase-routing-waltz.ostfp)

[JavaScript](../examples/sdk/offline-phrase.mjs) · [Python](../examples/sdk/offline-phrase.py) · [Phrase timing and input](../docs/MUSIC_GENERATION_ENGINE.md#first-phrase-generator)

## Share an external OSTF session

Use `ExternalOstfSession` in the trusted manager when multiple DAW extensions must review and update one external Core score without relying on a DAW's OSTF integration. Give each participant a separate subscription and a projection with only the data it may read. The caller validates the input format when opening a file and supplies scope-aware projectors and operation handlers that validate target and scope and return a complete preserved artifact. The manager assigns a unique session instance ID, authorizes participation and transmits invalidation or disconnect events to clients.

| API | Input and outcome |
| --- | --- |
| Constructor | Unique session instance ID, immutable opened artifact, synchronous projector and optional writer bound to the opened storage object. Revision and saved revision start at 1 |
| `join`, `read`, `notice`, `leave` | The manager assigns a scope and a table of trusted handlers. The same Project Sync snapshot and notice contracts apply. Revocation ends access through that subscription |
| `apply` | After explicit confirmation pass the subscription, exact base revision, unique proposal ID, operation name and bounded bytes. Publishes fresh projections only after the operation succeeds and returns changed complete bytes |
| `undo`, `redo`, `exportSnapshot` / `export_snapshot` | Undo and Redo publish new revisions. Export returns the exact current bytes and revision for explicit Save As without changing the storage target |
| `save`, `savedRevision` / `saved_revision` | Save passes the exact last persisted bytes and new artifact to the bound writer. Return true only after atomic conditional replacement. A failed save leaves both the baseline and saved revision intact |
| `close` | Ends the session, revokes its subscriptions and discards Undo history. Reopening needs a new session ID |

The core state lives in one process. Python callers serialize calls. TypeScript/JavaScript accepts asynchronous operation and storage handlers and rejects overlapping state changes while they run. Keep I/O off the audio callback. A stale revision, ended subscription or failed conditional save reports `SDK.STALE_ARTIFACT`. A replay using an applied proposal ID and the current revision reports `SDK.IDEMPOTENCY_CONFLICT`. An absent conditional writer reports `SDK.UNSUPPORTED_FORMAT`. A disallowed operation, no-op, or empty Undo reports `SDK.INVALID_ARGUMENT`. An import or Save As can use existing artifact readers and writers. Keep standalone resource paths and OSTFP bindings intact when changing the output location. [Contract and diagram](../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md#external-session) · [Runnable examples](../examples/sdk/daw-extensions/README.md#manage-an-external-session)

### Reload a saved artifact

Use `reloadSaved` / `reload_saved` when another writer has saved a new artifact and the session has no unsaved revision. The manager reads and validates the artifact from the same bound storage and passes it with the session revision it reviewed. The SDK rejects a stale or unsaved revision with `SDK.STALE_ARTIFACT`. Storage reads and any storage-side version tokens remain the adapter's responsibility.

A changed artifact becomes both the working and saved revision. It publishes fresh authorized views and clears Undo and Redo for the old working history. In a clean session, identical bytes leave the revision and history unchanged. Reload does not write to storage or change the subscription IDs. [Diagram and runnable example](../examples/sdk/daw-extensions/README.md#reload-an-externally-saved-score)

### Discard local edits and reload

Use `discardAndReloadSaved(expectedRevision, artifact)` in TypeScript/JavaScript or `discard_and_reload_saved(expected_revision, artifact)` in Python after the manager explicitly confirms discarding the reviewed local revision. Pass the exact current project revision and the verified artifact from the bound storage. The operation returns the resulting saved project revision and clears Undo and Redo when replacing the working history. An unsaved revision is replaced even when its bytes match the externally saved copy. The manager adopts the storage token only after success. A stale project revision reports `SDK.STALE_ARTIFACT`. An argument that is not an owned byte sequence reports `SDK.INVALID_ARGUMENT`. An error while creating the views leaves the local edits and the saved revision intact. [Diagram and OSTFP example](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

### Replace a Project Sync subscription

Use `replaceSubscription` / `replace_subscription` when a participant's authorized read scope changes. Both `ProjectSyncHost` and `ExternalOstfSession` take the active subscription ID and the new scope, then return a new subscription and its current snapshot. The session manager also accepts the newly authorized edit handlers. Omit handlers to give the replacement read access only.

After a successful replacement, discard the old client view and start a new client from the returned snapshot. The old subscription can no longer read, poll, or apply edits. An unrecognized scope fails with `SDK.INVALID_ARGUMENT` and leaves the old subscription active. An ended subscription reports `SDK.STALE_ARTIFACT`. To withdraw access regardless of replacement, revoke the old subscription explicitly. The project and saved revisions stay the same when the grant changes. [Diagram and example](../examples/sdk/daw-extensions/README.md#replace-the-read-and-edit-grant)

Pass the scope as a string. An array or object supplied as the scope is rejected with the same invalid-argument diagnostic, and the previous read and edit grant stays active.

### Read after a Project Sync notice

A Project Sync notice is an object with a nonempty subscription ID. A notice for the active subscription also requires a positive safe-integer revision. Invalid arguments preserve the current snapshot or pending read and report `SDK.INVALID_ARGUMENT`. The client ignores notices for other subscriptions and all notices after disconnecting. [Project Sync example](../examples/sdk/tools-editing/README.md#refresh-background-harmony-after-a-commit)

While a read is pending, pass the host snapshot to `ProjectSyncClient.accept`. The Python binding expects a `ProjectSyncSnapshot`, and the TypeScript binding accepts the corresponding object. A malformed reply envelope or an invalid revision or view for the pending snapshot reports `SDK.INVALID_ARGUMENT` and leaves the pending read intact. A reply to a different subscription or a reply older than the required revision returns false. The client also returns false for replies received after the pending read has completed or the client has disconnected.

## Send two channels to one bus

The melody and recording each have a send to the parallel bus. Use a unique send ID throughout the mixer, even for disabled sends. If a later send repeats an ID, the routing report points to that entry with duplicate-send-id.

[two-sends.ostfp](../examples/sdk/mixer-sends/two-sends.ostfp) · [JavaScript](../examples/sdk/mixer-sends/read.mjs) · [Python](../examples/sdk/mixer-sends/read.py)

## Match an audio boundary to the tempo saved in the score

When aligning a waveform with the saved score, pass the original Core bytes to ostfElapsedSourceSampleFrames. At 480 ticks per quarter note, 120.1 BPM and 44,100 Hz, the first tick lasts exactly 55125/1201 sample frames. Rust returns the same fraction from elapsed_sample_frames. If your C++ editor has already changed the tempo in memory, use ostfElapsedSampleFrames on that overview to measure the edited value.

For Core 5.4.0 or 6.0.0, supply startTick (inclusive), endTick (exclusive) and sampleRateHz (1–768000). A valid empty interval yields 0/1. The C++ preview checks the entire tempo map, which starts at tick zero. A selected decimal coefficient must fit in 128 unsigned bits and its normalized power of ten must be within −38 to 38. Each reduced segment and running total must fit in two unsigned 64-bit integers. Limits produce SDK.RESOURCE_LIMIT.

## Place a selection on the audio sample grid

At 44,100 Hz the first beat in this file spans 42,336 frames and the second spans 21,168. Together they occupy 63,504 frames. Selecting only the first tick yields 441/10 frames (44.1). A host can keep the fraction until it needs an integer boundary for a waveform or buffer.

`elapsed_sample_frames(&song, start_tick, end_tick, sample_rate_hz)`

Pass the original Core bytes, the inclusive start tick, the exclusive end tick and the sample rate in Hz (1–768000). The Rust preview reads the original decimal tempo numbers for Core 5.4.0 and 6.0.0. The reduced numerator and denominator must each fit in an unsigned 64-bit integer. Decimal coefficients, powers of ten and intermediate products are bounded by unsigned 128-bit arithmetic. The calculation checks the score clock and uses source positions, including when a performance plan repeats a passage.

An empty valid selection yields 0/1. A reversed range or invalid sample rate gives SDK.INVALID_ARGUMENT. An unordered clock or a tempo outside (0,1000] gives SDK.INVALID_STRUCTURE. A valid clock beyond the arithmetic bounds gives SDK.RESOURCE_LIMIT.

The C++ overview stores BPM as a double. Its frame fraction is exact for that stored value. At 480 PPQ and 44100 Hz, one tick at 120.1 BPM gives 64651283713228800/1408547695956241 through the C++ overview and 55125/1201 through the Rust source-byte query. At 120 BPM both give 735/16.

## Show the duration of a selection in a Rust editor

The example file has 960 ticks per quarter note. The first beat at 62.5 BPM lasts 0.96 seconds. The next beat at 125 BPM lasts 0.48 seconds. The Rust preview reports 1.44 seconds when you select both beats. The calculation follows source score ticks. A repeated passage in a performance plan has its own playback positions.

`elapsed_score_seconds(&score, start_tick, end_tick)`

Pass a parsed ScoreOverview and a start and end tick. A tempo change at the start applies immediately. A change at the end belongs to the following selection. An empty range yields zero. A nonempty range needs an active tempo at its start. Reversed ranges, invalid tempo maps and results outside finite floating-point seconds return diagnostics.

[selection_time.rs](../sdk/rust/examples/selection_time.rs)

## Migrate a standalone score with its recordings

An editor opening an older song can keep the original take beside the upgraded score. This development API accepts standalone Core 5.4.0 and produces Core 6.0.0 for songs supported by the converter.

Import the same migration function from `ostf-sdk-development/conversion` or `ostf_sdk.conversion`.

`migrateCoreWithSuppliedResources(source, suppliedResources, maxScoreBytes, maxResourceBytes, maxTotalResourceBytes)` · `migrate_core_with_supplied_resources(source, supplied_resources, max_score_bytes, max_resource_bytes, max_total_resource_bytes)`

Pass the complete score and a map from each declared resource ID to its file bytes. The last three arguments are required byte limits for the score, one resource and the sum of all resources. Each ID counts towards the total, including IDs that share a URI.

The score limit covers the complete input and final output. A score exactly at the limit can migrate when the output also fits. Each media file has its own separate limit, and all declared files share the aggregate media limit.

The migration result retains the original and converted score bytes and both identities. Resources follow declaration order. Each row retains the saved URI, the optional declared SHA-256, the measured identity and a snapshot of the supplied bytes. For an unpinned file the digest identifies the received take. The host chooses the files and saves the result at locations that preserve the relative URIs.

`migration`, `resources[]` · `resourceId`, `uri`, `declaredSha256`, `identity`, `bytes`

A missing resource, an extra ID, an exceeded limit or a changed pinned recording stops the migration. Two IDs with exactly the same URI must supply identical content. Other score migration checks still apply.

- `SDK.UNRESOLVED_RESOURCE` — `resourceId`
- `SDK.INVALID_ARGUMENT` — `suppliedResources`
- `SDK.STALE_ARTIFACT` — `sha256`, `uri`
- `SDK.RESOURCE_LIMIT` — `maxScoreBytes`, `maxResourceBytes`, `maxTotalResourceBytes`
- `SDK.INVALID_STRUCTURE` — `resources[]`
- `SDK.UNSUPPORTED_FORMAT` — `version`

[JavaScript](../examples/sdk/workshop/upgrade-with-media.mjs) · [Python](../examples/sdk/workshop/upgrade-with-media.py) · [Daybreak](../docs/OVERVIEW.md#standalone-media)

## Check a supplied Core resource by ID

A DAW can check a replacement recording before attaching it to a song. Select one resource by its saved ID and supply the complete bytes the user chose. The operation supports standalone Core 5.4.0 and 6.0.0 and reads all four resource kinds. The URI is returned as written. The host controls access to files and the network.

`inspectSuppliedCoreResource(source, resourceId, supplied, maxScoreBytes, maxResourceBytes)` · `inspect_supplied_core_resource(source, resource_id, supplied, max_score_bytes, max_resource_bytes)`

Pass the score bytes, resource ID, supplied bytes, maximum score size and maximum resource size, in that order. Both limits count bytes. The score and supplied file each have their own SHA-256 and byte length in the result. The returned byte snapshot keeps its contents when the caller changes its input buffer.

The result includes the selected ID, kind and URI. A non-null declared digest matched the supplied bytes. An absent pin still yields an actual digest, with no claim about the intended file. A mismatched pin raises a stale-artifact error. Unknown IDs, duplicate IDs, malformed declarations, unsupported editions and exceeded byte limits have distinct diagnostics as listed below.

`resourceId`, `kind`, `uri`, `declaredSha256`, `scoreIdentity`, `identity`, `bytes`

- `SDK.UNRESOLVED_RESOURCE` — `resourceId`
- `SDK.INVALID_STRUCTURE` — `resources[]`
- `SDK.STALE_ARTIFACT` — `sha256`
- `SDK.UNSUPPORTED_FORMAT` — `format`, `version`
- `SDK.RESOURCE_LIMIT` — `maxScoreBytes`, `maxResourceBytes`

[JavaScript](../examples/sdk/workshop/inspect-resource.mjs) · [Python](../examples/sdk/workshop/inspect-resource.py) · [Daybreak](../docs/OVERVIEW.md#standalone-media)

[C++](cpp/README.md) · [check_recording.cpp](../examples/sdk/check_recording.cpp) · [Rust](rust/README.md) · [check_recording.rs](rust/examples/check_recording.rs)

## Inspect draft track freeze declarations

Use `inspectDraftTrackFreezes(source, maxByteLength, activeScoreSha256)` or `inspect_draft_track_freezes(source, max_byte_length, active_score_sha256)` to list the channels with a saved freeze record. Pass Production JSON bytes, the capture bound in bytes, and the lowercase SHA-256 of the active Score obtained independently. The result retains the original Production bytes and each record's `[0, endTick)` interval, asset ID, Score and input ZIP digests, and declaration issues. Channel IDs and asset IDs must resolve uniquely. An empty record list means there are no saved freezes.

Invalid input digests use `SDK.INVALID_ARGUMENT`, capture bounds use `SDK.RESOURCE_LIMIT`, an unexpected profile uses `SDK.UNSUPPORTED_FORMAT`, and malformed or duplicate records use `SDK.INVALID_STRUCTURE` with a JSON Pointer. An empty issue list indicates that the checked declarations agree. To check the embedded media and timing, use the draft OSTFP inspector below. [Runnable examples and issue list](../examples/sdk/track-freeze/README.md)

## Check the embedded render in a draft freeze project

`inspectDraftOstfpTrackFreezes(source, limits)` and `inspect_draft_ostfp_track_freezes(source, limits)` opt into reading the draft field in an OSTFP 2.0.0 project with Core 6.0.0. Pass the original ZIP bytes and the usual `OstfpLimits`. The result retains the exact archive, finds the Production member through the Manifest and reports each declaration and its render inspection separately.

The current subset checks embedded RIFF integer PCM WAVE, mono or stereo, at 8, 16, 24 or 32 bits. It compares declaration metadata with the WAVE header and compares actual frames with the ceiling of the exact saved step-tempo duration at the native rate. The interval starts at source tick zero and must fit within the saved Timeline duration. A missing binding, undecodable PCM or timing disagreement is recorded per freeze. An invalid archive or inconsistent Manifest/member hash still fails package inspection. Playback, rendering, reactivation and the continued validity of upstream inputs remain separate. [Run the bound render cases](../examples/sdk/track-freeze/README.md#check-an-embedded-render)

## Stage an externally rendered track freeze

Call `stageDraftTrackFreeze(source, limits, request, render)` in TypeScript/JavaScript or `stage_draft_track_freeze(source, limits, render, *, channel_id, render_asset_id, end_tick, input_project_sha256)` in Python. Pass the current OSTFP snapshot, the input ZIP digest captured for the render, one mixer channel, an unused ASCII render ID, the exclusive Source Tick endpoint and the WAV bytes rendered by the host immediately before the mixer. The result carries the original ZIP, the complete draft output and the reopened freeze inspection.

A mismatched input digest yields `SDK.STALE_ARTIFACT`. An unusable endpoint, occupied ID or already frozen channel yields `SDK.INVALID_ARGUMENT`. Invalid render length or channel count yields `SDK.INVALID_STRUCTURE`. The staged ZIP remains subject to the supplied expanded byte, archive byte and member limits. Apply the complete output only through a conditional host save against the same original input ZIP. [Capabilities, example and limits](../examples/sdk/track-freeze/README.md#stage-a-render-for-conditional-save)

## Replace an existing freeze render

Use `stageDraftTrackRerender(source, limits, request, render)` or `stage_draft_track_rerender(source, limits, render, *, channel_id, render_asset_id, end_tick, input_project_sha256)`. These use the same request and staging result as freeze. The input digest is the exact current frozen ZIP used to render the live source chain. The result replaces the selected freeze record in place, adds the new bound WAVE, and preserves the earlier WAVE and other freezes.

The channel must already have a freeze and the replacement uses an unused asset ID. Violating either condition yields `SDK.INVALID_ARGUMENT`. A changed input ZIP yields `SDK.STALE_ARTIFACT`. Render, original-input and archive checks match freeze staging. The host applies the complete replacement through a conditional Save. [Replacement and example](../examples/sdk/track-freeze/README.md#replace-a-saved-freeze-render)

The reference host uses the captured input digest when applying the proposal and checks the storage revision again at Save. Reopening selects the new bound WAV. Undo and Redo restore the exact ZIPs on either side of the replacement. [Conditional replacement in the reference host](../examples/sdk/track-freeze/README.md#save-a-replacement-and-undo-it)

## Stage an unfreeze without deleting the render

Use `stageDraftTrackUnfreeze(source, limits, channelId, expectedProjectSha256)` or `stage_draft_track_unfreeze(source, limits, *, channel_id, expected_project_sha256)`. The digest is that of the current reviewed ZIP. The output removes one freeze record, rebinds the Production digest and retains the render asset, its binding, current mixer settings and other freeze records. If the channel is already live, `removed` is `null` / `None` and the output is the exact input ZIP.

A changed ZIP yields `SDK.STALE_ARTIFACT`. An absent owner or unavailable original audio binding or enabled device state yields `SDK.UNRESOLVED_RESOURCE`. Ineligible or ambiguous channels return `SDK.INVALID_STRUCTURE`. A damaged render can remain in the project if the package and its hashes are intact. The host verifies that it can reactivate the channel and then saves conditionally. [Unfreeze and media retention](../examples/sdk/track-freeze/README.md#stage-an-unfreeze)

Both staging APIs reject an original audio region with invalid declared source bounds or fades using `SDK.INVALID_STRUCTURE`. The check uses the region's offset, length and fade ticks and the bound asset's declared frame count. When the original asset is recognized as supported integer PCM WAVE, its actual frame count, sample rate and channel count must also match the declaration. The host verifies that other original audio can be decoded and that the live device chain can run.

A device slot on the target channel requires its selected renderer's stored dependencies if enabled and non-bypassed at any tick in the operation's interval. The check overlays boolean `deviceControl` points on the saved flags, applies simultaneous changes together and excludes the endpoint. Freeze uses the render interval and unfreeze uses the live timeline or all authored control points if no positive timeline duration is available. An unavailable Portable DSP graph or resource binding, or an unavailable declared native state, yields `SDK.UNRESOLVED_RESOURCE`. On success the candidate updates an existing Portable DSP `productionSha256` and the corresponding Manifest digest along with Production. [Portable DSP dependencies](../examples/sdk/track-freeze/README.md#portable-dsp-dependencies)

A host can combine unfreeze and an edit to the original source in one authorized `ExternalOstfSession.apply` operation. The handler uses the current ZIP to stage the unfreeze, applies and validates the source edit against that candidate, and returns the complete result. One Undo then restores the exact pre-edit frozen ZIP. [Reference host operation and failure cases](../examples/sdk/track-freeze/README.md#edit-a-frozen-track)

## Unfreeze all tracks in one candidate

Use `stageDraftTrackUnfreezeAll(source, limits, expectedProjectSha256)` or `stage_draft_track_unfreeze_all(source, limits, *, expected_project_sha256)` on a Core 6.0.0 OSTFP. The same original-input checks as single-track unfreeze apply to every saved freeze before the SDK returns a candidate. The result contains `original`, `output` and all `removed` records in their saved order. An OSTFP with no saved freeze records returns the exact input ZIP and an empty list or tuple.

An unavailable live input or a stale input digest fails the entire call. The previous renders and mixer edits remain available in a successful output. Use the output through one conditional Save. [All-track unfreeze example](../examples/sdk/track-freeze/README.md#unfreeze-all-tracks-in-one-save)

The reference host applies the complete candidate as one revision, checks the persisted revision at Save, and restores both freeze records with one Undo. [Conditional Save and Undo](../examples/sdk/track-freeze/README.md#save-all-track-unfreeze-and-undo-it)

## Check a WAV delivered with a Core file

Use the byte identity operation on the WAV selected by the host. Compare its SHA-256 with the selected audio resource in the score. The caller chooses the file and interprets an absent digest as unpinned. The Daybreak example also shows two recordings of equal size with different audio.

`identifyBytes(source, maxByteLength)` · `identify_bytes(source, max_byte_length)` · [Daybreak](../docs/OVERVIEW.md#standalone-media) · [JavaScript](../examples/sdk/workshop/check-recording.mjs) · [Python](../examples/sdk/workshop/check-recording.py)

## Read the MIDI messages under a held note

Use the development SDK to draw control points for one saved Core clip. CC11 controls expression, channel pressure applies to the channel, and poly pressure carries a key number. A bend of 8192 is centered. The receiver sets the pitch range.

`readCoreMidiEventWindow(source, trackId, clipId, startTick, endTick, maxInputBytes, maxChecks)` / `read_core_midi_event_window(source, track_id, clip_id, start_tick, end_tick, max_input_bytes, max_checks)`

The source is a standalone Core 6.0.0 file. Supply its bytes, track ID, clip ID, inclusive start, exclusive end, byte limit and traversal budget. Positions are safe integer Source Ticks. Empty windows return an empty list. Each row contains the original signed clip offset, absolute tick, ID, message type and its wire values. Optional channel, target note and order remain available when authored.

Supported types are controlChange (controllers 0–119), channelMode (120–127), programChange (program 0–127), channelPressure, polyPressure (with pitch) and pitchBend (value14 from 0 to 16383). Events sort by source tick and order; omitted order compares as 1. Equal keys retain stored order for display. The query returns saved points on the selected clip, including muted material. Values held from before the selection, live MIDI routing, playback order and Clip Choices are outside its scope.

Use SDK diagnostics to distinguish invalid arguments or stored fields, missing references, exceeded limits and unsupported Clip Choices.

[Core](../examples/sdk/score-expression/hold-the-d.ostf) · [JavaScript](../examples/sdk/score-expression/read-midi.mjs) · [Python](../examples/sdk/score-expression/read-midi.py)

<a id="map-core-source-ticks-to-sample-frames"></a>

## Map saved Source Ticks to sample frames

`readCoreSourceFramePositions(source, sourceTicks, sampleRateHz, maxInputBytes, maxChecks)` / `read_core_source_frame_positions(source, source_ticks, sample_rate_hz, max_input_bytes, max_checks)`

Pass Core 5.4.0 or 6.0.0 bytes, nondecreasing Source Ticks, a sample rate from 1 to 768000 Hz, a byte limit and a work limit. Tempo begins at Tick zero. The SDK integrates step changes using the original decimal BPM tokens. Each result carries the Source Tick, a reduced exact fraction as decimal strings, and a nearest-even integer sample frame. Duplicate ticks retain their positions in the result. The call uses the source timeline clock for all requested ticks.

Invalid request arguments and invalid tempo data have distinct diagnostics. A check, precision or safe frame overflow returns `SDK.RESOURCE_LIMIT` without a partial result.

The C++ and Rust previews return elapsed frames as a reduced fraction with unsigned 64-bit components. A selection starting at tick zero measures the same interval as these position APIs. The previews return `SDK.RESOURCE_LIMIT` if the reduced numerator or denominator exceeds that width. TypeScript and Python may return those fractions as decimal strings, subject to their precision and work limits. They also return a rounded index, which must fit a safe integer. The previews leave integer rounding to the caller. [Shared cases](../sdk/fixtures/core-source-frame-interop.json)

[JavaScript](../examples/sdk/preview-pitch-bend.mjs) · [Python](../examples/sdk/preview-pitch-bend.py)

## Read the consonant before a note

SDK 0.7.0 adds one phoneme query and one event type to both bindings. Existing calls and files need no migration. OSTF 6.0.0 and the C++ and Rust previews retain their published scope.

`readCorePhonemeWindow(source, voiceId, clipId, startTick, endTick, maxInputBytes, maxChecks)` / `read_core_phoneme_window(source, voice_id, clip_id, start_tick, end_tick, max_input_bytes, max_checks)`

Supply standalone Core 6.0.0 bytes, a voice ID, a clip ID on its track, start and end in Source Ticks, a byte limit and a traversal budget. The query reads the specified saved clip, including an inactive take.

Select [3800, 3960) to find both events. Each row keeps the full interval, the signed clip offset, the alphabet and symbol, the lyric unit ID and any written note ID, namespace and order. Add the clip start to the offset to obtain the score start.

Events are sorted by score start. At a shared start, explicit orders must be distinct and present on every event. If all omit order, the SDK retains file order for display and the pronunciation order is unresolved. A clip without timed events gives an empty list, even when a lyric has a written pronunciation.

The numeric window requires nonnegative safe integers and start ≤ end. The work and byte limits must be nonnegative safe integers. Diagnostics distinguish invalid arguments, invalid data or mixed tie orders, missing references, exhausted limits and unsupported Clip Choices. This query reads authored timing only.

[JavaScript](../examples/sdk/phoneme-window/read.mjs) · [Python](../examples/sdk/phoneme-window/read.py)

## Read the lyrics for a selected vocal passage

A vocal editor can open the chorus and show which notes share a syllable. In the example, one “Ah” spans D4 and F4. The next E4 has no lyric.

`readCoreLyricWindow(source, trackId, startTick, endTick, maxInputBytes, maxChecks)` / `read_core_lyric_window(source, track_id, start_tick, end_tick, max_input_bytes, max_checks)`

Pass the standalone Core 6.0.0 bytes, track ID, start and end in Source Ticks, input byte limit and traversal budget. The start is inclusive and the end exclusive. Overlapping saved notes keep their original start and end.

Selecting ticks 4800–6720 returns F4 and E4. The alignment still names D4 and F4, so the editor can show that F4 continues “Ah”. Look up each unit by ID. Unit and note lists can have different lengths.

This read-only query follows the saved Comp on the source timeline. Clip Choices are unsupported. Invalid bounds, missing references and exhausted limits produce SDK diagnostics. A singing engine supplies pronunciation and audio.

SDK 0.6.0 adds one read operation and two result types to both bindings. Existing callers can keep their current calls. The published OSTF 6.0.0 fields and the C++ and Rust previews are unchanged.

[JavaScript](../examples/sdk/lyric-window/read.mjs) · [Python](../examples/sdk/lyric-window/read.py)

## Read a finite Visit note window

**Since SDK 0.4.0.** Use this query to populate a performance-order piano roll, including a repeated section that uses another saved Comp. Use the existing source-window API to show notes in their written order. [Illustrated example](../examples/sdk/visit-note-window/repeat.ostf) · [演奏順の図](reference/music/visit-notes.svg)

`readCoreVisitNoteWindow(source, planId, startTick, endTick, maxInputBytes, maxChecks)` and `read_core_visit_note_window(source, plan_id, start_tick, end_tick, max_input_bytes, max_checks)` take six required arguments. Supply standalone Core 6.0.0 bytes, a unique plan ID, nonnegative safe-integer performance ticks with start ≤ end, an input-byte limit and a traversal budget. There are no implicit selections or default limits. The plan must be orderedFinite with at least one Visit and a Parts array on each Visit. SDK 0.5.0 adds track-specific realization. An explicit Part takes precedence over the plan default. A `fixed` track uses eligible notes and the saved or Visit-selected Comp. A `silent` track emits no notes and the Visit still consumes its full duration. An `unspecified` default is usable when every Score track has a resolved Part on every Visit.

Each CoreVisitNote contains the Visit ID, a CoreWindowNote with original source ticks, and performance start/end ticks. Results overlap the half-open query and keep their full performed gates. They sort by performed attack, then authored track/clip/note order on ties. Adjacent source sections in a Visit sustain. A gap, backward jump or new Visit cuts the previous gate. A held tail at a discontinuous entry produces no new attack. Conditional notes retain their probability, without making a random draw. A Visit selection overrides the saved Comp, explicit null silences that group, and absent overrides use its saved output clips. Tempo and wall-clock seconds do not affect either tick coordinate.

Empty selections and selections past the song return an empty list after checking inputs. Invalid arguments, malformed notes, IDs, visit ordinals or tick overflow, exhausted byte/work limits and unsupported editions, plans or Clip Choices raise SDK diagnostics. An open Part or uncovered track with an unspecified default anywhere in the selected plan raises `SDK.UNSUPPORTED_FORMAT`, even outside the requested window. No partial list is returned. A missing Part track raises `SDK.UNRESOLVED_RESOURCE`. Duplicate bindings, invalid modes and inconsistent playingRole replacements raise `SDK.INVALID_STRUCTURE`. [Track-rest example](../examples/sdk/visit-note-window/rest-on-repeat.ostf) · [Diagram](reference/music/visit-parts.svg)

The result is a bounded read projection. It does not execute a sequencer, apply Production routing or modify the supplied bytes. [TypeScript / JavaScript](reference/typescript/score.md#readcorevisitnotewindow) · [Python](reference/python/score.md#read_core_visit_note_window)

[言語別の図解APIリファレンス / Illustrated language reference](reference/README.md)

## Read a Core note window

Pass standalone Core 6.0.0 Score bytes to `readCoreNoteWindow` or `read_core_note_window`. Use the Score’s own PPQ and an ordered half-open source-tick range. Supply independent byte and work limits, then optional track and clip IDs. A clip filter requires its owning track. Unresolved filters raise `SDK.UNRESOLVED_RESOURCE`. An empty interval still validates the input.

The reader checks the saved MIDI Take Groups and uses enabled tracks, clips and notes, including the materialized output of the active Comp. A note with probability zero is skipped. Other probabilities are returned without drawing a random value. Results preserve track/clip/note order and the full gate, including pickups. A row identifies a MIDI pitch or a sound slot. Live Take selection, separate Clip Choices and performance-order rendering are outside this query. [Score and runnable examples](../examples/sdk/core-note-window/) · [Illustrated selection](reference/README.md)

## Read a Lite note window

Stable for TypeScript, JavaScript and Python. This query is a separate SDK contract alongside Lite conversion. Editors can read every full note gate overlapping a piano-roll viewport while retaining the original input. [SDK compatibility scope](SCOPE.json)

`readLiteNoteWindow(source, startTick, endTick, maxInputBytes, maxEvents)` / `read_lite_note_window(source, start_tick, end_tick, max_input_bytes, max_events)` (SDK 0.2.0). The input is standalone Lite 1.0.0 UTF-8 bytes. The whole document passes the existing bounded Lite expansion before any result is returned. The event budget counts sections, emitted chord events and notes across the song.

The bounded `lite-note-window` offer declares `org.ostf.sdk.lite-note-window.v1`. Hosts inspect its limits before use. The generic offer checker returns `unknown` for this bounded claim and `unsupported` for a Core request.

Supply ordered, nonnegative safe-integer source ticks at 960 PPQ. A note matches a nonempty window when its start is before the window end and its end is after the window start. Windows at the beginning or end of a note exclude that note when they only touch its gate. Empty windows, silent spans and windows beyond the song return an empty list after full-input validation. Each matching row carries its full absolute start and exclusive end, expanded note and clip IDs, MIDI pitch and optional velocity (absent in JavaScript, `None` in Python). Results retain authored note order. IDs are local to this specific expansion. The operation reads stored gates before performance processing. Range errors use `SDK.INVALID_ARGUMENT`; malformed or oversized documents retain the Lite reader's diagnostics.

[JavaScript example](../examples/sdk/note-window/read.mjs) · [Python example](../examples/sdk/note-window/read.py) · [Illustrated example](../docs/guides/en/score.md#note-window)

**SDK 0.1.0** · [Verification by operation](../docs/SDK_COVERAGE_PLAN.md)

[Alphabetical index of all public names and source declarations](PUBLIC_API_INDEX.md)

### Standalone Core migration and transaction receipts

`inspectNativeCoreCandidate` / `inspect_native_core_candidate` read a standalone 6.0 Score under a byte limit. `migrateDraftCoreToCandidate` / `migrate_draft_core_to_candidate` convert a supported first-draft Score and retain the original bytes. For a transaction with an existing commit request, `makeEfficientCommitResult` / `make_efficient_commit_result` write a bounded receipt. `inspectEfficientCommitResult` / `inspect_efficient_commit_result` verify its correlation, outcome and expected inventory identity. The host supplies the outcome of the actual commit.

### Inspect the active generation snapshot

Pass an OSTFP 2.0.0 handle from `inspectEditionOstfp` / `inspect_edition_ostfp` and independent limits for the nested ZIP to `inspectEditionGenerationContext` / `inspect_edition_generation_context`. The result reports `match`, `absent`, or `invalid`. A match identifies the snapshot ZIP and compares the actual Score, Production, Expression, DSP and owned resource bindings. Unsupported required semantics or a stale snapshot return diagnostics with the member path and JSON Pointer. Reproducibility graph inspection accepts 1.0.0 and 1.1.0.

### Edition companion resources

The package returned by `openProject` or `open_project` can read Distributed Session 0.8 snapshots and events, Generative Music 1.2.0 and Reproducibility 1.1.0. Pass the owning member path, resource kind and local ID to `resolveResource` or `resolve_resource`. Use `readMember` or `read_member` for the exact source document. The general reader checks Manifest ownership and pins. Operations with narrower editing support return `SDK.UNSUPPORTED_FORMAT` for these profiles. [Runnable multi-owner example](../examples/sdk/full_companions.py)

### Open a Score or project

`await openProject(source, limits)` and `open_project(source, limits)` take caller-supplied bytes and OSTFP limits. They return a `CoreInspection` for a standalone Score or an `OstfpInspection` for a package. Both handles retain the complete input in `original`. For a package, read the Score through `score` and resolve resources through the package handle.

On an edition 6.0 package the general reader exposes third-party supplemental and metadata documents in `opaqueDocumentPaths` / `opaque_document_paths`. Read a declared member through the returned handle to obtain its exact bytes. Consult `requiredOpaqueDocumentPaths` / `required_opaque_document_paths` before claiming the requested support level. The specialized migration and editing entry points accept narrower document combinations and may return `SDK.UNSUPPORTED_FORMAT`.

`await packageScore(source, limits, projectId, title)` and `package_score(source, limits, project_id, title)` wrap a standalone Score in a new stored ZIP32 project. Supply a Manifest project ID and a nonempty project title, including when the song title is empty. The resulting `OstfpInspection` exposes the complete archive through `original` and the unchanged input bytes through `score.original`. The three members are `mimetype`, `manifest.json` and `score.ostf`. The writer chooses Manifest 1.4.0 for Core 5.4.0 and Manifest 2.0.0 for Core 6.0.0. It reopens the output under the caller's limits. Additional documents, assets and bindings start empty. Score resource references retain their previous meaning, and unbound resources are reported by the package reader. [Blank Score](../examples/sdk/empty-score.ostf)

The byte limit applies before format selection. An input beginning with the two ZIP signature bytes `PK` goes through the bounded ZIP reader. The remaining inputs go through the Core JSON reader. Core 5.4.0 and 6.0.0, and their Manifest 1.4.0 and 2.0.0 combinations, select the existing edition-specific inspections. Malformed content, an unsupported version, missing data or exhausted limits raise the corresponding SDK diagnostic. The explicitly versioned draft readers remain available for experimental files.

<a id="core-group-first-note"></a>

### Read the first note through the Core imports

Open the example OSTFP and query its Core 6.0 Score. The half-open range includes tick 0 and ends at tick 960, so both examples print MIDI pitch 69. Use the Score bytes retained by the package reader.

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

### Render a serial Portable DSP graph

Import the renderer from `ostf-sdk-development/rendering` or `ostf_sdk.rendering`. The package root also exposes the same renderer.

[Stable offline scope and package replay](../examples/sdk/serial-dsp/stable.md#serial) · Portable DSP 1.0.0. Version 1.1.0 remains scoped.

`renderPortableDspSerial(project, graphId, inputF64le, options)` (async) and `render_portable_dsp_serial(project, graph_id, input_f64le, options)` execute an explicitly chosen graph from the active Portable DSP 1.0.0 or 1.1.0 companion. Each call starts at reset, enabled and unbypassed. Supply interleaved float64 little-endian bytes, the exact `sampleRateHz`, one or two `channels`, and boolean `includeTail`. Supply decoded frames at the graph rate for its main input. The supported node chain includes static gain, integer delay, hard-clip and tanh saturation, biquad, FIR, limiter and compressor.

For gain, delay length and individual biquad coefficient validation, `SdkError.pointer` identifies the saved DSP field using the original graph and node indices. The delay history budget refusal also points to the responsible delay length. An instability that depends on both denominator coefficients identifies the biquad node. Read the containing node's ID in the active Portable DSP document. A pointer to a missing field still identifies its intended position. These refusals keep their existing diagnostic codes and messages.

For sidechain and serial routing validation, a saved input field or connection can be located through the pointer within the selected Portable DSP document. An absent connection points to the containing connection array. Errors in the supplied detector stream use the invocation pointer. An optional detector stream that is omitted supplies silence to its connected detector.

The offline renderer reports a JSON Pointer to the saved graph, input, node or connection when it rejects the corresponding structure. This includes malformed node IDs, duplicate nodes, channel-width mismatches and unsupported fields. A single unknown field is identified by its escaped name. When several fields are unknown, the pointer identifies their containing object.

A detector matrix requires numeric unity coefficients and a numeric input width. The strict parameter check includes malformed boolean values for both cases.

The optional error pointer is relative to the render request. The renderer can identify the graph ID, the invocation sample rate or channel width, and the invocation sidechain input or its port ID. The caller can attach the requested graph ID and package member identity when recording the diagnostic.

`algorithm: "hard-clip"` · `drive` · `ceiling` · `mix`

Drive multiplies the input amplitude (0 to 64). The ceiling bounds the processed signal (greater than 0, up to 16). Mix sets its share of the output (0 for the original, 1 for the fully clipped signal). A dry contribution can take the output past the ceiling. A numerical overflow stops the render at the last complete frame even with mix set to zero.

[PCM](../docs/guides/en/audio.md#hard-clip) · [OSTFP](../examples/sdk/serial-hard-clip.ostfp) · [JavaScript](../examples/sdk/render-hard-clip.mjs) · [Python](../examples/sdk/render-hard-clip.py) · [Portable DSP §8.3](../reference/ostf-5.4.0/docs/PORTABLE_DSP.md#83-saturator)

`algorithm: "tanh"` · `serial-dsp-tanh`

With static tanh saturation the wet signal equals ceiling times tanh of the driven input divided by the ceiling. Drive ranges from 0 to 64, ceiling is positive and at most 16, and mix ranges from 0 to 1. A nonfinite quotient fails at its frame and channel, even for a fully dry mix. The bound on the tanh function is an absolute error of 2⁻⁴⁸. Exact PCM bytes depend on the math runtime.

[PCM](../docs/guides/en/audio.md#soft-saturation) · [OSTFP](../examples/sdk/serial-tanh.ostfp) · [JavaScript](../examples/sdk/render-tanh.mjs) · [Python](../examples/sdk/render-tanh.py)

`kind: "biquad"` · `b0` · `b1` · `b2` · `a1` · `a2`

Use a biquad to filter decoded PCM with a fixed set of normalized coefficients. The five coefficients must be finite and the denominator poles must be inside the unit circle. Each channel starts with zero history and follows the ordered float64 recurrence, flushing subnormal products and intermediate results to positive zero. Invalid coefficients report `SDK.INVALID_STRUCTURE`. A numerical failure reports the first frame, channel and node while returning only the preceding complete frames. `includeTail` processes the declared `tailFrames` with zero input.

[Impulse response](../docs/guides/en/audio.md#biquad) · [OSTFP](../examples/sdk/serial-biquad.ostfp) · [Graph JSON](../examples/sdk/serial-biquad.dsp.json) · [JavaScript](../examples/sdk/render-biquad.mjs) · [Python](../examples/sdk/render-biquad.py)

`kind: "fir"` · `kernel.kind: "inline"` · `kernel.coefficients`

A finite impulse response (FIR) filter applies coefficients in ascending lag order, starting each channel with zero input history. Supply 1 to 262,144 finite coefficients. Inline and coefficient-resource kernels are shared across channels and the histories remain separate. For `kernel.kind: "resource"`, the renderer follows the DSP document's explicit Manifest binding and reads exactly `coefficientCount` little-endian binary64 values. Missing bindings report `SDK.UNRESOLVED_RESOURCE`. An incorrect resource kind, size or non-finite coefficient reports `SDK.INVALID_STRUCTURE`.

The work budget counts one unit per FIR tap per output sample, including the tail, and one unit per sample at every other node. The delay storage budget includes one sample per tap per channel of each FIR, including the current input slot. The renderer accumulates directly with the declared float64 rounding and subnormal rules.

[FIR impulse response](../docs/guides/en/audio.md#inline-fir) · [OSTFP](../examples/sdk/serial-inline-fir.ostfp) · [Graph JSON](../examples/sdk/serial-inline-fir.dsp.json) · [JavaScript](../examples/sdk/render-inline-fir.mjs) · [Python](../examples/sdk/render-inline-fir.py)

[Resource binding diagram](../docs/guides/en/audio.md#resource-fir) · [OSTFP with binary64 coefficients](../examples/sdk/serial-resource-fir.ostfp) · [Resource graph JSON](../examples/sdk/serial-resource-fir.dsp.json)

`kernel.kind: "audioAsset"` · `assetId` · `startFrame` · `frameCount` · `channelMapping`

The serial renderer can use unsigned PCM8, signed PCM16, packed PCM24, PCM32 or IEEE Float32 WAV windows from local OSTFP bindings for audioSource assets in the pinned Production Session. The actual sample rate, channel count and frame range must match the declared source. mono-shared applies one mono window to all channels. parallel selects a separate kernel for each corresponding channel. PCM8 is decoded as `(value - 128) / 128`. The signed integer amplitude divisor is `2 ** (bits - 1)`. IEEE Float32 values are promoted directly, including finite amplitudes above one. NaN or Infinity within the selected window reports `SDK.INVALID_STRUCTURE`. Extensible WAV must declare a valid width equal to its stored width. Unsupported encodings report `SDK.UNSUPPORTED_FORMAT`.

[WAV window diagram](../docs/guides/en/audio.md#wav-fir) · [OSTFP with WAV sources](../examples/sdk/serial-wav-fir.ostfp) · [Graph JSON](../examples/sdk/serial-wav-fir.dsp.json) · [JavaScript](../examples/sdk/render-wav-fir.mjs) · [Python](../examples/sdk/render-wav-fir.py)

[PCM24 example and comparison](../docs/guides/en/audio.md#wav24-fir) · [OSTFP with PCM24 sources](../examples/sdk/serial-wav24-fir.ostfp)

[PCM32 integer example](../docs/guides/en/audio.md#wav32-fir) · [OSTFP with PCM32 sources](../examples/sdk/serial-wav32-fir.ostfp)

[IEEE Float32 example](../docs/guides/en/audio.md#float32-fir) · [OSTFP with Float32 sources](../examples/sdk/serial-wav-float-fir.ostfp)

[PCM8 example](../docs/guides/en/audio.md#pcm8-fir) · [OSTFP with PCM8 source](../examples/sdk/serial-wav8-fir.ostfp)

`maxFrames` bounds the raw result including the selected tail. `maxNodeSamples` bounds frames × channels × the sum of per-node work units. `maxDelaySamples` bounds combined delay rings and FIR history. Input, output and that combined history storage are each limited to 8,388,608 scalar samples. An unsupported graph or exceeded budget fails before rendering. The result includes input and archive identities, DSP digest, raw frame counts, compensation and the immutable float64le `output`. Place raw frame n at presentation frame n−compensationFrames. Numerical failure returns `status: "partial"`, the failing frame/channel and node (null for input), and only the completed frames. This operation renders the selected graph independently of Production mixing or device automation. [Bound project](../examples/sdk/serial-delay.ostfp) and [readable graph](../examples/sdk/serial-delay.dsp.json)

The serial sample-peak limiter applies one gain to both channels. The maximum absolute sample sets the attenuation, and release approaches unity over time. For immediate response, set lookaheadFrames to 0 and supply ceilingDb and releaseFrames. The ceiling concerns sample values. [Apply one limiter gain to both stereo channels](../docs/guides/en/audio.md#sample-peak-limiter)

With positive lookahead L the limiter emits the sample from n−L and detects the maximum over n−L through n across channels. The combined maxDelaySamples budget charges L × channels + 2 × (L + 1) per positive-lookahead limiter. Zero lookahead requires zero history. Set tailFrames and compensationFrames in the graph explicitly. includeTail processes the declared tail with zero input.

The serial compressor uses the largest absolute sample across detector channels. When a compressor has no detector edge it uses its own input. It smooths amplitude with attackFrames and releaseFrames, then applies one gain from thresholdDb, ratio, kneeDb and makeupDb. Times use graph-rate frames and gains use dB. [Control stereo dynamics with a linked compressor](../docs/guides/en/audio.md#linked-compressor)

Connect the graph's declared sidechain input to the compressor detector port. Use an explicit unity duplication matrix if the saved mono sidechain feeds a stereo compressor. Supply its exact port ID and interleaved Float64 little-endian bytes using the option keys shown below in either SDK. Use the declared detector width, which can be mono or equal to the program width, and the same frame count and sample rate as the main input. The host resolves any Production routing before calling the renderer.

```javascript
const result = await renderPortableDspSerial(project, "key-comp", mainF64le, {
  sampleRateHz: 48000, channels: 1, includeTail: false,
  maxFrames: 110, maxNodeSamples: 220, maxDelaySamples: 0,
  sidechain: { portId: "detector", inputF64le: detectorF64le },
});
```

A missing optional sidechain supplies zero. A missing required one yields `SDK.UNRESOLVED_RESOURCE`. The wrong port ID or frame byte count yields `SDK.INVALID_ARGUMENT`. Both streams use zero during the tail. The renderer charges one extra unit per channel and output frame for each compressor connected to the sidechain against `maxNodeSamples`. A nonfinite detector sample reports the compressor node, frame and channel, and returns only earlier complete output frames. A supplied detector is identified by port, SHA-256 and byte length in `sidechainIdentity`.

[JavaScript reference](../tools/check_production_wave_binding.mjs) · [Python reference](../tools/check_production_wave_binding.py)

[C++ compressor for standalone Float32 audio buffers](portable-dsp/README.md#stereo-compression) · [C ABI for stereo compression](portable-dsp/README.md#c-abi-compressor) · [Compress a PCM16 WAV](portable-dsp/README.md#compress-pcm16-wav)

### Record a packaged equality observation

`recordPackagedEqualityObservation(project, claimId, actor, maxTotalResourceBytes)` (async) and `record_packaged_equality_observation(project, claim_id, actor, max_total_resource_bytes)` measure an active Reproducibility 1.0.0 claim in a fixed OSTFP. Supply fresh `observationId` and `environmentId`, the actual `observer`, `operatingSystem` and `architecture` in `actor`. The SDK records the current UTC time, its own name and version, the boolean measurement, and the IDs of the inspected resources. The byte budget covers the complete distinct local operands and required resources before selector application.

The operation accepts unconditional stored-byte preservation and JSON semantic equality. It uses the native selectors supported by the equality verifier. Missing evidence or unsupported conditions, dependencies and process-bound claims preclude a measured result. The return value contains the input archive identity, report path and digest, plus detached native `environment` and `observation` records for a host to retain. A byte difference is a measured `unmet` result. [Node example](../examples/sdk/observe_equality.mjs) and [Python example](../examples/sdk/observe_equality.py)

### Sample an Expression source lane

`sampleExpressionSourceLane(project, laneId, atTick, maxPoints)` (async) and `sample_expression_source_lane(project, lane_id, at_tick, max_points)` read the active Expression companion of an inspected OSTFP. The result identifies the archive, Expression member and SHA-256, lane, dimension namespace and version, unit, authored target and Source Tick. Its `value` is a binary64 curve sample inside the lane range, or null outside it (Python `None`). The target selector still belongs to the author. Sampling precedes checking whether a particular Note belongs to that selector.

The reader checks the entire selected curve, including points after the requested tick. The point count must fit the caller's budget (`SDK.RESOURCE_LIMIT`). An absent lane gives `SDK.UNRESOLVED_RESOURCE`. Inconsistent basic scales and malformed curves give `SDK.INVALID_STRUCTURE`. Performance clocks, custom or externally calibrated vocabularies, aliased vocabulary identities and nonempty Expression extensions require additional support. [Shared test vectors](fixtures/expression-source-lanes.json)

### Interpret a Source Tick note velocity

`interpretExpressionVelocity(project, interpretationId, reportId, maxPoints, permits)` (async) and `interpret_expression_velocity(project, interpretation_id, report_id, max_points, permits)` evaluate one mapping of a bound Musical Expression interpretation. It must target a Core note by Clip and Note ID at its effective onset. Supply a fresh report ID. Select up to 16 inline basic-vocabulary lanes of one dimension, scoped to the song or named Core tracks. The point budget applies to all selected lanes together. All three conflict policies, required-lane precedence, step and linear knots, reject and clamp, and even rounding apply. Extra destinations, clocks and vocabulary meanings require a separate implementation.

The synchronous host callback receives `archiveSha256`, `trackId`, `clipId`, `noteId`, `atTick` and proposed `velocity`. Return true only after checking the protection and hard Core, Production and Generation constraints that apply to this value in the pinned project and session. Denial yields `protected-or-strict-constraint`. Conflicts have no numeric value. The return object identifies the archive and Expression member and contains a detached `report` with basis `implementation-report`. Saving a report or adopting a note edit is a separate host operation. [Cross-binding cases](fixtures/expression-velocity.json)

### Inspect an active Generation input

`inspectCandidateGenerationInput(source, limits, contextId, expectedArchive?)` and `inspect_candidate_generation_input(source, limits, context_id, expected_archive=None)` open a candidate OSTFP, verify its active Generation Package Evidence 0.1.0 and check the known package resource dependencies. They return the project, the context's exact bytes, ID and path, both complete byte identities, and scope `candidate-generation-input`. A missing active context, unbound resource or unresolved external asset gives `SDK.UNRESOLVED_RESOURCE`. Supply the returned archive identity on a later inspection to detect a changed input (`SDK.STALE_ARTIFACT`). The inspection runs locally.

### Read a retained DSP alternative

For a fixed 5.4 package with Production, `inspectOstfp` / `inspect_ostfp` also exposes the saved `relationship` and `basis` on each inspected Portable DSP render alternative. For example, `approximation` with `author-declaration` describes the author's association between the graph and retained audio. The same row's `savedRegionIds` / `saved_region_ids` comes from the saved playback selection. An unknown relationship or basis yields `SDK.INVALID_MANIFEST`.

### Read a declared OSTFP document

`readOstfpDocumentBytes(source, limits, path)` and `read_ostfp_document_bytes(source, limits, path)` return the immutable archive (`original`), the exact selected document bytes (`member`), its Manifest `declaration`, the package and Score versions, and scope `declared-document-bytes`. The path must match a Score or document declaration exactly. The ZIP reader enforces its normal limits, header consistency and CRC checks. The extractor checks the selected declaration's SHA-256. This operation supports Manifest/Score pairs 1.4.0/5.4.0, 2.0.0-draft.1/6.0.0-draft.1 and candidate 2.0.0/6.0.0.

An undeclared path gives `SDK.UNRESOLVED_RESOURCE`. A missing member, digest mismatch or conflicting owner for the selected path gives `SDK.INVALID_MANIFEST`. The result can contain uninterpreted extensions. Use the corresponding semantic inspection before editing or rebinding a document.

This reference covers byte ownership and the bounded Core and OSTFP inspection APIs. It does not declare an OSTF 6.0 serialization or completion of the 17 conceptual SDK Contract operations. Public names and signatures may change before SDK 1.0.

## Describe this implementation

`describeCapabilities(): Uint8Array` and Python `describe_capabilities() -> bytes` return UTF-8 bytes of an Implementation Profile 1.0.0 for the running binding. Each call yields the same content for the same declaration. A caller can keep the bytes and their digest when binding a conversion request. The two bindings have distinct implementation IDs and use the SDK semantic version.

The offer `standalone-lite` declares bounded `convert` for Lite 1.0.0 and Core 5.4.0. Its feature IDs are `lite.expand` and `lite.collapse`. The limitations describe the supported standalone inputs and caller-supplied budgets. The claim's basis is `self-declared`. Hosts can read `moduleVersion`, `featureIds` and `limitations` on the claim returned by the profile inspector. [Examples in both languages](DEVELOPER_GUIDE.ja.md#sdkの対応機能を取得する)

The following offers each carry one self-declared bounded claim. The feature IDs use the prefix `org.ostf.sdk.`. Inspect the claim's limitations before invoking the corresponding SDK operation.

| Offer | Feature after prefix | Family and versions | Action and observable output |
|---|---|---|---|
| `lite-note-window` | `lite-note-window.v1` | OSTF-Lite 1.0.0 | Read overlapping melody notes in source ticks. |
| `expression-source` | `source-lane.v1` | Musical Expression 1.0.0, 1.1.0 | Read a source-clock lane value at one Tick. |
| `expression-velocity` | `velocity-proposal.v1` | Musical Expression 1.0.0, 1.1.0 | Render a detached velocity proposal or a conflict report. |
| `serial-dsp` | `serial-gain-delay.v1` | Portable DSP 1.0.0, 1.1.0 | Render samples for a static chain of gain and integer delay. |
| `serial-dsp-hard-clip` | `serial-hard-clip.v1` | Portable DSP 1.0.0, 1.1.0 | Render a static hard clip, alone or in series with gain and delay. |
| `serial-dsp-tanh` | `serial-tanh.v1` | Portable DSP 1.0.0, 1.1.0 | Render a static tanh saturator and mix its wet output with the original signal. |
| `serial-dsp-biquad` | `serial-biquad.v1` | Portable DSP 1.0.0, 1.1.0 | Render a static second-order filter with normalized coefficients and separate channel history. |
| `serial-dsp-inline-fir` | `serial-inline-fir.v1` | Portable DSP 1.0.0, 1.1.0 | Render direct FIR convolution with a shared inline kernel and separate channel history. |
| `serial-dsp-resource-fir` | `serial-resource-fir.v1` | Portable DSP 1.0.0, 1.1.0 | Render FIR from finite, Manifest-bound little-endian binary64 coefficients. |
| `serial-dsp-pcm16-fir` | `serial-pcm16-fir.v1` | Portable DSP 1.0.0, 1.1.0 | Render FIR from a bound PCM16 WAV window with mono-shared or parallel channels. |
| `serial-dsp-pcm24-fir` | `serial-pcm24-fir.v1` | Portable DSP 1.0.0, 1.1.0 | Render FIR from a bound packed PCM24 WAV, including full-width extensible PCM. |
| `serial-dsp-pcm32-fir` | `serial-pcm32-fir.v1` | Portable DSP 1.0.0, 1.1.0 | Render FIR from a bound signed integer PCM32 WAV, including full-width extensible PCM. |
| `serial-dsp-float32-fir` | `serial-float32-fir.v1` | Portable DSP 1.0.0, 1.1.0 | Read finite IEEE Float32 FIR coefficients from a bound WAV window, including the extensible float subtype. |
| `serial-dsp-zero-lookahead-limiter` | `serial-zero-lookahead-limiter.v1` | Portable DSP 1.0.0, 1.1.0 | Render stereo sample-peak limiting with zero lookahead. |
| `serial-dsp-lookahead-limiter` | `serial-lookahead-limiter.v1` | Portable DSP 1.0.0, 1.1.0 | Render linked sample-peak limiting with bounded positive lookahead. |
| `serial-dsp-internal-detector-compressor` | `serial-internal-detector-compressor.v1` | Portable DSP 1.0.0, 1.1.0 | Render a static linked compressor with its input as detector. |
| `serial-dsp-pcm8-fir` | `serial-pcm8-fir.v1` | Portable DSP 1.0.0, 1.1.0 | Read unsigned PCM8 FIR coefficients from a bound WAV window. |
| `observed-equality` | `equality-observation.v1` | Reproducibility 1.0.0 | Write an independent observation of stored bytes or JSON value equality on a fixed OSTFP. |

## Selecting a declared offer

`selectOffer(source, maxByteLength, request)` and `select_offer(source, max_byte_length, request)` read one immutable profile and check its offers in document order. The result includes the captured `original`, the `selectedOfferId` (or `null` / `None`), and the `assessments` for offers examined. Selection stops at the first `declared-match`. Each assessment contains the offer ID, status and location-bearing findings.

Dependency findings include targetId for the dependency identifier and profilePointer for its availability field in the original profile JSON. The existing path remains stable if the dependency array is reordered. For example, a dependency at array index 1 is reported at /dependencies/1/availability.

Each requirement supplies `module`, `family`, `version` and `action`. Optional `moduleVersion` defaults to the inherited module contract `1.0.0`. Optional `featureIds` is an array of distinct nonempty identifiers. These fields also apply to `checkImplementationOffer` and `check_implementation_offer` for a single named offer. A complete fixed Lite conversion claim covers both standard directions. A bounded claim keeps the scope unresolved. A declared private feature with no interpreter yields `feature-semantics-unchecked`. Hosts can inspect these findings and apply their own domain knowledge before execution. [Four-offer example](../examples/sdk/implementation-offers.json)

## Candidate MIDI Take Group validation

`validateCandidateCoreTakeGroups(source, maxByteLength, maxChecks)` (TypeScript) and `validate_candidate_core_take_groups(source, max_byte_length, max_checks)` (Python) inspect a candidate Core 6.0.0 Score. The result contains the captured Core bytes, scope `core-take-group-identities` and the same Take Group and Clip Choice diagnostics as the fixed 5.4 validator. Each finding carries a code and JSON Pointer. Check-limit exhaustion raises `SDK.RESOURCE_LIMIT`; inputs declaring a different version raise `SDK.UNSUPPORTED_FORMAT`.

For example, an `activeCompId` that names no Comp in its group produces `unresolved-active-comp` at that field. The candidate Validator CLI runs the check on standalone Scores and on the Score identified by an OSTFP Manifest. Its JSON includes the Score's member path for packaged input and `null` for standalone input. [Candidate Score example](../examples/sdk/midi-take-selection.candidate.ostf)

If the OSTFP 2.0 Validator can identify and read the pinned Score member but rejects its contents, it reports that member's Manifest path as `errorMemberPath`. For a missing Voice reference the report also includes the field's JSON Pointer in `errorPointer`. The Python API exposes the locations as `error_member_path` for the member path and `error_pointer` for the JSON Pointer.

The fixed 5.4.0 migration inventory applies these checks to a Score with `takeGroups` or `clipChoices`. Inspect `blockers` on `inspectCoreMigrationSource` / `inspect_core_migration_source`. For an OSTFP 1.4.0 input, `planNativeOstfpMigration` / `plan_native_ostfp_migration` carries both the Score member path and the field pointer. An unresolved saved Comp prevents the draft write. A resolved silent Comp keeps its ID through migration.

## Candidate OSTFP history snapshot

`restoreCandidateHistorySnapshot(source, limits, historyId, historyLimits)` / `restore_candidate_history_snapshot(source, limits, history_id, history_limits)` validates the outer candidate archive and reopens the chosen candidate ZIP under independent history limits. It returns the original outer bytes, the selected history ID, the exact stored ZIP, and its byte identity.

`appendCandidateHistorySnapshot(source, limits, historyId, path)` / `append_candidate_history_snapshot(source, limits, history_id, path)` builds a validated candidate OSTFP with the input archive stored at the new history ID and member path. It returns the original archive, the output archive and its identity, and the history ID. For a package with embedded evidence, use `appendCandidateHistorySnapshotAndReissueEvidence(source, limits, historyId, path, newIds, maxDocumentBytes)` / `append_candidate_history_snapshot_and_reissue_evidence(source, limits, history_id, path, new_ids, max_document_bytes)`. Supply one new ID for every active evidence role. The result includes the replaced evidence bytes and the validated output. Restoring the checkpoint returns the input archive, including its original evidence.

## Candidate OSTFP Manifest title and evidence

`replaceCandidatePackageTitleAndReissueEvidence(source, limits, title, newIds, maxDocumentBytes)` / `replace_candidate_package_title_and_reissue_evidence(source, limits, title, new_ids, max_document_bytes)` changes the Manifest title of a candidate OSTFP. Supply one new, unique ID for each embedded evidence role. The document byte limit applies to each reissued evidence member.

The result contains the original and validated output archives. Each `reissued` entry includes the role, member path, old and new IDs, new byte identity, and original evidence bytes. The Score and other members retain their exact bytes. An unchanged title or an incomplete ID map is rejected. Save the returned `output` bytes to persist the edit.

## Byte and identity APIs

| TypeScript | Python | Meaning |
|---|---|---|
| `SDK_VERSION` | `SDK_VERSION` | `0.1.0`. Python exposes the distribution version as `__version__ = "0.1.0"`. |
| `ByteSequence.capture(source, maxByteLength)` | `ByteSequence.capture(source, max_byte_length)` | Retain immutable original content after applying an explicit byte limit. |
| `sequence.byteLength` | `sequence.byte_length` | Complete byte count, independent of text length or audio frame count. |
| `sequence.copyBytes()` | `sequence.copy_bytes()` | TypeScript returns a fresh mutable byte array; Python returns immutable `bytes`. Neither grants mutable access to stored content. |
| `sequence.copyRange(offset, length, maxResultBytes)` | `sequence.copy_range(offset, length, max_result_bytes)` | Local bounded byte copy, interval `[offset, offset + length)`. |
| `await sequence.identify()` | `sequence.identify()` | SHA-256 and exact complete byte count of the retained snapshot. |
| `await identifyBytes(source, maxByteLength)` | `identify_bytes(source, max_byte_length)` | Capture the input, then identify it. |

TypeScript input is a local-realm `Uint8Array` view backed by ordinary `ArrayBuffer`, including the view's byte offset and length. A Node Buffer satisfies those conditions when backed by ordinary local storage. Shared or foreign-realm storage is deliberately outside this initial scope. The original content is captured synchronously before the returned digest is awaited.

Python accepts exactly `bytes` and `bytearray`; it does not implicitly encode text or accept arbitrary buffer exporters. `bytes` content may be reused internally because it is immutable. A bytearray is converted to immutable bytes. The caller prevents concurrent modification during capture; this API does not provide a shared-memory synchronization primitive.

Counts must be integers in `0..9007199254740991`. Python booleans are rejected as counts, matching JavaScript's requirement for actual numeric safe integers. The requested capture limit is checked before copying. A range outside the complete source is rejected; Python/JavaScript slicing behavior must not silently clamp it. A zero-length range exactly at the end is allowed. The range-output limit constrains the returned copy, not the already retained full snapshot.

These routines allocate full byte copies, and operating-system allocation failures remain possible. They are not streaming readers, package resolvers or unlimited-resource guarantees. JavaScript Web Crypto and Python hashlib implement hashing; cryptographic primitives are not reimplemented here.

## Identity value

The TypeScript result is a frozen object:

```json
{
  "sha256": "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad",
  "byteLength": 3
}
```

This example identifies the exact bytes `61 62 63` in hexadecimal. It is not an OSTF project.

Python returns a frozen `ArtifactIdentity(sha256, byte_length)` data object. `identity.as_dict()` returns a new plain dictionary using `byteLength` for interchange with the TypeScript result. No media type, locator, ownership, authority, format validity or audio editability is inferred from a digest.

JSON whitespace, order and escape spelling remain part of the original bytes. Equal parsed JSON values can have different identities. A future higher-level API must retain original byte identity separately from semantic equality and from any explicitly specified canonical representation.

## Core and OSTFP inspection

| TypeScript | Python | Scope |
|---|---|---|
| `replaceOstfpScoreTitle(source, expected, title, limits)` | `replace_ostfp_score_title(source, expected, title, limits)` | Replaces the Score title and Manifest Score digest, preserving declared local asset bytes and binding descriptors. Supports packages without external assets or opaque Manifest metadata, and with supported Production 0.7, Expression 1.0 and Portable DSP 1.0 companions. Updates their Score pins, declared Expression and DSP Production pins, and Manifest document digests. Production Audio Model data, host extensions, Expression reports, DSP render alternatives and opaque extensions require review. Returns stored ZIP32 or the original bytes for an unchanged title. TypeScript is asynchronous. |
| `replaceOstfpScoreSubtitle(source, expected, subtitle, limits)` | `replace_ostfp_score_subtitle(source, expected, subtitle, limits)` | Replaces an existing Score subtitle in OSTFP under the same companion and output limits as the title writer. Requires the original package identity and preserves local assets and bindings. TypeScript is asynchronous. |
| `previewOstfpScoreSubtitleEdit(source, subtitle, limits)` | `preview_ostfp_score_subtitle_edit(source, subtitle, limits)` | Returns the Score subtitle preview with the same affected digest pointers, review paths and stored ZIP32 output assessment as the package title preview. Requires an existing subtitle. TypeScript is asynchronous. |
| `replaceMinimalOstfpScoreTitle(source, expected, title, limits)` | `replace_minimal_ostfp_score_title(source, expected, title, limits)` | Produces stored ZIP32 for a changed title in a three-member OSTFP with no documents, assets, bindings or opaque Manifest data. The package identity must match. Replaces the Score title token and Manifest Score digest. An unchanged title returns the original bytes. TypeScript is asynchronous. |
| `previewOstfpScoreTitleEdit(source, title, limits)` | `preview_ostfp_score_title_edit(source, title, limits)` | Returns package identity, Score preview, affected digest pointers and paths requiring review. No-op previews have empty impact and review lists. Each impact includes the resulting target digest (resultingSha256 / resulting_sha256) when review is unnecessary. Otherwise the property is absent in TypeScript and None in Python. For an edit with no review paths, the preview reports the stored ZIP32 byte length and whether it exceeds ZIP32 or configured output limits (storedZip32ByteLength / storedZip32ExceedsLimits, stored_zip32_byte_length / stored_zip32_exceeds_limits). ZIP allocation and CRC computation occur only when writing. TypeScript is asynchronous. |
| `previewCoreTitleEdit(source, title, limit)` | `preview_core_title_edit(source, title, limit)` | Returns original and result byte identities, previous and proposed title, and changed JSON Pointers. No-op previews return equal identities and an empty pointer list. TypeScript is asynchronous. |
| `replaceCoreTitle(source, expected, title, limit)` | `replace_core_title(source, expected, title, limit)` | Returns new standalone Core 5.4.0 bytes, replacing only the `/song/title` value token. `expected` is the original SHA-256 and byte length. Mismatches raise `SDK.STALE_ARTIFACT`. The TypeScript call is asynchronous. |
| `replaceCoreSubtitle(source, expected, subtitle, maxByteLength)` | `replace_core_subtitle(source, expected, subtitle, max_byte_length)` | Replaces the existing string at /song/subtitle in standalone Core 5.4.0. Requires the original identity. A missing subtitle is unsupported. TypeScript is asynchronous. |
| `addCoreSubtitle(source, expected, subtitle, maxByteLength)` | `add_core_subtitle(source, expected, subtitle, max_byte_length)` | Inserts an absent subtitle after the title token. Requires the original identity. An existing subtitle causes an error. |
| `removeCoreSubtitle(source, expected, maxByteLength)` | `remove_core_subtitle(source, expected, max_byte_length)` | Removes an existing string subtitle and one adjacent comma. Requires the original identity. An absent subtitle is unsupported. |
| `previewCoreSubtitleAddition(source, subtitle, maxByteLength)` | `preview_core_subtitle_addition(source, subtitle, max_byte_length)` | Previews adding a missing subtitle. Reports null / None for the previous value. |
| `previewCoreSubtitleRemoval(source, maxByteLength)` | `preview_core_subtitle_removal(source, max_byte_length)` | Previews removing an existing subtitle. Reports null / None for the resulting value. |
| `addOstfpScoreSubtitle(source, expected, subtitle, limits)` | `add_ostfp_score_subtitle(source, expected, subtitle, limits)` | Adds a missing Score subtitle and updates supported OSTFP digest bindings. |
| `removeOstfpScoreSubtitle(source, expected, limits)` | `remove_ostfp_score_subtitle(source, expected, limits)` | Removes an existing Score subtitle and updates supported OSTFP digest bindings. |
| `previewOstfpScoreSubtitleAddition(source, subtitle, limits)` | `preview_ostfp_score_subtitle_addition(source, subtitle, limits)` | Reports the package impact of inserting a missing Score subtitle, including affected digests, review paths and ZIP32 output size and limits where available. |
| `previewOstfpScoreSubtitleRemoval(source, limits)` | `preview_ostfp_score_subtitle_removal(source, limits)` | Reports the same package impact for deleting an existing Score subtitle. The resulting subtitle is null / None. |
| `previewCoreSubtitleEdit(source, subtitle, maxByteLength)` | `preview_core_subtitle_edit(source, subtitle, max_byte_length)` | Returns previous and proposed values, original and resulting identities, and the changed pointer when the value differs. Shares replacement rules with the writer. TypeScript is asynchronous. |
| `inspectCore(source, maxByteLength)` | `inspect_core(source, max_byte_length)` | Standalone OSTF Core 5.4.0. Returns `format`, `version`, `title`, `ppq` and `original`. |
| `inspectOstfpPrefix(source, maxByteLength)` | `inspect_ostfp_prefix(source, max_byte_length)` | Recognizes the first two ZIP local records by name and checks the stored mimetype. Returns `scope: "local-header-prefix"` and `original`. |

Both APIs return immutable inspection records. `original` is a `ByteSequence` over the complete supplied input. The Core inspection checks strict UTF-8, JSON syntax, decoded duplicate keys, the closed root, title type, PPQ and required array types. Other fields, including extension content, remain in the original bytes. No parsed object is exposed. The inspection limits JSON nesting to 64 containers and number tokens to 128 characters. It rejects overflow, nonzero underflow, magnitude above the safe-integer limit and rounding to an integer. Schema details, music semantics and resource references require further checks.

The ZIP prefix inspection starts at offset zero and supports a stored mimetype whose lengths are in its local header. Manifest payload, central directory, CRC, member paths, expansion bounds and resource bindings are outside this entry point's scope. This result carries no Manifest version or completeness claim.

| Code | Meaning |
|---|---|
| `SDK.INVALID_JSON` | Invalid UTF-8, JSON syntax or leading BOM. |
| `SDK.DUPLICATE_KEY` | A JSON object repeats a decoded member name. |
| `SDK.NUMBER_RANGE` | Numeric range or integer precision check failed. |
| `SDK.INVALID_STRUCTURE` | Checked Core field is missing, undeclared at the root, or incorrectly typed or ranged. |
| `SDK.UNSUPPORTED_FORMAT` | Different Core family/version or unsupported mimetype flags. |
| `SDK.INVALID_PACKAGE_HEADER` | The checked OSTFP prefix is malformed or truncated. |

[Developer manual](DEVELOPER_GUIDE.ja.md)

## Manifest and member inspection, scoped validation and projection

| TypeScript | Python | Result |
|---|---|---|
| `await inspectOstfp(source, limits)` | `inspect_ostfp(source, limits)` | Scope `manifest-member-bindings` for Manifest 1.4.0 with active Core 5.4.0. |
| `inspection.inspectPreparedSessionRoute()` | `inspection.inspect_prepared_session_route()` | Returns the verified prepared snapshot’s plan ID, Visit ID, zero-based anchor index, and finite Score route. Returns null or None when the package has no supported prepared snapshot. |
| `inspection.readMember(path)` | `inspection.read_member(path)` | Immutable exact bytes of a verified file member, including `mimetype` or `manifest.json`. |
| `inspection.resolveResource(documentPath, resourceKind, resourceId)` | `inspection.resolve_resource(document_path, resource_kind, resource_id)` | Exact local asset bytes for an explicit binding. A missing member or binding raises `SDK.UNRESOLVED_RESOURCE`. |

For example, resolve the coefficient declared by `dsp.json` with the tuple `("dsp.json", "dspResource", "coefficients")`. All three values select the Manifest binding. Reading the asset member directly uses its ZIP path and may still succeed when the tuple has no binding. If the binding points to a member whose SHA-256 differs from the coefficient declaration, candidate package inspection rejects it with `SDK.INVALID_MANIFEST`.
| `validateCandidateAudioTakeGroups(source, limits, maxChecks?)` | `validate_candidate_audio_take_groups(source, limits, max_checks=100000)` | Runs the Audio Take Group selection and crop audit on candidate OSTFP 2.0.0 with Core 6.0.0. Uses the same diagnostic shape and bounds as the fixed reader. |
| `validateOstfpAudioTakeGroups(source, limits, maxChecks?)` | `validate_ostfp_audio_take_groups(source, limits, max_checks=100000)` | Scope `ostfp-audio-take-group-selection`. Reports Production document path, JSON Pointer, diagnostic code and subject ID, with a separate Production presence flag. The optional work limit defaults to 100,000. The Validator also reports the first transition, output-overlap or fade failure per Audio Comp, or a prerequisite diagnostic if invalid map metadata prevents checking. The first fade or frame metadata issue per managed Region points to its affected field, or to the declared asset frameCount. Shared asset-field diagnostics are deduplicated. Bounded crop discrepancies point to the output Region or its gainDb field and carry cropCheck (Python: crop_check). A phase difference may reflect fractional-frame rounding. Saved overrides report duplicate pairs, unresolved finite Visits or Comps, invalid source selectors, and nonintersecting ranges. Saved live policy, history, Section anchor, parent Take, Take interval, Comp map and materialized output diagnostics use the same work limit. Structural package errors and work-limit failures remain SDK errors. |
| `validateCoreTakeGroups(source, byteLimit, maxChecks)` | `validate_core_take_groups(source, byte_limit, max_checks)` | Scope `core-take-group-identities`. Returns Core inspection and diagnostic codes with JSON Pointers for group IDs, owner Track references, local Comp IDs, saved active selection, live policies, selection history, Section anchors, parent Takes, Take interval ownership, and Comp map partition, source selection, and materialized output presence, ownership and saved flags, Note links, eligible output gates intersecting explicit silence, saved finite Visit overrides, and Clip Choice selection and ownership conflicts. Cross-group Clip membership is reported as an unresolved interpretation, and stale or unverified references are preserved. Scope and duplicate dependency references are checked for all Clip Choice statuses. Current object dependencies are resolved by saved type and ID for all Core 5.4 ref types, including resources, sound slots, drum kits, credits, contributors, Phrase Library, generation, provenance and ensemble interactions. Structural and resource-limit failures raise SDK errors. |
| `validateCoreSongReferences(source, limit)` | `validate_core_song_references(source, limit)` | Scope `core-song-references`. Checks primary/ordered melody Track IDs, primary lyric document, target ID uniqueness and primary membership. |
| `validateCoreVocalReferences(source, limit)` | `validate_core_vocal_references(source, limit)` | Scope `core-vocal-references`. Checks local Lyrics documents and Voices, Voice ownership and VocalPerformance references independently of Special Tracks in Core 5.4.0, 6.0.0-draft.1 and candidate 6.0.0. Returns document and voice IDs in declaration order and retains the exact source bytes. The candidate Core and OSTFP readers also reject unresolved vocal references when no Special Tracks profile is present. |
| `validateCoreSpecialTrackReferences(source, limit)` | `validate_core_special_track_references(source, limit)` | Scope `core-special-track-references`. Checks local Lyrics, Vocal and Chorus references, Voice ownership and VocalPerformance targets in 5.4 Core. Checks Special Tracks IDs against indexed Core declarations, including Notes and Visits. Retains exact Core bytes. |

The staged OSTFP Validator and standalone Core CLI report Special Tracks failures at `special-tracks` after Take Group checks. For baseline 5.4.0, dangling Core vocal references in Scores without Special Tracks are reported at `core-vocal-references`. Successful validation continues to Interchange. A failing OSTFP report retains the exact input archive and the inspected project.

ID collision messages identify the Core declaration by JSON Pointer. Checked declarations include Phrase Templates and Instances, Presentation roles, and Clip Choice groups and candidates. Template-local notes and references do not introduce Core-wide declarations.
| `projectOstfpToScore(inspection)` | `project_ostfp_to_score(inspection)` | An explicit Score-only projection with exact output Score, separate original package, omitted file-member paths and unresolved external asset IDs. |

Required `OstfpLimits` fields are `maxArchiveBytes`, `maxMembers`, `maxExpandedBytes` (Python uses snake_case). The member count includes directories, mimetype and Manifest. The expanded limit sums the declared sizes of all members and each inflated member must produce exactly its declared length. These budgets apply after the caller has supplied the byte buffer. TypeScript needs Web Crypto and a host raw Deflate decoder for compressed members.

The result lists unbound resource declarations as unboundResources (Python: unbound_resources). Each immutable entry names the document path, resource kind and resource ID. These entries have no explicit in-package binding. Their locators are never fetched, and their absence alone does not establish whether any operation requires them. The reader also checks resource declaration IDs for uniqueness within each document, URI presence, family-specific kind or purpose, required byte metadata and the Reproducibility resource dependency graph for missing targets, duplicates and cycles.

The result also reports resourceUses (Python: resource_uses) for selected Expression and Portable DSP reference sites. Entries expose the source document and JSON Pointer, target document (or null), resource kind/ID and a status: bound, unbound, undeclared, wrong-kind, missing-production or missing-production-pin. These are per-reference observations. An input with an explicitly contradictory Production pin still fails inspection. Bound means the target has an explicit verified Manifest binding. DSP references additionally include dspGraphId and metadataIssues (Python: dsp_graph_id and metadata_issues). Filter by an explicitly chosen ID in dspGraphIds / dsp_graph_ids to inspect that graph's direct resource needs, including graphs with no resource references. Expression refs and render-alternative refs carry a null graph ID. The metadata issue codes are coefficient-byte-length, sample-rate, audio-channels and source-frame-range and sample-loop-range. These compare the declarations at supported use sites against matching target declarations even when bytes are unbound. They do not certify coefficient contents, decoded media, graph selection, transitive closure or processing readiness. Every authored graph is scanned, including inactive graphs.

The result includes portableDeviceDependencies (Python: portable_device_dependencies) for Production devices explicitly selecting portable. Each item has the device ID, graph ID, authored enabled/bypass flags, status, graph resource uses and output-predecessor node IDs. Mapped means the graph, role, Production pin and bounded endpoint trace agree. Disabled devices report no processing dependencies. Bypassed enabled devices keep all recorded graph resource uses. Missing graph, role mismatch, missing Production pin, invalid connections and instantaneous cycles are reported separately. The inspection checks input and node signal types and widths, named and required ports, endpoint uniqueness, a single audio output, and acyclicity after cutting incoming edges to explicit valid delay nodes. This check includes nodes disconnected from the output. The predecessor list never trims a selected graph's resource uses. No execution schedule or temporal automation is produced. A mapped graph carries a routing report. It checks unique ownership through channel deviceIds and effect/utility slot width. It reports each authored sidechain by exact targetPortId, rejecting unavailable endpoints, duplicate targets, same-channel or master sources, non-effect targets, and mismatched declared widths in the routing result. Required graph sidechain ports lacking a valid enabled connection appear in missingRequiredSidechainPortIds (Python: missing_required_sidechain_port_ids). Optional unconnected sidechains do not appear. Routing inspects declarations only and does not evaluate mute, tap signal, routing cycles or automation.

When a current Production document is present, productionRouting (Python: production_routing) reports the declared channel dependency graph. Edges distinguish normal output, send and sidechain; each includes its endpoints and authored enabled flag where applicable. Issues carry Production-relative JSON Pointers and codes. The graph includes disabled sends and sidechains because the underlying topology is authored. A confirmed cycle on resolved edges takes precedence; if no cycle is found but routing issues exist, cycleStatus is indeterminate. No native port verification, tap evaluation, delay compensation, channel-automation evaluation or live playback plan is performed.

The playback report lists direct Production Audio Region prerequisites for the saved default selection; it is null when Production is absent. Ordinary unmuted regions and the materialized outputs of the saved Comp are checked for track-channel ownership, audioSource kind, declared source frame range and explicit package binding. Muted ordinary regions, Take candidates and inactive Comp outputs are retained and reported as not required for this limited view. Selection conflicts or missing declarations are reported. Read this alongside portableDeviceDependencies for selected DSP resources. Visit/live overlays, channel and region automation, effective routing, decoded bytes and all transitive playback dependencies remain outside the report.

When Production is present, storedRenderers (Python: stored_renderers) reports declared plug-in state assets and retained-render associations. Native state status checks the plug-in descriptor and the asset purpose and explicit in-package binding. requiredBySavedSelection is true for a declared state of an enabled native device, including an enabled bypassed device; retained native state of a portable-selected device is reported separately from its DSP dependencies. No plug-in is loaded. Retained alternatives check the Production pin, device/graph/source-channel references, safe coverage coordinates, audioSource binding and Region source IDs. savedRegionIds indicates eligibility under the saved Region/Comp selection only. Alternative records never enable, suppress or substitute playback, and the report does not certify timing coverage, acoustic equivalence or availability of a real renderer.

inspectAudioVisit(planId, visitId, maxChecks) (Python: inspect_audio_visit) inspects one exact orderedFinite Score Visit with Production. It returns intersecting Take Group IDs, the selected Comp ID or null and the selection source (saved or visit), plus source Tick slices for eligible ordinary Regions and the selected materialized output. Each slice names its Region, source asset, zero-based source segment index and half-open source Tick interval. The caller bounds group/segment and Region/segment intersections and tempo integration steps with maxChecks. The call leaves the saved flags and original package unchanged. It rejects inconsistent saved Region selection, unresolved or overlapping source segments and ambiguous or nonintersecting overrides for the requested Visit. It does not apply free-live policy, Core track realization, Production automation, frame/fade conversion, or DSP.

inspectLiveAudioComp(groupId, options) (Python: inspect_live_audio_comp(group_id, **options)) resolves one free launch without persisting state. Supported modes are fixed, manual, cycle, random and weighted. Default or missing liveSelection is fixed. Give a manual Comp ID (or null/None for silence), a zero-based launchIndex, or a caller-supplied uniform unitDraw in [0,1), as appropriate for the policy. A missing launch index/draw or unavailable manual Comp returns the saved selection with a fallback reason. Invalid authored candidates, invalid caller values and inconsistent saved Region selection raise diagnostics. The returned materialized Region IDs do not enable or launch them. The API neither creates random draws nor changes finite Visit choices.

Finite Visit reports also include segments with original source bounds, Visit-relative bounds starting at zero, and entry markers visit-entry, continuous or hard-cut. A continuous marker indicates source adjacency inside the same Visit only. Each Region slice includes its Visit-relative bounds and original Region-local offsets and duration, which preserve the input coordinate of the authored fade. Under fit, phase gives the exact decoded-frame coordinate as start/end numerator strings over a shared denominator string. Under native, phase integrates original Score tempo from the Region start, including source time skipped by the Visit. With declared Production audioSource sample rate and a usable tempo map, it returns reduced fractions for both ideal coordinates and a window exhaustion status. Native phase and Comp crop checks integrate the exact decimal BPM tokens in the original Core JSON. Intermediate reduced numerators and denominators are capped at 4096 bits. Missing metadata, missing initial tempo, invalid or unordered maps and precision limits are separate phase statuses. Exhaustion is assessed against the declared Region window, without decoding or clipping the returned slice. No envelope gain, actual sample rounding, stretch or audio is produced.

inspectProductionAutomation(sourceTick) (Python: inspect_production_automation(source_tick)) evaluates every authored Production lane at one original Score Tick. Result rows identify the lane and exact target, with static, point, linear, held, unresolved-baseline or outside-region status. Before the first point, a typed static property is used when available; opaque device parameter values remain null/unresolved. A Region lane is inactive outside its half-open lifetime. Managed Take/Comp Regions cannot be targeted. Malformed lanes, ambiguous targets, out-of-domain values and duplicate points/targets raise a diagnostic. An explicit device point is a normalized declaration, with plug-in parameter availability left to the host. Queries do not carry state between Ticks and do not emit events or modify Regions.

inspectPlaybackAt(sourceTick) (Python: inspect_playback_at) overlays boolean Source-Tick automation on the saved Comp selection without modifying stored flags. It lists Regions whose authored lifetime contains the Tick, their effective Region and owning-channel mute flags, and direct audioSource checks for eligible unmuted Regions. Channel mute is reported separately because a sidechain may still consume the source. It also returns effective device enabled/bypass flags and reevaluated Portable DSP and declared native-state prerequisites. Enabled bypassed devices retain their prerequisites. The routing subreport preserves the declared enabled flag and labels each resolved edge passes, disabled, muted, or unresolved at the queried Tick. It applies send enabled automation and source mute to audible edges, and applies followMute and target device enablement to sidechains. Portable sidechain gates require a mapped slot and port; native port availability is unresolved. Sidechains never contribute to masterPathChannelIds, which lists possible master paths after the local gates and is null for invalid or cyclic declarations. The routing report includes a solo subreport when declared routing is usable. It lists selected source channels, their subset with an audible path to master after mute, and locally passing sidechains with a possible selected upstream source. Solo bus reachability uses output and enabled sends before mute; sidechains never select sources. The report does not evaluate actual tap signals, Visit/live overrides, source-frame exhaustion, renderer availability or output audibility.

To determine whether moving a track fader affects a send, read the send edge’s `tapPoint` (Python `tap_point`). The value comes from the saved `preFader` flag, and is available even when the send is disabled. An output edge has no tap. [MIDI freeze and send example](../examples/sdk/track-freeze/README.md#follow-a-midi-freeze-through-two-sends)

inspectVisitPlayback(planId, visitId, visitTick, maxChecks) (Python: inspect_visit_playback) combines one finite Visit-relative Tick with Production playback inspection. The queried Tick must be inside the Visit, excluding its end. The visit result contains the segment map, intersecting group choices and one-Tick slices at the queried position. The playback result uses the mapped original source Tick, including automation and local routing. An explicit Visit Comp override replaces only managed output mute eligibility for this query. Region selection labels still identify saved classifications; effective mute and source prerequisite status reflect the overlay. Ordinary Region mute remains subject to automation. The scoreTracks (Python: score_tracks) inventory reports Track enablement, explicit Visit Part or Plan fallback realization, optional Production track-channel binding, and the channel Solo/master-path flags when known. fixed-input identifies Track-level eligibility only; open requires external realization and unspecified remains unresolved. Disabled Core Tracks do not change Production Audio Regions. The fixedEvents / fixed_events report includes active authored note gates and MIDI references exactly at the queried source Tick for supported fixed tracks. Gates include source attack/release, onset, cut and conditional flags. Disabled Clips/Notes and probability-zero notes are excluded; probabilities are never sampled. Targeted MIDI events identify active, conditional, or inactive target gates. Fixed Core tracks use materialized Comp Clips from the saved selection or the exact Plan/Visit override, including explicit null for silence. Take candidate Clips remain excluded, and stored flags are preserved. The query checks member ownership, intervals, saved flags and output presence for source-bearing Comps. It checks for overlapping candidate Clips within a Take, overlapping output Clips within a Comp, overlapping groups on the same Track, and unmanaged Clips intersecting a group. Adjacent half-open intervals are allowed. An optional Section anchor must resolve uniquely and intersect the Take Group. An optional parent Take must resolve in the same group and its ancestry must be acyclic. For inspected fixed Tracks, all saved Core Take Group overrides must name unique finite Plan/Visit pairs, intersect the group's range with an actual selected source segment, and name a Comp in the same group or specify null. Only the queried pair affects the reported events. Core Visit inspection also checks all Core Take Groups for unique group IDs, valid owner Tracks and group-local saved active Comps or explicit null. Production Audio playback inventory diagnoses invalid Take Group channels and unresolved saved active Comp IDs before Audio Visit or live resolution. Saved live policy candidates must reference distinct current local Comps and satisfy mode-specific weight rules. Selection history requires strictly increasing sequence values and may retain deleted Comp IDs. Neither live policy nor history supplies a finite Visit selection. Audio Visit inspection also validates all saved Production Audio Take Group overrides, including their group-local Audio Comp IDs. An override in another Visit does not affect the queried audio slices. Audio Take Group Section anchors must resolve uniquely and intersect the group. Parent Takes must resolve within the same Audio Take Group, with no cycles. Candidate Region intervals within one Audio Take must be disjoint. On the same channel, Audio Take Group ranges must be disjoint, and unmanaged Regions must stay outside those ranges even if muted. Audio Visit inspection also checks ordered, complete Audio Comp maps for all Production Audio Take Groups, including inactive Comps. Source segments must match an Audio Region of the named Take and fit its interval. A wholly silent Comp must have empty output and no transitions. Transition windows must strictly contain a junction between different source candidates, fit both candidates and their neighboring selection span, and be disjoint. Only rendered output allows equalPower or customRendered transitions. For regions output, each overlap must match exactly one declared linear transition, with the outgoing fade-out and incoming fade-in equal to the overlap length. Each declared window needs a matching overlap. Comp candidate and output Regions, including rendered output, must fit the Take Group, keep total fade duration within the Region, and select a positive frame window within the declared audioSource frameCount. These checks use metadata. Audio Visit cropChecks (Python: crop_checks) reports exact, differs, or unresolved for regions-mode Comp outputs. Transition-free outputs contained in one source selection are compared with that candidate: fit uses exact phase and rate ratios, and native uses integrated frame positions and exhaustion limits. differs reports a difference from the ideal comparison, including possible fractional rounding. gainStatus (Python: gain_status) separately compares the stored candidate and output gainDb. idealFrameRange (Python: ideal_frame_range) exposes the ideal start and end as exact numerator and denominator strings when calculable, as named fields in TypeScript and an ordered pair in Python. A denominator other than 1 exposes a fractional endpoint. fadeStatus (Python: fade_status) reports exact or differs when the candidate's full ramps or flat span can be represented by the output Region fields. unrepresentable means the crop includes only part of an original ramp. unresolved means the crop lies outside the inspected single-candidate, transition-free scope. The report does not assign a rounding rule or certify rendered output or audio decoding. Each inspected Core MIDI Comp map must cover its group in authored order without gaps or overlaps. Each source region must fit the referenced Clip within the named Take. Silence regions carry no source references. Optional Note links must resolve to candidate and output Notes in the relevant group and Comp respectively, with unique source/output pairs. Enabled output Note gates with nonzero probability must not intersect explicit silence. These checks share the existing event pass budget. A current Clip Choice admits only Clips in its selected candidate that are enabled under the saved Clip flags. Explicit null excludes all members. Shared Clips within one group follow the selected candidate. Tracks affected by a non-current choice, unresolved Clip Choice dependencies, or multi-group membership are reported in unsupportedTrackIds (Python: unsupported_track_ids). clipChoiceDependencyDiagnostics (Python: clip_choice_dependency_diagnostics) carries Core diagnostic codes and JSON Pointers. Clip, Note, MIDI, Clip Choice and Core Take Group scans share the event pass budget, separate from the audio pass. midiEntryWarnings (Python: midi_entry_warnings) reports untargeted Control Change, Program Change and Pitch Bend on eligible Clips before the start of the current continuous source run. Each warning identifies the earlier event, run entry Tick and authored channel, or null if the channel was omitted. The warning indicates potentially unresolved external MIDI state. busId and busStatus (Python: bus_id and bus_status) report the logical Bus reference and its declaration status: resolved, undeclared, missing, or ambiguous. effectiveChannel (Python: effective_channel) uses the authored event channel, inherits an omitted channel in singleChannel mode, and is null if the event and single-channel Track disagree or there is no available channel. midiEntryOrder (Python: midi_entry_order) reports untargeted CC, Program Change and Pitch Bend stored at the current continuous run's entry. Each row includes event routing, the CC number where applicable, the stored MIDI value, and the effective order key (default 1). A repeated key on the same resolved Bus and channel is tied-key. A missing Bus resolution or channel is unresolved-route. unique-key means unique within this inspected subset. Row order does not specify wire order. midiEntryState (Python: midi_entry_state) reports the value at the highest order key per resolved Bus, channel and parameter. Each controller is a separate parameter. If multiple writes to the same parameter share the highest key, its status is tied-key and its value is null. The report is limited to entry events in the supported subset. Program Change in midiEntryState gives the stored program number. The separate midiEntryPrograms (Python: midi_entry_programs) reports each supported entry Program Change on a resolved route and its latest preceding CC 0 and CC 32 on that same route at the entry Tick. Missing bytes are null. A same-key bank write, a tied latest write of the same bank byte, or tied Program Changes produce ambiguous-order. Absent bytes without such a conflict produce missing-bank. Physical port mapping, state overrides, device initialization and MIDI transmission remain outside the query.

Each track in the Visit playback report includes playingRole and playingRoleSource (Python: playing_role and playing_role_source). The source is visit-part, direction, track, or null. Role override validation uses the current Visit source intervals. This report leaves existing Notes and MIDI events intact.

The result retains `original`, `score`, the Score path, file-member paths, opaque and required opaque document paths, and unresolved external asset IDs. Use the original ZIP snapshot for unmodified archive saving. Optional opaque documents and their headers remain in the original. Required opaque documents are surfaced separately so callers can withhold operations needing their semantics. External assets are never fetched. External `warn` descriptors are surfaced as unresolved; `fail` descriptors raise `SDK.UNRESOLVED_RESOURCE`.

ZIP support covers single-disk ZIP32 and bounded ZIP64, Stored and raw Deflate, ASCII or explicitly flagged UTF-8 NFC member names without percent signs, optional directory entries, and unsigned or signed data descriptors. ZIP64 support includes fixed end records and member extra field 0x0001 for sentinel values. CRC and sizes must agree with the directory. Other extra fields, a ZIP64 extensible data sector, legacy non-ASCII encodings and Unicode-path extra fields, encrypted entries and multi-disk archives remain outside this bounded reader. The lightweight prefix-only API still requires a sized local mimetype header. Unicode paths are restricted to the pinned Unicode 15.0.0 repertoire. The Python SDK also supports the Unicode 14 normalization database in Python 3.11 by supplying the combining-class additions from Unicode 15. The collision key is NFC of the full default Unicode 15.0.0 case fold of the NFD path. Manifest lookup uses the exact decoded path, and local names must match the central-directory bytes. Unsafe paths, header disagreements, CRC mismatches and missing or extra file members are rejected. Active companion version and available Score/Production pins and explicit asset bindings are checked. The Manifest reader checks closed root and descriptor objects, required fields, optional field types, role/version and local bindings for the supported combination. It accepts arbitrary members inside object-valued metadata and extensions. For Generation Exchange 1.0/1.1, Efficient Exchange 1.0, Implementation Profile 1.0 and Lite 1.0, it checks the declared supplement role/version and the exact payload discriminator pair. These payloads remain opaque in the result. General JSON Schema validation across older combinations, full companion/supplement schemas, musical semantics and complete dependency closure remain open.

`SDK.INVALID_MANIFEST` covers rejected descriptor shapes and agreement checks, including SHA-256, lengths, pins and binding mismatches. `SDK.INVALID_PACKAGE_HEADER` also covers malformed central/local ZIP structure and CRC failures. `SDK.UNSUPPORTED_FORMAT` covers valid or unidentified physical variants and versions beyond this reader.

## Local diagnostics

`SdkError` exposes `diagnostic.code` and `diagnostic.message` in both bindings. Messages contain bounded argument descriptions and omit resource contents. These codes are local SDK codes, not OSTF wire-protocol codes.

| Code | Current meaning |
|---|---|
| `SDK.INVALID_ARGUMENT` | Invalid input type, invalid/nonportable count, or an uncopiable input view. |
| `SDK.RESOURCE_LIMIT` | Input, output, JSON depth or number-token length exceeds an inspection bound. |
| `SDK.OUT_OF_BOUNDS` | Requested interval is outside the complete retained input. |
| `SDK.UNSUPPORTED_BUFFER` | TypeScript source uses backing storage outside the supported local ArrayBuffer scope. |
| `SDK.CRYPTO_UNAVAILABLE` | The selected host SHA-256 API is unavailable or does not complete. |

Python rejects unsupported buffer exporters with `SDK.INVALID_ARGUMENT`; it never accepts a general memoryview and then pretends to guarantee shared-memory atomicity. These binding-specific input differences do not alter the identities of accepted identical bytes.

## SDK Contract coverage

The table describes the observable work available in TypeScript and Python. The operation groups in [SCOPE.json](SCOPE.json) distinguish partial support from operations that still require an authoring or execution path. The artifact and version limits of each API apply.

| Conceptual operation from the 5.4 SDK Contract | Available path or remaining work |
|---|---|
| `openProject` | Core and OSTFP readers retain original bytes and inspect declared members, supported roles and bindings. Supported version combinations and validation depth vary by entry point. |
| `describeCapabilities` | Declares six bounded offers for Lite, Expression, Portable DSP and Reproducibility. Other operations require separate capability evidence. |
| `selectOffer` | Checks exact declared requirements within one offer. Runtime dependencies, private vocabularies and generation-offer resolution remain host responsibilities. |
| `makeInventory` | Authors a closed `full-project` or `musical-snapshot` inventory from the corresponding fixed 5.4 OSTFP. |
| `readBlobRange` | Implements the Efficient Exchange 1.0.0 request/reply path with host-authorized immutable full blobs. The host supplies its access policy and storage adapter. |
| `readFragment` | `resolveEfficientFragment` returns local selections and explicit omissions for a pinned inventory. Direct dependencies can be reported for bound Core Resources. Transitive closure remains incomplete. |
| `makeProposal` | `makeEfficientProposal` authors a fixed 1.0.0 propose envelope and checks the actual document scopes of two closed snapshots. The sender supplies the two verified inventories separately and transfers missing full blobs. |
| `stageProposal` | `checkEfficientProposalResources` and `EfficientTransactionStore.retain/refresh/accept` reconstruct and check local inputs, report missing bytes and retain host decisions. The host supplies storage, capability and authority policy. |
| `queryTransaction` | The transaction store queries retained state by exact identity or digest. An absent or mismatched record produces `SDK.STALE_ARTIFACT`. Expiry can be retained as a terminal state. |
| `commitProposal` | `EfficientCommitHost.commit` compares the current inventory and replays a retained receipt. The host supplies authority and the atomic write to its live project storage. |
| `discardProposal` | The host can end an exact retained transaction as discarded. Applied and other terminal outcomes are preserved. Blob lifetime belongs to the host. |
| `expandLite` | Exact timing/default/ID expansion for the selected Lite/Core versions. |
| `collapseToLite` | Explicit projection and loss reports for data beyond the Lite subset. |
| `interpretExpression` | Evaluates one note-velocity mapping on the Score clock. Returns an implementation report bound to the evaluated project, including contributing lanes and unresolved conflicts. |
| `renderPortableDsp` | From reset, render static gain, integer delay, hard clipping, tanh saturation, biquad filtering or inline FIR convolution in series on the supplied mono or stereo float64le frames at the graph rate. |
| `submitGeneration` | Fixed Generation Exchange 1.1 Submit inspection and provider checkpoint APIs admit, replay and cancel jobs and publish candidates. The host supplies authenticated transport and the generator. |
| `recordObservation` | Authors native measured byte-preservation and JSON-equivalence observations for unconditional fixed 1.0.0 claims with local resource bindings. |

Actual 6.0 requirements will be determined by the draft decisions and implementation work. The inherited conceptual names provide traceability; they do not prescribe a single class hierarchy or require every language to implement every function at once.

## Future verification supplied here

Two fixed known-answer byte vectors are shared by the bindings. The TypeScript test source additionally covers view offsets, mutation isolation across a pending digest, and rejection of shared backing. Both test sources cover caller mutation, meaningful byte differences after JSON reformatting, malformed limits, zero-length end ranges, resource overruns and out-of-bounds copies.

No command in these test files, examples, manifests or build instructions was executed when creating this starter. They do not establish schema conformance, package preservation, end-to-end interoperability, audio behavior or production readiness. Record actual future results in the project's progress/evidence files when the applicable development task runs them.

## Lite expansion

`expandLite(value, maxEvents)` (TypeScript) and `expand_lite(value, max_events)` (Python) validate and expand a parsed JSON logical value of Lite 1.0.0 into a fresh Core 5.4.0 object. The event limit counts sections, emitted chord events and notes. Invalid values report a path. Use the byte API to check the original JSON encoding and numeric lexemes.

`expandLiteBytes(source, maxByteLength, maxEvents)` and `expand_lite_bytes(source, max_byte_length, max_events)` retain the exact Lite bytes in `original` and return the expanded logical document in `core`. Reuses the bounded UTF-8 JSON reader, including duplicate-key checks, and rejects numeric lexemes whose decimal value would change on round-trip, including tempo and note timing. The declared Lite timing grid is checked separately. Use the separate conversion entry point when Core bytes are needed.

`convertLiteToCore(source, maxInputBytes, maxOutputBytes, maxEvents)` and `convert_lite_to_core(source, max_input_bytes, max_output_bytes, max_events)` return the original and output byte sequences with their SHA-256 and byte lengths. TypeScript is asynchronous. Output JSON spelling can differ between bindings. The identities describe the bytes actually returned. Pass report locations to request a conversion report.

`collapseToLite(value, maxEvents)` and `collapse_to_lite(value, max_events)` accept a standalone Core 5.4.0 logical value. They return canonical Lite 1.0.0 only when re-expansion reproduces all JSON data, including IDs and array order. Use the standalone byte conversion entry point for artifact identities or the OSTFP entry point below for a packaged Score.

`convertCoreToLite(source, maxInputBytes, maxOutputBytes, maxEvents)` and `convert_core_to_lite(source, max_input_bytes, max_output_bytes, max_events)` return the original Core bytes, serialized Lite bytes, and both SHA-256 and byte-length identities. Core numbers must survive parsing and serialization without changing their decimal values. TypeScript is asynchronous.

Strict collapse raises `LiteCollapseError` for its structural refusals. It retains `SDK.UNSUPPORTED_FORMAT` and exposes `pointer` (an RFC 6901 source location, empty for the root) and `reason` (outside-subset, source-member, missing-member, array-length, or different-value). The existing fields describe the first issue. The issues collection reports up to 64 findings and truncated indicates that additional findings were detected. Early conversion failures can prevent a complete comparison. JSON parsing, candidate validation and resource limit failures retain their existing SDK errors.

For a candidate Score, first project it to fixed Core, then supply that artifact's URI to the strict Lite converter. A subtitle in the projected Score produces an `unsupported-field` finding at `/song/subtitle` in a rejected report. Its source hash identifies the projected 5.4.0 bytes. The projection result separately retains the edited candidate. [Worked round trip](DEVELOPER_GUIDE.ja.md#lite-100から候補coreへ楽曲を渡す)

`convertOstfpToLite(source, limits, wrapperProjectId, maxOutputBytes, maxEvents)` and `convert_ostfp_to_lite(source, limits, wrapper_project_id, max_output_bytes, max_events)` strictly collapse a validated Score-only OSTFP with matching Manifest and Score titles. Pass `null` in TypeScript or `None` in Python when the project ID must survive. The converter then reports `identity-change` at `manifest.json`'s `/projectId`. Supply the matching ID only when the caller knows it is dispensable wrapper metadata. Refusals identify the Manifest, Score or individual companion using `documentPath` / `document_path`. The source identity covers the original archive.

All three Lite byte converters accept optional report locations. Pass `{sourceUri, outputUri}` as the last TypeScript argument or `locations=LiteConversionLocations(source_uri, output_uri)` in Python. A successful result includes `report`, an OSTF-Lite-Conversion-Report 1.0.0 implementation report. The SDK records the URI strings alongside actual identities without accessing those locations. For structural rejections from either byte collapse entry point, LiteCollapseError carries a rejected report when a source URI is supplied. It identifies the exact source, maps observed issues to loss entries, and omits the output artifact.

OSTFP refusal issues can each carry a document path. The report can list both Manifest and Score findings from the same archive, with the existing top-level error fields describing the first issue. A candidate that fails Lite validation is reported at the source root when a more specific source location is unavailable. A Score with two melodic tracks reports `multiple-tracks` at `/tracks`. When strict re-expansion changes the length of a lyrics document, phrase, unit or alignment array, the finding uses `lyrics-structure` at that array's pointer.

During strict collapse, candidate checks provide source locations for tempo, meter, Section ranges, chord positions and labels, and note timing, pitch and velocity. A missing value is located at its containing object.

If a fixed OSTFP stores a Manifest title that differs from its Score title, the rejected report includes `unsupported-field` for `manifest.json` at `/title`. Musical losses use the actual Score member path. A written part records `notation-data` at `/notation`. Clip-local MIDI control events record `midi-expression` at their `midiEvents` array. The report identifies the full input archive and omits the output artifact.

`projectCoreToLite(source, maxInputBytes, maxOutputBytes, maxEvents, omitSongFields, locations)` and `project_core_to_lite(source, max_input_bytes, max_output_bytes, max_events, omit_song_fields, locations)` accept an explicit nonempty selection of existing Song metadata fields: subtitle, description, or languages. The song-level languages array is separate from any lyric document language. Each omitted field is recorded in a required allow-loss report. The remaining Core value must pass strict round-trip comparison. The result preserves the original source bytes.

When projection is refused, catch LiteCollapseError and read its report. The source identity covers the complete original Core, including fields the caller allowed the projection to omit. The losses identify remaining nonrepresentable content. No output artifact is declared. Invalid omission requests and byte or event limits retain their own diagnostics.

In a JavaScript editor the musician can open another song while a Lite conversion is running. Its report keeps the input and output URIs supplied when that export started, including when the host exposes them through getters. Match the completed chart to the source fingerprint in that report.

[Core → Lite](../docs/guides/en/score.md#lite-projection)

`projectOstfpToLite` · `project_ostfp_to_lite`

Supply the project bytes, archive limits, the dispensable wrapper ID, output byte and event limits, the Song fields to omit and source/output URIs. Each authorized field must exist. The completed report identifies the exact archive and Lite output, with a score member path and JSON pointer per omission. A mismatched project ID or title, additional assets, bindings or production documents prevent conversion.

[rehearsal.ostfp](../examples/sdk/lite-projection/rehearsal.ostfp)

Before showing an export action, read the local SDK capability profile. Choose the Core offer for a standalone score and the OSTFP offer for a project. Both offers are bounded. Inspect the selected input and the converter report before treating a chart as shareable.

| | `offer.id` | `module / action` |
| --- | --- | --- |
| `.ostf` | `core-song-metadata-to-lite` | `lite / convert` |
| `.ostfp` | `project-song-metadata-to-lite` | `lite / convert` |

<a id="core-to-lite-result"></a>

### Handle a Core-to-Lite result

`convertCoreToLiteResult(source, maxInputBytes, maxOutputBytes, maxEvents, locations, omitSongFields?)` and `convert_core_to_lite_result(source, max_input_bytes, max_output_bytes, max_events, locations, *, omit_song_fields=None)` reuse the standalone Core-to-Lite operations. The default applies strict round-trip checking. Supply a nonempty list to authorize specific Song omissions. A complete or partial result carries the Lite candidate and the existing conversion report. A rejected result carries the refusal report and has no candidate value. Invalid arguments, malformed input and resource limits still raise the corresponding SDK error. The report locations identify artifacts for the caller. [JavaScript example](../examples/sdk/lite-projection/result.mjs) · [Python example](../examples/sdk/lite-projection/result.py)

The two SDKs produce equivalent Lite data and may serialize numbers differently. Compare each report's output digest with the bytes returned by that SDK.

<a id="ostfp-to-lite-result"></a>

### Handle an OSTFP-to-Lite result

`convertOstfpToLiteResult` and `convert_ostfp_to_lite_result` apply the same outcome contract to a project archive. Pass the archive bytes, archive limits, the dispensable wrapper project ID, output byte and event limits and artifact locations. Without a wrapper ID the strict operation checks that the project identity can be retained. Authorizing Song omissions requires the wrapper ID. Refusal entries carry a member path and JSON pointer. The source identity refers to the entire original archive. [JavaScript example](../examples/sdk/lite-projection/result.mjs) · [Python example](../examples/sdk/lite-projection/result.py)

<a id="conversion-worker"></a>
## Host conversion worker v1 · branch preview

For MusicXML 4.0 or MXL input to Core 6.0.0, [fallbackBpm](../examples/sdk/conversion-host/README.md#host-tempo) is an optional integer from 1 to 1000. Invalid values return TEMPO. If supplied and used, the worker reports assumedOpeningBpm and warns ASSUMED_OPENING_TEMPO before approval. No change to strict default import.

For [stereo production routing](../examples/sdk/conversion-host/README.md#production-routing) check route `maxSubmixes`, `maxReturns`, `sendTypes` and target `maxSendDb`. Review `report.routing` and `ROUTING_REQUIRES_HOST_SUPPORT` when the receiver may drop buses. The 1.2 writer refuses pre-fader or positive-dB sends (`LEGACY_SEND`). Shared submix and send destinations (`BUS_ROLE`), cascades (`BUS`) and incompatible returns (`SEND_TARGET`) require a different projection.

For projects with a mixer, check `productionProfile` on the `ostfp@2.0.0` → `dawproject@1.0` route. Send `options.profile="production-daw-v1"` to include WAV regions. When the route advertises `audioOnly=true`, no melodic notes are required. [Recordings, silent tail and test commands](../examples/sdk/conversion-host/README.md#recordings-only). Use `options.allowNoteOnly=true` in either direction to exchange a mixer and notes without recordings. [Example and errors](../examples/sdk/conversion-host/README.md#note-mix). Leaving it out retains score-only export. The separate `ostfp@1.2.0` ↔ `dawproject@1.0` route defaults to production exchange. Both editions accept step and linear track pan (see `panModes` and `report.panCurves`). On 1.2 input, private host extensions cause `SESSION_STATE` unless `options.omitHostExtensions=true` is explicitly provided, then `HOST_EXTENSIONS_OMITTED` marks the loss. DAWproject can target a new `ostfp@1.2.0` with a 5.2.0 score and Production Session 0.5.0 (`LEGACY_PROJECTION`, meter components ≤64 or `LEGACY_METER`). Both OSTFP targets accept optional `options.ppq` (default 480) and `options.projectId` (defaults to a source digest prefix). Review `report.audioRegions`, `report.assets`, `report.staticMixChecked` and `report.notPreserved`. [Limits, errors and C++ example](../examples/sdk/conversion-host/README.md#production-daw).

**Clip-local seconds automation** · Check `localSecondsAutomation` for DAWproject 1.0 import into arrangement or production. Set `resolveClipTiming` and `resolveLaneAutomation` to true. Use `gainAutomation` for editable production gain. A beat-based parent can contain Lanes with explicit or inherited seconds Points. The worker evaluates each active pass separately, including shared sources, play offsets and partial loops. Each curve starts at zero and uses one mode (AUTOMATION_SHAPE). Linear values must join continuously and return to the channel value at gaps (AUTOMATION_JUMP). Incompatible overlaps return AUTOMATION_CONFLICT. Without lane resolution, expect LANE_CONTENT. Read optional report.clipTiming.secondsAutomation.localCurves for source count, localWindows for active curve passes and inserted for added tempo points before merging. Existing 32768 visit and expansion bounds apply. Use an unresolved arrangement for linked editing. [Example and timing table](../examples/sdk/conversion-host/README.md#local-seconds-automation).

**DAWproject seconds automation** · Check `secondsAutomation` on DAWproject 1.0 import into arrangement or production. Use `resolveClipTiming: true` to convert explicit or inherited seconds on arrangement and track Points. Use `gainAutomation: true` for editable production gain. For Points on the outer arrangement lane also set `resolveLaneAutomation: true` to route by parameter ID. [Usage and measured values](../examples/sdk/conversion-host/README.md#seconds-automation). Preview returns AUTOMATION_SECONDS_RESOLVED and report.clipTiming.secondsAutomation with curves, original points and inserted counts. Each changing linear segment gets a point at every interior tempo change. Held values need none. At most 32768 original plus inserted seconds points per conversion (EXPANSION). Mixed interpolation returns INTERPOLATION by default. For clip-local curves check localSecondsAutomation. A reused outer lane with seconds curves returns LOCAL_SECONDS_POINTS. OFF_GRID rejects times outside the output tick tolerance. Retain the original or unresolved arrangement for editing in seconds. Existing consumers can ignore the optional count fields.

**Shared WAV placement** · Check `sharedAudioClocks` on DAWproject 1.0 import into arrangement or production. Use `resolveClipTiming` and `resolveLaneAutomation` to expand a Clips or Lanes source inheriting seconds under a beat parent. Audio content must declare seconds for beat placements. Original audio bytes stay shared, while each region receives independent timing. The SDK converts playStop minus playStart at the absolute clip position and intersects the result with the parent playback window. The earlier behavior used the child time as song time for nested beat clips. This can change the output duration. Regenerate previews and review LANE_REFERENCES_SPLIT and report.clipTiming.audioReferences. An end at or before the source start returns PLAY_STOP. For combined loop and playStop see [loop playback length](../examples/sdk/conversion-host/README.md#audio-loop-stops). [Measured example](../examples/sdk/conversion-host/README.md#shared-audio-clocks).

**Shared sources with implicit time units** · Check `sharedLaneClocks` on DAWproject 1.0 import. A Notes, Clips or Lanes child inheriting seconds can also be placed by reference in a beat clock. Copies are made before resolving inherited units. Note trees are supported. Check sharedAudioClocks for recordings. With nestedLaneReferences, a copied group can itself reference Notes or compatible Clips/Lanes. Each copied reference counts toward splitLaneReferences, including nested copies. Cycles return CLIP_CYCLE, depth beyond eight returns CLIP_DEPTH. DAWproject to production or arrangement can resolve shared absolute seconds placements with explicit beat content. Check secondsWarpPlacements for beat Warps with seconds source audio, sharedCurvePlacements for Points-only local Lanes with pan and volume. Check mixedSecondsContainers for Clips or Lanes containing audio alongside local pan and gain. A seconds placement must explicitly select beat content. Relative starts use the parent origin at each placement. A beat playStop limits duration even across tempo changes. Resolve with resolveClipTiming and resolveLaneAutomation, adding gainAutomation for production gain. Missing local group fade units return FADE_CLOCK. A nonpositive playStop minus playStart returns PLAY_STOP. On DAWproject 1.0 import, audioLoopStops supports Audio, Warps, Clips and Lanes with loop bounds and playStop. With resolveClipTiming a loop runs to duration when present. Otherwise playStop minus playStart supplies the span in content units. Parent windows still apply. Production uses resolveAudioLoops for native audio loops. LOOP_STOP_RESOLVED flags loss of the stop attribute. Each report.clipTiming.loopStops entry identifies the working clip by path and span (duration or playStop). Plain arrangement@1 preserves both fields. Check relativeWarpPlacements for beat Warps on shared seconds lists. With resolveClipTiming, each audible pass uses its own tempo and parent trim. Warp endpoints interpolate in source seconds. Preview returns RELATIVE_WARPS_RESOLVED and report.clipTiming.relativeWarpWindows. Original grouping and out-of-window markers are lost. Plain arrangement@1 retains authored references after a bounded placement check. Production requires frame-aligned endpoints and splitWarpMarkers for interior markers. WARP_ORDER, WARP_RANGE and WARP_COVERAGE reject invalid maps. The 32768 point budget includes sources and passes. Other split elements return SHARED_LANE_CLOCK. Existing container and clock restrictions still apply. A split exceeding 32768 copied XML elements or 4 MiB of serialized copies returns EXPANSION. Preview reports LANE_REFERENCES_SPLIT and report.splitLaneReferences (report.clipTiming.splitLaneReferences for resolved arrangement), counting separated references, not playback passes. Original IDs and linked editing do not survive this projection. Keep the original or unresolved arrangement. [Options and measured ticks](../examples/sdk/conversion-host/README.md#shared-lane-clocks).

**DAWproject lane clock inheritance** · Check `secondsLanes` on the DAWproject 1.0 import route. [Usage and timing example](../examples/sdk/conversion-host/README.md#lane-clocks). A Lanes timeUnit of seconds propagates to child Lanes, Clips and Notes lacking an explicit unit. Explicit beat children keep their clock. In inherited Clips, omitted contentTimeUnit on Notes and Audio and omitted fadeTimeUnit use seconds. An explicit Clips timeUnit retains its existing content clock requirements. See sharedLaneClocks for references to children without a timeUnit. Check secondsAutomation for inherited Points. Conflicting Notes units return NOTE_SECONDS_CLOCK. Preview reports LANE_SECONDS_RESOLVED and the number of seconds Lanes in report.secondsLanes for score and production imports, or report.clipTiming.secondsLanes for arrangement timing resolution. Counts include the parent. Existing callers may ignore this optional field. Preserve the input for editing with inherited units.

**Shared DAWproject lists** · On DAWproject 1.0 import check `sharedSecondLists`. Use the [same options](../examples/sdk/conversion-host/README.md#shared-second-lists) as for nested gates. Each placement reads the original seconds. `report.secondNotes.sourcePlacements` optionally counts top-level seconds-content clips evaluated again as part of a reused list. `lanes` counts authored seconds Notes lists under Lanes once. Each audible pass draws from the shared visit budget, including clipped and looped references. A cycle returns CLIP_CYCLE. A missing note resolution option returns RESOLVE_NOTES. Accepting NOTE_SECONDS_RESOLVED produces independent beat notes. Retain the original or use arrangement@1 without timing resolution for linked editing. Generated note IDs follow Structure track order across interleaved lanes. Clients should refresh old previews and avoid using generated IDs to identify source notes.

**Nested note gates** · Check `nestedSecondGates` for DAWproject 1.0 import. Use the same options as for [direct seconds notes](../examples/sdk/conversion-host/README.md#note-content-seconds). A nested Clip with explicit seconds content can sit in a beat or seconds Clips list. For each visible placement, convert play offsets, loops and partial gates using the absolute tempo map. Optional `report.secondNotes.nested` counts visible placements, included in `clips`. The shared 32768 visit limit applies. Preserve the original to retain shared edits. [Example and evidence](../examples/sdk/conversion-host/README.md#nested-second-gates).

**DAWproject lane notes** · Check the import route for `directSecondNotes`. With the profiles below, `Arrangement/Lanes/Notes` and `Arrangement/Lanes/Lanes/Notes` with explicit `timeUnit="seconds"` start at song zero. Each list adds one visit plus its note count to the same budget. Optional `report.secondNotes.lanes` counts these lists. Clip references read the original seconds before lane conversion. Check sharedSecondLists for loose seconds Notes in nested Lanes, reused parent lanes and whole-list references. Existing clients can ignore the optional count. [Example](../examples/sdk/conversion-host/README.md#lane-seconds).

**DAWproject seconds note content** · A route with `secondNotes` converts direct Clips with explicit `contentTimeUnit="seconds"` and inherited or matching Notes units. Use score-daw-v1 or production-daw-v1 with resolveClipTiming and resolveNotes. Play offsets and loop limits use seconds. Each gate is clipped to the audible pass and mapped using the held tempo clock. Review NOTE_SECONDS_RESOLVED and report.secondNotes for clip, note, loop, reference and visit counts. Visit cost is one plus the source note count per pass, at most 32768 before subsequent expansion checks. EXPANSION returns no result. Conflicting units give NOTE_SECONDS_CLOCK. Missing note resolution gives RESOLVE_NOTES on production timing resolution. Keep the original archive for editing in seconds. [Measured intervals](../examples/sdk/conversion-host/README.md#note-content-seconds).

**DAWproject note playback end** · [Intervals and CLI flags](../examples/sdk/conversion-host/README.md#daw-note-stop). For import routes with `notePlayStops: true`, score-daw-v1 resolves direct beat-based note stops automatically. With production-daw-v1 request resolveClipTiming and resolveNotes, or resolveNoteLoops for loop clips only. A valid playStop must exceed playStart (invalid/PLAY_STOP). The clip duration takes precedence on loops. On non-looping clips, playback is capped without shrinking the outer duration. Without duration both use playStop minus playStart. Inspect the first NOTE_STOP_RESOLVED or LOOP_STOP_RESOLVED path and `report.notePlayStops`. Counts include bounded and looped clips, shortened and omitted non-loop notes, and derivedDuration for clips without a duration. The resulting notes omit the playStop attribute. Keep the original for unused material. For [shared or nested beat-based Notes](../examples/sdk/conversion-host/README.md#shared-note-stops) check `sharedNotePlayStops` and request both resolveClipTiming and resolveNotes on production import. The worker copies the affected Notes references before trimming any placement. Inspect NOTE_REFERENCES_RESOLVED and the optional count in `report.notePlayStops.references`. References become independent notes. The copy budget counts one unit per placement plus each copied note, up to 32768 units and the SDK byte limit. Exceeding either returns limit/EXPANSION at the reference with no output. For [seconds-based placement of beat notes](../examples/sdk/conversion-host/README.md#seconds-note-placement) check `secondsNotePlacements`. A direct Clips group may use seconds with explicit beat content. Use score-daw-v1 or production-daw-v1 with resolveClipTiming and resolveNotes. A missing content clock returns AMBIGUOUS_CLOCK and endpoints outside the tick grid return OFF_GRID. For playStop windows inspect NOTE_SECONDS_PLACEMENT and `report.notePlayStops.secondsPlacements`. An omitted duration is derived from the beat span via the step tempo map. Re-export uses beats. For [nested placements and track overrides](../examples/sdk/conversion-host/README.md#nested-note-seconds), check the separate nestedSecondsNotes capability. See [note times in seconds](../examples/sdk/conversion-host/README.md#note-content-seconds) for explicit seconds content.

**DAWproject loop playback** · [Cursor example](../examples/sdk/conversion-host/README.md#daw-loop-cursor). When both routes advertise `noteLoopCursors`, a nonzero cursor takes precedence over the two earlier report forms. Pass `report.noteLoopCursorSnapshot` back via `options.noteLoopSnapshot`. Its `noteLoopTicks` entries can additionally include `playTick` alongside `startTick` and `periodTicks`. This nonnegative integer below 2³¹ is in source ticks from content zero. At or beyond the end, playback wraps inside the window while the original cursor is written back. A positive cursor requires nonnegative local starts and a complete audible cycle. Invalid values return invalid/LOOP_CURSOR, conflicting negative starts unsupported/LOOP_CURSOR, insufficient duration unsupported/LOOP_INCOMPLETE and a different performed sequence unsupported/LOOP_MISMATCH. Snapshot binding checks the input bytes. Changing options requires a fresh preview. Recovery preserves performed notes only.

**DAWproject note loops** · [Example](../examples/sdk/conversion-host/check_daw_note_loops.py). To restore editable repetition to an already performed phrase, pass `options.noteLoopTicks` as a nonempty mapping of unique selected clip IDs to integer periods in source ticks (1 through clip duration). Both score-daw-v1 and production-daw-v1 exports support periods starting at local zero. On routes advertising `noteLoopWindows`, each value may also be an object with exactly `startTick` (integer ≥ 0 relative to the input clip) and `periodTicks` (positive integer). Their sum must fit the clip. Invalid offsets or keys return LOOP_WINDOW and invalid periods return LOOP_PERIOD. A negative note onset expands the exported left edge but the loop stays anchored to the input clip. See [pickup and replay](../examples/sdk/conversion-host/README.md#daw-loop-window). The worker writes loopStart and loopEnd in beats, expands the candidate, then compares start, duration, pitch, channel, velocity and release velocity including the partial final cycle. It refuses a nonmatching performance (LOOP_MISMATCH), bad period (LOOP_PERIOD), unknown clip (LOOP_TARGET) or empty pattern (EMPTY_LOOP). Omit the option to keep the written events without adding loop metadata. See `report.noteLoops`.

On production-daw-v1 import, set `resolveNoteLoops=true` to expand direct beat-based note loops. Play offsets, references, track redirection and audio loops remain outside this option. Default import refuses looped clips. For DAWproject 1.0 to OSTFP 1.2/2.0 with production-daw-v1, set `resolveAudioLoops: true` to split direct Audio clips (seconds content, beat placement and fades) into native regions sharing the WAV. This option works alongside resolveNoteLoops and needs no normalizeAudio. On production imports advertising placedAudioLoops, combine resolveClipTiming and resolveAudioLoops for shared or nested native WAV loops. Use resolveLaneAutomation with nested Lanes. The cursor advances through any parent trim, wrapping at the loop end. Boundary fades are capped to the first and last visible pass. report.clipTiming.placedAudioLoops counts mapped placements before the snapshot size check. Nonrepresentable cursors and loop bounds fall back to separate regions when playable, increment report.clipTiming.unmappedAudioLoops and raise AUDIO_LOOP_SNAPSHOT_UNAVAILABLE. Only groups in the returned audioLoopSnapshot can be restored. The loop snapshot alone loses parent grouping and linked editing. Check sharedAudioLayouts on production import. A self-contained native WAV lane with shared Clips or Lanes references may also yield a Lanes tree in audioLayoutSnapshot.groups, including local loop bounds, parent trims and inherited clocks. The channel selects the destination track. Use resolveClipTiming, resolveLaneAutomation and resolveAudioLoops. Check sharedWarpLayouts for shared Warps or shared containers with fitted WAV regions. Set splitWarpMarkers on import for interior points. Restore via audioLayoutSnapshot alone. The worker expands each placement and compares the ordered segment ticks, frames, WAV, pitch policy, mute and fades. A conflicting warpSnapshot returns LAYOUT_WARP_CONFLICT. Check sharedAutomationLayouts for clip-local normalized pan and decibel volume on the same audio track. Use resolveClipTiming and resolveLaneAutomation on import and gainAutomation in both directions for volume. Inside audioLayoutSnapshot only, Target.parameter names the Pan or Volume role. Export binds the role to the destination channel and compares target, unit, tick, session value and interpolation for every projected point. Unknown roles or missing controls return LAYOUT_TARGET. Changed playback curves return LAYOUT_AUTOMATION. With trackAutomationLayouts, direct track Points and shared clip curves can coexist on distinct controls. With nestedTrackAutomationLayouts, shared WAV lanes retain nested envelope groups and inherited clocks. For outer Points only, Pan@strip1 or Volume@strip1 binds to the named session channel. Check this flag before returning such snapshots to a worker. Older workers reject qualified roles. With noteEnvelopeLayouts and resolveClipTiming plus resolveLaneAutomation, audioLayoutSnapshot can include noteEnvelopes keyed by session channel alongside groups (possibly empty). Use the same worker for export. Each unique note lane can restore direct and nested envelope-only subtrees, including external targets. Inherited seconds become explicit on the subtree to protect beat-based notes. restoredNoteEnvelopes counts source lanes. With mixedNoteEnvelopeLayouts, one nested inline note Clips list can share a lane with Points. A single empty NoteGroup slot in noteEnvelopes records order only. Export moves the generated beat-based Clips there. Duplicate or populated slots and clip insertion return LAYOUT_ENVELOPE. Missing generated notes return LAYOUT_NOTE_GROUP. With multipleNoteGroupLayouts, multiple nested beat-based inline lists may share a lane or occupy sibling lanes. Each empty NoteGroup carries a decimal count and sha256 over ordered clip and note timing, enable state, pitch and channel. Keep the snapshot opaque. Import compares the score projection before offering the layout. Unmatched boundaries trigger LAYOUT_UNAVAILABLE and flattening. Export rechecks the entire sequence and rejects a mismatch with LAYOUT_NOTE_GROUP. Older workers can reject the slot. With sharedNoteReferences, resolveClipTiming and resolveNotes capture intact direct beat sources and their placements in audioLayoutSnapshot.noteReferences. Each row uses source and target pairs of session channel ID and zero-based note clip index, Notes id and optional playback attributes in cursor. Return the opaque snapshot with unchanged OSTFP to the same worker. Export counts restoredNoteReferences and checks the re-expanded notes at session PPQ including velocity and release. Invalid rows or positions return LAYOUT_NOTE_REFERENCE or LAYOUT_NOTE_POSITION. Conflicting bindings return LAYOUT_NOTE_CONFLICT. Different playback returns LAYOUT_NOTE_REPLAY. With nestedNoteReferenceLayouts the reference may have a single-child chain of untrimmed beat containers. Optional parents lists [time,duration] pairs from outermost to innermost and offset locates the leaf in beats. With secondsNoteReferenceLayouts, sourceUnit or targetUnit may be seconds on the outer list while content stays in beats. Omitted units are beats. Keep the snapshot opaque and use the same worker. Invalid unit conflicts or parent records return LAYOUT_NOTE_CLOCK or LAYOUT_NOTE_PARENT. Export compares expanded positions, lengths, and note attributes at session PPQ. With parentNoteWindows, a parent frame can include a third object with playStart, loopStart and loopEnd. An empty object marks a duration trim. The row then carries the original beat leafDuration and the positive visits count measured during expansion. Export folds that consecutive run into one reference and compares all notes and placements including adjacent clips. Missing or invalid counts return LAYOUT_NOTE_PARENT, out-of-range spans LAYOUT_NOTE_POSITION, overlaps LAYOUT_NOTE_CONFLICT and changed playback LAYOUT_NOTE_REPLAY. With branchedNoteReferences a noteReferences row can instead contain target, targetUnit, visits, branch and bindings. Each terminal Clip references an intact note source or, with mixedReferenceBranches, carries one InlineNotes placeholder with a zero-based decimal visit relative to target. Keep at least one reference. With partialInlineVisits each note must play completely at least once, possibly on different passes. If no visit spans the whole clip, InlineNotes contains Pick children in source order with zero-based relative visit, zero-based event ordinal within that visit and decimal beat offset from the leaf start. The worker reconstructs onsets, checks the selection against the expanded windows and verifies lane playback. Keep this snapshot opaque and use the same worker for export. A missing or always shortened gate yields LAYOUT_UNAVAILABLE. A changed selection or playback can return LAYOUT_NOTE_REPLAY. Only the OSTFP supplies events. Invalid slot syntax returns LAYOUT_NOTE_BRANCH and repeated or out-of-range indices return LAYOUT_NOTE_POSITION. Bindings map each Notes ID to a session channel, zero-based note clip index and placement unit. Keep this structure opaque. An unreachable leaf prevents capture with LAYOUT_UNAVAILABLE. Invalid or unreachable branches can return LAYOUT_NOTE_BRANCH. Export replays the whole affected lane and counts restored reference clips in restoredNoteReferences. With inlineNoteWindows an inline beat clip can use playStart, playStop, loopStart and loopEnd. To edit each pass separately, set splitBranchNoteWindows=true on production-daw-v1 import with resolveClipTiming and resolveNotes enabled and renderRegions disabled. Default false. Applies to captured multi-leaf beat note branches with references. Bound non-loop leaves by playStop, omit disjoint windows and split loops into separate clips. This can omit silent tails. report.splitBranchNoteWindows gives leaves and clips. Keep audioLayoutSnapshot unchanged for export including splitWindows=true on each branch. Missing eligible branches or incomplete branch mapping return LAYOUT_NOTE_BRANCH. For an independent beat-based Notes clip with a cursor, or a nested all-inline tree, set splitInlineNoteWindows=true with the same prerequisites. Default false. The two options are independent. Each requested class must have a restorable layout. Direct placements may use seconds with explicit beat content. The report gives splitInlineNoteWindows.leaves and clips. A local row has empty bindings and splitWindows=true. Return the original snapshot on export. Empty bindings do not count toward restoredNoteReferences. The 16384-byte snapshot limit still applies. With sharedNoteLoopSources, splitInlineNoteWindows can also capture a directly placed looping Notes source with an id. Each gate must survive in full in at least one source pass. Add splitBranchNoteWindows to split individual references to that source too. The source row carries sourceId, and references bind to its first expanded clip position. The worker reconstructs one Notes source before checking all placements. Duplicate source declarations return invalid LAYOUT_NOTE_BRANCH. Unused or misbound declarations return unsupported LAYOUT_NOTE_CONFLICT. With nestedSharedNoteSources, use both split options for nested sources and placements. Check nestedSharedNoteLanes for Clip/Lanes trees of nonempty beat Lanes and Clips inheriting the track. Keep the original on LAYOUT_NOTE_BRANCH. With explicitOwnerNoteTracks, nested Lanes and Clips can explicitly name their owner. The snapshot binds track attributes to the owner strip and export resolves its generated track ID. For routedNoteWindows enable both split options. Check routedArrangementOrder to preserve encounter order on a populated destination note track and fullyRoutedNoteWindows for a parent with no local visits. Return the unchanged snapshot. Negative targets encode insertion gaps. Check adjacentRoutedNoteWindows before passing consecutive parents. Each subsequent parent uses a positive gapOffset counting earlier fully routed parents on the same strip. Invalid offsets return LAYOUT_NOTE_POSITION. Legacy snapshots replay local clips first. Check emptyNoteDestinations for regular note tracks with no arrangement lane or an empty lane. An opaque routeLanes entry distinguishes absent and empty from an empty Clips list. Unknown or unrelated entries return LAYOUT_NOTE_POSITION. Removal of a nonempty destination returns LAYOUT_NOTE_CONFLICT. With noteDestinationLayouts, enable resolveLaneAutomation on import and gainAutomation both ways for pan and gain. The unchanged snapshot preserves curve-only destinations and the order of direct, nonempty beat note groups separated by curves. Mismatched partitions return LAYOUT_NOTE_GROUP. With nestedNoteDestinationLayouts, local beat groups and their pan or gain curves may share child lanes. Enable both split options and resolveLaneAutomation on import and gainAutomation in both directions. Return the unchanged snapshot. Routed visits are excluded from local group counts. With mixedDepthNoteGroups, direct beat Clips and child Lanes may coexist on one destination. The snapshot preserves their order, omitted beat units and the lane owning each linear pan or dB gain curve. Return the unchanged snapshot to export. With nestedNoteGroupsWithoutAutomation, resolveLaneAutomation also preserves two or more beat groups on a parent and child or sibling lanes without curves. Keep the same snapshot and both split options on routed import. singleNestedNoteGroup adds a single child group without curves. Check preview for LAYOUT_UNAVAILABLE before adopting a flattened result. nestedNoteSeconds supports one unwindowed inline note group inheriting seconds from its immediate child lane without automation. Convert both gate endpoints on the held tempo map, then use the unchanged audioLayoutSnapshot to recover seconds from score ticks. Requires resolveLaneAutomation, resolveClipTiming and resolveNotes. Conflicting units still return unsupported NOTE_SECONDS_CLOCK. routedNoteTailTicks retains one empty beat marker on a routed source when another track determines the end. Return the unchanged audioLayoutSnapshot. A noteReferences row may pair tailIndex with tailTicks [start, duration] at the score PPQ. Require nonnegative integer start and positive integer length ending strictly before the score end. Invalid bounds or placement fail with LAYOUT_NOTE_POSITION. Existing tailIndex-only snapshots still reorder generated padding. routedNoteTailMarkers adds multiple empty clips as ordered tailMarkers triples [list index, start tick, length in ticks] in one noteReferences row, mutually exclusive with tailIndex and tailTicks. Indices must increase, lengths must be positive and any generated end padding must match one interval. Return the unchanged snapshot to a matching worker. routedNoteTailAttributes preserves optional name and enable as tailAttributes dictionaries in marker order, one per marker including empty dictionaries. An absent name differs from an empty string. Only string names up to 1024 characters and enable strings true or false are supported. Invalid metadata fails with LAYOUT_TAIL_ATTRIBUTES. If the 16 KiB snapshot budget is exceeded, routedNoteTailAttributesZlib permits tailAttributesZlib instead of tailAttributes per row (base64 of one zlib stream of compact UTF-8 JSON, 64 KiB total inflated bytes). Require this capability both ways and return the unchanged snapshot. Invalid streams and conflicting fields fail with LAYOUT_TAIL_ATTRIBUTES. For repeated values, routedNoteTailAttributeIndices allows tailAttributeIndices in a tailMarkers row. Each zero-based index selects an entry from the shared attribute list after decoding. Require support both ways. Out-of-range indices, wrong counts and unused entries fail with LAYOUT_TAIL_ATTRIBUTES. If the snapshot still exceeds budget, LAYOUT_UNAVAILABLE warns that names were dropped. The worker retries with enable flags before placement alone. With localNoteMarkers on both production routes, set preserveEmptyClips=true on import to retain empty intervals on plain note tracks without reference or split options. Default false. Requires direct beat lists with inline notes and no cursor or routing on that track. Region rendering is incompatible. Non-boolean input is invalid OPTION. Check LAYOUT_UNAVAILABLE and return the unchanged source-bound audioLayoutSnapshot with noteMarkers keyed by strip. Export reports restoredEmptyClips for these local tracks. With localNoteGroups on both routes the same option also preserves multiple direct Clips siblings, including their optional beats unit, on lanes containing only those lists or supported automation. With localNoteCurves on both routes the same option preserves direct beat Points positions around multiple lists. Pan uses normalized units and gain requires decibel and gainAutomation=true in both directions. Check localNoteCurveClocks on both routes for a single list or seconds automation. Use resolveClipTiming=true with preserveEmptyClips=true for seconds on import. Each localCurves entry holds a zero-based sibling index, unit and clock (false inherits, true means beats, seconds selects explicit seconds). localLaneSeconds=true requires explicit units on beat lists. With localNoteClipClocks on both routes, localGroups can also contain [count, explicit, contentUnit] for nonempty second-based lists. The boolean selects explicit seconds or inheritance from localLaneSeconds. Direct inline notes require explicit contentTimeUnit of beats or seconds and no playback cursors. With mixedNoteClipClocks on both routes the third field may instead be an ordered array of these units, one per sounding clip. Empty clips consume no unit and may use a separate beat list or share an explicit or inherited seconds list with inline notes. In the latter case the fourth entry is the positive empty clip count, strictly below the list size. EMPTY_CLOCK rejects unapproved normalization. Enable preserveEmptyClips, resolveClipTiming and resolveNotes on import. Malformed or inconsistent groups fail with LAYOUT_NOTE_GROUP. Check LAYOUT_UNAVAILABLE before accepting a flattened projection. The writer checks the inverse tempo map at session tick resolution. Added tempo-boundary points remain. Do not assume identical point counts or original sub-tick precision. The session supplies the actual points and targets. Export reports restoredLocalNoteCurves. LAYOUT_NOTE_CURVE distinguishes invalid slots from unsupported unit or count mismatches. Each localGroups entry holds the child count including empty clips and a boolean for explicit units. Export reports restoredLocalNoteGroups across recorded tracks, including single lists with automation. Malformed boundaries return invalid LAYOUT_NOTE_GROUP and mismatched totals return unsupported LAYOUT_NOTE_GROUP. Keep the original if generated padding prevents restoration. A stale package fails with LAYOUT_SOURCE. Invalid marker positions or channel conflicts fail with LAYOUT_NOTE_POSITION. A missing or mismatched partition prevents restoration. If the source and reference share the same parent, splitBranchNoteWindows alone also works. The branch counts all visits once. When both options are selected with only mixed trees, splitInlineNoteWindows reports zero independent leaves and clips. A sourceLeaves map binds each source ID to a distinct zero-based terminal clip in depth-first order. All named sources must have recoverable references and complete gates. Invalid or duplicate leaf indices return invalid LAYOUT_NOTE_POSITION. For a single interior empty beat marker, tailIndex can reposition the score-generated padding when available. It does not preserve arbitrary empty clips. Keep the snapshot opaque. Preserve the unchanged snapshot and package. A non-boolean value returns invalid OPTION and incompatible modes return unsupported OPTION. Missing duration is derived from playStop minus playStart during playback and stays absent on restoration. By default require all original gates within the initial source window before parent clipping. With laterNoteLoopVisits and the matching splitInlineNoteWindows or splitBranchNoteWindows option, a later pass may supply an intact gate. Each original gate must be complete in at least one actual visit after parent clipping. A start at or beyond loopEnd wraps into the loop for playback only. Keep the supplied playStart for restoration. Never join separate fragments of a gate. Incomplete coverage returns unsupported LAYOUT_NOTE_BRANCH on split import. Explicit loop duration can include repeated passes. Keep the original if LAYOUT_UNAVAILABLE is reported. Export rejects gates outside the restored window with LAYOUT_NOTE_REPLAY. Trimmed reference sources, rendering and seconds-based note content remain excluded. No note capture with linearizeMixedPan or rendering. Uncaptured curves remain on the owner in beats. Rendering and cross-track clip overrides are excluded. Keep this snapshot separate from audioLoopSnapshot. Using both with a shared lane returns LAYOUT_LOOP_CONFLICT. Additional destination lane content returns LAYOUT_LANE. Excludes rendered regions and Warps. [Placement example](../examples/sdk/conversion-host/README.md#placed-loops). Positions must be integral frames (LOOP_GRID) and splits must lie within 0.000001 tick of the grid (OFF_GRID). Fades must fit the first or last region (FADE). Up to 256 total audio windows are allowed (limit/AUDIO_WINDOWS). Expect AUDIO_LOOPS_EXPANDED per clip and `report.expandedAudioLoops` when used. By default re-export writes separate clips. On import routes advertising `audioLoopSnapshot: true`, keep `report.audioLoopSnapshot` with the exact OSTFP bytes. The object contains sourceSha256 (the OSTFP output hash) and loops, an ordered array of nonoverlapping groups. Each has firstRegion (zero-based session audioRegions index), count and integer source WAV positions playFrame, startFrame and endFrame (exclusive loop end). Above 16384 compact JSON bytes the worker omits the map and warns AUDIO_LOOP_SNAPSHOT_UNAVAILABLE. Pass the returned object unchanged as `options.audioLoopSnapshot` in preview and commit, optionally with noteLoopSnapshot. The worker checks the digest, channel, asset, mute, contiguous native timing, edge fades and all replayed frame windows before writing the loop. Success reports restoredAudioLoops. Invalid structure, hash syntax or indices give LOOP_SNAPSHOT, LOOP_DIGEST or LOOP_RANGE. Changed bytes give stale/LOOP_SOURCE. Incompatible regions, active rendering, inexact frame encoding or mismatched playback give unsupported with LOOP_REGION, LOOP_RENDER, LOOP_GRID or LOOP_REPLAY. Keep the source and review expanded export separately on failure. The digest identifies the source, it does not authenticate host options. In production-daw-v1 import, `resolveClipTiming: true` opts into the shared DAWproject timing resolver before region placement. It expands nested containers and referenced audio, applies playStop and maps seconds to beats. The worker returns report.clipTiming counts and CLIP_TIMING_RESOLVED for changed layouts. Review report.notPreserved for container boundaries, reference identity and unused tails. Output is a flat session. This does not restore parent containers, add unused assets or enable clip-local automation. Existing frame, PPQ and expansion limits apply. Invalid playStop gives invalid/PLAY_STOP. The default still rejects unexpanded references. For lanes with a single self-contained native WAV Clips group (no track overrides, loops, external references or warp maps), keep the optional report.audioLayoutSnapshot outside the OSTFP. Its sourceSha256 identifies the returned bytes and groups maps session channel IDs to arrangement-v1 Clips or shared Lanes trees with WAV paths rewritten to content hashes. Above 16384 compact JSON bytes the worker warns LAYOUT_UNAVAILABLE and omits the mapping. Supply options.audioLayoutSnapshot unchanged for both preview and commit to recover nested Clips and local Audio references. Omission keeps the flat regions. The worker checks the complete archive grammar and asset bindings, independently expands the proposed grouping and compares ordered WAV paths, rates, source frame counts, mute, starts, lengths, offsets and edge fades. See [shared WAV layout](../examples/sdk/conversion-host/README.md#shared-wav-layout) and [shared warp maps](../examples/sdk/conversion-host/README.md#shared-warp-layout) and [local automation](../examples/sdk/conversion-host/README.md#shared-automation-layout). It reports restoredAudioLayouts on success. Malformed mappings, digest syntax and channels give invalid/LAYOUT_SNAPSHOT, LAYOUT_DIGEST or LAYOUT_CHANNEL. Changed bytes give stale/LAYOUT_SOURCE. Unsupported shapes, printing edits, off-grid positions or changed playback give unsupported/LAYOUT_CLIP, LAYOUT_RENDER, LAYOUT_GRID or LAYOUT_REPLAY. Archive validation may also reject collisions or unresolved IDs. The input digest does not authenticate the mapping. Review metadata before saving.

For [clip automation](../examples/sdk/conversion-host/README.md#production-curves) on DAWproject 1.0 → OSTFP 1.2/2.0, enable `resolveClipTiming` with `resolveLaneAutomation` to place nested curves on track time. Add `resolveNotes` to materialize note references, trims and repeats (32768 source and generated events combined). Either option without timing resolution gives unsupported/RESOLVE_CLIP_TIMING. Check report.clipTiming, MATERIALIZED_PAN, MATERIALIZED_VOLUME, MERGED_AUTOMATION and NOTES_RESOLVED as applicable. Disabled windows, original grouping, note handles and offsets may be lost. With resolveLaneAutomation, production import also routes arrangement-level, grouped and cross-track Points by Target.parameter, independent of lane order, track names and shared WAV paths. The target must identify a regular track control. Check AUTOMATION_ROUTED and report.clipTiming.routedEnvelopes (curves whose owner differs from the enclosing track) and groupedLanes (nested track lanes removed). Output places each curve on its owning track. Duplicate envelopes for the same parameter fail before rendering with unsupported/AUTOMATION_CONFLICT. Unresolved or nonregular targets fail validation. Without this option production import retains the original lane restrictions. These are opt-in conversions. Inspect warnings before accepting a candidate.

In both production-daw-v1 directions, `gainAutomation: true` exchanges one channel gainDb envelope alongside pan per regular track. report.gainCurves counts volume curves separately from panCurves. DAWproject decibel hold/linear map to OSTFP step/linear, −120 to +24 dB for points. Positive linear-amplitude hold points convert via 20 log10(value) with GAIN_TO_DB. Export uses decibel units for the curve and static baseline. Static channel limits still apply. No PCM rendering is needed. Linear-amplitude ramps and zero amplitudes fail with unsupported/GAIN_INTERPOLATION and GAIN_SILENCE. Invalid point ranges, colliding ticks and points beyond the score fail with GAIN_POINT, GAIN_GRID and GAIN_END on import. Without the option, volume curves remain unsupported. Bus and master envelopes remain outside this profile.

**Mixed clip pan** · [Example and measured ticks](../examples/sdk/conversion-host/README.md#mixed-clip-pan). On DAWproject 1.0 production import check `mixedSecondsPan` for track pan in seconds. With `resolveClipTiming` and `linearizeMixedPan`, the SDK places authored controls on the destination grid and interpolates between them in beats. It adds no extra tempo points to that mixed track curve. For clip-local pan check the route options for `linearizeLocalPan`. This separate boolean defaults to false. It requires `resolveClipTiming` and `resolveLaneAutomation` (RESOLVE_CLIP_TIMING or RESOLVE_LANE_AUTOMATION). Non-booleans return OPTION. It changes mixed normalized pan to linear in the source clock before placement. Existing tempo and continuity rules apply. Without it mixed local curves return AUTOMATION_SHAPE. Preview reports LOCAL_PAN_LINEARIZED once per affected active source with path, parameter and channelId. Review report.linearizedPanChannels and report.notPreserved before accepting. Re-export writes independent track points. Uniform curves and gain are unaffected. Existing requests do not opt into clip linearization.

Two independent opt-in production import options handle mixed track pan and points beyond the last clip. `linearizeMixedPan: true` keeps the ticks and values of mixed normalized track pan curves but changes all held segments in those curves to linear. The preview reports PAN_LINEARIZED, the parameter and channel, and report.linearizedPanChannels. This is lossy. It never changes uniform curves or authorizes mixed gain or nested mixed interpolation. The default is unsupported/INTERPOLATION. `extendAutomationTail: true` sets the minimum score duration to the last retained pan or gain tick plus one. It does not extend notes or WAVs. Check AUTOMATION_TAIL_EXTENDED and report.automationEndTickExclusive when the score grows. The limit is 2147483647 ticks (limit/AUTOMATION_END). Without extension, points strictly after the end remain unsupported/PAN_END or GAIN_END. Both options require booleans (invalid/OPTION).

For audio tracks with amplitude ramps or zero, explicitly request `renderVolumeAutomation: true` together with `renderRegions: true` on production import. Do not combine with gainAutomation. Volume printing requires renderRegions (unsupported/RENDER_REGIONS), simultaneous editable and printed gain fails invalid/OPTION. Direct regular WAV tracks need complete coverage and one channel envelope beginning at beat zero. Linear amplitudes 0…16 and decibels −100…24 accept uniform hold or linear interpolation. Resolve nested placements first using resolveClipTiming and resolveLaneAutomation. Direct WAV loops on printed tracks require resolveAudioLoops. The 256-window bound and frame grid apply before printing. Check AUDIO_LOOP_PRINTED and renderedRegions[].printedLoop for consumed loop metadata. Missing loop permission, pre-fader sends, missing coverage or missing curves give unsupported/VOLUME_CLIP, PRE_FADER, VOLUME_COVERAGE or NO_VOLUME_CURVE. All affected clips plus warp prints share the 64-region render limit. Check PRINTED_VOLUME, report.printedVolumeRegions, report.renderedRegions and PCM_CLIPPED before acceptance. Printing creates PCM24 audio and consumes editable fades, source handles, warp and volume on printed clips. The printed channel returns to unity. Pan remains editable. No audio layout snapshot is returned in this mode. Score-daw-v1 import already expands loops. Review NOTE_LOOPS_EXPANDED and `report.expandedNoteLoops`. The score contains performed notes. When the import route advertises `noteLoopSnapshot: true`, keep the optional `report.noteLoopSnapshot` alongside the exact returned bytes. It contains `sourceSha256` (the output SHA-256) and `noteLoopTicks` keyed by the generated clip IDs. With zero playback offset, if any loop begins after zero, the complete map instead appears in `report.noteLoopWindowSnapshot` with objects for shifted windows and integers for zero starts. Pass this map back via the same `options.noteLoopSnapshot` only when the export route advertises `noteLoopWindows`. For direct beat loops with zero playback offset, the worker checks tick alignment, clip timing and replay of every cycle including a truncated final cycle. If any loop cannot be represented or the compact snapshot exceeds 16384 bytes, it reports NOTE_LOOP_SNAPSHOT_UNAVAILABLE and omits the entire mapping. To restore loops on export, pass that object as `options.noteLoopSnapshot` in preview and commit. Omission exports the expanded notes. Malformed objects or simultaneous manual periods give invalid/LOOP_SNAPSHOT, malformed hashes invalid/LOOP_DIGEST and changed bytes stale/LOOP_SOURCE. The worker rechecks periods and selected clips even when the digest matches. After edits provide fresh manual periods for current IDs if appropriate. The resolver allows 32768 source and generated note visits combined. When exceeded, EXPANSION returns no candidate.

<a id="dawproject-mix-snapshot"></a>

**DAWproject mix snapshot** · [Working example](../examples/sdk/conversion-host/check_daw_mix_snapshot.py). To export unsaved fader and MIDI assignments, probe `mixSnapshot` in the export route options. Use `score-daw-v1` from Core 5.2 or 6.0, or `production-daw-v1` from OSTFP 1.2 or 2.0. Core 5.2 is export-only. Keep `allowNoteOnly` for production projects without recordings. Omitting the snapshot keeps the previous projection.

`options.mixSnapshot.sourceSha256` is the lowercase SHA-256 of the entire input. Supply at least one nonempty edit using `tracks` keyed by selected score track ID, `audioTracks` keyed by standalone production audio channel ID, or `master` as a single object. Track fields are gainDb (−100…24), pan (−1…1), mute and solo (boolean). Only score tracks accept midiChannel (1…16), a fallback below explicit note channels. Multi-channel input still requires per-note channels. Master accepts gainDb and mute only. On Core, unspecified controls use unity gain, centre pan, mute and solo off, direct to master. Production retains omitted saved settings, sends and pan automation. Static pan does not replace automation.

For moving pan on a score track or standalone audio channel, check route `mixSnapshotPan`. Omit `panAutomation` to retain the curve, send null to remove it, or supply `{"interpolation":"step","points":[{"atTick":0,"value":-1},{"atTick":960,"value":1}]}`. Interpolation accepts step or linear. Supply at least one point with strictly increasing integer ticks from zero through score duration and values in [−1,1]. DAWproject uses beats and [0,1] with hold or linear interpolation. MIX_PAN rejects invalid curve shapes and PAN_POINT identifies malformed or unordered points. PAN_AUTOMATION_REPLACED warns on replacing or removing a saved curve. report.panCurves counts retained and new curves. No live device or routing edits. Use zeroGainAtMinus100Db only for a reserved silent floor.

The response includes MIX_SNAPSHOT and report.mixSnapshotChannels. Check warnings and losses before accepting. Invalid references or values return MIX_TARGET or MIX_VALUE, unsupported controls return MIX_FIELD. MIX_SOURCE means the bytes changed. Snapshot changes during acceptance return PREVIEW_CHANGED. Restart with fresh bytes and settings. The 64 KiB header limit includes the echoed options.

For a host with a reserved silent fader position, set `options.zeroGainAtMinus100Db` (boolean, default false) on both `production-daw-v1` requests. DAWproject linear zero then maps to OSTFP session `gainDb: -100` and back for static track, bus and master volume. Each mapped position emits `ZERO_GAIN_FLOOR` with a path and a lossy report with `zeroGainAtMinus100Db: true` and `zeroGainChannels`. Mutes, clip gains and sends are independent. Other consumers can play −100 dB as finite gain. Enabling this on an arbitrary OSTFP will silence any such fader. Finite DAWproject −100 dB conflicts with the reserved value (`unsupported/GAIN_FLOOR_COLLISION`). By default finite −100 dB stays finite and linear zero returns `unsupported/SILENT_GAIN`. Negative linear volume returns `invalid/VALUE`. See [example](../examples/sdk/conversion-host/check_daw_silence.py).

For `production-daw-v1` in both directions, inspect the route options for `renderRegions` (boolean, default false). Exchange editable two-point fits or explicitly print timing and gain to PCM24. For untrimmed DAWproject maps with 1–128 interior markers, set `splitWarpMarkers: true` on production import to keep the WAV and split into consecutive fit regions. This requires playback from zero, complete coverage, markers on the PPQ and source-frame grids (within 0.000001 in each unit), at most 256 total regions, and fades confined to the outer segments. Do not combine with renderRegions (invalid/OPTION). Check WARP_MARKERS_SPLIT and keep report.warpSnapshot with the returned OSTFP bytes. It contains sourceSha256 (output hash) and groups of firstRegion (zero-based session index) and count. Playback may change at segment boundaries, especially with stretch. Pass the object unchanged as options.warpSnapshot on preview and commit to reconstruct the map, otherwise the segments export separately. The worker checks digest, contiguous ticks and source frames, channel, WAV, pitch policy, mute and fades, then verifies the reconstructed positions. report.restoredWarps counts joined clips. Malformed or overlapping groups return invalid/WARP_SNAPSHOT or WARP_RANGE, bad hashes invalid/WARP_DIGEST, changed bytes stale/WARP_SOURCE. Incompatible regions, active prints and replay mismatches return unsupported/WARP_REGION, WARP_RENDER or WARP_REPLAY. On OSTFP export, `silenceMutedPrints=true` requires `renderRegions=true` and makes only muted prints silent (default false, shared audio may remain). Inspect `MUTED_REGION_SILENCED` before acceptance. Check `report.editableFitRegions`, optional `report.renderedRegions` and loss warnings before saving. [Timing, limits, errors and CLI](../examples/sdk/conversion-host/README.md#production-timing).

[Dedicated drum channels](../examples/sdk/conversion-host/check_daw_drums.py) · DAWproject import with score-daw-v1 or production-daw-v1 accepts options.drumChannels (unique integers 1–16, default empty) and, with a nonempty selection, options.drumMapping (custom by default or gm1). DAWproject channel 9 corresponds to MIDI channel 10. DRUM_MAPPING indicates conversion of a single-channel track to drum notes and shared sound slots keyed by MIDI number. MIXED_DRUM_CHANNELS leaves multi-channel tracks melodic. See report.drumTracks, drumChannels and drumMapping when selected. Invalid selections return OPTION. Export maps gm1 or custom slots with integral MIDI notes to keys, preserving explicit note and track channels and using channel 10 if neither is bound in single-channel material. Missing mappings stop export with DRUM_MAPPING. DRUM_SLOT_TO_MIDI signals loss of slot IDs and kit assignments. Reapply the channel choice on each import. Existing callers without options retain melodic import.

[Signed note starts](../examples/sdk/conversion-host/README.md#clip-preroll) are supported on voices-v1 and score-daw-v1 export. Review CLIP_PREROLL before accepting changed clip boundaries. [includeEventEnds](../examples/sdk/conversion-host/README.md#score-extent) is a boolean on voices-v1 and score-daw-v1 export, default false. Missing timeline.duration always derives the score end. True also extends short nominal durations. Review DERIVED_DURATION or EXTENDED_DURATION, report.scoreExtentTick in source ticks, NOTE_BEYOND_CLIP and report.notesBeyondClip for vocal export, CLIP_EXTENDED and report.extendedClips for DAWproject. Non-boolean values return invalid/OPTION. Only non-looping clips may extend, including alongside [verified loops](../examples/sdk/conversion-host/README.md#loop-tail). A looping clip requiring extension returns unsupported/LOOP_CLIP_TAIL at its duration. Existing stricter bounds apply to authored durations without opt-in.

For multi-clip scores check route `scoreProfile` before sending `options.profile="score-daw-v1"` between `ostf@6.0.0` and `dawproject@1.0`. Export accepts top-level `trackIds` and `options.missingVelocity` (1–127, default 92). Import accepts `options.ppq` (1–960000, default 480). Review `report.projectionChecked`, `report.notPreserved` and warning paths before accepting the candidate. See [clock and clip limits](../examples/sdk/conversion-host/README.md#score-daw).

Protocol 1 notationParts reads up to 4 MiB even in large mode. If capabilities.notationParts.sourceSha256 is true, copy the optional outer sourceSha256 from discovery into options.adoptedPart along with the required scoreSha256. Invalid lowercase SHA-256 syntax returns invalid/SOURCE_DIGEST. A changed input, including a repacked project with identical score bytes, returns stale/PART_SOURCE_CHANGED before preview. Omission preserves score-only checks before preview. Older workers require the host to compare outer bytes locally. When capabilities.notationParts.trackId is true, optional trackId selects the complete written part in notationParts. Use either trackId or trackIds inside options.adoptedPart with partId, scoreSha256 and revision. Singular selection reports partTrackIds. Only the melody and optional lower voice profile is supported. Unrelated tracks or unknown membership return unsupported PART_TRACKS. Both selectors together return invalid ADOPTED_PART. Send v=1, op=notationParts and source ostf@6.0.0, ostfp@1.2.0 or ostfp@2.0.0 with the current bytes. Check capabilities.notationParts.sources first. The response has no body and returns sourceSha256, scoreSha256 (original embedded score for projects) and parts with partId and trackIds for up to eight written parts. Missing written notation, unsupported bindings and incorrect package digests cannot authorize export. The host matches the adopted IDs, supplies revision and checks freshness. Preview validates each target separately. Older workers still accept explicit adoptedPart when advertised. See [written part discovery](../examples/sdk/conversion-host/README.md#notation-parts).

Protocol 1 identifyJson accepts only v and op with 1 to 4194304 bytes of UTF-8 JSON, also in large mode. Check capabilities.identifyJson.sources and maxInputBytes. It identifies midi-notes@1, midi-events@1 and arrangement@1 by version, exact top-level fields and basic field types. Success returns source, sourceSha256 and envelopeOnly=true without output bytes. Preview still validates contents. Include identifiedSha256 (the lowercase 64-digit sourceSha256) on preview and acceptLoss to bind the same bytes. Errors include unsupported JSON_MODEL or VERSION for unknown shapes or editions, invalid AMBIGUOUS_MODEL or JSON_FIELDS for conflicting or extra fields, invalid DIGEST or FORMAT for incorrect binding and stale IDENTIFIED_INPUT for changed bytes. Older workers without this capability require explicit source selection. See [JSON identification](../examples/sdk/conversion-host/README.md#identify-json).

Protocol 1 capabilities accepts optional formatKinds, an array of up to 128 unique case-sensitive ASCII format names without @version. Each name starts with a letter or digit and contains 1–64 letters, digits, dots, hyphens or underscores. The response echoes the array and retains only routes with both endpoints in it. Unknown names match nothing. An empty array returns no routes. Omitting the field retains full discovery. Invalid lists return invalid FORMAT_KINDS at /formatKinds. This filter applies only to discovery. Hosts still check versions, profiles, codecInstalled and loss reports. On older workers retry an unsupported query without the field and filter locally. See the [format selection example](../examples/sdk/conversion-host/README.md#format-kinds).

Run `python -m ostf_sdk.conversion_worker` over private binary pipes for one capability query or one preview and decision. Use `exchange::call(std::istream&, std::ostream&, const std::string&, const Bytes&) -> Reply` from the bundled C++20 example to exchange UTF-8 metadata and raw score bytes. The host selects tracks and approves losses before adopting an identical result. [Frames, options, error codes, limits and cancellation](../examples/sdk/conversion-host/README.md#wire) · [Installed client](../examples/sdk/conversion-host/README.md#en) · [Cases](../examples/sdk/conversion-host/cases.json). No existing CLI syntax changes. Probe protocol availability independently of the SDK version string. For an editable vocal score use [voices-import-v1](../examples/sdk/conversion-host/README.md#voice-input) from SVP 113, VSQX 4 or USTX 0.6 to Core 6.0.0 with empty options. Review `report.notPreserved` before accepting. Match the route profile to select built-in `voices-v1` export with optional `voiceIds` or [part selection](../examples/sdk/conversion-host/README.md#voice-parts) via `parts` and optional `primaryTrackId`. With parts, an optional `vocalTrackSnapshot` object supplies live membership and display names for SVP 113, VSQX 4 and USTX 0.6. On [OSTFP routes](../examples/sdk/conversion-host/README.md#vocal-package) advertising vocalPackageSha256, vocalTrackSnapshot.packageSha256 can bind the exact archive instead of or alongside the Core digest. Check report.vocalPackageChecked. A malformed digest returns invalid/VOCAL_PACKAGE_DIGEST and changed bytes return stale/VOCAL_PACKAGE_CHANGED. For existing callers and direct Core input, use sourceSha256 (lowercase digest of exact Core bytes) and tracks (nonempty map of selected melodic track IDs to objects with vocal=true and/or name of 1–512 characters). Vocal membership adds a track to automatic selection. A name alone never adds one. A declared voice name takes precedence. Explicit trackIds, voiceIds, parts, active lyrics and take selection still apply. Pass identical options for preview and commit. Review VOCAL_TRACK_SNAPSHOT and report.vocalSnapshotTracks / vocalSnapshotExported (unique supplied / included tracks). Malformed shape, digest, IDs, fields or labels produce invalid with VOCAL_SNAPSHOT, VOCAL_DIGEST, VOCAL_TRACKS, VOCAL_FIELDS or VALUE. Wrong bytes return stale/VOCAL_SOURCE and non-melodic tracks unsupported/VOCAL_TRACK. Omit the option for saved names and membership. Use `report.lanes`, `report.laneRuns` or `report.laneRefs` to map output lines to source tracks and voices. For DAWproject choose [editable arrangement JSON](../examples/sdk/conversion-host/arrangement.json) via `arrangement@1` ↔ `dawproject@1.0`. The import option `resolveNotes: true` expands note loops and shared notes. For [mixer and audio loop planning](../examples/sdk/conversion-host/README.md#mix-loop), inspect `report.mixer` and request `resolveAudioLoops: true` with `normalizeAudio: true` for repeated `report.audioWindows` entries per clip. The original loop is retained. [Nested Clips and looped Warps](../examples/sdk/conversion-host/README.md#clip-tree) stay editable by default, including empty beat tails. Explicit flattening reports FLATTENED_CLIPS. For nestedLanes, directLaneNotes or laneTrackRouting use resolveClipTiming before resolveNotes or rendering. ROUTED_LANES warns of changed grouping. For [nested pan](../examples/sdk/conversion-host/README.md#lane-pan), request resolveLaneAutomation with resolveClipTiming and inspect MATERIALIZED_PAN. For [volume curves](../examples/sdk/conversion-host/README.md#lane-volume) inspect MATERIALIZED_VOLUME and MERGED_AUTOMATION. On export, renderVolumeAutomation=true requires renderClips covering every audio clip on the automated tracks. Review PRINTED_VOLUME and clippedSamples. Without printing, VOLUME_AUTOMATION flags editable curves that some readers skip. Check nestedAudioSeconds, nestedAudioLoops, secondsFades and containerFades before resolving shared seconds-based audio at changing tempi. Nested seconds lists accept beat or seconds Notes with matching explicit contentTimeUnit. A further container or ambiguous note clock returns NESTED_CLOCK. Use resolveClipTiming and resolveNotes on production import. Core score-daw-v1 resolves automatically. Check NESTED_NOTE_SECONDS and report.nestedSecondsNotes (report.clipTiming.nestedSecondsNotes for arrangement resolution). The placements count covers emitted clips. The shortened and omitted counts cover non-loop note trimming before playback expansion. Each placement uses its parent origin. A Notes track overrides the inherited track. Re-export loses grouping and original position units. [resolveClipTiming](../examples/sdk/conversion-host/README.md#clip-timing) expands shared audio references and computes playback bounds for playStop and second-based placement. Omit options for editable Warps passthrough. Inspect `report.clipTiming` and the optional `warp` on each normalized source window. For DAWproject export use [renderClips](../examples/sdk/conversion-host/README.md#clip-render) to embed trimmed audio with gain, loops and fades as PCM24 WAV. Bind each clip index to its source WAV digest and review `report.renderedClips` before acceptance. Omitting the option preserves ordinary export. For [beat-based rate warps, phase, pitch ranges and pitch preservation](../examples/sdk/conversion-host/README.md#clip-warp) probe the export route first. Each selected edit can include `warp` and `pitchRanges`. A missing optional processor returns `unsupported` with `STRETCH_REQUIRED`. The same protocol supports `musicxml@4.0` and `mxl@4.0` ↔ `ostf@6.0.0`, print-only `score-pdf@1` output, and [SMF 0/1 event exchange](../examples/sdk/conversion-host/README.md#midi). New worker profiles support [score-level SMF](../examples/sdk/conversion-host/README.md#score-midi) with selectable overlap policy, [ChordPro export](../examples/sdk/conversion-host/README.md#chordpro) (lead-sheet-v1, optional documentId and lyricSource for phrases, units or readings, optional displaySnapshot for a source-bound replacement of the selected document's displayed phrases) and [audio asset conversion](../examples/sdk/conversion-host/README.md#pcm) with optional DAWproject audio normalization. [OSTFP score-only operations](../examples/sdk/conversion-host/README.md#packaged) use the declared edition pair, optional direct conversion and whole-archive freshness checks. The [large media profile](../examples/sdk/conversion-host/README.md#large) adds the C++ overload `exchange::call(in, out, json, bytes, true)` and a separate ZIP with SHA-256 checks for embedded audio. For host-rendered stereo samples, use [rendered-audio-v1](../examples/sdk/conversion-host/README.md#render) on dedicated pipes to `python -m ostf_sdk.render_worker`. Supply the revision, frame count, sample rate, target, quality and contiguous float32 blocks. The worker returns a checked encoded preview, warnings, hashes and a decision status. Compare `presentationFrames` and `decodedFrames` before playback to account for `trailingFrames`.

To share a tempo map before recording, set `options.allowEmptyPerformance=true` (boolean, default false) on `score-midi-v1` SMF 0/1 export from Core or OSTFP. With no channel events the worker reads back the full event sequence and reports `EMPTY_PERFORMANCE`, `report.emptyPerformance=true`, zero performance tracks and the physical `smfTracks` count. Preview remains lossy. For SMF 1 use `keepEmptyTracks` to include named empty parts or `trackOnly` for one enabled part without conductor, retaining just name and end tick. The two options remain mutually exclusive. Invalid flags return OPTION. Default export and score import still reject a file without performance (NO_PERFORMANCE). [Executable comparisons](../examples/sdk/conversion-host/check_midi_tracks.py).

For a [temporary note selection](../examples/sdk/conversion-host/README.md#midi-selection) with no saved score, send UTF-8 JSON bytes from `midi-notes@1` to `smf@1` (profile `midi-notes-v1`). No trackIds or options. The object contains exactly version (integer 1), ppq (1–32767) and notes (1–32767 entries). Each entry requires integer startTick and endTick (absolute, 0 ≤ startTick < endTick ≤ 268435455) and pitch (0–127). Optional integers are velocity (1–127, default 92), releaseVelocity (0–127, default 0) and channel (1–16, default 1). Unknown fields fail. Missing velocity emits DEFAULT_VELOCITY and report.defaultedVelocities. Same-channel overlapping notes of equal pitch are unsupported/NOTE_OVERLAP. Adjacent repeats are valid. At equal ticks releases precede attacks, then input order applies. Output is one SMF 1 track containing only notes and End of Track at the last release, with no conductor or name. Preview verifies decoded events and reports notes, events, endTick, ppq and both hashes. Errors include invalid/NOTE_MODEL, PPQ, NOTES, NOTE, NOTE_TIME and RANGE, limit/NOTES or OUTPUT, and failed/READBACK. Existing score and event routes are unchanged. Use midi-events@1 to read individual events back.

For SMF 0/1 score export, [includeEventEnds and runningStatus](../examples/sdk/conversion-host/README.md#midi-extent) are optional booleans, default false. Missing duration always derives a score-wide end. includeEventEnds also extends a saved duration to fit events. Inspect report.scoreExtentTick and report.endTick. runningStatus compresses repeated channel statuses without changing decoded events. A shorter endTick returns unsupported/TRUNCATION.

For `score-midi-v1` export to SMF 1, use `options.trackOnly=true` and one `trackIds` entry to omit the conductor. Alternatively set `keepEmptyTracks=true` for a full arrangement. SMF 0 and 1 support `channels`, `defaultChannel`, `meterBytes` and `endTick` (absolute tick from score duration to 268435455, inclusive, for extending all track ends). Review `report.smfTracks`, `report.conductorOmitted` and loss warnings. [Selection, channel precedence, CLI and errors](../examples/sdk/conversion-host/README.md#midi-part).

[Exchange a choir score](../examples/sdk/conversion-host/README.md#notation-project) with `notation-project-v1`. Input `musicxml@4.0` or `mxl@4.0` (1 MiB, up to eight supported pitched parts) returns `ostfp@1.2.0` or `ostfp@2.0.0` bytes. Optional `projectId` matches `[A-Za-z0-9][A-Za-z0-9._-]{0,127}` (PROJECT_ID), default `notation-` plus source SHA-256. Optional `fallbackBpm` follows notation-v1. No track selection. Verify `report.scorePath`, `scoreSha256` and `outputSha256`. SCORE_ONLY excludes session documents and audio. The 2.0 writer retains the imported 6.0 score and uses existing extraction for export. The 1.2 writer projects Notation 1.0, timeline, lyric bindings and tracks into 5.2 with sequential channels and velocity 80 (DEFAULT_PERFORMANCE). On reverse 1.2 export to MusicXML or MXL, optional boolean `syncNotePitches` defaults to false. Set true to prefer playback pitches over stale written pitches on generated scores without key signatures, transposition or attribute changes. Both the original notation bindings and the updated output must pass checked export. A change from 60 to 61 on one note spanning three tied events yields `report.syncedNotes=1`, `report.syncedEvents=3` and SYNCED_NOTE_PITCH at the first edited pitch. The output uses the SDK's sharp spelling. Review the previous spelling loss before acceptance. Unmatched event IDs, inconsistent tie pitches and unsupported spelling contexts stop conversion with PITCH_BINDING, PITCH_TIE or PITCH_CONTEXT. No source project is rewritten.

[Adopted written part](../examples/sdk/conversion-host/README.md#adopted-part) · Host worker v1 accepts `options.adoptedPart` on Core 6 / OSTFP 1.2 and 2.0 export to MusicXML, MXL and PDF. Required for 1.2 PDF. Supply a current written score, its exact scoreSha256 (embedded score for projects), revision string, partId and complete trackIds for the part. Analysis, playback-only changes and auditioned alternatives are not approval. Re-read the current source and selection at acceptance. No performance synchronization options with this selection. Check report.adoptedPart, selectedScoreSha256 and excludedParts. A stale digest returns SCORE_CHANGED, a changed decision PREVIEW_CHANGED. PART_SELECTION and PART_TRACKS reject mismatches. Missing notation returns WRITTEN_PART_REQUIRED. PDF prints ordered fingerings and paired string/fret positions from written notes. Noteheads and unsupported stems return PRINT_MARK. For two adopted treble voices the worker honors up stems in voice 1 and down stems in voice 2. Oversize indications fail before writing. See [printed example](../examples/sdk/score-pdf/README.md#playing). Optional adoptedPart.tablature binds explicit tuning and capo to the same selected revision for paired MusicXML, MXL and PDF export. For equal-duration chord members, supply a distinct string on every event. TAB_STRING_BUSY points to a string reused before release across either voice, including simultaneous attacks. An exact release boundary permits reuse. Bind both tracks for two voices. PDF now accepts two adopted voices with or without TAB. Supply tuning for string/fret marks on chords or in two voices (TAB_SETTINGS_REQUIRED). Each voice can carry short plain verse-1 lyrics on its own baseline and independent single-note ties across bars, systems and pages. report.lyricEvents and report.voiceTies count these when present. Adopted one- and two-voice parts support chord ties, ordered fingerings and one short verse-1 lyric per member. report.chordTieStarts, report.chordFingerings and report.chordLyrics count marked chord events when present. An event with multiple finger numbers counts once. Simultaneous labels use written pitch order. A measure that cannot fit the labels returns SDK.UNSUPPORTED_FORMAT without output. Close or crossing heads at the same onset return SDK.UNSUPPORTED_FORMAT at the measure. report.voices and report.onsetColumns describe two-voice output. See [example](../examples/sdk/score-pdf/README.md#two-voices). PDF report.chordCount counts adopted chords when present. Worker v1 preserves [one pitched instrument per part](../examples/sdk/conversion-host/README.md#pitched-instrument) in XML/MXL and reports its channel. For explicit pitched voices, worker v1 can infer omitted graphic values on exact note and rest durations. See [warnings and limits](../examples/sdk/conversion-host/README.md#duration-only). The worker compares reconstructed paired XML by bytes, then by ordered structure and exact parsed leaf text. XML_FORMATTING_CHANGED reports serialization loss with report.xmlFormattingChanged and report.reconstructedXmlSha256. The worker imports verified pairs into one or two voices and returns tuning and capo only in report.tablature (TAB_SETTINGS_IN_REPORT). See [settings and errors](../examples/sdk/conversion-host/README.md#paired-tab).

For [percussion PDF](../examples/sdk/conversion-host/README.md#percussion-print), use a single mapped staff or select the adopted kit with the worker. Display positions and normal or x heads are printed. See [sixteenth notes and adjacent heads](../examples/sdk/conversion-host/README.md#kit-sixteenths) and [mixed beams](../examples/sdk/conversion-host/README.md#kit-mixed-beams) for beam limits, shared stems and report counts. MIDI mappings are excluded.

[Percussion example](../examples/sdk/conversion-host/check_notation_drums.py) · MusicXML 4.0 / MXL ↔ Core 6, score-only OSTFP 1.2 or 2.0. For [mixed scores](../examples/sdk/conversion-host/README.md#mixed-percussion), use a separate part per kit, one voice, a percussion clef on line 3, and matching ordered score-instrument and midi-instrument entries. Each kit needs distinct MIDI keys on channel 10. Different kits can reuse the same keys. XML instrument IDs remain globally unique. MusicXML midi-unpitched 1–128 maps to custom sound slot notes 0–127. The staff position is independent. Each unpitched event preserves instrumentId, displayStep, displayOctave and optional plain x or normal notehead. The report includes percussionInstruments. [Syncopated kit hits](../examples/sdk/conversion-host/README.md#kit-offbeat) keep their original attack and sound slot, including eighths starting on the second sixteenth of a beat. Missing mappings, collisions, unsupported heads, lyrics, ties and pitched notes on the same percussion staff fail the conversion. Exact undotted durations from a sixteenth to a whole note can supply a missing type. Use no sync options for a legacy percussion project. No inference from drum names, TAB or staff position.

[Playing indications](../examples/sdk/conversion-host/check_notation_technical.py) · MusicXML 4.0 and MXL import/export carry `notation.events[].technical` on pitched notes. Use 1–16 ordered `fingerings` strings of 1–64 characters each, a `stringNumber` (1–64) and `fret` (0–255) pair, or both. No option is required. Plain fingering text precedes string and fret. Numbers are integral. Empty marks, incomplete pairs, attributes and additional techniques such as bends are rejected. The writer checks the reimported marks at their note positions. This does not infer tuning or change playback.

[Chord reference example](../examples/sdk/conversion-host/check_notation_harmony.py) · Use `options.chordReference` on the MusicXML/MXL worker routes to and from Core or OSTFP 1.2/2.0. Core harmony always uses concert pitch. Select `concert` when XML labels already use concert pitch. Select `written` when XML roots and slash bass follow the part's transposition. Import uses each source part before comparing repeated chord maps. Export uses the first part's inverse interval because that part carries shared harmony. Quality and timing stay fixed. Both spelling and pitch matter. A root or bass requiring more than two accidentals, or conflicting maps, stops the conversion. For harmony with a nonzero diatonic or chromatic shift in any part, omission returns unsupported at /options/chordReference. Invalid values return CHORD_REFERENCE. Pure octave shifts require no choice. Review report.chordReference and CHORD_REFERENCE_CONCERT or CHORD_REFERENCE_WRITTEN when the choice applies. The selection travels with the request. Supply it again on export. The C++20 demo accepts `--chord-reference concert` or `--chord-reference written`. No option applies to PDF.

[Transposing instruments](../examples/sdk/conversion-host/check_notation_transpose.py) · For a B-flat instrument, written D4 sounds as C4. The checked notation-v1 MusicXML/MXL routes keep writtenPitch and staff signatures as written. Core notes, song.key and timeline.keyChanges use concert pitch. One optional nonzero transpose at each part opening applies to all its staves. Require diatonic d (−6…6), chromatic c (−11…11 integral semitones) and optional octave-change o (−2…2, omit zero). Sounding MIDI pitch = written MIDI pitch + c + 12o. Both the fifths shift 7c − 12d and resulting fifths must fit −7…7. Parts must share concert keys and change positions. report.transpositions lists part (one-based), diatonic, chromatic, octaveChange and semitones. WRITTEN_TO_SOUNDING identifies the source path. Fractional shifts, later changes and out-of-range pitches are refused. PDF printing and syncNotePitches remain unavailable for transposed scores.

[Key change example](../examples/sdk/conversion-host/check_notation_keys.py) · In notation-v1, explicit MusicXML key/fifths (−7 to 7) and mode (major or minor) in the first measure and at later bar starts bind to song.key and timeline.keyChanges. The reviewed written staves carry the same traditional signatures. Later IDs use key-N with zero-based measure index N. Export checks the generated tonal state, spelled tonic, mode, label, IDs and exact tick against the staff plan. All parts must agree in concert pitch. For keyed notes, pitch/alter accepts integral semitone deviations from −2 through 2. Enharmonic written steps are checked separately from sounding MIDI pitches. Explicit accidental display instructions are outside this subset. report.keySignatureCount counts positions including the opening. Repeating the same clef at a key change produces report.restatedClefs (one-based part and measure) and CLEF_RESTATEMENT. That extra display is omitted. Different clefs, independent per-staff keys, missing modes, unsupported accidental markup and syncNotePitches for keyed scores remain outside this path. PDF printing rejects keyed input. Scores without keys keep their previous representation.

[Harmony and rehearsal example](../examples/sdk/conversion-host/check_notation_symbols.py) · Use notation-v1 to carry a lead sheet's chord changes and named sections between MusicXML/MXL and OSTF. Before notes, harmony accepts roots and optional bass (A–G and up to two accidentals), plain kinds major, m, 7, maj7, m7, dim, dim7, m7b5, aug, sus4, sus2, 6, m6, 9, maj9 and m9 using their MusicXML kind values. Optional kind text must match the suffix. Positive offsets from bar start must fit 480 PPQ exactly. Plain rehearsal text (1–128 printable characters without edge whitespace) starts a section at the bar line. Up to 4096 ordered entries of each kind. Repeated part maps must agree. Output uses the first part. Worker warning INFERRED_INTERVALS identifies each imported group. report.chordCount and report.sectionCount appear for nonempty groups. Each interval lasts until the next like entry or score end. Export rechecks the complete generated rows including chord-N and section-N IDs, spelling, intervals and durations. Unsupported degrees, conflicts, gaps and other unreproducible data stop conversion. The example uses the existing notation diagram's timing grid.

[Stepped tempo example](../examples/sdk/conversion-host/check_notation_tempos.py) · For a song that changes speed during a held note, use the existing notation-v1 routes. The checked MusicXML/MXL reader and writer preserve 2–256 timeline.tempoChanges rows including tick zero. Each row has only integer at (strictly increasing, before the end at 480 PPQ) and numeric bpm (0 exclusive to 1000 inclusive, at most six fractional digits). The optional report.tempoChangeCount includes the opening. Single-tempo reports remain unchanged. Additional changes use direction-type/metronome with an undotted quarter and identical sound tempo text before the first note, after any attributes. Positive offset is measured from the bar start in local divisions and omitted at the bar line. A shared map is written once in the first part. Repeated maps must agree. Conflicts, off-grid positions and ramps are unsupported. Original direction placement across parts is regenerated. The separate opening-tempo extraction API retains its scope.

[Opening tempo and changing divisions](../examples/sdk/conversion-host/check_notation_clock.py) · The Python MusicXML/MXL score importer converts plain whole, half, quarter and eighth metronome beats with zero or one dot to an exact opening quarter BPM in (0, 1000] with up to six decimals. Explicit playback must agree. A later measure may start with an attributes block whose first child sets divisions (1–1000000). The new unit persists within its part. Durations and backups must fit the existing 480 PPQ grid. Divisions stay fixed within a measure. Review `report.normalizedTempoMarks` (part, beatType, dots, perMinute, quarterBpm) and `report.normalizedDivisions` (part, measure, divisions), both optional and one-based. Worker warnings TEMPO_UNIT_NORMALIZED and DIVISIONS_NORMALIZED locate the first conversion of each kind. Output preserves playback timing. The source beat glyph and divisions changes are not reproduced. Invalid combinations stop conversion without a candidate.

[Select the lyric text for notation](../examples/sdk/conversion-host/README.md#notation-project) on generated OSTFP 1.2 → MusicXML/MXL. Optional `options.lyricSource` implies `syncLyrics=true` and rejects explicit false. Leave unset for the existing behavior. `units` prefers aligned text. `phrases` uses display text and requires `phraseUnits` (a map of unit IDs to nonblank strings) for each differing multi-unit phrase. In alignment order the pieces must concatenate exactly to the displayed phrase. A single unit needs no split. Partial, extra or inconsistent entries stop export (PHRASE_SPLIT_REQUIRED, PHRASE_UNITS or PHRASE_TEXT). `readings` uses each explicit pronunciation as visible text and falls back to unit text. Only this mode accepts separate pronunciation. Phonetics remain unsupported. Review `report.lyricSource`, `conflictingPhrases` (display text versus selected singing units before substitution), `projectedReadings`, LYRIC_SOURCE_SELECTED and READINGS_AS_TEXT. The export carries one visible representation per verse. Preserve the source for the other representation. No source bytes are edited.

[Update written lyrics from singing units](../examples/sdk/conversion-host/README.md#notation-project) with boolean `options.syncLyrics` (default false) when exporting generated OSTFP 1.2 to MusicXML 4.0 or MXL. A changed unit overrides its old written text when the original note, voice and document bindings are intact. The former phrase text or the updated concatenation is accepted. Original verse metadata stays on existing lines. New plain text needs a unique unit, a single note and a matching voice on that track. Combine with `syncNoteSet` for inserted notes. A new voice on a previously unvoiced track starts at verse 1. Inspect `report.changedLyrics`, `report.addedLyrics` and SYNCED_LYRICS before accepting regenerated phrase grouping. With syncLyrics alone, separate pronunciation and phonetics (LYRIC_READING), unavailable or shared targets (LYRIC_TARGET), mismatched references or independent phrase changes (LYRIC_BINDING) block export. No automatic reassignment of deleted notes.

[Insert or delete unlinked notes](../examples/sdk/conversion-host/README.md#notation-project) with boolean `options.syncNoteSet` (default false) when exporting generated OSTFP 1.2 to MusicXML or MXL. The worker reconstructs prior attacks from notation and validates the original bindings before rebuilding the affected parts. The generated one-clip layout, unique note IDs, velocity 80 and at most 512 notes per lane are required. New notes carry no lyrics. Removing a referenced note stops with NOTE_LYRIC. Other failures include DUPLICATE_ID, NOTE_LAYOUT, EMPTY_SCORE and TIMING_LAYOUT. Use syncNoteTiming or syncNotePitches separately for edits to retained notes. Inspect `report.insertedNotes`, `report.removedNotes` and the first affected paths in INSERTED_NOTES and REMOVED_NOTES. A replacement with a new ID counts once in each direction. Overlapping written rest groups may be regenerated. MusicXML reimport can renumber IDs, so compare the actual lyric targets by part, pitch and gate.

For edited starts and durations on the generated 480 PPQ OSTFP 1.2 subset, set `options.syncNoteTiming=true` on export to MusicXML 4.0 or MXL (boolean, default false). This option requires existing note IDs and complete written ties. The worker reviews the old score, rebuilds affected parts with the notation writer, then reopens the exported bytes. Combine with `syncNotePitches` when both change. Inspect `report.retimedNotes` and the first changed note path in SYNCED_NOTE_TIMING. Rest grouping, dots and ties can change across the affected part. No rounding. Invalid gates return TIMING_RANGE. Unmatched IDs, inconsistent ties, fractional tick positions and unsupported rhythmic layouts can return TIMING_BINDING, TIMING_TIE, TIMING_GRID and TIMING_LAYOUT respectively. Other unsupported edits still pass through the existing notation checks. See the [edited project example](../examples/sdk/conversion-host/README.md#notation-project). Only the generated subset is supported. Changed routing, velocities or MIDI events return ROUTING or PERFORMANCE. Other unsupported data may fail NOTATION_SUBSET or the existing notation review. Source formatting, IDs and arbitrary edits are outside the round trip.

[Create a project from a MIDI take](../examples/sdk/conversion-host/README.md#midi-project) with `midi-project-v1` (SMF 0/1 → OSTFP 1.2/2.0). Use the score import options plus required `projectId` matching `[A-Za-z0-9][A-Za-z0-9._-]{0,127}`, optional nonblank `title` up to 4096 UTF-8 bytes (default imported title), and boolean `padToBar` (default false). Errors include PROJECT_ID, TITLE, OPTION and BAR_GRID for fractional opening bars when padding. One section covers the entire timeline. Padding uses the first meter even after meter changes. Review PADDED_END and `report.paddedTicks`. Retain original media separately. SCORE_ONLY excludes audio and session documents. The 5.2 subset carries channels on parts and the 6.0 score retains explicit event channels. Both return project bytes after checking `report.scorePath` and `report.scoreSha256` by reopening. Re-export to SMF maps unspecified release velocity to zero. No changes to existing score routes.

On SMF 0/1 score import, query `overlapPolicies`. Default `reject` and `fifo` are unchanged. [Repeated attacks](../examples/sdk/conversion-host/README.md#midi-performance) with `options.overlap="retrigger"` end the previous gate at the new attack within one track, channel and pitch. Same-tick releases go first (REORDERED_OFF). Each shortened gate permits one subsequent unmatched release of that key. Review RETRIGGERED_NOTE and EXTRA_RELEASE. Other orphan releases, zero gates and missing final releases fail. Optional `omitChannelMode=true` drops CC 120–127 with CHANNEL_MODE_LOSS. Inspect `report.overlap`, `retriggers`, `extraReleases`, `controls` (retained) and `omittedChannelModes`. Warning paths identify the first source event per code. Positive integer options `maxParts` (64), `maxNotes` and `maxControls` (65536 each) lower the respective ceilings. Parts count track/channel groups after filtering. Invalid options return OPTION. Exceeding a ceiling returns limit with TRACKS, NOTES or CONTROLS and no candidate. Overall event and byte limits still apply.

To carry [chord labels with a backing part](../examples/sdk/conversion-host/README.md#midi-chords), pass `options.chordMarkerTrack` (exact unique UTF-8 track name at tick zero, one channel, up to 4096 bytes) for SMF 1 export and SMF 0/1 import. `report.chordMarkers` counts accepted markers (1–4096). Each type 6 marker must precede a positive note attack at the same tick. Simultaneous attacks must agree on duration. Labels use A–G, optional accidentals, a suffix from `_midi_chords.py` and optional slash bass. Chord IDs regenerate. Unsupported names, labels, spelling, attack and duration conflicts return CHORD_TRACK, CHORD_LABEL, CHORD_SPELLING, CHORD_ATTACK or CHORD_DURATION. Multiple channels return CHORD_CHANNELS unless `options.multiChannelChords=true` is paired with the track name. The opt-in checks all attacks at each marker across channels. Different durations return CHORD_DURATION. Read `report.chordTrackChannels` for the sorted channel numbers on a multi-channel marker track. Import splits that track by channel (CHORD_TRACK_SPLIT), retaining one global chord per marker. For SMF 1 re-export, pass the returned `report.chordPartIds` as `options.chordPartIds` with multiChannelChords and the desired chordMarkerTrack name. Select 2–16 distinct enabled parts with one distinct output channel each. All marker attacks must be covered collectively. The first selected part in score order determines the merged track position. With trackOnly, trackIds must select exactly these parts. CHORD_PARTS rejects invalid selections, CHORD_PART_DISABLED and CHORD_PART_CHANNEL reject disabled, empty or conflicting parts. CHORD_PARTS_MERGED warns that individual names and grouping are lost. Missing track selection or a non-boolean switch returns invalid/CHORD_OPTION. Invalid UTF-8 labels return invalid/CHORD_LABEL. Omit this option for ordinary markers (META_LOSS on import, CHORD_LOSS for score chords on export).

For [source-time voice allocation](../examples/sdk/conversion-host/README.md#vocal-source-overlap), review ROUNDED_OVERLAP before accepting a conversion. USTX 0.6 keeps the standalone JSON spacing when embedded. See [unassignedNotes](../examples/sdk/conversion-host/README.md#shared-vocal-notes) for per-track include, exclude and reject policies, counts and errors. [Vocal lane limits](../examples/sdk/conversion-host/check_vocal_lanes.py) · To export a dense choir, query maxTracks and maxLanes on voices-v1 and maxLanes on voices-import-v1. SVP 113 and USTX 0.6 allow 8192 input tracks and 8192 monophonic output lines, VSQX 4 allows 64 input tracks and 16 lines. Each import accepts up to that format’s line count. report.maxLanes returns the same budget. Exceeding the note or line budget returns NOTES or LANES on export and LANES_OR_NOTES on import without a partial result.

For explicit `parts`, inspect route `laneReports`. When space permits, through 512 lines use `report.lanes`. Above 512, `report.laneReport="laneRuns-v1"` selects `report.laneRuns` in output order. For each run iterate i from 0 to groups−1. Read the source track at trackIndex+i and voice at voiceIndex+i (null stays unassigned) from the original tracks and lyrics.voices arrays, both zero-based. Emit lines 1 through lines for each pair with the run's part. See [expanded](../examples/sdk/conversion-host/check_vocal_lanes.py).
If the detailed or run report exceeds 48 KiB in UTF-8 or compact ASCII JSON, any lane count can use `report.laneReport="laneRefs-v1"`. Read `report.laneRefs` as standard Base64 with exactly three decoded bytes per output line in order. Each big-endian unsigned 24-bit value uses bit 0 for lead (0 means chorus), bit 1 for a track without an assigned voice (0 means voice), and bits 2–23 for the zero-based source index. For a track, read `tracks[index].id` and return a null voice. For a voice, read `lyrics.voices[index].trackId` and `.id`. Line numbers start at 1 and increment for identical consecutive values, restarting at each change. Bind indices to the original snapshot, using the extracted score identified by `scoreSha256` for OSTFP. A host unable to decode a reported representation must keep the original path. No request change is required. If the report still exceeds its budget, LANE_REPORT stops conversion. The 64 KiB response header limit is unchanged. Launch both peers with `--large-media` for 8 MiB SVP 113 input or output, including output from OSTFP 1.1, 1.2, 1.4 and 2.0. Core and USTX retain 4 MiB. Default frames stay at 4 MiB. Frame and report limits still apply. The existing voice split diagram applies at every count.

On voices-v1 export with explicit `parts`, `options.activeLyrics=true` filters disabled notes in partial lyric alignments. Default false. For disabled clips on a single track, opt into [disabledClipLyrics](../examples/sdk/conversion-host/README.md#disabled-clip-lyrics) to keep declared note order. With parts and activeLyrics, optional [fixedTriggerLyrics](../examples/sdk/conversion-host/README.md#fixed-trigger-lyrics) preserves positions for partial unscoped lyrics across fixed triggers. Default false. Inspect FIXED_TRIGGER_LYRICS and report.fixedTriggerLyricLinks for lost links. A leading trigger can consume the held text. Default false. Inspect `INACTIVE_LYRIC_NOTES` and `report.filteredLyricLinks`. [Examples and errors](../examples/sdk/conversion-host/README.md#active-lyrics).

[MIDI comp selection](../examples/sdk/conversion-host/README.md#score-comps) is also available on score-midi-v1 and score-daw-v1 export without parts. Use a nonempty compSelections map of selected group IDs to existing comp IDs or null for silence. Review report.compSelections, COMP_OVERRIDE and INACTIVE_CLIPS_RETAINED. DAWproject contains disabled candidates. OSTFP 1.2 requires explicit score-daw-v1 for this score-only export. Unknown IDs return invalid/COMP_SELECTION, unsupported tails return unsupported/CLIP_TAIL.

The vocal export accepts `options.compSelections` (group ID → existing comp ID or null) with explicit `parts`. Omit to use saved outputs. Check `report.compSelections`, `COMP_OVERRIDE` and `STATIC_COMP` before accepting. [Take validation, limits and CLI](../examples/sdk/conversion-host/README.md#vocal-comps).

For a chorus sung differently on each pass, set `options.performancePlanId` to an ordered finite plan ID with explicit `parts`. Omit `compSelections`. Read `report.performancePlan` for visit and segment counts and duration in source ticks. Reimport restores linear notes, not the plan. [Example, limits and errors](../examples/sdk/conversion-host/README.md#vocal-visits).

<a id="convert-vocal"></a>
## Vocal project exchange · Python CLI preview

Use `ostf-convert convert-vocal SOURCE TARGET --preview`, review the JSON, then run `ostf-convert convert-vocal SOURCE TARGET --approve TOKEN` using its `approval` value. For example, transfer a melody with lyrics from SVP to USTX without an intermediate Core file. [Install and replay](../examples/sdk/vocal-cli.md#guide). The existing `note_exchange.py` example retains its arguments. Its output options do not apply to the new command.

Use two distinct extensions from `.ostf` (Core 6.0.0), `.svp`, `.vsqx`, `.vpr`, `.ustx`, `.vsq` and `.ust`. Install LibreSVIP 2.9.3 separately and use trusted inputs and plug-ins only. Each file is at most 4 MiB. ZIP inputs allow at most 128 members and 16 MiB expanded. Use 1–8 monophonic tracks with 1–2048 notes each, one lyric per note, constant tempo up to 1000 BPM, 4/4, at most 10 million ticks at 480 PPQ. UST is single-track. VSQ and UST exports require Shift_JIS lyrics. VSQX output uses default_lang_id 0.

Report v1 (`vocal-notes/1`) identifies formats, codec version, tracks, notes, tempo, meter, `ppq`, `generatedSourceNames` and `generatedTargetNames` (one-based track numbers), `notPreserved`, `projectionChecked` and `written`. Approval binds `sourceSha256`, the two formats, report scope, losses and `projectionSha256` over tempo, meter and ordered per-track note starts, ends, pitches and lyrics. Timing and lyric equality are checked after decoding. Original codec omissions cannot be detected. Random IDs and ZIP timestamps may change across calls. Use the save report's `outputSha256` for the actual file. Preview uses temporary files and leaves the destination untouched.

Exit 0 returns JSON, 2 indicates incorrect syntax, 1 reports a diagnostic. `SDK.INVALID_ARGUMENT` covers format pairs or stale approval. `SDK.UNSUPPORTED_FORMAT` covers unavailable codecs, unsupported input and failed replay. `SDK.RESOURCE_LIMIT` covers oversized input. `CLI.OUTPUT_EXISTS` and `CLI.IO` signal save conflicts or I/O errors. Never replace an existing destination.

<a id="dawproject"></a>
## Score workspace · Python CLI preview

`ostf-score-edit init|status|preview|apply|undo|export` works on a private SQLite copy of one Core 6.0.0 or score-only OSTFP project. The development wheel checks the selection, revision, proposal and approved output before committing. The previous bytes remain available for one Undo after restart. [Arguments and diagnostics](python/README.md#score-workspace--python-cli-preview) · [Example](../examples/sdk/tools-editing/README.md#compare-score-edits)

## DAWproject 1.0 notes · Python CLI preview

Use the development SDK to move a Core 6.0.0 arrangement to a new DAWproject file or create a new Core score from its note clips. [Run both directions](../examples/sdk/dawproject-cli.md#en). The previous example remains available with its own arguments. No released wheel or host integration is implied.

- `ostf-convert export-dawproject FILE.ostf --preview`
- `ostf-convert export-dawproject FILE.ostf OUTPUT.dawproject --approve TOKEN`
- `ostf-convert import-dawproject FILE.dawproject --preview`
- `ostf-convert import-dawproject FILE.dawproject OUTPUT.ostf --approve TOKEN`

Review the JSON report before passing its `approval` field as TOKEN. It binds the source, candidate and report, not a user identity. Both steps reopen the candidate and compare title, track order and names, tempo, meter, duration, pitch, note boundaries and velocity. Report v1 includes `profile` (`dawproject-notes/1`), `sourceSha256`, `outputSha256`, `projectionChecked`, `written`, track and note counts, `durationTicks`, `ppq`, `tempo`, `meter`, `notPreserved` and, on export, `defaultedVelocityCount` (default 100). Clip layout, original IDs, lyrics, tuning, release velocity, audio and automation do not round-trip.

Each file and each uncompressed XML member is limited to 4 MiB. Only project.xml and metadata.xml in a stored or deflated ZIP are accepted. Use channel 0, one full beat clip per track, 1–8 melodic tracks of 1–2048 notes, 4/4, a constant tempo up to 1000 BPM, and up to 10 million ticks at 480 PPQ. Beat decimals may differ from the tick grid by at most half a unit in the 18th decimal place. Missing titles on import default to Imported notes.

Exit 0 returns JSON. Exit 2 indicates bad arguments. Exit 1 reports a diagnostic on stderr, including `SDK.INVALID_ARGUMENT` for changed approval, `SDK.UNSUPPORTED_FORMAT` for unsupported projections, `SDK.RESOURCE_LIMIT` for oversized input, `CLI.OUTPUT_EXISTS` or `CLI.IO`. Only the approved command creates a new file.

<a id="import-musicxml"></a>
## MusicXML interchange (documented develop profile)

`ostf-convert import-musicxml FILE.musicxml OUTPUT.ostf` creates standalone Core 6.0.0 from an uncompressed UTF-8 score-partwise 4.0 document with 1–8 aligned parts without supplying an existing score. Use the [piano example](../examples/sdk/musicxml-playback/roundtrip.md) to exchange a two-hand phrase with cross-staff display. The existing preview/stage operations for edits to an existing score keep their separate compatibility scope.

Use 1–64 measures, one fixed positive divisions value per part, initial meter and tempo, full voices in order with a full-measure backup for voice 2, treble or treble/bass piano, and the SDK rhythm grid. The initial pickup uses implicit measure 0. Durations must convert exactly to 480 PPQ. Input and output are limited to 1 MiB. Regenerated IDs, clip layout, part ID and XML formatting may differ. The checked re-export must match the normalized XML structure. The importer may split an untied single pitch or a chord of up to eight distinct pitches within a measure into tied values on the SDK grid. Dotted eighth, quarter and half notes and double-dotted quarter and half notes are supported. For subdivision, each `dot` must be empty, without attributes, immediately after `type` or a preceding dot. The number of dots and the base value must match the exact duration. It checks the exact total duration, pitch, voice, staff, stem and attack lyrics. The import report adds `splitNoteCount`, the number of original notes split across all parts (zero for existing ties). This does not preserve the original engraving. Chord members must be in ascending pitch order with the same onset and duration. Each member counts separately in `splitNoteCount`. Lyrics stay on the initial segment of their own pitch. Unequal gates or inconsistent written values are refused. Explicit rests can retain their grouping separately for each voice. The importer uses `stage_notation_rests` only for gaps whose spelling differs from the automatic score. Up to 1024 custom rests per part must start on the 120-tick grid within one measure outside tuplet beats. Existing scores with reviewed rest groups can now be exported. Tuplets and existing ties still require matching notation. Inconsistent rest types, dots and unsupported markings are refused. Alternate notation, lyric extensions, repeats, layout or conflicting part clocks can cause refusal even for valid MusicXML.

[Choir interchange](../examples/sdk/musicxml-playback/choir-input.musicxml) maps each plain lyric on a note attack to a written event in `notation.lyrics` and a matching `lyrics` unit, alignment and voice. A separate document, voice and concatenated phrase are generated per track and verse. The default verse number is 1. One nonblank text component may have a syllabic value and a simple language tag. Line name and above/below placement are optional. Update both views consistently when editing. Duplicate verse numbers at an attack, continuation lyrics on a tie, extension lines, phoneme overrides and inconsistent references refuse conversion.

Without written lyrics the exporter also accepts the SDK music profile with one explicit vocal voice per lyric-bearing track, one document and one concatenated phrase per voice, and one plain unit per aligned note. Supply voices in track order and units/alignments in note order. Output uses verse 1. Reimport regenerates IDs and adds written lyrics. Separate pronunciation and timing fields cannot be represented in this subset.

For [ensemble exchange](../examples/sdk/musicxml-playback/ensemble-input.musicxml), list parts in score-part order with distinct IDs. Use the same meter map, pickup and measure lengths. The first part supplies the tempo. Other parts may repeat the same marking. Export writes it once. For multiple parts the report adds `parts`, counts measures per part and sums voices and imported staves. Generated Core IDs use `p1:`, `p2:` and so on for tracks, clips, notes and notation references. Preserve the grouped order and IDs for re-export. Inconsistent bindings or clocks stop conversion.

On success the JSON report includes the export identity and count fields below, `operation` = `import-musicxml`, `staves`, `regenerated` and `projectionChecked`. The same exit codes and no-overwrite behavior apply. Unsupported notation returns `SDK.UNSUPPORTED_FORMAT` or an authoring diagnostic such as `SDK.INVALID_ARGUMENT`. This import command and the bounded writer are on develop only.

### Single-score MXL

`ostf-convert export-mxl FILE.ostf OUTPUT.mxl` wraps the checked MusicXML export. `ostf-convert import-musicxml FILE.mxl OUTPUT.ostf` detects ZIP by content. Both keep version 1 reports, with `container` set to `mxl` and `musicXmlSha256` for the inner XML. The source and output digests always identify the actual files. The ZIP and score are each limited to 1 MiB. Use stored or deflated entries, a UTF-8 `META-INF/container.xml` of at most 16 KiB, one local root score and optional `mimetype`. Additional resources, unsafe paths, duplicate entries, bad CRCs and unsupported compression fail with `SDK.UNSUPPORTED_FORMAT`. The CLI writes only new files. See [replay cases](python/tests/test_musicxml_container.py).

<a id="export-pdf"></a>
## Export a treble melody to PDF (documented develop profile)

`ostf-convert export-pdf FILE.ostf OUTPUT.pdf` checks page count, cross-reference offset and EOF before writing a new A4 vector score for printing and reports `structureChecked: true`. Use the development Python package with the optional `pdf` extra. [Score, output and limits](../examples/sdk/score-pdf/README.md#en). The original input remains unchanged.

Input is at most 1 MiB. Supply an SDK melody in SDK field order, single treble voice A3–C6, 480 PPQ, 1–64 bars, 3/4 or 4/4. A notation-free candidate matching the recognition bridge's single-track 4/4 profile is rebuilt only after comparison with the original Core data. Its spelling, rests and page breaks can change. This does not validate or approve recognition. Chords, tuplets, repeats, sixteenths and unsupported text or layout are refused. Use a local embeddable TrueType font via `OSTF_PDF_FONT` for non-ASCII text (default Windows Meiryo if present).

Exit 0 prints JSON with `reportVersion` 1, `operation` = `export-pdf`, `pages`, `measures`, `notationRebuilt`, `sourceSha256` and `outputSha256`. Exit 1 reports an SDK diagnostic, including `SDK.UNSUPPORTED_FORMAT` for missing PDF support, or `CLI.IO` / `CLI.OUTPUT_EXISTS`. Exit 2 indicates incorrect arguments. No overwrite. Existing conversion commands do not need the extra.

<a id="export-musicxml"></a>
## Export an SDK score to MusicXML (stable Python CLI contract)

`ostf-convert export-musicxml FILE.ostf OUTPUT.musicxml` (develop Python CLI). Use this to open an SDK melody in a notation editor. [Example and migration notes](../examples/sdk/musicxml-playback/export.md)

The command accepts the Core 6.0.0 SDK melody or piano profile in SDK field order, up to 1 MiB, 1–64 measures, 480 PPQ, 1–8 aligned parts with 1–2 voices each, MIDI pitches 12–127. Keep the SDK layout and notation bindings. A custom nonblank title (up to 256 characters, no controls) and a single initial BPM in (0, 1000] with up to six decimal places are accepted. Notes, chords, ties, dots, rests, beat-local triplets and quintuplets, pickups and meter changes follow the SDK melody grid. [Grouped tuplets and beams](../examples/sdk/musicxml-playback/roundtrip.md#grouped-beams) in the development Python CLI support numbered primary and secondary beams, including forward and backward hooks. Chords carry beams on their first member. Import reconstructs primary breaks and checks both levels on re-export. Unreproducible beams and explicit OSTF manual tie split requests return SDK.UNSUPPORTED_FORMAT before saving. Automatic ties remain supported. [Silent pickups](../examples/sdk/musicxml-playback/roundtrip.md#pickup-reader) are written as rests with explicit values to preserve the first attack in readers that skip implicit measure rests. Earlier SDK pickup rests are accepted and normalized on re-export. On import-musicxml (XML or MXL), [omitted pickup voices](../examples/sdk/musicxml-playback/roundtrip.md#mixed-pickup) are completed only for one explicitly numbered voice in the initial implicit measure without backup or forward and two voices in every later measure. The optional addedPickupRests array lists one entry per completion with 1-based partNumber, voice (1 or 2) and durationTicks (480 PPQ). Unequal pickup durations across voices or parts return SDK.UNSUPPORTED_FORMAT before saving. For [two voices on one staff](../examples/sdk/musicxml-playback/roundtrip.md#tied-pickup), import-musicxml fills missing stem directions on pitched notes from the SDK projection. The optional addedStemCount field counts inserted stem elements across all parts (omitted when zero). Unreproducible explicit stems or ties return SDK.UNSUPPORTED_FORMAT before saving. The command creates a metronome mark and sound tempo. Internal IDs and JSON formatting are not exchanged.

Before saving, the CLI reopens the generated bytes and compares the song, timeline, per-voice pitches and gates, event order, rests, staff assignments, ties, tuplets and text on each attack. Source IDs are local to Core. Both the output and the reconstructed score must fit 1 MiB. A candidate that cannot be verified is refused before creating the destination. This may reject inputs previously written without a replay check. XSD validation is a development test, not a runtime dependency.

Exit 0 writes a new UTF-8 MusicXML 4.0 file and a JSON report with `reportVersion` 1, `operation`, `musicXmlVersion`, `measures`, `voices`, `sourceSha256`, `outputSha256` and additive `projectionChecked: true`. Multipart reports also contain `parts`. Consumers should ignore unknown report fields. Exit 1 reports invalid input, `SDK.RESOURCE_LIMIT`, `SDK.UNSUPPORTED_FORMAT`, `CLI.IO` or `CLI.OUTPUT_EXISTS` without replacing existing files. Exit 2 means incorrect arguments. Existing commands are unchanged. This command is absent from the published 1.1.27 packages.

## Import an opening tempo from MusicXML

[Stable import contract and migration](../examples/sdk/musicxml-playback/stable-import.md). Development checks the selected quarter-note BPM and every saved playback tempo before staging. Values must be numeric and in (0, 1000]. A selected tempo above the maximum raises `tempo-out-of-range`. A missing, nonnumeric or out-of-range saved BPM raises `invalid-tempo-map`.

Use the Conversion group in TypeScript, JavaScript or Python. Supply uncompressed UTF-8 MusicXML 4.0 score-partwise bytes up to 1 MiB and an existing OSTF Core 6.0.0 score up to 8 MiB. When a printed metronome mark is present, supply the mapped opening Notation measure ID. To insert a mark, also supply an unused mark ID.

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

The two hashes identify the exact XML read by the preview and the exact Core to edit. Keep the same measure and mark IDs when staging. The operation preserves the input bytes and returns a candidate for the application to review and save. It places playback BPM at source tick zero and the printed tempo in Notation. Decimal tokens are preserved in the candidate bytes.

Other instructions on a `sound` element in the selected direction, such as playback dynamics or pedal commands, are reported as `sound-content-not-imported`. The location points to the element itself when `typeChild` is zero. Strict staging refuses these omissions. The permissive policy returns a partial tempo candidate with the same omission report.

The TypeScript and JavaScript implementation uses Web Crypto for SHA-256. The installed package example runs in Node.js.

The Implementation Profile lists the `musicxml-opening-tempo` offer with feature ID `org.ostf.sdk.musicxml-opening-tempo.v1`. Its bounded claim lists MusicXML 4.0 and OSTF Core 6.0.0, with `maxProjectBytes` for the Core base and a separate XML byte limit in the claim text. Applications that recognize this feature can use it to offer an opening tempo import. A generic offer check reports bounded scope as `unknown` and reports an oversized Core request as `unsupported`.

| Outcome | Meaning |
| --- | --- |
| `complete` | The opening tempo operation has a candidate and no reported omissions within its scope. |
| `rejected` | The preview reported omitted elements in the selected tempo direction and strict staging returned no candidate. |
| `partial` | `allowOmissions: true` in TypeScript and JavaScript or `allow_omissions=True` in Python permits a candidate retaining the same loss locations in its report. |

`MusicXmlTempoError.code` identifies profile restrictions, limits, changed inputs and edit conflicts. Examples include `unsupported-document`, `tempo-outside-scope`, `source-changed`, `base-changed`, `playback-conflict`, and `notation-conflict`. Invalid Core can raise the existing `SdkError`. [Runnable example and fixtures](../examples/sdk/musicxml-playback/README.md#generate-and-reopen-a-core-candidate)

### Import one finite repeat from MusicXML

The preview reads MusicXML 4.0 and an existing standalone Core 6.0 score. Supply a JSON measure map that matches each written MusicXML measure to a Notation measure and a Core section. MusicXmlRepeatPreview contains the checked clock ranges, the proposed Performance Plan, and the identities of all three inputs.

```python
from ostf_sdk.conversion import preview_musicxml_repeat, stage_musicxml_repeat

preview = preview_musicxml_repeat(xml_bytes, score_bytes, mapping_bytes, plan_id="from-musicxml")
result = stage_musicxml_repeat(
    xml_bytes, score_bytes, mapping_bytes, plan_id="from-musicxml", accepted=preview,
)
```

TypeScript and JavaScript use `previewMusicXmlRepeat(xml, score, mapping, { planId })` and `stageMusicXmlRepeat(xml, score, mapping, { planId, accepted })` from the Conversion entry point. The inputs are Uint8Array values. The preview supports up to 1 MiB each for XML and the measure map and 8 MiB for Core.

Review the measure ranges and Visit order before staging. The operation recomputes the accepted preview. If the preview has formatting diagnostics, the default result is rejected with no candidate. Set `allowOmissions: true` in TypeScript or JavaScript, or `allow_omissions=True` in Python, after reviewing the diagnostics to receive a partial result and the same losses. An identical saved plan returns byte-identical Core. A changed input, changed approval, or unsupported navigation raises MusicXmlTempoError with a diagnostic code. [Measure map and runnable example](../examples/sdk/musicxml-playback/README.md#repeat-order-core-stage)

### Import one finite repeat into OSTFP

Both SDKs accept an OSTFP 2.0 archive containing Core 6.0, with limits of 16 MiB for the archive, 16 MiB expanded and 256 members. Insertion supports a score-only package or one Production Session with static routing. TypeScript and JavaScript expose `previewMusicXmlOstfpRepeat(xml, packageBytes, mapping, { planId })` and `stageMusicXmlOstfpRepeat(xml, packageBytes, mapping, { planId, accepted, allowOmissions })` through Conversion and the root. Review the member list and archive identity before passing the preview to staging. The candidate retains the exact bytes of all bound assets.

Pass `reviewRecordings: true` in TypeScript and JavaScript or `review_recordings=True` in Python to review bound native PCM WAVE recordings in both calls. TypeScript and JavaScript accept mono or stereo PCM WAVE. The review includes source frame windows and their positions in each Visit. Fit playback, fades, pitch policy, comping, automation and other companion documents require separate review.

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

The ConversionResult records the archive, embedded Core path and identity, XML, measure map and intended member changes. If there is a candidate, output records its identity. The same omission policy applies to this operation. If the plan already exists and the result has a candidate, the original archive bytes are returned. [Runnable OSTFP example](../examples/sdk/musicxml-playback/README.md#repeat-order-ostfp-stage)

## Efficient Exchange request inspection

`projectOstfpMusicalSnapshot(source, limits)` and `project_ostfp_musical_snapshot(source, limits)` return the immutable parent `original`, the inspected `snapshot` OSTFP, and the omitted member paths. The fixed 5.4 projection removes generation and reproducibility records, stored exchange messages, their bindings, and assets bound exclusively to these records. A musical binding retains the asset even when history uses the same asset ID. The SDK checks the resulting package and all musical bindings before returning it. An already closed, supported history-free input keeps its exact ZIP bytes. Unowned assets, external assets and additional companion roles require review. Nonempty Manifest metadata or unknown musical extensions require review before stripping history.

`makeMusicalSnapshotInventory(source, limits, maxInventoryBytes, maxRecordBytes)` and `make_musical_snapshot_inventory(source, limits, max_inventory_bytes, max_record_bytes)` bind an existing history-free fixed OSTFP for use with the local transaction host. The result contains the inspected `project` and the verified `inventory`. Every asset must have a binding to the Score or a supported Production, Expression or DSP owner. A historical parent, additional companions or an unowned asset require a separate projection. A received snapshot inventory that declares native generation, reproducibility or exchange history is rejected during inspection.

`makeFullProjectInventory(source, limits, maxInventoryBytes, maxRecordBytes)` and `make_full_project_inventory(source, limits, max_inventory_bytes, max_record_bytes)` return `project` and `inventory` for a closed Manifest 1.4.0 / Score 5.4.0 package. The original OSTFP is available through `project.original`. The emitted BoundInventory bytes are in `inventory.original` and the embedded inventory bytes have their own identity. The two limits apply to the inner inventory and the entire bound record, respectively. Every path is backed by its original member. Optional opaque documents use `application/octet-stream`. Required opaque documents, external asset declarations and unresolved bindings prevent this operation.

`readBlobRange(requestBytes, replyId, resolve, { maxBlobBytes, maxChunkBytes, maxMessageBytes })` and `read_blob_range(request_bytes, reply_id, resolve, *, max_blob_bytes, max_chunk_bytes, max_message_bytes)` return exact `blobChunk` reply bytes. The host callback receives the inspected request including its original envelope and byte range. Bind the callback to the authenticated caller and its permitted resources. Return an immutable `ByteSequence` for an authorized whole blob, or `null` / `None` for unavailable or unauthorized content. TypeScript also accepts an asynchronous callback.

Request bounds, whole size and the encoded reply size are checked before invoking the resolver. A denied lookup gives `SDK.UNRESOLVED_RESOURCE`, an exceeded limit gives `SDK.RESOURCE_LIMIT`, and bytes inconsistent with the requested complete identity give `SDK.INVALID_STRUCTURE`. A matching chunk hash alone cannot authorize or identify the complete blob. Check the returned message against the original request with `restoreEfficientBlobChunk` / `restore_efficient_blob_chunk`.

`inspectEfficientInventoryRequest(source, maxByteLength)` and `inspect_efficient_inventory_request(source, max_byte_length)` inspect a bounded Efficient Exchange 1.0.0 inventoryRequest and return its retained source bytes, correlation and project IDs, optional inventory digest, and declared limits. Extensions are preserved in the original bytes. Other operations are unsupported by this entry point. It performs no inventory lookup, publication, or transport activity.

`inspectBoundInventory(source, maxRecordBytes, maxInventoryBytes)` and `inspect_bound_inventory(source, max_record_bytes, max_inventory_bytes)` inspect a standalone Efficient Exchange BoundInventory record. They check canonical Base64, length, digest and readable JSON equality, preserve the original record and decoded inventory bytes, and inspect declared member paths and descriptor identities. The TypeScript function is asynchronous. An optional map of exact member paths to ByteSequence values enables local availability checks. A matching Manifest identity is followed by JSON view comparison. The result reports missing, verified, identity-mismatch or manifest-view-mismatch per member. Manifest binding endpoints and duplicate binding keys are inspected; identity-checked local documents also supply per-binding evidence for native resource kinds, IDs and metadata. A matched declaration does not imply the asset bytes were supplied; member availability is reported separately.

`inspectEfficientInventoryResponse` and `inspect_efficient_inventory_response` accept the full inventory response envelope with the same message/decoded byte limits and optional local members. They preserve the envelope in original and the distinct decoded inventory in inventoryBytes / inventory_bytes. The response exposes its message ID and optional inReplyTo correlation.

`inspectEfficientBlobRequest` / `inspect_efficient_blob_request` inspect a half-open byte interval under caller-supplied message and chunk limits. `inspectEfficientBlobChunk` / `inspect_efficient_blob_chunk` verify the exact requested range and blob identity, optional reply correlation, canonical Base64 and chunk digest. The TypeScript chunk inspector is asynchronous. Both retain the original envelope; chunk inspection also returns the decoded bytes. Use assembleEfficientBlob / assemble_efficient_blob to assemble inspected chunks under whole-byte and chunk-count limits. Out-of-order pieces and identical overlaps are accepted. Gaps, conflicts, mismatched identities and wrong final digests are rejected without returning a partial blob. An empty blob still requires an inspected empty chunk.

`makeEfficientBlobChunk` / `make_efficient_blob_chunk` author a response from a caller-supplied immutable full blob and an inspected request. The full blob identity must match before the requested range is copied. Caller-supplied chunk and message byte limits apply, and the response records the request ID and the actual range digest. No transport or cache lookup is performed.

`inspectEfficientFragmentRequest` / `inspect_efficient_fragment_request` inspect message and selector count limits, the pinned inventory identity, JSON Pointer syntax, selection purpose and optional EntityRef structure. Pass the inspected request to the resolver for local selections.

`resolveEfficientFragment` / `resolve_efficient_fragment` return bounded UTF-8 Fragment payload bytes selected from local Score or companion JSON identified by an inspected inventory. Each selector yields an exact value or an omission. Entity corroboration and dependency enumeration remain pending; requested dependencies are reported incomplete.

`inspectEfficientFragmentResponse` / `inspect_efficient_fragment_response` inspect response envelope correlation, exact payload byte length, inventory and member bindings, and one entry or omission per selector. Dependency closure is reported as the sender's declared status. Local resolution can corroborate unowned Core 5.4.0 Track and Section IDs at their exact collection positions.

`verifyEfficientFragmentValues` / `verify_efficient_fragment_values` compare response entries to exact local documents and report per-selector evidence, including unavailable documents and mismatched values. Local generation can list direct asset dependencies for selected Core Resource objects with matched inventory binding evidence. It continues to report requested dependency closure as incomplete.

`reconstructEfficientBlobRecipe` / `reconstruct_efficient_blob_recipe` take standalone BlobRecipe JSON bytes, limits for input/output bytes and segments, and a SHA-256-keyed map of immutable local blobs. They check complete copy-source identities, literal segment identities, total length and final SHA-256 before returning exact reconstructed bytes. TypeScript is asynchronous. No proposal is staged or applied.

`inspectEfficientProposal` / `inspect_efficient_proposal` retain a propose envelope and its separately decoded BoundProposal bytes. They check exact proposal length, SHA-256 and readable value, match supplied snapshots to the proposal pins, and check recipe output identities against the result inventory when present. A false availability flag means the corresponding checks could not be performed. The entry point does not validate mutation scope, reconstruct recipes, stage or apply proposals.

Proposal inspection validates change descriptor roles, old/new digest requirements, unique paths, and allowed/protected pointer syntax. When both pinned inventories are available it checks member change accounting and protected Manifest metadata. The memberChangesChecked / member_changes_checked field records this coverage. Optional before/after local document maps enable actual JSON scope checks. documentScopes / document_scopes report unavailable inputs. Manifest binding changes must be attributable to declared document or asset changes; semantic validation of the resulting native bindings remains pending.

`checkEfficientProposalResources` / `check_efficient_proposal_resources` perform local preflight. Supply explicit retained inventories, a hash-keyed map of immutable blobs and OSTFP limits. Missing exact identities produce waiting-resources. Complete inputs are reused in bounded in-memory OSTFP validation and document-scope checks. The local-checks-passed result is local evidence only. Missing result blobs can be reconstructed from exact retained copy sources and literals. A missing copy source is reported by exact identity; reconstructed outputs are not reused as copy sources in the same proposal. Host acceptance and durable staging remain pending.

`EfficientTransactionStore` retains bounded, in-memory records for a single host-selected authenticated caller and service namespace. Identical retransmissions return the retained snapshot. `refresh` records new evidence and advances sequence only when the local snapshot changes. Local completion uses awaiting-host; the host explicitly calls accept to transition to ready. Terminal snapshots retain their identity and count against the retention bound. This store has no durable persistence, transport or commit operation.

`makeEfficientProposal(baseArchive, resultArchive, intentBytes, limits)` and `make_efficient_proposal(base_archive, result_archive, intent_bytes, limits, *, max_proposal_bytes, max_inventory_bytes, max_record_bytes, max_message_bytes)` take complete fixed 5.4 musical snapshots of the same project. In TypeScript add the four camelCase limits to the ZIP limits object. The SDK bounds the UTF-8 intent and the decoded proposal with the proposal limit. The intent requires `messageId`, `transactionId`, `idempotencyKey`, proposal `id`, `origin`, `documents` and `assets`, and permits an optional `description`. Each change specifies its exact member `path` and `operation` (add, remove or replace). Document changes also require `allowedPointers` and `protectedPointers`. The SDK obtains old and new hashes from the supplied snapshots and checks the native inventories and JSON changes. The returned inspection contains the immutable propose envelope in `original`, the bound proposal bytes and both verified inventories. Deliver both inventory records to the recipient or reuse identical retained inventories. The proposal contains an empty recipe list. Transfer missing full blobs on request. The host handles staging and commit. [Example intent](../examples/sdk/score-proposal-intent.json)

`inspectEfficientTransactionRequest` / `inspect_efficient_transaction_request` inspect statusRequest and discard envelopes. Use queryDigest / query_digest to find the exact retained proposal. Only a host-approved discard should invoke the store transition. `makeEfficientProposalStatus` / `make_efficient_proposal_status` serialize a retained wire state with optional reply correlation. The local awaiting-host phase is not serializable, and rejected snapshots require a wire diagnostic code.

`inspectEfficientProposalStatus` / `inspect_efficient_proposal_status` preserve and validate a received status envelope. `advanceEfficientProposalStatus` / `advance_efficient_proposal_status` compare two inspected statuses bound to the same transaction and proposal. They retain the newer view, ignore older responses and identical retransmissions, and reject conflicting content at the same sequence or a transition out of a terminal state.

When constructed with an explicit host namespace, EfficientTransactionStore exports a bounded checkpoint and restores it by matching the expected namespace. Restoration preserves exact proposal identities, idempotency keys, status sequence and terminal state. Previously ready records require fresh preflight and acceptance before returning to ready. Hosts are responsible for storing the checkpoint atomically and loading its latest trusted copy.

`EfficientCommitHost` is a synchronous in-memory reference host for one project and authenticated namespace. It compares decoded musical snapshot members and bindings before commit, requires a host authority/dependency check, and publishes a full result and idempotent receipt in memory. Applied status is terminal. This reference host does not provide crash-durable receipts. The separate commit wire APIs inspect requests and inspect or serialize receipts without applying a proposal.

`inspectEfficientCommitRequest` / `inspect_efficient_commit_request` retain a commit request and its transaction, proposal and idempotency key. The corresponding commit-result inspectors and serializers require the expected result inventory digest. Applied receipts must identify that exact result; unknown receipts must contain an outcome-unknown diagnostic. Receipt handling does not change live state.

EfficientCommitHost checkpoint and restore bundle the retained transactions, receipts and active inventory identity into a bounded storage record. Restore requires the exact active inventory and expected transaction namespace, and checks applied receipt coverage in both directions. Recover returns an explicit unknown result for an absent key. Persist and load the latest trusted checkpoint atomically in the host; the SDK does not write it to disk.

`saveEfficientCheckpoint` / `save_efficient_checkpoint` conditionally publish one joint checkpoint by namespace and previous storage revision. On uncertain acknowledgement they re-read once and accept only a new revision with the exact proposed bytes. Otherwise they report unknown without retrying. A concrete SQLite adapter is available as the optional Node subpath `./storage/sqlite` and as Python `SqliteEfficientCheckpointStorage`.

### SQLite save receipts

TypeScriptとJavaScriptでは、応答が途切れた保存を照合するときに、読み取った改訂番号とバイト列を一組として保持します。バイト列の一致は現在の保存内容を確認するために使います。個別の操作を確認する場合は、その操作IDに対応する保存記録を照合します。

For confirmation of one specific SQLite save, pass an operation ID as the fourth argument to `replace`. SQLite commits the checkpoint and its receipt together. Keep the namespace, previous storage revision, proposed immutable bytes and operation ID for any later receipt lookup.

SQLiteアダプターは確定前に保存記録を読み直します。記録が欠けているか、保存した改訂と一致しない場合は保存をロールバックし、`SDK.INVALID_STRUCTURE` を返します。

If the manager may stop before receiving the result, record the namespace, base storage revision, operation ID and the proposed bytes' exact identity before writing. For receipt lookup, use that retained identity in place of the original bytes. It contains SHA-256 and the full byte length. [Manager restart example](../examples/sdk/daw-extensions/README.md#recover-a-save-after-the-manager-stops)

Call `readSaveReceipt` / `read_save_receipt` with those four values if the reply is lost. A matching receipt returns the original saved revision, even after later saves. An absent receipt leaves the outcome unconfirmed. A different base revision or byte identity for the same committed operation ID reports `SDK.IDEMPOTENCY_CONFLICT`. An exact repeat of a committed operation returns its receipt without writing again. The receipt identifies a past commit. Read the checkpoint separately to obtain the current revision. [Diagram and runnable example](../examples/sdk/daw-extensions/README.md#confirm-a-save-when-the-reply-is-lost)

On the Node.js 22.x line, the default invocation of this optional adapter requires 22.13.0 or later with `node:sqlite` enabled. The Python adapter requires a Python build with `sqlite3`. The documented package runtime targets and the exact runtimes exercised by distribution checks are recorded in [SDK scope](SCOPE.json). [Node.js SQLite module history](https://nodejs.org/download/release/latest-jod/docs/api/sqlite.html)

### Python MIDI session preview

`ostf_sdk.midi_session` exports `Session`, `Snapshot`, `Selection`, `LISTEN` and `EDIT`. Use `Session.prepare` and `Session.validate` to inspect a Tool reply. After user confirmation, `Session.apply` either routes audition events or returns the host's committed snapshot for `Session.undo`. [Signatures, callbacks and limits](python/README.md#midi-session-preview) · [Independent consumers](../examples/sdk/tool-session/README.md#installed-midi-session)

### Optional OSTF Tools discovery draft

The [Python negotiation contract](python/README.md#tools-negotiation) guarantees a fresh dictionary and list or `None` through both `ostf_sdk` and `ostf_sdk.tools`.

The [stable TypeScript negotiation contract](typescript/README.md#tools-negotiation) covers the pure selection function at both import paths. Keep the existing Draft spelling. Discovery, transport and execution retain their own maturity.

`draftVst3ToolDiscoveryId` / `DRAFT_VST3_TOOL_DISCOVERY_ID` identifies the experimental discovery interface. `negotiateDraftTool` / `negotiate_draft_tool` accepts decoded capability declarations and returns the highest shared revision with unique usable operation IDs, or `null` / `None` when either intersection is empty. The adapter supplies the decoded declaration after interface discovery. Native VST3 discovery requires further implementation. [Tools draft](../spec/6.0/OSTF_TOOLS_DRAFT.ja.md)

TypeScript's `DraftVelocityHost` is a single-Take in-memory transaction reference. Call `select(noteIds)`, then `stage(selection, changes)` with `{noteId, before, after}` values. Use `null` for an unspecified original velocity. Call `commit(transaction)` to apply the complete batch, `discard(transaction)` to abandon it, or `undo()` to restore the last committed state. The host owns the handles and rejects stale revisions. Durable storage, project file writes and native plug-in integration require a host adapter.

The C++ draft header declares `IToolDiscovery` and `readToolDescription`. The host supplies the component and validates the returned JSON before negotiation. The C++ test exercises an in-process component mock. [C++ build instructions](cpp/README.md)

`writeDraftCoreNoteVelocities(source, maxByteLength, {trackId, clipId}, selectedNoteIds, changes)` / `write_draft_core_note_velocities(source, max_byte_length, *, track_id, clip_id, selected_note_ids, changes)` prepares standalone Core 5.4.0, 6.0.0-draft.1 or 6.0.0 candidate output for direct Clip notes. Python accepts `DraftVelocityChange(note_id, before, after)`. Both SDKs check the original values, return the original and edited byte sequences and reopen the result. The host supplies the intended base and saves the output. TakeGroup resolution and package pin updates are separate operations.

候補OSTFPの単一Clip編集では TypeScript の末尾引数に `{ candidate: true }`、Python に `candidate=True` を指定します。候補Readerで再度開けるZIPを返します。複数Clipでは同じ候補指定を一括保存APIに渡します。Comp出力の保存にも同じ候補指定を渡します。指定したTake GroupとCompが所有する出力ClipのNoteだけを更新できます。

`writeOstfpNoteVelocities` / `write_ostfp_note_velocities` takes an OSTFP 1.4 archive, its expected full identity, ZIP limits and the same direct Clip selection and changes. The package path accepts a Score with local assets and optional Production 0.7.0 with device-free Track, Audio Track, Bus and Master channels and acyclic output/send routes. Invalid route references or cycles require review with reason `production-routing-invalid`. It refreshes the Score hash, the Production dependency and its Manifest digest when present, and reopens the resulting ZIP before returning its bytes. The same scope accepts Channel and Send mixer automation with unambiguous owners, valid lanes and valid points. Automation, free-text Production notes, and explicitly empty device lists retain their bytes. Production assets with purpose `other` or `audioSource` are preserved if each has an explicit local `productionAsset` binding validated by the package inspector. For an audio source the writer checks the declared sampling fields without decoding the member. Ordinary audio regions on Track or Audio Track channels retain their Tick positions, source frame windows, fades and playback settings. The writer also preserves bounded groups of muted audio Take candidates with an empty Comp list and null active selection. It checks candidate ownership and intervals. It also preserves saved region-mode Comps, including linear transitions with exact source comparisons. Output intervals must exactly cover all source selections and leave silence uncovered. Each output must match its candidate frames, gain and fades. Saved rendered-mode Comps can be preserved with valid output references and separately bound candidate and rendered assets. This path retains the existing audio without regenerating it. Saved finite-Visit overrides are preserved when the plan, Visit, and selected Comp resolve and the Visit intersects the group. A null override remains explicit silence. Live selection policies and saved selection history are preserved after checks of their structure, current candidate references, weights and increasing history sequence. Historical Comp IDs may reference deleted records. Audio Take Group Section anchors must resolve uniquely and intersect the group. Parent Take references must resolve within the group without cycles; origin and rating metadata is preserved after structure and rating-range checks. Saving neither launches playback nor appends history. The audio Take Group validator reports `rendered-output-reuses-source-asset` when a rendered Comp output names a candidate asset from its group. Ambiguous transition assignments or inexact frame, gain or fade comparisons prevent saving. The audio Take Group validator reports `transition-output-coverage` when a region-mode Comp with transitions has gaps or extends beyond its source selections. An output outside transition windows within one source selection is still checked for frame correspondence, gain and fades. Outputs that overlap a window are also compared when the fade directions and declared extensions uniquely identify their left or right candidate. Other purposes or missing bindings require review. Other companion configurations require separate review.

When companion review blocks the write, `OstfpVelocityEditReviewError` retains the `SDK.UNSUPPORTED_FORMAT` diagnostic and adds `reviews` in Manifest order. Each entry contains the document path (`documentPath` / `document_path`), role and review reasons. A retained render in fixed example 05 adds `dsp-retained-render` alongside `dsp-graph`. A blocked write produces no edited package.

`inspectOstfpVelocityEditScope(source, limits)` / `inspect_ostfp_velocity_edit_scope(source, limits)` performs bounded, read-only inspection of OSTFP 1.4. Pass `{ candidate: true }` as the third TypeScript argument or `candidate=True` in Python for candidate OSTFP. It returns the exact archive identity, the Manifest-level `packageReviewRequired` / `package_review_required` flag and the same ordered companion reviews used by the writer. Pass the identity to the write operation. The writer independently checks the selection, original velocity values and current archive bytes.

Use the following shared package inspection before requesting a velocity change, scale addition or note split. It returns the same archive identity, package review flag and per-document reasons as the velocity-specific API. Select the current package reader with the same option as the writer. Use the returned archive identity when staging so the writer can reject a changed project. The writer checks the specific score selection and proposal separately.

```text
TypeScript / JavaScript  inspectOstfpToolsEditScope(source, limits, { candidate: true })
Python                   inspect_ostfp_tools_edit_scope(source, limits, candidate=True)
```

For a host that has collected a proposed edit, a conservative save flow is:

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

Use the host's revision check when persisting the returned archive to handle concurrent changes after `currentBytes` was read.

TypeScript and JavaScript capture the target, selected note IDs, velocity values and ZIP limits when `writeOstfpNoteVelocities` starts. Changes to the caller's objects while the Promise is pending affect a later call.

### Generation Exchange 1.1 project artifacts

`inspectGenerationProjectArtifact(descriptor, source, limits)` / `inspect_generation_project_artifact(descriptor, source, limits)` validates a ProjectArtifact descriptor and checks the complete original OSTFP ZIP identity before bounded package inspection. The result exposes the archive identity and package inspection separately. The URI is inert. `verifyGenerationRequestMember(artifact, path, sha256, byteLength)` / `verify_generation_request_member(artifact, path, sha256, byte_length)` returns the preserved member after its independent exact-byte check. Shape errors use `SDK.INVALID_STRUCTURE`, mismatches use `SDK.STALE_ARTIFACT`. These APIs cover archive and selected member identity. Submit validation and candidate dependency closure are pending.

`inspectGenerationSubmitBinding(message, maxMessageBytes, maxRequestBytes, projectSource, limits, requestPath)` and `inspect_generation_submit_binding` check the decoded Request identity, the inline Request JSON value and the exact selected member in the independently obtained request project. The result preserves the original message and decoded Request bytes. Full Request schema validation, companion selection and dependency closure remain pending.

`inspectGenerationCandidateBinding` / `inspect_generation_candidate_binding` correlates a publication with a verified Submit and expected job ID, checks the result archive and stored Candidate/Request, and returns the original publication, result archive inspection, sequence and both stored context byte sequences. Sequence progression, nested snapshot closure and adoption remain separate operations.

Candidate binding also exposes `baseContext` and `outputContext` (`base_context`, `output_context` in Python) as bounded OSTFP inspections. It verifies the nested Score and optional Production pins, rejects native generation/reproducibility companions, and rejects unresolved known musical resource uses, external assets and required opaque documents. Output selections, history-only opaque data and full transitive closure still require validation.

Candidate binding reports `outputSelections` and `missingRequiredOutputIds` (`output_selections`, `missing_required_output_ids` in Python). Selection status describes resolution of whole-project or pure JSON Pointer selections in the output context. Required IDs are reported missing when no candidate output names them. Coverage and acceptance require additional checks.

Candidate binding exposes `activeContextStatus` (`active_context_status` in Python). The comparison covers the Score, Production, Expression and Portable DSP descriptors and direct logical asset bindings; it reports `match`, `mismatch` or `unsupported`. It does not establish transitive closure or eligibility for adoption.

Submit binding resolves the stored Request, selected capability/offer and base context and exposes `baseContext` and `activeContextStatus`. Candidate binding also exposes `baseContextStatus`, the scoped musical-state comparison against the Submit base. Python uses snake_case names.

The output selection evidence includes `coverageStatus` (`coverage_status` in Python). `corroborated` covers a complete claim with matching granularity, no gaps and equal resolved selector sets for the selection, universe and covered union. Other claims are `unverified`. This evidence does not represent musical quality or acceptance.

Output selection evidence includes `entities`. Core Track and Section references without an owner resolve only when the corresponding ID is unique in the pinned Score collection. Missing/ambiguous references are unresolved; other entity types or owner scopes are unsupported. Coverage can corroborate equal resolved mixtures of pointers and supported entities.

Output selection evidence includes `ranges`. Positive source-tick intervals are checked against the declared Timeline duration. Performance-tick intervals must fit inside the named Visit on the global ordinal-projected plan clock. Frame domains and point anchors remain unsupported.

Source-frame ranges support bound RIFF/WAVE integer PCM audioSource assets with format tag 1, one or two channels and 8/16/24/32 bits per sample. The SDK derives the frame extent from chunk sizes and block alignment and checks the Production declaration. This operation does not decode or render sample values. Other formats and point anchors remain unsupported.

Submit exposes `scopeAnchors` (`scope_anchors` in Python) with evidence for zero-length scope entries. Source ticks, performance ticks and supported integer PCM WAV frame offsets are resolved only in a writable insert/continue target bound to the base context and within its coordinate boundary. The final frame boundary is supported as a point. Zero-length Candidate outputs remain unresolved.

The Core and Production entity registries are supported for Candidate output selection evidence. Nested Core references require the registered owner; duplicate entity IDs remain unresolved. Production references use the stored companion in the same context. The Model, Notation and Audio domains remain unsupported.

Candidate selection evidence also resolves the registered Model, Notation and Audio entity types in their 1.0.0 bound profiles. Notation uses a shared ID namespace and an optional notation document owner. Audio operation identity is scoped to its edit plan. Resolution establishes presence and owner agreement; transitive dependencies and execution are separate.

Submit and Candidate expose `resourceBindings` (`resource_bindings` in Python) for supported explicit Generation resource fields. Each finding gives its JSON Pointer and ID, reports bound, unbound or undeclared, and exposes immutable bytes for bound entries. The result covers direct references and their Manifest binding.

Resource bindings include constraint parameters, continuity state, and the selected engine's configuration and environment. The `source` field identifies the root of each pointer as `request`, `candidate` or `companion`.

Candidate selections expose `audioDependencies` (`audio_dependencies` in Python) for traversed registered Audio Model links. Findings identify the source, field, target and resolution status, including owning Edit Plan IDs for operations. Traversal includes selected operations and registered nested source and asset links. Snapshot lookup is local and repeated scoped nodes are visited once. Evidence links and cross-profile dependencies remain incomplete.

Output selections expose `scoreDependencies` (`score_dependencies` in Python) for supported Model and Notation links. Each entry identifies the source, field, optional array index, and typed target resolution. A repeated Model or Notation node is traversed once per output. The findings cover registered fields implemented by the SDK.

Score dependency evidence also follows registered nested Notation fields. The field names include the nested location, such as `grace.anchorEventId` and `harmony.coreRefs`.

Audio dependency findings include `targetDomain` (`target_domain` in Python). Audio Object `relatedEntities` and `musicalObjectId` resolve against the same output context. Resolved Model and Notation links contribute to score dependency findings.

Audio dependency evidence also compares declared Source, Render input, Render Score and engine configuration SHA-256 pins with Manifest-bound identities. Findings can carry expected and actual SHA-256 values and return `digest-mismatch` on disagreement. No waveform analysis or reconstruction measurement is performed.

Supported Score and Audio dependency links are traversed in both directions. Visited identifiers and owning operation IDs are retained per output throughout traversal, so cross-profile cycles terminate and findings keep the source edge.

`validateGenerationCandidate(binding)` / `validate_generation_candidate(binding)` returns local diagnostics from the inspected candidate. They include missing required outputs, context projection issues, resource bindings, output selection and coverage findings, and unresolved dependencies. The [stable diagnostic contract](../examples/sdk/generation-validation/README.md#validation) fixes code, severity, owner, order and zero-based evidence references. Evidence indices address the corresponding stored findings. A diagnostic-free result is scoped to these checks and grants no adoption.

`inspectGenerationSubmission` / `inspect_generation_submission` correlates a submission response to its inspected Submit. `inspectGenerationJobState` / `inspect_generation_job_state` compares a complete state with the retained current snapshot, returning advanced, stale or replayed and preserving bytes. Candidate artifact corroboration and historical sequence conflict tracking remain pending.

`correlateGenerationCandidate` / `correlate_generation_candidate` compares an inspected candidate with a retained Job State. It returns listed or awaiting-job-state, and detects job, exact Request and publication conflicts. A prior delivery of the same candidate can be supplied for immutable Candidate value and result archive checks.

`inspectGenerationStatusReply` / `inspect_generation_status_reply` correlates a Status Request and Job State reply, preserving the original request and received snapshot. Job snapshots expose optional validated progress; successive supplied records in the same phase must maintain unit and total and cannot decrease completed units.

`inspectGenerationCancellationReply` / `inspect_generation_cancellation_reply` correlates Cancel and Cancellation. It preserves the request and received snapshot, validates requested, already-terminal and denied, and uses the same advancement, stale and replay rules as Job State.

`inspectGenerationJobHistory` / `inspect_generation_job_history` validates retained snapshots in sequence order, collapses equal redeliveries, checks phase history and correlates supplied publications. It reports current candidate IDs without supplied publication evidence and preserves the retained original envelopes.

`inspectGenerationCapabilities` / `inspect_generation_capabilities` retains and correlates discovery envelopes. `correlateGenerationOffer` / `correlate_generation_offer` compares the advertised capability with the frozen Submit and checks the selected offer's operation, mode and count. Filtered omissions are unconfirmed. Advertising is separate from job acceptance.

`compareDraftVisitDurationLimit` / `compare_draft_visit_duration_limit` explicitly selects the draft decimal comparison. Supply the original OSTF 5.4.0, 6.0.0-draft.1 or candidate 6.0.0 Score JSON bytes and the original JSON bytes of a selected Offer object containing `maxDurationSeconds`. The byte ceiling applies separately to both documents. The selected half-open range must lie inside a single finite Visit. Its start is on the plan-wide Performance Tick axis and includes the lengths of preceding Visits in ordinal order. When Score omits `timeline.duration`, the finite Visit source ranges define the comparison window. A declared duration must be valid and bound the source ranges. When a Visit selects several Sections, the comparison uses the authored `sourceSectionIds` order and applies the source tempo independently in each Section. The result is `within-limit` or `incompatible`. This API evaluates duration only. Discovery, capability identity and Submit corroboration use the Generation Exchange inspection APIs above.

`compareCandidateSourceDurationLimit(scoreBytes, offerBytes, maxDocumentBytes, { startTick, durationTicks })` and `compare_candidate_source_duration_limit(score_bytes, offer_bytes, max_document_bytes, *, start_tick, duration_ticks)` use the candidate 6.0.0 Score's Source Tick axis. A positive-length half-open range must fit its explicit `timeline.duration`. BPM changes within that range split the exact decimal sum. A missing bound or missing effective tempo yields `SDK.UNRESOLVED_RESOURCE`. The 128-interval and 2048-bit arithmetic bounds also apply to Source Tick ranges.

`await compareCandidateFrameDurationLimit(archiveBytes, limits, offerBytes, maxDocumentBytes, { assetId, startFrame, frameCount })` and `compare_candidate_frame_duration_limit(archive_bytes, limits, offer_bytes, max_document_bytes, *, asset_id, start_frame, frame_count)` use the clock of a candidate OSTFP 2.0.0 Production asset. Pass its document-local ID and a nonempty half-open range. The package reader checks the binding and digest. The RIFF/WAVE reader checks frame count, channels and sample rate against the Production declaration. The comparison uses the reduced ratio of frame count to source sample rate and the literal decimal limit. An unresolved ID, conflicting PCM metadata or out-of-range endpoint yields `SDK.UNRESOLVED_RESOURCE`. Unsupported audio encoding yields `SDK.UNSUPPORTED_FORMAT`. Package inspection errors propagate.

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

Other Score formats or versions raise `SDK.UNSUPPORTED_FORMAT`. An unresolved Visit range or missing starting tempo raises `SDK.UNRESOLVED_RESOURCE`. A missing or invalid limit raises `SDK.INVALID_STRUCTURE`. Exceeding the byte or interval count limit raises `SDK.RESOURCE_LIMIT`, and exceeding the exact arithmetic limit raises `SDK.NUMBER_RANGE`. Use the original numeric tokens to preserve their decimal meanings.

`inspectGenerationDiagnostic` / `inspect_generation_diagnostic` reads a Generation Exchange diagnostic notice. `inspectGenerationClientJob` / `inspect_generation_client_job` returns reconciled history and supplied diagnostic notices while preserving original bytes. A notice without a job ID remains unscoped to any job, and state advancements require supplied snapshots.

Offer correlation includes JSON Pointer findings for mismatching conditioning kinds, output kinds, granularity, exact audio formats, edit methods and feature versions, and constraint kinds. Required findings yield `incompatible`; preferences remain visible independently. This checks declared features, not fulfillment by an engine.

Offer correlation returns `resourceIds` (`resource_ids` in Python) for advertised engine configuration and environment resources bound in the frozen Submit. Discovery rejects missing referenced descriptors. Correlation compares kind, media type, digest and byte length, allowing different locators for the same identity.

Offer findings distinguish incompatible from unconfirmed declarations. Language uses an explicit case-insensitive tag match. Duration comparison supports existing whole-project, single source-tick, finite Visit and bound integer PCM WAV frame scopes with sufficient timing evidence. Custom constraint support by kind leaves a named feature unconfirmed.

`GenerationSubmissionLedger` registers host-approved Submit bindings for an authenticated requester. It returns local acceptance, replay or conflict decisions using the original Request and request archive identities. Its in-memory state must not be used to represent a durable namespace after state loss.

The submission ledger exposes `checkpoint`, `restore`, `expire` and `markStateLost` (Python `mark_state_lost`). Checkpoint bytes contain namespace, fingerprints, aliases, expiry markers and the state-loss flag. The host supplies durable storage and recovery; this checkpoint alone does not include job snapshots or candidate bytes.

`saveGenerationProviderCheckpoint` / `save_generation_provider_checkpoint` verifies and publishes a single revisioned record containing the ledger and all active job evidence. `restoreGenerationProviderCheckpoint` / `restore_generation_provider_checkpoint` rechecks exact source messages and ZIPs and rejects missing listed publications. Replacement also checks monotonic history, retained identities, immutable publications and expiry against the exact expected durable revision.

`commitGenerationProviderSubmit` / `commit_generation_provider_submit` registers an approved Submit against an expected storage revision and returns an acceptance or replay envelope only after a confirmed write. Rejections carry a wire response without a new job. Conflict and unknown results carry no response. An absent revision is for an explicitly new storage namespace.

`commitGenerationProviderCandidate` / `commit_generation_provider_candidate` commits a candidate and the next running Job State in one expected revision. An immutable previously published candidate can be replayed. A fresh publication returns wire bytes only after the write is confirmed.

`respondGenerationProviderJob` / `respond_generation_provider_job` handles Status Request and Cancel for the requester authenticated by the host. It serves retained state, diagnoses ahead cursors, and commits the first permitted cancellation request before acknowledging it. A repeated request keeps its sequence.

`commitGenerationProviderJobState` / `commit_generation_provider_job_state` validates and commits a trusted worker's next complete snapshot. It preserves existing cancellation and candidate membership, rejects no-op increments and terminal rewrites, and exposes the original Job State only for confirmed writes or equivalent replay.

Status reply inspection exposes `replyBinding` (`reply_binding` in Python). A supplied matching reply ID gives `message-id`; an omitted reply ID gives `job-and-cursor` after job, Request digest and cursor checks. A supplied mismatching ID is rejected.

`inspectOstfpMigrationSource` / `inspect_ostfp_migration_source` retains the exact ZIP and its identity, physical member paths, profile and asset declarations, and migration blockers. It labels supported Manifest 1.4.0 / Score 5.4.0 member-binding evidence separately from declared-only inventories. This API produces no target-format artifact.

`planNativeOstfpMigration` / `plan_native_ostfp_migration` accepts that inspection report and returns draft-1 eligibility, the original archive, its history identity, both proposed target versions and any blockers. For example, baseline example 10 produces `draft-companion-unsupported` for each additional Manifest document. Eligibility applies only to the draft planner and produces no converted bytes.

`matchesMigrationHistoryMember` / `matches_migration_history_member` compares a bounded `ByteSequence` with an expected identity using SHA-256 and byte length. TypeScript returns a promise. Manifest structure, path collisions and history references require separate validation.

`validateNativeOstfpHistory` / `validate_native_ostfp_history` takes a parsed draft-1 Manifest, a bounded map of ZIP member names to bytes, and previously resolved active member paths. It returns validated history entries and the optional source ID. It checks reserved names, Unicode collision keys, exact member identities, and the source reference to a `project` entry. The caller supplies the ZIP and active Manifest validation. The API does not open embedded projects.

`inspectNativeOstfpDraft` / `inspect_native_ostfp_draft` combines those checks with bounded ZIP inspection, draft Core metadata inspection, and inherited local asset and binding checks. It accepts supported Production `0.8.0-draft.1`, Expression and Portable DSP `1.1.0-draft.1` companions. Migration updates the Score pin, any Production pin, and the Manifest descriptor for each. The inspection retains exact outer, Score and history bytes and exposes the history report.

`migrateOstfpToNativeDraft` / `migrate_ostfp_to_native_draft` accepts original 5.4 package bytes and OSTFP limits. It checks eligibility and Score Song references, preserves local asset bytes, saves the original ZIP in history, and reopens the stored ZIP32 output. It returns the plan, exact output bytes and identity, and a draft inspection. Use the planner to obtain individual blockers and their locations before requesting migration.

Baseline DSP examples 04 and 05 exercise this API with an optional authored example document carried byte-for-byte. Example 05 also preserves the selected retained-audio association and resolves the same audio bytes after migration.

Baseline Expression example 03 preserves authored proposal and conflict reports. The migration checks Interpretation, Mapping and Lane references while leaving the Score's musical values and report content intact.

`inspectDraftHistoryProject` / `inspect_draft_history_project` takes an inspected draft package, one history ID and independent ZIP limits. For a historical OSTFP 1.4.0 project, it returns the history entry, baseline migration-source inventory and Generative Music or Reproducibility profile declarations. Access document bytes and asset bindings through the returned historical inspection when available. This operation does not replay requests, adopt candidates, or reissue evidence.

`authorDraftEvidence` / `author_draft_evidence` takes draft OSTFP bytes, ZIP limits, a new ID, a kind and optionally a project history ID. It returns a JSON-compatible external binding containing the current package and Score identities, and the separate historical identity when requested. A `reproducibility-claim` starts with `assertion: "unknown"`.

`attachDraftPackageEvidence` / `attach_draft_package_evidence` adds a generation context or an unknown reproducibility claim as an OSTFP member and reopens the result. The embedded subject is checked against the current Manifest after removing the two evidence descriptors. Set other active documents, assets and bindings before adding embedded evidence.

`replaceDraftPackageTitleAndReissueEvidence` / `replace_draft_package_title_and_reissue_evidence` changes only the Manifest title and the embedded evidence affected by it. Provide one new, unique document ID per existing evidence role. The result includes the original ZIP, reopened output ZIP, old evidence bytes and each replacement identity.

`replaceDraftScoreTitleAndReissueEvidence` / `replace_draft_score_title_and_reissue_evidence` instead edits `song.title`, updates supported companion pins and reissues affected evidence. It reports the rebound paths. Supply an empty ID mapping when the package has no embedded evidence. An active session or evidence-bearing companion requiring separate review blocks the operation.

`setDraftScoreSubtitleAndReissueEvidence` / `set_draft_score_subtitle_and_reissue_evidence` accepts the same arguments as the title editor, with a subtitle string or null / None. A string adds or replaces the subtitle and null / None removes it. Score title and subtitle edits preserve an Audio Model without stored renders. For packages with stored renders, the Manifest title editor keeps Score and Production bytes and render evidence intact. It also accepts an empty ID mapping when there is no embedded evidence.

For Score title or subtitle edits with eligible stored renders, explicitly pass `{ reissueAudioRenders: true }` in TypeScript or `reissue_audio_renders=True` in Python. The result's `renderHistoryId` identifies the exact pre-edit draft OSTFP. New render records link to that history and retain the output bytes. Use `inspectDraftHistorySnapshot(view, historyId, limits)` / `inspect_draft_history_snapshot(view, history_id, limits)` to open it with separate ZIP limits.

`verifyDraftAudioRenderScoreEdit(view, renderId, historyLimits)` / `verify_draft_audio_render_score_edit(view, render_id, history_limits)` verifies a selected Score metadata reissue against its pre-edit snapshot. It returns the render IDs and the historical and output byte identities. `validateDraftAudioRenderScoreEdits(source, limits, historyLimits)` / `validate_draft_audio_render_score_edits(source, limits, history_limits)` audits the declared reissues with a single bounded history read and reports member paths and JSON Pointers. These APIs audit one edit step.

`inspectDraftAudioRenderProvenance(view, renderId, limits)` / `inspect_draft_audio_render_provenance(view, render_id, limits)` follows the selected render through successive Score edits and migration. Supply per-history ZIP limits plus aggregate hop, archive-byte and expanded-byte limits. The result reports verified hops, history byte usage, and a status of `baseline`, `unlinked` or `incomplete`. An incomplete result includes the failing hop index, render ID and diagnostic location. Cumulative archive bytes count admitted history ZIPs, and cumulative expanded bytes count opened history member bytes. The already-open starting package is outside these history budgets.

`verifyDraftEvidence` / `verify_draft_evidence` takes the draft package bytes, ZIP limits, received UTF-8 evidence bytes and an independent evidence byte limit. It returns the exact received document and the binding regenerated from the package. A mismatched package, Score, history identity or assertion fails verification.

`authorDraftGenerationRequest` / `author_draft_generation_request` accepts draft package bytes, exact generation-context JSON, document limits, a new request ID, an instruction and one Core Track with a half-open Score Tick interval. `verifyDraftGenerationRequest` / `verify_draft_generation_request` returns the exact received request bytes and verified binding. Changing the context bytes or clock causes verification to fail.

`authorDraftGenerationOutcome` / `author_draft_generation_outcome` binds a verified request to a distinct output package and context. `verifyDraftGenerationOutcome` / `verify_draft_generation_outcome` returns the received outcome bytes and the recomputed binding. The APIs require both package/context pairs and the exact request bytes. Their verification scope is artifact identity. Edit-scope verification and adoption require separate operations.

`verifyDraftGenerationNoteScope` / `verify_draft_generation_note_scope` verifies the bound outcome and then checks Score-only differences. It reports added, removed and updated simple Notes within the requested Track and Tick interval. A Note spanning `[320,560)` is rejected with a `[0,480)` request. The result does not validate differences in other package members or adopt the candidate.

`verifyDraftGenerationPackageScope` / `verify_draft_generation_package_scope` also checks the package member set, Manifest values, exact companion digest rebinding, and unchanged member identities. It returns the Note changes, rebound paths, outcome bytes, and exact base and candidate identities for a subsequent conditional adoption operation.

`initializeDraftAdoption` / `initialize_draft_adoption` inserts the inspected current project only into an unused checkpoint namespace. `readDraftAdoption` / `read_draft_adoption` returns the current ZIP and adoption receipts. `adoptDraftGenerationCandidate` / `adopt_draft_generation_candidate` takes a stable adoption ID, the same inputs as the package-scope verifier and a bounded checkpoint store. It atomically publishes the ZIP and receipt, replays an identical prior receipt, or reports `conflict` or `unknown`. The existing SQLite checkpoint adapters can provide the store.

The [draft adoption example](../examples/sdk/draft-adoption.md) creates a checkpoint with TypeScript and replays the same adoption from Python using the emitted ZIP and JSON bytes.

`authorDraftSessionSnapshot` / `author_draft_session_snapshot` authors a prepared revision-zero snapshot from a draft OSTFP, an authority participant ID, a finite Performance Plan and a selected Visit. `verifyDraftSessionSnapshot` / `verify_draft_session_snapshot` validates the Score and Visit bindings and retains the received snapshot bytes. The verification result includes visitSegments (Python: visit_segments), ordered by Visit ordinal. Each row lists the Visit ID and all source and performance start ticks and segment durations, in authored source order. Snapshot and event wire fields are unchanged. The APIs do not start playback or authenticate participants.

Read `anchor` for the selected Visit's starting position. Use `visitSegments` or `visit_segments` to map a Tick in the performance clock back to the Score, including after a jump between Sections. A segment covers the half-open interval from `performanceStartTick` through `performanceStartTick + durationTicks` (exclusive). For a Tick within the segment, add its offset from `performanceStartTick` to `sourceStartTick`.

For standalone Score bytes, use `inspectScorePerformancePlanRoute(source, maxBytes, planId)` or `inspect_score_performance_plan_route(source, max_bytes, plan_id)`. The result includes the plan ID, default realization, Visit starts, all projected segments and `visitParts`. Both entry points support Core 5.4.0 and candidate Core 6.0.0. Each Part list follows the authored order within its Visit. A role override may replace only timed `playingRole` Directions on the same Track that intersect a Visit source segment. The query preserves omitted and explicitly empty replacement lists.

On a verified 5.4 or candidate OSTFP inspection, call `inspectPerformancePlanRoute(planId)` or `inspect_performance_plan_route(plan_id)` for the same report on the verified Score member. The containing package remains unchanged. The caller does not need to supply Production or a prepared session.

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

`attachDraftSessionSnapshot` / `attach_draft_session_snapshot` appends one prepared snapshot descriptor and exact snapshot member to a draft OSTFP. Supply a new document ID and unused ZIP path such as `session/prepared.json`. The function returns the revised ZIP after reopening it and revalidating the embedded snapshot.

The native draft package reader checks the inherited Production, Expression and DSP root and Score pin field sets. It also requires a nonempty Production channel array and document IDs for Expression and DSP.

Native draft Core reading checks the Timeline field set, section Tick bounds, tempo range, meter values and additive beat-group sums. The package reader also checks Production channel and send fields and resolves Core Track bindings for track channels. These checks apply to standalone and packaged draft Scores through the shared Core reader.

The draft Core reader also checks basic Track, Clip and Note fields, exclusive pitch/Sound Slot selection, Sound Slot references and Note MIDI ranges. Negative Clip-local Note and MIDI-event onsets are retained when their absolute Score onsets are nonnegative. The reader checks logical MIDI buses, lyric and Voice ownership, phoneme and curve targets, and lyric, vocal and chorus declarations. Full MIDI message validation and vocal curve evaluation remain separate.

The draft readers also check Notation ownership and selected cross-references, and the Interchange source graph and resource digests. Packaged retained sources and opaque fragments require exact Core resource bindings. Reading does not fetch referenced URIs or evaluate source locators.

Mapped or estimated Interchange targets and Notation layout targets are resolved by domain, type, ID and applicable owner. Standalone inspection defers Production entities to the packaged reader. Notation event-edge and exact rational measure anchors are checked without unfolding playback or editing Score notes.

The draft reader also checks Notation event extent and grace-anchor cycles, and resolves proposed or confirmed Musical Model Relation endpoints. Clock ownership, PPQ, sample rate, finite-plan occurrences and strictly increasing reduced rational Time Map anchors are checked. Rejected, stale and conflicted relations retain their original bytes. Inspection does not evaluate or extrapolate Time Maps.

For OSTFP 5.4 use validateOstfpAudioModel(source, limits) or validate_ostfp_audio_model(source, limits). The result scope is ostfp-5.4-audio-model. Additional valid Render source pins may accompany the required dependency closure. Pin digest mismatches use SDK.STALE_ARTIFACT. Some prototype inspection limits, including delta layouts outside the supported pairing, use SDK.UNSUPPORTED_FORMAT. An empty list means the implemented checks produced no findings. See the [OSTFP Audio Model example](../examples/sdk/ostfp-audio-model.md).

The draft package reader checks the Audio Model source, object, waveform, curve, STFT mask and opaque representation subset. It compares source SHA-256 with bound Production assets and checks frame and channel ranges. The underlying exact audio asset remains available through `resolveResource`. Use validateDraftAudioModel(source, limits) or validate_draft_audio_model(source, limits) to report Audio Model findings with Production member paths and JSON Pointers. For Core 6.0.0 in candidate OSTFP 2.0.0, use `validateCandidateAudioModel(source, limits)` or `validate_candidate_audio_model(source, limits)`. STFT payload findings point to the representation’s `assetId` for a mask or `stft/windowAssetId` for a window. The validator collects independent proxy, decomposition and edit operation failures. An invalid source, analysis, object, representation or edit operation defers checks on dependent renders. The validator continues checking independent renders. Each entry in deferredRenders (deferred_renders in Python) identifies the deferred render and carries the first blocking diagnostic in blockedBy (blocked_by). Direct render failures appear in diagnostics. Other package inspection errors raise SDK errors. Analysis ranges, hypothesis choices, estimated object links, typed related entities and object lineage are inspected. Audio operations resolve within their named edit plan. Cyclic or missing object, analysis or edit-plan predecessors defer dependent renders. Supersession links preserve historical identities and leave the active plan input declarations explicit. Ready plans support validation of gain, pitch-shift, formant-shift, reverse, time-warp, replace, pitch-curve, gain-curve, spectral-mask and engine-operation declarations. The reader preserves processor declarations and action-specific requirements and checks retained parameter and engine configuration pins. An unsupported read requirement is accepted only under the preserve policy. It checks curve source and units, STFT tensor dimensions, payload bytes, coefficient bounds and the corresponding render data pins. The reader validates target hypotheses, warp anchors, replacement sample rates and retained source dependencies. Unresolved plans preserve expressly listed missing object IDs. Renders of unresolved plans require muted ordinary output regions without region mute automation. Active saved replacement outputs require silent covered regions and complete, bound output selection. Delta outputs require a matching native original on the declared sample grid, unity output gain and no output fading. Playback and Performance Visit inspection recheck render selection at the requested Tick. Signal summation and whole-Visit verification remain pending. A render record is checked against the current Score, the plan's audio input dependencies and Production regions. The reader checks the bindings and declared hashes of locally referenced engine configurations. Render dataInputs must pin configurations used by the render engine and by analyses referenced by its plan. The reader checks declared affine proxy coordinates, direct parent lineage and channel matrix dimensions. A render consuming the analysis must pin both sources. Decomposition inspection covers interpretation and waveform references, sample rates, selected-channel matrices, residual uniqueness, producer reconstruction evidence and bound nonlinear process assets. Draft migration supports baseline Audio Model documents with no stored renders when the prototype checks pass. It preserves Audio Model tokens, bound assets and the exact source ZIP. Stored renders require review by default. Pass { reissueAudioRenders: true } in TypeScript or reissue_audio_renders=True in Python to request reissuance of compatible records. New render records bind the draft Score, declare stored-output-only and reference the original record in the exact historical ZIP. Use verifyDraftAudioRenderMigration(view, renderId, historyLimits) or verify_draft_audio_render_migration(view, render_id, history_limits) to check a selected reissue against the exact migration source. The verifier compares the migration output Score and Production identities and the checked Production bindings. It returns the old and new render IDs plus history and output byte identities. Use validateDraftAudioRenderMigrations(source, limits, historyLimits) or validate_draft_audio_render_migrations(source, limits, history_limits) to audit all declared reissues in one call. The result lists verified records and diagnostics with member paths and JSON Pointers. Structural errors opening the active OSTFP raise an SDK error. Measuring reconstruction against decoded PCM, proxy processing, operation execution and playback remain pending.

`evaluateDraftCoreTimeMap` / `evaluate_draft_core_time_map` and `evaluateDraftOstfpTimeMap` / `evaluate_draft_ostfp_time_map` evaluate an explicitly selected valid map using a reduced rational input. They return source and target Clock IDs and an exact coordinate as a TypeScript `bigint` pair or Python `Fraction`. Both endpoints are inclusive. Stale maps and out-of-range coordinates are refused. Evaluate maps involving audio clocks with the package API.

`verifyDraftSessionLifecycle` / `verify_draft_session_lifecycle` verifies a prepared snapshot followed by bounded start, ordered Visit change and stop events. It requires the caller-authenticated authority ID, verifies exact predecessor bytes and uses the finite plan for each position. A Visit change may target any later Visit of the pinned plan and uses its exact start anchor, one clock ID and increasing UTC anchors. Exact retries of accepted event bytes are idempotent, including after stop. Reusing an accepted ID with different bytes returns `SDK.IDEMPOTENCY_CONFLICT`. The result contains the derived state and each accepted original event once, in acceptance order. Count and byte limits apply to all supplied events, including retries.

Snapshot authoring accepts an optional `participants` roster. With a pinned roster, `assignmentChanged` replaces one declared participant's complete `assignedTrackIds` in prepared or playing state. It carries no position or Visit field. The lifecycle result includes the updated roster. Prepared baseline projection requires the same initial roster when the draft snapshot declared one.

`inspectNativeCoreDraft` / `inspect_native_core_draft` checks draft-1 Core metadata and Song references and retains exact input bytes. `migrateCoreToNativeDraft` / `migrate_core_to_native_draft` accepts bounded standalone 5.4.0 Core with verified Song references and an empty resource list. The result contains both exact byte sequences, their SHA-256 and byte lengths, and the reopened draft inspection. For example, converting a standalone Score with an opaque `extensions` value preserves that value and its original encoding.

`inspectCoreMigrationSource` / `inspect_core_migration_source` preserves standalone Core bytes, identifies the declared version, and reports resource declarations and blockers. Supported 5.4.0 inputs receive metadata inspection and scoped Song reference validation. Resource locators are retained without resolving or fetching them.

### Saved Audio Model selection across a finite Visit

On a draft OSTFP view, call validateVisitAudioModel(planId, visitId, maxChecks, maxIntervals) or validate_visit_audio_model(plan_id, visit_id, max_checks, max_intervals). The result gives the checked interval count and the exclusive Visit end Tick as named fields in TypeScript and a tuple in Python. The check uses Visit segment boundaries and the start and end of participating regions. maxChecks applies to boundary comparisons and each underlying Visit inspection. The interval cap limits point evaluations. Participant step mute points contribute interval boundaries. An active Render with a participant mute lane fails the selection check. A selection conflict raises AudioModelPlaybackError, an SDK.INVALID_STRUCTURE error with reason selection-conflict, unresolved-plan or participant-mute-automation. It includes renderId, editPlanId, sourceTick and interval in TypeScript and the corresponding snake_case fields in Python. In Python interval is (plan_id, visit_id, start_tick, end_tick). Direct point inspection reports the same finding without an interval. The check covers saved selection and resource availability. See the [Visit example](../examples/sdk/ostfp-audio-model.md).

### Standalone draft Core to 5.4

Call projectDraftCoreToBaseline(source, maxByteLength) or project_draft_core_to_baseline(source, max_byte_length). The output is a bounded Core 5.4 candidate accepted by the existing forward migration checks and able to reproduce the draft input byte for byte. The result includes both artifact identities and an inspection of the 5.4 output. An unreproducible draft raises SDK.UNSUPPORTED_FORMAT.

### Draft OSTFP to 5.4

Use projectDraftOstfpToBaseline(source, limits) or project_draft_ostfp_to_baseline(source, limits). Supported companions are Production, Expression, Portable DSP and the authored DSP supplement. Assets retain exact bytes. The result includes original and output artifact identities, baseline inspection and omittedHistoryIds (omitted_history_ids). Eligible saved Audio Model Renders are reissued with a new ID, baseline Score pin and stored-output-only. The org.ostf.render-baseline-projection extension identifies the exact source draft, Production member, prior Render and prior Score digest. Draft evidence and Renders with unknown extensions or non-ready plans raise SDK.UNSUPPORTED_FORMAT. See the [projection example](../examples/sdk/draft-core-baseline-projection.md).

Use verifyBaselineAudioRenderProjection(baselineBytes, baselineLimits, renderId, draftBytes, draftLimits) or verify_baseline_audio_render_projection(baseline_bytes, baseline_limits, render_id, draft_bytes, draft_limits) to replay a selected Render projection. The replay compares all baseline member identities and the Manifest, regardless of ZIP member order. The result includes both ZIP identities and both Render IDs. Member differences raise SDK.STALE_ARTIFACT with the affected member path. For a candidate OSTFP source, pass candidateSource: true (TypeScript) or candidate_source=True (Python) to the single-Render verifier or the batch validator. For embedded evidence, also pass the projection evidence byte limit.

Use validateBaselineAudioRenderProjections(baselineBytes, baselineLimits, draftBytes, draftLimits) or validate_baseline_audio_render_projections(baseline_bytes, baseline_limits, draft_bytes, draft_limits) to audit all projection declarations against one supplied draft ZIP. Results include verified records and diagnostics. Replay and member comparison are shared. A package mismatch prevents verification of its Render records.

Use inspectDraftOstfpBaselineCompanions(source, limits) or inspect_draft_ostfp_baseline_companions(source, limits) before projection to list unsupported active companion roles. Each blocker includes code, role, version, member path and Manifest pointer. An empty list indicates that companion roles passed this check. The writer still checks the rest of the projection.

Use extractDraftOstfpBaselineBlockedCompanions(source, limits, maxExtractedBytes) or extract_draft_ostfp_baseline_blocked_companions(source, limits, max_extracted_bytes) to retain blocked member bytes with the source ZIP identity and each member identity. The aggregate extracted member byte limit is separate from the ZIP limits. A limit failure raises SDK.RESOURCE_LIMIT. The result represents archival extraction.

Use authorBaselinePreparedSession(source, limits, snapshot, baselineScore, participants, maxDocumentBytes) or author_baseline_prepared_session(source, limits, snapshot, baseline_score, participants, max_document_bytes) to produce a standalone Distributed 0.7 prepared snapshot. Participant records use participantId, kind and assignedTrackIds. Include the draft authority and use Track IDs from the exact projected Score. The result retains input identities and the source Visit anchor separately from the positionless output. To package the reissued snapshot during baseline projection, pass { preparedSession: { participants, maxDocumentBytes } } in TypeScript or prepared_session=BaselinePreparedSessionProjection(participants, max_document_bytes) in Python. This requires an attached draft prepared session. The projection result includes the reissued session and its source anchor.

`projectDraftSessionLifecycleToBaseline` / `project_draft_session_lifecycle_to_baseline` accepts the draft package, limits, pinned participant snapshot, event sequence, exact projected Score, document limit, authenticated authority, new session ID, and evidence records. Supply `{eventId, uncertaintyMs}` for start and Visit changes, and `{eventId, effectivePerformanceTick}` for assignment and stop. Each accepted event yields its original bytes and a separate 0.7 record. Exact retries yield one output event. Missing evidence fails with `SDK.UNRESOLVED_RESOURCE`; evidence for unknown events is invalid.

`inspectBaselineSessionStateEvent` / `inspect_baseline_session_state_event` checks the fixed 0.7 state-event envelope and payload against the exact Score, trusted authority snapshot, authenticated authority ID, and host's current revision. Timestamp inspection supports RFC 3339 calendar times with offsets and ordinary seconds. For replay, the host may supply the original event bytes looked up under the same session and event ID in its accepted-event log. After authentication and pin checks, equal JSON values return `replayed: true`, the unchanged current revision and both event byte sequences. Different JSON content under the accepted ID returns `SDK.IDEMPOTENCY_CONFLICT`. The caller owns state application and durable storage.

`verifyBaselineSessionStateHistory` / `verify_baseline_session_state_history` takes exact Score bytes, a trusted positionless prepared snapshot, ordered received events, limits, a per-document byte cap, and the authenticated authority ID. It derives lifecycle state, revision, last known position, and Track assignments. It returns the original snapshot, Score and first accepted bytes of each event, in acceptance order. An equivalent replay can follow stop. New state events after stop, backward Visit changes and clock-domain changes are rejected. The function applies no changes to the supplied state or external storage.

`initializeBaselineSessionHistory`, `readBaselineSessionHistory`, and `commitBaselineSessionStateEvent` (Python snake_case) use an `EfficientCheckpointStorage` namespace and an explicit storage byte limit. Initialization captures exact Score and prepared snapshot bytes. A commit verifies the retained history plus the incoming event, then replaces the checkpoint conditionally on its storage revision. Identical accepted JSON returns `replayed` without a write. A lost compare-and-swap returns `conflict`; an ambiguous write result returns `unknown` unless an exact readback proves success. Readers reverify the retained records and expose the musical state revision separately from the storage revision.

Truncated framing, empty records, unknown checkpoint versions and duplicate accepted records fail with `SDK.INVALID_STRUCTURE`. A checkpoint whose stored Score disagrees with the snapshot pin fails with `SDK.STALE_ARTIFACT`. Both readers and commits reject these checkpoints before writing.

After `unknown`, reopen the same namespace and inspect the retained history before reporting a commit. Retry the original event bytes if necessary. An exact accepted retransmission returns `replayed` and leaves both the checkpoint bytes and storage revision intact. A retry with a different event or newly encoded payload is a separate input and must pass the appropriate event and revision checks. The caller supplies the authenticated participant and clock evidence. Product-specific authentication, clock synchronization and delivery guarantees require separate evidence. See [Distributed Session conformance](../spec/6.0/CONFORMANCE_AND_VERSIONING.md#distributed-sessionのホスト境界と適合証拠).

Use verifyBaselinePreparedSessionProjection(baselineBytes, baselineLimits, draftBytes, draftLimits, preparedSession) or verify_baseline_prepared_session_projection(baseline_bytes, baseline_limits, draft_bytes, draft_limits, prepared_session) to replay the package with an independently supplied roster. The result gives the source and projected session identities, both ZIP identities, the projected Score identity and source Visit anchor. Member differences identify the affected path.

Use authorBaselineProjectionProvenance(baselineBytes, baselineLimits, draftBytes, draftLimits, input) or author_baseline_projection_provenance with the same two archives and named report ID, draft URI, baseline URI, byte limit and optional prepared session options. The external report contains the projected Score pin and exact ZIP resources; replay differences raise SDK.STALE_ARTIFACT.

Use authorBaselineGenerationContext(source, limits, input) or author_baseline_generation_context(source, limits, ...) to issue a standalone Generative Music 1.1 context. Specify document ID, context ID, snapshot URI and output byte limit. The accepted snapshot subset contains only Score, Production, Expression and Portable DSP musical owners with resolved resources. The result retains the exact snapshot and its identity.

Use attachBaselineGenerationContext(parentBytes, parentLimits, snapshotBytes, snapshotLimits, input) or attach_baseline_generation_context with the same two archives and limits. In addition to the context authoring inputs, supply a document member path, a snapshot member path and a Manifest asset ID. The SDK refuses existing generation companions and verifies that the snapshot matches the parent musical state both before writing and after reopening.

Use validateBaselineActiveGenerationContext(source, limits, snapshotLimits) or validate_baseline_active_generation_context(source, limits, snapshot_limits) to inspect an existing 5.4 package. Results distinguish match, absent and invalid. Invalid results include a document path and JSON Pointer. Archive opening errors for the parent raise SDK errors.

The staged OSTFP Validator runs the same check at `generation-context` after Interchange checks when the Manifest declares a generation companion. It applies the caller's ZIP limits separately to the nested snapshot and returns findings as `memberPath`, `pointer`, and `keyword` (the SDK diagnostic code). Fixed 5.4.0 examples 10 and 12 exercise this stage. Packages without a generation companion finish at `interchange` when no preceding stage reports a finding.

An unresolved parent Manifest descriptor with `onMissing: "warn"` remains visible in the package inspection. The comparison uses bindings of the Score, Production, Expression, and DSP owners to establish musical dependencies. These owners require internal bytes. The snapshot check shared with Generation Exchange requires an absent or empty `externalAssets` array and internal bindings for all declared snapshot resources, including resources without an active graph use.

For native draft evidence, `verifyDraftEvidence` / `verify_draft_evidence` check artifact identities. Request and outcome authoring and verification additionally require internal resource resolution in the base and output packages, respectively. An unresolved optional external descriptor is allowed in identity evidence and rejected with `SDK.UNRESOLVED_RESOURCE` when the same package is used for a request or outcome.

For explicit archival during reverse projection, supply maxArchivedEvidenceBytes in TypeScript or max_archived_evidence_bytes in Python. Draft generation and reproducibility evidence is then excluded from the 5.4 ZIP and retained with its original bytes and blocker metadata in archivedEvidence or archived_evidence. Pass the same limit to external projection provenance authoring to reproduce that transformation.

The selected and batch Render projection verifiers accept the same projection options as the writer. The prepared-session projection verifier also accepts the evidence archival byte limit alongside its explicit participant roster. Verify the baseline projection before adding a new Generation context, because attachment changes the parent member set.

Use authorDraftGenerationCandidate(base, limits, request, proposedScore, input) or author_draft_generation_candidate with the same base artifacts, request and proposed Score. Supply fresh output context and outcome IDs plus a document byte limit. The result includes the candidate ZIP, context and outcome bytes and the package-scope verification. The caller supplies the Score edit and can pass the returned artifacts to the separate adoption API.

A Score change with stored Audio Model Renders or retained reports requires separate reissuance. For supported Note updates with embedded package evidence, pass evidenceIds in TypeScript or evidence_ids in Python, mapping each existing evidence role to a new document ID. The result keeps the evidence member paths and binds the new subject. For a supported Note update, the writer rebinds a prepared session to the new Score identity while preserving its authority, plan, Visit and document/revision IDs. The package-scope verifier recreates the same snapshot. Candidate authoring reports SDK.UNSUPPORTED_FORMAT with the affected member path when reissuance is required and unavailable. For adoption, pass the candidate ZIP and context as output artifacts and the returned outcome to the existing checkpoint API.

Use inspectDraftCandidateRenderDependencies(source, limits, proposedScore) or inspect_draft_candidate_render_dependencies before authoring a Note candidate. For a changed Score, the result lists saved Render IDs, pin locations, prior output asset identities and both Score identities. The original archive remains available in the result.

Use verifyDraftCandidateRenderReplacement(source, sourceLimits, candidate, candidateLimits, proposedScore, previousRenderId, replacementRenderId) or verify_draft_candidate_render_replacement to check one independently supplied replacement Render. Both archives must open, the candidate must contain the exact changed Score, and the replacement must preserve plan, input pins and covered scope with a distinct output asset and bytes. The result records identities for the compared artifacts.

Use verifyDraftRenderReplacementPackageScope(base, output, limits, request, outcome, maxDocumentBytes, previousRenderId, replacementRenderId) or verify_draft_render_replacement_package_scope to additionally verify the bounded Note and Render package delta. A successful result includes the replacement binding, Note changes and exact outcome identity. The verifier supports exact Score and Production pin updates in Expression and Portable DSP and returns their member paths in rebound. Companion report reissuance and adoption are outside this operation.

Use adoptDraftRenderReplacementCandidate or adopt_draft_render_replacement_candidate with the same checkpoint arguments as ordinary candidate adoption, plus previous and replacement Render IDs. The receipt adds renderReplacement and the selected IDs. Publication reuses the same conditional checkpoint write and retry rules.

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
### Implementation Profile 1.0 declarations

`validateReproducibilityGraph(bytes, maxBytes)` / `validate_reproducibility_graph(bytes, max_bytes)` checks local references and dependency graphs in a standalone Reproducibility 1.0.0 report. For example, fixed example 09 can be inspected with this API while retaining its authored fixture and exact original bytes. The result includes registry counts and resolved Process references. The caller can separately check complete asset bytes or recompute a selected observation.

`validateOstfp` / `validate_ostfp` also applies this check to packaged reports after resource structure validation. For an unresolved first Observation's Claim reference, the result identifies the `reproducibility-graph` stage, the report's member path and `/observations/0/claimId`. Graph-wide failures may use the empty pointer for the whole member. The original archive and opened project remain available.

Pass a positive third argument to the standalone graph validator to collect that many findings. It sets `truncated` when it encounters another finding beyond the limit. The default throws the first error. Invalid JSON, unsupported profile versions and malformed registries still throw. The packaged validator collects up to 32 findings and adds an `SDK.RESOURCE_LIMIT` diagnostic if more are detected.

Manifest 1.4 permits one active Reproducibility report. Resource cycle findings from that report use the same package budget as other graph findings. The strict package reader rejects cyclic resource graphs during loading.

On successful package validation, TypeScript returns `evidenceAvailability.unbound` and `truncated`; Python returns `unbound_evidence` and `unbound_evidence_truncated`. These fields describe up to 32 declared Reproducibility resources with no Manifest binding. The CLI emits `evidenceAvailability` when there are entries. Advisory entries keep the successful exit code. The Validator does not open the resource URIs.

`inspectPackagedObservationAvailability(profileBytes, maxProfileBytes, claimId, evidenceIndex, project, memberPath, maxReportBytes, options?)` / `inspect_packaged_observation_availability` reports `bound` or `unbound` for each selected resource. It uses the pinned observation from the named package member and follows resource dependencies by default. For a direct-only check use `{ includeDependencies: false }` in TypeScript or `include_dependencies=False` in Python. Process and observation environment resources remain opt-in. A `bound` result identifies a resolved Manifest binding.

`recomputePackagedObservation` / `recompute_packaged_observation` takes the same package and report selection plus per-resource and aggregate byte limits. It supports byte equality, JSON equality, and peak or RMS error between signed 16-bit or packed 24-bit PCM WAVE recordings. Each file may use a different supported depth. Supply a positive comparison frame limit for PCM. When a selected resource has no Manifest binding, supply its complete bytes using `externalResources` in the TypeScript options or `external_resources` as a Python keyword. The map accepts only selected, unbound resource IDs. Package and external bytes share both limits and are checked against the report's saved identity. The result lists consumed external IDs in `externallySuppliedResourceIds`. For direct-only comparisons, set `includeDependencies: false` or `include_dependencies=False`.

Collection mode reports the location of each invalid dependency entry, such as `/resources/0/dependencies/0` and `/processes/1/dependsOnProcessIds/0`. Valid edges are still checked for cycles. Each strongly connected component containing a cycle yields one finding with up to 16 member IDs. Cycle findings share the same budget as reference findings. The returned Process rows cover only entries whose local checks succeeded. A nonempty findings list still indicates an invalid graph.

`inspectImplementationProfile(source, maxByteLength)` / `inspect_implementation_profile(source, max_byte_length)` returns the exact input bytes and a summary of local claims, offers and dependencies. It checks unique IDs within each collection, local links, exact family versions, bounded limitations and the presence of an observation or external-report reference for reported observations. Evidence is returned by record type. Full schema validation, evidence artifact resolution and capability negotiation are outside this API's scope.

Each offer includes `effectiveLimits`, `emptyLimitIntersections`, and `requiredDependencies`. Numeric bounds use the lowest declared upper bound. Sample rates and audio channel counts use sorted set intersections. A dimension omitted everywhere remains absent. Any dimension listed in `emptyLimitIntersections` has no compatible value. Dependencies are the offer's own dependencies and those of its referenced claims, deduplicated by ID. Their availability values come from the supplied document. Offer analysis is bounded to one million checks per input.

`inspectImplementationProfileEvidence(profileBytes, maxProfileBytes, claimId, evidenceIndex, reportBytes, maxReportBytes)` / `inspect_implementation_profile_evidence` checks the selected reference against caller-supplied bytes. A Reproducibility 1.0 claim yields `claim-reference`; an observation yields `observation-reference` with its declared basis, status and linked claim ID. An external report yields `artifact-only` because its record namespace requires a separate reader. Both input byte sequences are retained. This API verifies artifact byte identity and local record resolution. The observation's status remains a report assertion.

`verifyImplementationObservationBindings` / `verify_implementation_observation_bindings` takes the same evidence selection, a map of resource IDs to original bytes, and per-resource and aggregate byte limits. For observations reported as `met` or `unmet`, it checks direct subject, optional reference, claim-required and observation-evidence resources, deduplicating identical IDs. It verifies each SHA-256 and length and retains the bytes. It also checks observer, timestamp presence and environment references. Selector evaluation, transitive dependencies, measurement recomputation and observer trust are outside this API's scope.

`recomputeImplementationObservationEquality` / `recompute_implementation_observation_equality` takes the same arguments and independently evaluates `bytes-equal` or `json-value-equal`. Byte comparisons support whole artifacts and byte ranges. JSON comparisons support whole values, JSON Pointer and local ID. It returns `computedStatus` separately from `observedStatus`, plus `matchesReportedStatus`. A preserved-result byte claim can compare the supplied subject to its pinned complete identity without a second resource. Unsupported criteria or ambiguous selectors produce an SDK error.

Equality and PCM recomputation can request additional evidence verification before comparing the operands. Pass a final TypeScript options object, for example `{ includeDependencies: true, includeObservationEnvironmentResources: true }`, or corresponding Python keyword arguments, for example `include_dependencies=True, include_observation_environment_resources=True`. The Process resource option is independently selectable. All selected resources share the same byte budget.

The result's `measurementConsistency` checks the observation's matching metric separately from `matchesReportedStatus`. One boolean Measurement can yield `match` or `mismatch` with its reported value. The other outcomes are `missing` (no matching metric), `invalid` (malformed collection or wrong unit or value type), and `ambiguous` (multiple matching metrics). A matching Measurement can coexist with a contradictory reported status.

<a id="compare-bound-pcm-audio"></a>

`recomputeImplementationObservationPcm` / `recompute_implementation_observation_pcm`

Import the comparison and PCM audit APIs from `ostf-sdk-development/audio-analysis` or `ostf_sdk.audio_analysis`. [JavaScript example](../examples/sdk/pcm-depth/compare.mjs) · [Python example](../examples/sdk/pcm-depth/compare.py)

Pass the binding verification arguments and a positive frame budget. Supply each complete RIFF/WAVE file and declare its signed 16- or packed 24-bit little-endian decoder. Standard PCM and WAVE_FORMAT_EXTENSIBLE with the integer PCM subtype and equal valid and container bit depths are supported. Both operands may use different bit depths. Compare equal numbers of frames at matching sample rates and channel counts. A shared criterion window or two explicit frame selectors can limit the comparison.

`wave-pcm-comparison` · `decodedAudio.decoderDescription` · `pcmWaveS16leDecoder` / `PCM_WAVE_S16LE_DECODER` · `pcmWaveS24leDecoder` / `PCM_WAVE_S24LE_DECODER`

The result gives the maximum absolute or RMS error in normalized amplitude, the frame and channel counts, and the sample rate. Measurement consistency checks the value, unit and comparison domain of the recorded observation.

Peak error reports the largest sample difference. RMS also includes quiet differences after a loud passage. Both decoders put samples on one signed 24-bit integer scale. For RMS the SDK sums the squared differences exactly, then converts the sum to binary64, divides by the sample count, takes the square root and divides by 8,388,608. Reordering the same pairs of samples gives the same result.

`computedValue` · `measurementConsistency` · [PCM](../docs/guides/en/audio.md#pcm-depth)

The shared stereo sample in `sdk/fixtures/pcm-observation-comparison.json` compares two frames at 48000 Hz. It yields maximum absolute error 0.5 and RMS error approximately 0.3535533905932738. A maximum-error tolerance of 0.5 yields `met`.

The same fixture's `mixedPackage` case binds `reference-a` in the package and supplies the complete WAVE bytes for `reference-b` through the external resource map. A shared byte limit of 104 and frame limit of 2 permit maximum-error recomputation. A byte limit of 103, a frame limit of 1 or an altered reference produces an SDK error.

The `mixedPackage.offsetRms` case compares subject frame 1 against external reference frame 0. The one-frame RMS error is 0.375, matching the report's Measurement. The comparison needs a frame limit of 1 and a byte limit of 104 because both complete WAVE artifacts are verified before selecting frames.

Two valid windows with different lengths yield `SDK.UNSUPPORTED_FORMAT`. A window that runs beyond the verified stream yields `SDK.UNRESOLVED_RESOURCE` with a report-relative error pointer. For example, `/claims/0/reference/selector/window` identifies the reference selector of the first claim.

Verified PCM operands must also have equal sample rates and channel counts. A 48 kHz stereo subject paired with a 44.1 kHz stereo reference reports both rates. A 48 kHz mono reference reports the channel mismatch. Both diagnostics use `SDK.UNSUPPORTED_FORMAT`.

For verified operands with different rates, channel counts or selected frame counts, catch `PcmComparisonUnavailableError`, a subclass of `SdkError`. It retains `verifiedEvidence` (`verified_evidence` in Python), which includes the original bytes and declared observation status. The `mismatch` field holds `field`, `subject`, and `reference`. The package API also lists external IDs in `externallySuppliedResourceIds` (`externally_supplied_resource_ids`). The exception has no computed comparison status or value.

Call `error.toAuditRecord()` in TypeScript or `error.to_audit_record()` in Python to obtain a JSON-compatible local record. Version 1 retains the report identity, Claim and Observation IDs, original reported status and basis, verified resource identities, external resource IDs and the mismatch. It contains no embedded source bytes or computed measurement and leaves the original Observation unchanged.

`verifyPcmAuditRecord` / `verify_pcm_audit_record` takes the parsed audit, original report bytes and report byte limit, then a resource byte map and individual and aggregate limits. It checks the report identity and observation metadata. Each listed resource must match both the audit identity and the pinned report's declaration. The result uses scope `pcm-audit-listed-identities`. The mismatch and completeness of the audit's resource list are outside this check.

For an exact resource-set check, use `verifyPcmAuditScope` / `verify_pcm_audit_scope` with the parsed audit, profile bytes and limit, profile claim ID and evidence index, then the original report and resource verification arguments. The optional version 1 `evidenceScope` field records whether dependency, Process, and observation environment resources were included. The verifier uses these saved flags and rejects conflicting explicit options. For an older record without the field, pass the original options, such as `includeDependencies: true` for the package API's default dependency scope. The result uses `pcm-audit-selected-identities` and includes the effective `evidenceScope`. The comparison itself remains outside this check.

`verifyPackagedPcmAuditOrigins(audit, project, memberPath, maxReportBytes)` / `verify_packaged_pcm_audit_origins` checks that the report identity and listed resource declarations agree with the package and that recorded external IDs are exactly the listed resources without Manifest bindings. It returns scope `pcm-audit-package-origins` and each listed resource's binding status. If the audit contains `packageIdentity`, it also checks the complete archive's SHA-256 and length. Packaged comparison failures include this pin by default. To save an audit for checking bindings across equivalent repacks, omit the pin with `toAuditRecord({ includePackageIdentity: false })` or `to_audit_record(include_package_identity=False)`. Use the other audit verifiers to check external bytes or selected-scope completeness.

<a id="verify-packaged-pcm-audit"></a>

Stable packaged PCM audit contract for TypeScript, JavaScript and Python. An engineer reopening a handed-off OSTFP can check that the audio files supplied for a saved comparison are the same artifacts identified by the original report. [SDK scope](SCOPE.json)

`verifyPackagedPcmAudit` / `verify_packaged_pcm_audit` combines the origin and selected-scope checks. Pass the audit, profile bytes and profile byte limit, profile claim ID and evidence index, opened project, report member path and report byte limit, then the per-resource and aggregate byte limits. Supply unbound resources through `externalResources` or `external_resources`. The result uses scope `pcm-audit-package-evidence` and includes the verified identities, effective evidence scope and origin details. This operation leaves the comparison result uncomputed. An audit with the archive pin refuses a byte-different repack with `SDK.STALE_ARTIFACT`. An audit without that pin can verify a repack when the report, bindings and complete resource identities agree.

The Validator CLI exposes the same check through `--pcm-audit`. Put `--scope direct` or a comma-separated selection of `dependencies`, `process`, and `environment` before the audit file to specify a scope explicitly. A saved scope must agree with any explicit selection. The CLI reads external bytes only from explicitly supplied local file arguments. Successful JSON output includes the SDK result under `auditVerification`.

The shared PCM fixture's `mixedPackage.auditScope` case persists all three flags. It includes the comparison Process's parameter resource, its dependency, and a configuration resource belonging to the observation environment. Removing any one of these IDs produces `SDK.UNRESOLVED_RESOURCE` when verifying the saved scope.

For `identified-method` or `human-protocol`, supply the complete method or protocol artifact under its criterion resource ID when calling the binding verifier. The returned `externalCriterion` carries the method unit, comparison and threshold, or the human question. A human protocol requires a `human-decision` basis. For a method report, `reportedMethodMeasurement` describes the internal calculation only. For example, a reported value of 3 points meets a threshold of 3 under `greater-or-equal`. This check uses the reported value and leaves the method artifact opaque.

Pass a final `true` in TypeScript or `include_dependencies=True` in Python to verify the reachable resource dependency graph. The result's scope becomes `implementation-observation-transitive-bindings`. It includes `directResourceIds` and each binding's `dependencies`. For example, when the subject and protocol both depend on one saved state, supply the state bytes once under that ID. The verifier counts its length once against the aggregate limit and reports both dependency links.

If the claim or observation names a Process, the verifier also returns `provenance` rows with process, environment and software IDs, referenced random streams, dependency process IDs and resource IDs. A software ID available only in another environment fails resolution. Resource entries in these rows attest to local declaration resolution. Complete-byte results remain in `bindings`.

In TypeScript, pass `includeDependencies` followed by `true` for `includeProcessResources`. In Python, pass `include_process_resources=True`. The returned `processResourceIds` lists the Process-derived IDs included in `bindings`. A seed used by a referenced Process must be supplied under its declared resource ID. If both options are enabled, the seed and other Process-derived assets also serve as roots for dependency traversal. Shared assets count once against the same byte budget. Select the observation environment independently using the third optional boolean in TypeScript, or include_observation_environment_resources=True in Python. For example, a report without a Process can verify a saved environment configuration and its dependencies with TypeScript flags (true, false, true). The result lists observationEnvironmentResourceIds. An environment-free human decision has an empty list.

`checkImplementationOffer(source, maxByteLength, offerId, request)` / `check_implementation_offer` takes one offer ID and a request with one or more `{module, family, version, action}` rows and optional `limits`. Each row must match one claim in that offer. Numeric request values are required counts; request arrays list every value that must be supported. The result reports `unsupported`, `unavailable`, `unknown`, or `declared-match`, with findings in that precedence order for the aggregate status. A text-only bounded claim, an omitted requested limit, or a generation offer that still needs resolving yields an unknown finding. A declared match does not establish runtime availability, verified evidence or execution permission.

```js
const profile = inspectImplementationProfile(profileBytes, 16_384);
const declaredOffer = profile.offers.find(offer => offer.id === "basic-reader-offer");
```
### VST3 OSTF Tools descriptor decoding

`parseDraftToolDescription(bytes)` / `parse_draft_tool_description(bytes)` decodes the UTF-8 bytes obtained from the discovery interface, with a 65,536-byte limit. It checks JSON and the revision, operation, target and required-feature fields. Pass the returned capabilities to `negotiateDraftTool` / `negotiate_draft_tool` with the host's capabilities, target and available features.

`parseDraftVelocityChanges(bytes)` / `parse_draft_velocity_changes(bytes)` decodes a bounded JSON array such as `[{"noteId":"n1","before":60,"after":72}]`. Pass the decoded changes to the host's staging or save path along with its existing selection and revision information.

### 共通のツール提案要求

`encodeDraftToolProposalRequest(host, tool, target, features, operation, inputBytes)` / `encode_draft_tool_proposal_request(...)` は、現在の対象と利用可能な機能で合意できた操作をUTF-8 JSON要求にする。入力JSONは呼出側が用意し、そのバイトを保持する。交渉が成立しない場合は `SDK.INVALID_ARGUMENT`、囲みを含む要求が65,536バイトを超える場合は `SDK.RESOURCE_LIMIT` を返す。

`parseDraftToolProposalRequest(bytes)` / `parse_draft_tool_proposal_request(...)` は、改訂、操作ID、対象種別、入力の4フィールドを検査する。操作固有の入力検証、権限確認、編集確定は利用先が扱う。生成したバイトはC++の `readToolProposal` に渡せる。[共通提案搬送の試作仕様](../spec/6.0/OSTF_TOOLS_DRAFT.ja.md#共通提案搬送の設計方針)

### Note split editing

`parseDraftNoteSplits(bytes, selectedNotes)` / `parse_draft_note_splits(...)` checks a draft note split proposal against host-owned `{noteId,startTick,endTick}` intervals. It checks ordering, non-overlap, bounds and velocities, and leaves empty stroke lists as no-ops. It returns proposal data for the host's revision and edit handling. [Shared example](fixtures/tool-note-split-cases.json)

`stageDraftNoteSplits(bytes, selectedNotes, expectedRevision, currentRevision, reservedIds, newNoteIds)` / `stage_draft_note_splits(...)` verifies the revision and assigns Note IDs. Supply existing and pending IDs in `reservedIds` and exactly one fresh ID for each stroke after the first in a group. The returned plan preserves the source ID on its first stroke and omits no-op groups. The host still validates references and persists the edit.

`writeDraftCoreNoteSplits(source, expectedIdentity, maxBytes, trackId, clipId, selectedIds, proposal, newNoteIds)` / `write_draft_core_note_splits(...)` prepares an edited standalone Core 5.4.0, 6.0.0-draft.1 or 6.0.0 candidate for the basic direct-Note subset. It derives the selected intervals from the pinned Score, checks new IDs against Score Notes, and updates the selected Note rows and any Harmony Scale targets that refer to them. Finite Performance Plans with valid source selectors and Track parts are retained; a Visit Part may replace an explicitly named playingRole Direction on the same Track if it intersects the Visit. Conflicting timed roles must be explicitly replaced. Valid pitchRange Directions are retained without transposing the selected notes; the writer checks interval overlap, pitch bounds and any declared instrument range. It also preserves improvisation Directions that use an explicit scale, the declared Song scale, or a recognized effective tonal Key throughout the direction interval. Key changes at the exclusive end do not affect eligibility. Timed Harmony Scales are preserved if their references resolve and referenced scales do not overlap within the Direction. A Scale targeting a split Note retains the original target and gains each additional fragment ID immediately after it, in stroke order. The Scale timing is unchanged. It does not quantize pitches to that scale. Each generated stroke inherits explicit release velocity, probability 0 or 1, and the relative velocity deviation. Omitted attributes stay omitted. Fractional probability and any resulting velocity endpoint outside 1–127 are outside the supported scope. The host still owns its revision guard and persistence. Companions and richer Note or Score references are outside this write path. Core 5.4.0のChordは、一意なID、Tick区間、ラベル、指定されたルート・半音間隔・ベース・ボイシングを検査して保持する。Chordを指すScaleの対象IDは維持する。Core 5.4.0の拡張Directionは、一点のatまたはstartとdurationによる区間、および名前空間付きのparametersを検査して保持する。data内の独自参照は解釈・変換せず、独自ツール側で分割後の適用を判断する。

For candidate OSTFP, pass `{ candidate: true }` in TypeScript or `candidate=True` in Python. The candidate reader reopens the saved ZIP under the same companion review rules. See the [candidate note split example](../examples/sdk/candidate-note-split.md) for TypeScript and Python.

`writeOstfpNoteSplits(source, expectedIdentity, limits, trackId, clipId, selectedIds, proposal, newNoteIds)` / `write_ostfp_note_splits(...)` applies the same subset to OSTFP 1.4 using the original archive identity. It refreshes the Score digest and preserves local assets. With routing-only Production Session 0.7.0, it also refreshes the Production Score binding and the Manifest document digest. Other companion state requires separate review.

TypeScriptとJavaScriptのノート分割・スケール追加は、CoreとOSTFPのどちらでも、呼び出し時点の変更案のバイト列を保存処理に使います。ノート分割では選択と新規ノートID、OSTFPの保存ではZIP上限も呼び出し時に取り込みます。変更案の上限は65,536バイトです。

`resolveDraftVelocityScope(notes, startTick, endTick, defaultVelocity, selectedNoteIds?)` / `resolve_draft_velocity_scope(...)` accepts notes from the active Take, with `id`, absolute Score `startTick` and optional `velocity`. Supply the resolved half-open range for a Chord, Section or Take. An explicit selection narrows the range and may be empty. The result retains a missing authored value as `before: null` and supplies `effectiveVelocity` separately for processing.

`resolveDraftVelocityTargetRange(bytes, maxBytes, kind, id, bounds?)` / `resolve_draft_velocity_target_range(...)` resolves one Chord or Section by ID to Score ticks in Core 5.4.0, 6.0.0-draft.1 or the 6.0.0 candidate. Optional bounds intersect the range (TypeScript uses `{startTick, endTick}`; Python uses a pair). A disjoint range returns `null` / `None`. The host supplies the active Take separately.

`resolveDraftVelocityOwnerSpans(startTick, endTick, spans)` / `resolve_draft_velocity_owner_spans(...)` intersects host-provided ownership spans with the requested range and returns an ordered partition. For example spans `[0,480)` in Take A and `[480,960)` in Take B yield `[240,480)` and `[480,720)` for a request of `[240,720)`. Each span includes `trackId`, `clipId` and `takeId`. Gaps and overlaps inside the request are rejected.

`resolveDraftVelocityCompSpans(trackId, regions, startTick, endTick)` / `resolve_draft_velocity_comp_spans(...)` maps the host-selected Core Comp's ordered `compRegions` to these ownership spans. A requested range that contains a silence region returns `SDK.UNRESOLVED_RESOURCE`. The host selects and checks the Comp and its source references before calling this API.

`resolveDraftCoreVelocityCompSpans(source, maxBytes, maxChecks, groupId, compId, startTick, endTick)` / `resolve_draft_core_velocity_comp_spans(...)` accepts Core 5.4.0 and the inherited Core 5.2.0 Take Group layout. It runs bounded Take Group validation before projecting the explicitly selected Comp. An unresolved Take/Clip reference prevents a scope from being returned. For Core 5.2.0 this is a read-only Comp lookup. The Core and OSTFP write APIs retain their documented supported versions.

`inspectDraftCoreCompNoteLinks(source, maxBytes, maxChecks, groupId, compId)` / `inspect_draft_core_comp_note_links(...)` returns the selected Comp's validated `noteLinks` in order, with Track, Take Group and Comp IDs. Links identify explicit `sourceNoteId` and `outputNoteId` pairs. Use the host's owner and revision checks before staging changes.

`resolveDraftCoreCompOutputNotes(source, maxBytes, maxChecks, groupId, compId, noteIds)` / `resolve_draft_core_comp_output_notes(...)` finds explicitly selected Notes in the Comp's `outputClipIds` and returns Track, Clip, Note ID and authored velocity (`before`). It accepts the same Core versions as Comp inspection and keeps the selected output Clip distinct from any linked source Clip.

`writeDraftCoreCompOutputVelocities(source, expectedIdentity, maxBytes, maxChecks, groupId, compId, selectedNoteIds, changes)` / `write_draft_core_comp_output_velocities(...)` prepares a standalone Core 5.4.0 candidate restricted to the selected Comp's output Notes. It preserves the saved active Comp, output enable flags, linked source Notes and all other Score bytes. The host commits the returned candidate.

`writeOstfpCompOutputVelocities(source, expectedIdentity, limits, maxChecks, groupId, compId, selectedNoteIds, changes)` / `write_ostfp_comp_output_velocities(...)` uses the original OSTFP 1.4 archive identity and the same Comp selection contract. It applies existing velocity companion review and refreshes the Score pins of supported routing-only Production and Manifest.

`resolveDraftVelocityOwnerNotes(startTick, endTick, spans, owners, defaultVelocity)` / `resolve_draft_velocity_owner_notes(...)` combines each partition with its matching note source. Each source carries `trackId`, `clipId`, `takeId`, `notes` and optional `selectedNoteIds`. The result retains that ownership and the interval alongside the scoped notes. The host uses those identities when preparing edits for writable Clips.

`planDraftVelocityClipEdits(candidates, targets, proposals)` / `plan_draft_velocity_clip_edits(...)` groups scoped proposals into the edit records accepted by the Core and OSTFP batch writers. Each host-supplied target maps an owner to `targetTrackId` and `targetClipId`. Each proposal pairs the owner with a `change`. Note IDs must be shared with the destination. A missing target, an out-of-scope Note, a stale value or a repeated destination Note blocks planning.

The [adopted Take fixture](fixtures/tool-adopted-velocity-cases.json) models a Section intersected with a host range across a Take switch at tick 480. The second Clip begins at tick 480, so its local Note onset at 320 is passed to scope resolution as Score tick 800. The TypeScript and Python tool tests use this fixture to connect range resolution, owner selection, edit planning and OSTFP reopening.

`writeDraftCoreVelocityBatch(source, expectedIdentity, maxBytes, edits)` / `write_draft_core_velocity_batch(...)` prepares one standalone Core candidate using one edit per distinct Track/Clip owner. Each edit supplies its selected Note IDs and changes. A failed Clip edit yields no candidate.

`writeOstfpVelocityBatch(source, expectedIdentity, limits, edits)` / `write_ostfp_velocity_batch(...)` accepts the same edits with the original OSTFP 1.4 archive identity. For candidate OSTFP pass `{ candidate: true }` in TypeScript or `candidate=True` in Python. The writer reuses single-Clip companion review, checks every edit, and reopens the one resulting ZIP with the selected reader. A stale archive identity or stale value in any Clip rejects the complete batch.

TypeScriptとJavaScriptのCore・OSTFPの一括編集とComp出力の編集は、呼び出し開始時に入力の識別情報、選択と変更案、OSTFPの場合はZIP上限も確定します。Promiseの待機中にアプリが選択や次の編集案を変更しても、先に開始した保存結果には影響しません。

For a VST3 host, the C++ SDK's `readVelocityProposal` retrieves these bytes from the draft proposal IID. After negotiating the operation, supply a snapshot such as `[{"noteId":"n1","before":60}]`. [Windows fixture and distribution check](cpp/README.md)

`parseDraftScaleAdditions(bytes, startTick, endTick)` / `parse_draft_scale_additions(bytes, start_tick, end_tick)` checks a bounded, add-only Scale payload against a host-owned half-open Score tick range. The host still checks the current Score and revision before committing.

`stageDraftScaleAdditions(bytes, startTick, endTick, expectedRevision, currentRevision, existing)` / `stage_draft_scale_additions(...)` accepts the current Score's complete list of Scale placements (`id`, `start`, `duration`). It rejects stale revisions, duplicate IDs against current Scales and overlapping additions. The operation returns checked additions for the host to commit under its revision guard.

確定候補を作る前に、既存Scaleの空・欠落・重複IDと不正な時刻を構造エラーとして拒否する。

The `DraftOstfpScaleHost` constructor accepts the same candidate option. It uses one format for selection and staging throughout the transaction history, and Undo restores the exact original archive.

For a 6.0.0 candidate, the Scale context reader and standalone writer accept candidate Core directly. To persist the same proposal in candidate OSTFP, pass `{ candidate: true }` to `writeOstfpScaleAdditions` or `candidate=True` to `write_ostfp_scale_additions`.

`writeDraftCoreScaleAdditions(source, expectedIdentity, maxBytes, startTick, endTick, proposal)` / `write_draft_core_scale_additions(...)` checks the selected Score's exact identity and appends validated additions to `harmony.scales` in a standalone Core 5.4.0, 6.0.0-draft.1 or 6.0.0 candidate document. It returns the original, edited bytes and a reopened inspection. The host owns revision-guarded persistence.

`writeOstfpScaleAdditions(source, expectedIdentity, limits, startTick, endTick, proposal)` / `write_ostfp_scale_additions(...)` uses the identity of the entire OSTFP 1.4 archive. It appends Scales, updates the Manifest Score digest, preserves local asset bytes and reopens the result. Optional routing-only Production 0.7.0 uses the same narrow companion scope as velocity saves. The writer updates its Score digest and corresponding Manifest document digest. Other companions, external assets, Manifest metadata and extensions are outside this scope.

`inspectOstfpProductionHostExtension(source, limits, namespace, version)` / `inspect_ostfp_production_host_extension(...)` reads the matching Production `hostExtensions` payload. The caller supplies the application-owned namespace and version, such as `org.example.host` and `1.0`. The result includes the parsed payload and exact bytes of the Production member and archive. A missing match returns `null` / `None`. The payload is application-owned data. Pass `{ candidate: true }` in TypeScript or `candidate=True` in Python to inspect candidate Production. The candidate reader validates the inherited extension envelope and preserves the member bytes.

`replaceCandidateProductionHostExtension(source, expectedIdentity, limits, namespace, version, payload)` and its Python equivalent `replace_candidate_production_host_extension` replace the JSON object in an existing, uniquely identified candidate extension. The caller supplies the exact base archive identity and UTF-8 JSON bytes. The writer changes only the data and the Manifest Production digest, then reopens the package. `addCandidateProductionHostExtension` / `add_candidate_production_host_extension` appends a new namespace/version pair and rejects duplicates. `removeCandidateProductionHostExtension` / `remove_candidate_production_host_extension` removes one existing pair without taking a payload. An empty array remains when the final item is removed. Production digest dependencies, embedded evidence and stored Audio Model renders require separate review. Score-changing writes and projection require separate review when the payload is present.

`transferReviewedProductionHostExtension` / `transfer_reviewed_production_host_extension` takes the fixed OSTFP 1.4 source, its reviewed identity, the candidate target, its reviewed identity, limits, namespace, version and the host-reviewed JSON bytes. Both ZIPs must match their respective identities. The source must declare the extension and the candidate must accept it as a new entry. The host determines the payload and its applicability.

The result's `inspectionScope` / `inspection_scope` is `package` for the validated OSTFP 1.4 and candidate paths. See the [host extension editing example](../examples/sdk/candidate-production-host-extension.md). For OSTFP 1.1.0 with Core 5.1.0 and Production 0.4.0 it is `legacy-production`. This path checks the bounded ZIP and the Score and Production digests, versions and Score binding. Full package validation and edit/save support remain separate.




和声範囲の読み取り "readDraftScaleContext" / "read_draft_scale_context"。和声文脈の読取結果は原本、PPQ、要求区間と、半開区間に交差するChord・Scaleを含む。元の順序と各項目の全フィールドを保つ。区間外を含め同種のID重複と不正な時刻を拒否する。確定時のID検査はScore全体を対象とする。


Production Session 0.7.0では、有効・無効またはバイパス状態を問わず、ネイティブVST3のutilityまたはinstrumentで、Portable DSP・専用オートメーションがないデバイス列を、各IDに一意の所有チャンネルがあり経路検査に合格する場合に保持できる。順序、enabled・bypass、プラグイン記述子と指定されたonUnavailableは維持する。Score編集に伴うツールの再実行やレンダーの再生成は行わない。stateAssetIdがあれば、明示的に束縛されたローカルのpluginStateを原本のバイトで保持する。状態参照が未解決の場合は production-plugin-state-unresolved を報告する。SDKはプラグインをロードせず、発見はホスト側のIID照会で行う。


再オープン時の保存済みデバイス列は channel.deviceIds の順序で取得する。enabled、bypass、プラグイン記述子、onUnavailable、状態素材の解決状況を返し、解決済みのローカル素材だけを元のバイトで取得できる。これは保存時点の値であり、オートメーション適用後の状態は別途評価する。 TypeScriptでは project.inspectProductionDeviceChain(channelId)、Pythonでは project.inspect_production_device_chain(channel_id) を使う。


ベロシティ提案の空配列は変更なしを表す。ホストは書き出しやUndo登録を行わず、改訂番号を進めない。

VST3ホストからのScale提案取得には、C++の `readScaleProposal` と `IScaleProposal` を使用する。要求には `readDraftScaleContext` または `read_draft_scale_context` で取得したPPQ、区間、コード、スケールを渡す。`encodeDraftScaleContext` または `encode_draft_scale_context` はこの5項目だけをUTF-8 JSONにし、65,536バイト超を拒否する。返却バイトはホストでステージし、Score保存には別途、原本の識別子と改訂を照合する。 [VST3連携手順](cpp/README.md)

TypeScriptとPythonの `DraftOstfpScaleHost` は、単一OSTFP向けのインメモリ参照実装です。`select` で和声文脈を取得し、`stage` で提案を検証して保存候補を準備し、`commit` で採用します。`discard` で保留候補を破棄できます。`undo` は採用前のアーカイブ全体を復元し、改訂を進めます。Pythonでは `select` の結果の `context` に和声文脈、`commit` や `undo` の結果の `archive` にアーカイブがあります。永続ストレージへの書き出しと復旧は呼び出し側が管理します。


### Portable DSPフォールバック置換の候補検査

verifyDraftDspFallbackReplacement／verify_draft_dsp_fallback_replacement は、原本OSTFP、原本のSHA-256と長さ、作成済み候補OSTFP、読み取り上限、代替IDを受け取る。対象代替、対応するProduction領域、新規ローカル音声と明示束縛、関連するハッシュだけを更新した候補を受理する。新旧素材のメディア型、サンプルレート、フレーム数、チャンネル数、宣言済み長さは一致させる。成功時は候補バイトと新素材の識別子を返す。永続化直前の競合照合と保存はホストが管理する。

ストレージへの確定には adoptDraftDspFallbackReplacement／adopt_draft_dsp_fallback_replacement を使用する。既存のDraft Adoptionチェックポイントを初期化してから確定IDと同じ原本・候補を渡す。検証後にストレージの改訂で比較交換し、プロジェクトと確定受領記録を一括保存する。再送では同じ受領記録を返し、同一IDを異なる候補に使うと SDK.IDEMPOTENCY_CONFLICT を返す。受領記録の dspFallbackReplacement.alternativeId は置換対象を表す。生成採用の outcome はこの操作には存在しない。

## OSTFP host inventory

`await inspectOstfpHostInventory(project)` / `inspect_ostfp_host_inventory(project)` takes the result of the matching 5.4, native draft or candidate package inspection. The report includes the original ZIP identity, saved Manifest and companion versions, asset descriptors, and local bindings with exact member paths and identities. Match bindings by `documentPath`, `resourceKind`, and `resourceId` together. Unbound resources, unresolved external asset IDs, and required opaque documents remain visible in the report. `externalAssets` lists the saved external descriptors, including the URI and optional digest, and defaults to an empty list. Inspection does not dereference those URIs. A missing external descriptor with `onMissing: fail` is rejected by package inspection before this API can run. For native packages with history, the report also includes history.sourceHistoryId and history.entries. Each entry carries the saved path, kind, version, SHA-256 and byte length. The inventory does not open the nested ZIP. The API describes saved state and leaves host support decisions and media decoding to the caller.

The inventory and supplied external asset check accept an inspected Manifest with higher-precision values in unrelated metadata. They leave the original archive bytes available to the caller.

`preflightEditionOstfp` / `preflight_edition_ostfp` report multiple external asset blockers in `findings`, with the target asset ID and its Manifest pointer. A host can present missing files, hash mismatches and undeclared IDs together before retrying. Reading and preview stay blocked when asset checks fail. Captured original bytes remain available for preservation. `inspectEditionOstfp` / `inspect_edition_ostfp` and the edition validator continue to return the first refusal. [Shared handoff example](../docs/SDK_ADOPTION.md#open-a-project-with-authorized-external-bytes)

`validateEditionOstfp` / `validate_edition_ostfp` expose the identified target of the first error as `errorTargetId` (optional) or `error_target_id` (`None` when unavailable). Opening preflight uses this same value as `findings[].targetId`. A duplicate Manifest binding reports `SDK.INVALID_MANIFEST` at the later row's `/bindings/<index>` pointer, with the resource ID as the target. The previously published rejection and original archive preservation still apply. [Binding diagnostic contract](PROJECT_BINDING_DIAGNOSTICS.ja.md)

Opening preflight reports an absent or invalid external authorization flag as `SDK.INVALID_MANIFEST` at `/externalAssets/<index>/authorizationRequired` with the affected asset ID. Supplying bytes that match the checksum cannot make this declaration valid. Hosts can still read the verified Score overview and preserve the original archive.

If an external ID is repeated or also belongs to an embedded asset, opening preflight reports SDK.INVALID_MANIFEST at the external declaration's id field. The cause distinguishes duplicate external IDs from collisions with embedded assets. A verified Score overview and exact archive retention remain available.

`ostf::preflightOstfpExternalAssets(archive, supplied, maxManifestBytes, maxMemberBytes, maxSuppliedBytes)` returns the C++ preview's `OstfpExternalAssetAssessment`. Pass a ZIP inspection and host-selected byte snapshots. The assessment verifies local member identities and reports external asset findings in Manifest order, then undeclared supplied IDs in input order. The host uses the result before offering external asset playback. This preview checks asset identity. [C++ reader API](cpp/include/ostf/ostfp_manifest_json.hpp)

`validation::preflight_ostfp_external_assets(archive, supplied, max_manifest_bytes, max_member_bytes, max_supplied_bytes)` returns `Result<OstfpExternalAssetAssessment, ByteError>` in the Rust preview. The host passes a ZIP inspection and a slice of asset ID and byte-slice pairs. The assessment uses the same finding order and checks the archive and supplied SHA-256 values before resource bindings are resolved. [Rust reader API](rust/src/manifest.rs)

`ostf_package_c_abi_version()` identifies the optional C package library ABI. `ostf_package_preflight_external_assets_v1` takes a bounded archive, caller-authorized byte spans, and host limits. It writes an exact-size UTF-8 report into caller-owned storage. A short buffer receives the required length and retains its bytes. An OK status means the report is available. The host checks its findings before offering playback. [C header](cpp/include/ostf/package_c.h)

The optional Package C ABI 1 function `ostf_package_check_archive_sha256_v1` compares a caller-owned archive against the previous report’s lowercase SHA-256 before the host opens any selected local asset. It returns `OSTF_PACKAGE_C_OK` for an exact match or `OSTF_PACKAGE_C_STALE_ARTIFACT` for different bytes, without parsing ZIP members. The host passes the same immutable bytes to the opening preflight after a match. [C header](cpp/include/ostf/package_c.h)

#### Recheck a reviewed archive in Package C

For a hash-verified Score with an incompatible header, the Package C opening functions report SDK.UNSUPPORTED_FORMAT at /version or /format within the actual Score member. Clients that previously matched SDK.INVALID_MANIFEST at manifest.json and /score/version for an embedded version mismatch should accept the new location and code. A conflicting version declared by the Manifest continues to use the Manifest location.

The optional function ostf_package_preflight_reviewed_opening_v1 puts the archive SHA-256 check and the opening assessment in one Package C ABI 1 call. Pass a reviewed lowercase 64-byte digest. A match returns the existing opening report. A mismatch reports SDK.STALE_ARTIFACT at /originalIdentity/sha256 and leaves exact original preservation available. The SDK skips ZIP parsing and asset-content inspection after a mismatch.

[C header](cpp/include/ostf/package_c.h) · [Acceptance example](../examples/sdk/test_package_c_reviewed_opening.py)

<a id="package-c-detailed-report"></a>

The stable `ostf_package_preflight_opening_v1` and `ostf_package_preflight_reviewed_opening_v1` reports share the Package C ABI 1 buffer and error contract. For each operation, use its `status` and `reason` to decide what the host must verify next. [Stable report fields](SCOPE.json) · [Independent replay](../examples/sdk/test_package_c_reviewed_opening.py) Its versioned JSON report adds the declared OSTFP and Score versions and a status and reason for each operation. `preserve: ready` means the caller can retain its exact original archive bytes. `readScore: ready` covers the bounded Score overview. Full edition reading, editing, retained-audio preview, offline rendering and real-time execution each require their own checks. Unsupported version pairs and blocking asset findings prevent those operations. The caller supplies only authorized bytes and keeps the original archive for retry. When an optional external asset is missing, the opening report includes `unresolved-external-asset` with its Manifest path and JSON Pointer. The warning leaves the bounded Score overview available. Supplied bytes that fail the declared SHA-256 check block opening even for an optional asset.

Package C ABI 1 can include `retainedAudioCandidates` in its opening report when the bounded reader can identify all alternatives in the verified Production Session and Portable DSP documents. The entries identify the alternative, device, graph, bound audio asset and saved Region IDs. Saved Region IDs include the materialized output of the saved active Comp when Take Group membership and mute flags agree. Unresolved membership or an unknown profile can leave the field absent. Comp segment timing and Visit overrides require edition-level checks. A candidate reports `assetStatus: bound` and `relationship: unassessed`. Confirm the retained render's input subjects and decode the audio before using it. An omitted list means C did not establish a complete inventory. The operation status governs the next host check.

Opening preflight can explain why saved Take Group membership prevents a retained candidate list. A repeated reference reports conflicting-region, and a missing referenced Region reports missing-region. A missing saved active Comp reports missing-active-comp. A channel that cannot own the group reports invalid-take-group-channel. The finding names the verified Production member, the reference's JSON Pointer and the Region or Take Group ID. Full edition reading and rendering keep their own checks.

A repeated Region reference, a Region on another channel, or a mute flag that contradicts the saved selection reports conflicting-region. The finding points to the saved reference or to the Region's mute flag.

A retained-render Region with a missing or non-boolean mute flag yields SDK.INVALID_MANIFEST at that Production Region's mute field. C, Python and JavaScript report the same member, field and Region ID. Edition reading, editing, preview and rendering are blocked. The verified Score overview and exact archive remain available.

A host can pass the SHA-256 recorded when it reviewed the OSTFP as expectedArchiveSha256 in JavaScript or expected_archive_sha256 in Python. The SDK hashes its captured archive before parsing the ZIP or consulting supplied assets. If the archive differs, the report preserves the observed identity and returns SDK.STALE_ARTIFACT at /originalIdentity/sha256. Opening stays blocked until the host reviews the new archive.

Package C reports scoreOverview whenever readScore is ready. This field contains the verified Score member path, format version, song title, PPQ and byte identity. The field is absent when the Score fails verification.

The Package C opening report can mark the bounded Score overview ready while a missing or mismatched external asset blocks full OSTFP reading. Score overview readiness still requires the supported version pair, verified embedded bytes and a successful Score inspection. If the Score also fails inspection, the report identifies both failures and retains the original bytes.

The C opening preview can report the bounded Score overview as ready when another local member fails verification. It uses the Score bytes only after checking their declared SHA-256 and inspecting their structure. An invalid Score still blocks its own overview. Full edition reading, editing, preview and rendering stay blocked while the ZIP member error remains.

After the archive and its member hashes have been verified, a Score rejected by the bounded reader produces a blocking finding at its declared member path. The report retains the original archive identity so the caller can keep the exact input and retry after repair. If a declared member fails the SHA-256 check, the opening report gives its ZIP member path, the mismatch diagnostic and the original archive identity. Reading and execution stay blocked until the host opens a corrected archive.

For a verified ZIP whose payload fails its declared SHA-256, manifestPointer identifies the digest field in manifest.json while memberPath continues to identify the ZIP payload. A declared document or asset ID is returned as targetId.

For an embedded asset, a valid sizeBytes declaration that disagrees with the actual member length reports Member byte length mismatch. The report identifies the asset ID, ZIP member path and Manifest sizeBytes field. When both sizeBytes and SHA-256 disagree, the opening report identifies sizeBytes first.

A required opaque supplement or metadata document reports opaque-required-document with its ID, member path and the Manifest required field. The Score can still be inspected and the original archive retained. Operations that would otherwise require checks for editing, saved audio preview, offline rendering or real-time execution identify required-companion-semantics-required. A host must establish the required semantics for the operation before continuing.

The native preview also checks the Production Session 0.8.0 profile and whether its channel list is a nonempty array. A failed production check blocks edition operations while the separately verified Score overview remains available. Full companion validation still takes place in the edition reader.

If Production Session 0.8.0 references a stale Score version or digest, the preview identifies the Production document and the exact Score reference field. It retains the original bytes and exposes the independently readable Score overview.

For Portable DSP 1.1.0 in OSTFP 2.0.0, the native opening preview compares an authored Production SHA-256 reference with the verified Production member. A mismatch identifies the DSP document, its ID and the reference field. Full graph and execution validation is separate.

The native opening preview also checks an authored Production SHA-256 in Musical Expression 1.1.0. A stale reference blocks full opening and identifies the Expression document, ID and reference field. The Score overview and original archive remain available.

The native opening preview compares the Portable DSP and Musical Expression Score pins with the verified Score version and SHA-256. A mismatch reports the companion ID, member path and exact Score pin field while keeping the original archive and independent Score overview available.

When a companion declares a Score document ID or revision ID, the opening report compares it with the embedded Score. A mismatch reports the companion ID, member path and the corresponding Score identity field. The independent native Score overview and original archive remain available.

`inspectSuppliedOstfpExternalAsset(project, assetId, source, maxByteLength)` / `inspect_supplied_ostfp_external_asset(project, asset_id, source, max_byte_length)` accepts bytes already obtained by the host after authorization. It returns the package identity, asset ID, captured bytes and their identity. A declared SHA-256 must match or the call raises `SDK.STALE_ARTIFACT`. A null `declaredSha256` means the Manifest supplied no digest to check. Package contents, bindings and unresolved IDs retain their saved values.

## Archive baseline Generation during migration

Pass `{ archiveGenerationPath: "generation.json" }` to `planNativeOstfpMigration` and `migrateOstfpToNativeDraft`, or pass `archive_generation_path="generation.json"` to their Python equivalents. The path must select a Generation document in the checked Manifest. The draft project keeps the exact baseline ZIP as history and removes the selected declaration, its bindings, and assets bound only to archived documents from the active package. Shared active assets are kept. Use the existing history restore API to reopen the original baseline project.

### Author a request from an archived Generation candidate

Restore the original package from the migration history. Migrate the selected bound snapshot to create a fresh Context, then author a request against that snapshot. For example, for the output of a historical candidate in the restored package:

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

Supply a track and range from the newly migrated snapshot. The SDK returns the new request and its explicit historical lineage. The fixed example 12 check verifies the new Context identity and checks that reusing the historical request ID is rejected in TypeScript.

After extracting the fixed baseline and building the TypeScript SDK, run the [complete history-to-candidate example](../examples/sdk/generation_from_history.mjs) with `node examples/sdk/generation_from_history.mjs`. It checks the restored archive and request binding, submits a deterministic one-note edit to the candidate authoring API, and prints the artifact identities and the archived Expression report path. The candidate remains available for an explicit adoption decision by the host.

An optional argument selects an installed SDK entry point. The offline distribution checker uses this argument to run the same example against the freshly installed npm archive and stores its output in `verification.json`.

Direct Clip velocity writes that change a value reject a current document-scoped Core extension with `SDK.UNSUPPORTED_FORMAT`. The error points to the extension namespace. The same check applies when a package writer delegates to the direct Clip writer. For current object-scoped extensions, a write is supported when every reference resolves uniquely to an unaffected Note, Clip or Track. Changed Notes and their containing Clip and Track trigger the same review diagnostic, as do unresolved or unsupported references. The bounded Core 5.4 note split writer uses the same check for each source Note being split, including the Note whose ID is reused by the first fragment.

## Extract baseline companions for migration review

Use `extractOstfpMigrationReviewCompanions(source, limits, maxExtractedBytes)` or `extract_ostfp_migration_review_companions(source, limits, max_extracted_bytes)` to retrieve exact members flagged for Production or companion review by baseline migration preflight, including unsupported supplements, required opaque documents, and a Score flagged with `vocal-references-unverified`. The result includes the original ZIP and its identity, each blocker and member's exact bytes and identity, and the total extracted member length. The extraction limit is independent of ZIP inspection limits. An exceeded limit raises `SDK.RESOURCE_LIMIT`. The evidence reissue decision remains available through the existing evidence API. The migration planner and writer accept archiveOptionalSupplementPath (TypeScript) or archive_optional_supplement_path (Python) to explicitly keep one optional supplement in the exact source ZIP history. Required supplements are ineligible.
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

Draft OSTFP migration to the 6.0 candidate resolves Core resources through the inspected package's explicit Manifest bindings when verifying the Score. Standalone Core migration continues to require a self-contained Score for this conversion.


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

## Identify a recording chosen by the user

`auto info = ostf::inspectSuppliedCoreResource(score, resourceId, supplied);`

`let info = inspect_supplied_core_resource(&score, resource_id, &supplied)?;`

Pass two ByteSequence snapshots with separate byte limits and the exact resource ID. Each snapshot remains available to the caller. The result identifies the score and the selected file by byte length and SHA-256 (32 bytes each). It also returns the declared ID, kind, literal URI and optional digest. An absent ID yields SDK.UNRESOLVED_RESOURCE, malformed or duplicate declarations yield SDK.INVALID_STRUCTURE, and a digest mismatch yields SDK.STALE_ARTIFACT.

C++ returns the two byte counts and lowercase hexadecimal digests as ArtifactIdentity values. An absent declared digest is represented by std::nullopt. Capture each input with its own limit before calling the operation.

[C++](cpp/README.md) · [check_recording.cpp](../examples/sdk/check_recording.cpp) · [Rust](rust/README.md) · [check_recording.rs](rust/examples/check_recording.rs)

<a id="replace-saved-vst3-or-clap-state"></a>

## Replace saved plug-in state

Stable OSTFP state storage contract for TypeScript, JavaScript and Python. A host can stage the bytes of one preset edit, reopen the candidate and retain the prior archive for Undo. Native state application and playback have their own checks. [SDK scope](SCOPE.json)

`replaceOstfpPluginState(source, expected, limits, channelId, deviceId, pluginFormat, pluginId, state)` returns a `Promise<ByteSequence>`. Python's `replace_ostfp_plugin_state(source, expected, limits, channel_id, device_id, plugin_format, plugin_id, state)` returns a `ByteSequence`. Pass the exact base ZIP identity, the saved channel and device IDs, a format of `vst3`, `clap` or `au`, the exact stored plug-in ID, and nonempty native state bytes captured by the host.

The writer stages an OSTFP 2.0.0 with a single Production companion. The device must have an exclusive local `pluginState` binding with a declared digest and length. The writer updates the state member, both digest and length declarations, and the Manifest's Production digest. It reopens the result. Other member bytes and binding descriptors are preserved. Identical input state returns the original ZIP bytes.

A changed base ZIP yields `SDK.STALE_ARTIFACT`. A different plug-in ID or empty state yields `SDK.INVALID_ARGUMENT`. A missing device or state binding yields `SDK.UNRESOLVED_RESOURCE`. Shared state, other companion dependencies, history, external assets, or opaque Production dependencies require separate review and yield `SDK.UNSUPPORTED_FORMAT`. The host authorizes the write, captures native state, and owns commit and Undo. [Archive replay and native reference example](../examples/sdk/tools-editing/README.md#replace-one-saved-device-state)

An existing AAX device remains readable as saved Production data. Its format declaration and bound state bytes survive an edit to a different supported device in the same package. AAX state replacement through this API returns SDK.INVALID_ARGUMENT. [Preservation check](../examples/sdk/tools-editing/check_opaque_plugin_state.py)

<a id="assess-native-restore"></a>

## Assess native restoration before applying state

The stable Plugin API `assessOstfpNativeRestore(project, request)` and `assess_ostfp_native_restore(project, request)` lets a DAW show why a saved instrument cannot be restored or what the host needs to check next. Pass an inspected OSTFP and a request with `expectedArchiveSha256`, `channelId`, `deviceId` and the observed `renderer`. A completed scan with no match uses explicit `null` or Python `None`.

- `blocked` reports an archive, device, renderer or state check that failed, with a reason and a finding containing `code`, `pointer`, `targetId` and `cause`.
- `requires-check` asks the host to apply and verify native state, or to review the renderer version first if the declared version differs or is missing. The result carries the archive identity and any verified renderer and saved state identities.
- A malformed request raises `SDK.INVALID_ARGUMENT`. A stale archive is refused before returning saved-state metadata.

The host supplies the renderer observation and verifies restoration by applying the state and checking readback or playback. [Compatibility scope](SCOPE.json) · [Independent replay](../examples/sdk/check-native-restore-preflight.py)

## Read saved sidechain controls

Use `project.inspectProductionSidechain(connectionId)` or Python's `project.inspect_production_sidechain(connection_id)` to get an `OstfpProductionSidechain`. The immutable result names the source channel and its saved width, gain, pan and mute, the target channel, device and port, and the connection gain, tap point, mute-follow and enabled flag.

To populate a device's sidechain panel, call `project.inspectProductionSidechains(deviceId)` or Python's `project.inspect_production_sidechains(device_id)`. The immutable list follows Production document order and includes disabled connections. A known device with no saved connections returns an empty list or tuple. An invalid ID yields `SDK.INVALID_ARGUMENT`. An unknown device or unresolved Production routing yields `SDK.UNRESOLVED_RESOURCE`. Each connection uses the same checks as the single-connection reader.

Use the saved source gain and pan when preparing a post-fader detector signal. Read the TypeScript field `sourcePan` or the Python field `source_pan`. The saved pan ranges from −1 to +1. A source without declared pan omits the TypeScript field and returns Python `None`. Both taps follow the source device chain. Only the post-fader tap includes the channel gain and pan, using the host's pan law. The host evaluates playback automation and checks the live native port separately. An invalid ID yields `SDK.INVALID_ARGUMENT`. An unresolved or cyclic route yields `SDK.UNRESOLVED_RESOURCE`. The reader reports `SDK.INVALID_STRUCTURE` for invalid saved controls. [Reference host test](../tools/check_production_wave_binding.py)

## Read a saved native Audio Region placement

Call `project.inspectNativeAudioRegionPlacement(regionId, maxChecks)` or Python's `project.inspect_native_audio_region_placement(region_id, max_checks)` to get an `OstfpNativeAudioRegionPlacement`. It identifies the owning channel and Production document, the bound audio asset, its declared sample rate, and the source frame offset and count. The exact start and exclusive end use the source Score clock at that rate. Each endpoint carries its Source Tick, exact numerator and denominator strings, and the nearest-even sample index.

For example, a host can place a detector Region starting at Tick 33 in a 128 BPM, 960 PPQ Score. At 48 kHz the exact start is 12375/16 frames. The host can use the fraction to position its interpolator and can use the document path and source asset ID to resolve audio bytes. The query reads the saved placement of native-mode Regions, including muted Regions. Apply effective selection, mute and fades in the host.

The budget covers the Region lookup and tempo integration. An invalid argument yields `SDK.INVALID_ARGUMENT`, a missing Region or bound audio source yields `SDK.UNRESOLVED_RESOURCE`, and a fitted Region yields `SDK.UNSUPPORTED_FORMAT`. Invalid timing, sample-rate metadata or crop range yields `SDK.INVALID_STRUCTURE`. Reaching the work or precision limit yields `SDK.RESOURCE_LIMIT`.

Use `project.inspectNativeAudioRegionPlacements(regionIds, maxChecks)` or Python's `project.inspect_native_audio_region_placements(region_ids, max_checks)` to schedule several native Regions. The immutable result follows the requested order, including repeated IDs. The SDK looks up the Regions in one pass and integrates each distinct endpoint once per sample rate with a shared check budget. Empty input returns an empty result. An unresolved or unsupported Region fails the whole request.

Use `project.inspectNativeAudioRegionFrames(regionId, sourceTicks, maxChecks)` or `project.inspect_native_audio_region_frames(region_id, source_ticks, max_checks)` to find the exact frame inside a bound native crop. Pass integer ticks, rational pairs or the exact fractions returned by the Plan output-frame query. Results follow input order and retain duplicates. The clock starts at the Region's saved crop offset and integrates the Score's tempo map at the asset's own sample rate. A position outside the half-open Region span or at or beyond the end of the crop returns `null` in JavaScript or `None` in Python. The host still applies playback selection, fades, gain and resampling.

In the reference fixture, Plan output frame 79 at 48 kHz maps to native asset frame 143483/2560 in a 44.1 kHz crop. Output frame 31 falls beyond that crop. The repeated Visit starts reading from its original Source Tick again. Both APIs bound exact fraction parts at 4096 bits and use the caller's check limit for region lookup, queries and tempo integration.

For a seek or render block, pass its absolute output frame indices to the Plan query, then use the returned Source Ticks in the native crop query. The PCM16 reference reads the preceding asset sample at each fractional position and writes silence for an empty position. Its out-of-order blocks reproduce the same samples as the corresponding parts of the continuous read. [Runnable PCM comparison](../tools/check_production_wave_binding.py)

## Read the source frame of a fit Audio Region

Use `project.inspectFitAudioRegionFrame(regionId, sourceTick, maxChecks)` or `project.inspect_fit_audio_region_frame(region_id, source_tick, max_checks)` to position a waveform cursor or a resampler for a saved fit Region. Pass an integer Source Tick in the Region's half-open interval. A 62-frame crop starting at source frame 5 and spanning 3 Ticks maps one Tick after the Region start to 77/3.

The immutable `OstfpFitAudioRegionFrame` gives the Region and channel IDs, Production document path and bound asset ID, the queried Source Tick, and the reduced numerator and denominator as decimal strings. It also exposes the saved `pitchPolicy` as `followRate` or `preserve`. The host chooses its sampling and pitch processing. The query leaves the package byte-for-byte intact.

```ts
const phase = project.inspectFitAudioRegionFrame("take-region", 2, 64);
console.log(phase.sourceFrame.numerator, phase.sourceFrame.denominator);
```

```python
phase = project.inspect_fit_audio_region_frame("take-region", 2, 64)
print(phase.source_frame.numerator, phase.source_frame.denominator)
```

The check limit bounds the Region lookup. Invalid arguments and out-of-range Ticks yield `SDK.INVALID_ARGUMENT`. Missing regions or unbound media yield `SDK.UNRESOLVED_RESOURCE`. A native Region yields `SDK.UNSUPPORTED_FORMAT`. Invalid timing, pitch policy or a crop beyond the asset yields `SDK.INVALID_MANIFEST`. Exhausting the lookup allowance yields `SDK.RESOURCE_LIMIT`. [Runnable reference test](../tools/check_production_wave_binding.py)

### Map several fit playback positions in one lookup

Call `project.inspectFitAudioRegionFrames(regionId, sourceTicks, maxChecks)` or `project.inspect_fit_audio_region_frames(region_id, source_ticks, max_checks)`. Each Source Tick can be a nonnegative safe integer, a pair of safe integers, or the exact fraction returned by the Plan output-frame query. In the same crop example, querying positions 3/2, 2 and 3/2 returns source frames 46/3, 77/3 and 46/3, in that order.

Pass `point.sourceTick` in JavaScript or `point.source_tick` in Python directly into the fit batch. The exact fraction uses canonical ASCII decimal strings for a nonnegative numerator and a positive denominator. Each part is limited to 4096 bits. Invalid input yields `SDK.INVALID_ARGUMENT`. A reduced source-frame fraction exceeding that precision yields `SDK.RESOURCE_LIMIT`.

```ts
const frames = project.inspectFitAudioRegionFrames("take-region", [[3, 2], 2, [3, 2]], 64);
```

```python
frames = project.inspect_fit_audio_region_frames("take-region", [(3, 2), 2, (3, 2)], 64)
```

The immutable result contains reduced numerator and denominator strings for each position. The shared budget counts both visited Regions and requested positions. An empty request returns an empty result. A malformed pair or any position outside the Region fails the entire request. Use the single-position query when you also need the saved pitch policy and source identifiers.

## Map Plan output frames to source positions

Use `project.inspectPlanSourceTicks(planId, outputFrames, sampleRateHz, maxChecks)` or `project.inspect_plan_source_ticks(plan_id, output_frames, sample_rate_hz, max_checks)`. Pass zero-based safe integer frame indices measured from the start of an ordered finite Performance Plan. The SDK follows Visit ordinals and source segment order and integrates the saved tempo map at the chosen sample rate. Exact boundaries belong to the following segment. The Plan end is excluded.

Each immutable `OstfpPlanSourceTick` reports the output frame, Visit ID, zero-based segment index and original Source Tick as reduced numerator and denominator strings. The result preserves request order and duplicates. Visit durations accumulate without rounding between segments. Use the fractions to map a fit Region or evaluate automation in the host.

```ts
const positions = project.inspectPlanSourceTicks("fade-plan", [24, 55], 48_000, 128);
```

```python
positions = project.inspect_plan_source_ticks("fade-plan", [24, 55], 48_000, 128)
```

In the reference fixture those output frames map to Source Ticks 1009/500 in the first Visit and 1/75 in its repeat. Invalid arguments and out-of-range frames yield `SDK.INVALID_ARGUMENT`. Missing or invalid finite plans and tempo maps yield `SDK.INVALID_STRUCTURE`. Work and precision ceilings yield `SDK.RESOURCE_LIMIT`. An empty frame list returns an empty result. [Runnable reference test](../tools/check_production_wave_binding.py)

The timing query works on a score-only OSTFP. It reads the exact decimal BPM token stored in the Score. The Visit ordinal controls playback order even when the JSON array is stored in a different order.

## Check a saved sidechain against a live native input

Call `project.inspectNativeSidechainBinding(connectionId, port)` or Python's `project.inspect_native_sidechain_binding(connection_id, port)`. Pass an `OstfpNativeSidechainPort` built from one observed sidechain input on the loaded device. Supply the project device ID, native format, plug-in ID, port ID and positive integer channel count. The host supplies the saved port identifier corresponding to the observed port and rechecks it after a device or bus configuration change. Compare exact identifiers and never infer port identity from a name.

The result is `matched`, `disabled`, `device-mismatch`, `port-mismatch` or `width-mismatch`. The comparison checks the saved native renderer and plug-in identity, then the port ID and source width, then the saved enabled flag. Malformed input yields `SDK.INVALID_ARGUMENT`. A missing connection for that device, unavailable Production routing or a cycle yields `SDK.UNRESOLVED_RESOURCE`. The SDK compares supplied metadata. The host still owns port discovery, activation, audio conversion and processing.

The reference tests use live CLAP, VST3 and AUv3 inputs. The host adapter supplies its port mapping in each case. [CLAP replay](portable-dsp/README.md#try-the-optional-clap-sidechain-compressor) · [VST3 replay](../examples/sdk/tools-editing/README.md#check-a-live-vst3-auxiliary-input) · [AUv3 replay](../examples/sdk/tools-editing/README.md#check-an-au-auxiliary-input)

## Edit a saved sidechain connection gain

`replaceOstfpSidechainGain(source, expected, limits, connectionId, targetDeviceId, gainDb)` returns a `Promise<ByteSequence>`. Python's `replace_ostfp_sidechain_gain(source, expected, limits, connection_id, target_device_id, gain_db)` returns a `ByteSequence`. Pass the exact base ZIP identity, the saved `sidechainConnections[].id` and `targetDeviceId`, and a finite gain from −120 to +24 dB inclusive.

For example, lowering the saved detector feed of a compressor by about 6.02 dB halves its detector signal amplitude. The writer stages `gainDb` and the Manifest's Production digest, then reopens the candidate. The route's enabled flag, tap point and device state are preserved, along with all other member bytes. A gain that matches the saved value returns the original ZIP. The host owns persistence and Undo. [Reference replay](portable-dsp/README.md#try-the-optional-clap-sidechain-compressor)

A changed base ZIP yields `SDK.STALE_ARTIFACT`. An invalid gain or different target yields `SDK.INVALID_ARGUMENT`. An absent or ambiguous route, unresolved routing or a cycle yields `SDK.UNRESOLVED_RESOURCE`. The scoped writer accepts a single Production companion in OSTFP 2.0.0. Additional companion documents, history, external assets, Audio Model or opaque host extensions yield `SDK.UNSUPPORTED_FORMAT`.

An invalid gain in the selected saved connection yields `SDK.INVALID_STRUCTURE`.

## Bind the original Production WAV

TypeScript and JavaScript use `bindOstfpProductionWave(source, expected, limits, resourceId, assetId, memberPath, wav)` and receive a `Promise<ByteSequence>`. Python uses `bind_ostfp_production_wave(source, expected, limits, resource_id, asset_id, member_path, wav)` and receives a `ByteSequence`. Pass the reviewed ZIP identity, the saved Production resource ID, a new Manifest asset ID and member path, and the original PCM WAVE bytes.

The writer checks the saved SHA-256, length, sample rate, and frame and channel counts. It adds the WAV and its Manifest binding to an OSTFP 2.0.0 with Production and optional Musical Expression and Portable DSP companions. Existing members and bindings retain their original bytes. The host owns preview, conditional save and Undo.

For an OSTF Package Evidence companion, pass a final optional `ProductionWaveEvidenceReview` object in TypeScript or the Python keyword `review=ProductionWaveEvidenceReview(...)`. Supply a fresh history ID and path, a new ID for every evidence role, and a byte limit per evidence document. The candidate stores the exact pre-edit archive in history and reissues only the package-level evidence declarations. Its reproducibility assertion is unknown. Existing generation results and observed reproduction claims remain outside this operation. Without a review, active evidence is rejected.

The reference example saves the bound OSTFP and restores its pre-edit snapshot to separate paths. With a review file whose `historyId` is `before-bind`, run these commands from the repository root after building the TypeScript SDK. Supply the source WAV that matches the package's Production asset metadata.

```sh
node examples/sdk/tools-editing/bind-production-wave.mjs original.ostfp bound.ostfp take pkg-take recordings/recovered.wav take.wav review.json
node examples/sdk/tools-editing/bind-production-wave.mjs --restore-history bound.ostfp restored.ostfp before-bind
```

Both commands require a new output path. The restored file contains the original OSTFP bytes. In a DAW, connect restoration to the host's existing revision-checked save and Undo transaction.

A changed archive yields `SDK.STALE_ARTIFACT`. A resource that is missing or already bound yields `SDK.UNRESOLVED_RESOURCE`. Mismatched audio, a duplicate package asset ID or a colliding member path yields `SDK.INVALID_ARGUMENT`. Package path and limit errors use the existing ZIP diagnostics. [Reference example](../examples/sdk/tools-editing/bind-production-wave.mjs)

## Stage a native Audio Region crop

`stageOstfpNativeAudioRegionCrop(source, expected, limits, regionId, sourceStartFrame, sourceFrameCount, maxChecks, review?)` returns a `Promise<ByteSequence>`. Python's `stage_ostfp_native_audio_region_crop(source, expected, limits, region_id, source_start_frame, source_frame_count, max_checks, *, review=None)` returns a `ByteSequence`. Use the identity of the OSTFP that the user reviewed. The zero-based start and positive count are measured in source WAV frames. The ZIP limits apply to the input and candidate, and the placement check budget applies to each inspection.

The operation handles a bound native PCM WAV in device-free Production. It updates existing Production digest pins in Expression and Portable DSP documents limited to resource declarations and empty vocabulary, lane or graph lists. Other companion content, Audio Take Groups, Audio Model, automation and host extensions require a wider edit contract. Placement on the song timeline and WAV member bytes are preserved. An unchanged crop returns the exact source bytes. For active package evidence, provide the same review contract as WAV binding. The pre-edit archive goes into history and new package evidence describes the changed candidate.

Crop, move and Visit Comp edits preserve the original decimal spelling of unrelated Manifest metadata when updating its Production digest.

A stale identity yields `SDK.STALE_ARTIFACT`. An unresolved region or binding yields `SDK.UNRESOLVED_RESOURCE`. An invalid or out-of-range crop yields `SDK.INVALID_ARGUMENT`, unsupported dependencies yield `SDK.UNSUPPORTED_FORMAT`, and exhausted bounds yield `SDK.RESOURCE_LIMIT`. The host can reopen the candidate to preview placement, then conditionally save it against its current revision and attach Undo to the accepted change.

Both editors compare the bound PCM WAV with the saved Production audio layout before returning a candidate, including for a no-op. A conflicting frame count or declared channel count yields `SDK.INVALID_STRUCTURE` with a pointer to the Production asset field. A WAV at a different sample rate uses the existing unsupported-format diagnostic. [Editing contract and replay](AUDIO_CLIP_EDITING.ja.md)

```sh
node examples/sdk/tools-editing/bind-production-wave.mjs --crop bound.ostfp cropped.ostfp room-region 3 3 crop-review.json
```

[Reference example](../examples/sdk/tools-editing/bind-production-wave.mjs)

## Stage a native Audio Region move

`stageOstfpNativeAudioRegionMove(source, expected, limits, regionId, startTick, maxChecks, review?)` returns a `Promise<ByteSequence>`. Python's `stage_ostfp_native_audio_region_move(source, expected, limits, region_id, start_tick, max_checks, *, review=None)` returns a `ByteSequence`. Pass the reviewed OSTFP identity and the new nonnegative Source Tick. The operation preserves the region duration, channel, source frame window and WAV bytes. It uses the same dependency, review and limit policy as crop staging.

A negative, nonintegral or unsafe start, or a region end outside the safe Source Tick range, yields `SDK.INVALID_ARGUMENT`. Moving to the current start returns the original bytes. Reopen the candidate to preview the new sample-frame location, then let the host confirm the save against the reviewed revision and record Undo.

Ordinary Audio Regions may overlap. Their authored fade lengths and source windows are preserved. Invalid saved fades yield `SDK.INVALID_STRUCTURE` with a pointer to the relevant field. Audio Take Groups remain outside this editing scope, and the candidate does not add a crossfade.

```sh
node examples/sdk/tools-editing/bind-production-wave.mjs --move bound.ostfp moved.ostfp room-region 240 move-review.json
```

[Reference example](../examples/sdk/tools-editing/bind-production-wave.mjs)

## Stage or clear an Audio Take Group selection for one Visit

`stageOstfpAudioVisitCompSelection(source, expected, limits, groupId, planId, visitId, compId, maxChecks, review?)` and `clearOstfpAudioVisitCompSelection(source, expected, limits, groupId, planId, visitId, maxChecks, review?)` return `Promise<ByteSequence>`. Python's `stage_ostfp_audio_visit_comp_selection(source, expected, limits, group_id, plan_id, visit_id, comp_id, max_checks, *, review=None)` and `clear_ostfp_audio_visit_comp_selection(source, expected, limits, group_id, plan_id, visit_id, max_checks, *, review=None)` return `ByteSequence`.

Pass the reviewed OSTFP bytes and their identity, the Audio Take Group ID, the finite Performance Plan ID and the Visit ID. The group's Source Tick range must intersect that Visit. Supply a Comp ID from the same group to select its materialized output, or pass `null` in JavaScript and `None` in Python to save explicit silence. Calling the clear API removes the matching row so the Visit follows the group's saved selection. Editing one Visit keeps the other Visit rows, the saved group selection, the Score and the WAV members. Repeating the same explicit setting or clearing an absent setting returns the original archive bytes.

When a changed override selects an audible Comp, the SDK confirms that its output slices in the selected Visit have resolved audio bindings. This also covers clearing an override to reveal the saved Comp. A missing binding yields `SDK.UNRESOLVED_RESOURCE` with the asset ID in the message and a pointer to the Comp's output Region list. An explicit silence selection can be staged while other Comp media is absent. After binding the correct WAV, retry with the new archive identity. [Editing contract and replay](TAKE_COMP_EDITING.ja.md)

These writers handle OSTFP with one Production Session and optional Portable DSP and Expression companions. An Expression document may contain authored Source Tick lanes with inline basic dimensions that target the song or existing Core Tracks. The SDK verifies lane scopes and keeps their authored data. A Portable DSP document may contain gain, hard-clip saturation or fixed-kernel FIR effects or utilities with one required main input and no graph parameters. Production may route supported graphs as enabled portable effects on uniquely mapped Audio Track slots. Native plug-in state is unsupported. The SDK preserves saved device order and bypass flags and checks routing and bound kernel dependencies without executing the graphs. Existing Production digest pins are refreshed along with their Manifest digests. Unpinned documents and bound resources retain their original bytes. Expression interpretations, reports, Production targets, unsupported DSP routing or graph types, unsupported companion roles, Audio Model, other automation and host extensions yield `SDK.UNSUPPORTED_FORMAT`. An obsolete archive identity yields `SDK.STALE_ARTIFACT`. An unknown Comp, a group outside the Visit, or an unresolved DSP kernel dependency yields `SDK.UNRESOLVED_RESOURCE`. Invalid arguments or saved structure yield `SDK.INVALID_ARGUMENT` or `SDK.INVALID_STRUCTURE`. The ZIP limits apply to both archives, and `maxChecks` caps each validation or Visit inspection. A check exceeding its limit yields `SDK.RESOURCE_LIMIT`. The candidate is suitable for preview. The application owns revision-checked Save and Undo.

Step and linear channel gain and pan automation are supported on the detector source and on the Audio Tracks and Buses in its supported source path. The writer preserves the lanes and counts each lane and point against the check budget. Evaluate the controls at the original Source Tick for each output position. The saved channel controls supply the values before the first points, and a held value includes a step at a skipped Source Tick. The reference hosts interpolate a continuous authored ramp between integer Tick evaluations at each frame's fractional Source Tick. Upstream channel controls are applied before summing into the next Bus and affect both taps of the detector Bus. Only the post-fader tap includes the detector Bus's own gain and pan. This writer rejects automation on other targets.

The Visit writer also preserves step mute automation on Buses in the supported detector path. At each Source Tick, an upstream Bus's effective mute gates its outgoing mixer routes. On the Bus connected to a detector port, effective mute gates ordinary output and gates the detector signal only when `followMute` is true. Each jump and repeat resolves mute from the original Source Tick.

For example, when two tracks feed an upstream Bus and a third track feeds the detector Bus directly, muting the upstream Bus removes the first two tracks from the detector mix. With `followMute` disabled, the detector still receives the third track while the detector Bus itself is muted. The [runnable reference test](../tools/check_production_wave_binding.py) checks that result across a source jump and repeated Visit.

The supported step mute can also target a source Audio Track in the detector path. At the effective mute point its ordinary output and Sends stop contributing to the mix. If the track feeds a detector port directly, that detector feed follows the connection's mute policy. The writer preserves the automation lane when it clears or changes a Visit selection.

A mute point inside a continuous Visit uses the same Source Tick lookup as a segment entry. The reference hosts apply the new step value at the first output frame whose mapped source position reaches the point. They use the original source position again at the repeat, including when the start falls between output sample times.

Region gain and mute lanes can be preserved for ordinary native Audio Regions on detector source tracks with a bound audio source. Apply those controls within the Region's half-open lifetime before channel effects and mixer controls, including when the channel feeds the detector directly. The Visit edit preserves the Region, its automation points and its original media. Managed Comp outputs and Take candidates cannot carry Region automation.

For a time-varying Region gain and a source FIR effect, evaluate the gain at each frame's mapped Source Tick before feeding the source effect. A linear lane interpolates in decibels before the host converts it to an amplitude multiplier. The reference hosts compare the resulting detector input across the source jump and the repeat.

Visit editing also preserves Region automation for bound ordinary Regions in fit mode with followRate pitch policy. The host maps the Region's half-open Source Tick span linearly to the selected source frame window and applies the Region gain at the same Source Tick. The reference hosts round down fractional source frames for the test. The format leaves sampling and resampling to the host. This edit subset excludes pitch-preserving fit.

When ordinary Regions overlap on a detector source track, apply each Region's controls to its own signal before summing into the shared channel effects. Muting one Region suppresses its new input. The channel effects can still return audio from earlier inputs, and the other Regions continue to contribute.

A graph containing a single compressor can feed a mono sidechain into its stereo detector through an explicit unity duplication matrix. A same-width detector can connect directly. A separate Audio Track without incoming mix or detector routes can supply either tap. Its device slots may contain enabled graphs with a single fixed gain, hard-clip or fixed-coefficient FIR node each. A mono or stereo detector Bus can receive two or more Audio Track or Bus routes through main outputs or Sends enabled in the saved state or by automation. Every upstream Bus must also receive two or more routes. Mixer inputs can connect mono or stereo sources to mono or stereo Buses. The source Audio Tracks have no incoming mix or detector routes. Feedback and incoming sidechains are outside this source path. Its channels may each use a serial chain of the supported source effects within the check budget. Each Bus processes its effects after summing its inputs. An upstream Bus sends its post-fader signal along its output route. The writer retains device order, bypass, detector connection, tap point and mute policy. Both detector taps take the signal after source effects. The post-fader tap also includes the detector channel's fader and pan. Unsupported routing yields `SDK.UNSUPPORTED_FORMAT`. A required detector with no enabled connection yields `SDK.UNRESOLVED_RESOURCE`. The reference hosts assemble detector PCM from the selected Visit and pass it to the serial renderer. [Runnable reference test](../tools/check_production_wave_binding.py)

For mixed-width mixer routes, the writer preserves channel widths, gain and pan intent. The host applies its channel mapping, downmix and pan law and reports any rendering incompatibility. Production Session §22.3 leaves the pan law to the host. A direct detector connection and its graph input still require matching channel widths. [Inherited specification](../baseline/OSTF_5.4.0_GitHub_Release.zip)

At a Source Tick where a Send becomes enabled and its source channel becomes muted, both effective controls apply. The Send adds no detector signal until the channel unmutes. Other routes into the detector Bus continue to contribute.

A Send branches from its saved pre- or post-fader tap, applies its own gain, and keeps the main output separate. Muting its source or disabling the Send removes that contribution. For Sends into the detector source path, the writer preserves step and linear gain automation and step enabled automation. Playback uses original Source Ticks. A Send that is saved disabled but can become enabled counts as a dependency and is checked before staging. Sends that stay disabled are retained in the session and do not count as feeds.

FIR coefficients count toward the Visit dependency check budget. The detector source accepts inline coefficients, little-endian binary64 coefficients in an asset bound by the Manifest, or an explicit window of a bound Production WAV. The WAV graph must pin the Production Session. Its rate, channel mapping and frame window must agree with the saved asset and the WAV header. A missing binding yields `SDK.UNRESOLVED_RESOURCE`. A byte count inconsistent with the declared number of taps, an inconsistent WAV window or a nonfinite coefficient yields `SDK.INVALID_STRUCTURE`. The reference hosts keep the FIR state through adjacent output frames in a single invocation, including a source jump or Visit boundary. A separately started render starts with zero history.

A parallel stereo WAV kernel on a Bus input counts both channels against the DSP dependency check budget. In the reference fixture, the FIR runs before that track's fader and the Bus sum. The other Bus input continues to contribute if the edited Visit selects explicit silence for the first track.

With active package evidence, pass the same review used by WAV binding. The review supplies a new history ID and member path, a fresh ID for each active evidence role, and a byte limit per evidence document. The candidate retains the original OSTFP in history and reissues evidence for the updated Manifest. Missing review yields `SDK.UNSUPPORTED_FORMAT`. Incomplete or reused IDs yield `SDK.INVALID_ARGUMENT`. A reviewed no-op returns the original bytes. The CLI accepts the review JSON as the final argument.

```sh
node examples/sdk/tools-editing/bind-production-wave.mjs --visit-comp bound.ostfp alternate.ostfp room-group fade-plan fade-repeat alternate-comp
node examples/sdk/tools-editing/bind-production-wave.mjs --visit-silence alternate.ostfp silent.ostfp room-group fade-plan fade-repeat
node examples/sdk/tools-editing/bind-production-wave.mjs --clear-visit-comp silent.ostfp restored.ostfp room-group fade-plan fade-repeat
```

[Reference example](../examples/sdk/tools-editing/bind-production-wave.mjs)

<a id="tools-plugin-group-example"></a>

## Inspect Tool operations and plug-in parameters

Read the shared fixtures from the repository root after installing the SDK. The Tools entry selects revision 2 for note velocity editing. The Plugin entry reads the CLAP fixture's wet-mix value of 25.5 percent.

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

## Read a typed plug-in parameter catalog

`parseDraftToolParameterCatalog(source: Uint8Array): DraftToolParameterCatalog` and `parse_draft_tool_parameter_catalog(source: bytes) -> DraftToolParameterCatalog` validate one draft catalog from the host. The typed parameter rows contain an ID, name, capabilities and a numeric, boolean or choice domain. A readable row supplies its current value. Numeric rows carry a unit and can declare a linear native interval. Semantic metadata is optional and identifies its source.

The input is one UTF-8 JSON object of at most 65,536 bytes. Invalid domains, access flags, values, revisions or duplicate IDs yield `SDK.INVALID_STRUCTURE` with a JSON Pointer. Oversized input, duplicate JSON keys and numeric representation errors use the shared JSON diagnostics. This parser reads descriptions and current values. Applying a value or scheduling automation requires host authorization and an adapter.

[Runtime contract](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) · [Live and shared fixture examples](../examples/sdk/tools-editing/README.md#read-a-typed-parameter-catalog)

## Read a Global Mix inventory

Pass the inventory object from a successful pipe or MCP reply as UTF-8 JSON to `parseDraftGlobalMixInventory(source: Uint8Array): DraftGlobalMixInventory`. For example, a mix inspector can show a vocal track, its loaded EQ and the route to the master at the same project revision.

The parser accepts up to 131,072 bytes. It checks unique track and instance IDs, catalog identity and values, and track and external routing references. An inconsistent snapshot raises SDK.INVALID_STRUCTURE with a JSON Pointer. The shared JSON parser reports duplicate keys and invalid numbers. The parser accepts partial host-authorized views and relies on the host for access checks and freshness at the time of an edit.

`parse_draft_global_mix_inventory(source: bytes) -> DraftGlobalMixInventory` is the corresponding Python API. Both SDKs validate embedded catalogs within the inventory's 131,072-byte budget. The separate parsers for standalone catalogs retain their 65,536-byte limit.

[Shared fixture](fixtures/tool-global-inventory.json) · [TypeScript example](typescript/tests/tool-global-inventory.test.mjs) · [Python example](python/tests/test_tool_global_inventory.py)

## Select Global Mix parameter targets

Use selectDraftGlobalMixParameters in TypeScript or select_draft_global_mix_parameters in Python with a validated inventory. Filters combine by exact match. They cover track identity, type and declared role, direct routing to a track, instance identity, format, product, plug-in kind, parameter semantic ID and source, type and unit. An empty filter lists the parameters present in the authorized catalogs.

For example, select the dB gain controls of vocal tracks directly routed to the main mix. Set writableOnly to require both the observed read and write flags. Selection returns explicit target IDs and the project and catalog revisions. The host must recheck access and freshness when handling a later edit.

```ts
const selection = selectDraftGlobalMixParameters(inventory, {
  trackType: "audio", roleId: "vocal", routesToTrackId: "main",
  semanticId: "gain.level", unit: "dB", writableOnly: true,
});
```

Missing declarations cannot satisfy a filter. A route match uses a direct visible track-to-track connection. No matching targets yields an empty array. Unknown filters or invalid filter values raise SDK.INVALID_ARGUMENT.

[Shared filter vectors](fixtures/tool-global-inventory.json)

## Preview Global Mix batch changes

Use previewDraftGlobalMixBatch in TypeScript or preview_draft_global_mix_batch in Python to check a decoded proposal of revision 1 with operation set-global-mix-parameters and target global-mix. Supply the project ID and revision, a reason, optional evidence strings and from one to 256 changes. Each change identifies the exact track, instance, format, plug-in, parameter and catalog revision and gives its before and after values. Numeric values use the parameter's reported unit. Repeated instance and parameter pairs are refused.

The result reports one decision for the batch and one for each checked target, in request order. A rejected batch can contain checked targets along with denied, stale or incompatible targets. Failed targets omit before and after values. The host preview uses an authorized current snapshot and performs no writes or Undo changes. A checked reply is available for review before a future Apply operation.

[TypeScript batch example](typescript/tests/tool-global-batch.test.mjs) · [Python batch example](python/tests/test_tool_global_batch.py) · [Reference transport](../examples/sdk/tools-editing/README.md#preview-a-global-mix-batch)

## Check a typed plug-in parameter proposal

`checkDraftToolParameterProposal(catalog, request, block?): DraftToolParameterDecision` and `check_draft_tool_parameter_proposal(catalog, request, block=None) -> DraftToolParameterDecision` check a decoded draft proposal against the host's current authorized catalog. Decode wire data with `parseDraftToolParameterCatalog` and `parseDraftToolProposalRequest` or their Python equivalents. The supported operations on target `plugin-parameter` are `set-typed-plugin-parameter` for an immediate edit, `automate-typed-plugin-parameter` for steps and `ramp-typed-plugin-parameter` for linear ramps.

When a host constructs the request directly, the revision must be numeric 1. A boolean revision returns `invalid-proposal` in both SDKs.

For automation, pass a `DraftToolParameterBlock` with a host-issued `id` and a positive `frameCount` up to 4,294,967,295. Offsets are whole sample frames from zero up to one less than `frameCount`, with strictly increasing offsets. Numeric values require the catalog's unit. Boolean values and choice IDs use their catalog types and omit the unit.

For a linear ramp, negotiate `offline-linear-render` and pass the host's `linearParameterIds` on the block. Only a numeric parameter listed there and granted both read and automation access is eligible. A point such as `{"frameOffset":508,"durationFrames":8,"value":25}` reaches 25 in the catalog unit at frame 516. The host must support continuation for this example in a 512-frame block. Durations are whole frames in `[1, frameCount]` and points must describe nonoverlapping ramps. Checking a proposal stages no render or file change. [Linear ramp contract](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#linear-ramps-in-an-issued-block)

| Result | Condition |
| --- | --- |
| `invalid-proposal`, `wrong-target` | The operation, input shape or target is invalid or belongs to a different open project or plug-in instance. |
| `denied` | The parameter is absent, unreadable or lacks the required write or automation grant. The host checks this before reporting either revision. |
| `stale`, `catalog-changed` | The project or catalog revision no longer matches, or `before` differs from the current value. |
| `invalid-value`, `stale-block`, `invalid-point` | A unit or value is outside the declared domain, the automation block is absent or mismatched, or a point has an invalid shape or offset. |
| `checked`, `unchanged` | The proposal passes validation, or an immediate edit would keep the current value. |

A `checked` result is read-only. The host still confirms the edit, checks its current grants and native value before dispatch, and manages commit and Undo. [Draft contract](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#typed-edit-proposal-reference) · [Runnable checks](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

## Replace a saved device automation point

`replaceOstfpDeviceAutomationPoint(source, expected, limits, laneId, atTick, value): Promise<ByteSequence>` and `replace_ostfp_device_automation_point(source, expected, limits, lane_id, at_tick, value) -> ByteSequence` stage an edit to one existing point of a numeric device step lane. Supply the exact base ZIP identity, lane ID, integer Source Tick and a normalized value in [0, 1].

The function preserves the other Production tokens, the Score and other member bytes. It updates the Manifest's Production digest and reopens the resulting OSTFP. An equal value returns the original ZIP. It reports `SDK.INVALID_ARGUMENT` for an invalid argument, `SDK.STALE_ARTIFACT` for a different base ZIP, `SDK.UNRESOLVED_RESOURCE` for a missing lane or point and `SDK.UNSUPPORTED_FORMAT` for an unsupported lane shape, companion arrangement or Production dependency. The host owns authorization, commit and Undo. [Save, audio and Undo example](../examples/sdk/tools-editing/README.md#edit-and-undo-a-saved-device-automation-point)

## Insert a saved device automation point

`insertOstfpDeviceAutomationPoint(source, expected, limits, laneId, atTick, value): Promise<ByteSequence>` and `insert_ostfp_device_automation_point(source, expected, limits, lane_id, at_tick, value) -> ByteSequence` stage one new point in a numeric device step lane. Supply the exact base OSTFP ZIP identity, the lane ID, a nonnegative integer Source Tick and a normalized value in [0, 1]. The writer inserts in ascending tick order and preserves existing Production tokens and the other archive member contents. It updates the Manifest's Production digest and checks the reopened point.

An occupied tick or invalid argument returns `SDK.INVALID_ARGUMENT`. A different base ZIP yields `SDK.STALE_ARTIFACT`, a missing lane yields `SDK.UNRESOLVED_RESOURCE`, and an unsupported lane, companion arrangement or dependency yields `SDK.UNSUPPORTED_FORMAT`. Archive and JSON limits still apply. An empty tick receives a point even if its value equals the held value. The host manages conditional save and Undo. [Native playback and Undo example](../examples/sdk/tools-editing/README.md#insert-a-saved-device-automation-point)

## Remove a saved device automation point

`removeOstfpDeviceAutomationPoint(source, expected, limits, laneId, atTick): Promise<ByteSequence>` and `remove_ostfp_device_automation_point(source, expected, limits, lane_id, at_tick) -> ByteSequence` stage removal of an existing point from a numeric device step lane. Supply the exact base OSTFP ZIP identity, lane ID and nonnegative integer Source Tick. The writer removes the point and one separator, updates the Manifest's Production digest, and reopens the archive. Other point tokens and archive member contents are preserved.

At the emptied tick, playback holds the previous point until the next one. If the first point was removed, the saved device lane reports `unresolved-baseline` until the new first point. Removing the only point or passing an invalid argument yields `SDK.INVALID_ARGUMENT`. A missing lane or point yields `SDK.UNRESOLVED_RESOURCE`, a different base ZIP yields `SDK.STALE_ARTIFACT`, and unsupported lane shapes, companion arrangements and dependencies yield `SDK.UNSUPPORTED_FORMAT`. The host manages the conditional save and Undo. [Native removal replay](../examples/sdk/tools-editing/README.md#remove-a-saved-device-automation-point)

## Native melody editing

Create a standalone OSTF 6.0.0 score or replace the complete melody in an exact previous output. Omitted notes are deleted. Keep the original bytes for Undo and check freshness before saving. Other scores, reformatted JSON and manual changes are rejected.

One treble staff, 1–64 bars (default 4/4), 120 BPM, 480 PPQ. Each voice accepts up to 512 MIDI notes (0–127) on a 240-tick grid. Enable chords on creation and reopening for 2–8 distinct pitches with identical endpoints within a voice. Supply a lower voice to overlap independent rhythms on two tracks. Submit both complete lists on every edit. Omitting an existing lower voice is rejected. An empty lower list writes rests. In-place OSTFP editing is unsupported.

[Stable single-voice contract](../examples/sdk/notation-melody/stable.md) · Default 4/4, eighth grid. [Stable chords, voices, meters and rhythm](../examples/sdk/notation-melody/voices.md). Develop adds [partial chord ties](../examples/sdk/notation-melody/voices.md#partial-chord) in both languages. With chords enabled, distinct pitches starting together may end before the longest member only at barlines. Earlier off-bar releases and overlapping attacks in that voice return SDK.INVALID_ARGUMENT. SDK 1.1.27 requires equal end ticks.

[`stageNotationMelody`](../examples/sdk/notation-melody/edit.mjs) · [`stage_notation_melody`](../examples/sdk/notation-melody/edit.py)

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

## Piano grand staff

Write a piano grand staff with one voice per hand. Supply both complete note lists and the full list of note IDs to display on the opposite staff. An empty list restores the default staves. Moving a note moves all tied segments and preserves its hand, track, pitch and timing. Each hand supports chords on the same grid as melody editing. Only exact SDK melody and piano outputs can be reopened. The result is a standalone score. Rendering and in-place OSTFP edits are outside this operation.

[`stagePianoScore`](../examples/sdk/notation-melody/piano.mjs) · [`stage_piano_score`](../examples/sdk/notation-melody/piano.py)

[Move selected piano notes or split and rejoin a beam](../examples/sdk/notation-melody/staff.md) with a reviewed score hash. Staff moves accept playback IDs or written events including graces. The `inspect_beams(source)` helper and `inspect` command list each event’s Source Tick, voice, staff, available action or rejection reason and the reviewed score hash. The additional measures array reports half-open Source Tick ranges, active nominal length, pickup, short final measure and right barline independently. [Meter context](../examples/sdk/notation-melody/staff.md#rest-meter) is also available as measure in inspect_rest_splits and inspect_rest_joins. Its meter object reports numerator, denominator, printedBeats and the effective Source Tick (at). [Written key and fixed clefs](../examples/sdk/notation-melody/staff.md#rest-key) appear in each measure as keySignature (null or signed fifths and at) and clefsByStaff (staff ID to sign and line). Changes of clef within the score return UNSUPPORTED_SOURCE. [Transposition](../examples/sdk/notation-melody/staff.md#rest-transposition) adds writtenToSounding (null or diatonic steps, chromaticSemitones and octaveChange) and soundingKeySignature to each measure. Both staves use one fixed integral interval. Sounding fifths equal written fifths + 7 × chromaticSemitones − 12 × diatonic, without enharmonic normalization. Both keys are null when unspecified and share the same at Tick otherwise. [Ties and staff moves](../examples/sdk/notation-melody/staff.md#rest-linked-notes) appear in linkedNotes for the entire measure across both voices, excluding graces. Each tied or displaced segment reports eventId, playback noteId, voiceId, homeStaffId, display staffId and adjacent tieFromEventId and tieToEventId (null at open ends). An empty list means no such segments. [Chord selection](../examples/sdk/notation-melody/staff.md#chord-selection) uses measure.chordGroups in the overview and both rest queries. Each principal chord segment reports chordGroup, sourceTick, voiceId, homeStaffId, mixedStaves and all members (eventId, noteId, staffId). Simultaneous voices stay separate. An empty array indicates no chords. [Manual ties](../examples/sdk/notation-melody/staff.md#manual-ties) use edit_tie(source, expected_sha256, note_id, source_tick, action) → bytes or preview_tie with the same arguments → dict. Pass the playback ID, absolute Source Tick and split-note or join-note. Inspect manualSplits for ownership. Preview reports tieBefore, tieAfter and both hashes. Removing one request may leave a tie. Reinspect written IDs after editing. [inspect_ties(source, event_id) → dict](../examples/sdk/notation-melody/staff.md#inspect-ties) lists verified split-note or join-note previews and excluded positions for one principal note in the selected bar. startTick and endTickExclusive bound the playback note. measureStartTick and measureEndTickExclusive bound the scan. manualNoteIds lists current requests by chord members. A tie with no requests is automatic. [Beam and grace preservation](../examples/sdk/notation-melody/staff.md#tie-attachments) applies to the Python example’s tie inspection, preview and edit. A lost primary beam break yields BEAM_BREAK_CONFLICT. A changed grace attachment yields GRACE_ANCHOR_CONFLICT. The development SDK now preserves primary breaks directly. The Python example also checks grace ownership and supports SDK 1.1.27. Beam edits use one written event and retain unrelated cuts. [Split a written rest](../examples/sdk/notation-melody/staff.md#split-rest) with `split_rest` or `preview_rest_split` at an absolute Source Tick. [Join adjacent rests](../examples/sdk/notation-melody/staff.md#join-rests) with `join_rests` or `preview_rest_join` using two or more event IDs in one voice and measure. [Inspect split positions](../examples/sdk/notation-melody/staff.md#inspect-rest-splits) with `inspect_rest_splits(source, event_id)` to obtain ordered Source Ticks, both rest values, dot counts and exclusions. [Inspect available rest joins](../examples/sdk/notation-melody/staff.md#inspect-rest-joins) with `inspect_rest_joins(source, event_id)`. This returns verified candidates, exclusions and the reviewed revision for a single rest. Other rests and beam cuts are preserved. The preview_beam helper and --preview option report changed groups, hook directions and source/candidate hashes. Python reference example, no new SDK export.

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

## Dotted rhythms

Both melody and piano editing accept a dotted option. Set it to true for 120-tick steps. Within each bar the remaining note length must match a dotted value exactly. Dotted eighths start on eighth boundaries. Dotted and double-dotted quarters and halves start on beats. Rests stay plain. On reopening, dots or sixteenths select this mode unless overridden. Otherwise the default is 240 ticks. Set false to restore tied spelling for notes on the original grid. Off-grid input is rejected.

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

## Triplets and quintuplets

Each selected beat spans 480 ticks on one track. Divide it into three eighths in the time of two or five sixteenths in the time of four. Use 160 or 96 ticks per slot respectively. Gaps become rests. Chord tones share a slot. Sustained notes tie across slots without new attacks. Omit the group list to keep existing groups or supply the complete replacement list. An empty list removes all groups. Replacements must fit the resulting grid. Duplicate beats, nested groups and other ratios are rejected.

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

## Key signatures and spelling

Replace printed signatures and note names in an exact SDK notation score. Start at measure zero and list changes in increasing order. Positive fifths add sharps and negative fifths add flats. Give a letter only for notes that need a specific spelling. MIDI pitch determines the octave and alteration. One accidental per letter, octave and staff carries through the measure across voices. A tie keeps its spelling without repeating the accidental. Later note edits retain names for unchanged IDs and pitches. Pass two empty lists to restore the original spelling rules.

[`stageNotationSpelling`](../examples/sdk/notation-melody/spelling.mjs) · [`stage_notation_spelling`](../examples/sdk/notation-melody/spelling.py)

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

## Meter changes in notation

For melody and piano, pass ordered triples of measure index, numerator and denominator starting at measure zero. Omit meters to create in 4/4 or retain the previous map. Notes keep their absolute ticks. Shortening the score past a note fails. Tuplets divide a quarter beat in 3/4 or 4/4. Development SDKs also accept [complete two-eighth groups](../examples/sdk/notation-melody/voices.md#grouped-tuplets) in full bars of supported eighth-note meters. Specify the absolute group start. Offsets inside the subdivision are relative to that group. Three-eighth groups and shortened eighth-meter bars return SDK.INVALID_ARGUMENT. Published SDK 1.1.27 does not accept these new placements. For [5/8 and 7/8 regrouping](../examples/sdk/notation-melody/staff.md#beam-regroup) with fixed barlines, stageNotationMelody / stage_notation_melody and stagePianoScore / stage_piano_score on develop regroup existing primary beams automatically. Within-beat breaks follow voice and Source Tick. An unrepresentable break returns SDK.INVALID_ARGUMENT at /notation/spans. Without existing beams or manual splits, request automatic beaming explicitly.

[`stageNotationMelody`](../examples/sdk/notation-melody/meters.mjs) · [`stage_notation_melody`](../examples/sdk/notation-melody/meters.py)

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

## Pickups and additive meters

In melody and piano scores, 5/8 defaults to 3+2 and 7/8 to 2+2+3. For 5/8, 6/8, 7/8, 9/8 or 12/8, append groups of two or three eighths that sum to the numerator. These groups appear in the printed meter and guide automatic beams.

Count the pickup as measure zero. Its length in ticks must be a positive multiple of 240 shorter than the opening bar. It uses the last beats of that bar. The first full measure is labeled 1. Omit the length to retain it, or pass zero to remove it. Tuplets are unavailable in the pickup.

[`stageNotationMelody`](../examples/sdk/notation-melody/pickup.mjs) · [`stage_notation_melody`](../examples/sdk/notation-melody/pickup.py)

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

## Multi-measure rests

Group at least two complete measures with full-measure rests in every voice. Use ordered, disjoint ranges with a zero-based start and an exclusive end. Split the range at key, meter and navigation changes. Exclude pickups and shortened final measures. Clear the group before adding notes or manual rests inside it.

The development SDK can propose additional multi-measure rests. By default the reader returns only saved groups. Pass true to include the longest available runs of at least two complete silent measures. Saved groups keep their boundaries. Review the combined list before staging it. Reading never changes the score.

OSTF 6.0.0 does not guarantee grouped rest display. Released SDK 1.1.25 reads development amendment D6-113 and migrates legacy groups on edit. The SDK 1.1.26 working tree preserves legacy encoding until explicit migration. Export to published semantics restores individual rests only with consent to display loss.

[`exportNotationMultiMeasureRests`](../examples/sdk/notation-melody/multi-rests.mjs) · [`export_notation_multi_measure_rests`](../examples/sdk/notation-melody/multi-rests.py) · [`stageNotationMultiMeasureRests`](../examples/sdk/notation-melody/multi-rests.mjs) · [`readNotationMultiMeasureRests`](../examples/sdk/notation-melody/multi-rests.mjs) · [`stage_notation_multi_measure_rests`](../examples/sdk/notation-melody/multi-rests.py) · [`read_notation_multi_measure_rests`](../examples/sdk/notation-melody/multi-rests.py)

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

## Split and combine rests

Select a voice and a zero-based measure, then give the start within that measure and the length in ticks. Each row writes one rest. Use adjacent rows to divide a silence or one longer row to combine rests. In eighth-note meters each rest must fit inside one beat group.

Replace all manual rests together. An empty list restores automatic grouping and full-measure rests. Clear affected rows before inserting notes or tuplets into their space. Existing scores need no conversion. Older SDK editors may reject manual rest groups.

[`stageNotationRests`](../examples/sdk/notation-melody/rests.mjs) · [`stage_notation_rests`](../examples/sdk/notation-melody/rests.py)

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

## Split a written note without another attack

Use a Core note ID and an offset from its onset at 480 ticks per quarter. Choose a position inside the note on the sixteenth-note grid or an existing tuplet subdivision. A split affects the whole chord in that voice. The SDK may add ties to fit the meter.

[Development SDK behavior and 1.1.27 comparison](../examples/sdk/notation-melody/staff.md#direct-tie-beams). Primary beam breaks follow voice and absolute Source Tick across segment renumbering. With manual splits present, [meter and pickup edits](../examples/sdk/notation-melody/staff.md#beam-rebar) via stageNotationMelody / stage_notation_melody and stagePianoScore / stage_piano_score regroup on changed beats, preserving observable within-beat breaks. If one cannot be represented, SDK.INVALID_ARGUMENT at /notation/spans identifies the earliest conflicting tick and voice. A break that cannot survive the requested split list yields SDK.INVALID_ARGUMENT with pointer /notation/spans. Before and after graces follow the principal attack and release. The split API signatures are unchanged. On develop, [editing a partial chord](../examples/sdk/notation-melody/staff.md#partial-chord-beams) with stageNotationMelody / stage_notation_melody or stagePianoScore / stage_piano_score retains primary beam membership from surviving written event IDs when they identify one group. A new first head no longer breaks that connection. A manual split offset must remain strictly inside the selected playback note, including a member ending early (SDK.INVALID_ARGUMENT).

Replace all manual splits together. An empty list restores automatic grouping. Clear dependent courtesy signs before removing their positions. Existing scores need no conversion. Older SDK editors may reject scores with manual splits.

[`stageNotationSplits`](../examples/sdk/notation-melody/splits.mjs) · [`stage_notation_splits`](../examples/sdk/notation-melody/splits.py)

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

## Courtesy accidentals

Select a Core note ID for the first tied segment or a grace ID for an individual grace note. Show the written accidental alone, in parentheses or in square brackets. The sign follows respelling and transposition without changing playback.

For a tie crossing a barline, specify the Core note ID and the zero-based index of the receiving measure. The pickup counts as measure zero. The sign stays at the start of that measure even if earlier segments change. Clear the sign before an edit that removes the continuation. The original three-field rows still work.

To mark a tied continuation inside a measure, add its offset in ticks from the measure start. A quarter note is 480 ticks. Omitting the offset selects the barline. The position must already be a tied continuation of that note. If regrouping removes the position, clear its sign first.

Replace all courtesy signs together. An empty list restores automatic display. Clear a sign before removing its target. On develop, a missing tied continuation for a valid note ID returns SDK.INVALID_ARGUMENT at /notation/events with the playback ID, zero-based measure and offset in 480 PPQ ticks within that measure. The [piano example](../examples/sdk/notation-melody/staff.md#partial-chord-anchors) reports COURTESY_ANCHOR_CONFLICT during tie inspection or application. Duplicate requests remain invalid. Develop [meter and pickup edits](../examples/sdk/notation-melody/staff.md#courtesy-rebar) via stageNotationMelody / stage_notation_melody and stagePianoScore / stage_piano_score resolve saved tie signs by playback note ID and absolute Source Tick. A missing continuation or a target beyond the edited score returns SDK.INVALID_ARGUMENT at /notation/events. Explicit courtesy requests still use zero-based measure and local ticks. No schema or signature change. Existing scores need no conversion.

[`stageNotationCourtesyAccidentals`](../examples/sdk/notation-melody/courtesy.mjs) · [`stage_notation_courtesy_accidentals`](../examples/sdk/notation-melody/courtesy.py)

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

## Grace notes before and after a note

Use Core note IDs to place grace notes before the first or after the last tied segment. Input order sets the order on each side of each note. Each grace note inherits the staff, voice and offset of its anchor.

Replace the entire grace list or clear it with an empty list. The displayed value and slash do not consume beats. Core playback notes remain unchanged. The host decides how to time grace notes.

In scores with grace notes, accidentals follow written pitch on each staff and octave, starting from the key at each barline. At a shared tick, read after-graces of the departing note, then before-graces of the next note, then its attack. Tied continuations do not restart the accidental. Earlier SDK grace scores remain readable and gain the new display on the next edit.

[`stageNotationGraceNotes`](../examples/sdk/notation-melody/grace.mjs) · [`stage_notation_grace_notes`](../examples/sdk/notation-melody/grace.py)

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

## Slurs, ornaments and pauses

Use Core note IDs in an exact SDK melody or piano score. Each named slur runs from the first attack to the release of a later note in the same voice. Slurs may be nested or cross staves. Ties remain separate. Choose automatic placement or place each slur above or below.

Ornaments attach to the attack. Fermatas, breaths and caesuras follow the last tied segment. Replace both lists together. Two empty lists clear only phrasing. Dynamics, hairpins and playback notes remain intact. The host determines ornament playback and pause length.

[`stageNotationPhrasing`](../examples/sdk/notation-melody/phrasing.mjs) · [`stage_notation_phrasing`](../examples/sdk/notation-melody/phrasing.py)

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

## Dynamics, articulations and hairpins

Replace both lists in an exact SDK melody or piano score using Core note IDs. Dynamics and articulations attach to the first written attack. A hairpin runs to the next specified attack in the same voice. Repeat the same ID to reach the release of a single note, including all tied segments.

Use one dynamic per voice at each onset. Hairpins in the same voice may meet but cannot overlap. Remove affected marks before deleting their notes. Two empty lists clear only dynamics, articulations and hairpins. The SDK preserves playback velocity and timing. The host chooses how to interpret the notation.

[`stageNotationMarks`](../examples/sdk/notation-melody/marks.mjs) · [`stage_notation_marks`](../examples/sdk/notation-melody/marks.py)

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

## D.C., D.S., Fine and Coda

Set one return at a barline in an exact SDK melody or piano score. Count measures from zero, including a pickup. The jump and return stop are exclusive boundaries. Segno and Coda are destination indices. Without a Segno, return to the beginning. Without a stop, continue to the end. A stop alone means Fine. With a Coda it means To Coda.

Finish all repeats before the jump. On return, skip first endings and do not repeat again. Fine and To Coda apply only on return. Clearing a jump keeps the repeats. Clearing repeats keeps the jump.

[`stageNotationJump`](../examples/sdk/notation-melody/jump.mjs) · [`stage_notation_jump`](../examples/sdk/notation-melody/jump.py)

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

## Repeats and alternate endings

Replace all repeats in an exact SDK melody or piano score. Use zero-based measure indices and exclusive stops. List disjoint ranges in order, with two to eight total passes. For two endings, pass one plays through the first ending. Pass two skips from the common section to the second ending.

Use the finite plan to hear repeats. The source notes stay in written order. Continuous bars share a Visit. A jump cuts held notes without replaying an earlier attack. Nested repeats are unsupported.

[`stageNotationRepeats`](../examples/sdk/notation-melody/repeats.mjs) · [`stage_notation_repeats`](../examples/sdk/notation-melody/repeats.py)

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

## Closing measures and barlines

Shorten the final measure of an exact SDK melody or piano score from its first beat. Enter a positive multiple of 240 ticks below the full measure length, or zero for the full meter. The pickup and closing measure must be separate. The default draws a final barline. Both clips and the timeline follow the new end. Notes keep their original ticks.

Use a complete simple beat for each tuplet. A note or tuplet extending beyond the new end rejects the edit. Later edits retain the closing length and barline. Existing scores require no migration.

[`stageNotationEnding`](../examples/sdk/notation-melody/ending.mjs) · [`stage_notation_ending`](../examples/sdk/notation-melody/ending.py)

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

## Beams by beat

Group eighths and sixteenths by quarter beat in 3/4 and 4/4 or dotted-quarter beat in 6/8, 9/8 and 12/8. Rests and voice changes end a group. Chords share one stem position. Supply unique notation event IDs to split before those positions. An empty list restores automatic grouping. Core notes stay unchanged.

[`stageNotationBeams`](../examples/sdk/notation-melody/beams.mjs) · [`stage_notation_beams`](../examples/sdk/notation-melody/beams.py)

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

## Transposing instruments

Set the interval from written to sounding pitch for the whole part. The new interval replaces the previous one. Add diatonic steps and semitones separately from octaves. Existing signatures and tied notes follow the new spelling. No signature is inferred. Core playback stays fixed. Subsequent spelling edits use written names and keys. Zero resets concert pitch. Explicit spellings support double sharps and double flats. Reject keys beyond seven sharps or flats and pitches requiring more than two alterations.

[`stageNotationTransposition`](../examples/sdk/notation-melody/transpose.mjs) · [`stage_notation_transposition`](../examples/sdk/notation-melody/transpose.py)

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

## Stage existing Core MIDI event values

Use Python `ostf_sdk.core.stage_core_midi_event_values` after reading a saved controller lane. The SDK returns candidate `ByteSequence` data for standalone Core 6.0.0. The host supplies the reviewed score SHA-256, Track and Clip IDs, a half-open Source Tick range, the selected event IDs and the old and proposed values. The Python capability snapshot lists this edit separately from the read operation as `core-midi-value-staging`.

`changes` maps stable event IDs to `(before, after)` integer tuples. The caller limits the source and candidate size with `max_input_bytes` and bounds the event query with `max_checks`. The operation accepts at most 1024 selected IDs and 1024 changes in one clip.

| Saved Core event type | Field changed | Range |
|---|---|---|
| `controlChange` | `value` | 0–127 |
| `programChange` | `program` | 0–127 |
| `pitchBend` | `value14` | 0–16383, centered at 8192 |
| `channelPressure`, `polyPressure` | `value` | 0–127 |

Only numeric value tokens are replaced. The event's position, channel, order, controller number, pitch and note link stay intact. Bank Select values can be changed as CC values, so review the associated Program Change when staging such an edit. This operation works on existing events. Changes to routing or note identity, event insertion and deletion, Channel Mode editing and package updates have separate requirements.

The writer rejects edits beyond the selection or range, invalid values, stale bytes or old values, and unreviewed current extensions that declare dependencies. The host verifies the same project revision before saving the candidate. See the [headless workflow and runnable example](HEADLESS_DAW.ja.md).

## Plan a playback-frame block

Use Python `ostf_sdk.core.plan_transport_block` to compute the ordered playback spans that fill the next block. Each span is a pair of start frame and frame count. `TransportBlock` also gives the trailing silent frame count, next frame and next playing flag. The spans and silence together fill the requested block.

Frames use the host's playback clock after any score repeats and jumps are expanded. To seek, supply the new position. With playback stopped, the entire block is silent and the cursor stays at the supplied position. A playing cursor stops at the project end and any remaining output is silent. A half-open loop wraps upon reaching its end, including when the end coincides with a block boundary. An explicit starting position at or after the loop end plays through to the project end.

The method accepts safe nonnegative integer frames and a required span cap from 1 through 4096. A malformed interval or input raises `SDK.INVALID_ARGUMENT`. Exceeding the span cap raises `SDK.RESOURCE_LIMIT` before returning a partial block. Audio I/O, instrument note lifecycle and DSP state restoration belong to the host.

[Design and replay in Japanese](TRANSPORT.ja.md) · [Runnable Python fixture](../examples/sdk/check_transport_block.py)

## Read the Core tempo and meter map

Python `ostf_sdk.core.read_core_tempo_meter_map(source, max_input_bytes, max_points)` returns an immutable `CoreTempoMeterMap` from standalone Core 5.4.0 or 6.0.0 bytes. Both ordered maps start at Source Tick zero. Each point takes effect at its recorded tick. Change times in the two maps are independent.

- `CoreTempoPoint` exposes exact reduced quarter-note BPM. The numerator and denominator are decimal integer strings, so the saved decimal does not become a binary floating-point approximation.
- `CoreMeterPoint` exposes the numerator, denominator and optional beat groups. Groups are measured in units of the denominator and sum to the numerator. Meter changes and groups do not shift saved note timestamps.
- The map includes PPQ and the authored optional duration and bar-number origin. Use `read_core_source_frame_positions` and `read_core_source_tick_positions` for exact conversion on the same written tempo clock.

The point limit covers both maps together. The API returns a diagnostic before returning a result for malformed or over-limit inputs. For a packaged score, inspect the OSTFP and pass its original score bytes. See the [tempo and meter map guide](TEMPO_METER_MAP.ja.md) and the [runnable fixture](../examples/sdk/check_core_tempo_meter_map.py).

## Stage direct Core Note edits

Python `ostf_sdk.core.stage_core_note_edits` takes a mapping of selected Note IDs to either a replacement half-open Source Tick gate `(start, end)` or `None` for deletion. The caller passes the reviewed Core SHA-256, the Track and Clip IDs, the authorized Note selection, a byte limit and a check budget. At most 64 Notes can be selected. The result is an unapplied `ByteSequence` candidate for standalone Core 6.0.0.

New gates must fit the original Clip and any saved Timeline duration. The edit preserves other Note data and its authored order. A no-op returns the original bytes. The host owns commit and Undo. A changed digest raises `SDK.STALE_ARTIFACT`, an absent selected Note raises `SDK.UNRESOLVED_RESOURCE`, and unsupported score dependencies raise `SDK.UNSUPPORTED_FORMAT`. Lyrics, MIDI event lanes, scales, Take Groups, notation and performance plans require their own dependency checks before editing.

[Headless workflow](HEADLESS_DAW.ja.md#direct-note-edits) · [Runnable test](../examples/sdk/tools-editing/check_direct_note_edits.py)

<a id="piano-roll-tools"></a>

## Piano-roll Tools · Python CLI preview

The score workspace exposes `tool-describe` and `tool-request` for negotiated reads and immutable request snapshots. Its `preview` and `apply` accept revision-bound proposals for `place-notes`, `edit-note-gates` and `edit-midi-event-values`. [Operation contracts and reference Tool](../examples/sdk/tools-editing/README.md#piano-roll-tools)

### Managed Project Sync

Python development preview [ostf_sdk.project_sync](python/README.md#managed-project-sync-preview) exposes ProjectSession, ProjectView and Subscription for scoped background refresh and one in-memory Undo/Redo level. [Installed host and JS replay](../examples/sdk/tools-editing/README.md#managed-project-sync). Persistence and independent DAWs remain separate.

### Stored Project Sync

Python development preview [StoredProjectSession](python/README.md#stored-project-sync-preview) adds conditional SQLite saves and confirmed reload to ProjectSession. [Two connections and lost responses](../examples/sdk/tools-editing/README.md#stored-project-sync). No automatic merge, process crash recovery of unsaved edits or independent DAW verification.
