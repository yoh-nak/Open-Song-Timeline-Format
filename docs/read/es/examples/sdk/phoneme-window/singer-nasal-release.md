# Registered singer selection · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/singer-nasal-release.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/singer-nasal-release.md) [![Español](../../../../../images/nav/lang-es.svg)](singer-nasal-release.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/singer-nasal-release.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/singer-nasal-release.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Host](../../../../../../examples/sdk/offline-singing/bank_route.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_singer_nasal_release.py) · [reviewSha256](singer-pitch-review.md) · [formant-bank/1](formant-bank.md) · [Pitch](nasal-release-pitch.md)

Machine-assisted translations · 機械翻訳補助 · Traducción asistida · 机器辅助翻译

Windows x64 · CPython 3.12.14 · 48 kHz · mono s16le · [23040,272640)  
`mixed.ostf` · ja / en / es · IPA → X-SAMPA → IPA · 21 notes × 2 · 125 → 60 BPM  
`registered_bank_route(requested, registry) -> (command, binding)` · `ValueError`  
`requested` = `offline-singer/1` · `registry` = {SHA-256: local path} · `model=None`

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B examples/sdk/phoneme-window/check_singer_nasal_release.py build/singer-nasal-demo
```

Python · cwd `examples/sdk/phoneme-window` · PYTHONPATH = absolute `sdk/python/src`

```python
from check_singer_nasal_release import BANK, PIN, bank_selection, registered_bank_route
requested = bank_selection()
command, binding = registered_bank_route(requested, {PIN: BANK})
assert binding == requested and binding["singer"]["id"] == "alto.demo"
```

`comparison.json` · median absolute pitch error (cent) · nasal end −8 ms · 12 ms Hann · correlation ≥0.90  
`<singer>-blend/matched.wav` · RMS 2200 · `switch-<singer>/mix.wav` · original gain

| singer | sweep n / 20 | blend n / 20 | paired median · sweep → blend | improved / paired | blend max |
|---|---:|---:|---:|---:|---:|
| extended | 16 | 20 | 20.19 → 2.01 | 15 / 16 | 8.41 |
| compact-wide | 16 | 20 | 36.71 → 1.89 | 15 / 16 | 8.36 |
| alto.demo | 15 | 20 | 16.04 → 1.58 | 15 / 15 | 9.09 |

## en

Restore a file-backed lead from its saved identity. The host supplies the digest-to-path registry. The score cannot select a path or command. The example checks the complete binding against the local file before returning a command. Missing or altered files and identity mismatches stop selection. The original bank_route remains available. Three lead switches reused the lower voice and matched fresh IPA stems and mixes. Only comparable pairs enter the median. All routes use the same reference engine and explicit phonemes. No automatic pronunciation, listening test, external DAW or realtime evidence.

## ja

外部ソフトが保存したシンガー指定から主声部の声フォントを再選択します。ハッシュとファイルの対応はホストが管理し、スコアにパスや実行コマンドを指定させません。ローカルファイルから取得したシンガーと音源の全識別情報が一致したときだけコマンドを返します。音源の欠落・変更や識別情報の不一致はエラーです。従来の bank_route も使えます。主声部を3回切り替えて下声を再利用し、各回ともIPAから全体合成した両声部・ミックスと一致しました。中央値は両方式で測れた箇所のみです。同じ参照エンジンと明示した音素を使い、自動発音・聴感・実DAW・リアルタイム処理は未検証です。

## es

El anfitrión recupera la voz principal guardada mediante un registro local de huellas y rutas. El archivo musical no elige rutas ni comandos. Se verifica toda la identidad antes de devolver el comando. Si falta el archivo, cambia su contenido o no coincide la identidad, se devuelve un error. Se conserva bank_route. Los tres cambios reutilizaron la voz inferior y coincidieron con las pistas y mezclas completas desde IPA. Las medianas solo incluyen pares medibles. Mismo motor de referencia y fonemas explícitos. Sin validación de pronunciación automática, escucha, DAW externo ni tiempo real.

## zh

宿主根据保存的歌手标识和本地哈希路径表恢复主声部音源。歌曲文件不能指定路径或命令。核对本地文件中的全部身份信息后才返回命令。文件缺失、内容变化或身份不符均报错。保留原有 bank_route。三次切换主声部均复用低声部，分轨和混音与 IPA 完整合成一致。中位数仅计算双方均可测的位置。使用同一参考引擎和显式音素，未验证自动发音、听感、外部 DAW 或实时处理。
