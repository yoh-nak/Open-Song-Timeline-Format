# OSTF 6.0.0 · offline-singing/0.2 · JA + ES · E4 → E5 → F4

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/blind-turn.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/blind-turn.md) [![Español](../../../../../images/nav/lang-es.svg)](blind-turn.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/blind-turn.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/blind-turn.md)

[Español](#es)


[高音の音量と響き / Upper vowel levels / Intensidad en agudos / 高音元音电平](high-vowel-level.md)

[1オクターブの上行 / Octave rise / Ascenso de octava / 八度上行](rising-carry.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host](../../../../../../examples/sdk/offline-singing/blind_turn.py) · [Checks](../../../../../../examples/sdk/offline-singing/check_blind_turn.py) · [Attack](palatal-rise.md) · [Arrival](carry-arrival.md) · [Phrase](blind-phrase.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_blind_turn.py turn-listening
```

```text
turn-listening/
  compare.html        A / B × 6 · 4.36 s each · offline
  listen/             01.wav … 06.wav · responses.json
  turn.ostf           120 → 100 → 80 BPM
  key.json            seed · order · profiles · SHA-256
  measurements.json   lead · 48 kHz · PCM16

                       --palatal-rise    --carry-arrival
base                          –                  –
attack                        +                  –
arrival                       –                  +
revised                       +                  +

clip     0.20 s     0.25 s     0.375 s     0.50 s    0.75 s     0.825 s
           ç ─────── E4 ────↗   E5 ─────↘   F4 ────── +20 ¢ ─── +25 ¢
```

| base → revised | peak − body (dB) | F4 RMS span (dB) | max estimated Δ pitch (semitones / 10 ms) |
|---|---:|---:|---:|
| extended | 1.72 → 0.83 | 6.51 → 0.97 | 11.89 → 2.94 |
| compact | 2.26 → 0.68 | 14.05 → 1.83 | 11.31 → 2.38 |
| compact-wide | 2.30 → 0.66 | 8.53 → 1.15 | 11.47 → 2.32 |

<a id="ja"></a>
## 日本語

新しい出力先を指定し、試聴者には生成した `compare.html` だけを渡します。ブラウザーで開くと、主旋律と二声を3設定ずつ、全体の RMS を合わせて聴き比べられます。各組で聞こえた歌詞と自然さ（1～5）、好み、発音や息遣いのメモを記録します。ページを閉じる前に回答を保存してください。回答は送信されず、未回答は null です。保存後にファイル名と wavSha256 で `key.json` と照合します。表の左右は処理条件で、試聴順は組ごとに入れ替わります。

音量調整前の主旋律で、出だしとカーブへの連結を独立に切り替えました。3設定とも全サンプルで revised − arrival と attack − base が一致しました。下声は固定です。表の測定窓は上記の Attack と Arrival を参照してください。急な跳躍をまたぐ音程推定には誤差があります。自然さと歌詞の明瞭さは未評価です。

<a id="en"></a>
## English

Choose a new directory and give listeners only the generated `compare.html`. Open it locally to compare three profiles solo and in a duet at matched whole-take RMS. Record heard lyrics, naturalness (1–5), preference and notes on articulation or breath. Save before closing. Nothing is sent and unanswered fields remain null. After saving, match file and wavSha256 against `key.json`. The table shows processing conditions, with listening order randomized and balanced across pairs.

Before matching, the lead PCM satisfied revised − arrival = attack − base at every sample in all three profiles. The lower part was fixed. See Attack and Arrival above for measurement windows. Pitch estimates across abrupt jumps are approximate. Naturalness and intelligibility remain unassessed.

<a id="es"></a>
## Español

Usa una carpeta nueva. Entrega solo el archivo generado `compare.html`. Ábrelo localmente para comparar tres perfiles en solo y a dúo con el RMS de cada toma igualado. Anota la letra percibida, la naturalidad (1–5), la preferencia y observaciones sobre pronunciación o respiración. Guarda antes de cerrar. No se envía nada y los campos sin respuesta quedan en null. Después, coteja file y wavSha256 con `key.json`. La tabla muestra los tratamientos. El orden de escucha es aleatorio y equilibrado entre pares.

Antes del ajuste, cada muestra de la voz principal cumplió revised − arrival = attack − base en los tres perfiles. La voz inferior quedó fija. Consulta las ventanas en Attack y Arrival. El tono estimado durante saltos bruscos es aproximado. Quedan por evaluar la naturalidad y la claridad de la letra.

<a id="zh"></a>
## 简体中文

请选择新目录，只向试听者提供生成的 `compare.html`。在本地打开，比较三种设置的独唱和二重唱，各段按整段 RMS 匹配电平。记录听到的歌词、自然度（1～5）、偏好以及发音或呼吸的备注。关闭前请保存。回答不会发送，未填写项保留为 null。保存后用 file 和 wavSha256 对照 `key.json`。表中列出处理条件，各组试听顺序随机且总体平衡。

电平匹配前，三种设置的主旋律均逐采样满足 revised − arrival = attack − base。低声部固定。测量窗口见上方 Attack 和 Arrival。突变处的音高估计存在误差。尚未评估自然度和歌词清晰度。
