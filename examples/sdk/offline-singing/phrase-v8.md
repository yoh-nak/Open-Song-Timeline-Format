# OSTF 6.0.0 · offline-singing/0.2 · --phrase-v8

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · Machine-assisted translations

[Engine](continuous.py) · [Score generator and test](check_phrase_v8.py) · [IPA choices](wind_song.py) · [Host](negotiate.py) · [v7](phrase-v7.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
py -3 examples/sdk/offline-singing/check_phrase_v8.py duet-v8
py -3 examples/sdk/offline-singing/check_phrase_v8.py duet-v8 --verify
```

A = `connected_singer(profile) + --phrase-v7` · B = `connected_singer(profile) + --phrase-v8`

```text
--phrase-v7 --short-vowels --brief-overlap --vowel-core --brief-nucleus
--vowel-rise --vowel-portamento --portamento-balance --fricative-z
--z-blend --z-slide --z-entry --z-opening --z-curve --z-anticipation
```

| 48 kHz · frame | 386400 | 389280 | 429000 | 429600 |
|---|---:|---:|---:|---:|
| extended IPA | y | ɛ | z | i |
| compact IPA | u | e | z | i |
| A max cents/frame | → | 0.750 | → | 700 |
| B max cents/frame | → | 0.3125 | → | 0.912 |

## ja

日仏混在の18音を変奏付きで繰り返し、各声部に36音を配置した。上の表は2回目の「tu es」と「musique」で測った声帯音源の最大隣接音程差。/z/ はノートより600フレーム先行する。両声部のPCMは21600フレームから始まり、本体444000フレームに余韻480フレームが続く。

`wind.ostf` の音量を揃えた比較は `duet-ab.wav` と配役交換版 `duet-swap-ab.wav`。A、0.5秒の無音、Bの順。compact はスコアに記した代替発音を使う。選択なしでは18件の未対応音素を診断する。`edit.ostf` は上声の2回目の「es」を2半音上げる。上声を331680フレームから再合成し、下声を再利用した結果は全体合成と一致した。試聴、他言語、外部製品、リアルタイム処理は未検証。

## en

Each voice repeats an 18-note Japanese/French phrase with variations. The table measures adjacent source pitch steps in the second “tu es” and “musique”. /z/ leads its note by 600 frames. Both stems start at frame 21600 with 444000 body frames and a 480-frame tail.

The two level-matched files above play A, 0.5 s silence and B with opposite casting. Without the authored alternatives, compact reports 18 unsupported events. Raising the second lead “es” by two semitones and resuming at frame 331680 with the lower voice reused matched a fresh render. Listening, other languages, external products and realtime processing remain untested.

## es

Cada voz repite con variaciones una frase de 18 notas en japonés y francés. La tabla mide los saltos de tono de la fuente en la segunda aparición de «tu es» y «musique». La /z/ se adelanta 600 muestras. Las dos voces comienzan en la muestra 21600 y duran 444000 muestras más 480 de cola.

Los archivos con ambos repartos reproducen A, 0,5 s de silencio y B con niveles igualados. Sin alternativas escritas, compact señala 18 eventos no admitidos. Al subir dos semitonos el segundo «es» de la voz principal, reanudar desde 331680 y reutilizar la voz inferior se obtuvo el mismo resultado que al sintetizar todo. Sin evaluación auditiva ni pruebas con otros idiomas, productos externos o en tiempo real.

## zh

每个声部将 18 个音符的日法混合乐句变奏重复一次。表格列出第二次唱到“tu es”和“musique”时声源音高的最大相邻变化。/z/ 比音符提前 600 帧。两声部均从第 21600 帧开始，主体 444000 帧，尾音 480 帧。

两种歌手分配的音量匹配文件均按 A、静音 0.5 秒、B 播放。未选择预写的替代发音时，compact 报告 18 个不支持的事件。将主声部第二个“es”升高两个半音，从第 331680 帧恢复合成并复用低声部，结果与完整合成一致。尚未听评，也未测试其他语言、外部产品或实时处理。
