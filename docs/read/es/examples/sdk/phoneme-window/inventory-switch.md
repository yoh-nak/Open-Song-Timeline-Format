# switch_inventory · offline-inventory/1

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/inventory-switch.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/inventory-switch.md) [![Español](../../../../../images/nav/lang-es.svg)](inventory-switch.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/inventory-switch.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/inventory-switch.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Python](../../../../../../examples/sdk/phoneme-window/inventory_exchange.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_inventory_switch.py) · [--s-i-cycle-crest](s-i-cycle-crest.md) · [Resume](inventory-resume.md) · [Pins](inventory-exchange.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · 48 kHz mono s16le · 120 → 60 BPM · sí · /i/ @ 76500

```powershell
$env:PYTHONPATH = "sdk/python/src;examples/sdk/offline-singing"
python -B -X utf8 examples/sdk/phoneme-window/check_inventory_switch.py build/inventory-switch-demo
```

`switch_inventory(exported, previous, selected, *, receipt) -> (bytes | None, dict)`

```text
previous = (old_tables, old_singer_bindings, old_pins)
selected = (new_tables, new_singer_bindings, new_pins)
data, audit = switch_inventory(exported, previous, selected, receipt=receipt)
if data is not None:
    ipa, check = exchange(data, *selected, to_ipa=True, receipt=audit["receipt"])
```

| WAV · lead RMS 2000 | singer | /s/ ms | 0–2 ms dB | 2–6 ms dB | 6–12 ms dB | 12–24 ms dB | 24–40 ms dB |
|---|---|---:|---:|---:|---:|---:|---:|
| short-old.wav | extended | 125 | −13.092 | −4.977 | −1.224 | −0.049 | +0.243 |
| long-old.wav | extended | 218.75 | −13.087 | −3.536 | −0.654 | +0.371 | +0.260 |
| short-new.wav | compact-wide | 125 | −12.018 | −4.564 | −0.915 | +0.009 | +0.199 |
| long-new.wav | compact-wide | 218.75 | −12.354 | −3.501 | −0.826 | +0.390 | +0.217 |

## en

Use a new directory. Recall the old export through IPA before switching tables. Keep the new receipt and use the selected commands for synthesis. changedVoices compares inventory pins. A stale source receipt or missing target /i/ returned no export. Inspect stage and diagnostics. Invalid arguments may raise ValueError. For both timings only the lead was synthesized again. Both stems, checkpoints and mix matched fresh rendering. The table compares raw /i/ levels with 40–80 ms of that vowel. Preview gain is applied separately. No listening, commercial host, language accuracy or realtime tests.

## ja

新しい出力先を使います。旧音源の表記を照合記録とともにIPAへ戻し、新音源用に変換します。新しい記録を保存し、合成には切り替え先のコマンドを使います。changedVoices は音素表のハッシュの差です。古い記録と切り替え先の /i/ 欠落では出力を返しません。stage と diagnostics を確認します。入力不正は ValueError になる場合があります。子音の長短とも主声部だけを再合成し、両声部、再開用状態、ミックスが全体合成と一致しました。表は元の母音 /i/ の開始後40～80ミリ秒を基準にした相対レベルです。試聴用の音量調整は別に行いました。聴感、市販ホスト、言語ごとの発音精度、実時間動作は未検証です。

## es

Use una carpeta nueva. Recupere IPA con la tabla y el comprobante anteriores. Guarde el nuevo comprobante y utilice los comandos de la nueva voz. changedVoices compara huellas de tablas. Un comprobante obsoleto o la falta de /i/ impidieron la exportación. Consulte stage y diagnostics. Argumentos inválidos pueden generar ValueError. Solo se sintetizó de nuevo la voz principal en ambos casos. Voces, estados y mezcla coincidieron con la síntesis completa. La referencia de nivel es el tramo 40–80 ms de /i/ sin normalizar. Las copias de escucha se ajustan aparte. Sin pruebas de escucha, host comercial, pronunciación ni tiempo real.

## zh

使用新目录。先凭原记录和原音素表恢复 IPA，再切换到新表。保存新记录并用新音源命令合成。changedVoices 比较音素表摘要。旧记录过期或目标表缺少 /i/ 时不返回导出数据。请检查 stage 和 diagnostics。无效参数可能引发 ValueError。两种时长均只重新合成主声部。两声部、恢复状态和混音均与完整合成一致。表中为原始 /i/ 相对其开始后 40–80 毫秒的电平。试听副本单独调整音量。未验证听感、商业宿主、各语言发音准确度或实时运行。
