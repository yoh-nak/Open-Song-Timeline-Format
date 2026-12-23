# Python · Check capabilities and reproducibility

[![English](../../../docs/images/nav/lang-en.svg)](../../../docs/read/en/sdk/reference/python/evidence.md) [![日本語](../../../docs/images/nav/lang-ja.svg)](../../../docs/read/ja/sdk/reference/python/evidence.md) [![Español](../../../docs/images/nav/lang-es.svg)](../../../docs/read/es/sdk/reference/python/evidence.md) [![简体中文](../../../docs/images/nav/lang-zh.svg)](../../../docs/read/zh/sdk/reference/python/evidence.md)

対応能力・根拠・再現性を確かめる。

[言語別索引 / Index](README.md)

| API | 使う場面 / When to use | 得られるもの / Outcome |
|---|---|---|
| [author_draft_evidence](#author_draft_evidence) | どの資料についての根拠かを記録し、プロジェクトと一緒に渡したい | 指定した資料への束縛を作成できる。添付する場合は対象の役割を指定し、パッケージへ加える。 |
| [check_implementation_offer](#check_implementation_offer) | 必要な操作と条件に合う実装を選びたい | 名前を指定した照合では要件ごとの一致、選択操作では宣言順で最初に全条件に一致する提示を得られる。 |
| [describe_capabilities](#describe_capabilities) | SDKがどの音楽編集・交換操作に対応しているかアプリの起動時に調べたい | この言語実装が宣言する対応操作と条件をUTF-8で取得できる。 |
| [DraftEvidenceVerification](#draftevidenceverification) | 外部から渡された根拠が指定の資料と対応するか確かめたい | 資料の識別情報を照合して、その根拠が指す対象を確認できる。 |
| [inspect_implementation_profile](#inspect_implementation_profile) | 他のアプリがどの機能に対応すると宣言しているか知りたい | プロファイルとローカル参照を読んで、候補になる機能を調べられる。 |
| [inspect_implementation_profile_evidence](#inspect_implementation_profile_evidence) | 対応宣言を支える根拠の構造や参照を確認したい | グラフ検査は文書内の関係を扱う。プロファイルの根拠検査には照合対象の外部資料を渡す。 |
| [inspect_packaged_observation_availability](#inspect_packaged_observation_availability) | 再現性の観測に使われた素材がそろっているか確認したい | 観測の参照と資料の対応や、パッケージから取得できる素材を確認できる。 |
| [PCM_WAVE_S16LE_DECODER](#pcm_wave_s16le_decoder) | WAVE録音をどのデコーダーで読んだか記録したい | 対象のビット深度に合う識別子をdecodedAudio.decoderDescriptionに記録できる。 |
| [PCM_WAVE_S24LE_DECODER](#pcm_wave_s24le_decoder) | WAVE録音をどのデコーダーで読んだか記録したい | 対象のビット深度に合う識別子をdecodedAudio.decoderDescriptionに記録できる。 |
| [PcmComparisonUnavailableError](#pcmcomparisonunavailableerror) | 2つの録音を比較できない理由を表示したい | サンプルレート、チャンネル数、比較フレーム数のどれが異なるかと、両入力の値を取得できる。 |
| [recompute_implementation_observation_equality](#recompute_implementation_observation_equality) | 再現性レポートの一致判定を実データで追試したい | 検証した参照先を使い、対象の一致条件を評価できる。 |
| [recompute_implementation_observation_pcm](#recompute_implementation_observation_pcm) | 異なるビット深度の録音にどれだけ差があるか調べたい | 16・24ビットのWAVEを同じ振幅単位で比較し、最大誤差またはRMSを確認できる。 |
| [recompute_packaged_observation](#recompute_packaged_observation) | パッケージ内の観測結果を、指定した根拠資料を使って追試したい | パッケージの参照と明示的に渡した外部資料に基づく再計算結果を得られる。 |
| [record_packaged_equality_observation](#record_packaged_equality_observation) | ローカル素材の一致を検証し、今回の観測として記録したい | 固定版の対応条件について比較を実行し、その結果を記録できる。 |
| [select_offer](#select_offer) | 必要な操作と条件に合う実装を選びたい | 名前を指定した照合では要件ごとの一致、選択操作では宣言順で最初に全条件に一致する提示を得られる。 |
| [validate_reproducibility_graph](#validate_reproducibility_graph) | 対応宣言を支える根拠の構造や参照を確認したい | グラフ検査は文書内の関係を扱う。プロファイルの根拠検査には照合対象の外部資料を渡す。 |
| [verify_draft_evidence](#verify_draft_evidence) | 外部から渡された根拠が指定の資料と対応するか確かめたい | 資料の識別情報を照合して、その根拠が指す対象を確認できる。 |
| [verify_implementation_observation_bindings](#verify_implementation_observation_bindings) | 再現性の観測に使われた素材がそろっているか確認したい | 観測の参照と資料の対応や、パッケージから取得できる素材を確認できる。 |
| [verify_packaged_pcm_audit](#verify_packaged_pcm_audit) | プロジェクトと一緒に渡されたPCM監査を点検したい | 対象パッケージで監査の記録や由来を検証できる。 |
| [verify_packaged_pcm_audit_origins](#verify_packaged_pcm_audit_origins) | プロジェクトと一緒に渡されたPCM監査を点検したい | 対象パッケージで監査の記録や由来を検証できる。 |
| [verify_pcm_audit_record](#verify_pcm_audit_record) | 音声比較の監査記録が今回の対象や比較条件に対応するか確かめたい | 記録単位または対象範囲単位で照合できる。波形の編集には音声処理の項目を使う。 |
| [verify_pcm_audit_scope](#verify_pcm_audit_scope) | 音声比較の監査記録が今回の対象や比較条件に対応するか確かめたい | 記録単位または対象範囲単位で照合できる。波形の編集には音声処理の項目を使う。 |

## author_draft_evidence

**使う場面 / When to use**　どの資料についての根拠かを記録し、プロジェクトと一緒に渡したい。

**得られるもの / Outcome**　指定した資料への束縛を作成できる。添付する場合は対象の役割を指定し、パッケージへ加える。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Author a binding to an exact draft artifact with no execution or observation.

~~~python
author_draft_evidence(source: bytes | bytearray, limits: OstfpLimits, *, kind: Literal['generation-context', 'reproducibility-claim'], identifier: str, history_id: str | None=None) -> dict[str, object]
~~~

**呼び出し方 / Call** `author_draft_evidence(source, limits, kind=kind, identifier=identifier, history_id=history_id)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_evidence.py#L14) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L1708)

## check_implementation_offer

**使う場面 / When to use**　必要な操作と条件に合う実装を選びたい。

**得られるもの / Outcome**　名前を指定した照合では要件ごとの一致、選択操作では宣言順で最初に全条件に一致する提示を得られる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Compare declared conditions for one explicitly named offer.

~~~python
check_implementation_offer(source: bytes | bytearray, max_byte_length: int, offer_id: str, request: dict[str, object]) -> dict[str, object]
~~~

**呼び出し方 / Call** `check_implementation_offer(source, max_byte_length, offer_id, request)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1403) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#selecting-a-declared-offer) · [実際の呼び出し / Example](../../../examples/sdk/check-adoption.py#L25)

## describe_capabilities

**使う場面 / When to use**　SDKがどの音楽編集・交換操作に対応しているかアプリの起動時に調べたい。

**得られるもの / Outcome**　この言語実装が宣言する対応操作と条件をUTF-8で取得できる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Return a fresh UTF-8 snapshot of this binding's bounded operation offers.

~~~python
describe_capabilities() -> bytes
~~~

**呼び出し方 / Call** `describe_capabilities()`

**戻り値 / Returns** `bytes`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L21) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#describe-this-implementation) · [実際の呼び出し / Example](../../../examples/sdk/check-adoption.py#L42)

## DraftEvidenceVerification

**使う場面 / When to use**　外部から渡された根拠が指定の資料と対応するか確かめたい。

**得られるもの / Outcome**　資料の識別情報を照合して、その根拠が指す対象を確認できる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

~~~python
DraftEvidenceVerification
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original: ByteSequence` | — |
| `binding: dict[str, object]` | — |
| `project: OstfpInspection` | — |

**この型を使う操作 / Used by** [verify_draft_evidence](evidence.md#verify_draft_evidence)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_evidence.py#L45)

## inspect_implementation_profile

**使う場面 / When to use**　他のアプリがどの機能に対応すると宣言しているか知りたい。

**得られるもの / Outcome**　プロファイルとローカル参照を読んで、候補になる機能を調べられる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Inspect local declaration references and retain exact bytes without resolving evidence artifacts.

~~~python
inspect_implementation_profile(source: bytes | bytearray, max_byte_length: int) -> dict[str, object]
~~~

**呼び出し方 / Call** `inspect_implementation_profile(source, max_byte_length)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L274) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../examples/sdk/check-instrument-adoption.py#L450)

## inspect_implementation_profile_evidence

**使う場面 / When to use**　対応宣言を支える根拠の構造や参照を確認したい。

**得られるもの / Outcome**　グラフ検査は文書内の関係を扱う。プロファイルの根拠検査には照合対象の外部資料を渡す。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Verify a supplied artifact and resolve only supported native report record types.

~~~python
inspect_implementation_profile_evidence(source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int, report_source: bytes | bytearray, max_report_bytes: int) -> dict[str, object]
~~~

**呼び出し方 / Call** `inspect_implementation_profile_evidence(source, max_profile_bytes, claim_id, evidence_index, report_source, max_report_bytes)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L362) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../examples/sdk/check-instrument-adoption.py#L478)

## inspect_packaged_observation_availability

**使う場面 / When to use**　再現性の観測に使われた素材がそろっているか確認したい。

**得られるもの / Outcome**　観測の参照と資料の対応や、パッケージから取得できる素材を確認できる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Inspect the selected observation's Manifest resource bindings.

~~~python
inspect_packaged_observation_availability(source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int, project: OstfpInspection, member_path: str, max_report_bytes: int, *, include_dependencies: bool=True, include_process_resources: bool=False, include_observation_environment_resources: bool=False) -> dict[str, object]
~~~

**呼び出し方 / Call** `inspect_packaged_observation_availability(source, max_profile_bytes, claim_id, evidence_index, project, member_path, max_report_bytes, include_dependencies=include_dependencies, include_process_resources=include_process_resources, include_observation_environment_resources=include_observation_environment_resources)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L447) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L2335)

## PCM_WAVE_S16LE_DECODER

**使う場面 / When to use**　WAVE録音をどのデコーダーで読んだか記録したい。

**得られるもの / Outcome**　対象のビット深度に合う識別子をdecodedAudio.decoderDescriptionに記録できる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

~~~python
PCM_WAVE_S16LE_DECODER = 'ostf-sdk-riff-wave-s16le-v1'
~~~

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1058) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations)

## PCM_WAVE_S24LE_DECODER

**使う場面 / When to use**　WAVE録音をどのデコーダーで読んだか記録したい。

**得られるもの / Outcome**　対象のビット深度に合う識別子をdecodedAudio.decoderDescriptionに記録できる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Identifies packed signed 24-bit linear PCM in a supported RIFF/WAVE stream.

~~~python
PCM_WAVE_S24LE_DECODER = 'ostf-sdk-riff-wave-s24le-v1'
~~~

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1059) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations)

## PcmComparisonUnavailableError

**使う場面 / When to use**　2つの録音を比較できない理由を表示したい。

**得られるもの / Outcome**　サンプルレート、チャンネル数、比較フレーム数のどれが異なるかと、両入力の値を取得できる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

A comparison mismatch after the evidence and both PCM operands were verified.

~~~python
PcmComparisonUnavailableError
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `__init__(self, message, verified_evidence, field, subject, reference)` | — |
| `to_audit_record(self, *, include_package_identity: bool=True) -> dict[str, object]` | 音声比較を実行できなかった条件を監査記録に残す。 Describe this local check without embedding original report or resource bytes. |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1075) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations)

## recompute_implementation_observation_equality

**使う場面 / When to use**　再現性レポートの一致判定を実データで追試したい。

**得られるもの / Outcome**　検証した参照先を使い、対象の一致条件を評価できる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Recompute a native equality criterion over verified resource bindings.

~~~python
recompute_implementation_observation_equality(source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int, report_source: bytes | bytearray, max_report_bytes: int, supplied_resources: dict[str, bytes | bytearray], max_resource_bytes: int, max_total_resource_bytes: int, *, include_dependencies: bool=False, include_process_resources: bool=False, include_observation_environment_resources: bool=False) -> dict[str, object]
~~~

**呼び出し方 / Call** `recompute_implementation_observation_equality(source, max_profile_bytes, claim_id, evidence_index, report_source, max_report_bytes, supplied_resources, max_resource_bytes, max_total_resource_bytes, include_dependencies=include_dependencies, include_process_resources=include_process_resources, include_observation_environment_resources=include_observation_environment_resources)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L944) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L2382)

## recompute_implementation_observation_pcm

**使う場面 / When to use**　異なるビット深度の録音にどれだけ差があるか調べたい。

**得られるもの / Outcome**　16・24ビットのWAVEを同じ振幅単位で比較し、最大誤差またはRMSを確認できる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

![同じ振幅単位でステレオ録音の右チャンネルを比較](../../../docs/images/workshop/pcm-depth.svg)

24ビットの目盛りにそろえると、2フレーム目の右だけが−256から−255に変わります。 The second right-channel sample differs by one 24-bit step.

Compare normalized samples from bound signed 16- or 24-bit WAVE recordings.

~~~python
recompute_implementation_observation_pcm(source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int, report_source: bytes | bytearray, max_report_bytes: int, supplied_resources: dict[str, bytes | bytearray], max_resource_bytes: int, max_total_resource_bytes: int, max_compared_frames: int, *, include_dependencies: bool=False, include_process_resources: bool=False, include_observation_environment_resources: bool=False) -> dict[str, object]
~~~

**呼び出し方 / Call** `recompute_implementation_observation_pcm(source, max_profile_bytes, claim_id, evidence_index, report_source, max_report_bytes, supplied_resources, max_resource_bytes, max_total_resource_bytes, max_compared_frames, include_dependencies=include_dependencies, include_process_resources=include_process_resources, include_observation_environment_resources=include_observation_environment_resources)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1282) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../examples/sdk/pcm-depth/compare.py#L10)

## recompute_packaged_observation

**使う場面 / When to use**　パッケージ内の観測結果を、指定した根拠資料を使って追試したい。

**得られるもの / Outcome**　パッケージの参照と明示的に渡した外部資料に基づく再計算結果を得られる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance) · [OSTFP](../../../docs/OVERVIEW.md#project)

Recompute using package bindings and explicitly supplied external evidence.

~~~python
recompute_packaged_observation(source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int, project: OstfpInspection, member_path: str, max_report_bytes: int, max_resource_bytes: int, max_total_resource_bytes: int, max_compared_frames: int | None=None, *, include_dependencies: bool=True, include_process_resources: bool=False, include_observation_environment_resources: bool=False, external_resources: dict[str, bytes | bytearray] | None=None) -> dict[str, object]
~~~

**呼び出し方 / Call** `recompute_packaged_observation(source, max_profile_bytes, claim_id, evidence_index, project, member_path, max_report_bytes, max_resource_bytes, max_total_resource_bytes, max_compared_frames, include_dependencies=include_dependencies, include_process_resources=include_process_resources, include_observation_environment_resources=include_observation_environment_resources, external_resources=external_resources)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L473) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../examples/sdk/pcm-depth/compare-project.py#L10)

## record_packaged_equality_observation

**使う場面 / When to use**　ローカル素材の一致を検証し、今回の観測として記録したい。

**得られるもの / Outcome**　固定版の対応条件について比較を実行し、その結果を記録できる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance) · [OSTFP](../../../docs/OVERVIEW.md#project)

Execute an unconditional fixed Reproducibility equality claim against its local Manifest bindings.

~~~python
record_packaged_equality_observation(project: OstfpInspection, claim_id: str, actor: dict, max_total_resource_bytes: int) -> dict
~~~

**呼び出し方 / Call** `record_packaged_equality_observation(project, claim_id, actor, max_total_resource_bytes)`

**戻り値 / Returns** `dict`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L985) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#record-a-packaged-equality-observation) · [実際の呼び出し / Example](../../../examples/sdk/observe_equality.py#L18)

## select_offer

**使う場面 / When to use**　必要な操作と条件に合う実装を選びたい。

**得られるもの / Outcome**　名前を指定した照合では要件ごとの一致、選択操作では宣言順で最初に全条件に一致する提示を得られる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Choose the first fully matched declaration in document order.

~~~python
select_offer(source: bytes | bytearray, max_byte_length: int, request: dict[str, object]) -> dict[str, object]
~~~

**呼び出し方 / Call** `select_offer(source, max_byte_length, request)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1415) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#selecting-a-declared-offer) · [実際の呼び出し / Example](../../../examples/sdk/check-adoption.py#L24)

## validate_reproducibility_graph

**使う場面 / When to use**　対応宣言を支える根拠の構造や参照を確認したい。

**得られるもの / Outcome**　グラフ検査は文書内の関係を扱う。プロファイルの根拠検査には照合対象の外部資料を渡す。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Validate document-local declarations without selecting or executing an observation.

~~~python
validate_reproducibility_graph(source: bytes | bytearray, max_bytes: int, max_findings: int | None=None) -> dict[str, object]
~~~

**呼び出し方 / Call** `validate_reproducibility_graph(source, max_bytes, max_findings)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L678) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L2181)

## verify_draft_evidence

**使う場面 / When to use**　外部から渡された根拠が指定の資料と対応するか確かめたい。

**得られるもの / Outcome**　資料の識別情報を照合して、その根拠が指す対象を確認できる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Verify bounded external JSON against the exact draft package it claims.

~~~python
verify_draft_evidence(source: bytes | bytearray, limits: OstfpLimits, evidence: bytes | bytearray, max_evidence_bytes: int) -> DraftEvidenceVerification
~~~

**呼び出し方 / Call** `verify_draft_evidence(source, limits, evidence, max_evidence_bytes)`

**戻り値 / Returns** `DraftEvidenceVerification`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_evidence.py#L51) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L1489)

## verify_implementation_observation_bindings

**使う場面 / When to use**　再現性の観測に使われた素材がそろっているか確認したい。

**得られるもの / Outcome**　観測の参照と資料の対応や、パッケージから取得できる素材を確認できる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Verify artifact bindings of an observation reported as met or unmet.

~~~python
verify_implementation_observation_bindings(source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int, report_source: bytes | bytearray, max_report_bytes: int, supplied_resources: dict[str, bytes | bytearray], max_resource_bytes: int, max_total_resource_bytes: int, *, include_dependencies: bool=False, include_process_resources: bool=False, include_observation_environment_resources: bool=False) -> dict[str, object]
~~~

**呼び出し方 / Call** `verify_implementation_observation_bindings(source, max_profile_bytes, claim_id, evidence_index, report_source, max_report_bytes, supplied_resources, max_resource_bytes, max_total_resource_bytes, include_dependencies=include_dependencies, include_process_resources=include_process_resources, include_observation_environment_resources=include_observation_environment_resources)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L410) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L2306)

## verify_packaged_pcm_audit

**使う場面 / When to use**　プロジェクトと一緒に渡されたPCM監査を点検したい。

**得られるもの / Outcome**　対象パッケージで監査の記録や由来を検証できる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance) · [OSTFP](../../../docs/OVERVIEW.md#project)

Verify archive pins, provenance, and selected evidence bytes without rerunning the comparison.

~~~python
verify_packaged_pcm_audit(audit: object, source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int, project: OstfpInspection, member_path: str, max_report_bytes: int, max_resource_bytes: int, max_total_resource_bytes: int, *, external_resources: dict[str, bytes | bytearray] | None=None, include_dependencies: bool | None=None, include_process_resources: bool | None=None, include_observation_environment_resources: bool | None=None) -> dict[str, object]
~~~

**呼び出し方 / Call** `verify_packaged_pcm_audit(audit, source, max_profile_bytes, claim_id, evidence_index, project, member_path, max_report_bytes, max_resource_bytes, max_total_resource_bytes, external_resources=external_resources, include_dependencies=include_dependencies, include_process_resources=include_process_resources, include_observation_environment_resources=include_observation_environment_resources)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1211) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L2707)

## verify_packaged_pcm_audit_origins

**使う場面 / When to use**　プロジェクトと一緒に渡されたPCM監査を点検したい。

**得られるもの / Outcome**　対象パッケージで監査の記録や由来を検証できる。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance) · [OSTFP](../../../docs/OVERVIEW.md#project)

Recheck the saved package/external classification of the listed resources.

~~~python
verify_packaged_pcm_audit_origins(audit: object, project: OstfpInspection, member_path: str, max_report_bytes: int) -> dict[str, object]
~~~

**呼び出し方 / Call** `verify_packaged_pcm_audit_origins(audit, project, member_path, max_report_bytes)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1178) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L2701)

## verify_pcm_audit_record

**使う場面 / When to use**　音声比較の監査記録が今回の対象や比較条件に対応するか確かめたい。

**得られるもの / Outcome**　記録単位または対象範囲単位で照合できる。波形の編集には音声処理の項目を使う。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Recheck the report and the resources explicitly listed in a version 1 local audit.

~~~python
verify_pcm_audit_record(audit: object, report_source: bytes | bytearray, max_report_bytes: int, supplied_resources: dict[str, bytes | bytearray], max_resource_bytes: int, max_total_resource_bytes: int) -> dict[str, object]
~~~

**呼び出し方 / Call** `verify_pcm_audit_record(audit, report_source, max_report_bytes, supplied_resources, max_resource_bytes, max_total_resource_bytes)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1152) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L2627)

## verify_pcm_audit_scope

**使う場面 / When to use**　音声比較の監査記録が今回の対象や比較条件に対応するか確かめたい。

**得られるもの / Outcome**　記録単位または対象範囲単位で照合できる。波形の編集には音声処理の項目を使う。

**仕様分野 / Area**　[Profiles & Evidence](../../../docs/OVERVIEW.md#assurance)

Recheck all evidence required by the caller's selected observation scope.

~~~python
verify_pcm_audit_scope(audit: object, source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int, report_source: bytes | bytearray, max_report_bytes: int, supplied_resources: dict[str, bytes | bytearray], max_resource_bytes: int, max_total_resource_bytes: int, *, include_dependencies: bool | None=None, include_process_resources: bool | None=None, include_observation_environment_resources: bool | None=None) -> dict[str, object]
~~~

**呼び出し方 / Call** `verify_pcm_audit_scope(audit, source, max_profile_bytes, claim_id, evidence_index, report_source, max_report_bytes, supplied_resources, max_resource_bytes, max_total_resource_bytes, include_dependencies=include_dependencies, include_process_resources=include_process_resources, include_observation_environment_resources=include_observation_environment_resources)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1234) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L2632)
