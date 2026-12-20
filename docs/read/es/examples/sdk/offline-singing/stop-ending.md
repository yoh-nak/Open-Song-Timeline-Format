# OSTF 6.0.0 · offline-singing/0.2 · --soft-ending

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/stop-ending.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/stop-ending.md) [![Español](../../../../../images/nav/lang-es.svg)](stop-ending.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/stop-ending.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/stop-ending.md)

[Español](#es)


[語末の気流 / Final airflow / Aire final / 词尾气流](stop-air.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Wind song](wind-song.md) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Comparison](../../../../../../examples/sdk/offline-singing/check_stop_ending.py) · [Soft ending](soft-ending.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_stop_ending.py ending-demo
```

```text
wind.ostf · musique · 48 kHz · 80 BPM
196800             221520       229200    231264       232800 233280
| /i/ ───────────────┬─ 160 ms ──| /k/ ─────┬─ 32 ms ───| tail |
                     ↓ softend3             ↑ burst
duet-ab.wav     A 0–4.41 s   | 0.50 s |  B 4.91–9.32 s
```

| RMS · dBFS · A → B | /i/ −80…−70 ms | /i/ −40…−30 ms | /i/ −10…0 ms | /k/ burst 0…20 ms |
|---|---:|---:|---:|---:|
| extended-ab.wav | −11.75 → −14.05 | −11.92 → −15.58 | −16.45 → −25.50 | −23.24 → −23.08 |
| compact-wide-ab.wav | −13.63 → −16.05 | −13.81 → −17.68 | −19.89 → −30.19 | −23.47 → −23.27 |

<a id="ja"></a>
## 日本語

新規フォルダー ending-demo に出力します。duet-ab.wav は母音の減衰なし、無音、減衰ありの順です。両方で語末の気流を調整しています。主旋律と下声もそれぞれ全長の RMS を揃えました。「musique」の /i/ が徐々に弱まるか、最後の /k/ が聞き取れるかを比較します。表は音量合わせ前の各声部です。母音の時刻は /k/ の開始を基準にしています。

softend3 は同じ歌詞単位、同じノートの末尾で母音から IPA の p、t、k へ続き、子音とノートが合成区間の終端で終わる場合に使います。母音の最後の最大 160 ms で声帯の閉じ方と音量を変えます。母音の半分と、260 ms の先読みから子音を引いた残りの両方が 50 ms を超える場合に限ります。旧キャッシュは再生成してください。実曲は k、p と t は音素を置き換えた試験です。自然さと明瞭さは未試聴です。

<a id="en"></a>
## English

Use a new ending-demo directory. duet-ab.wav plays the vowel without and then with the taper, separated by silence. Both use the same stop airflow. Each comparison matches whole-track RMS. Listen for the taper of /i/ and the clarity of /k/ in musique. The table uses unmatched stems with vowel times relative to /k/ onset.

softend3 applies to a vowel followed immediately by IPA p, t or k within the same lyric unit and note, where both stop and note end at the render boundary. It softens glottal closure and level over up to 160 ms. Half the vowel and the remainder of the 260 ms lookahead after reserving the stop must each exceed 50 ms. Refresh old caches. The song uses k. The p and t probes substitute phones. Listening is pending.

<a id="es"></a>
## Español

Use una carpeta ending-demo nueva. duet-ab.wav reproduce la vocal sin atenuar, silencio y la vocal atenuada. Ambas tomas usan el mismo ajuste del aire final. Cada comparación iguala el RMS de la pista completa. Escuche el descenso de /i/ y la claridad de /k/ en musique. La tabla usa voces sin igualar y tiempos relativos al inicio de /k/.

softend3 suaviza el cierre glótico y el volumen durante un máximo de 160 ms antes de p, t o k en IPA. La vocal y la oclusiva deben ser contiguas y compartir unidad de letra y nota. La nota y la oclusiva terminan al final de la síntesis. Tanto la mitad de la vocal como el margen de 260 ms menos la oclusiva deben superar 50 ms. Regenere la caché. La canción usa k. Se probaron p y t por sustitución. Falta la evaluación auditiva.

<a id="zh"></a>
## 简体中文

请使用新目录 ending-demo。duet-ab.wav 依次播放未减弱的元音、静音和减弱后的元音。两段均采用相同的词尾气流处理。每组按整轨 RMS 匹配。请听辨 musique 的 /i/ 是否逐渐减弱、/k/ 是否清楚。表中为匹配前的各声部，元音时间相对于 /k/ 起点。

softend3 在元音后紧接 IPA p、t 或 k 时，在最长 160 毫秒内调整声门闭合和音量。两者须属于同一歌词单元和音符，塞音与音符都在合成区间末尾结束。元音时长的一半以及从 260 毫秒前瞻中扣除塞音后的余量均须超过 50 毫秒。请重新生成旧缓存。曲中使用 k，p 和 t 通过替换音素测试。尚未试听。
