# JavaScript · Check capabilities and reproducibility

[![English](../../../docs/images/nav/lang-en.svg)](../../../docs/read/en/sdk/reference/javascript/evidence.md) [![日本語](../../../docs/images/nav/lang-ja.svg)](../../../docs/read/ja/sdk/reference/javascript/evidence.md) [![Español](../../../docs/images/nav/lang-es.svg)](../../../docs/read/es/sdk/reference/javascript/evidence.md) [![简体中文](../../../docs/images/nav/lang-zh.svg)](../../../docs/read/zh/sdk/reference/javascript/evidence.md)

対応能力・根拠・再現性を確かめる。

[言語別索引 / Index](README.md)

| API | 使う場面 / When to use | 得られるもの / Outcome |
|---|---|---|
| [authorDraftEvidence](#authordraftevidence) | どの資料についての根拠かを記録し、プロジェクトと一緒に渡したい | 指定した資料への束縛を作成できる。添付する場合は対象の役割を指定し、パッケージへ加える。 |
| [checkImplementationOffer](#checkimplementationoffer) | 必要な操作と条件に合う実装を選びたい | 名前を指定した照合では要件ごとの一致、選択操作では宣言順で最初に全条件に一致する提示を得られる。 |
| [describeCapabilities](#describecapabilities) | SDKがどの音楽編集・交換操作に対応しているかアプリの起動時に調べたい | この言語実装が宣言する対応操作と条件をUTF-8で取得できる。 |
| [inspectImplementationProfile](#inspectimplementationprofile) | 他のアプリがどの機能に対応すると宣言しているか知りたい | プロファイルとローカル参照を読んで、候補になる機能を調べられる。 |
| [inspectImplementationProfileEvidence](#inspectimplementationprofileevidence) | 対応宣言を支える根拠の構造や参照を確認したい | グラフ検査は文書内の関係を扱う。プロファイルの根拠検査には照合対象の外部資料を渡す。 |
| [inspectPackagedObservationAvailability](#inspectpackagedobservationavailability) | 再現性の観測に使われた素材がそろっているか確認したい | 観測の参照と資料の対応や、パッケージから取得できる素材を確認できる。 |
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

~~~js
await authorDraftEvidence(source, limits, input)
~~~

**戻り値 / Returns** `Promise<Readonly<{ historicalSource?: Readonly<{ id: string; artifact: ArtifactIdentity; }>; assertion?: "unknown"; profile: "OSTF-Draft-Evidence"; profileVersion: "0.1.0-draft.1"; kind: "generation-context" | "reproducibility-claim"; id: string; subject: Readonly<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/native-evidence.ts#L14) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../examples/sdk/draft-adoption.mjs#L31)

## checkImplementationOffer

**使う場面 / When to use**　必要な操作と条件に合う実装を選びたい。

**得られるもの / Outcome**　名前を指定した照合では要件ごとの一致、選択操作では宣言順で最初に全条件に一致する提示を得られる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Compare declared conditions for one explicitly named offer.

~~~js
checkImplementationOffer(source, maxByteLength, offerId, request)
~~~

**戻り値 / Returns** `Readonly<{ scope: "implementation-offer-conditions"; original: ByteSequence; offer: Readonly<{ effectiveLimits: Readonly<Record<string, number | readonly number[]>>; emptyLimitIntersections: readonly string[]; ... 4 more ...; requiredDependencies: readonly Readonly<...>[]; }>; status: "unavailable" | ... 2 more ... ...`

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L1360) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#selecting-a-declared-offer) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1181)

## describeCapabilities

**使う場面 / When to use**　SDKがどの音楽編集・交換操作に対応しているかアプリの起動時に調べたい。

**得られるもの / Outcome**　この言語実装が宣言する対応操作と条件をUTF-8で取得できる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Return a fresh UTF-8 snapshot of this binding's bounded operation offers.

~~~js
describeCapabilities()
~~~

**戻り値 / Returns** `Uint8Array`

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L16) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#describe-this-implementation) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1175)

## inspectImplementationProfile

**使う場面 / When to use**　他のアプリがどの機能に対応すると宣言しているか知りたい。

**得られるもの / Outcome**　プロファイルとローカル参照を読んで、候補になる機能を調べられる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Inspect declaration references and retain the exact bytes without resolving evidence artifacts.

~~~js
inspectImplementationProfile(source, maxByteLength)
~~~

**戻り値 / Returns** `Readonly<{ scope: "implementation-profile-declarations"; original: ByteSequence; profileId: string; implementationId: string; implementationVersion: string; claims: readonly Readonly<{ id: string; ... 11 more ...; limits: Readonly<...>; }>[]; offers: readonly Readonly<...>[]; dependencies: readonly Readonly<...>[]; }>`

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L249) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1176)

## inspectImplementationProfileEvidence

**使う場面 / When to use**　対応宣言を支える根拠の構造や参照を確認したい。

**得られるもの / Outcome**　グラフ検査は文書内の関係を扱う。プロファイルの根拠検査には照合対象の外部資料を渡す。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Verify a supplied evidence artifact and resolve only supported native report record types.

~~~js
await inspectImplementationProfileEvidence(source, maxProfileBytes, claimId, evidenceIndex, reportSource, maxReportBytes)
~~~

**戻り値 / Returns** `Promise<Readonly<{ status: "artifact-only"; original: ByteSequence; report: ByteSequence; reportIdentity: Readonly<ArtifactIdentity>; reference: Readonly<...>; }> | Readonly<...> | Readonly<...>>`

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L324) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1428)

## inspectPackagedObservationAvailability

**使う場面 / When to use**　再現性の観測に使われた素材がそろっているか確認したい。

**得られるもの / Outcome**　観測の参照と資料の対応や、パッケージから取得できる素材を確認できる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Inspect only the selected observation's Manifest resource bindings.

~~~js
await inspectPackagedObservationAvailability(source, maxProfileBytes, claimId, evidenceIndex, project, memberPath, maxReportBytes, evidence)
~~~

**戻り値 / Returns** `Promise<Readonly<{ scope: "packaged-observation-availability"; memberPath: string; criterionKind: unknown; resources: readonly (Readonly<{ resourceId: string; status: "bound"; }> | Readonly<{ resourceId: string; status: "unbound"; }>)[]; ... 16 more ...; reference: Readonly<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L412) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1481)

## PcmComparisonUnavailableError

**使う場面 / When to use**　2つの録音を比較できない理由を表示したい。

**得られるもの / Outcome**　サンプルレート、チャンネル数、比較フレーム数のどれが異なるかと、両入力の値を取得できる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

A comparison mismatch after the evidence and both PCM operands were verified.

~~~js
PcmComparisonUnavailableError
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `new PcmComparisonUnavailableError(message, verifiedEvidence, mismatch, externallySuppliedResourceIds, packageIdentity)` | — |
| `instance.toAuditRecord({ includePackageIdentity = true })` | 音声比較を実行できなかった条件を監査記録に残す。 Describe this local check without embedding original report or resource bytes. |

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L1000) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations)

## pcmWaveS16leDecoder

**使う場面 / When to use**　WAVE録音をどのデコーダーで読んだか記録したい。

**得られるもの / Outcome**　対象のビット深度に合う識別子をdecodedAudio.decoderDescriptionに記録できる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

~~~js
pcmWaveS16leDecoder: "ostf-sdk-riff-wave-s16le-v1"
~~~

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L984) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations)

## pcmWaveS24leDecoder

**使う場面 / When to use**　WAVE録音をどのデコーダーで読んだか記録したい。

**得られるもの / Outcome**　対象のビット深度に合う識別子をdecodedAudio.decoderDescriptionに記録できる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Identifies packed signed 24-bit linear PCM in a supported RIFF/WAVE stream.

~~~js
pcmWaveS24leDecoder: "ostf-sdk-riff-wave-s24le-v1"
~~~

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L986) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations)

