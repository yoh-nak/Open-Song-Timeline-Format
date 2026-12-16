<a id="python--check-capabilities-and-reproducibility"></a>
# Python · 対応能力・根拠・再現性を確かめる

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/python/evidence.md) [![日本語](../../../../../images/nav/lang-ja.svg)](evidence.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/python/evidence.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/python/evidence.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../../sdk/reference/python/evidence.md)



対応能力・根拠・再現性を確かめる

[この言語の索引](README.md)

| API | 使う場面 | 得られるもの |
|---|---|---|
| [author_draft_evidence](#author_draft_evidence) | どの資料についての根拠かを記録し、プロジェクトと一緒に渡したい。 | 指定した資料への束縛を作成できる。添付する場合は対象の役割を指定し、パッケージへ加える。 |
| [check_implementation_offer](#check_implementation_offer) | 必要な操作と条件に合う実装を選びたい。 | 名前を指定した照合では要件ごとの一致、選択操作では宣言順で最初に全条件に一致する提示を得られる。 |
| [describe_capabilities](#describe_capabilities) | SDKがどの音楽編集・交換操作に対応しているかアプリの起動時に調べたい。 | この言語実装が宣言する対応操作と条件をUTF-8で取得できる。 |
| [DraftEvidenceVerification](#draftevidenceverification) | 外部から渡された根拠が指定の資料と対応するか確かめたい。 | 資料の識別情報を照合して、その根拠が指す対象を確認できる。 |
| [inspect_implementation_profile](#inspect_implementation_profile) | 他のアプリがどの機能に対応すると宣言しているか知りたい。 | プロファイルとローカル参照を読んで、候補になる機能を調べられる。 |
| [inspect_implementation_profile_evidence](#inspect_implementation_profile_evidence) | 対応宣言を支える根拠の構造や参照を確認したい。 | グラフ検査は文書内の関係を扱う。プロファイルの根拠検査には照合対象の外部資料を渡す。 |
| [inspect_packaged_observation_availability](#inspect_packaged_observation_availability) | 再現性の観測に使われた素材がそろっているか確認したい。 | 観測の参照と資料の対応や、パッケージから取得できる素材を確認できる。 |
| [PCM_WAVE_S16LE_DECODER](#pcm_wave_s16le_decoder) | WAVE録音をどのデコーダーで読んだか記録したい | 対象のビット深度に合う識別子をdecodedAudio.decoderDescriptionに記録できる。 |
| [PCM_WAVE_S24LE_DECODER](#pcm_wave_s24le_decoder) | WAVE録音をどのデコーダーで読んだか記録したい | 対象のビット深度に合う識別子をdecodedAudio.decoderDescriptionに記録できる。 |
| [PcmComparisonUnavailableError](#pcmcomparisonunavailableerror) | 2つの録音を比較できない理由を表示したい | サンプルレート、チャンネル数、比較フレーム数のどれが異なるかと、両入力の値を取得できる。 |
| [recompute_implementation_observation_equality](#recompute_implementation_observation_equality) | 再現性レポートの一致判定を実データで追試したい。 | 検証した参照先を使い、対象の一致条件を評価できる。 |
| [recompute_implementation_observation_pcm](#recompute_implementation_observation_pcm) | 異なるビット深度の録音にどれだけ差があるか調べたい | 16・24ビットのWAVEを同じ振幅単位で比較し、最大誤差またはRMSを確認できる。 |
| [recompute_packaged_observation](#recompute_packaged_observation) | パッケージ内の観測結果を、指定した根拠資料を使って追試したい。 | パッケージの参照と明示的に渡した外部資料に基づく再計算結果を得られる。 |
| [record_packaged_equality_observation](#record_packaged_equality_observation) | ローカル素材の一致を検証し、今回の観測として記録したい。 | 固定版の対応条件について比較を実行し、その結果を記録できる。 |
| [select_offer](#select_offer) | 必要な操作と条件に合う実装を選びたい。 | 名前を指定した照合では要件ごとの一致、選択操作では宣言順で最初に全条件に一致する提示を得られる。 |
| [validate_reproducibility_graph](#validate_reproducibility_graph) | 対応宣言を支える根拠の構造や参照を確認したい。 | グラフ検査は文書内の関係を扱う。プロファイルの根拠検査には照合対象の外部資料を渡す。 |
| [verify_draft_evidence](#verify_draft_evidence) | 外部から渡された根拠が指定の資料と対応するか確かめたい。 | 資料の識別情報を照合して、その根拠が指す対象を確認できる。 |
| [verify_implementation_observation_bindings](#verify_implementation_observation_bindings) | 再現性の観測に使われた素材がそろっているか確認したい。 | 観測の参照と資料の対応や、パッケージから取得できる素材を確認できる。 |
| [verify_packaged_pcm_audit](#verify_packaged_pcm_audit) | プロジェクトと一緒に渡されたPCM監査を点検したい。 | 対象パッケージで監査の記録や由来を検証できる。 |
| [verify_packaged_pcm_audit_origins](#verify_packaged_pcm_audit_origins) | プロジェクトと一緒に渡されたPCM監査を点検したい。 | 対象パッケージで監査の記録や由来を検証できる。 |
| [verify_pcm_audit_record](#verify_pcm_audit_record) | 音声比較の監査記録が今回の対象や比較条件に対応するか確かめたい。 | 記録単位または対象範囲単位で照合できる。波形の編集には音声処理の項目を使う。 |
| [verify_pcm_audit_scope](#verify_pcm_audit_scope) | 音声比較の監査記録が今回の対象や比較条件に対応するか確かめたい。 | 記録単位または対象範囲単位で照合できる。波形の編集には音声処理の項目を使う。 |

## author_draft_evidence

[EN](../../../../en/sdk/reference/python/evidence.md#author_draft_evidence) · [ES](../../../../es/sdk/reference/python/evidence.md#author_draft_evidence) · [ZH](../../../../zh/sdk/reference/python/evidence.md#author_draft_evidence)

**使う場面**　どの資料についての根拠かを記録し、プロジェクトと一緒に渡したい。

**得られるもの**　指定した資料への束縛を作成できる。添付する場合は対象の役割を指定し、パッケージへ加える。

**関連する仕様分野**　[能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

著者は、実行または観察なしで正確な論文草案に拘束する。

~~~python
author_draft_evidence(source: bytes | bytearray, limits: OstfpLimits, *, kind: Literal['generation-context', 'reproducibility-claim'], identifier: str, history_id: str | None=None) -> dict[str, object]
~~~

**呼び出し方** `author_draft_evidence(source, limits, kind=kind, identifier=identifier, history_id=history_id)`

**戻り値** `dict[str, object]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_native_evidence.py#L14) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L1665)

## check_implementation_offer

[EN](../../../../en/sdk/reference/python/evidence.md#check_implementation_offer) · [ES](../../../../es/sdk/reference/python/evidence.md#check_implementation_offer) · [ZH](../../../../zh/sdk/reference/python/evidence.md#check_implementation_offer)

**使う場面**　必要な操作と条件に合う実装を選びたい。

**得られるもの**　名前を指定した照合では要件ごとの一致、選択操作では宣言順で最初に全条件に一致する提示を得られる。

**関連する仕様分野**　[能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

明示的に指定されたオファーの条件を比較します。

~~~python
check_implementation_offer(source: bytes | bytearray, max_byte_length: int, offer_id: str, request: dict[str, object]) -> dict[str, object]
~~~

**呼び出し方** `check_implementation_offer(source, max_byte_length, offer_id, request)`

**戻り値** `dict[str, object]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1400) · [操作の契約](../../API_REFERENCE.md#selecting-a-declared-offer) · [実際の呼び出し](../../../../../../examples/sdk/check-adoption.py#L25)

## describe_capabilities

[EN](../../../../en/sdk/reference/python/evidence.md#describe_capabilities) · [ES](../../../../es/sdk/reference/python/evidence.md#describe_capabilities) · [ZH](../../../../zh/sdk/reference/python/evidence.md#describe_capabilities)

**使う場面**　SDKがどの音楽編集・交換操作に対応しているかアプリの起動時に調べたい。

**得られるもの**　この言語実装が宣言する対応操作と条件をUTF-8で取得できる。

**関連する仕様分野**　[能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

このバンドの制限されたオペレーティングオファーの新鮮なUTF-8スナップショットを返します。

~~~python
describe_capabilities() -> bytes
~~~

**呼び出し方** `describe_capabilities()`

**戻り値** `bytes`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L21) · [操作の契約](../../API_REFERENCE.md#describe-this-implementation) · [実際の呼び出し](../../../../../../examples/sdk/check-adoption.py#L42)

## DraftEvidenceVerification

[EN](../../../../en/sdk/reference/python/evidence.md#draftevidenceverification) · [ES](../../../../es/sdk/reference/python/evidence.md#draftevidenceverification) · [ZH](../../../../zh/sdk/reference/python/evidence.md#draftevidenceverification)

**使う場面**　外部から渡された根拠が指定の資料と対応するか確かめたい。

**得られるもの**　資料の識別情報を照合して、その根拠が指す対象を確認できる。

**関連する仕様分野**　[能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

~~~python
DraftEvidenceVerification
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `binding: dict[str, object]` | — |
| `project: OstfpInspection` | — |

**この型を使う操作** [verify_draft_evidence](evidence.md#verify_draft_evidence)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_native_evidence.py#L45)

## inspect_implementation_profile

[EN](../../../../en/sdk/reference/python/evidence.md#inspect_implementation_profile) · [ES](../../../../es/sdk/reference/python/evidence.md#inspect_implementation_profile) · [ZH](../../../../zh/sdk/reference/python/evidence.md#inspect_implementation_profile)

**使う場面**　他のアプリがどの機能に対応すると宣言しているか知りたい。

**得られるもの**　プロファイルとローカル参照を読んで、候補になる機能を調べられる。

**関連する仕様分野**　[能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

地元の宣言参照を検証し、証拠文書を解決せずに正確なバイトを保存します。

~~~python
inspect_implementation_profile(source: bytes | bytearray, max_byte_length: int) -> dict[str, object]
~~~

**呼び出し方** `inspect_implementation_profile(source, max_byte_length)`

**戻り値** `dict[str, object]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L271) · [操作の契約](../../API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し](../../../../../../examples/sdk/check-instrument-adoption.py#L450)

## inspect_implementation_profile_evidence

[EN](../../../../en/sdk/reference/python/evidence.md#inspect_implementation_profile_evidence) · [ES](../../../../es/sdk/reference/python/evidence.md#inspect_implementation_profile_evidence) · [ZH](../../../../zh/sdk/reference/python/evidence.md#inspect_implementation_profile_evidence)

**使う場面**　対応宣言を支える根拠の構造や参照を確認したい。

**得られるもの**　グラフ検査は文書内の関係を扱う。プロファイルの根拠検査には照合対象の外部資料を渡す。

**関連する仕様分野**　[能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

供給されたアーティファクトを確認し、サポートされた先住民レポートの記録タイプのみを解決します。

~~~python
inspect_implementation_profile_evidence(source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int, report_source: bytes | bytearray, max_report_bytes: int) -> dict[str, object]
~~~

**呼び出し方** `inspect_implementation_profile_evidence(source, max_profile_bytes, claim_id, evidence_index, report_source, max_report_bytes)`

**戻り値** `dict[str, object]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L359) · [操作の契約](../../API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し](../../../../../../examples/sdk/check-instrument-adoption.py#L478)

## inspect_packaged_observation_availability

[EN](../../../../en/sdk/reference/python/evidence.md#inspect_packaged_observation_availability) · [ES](../../../../es/sdk/reference/python/evidence.md#inspect_packaged_observation_availability) · [ZH](../../../../zh/sdk/reference/python/evidence.md#inspect_packaged_observation_availability)

**使う場面**　再現性の観測に使われた素材がそろっているか確認したい。

**得られるもの**　観測の参照と資料の対応や、パッケージから取得できる素材を確認できる。

**関連する仕様分野**　[能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

選択された観察のマニフェストリソースリンクをチェックします。

~~~python
inspect_packaged_observation_availability(source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int, project: OstfpInspection, member_path: str, max_report_bytes: int, *, include_dependencies: bool=True, include_process_resources: bool=False, include_observation_environment_resources: bool=False) -> dict[str, object]
~~~

**呼び出し方** `inspect_packaged_observation_availability(source, max_profile_bytes, claim_id, evidence_index, project, member_path, max_report_bytes, include_dependencies=include_dependencies, include_process_resources=include_process_resources, include_observation_environment_resources=include_observation_environment_resources)`

**戻り値** `dict[str, object]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L444) · [操作の契約](../../API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L2292)

## PCM_WAVE_S16LE_DECODER

[EN](../../../../en/sdk/reference/python/evidence.md#pcm_wave_s16le_decoder) · [ES](../../../../es/sdk/reference/python/evidence.md#pcm_wave_s16le_decoder) · [ZH](../../../../zh/sdk/reference/python/evidence.md#pcm_wave_s16le_decoder)

**使う場面**　WAVE録音をどのデコーダーで読んだか記録したい。

**得られるもの**　対象のビット深度に合う識別子をdecodedAudio.decoderDescriptionに記録できる。

**関連する仕様分野**　[能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

~~~python
PCM_WAVE_S16LE_DECODER = 'ostf-sdk-riff-wave-s16le-v1'
~~~

[宣言](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1055) · [操作の契約](../../API_REFERENCE.md#implementation-profile-10-declarations)

## PCM_WAVE_S24LE_DECODER

[EN](../../../../en/sdk/reference/python/evidence.md#pcm_wave_s24le_decoder) · [ES](../../../../es/sdk/reference/python/evidence.md#pcm_wave_s24le_decoder) · [ZH](../../../../zh/sdk/reference/python/evidence.md#pcm_wave_s24le_decoder)

**使う場面**　WAVE録音をどのデコーダーで読んだか記録したい。

**得られるもの**　対象のビット深度に合う識別子をdecodedAudio.decoderDescriptionに記録できる。

**関連する仕様分野**　[能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

対応するRIFF/WAVE内の符号付き24ビットパックドリニアPCMを識別します。

~~~python
PCM_WAVE_S24LE_DECODER = 'ostf-sdk-riff-wave-s24le-v1'
~~~

[宣言](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1056) · [操作の契約](../../API_REFERENCE.md#implementation-profile-10-declarations)

## PcmComparisonUnavailableError

[EN](../../../../en/sdk/reference/python/evidence.md#pcmcomparisonunavailableerror) · [ES](../../../../es/sdk/reference/python/evidence.md#pcmcomparisonunavailableerror) · [ZH](../../../../zh/sdk/reference/python/evidence.md#pcmcomparisonunavailableerror)

**使う場面**　2つの録音を比較できない理由を表示したい。

**得られるもの**　サンプルレート、チャンネル数、比較フレーム数のどれが異なるかと、両入力の値を取得できる。

**関連する仕様分野**　[能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

証拠とPCMの両方のオペレーターが確認された後、比較不一致。

~~~python
PcmComparisonUnavailableError
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `__init__(self, message, verified_evidence, field, subject, reference)` | — |
| `to_audit_record(self, *, include_package_identity: bool=True) -> dict[str, object]` | 音声比較を実行できなかった条件を監査記録に残す。 オリジナルのレポートやリソースバイトを入力せずに、この地元チェックを説明します。 |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1072) · [操作の契約](../../API_REFERENCE.md#implementation-profile-10-declarations)

## recompute_implementation_observation_equality

[EN](../../../../en/sdk/reference/python/evidence.md#recompute_implementation_observation_equality) · [ES](../../../../es/sdk/reference/python/evidence.md#recompute_implementation_observation_equality) · [ZH](../../../../zh/sdk/reference/python/evidence.md#recompute_implementation_observation_equality)

**使う場面**　再現性レポートの一致判定を実データで追試したい。

**得られるもの**　検証した参照先を使い、対象の一致条件を評価できる。

**関連する仕様分野**　[能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

実証された資源結合に先住民の平等基準を再現する。

~~~python
recompute_implementation_observation_equality(source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int, report_source: bytes | bytearray, max_report_bytes: int, supplied_resources: dict[str, bytes | bytearray], max_resource_bytes: int, max_total_resource_bytes: int, *, include_dependencies: bool=False, include_process_resources: bool=False, include_observation_environment_resources: bool=False) -> dict[str, object]
~~~

**呼び出し方** `recompute_implementation_observation_equality(source, max_profile_bytes, claim_id, evidence_index, report_source, max_report_bytes, supplied_resources, max_resource_bytes, max_total_resource_bytes, include_dependencies=include_dependencies, include_process_resources=include_process_resources, include_observation_environment_resources=include_observation_environment_resources)`

**戻り値** `dict[str, object]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L941) · [操作の契約](../../API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L2339)

## recompute_implementation_observation_pcm

[EN](../../../../en/sdk/reference/python/evidence.md#recompute_implementation_observation_pcm) · [ES](../../../../es/sdk/reference/python/evidence.md#recompute_implementation_observation_pcm) · [ZH](../../../../zh/sdk/reference/python/evidence.md#recompute_implementation_observation_pcm)

**使う場面**　異なるビット深度の録音にどれだけ差があるか調べたい。

**得られるもの**　16・24ビットのWAVEを同じ振幅単位で比較し、最大誤差またはRMSを確認できる。

**関連する仕様分野**　[能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

![同じ振幅単位でステレオ録音の右チャンネルを比較](../../../../../images/workshop/ja/pcm-depth.svg)

24ビットの目盛りにそろえると、2フレーム目の右だけが−256から−255に変わります。 2つ目の右チャンネルのサンプルには24ビットの1段階分の差があります。

対応付けた16・24ビットWAVEのサンプルを正規化して照合します。

~~~python
recompute_implementation_observation_pcm(source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int, report_source: bytes | bytearray, max_report_bytes: int, supplied_resources: dict[str, bytes | bytearray], max_resource_bytes: int, max_total_resource_bytes: int, max_compared_frames: int, *, include_dependencies: bool=False, include_process_resources: bool=False, include_observation_environment_resources: bool=False) -> dict[str, object]
~~~

**呼び出し方** `recompute_implementation_observation_pcm(source, max_profile_bytes, claim_id, evidence_index, report_source, max_report_bytes, supplied_resources, max_resource_bytes, max_total_resource_bytes, max_compared_frames, include_dependencies=include_dependencies, include_process_resources=include_process_resources, include_observation_environment_resources=include_observation_environment_resources)`

**戻り値** `dict[str, object]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1279) · [操作の契約](../../API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し](../../../../../../examples/sdk/pcm-depth/compare.py#L10)

## recompute_packaged_observation

[EN](../../../../en/sdk/reference/python/evidence.md#recompute_packaged_observation) · [ES](../../../../es/sdk/reference/python/evidence.md#recompute_packaged_observation) · [ZH](../../../../zh/sdk/reference/python/evidence.md#recompute_packaged_observation)

**使う場面**　パッケージ内の観測結果を、指定した根拠資料を使って追試したい。

**得られるもの**　パッケージの参照と明示的に渡した外部資料に基づく再計算結果を得られる。

**関連する仕様分野**　[能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

パッケージ接続と明示的に提供された外部証拠を使用して再計算する。

~~~python
recompute_packaged_observation(source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int, project: OstfpInspection, member_path: str, max_report_bytes: int, max_resource_bytes: int, max_total_resource_bytes: int, max_compared_frames: int | None=None, *, include_dependencies: bool=True, include_process_resources: bool=False, include_observation_environment_resources: bool=False, external_resources: dict[str, bytes | bytearray] | None=None) -> dict[str, object]
~~~

**呼び出し方** `recompute_packaged_observation(source, max_profile_bytes, claim_id, evidence_index, project, member_path, max_report_bytes, max_resource_bytes, max_total_resource_bytes, max_compared_frames, include_dependencies=include_dependencies, include_process_resources=include_process_resources, include_observation_environment_resources=include_observation_environment_resources, external_resources=external_resources)`

**戻り値** `dict[str, object]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L470) · [操作の契約](../../API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し](../../../../../../examples/sdk/pcm-depth/compare-project.py#L10)

## record_packaged_equality_observation

[EN](../../../../en/sdk/reference/python/evidence.md#record_packaged_equality_observation) · [ES](../../../../es/sdk/reference/python/evidence.md#record_packaged_equality_observation) · [ZH](../../../../zh/sdk/reference/python/evidence.md#record_packaged_equality_observation)

**使う場面**　ローカル素材の一致を検証し、今回の観測として記録したい。

**得られるもの**　固定版の対応条件について比較を実行し、その結果を記録できる。

**関連する仕様分野**　[能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

現地のマニフェストの結びつきに対して、無条件の固定再生性平等主張を実行する。

~~~python
record_packaged_equality_observation(project: OstfpInspection, claim_id: str, actor: dict, max_total_resource_bytes: int) -> dict
~~~

**呼び出し方** `record_packaged_equality_observation(project, claim_id, actor, max_total_resource_bytes)`

**戻り値** `dict`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L982) · [操作の契約](../../API_REFERENCE.md#record-a-packaged-equality-observation) · [実際の呼び出し](../../../../../../examples/sdk/observe_equality.py#L18)

## select_offer

[EN](../../../../en/sdk/reference/python/evidence.md#select_offer) · [ES](../../../../es/sdk/reference/python/evidence.md#select_offer) · [ZH](../../../../zh/sdk/reference/python/evidence.md#select_offer)

**使う場面**　必要な操作と条件に合う実装を選びたい。

**得られるもの**　名前を指定した照合では要件ごとの一致、選択操作では宣言順で最初に全条件に一致する提示を得られる。

**関連する仕様分野**　[能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

文書の順序で最初に完全に合致した宣言を選択します。

~~~python
select_offer(source: bytes | bytearray, max_byte_length: int, request: dict[str, object]) -> dict[str, object]
~~~

**呼び出し方** `select_offer(source, max_byte_length, request)`

**戻り値** `dict[str, object]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1412) · [操作の契約](../../API_REFERENCE.md#selecting-a-declared-offer) · [実際の呼び出し](../../../../../../examples/sdk/check-adoption.py#L24)

## validate_reproducibility_graph

[EN](../../../../en/sdk/reference/python/evidence.md#validate_reproducibility_graph) · [ES](../../../../es/sdk/reference/python/evidence.md#validate_reproducibility_graph) · [ZH](../../../../zh/sdk/reference/python/evidence.md#validate_reproducibility_graph)

**使う場面**　対応宣言を支える根拠の構造や参照を確認したい。

**得られるもの**　グラフ検査は文書内の関係を扱う。プロファイルの根拠検査には照合対象の外部資料を渡す。

**関連する仕様分野**　[能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

ドキュメント・ローカル宣言を確認し、観察を選択したり実行したりしない。

~~~python
validate_reproducibility_graph(source: bytes | bytearray, max_bytes: int, max_findings: int | None=None) -> dict[str, object]
~~~

**呼び出し方** `validate_reproducibility_graph(source, max_bytes, max_findings)`

**戻り値** `dict[str, object]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L675) · [操作の契約](../../API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L2138)

## verify_draft_evidence

[EN](../../../../en/sdk/reference/python/evidence.md#verify_draft_evidence) · [ES](../../../../es/sdk/reference/python/evidence.md#verify_draft_evidence) · [ZH](../../../../zh/sdk/reference/python/evidence.md#verify_draft_evidence)

**使う場面**　外部から渡された根拠が指定の資料と対応するか確かめたい。

**得られるもの**　資料の識別情報を照合して、その根拠が指す対象を確認できる。

**関連する仕様分野**　[能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

主張する正確なプロジェクトパッケージに対して制限された外部 JSON を確認します。

~~~python
verify_draft_evidence(source: bytes | bytearray, limits: OstfpLimits, evidence: bytes | bytearray, max_evidence_bytes: int) -> DraftEvidenceVerification
~~~

**呼び出し方** `verify_draft_evidence(source, limits, evidence, max_evidence_bytes)`

**戻り値** `DraftEvidenceVerification`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_native_evidence.py#L51) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L1446)

## verify_implementation_observation_bindings

[EN](../../../../en/sdk/reference/python/evidence.md#verify_implementation_observation_bindings) · [ES](../../../../es/sdk/reference/python/evidence.md#verify_implementation_observation_bindings) · [ZH](../../../../zh/sdk/reference/python/evidence.md#verify_implementation_observation_bindings)

**使う場面**　再現性の観測に使われた素材がそろっているか確認したい。

**得られるもの**　観測の参照と資料の対応や、パッケージから取得できる素材を確認できる。

**関連する仕様分野**　[能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

観察の関連性が満たされたか、満たされていないと報告されていることを確認する。

~~~python
verify_implementation_observation_bindings(source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int, report_source: bytes | bytearray, max_report_bytes: int, supplied_resources: dict[str, bytes | bytearray], max_resource_bytes: int, max_total_resource_bytes: int, *, include_dependencies: bool=False, include_process_resources: bool=False, include_observation_environment_resources: bool=False) -> dict[str, object]
~~~

**呼び出し方** `verify_implementation_observation_bindings(source, max_profile_bytes, claim_id, evidence_index, report_source, max_report_bytes, supplied_resources, max_resource_bytes, max_total_resource_bytes, include_dependencies=include_dependencies, include_process_resources=include_process_resources, include_observation_environment_resources=include_observation_environment_resources)`

**戻り値** `dict[str, object]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L407) · [操作の契約](../../API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L2263)

## verify_packaged_pcm_audit

[EN](../../../../en/sdk/reference/python/evidence.md#verify_packaged_pcm_audit) · [ES](../../../../es/sdk/reference/python/evidence.md#verify_packaged_pcm_audit) · [ZH](../../../../zh/sdk/reference/python/evidence.md#verify_packaged_pcm_audit)

**使う場面**　プロジェクトと一緒に渡されたPCM監査を点検したい。

**得られるもの**　対象パッケージで監査の記録や由来を検証できる。

**関連する仕様分野**　[能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

アーカイブピン、起源、および選択された証拠バイトを確認し、比較を妨げずに。

~~~python
verify_packaged_pcm_audit(audit: object, source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int, project: OstfpInspection, member_path: str, max_report_bytes: int, max_resource_bytes: int, max_total_resource_bytes: int, *, external_resources: dict[str, bytes | bytearray] | None=None, include_dependencies: bool | None=None, include_process_resources: bool | None=None, include_observation_environment_resources: bool | None=None) -> dict[str, object]
~~~

**呼び出し方** `verify_packaged_pcm_audit(audit, source, max_profile_bytes, claim_id, evidence_index, project, member_path, max_report_bytes, max_resource_bytes, max_total_resource_bytes, external_resources=external_resources, include_dependencies=include_dependencies, include_process_resources=include_process_resources, include_observation_environment_resources=include_observation_environment_resources)`

**戻り値** `dict[str, object]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1208) · [操作の契約](../../API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L2664)

## verify_packaged_pcm_audit_origins

[EN](../../../../en/sdk/reference/python/evidence.md#verify_packaged_pcm_audit_origins) · [ES](../../../../es/sdk/reference/python/evidence.md#verify_packaged_pcm_audit_origins) · [ZH](../../../../zh/sdk/reference/python/evidence.md#verify_packaged_pcm_audit_origins)

**使う場面**　プロジェクトと一緒に渡されたPCM監査を点検したい。

**得られるもの**　対象パッケージで監査の記録や由来を検証できる。

**関連する仕様分野**　[能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

保存されたパッケージ/リストされたリソースの外部分類をリクエストします。

~~~python
verify_packaged_pcm_audit_origins(audit: object, project: OstfpInspection, member_path: str, max_report_bytes: int) -> dict[str, object]
~~~

**呼び出し方** `verify_packaged_pcm_audit_origins(audit, project, member_path, max_report_bytes)`

**戻り値** `dict[str, object]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1175) · [操作の契約](../../API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L2658)

## verify_pcm_audit_record

[EN](../../../../en/sdk/reference/python/evidence.md#verify_pcm_audit_record) · [ES](../../../../es/sdk/reference/python/evidence.md#verify_pcm_audit_record) · [ZH](../../../../zh/sdk/reference/python/evidence.md#verify_pcm_audit_record)

**使う場面**　音声比較の監査記録が今回の対象や比較条件に対応するか確かめたい。

**得られるもの**　記録単位または対象範囲単位で照合できる。波形の編集には音声処理の項目を使う。

**関連する仕様分野**　[能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

レポートと地元監査版1に明示的に記載されている資源をリハビリします。

~~~python
verify_pcm_audit_record(audit: object, report_source: bytes | bytearray, max_report_bytes: int, supplied_resources: dict[str, bytes | bytearray], max_resource_bytes: int, max_total_resource_bytes: int) -> dict[str, object]
~~~

**呼び出し方** `verify_pcm_audit_record(audit, report_source, max_report_bytes, supplied_resources, max_resource_bytes, max_total_resource_bytes)`

**戻り値** `dict[str, object]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1149) · [操作の契約](../../API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L2584)

## verify_pcm_audit_scope

[EN](../../../../en/sdk/reference/python/evidence.md#verify_pcm_audit_scope) · [ES](../../../../es/sdk/reference/python/evidence.md#verify_pcm_audit_scope) · [ZH](../../../../zh/sdk/reference/python/evidence.md#verify_pcm_audit_scope)

**使う場面**　音声比較の監査記録が今回の対象や比較条件に対応するか確かめたい。

**得られるもの**　記録単位または対象範囲単位で照合できる。波形の編集には音声処理の項目を使う。

**関連する仕様分野**　[能力宣言と検証記録](../../../../../OVERVIEW.ja.md#assurance)

呼び出し者の選択された観測範囲に必要なすべての証拠を撤回します。

~~~python
verify_pcm_audit_scope(audit: object, source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int, report_source: bytes | bytearray, max_report_bytes: int, supplied_resources: dict[str, bytes | bytearray], max_resource_bytes: int, max_total_resource_bytes: int, *, include_dependencies: bool | None=None, include_process_resources: bool | None=None, include_observation_environment_resources: bool | None=None) -> dict[str, object]
~~~

**呼び出し方** `verify_pcm_audit_scope(audit, source, max_profile_bytes, claim_id, evidence_index, report_source, max_report_bytes, supplied_resources, max_resource_bytes, max_total_resource_bytes, include_dependencies=include_dependencies, include_process_resources=include_process_resources, include_observation_environment_resources=include_observation_environment_resources)`

**戻り値** `dict[str, object]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1231) · [操作の契約](../../API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L2589)
