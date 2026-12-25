# /s/ · 5 Hz · glottal-formants-file-sair-bend/3

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/s-turn.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/s-turn.md) [![Español](../../../../../images/nav/lang-es.svg)](s-turn.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/s-turn.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/s-turn.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_s_turn.py) · [4 → 6 Hz](vowel-motion.md) · [--s-bend-level](s-bend.md) · [Node](pitch-reader.md)

Machine-assisted translations · 機械翻訳補助 · Traducción asistida · 机器辅助翻译

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B examples/sdk/phoneme-window/check_s_turn.py build/turn-demo
```

Windows x64 · CPython 3.12.14 · Node 24.19.0 · mono s16le 48000 Hz · [12000,252480)  
`levels.json` · a i u e o ɯ ɑ y ɛ × 2 × 5 · MIDI 79 · turn − onset ∈ {−1,0,1,576,1152} frames  
Δ dB = 20 log₁₀(RMS[4,24) / RMS[50,80)) · ms

```text
duet.ostf · sí · MIDI 60 · 60 BPM · 5 × 200 ms
ms       0    25    50    75   100   125   150   175   200
cents    0   +14   +20   +14     0   −14   −20   −14     0
/i/      ├────────────────────────────────────────────────
+25 ms         ├──────────────────────────────────────────
```

| /i/ | off | on |
|---|---:|---:|
| Δ dB · MIDI 60 | +2.202 | +1.789 |
| Δ dB · MIDI 79 | −0.756 | −0.756 |
| MIDI 60 · 50 ms · estimated cents | +18.08 | +18.10 |
| MIDI 60 · 150 ms · estimated cents | −18.07 | −18.07 |

## en

Use a new directory. The same flags now select /3. Keep PCM caches separate by engine ID. Sum upward and downward pitch travel separately over the first 80 ms. The smaller sum fades the gain correction from full at 0 to zero at 24 cents. All 90 cases matched after inserting a collinear point and resuming at the vowel. Shifting the turn one frame either way changed Δ dB by at most 0.00213 dB. The duet uses an authored linear curve. Node checked targets before and after the 25 ms delay. The delayed stems and mix matched full synthesis. Compare off-matched.wav and on-matched.wav at RMS 2200 without the delay. The 30 ms pitch estimates near the expected period do not measure instantaneous peaks or rule out octave errors. No listening, DAW or realtime test.

## ja

新しい出力先を指定します。従来のオプションでエンジンIDは /3 になります。PCMキャッシュはIDごとに分けます。冒頭80ミリ秒で上昇量と下降量を別々に合計し、小さい方が0から24セントに増えるにつれて補正を徐々に弱め、24セントで止めます。90例すべてで同一直線上に点を加えても波形と再開状態が一致し、母音からの再合成も一致しました。折り返しを母音開始から前後1フレームずらしたとき、Δ dBの変動は最大約0.00213 dBです。二声例のビブラートはスコアに折れ線で記録しています。Node受信例で母音を25ミリ秒遅らせる前後の音程指示を確認し、編集後の両声部とミックスは全体合成と一致しました。比較用の off-matched.wav と on-matched.wav は時刻編集前で RMS 2200 です。30ミリ秒の想定周期付近の推定値から瞬間的なピークやオクターブ誤りは判定できません。聴感、DAW、実時間処理は未検証です。

## es

Use una carpeta nueva. Las mismas opciones seleccionan /3. Separe las cachés por motor. Durante los primeros 80 ms se suman ascensos y descensos por separado. El menor recorrido reduce el ajuste desde pleno a cero entre 0 y 24 cents. En 90 casos coincidieron las subdivisiones y las reanudaciones. Al mover el giro un cuadro desde el inicio, Δ dB varió como máximo 0,00213 dB. Node comprobó el vibrato lineal por tramos antes y después del retraso de 25 ms. Ambas pistas y la mezcla editadas coincidieron con la síntesis completa. Compare off-matched.wav y on-matched.wav a RMS 2200 sin retraso. Las estimaciones locales de 30 ms no indican picos instantáneos ni descartan octavas erróneas. Sin escucha, DAW ni tiempo real.

## zh

使用新目录。相同选项现在选择 /3，按引擎标识分开缓存。在前80毫秒分别累加上行和下行音分，较小值从0增至24音分时，调整逐渐减弱至零。90例中共线插点及元音恢复均一致。转折点相对起音前后移动一帧时，Δ dB 最大变化约0.00213 dB。双声部示例用分段线性曲线记录颤音。Node 检查了元音延迟25毫秒前后的音高目标，延迟后的两声部及混音均与全量合成一致。off-matched.wav 和 on-matched.wav 未延时，RMS 为2200。30毫秒局部估计不能确定瞬时峰值或排除八度错误。未验证听感、DAW 或实时处理。