## recomputeImplementationObservationEquality

**使う場面 / When to use**　再現性レポートの一致判定を実データで追試したい。

**得られるもの / Outcome**　検証した参照先を使い、対象の一致条件を評価できる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Recompute a native equality criterion over verified resource bindings.

~~~js
await recomputeImplementationObservationEquality(source, maxProfileBytes, claimId, evidenceIndex, reportSource, maxReportBytes, suppliedResources, maxResourceBytes, maxTotalResourceBytes, evidence)
~~~

**戻り値 / Returns** `Promise<Readonly<{ scope: "implementation-observation-equality"; criterion: "bytes-equal" | "json-value-equal"; equal: boolean; computedStatus: "met" | "unmet"; matchesReportedStatus: boolean; ... 18 more ...; reference: Readonly<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L873) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1521)

## recomputeImplementationObservationPcm

**使う場面 / When to use**　異なるビット深度の録音にどれだけ差があるか調べたい。

**得られるもの / Outcome**　16・24ビットのWAVEを同じ振幅単位で比較し、最大誤差またはRMSを確認できる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

![同じ振幅単位でステレオ録音の右チャンネルを比較](../../../docs/images/workshop/pcm-depth.svg)

24ビットの目盛りにそろえると、2フレーム目の右だけが−256から−255に変わります。 The second right-channel sample differs by one 24-bit step.

Compare decoded amplitudes in bound signed 16- or 24-bit WAVE recordings on their declared frame clocks.

~~~js
await recomputeImplementationObservationPcm(source, maxProfileBytes, claimId, evidenceIndex, reportSource, maxReportBytes, suppliedResources, maxResourceBytes, maxTotalResourceBytes, maxComparedFrames, evidence)
~~~

**戻り値 / Returns** `Promise<Readonly<{ scope: "implementation-observation-pcm"; criterion: "pcm-max-absolute-error" | "pcm-root-mean-square-error"; computedValue: number; unit: "normalized-linear-amplitude"; ... 23 more ...; reference: Readonly<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L1215) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../examples/sdk/pcm-depth/compare.mjs#L9)

