# Score layout 0.1 · single staff

[![English](../../../../images/nav/lang-en.svg)](../../../en/sdk/score-layout/README.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/sdk/score-layout/README.md) [![Español](../../../../images/nav/lang-es.svg)](README.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/sdk/score-layout/README.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../sdk/score-layout/README.md)


[English](#english) · [日本語](#日本語) · [Español](#español) · [简体中文](#简体中文)

## English

Locate measure boundaries before reviewing a rendered score. The CLI takes a binary grayscale PGM and the expected number of complete measures. It returns page coordinates, leaving note recognition and adoption to the host.

## 日本語

レンダリング済みの楽譜から五線と小節線を検出します。グレースケール画像と予定小節数を指定すると、ページ上の座標が返ります。音符の認識と採用は呼び出し側で行います。

## Español

El programa localiza el pentagrama y las barras de compás en una imagen PGM en escala de grises. Indique el número esperado de compases. La aplicación interpreta las notas y decide qué aceptar.

## 简体中文

输入灰度 PGM 图像和预期小节数，程序返回五线谱和小节线的页面坐标。音符识别和采纳由调用方处理。

Machine-assisted reading notes · 機械支援による説明 · Traducción asistida · 机器辅助说明

~~~sh
python -ESB check.py
python -ESB layout.py page.pgm 2
~~~

Python 3.12.14, standard library. No SDK installation. For an optional external rendering step use
~~~sh
pdftoppm -f 1 -singlefile -gray -scale-to 1920 input.pdf page
~~~

## CLI 0.1

Input is the Poppler P5 subset with three LF-terminated header lines (P5, width and height, 255), then one byte per pixel. No comments, padding or extra pages. Limit 8192 pixels per axis and 16 million total. Specify 1–16 complete bars. Read stdout JSON only on exit 0. A nonzero exit reports invalid input or unsupported geometry to stderr. No migration or stable ABI is promised.

Output keys are width and height in pixels, lines (five horizontal centers), barlines (left through right, including both outer rules) and space (mean line spacing). All coordinates use the top-left page edge, x right and y down, pixel centers at half integers. A close final pair uses the outer rule.

Measured example from check.py · 検証例（単位はピクセル）

~~~text
          55.5              631.5             1207.5   x
 72.5     |-------------------|-------------------|
 96.5     |-------------------|-------------------|
120.5     |-------------------|-------------------|
144.5     |-------------------|-------------------|
168.5     |-------------------|-------------------|
  y               bar 1               bar 2
~~~

Assumes one horizontal staff covering more than 55% of the width, black on white, line spacing 8–128 pixels and vertical rules at least five spaces apart. Skew, clutter, multiple systems and nonstandard barlines may fail or produce false detections. Confirm coordinates before use. The standalone unit contains no PDF decoder, recognition engine or OSTF writer.
