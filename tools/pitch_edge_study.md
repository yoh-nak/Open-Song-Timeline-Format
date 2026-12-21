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

## pitch-edge-replay/1

[Node 24](pitch_edge_replay.cjs) · [Tests](test_pitch_edge_replay.py) · [pitch-render-v1](../sdk/portable-dsp/examples/c-api/pitch_render.cjs)

- JA　内部試験用。Python は新しいフォルダーに12件の記録を保存します。原音と対象の JSON を別ホストへ移し、信頼できる別経路で保管した `measurements.json` の該当する `replaySha256` を指定します。下の例は f2/up です。出力先省略時は照合のみ。指定時は一致した WAV だけを新規作成します。既存ファイルは上書きしません。
- EN　Internal test. Transfer the original and one of the 12 records to a second host. Supply the matching `replaySha256` from a separately trusted copy of `measurements.json`. The example uses f2/up. Omit the output to verify only. A successful replay can write a new WAV without overwriting files.
- ES　Prueba interna. Transfiera el original y uno de los 12 registros a otro anfitrión. Use el `replaySha256` correspondiente de una copia de confianza de `measurements.json` guardada por separado. El ejemplo usa f2/up. Sin destino solo verifica. El WAV nuevo no sustituye archivos existentes.
- ZH　内部测试。将原音和 12 份记录中的一份移至另一宿主。请从单独保管的可信 `measurements.json` 获取对应的 `replaySha256`。下例使用 f2/up。省略输出路径时仅核对，指定时仅在一致后新建 WAV，不覆盖现有文件。

```sh
python -B tools/pitch_edge_study.py takes --sessions saved
node tools/pitch_edge_replay.cjs takes/f2_long_straight_a.wav saved/f2-up.json 3dbec224ca78781279d43deee731eedecb029da27d6eeac9756d0fb4a36f7e89
node tools/pitch_edge_replay.cjs takes/f2_long_straight_a.wav saved/f2-up.json 3dbec224ca78781279d43deee731eedecb029da27d6eeac9756d0fb4a36f7e89 new.wav
python -B tools/test_pitch_edge_replay.py takes saved node
```

`original.wav + saved analysis + saved curve → pitch-render-v1 → independent edge search → steps16 + selectionSha256 + wavSha256`

- JA　44.1 kHz の単音モノラル PCM16、両端に原音が残る単一有声区間限定。作業・出力先ともハードリンクが必要です。記録は元のバイト列のまま使います。再整形、原音や処理条件の変更、照合失敗は終了コード2。新しい設定は原音から別の記録を作ります。
- EN　Canonical 44.1 kHz mono PCM16. A single voiced interval needs original context at both ends. Temporary and destination filesystems must support hard links. Preserve exact record bytes. Reformatting, stale inputs, changed policy or any mismatch exit with 2. Use a fresh record from the original for different settings.
- ES　PCM16 mono a 44,1 kHz, un intervalo sonoro con contexto en ambos extremos. Se requieren enlaces físicos en los directorios temporal y de salida. Conserve los bytes exactos. Cambios de formato, original o reglas y discrepancias devuelven 2. Para otros ajustes genere otro registro desde el original.
- ZH　仅限 44.1 kHz 单声道 PCM16 和两端留有原音的单个有声区间。临时目录和输出目录都需支持硬链接。记录须保留原始字节。重新格式化、原音或策略改变、结果不符时返回 2。更改设置时从原音生成新记录。
