# OSTF 6.0.0 · offline-singing/0.2 · と / To

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/brief-entry.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/brief-entry.md) [![Español](../../../../../images/nav/lang-es.svg)](brief-entry.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/brief-entry.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/brief-entry.md)

[Español](#es)


[母音編集と子音の再合成 / Vowel edits / Edición de vocales / 元音编辑](vowel-context.md)

[息から声への移行 / Air to voice / Del aire a la voz / 气声到发声](air-handoff.md)

[/k/ の破裂と息 / Velar release / Explosión velar / 软腭塞音释放](k-burst.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Checks](../../../../../../examples/sdk/offline-singing/check_brief_entry.py) · [Entry](settle-entry.md) · [Listening](blind-phrase.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_brief_entry.py brief-demo
```

```text
brief-demo/    short.ostf · compare.html · listen/ · key.json · measurements.json
48 kHz         PCM start 24000 · 120 → 100 → 80 BPM
frame        103200         139200     143520     146400        150720
               o ……… i ───────┤ 90 ms    ├── t ─────┼── o ────────┤ k
clip time    1.650 s        2.400 s    2.490 s    2.550 s       2.640 s
               とびたい                               Toca para Ana

/o/    0       8         28      40         62                 90 ms
       ├───────[ attack  ]───────[   body   ]───────────────────┤
       └──── adjustment ─────────┘
```

| RMS attack − body (dB) | と · ja | To · es |
|---|---:|---:|
| extended | 1.69 → 1.13 | 2.11 → 1.21 |
| compact | 1.52 → 1.10 | 1.57 → 1.11 |
| compact-wide | 1.40 → 1.11 | 1.64 → 1.12 |

<a id="ja"></a>
## 日本語

新しい出力先を指定し、生成された `compare.html` で「とびたい」と「Toca」の出だしを比べます。主旋律2組、下声1組、二声1組を音量をそろえて順不同で提示します。表は処理前から処理後の順です。回答は閉じる前に保存してください。

`--brief-entry` は `--settle-entry` と併用します。子音の息が残る母音で冒頭8～28 ms の音量が後続部分より1 dB を超えて強いとき、最大2.25 dB 抑えます。70 ms 以下の母音と125 ms 以上の母音は従来どおりです。言語名は補正の条件に使いません。

このスコアで変わったのは各声部の2か所の /o/ の冒頭40 ms 以内です。表は音量合わせ前の値です。6か所の推定音高差は0.01 Hz 未満。途中再開と「To」の音程編集後の差分合成が全体合成と一致しました。明示した日本語とスペイン語の IPA での試験です。自然さや聞き取りやすさは未評価です。

<a id="en"></a>
## English

Choose a new directory. Open the generated `compare.html` and compare the openings of とびたい and Toca. Four blinded, level-matched pairs cover two leads, one lower part and a duet. The table shows before → after. Save answers before closing.

Use `--brief-entry` with `--settle-entry`. For vowels with residual air, ease the first 8–28 ms peak by up to 2.25 dB when that window exceeds the body by more than 1 dB. Durations at or below 70 ms and at or above 125 ms retain previous behavior. Language labels do not trigger processing.

Only the first 40 ms of two /o/ events per voice changed here. Before matching, estimated pitch changed by less than 0.01 Hz at all six sites. Resumes and a partial render after editing the pitch of To matched full renders. Explicit Japanese and Spanish IPA only. Naturalness and intelligibility remain unassessed.

<a id="es"></a>
## Español

Elige una carpeta nueva. Abre `compare.html` y compara los inicios de とびたい y Toca. Hay cuatro pares a ciegas con nivel igualado, dos de la voz principal, uno de la inferior y uno a dúo. La tabla muestra antes → después. Guarda las respuestas antes de cerrar.

Usa `--brief-entry` con `--settle-entry`. En vocales con aire residual, si el RMS de 8–28 ms supera al cuerpo en más de 1 dB, el ataque se atenúa hasta 2,25 dB. Se mantiene el comportamiento anterior hasta 70 ms inclusive y desde 125 ms. El idioma no activa el ajuste.

Solo cambiaron los primeros 40 ms de dos /o/ por voz. Antes de igualar el nivel, la diferencia de frecuencia estimada fue inferior a 0,01 Hz en los seis casos. La reanudación y la síntesis parcial tras editar la nota de To coincidieron con la síntesis completa. Solo se probó IPA explícito en japonés y español. Faltan la escucha y la evaluación de la claridad.

<a id="zh"></a>
## 简体中文

选择新目录，打开生成的 `compare.html`，比较「とびたい」和「Toca」的起音。四组电平匹配的盲听包括两组主旋律、一组低声部和一组二重唱。表中为处理前 → 处理后。关闭前请保存回答。

`--brief-entry` 与 `--settle-entry` 配合使用。对于仍带气声的元音，如果 8～28 ms 的 RMS 比后段高出 1 dB 以上，起音最多衰减 2.25 dB。时长不超过 70 ms 或达到 125 ms 的元音保持原有处理。语言标签不参与判断。

本例每个声部只有两处 /o/ 的前 40 ms 内发生变化。匹配电平前，六处的估计音高差均小于 0.01 Hz。断点续算及修改 To 音高后的增量合成均与完整合成一致。仅测试了明确标注的日语和西班牙语 IPA，尚未评估自然度和清晰度。
