<a id="javascript--check-capabilities-and-reproducibility"></a>
# JavaScript · 対応能力・根拠・再現性を確かめる

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/javascript/evidence.md) [![日本語](../../../../../images/nav/lang-ja.svg)](evidence.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/javascript/evidence.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/javascript/evidence.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../../sdk/reference/javascript/evidence.md)



対応能力・根拠・再現性を確かめる

[この言語の索引](README.md)

| API | 使う場面 | 得られるもの |
|---|---|---|
| [authorDraftEvidence](#authordraftevidence) | どの資料についての根拠かを記録し、プロジェクトと一緒に渡したい。 | 指定した資料への束縛を作成できる。添付する場合は対象の役割を指定し、パッケージへ加える。 |
| [checkImplementationOffer](#checkimplementationoffer) | 必要な操作と条件に合う実装を選びたい。 | 名前を指定した照合では要件ごとの一致、選択操作では宣言順で最初に全条件に一致する提示を得られる。 |
| [describeCapabilities](#describecapabilities) | SDKがどの音楽編集・交換操作に対応しているかアプリの起動時に調べたい。 | この言語実装が宣言する対応操作と条件をUTF-8で取得できる。 |
| [inspectImplementationProfile](#inspectimplementationprofile) | 他のアプリがどの機能に対応すると宣言しているか知りたい。 | プロファイルとローカル参照を読んで、候補になる機能を調べられる。 |
| [inspectImplementationProfileEvidence](#inspectimplementationprofileevidence) | 対応宣言を支える根拠の構造や参照を確認したい。 | グラフ検査は文書内の関係を扱う。プロファイルの根拠検査には照合対象の外部資料を渡す。 |
| [inspectPackagedObservationAvailability](#inspectpackagedobservationavailability) | 再現性の観測に使われた素材がそろっているか確認したい。 | 観測の参照と資料の対応や、パッケージから取得できる素材を確認できる。 |
| [PcmComparisonUnavailableError](#pcmcomparisonunavailableerror) | 2つの録音を比較できない理由を表示したい | サンプルレート、チャンネル数、比較フレーム数のどれが異なるかと、両入力の値を取得できる。 |
| [pcmWaveS16leDecoder](#pcmwaves16ledecoder) | WAVE録音をどのデコーダーで読んだか記録したい | 対象のビット深度に合う識別子をdecodedAudio.decoderDescriptionに記録できる。 |
| [pcmWaveS24leDecoder](#pcmwaves24ledecoder) | WAVE録音をどのデコーダーで読んだか記録したい | 対象のビット深度に合う識別子をdecodedAudio.decoderDescriptionに記録できる。 |
| [recomputeImplementationObservationEquality](#recomputeimplementationobservationequality) | 再現性レポートの一致判定を実データで追試したい。 | 検証した参照先を使い、対象の一致条件を評価できる。 |
| [recomputeImplementationObservationPcm](#recomputeimplementationobservationpcm) | 異なるビット深度の録音にどれだけ差があるか調べたい | 16・24ビットのWAVEを同じ振幅単位で比較し、最大誤差またはRMSを確認できる。 |
| [recomputePackagedObservation](#recomputepackagedobservation) | パッケージ内の観測結果を、指定した根拠資料を使って追試したい。 | パッケージの参照と明示的に渡した外部資料に基づく再計算結果を得られる。 |
| [recordPackagedEqualityObservation](#recordpackagedequalityobservation) | ローカル素材の一致を検証し、今回の観測として記録したい。 | 固定版の対応条件について比較を実行し、その結果を記録できる。 |
| [selectOffer](#selectoffer) | 必要な操作と条件に合う実装を選びたい。 | 名前を指定した照合では要件ごとの一致、選択操作では宣言順で最初に全条件に一致する提示を得られる。 |
| [validateReproducibilityGraph](#validatereproducibilitygraph) | 対応宣言を支える根拠の構造や参照を確認したい。 | グラフ検査は文書内の関係を扱う。プロファイルの根拠検査には照合対象の外部資料を渡す。 |
| [verifyDraftEvidence](#verifydraftevidence) | 外部から渡された根拠が指定の資料と対応するか確かめたい。 | 資料の識別情報を照合して、その根拠が指す対象を確認できる。 |
| [verifyImplementationObservationBindings](#verifyimplementationobservationbindings) | 再現性の観測に使われた素材がそろっているか確認したい。 | 観測の参照と資料の対応や、パッケージから取得できる素材を確認できる。 |
| [verifyPackagedPcmAudit](#verifypackagedpcmaudit) | プロジェクトと一緒に渡されたPCM監査を点検したい。 | 対象パッケージで監査の記録や由来を検証できる。 |
| [verifyPackagedPcmAuditOrigins](#verifypackagedpcmauditorigins) | プロジェクトと一緒に渡されたPCM監査を点検したい。 | 対象パッケージで監査の記録や由来を検証できる。 |
| [verifyPcmAuditRecord](#verifypcmauditrecord) | 音声比較の監査記録が今回の対象や比較条件に対応するか確かめたい。 | 記録単位または対象範囲単位で照合できる。波形の編集には音声処理の項目を使う。 |
| [verifyPcmAuditScope](#verifypcmauditscope) | 音声比較の監査記録が今回の対象や比較条件に対応するか確かめたい。 | 記録単位または対象範囲単位で照合できる。波形の編集には音声処理の項目を使う。 |

## authorDraftEvidence

[EN](../../../../en/sdk/reference/javascript/evidence.md#authordraftevidence) · [ES](../../../../es/sdk/reference/javascript/evidence.md#authordraftevidence) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#authordraftevidence)

**使う場面**　どの資料についての根拠かを記録し、プロジェクトと一緒に渡したい。

**得られるもの**　指定した資料への束縛を作成できる。添付する場合は対象の役割を指定し、パッケージへ加える。

**関連する仕様分野**　[能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

著者は、要請を執行したり、観察を行わずに、正確な論文草案に拘束する。

~~~js
await authorDraftEvidence(source, limits, input)
~~~

**戻り値** `Promise<Readonly<{ historicalSource?: Readonly<{ id: string; artifact: ArtifactIdentity; }>; assertion?: "unknown"; profile: "OSTF-Draft-Evidence"; profileVersion: "0.1.0-draft.1"; kind: "generation-context" | "reproducibility-claim"; id: string; subject: Readonly<...>; }>>`

[宣言](../../../../../../sdk/typescript/src/native-evidence.ts#L14) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../examples/sdk/draft-adoption.mjs#L31)

## checkImplementationOffer

[EN](../../../../en/sdk/reference/javascript/evidence.md#checkimplementationoffer) · [ES](../../../../es/sdk/reference/javascript/evidence.md#checkimplementationoffer) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#checkimplementationoffer)

**使う場面**　必要な操作と条件に合う実装を選びたい。

**得られるもの**　名前を指定した照合では要件ごとの一致、選択操作では宣言順で最初に全条件に一致する提示を得られる。

**関連する仕様分野**　[能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

明示的に指定されたオファーの条件を比較します。

~~~js
checkImplementationOffer(source, maxByteLength, offerId, request)
~~~

**戻り値** `Readonly<{ scope: "implementation-offer-conditions"; original: ByteSequence; offer: Readonly<{ effectiveLimits: Readonly<Record<string, number | readonly number[]>>; emptyLimitIntersections: readonly string[]; ... 4 more ...; requiredDependencies: readonly Readonly<...>[]; }>; status: "unavailable" | ... 2 more ... ...`

[宣言](../../../../../../sdk/typescript/src/implementation-profile.ts#L1307) · [操作の契約](../../API_REFERENCE.md#selecting-a-declared-offer) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1158)

## describeCapabilities

[EN](../../../../en/sdk/reference/javascript/evidence.md#describecapabilities) · [ES](../../../../es/sdk/reference/javascript/evidence.md#describecapabilities) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#describecapabilities)

**使う場面**　SDKがどの音楽編集・交換操作に対応しているかアプリの起動時に調べたい。

**得られるもの**　この言語実装が宣言する対応操作と条件をUTF-8で取得できる。

**関連する仕様分野**　[能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

このバンドの制限されたオペレーティングオファーの新鮮なUTF-8スナップショットを返します。

~~~js
describeCapabilities()
~~~

**戻り値** `Uint8Array`

[宣言](../../../../../../sdk/typescript/src/implementation-profile.ts#L16) · [操作の契約](../../API_REFERENCE.md#describe-this-implementation) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1152)

## inspectImplementationProfile

[EN](../../../../en/sdk/reference/javascript/evidence.md#inspectimplementationprofile) · [ES](../../../../es/sdk/reference/javascript/evidence.md#inspectimplementationprofile) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#inspectimplementationprofile)

**使う場面**　他のアプリがどの機能に対応すると宣言しているか知りたい。

**得られるもの**　プロファイルとローカル参照を読んで、候補になる機能を調べられる。

**関連する仕様分野**　[能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

申告の参照をチェックし、証拠の文書を解決せずに正確なバイトを保存します。

~~~js
inspectImplementationProfile(source, maxByteLength)
~~~

**戻り値** `Readonly<{ scope: "implementation-profile-declarations"; original: ByteSequence; profileId: string; implementationId: string; implementationVersion: string; claims: readonly Readonly<{ id: string; ... 11 more ...; limits: Readonly<...>; }>[]; offers: readonly Readonly<...>[]; dependencies: readonly Readonly<...>[]; }>`

[宣言](../../../../../../sdk/typescript/src/implementation-profile.ts#L193) · [操作の契約](../../API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1153)

## inspectImplementationProfileEvidence

[EN](../../../../en/sdk/reference/javascript/evidence.md#inspectimplementationprofileevidence) · [ES](../../../../es/sdk/reference/javascript/evidence.md#inspectimplementationprofileevidence) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#inspectimplementationprofileevidence)

**使う場面**　対応宣言を支える根拠の構造や参照を確認したい。

**得られるもの**　グラフ検査は文書内の関係を扱う。プロファイルの根拠検査には照合対象の外部資料を渡す。

**関連する仕様分野**　[能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

供給された証拠を確認し、サポートされた先住民レポートの記録タイプのみを解決します。

~~~js
await inspectImplementationProfileEvidence(source, maxProfileBytes, claimId, evidenceIndex, reportSource, maxReportBytes)
~~~

**戻り値** `Promise<Readonly<{ status: "artifact-only"; original: ByteSequence; report: ByteSequence; reportIdentity: Readonly<ArtifactIdentity>; reference: Readonly<...>; }> | Readonly<...> | Readonly<...>>`

[宣言](../../../../../../sdk/typescript/src/implementation-profile.ts#L268) · [操作の契約](../../API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1394)

## inspectPackagedObservationAvailability

[EN](../../../../en/sdk/reference/javascript/evidence.md#inspectpackagedobservationavailability) · [ES](../../../../es/sdk/reference/javascript/evidence.md#inspectpackagedobservationavailability) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#inspectpackagedobservationavailability)

**使う場面**　再現性の観測に使われた素材がそろっているか確認したい。

**得られるもの**　観測の参照と資料の対応や、パッケージから取得できる素材を確認できる。

**関連する仕様分野**　[能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

選択した観察のマニフェストリソースリンクのみをチェックします。

~~~js
await inspectPackagedObservationAvailability(source, maxProfileBytes, claimId, evidenceIndex, project, memberPath, maxReportBytes, evidence)
~~~

**戻り値** `Promise<Readonly<{ scope: "packaged-observation-availability"; memberPath: string; criterionKind: unknown; resources: readonly (Readonly<{ resourceId: string; status: "bound"; }> | Readonly<{ resourceId: string; status: "unbound"; }>)[]; ... 16 more ...; reference: Readonly<...>; }>>`

[宣言](../../../../../../sdk/typescript/src/implementation-profile.ts#L356) · [操作の契約](../../API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1447)

## PcmComparisonUnavailableError

[EN](../../../../en/sdk/reference/javascript/evidence.md#pcmcomparisonunavailableerror) · [ES](../../../../es/sdk/reference/javascript/evidence.md#pcmcomparisonunavailableerror) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#pcmcomparisonunavailableerror)

**使う場面**　2つの録音を比較できない理由を表示したい。

**得られるもの**　サンプルレート、チャンネル数、比較フレーム数のどれが異なるかと、両入力の値を取得できる。

**関連する仕様分野**　[能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

証拠とPCMの両方のオペレーターが確認された後、比較不一致。

~~~js
PcmComparisonUnavailableError
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `new PcmComparisonUnavailableError(message, verifiedEvidence, mismatch, externallySuppliedResourceIds, packageIdentity)` | — |
| `instance.toAuditRecord({ includePackageIdentity = true })` | 音声比較を実行できなかった条件を監査記録に残す。 オリジナルのレポートやリソースバイトを入力せずに、この地元チェックを説明します。 |

[宣言](../../../../../../sdk/typescript/src/implementation-profile.ts#L946) · [操作の契約](../../API_REFERENCE.md#implementation-profile-10-declarations)

## pcmWaveS16leDecoder

[EN](../../../../en/sdk/reference/javascript/evidence.md#pcmwaves16ledecoder) · [ES](../../../../es/sdk/reference/javascript/evidence.md#pcmwaves16ledecoder) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#pcmwaves16ledecoder)

**使う場面**　WAVE録音をどのデコーダーで読んだか記録したい。

**得られるもの**　対象のビット深度に合う識別子をdecodedAudio.decoderDescriptionに記録できる。

**関連する仕様分野**　[能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

~~~js
pcmWaveS16leDecoder: "ostf-sdk-riff-wave-s16le-v1"
~~~

[宣言](../../../../../../sdk/typescript/src/implementation-profile.ts#L928) · [操作の契約](../../API_REFERENCE.md#implementation-profile-10-declarations)

## pcmWaveS24leDecoder

[EN](../../../../en/sdk/reference/javascript/evidence.md#pcmwaves24ledecoder) · [ES](../../../../es/sdk/reference/javascript/evidence.md#pcmwaves24ledecoder) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#pcmwaves24ledecoder)

**使う場面**　WAVE録音をどのデコーダーで読んだか記録したい。

**得られるもの**　対象のビット深度に合う識別子をdecodedAudio.decoderDescriptionに記録できる。

**関連する仕様分野**　[能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

PCM方式1のRIFF/WAVEで、符号付き24ビットを3バイトに格納するデコーダーを識別します。

~~~js
pcmWaveS24leDecoder: "ostf-sdk-riff-wave-s24le-v1"
~~~

[宣言](../../../../../../sdk/typescript/src/implementation-profile.ts#L930) · [操作の契約](../../API_REFERENCE.md#implementation-profile-10-declarations)

## recomputeImplementationObservationEquality

[EN](../../../../en/sdk/reference/javascript/evidence.md#recomputeimplementationobservationequality) · [ES](../../../../es/sdk/reference/javascript/evidence.md#recomputeimplementationobservationequality) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#recomputeimplementationobservationequality)

**使う場面**　再現性レポートの一致判定を実データで追試したい。

**得られるもの**　検証した参照先を使い、対象の一致条件を評価できる。

**関連する仕様分野**　[能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

実証された資源結合に先住民の平等基準を再現する。

~~~js
await recomputeImplementationObservationEquality(source, maxProfileBytes, claimId, evidenceIndex, reportSource, maxReportBytes, suppliedResources, maxResourceBytes, maxTotalResourceBytes, evidence)
~~~

**戻り値** `Promise<Readonly<{ scope: "implementation-observation-equality"; criterion: "bytes-equal" | "json-value-equal"; equal: boolean; computedStatus: "met" | "unmet"; matchesReportedStatus: boolean; ... 18 more ...; reference: Readonly<...>; }>>`

[宣言](../../../../../../sdk/typescript/src/implementation-profile.ts#L817) · [操作の契約](../../API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1487)

## recomputeImplementationObservationPcm

[EN](../../../../en/sdk/reference/javascript/evidence.md#recomputeimplementationobservationpcm) · [ES](../../../../es/sdk/reference/javascript/evidence.md#recomputeimplementationobservationpcm) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#recomputeimplementationobservationpcm)

**使う場面**　異なるビット深度の録音にどれだけ差があるか調べたい。

**得られるもの**　16・24ビットのWAVEを同じ振幅単位で比較し、最大誤差またはRMSを確認できる。

**関連する仕様分野**　[能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

![同じ振幅単位でステレオ録音の右チャンネルを比較](../../../../../images/workshop/ja/pcm-depth.svg)

24ビットの目盛りにそろえると、2フレーム目の右だけが−256から−255に変わります。 2つ目の右チャンネルのサンプルには24ビットの1段階分の差があります。

対応付けた16・24ビットWAVEを、それぞれのフレーム位置でデコードして振幅を比較します。

~~~js
await recomputeImplementationObservationPcm(source, maxProfileBytes, claimId, evidenceIndex, reportSource, maxReportBytes, suppliedResources, maxResourceBytes, maxTotalResourceBytes, maxComparedFrames, evidence)
~~~

**戻り値** `Promise<Readonly<{ scope: "implementation-observation-pcm"; criterion: "pcm-max-absolute-error" | "pcm-root-mean-square-error"; computedValue: number; unit: "normalized-linear-amplitude"; ... 23 more ...; reference: Readonly<...>; }>>`

[宣言](../../../../../../sdk/typescript/src/implementation-profile.ts#L1159) · [操作の契約](../../API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し](../../../../../../examples/sdk/pcm-depth/compare.mjs#L9)

## recomputePackagedObservation

[EN](../../../../en/sdk/reference/javascript/evidence.md#recomputepackagedobservation) · [ES](../../../../es/sdk/reference/javascript/evidence.md#recomputepackagedobservation) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#recomputepackagedobservation)

**使う場面**　パッケージ内の観測結果を、指定した根拠資料を使って追試したい。

**得られるもの**　パッケージの参照と明示的に渡した外部資料に基づく再計算結果を得られる。

**関連する仕様分野**　[能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

パッケージ結合と明示的に提供された外部証拠を使用して先住民の比較を再検討する。

~~~js
await recomputePackagedObservation(source, maxProfileBytes, claimId, evidenceIndex, project, memberPath, maxReportBytes, maxResourceBytes, maxTotalResourceBytes, maxComparedFrames, evidence)
~~~

**戻り値** `Promise<Readonly<{ externallySuppliedResourceIds: readonly string[]; scope: "implementation-observation-equality"; criterion: "bytes-equal" | "json-value-equal"; equal: boolean; computedStatus: "met" | "unmet"; ... 19 more ...; reference: Readonly<...>; } | { ...; }>>`

[宣言](../../../../../../sdk/typescript/src/implementation-profile.ts#L754) · [操作の契約](../../API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し](../../../../../../examples/sdk/pcm-depth/compare-project.mjs#L10)

## recordPackagedEqualityObservation

[EN](../../../../en/sdk/reference/javascript/evidence.md#recordpackagedequalityobservation) · [ES](../../../../es/sdk/reference/javascript/evidence.md#recordpackagedequalityobservation) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#recordpackagedequalityobservation)

**使う場面**　ローカル素材の一致を検証し、今回の観測として記録したい。

**得られるもの**　固定版の対応条件について比較を実行し、その結果を記録できる。

**関連する仕様分野**　[能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

現地のマニフェストの結びつきに対して、無条件の固定再生性平等主張を実行する。

~~~js
await recordPackagedEqualityObservation(project, claimId, actor, maxTotalResourceBytes)
~~~

**戻り値** `Promise<{ archiveIdentity: Readonly<ArtifactIdentity>; reportSha256: string; path: string; environment: { id: string; software: { id: string; name: string; version: "0.12.0-dev.0"; }[]; platform: { ...; }; limitations: never[]; }; observation: { ...; }; }>`

[宣言](../../../../../../sdk/typescript/src/implementation-profile.ts#L853) · [操作の契約](../../API_REFERENCE.md#record-a-packaged-equality-observation) · [実際の呼び出し](../../../../../../examples/sdk/observe_equality.mjs#L6)

## selectOffer

[EN](../../../../en/sdk/reference/javascript/evidence.md#selectoffer) · [ES](../../../../es/sdk/reference/javascript/evidence.md#selectoffer) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#selectoffer)

**使う場面**　必要な操作と条件に合う実装を選びたい。

**得られるもの**　名前を指定した照合では要件ごとの一致、選択操作では宣言順で最初に全条件に一致する提示を得られる。

**関連する仕様分野**　[能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

文書の順序で最初に完全に合致した宣言を選択します。

~~~js
selectOffer(source, maxByteLength, request)
~~~

**戻り値** `Readonly<{ scope: "implementation-offer-selection"; original: ByteSequence; selectedOfferId: string | null; assessments: readonly Readonly<{ offerId: string; status: "unavailable" | "unknown" | "unsupported" | "declared-match"; findings: readonly Readonly<...>[]; }>[]; }>`

[宣言](../../../../../../sdk/typescript/src/implementation-profile.ts#L1320) · [操作の契約](../../API_REFERENCE.md#selecting-a-declared-offer) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1190)

## validateReproducibilityGraph

[EN](../../../../en/sdk/reference/javascript/evidence.md#validatereproducibilitygraph) · [ES](../../../../es/sdk/reference/javascript/evidence.md#validatereproducibilitygraph) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#validatereproducibilitygraph)

**使う場面**　対応宣言を支える根拠の構造や参照を確認したい。

**得られるもの**　グラフ検査は文書内の関係を扱う。プロファイルの根拠検査には照合対象の外部資料を渡す。

**関連する仕様分野**　[能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

ドキュメント・ローカル宣言を確認し、観察を選択したり実行したりしない。

~~~js
validateReproducibilityGraph(source, maxBytes, maxFindings)
~~~

**戻り値** `Readonly<{ original: ByteSequence; provenance: readonly Readonly<{ processId: string; environmentId: string; softwareId: string; streamIds: readonly string[]; dependencies: string[]; resourceIds: readonly string[]; }>[] | undefined; ... 5 more ...; truncated: false; }>`

[宣言](../../../../../../sdk/typescript/src/implementation-profile.ts#L509) · [操作の契約](../../API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1287)

## verifyDraftEvidence

[EN](../../../../en/sdk/reference/javascript/evidence.md#verifydraftevidence) · [ES](../../../../es/sdk/reference/javascript/evidence.md#verifydraftevidence) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#verifydraftevidence)

**使う場面**　外部から渡された根拠が指定の資料と対応するか確かめたい。

**得られるもの**　資料の識別情報を照合して、その根拠が指す対象を確認できる。

**関連する仕様分野**　[能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

主張する正確なプロジェクトパッケージに対して制限された外部JSONの結びつきを確認します。

~~~js
await verifyDraftEvidence(source, limits, evidence, maxEvidenceBytes)
~~~

**戻り値** `Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ historicalSource?: Readonly<{ id: string; artifact: ArtifactIdentity; }>; assertion?: "unknown"; profile: "OSTF-Draft-Evidence"; profileVersion: "0.1.0-draft.1"; kind: "generation-context" | "reproducibility-claim"; id: string; subject: Readonly<...>; }>...`

[宣言](../../../../../../sdk/typescript/src/native-evidence.ts#L44) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L602)

## verifyImplementationObservationBindings

[EN](../../../../en/sdk/reference/javascript/evidence.md#verifyimplementationobservationbindings) · [ES](../../../../es/sdk/reference/javascript/evidence.md#verifyimplementationobservationbindings) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#verifyimplementationobservationbindings)

**使う場面**　再現性の観測に使われた素材がそろっているか確認したい。

**得られるもの**　観測の参照と資料の対応や、パッケージから取得できる素材を確認できる。

**関連する仕様分野**　[能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

観察の直接関連を確認し、合致または不合致であると報告した。

~~~js
await verifyImplementationObservationBindings(source, maxProfileBytes, claimId, evidenceIndex, reportSource, maxReportBytes, suppliedResources, maxResourceBytes, maxTotalResourceBytes, includeDependencies, includeProcessResources, includeObservationEnvironmentResources)
~~~

**戻り値** `Promise<Readonly<{ bindings: readonly Readonly<{ dependencies?: readonly string[]; resourceId: string; original: ByteSequence; identity: Readonly<ArtifactIdentity>; }>[]; ... 17 more ...; reference: Readonly<...>; }>>`

[宣言](../../../../../../sdk/typescript/src/implementation-profile.ts#L314) · [操作の契約](../../API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1420)

## verifyPackagedPcmAudit

[EN](../../../../en/sdk/reference/javascript/evidence.md#verifypackagedpcmaudit) · [ES](../../../../es/sdk/reference/javascript/evidence.md#verifypackagedpcmaudit) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#verifypackagedpcmaudit)

**使う場面**　プロジェクトと一緒に渡されたPCM監査を点検したい。

**得られるもの**　対象パッケージで監査の記録や由来を検証できる。

**関連する仕様分野**　[能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

アーカイブピン、起源、および選択された証拠バイトを確認し、比較を妨げずに。

~~~js
await verifyPackagedPcmAudit(audit, source, maxProfileBytes, claimId, evidenceIndex, project, memberPath, maxReportBytes, maxResourceBytes, maxTotalResourceBytes, evidence)
~~~

**戻り値** `Promise<Readonly<{ scope: "pcm-audit-package-evidence"; origins: Readonly<{ resources: readonly Readonly<{ resourceId: string; status: "bound" | "unbound"; }>[]; packageIdentity?: Readonly<ArtifactIdentity>; ... 4 more ...; claimId: string; }>; ... 4 more ...; verifiedResources: readonly Readonly<...>[]; }>>`

[宣言](../../../../../../sdk/typescript/src/implementation-profile.ts#L1094) · [操作の契約](../../API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1817)

## verifyPackagedPcmAuditOrigins

[EN](../../../../en/sdk/reference/javascript/evidence.md#verifypackagedpcmauditorigins) · [ES](../../../../es/sdk/reference/javascript/evidence.md#verifypackagedpcmauditorigins) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#verifypackagedpcmauditorigins)

**使う場面**　プロジェクトと一緒に渡されたPCM監査を点検したい。

**得られるもの**　対象パッケージで監査の記録や由来を検証できる。

**関連する仕様分野**　[能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

保存されたパッケージ/リストされたリソースの外部分類をリクエストします。

~~~js
await verifyPackagedPcmAuditOrigins(audit, project, memberPath, maxReportBytes)
~~~

**戻り値** `Promise<Readonly<{ resources: readonly Readonly<{ resourceId: string; status: "bound" | "unbound"; }>[]; packageIdentity?: Readonly<ArtifactIdentity>; scope: "pcm-audit-package-origins"; memberPath: string; reportIdentity: Readonly<...>; observationId: string; claimId: string; }>>`

[宣言](../../../../../../sdk/typescript/src/implementation-profile.ts#L1057) · [操作の契約](../../API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1811)

## verifyPcmAuditRecord

[EN](../../../../en/sdk/reference/javascript/evidence.md#verifypcmauditrecord) · [ES](../../../../es/sdk/reference/javascript/evidence.md#verifypcmauditrecord) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#verifypcmauditrecord)

**使う場面**　音声比較の監査記録が今回の対象や比較条件に対応するか確かめたい。

**得られるもの**　記録単位または対象範囲単位で照合できる。波形の編集には音声処理の項目を使う。

**関連する仕様分野**　[能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

レポートと地元監査版1に明示的に記載されている資源をリハビリします。

~~~js
await verifyPcmAuditRecord(audit, reportSource, maxReportBytes, suppliedResources, maxResourceBytes, maxTotalResourceBytes)
~~~

**戻り値** `Promise<Readonly<{ scope: "pcm-audit-listed-identities"; reportIdentity: Readonly<ArtifactIdentity>; observationId: string; claimId: string; verifiedResources: readonly Readonly<{ ...; }>[]; }>>`

[宣言](../../../../../../sdk/typescript/src/implementation-profile.ts#L1029) · [操作の契約](../../API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1743)

## verifyPcmAuditScope

[EN](../../../../en/sdk/reference/javascript/evidence.md#verifypcmauditscope) · [ES](../../../../es/sdk/reference/javascript/evidence.md#verifypcmauditscope) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#verifypcmauditscope)

**使う場面**　音声比較の監査記録が今回の対象や比較条件に対応するか確かめたい。

**得られるもの**　記録単位または対象範囲単位で照合できる。波形の編集には音声処理の項目を使う。

**関連する仕様分野**　[能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

呼び出し者の選択された観測範囲に必要なすべての証拠を撤回します。

~~~js
await verifyPcmAuditScope(audit, source, maxProfileBytes, claimId, evidenceIndex, reportSource, maxReportBytes, suppliedResources, maxResourceBytes, maxTotalResourceBytes, evidence)
~~~

**戻り値** `Promise<Readonly<{ scope: "pcm-audit-selected-identities"; evidenceScope: Readonly<{ includeDependencies: boolean; includeProcessResources: boolean; includeObservationEnvironmentResources: boolean; }>; reportIdentity: Readonly<...>; observationId: string; claimId: string; verifiedResources: readonly Readonly<...>[];...`

[宣言](../../../../../../sdk/typescript/src/implementation-profile.ts#L1112) · [操作の契約](../../API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1746)
