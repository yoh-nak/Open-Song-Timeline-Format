# stem-patch/1 · offline-mix/1 · offline-mix/2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/mix-patch.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/mix-patch.md) [![Español](../../../../../images/nav/lang-es.svg)](mix-patch.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/mix-patch.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/mix-patch.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Node.js](../../../../../../examples/sdk/phoneme-window/receive_stem_patch.mjs) · [Receiver test](../../../../../../examples/sdk/phoneme-window/check_mix_patch.mjs) · [Host test](../../../../../../examples/sdk/phoneme-window/check_mix_patch.py) · [--smooth-tail-end](mix-tails.md) · [Python](stem-patch.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · Node.js 24.19.0 · CPython 3.12.14 · 48 kHz mono s16le · 1–8 stems · 32 s max

```powershell
$env:PYTHONPATH = "sdk/python/src;examples/sdk/offline-singing"
python -B -X utf8 examples/sdk/phoneme-window/check_mix_patch.py build/mix-patch-demo
```

`applyStemPatch(pcm, header, payload, expected) -> Buffer`

`expected = {voiceId, origin, beforeId, afterId, afterSha256}`

`applyMixPatches({before, after, mix, stems, patches, hashes}) -> {mix, stems, ranges}`

```js
import { applyMixPatches } from "./receive_stem_patch.mjs";

export function update(host, patches) {
  return applyMixPatches({
    before: host.oldPlan, after: host.newPlan, mix: host.oldMix,
    stems: host.oldStems, patches,
    hashes: {beforeMix: host.oldMixDigest, afterMix: host.newMixDigest,
             afterStems: host.newStemDigests}
  });
}
```

`mix: Buffer` · `stems: Map<voiceId, Buffer>` · `patches: Map<voiceId, {header, payload: Buffer}>` · `afterStems: Map<voiceId, SHA256>` · `ranges: [startFrame, endFrame)[]`

| offline-mix/1 · 208980 frames | edit / undo | remixed frames | unchanged |
|---|---|---:|---:|
| extended | [76002, 108169) | 32167 | 0 |
| compact-wide | [76002, 108725) | 32723 | 0 |

## en

Use a new directory. Supply trusted plans and lowercase SHA-256 digests of complete raw PCM independently of the patches. Send one patch per voice, empty payload for unchanged audio. The Node receiver copies the buffers, remixes only the union of absolute spans and verifies the entire result. Replace host buffers only on success. A mismatch throws without modifying inputs. Keep the same voice IDs, origin, format and stem lengths. Finished stems contribute zero. Divide by the original stem count and round down. Both singers matched fresh audio for edit, undo and unchanged input. A synthetic three-stem offline-mix/2 case covered unequal tails and disjoint ranges. No engine states transferred. No DAW, listening, realtime or speed tests.

## ja

新しい出力先を指定します。ホストは変更前後のミックス計画と生PCM全体のSHA-256（小文字）を差分とは別に用意します。各声部に1件ずつ差分を渡し、変更のない声部は音声部分を空にします。Node.js側でバッファを複製し、曲頭基準の変更区間をまとめて再ミックスした後、出力全体を照合します。成功時だけホストのバッファを交換してください。不一致時は入力を変更せず例外を返します。声部ID、開始位置、形式、声部ごとの長さは変更できません。終了した声部をゼロとして元の声部数で割り、負の値も小さい整数側に丸めます。表の最終列は変更なしの場合の再ミックス数です。両音源で編集・取り消し・変更なしの波形が全体合成と一致しました。長さが異なる3声部と離れた変更区間は offline-mix/2 の人工例で確認しました。合成状態は転送しません。実DAW、聴感、実時間動作、速度は未検証です。

## es

Use una carpeta nueva. Obtenga los planes y resúmenes SHA-256 en minúsculas del PCM completo desde el host de confianza. Envíe un parche por voz, vacío si no hay cambios. El receptor Node copia los búferes, remezcla la unión de intervalos absolutos y verifica el resultado completo. Sustituya los búferes solo si la operación tiene éxito. Los errores generan excepciones sin alterar las entradas. Mantenga identificadores, origen, formato y longitudes. Las voces terminadas aportan cero. Divida por el número original de voces y redondee hacia abajo. Para ambas voces se verificaron edición, deshacer y ausencia de cambios. Un caso sintético offline-mix/2 cubrió tres voces de distinta duración e intervalos separados. Sin transferencia de estados ni pruebas de DAW, escucha, tiempo real o velocidad.

## zh

使用新目录。宿主独立提供可信的新旧混音计划和完整原始 PCM 的小写 SHA-256。每声部提交一个补丁，未变化时音频数据为空。Node 接收端复制缓冲区，仅对绝对帧区间的并集重新混音并核对完整输出。成功后才替换宿主缓冲区。失败时抛出异常，不修改输入。声部 ID、起点、格式和各声部长度必须保持一致。已结束的声部按零计算，除以原声部数并向下取整。两个音源在编辑、撤销及无变化时均与完整合成一致。用人工构造的 offline-mix/2 三声部测试验证不同长度和分离区间。不传输合成状态。未验证真实 DAW、听感、实时运行或速度。
