# OSTF 6.0.0 · offline-singing/0.2 · --mi-opening

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/mi-opening.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/mi-opening.md) [![Español](../../../../../images/nav/lang-es.svg)](mi-opening.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/mi-opening.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/mi-opening.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[連続する「み」「に」 / Connected mi and ni / Mi y ni enlazadas / 连唱「み」「に」](linked-nasals.md)

[Example](../../../../../../examples/sdk/offline-singing/check_mi_opening.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Score](even-hold.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_mi_opening.py mi-demo
~~~

~~~text
--nasal-m --nasal-blend --nasal-balance --nasal-closure --nasal-support --nasal-register
48 kHz · み · /m/ 21000 → /i/ 24000
                      21000        22368     22848         24000
supported              |----------------------|-----24 ms----|
supported + mi-opening |------------|----------34 ms---------|
max adjacent 5 ms RMS step (dB)   E4             G4             G5
compact                          3.38 → 1.80    1.39 → 1.04    3.39 → 2.17
extended                         2.76 → 1.56    0.79 → 0.67    2.67 → 1.77

G4 peak period-fit error (cents)   basic    supported    supported + mi-opening
compact                            31.74       1.82              1.14
extended                           39.06       0.27              0.76

compact.wav / extended.wav    E4 G4 G5 | 0.50 s | E4 G4 G5
                              supported          supported + mi-opening
~~~

<a id="ja"></a>
## 日本語

「み」の口を開く動作を少し早め、母音への急な音量変化を抑える。先行する /m/ が40ミリ秒を超え、同一ノートの開始位置で /i/ に接続する場合に使う。閉じた区間を16ミリ秒以上保つ。接続例の任意指定で、--nasal-balance と --nasal-register が必要。37.5ミリ秒の /m/ と「ま」の対照ではPCMは変わらなかった。

新しい出力先で実行する。全体のRMSをそろえた前後の各3音は冒頭350ミリ秒を収録し、末尾10ミリ秒をフェードした。G3、C4、E4、G4、A4、C5、E5、G5の2プロファイルで、開始15〜85ミリ秒の隣接する5ミリ秒間の最大音量差は14条件で減少、1条件で不変、extended のA4で約0.005 dB増加した。

G4の基本設定で見えた39.06セントは出力波形の周期推定値。3設定で声帯振動の位相は一致した。音色の移行中は周期推定値が変動し、extended では今回の設定で0.27から0.76セントに増えた。母音開始からの再開結果も全体合成と一致した。日本語の試験例のみ。聴感、他言語、リアルタイムは未検証。

<a id="en"></a>
## English

Open the tract earlier for pre-note /m/ longer than 40 ms meeting /i/ at the same note onset. Keep at least 16 ms closed. This example option requires --nasal-balance and --nasal-register. PCM stayed identical for the 37.5 ms /m/ and ま controls.

Use a fresh directory. Each RMS-matched half contains three 350 ms excerpts with a 10 ms exit fade. Across G3, C4, E4, G4, A4, C5, E5 and G5 in two profiles, the largest adjacent 5 ms RMS step from 15 to 85 ms fell in 14 cases, tied in one and rose about 0.005 dB at extended A4.

The basic G4 reading of 39.06 cents came from a waveform period fit. Glottal phase matched across all three settings. Estimates varied during the timbre change, rising from 0.27 to 0.76 cents for extended with the new option. Resuming at the vowel reproduced full PCM and states. Japanese fixture only. Listening, other languages and real time remain untested.

<a id="es"></a>
## Español

La apertura empieza antes si /m/ dura más de 40 ms y enlaza con /i/ al inicio de la misma nota. Se conservan al menos 16 ms de cierre. La opción requiere --nasal-balance y --nasal-register. Los controles con /m/ de 37,5 ms y ま conservaron el PCM.

Usa una carpeta nueva. Cada mitad con RMS igualado contiene tres fragmentos de 350 ms con fundido final de 10 ms. En ocho alturas de sol3 a sol5 y dos perfiles, el máximo salto de RMS entre ventanas consecutivas de 5 ms de los 15 a los 85 ms bajó en 14 casos, se mantuvo en uno y subió unos 0,005 dB en la4 de extended.

Los 39,06 cents en sol4 proceden de estimar el período de la onda. La fase glótica coincidió en las tres configuraciones. En extended la estimación pasó de 0,27 a 0,76 cents con la opción nueva. La reanudación en la vocal reprodujo PCM y estados completos. Solo se probó el ejemplo japonés. Faltan escucha, otros idiomas y tiempo real.

<a id="zh"></a>
## 简体中文

当前置 /m/ 超过 40 毫秒并在同一音符起点连接 /i/ 时，提前打开声道，保留至少 16 毫秒闭合。此示例选项需要 --nasal-balance 和 --nasal-register。37.5 毫秒的 /m/ 和「ま」对照组 PCM 不变。

请使用新目录。整体 RMS 匹配的前后两段各有三个 350 毫秒片段，末尾淡出 10 毫秒。两个配置分别测试 G3 到 G5 的八个音高。在第 15 至 85 毫秒内，相邻 5 毫秒窗口的最大 RMS 变化有 14 例减小，1 例不变，extended 的 A4 增加约 0.005 dB。

基础设置的 G4 偏差 39.06 音分来自波形周期估计，三种设置的声门振动相位一致。音色过渡影响估计值，extended 启用新选项后从 0.27 增至 0.76 音分。从元音处恢复的 PCM 和状态与完整合成一致。仅测试日语示例，听感、其他语言和实时性能尚未验证。
