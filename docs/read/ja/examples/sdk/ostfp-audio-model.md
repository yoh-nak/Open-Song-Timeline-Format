<a id="ostfp-audio-model-validator"></a>
# OSTFPのAudio Modelを検証する

[![English](../../../../images/nav/lang-en.svg)](../../../en/examples/sdk/ostfp-audio-model.md) [![日本語](../../../../images/nav/lang-ja.svg)](ostfp-audio-model.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/examples/sdk/ostfp-audio-model.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/examples/sdk/ostfp-audio-model.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../examples/sdk/ostfp-audio-model.md)



<a id="fixed-ostfp-54"></a>
## 固定 OSTFP 5.4

パッケージリーダーと同じアーカイブバイトとZIP制限を使用します。

```js
import { validateOstfpAudioModel } from "../../sdk/typescript/dist/index.js";
const { diagnostics, deferredRenders } = await validateOstfpAudioModel(source, limits);
```

```python
from ostf_sdk import validate_ostfp_audio_model

audit = validate_ostfp_audio_model(source, limits)
diagnostics, deferred_renders = audit.diagnostics, audit.deferred_renders
```

監査報告書 生産メンバーパスとJSON Pointers。ステールスコアピンは、レンダーのスコアSha256フィールドで報告されています。ブロックされたレンダーは、ブロック診断を実行します。ZIP と関連していないパッケージオープンエラーは、SDK エラーを引き起こす可能性があります。

<a id="candidate-ostfp-200"></a>
## 候補者 OSTFP 2.0.0

インストールされた SDK 環境から CLI を実行します。

```sh
ostf-validate --audio-model --auto candidate.ostfp
```

すでにアーカイブバイトを保有しているホストでは、それらを候補SDK APIに送信します。TypeScript 例では、内蔵 SDK をチェックアウトで使用します。

```js
import { validateCandidateAudioModel } from "../../sdk/typescript/dist/index.js";

const audit = await validateCandidateAudioModel(source, limits);
for (const { documentPath, pointer, code } of audit.diagnostics) {
  console.log(documentPath, pointer, code);
}
for (const { renderId, blockedBy } of audit.deferredRenders) {
  console.log(renderId, blockedBy.pointer);
}
```

```python
from ostf_sdk import validate_candidate_audio_model

audit = validate_candidate_audio_model(source, limits)
for finding in audit.diagnostics:
    print(finding.document_path, finding.pointer, finding.code)
for render in audit.deferred_renders:
    print(render.render_id, render.blocked_by.pointer)
```

構造的に有効なSTFT代表性の場合、地元の結合もない場合、報告書は2つを記載しています。 `SDK.UNRESOLVED_RESOURCE` 発見JSON Pointers が終了 `/assetId` そして、 `/stft/windowAssetId`その順序で。依存するレンダー `blockedBy` 入力は最初の発見を意味します。CLIは出力コード1を返します。ZIPおよびManifestエラーは、Audio Modelの診断が収集される前に検査を停止することができます。

<a id="checking-saved-render-selection-across-a-visit"></a>
## 保存されたレンダーの選択を訪問を通じてチェックする

プロジェクト OSTFP ビューでは、著作計画と Visit ID で方法を呼び出します。例えば、1000の作業制限と32の間隔制限を使用します。

```js
const { checkedIntervals, visitEndTick } =
  draft.validateVisitAudioModel("linear", "first", 1000, 32);
```

```python
checked_intervals, visit_end_tick = draft.validate_visit_audio_model("linear", "first", 1000, 32)
```

Comp は、 Visit の最初の Tick 後に置き換えを有効にすることができます。インターバルチェックは、カバーされたオリジナルがまだ代替の開始時にプレーしている場合に紛争を報告します。

Visit Tick 1 で始まり、Tick 2 で終わる代替の場合、オリジナルとオーバーラップが AudioModelPlaybackError と報告され、理由選択・紛争と間隔が表示されます。無効な Comp は、未解決の編集プランの出力を維持することがあります。訪問が同じ間隔でそれを有効にする場合、エラーの原因は未解決計画です。

ステップムートラインがTick 1で通常の保存されたRender出力を開き、Tick 2で再びムートすると、インターバル監査は参加者・ムート自動化を報告します。訪問中に変動された出力を残すローンは、レンダーを有効にしない。
