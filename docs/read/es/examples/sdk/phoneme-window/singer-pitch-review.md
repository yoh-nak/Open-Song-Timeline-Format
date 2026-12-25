# Singer and pitch review · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/singer-pitch-review.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/singer-pitch-review.md) [![Español](../../../../../images/nav/lang-es.svg)](singer-pitch-review.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/singer-pitch-review.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/singer-pitch-review.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Host](../../../../../../examples/sdk/phoneme-window/xsampa_host.py) · [Python](../../../../../../examples/sdk/phoneme-window/check_singer_pitch_review.py) · [Node.js](../../../../../../examples/sdk/phoneme-window/receive_singer_pitch_review.mjs) · [Bank](singer-nasal-release.md) · [Pitch](pitch-edit.md)

Machine-assisted translations · 機械翻訳補助 · Traducción asistida · 机器辅助翻译

Windows x64 · CPython 3.12.14 · Node.js 24.19.0 · mono s16le · 48 kHz · [23040,272640)  
`xsampa_host.render(..., review=False, reviewed_sha256=None) -> (reports, audit)`  
`input.ostf` → `review.json` → `joint/mix.wav` · `edited.ostf` → `fresh/mix.wav`  
`extended` → `alto.demo` · 125 → 60 BPM · tick 3840 · −50 → +70 cents

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B examples/sdk/phoneme-window/check_singer_pitch_review.py build/singer-review-demo
node examples/sdk/phoneme-window/receive_singer_pitch_review.mjs build/singer-review-demo
```

Python · cwd `examples/sdk/phoneme-window` · PYTHONPATH = absolute `sdk/python/src`

```python
from pathlib import Path
from tempfile import TemporaryDirectory
from check_singer_pitch_review import fixture, route, render

raw, edit, _ = fixture()
opts = route("alto.demo", True)
with TemporaryDirectory() as tmp:
    dest = Path(tmp) / "take"
    plans, audit = render(raw, dest, **opts, pitch_edit=edit, inspect_only=True, review=True)
    assert not dest.exists()
    reports, actual = render(raw, dest, **opts, pitch_edit=edit,
                             reviewed_sha256=audit["reviewSha256"])
    assert actual == audit and (dest / "mix.wav").is_file()
```

| frame | event |
|---:|---|
| 81840 | partial restart · 5352 overlap frames verified |
| 90360 | /n/ · −37.5 ms |
| 92160 | note 6 · +70 cents |
| 92760 | /i/ |

## en

Use a new directory. To keep the take consistent with a DAW preview, store the returned reviewSha256 with the session. Pass it back unchanged with the same options except inspection and review. Both calls require explicit singer bindings. The host compares the original and projected score identities, negotiated jobs, decisions and mix before cache access or rendering. Seven stale variants raised ValueError, including a changed lower voice. On mismatch preview again. The digest is an opaque local consistency check, not a signature or a portable engine guarantee. Local commands and cache paths are outside its scope. Omitting both options retains the previous workflow. Switching singers rebuilt the lead. Pitch-only edits resumed it. Both reused the lower voice and matched fresh IPA output. Node independently checked 82 events and 249600 mix frames per take. One reference engine, no DAW, listening or realtime test.

## ja

新しい出力先を指定します。DAWで事前に確認した内容を保つには、確認時に返る reviewSha256 をセッションに保存します。合成時は確認用の inspect_only と review を外し、同じ設定と保存した値を渡します。どちらも声部別のシンガー指定が必要です。元スコアと変換後の識別情報、エンジンと合意した要求、発音などの選択結果、ミックス配置をキャッシュ参照・合成前に照合します。下声の変更を含む7条件で ValueError を確認しました。不一致なら再確認します。ハッシュはローカルの整合性確認用です。署名や別エンジンでの再現保証には使えず、実行コマンドやキャッシュのパスは対象外です。オプションを省くと従来どおりです。声の切り替えでは主声部を全合成し、ピッチだけの変更では部分合成しました。ともに下声を再利用してIPAからの全体合成と一致しました。Node.jsは各回82音素とミックス249600フレームを独立に照合しました。参照エンジン1種で、実DAW・聴感・リアルタイムは未検証です。

## es

Use una carpeta nueva. Guarde reviewSha256 en la sesión y devuélvalo con los mismos ajustes sin inspect_only ni review. Ambas llamadas requieren identificar las voces. Se comprueban el original, la proyección, las solicitudes negociadas, las decisiones y la mezcla antes de leer la caché o sintetizar. Siete cambios dieron ValueError. Repita la vista previa si hay diferencias. La huella solo comprueba la coherencia local. No firma ni cubre comandos o rutas de caché. Sin las opciones se mantiene el flujo anterior. El cambio de cantante regeneró la voz principal y el de tono permitió reanudarla. Ambos reutilizaron la inferior y coincidieron con IPA completo. Node verificó 82 eventos y 249600 muestras por toma. Un motor, sin DAW, escucha ni tiempo real.

## zh

使用新目录。会话保存预览返回的 reviewSha256，合成时去掉 inspect_only 和 review，保留其他设置并传回该值。两次调用都需要明确绑定歌手。在读取缓存或合成前比对原始与转换后的歌曲标识、协商请求、选择结果和混音位置。七种变更触发 ValueError，需要重新预览。摘要仅用于本地一致性检查，不提供签名，不涵盖命令和缓存路径。省略选项时保留原流程。更换歌手时重算主声部，仅修改音高时续算。两者均复用低声部，与完整 IPA 合成一致。Node 每次独立核对82个音素和249600个混音帧。仅一个参考引擎，未验证实际 DAW、听感或实时处理。
