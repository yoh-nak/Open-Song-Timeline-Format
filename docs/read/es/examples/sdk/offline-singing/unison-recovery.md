# OSTF 6.0.0 · offline-singing/0.2 · --recover-unison

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/unison-recovery.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/unison-recovery.md) [![Español](../../../../../images/nav/lang-es.svg)](unison-recovery.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/unison-recovery.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/unison-recovery.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · Machine-assisted translations

[Example](../../../../../../examples/sdk/offline-singing/check_unison_recovery.py) · [Preview](../../../../../../examples/sdk/offline-singing/duet_preview.py) · [Processing](../../../../../../examples/sdk/offline-singing/unison_balance.py) · [Short unison](short-unison.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
py -3 examples/sdk/offline-singing/check_unison_recovery.py recovery-demo
py -3 examples/sdk/offline-singing/duet_preview.py recovery-demo/new-swap --recover-unison
```

| 48 kHz · dB | new | new-swap |
|---|---:|---:|
| /i/ · oía | −4.559 → −0.084 | −14.196 → −0.959 |
| /o/ · そら | −2.848 → −0.458 | −8.742 → −0.963 |
| 3 lines · max RMS − min RMS | 1.151 → 0.800 | 1.242 → 0.875 |

`unison-recovery-preview/1` · `unison-recovery.json` · absolute [startFrame, endFrame) · leadWeight · marginFrames · beforeDb/afterDb · beforeBandDb/afterBandDb

| 5 ms · max change (dB) · symmetric → adaptive | new | new-swap |
|---|---:|---:|
| /i/ in | 1.542 → 1.507 | 2.858 → 2.851 |
| /i/ out | 1.688 → 0.994 | 2.765 → 1.548 |
| /o/ in | 6.867 → 6.736 | 5.038 → 5.024 |
| /o/ out | 1.022 → 0.983 | 1.909 → 1.909 |

## ja

補正の入りと終わりは別々に調整します。任意の記録項目 `edgeShapes` は開始側と終了側の順で、1 は従来のカーブです。第2表は15 msのHann窓を1 msずつ動かして測定した5 ms間の最大音量変化です。`new-swap-oia-edges.wav` は「oía」の抜粋、`new-swap-edges.wav` は二重唱全体です。どちらも従来の左右対称の補正と新しい補正を音量合わせして比較します。母音中央の波形は同一です。

「そら」の /s/ はそのままでも、声を重ねると「お」が弱くなる場合があります。検証済みの2声から、同じIPA母音・音高・時刻でピッチカーブのない単独の音素（100 ms以上300 ms未満）を探します。20 ms窓を10 msずつ動かし、持続的な打ち消しがある区間だけ主声の比率を20〜80%で試します。両端3 msは元のままです。中央のパワーが両声の独立したパワーの和に近づき、500、1500、3000 Hzの帯域ごとのずれの最大値が増えない候補を選びます。表の上2行は中央のパワー比をdBで示し、ミックスの除数2を補正しています。完全に相殺した中央区間は変更しません。

新しい出力先を指定してください。`new-swap-sora.wav` は抜粋、`new-swap-duet.wav` は全体で、音量を合わせた元のミックス、0.5秒の無音、補正後の順です。試聴用の `unison-recovery.wav` と判定JSONを別に書き出します。元の各声部と `mix.wav` は維持します。声の比率は局所的に変わります。聴感と実時間処理は未評価です。

## en

The two crossfades are selected independently. Optional `edgeShapes` lists entry and exit factors, with 1 retaining the original ramp. The second table shows maximum 5 ms changes measured with a 15 ms Hann window every 1 ms. Play `new-swap-oia-edges.wav` or `new-swap-edges.wav` for the excerpt or full duet. These matched comparisons play symmetric recovery first, then adaptive recovery. Central vowel PCM stays identical.

The /s/ stays intact while the following /o/ can cancel in a duet. From two verified stems, select single unbent IPA vowels of matching pitch and timing lasting 100 to under 300 ms. Test 20–80% lead weights only for persistent cancellation in 20 ms windows every 10 ms. Preserve 3 ms on both edges. Favor central power closer to the sum of independent stem powers without increasing the largest spectral deviation across 500, 1500 and 3000 Hz. The first two rows report this central ratio in dB after accounting for the mix divisor of two. Exact central nulls stay dry.

Use a fresh folder. Play `new-swap-sora.wav` or `new-swap-duet.wav` for matched original, 0.5 s silence and preview. The separate `unison-recovery.wav` and JSON leave the stems and `mix.wav` intact. Voice balance changes locally. Listening and real-time use remain untested.

## es

Las transiciones de entrada y salida se eligen por separado. El campo opcional `edgeShapes` contiene ambos factores en ese orden. El valor 1 conserva la curva original. La segunda tabla muestra el cambio máximo en 5 ms con ventana Hann de 15 ms cada 1 ms. En `new-swap-oia-edges.wav` y `new-swap-edges.wav` se comparan el ajuste simétrico y el adaptativo con RMS igualado. El PCM central se conserva.

La /s/ se conserva aunque la /o/ siguiente pueda cancelarse en el dúo. Se comparan vocales IPA individuales de igual tono y tiempo sin curva, de 100 a menos de 300 ms. Ante cancelación persistente (ventanas de 20 ms cada 10 ms) se prueba un peso principal del 20 al 80%, conservando 3 ms en cada extremo. Las dos primeras filas miden la potencia central frente a la suma de potencias individuales, compensando el divisor de dos. Se evita aumentar la mayor desviación de las bandas de 500, 1500 y 3000 Hz. No se altera una cancelación central completa.

Use una carpeta nueva. En `new-swap-sora.wav` y `new-swap-duet.wav` se oye el original y tras 0,5 s la prueba con RMS igualado. Se guardan `unison-recovery.wav` y JSON por separado. Se conservan las pistas y `mix.wav`. El equilibrio vocal cambia localmente. Escucha y tiempo real pendientes.

## zh

分别选择进入和退出时的淡变曲线。可选字段 `edgeShapes` 依次记录进入和退出系数，1 表示原曲线。第二表使用 15 ms Hann 窗、1 ms 步长测量 5 ms 内的最大电平变化。`new-swap-oia-edges.wav` 为片段，`new-swap-edges.wav` 为完整二重唱。先播放原对称补偿，再播放自适应补偿，两者 RMS 已匹配。元音中央 PCM 不变。

二重唱中 /s/ 保持原样，后面的 /o/ 可能相互抵消。仅处理两条验证音轨中音高、时间和 IPA 元音一致且无音高曲线的单个音素，时长为 100 ms 至不足 300 ms。以 20 ms 窗、10 ms 步长检测持续抵消，在 20% 至 80% 间选择主声部权重，两端各保留 3 ms。表中前两行是中央区域功率相对两声部独立功率之和的分贝值，已计入混音除数 2。500、1500 和 3000 Hz 三个频带的最大偏差不得增大。中央完全抵消时保持原样。

使用新目录。试听 `new-swap-sora.wav` 或 `new-swap-duet.wav`，先原版后预览版，间隔 0.5 秒，RMS 已匹配。单独输出 `unison-recovery.wav` 和 JSON，保留原始声部与 `mix.wav`。局部声部比例会改变。尚未评估听感和实时处理。
