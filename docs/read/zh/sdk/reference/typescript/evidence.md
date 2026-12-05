<a id="typescript--check-capabilities-and-reproducibility"></a>
# TypeScript · 检查能力与可复现性

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/typescript/evidence.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/typescript/evidence.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/typescript/evidence.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](evidence.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../../sdk/reference/typescript/evidence.md)



检查能力与可复现性

[当前编程语言索引](README.md)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [authorDraftEvidence](#authordraftevidence) | 把证据随项目交付，并注明它对应哪份资料。 | 将证据绑定到指定资料，加入包时声明其角色。 |
| [checkImplementationOffer](#checkimplementationoffer) | 为所需操作及条件选择合适的实现。 | 对指定能力声明逐项匹配，或按声明顺序选取第一个满足全部要求的选项。 |
| [describeCapabilities](#describecapabilities) | 应用启动时查询 SDK 支持哪些音乐编辑或交换操作。 | 以 UTF-8 取得当前语言实现声明的操作及适用条件。 |
| [DraftEvidenceInput](#draftevidenceinput) | 把证据随项目交付，并注明它对应哪份资料。 | 将证据绑定到指定资料，加入包时声明其角色。 |
| [EqualityObserver](#equalityobserver) | 用实际数据复核可复现性报告的匹配结论。 | 使用已核实的引用评估指定匹配条件。 |
| [ImplementationOfferRequest](#implementationofferrequest) | 为所需操作及条件选择合适的实现。 | 对指定能力声明逐项匹配，或按声明顺序选取第一个满足全部要求的选项。 |
| [ImplementationOfferRequirement](#implementationofferrequirement) | 为所需操作及条件选择合适的实现。 | 对指定能力声明逐项匹配，或按声明顺序选取第一个满足全部要求的选项。 |
| [inspectImplementationProfile](#inspectimplementationprofile) | 查询其他应用声明支持的功能。 | 读取实现配置文件及本地引用，了解可能可用的能力。 |
| [inspectImplementationProfileEvidence](#inspectimplementationprofileevidence) | 检查支持能力声明的证据结构和引用。 | 图检查处理文档内部关系；检查实现配置文件的证据时，需提供相应外部资料。 |
| [inspectPackagedObservationAvailability](#inspectpackagedobservationavailability) | 确认可复现性观测使用的素材是否齐备。 | 核对观测引用与资料，并查看包内可取得哪些素材。 |
| [ObservationEvidenceOptions](#observationevidenceoptions) | 使用指定证据重新验证包内观测。 | 根据包内引用和明确传入的外部资料取得重算结果。 |
| [PackagedObservationEvidenceOptions](#packagedobservationevidenceoptions) | 使用指定证据重新验证包内观测。 | 根据包内引用和明确传入的外部资料取得重算结果。 |
| [PackageEvidenceRole](#packageevidencerole) | 把证据随项目交付，并注明它对应哪份资料。 | 将证据绑定到指定资料，加入包时声明其角色。 |
| [PcmComparisonUnavailableError](#pcmcomparisonunavailableerror) | 说明两段录音无法比较的原因 | 可查看采样率、声道数或比较帧数的哪一项不一致，以及两个输入的各自取值。 |
| [pcmWaveS16leDecoder](#pcmwaves16ledecoder) | 标记读取 WAVE 录音所用的解码器 | 将对应位深的标识符写入 decodedAudio.decoderDescription。 |
| [pcmWaveS24leDecoder](#pcmwaves24ledecoder) | 标记读取 WAVE 录音所用的解码器 | 将对应位深的标识符写入 decodedAudio.decoderDescription。 |
| [recomputeImplementationObservationEquality](#recomputeimplementationobservationequality) | 用实际数据复核可复现性报告的匹配结论。 | 使用已核实的引用评估指定匹配条件。 |
| [recomputeImplementationObservationPcm](#recomputeimplementationobservationpcm) | 测量不同位深录音之间的差异 | 以同一振幅刻度比较 16 位和 24 位 WAVE 录音，计算最大误差或均方根误差。 |
| [recomputePackagedObservation](#recomputepackagedobservation) | 使用指定证据重新验证包内观测。 | 根据包内引用和明确传入的外部资料取得重算结果。 |
| [recordPackagedEqualityObservation](#recordpackagedequalityobservation) | 验证本地素材是否一致，并记录本次观测。 | 在固定版本支持的条件下执行比较并记录结果。 |
| [selectOffer](#selectoffer) | 为所需操作及条件选择合适的实现。 | 对指定能力声明逐项匹配，或按声明顺序选取第一个满足全部要求的选项。 |
| [validateReproducibilityGraph](#validatereproducibilitygraph) | 检查支持能力声明的证据结构和引用。 | 图检查处理文档内部关系；检查实现配置文件的证据时，需提供相应外部资料。 |
| [verifyDraftEvidence](#verifydraftevidence) | 核实外部证据是否指向指定资料。 | 通过比对资料标识确认该证据所指的对象。 |
| [verifyImplementationObservationBindings](#verifyimplementationobservationbindings) | 确认可复现性观测使用的素材是否齐备。 | 核对观测引用与资料，并查看包内可取得哪些素材。 |
| [verifyPackagedPcmAudit](#verifypackagedpcmaudit) | 检查随项目交付的 PCM 审核记录。 | 对照目标包核实审核记录及其来源。 |
| [verifyPackagedPcmAuditOrigins](#verifypackagedpcmauditorigins) | 检查随项目交付的 PCM 审核记录。 | 对照目标包核实审核记录及其来源。 |
| [verifyPcmAuditRecord](#verifypcmauditrecord) | 核对音频比较审核的目标和条件。 | 可按记录或目标范围核对；编辑采样需使用专门的音频操作。 |
| [verifyPcmAuditScope](#verifypcmauditscope) | 核对音频比较审核的目标和条件。 | 可按记录或目标范围核对；编辑采样需使用专门的音频操作。 |

## authorDraftEvidence

[EN](../../../../en/sdk/reference/typescript/evidence.md#authordraftevidence) · [JA](../../../../ja/sdk/reference/typescript/evidence.md#authordraftevidence) · [ES](../../../../es/sdk/reference/typescript/evidence.md#authordraftevidence)

**使用场景**　把证据随项目交付，并注明它对应哪份资料。

**可以获得什么**　将证据绑定到指定资料，加入包时声明其角色。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

作者一个强制性的精确的草案,没有执行请求或做一个观察。

~~~typescript
authorDraftEvidence(source: Uint8Array, limits: OstfpLimits, input: DraftEvidenceInput): Promise<Readonly<{ historicalSource?: Readonly<{ id: string; artifact: ArtifactIdentity; }>; assertion?: "unknown"; profile: "OSTF-Draft-Evidence"; profileVersion: "0.1.0-draft.1"; kind: "generation-context" | "reproducibility-claim"; id: string; subject: Readonly<...>; }>>
~~~

**调用方式** `await authorDraftEvidence(source, limits, input)`

**返回值** `Promise<Readonly<{ historicalSource?: Readonly<{ id: string; artifact: ArtifactIdentity; }>; assertion?: "unknown"; profile: "OSTF-Draft-Evidence"; profileVersion: "0.1.0-draft.1"; kind: "generation-context" | "reproducibility-claim"; id: string; subject: Readonly<...>; }>>`

[声明](../../../../../../sdk/typescript/src/native-evidence.ts#L14) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../examples/sdk/draft-adoption.mjs#L31)

## checkImplementationOffer

[EN](../../../../en/sdk/reference/typescript/evidence.md#checkimplementationoffer) · [JA](../../../../ja/sdk/reference/typescript/evidence.md#checkimplementationoffer) · [ES](../../../../es/sdk/reference/typescript/evidence.md#checkimplementationoffer)

**使用场景**　为所需操作及条件选择合适的实现。

**可以获得什么**　对指定能力声明逐项匹配，或按声明顺序选取第一个满足全部要求的选项。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

比较一个明确命名的报价。

~~~typescript
checkImplementationOffer(source: Uint8Array, maxByteLength: number, offerId: string, request: ImplementationOfferRequest): Readonly<{ scope: "implementation-offer-conditions"; original: ByteSequence; offer: Readonly<{ effectiveLimits: Readonly<Record<string, number | readonly number[]>>; emptyLimitIntersections: readonly string[]; ... 4 more ...; requiredDependencies: readonly Readonly<...>[]; }>; status: "unavailable" | ... 2 more ... ...
~~~

**调用方式** `checkImplementationOffer(source, maxByteLength, offerId, request)`

**返回值** `Readonly<{ scope: "implementation-offer-conditions"; original: ByteSequence; offer: Readonly<{ effectiveLimits: Readonly<Record<string, number | readonly number[]>>; emptyLimitIntersections: readonly string[]; ... 4 more ...; requiredDependencies: readonly Readonly<...>[]; }>; status: "unavailable" | ... 2 more ... ...`

[声明](../../../../../../sdk/typescript/src/implementation-profile.ts#L1307) · [操作约定](../../API_REFERENCE.md#selecting-a-declared-offer) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1158)

## describeCapabilities

[EN](../../../../en/sdk/reference/typescript/evidence.md#describecapabilities) · [JA](../../../../ja/sdk/reference/typescript/evidence.md#describecapabilities) · [ES](../../../../es/sdk/reference/typescript/evidence.md#describecapabilities)

**使用场景**　应用启动时查询 SDK 支持哪些音乐编辑或交换操作。

**可以获得什么**　以 UTF-8 取得当前语言实现声明的操作及适用条件。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

返回新鲜的 UTF-8 截图,这条绑定的有限操作优惠。

~~~typescript
describeCapabilities(): Uint8Array
~~~

**调用方式** `describeCapabilities()`

**返回值** `Uint8Array`

[声明](../../../../../../sdk/typescript/src/implementation-profile.ts#L16) · [操作约定](../../API_REFERENCE.md#describe-this-implementation) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1152)

## DraftEvidenceInput

[EN](../../../../en/sdk/reference/typescript/evidence.md#draftevidenceinput) · [JA](../../../../ja/sdk/reference/typescript/evidence.md#draftevidenceinput) · [ES](../../../../es/sdk/reference/typescript/evidence.md#draftevidenceinput)

**使用场景**　把证据随项目交付，并注明它对应哪份资料。

**可以获得什么**　将证据绑定到指定资料，加入包时声明其角色。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

~~~typescript
DraftEvidenceInput
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `kind: "generation-context" \| "reproducibility-claim"` | — |
| `id: string` | — |
| `historyId?: string` | — |

**使用的** [authorDraftEvidence](evidence.md#authordraftevidence)

[声明](../../../../../../sdk/typescript/src/native-evidence.ts#L7)

## EqualityObserver

[EN](../../../../en/sdk/reference/typescript/evidence.md#equalityobserver) · [JA](../../../../ja/sdk/reference/typescript/evidence.md#equalityobserver) · [ES](../../../../es/sdk/reference/typescript/evidence.md#equalityobserver)

**使用场景**　用实际数据复核可复现性报告的匹配结论。

**可以获得什么**　使用已核实的引用评估指定匹配条件。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

~~~typescript
EqualityObserver
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `observationId: string` | — |
| `environmentId: string` | — |
| `observer: string` | — |
| `operatingSystem: string` | — |
| `architecture: string` | — |

**使用的** [recordPackagedEqualityObservation](evidence.md#recordpackagedequalityobservation)

[声明](../../../../../../sdk/typescript/src/implementation-profile.ts#L844)

## ImplementationOfferRequest

[EN](../../../../en/sdk/reference/typescript/evidence.md#implementationofferrequest) · [JA](../../../../ja/sdk/reference/typescript/evidence.md#implementationofferrequest) · [ES](../../../../es/sdk/reference/typescript/evidence.md#implementationofferrequest)

**使用场景**　为所需操作及条件选择合适的实现。

**可以获得什么**　对指定能力声明逐项匹配，或按声明顺序选取第一个满足全部要求的选项。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

~~~typescript
ImplementationOfferRequest
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `requirements: readonly ImplementationOfferRequirement[]` | — |
| `limits?: Limits` | — |

**使用的** [checkImplementationOffer](evidence.md#checkimplementationoffer) · [selectOffer](evidence.md#selectoffer)

[声明](../../../../../../sdk/typescript/src/implementation-profile.ts#L1299)

## ImplementationOfferRequirement

[EN](../../../../en/sdk/reference/typescript/evidence.md#implementationofferrequirement) · [JA](../../../../ja/sdk/reference/typescript/evidence.md#implementationofferrequirement) · [ES](../../../../es/sdk/reference/typescript/evidence.md#implementationofferrequirement)

**使用场景**　为所需操作及条件选择合适的实现。

**可以获得什么**　对指定能力声明逐项匹配，或按声明顺序选取第一个满足全部要求的选项。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

~~~typescript
ImplementationOfferRequirement
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `module: string` | — |
| `moduleVersion?: string` | — |
| `family: string` | — |
| `version: string` | — |
| `action: string` | — |
| `featureIds?: readonly string[]` | — |

[声明](../../../../../../sdk/typescript/src/implementation-profile.ts#L1274)

## inspectImplementationProfile

[EN](../../../../en/sdk/reference/typescript/evidence.md#inspectimplementationprofile) · [JA](../../../../ja/sdk/reference/typescript/evidence.md#inspectimplementationprofile) · [ES](../../../../es/sdk/reference/typescript/evidence.md#inspectimplementationprofile)

**使用场景**　查询其他应用声明支持的功能。

**可以获得什么**　读取实现配置文件及本地引用，了解可能可用的能力。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

检查声明参考,并保留准确的比特,而不解决证据文件。

~~~typescript
inspectImplementationProfile(source: Uint8Array, maxByteLength: number): Readonly<{ scope: "implementation-profile-declarations"; original: ByteSequence; profileId: string; implementationId: string; implementationVersion: string; claims: readonly Readonly<{ id: string; ... 11 more ...; limits: Readonly<...>; }>[]; offers: readonly Readonly<...>[]; dependencies: readonly Readonly<...>[]; }>
~~~

**调用方式** `inspectImplementationProfile(source, maxByteLength)`

**返回值** `Readonly<{ scope: "implementation-profile-declarations"; original: ByteSequence; profileId: string; implementationId: string; implementationVersion: string; claims: readonly Readonly<{ id: string; ... 11 more ...; limits: Readonly<...>; }>[]; offers: readonly Readonly<...>[]; dependencies: readonly Readonly<...>[]; }>`

[声明](../../../../../../sdk/typescript/src/implementation-profile.ts#L193) · [操作约定](../../API_REFERENCE.md#implementation-profile-10-declarations) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1153)

## inspectImplementationProfileEvidence

[EN](../../../../en/sdk/reference/typescript/evidence.md#inspectimplementationprofileevidence) · [JA](../../../../ja/sdk/reference/typescript/evidence.md#inspectimplementationprofileevidence) · [ES](../../../../es/sdk/reference/typescript/evidence.md#inspectimplementationprofileevidence)

**使用场景**　检查支持能力声明的证据结构和引用。

**可以获得什么**　图检查处理文档内部关系；检查实现配置文件的证据时，需提供相应外部资料。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

检查提供的证据,并解决仅支持的本地报告记录类型。

~~~typescript
inspectImplementationProfileEvidence(source: Uint8Array, maxProfileBytes: number, claimId: string, evidenceIndex: number, reportSource: Uint8Array, maxReportBytes: number): Promise<Readonly<{ status: "artifact-only"; original: ByteSequence; report: ByteSequence; reportIdentity: Readonly<ArtifactIdentity>; reference: Readonly<...>; }> | Readonly<...> | Readonly<...>>
~~~

**调用方式** `await inspectImplementationProfileEvidence(source, maxProfileBytes, claimId, evidenceIndex, reportSource, maxReportBytes)`

**返回值** `Promise<Readonly<{ status: "artifact-only"; original: ByteSequence; report: ByteSequence; reportIdentity: Readonly<ArtifactIdentity>; reference: Readonly<...>; }> | Readonly<...> | Readonly<...>>`

[声明](../../../../../../sdk/typescript/src/implementation-profile.ts#L268) · [操作约定](../../API_REFERENCE.md#implementation-profile-10-declarations) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1394)

## inspectPackagedObservationAvailability

[EN](../../../../en/sdk/reference/typescript/evidence.md#inspectpackagedobservationavailability) · [JA](../../../../ja/sdk/reference/typescript/evidence.md#inspectpackagedobservationavailability) · [ES](../../../../es/sdk/reference/typescript/evidence.md#inspectpackagedobservationavailability)

**使用场景**　确认可复现性观测使用的素材是否齐备。

**可以获得什么**　核对观测引用与资料，并查看包内可取得哪些素材。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

只检查所选观察的显明资源链接。

~~~typescript
inspectPackagedObservationAvailability(source: Uint8Array, maxProfileBytes: number, claimId: string, evidenceIndex: number, project: OstfpInspection, memberPath: string, maxReportBytes: number, evidence: ObservationEvidenceOptions = {}): Promise<Readonly<{ scope: "packaged-observation-availability"; memberPath: string; criterionKind: unknown; resources: readonly (Readonly<{ resourceId: string; status: "bound"; }> | Readonly<{ resourceId: string; status: "unbound"; }>)[]; ... 16 more ...; reference: Readonly<...>; }>>
~~~

**调用方式** `await inspectPackagedObservationAvailability(source, maxProfileBytes, claimId, evidenceIndex, project, memberPath, maxReportBytes, evidence)`

**返回值** `Promise<Readonly<{ scope: "packaged-observation-availability"; memberPath: string; criterionKind: unknown; resources: readonly (Readonly<{ resourceId: string; status: "bound"; }> | Readonly<{ resourceId: string; status: "unbound"; }>)[]; ... 16 more ...; reference: Readonly<...>; }>>`

[声明](../../../../../../sdk/typescript/src/implementation-profile.ts#L356) · [操作约定](../../API_REFERENCE.md#implementation-profile-10-declarations) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1447)

## ObservationEvidenceOptions

[EN](../../../../en/sdk/reference/typescript/evidence.md#observationevidenceoptions) · [JA](../../../../ja/sdk/reference/typescript/evidence.md#observationevidenceoptions) · [ES](../../../../es/sdk/reference/typescript/evidence.md#observationevidenceoptions)

**使用场景**　使用指定证据重新验证包内观测。

**可以获得什么**　根据包内引用和明确传入的外部资料取得重算结果。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

重定向原住民平等标准,超过已验证的直接资源链接。

~~~typescript
ObservationEvidenceOptions
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `includeDependencies?: boolean` | — |
| `includeProcessResources?: boolean` | — |
| `includeObservationEnvironmentResources?: boolean` | — |

**使用的** [inspectPackagedObservationAvailability](evidence.md#inspectpackagedobservationavailability) · [recomputeImplementationObservationEquality](evidence.md#recomputeimplementationobservationequality) · [recomputeImplementationObservationPcm](evidence.md#recomputeimplementationobservationpcm) · [verifyPcmAuditScope](evidence.md#verifypcmauditscope)

[声明](../../../../../../sdk/typescript/src/implementation-profile.ts#L743)

## PackagedObservationEvidenceOptions

[EN](../../../../en/sdk/reference/typescript/evidence.md#packagedobservationevidenceoptions) · [JA](../../../../ja/sdk/reference/typescript/evidence.md#packagedobservationevidenceoptions) · [ES](../../../../es/sdk/reference/typescript/evidence.md#packagedobservationevidenceoptions)

**使用场景**　使用指定证据重新验证包内观测。

**可以获得什么**　根据包内引用和明确传入的外部资料取得重算结果。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~typescript
PackagedObservationEvidenceOptions
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `externalResources?: ReadonlyMap<string, Uint8Array>` | — |

**使用的** [recomputePackagedObservation](evidence.md#recomputepackagedobservation) · [verifyPackagedPcmAudit](evidence.md#verifypackagedpcmaudit)

[声明](../../../../../../sdk/typescript/src/implementation-profile.ts#L749)

## PackageEvidenceRole

[EN](../../../../en/sdk/reference/typescript/evidence.md#packageevidencerole) · [JA](../../../../ja/sdk/reference/typescript/evidence.md#packageevidencerole) · [ES](../../../../es/sdk/reference/typescript/evidence.md#packageevidencerole)

**使用场景**　把证据随项目交付，并注明它对应哪份资料。

**可以获得什么**　将证据绑定到指定资料，加入包时声明其角色。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

~~~typescript
type PackageEvidenceRole = "generation" | "reproducibility"
~~~

**使用的** [appendCandidateHistorySnapshotAndReissueEvidence](archive.md#appendcandidatehistorysnapshotandreissueevidence) · [attachDraftPackageEvidence](archive.md#attachdraftpackageevidence) · [authorDraftGenerationCandidate](generation.md#authordraftgenerationcandidate) · [replaceCandidatePackageTitleAndReissueEvidence](archive.md#replacecandidatepackagetitleandreissueevidence) · [replaceCandidateScoreTitle](archive.md#replacecandidatescoretitle)

[声明](../../../../../../sdk/typescript/src/package-evidence.ts#L9)

## PcmComparisonUnavailableError

[EN](../../../../en/sdk/reference/typescript/evidence.md#pcmcomparisonunavailableerror) · [JA](../../../../ja/sdk/reference/typescript/evidence.md#pcmcomparisonunavailableerror) · [ES](../../../../es/sdk/reference/typescript/evidence.md#pcmcomparisonunavailableerror)

**使用场景**　说明两段录音无法比较的原因。

**可以获得什么**　可查看采样率、声道数或比较帧数的哪一项不一致，以及两个输入的各自取值。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

比较错误后证据和两位PCM运营商都被验证。

~~~typescript
PcmComparisonUnavailableError
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `constructor(message: string, readonly verifiedEvidence: Awaited<ReturnType<typeof verifyImplementationObservationBindings>>, readonly mismatch: Readonly<{ field: "sampleRateHz" \| "audioChannels" \| "comparedFrames"; subject: number; reference: number }>, readonly externallySuppliedResourceIds: readonly string[] = Object.freeze([]), readonly packageIdentity?: ArtifactIdentity): PcmComparisonUnavailableError` | — |
| `toAuditRecord({ includePackageIdentity = true } = {}): Readonly<{ observationId: string; claimId: string; reportedStatus: string; reportedBasis: string; evidenceScope: Readonly<{ includeDependencies: boolean; includeProcessResources: boolean; includeObservationEnvironmentResources: boolean; }>; ... 8 more ...; reportIdentity: Readonly<...>; }>` | 将无法进行音频比较的条件留在审计记录中。 描述本地检查,而不包含原始报告或资源字节。 |

[声明](../../../../../../sdk/typescript/src/implementation-profile.ts#L958) · [操作约定](../../API_REFERENCE.md#implementation-profile-10-declarations)

## pcmWaveS16leDecoder

[EN](../../../../en/sdk/reference/typescript/evidence.md#pcmwaves16ledecoder) · [JA](../../../../ja/sdk/reference/typescript/evidence.md#pcmwaves16ledecoder) · [ES](../../../../es/sdk/reference/typescript/evidence.md#pcmwaves16ledecoder)

**使用场景**　标记读取 WAVE 录音所用的解码器。

**可以获得什么**　将对应位深的标识符写入 decodedAudio.decoderDescription。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

~~~typescript
pcmWaveS16leDecoder: "ostf-sdk-riff-wave-s16le-v1"
~~~

[声明](../../../../../../sdk/typescript/src/implementation-profile.ts#L928) · [操作约定](../../API_REFERENCE.md#implementation-profile-10-declarations)

## pcmWaveS24leDecoder

[EN](../../../../en/sdk/reference/typescript/evidence.md#pcmwaves24ledecoder) · [JA](../../../../ja/sdk/reference/typescript/evidence.md#pcmwaves24ledecoder) · [ES](../../../../es/sdk/reference/typescript/evidence.md#pcmwaves24ledecoder)

**使用场景**　标记读取 WAVE 录音所用的解码器。

**可以获得什么**　将对应位深的标识符写入 decodedAudio.decoderDescription。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

标识格式 1 RIFF/WAVE 中以三字节存放的有符号 24 位线性 PCM。

~~~typescript
pcmWaveS24leDecoder: "ostf-sdk-riff-wave-s24le-v1"
~~~

[声明](../../../../../../sdk/typescript/src/implementation-profile.ts#L930) · [操作约定](../../API_REFERENCE.md#implementation-profile-10-declarations)

## recomputeImplementationObservationEquality

[EN](../../../../en/sdk/reference/typescript/evidence.md#recomputeimplementationobservationequality) · [JA](../../../../ja/sdk/reference/typescript/evidence.md#recomputeimplementationobservationequality) · [ES](../../../../es/sdk/reference/typescript/evidence.md#recomputeimplementationobservationequality)

**使用场景**　用实际数据复核可复现性报告的匹配结论。

**可以获得什么**　使用已核实的引用评估指定匹配条件。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

重定向原住民平等标准,超过已验证的资源链接。

~~~typescript
recomputeImplementationObservationEquality(source: Uint8Array, maxProfileBytes: number, claimId: string, evidenceIndex: number, reportSource: Uint8Array, maxReportBytes: number, suppliedResources: ReadonlyMap<string, Uint8Array>, maxResourceBytes: number, maxTotalResourceBytes: number, evidence: ObservationEvidenceOptions = {}): Promise<Readonly<{ scope: "implementation-observation-equality"; criterion: "bytes-equal" | "json-value-equal"; equal: boolean; computedStatus: "met" | "unmet"; matchesReportedStatus: boolean; ... 18 more ...; reference: Readonly<...>; }>>
~~~

**调用方式** `await recomputeImplementationObservationEquality(source, maxProfileBytes, claimId, evidenceIndex, reportSource, maxReportBytes, suppliedResources, maxResourceBytes, maxTotalResourceBytes, evidence)`

**返回值** `Promise<Readonly<{ scope: "implementation-observation-equality"; criterion: "bytes-equal" | "json-value-equal"; equal: boolean; computedStatus: "met" | "unmet"; matchesReportedStatus: boolean; ... 18 more ...; reference: Readonly<...>; }>>`

[声明](../../../../../../sdk/typescript/src/implementation-profile.ts#L817) · [操作约定](../../API_REFERENCE.md#implementation-profile-10-declarations) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1487)

## recomputeImplementationObservationPcm

[EN](../../../../en/sdk/reference/typescript/evidence.md#recomputeimplementationobservationpcm) · [JA](../../../../ja/sdk/reference/typescript/evidence.md#recomputeimplementationobservationpcm) · [ES](../../../../es/sdk/reference/typescript/evidence.md#recomputeimplementationobservationpcm)

**使用场景**　测量不同位深录音之间的差异。

**可以获得什么**　以同一振幅刻度比较 16 位和 24 位 WAVE 录音，计算最大误差或均方根误差。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

![以同一振幅刻度比较右声道样本](../../../../../images/workshop/zh/pcm-depth.svg)

换算至 24 位刻度后，只有第二帧的右声道从 −256 变为 −255。 右声道的第二个样本相差一个 24 位量化步长。

按照声明的帧位置比较已绑定的有符号 16 位或 24 位 WAVE 录音的解码振幅。

~~~typescript
recomputeImplementationObservationPcm(source: Uint8Array, maxProfileBytes: number, claimId: string, evidenceIndex: number, reportSource: Uint8Array, maxReportBytes: number, suppliedResources: ReadonlyMap<string, Uint8Array>, maxResourceBytes: number, maxTotalResourceBytes: number, maxComparedFrames: number, evidence: ObservationEvidenceOptions = {}): Promise<Readonly<{ scope: "implementation-observation-pcm"; criterion: "pcm-max-absolute-error" | "pcm-root-mean-square-error"; computedValue: number; unit: "normalized-linear-amplitude"; ... 23 more ...; reference: Readonly<...>; }>>
~~~

**调用方式** `await recomputeImplementationObservationPcm(source, maxProfileBytes, claimId, evidenceIndex, reportSource, maxReportBytes, suppliedResources, maxResourceBytes, maxTotalResourceBytes, maxComparedFrames, evidence)`

**返回值** `Promise<Readonly<{ scope: "implementation-observation-pcm"; criterion: "pcm-max-absolute-error" | "pcm-root-mean-square-error"; computedValue: number; unit: "normalized-linear-amplitude"; ... 23 more ...; reference: Readonly<...>; }>>`

[声明](../../../../../../sdk/typescript/src/implementation-profile.ts#L1159) · [操作约定](../../API_REFERENCE.md#implementation-profile-10-declarations) · [调用示例](../../../../../../examples/sdk/pcm-depth/compare.mjs#L9)

## recomputePackagedObservation

[EN](../../../../en/sdk/reference/typescript/evidence.md#recomputepackagedobservation) · [JA](../../../../ja/sdk/reference/typescript/evidence.md#recomputepackagedobservation) · [ES](../../../../es/sdk/reference/typescript/evidence.md#recomputepackagedobservation)

**使用场景**　使用指定证据重新验证包内观测。

**可以获得什么**　根据包内引用和明确传入的外部资料取得重算结果。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

重复使用包装粘贴和明确提供的外部证据进行本地比较。

~~~typescript
recomputePackagedObservation(source: Uint8Array, maxProfileBytes: number, claimId: string, evidenceIndex: number, project: OstfpInspection, memberPath: string, maxReportBytes: number, maxResourceBytes: number, maxTotalResourceBytes: number, maxComparedFrames?: number, evidence: PackagedObservationEvidenceOptions = {}): Promise<Readonly<{ externallySuppliedResourceIds: readonly string[]; scope: "implementation-observation-equality"; criterion: "bytes-equal" | "json-value-equal"; equal: boolean; computedStatus: "met" | "unmet"; ... 19 more ...; reference: Readonly<...>; } | { ...; }>>
~~~

**调用方式** `await recomputePackagedObservation(source, maxProfileBytes, claimId, evidenceIndex, project, memberPath, maxReportBytes, maxResourceBytes, maxTotalResourceBytes, maxComparedFrames, evidence)`

**返回值** `Promise<Readonly<{ externallySuppliedResourceIds: readonly string[]; scope: "implementation-observation-equality"; criterion: "bytes-equal" | "json-value-equal"; equal: boolean; computedStatus: "met" | "unmet"; ... 19 more ...; reference: Readonly<...>; } | { ...; }>>`

[声明](../../../../../../sdk/typescript/src/implementation-profile.ts#L754) · [操作约定](../../API_REFERENCE.md#implementation-profile-10-declarations) · [调用示例](../../../../../../examples/sdk/pcm-depth/compare-project.mjs#L10)

## recordPackagedEqualityObservation

[EN](../../../../en/sdk/reference/typescript/evidence.md#recordpackagedequalityobservation) · [JA](../../../../ja/sdk/reference/typescript/evidence.md#recordpackagedequalityobservation) · [ES](../../../../es/sdk/reference/typescript/evidence.md#recordpackagedequalityobservation)

**使用场景**　验证本地素材是否一致，并记录本次观测。

**可以获得什么**　在固定版本支持的条件下执行比较并记录结果。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

执行一个无条件的固定生殖性平等要求,反对其本地宣言的承诺。

~~~typescript
recordPackagedEqualityObservation(project: OstfpInspection, claimId: string, actor: EqualityObserver, maxTotalResourceBytes: number): Promise<{ archiveIdentity: Readonly<ArtifactIdentity>; reportSha256: string; path: string; environment: { id: string; software: { id: string; name: string; version: "0.12.0-dev.0"; }[]; platform: { ...; }; limitations: never[]; }; observation: { ...; }; }>
~~~

**调用方式** `await recordPackagedEqualityObservation(project, claimId, actor, maxTotalResourceBytes)`

**返回值** `Promise<{ archiveIdentity: Readonly<ArtifactIdentity>; reportSha256: string; path: string; environment: { id: string; software: { id: string; name: string; version: "0.12.0-dev.0"; }[]; platform: { ...; }; limitations: never[]; }; observation: { ...; }; }>`

[声明](../../../../../../sdk/typescript/src/implementation-profile.ts#L853) · [操作约定](../../API_REFERENCE.md#record-a-packaged-equality-observation) · [调用示例](../../../../../../examples/sdk/observe_equality.mjs#L6)

## selectOffer

[EN](../../../../en/sdk/reference/typescript/evidence.md#selectoffer) · [JA](../../../../ja/sdk/reference/typescript/evidence.md#selectoffer) · [ES](../../../../es/sdk/reference/typescript/evidence.md#selectoffer)

**使用场景**　为所需操作及条件选择合适的实现。

**可以获得什么**　对指定能力声明逐项匹配，或按声明顺序选取第一个满足全部要求的选项。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

在文件顺序中选择第一个完全匹配的声明。

~~~typescript
selectOffer(source: Uint8Array, maxByteLength: number, request: ImplementationOfferRequest): Readonly<{ scope: "implementation-offer-selection"; original: ByteSequence; selectedOfferId: string | null; assessments: readonly Readonly<{ offerId: string; status: "unavailable" | "unknown" | "unsupported" | "declared-match"; findings: readonly Readonly<...>[]; }>[]; }>
~~~

**调用方式** `selectOffer(source, maxByteLength, request)`

**返回值** `Readonly<{ scope: "implementation-offer-selection"; original: ByteSequence; selectedOfferId: string | null; assessments: readonly Readonly<{ offerId: string; status: "unavailable" | "unknown" | "unsupported" | "declared-match"; findings: readonly Readonly<...>[]; }>[]; }>`

[声明](../../../../../../sdk/typescript/src/implementation-profile.ts#L1332) · [操作约定](../../API_REFERENCE.md#selecting-a-declared-offer) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1190)

## validateReproducibilityGraph

[EN](../../../../en/sdk/reference/typescript/evidence.md#validatereproducibilitygraph) · [JA](../../../../ja/sdk/reference/typescript/evidence.md#validatereproducibilitygraph) · [ES](../../../../es/sdk/reference/typescript/evidence.md#validatereproducibilitygraph)

**使用场景**　检查支持能力声明的证据结构和引用。

**可以获得什么**　图检查处理文档内部关系；检查实现配置文件的证据时，需提供相应外部资料。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

验证文档地点声明,而不选择或执行观察。

~~~typescript
validateReproducibilityGraph(source: Uint8Array, maxBytes: number, maxFindings?: number): Readonly<{ original: ByteSequence; provenance: readonly Readonly<{ processId: string; environmentId: string; softwareId: string; streamIds: readonly string[]; dependencies: string[]; resourceIds: readonly string[]; }>[] | undefined; ... 5 more ...; truncated: false; }>
~~~

**调用方式** `validateReproducibilityGraph(source, maxBytes, maxFindings)`

**返回值** `Readonly<{ original: ByteSequence; provenance: readonly Readonly<{ processId: string; environmentId: string; softwareId: string; streamIds: readonly string[]; dependencies: string[]; resourceIds: readonly string[]; }>[] | undefined; ... 5 more ...; truncated: false; }>`

[声明](../../../../../../sdk/typescript/src/implementation-profile.ts#L509) · [操作约定](../../API_REFERENCE.md#implementation-profile-10-declarations) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1287)

## verifyDraftEvidence

[EN](../../../../en/sdk/reference/typescript/evidence.md#verifydraftevidence) · [JA](../../../../ja/sdk/reference/typescript/evidence.md#verifydraftevidence) · [ES](../../../../es/sdk/reference/typescript/evidence.md#verifydraftevidence)

**使用场景**　核实外部证据是否指向指定资料。

**可以获得什么**　通过比对资料标识确认该证据所指的对象。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

检查一个有限的外部 JSON 强制性对其声称的准确草案包。

~~~typescript
verifyDraftEvidence(source: Uint8Array, limits: OstfpLimits, evidence: Uint8Array, maxEvidenceBytes: number): Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ historicalSource?: Readonly<{ id: string; artifact: ArtifactIdentity; }>; assertion?: "unknown"; profile: "OSTF-Draft-Evidence"; profileVersion: "0.1.0-draft.1"; kind: "generation-context" | "reproducibility-claim"; id: string; subject: Readonly<...>; }>...
~~~

**调用方式** `await verifyDraftEvidence(source, limits, evidence, maxEvidenceBytes)`

**返回值** `Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ historicalSource?: Readonly<{ id: string; artifact: ArtifactIdentity; }>; assertion?: "unknown"; profile: "OSTF-Draft-Evidence"; profileVersion: "0.1.0-draft.1"; kind: "generation-context" | "reproducibility-claim"; id: string; subject: Readonly<...>; }>...`

[声明](../../../../../../sdk/typescript/src/native-evidence.ts#L44) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L602)

## verifyImplementationObservationBindings

[EN](../../../../en/sdk/reference/typescript/evidence.md#verifyimplementationobservationbindings) · [JA](../../../../ja/sdk/reference/typescript/evidence.md#verifyimplementationobservationbindings) · [ES](../../../../es/sdk/reference/typescript/evidence.md#verifyimplementationobservationbindings)

**使用场景**　确认可复现性观测使用的素材是否齐备。

**可以获得什么**　核对观测引用与资料，并查看包内可取得哪些素材。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

检查一个观察的直接对象链接报告为满足或不满足。

~~~typescript
verifyImplementationObservationBindings(source: Uint8Array, maxProfileBytes: number, claimId: string, evidenceIndex: number, reportSource: Uint8Array, maxReportBytes: number, suppliedResources: ReadonlyMap<string, Uint8Array>, maxResourceBytes: number, maxTotalResourceBytes: number, includeDependencies = false, includeProcessResources = false, includeObservationEnvironmentResources = false): Promise<Readonly<{ bindings: readonly Readonly<{ dependencies?: readonly string[]; resourceId: string; original: ByteSequence; identity: Readonly<ArtifactIdentity>; }>[]; ... 17 more ...; reference: Readonly<...>; }>>
~~~

**调用方式** `await verifyImplementationObservationBindings(source, maxProfileBytes, claimId, evidenceIndex, reportSource, maxReportBytes, suppliedResources, maxResourceBytes, maxTotalResourceBytes, includeDependencies, includeProcessResources, includeObservationEnvironmentResources)`

**返回值** `Promise<Readonly<{ bindings: readonly Readonly<{ dependencies?: readonly string[]; resourceId: string; original: ByteSequence; identity: Readonly<ArtifactIdentity>; }>[]; ... 17 more ...; reference: Readonly<...>; }>>`

[声明](../../../../../../sdk/typescript/src/implementation-profile.ts#L314) · [操作约定](../../API_REFERENCE.md#implementation-profile-10-declarations) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1420)

## verifyPackagedPcmAudit

[EN](../../../../en/sdk/reference/typescript/evidence.md#verifypackagedpcmaudit) · [JA](../../../../ja/sdk/reference/typescript/evidence.md#verifypackagedpcmaudit) · [ES](../../../../es/sdk/reference/typescript/evidence.md#verifypackagedpcmaudit)

**使用场景**　检查随项目交付的 PCM 审核记录。

**可以获得什么**　对照目标包核实审核记录及其来源。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

查看存档点、起源和选择的证据比特,而不会破坏比较。

~~~typescript
verifyPackagedPcmAudit(audit: unknown, source: Uint8Array, maxProfileBytes: number, claimId: string, evidenceIndex: number, project: OstfpInspection, memberPath: string, maxReportBytes: number, maxResourceBytes: number, maxTotalResourceBytes: number, evidence: PackagedObservationEvidenceOptions = {}): Promise<Readonly<{ scope: "pcm-audit-package-evidence"; origins: Readonly<{ resources: readonly Readonly<{ resourceId: string; status: "bound" | "unbound"; }>[]; packageIdentity?: Readonly<ArtifactIdentity>; ... 4 more ...; claimId: string; }>; ... 4 more ...; verifiedResources: readonly Readonly<...>[]; }>>
~~~

**调用方式** `await verifyPackagedPcmAudit(audit, source, maxProfileBytes, claimId, evidenceIndex, project, memberPath, maxReportBytes, maxResourceBytes, maxTotalResourceBytes, evidence)`

**返回值** `Promise<Readonly<{ scope: "pcm-audit-package-evidence"; origins: Readonly<{ resources: readonly Readonly<{ resourceId: string; status: "bound" | "unbound"; }>[]; packageIdentity?: Readonly<ArtifactIdentity>; ... 4 more ...; claimId: string; }>; ... 4 more ...; verifiedResources: readonly Readonly<...>[]; }>>`

[声明](../../../../../../sdk/typescript/src/implementation-profile.ts#L1094) · [操作约定](../../API_REFERENCE.md#implementation-profile-10-declarations) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1817)

## verifyPackagedPcmAuditOrigins

[EN](../../../../en/sdk/reference/typescript/evidence.md#verifypackagedpcmauditorigins) · [JA](../../../../ja/sdk/reference/typescript/evidence.md#verifypackagedpcmauditorigins) · [ES](../../../../es/sdk/reference/typescript/evidence.md#verifypackagedpcmauditorigins)

**使用场景**　检查随项目交付的 PCM 审核记录。

**可以获得什么**　对照目标包核实审核记录及其来源。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

取消存储的包 / 列出的资源的外部分类。

~~~typescript
verifyPackagedPcmAuditOrigins(audit: unknown, project: OstfpInspection, memberPath: string, maxReportBytes: number): Promise<Readonly<{ resources: readonly Readonly<{ resourceId: string; status: "bound" | "unbound"; }>[]; packageIdentity?: Readonly<ArtifactIdentity>; scope: "pcm-audit-package-origins"; memberPath: string; reportIdentity: Readonly<...>; observationId: string; claimId: string; }>>
~~~

**调用方式** `await verifyPackagedPcmAuditOrigins(audit, project, memberPath, maxReportBytes)`

**返回值** `Promise<Readonly<{ resources: readonly Readonly<{ resourceId: string; status: "bound" | "unbound"; }>[]; packageIdentity?: Readonly<ArtifactIdentity>; scope: "pcm-audit-package-origins"; memberPath: string; reportIdentity: Readonly<...>; observationId: string; claimId: string; }>>`

[声明](../../../../../../sdk/typescript/src/implementation-profile.ts#L1057) · [操作约定](../../API_REFERENCE.md#implementation-profile-10-declarations) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1811)

## verifyPcmAuditRecord

[EN](../../../../en/sdk/reference/typescript/evidence.md#verifypcmauditrecord) · [JA](../../../../ja/sdk/reference/typescript/evidence.md#verifypcmauditrecord) · [ES](../../../../es/sdk/reference/typescript/evidence.md#verifypcmauditrecord)

**使用场景**　核对音频比较审核的目标和条件。

**可以获得什么**　可按记录或目标范围核对；编辑采样需使用专门的音频操作。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

记录报告及其在第1版本地审计中明确列出的资源。

~~~typescript
verifyPcmAuditRecord(audit: unknown, reportSource: Uint8Array, maxReportBytes: number, suppliedResources: ReadonlyMap<string, Uint8Array>, maxResourceBytes: number, maxTotalResourceBytes: number): Promise<Readonly<{ scope: "pcm-audit-listed-identities"; reportIdentity: Readonly<ArtifactIdentity>; observationId: string; claimId: string; verifiedResources: readonly Readonly<{ ...; }>[]; }>>
~~~

**调用方式** `await verifyPcmAuditRecord(audit, reportSource, maxReportBytes, suppliedResources, maxResourceBytes, maxTotalResourceBytes)`

**返回值** `Promise<Readonly<{ scope: "pcm-audit-listed-identities"; reportIdentity: Readonly<ArtifactIdentity>; observationId: string; claimId: string; verifiedResources: readonly Readonly<{ ...; }>[]; }>>`

[声明](../../../../../../sdk/typescript/src/implementation-profile.ts#L1029) · [操作约定](../../API_REFERENCE.md#implementation-profile-10-declarations) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1743)

## verifyPcmAuditScope

[EN](../../../../en/sdk/reference/typescript/evidence.md#verifypcmauditscope) · [JA](../../../../ja/sdk/reference/typescript/evidence.md#verifypcmauditscope) · [ES](../../../../es/sdk/reference/typescript/evidence.md#verifypcmauditscope)

**使用场景**　核对音频比较审核的目标和条件。

**可以获得什么**　可按记录或目标范围核对；编辑采样需使用专门的音频操作。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

撤回呼叫者所选择的观察范围所要求的所有证据。

~~~typescript
verifyPcmAuditScope(audit: unknown, source: Uint8Array, maxProfileBytes: number, claimId: string, evidenceIndex: number, reportSource: Uint8Array, maxReportBytes: number, suppliedResources: ReadonlyMap<string, Uint8Array>, maxResourceBytes: number, maxTotalResourceBytes: number, evidence: ObservationEvidenceOptions = {}): Promise<Readonly<{ scope: "pcm-audit-selected-identities"; evidenceScope: Readonly<{ includeDependencies: boolean; includeProcessResources: boolean; includeObservationEnvironmentResources: boolean; }>; reportIdentity: Readonly<...>; observationId: string; claimId: string; verifiedResources: readonly Readonly<...>[];...
~~~

**调用方式** `await verifyPcmAuditScope(audit, source, maxProfileBytes, claimId, evidenceIndex, reportSource, maxReportBytes, suppliedResources, maxResourceBytes, maxTotalResourceBytes, evidence)`

**返回值** `Promise<Readonly<{ scope: "pcm-audit-selected-identities"; evidenceScope: Readonly<{ includeDependencies: boolean; includeProcessResources: boolean; includeObservationEnvironmentResources: boolean; }>; reportIdentity: Readonly<...>; observationId: string; claimId: string; verifiedResources: readonly Readonly<...>[];...`

[声明](../../../../../../sdk/typescript/src/implementation-profile.ts#L1122) · [操作约定](../../API_REFERENCE.md#implementation-profile-10-declarations) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1746)
