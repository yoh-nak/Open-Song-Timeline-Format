# Pitch boundary study · 2026-12-21

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh)

[Python](pitch_edge_study.py) · [Tests](test_pitch_edge_study.py) · [Baseline](pitch_vocal_audition.md) · [Inputs and credits](../sdk/portable-dsp/examples/c-api/pitch_listen.json)

<a id="ja"></a>
## 日本語

4人の持続母音で比較する内部試作です。指定の録音を takes に置き、リポジトリ直下で実行します。比較用 HTML には f2 の音声が含まれます。低音量で 0.25 秒と約 0.425 秒の音色、クリック、音量低下を聴き比べます。人による試聴・実DAWは未確認です。

各端の内側10 msの最大隣接差が原音を超えた場合だけ、編集音に原音を余弦曲線で戻します。端の混合率を1/16刻みで増やし、10 msの最大差が原音以下、25 msの最大差が現行版以下、10 msのRMS変化が現行版の±0.25 dB以内となる最小の段階を採用します。条件を満たせないときは変更しません。試作の値は探索用であり、聴感の合格基準ではありません。

<a id="en"></a>
## English · Machine-assisted

Internal comparison on four sustained vowels. Put the pinned recordings in takes. Run from the repository root. Listen at low volume near 0.25 and 0.425 seconds in the embedded f2 preview. No listening or DAW qualification.

Only if the 10 ms peak absolute sample step exceeds the source, blend the source back with a half cosine. Try 1/16 increments independently per end. Use the first that meets the source peak, keeps the 25 ms peak at or below baseline and changes 10 ms RMS by at most 0.25 dB relative to baseline. Otherwise keep the edit. These exploratory limits do not certify audibility.

<a id="es"></a>
## Español · Traducción asistida

Prueba interna con cuatro vocales sostenidas. Coloque las grabaciones indicadas en takes y ejecute desde la raíz. Escuche f2 a volumen bajo en 0,25 y 0,425 segundos. Sin evaluación auditiva ni DAW. Si el salto máximo en 10 ms supera al original, mezcle el original con medio coseno en pasos de 1/16 por extremo. Use el primer paso que no supere el máximo original en 10 ms ni el de referencia en 25 ms y mantenga el cambio RMS en 10 ms dentro de ±0,25 dB. Si no hay solución, conserve la edición.

<a id="zh"></a>
## 简体中文 · 机器辅助翻译

四个持续元音的内部实验。将指定录音放入 takes，从仓库根目录运行。低音量试听 f2 在 0.25 和约 0.425 秒处的衔接。尚未进行听感和实际 DAW 验证。仅在 10 毫秒内相邻采样最大差超过原音时，使用半余弦曲线混回原音。两端分别以 1/16 递增，选取首个满足以下条件的比例。10 毫秒最大差不超过原音，25 毫秒最大差不超过现行版本，10 毫秒 RMS 变化在 ±0.25 dB 内。无解时保留现行结果。

```sh
python -B tools/test_pitch_edge_study.py
python -B tools/pitch_edge_study.py takes --preview compare.html
```

### f2 · +200 cents · PCM16 · 44.1 kHz

| Edge | Source 10 ms | Baseline 10 ms | Trial 10 ms | Baseline → trial 25 ms | RMS Δ dB | Mix |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Start | 763 | 770 | 757 | 829 → 829 | −0.0640 | 1/16 |
| End | 800 | 816 | 794 | 875 → 875 | −0.0895 | 3/16 |

Windows x64 · Python 3.12.14 · 12 edits · 665 samples changed in f2/up only · 11 identical selections · interior MAE 0.1171 cents for f2/up · 32 fixed-shift window errors unchanged to four decimals. The ramp has no pitch score. The existing rendering diagram and pitch-render-v1 remain unchanged. No SDK export, saved-session change or new release.

12件中11件は選択区間が一致。f2/up のみ665サンプルが変化。固定移調32窓の内部誤差は小数4桁まで一致。変化カーブの音程精度は未評価。現行SDKと保存済みセッションのレンダー契約には未採用。
