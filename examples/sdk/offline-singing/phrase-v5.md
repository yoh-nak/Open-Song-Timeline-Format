# OSTF 6.0.0 · offline-singing/0.2 · --phrase-v5

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · Machine-assisted translations

[Engine](continuous.py) · [A/B](check_phrase_v5.py) · [v4](phrase-v4.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
py -3 examples/sdk/offline-singing/check_phrase_v5.py phrase-lines
```

| RMS-matched WAV · A → B | Options |
|---|---|
| A | `--phrase-v4 --nasal-body --ma-release --s-attack-balance --bent-s-attack --clarify-e --ei-level --tap-arrival --tap-approach` |
| B | `--phrase-v5` |

| extended · lead | vowel (ms) | B − A at 42% (dB) | B · PCM −40 ms (cents) |
|---|---:|---:|---:|
| oía · /a/ | 714 | +0.658 | −12.48 |
| そら · /a/ | 833 | +0.664 | −14.48 |
| 青 · /o/ | 909 | +0.642 | −19.63 |

## ja

「なみのね、oía」「no me iré、あのそら」「mi mano、あの青」の順に、`extended-lead.wav` で主旋律、`extended-full.wav` で二声を比較できます。前半が A、後半が B です。

B は A に、時間とともに変化するビブラートと長音の強弱を加えます。ノート全体を占める独立した母音では、400～600 ms の間で徐々に効果を強めます。語尾の音程は音の長さ、休符、曲末に応じて下げます。指定されたピッチカーブは維持します。`--vibrato-join` とは併用できません。表の音程は母音終了の 40 ms 前に PCM から指定音付近の周期を推定した値です。自然さは未評価です。

## en

Hear the melody in `extended-lead.wav` and both voices in `extended-full.wav`, A then B. B adds evolving vibrato and a swell to A. For separate vowels filling a note, their strength increases over durations of 400–600 ms. Release pitch depends on duration, rest and song ending. Written pitch curves remain intact. Incompatible with `--vibrato-join`. The table estimates pitch from local PCM periodicity near the score pitch 40 ms before vowel end. Naturalness remains unrated.

## es

Escuche la melodía en `extended-lead.wav` y las dos voces en `extended-full.wav`, primero A y luego B. B añade vibrato variable y un aumento gradual de intensidad. En vocales independientes que ocupan toda la nota, el efecto crece entre 400 y 600 ms de duración. El descenso tonal depende de la duración, la pausa y el final de la canción. Se conservan las curvas escritas. Es incompatible con `--vibrato-join`. La tabla estima el tono por la periodicidad local del PCM cerca de la nota, 40 ms antes del final de la vocal. Falta evaluar la naturalidad.

## zh

`extended-lead.wav` 为主旋律，`extended-full.wav` 为二声部，均先 A 后 B。B 增加随时间变化的颤音和长音强弱。对占满整个音符的独立元音，时长从 400 增至 600 毫秒时逐渐增强效果。收尾降调随时长、休止和全曲结尾变化。保留已写入的音高曲线。不能与 `--vibrato-join` 同用。表中音高是元音结束前 40 毫秒从 PCM 估算的目标音附近的周期所对应的音高偏差。自然度尚未评估。