## recomputePackagedObservation

**使う場面 / When to use**　パッケージ内の観測結果を、指定した根拠資料を使って追試したい。

**得られるもの / Outcome**　パッケージの参照と明示的に渡した外部資料に基づく再計算結果を得られる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance) · [OSTFP](../../../docs/OVERVIEW.md#project)

Recompute a native comparison using package bindings and explicitly supplied external evidence.

~~~js
await recomputePackagedObservation(source, maxProfileBytes, claimId, evidenceIndex, project, memberPath, maxReportBytes, maxResourceBytes, maxTotalResourceBytes, maxComparedFrames, evidence)
~~~

**戻り値 / Returns** `Promise<Readonly<{ externallySuppliedResourceIds: readonly string[]; scope: "implementation-observation-equality"; criterion: "bytes-equal" | "json-value-equal"; equal: boolean; computedStatus: "met" | "unmet"; ... 19 more ...; reference: Readonly<...>; } | { ...; }>>`

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L810) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../examples/sdk/pcm-depth/compare-project.mjs#L10)

## recordPackagedEqualityObservation

**使う場面 / When to use**　ローカル素材の一致を検証し、今回の観測として記録したい。

**得られるもの / Outcome**　固定版の対応条件について比較を実行し、その結果を記録できる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance) · [OSTFP](../../../docs/OVERVIEW.md#project)

Execute an unconditional fixed Reproducibility equality claim against its local Manifest bindings.

~~~js
await recordPackagedEqualityObservation(project, claimId, actor, maxTotalResourceBytes)
~~~

**戻り値 / Returns** `Promise<{ archiveIdentity: Readonly<ArtifactIdentity>; reportSha256: string; path: string; environment: { id: string; software: { id: string; name: string; version: "0.12.0-dev.0"; }[]; platform: { ...; }; limitations: never[]; }; observation: { ...; }; }>`

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L909) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#record-a-packaged-equality-observation) · [実際の呼び出し / Example](../../../examples/sdk/observe_equality.mjs#L6)

## selectOffer

**使う場面 / When to use**　必要な操作と条件に合う実装を選びたい。

**得られるもの / Outcome**　名前を指定した照合では要件ごとの一致、選択操作では宣言順で最初に全条件に一致する提示を得られる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Choose the first fully matched declaration in document order.

~~~js
selectOffer(source, maxByteLength, request)
~~~

**戻り値 / Returns** `Readonly<{ scope: "implementation-offer-selection"; original: ByteSequence; selectedOfferId: string | null; assessments: readonly Readonly<{ offerId: string; status: "unavailable" | "unknown" | "unsupported" | "declared-match"; findings: readonly Readonly<...>[]; }>[]; }>`

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L1369) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#selecting-a-declared-offer) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1224)

## validateReproducibilityGraph

**使う場面 / When to use**　対応宣言を支える根拠の構造や参照を確認したい。

**得られるもの / Outcome**　グラフ検査は文書内の関係を扱う。プロファイルの根拠検査には照合対象の外部資料を渡す。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Validate document-local declarations without selecting or executing an observation.

~~~js
validateReproducibilityGraph(source, maxBytes, maxFindings)
~~~

**戻り値 / Returns** `Readonly<{ original: ByteSequence; provenance: readonly Readonly<{ processId: string; environmentId: string; softwareId: string; streamIds: readonly string[]; dependencies: string[]; resourceIds: readonly string[]; }>[] | undefined; ... 5 more ...; truncated: false; }>`

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L565) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1321)

## verifyDraftEvidence

**使う場面 / When to use**　外部から渡された根拠が指定の資料と対応するか確かめたい。

**得られるもの / Outcome**　資料の識別情報を照合して、その根拠が指す対象を確認できる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Verify a bounded external JSON binding against the exact draft package it claims.

