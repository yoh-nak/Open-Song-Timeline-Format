# Alert review intervals / 警告の確認区間 / Intervalos de revisión / 警告检查区间

[Transitions](ms-alert-frames.md) · [Audition groups / 試聴区間の統合 / Grupos de escucha / 回听区间合并](ms-auditions.md) · [Source](onset_ms_alert_review.py) · [Tests](test_onset_ms_alert_review.py) · [Index](README.md)

Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
48000 Hz · 100 ms request → 2 windows · count 2
0                  2048               4096               6144
|    L = −R         |    L = −R         |    L = R          |
|------- reviewFrames [0,4096) --------|                   |
                    |------ endReadingFrames [2048,6144) ---|
                                       ↑ enter             ↑ release
```

### 日本語
警告の根拠を聴き直すため、帯域別に最初の判定窓の先頭から最後に警告が続いていた更新位置までを返します。解除を判断した窓は確認区間と重なることがあります。上の例では4096フレームで警告が確定し、6144で解除されます。停止やシークでは最後の解析済み位置で区切り、未解析の末尾を含めません。音響的な異常の開始・終了を推定した区間ではありません。音声やプロジェクトは変更しません。

### English
Audition the evidence for each band from the first qualifying window start through the last active update. The release window may overlap this range. Here the alert activates at 4096 and releases at 6144. Stop or seek closes the range at the last processed boundary, excluding pending frames. These ranges do not estimate acoustic boundaries or edit audio or projects.

### Español
Para escuchar la evidencia por banda, se devuelve el intervalo desde el inicio de la primera ventana válida hasta la última actualización activa. La ventana de desactivación puede solaparse. Aquí se activa en 4096 y se desactiva en 6144. Al detener o saltar se excluye la cola pendiente. No se estiman límites acústicos ni se modifica el audio o el proyecto.

### 中文
按频带返回从首次满足条件的窗口起点到最后一次警告仍有效的更新位置，供回听。解除窗口可与此区间重叠。示例在4096帧触发，在6144帧解除。停止或跳转时以最后处理位置为界，不包含待分析尾部。不推断声学异常的实际边界，不修改音频或项目。

```python
from onset_ms_alert_review import StereoAlertReview

review = StereoAlertReview("take-A", 500, 2, duration_ms=100, sample_rate=48000)
x = [0.] * 2048
x[1024] = 1.
row = review.process(x*3, [-v for v in x]*2 + x, 0)
item = row["intervals"][0]
assert item["reviewFrames"] == [0, 4096]
assert item["endReadingFrames"] == [2048, 6144]
assert item["endDecisionFrame"] == 6144
assert not review.reset("stop")["intervals"]
```

`StereoAlertReview(source_id, hz, count, **settings)` · [input, settings and errors](ms-alert-frames.md).
`process(left, right, start) -> dict` · original block fields plus intervals closed in this call, in transition order. Collect across calls. Bands may overlap. Each interval includes sourceId, sampleRate, candidateHz, order, reviewFrames [start,end), firstReadingFrames, activatedAtFrame, endReason, endDecisionFrame, endReadingFrames and endCorrelation. Measured endings are release, silentChannel or belowFloor. The last two have no correlation value.
`reset(reason) -> dict` · seek or stop, otherwise ValueError without clearing state. Returns interrupted intervals once with the supplied reason, null end decision, reading and correlation, and pendingFrames separately. Unconfirmed runs produce no interval.
Windows x64 Python 3.12.16 · synthetic 44100/48000 Hz · blocks 64, 127, 2048, 4097 vs whole input · no SDK export or DAW tests.

```sh
python -m unittest test_onset_ms_alert_review
```
