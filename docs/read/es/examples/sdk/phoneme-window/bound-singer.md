# offline-singer/1 · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/bound-singer.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/bound-singer.md) [![Español](../../../../../images/nav/lang-es.svg)](bound-singer.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/bound-singer.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/bound-singer.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Host](../../../../../../examples/sdk/phoneme-window/xsampa_host.py) · [ipaByLanguage](language-limits.md) · [Routes](../../../../../../examples/sdk/offline-singing/negotiate.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_bound_singer.py) · [formant-bank/1](formant-bank.md) · [Edits](joint-edit.md)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B examples/sdk/phoneme-window/check_bound_singer.py build/bound-singer-demo
```

`xsampa_host.render(source, dest, default, routes=None, *, ..., singer_bindings=None) → (reports, audit)`  
`negotiate.run(..., singer_bindings=None) → reports`  
`continuous.py --singer compact-wide --singer-binding`  
`capabilities.singerBinding` · `reports[i].singerBinding` · `audit.singerBindings[voiceId]`

```json
{
  "format": "offline-singer/1",
  "singer": {
    "id": "compact-wide",
    "version": "1",
    "sha256": "aa9a57a13a591f61721fcfebd46b63ff3e79673185d0143278dd56cd868c7769"
  },
  "model": null,
  "voicebank": null
}
```

```python
from pathlib import Path
from tempfile import TemporaryDirectory
from check_bound_singer import cast, fixture, render

source, changes = fixture()
selection = cast("compact-wide", lower="extended")
with TemporaryDirectory() as tmp:
    reports, audit = render(source, Path(tmp)/"preview", **selection,
                            **changes, inspect_only=True)
    assert audit["singerBindings"] == selection["singer_bindings"]
    print([(r["voiceId"], r["singerBinding"]["singer"]["id"]) for r in reports])
```

Windows x64 · CPython 3.12.14 · 48 kHz s16le · IPA + X-SAMPA · [12000, 252480)

| take | voice.lead | voice.lower | mix |
|---|---|---|---|
| original | extended · full | extended · full | 240480 |
| joint | compact-wide · full | extended · reused | 240480 |
| restore-time | compact-wide · partial [100560, 252480) | extended · reused | 240480 |
| restore-singer | extended · full | extended · reused | 240480 |

## en

A host chooses trusted commands and a matching identity for every voice. The example cast resolves local names to both. Bindings are optional. When supplied they must cover the exact voice set. Each resource uses nonempty string id and version plus a lowercase SHA-256 digest of its bytes. A null model or voicebank explicitly means no dependency. This engine hashes only its selected vowel table (sorted compact UTF-8 JSON), with no external resources. A declaration cannot prove what an engine actually loaded. Check assets independently. A mismatch raises SingerBindingError before synthesis and reuse. Its report contains code, voiceId and component. Unsupported phones are diagnosed separately. Eleven invalid selections were blocked. Three comparisons matched fresh PCM, checkpoints and mix. Compare extended-matched.wav and compact-wide-matched.wav at RMS 2200 with identical controls. No real voicebank, model, DAW, listening or realtime test.

## ja

ホストが声部ごとに信頼済みの実行コマンドと照合用の識別情報を選びます。例の cast はローカルの名前から両方を取得します。singer_bindings は省略可能です。指定時は全声部と過不足なく対応させます。各素材に空でない文字列の id・version と、素材のバイト列から求めた小文字の SHA-256 を指定します。model と voicebank の null は依存なしを意味します。参照エンジンは選択した母音表だけをキー順の空白なしUTF-8 JSONにして照合し、外部素材を使いません。申告だけでは実際の読み込みを証明できないため、素材はホスト側でも確認します。不一致時は合成・再利用前に SingerBindingError が発生し、report に code、voiceId、component が入ります。未対応音素は別に診断します。誤指定11件を拒否し、3通りの比較で全体合成のPCM・保存状態・ミックスが一致しました。extended-matched.wav と compact-wide-matched.wav は同じ歌唱指定でRMS 2200です。実声フォント、実モデル、実DAW、試聴、実時間処理は未検証です。

## es

El anfitrión elige comandos de confianza e identidades por voz. El ejemplo cast resuelve ambos a partir de nombres locales. Si se usa singer_bindings, debe cubrir exactamente todas las voces. Cada recurso lleva id y version como cadenas no vacías y el SHA-256 de sus bytes en minúsculas. Un model o voicebank nulo indica ausencia de dependencia. El motor solo calcula el hash de su tabla de vocales en JSON UTF-8 compacto con claves ordenadas. La declaración no demuestra qué cargó el motor. Verifique los recursos por separado. SingerBindingError detiene la síntesis y el reúso e informa code, voiceId y component en report. Los fonemas incompatibles se diagnostican aparte. Se rechazaron 11 selecciones y tres comparaciones reprodujeron PCM, estados y mezcla. Compare extended-matched.wav y compact-wide-matched.wav con los mismos controles a RMS 2200. Sin bancos reales, modelos, DAW, escucha ni tiempo real.

## zh

宿主为每个声部选择可信命令和对应的身份信息。示例 cast 通过本地名称解析两者。可选的 singer_bindings 必须准确覆盖所有声部。每项资源使用非空字符串 id、version 和资源字节的小写 SHA-256。model 或 voicebank 为 null 表示无依赖。参考引擎只对所选元音表按键排序并编码为紧凑 UTF-8 JSON 后计算摘要。声明不能证明实际加载的内容，宿主还需独立核验资源。不符时在合成和复用前抛出 SingerBindingError，report 含 code、voiceId、component。未支持的音素另行诊断。拒绝了 11 种错误选择，三次比较的 PCM、检查点和混音均与完整渲染一致。extended-matched.wav 和 compact-wide-matched.wav 使用相同控制，RMS 2200。未测试真实声库、模型、DAW、听感或实时处理。

Machine-assisted translations · 機械翻訳支援 · Traducción asistida · 机器辅助翻译