~~~js
await verifyDraftEvidence(source, limits, evidence, maxEvidenceBytes)
~~~

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ historicalSource?: Readonly<{ id: string; artifact: ArtifactIdentity; }>; assertion?: "unknown"; profile: "OSTF-Draft-Evidence"; profileVersion: "0.1.0-draft.1"; kind: "generation-context" | "reproducibility-claim"; id: string; subject: Readonly<...>; }>...`

[宣言 / Source](../../../sdk/typescript/src/native-evidence.ts#L44) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L625)

## verifyImplementationObservationBindings

**使う場面 / When to use**　再現性の観測に使われた素材がそろっているか確認したい。

**得られるもの / Outcome**　観測の参照と資料の対応や、パッケージから取得できる素材を確認できる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Verify direct artifact bindings of an observation reported as met or unmet.

~~~js
await verifyImplementationObservationBindings(source, maxProfileBytes, claimId, evidenceIndex, reportSource, maxReportBytes, suppliedResources, maxResourceBytes, maxTotalResourceBytes, includeDependencies, includeProcessResources, includeObservationEnvironmentResources)
~~~

**戻り値 / Returns** `Promise<Readonly<{ bindings: readonly Readonly<{ dependencies?: readonly string[]; resourceId: string; original: ByteSequence; identity: Readonly<ArtifactIdentity>; }>[]; ... 17 more ...; reference: Readonly<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L370) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1454)

## verifyPackagedPcmAudit

**使う場面 / When to use**　プロジェクトと一緒に渡されたPCM監査を点検したい。

**得られるもの / Outcome**　対象パッケージで監査の記録や由来を検証できる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance) · [OSTFP](../../../docs/OVERVIEW.md#project)

Verify archive pins, provenance, and selected evidence bytes without rerunning the comparison.

~~~js
await verifyPackagedPcmAudit(audit, source, maxProfileBytes, claimId, evidenceIndex, project, memberPath, maxReportBytes, maxResourceBytes, maxTotalResourceBytes, evidence)
~~~

**戻り値 / Returns** `Promise<Readonly<{ scope: "pcm-audit-package-evidence"; origins: Readonly<{ resources: readonly Readonly<{ resourceId: string; status: "bound" | "unbound"; }>[]; packageIdentity?: Readonly<ArtifactIdentity>; ... 4 more ...; claimId: string; }>; ... 4 more ...; verifiedResources: readonly Readonly<...>[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L1150) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1851)

## verifyPackagedPcmAuditOrigins

**使う場面 / When to use**　プロジェクトと一緒に渡されたPCM監査を点検したい。

**得られるもの / Outcome**　対象パッケージで監査の記録や由来を検証できる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance) · [OSTFP](../../../docs/OVERVIEW.md#project)

Recheck the saved package/external classification of the listed resources.

~~~js
await verifyPackagedPcmAuditOrigins(audit, project, memberPath, maxReportBytes)
~~~

**戻り値 / Returns** `Promise<Readonly<{ resources: readonly Readonly<{ resourceId: string; status: "bound" | "unbound"; }>[]; packageIdentity?: Readonly<ArtifactIdentity>; scope: "pcm-audit-package-origins"; memberPath: string; reportIdentity: Readonly<...>; observationId: string; claimId: string; }>>`

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L1113) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1845)

## verifyPcmAuditRecord

**使う場面 / When to use**　音声比較の監査記録が今回の対象や比較条件に対応するか確かめたい。

**得られるもの / Outcome**　記録単位または対象範囲単位で照合できる。波形の編集には音声処理の項目を使う。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Recheck the report and the resources explicitly listed in a version 1 local audit.

~~~js
await verifyPcmAuditRecord(audit, reportSource, maxReportBytes, suppliedResources, maxResourceBytes, maxTotalResourceBytes)
~~~

**戻り値 / Returns** `Promise<Readonly<{ scope: "pcm-audit-listed-identities"; reportIdentity: Readonly<ArtifactIdentity>; observationId: string; claimId: string; verifiedResources: readonly Readonly<{ ...; }>[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L1085) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1777)

## verifyPcmAuditScope

**使う場面 / When to use**　音声比較の監査記録が今回の対象や比較条件に対応するか確かめたい。

**得られるもの / Outcome**　記録単位または対象範囲単位で照合できる。波形の編集には音声処理の項目を使う。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Recheck all evidence required by the caller's selected observation scope.

~~~js
await verifyPcmAuditScope(audit, source, maxProfileBytes, claimId, evidenceIndex, reportSource, maxReportBytes, suppliedResources, maxResourceBytes, maxTotalResourceBytes, evidence)
~~~

**戻り値 / Returns** `Promise<Readonly<{ scope: "pcm-audit-selected-identities"; evidenceScope: Readonly<{ includeDependencies: boolean; includeProcessResources: boolean; includeObservationEnvironmentResources: boolean; }>; reportIdentity: Readonly<...>; observationId: string; claimId: string; verifiedResources: readonly Readonly<...>[];...`

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L1168) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1780)
