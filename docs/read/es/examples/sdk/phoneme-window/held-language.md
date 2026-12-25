# ipa-choice/3 · offline-selection/1 · offline-pitch-plan/1

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/held-language.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/held-language.md) [![Español](../../../../../images/nav/lang-es.svg)](held-language.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/held-language.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/held-language.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Host](../../../../../../examples/sdk/phoneme-window/xsampa_host.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_held_language.py) · [Node](../../../../../../examples/sdk/phoneme-window/read_held_language.mjs) · [Selection](language-offers.md) · [Pitch](pitch-reader.md) · [+1350 / −1375 cents](held-offset-slide.md)

Machine-assisted translations · 機械翻訳補助 · Traducción asistida · 机器辅助翻译

`xsampa_host.render(..., ipa_choices=None, pitch_plan=False, apply_ipa=None) → (reports, audit)`

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B examples/sdk/phoneme-window/check_held_language.py build/held-demo
node examples/sdk/phoneme-window/read_held_language.mjs build/held-demo
```

```python
from pathlib import Path
from tempfile import TemporaryDirectory
from check_held_language import fixture, negotiate, render

source, options = fixture()
with TemporaryDirectory() as tmp:
    try:
        render(source, Path(tmp)/"dry", inspect_only=True, **options)
    except negotiate.SingerLanguageError as exc:
        links = exc.notation["eventLinks"]["voice.lead"]
        assert [x["symbolIndex"] for x in links] == [0, 1, 1, 1]
        assert exc.voices[0]["phonemeIssues"][0]["alternatives"] == [["s", "a"]]
    else:
        raise AssertionError("expected a blocked vowel")
```

Windows x64 · CPython 3.12.14 · Node 24.19.0 · 48 kHz mono s16le · 120 → 60 BPM · [21000, 156480)

| eventId | symbolIndex | frames | MIDI | cents | /a/ Hz |
|---|---:|---|---:|---:|---:|
| attack | 0 | [21000, 24000) | 62 | — | — |
| held.0 | 1 | [24000, 60000) | 62 | 0 | 293.67 |
| held.1 | 1 | [60000, 108000) | 65 | +50 | 359.46 |
| held.2 | 1 | [108000, 156000) | 69 | −25 | 433.69 |

| /a/ frame | RMS −10 ms | RMS +10 ms | Δ sample | max nearby Δ |
|---:|---:|---:|---:|---:|
| 60000 | 8171 | 8423 | 396 | 2043 |
| 108000 | 5771 | 5677 | 139 | 2130 |

`original-matched.wav` /ɑ/ · `selected-matched.wav` /a/ · RMS 2200

## en

For one syllable over three notes pass shared UTF-8 JSON bytes via ipa_choices. Do not combine with voice_choices. Set pitch_plan=True to retain timingChanges and eventLinks even on SingerLanguageError. Five source events become four. Each replacement references the whole sourceEventIds span and its zero-based selected symbolIndex. Single-source fields sourceNoteId, alphabet and symbol are null. The consonant starts 3000 frames early. The test explicitly accepts /a/ for all three notes. The lead was fully rendered, the lower reused, and both stems and mix matched a fresh render. Node checks this fixture only and rejected six corruptions. Measurements use raw PCM, 100 ms pitch windows and 10 ms on each side of each join. No listening, real DAW, pronunciation quality or realtime test.

## ja

1音節を3音に割り当てるには、共通の発音指定をUTF-8のJSONバイト列で ipa_choices に渡します。voice_choices との併用はできません。pitch_plan=True なら SingerLanguageError の場合も timingChanges と eventLinks を確認できます。元の5イベントを4イベントに組み替え、各イベントに元の区間全体の sourceEventIds と選択した音素の位置 symbolIndex（0始まり）を記録します。単一の出典を示す sourceNoteId、alphabet、symbol は null です。子音は3000フレーム先行し、明示的に選択した /a/ が3音に続きます。主声部を全体合成し下声を再利用した結果、両声部とミックスが新規合成と一致しました。この試験専用のNode受信例は改変6件を拒否しました。表は音量調整前のPCMで音程を100 ms、接続の前後を各10 ms測定した結果です。試聴、実DAW、発音品質、実時間処理は未検証です。

## es

Para una sílaba sobre tres notas entregue JSON UTF-8 en bytes mediante ipa_choices, sin voice_choices. Con pitch_plan=True se conservan timingChanges y eventLinks incluso en SingerLanguageError. Cinco eventos pasan a cuatro. Cada evento nuevo contiene todos los sourceEventIds del tramo y un symbolIndex desde cero. sourceNoteId, alphabet y symbol quedan en null. La consonante se anticipa 3000 muestras. La selección explícita de /a/ abarca tres notas. Se sintetizó la voz principal y se reutilizó la inferior. Ambas voces y la mezcla coincidieron con el render completo. El lector Node específico rechazó seis alteraciones. PCM sin nivelar, tono en 100 ms y uniones en 10 ms a cada lado. Sin escucha, DAW, evaluación lingüística ni tiempo real.

## zh

一个音节跨三个音符时，通过 ipa_choices 传入 UTF-8 JSON 字节，不可同时使用 voice_choices。启用 pitch_plan=True 后，即使出现 SingerLanguageError 也可读取 timingChanges 和 eventLinks。五个原事件重新划分为四个，每个新事件保留整个区间的 sourceEventIds 和从零开始的 symbolIndex。sourceNoteId、alphabet 和 symbol 均为 null。辅音提前3000帧，明确选择的 /a/ 延续三个音符。主声部重新合成，低声部复用，两个声部和混音均与全量合成一致。专用 Node 接收例拒绝了六项篡改。表中使用调平前的 PCM，音高窗口100毫秒，连接点两侧各10毫秒。未验证听感、实际DAW、发音质量或实时处理。
