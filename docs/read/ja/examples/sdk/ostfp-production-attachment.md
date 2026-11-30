# OSTFP 1.4のProduction添付資料

[![English](../../../../images/nav/lang-en.svg)](../../../en/examples/sdk/ostfp-production-attachment.md) [![日本語](../../../../images/nav/lang-ja.svg)](ostfp-production-attachment.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/examples/sdk/ostfp-production-attachment.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/examples/sdk/ostfp-production-attachment.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../examples/sdk/ostfp-production-attachment.md)



デバイスや音声領域を含まないProduction Session 0.7.0に添付資料を収録し、Score編集後も同じ素材を取り出す例です。Productionの `assets` に次の宣言を追加します。以下の `sha256` には `asset.bin` の実際のSHA-256を入れます。

```json
{"id":"memo","purpose":"other","uri":"asset.bin","sha256":"<asset.binのSHA-256>"}
```

Manifestの `assets` に同じSHA-256を持つローカルメンバー `asset.bin` を素材ID `asset` で登録し、`bindings` に次の項目を追加します。

```json
{"documentPath":"production.json","resourceKind":"productionAsset","resourceId":"memo","assetId":"asset"}
```

Score編集の保存候補を読み直し、TypeScriptでは `resolveResource("production.json", "productionAsset", "memo")`、Pythonでは `resolve_resource("production.json", "productionAsset", "memo")` で元の素材を取得できます。ProductionのScore参照とManifestの文書ハッシュは更新され、添付資料の宣言、束縛、メンバーのバイトは維持されます。

WAVを保持する場合は、ProductionとManifest双方の用途を `audioSource` とし、Production宣言に `mediaType`、`sampleRateHz`、`frameCount`、`audioChannels` を追加します。例えば48 kHzのモノラル音声1フレームなら、メディア型は `audio/wav`、残りの値は順に48000、1、1です。空の音声やサンプルレート0は宣言できません。保存前の検査では音声をデコードしません。通常の音声領域から参照する場合は、TrackまたはAudio Trackチャンネルを指定し、この例の1フレームを使うなら `sourceStartFrame: 0` と `sourceFrameCount: 1` を指定します。配置のTickと素材内のフレームは独立した座標です。まだ採用していない録音候補として持つ場合は、領域をミュートし、同じチャンネルの音声Take Groupに参照を置きます。Groupに `comps: []` と `activeCompId: null` を設定すると、この保存経路で候補のまま保持できます。候補をすでに採用している場合は、グループ全体を選ぶ単一のComp区間、元候補と等しい設定の別IDの出力領域、`outputMode: "regions"` を用意します。複数区間では、ソースを選んだ範囲だけに出力を配置し、無音区間を空けます。線形クロスフェードでは、宣言した窓の全体で左右の出力が重なるように配置し、その長さを左のフェードアウトと右のフェードインに指定します。選択したComp IDを `activeCompId` に置き、候補はミュートしたまま、選択出力はミュートを解除します。レンダー済みCompでは、候補のWAVとは別の `audioSource` 宣言とローカル束縛を出力に使います。この構成は音声Take Group Validatorで検査できます。Score編集の保存後も、候補とレンダー済み出力の両方をそれぞれの `productionAsset` 束縛から取得できます。保存処理は既存のレンダーを再生成しません。ある有限Visitだけ無音にする場合は、音声Take Groupの `visitSelections` に `{"performancePlanId":"linear","visitId":"first","compId":null}` を追加します。例えば同じ範囲を再生する別のVisitに指定がなければ、元の `activeCompId` が使われます。有限Performance Planの入力検査を通るScoreでは、ノート分割の保存後もこれらのVisit別選択を維持します。Visit Partの役割が元Trackの時間付き `playingRole` と競合する場合は、Partの `replacesDirectionIds` にそのDirectionのIDを指定します。Trackの `pitchRange` を保持しても、分割したNoteのピッチは元のままです。同様に、improvisationのexplicitScaleに `{"tonic":{"step":"D","alter":-1},"intervals":[0,2,7]}` を指定した場合も、分割で元の音高を音階へ補正することはありません。曲の音階を使う `songScale` は `song.scale` の明示を要します。 `effectiveKeyScale` はDirectionが有効な間のKeyを参照します。時刻付きHarmony Scaleを使う場合は `{"type":"harmonyScales","scaleIds":["late","early"]}` のように指定します。どちらのScaleが有効かは記載順ではなくScaleのTick区間で決まります。ScaleがNote `n2` を直接指しており、分割で `n2.split` が増えた場合、元の対象に続けて `n2.split` が追加されます。ライブ選択に `{"mode":"weighted","candidates":[{"compId":"comp","weight":2}]}` を使う場合は、`comp` が現在のGroupに存在する必要があります。一方、`takeSelectionHistory` では、すでに削除されたComp IDを過去の記録として残せます。GroupにはTick範囲が交差するScoreの `sectionId` を指定できます。派生候補の `parentTakeId` は同じGroupのTakeを指し、`ratings[].score` は0〜1で記録します。 Core 5.4.0のChordは、一意なID、Tick区間、ラベル、指定されたルート・半音間隔・ベース・ボイシングを検査して保持する。Chordを指すScaleの対象IDは維持する。Core 5.4.0の拡張Directionは、一点のatまたはstartとdurationによる区間、および名前空間付きのparametersを検査して保持する。data内の独自参照は解釈・変換せず、独自ツール側で分割後の適用を判断する。


再オープン時の保存済みデバイス列は channel.deviceIds の順序で取得する。enabled、bypass、プラグイン記述子、onUnavailable、状態素材の解決状況を返し、解決済みのローカル素材だけを元のバイトで取得できる。これは保存時点の値であり、オートメーション適用後の状態は別途評価する。 TypeScriptでは project.inspectProductionDeviceChain(channelId)、Pythonでは project.inspect_production_device_chain(channel_id) を使う。
