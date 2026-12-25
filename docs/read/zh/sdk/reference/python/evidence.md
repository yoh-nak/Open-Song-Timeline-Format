<a id="python--check-capabilities-and-reproducibility"></a>
# Python · 检查能力与可复现性

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/python/evidence.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/python/evidence.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/python/evidence.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](evidence.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../../sdk/reference/python/evidence.md)



检查能力与可复现性

[当前编程语言索引](README.md)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [author_draft_evidence](#author_draft_evidence) | 把证据随项目交付，并注明它对应哪份资料。 | 将证据绑定到指定资料，加入包时声明其角色。 |
| [check_implementation_offer](#check_implementation_offer) | 为所需操作及条件选择合适的实现。 | 对指定能力声明逐项匹配，或按声明顺序选取第一个满足全部要求的选项。 |
| [describe_capabilities](#describe_capabilities) | 应用启动时查询 SDK 支持哪些音乐编辑或交换操作。 | 以 UTF-8 取得当前语言实现声明的操作及适用条件。 |
| [DraftEvidenceVerification](#draftevidenceverification) | 核实外部证据是否指向指定资料。 | 通过比对资料标识确认该证据所指的对象。 |
| [inspect_implementation_profile](#inspect_implementation_profile) | 查询其他应用声明支持的功能。 | 读取实现配置文件及本地引用，了解可能可用的能力。 |
| [inspect_implementation_profile_evidence](#inspect_implementation_profile_evidence) | 检查支持能力声明的证据结构和引用。 | 图检查处理文档内部关系；检查实现配置文件的证据时，需提供相应外部资料。 |
| [inspect_packaged_observation_availability](#inspect_packaged_observation_availability) | 确认可复现性观测使用的素材是否齐备。 | 核对观测引用与资料，并查看包内可取得哪些素材。 |
| [PCM_WAVE_S16LE_DECODER](#pcm_wave_s16le_decoder) | 标记读取 WAVE 录音所用的解码器 | 将对应位深的标识符写入 decodedAudio.decoderDescription。 |
| [PCM_WAVE_S24LE_DECODER](#pcm_wave_s24le_decoder) | 标记读取 WAVE 录音所用的解码器 | 将对应位深的标识符写入 decodedAudio.decoderDescription。 |
| [PcmComparisonUnavailableError](#pcmcomparisonunavailableerror) | 说明两段录音无法比较的原因 | 可查看采样率、声道数或比较帧数的哪一项不一致，以及两个输入的各自取值。 |
| [recompute_implementation_observation_equality](#recompute_implementation_observation_equality) | 用实际数据复核可复现性报告的匹配结论。 | 使用已核实的引用评估指定匹配条件。 |
| [recompute_implementation_observation_pcm](#recompute_implementation_observation_pcm) | 测量不同位深录音之间的差异 | 以同一振幅刻度比较 16 位和 24 位 WAVE 录音，计算最大误差或均方根误差。 |
| [recompute_packaged_observation](#recompute_packaged_observation) | 使用指定证据重新验证包内观测。 | 根据包内引用和明确传入的外部资料取得重算结果。 |
| [record_packaged_equality_observation](#record_packaged_equality_observation) | 验证本地素材是否一致，并记录本次观测。 | 在固定版本支持的条件下执行比较并记录结果。 |
| [select_offer](#select_offer) | 为所需操作及条件选择合适的实现。 | 对指定能力声明逐项匹配，或按声明顺序选取第一个满足全部要求的选项。 |
| [validate_reproducibility_graph](#validate_reproducibility_graph) | 检查支持能力声明的证据结构和引用。 | 图检查处理文档内部关系；检查实现配置文件的证据时，需提供相应外部资料。 |
| [verify_draft_evidence](#verify_draft_evidence) | 核实外部证据是否指向指定资料。 | 通过比对资料标识确认该证据所指的对象。 |
| [verify_implementation_observation_bindings](#verify_implementation_observation_bindings) | 确认可复现性观测使用的素材是否齐备。 | 核对观测引用与资料，并查看包内可取得哪些素材。 |
| [verify_packaged_pcm_audit](#verify_packaged_pcm_audit) | 检查随项目交付的 PCM 审核记录。 | 对照目标包核实审核记录及其来源。 |
| [verify_packaged_pcm_audit_origins](#verify_packaged_pcm_audit_origins) | 检查随项目交付的 PCM 审核记录。 | 对照目标包核实审核记录及其来源。 |
| [verify_pcm_audit_record](#verify_pcm_audit_record) | 核对音频比较审核的目标和条件。 | 可按记录或目标范围核对；编辑采样需使用专门的音频操作。 |
| [verify_pcm_audit_scope](#verify_pcm_audit_scope) | 核对音频比较审核的目标和条件。 | 可按记录或目标范围核对；编辑采样需使用专门的音频操作。 |

## author_draft_evidence

[EN](../../../../en/sdk/reference/python/evidence.md#author_draft_evidence) · [JA](../../../../ja/sdk/reference/python/evidence.md#author_draft_evidence) · [ES](../../../../es/sdk/reference/python/evidence.md#author_draft_evidence)

**使用场景**　把证据随项目交付，并注明它对应哪份资料。

**可以获得什么**　将证据绑定到指定资料，加入包时声明其角色。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

作者一个强制性的精确的草案,没有执行或观察。

~~~python
author_draft_evidence(source: bytes | bytearray, limits: OstfpLimits, *, kind: Literal['generation-context', 'reproducibility-claim'], identifier: str, history_id: str | None=None) -> dict[str, object]
~~~

**调用方式** `author_draft_evidence(source, limits, kind=kind, identifier=identifier, history_id=history_id)`

**返回值** `dict[str, object]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_native_evidence.py#L14) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L1745)

## check_implementation_offer

[EN](../../../../en/sdk/reference/python/evidence.md#check_implementation_offer) · [JA](../../../../ja/sdk/reference/python/evidence.md#check_implementation_offer) · [ES](../../../../es/sdk/reference/python/evidence.md#check_implementation_offer)

**使用场景**　为所需操作及条件选择合适的实现。

**可以获得什么**　对指定能力声明逐项匹配，或按声明顺序选取第一个满足全部要求的选项。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

比较一个明确命名的报价。

~~~python
check_implementation_offer(source: bytes | bytearray, max_byte_length: int, offer_id: str, request: dict[str, object]) -> dict[str, object]
~~~

**调用方式** `check_implementation_offer(source, max_byte_length, offer_id, request)`

**返回值** `dict[str, object]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1403) · [操作约定](../../API_REFERENCE.md#selecting-a-declared-offer) · [调用示例](../../../../../../examples/sdk/check-adoption.py#L25)

## describe_capabilities

[EN](../../../../en/sdk/reference/python/evidence.md#describe_capabilities) · [JA](../../../../ja/sdk/reference/python/evidence.md#describe_capabilities) · [ES](../../../../es/sdk/reference/python/evidence.md#describe_capabilities)

**使用场景**　应用启动时查询 SDK 支持哪些音乐编辑或交换操作。

**可以获得什么**　以 UTF-8 取得当前语言实现声明的操作及适用条件。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

返回新鲜的 UTF-8 截图,这条绑定的有限操作优惠。

~~~python
describe_capabilities() -> bytes
~~~

**调用方式** `describe_capabilities()`

**返回值** `bytes`

[声明](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L21) · [操作约定](../../API_REFERENCE.md#describe-this-implementation) · [调用示例](../../../../../../examples/sdk/check-adoption.py#L42)

## DraftEvidenceVerification

[EN](../../../../en/sdk/reference/python/evidence.md#draftevidenceverification) · [JA](../../../../ja/sdk/reference/python/evidence.md#draftevidenceverification) · [ES](../../../../es/sdk/reference/python/evidence.md#draftevidenceverification)

**使用场景**　核实外部证据是否指向指定资料。

**可以获得什么**　通过比对资料标识确认该证据所指的对象。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

~~~python
DraftEvidenceVerification
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `binding: dict[str, object]` | — |
| `project: OstfpInspection` | — |

**使用的** [verify_draft_evidence](evidence.md#verify_draft_evidence)

[声明](../../../../../../sdk/python/src/ostf_sdk/_native_evidence.py#L45)

## inspect_implementation_profile

[EN](../../../../en/sdk/reference/python/evidence.md#inspect_implementation_profile) · [JA](../../../../ja/sdk/reference/python/evidence.md#inspect_implementation_profile) · [ES](../../../../es/sdk/reference/python/evidence.md#inspect_implementation_profile)

**使用场景**　查询其他应用声明支持的功能。

**可以获得什么**　读取实现配置文件及本地引用，了解可能可用的能力。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

检查本地声明参考,并保留准确的比特,而不解决证据文件。

~~~python
inspect_implementation_profile(source: bytes | bytearray, max_byte_length: int) -> dict[str, object]
~~~

**调用方式** `inspect_implementation_profile(source, max_byte_length)`

**返回值** `dict[str, object]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L274) · [操作约定](../../API_REFERENCE.md#implementation-profile-10-declarations) · [调用示例](../../../../../../examples/sdk/check-instrument-adoption.py#L450)

## inspect_implementation_profile_evidence

[EN](../../../../en/sdk/reference/python/evidence.md#inspect_implementation_profile_evidence) · [JA](../../../../ja/sdk/reference/python/evidence.md#inspect_implementation_profile_evidence) · [ES](../../../../es/sdk/reference/python/evidence.md#inspect_implementation_profile_evidence)

**使用场景**　检查支持能力声明的证据结构和引用。

**可以获得什么**　图检查处理文档内部关系；检查实现配置文件的证据时，需提供相应外部资料。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

检查提供的文档,并解决仅支持的本地报告记录类型。

~~~python
inspect_implementation_profile_evidence(source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int, report_source: bytes | bytearray, max_report_bytes: int) -> dict[str, object]
~~~

**调用方式** `inspect_implementation_profile_evidence(source, max_profile_bytes, claim_id, evidence_index, report_source, max_report_bytes)`

**返回值** `dict[str, object]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L362) · [操作约定](../../API_REFERENCE.md#implementation-profile-10-declarations) · [调用示例](../../../../../../examples/sdk/check-instrument-adoption.py#L478)

## inspect_packaged_observation_availability

[EN](../../../../en/sdk/reference/python/evidence.md#inspect_packaged_observation_availability) · [JA](../../../../ja/sdk/reference/python/evidence.md#inspect_packaged_observation_availability) · [ES](../../../../es/sdk/reference/python/evidence.md#inspect_packaged_observation_availability)

**使用场景**　确认可复现性观测使用的素材是否齐备。

**可以获得什么**　核对观测引用与资料，并查看包内可取得哪些素材。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

检查所选观察的显明资源链接。

~~~python
inspect_packaged_observation_availability(source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int, project: OstfpInspection, member_path: str, max_report_bytes: int, *, include_dependencies: bool=True, include_process_resources: bool=False, include_observation_environment_resources: bool=False) -> dict[str, object]
~~~

**调用方式** `inspect_packaged_observation_availability(source, max_profile_bytes, claim_id, evidence_index, project, member_path, max_report_bytes, include_dependencies=include_dependencies, include_process_resources=include_process_resources, include_observation_environment_resources=include_observation_environment_resources)`

**返回值** `dict[str, object]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L447) · [操作约定](../../API_REFERENCE.md#implementation-profile-10-declarations) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L2372)

## PCM_WAVE_S16LE_DECODER

[EN](../../../../en/sdk/reference/python/evidence.md#pcm_wave_s16le_decoder) · [JA](../../../../ja/sdk/reference/python/evidence.md#pcm_wave_s16le_decoder) · [ES](../../../../es/sdk/reference/python/evidence.md#pcm_wave_s16le_decoder)

**使用场景**　标记读取 WAVE 录音所用的解码器。

**可以获得什么**　将对应位深的标识符写入 decodedAudio.decoderDescription。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

~~~python
PCM_WAVE_S16LE_DECODER = 'ostf-sdk-riff-wave-s16le-v1'
~~~

[声明](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1058) · [操作约定](../../API_REFERENCE.md#implementation-profile-10-declarations)

## PCM_WAVE_S24LE_DECODER

[EN](../../../../en/sdk/reference/python/evidence.md#pcm_wave_s24le_decoder) · [JA](../../../../ja/sdk/reference/python/evidence.md#pcm_wave_s24le_decoder) · [ES](../../../../es/sdk/reference/python/evidence.md#pcm_wave_s24le_decoder)

**使用场景**　标记读取 WAVE 录音所用的解码器。

**可以获得什么**　将对应位深的标识符写入 decodedAudio.decoderDescription。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

识别受支持的 RIFF/WAVE 中打包的有符号 24 位线性 PCM。

~~~python
PCM_WAVE_S24LE_DECODER = 'ostf-sdk-riff-wave-s24le-v1'
~~~

[声明](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1059) · [操作约定](../../API_REFERENCE.md#implementation-profile-10-declarations)

## PcmComparisonUnavailableError

[EN](../../../../en/sdk/reference/python/evidence.md#pcmcomparisonunavailableerror) · [JA](../../../../ja/sdk/reference/python/evidence.md#pcmcomparisonunavailableerror) · [ES](../../../../es/sdk/reference/python/evidence.md#pcmcomparisonunavailableerror)

**使用场景**　说明两段录音无法比较的原因。

**可以获得什么**　可查看采样率、声道数或比较帧数的哪一项不一致，以及两个输入的各自取值。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

比较错误后证据和两位PCM运营商都被验证。

~~~python
PcmComparisonUnavailableError
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `__init__(self, message, verified_evidence, field, subject, reference)` | — |
| `to_audit_record(self, *, include_package_identity: bool=True) -> dict[str, object]` | 将无法进行音频比较的条件留在审计记录中。 描述本地检查,而不包含原始报告或资源字节。 |

[声明](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1075) · [操作约定](../../API_REFERENCE.md#implementation-profile-10-declarations)

## recompute_implementation_observation_equality

[EN](../../../../en/sdk/reference/python/evidence.md#recompute_implementation_observation_equality) · [JA](../../../../ja/sdk/reference/python/evidence.md#recompute_implementation_observation_equality) · [ES](../../../../es/sdk/reference/python/evidence.md#recompute_implementation_observation_equality)

**使用场景**　用实际数据复核可复现性报告的匹配结论。

**可以获得什么**　使用已核实的引用评估指定匹配条件。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

重定向原住民平等标准,超过已验证的资源链接。

~~~python
recompute_implementation_observation_equality(source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int, report_source: bytes | bytearray, max_report_bytes: int, supplied_resources: dict[str, bytes | bytearray], max_resource_bytes: int, max_total_resource_bytes: int, *, include_dependencies: bool=False, include_process_resources: bool=False, include_observation_environment_resources: bool=False) -> dict[str, object]
~~~

**调用方式** `recompute_implementation_observation_equality(source, max_profile_bytes, claim_id, evidence_index, report_source, max_report_bytes, supplied_resources, max_resource_bytes, max_total_resource_bytes, include_dependencies=include_dependencies, include_process_resources=include_process_resources, include_observation_environment_resources=include_observation_environment_resources)`

**返回值** `dict[str, object]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L944) · [操作约定](../../API_REFERENCE.md#implementation-profile-10-declarations) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L2419)

## recompute_implementation_observation_pcm

[EN](../../../../en/sdk/reference/python/evidence.md#recompute_implementation_observation_pcm) · [JA](../../../../ja/sdk/reference/python/evidence.md#recompute_implementation_observation_pcm) · [ES](../../../../es/sdk/reference/python/evidence.md#recompute_implementation_observation_pcm)

**使用场景**　测量不同位深录音之间的差异。

**可以获得什么**　以同一振幅刻度比较 16 位和 24 位 WAVE 录音，计算最大误差或均方根误差。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

![以同一振幅刻度比较右声道样本](../../../../../images/workshop/zh/pcm-depth.svg)

换算至 24 位刻度后，只有第二帧的右声道从 −256 变为 −255。 右声道的第二个样本相差一个 24 位量化步长。

比较已绑定的有符号 16 位或 24 位 WAVE 录音的归一化样本。

~~~python
recompute_implementation_observation_pcm(source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int, report_source: bytes | bytearray, max_report_bytes: int, supplied_resources: dict[str, bytes | bytearray], max_resource_bytes: int, max_total_resource_bytes: int, max_compared_frames: int, *, include_dependencies: bool=False, include_process_resources: bool=False, include_observation_environment_resources: bool=False) -> dict[str, object]
~~~

**调用方式** `recompute_implementation_observation_pcm(source, max_profile_bytes, claim_id, evidence_index, report_source, max_report_bytes, supplied_resources, max_resource_bytes, max_total_resource_bytes, max_compared_frames, include_dependencies=include_dependencies, include_process_resources=include_process_resources, include_observation_environment_resources=include_observation_environment_resources)`

**返回值** `dict[str, object]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1282) · [操作约定](../../API_REFERENCE.md#implementation-profile-10-declarations) · [调用示例](../../../../../../examples/sdk/pcm-depth/compare.py#L10)

## recompute_packaged_observation

[EN](../../../../en/sdk/reference/python/evidence.md#recompute_packaged_observation) · [JA](../../../../ja/sdk/reference/python/evidence.md#recompute_packaged_observation) · [ES](../../../../es/sdk/reference/python/evidence.md#recompute_packaged_observation)

**使用场景**　使用指定证据重新验证包内观测。

**可以获得什么**　根据包内引用和明确传入的外部资料取得重算结果。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

重复使用包装连接和明确提供的外部证据。

~~~python
recompute_packaged_observation(source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int, project: OstfpInspection, member_path: str, max_report_bytes: int, max_resource_bytes: int, max_total_resource_bytes: int, max_compared_frames: int | None=None, *, include_dependencies: bool=True, include_process_resources: bool=False, include_observation_environment_resources: bool=False, external_resources: dict[str, bytes | bytearray] | None=None) -> dict[str, object]
~~~

**调用方式** `recompute_packaged_observation(source, max_profile_bytes, claim_id, evidence_index, project, member_path, max_report_bytes, max_resource_bytes, max_total_resource_bytes, max_compared_frames, include_dependencies=include_dependencies, include_process_resources=include_process_resources, include_observation_environment_resources=include_observation_environment_resources, external_resources=external_resources)`

**返回值** `dict[str, object]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L473) · [操作约定](../../API_REFERENCE.md#implementation-profile-10-declarations) · [调用示例](../../../../../../examples/sdk/pcm-depth/compare-project.py#L10)

## record_packaged_equality_observation

[EN](../../../../en/sdk/reference/python/evidence.md#record_packaged_equality_observation) · [JA](../../../../ja/sdk/reference/python/evidence.md#record_packaged_equality_observation) · [ES](../../../../es/sdk/reference/python/evidence.md#record_packaged_equality_observation)

**使用场景**　验证本地素材是否一致，并记录本次观测。

**可以获得什么**　在固定版本支持的条件下执行比较并记录结果。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

执行一个无条件的固定生殖性平等要求,反对其本地宣言的承诺。

~~~python
record_packaged_equality_observation(project: OstfpInspection, claim_id: str, actor: dict, max_total_resource_bytes: int) -> dict
~~~

**调用方式** `record_packaged_equality_observation(project, claim_id, actor, max_total_resource_bytes)`

**返回值** `dict`

[声明](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L985) · [操作约定](../../API_REFERENCE.md#record-a-packaged-equality-observation) · [调用示例](../../../../../../examples/sdk/observe_equality.py#L18)

## select_offer

[EN](../../../../en/sdk/reference/python/evidence.md#select_offer) · [JA](../../../../ja/sdk/reference/python/evidence.md#select_offer) · [ES](../../../../es/sdk/reference/python/evidence.md#select_offer)

**使用场景**　为所需操作及条件选择合适的实现。

**可以获得什么**　对指定能力声明逐项匹配，或按声明顺序选取第一个满足全部要求的选项。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

在文件顺序中选择第一个完全匹配的声明。

~~~python
select_offer(source: bytes | bytearray, max_byte_length: int, request: dict[str, object]) -> dict[str, object]
~~~

**调用方式** `select_offer(source, max_byte_length, request)`

**返回值** `dict[str, object]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1415) · [操作约定](../../API_REFERENCE.md#selecting-a-declared-offer) · [调用示例](../../../../../../examples/sdk/check-adoption.py#L24)

## validate_reproducibility_graph

[EN](../../../../en/sdk/reference/python/evidence.md#validate_reproducibility_graph) · [JA](../../../../ja/sdk/reference/python/evidence.md#validate_reproducibility_graph) · [ES](../../../../es/sdk/reference/python/evidence.md#validate_reproducibility_graph)

**使用场景**　检查支持能力声明的证据结构和引用。

**可以获得什么**　图检查处理文档内部关系；检查实现配置文件的证据时，需提供相应外部资料。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

验证文档地点声明,而不选择或执行观察。

~~~python
validate_reproducibility_graph(source: bytes | bytearray, max_bytes: int, max_findings: int | None=None) -> dict[str, object]
~~~

**调用方式** `validate_reproducibility_graph(source, max_bytes, max_findings)`

**返回值** `dict[str, object]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L678) · [操作约定](../../API_REFERENCE.md#implementation-profile-10-declarations) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L2218)

## verify_draft_evidence

[EN](../../../../en/sdk/reference/python/evidence.md#verify_draft_evidence) · [JA](../../../../ja/sdk/reference/python/evidence.md#verify_draft_evidence) · [ES](../../../../es/sdk/reference/python/evidence.md#verify_draft_evidence)

**使用场景**　核实外部证据是否指向指定资料。

**可以获得什么**　通过比对资料标识确认该证据所指的对象。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

检查有限的外部 JSON 对其声称的准确草案包。

~~~python
verify_draft_evidence(source: bytes | bytearray, limits: OstfpLimits, evidence: bytes | bytearray, max_evidence_bytes: int) -> DraftEvidenceVerification
~~~

**调用方式** `verify_draft_evidence(source, limits, evidence, max_evidence_bytes)`

**返回值** `DraftEvidenceVerification`

[声明](../../../../../../sdk/python/src/ostf_sdk/_native_evidence.py#L51) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L1526)

## verify_implementation_observation_bindings

[EN](../../../../en/sdk/reference/python/evidence.md#verify_implementation_observation_bindings) · [JA](../../../../ja/sdk/reference/python/evidence.md#verify_implementation_observation_bindings) · [ES](../../../../es/sdk/reference/python/evidence.md#verify_implementation_observation_bindings)

**使用场景**　确认可复现性观测使用的素材是否齐备。

**可以获得什么**　核对观测引用与资料，并查看包内可取得哪些素材。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

检查一个观察报告为满足或不满足的对象。

~~~python
verify_implementation_observation_bindings(source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int, report_source: bytes | bytearray, max_report_bytes: int, supplied_resources: dict[str, bytes | bytearray], max_resource_bytes: int, max_total_resource_bytes: int, *, include_dependencies: bool=False, include_process_resources: bool=False, include_observation_environment_resources: bool=False) -> dict[str, object]
~~~

**调用方式** `verify_implementation_observation_bindings(source, max_profile_bytes, claim_id, evidence_index, report_source, max_report_bytes, supplied_resources, max_resource_bytes, max_total_resource_bytes, include_dependencies=include_dependencies, include_process_resources=include_process_resources, include_observation_environment_resources=include_observation_environment_resources)`

**返回值** `dict[str, object]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L410) · [操作约定](../../API_REFERENCE.md#implementation-profile-10-declarations) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L2343)

## verify_packaged_pcm_audit

[EN](../../../../en/sdk/reference/python/evidence.md#verify_packaged_pcm_audit) · [JA](../../../../ja/sdk/reference/python/evidence.md#verify_packaged_pcm_audit) · [ES](../../../../es/sdk/reference/python/evidence.md#verify_packaged_pcm_audit)

**使用场景**　检查随项目交付的 PCM 审核记录。

**可以获得什么**　对照目标包核实审核记录及其来源。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

查看存档点、起源和选择的证据比特,而不会破坏比较。

~~~python
verify_packaged_pcm_audit(audit: object, source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int, project: OstfpInspection, member_path: str, max_report_bytes: int, max_resource_bytes: int, max_total_resource_bytes: int, *, external_resources: dict[str, bytes | bytearray] | None=None, include_dependencies: bool | None=None, include_process_resources: bool | None=None, include_observation_environment_resources: bool | None=None) -> dict[str, object]
~~~

**调用方式** `verify_packaged_pcm_audit(audit, source, max_profile_bytes, claim_id, evidence_index, project, member_path, max_report_bytes, max_resource_bytes, max_total_resource_bytes, external_resources=external_resources, include_dependencies=include_dependencies, include_process_resources=include_process_resources, include_observation_environment_resources=include_observation_environment_resources)`

**返回值** `dict[str, object]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1211) · [操作约定](../../API_REFERENCE.md#implementation-profile-10-declarations) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L2744)

## verify_packaged_pcm_audit_origins

[EN](../../../../en/sdk/reference/python/evidence.md#verify_packaged_pcm_audit_origins) · [JA](../../../../ja/sdk/reference/python/evidence.md#verify_packaged_pcm_audit_origins) · [ES](../../../../es/sdk/reference/python/evidence.md#verify_packaged_pcm_audit_origins)

**使用场景**　检查随项目交付的 PCM 审核记录。

**可以获得什么**　对照目标包核实审核记录及其来源。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

取消存储的包 / 列出的资源的外部分类。

~~~python
verify_packaged_pcm_audit_origins(audit: object, project: OstfpInspection, member_path: str, max_report_bytes: int) -> dict[str, object]
~~~

**调用方式** `verify_packaged_pcm_audit_origins(audit, project, member_path, max_report_bytes)`

**返回值** `dict[str, object]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1178) · [操作约定](../../API_REFERENCE.md#implementation-profile-10-declarations) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L2738)

## verify_pcm_audit_record

[EN](../../../../en/sdk/reference/python/evidence.md#verify_pcm_audit_record) · [JA](../../../../ja/sdk/reference/python/evidence.md#verify_pcm_audit_record) · [ES](../../../../es/sdk/reference/python/evidence.md#verify_pcm_audit_record)

**使用场景**　核对音频比较审核的目标和条件。

**可以获得什么**　可按记录或目标范围核对；编辑采样需使用专门的音频操作。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

记录报告及其在第1版本地审计中明确列出的资源。

~~~python
verify_pcm_audit_record(audit: object, report_source: bytes | bytearray, max_report_bytes: int, supplied_resources: dict[str, bytes | bytearray], max_resource_bytes: int, max_total_resource_bytes: int) -> dict[str, object]
~~~

**调用方式** `verify_pcm_audit_record(audit, report_source, max_report_bytes, supplied_resources, max_resource_bytes, max_total_resource_bytes)`

**返回值** `dict[str, object]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1152) · [操作约定](../../API_REFERENCE.md#implementation-profile-10-declarations) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L2664)

## verify_pcm_audit_scope

[EN](../../../../en/sdk/reference/python/evidence.md#verify_pcm_audit_scope) · [JA](../../../../ja/sdk/reference/python/evidence.md#verify_pcm_audit_scope) · [ES](../../../../es/sdk/reference/python/evidence.md#verify_pcm_audit_scope)

**使用场景**　核对音频比较审核的目标和条件。

**可以获得什么**　可按记录或目标范围核对；编辑采样需使用专门的音频操作。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

撤回呼叫者所选择的观察范围所要求的所有证据。

~~~python
verify_pcm_audit_scope(audit: object, source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int, report_source: bytes | bytearray, max_report_bytes: int, supplied_resources: dict[str, bytes | bytearray], max_resource_bytes: int, max_total_resource_bytes: int, *, include_dependencies: bool | None=None, include_process_resources: bool | None=None, include_observation_environment_resources: bool | None=None) -> dict[str, object]
~~~

**调用方式** `verify_pcm_audit_scope(audit, source, max_profile_bytes, claim_id, evidence_index, report_source, max_report_bytes, supplied_resources, max_resource_bytes, max_total_resource_bytes, include_dependencies=include_dependencies, include_process_resources=include_process_resources, include_observation_environment_resources=include_observation_environment_resources)`

**返回值** `dict[str, object]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1234) · [操作约定](../../API_REFERENCE.md#implementation-profile-10-declarations) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L2669)
