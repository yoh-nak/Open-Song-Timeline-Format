# OSTF 6.0.0 · offline-singing/0.2 · --soft-ending · softend3

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/stop-air.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/stop-air.md) [![Español](../../../../../images/nav/lang-es.svg)](stop-air.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/stop-air.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/stop-air.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Wind song](wind-song.md) · [Vowel](stop-ending.md) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Comparison](../../../../../../examples/sdk/offline-singing/check_stop_air.py) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_stop_air.py air-demo
```

```text
wind.ostf · musique · 48 kHz · 80 BPM
229200          231264        231744          232608    232800      233280
| /k/ closure   | burst 10 ms |               | 4 ms    | tail 10 ms |
                 └─ unchanged                  └─ air ↓
A 0–4.41 s    | 0.50 s |    B 4.91–9.32 s
```

| WAV · duet | A | B |
|---|---|---|
| plain-ab.wav | −24.85 → −24.85 | −24.48 → −30.74 | −44.00 → −50.01 |
| clocked-ab.wav | −24.86 → −24.86 | −28.01 → −35.69 | −46.31 → −54.00 |
| clocks-ab.wav | softend3 | softend3 + --friction-clock |

| Mix · RMS dBFS · A → B | 231264…231744 | 232608…232800 | 232800…233280 |
|---|---:|---:|---:|
| plain-ab.wav | −24.28 → −24.28 | −23.91 → −30.16 | −43.42 → −49.42 |
| clocked-ab.wav | −24.30 → −24.30 | −27.43 → −35.11 | −45.73 → −53.42 |

<a id="ja"></a>
## 日本語

新規フォルダー air-demo に出力します。各組は二声全体の RMS を揃え、間に 0.5 秒の無音を入れます。表は音量合わせ前の値です。最初の2組では「musique」の /k/ が聞き取れ、語末で息が再び強くならないかを比較します。3組目では同じスコアの全体で声部と時刻に応じた摩擦音の変化を聴き比べます。

ノート開始より後に始まり、ノートと合成区間の終端で終わる IPA p、t、k の気流を最後の最大 16 ms で弱めます。破裂区間が 14 ms 以下なら変更しません。旧キャッシュは再生成してください。実曲では k、音素の置き換えでは p と t も確認しました。聴感評価は未実施です。

<a id="en"></a>
## English

Use a new air-demo folder. Each pair matches whole-duet RMS with a 0.5 s gap. The table uses levels before matching. In the first two pairs listen for a clear /k/ without a second rush of air at the end of musique. The third pair compares voice- and time-dependent friction throughout the same score.

An IPA p, t or k starting after note onset and ending with both note and render gets less airflow over at most the last 16 ms. Releases of 14 ms or less are unchanged. Rebuild old caches. The song uses k. Direct phone substitutions also covered p and t. Listening is pending.

<a id="es"></a>
## Español

Use una carpeta air-demo nueva. Cada par iguala el RMS del dúo completo con una pausa de 0,5 s. La tabla muestra niveles antes de igualarlos. En los dos primeros pares escuche si se distingue la /k/ de musique sin un segundo soplo al final. El tercero compara la fricción según la voz y el tiempo en la misma canción.

Se reduce el aire durante los últimos 16 ms como máximo si p, t o k en IPA empieza después del inicio de la nota y termina al final de la nota y de la síntesis. No se modifican las liberaciones de hasta 14 ms. Regenere la caché. La canción usa k y las pruebas por sustitución también incluyen p y t. Falta la evaluación auditiva.

<a id="zh"></a>
## 简体中文

请使用新目录 air-demo。每组按整段二声部的 RMS 匹配，中间静音 0.5 秒。表中为匹配前的电平。前两组请听辨 musique 的 /k/ 是否清晰、结尾气流是否再次增强。第三组比较同一首歌中随声部和时间变化的摩擦音。

若 IPA p、t 或 k 在音符开始后起音，并与音符及合成区间同时结束，则在最后最多 16 毫秒内减弱气流。释放段不超过 14 毫秒时保持原样。请重新生成旧缓存。曲中使用 k，另通过音素替换测试 p 和 t。尚未试听。
