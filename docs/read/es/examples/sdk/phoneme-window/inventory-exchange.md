# offline-inventory/1 · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/inventory-exchange.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/inventory-exchange.md) [![Español](../../../../../images/nav/lang-es.svg)](inventory-exchange.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/inventory-exchange.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/inventory-exchange.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Python](../../../../../../examples/sdk/phoneme-window/inventory_exchange.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_inventory_exchange.py) · [recall_timing](inventory-timing.md) · [IPA / X-SAMPA](notation-matrix.md) · [Singer](bound-singer.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · OSTF 6.0.0 · 48 kHz mono s16le · [21000, 133000)

```powershell
$env:PYTHONPATH = "sdk/python/src;examples/sdk/offline-singing"
python -B -X utf8 examples/sdk/phoneme-window/check_inventory_exchange.py
```

`exchange(source, tables, bindings, pins, *, to_ipa, receipt=None) -> (bytes | None, dict)`

`source` = OSTF bytes ≤ 1 MiB · `tables[voiceId]` = {format: "offline-inventory/1", namespace, version, singerBinding, entries} · `bindings[voiceId]` = offline-singer/1 · `pins[voiceId]` = candidates.fingerprint(reviewed_table)

| entries[].language | ipa | token | other · namespace |
|---|---|---|---|
| ja | ɯ | V1 | example.host@1 |
| en | ɑ | V1 | example.host@1 |
| es | i | V1 | example.host@1 |
| es | i | V2 | example.host@2 |

```text
data, receipt = exchange(source, tables, bindings, pins, to_ipa=False)
if data is not None:
    restored, audit = exchange(data, tables, bindings, pins, to_ipa=True, receipt=receipt)
```

## en

A host can save timed events in a singer’s notation and restore IPA before rendering. Pin the reviewed tables independently. Match one exact language shared by all candidates on each unit. Only one-to-one mappings are accepted. Keep the export receipt separately for strict recall. Even reformatting the bytes invalidates it. Without a receipt, import uses current labels and pins only. The receipt does not authenticate the author. Inspect diagnostics on failure. Invalid selections or input can raise exceptions. No partial edit. Two example singers, 12 events, five labels, eight refusals. Both stems and mix matched for 112000 frames after recall. No commercial editor, language accuracy, listening or realtime verification.

## ja

ホストは時刻付き音素をシンガー固有の表記で保存し、合成前にIPAに戻せます。確認済みの音素表のハッシュを別途固定し、歌詞単位の全候補で言語が一致するときだけ一対一で変換します。保存時の照合記録を別に保管し、再読込時に receipt に渡します。空白だけの変更でも元バイトと違えば拒否します。省略時は現在の言語と表を使い、保存後の変更は検出しません。記録は作成者を認証しません。失敗時は diagnostics を確認します。不正な選択や入力は例外になる場合があります。部分変換は返しません。音源設定2種、12イベント、5言語ラベル、拒否8例を検証し、復元後の両声部とミックスが各112,000フレーム一致しました。市販エディター、発音の正確さ、聴感、実時間動作は未検証です。

## es

El host puede guardar eventos temporizados en la notación de la voz y recuperar IPA antes de sintetizar. Fije por separado las huellas de las tablas revisadas. Se exige un único idioma exacto por unidad y correspondencia biunívoca. Guarde el comprobante aparte. Al usar receipt se rechaza incluso un cambio de espacios. Sin él solo se usan etiquetas y tablas actuales. No autentica al autor. Consulte diagnostics si falla. Las entradas o selecciones inválidas pueden generar excepciones. No hay edición parcial. Se probaron dos voces, 12 eventos, cinco etiquetas y ocho rechazos. Ambas voces y la mezcla coincidieron durante 112000 muestras. Sin validación de editor comercial, pronunciación, escucha o tiempo real.

## zh

宿主可按歌手专用记号保存带时间的音素，并在合成前恢复 IPA。单独固定已审核表的摘要。每个歌词单元的全部候选必须具有相同语言标签，仅允许一一映射。另存导出记录，读回时传入 receipt，即使空格变化也会拒绝。省略时只按当前标签和表转换，不能发现保存后的变更。记录不能认证作者。失败时查看 diagnostics，输入或选择无效可能引发异常。不返回部分编辑。验证了两种音源配置、12 个事件、五种语言标签和八个拒绝案例。恢复后两个声部及混音的 112000 帧均一致。未验证商业编辑器、发音准确度、听感或实时运行。
