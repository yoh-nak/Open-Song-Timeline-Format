# OSTF 6.0.0 · offline-singing/0.2 · --phrase-v4

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · Machine-assisted translations

[Engine](continuous.py) · [Example](check_phrase_v4.py) · [v3](phrase-v3.md) · [Curves](connected-lines.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
py -3 examples/sdk/offline-singing/check_phrase_v4.py nasal-lines
```

| A | B |
|---|---|
| `--phrase-v3 --vowel-arrival --curved-oi-level --falling-n` | `--phrase-v4` |

| lead · 8 ms RMS range (dB) | extended A → B | compact A → B |
|---|---:|---:|
| なみのね · /o n e/ | 7.518 → 6.230 | 7.025 → 5.794 |
| あの青 · /a n o/ | 5.994 → 5.446 | 6.100 → 5.550 |

## ja

新しい出力先を指定します。B は A の設定に、下降する /n/ の低い共鳴を基本周波数に近づける処理を加えます。出発音が MIDI 67 を超え74未満のときに作用し、両端では徐々に弱まります。スコアの発音や音程指定は維持します。従来の指定は引き続き使用できます。

`extended-ne.wav` は「ね」の前後、`extended-mix.wav` は日西混在の3行です。RMSを合わせた A、0.5秒の無音、B の順です。表は /n/ の前後12 msを含む区間で、2 ms刻みの8 ms RMSの最大値と最小値の差です。両設定で主声の声門パルス位相と下声のPCMが一致しました。聴感、歌詞の聞き取りやすさ、実時間処理は未評価です。

## en

Use a fresh directory. B adds a shift of the lowest descending /n/ resonance toward the fundamental to A, fading at the edges of the open MIDI range 67–74 for the departure pitch. Existing controls, pronunciation and authored pitch remain available.

Play `extended-ne.wav` for the excerpt or `extended-mix.wav` for the three Japanese/Spanish lines. RMS-matched A and B have a 0.5 s gap. The table measures the range of 8 ms RMS levels every 2 ms across /n/ and 12 ms on each side. Lead glottal phase and lower PCM stayed identical in both assignments. Listening, intelligibility and real-time operation remain untested.

## es

Use una carpeta nueva. B añade a A un ajuste de la resonancia más baja de /n/ descendente hacia la frecuencia fundamental. Se atenúa en los extremos del intervalo abierto MIDI 67–74 de la nota de partida. Se conservan los controles anteriores, la pronunciación y el tono escrito.

Escuche `extended-ne.wav` para el fragmento o `extended-mix.wav` para las tres frases en japonés y español. A y B tienen RMS igualado y 0,5 s de silencio entre ambas. La tabla mide el rango de RMS de 8 ms cada 2 ms en /n/ y 12 ms a cada lado. La fase glotal principal y el PCM inferior permanecieron idénticos en ambas asignaciones. Faltan escucha, inteligibilidad y tiempo real.

## zh

使用新目录。B 在 A 的基础上使下行 /n/ 的最低共振峰靠近基频。起始音高在 MIDI 67 与 74 之间时生效，在两端逐渐减弱。保留原有选项、发音和音高标记。

`extended-ne.wav` 为片段，`extended-mix.wav` 为日语和西班牙语混合的三行歌词。A 和 B 已匹配 RMS，中间静音 0.5 秒。表中为 /n/ 及前后各 12 ms 的电平极差，采用 8 ms RMS 窗，步长 2 ms。两种配置下主声部声门脉冲相位和低声部 PCM 均保持一致。听感、歌词清晰度和实时处理尚未验证。
