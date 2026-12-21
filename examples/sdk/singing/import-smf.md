# SMF 1 → OSTF Core 6.0.0

[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · Machine-assisted text

[Python CLI](import_smf.py) · [Checks](check_import_smf.py) · [Export](README.md) · [Input score](voices.ostf)

```sh
# Repository root, Python 3.11+, sdk/python/src on PYTHONPATH
python examples/sdk/singing/check_import_smf.py
python examples/sdk/singing/preview.py preview-out
python examples/sdk/singing/import_smf.py preview-out/voices.mid import-out --extend-missing-lyrics
```

<a id="ja"></a>
## 日本語

歌詞付きの単音トラックを声部ごとに分け、編集用のスコア候補を作るPython実行例です。出力先は新規フォルダーを指定します。原本は `source.mid`、候補は `candidate.ostf`、両者のSHA-256、テンポの丸め、チャンネルと省略項目は `report.json` に残ります。音高・位置・長さ・発音時のベロシティを保持します。声部ごとに歌詞を連結し、IDを新しく作ります。発音、声質、元のIDは復元できません。

歌詞のない音符は既定で拒否します。前の歌詞を伸ばす意図がある場合だけ `--extend-missing-lyrics` を指定します。冒頭の歌詞は必須です。下の図は独立した試験入力の再読込結果です。歌詞と声部の参照を検査します。一般のMIDIや専用プロジェクトの互換性は未確認です。

<a id="en"></a>
## English

This Python example creates an editable score candidate from monophonic vocal tracks. Use a new directory. It contains the original `source.mid`, `candidate.ostf` and `report.json` with both SHA-256 digests, tempo rounding, channels and omissions. Pitch, tick positions, duration and attack velocity survive import. Each track gets one concatenated phrase and new IDs. Pronunciation, timbre and original IDs cannot be recovered.

Use `--extend-missing-lyrics` only when an unlabelled note continues the previous lyric. Otherwise missing lyrics fail. The first lyric is mandatory. The diagram shows the independent input read back through the SDK. Checks cover lyric and voice references. General MIDI file and native project compatibility remain unverified.

<a id="es"></a>
## Español

Este ejemplo de Python crea una propuesta de partitura con pistas vocales monofónicas. En una carpeta nueva guarda el original `source.mid`, la propuesta `candidate.ostf` y `report.json` con ambos SHA-256, redondeo del tempo, canales y omisiones. Conserva altura, posición, duración y velocidad de ataque. Concatena la letra por pista y crea identificadores nuevos. No recupera pronunciación, timbre ni identificadores originales.

Use `--extend-missing-lyrics` solo si las notas sin letra prolongan la sílaba anterior. La primera requiere letra. El diagrama muestra la lectura de la prueba independiente. Se comprueban referencias de letra y voz. No se ha verificado la compatibilidad general con MIDI ni con proyectos nativos.

<a id="zh"></a>
## 简体中文

此 Python 示例将单音歌唱轨转换为可编辑的候选曲谱。在新目录中保存原件 `source.mid`、候选文件 `candidate.ostf` 和记录两份 SHA-256、速度舍入、通道及省略项的 `report.json`。保留音高、位置、时长和起音力度。逐轨拼接歌词并生成新 ID。无法恢复发音、音色和原 ID。

默认拒绝缺少歌词的音符。仅当该音符延续前一个歌词单元时使用 `--extend-missing-lyrics`，首音必须有歌词。下图是独立测试输入的回读结果。已检查歌词与声部引用，尚未验证通用 MIDI 文件和原生工程兼容性。

```text
PPQ 480 · 3/4
Tick     0       240             720     960 1080
         |-------|---------------|-------|---|
MIDI 60          [ あ · vel 80   )
MIDI 62                          [a · 64 )
```

### SMF 1 · 1 MiB · PPQ 1–32767

- Track 0 · Tick 0 · FF 51 (≤1000 BPM) → FF 58 (1–64 / 1, 2, 4, 8, 16, 32 · 24, 8) → FF 2F
- Tracks 1–8 · FF 03 (UTF-8, tick 0) → (FF 05 UTF-8 + simultaneous 9n → 8n velocity 0) × 1–2048 → FF 2F
- One channel per track, explicit status bytes, positive gates, no other events. No channel routing or metronome settings in Core. The preview exporter uses velocity 88 and omits trailing silence.
