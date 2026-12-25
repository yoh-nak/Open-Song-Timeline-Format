# Delayed vowel attacks · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/delayed-attack.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/delayed-attack.md) [![Español](../../../../../images/nav/lang-es.svg)](delayed-attack.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/delayed-attack.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/delayed-attack.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Python](../../../../../../examples/sdk/phoneme-window/check_delayed_attack.py) · [--bent-nasal-body](bent-nasal-body.md) · [Node.js](../../../../../../examples/sdk/phoneme-window/receive_delayed_attack.mjs) · [--keep-vowel-attack](curved-attack.md)

Machine-assisted translations · 機械翻訳補助 · Traducción asistida · 机器辅助翻译

Windows x64 · CPython 3.12.14 · Node.js 24.19.0 · すえのあみ · PPQ 960 · 125 → 60 BPM @ tick 1088  
`ipa.ostf` → `ipa/` · `xsampa.ostf` → `xsampa/` · + `move.json` → `edited/`  
`0.wav` + `1.wav` → `mix.wav` · mono s16le · 48000 Hz · [22848, 47392) · 24544 frames

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B examples/sdk/phoneme-window/check_delayed_attack.py build/attack-host-demo
node examples/sdk/phoneme-window/receive_delayed_attack.mjs build/attack-host-demo
```

| IPA | note · frame | consonant · frames | vowel · frame | first cents |
|---|---:|---|---:|---:|
| s ɯ | 23040 | [22848, 23232) | 23232 | −37.5 |
| n o | 27712 | [27412, 28012) | 28012 | −31.25 |
| n o · edited lead | 27712 | [27412, 28212) | 28212 | −18.75 |
| m i | 32512 | [32112, 32912) | 32912 | −47.2222 |

## en

Use a new output directory. Direct IPA and X-SAMPA through the adapter shared the same reference engine. Both stems and the mix matched byte for byte. All six consonants matched the uncorrected audio, while four delayed short vowels changed. Moving only the lead /n/ release from tick 1126 to 1130 rendered part of that voice and reused the lower voice. All three WAVs matched a fresh render of hand-edited IPA. Node independently checked 32 event intervals and pitch endpoints against the score and edit. The curve stays anchored to the note. The last sample is at end minus one. No independent engine, DAW, listening or realtime test.

## ja

出力先は新しいディレクトリを指定します。IPA直入力とX-SAMPA変換で同じ参照エンジンを使い、両声部とミックスがバイト単位で一致しました。子音6件は未補正と一致し、遅れて始まる短い母音4件で補正が効きました。主声部の /n/ の終端を1126から1130ティックに移すと、主声部だけを部分合成し、下声を再利用しました。手動でIPAを編集した全体合成とWAV全3本が一致しました。Node.jsは編集前後計32件の音素時刻とピッチの両端をスコアと編集指示から独立に照合しました。ピッチの起点はノート開始で、終端の評価位置は終了の1フレーム前です。別エンジン、実DAW、聴感、リアルタイム処理は未検証です。

## es

Use una carpeta nueva. La entrada IPA directa y la conversión X-SAMPA usaron el mismo motor. Las dos voces y la mezcla coincidieron byte a byte. Se conservaron seis consonantes y cambiaron cuatro vocales breves retrasadas. Al mover el final de /n/ de 1126 a 1130 pulsos en la voz principal, se regeneró parte de esa voz y se reutilizó la inferior. Los tres WAV coincidieron con la síntesis completa del IPA editado a mano. Node verificó por separado 32 intervalos y extremos de tono. La curva parte de la nota y se evalúa hasta la última muestra incluida. Sin prueba auditiva, otro motor, DAW ni tiempo real.

## zh

请使用新目录。IPA 直传与 X-SAMPA 转换使用同一参考引擎，两声部与混音逐字节一致。6个辅音保持不变，4个延迟起音的短元音得到处理。主声部 /n/ 的结束位置从1126移至1130 tick，仅重算部分主声部并复用低声部。三个 WAV 均与手动编辑 IPA 后的完整合成一致。Node 独立核对了编辑前后共32个音素区间及音高端点。曲线从音符开始，末值取结束前一帧。未验证其他引擎、实际 DAW、听感或实时处理。
