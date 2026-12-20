# OSTF 6.0.0 · offline-singing/0.2 · と → か / よ → Oh

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/wind-breath.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/wind-breath.md) [![Español](../../../../../images/nav/lang-es.svg)](wind-breath.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/wind-breath.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/wind-breath.md)

[Español](#es)


[母音の出だし / Vowel onset / Ataque vocálico / 元音起音](settle-entry.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Wind song](wind-song.md) · [Comparison](../../../../../../examples/sdk/offline-singing/check_wind_breath.py) · [Host](../../../../../../examples/sdk/offline-singing/wind_song.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_wind_breath.py breath-demo
```

```text
wind.ostf · 48 kHz · 120 → 100 → 80 BPM
と /o/ ──  67200 ├──  90 ms ──┤  71520 /k/ ── 74400 /a/
よ /o/ ── 139200 ├── 150 ms ──┤ 146400 Oh /o/
duet-ab.wav · extended-ab.wav · compact-wide-ab.wav
A 0–4.41 s  | 0.50 s |  B 4.91–9.32 s
B = A + --short-rest --rest-dynamics --breath-release --gradual-release
```

| A → B | last PCM16 | −40…−20 ms · dBFS | +20…+40 ms · dBFS | B · Hz |
|---|---:|---:|---:|---:|
| extended · と → か | 42 → 0 | −19.52 → −15.33 | −12.82 → −10.87 | 391.97 |
| extended · よ → Oh | 17 → 0 | −20.58 → −20.65 | −14.24 → −13.41 | 349.22 |
| compact-wide · と → か | −188 → 0 | −20.79 → −16.50 | −14.33 → −12.28 | 233.08 |
| compact-wide · よ → Oh | 65 → 0 | −21.27 → −21.23 | −13.67 → −12.86 | 220.01 |

<a id="ja"></a>
## 日本語

新規フォルダー breath-demo に出力します。duet-ab.wav は旧設定、0.5 秒の無音、新設定の順です。各組で全長の RMS を揃えました。短い休符で「と」が弱まりすぎないか、「よ」の後の「Oh」が息から声へ移る様子を聴き比べます。

表は音量合わせ前の主旋律と下声です。休符直前の最後のサンプル、休符開始前と次の母音開始後の RMS、母音開始後 20 ms からの推定音程を示します。「か」は /k/ の後の /a/ で測ります。同じ歌詞フレーズ内で休符の長さに応じて息の強さを引き継ぎ、休符中は無音を保ちます。言語名による切り替えはありません。自然さは未試聴です。

<a id="en"></a>
## English

Use a new breath-demo folder. Each RMS-matched pair plays the previous settings, 0.5 s of silence and the revision. Listen to と before the short rest and the transition from air to voice in Oh after よ.

The table uses unmatched lead and lower stems. It shows the final sample before silence, RMS relative to rest onset and to the next vowel onset, and pitch estimated starting 20 ms into that vowel. Measure /a/ after /k/ in か. Within a lyric phrase, rest length controls breath recovery independently of language. Both gaps remain silent. Listening is pending.

<a id="es"></a>
## Español

Use una carpeta breath-demo nueva. Cada par con RMS igualado reproduce la configuración anterior, 0,5 s de silencio y la revisión. Escuche と antes de la pausa corta y el paso del aire a la voz en Oh después de よ.

La tabla usa las dos voces antes de igualarlas. Indica la última muestra antes del silencio, el RMS respecto al inicio de la pausa y al de la siguiente vocal, y el tono estimado desde 20 ms después del inicio de esa vocal. En か se mide /a/ tras /k/. Dentro de la misma frase, la recuperación depende de la duración de la pausa, independientemente del idioma. Ambas pausas conservan el silencio. Falta la evaluación auditiva.

<a id="zh"></a>
## 简体中文

请使用新目录 breath-demo。每组按全段 RMS 匹配，依次播放旧设置、0.5 秒静音和新设置。请听辨短休止前的「と」以及「よ」之后 Oh 从气声到有声的过渡。

表中为匹配前的主旋律和低声部。列出休止前的最后一个采样点、相对休止开始及下一元音开始的 RMS，以及从元音开始后 20 毫秒起估算的音高。「か」测量 /k/ 后的 /a/。同一歌词短语内按休止时长调节气息恢复程度，与语言无关。两处休止均保持静音。尚未试听。
