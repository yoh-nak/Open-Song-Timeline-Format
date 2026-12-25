# --trill-curve · corro

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/curve-r.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/curve-r.md) [![Español](../../../../../images/nav/lang-es.svg)](curve-r.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/curve-r.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/curve-r.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Test](../../../../../../examples/sdk/phoneme-window/check_trill_curve.py) · [pitch_edit / region](edit-r.md) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [--trill-contrast](short-r.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · offline-singing/0.2 · mono 48 kHz s16le

```powershell
$env:PYTHONPATH = "sdk/python/src;examples/sdk/offline-singing"
python -B -X utf8 examples/sdk/phoneme-window/check_trill_curve.py build/curve-demo
```

```text
--glottal --tap-r --trill-r --trill-contrast --trill-curve
                         o | r                  | o
frame                      73200       75600    76800
BPM                        60          120
up      linear   63 +100 c →                    70 −100 c
down    step     70 −100 c →                    63 +100 c
```

| MIDI estimate | −30 ms | 7.5 ms | 22.5 ms | 37.5 ms | 52.5 ms | 67.5 ms | 105 ms |
|---|---:|---:|---:|---:|---:|---:|---:|
| compact ↑ original | 63.95 | 69.99 | 69.99 | 69.99 | 69.99 | 70.16 | 69.01 |
| compact ↓ original | 69.01 | 63.03 | 63.03 | 63.03 | 63.03 | 62.70 | 63.95 |
| compact / extended ↑ adjusted | 63.95 | 64.19 | 65.18 | 66.37 | 67.64 | 68.70 | 69.01 |
| compact / extended ↓ adjusted | 69.01 | 68.86 | 67.94 | 66.64 | 65.31 | 63.84 | 63.95 |

## en

Use a new folder. Each matched WAV plays rising before and after, then falling before and after. Enable on adjacent notes with a pre-note IPA r lasting 48–220 ms and a bent interval up to 1200 cents. Join the outgoing left limit to the incoming first point over at most 90 ms. A step at the cut is excluded. The new checkpoint format requires fresh rendering. Estimates use 8 ms autocorrelation windows relative to r onset. Eight exact restarts and unchanged harmony. Only two synthetic singers at 75 ms. No listening, commercial host or realtime tests.

## ja

新しい出力先で実行します。各WAVは上行の補正前・後、下行の補正前・後の順で、各ペアの実効値を合わせました。連続音符で先行する IPA r が48〜220ミリ秒、補正を含む音程差が1200セント以内の場合に使います。直前のカーブの左極限から次の先頭値まで最長90ミリ秒で移行し、子音開始時点の段差は前音に含めません。再開状態の形式が変わるため初回は再合成します。表は子音開始を基準に8ミリ秒窓の自己相関で推定しました。途中再開8件が一致し、コーラスは不変でした。実測は合成シンガー2種、75ミリ秒のみです。試聴、市販ホスト、リアルタイムは未検証です。

## es

Use una carpeta nueva. Cada WAV compara el ascenso antes y después y luego el descenso, con RMS igualado por par. Para notas contiguas con r anticipada de 48 a 220 ms e intervalo ajustado de hasta 1200 cents, se enlaza el límite izquierdo con el primer valor entrante en hasta 90 ms. Se excluye el escalón en el corte. El estado nuevo exige volver a sintetizar. Autocorrelación de 8 ms desde el inicio de r. Ocho reinicios exactos y coro intacto. Solo dos voces sintéticas a 75 ms. Sin escucha, editor comercial ni tiempo real.

## zh

使用新目录。每个 WAV 依次播放上行调整前后、下行调整前后，每对匹配 RMS。相邻音符提前发音的 r 长 48 至 220 毫秒且调整后音程不超过 1200 音分时，在至多 90 毫秒内连接前音左极限和后音首值。切点处的阶跃不计入前音。状态格式更新后需重新合成。以 r 起点为基准，用 8 毫秒自相关窗估计音高。八次恢复一致，和声不变。仅实测两种合成歌手和 75 毫秒时长。未做听评、商业宿主或实时测试。
