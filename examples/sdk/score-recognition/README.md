# PDF → OSTF Core · recognition review

[JSON interface and limits](../../../sdk/score-recognition/README.md) · [Vector PDF](study.pdf) · [Synthetic scan PDF](scan.pdf) · [Readers](readers.py) · [Checks](verify.py)

**日本語**　自作の2小節を図形と画素から別々に読み取ります。第1小節の第3拍は休符です。テストで第4拍を未読にし、第1拍の♯に別候補を加えます。両方を確認・修正すると、同一のCoreスコア候補が得られます。実機スキャンの精度は未検証です。

**English** · The two readers extract the same original study from paths and pixels. Beat 3 is a rest. Tests remove beat 4’s note and add a competing reading for the first sharp. Resolving both gives identical Core bytes. No physical scanner was tested.

**Español** · Los lectores extraen la misma melodía de trazados y píxeles. El tercer pulso es un silencio. La prueba omite la cuarta nota del primer compás en su posición de pulso 4 y añade una alternativa al primer sostenido. Al revisar ambos casos se obtienen los mismos bytes de Core. No se probó un escáner físico.

**简体中文** · 两个读取器分别从矢量路径和像素识别这段原创旋律。第一小节第三拍是休止符。测试模拟漏读第四拍，并为第一个升号添加另一种候选。确认并修正两处后，Core 候选文件逐字节一致。未测试实体扫描仪。

Machine-assisted reading notes · 機械支援による説明 · Traducción asistida · 机器辅助说明

~~~text
             1      2      3      4   |   1      2      3      4
source      F♯4    F4     rest   F4   |  F4     B♭4    B♮4    G4
review      ♯/♮    F4     rest    ?   |  F4     B♭4    B♮4    G4
Core MIDI    66     66     —      66  |   65     70     71     67
~~~

## Run from the repository root

Use Python with pypdf 6.21.4 and Pillow 13.0.0 for the fixture readers. Use a fresh output folder. The first command runs the complete checks including the CLI. The remaining commands illustrate manual review in a byte-preserving shell.

~~~sh
python examples/sdk/score-recognition/verify.py review-demo
python sdk/score-recognition/bridge.py validate examples/sdk/score-recognition/study.pdf 2 review-demo/vector/result.json
python sdk/score-recognition/bridge.py preview examples/sdk/score-recognition/study.pdf 2 review-demo/vector/result.json review-demo/vector/fixes.json > review-demo/check.json
# Inspect check.json and the PDF. Run the next command only if approved.
python sdk/score-recognition/bridge.py stage examples/sdk/score-recognition/study.pdf 2 review-demo/vector/result.json review-demo/vector/fixes.json review-demo/check.json > review-demo/candidate.ostf
~~~

The test opens both PDFs, compares extracted signs and rest, injects errors after extraction, rejects bad bounds, lengths, pitches, IDs, stale reviews and mismatched files, and reads the staged notes through the Python SDK. Each measure is 1,920 ticks. The reviewed candidate SHA-256 on Windows was f7ffeb6a4071fdf4f0a18386170921bb8fa051d0840b0658aacefebb15e0cf8d. The fixed-layout readers only demonstrate the interface on these fixtures. Confidence is a binary pattern match. No accuracy benchmark, staff detection or arbitrary PDF support is implied.

## Source and rights

The melody, engraved paths and two PDF fixtures are original to this example and dedicated under [CC0 1.0](../../../LICENSE). No third-party score or recording was imported. [generate.py](generate.py) draws the study from coordinates with ReportLab 4.4.9 and uses Poppler pdftoppm at 144 dpi and Pillow to create a one-bit image-only PDF. The scan simulates clean raster input with no skew or dirt. Regeneration overwrites the two example PDFs. The checked-in PDFs are sufficient for verification.
