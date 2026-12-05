# TypeScript · Check capabilities and reproducibility

[![English](../../../docs/images/nav/lang-en.svg)](../../../docs/read/en/sdk/reference/typescript/evidence.md) [![日本語](../../../docs/images/nav/lang-ja.svg)](../../../docs/read/ja/sdk/reference/typescript/evidence.md) [![Español](../../../docs/images/nav/lang-es.svg)](../../../docs/read/es/sdk/reference/typescript/evidence.md) [![简体中文](../../../docs/images/nav/lang-zh.svg)](../../../docs/read/zh/sdk/reference/typescript/evidence.md)

対応能力・根拠・再現性を確かめる。

[言語別索引 / Index](README.md)

| API | 使う場面 / When to use | 得られるもの / Outcome |
|---|---|---|
| [authorDraftEvidence](#authordraftevidence) | どの資料についての根拠かを記録し、プロジェクトと一緒に渡したい | 指定した資料への束縛を作成できる。添付する場合は対象の役割を指定し、パッケージへ加える。 |
| [checkImplementationOffer](#checkimplementationoffer) | 必要な操作と条件に合う実装を選びたい | 名前を指定した照合では要件ごとの一致、選択操作では宣言順で最初に全条件に一致する提示を得られる。 |
| [describeCapabilities](#describecapabilities) | SDKがどの音楽編集・交換操作に対応しているかアプリの起動時に調べたい | この言語実装が宣言する対応操作と条件をUTF-8で取得できる。 |
| [DraftEvidenceInput](#draftevidenceinput) | どの資料についての根拠かを記録し、プロジェクトと一緒に渡したい | 指定した資料への束縛を作成できる。添付する場合は対象の役割を指定し、パッケージへ加える。 |
| [EqualityObserver](#equalityobserver) | 再現性レポートの一致判定を実データで追試したい | 検証した参照先を使い、対象の一致条件を評価できる。 |
| [ImplementationOfferRequest](#implementationofferrequest) | 必要な操作と条件に合う実装を選びたい | 名前を指定した照合では要件ごとの一致、選択操作では宣言順で最初に全条件に一致する提示を得られる。 |
| [ImplementationOfferRequirement](#implementationofferrequirement) | 必要な操作と条件に合う実装を選びたい | 名前を指定した照合では要件ごとの一致、選択操作では宣言順で最初に全条件に一致する提示を得られる。 |
| [inspectImplementationProfile](#inspectimplementationprofile) | 他のアプリがどの機能に対応すると宣言しているか知りたい | プロファイルとローカル参照を読んで、候補になる機能を調べられる。 |
| [inspectImplementationProfileEvidence](#inspectimplementationprofileevidence) | 対応宣言を支える根拠の構造や参照を確認したい | グラフ検査は文書内の関係を扱う。プロファイルの根拠検査には照合対象の外部資料を渡す。 |
| [inspectPackagedObservationAvailability](#inspectpackagedobservationavailability) | 再現性の観測に使われた素材がそろっているか確認したい | 観測の参照と資料の対応や、パッケージから取得できる素材を確認できる。 |
| [ObservationEvidenceOptions](#observationevidenceoptions) | パッケージ内の観測結果を、指定した根拠資料を使って追試したい | パッケージの参照と明示的に渡した外部資料に基づく再計算結果を得られる。 |
| [PackagedObservationEvidenceOptions](#packagedobservationevidenceoptions) | パッケージ内の観測結果を、指定した根拠資料を使って追試したい | パッケージの参照と明示的に渡した外部資料に基づく再計算結果を得られる。 |
| [PackageEvidenceRole](#packageevidencerole) | どの資料についての根拠かを記録し、プロジェクトと一緒に渡したい | 指定した資料への束縛を作成できる。添付する場合は対象の役割を指定し、パッケージへ加える。 |
| [PcmComparisonUnavailableError](#pcmcomparisonunavailableerror) | 2つの録音を比較できない理由を表示したい | サンプルレート、チャンネル数、比較フレーム数のどれが異なるかと、両入力の値を取得できる。 |
| [pcmWaveS16leDecoder](#pcmwaves16ledecoder) | WAVE録音をどのデコーダーで読んだか記録したい | 対象のビット深度に合う識別子をdecodedAudio.decoderDescriptionに記録できる。 |
| [pcmWaveS24leDecoder](#pcmwaves24ledecoder) | WAVE録音をどのデコーダーで読んだか記録したい | 対象のビット深度に合う識別子をdecodedAudio.decoderDescriptionに記録できる。 |
| [recomputeImplementationObservationEquality](#recomputeimplementationobservationequality) | 再現性レポートの一致判定を実データで追試したい | 検証した参照先を使い、対象の一致条件を評価できる。 |
| [recomputeImplementationObservationPcm](#recomputeimplementationobservationpcm) | 異なるビット深度の録音にどれだけ差があるか調べたい | 16・24ビットのWAVEを同じ振幅単位で比較し、最大誤差またはRMSを確認できる。 |
| [recomputePackagedObservation](#recomputepackagedobservation) | パッケージ内の観測結果を、指定した根拠資料を使って追試したい | パッケージの参照と明示的に渡した外部資料に基づく再計算結果を得られる。 |
| [recordPackagedEqualityObservation](#recordpackagedequalityobservation) | ローカル素材の一致を検証し、今回の観測として記録したい | 固定版の対応条件について比較を実行し、その結果を記録できる。 |
| [selectOffer](#selectoffer) | 必要な操作と条件に合う実装を選びたい | 名前を指定した照合では要件ごとの一致、選択操作では宣言順で最初に全条件に一致する提示を得られる。 |
| [validateReproducibilityGraph](#validatereproducibilitygraph) | 対応宣言を支える根拠の構造や参照を確認したい | グラフ検査は文書内の関係を扱う。プロファイルの根拠検査には照合対象の外部資料を渡す。 |
| [verifyDraftEvidence](#verifydraftevidence) | 外部から渡された根拠が指定の資料と対応するか確かめたい | 資料の識別情報を照合して、その根拠が指す対象を確認できる。 |
| [verifyImplementationObservationBindings](#verifyimplementationobservationbindings) | 再現性の観測に使われた素材がそろっているか確認したい | 観測の参照と資料の対応や、パッケージから取得できる素材を確認できる。 |
| [verifyPackagedPcmAudit](#verifypackagedpcmaudit) | プロジェクトと一緒に渡されたPCM監査を点検したい | 対象パッケージで監査の記録や由来を検証できる。 |
| [verifyPackagedPcmAuditOrigins](#verifypackagedpcmauditorigins) | プロジェクトと一緒に渡されたPCM監査を点検したい | 対象パッケージで監査の記録や由来を検証できる。 |
| [verifyPcmAuditRecord](#verifypcmauditrecord) | 音声比較の監査記録が今回の対象や比較条件に対応するか確かめたい | 記録単位または対象範囲単位で照合できる。波形の編集には音声処理の項目を使う。 |
| [verifyPcmAuditScope](#verifypcmauditscope) | 音声比較の監査記録が今回の対象や比較条件に対応するか確かめたい | 記録単位または対象範囲単位で照合できる。波形の編集には音声処理の項目を使う。 |

## authorDraftEvidence

**使う場面 / When to use**　どの資料についての根拠かを記録し、プロジェクトと一緒に渡したい。

**得られるもの / Outcome**　指定した資料への束縛を作成できる。添付する場合は対象の役割を指定し、パッケージへ加える。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Author a binding to an exact draft artifact without executing a request or making an observation.

~~~typescript
authorDraftEvidence(source: Uint8Array, limits: OstfpLimits, input: DraftEvidenceInput): Promise<Readonly<{ historicalSource?: Readonly<{ id: string; artifact: ArtifactIdentity; }>; assertion?: "unknown"; profile: "OSTF-Draft-Evidence"; profileVersion: "0.1.0-draft.1"; kind: "generation-context" | "reproducibility-claim"; id: string; subject: Readonly<...>; }>>
~~~

**呼び出し方 / Call** `await authorDraftEvidence(source, limits, input)`

**戻り値 / Returns** `Promise<Readonly<{ historicalSource?: Readonly<{ id: string; artifact: ArtifactIdentity; }>; assertion?: "unknown"; profile: "OSTF-Draft-Evidence"; profileVersion: "0.1.0-draft.1"; kind: "generation-context" | "reproducibility-claim"; id: string; subject: Readonly<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/native-evidence.ts#L14) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../examples/sdk/draft-adoption.mjs#L31)

## checkImplementationOffer

**使う場面 / When to use**　必要な操作と条件に合う実装を選びたい。

**得られるもの / Outcome**　名前を指定した照合では要件ごとの一致、選択操作では宣言順で最初に全条件に一致する提示を得られる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Compare declared conditions for one explicitly named offer.

~~~typescript
checkImplementationOffer(source: Uint8Array, maxByteLength: number, offerId: string, request: ImplementationOfferRequest): Readonly<{ scope: "implementation-offer-conditions"; original: ByteSequence; offer: Readonly<{ effectiveLimits: Readonly<Record<string, number | readonly number[]>>; emptyLimitIntersections: readonly string[]; ... 4 more ...; requiredDependencies: readonly Readonly<...>[]; }>; status: "unavailable" | ... 2 more ... ...
~~~

**呼び出し方 / Call** `checkImplementationOffer(source, maxByteLength, offerId, request)`

**戻り値 / Returns** `Readonly<{ scope: "implementation-offer-conditions"; original: ByteSequence; offer: Readonly<{ effectiveLimits: Readonly<Record<string, number | readonly number[]>>; emptyLimitIntersections: readonly string[]; ... 4 more ...; requiredDependencies: readonly Readonly<...>[]; }>; status: "unavailable" | ... 2 more ... ...`

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L1360) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#selecting-a-declared-offer) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1181)

## describeCapabilities

**使う場面 / When to use**　SDKがどの音楽編集・交換操作に対応しているかアプリの起動時に調べたい。

**得られるもの / Outcome**　この言語実装が宣言する対応操作と条件をUTF-8で取得できる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Return a fresh UTF-8 snapshot of this binding's bounded operation offers.

~~~typescript
describeCapabilities(): Uint8Array
~~~

**呼び出し方 / Call** `describeCapabilities()`

**戻り値 / Returns** `Uint8Array`

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L16) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#describe-this-implementation) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1175)

## DraftEvidenceInput

**使う場面 / When to use**　どの資料についての根拠かを記録し、プロジェクトと一緒に渡したい。

**得られるもの / Outcome**　指定した資料への束縛を作成できる。添付する場合は対象の役割を指定し、パッケージへ加える。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

~~~typescript
DraftEvidenceInput
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `kind: "generation-context" \| "reproducibility-claim"` | — |
| `id: string` | — |
| `historyId?: string` | — |

**この型を使う操作 / Used by** [authorDraftEvidence](evidence.md#authordraftevidence)

[宣言 / Source](../../../sdk/typescript/src/native-evidence.ts#L7)

## EqualityObserver

**使う場面 / When to use**　再現性レポートの一致判定を実データで追試したい。

**得られるもの / Outcome**　検証した参照先を使い、対象の一致条件を評価できる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

~~~typescript
EqualityObserver
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `observationId: string` | — |
| `environmentId: string` | — |
| `observer: string` | — |
| `operatingSystem: string` | — |
| `architecture: string` | — |

**この型を使う操作 / Used by** [recordPackagedEqualityObservation](evidence.md#recordpackagedequalityobservation)

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L900)

## ImplementationOfferRequest

**使う場面 / When to use**　必要な操作と条件に合う実装を選びたい。

**得られるもの / Outcome**　名前を指定した照合では要件ごとの一致、選択操作では宣言順で最初に全条件に一致する提示を得られる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

~~~typescript
ImplementationOfferRequest
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `requirements: readonly ImplementationOfferRequirement[]` | — |
| `limits?: Limits` | — |

**この型を使う操作 / Used by** [checkImplementationOffer](evidence.md#checkimplementationoffer) · [selectOffer](evidence.md#selectoffer)

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L1336)

## ImplementationOfferRequirement

**使う場面 / When to use**　必要な操作と条件に合う実装を選びたい。

**得られるもの / Outcome**　名前を指定した照合では要件ごとの一致、選択操作では宣言順で最初に全条件に一致する提示を得られる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

~~~typescript
ImplementationOfferRequirement
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `module: string` | — |
| `moduleVersion?: string` | — |
| `family: string` | — |
| `version: string` | — |
| `action: string` | — |
| `featureIds?: readonly string[]` | — |

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L1327)

## inspectImplementationProfile

**使う場面 / When to use**　他のアプリがどの機能に対応すると宣言しているか知りたい。

**得られるもの / Outcome**　プロファイルとローカル参照を読んで、候補になる機能を調べられる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Inspect declaration references and retain the exact bytes without resolving evidence artifacts.

~~~typescript
inspectImplementationProfile(source: Uint8Array, maxByteLength: number): Readonly<{ scope: "implementation-profile-declarations"; original: ByteSequence; profileId: string; implementationId: string; implementationVersion: string; claims: readonly Readonly<{ id: string; ... 11 more ...; limits: Readonly<...>; }>[]; offers: readonly Readonly<...>[]; dependencies: readonly Readonly<...>[]; }>
~~~

**呼び出し方 / Call** `inspectImplementationProfile(source, maxByteLength)`

**戻り値 / Returns** `Readonly<{ scope: "implementation-profile-declarations"; original: ByteSequence; profileId: string; implementationId: string; implementationVersion: string; claims: readonly Readonly<{ id: string; ... 11 more ...; limits: Readonly<...>; }>[]; offers: readonly Readonly<...>[]; dependencies: readonly Readonly<...>[]; }>`

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L249) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1176)

## inspectImplementationProfileEvidence

**使う場面 / When to use**　対応宣言を支える根拠の構造や参照を確認したい。

**得られるもの / Outcome**　グラフ検査は文書内の関係を扱う。プロファイルの根拠検査には照合対象の外部資料を渡す。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Verify a supplied evidence artifact and resolve only supported native report record types.

~~~typescript
inspectImplementationProfileEvidence(source: Uint8Array, maxProfileBytes: number, claimId: string, evidenceIndex: number, reportSource: Uint8Array, maxReportBytes: number): Promise<Readonly<{ status: "artifact-only"; original: ByteSequence; report: ByteSequence; reportIdentity: Readonly<ArtifactIdentity>; reference: Readonly<...>; }> | Readonly<...> | Readonly<...>>
~~~

**呼び出し方 / Call** `await inspectImplementationProfileEvidence(source, maxProfileBytes, claimId, evidenceIndex, reportSource, maxReportBytes)`

**戻り値 / Returns** `Promise<Readonly<{ status: "artifact-only"; original: ByteSequence; report: ByteSequence; reportIdentity: Readonly<ArtifactIdentity>; reference: Readonly<...>; }> | Readonly<...> | Readonly<...>>`

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L324) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1428)

## inspectPackagedObservationAvailability

**使う場面 / When to use**　再現性の観測に使われた素材がそろっているか確認したい。

**得られるもの / Outcome**　観測の参照と資料の対応や、パッケージから取得できる素材を確認できる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Inspect only the selected observation's Manifest resource bindings.

~~~typescript
inspectPackagedObservationAvailability(source: Uint8Array, maxProfileBytes: number, claimId: string, evidenceIndex: number, project: OstfpInspection, memberPath: string, maxReportBytes: number, evidence: ObservationEvidenceOptions = {}): Promise<Readonly<{ scope: "packaged-observation-availability"; memberPath: string; criterionKind: unknown; resources: readonly (Readonly<{ resourceId: string; status: "bound"; }> | Readonly<{ resourceId: string; status: "unbound"; }>)[]; ... 16 more ...; reference: Readonly<...>; }>>
~~~

**呼び出し方 / Call** `await inspectPackagedObservationAvailability(source, maxProfileBytes, claimId, evidenceIndex, project, memberPath, maxReportBytes, evidence)`

**戻り値 / Returns** `Promise<Readonly<{ scope: "packaged-observation-availability"; memberPath: string; criterionKind: unknown; resources: readonly (Readonly<{ resourceId: string; status: "bound"; }> | Readonly<{ resourceId: string; status: "unbound"; }>)[]; ... 16 more ...; reference: Readonly<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L412) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1481)

## ObservationEvidenceOptions

**使う場面 / When to use**　パッケージ内の観測結果を、指定した根拠資料を使って追試したい。

**得られるもの / Outcome**　パッケージの参照と明示的に渡した外部資料に基づく再計算結果を得られる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance) · [OSTFP](../../../docs/OVERVIEW.md#project)

Recompute a native equality criterion over verified direct resource bindings.

~~~typescript
ObservationEvidenceOptions
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `includeDependencies?: boolean` | — |
| `includeProcessResources?: boolean` | — |
| `includeObservationEnvironmentResources?: boolean` | — |

**この型を使う操作 / Used by** [inspectPackagedObservationAvailability](evidence.md#inspectpackagedobservationavailability) · [recomputeImplementationObservationEquality](evidence.md#recomputeimplementationobservationequality) · [recomputeImplementationObservationPcm](evidence.md#recomputeimplementationobservationpcm) · [verifyPcmAuditScope](evidence.md#verifypcmauditscope)

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L799)

## PackagedObservationEvidenceOptions

**使う場面 / When to use**　パッケージ内の観測結果を、指定した根拠資料を使って追試したい。

**得られるもの / Outcome**　パッケージの参照と明示的に渡した外部資料に基づく再計算結果を得られる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance) · [OSTFP](../../../docs/OVERVIEW.md#project)

~~~typescript
PackagedObservationEvidenceOptions
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `externalResources?: ReadonlyMap<string, Uint8Array>` | — |

**この型を使う操作 / Used by** [recomputePackagedObservation](evidence.md#recomputepackagedobservation) · [verifyPackagedPcmAudit](evidence.md#verifypackagedpcmaudit)

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L805)

## PackageEvidenceRole

**使う場面 / When to use**　どの資料についての根拠かを記録し、プロジェクトと一緒に渡したい。

**得られるもの / Outcome**　指定した資料への束縛を作成できる。添付する場合は対象の役割を指定し、パッケージへ加える。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

~~~typescript
type PackageEvidenceRole = "generation" | "reproducibility"
~~~

**この型を使う操作 / Used by** [appendCandidateHistorySnapshotAndReissueEvidence](archive.md#appendcandidatehistorysnapshotandreissueevidence) · [attachDraftPackageEvidence](archive.md#attachdraftpackageevidence) · [authorDraftGenerationCandidate](generation.md#authordraftgenerationcandidate) · [replaceCandidatePackageTitleAndReissueEvidence](archive.md#replacecandidatepackagetitleandreissueevidence) · [replaceCandidateScoreTitle](archive.md#replacecandidatescoretitle)

[宣言 / Source](../../../sdk/typescript/src/package-evidence.ts#L9)

## PcmComparisonUnavailableError

**使う場面 / When to use**　2つの録音を比較できない理由を表示したい。

**得られるもの / Outcome**　サンプルレート、チャンネル数、比較フレーム数のどれが異なるかと、両入力の値を取得できる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

A comparison mismatch after the evidence and both PCM operands were verified.

~~~typescript
PcmComparisonUnavailableError
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `constructor(message: string, readonly verifiedEvidence: Awaited<ReturnType<typeof verifyImplementationObservationBindings>>, readonly mismatch: Readonly<{ field: "sampleRateHz" \| "audioChannels" \| "comparedFrames"; subject: number; reference: number }>, readonly externallySuppliedResourceIds: readonly string[] = Object.freeze([]), readonly packageIdentity?: ArtifactIdentity): PcmComparisonUnavailableError` | — |
| `toAuditRecord({ includePackageIdentity = true } = {}): Readonly<{ observationId: string; claimId: string; reportedStatus: string; reportedBasis: string; evidenceScope: Readonly<{ includeDependencies: boolean; includeProcessResources: boolean; includeObservationEnvironmentResources: boolean; }>; ... 8 more ...; reportIdentity: Readonly<...>; }>` | 音声比較を実行できなかった条件を監査記録に残す。 Describe this local check without embedding original report or resource bytes. |

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L1000) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations)

## pcmWaveS16leDecoder

**使う場面 / When to use**　WAVE録音をどのデコーダーで読んだか記録したい。

**得られるもの / Outcome**　対象のビット深度に合う識別子をdecodedAudio.decoderDescriptionに記録できる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

~~~typescript
pcmWaveS16leDecoder: "ostf-sdk-riff-wave-s16le-v1"
~~~

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L984) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations)

## pcmWaveS24leDecoder

**使う場面 / When to use**　WAVE録音をどのデコーダーで読んだか記録したい。

**得られるもの / Outcome**　対象のビット深度に合う識別子をdecodedAudio.decoderDescriptionに記録できる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Identifies packed signed 24-bit linear PCM in a supported RIFF/WAVE stream.

~~~typescript
pcmWaveS24leDecoder: "ostf-sdk-riff-wave-s24le-v1"
~~~

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L986) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations)

## recomputeImplementationObservationEquality

**使う場面 / When to use**　再現性レポートの一致判定を実データで追試したい。

**得られるもの / Outcome**　検証した参照先を使い、対象の一致条件を評価できる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Recompute a native equality criterion over verified resource bindings.

~~~typescript
recomputeImplementationObservationEquality(source: Uint8Array, maxProfileBytes: number, claimId: string, evidenceIndex: number, reportSource: Uint8Array, maxReportBytes: number, suppliedResources: ReadonlyMap<string, Uint8Array>, maxResourceBytes: number, maxTotalResourceBytes: number, evidence: ObservationEvidenceOptions = {}): Promise<Readonly<{ scope: "implementation-observation-equality"; criterion: "bytes-equal" | "json-value-equal"; equal: boolean; computedStatus: "met" | "unmet"; matchesReportedStatus: boolean; ... 18 more ...; reference: Readonly<...>; }>>
~~~

**呼び出し方 / Call** `await recomputeImplementationObservationEquality(source, maxProfileBytes, claimId, evidenceIndex, reportSource, maxReportBytes, suppliedResources, maxResourceBytes, maxTotalResourceBytes, evidence)`

**戻り値 / Returns** `Promise<Readonly<{ scope: "implementation-observation-equality"; criterion: "bytes-equal" | "json-value-equal"; equal: boolean; computedStatus: "met" | "unmet"; matchesReportedStatus: boolean; ... 18 more ...; reference: Readonly<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L873) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1521)

## recomputeImplementationObservationPcm

**使う場面 / When to use**　異なるビット深度の録音にどれだけ差があるか調べたい。

**得られるもの / Outcome**　16・24ビットのWAVEを同じ振幅単位で比較し、最大誤差またはRMSを確認できる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

![同じ振幅単位でステレオ録音の右チャンネルを比較](../../../docs/images/workshop/pcm-depth.svg)

24ビットの目盛りにそろえると、2フレーム目の右だけが−256から−255に変わります。 The second right-channel sample differs by one 24-bit step.

Compare decoded amplitudes in bound signed 16- or 24-bit WAVE recordings on their declared frame clocks.

~~~typescript
recomputeImplementationObservationPcm(source: Uint8Array, maxProfileBytes: number, claimId: string, evidenceIndex: number, reportSource: Uint8Array, maxReportBytes: number, suppliedResources: ReadonlyMap<string, Uint8Array>, maxResourceBytes: number, maxTotalResourceBytes: number, maxComparedFrames: number, evidence: ObservationEvidenceOptions = {}): Promise<Readonly<{ scope: "implementation-observation-pcm"; criterion: "pcm-max-absolute-error" | "pcm-root-mean-square-error"; computedValue: number; unit: "normalized-linear-amplitude"; ... 23 more ...; reference: Readonly<...>; }>>
~~~

**呼び出し方 / Call** `await recomputeImplementationObservationPcm(source, maxProfileBytes, claimId, evidenceIndex, reportSource, maxReportBytes, suppliedResources, maxResourceBytes, maxTotalResourceBytes, maxComparedFrames, evidence)`

**戻り値 / Returns** `Promise<Readonly<{ scope: "implementation-observation-pcm"; criterion: "pcm-max-absolute-error" | "pcm-root-mean-square-error"; computedValue: number; unit: "normalized-linear-amplitude"; ... 23 more ...; reference: Readonly<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L1215) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../examples/sdk/pcm-depth/compare.mjs#L9)

## recomputePackagedObservation

**使う場面 / When to use**　パッケージ内の観測結果を、指定した根拠資料を使って追試したい。

**得られるもの / Outcome**　パッケージの参照と明示的に渡した外部資料に基づく再計算結果を得られる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance) · [OSTFP](../../../docs/OVERVIEW.md#project)

Recompute a native comparison using package bindings and explicitly supplied external evidence.

~~~typescript
recomputePackagedObservation(source: Uint8Array, maxProfileBytes: number, claimId: string, evidenceIndex: number, project: OstfpInspection, memberPath: string, maxReportBytes: number, maxResourceBytes: number, maxTotalResourceBytes: number, maxComparedFrames?: number, evidence: PackagedObservationEvidenceOptions = {}): Promise<Readonly<{ externallySuppliedResourceIds: readonly string[]; scope: "implementation-observation-equality"; criterion: "bytes-equal" | "json-value-equal"; equal: boolean; computedStatus: "met" | "unmet"; ... 19 more ...; reference: Readonly<...>; } | { ...; }>>
~~~

**呼び出し方 / Call** `await recomputePackagedObservation(source, maxProfileBytes, claimId, evidenceIndex, project, memberPath, maxReportBytes, maxResourceBytes, maxTotalResourceBytes, maxComparedFrames, evidence)`

**戻り値 / Returns** `Promise<Readonly<{ externallySuppliedResourceIds: readonly string[]; scope: "implementation-observation-equality"; criterion: "bytes-equal" | "json-value-equal"; equal: boolean; computedStatus: "met" | "unmet"; ... 19 more ...; reference: Readonly<...>; } | { ...; }>>`

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L810) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../examples/sdk/pcm-depth/compare-project.mjs#L10)

## recordPackagedEqualityObservation

**使う場面 / When to use**　ローカル素材の一致を検証し、今回の観測として記録したい。

**得られるもの / Outcome**　固定版の対応条件について比較を実行し、その結果を記録できる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance) · [OSTFP](../../../docs/OVERVIEW.md#project)

Execute an unconditional fixed Reproducibility equality claim against its local Manifest bindings.

~~~typescript
recordPackagedEqualityObservation(project: OstfpInspection, claimId: string, actor: EqualityObserver, maxTotalResourceBytes: number): Promise<{ archiveIdentity: Readonly<ArtifactIdentity>; reportSha256: string; path: string; environment: { id: string; software: { id: string; name: string; version: "0.12.0-dev.0"; }[]; platform: { ...; }; limitations: never[]; }; observation: { ...; }; }>
~~~

**呼び出し方 / Call** `await recordPackagedEqualityObservation(project, claimId, actor, maxTotalResourceBytes)`

**戻り値 / Returns** `Promise<{ archiveIdentity: Readonly<ArtifactIdentity>; reportSha256: string; path: string; environment: { id: string; software: { id: string; name: string; version: "0.12.0-dev.0"; }[]; platform: { ...; }; limitations: never[]; }; observation: { ...; }; }>`

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L909) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#record-a-packaged-equality-observation) · [実際の呼び出し / Example](../../../examples/sdk/observe_equality.mjs#L6)

## selectOffer

**使う場面 / When to use**　必要な操作と条件に合う実装を選びたい。

**得られるもの / Outcome**　名前を指定した照合では要件ごとの一致、選択操作では宣言順で最初に全条件に一致する提示を得られる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Choose the first fully matched declaration in document order.

~~~typescript
selectOffer(source: Uint8Array, maxByteLength: number, request: ImplementationOfferRequest): Readonly<{ scope: "implementation-offer-selection"; original: ByteSequence; selectedOfferId: string | null; assessments: readonly Readonly<{ offerId: string; status: "unavailable" | "unknown" | "unsupported" | "declared-match"; findings: readonly Readonly<...>[]; }>[]; }>
~~~

**呼び出し方 / Call** `selectOffer(source, maxByteLength, request)`

**戻り値 / Returns** `Readonly<{ scope: "implementation-offer-selection"; original: ByteSequence; selectedOfferId: string | null; assessments: readonly Readonly<{ offerId: string; status: "unavailable" | "unknown" | "unsupported" | "declared-match"; findings: readonly Readonly<...>[]; }>[]; }>`

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L1369) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#selecting-a-declared-offer) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1224)

## validateReproducibilityGraph

**使う場面 / When to use**　対応宣言を支える根拠の構造や参照を確認したい。

**得られるもの / Outcome**　グラフ検査は文書内の関係を扱う。プロファイルの根拠検査には照合対象の外部資料を渡す。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Validate document-local declarations without selecting or executing an observation.

~~~typescript
validateReproducibilityGraph(source: Uint8Array, maxBytes: number, maxFindings?: number): Readonly<{ original: ByteSequence; provenance: readonly Readonly<{ processId: string; environmentId: string; softwareId: string; streamIds: readonly string[]; dependencies: string[]; resourceIds: readonly string[]; }>[] | undefined; ... 5 more ...; truncated: false; }>
~~~

**呼び出し方 / Call** `validateReproducibilityGraph(source, maxBytes, maxFindings)`

**戻り値 / Returns** `Readonly<{ original: ByteSequence; provenance: readonly Readonly<{ processId: string; environmentId: string; softwareId: string; streamIds: readonly string[]; dependencies: string[]; resourceIds: readonly string[]; }>[] | undefined; ... 5 more ...; truncated: false; }>`

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L565) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1321)

## verifyDraftEvidence

**使う場面 / When to use**　外部から渡された根拠が指定の資料と対応するか確かめたい。

**得られるもの / Outcome**　資料の識別情報を照合して、その根拠が指す対象を確認できる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Verify a bounded external JSON binding against the exact draft package it claims.

~~~typescript
verifyDraftEvidence(source: Uint8Array, limits: OstfpLimits, evidence: Uint8Array, maxEvidenceBytes: number): Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ historicalSource?: Readonly<{ id: string; artifact: ArtifactIdentity; }>; assertion?: "unknown"; profile: "OSTF-Draft-Evidence"; profileVersion: "0.1.0-draft.1"; kind: "generation-context" | "reproducibility-claim"; id: string; subject: Readonly<...>; }>...
~~~

**呼び出し方 / Call** `await verifyDraftEvidence(source, limits, evidence, maxEvidenceBytes)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ historicalSource?: Readonly<{ id: string; artifact: ArtifactIdentity; }>; assertion?: "unknown"; profile: "OSTF-Draft-Evidence"; profileVersion: "0.1.0-draft.1"; kind: "generation-context" | "reproducibility-claim"; id: string; subject: Readonly<...>; }>...`

[宣言 / Source](../../../sdk/typescript/src/native-evidence.ts#L44) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L625)

## verifyImplementationObservationBindings

**使う場面 / When to use**　再現性の観測に使われた素材がそろっているか確認したい。

**得られるもの / Outcome**　観測の参照と資料の対応や、パッケージから取得できる素材を確認できる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Verify direct artifact bindings of an observation reported as met or unmet.

~~~typescript
verifyImplementationObservationBindings(source: Uint8Array, maxProfileBytes: number, claimId: string, evidenceIndex: number, reportSource: Uint8Array, maxReportBytes: number, suppliedResources: ReadonlyMap<string, Uint8Array>, maxResourceBytes: number, maxTotalResourceBytes: number, includeDependencies = false, includeProcessResources = false, includeObservationEnvironmentResources = false): Promise<Readonly<{ bindings: readonly Readonly<{ dependencies?: readonly string[]; resourceId: string; original: ByteSequence; identity: Readonly<ArtifactIdentity>; }>[]; ... 17 more ...; reference: Readonly<...>; }>>
~~~

**呼び出し方 / Call** `await verifyImplementationObservationBindings(source, maxProfileBytes, claimId, evidenceIndex, reportSource, maxReportBytes, suppliedResources, maxResourceBytes, maxTotalResourceBytes, includeDependencies, includeProcessResources, includeObservationEnvironmentResources)`

**戻り値 / Returns** `Promise<Readonly<{ bindings: readonly Readonly<{ dependencies?: readonly string[]; resourceId: string; original: ByteSequence; identity: Readonly<ArtifactIdentity>; }>[]; ... 17 more ...; reference: Readonly<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L370) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1454)

## verifyPackagedPcmAudit

**使う場面 / When to use**　プロジェクトと一緒に渡されたPCM監査を点検したい。

**得られるもの / Outcome**　対象パッケージで監査の記録や由来を検証できる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance) · [OSTFP](../../../docs/OVERVIEW.md#project)

Verify archive pins, provenance, and selected evidence bytes without rerunning the comparison.

~~~typescript
verifyPackagedPcmAudit(audit: unknown, source: Uint8Array, maxProfileBytes: number, claimId: string, evidenceIndex: number, project: OstfpInspection, memberPath: string, maxReportBytes: number, maxResourceBytes: number, maxTotalResourceBytes: number, evidence: PackagedObservationEvidenceOptions = {}): Promise<Readonly<{ scope: "pcm-audit-package-evidence"; origins: Readonly<{ resources: readonly Readonly<{ resourceId: string; status: "bound" | "unbound"; }>[]; packageIdentity?: Readonly<ArtifactIdentity>; ... 4 more ...; claimId: string; }>; ... 4 more ...; verifiedResources: readonly Readonly<...>[]; }>>
~~~

**呼び出し方 / Call** `await verifyPackagedPcmAudit(audit, source, maxProfileBytes, claimId, evidenceIndex, project, memberPath, maxReportBytes, maxResourceBytes, maxTotalResourceBytes, evidence)`

**戻り値 / Returns** `Promise<Readonly<{ scope: "pcm-audit-package-evidence"; origins: Readonly<{ resources: readonly Readonly<{ resourceId: string; status: "bound" | "unbound"; }>[]; packageIdentity?: Readonly<ArtifactIdentity>; ... 4 more ...; claimId: string; }>; ... 4 more ...; verifiedResources: readonly Readonly<...>[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L1150) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1851)

## verifyPackagedPcmAuditOrigins

**使う場面 / When to use**　プロジェクトと一緒に渡されたPCM監査を点検したい。

**得られるもの / Outcome**　対象パッケージで監査の記録や由来を検証できる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance) · [OSTFP](../../../docs/OVERVIEW.md#project)

Recheck the saved package/external classification of the listed resources.

~~~typescript
verifyPackagedPcmAuditOrigins(audit: unknown, project: OstfpInspection, memberPath: string, maxReportBytes: number): Promise<Readonly<{ resources: readonly Readonly<{ resourceId: string; status: "bound" | "unbound"; }>[]; packageIdentity?: Readonly<ArtifactIdentity>; scope: "pcm-audit-package-origins"; memberPath: string; reportIdentity: Readonly<...>; observationId: string; claimId: string; }>>
~~~

**呼び出し方 / Call** `await verifyPackagedPcmAuditOrigins(audit, project, memberPath, maxReportBytes)`

**戻り値 / Returns** `Promise<Readonly<{ resources: readonly Readonly<{ resourceId: string; status: "bound" | "unbound"; }>[]; packageIdentity?: Readonly<ArtifactIdentity>; scope: "pcm-audit-package-origins"; memberPath: string; reportIdentity: Readonly<...>; observationId: string; claimId: string; }>>`

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L1113) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1845)

## verifyPcmAuditRecord

**使う場面 / When to use**　音声比較の監査記録が今回の対象や比較条件に対応するか確かめたい。

**得られるもの / Outcome**　記録単位または対象範囲単位で照合できる。波形の編集には音声処理の項目を使う。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Recheck the report and the resources explicitly listed in a version 1 local audit.

~~~typescript
verifyPcmAuditRecord(audit: unknown, reportSource: Uint8Array, maxReportBytes: number, suppliedResources: ReadonlyMap<string, Uint8Array>, maxResourceBytes: number, maxTotalResourceBytes: number): Promise<Readonly<{ scope: "pcm-audit-listed-identities"; reportIdentity: Readonly<ArtifactIdentity>; observationId: string; claimId: string; verifiedResources: readonly Readonly<{ ...; }>[]; }>>
~~~

**呼び出し方 / Call** `await verifyPcmAuditRecord(audit, reportSource, maxReportBytes, suppliedResources, maxResourceBytes, maxTotalResourceBytes)`

**戻り値 / Returns** `Promise<Readonly<{ scope: "pcm-audit-listed-identities"; reportIdentity: Readonly<ArtifactIdentity>; observationId: string; claimId: string; verifiedResources: readonly Readonly<{ ...; }>[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L1085) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1777)

## verifyPcmAuditScope

**使う場面 / When to use**　音声比較の監査記録が今回の対象や比較条件に対応するか確かめたい。

**得られるもの / Outcome**　記録単位または対象範囲単位で照合できる。波形の編集には音声処理の項目を使う。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Recheck all evidence required by the caller's selected observation scope.

~~~typescript
verifyPcmAuditScope(audit: unknown, source: Uint8Array, maxProfileBytes: number, claimId: string, evidenceIndex: number, reportSource: Uint8Array, maxReportBytes: number, suppliedResources: ReadonlyMap<string, Uint8Array>, maxResourceBytes: number, maxTotalResourceBytes: number, evidence: ObservationEvidenceOptions = {}): Promise<Readonly<{ scope: "pcm-audit-selected-identities"; evidenceScope: Readonly<{ includeDependencies: boolean; includeProcessResources: boolean; includeObservationEnvironmentResources: boolean; }>; reportIdentity: Readonly<...>; observationId: string; claimId: string; verifiedResources: readonly Readonly<...>[];...
~~~

**呼び出し方 / Call** `await verifyPcmAuditScope(audit, source, maxProfileBytes, claimId, evidenceIndex, reportSource, maxReportBytes, suppliedResources, maxResourceBytes, maxTotalResourceBytes, evidence)`

**戻り値 / Returns** `Promise<Readonly<{ scope: "pcm-audit-selected-identities"; evidenceScope: Readonly<{ includeDependencies: boolean; includeProcessResources: boolean; includeObservationEnvironmentResources: boolean; }>; reportIdentity: Readonly<...>; observationId: string; claimId: string; verifiedResources: readonly Readonly<...>[];...`

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L1168) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1780)
