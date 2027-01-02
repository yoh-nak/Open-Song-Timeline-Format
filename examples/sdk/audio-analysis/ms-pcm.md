# Stereo WAV audition PCM / 試聴用PCM取得 / PCM para escucha / 提取回听PCM

[Context](ms-context.md) · [Recheck alerts / 保存警告の再検証 / Verificar avisos / 重新验证警告](ms-recheck.md) · [Source](onset_ms_pcm.py) · [Tests](test_onset_ms_pcm.py) · [Index](README.md)

Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
stereo source [start,end)                 PCM16 bytes    PCM24 bytes
request       [31,10408)
processed     [31,10271)                  pending [10271,10408)
review        [2079,6175)                    16384          24576
+127 / +511   [1952,6686)                    18936          28404
+50000 both   [31,10271)                     40960          61440
```

### 日本語
両チャンネルの警告を解析し、聴き直したい区間のPCMを取り出します。解析時と取得時のWAV全体のSHA-256を照合するため、同じ内容のコピーは使えます。試聴範囲外だけの変更でも再解析が必要です。余白があればその範囲を使います。元ファイルは変更せず、音声の再生は呼び出し側が行います。

### English
Analyze stereo alerts and retrieve the original PCM for review. Whole-WAV SHA-256 matching accepts identical copies and requires reanalysis even for changes outside the clip. Context is included when present. The caller handles playback. The file stays unchanged.

### Español
Analice avisos estéreo y extraiga el PCM original con los márgenes solicitados. El SHA-256 del WAV completo admite copias idénticas y obliga a repetir el análisis incluso si cambia otra zona. El archivo se conserva y la reproducción corresponde al consumidor.

### 中文
分析立体声警告并提取带有指定余量的原始PCM。按整个WAV的SHA-256核对，允许内容相同的副本。即使仅修改片段外的数据也需重新分析。不修改源文件，由调用方负责播放。

```python
from pathlib import Path
from tempfile import TemporaryDirectory
from onset_ms_pcm import review_wav, audition_pcm
from test_onset_ms_pcm import fixture

with TemporaryDirectory() as folder:
    path = Path(folder) / "stereo.wav"
    original = fixture(path, 48000, 3)
    report = review_wav(path, 500, 2, windows=1, start=31, pre_frames=127, post_frames=511)
    group, = report["groups"]
    clip = audition_pcm(path, group)
    assert clip["frames"] == [1952, 6686]
    assert clip["pcm"] == original[1952*6:6686*6]
```

`review_wav(path, hz, count, *, start=0, end=None, pre_frames=0, post_frames=0, **settings) -> dict` · [alert settings](ms-alert-frames.md) with rate from file · [context](ms-context.md) · sourceId = [analysis request](analysis.py) source.wavSha256 · sampleRate, sampleBits, layout, requestedFrames, processedFrames, pendingFrames and groups. Empty processed range for selections shorter than 2048 frames.
`audition_pcm(path, group) -> dict` · use one unmodified group from this report. Returns sourceId, frames, sampleRate, sampleBits, layout and pcm (bytes, signed little-endian L/R interleaved, no header, no gain or resampling). The group is caller data, not authenticated. This helper checks source and range consistency without recomputing alerts.
Windows x64 Python 3.12.16 · 64 MiB WAV limit · 44100/48000 Hz stereo PCM16 or packed PCM24. Identity, format or range mismatch → ValueError. Invalid files may also raise wave.Error or EOFError. File access → OSError. Offline reference only, requires repository Python and Portable DSP example modules. No SDK export or DAW tests.

```sh
python -m unittest test_onset_ms_pcm
```
