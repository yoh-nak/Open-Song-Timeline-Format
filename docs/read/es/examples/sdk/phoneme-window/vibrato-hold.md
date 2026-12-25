# --score-vibrato-level · +score-vib/4

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/vibrato-hold.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/vibrato-hold.md) [![Español](../../../../../images/nav/lang-es.svg)](vibrato-hold.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/vibrato-hold.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/vibrato-hold.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Test](../../../../../../examples/sdk/phoneme-window/check_vibrato_hold.py) · [15–25 ms](hold-edge.md) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [4 → 6 Hz](vowel-motion.md) · [Node](pitch-reader.md)

Machine-assisted translations · 機械翻訳補助 · Traducción asistida · 机器辅助翻译

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B examples/sdk/phoneme-window/check_vibrato_hold.py build/hold-demo
```

Windows x64 · CPython 3.12.14 · Node 24.19.0 · 48000 Hz · mono s16le  
`holds.json` · /i/ MIDI 79 · /ɯ/ MIDI 79 · /e/ MIDI 84 · ±30 cents

```text
sí · /i/ · MIDI 79 · song frames
108000                  129600    132000 133200                  156000
  │                        ├─ +30 ──┤                              │
  │                        ├─── +30 ─────┤                         │
  0                      450 ms   500 ms 525 ms                 1000 ms
```

| Raw PCM · changed frames | /i/ | /ɯ/ | /e/ |
|---|---:|---:|---:|
| 80 ms holds + 20 ms slides | 0 | 0 | 0 |
| 80 ms · 2 cents/s + 20 ms slides | 0 | 0 | 0 |
| 50 ms hold only | 0 | 0 | 0 |
| Entire vowel including 50 ms hold | 21027 | 13663 | 12452 |
| Continuous triangle | 32318 | 23219 | 21963 |

[10–30 cents/s](hold-slope.md)

## en

Use a new directory. Keep /1, /2, /3 and /4 PCM caches separate. The optional receiver splits its analysis at a continuous stretch of at least 25 ms with absolute slope ≤10 cents/s, even across extra linear points. Only the gain analysis is split. The 50 ms hold matched all 2400 raw samples. Extending it to 75 ms produced an incremental lead and reused lower stem. Both and the mix matched a fresh render. Compare off-matched.wav and on-matched.wav at RMS 2200 before the edit. The table uses raw samples before matching. Faster ornaments may still trigger correction. No listening, DAW or realtime test.

## ja

出力先は新規フォルダーを指定し、/1・/2・/3・/4 のPCMキャッシュは分けます。音程の変化速度が絶対値で毎秒10セント以下の状態が25ミリ秒以上続くと、音量補正の判定区間を分けます。途中に制御点が追加されても継続時間を合算し、スコアの音程点は維持します。50ミリ秒の保持部分は未調整PCMの全2,400フレームが補正なしと一致しました。75ミリ秒に延ばすと主旋律だけが差分合成され、下声は再利用されました。両声部とミックスは全体合成と一致しました。比較用の off-matched.wav と on-matched.wav は編集前の音声を RMS 2200 に揃えています。表は音量を揃える前の比較です。短い反復装飾音には補正が働く場合があります。聴感、DAW、実時間処理は未検証です。

## es

Use una carpeta nueva y separe la caché PCM de /1, /2, /3 y /4. Si la pendiente absoluta no supera 10 cents/s durante al menos 25 ms, se separa el análisis de ganancia incluso con puntos intermedios. Se conservan los puntos de tono. En los 50 ms sostenidos coincidieron las 2400 muestras originales. Al prolongarlos a 75 ms solo se recalculó parte de la voz principal. Ambas voces y la mezcla coincidieron con la síntesis completa. Compare off-matched.wav y on-matched.wav a RMS 2200 antes de la edición. La tabla usa PCM sin ajustar. Los adornos rápidos aún pueden activar la corrección. Sin escucha, DAW ni tiempo real.

## zh

使用新目录，分开保存 /1、/2、/3 和 /4 的 PCM 缓存。音高斜率绝对值不超过每秒10音分且持续至少25毫秒时，即使中间有控制点也会分开分析增益，原音高点不变。保持50毫秒的2400帧原始样本全部一致。延长到75毫秒后仅局部重算主声部并复用下声部，两轨和混音均与完整合成一致。off-matched.wav 和 on-matched.wav 为编辑前的音频，RMS 为2200。表中比较调平前的 PCM。快速重复装饰音仍可能触发调整。未验证听感、DAW 或实时处理。
