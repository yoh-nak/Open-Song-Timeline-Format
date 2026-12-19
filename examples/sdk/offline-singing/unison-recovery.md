# OSTF 6.0.0 · offline-singing/0.2 · --recover-unison

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · Machine-assisted translations

[Example](check_unison_recovery.py) · [Preview](duet_preview.py) · [Processing](unison_balance.py) · [Short unison](short-unison.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
py -3 examples/sdk/offline-singing/check_unison_recovery.py recovery-demo
py -3 examples/sdk/offline-singing/duet_preview.py recovery-demo/new-swap --recover-unison
```

| 48 kHz · dB | new | new-swap |
|---|---:|---:|
| /i/ · oía | −4.559 → −0.084 | −14.196 → −0.959 |
| /o/ · そら | −2.848 → −0.458 | −8.742 → −0.963 |
| 3 lines · max RMS − min RMS | 1.151 → 0.811 | 1.242 → 0.894 |

`unison-recovery-preview/1` · `unison-recovery.json` · absolute [startFrame, endFrame) · leadWeight · marginFrames · beforeDb/afterDb · beforeBandDb/afterBandDb

## ja

「そら」の /s/ はそのままでも、声を重ねると「お」が弱くなる場合があります。検証済みの2声から、同じIPA母音・音高・時刻でピッチカーブのない単独の音素（100 ms以上300 ms未満）を探します。20 ms窓を10 msずつ動かし、持続的な打ち消しがある区間だけ主声の比率を20〜80%で試します。両端3 msは元のままです。中央のパワーが両声の独立したパワーの和に近づき、500、1500、3000 Hzの帯域ごとのずれの最大値が増えない候補を選びます。表の上2行は中央のパワー比をdBで示し、ミックスの除数2を補正しています。完全に相殺した中央区間は変更しません。

新しい出力先を指定してください。`new-swap-sora.wav` は抜粋、`new-swap-duet.wav` は全体で、音量を合わせた元のミックス、0.5秒の無音、補正後の順です。試聴用の `unison-recovery.wav` と判定JSONを別に書き出します。元の各声部と `mix.wav` は維持します。声の比率は局所的に変わります。聴感と実時間処理は未評価です。

## en

The /s/ stays intact while the following /o/ can cancel in a duet. From two verified stems, select single unbent IPA vowels of matching pitch and timing lasting 100 to under 300 ms. Test 20–80% lead weights only for persistent cancellation in 20 ms windows every 10 ms. Preserve 3 ms on both edges. Favor central power closer to the sum of independent stem powers without increasing the largest spectral deviation across 500, 1500 and 3000 Hz. The first two rows report this central ratio in dB after accounting for the mix divisor of two. Exact central nulls stay dry.

Use a fresh folder. Play `new-swap-sora.wav` or `new-swap-duet.wav` for matched original, 0.5 s silence and preview. The separate `unison-recovery.wav` and JSON leave the stems and `mix.wav` intact. Voice balance changes locally. Listening and real-time use remain untested.

## es

La /s/ se conserva aunque la /o/ siguiente pueda cancelarse en el dúo. Se comparan vocales IPA individuales de igual tono y tiempo sin curva, de 100 a menos de 300 ms. Ante cancelación persistente (ventanas de 20 ms cada 10 ms) se prueba un peso principal del 20 al 80%, conservando 3 ms en cada extremo. Las dos primeras filas miden la potencia central frente a la suma de potencias individuales, compensando el divisor de dos. Se evita aumentar la mayor desviación de las bandas de 500, 1500 y 3000 Hz. No se altera una cancelación central completa.

Use una carpeta nueva. En `new-swap-sora.wav` y `new-swap-duet.wav` se oye el original y tras 0,5 s la prueba con RMS igualado. Se guardan `unison-recovery.wav` y JSON por separado. Se conservan las pistas y `mix.wav`. El equilibrio vocal cambia localmente. Escucha y tiempo real pendientes.

## zh

二重唱中 /s/ 保持原样，后面的 /o/ 可能相互抵消。仅处理两条验证音轨中音高、时间和 IPA 元音一致且无音高曲线的单个音素，时长为 100 ms 至不足 300 ms。以 20 ms 窗、10 ms 步长检测持续抵消，在 20% 至 80% 间选择主声部权重，两端各保留 3 ms。表中前两行是中央区域功率相对两声部独立功率之和的分贝值，已计入混音除数 2。500、1500 和 3000 Hz 三个频带的最大偏差不得增大。中央完全抵消时保持原样。

使用新目录。试听 `new-swap-sora.wav` 或 `new-swap-duet.wav`，先原版后预览版，间隔 0.5 秒，RMS 已匹配。单独输出 `unison-recovery.wav` 和 JSON，保留原始声部与 `mix.wav`。局部声部比例会改变。尚未评估听感和实时处理。
