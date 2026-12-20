# OSTF 6.0.0 · offline-singing/0.2 · と / た / tu

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/t-burst.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/t-burst.md) [![Español](../../../../../images/nav/lang-es.svg)](t-burst.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/t-burst.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/t-burst.md)

[Español](#es)


[/k/ の破裂と息 / Velar release / Explosión velar / 软腭塞音释放](k-burst.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Wind song](wind-song.md) · [Release](release-bridge.md) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Comparison](../../../../../../examples/sdk/offline-singing/check_t_burst.py) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_t_burst.py burst-demo
```

```text
wind.ostf · 48 kHz · ひゅう → と
45600                 46944   47136                  47904 48000
  | /t/ closure         | 4 ms |      16 ms            | 2 ms | /o/
                        burst ↓       airflow ↑        unchanged

duet-ab.wav · extended-ab.wav · compact-wide-ab.wav
A 0–4.41 s  | 0.50 s |  B 4.91–9.32 s
B = A + --t-burst-balance
```

| Voice | IPA /t/ | Vowel frame | 0–2 vs 5–16 ms · dB · A → B | 0–22 ms · dBFS · A → B |
|---|---|---:|---:|---:|
| extended | と | 48000 | 10.38 → 7.04 | −22.08 → −22.49 |
| extended | た | 110400 | 8.22 → 7.78 | −22.09 → −22.09 |
| extended | tu | 153600 | 5.64 → 5.64 | −22.42 → −22.42 |
| compact-wide | と | 48000 | 6.83 → 6.83 | −20.18 → −20.18 |
| compact-wide | た | 110400 | 6.14 → 6.14 | −20.63 → −20.63 |
| compact-wide | tu | 153600 | 5.23 → 5.23 | −21.98 → −21.98 |

| Mix · と | 0–2 vs 5–16 ms · dB | 2–8 kHz · 0–5 vs 10–15 ms · dB | 0–22 ms · dBFS |
|---|---:|---:|---:|
| A → B | 8.71 → 7.23 | 12.28 → 11.13 | −23.68 → −23.87 |

<a id="ja"></a>
## 日本語

新規フォルダー burst-demo に、全長の RMS を合わせた比較音源を出力します。「と」の破裂は A の 0.528 秒、B の 5.438 秒からです。extended-ab.wav で破裂の鋭さと「お」までの息を、duet-ab.wav で下声と重ねたときの聞き取りやすさを比較します。下声単独は変化しない対照です。

風の歌では --alveolar-t と --release-bridge に --t-burst-balance を追加しました。後ろに母音が続く /t/ で、破裂直後と後続の息の RMS 差が 7.5 dB を超えると、冒頭を最大 2 dB 抑え、息を最大 1.5 dB 補います。子音長 40 ms 以下は対象外で、44 ms まで徐々に補正を強めます。先読みと再開用の状態形式は同じです。旧キャッシュは再生成します。

上の表は音量合わせ前の各声部、下は二声のミックスです。閉鎖、開放末尾 2 ms、母音、再開用の状態が一致しました。「と」の開放全体は 0.41 dB 下がりました。手入力 IPA の実験で、聴感は未評価です。

<a id="en"></a>
## English

Use a new burst-demo folder. Compare the sharpness of と at 0.528 and 5.438 s in the RMS-matched lead and duet. The lower stem is an unchanged control. The tables use unscaled stems and the original mixes.

Wind adds --t-burst-balance to --alveolar-t and --release-bridge. For /t/ releasing into a vowel, an RMS difference above 7.5 dB triggers up to 2 dB of attack reduction and 1.5 dB of airflow lift. Strength rises from zero at 40 ms to full at 44 ms of consonant duration. Rebuild caches. Lookahead and state format are unchanged. Closure, final 2 ms, vowels and checkpoints matched. The whole と release lost 0.41 dB. Manual IPA, listening pending.

<a id="es"></a>
## Español

Use una carpeta burst-demo nueva. Compare la intensidad de la explosión de と a los 0,528 y 5,438 s en la melodía y el dúo con RMS igualado. La voz grave no cambia. Las tablas usan pistas sin ajustar y las mezclas originales.

Wind añade --t-burst-balance a --alveolar-t y --release-bridge. Si la diferencia RMS supera 7,5 dB en una /t/ seguida de vocal, se reduce el ataque hasta 2 dB y se eleva el aire hasta 1,5 dB. La intensidad pasa de cero a plena entre 40 y 44 ms de duración consonántica. Regenere la caché. Se conservan la anticipación y el formato del estado. Coinciden el cierre, los últimos 2 ms, las vocales y los estados de reanudación. La liberación completa de と bajó 0,41 dB. IPA manual, escucha pendiente.

<a id="zh"></a>
## 简体中文

使用新目录 burst-demo。对比整体 RMS 匹配后的主唱和双声部中 0.528 秒和 5.438 秒处「と」的爆破强度。低声部为未改变的对照。表格使用音量匹配前的分轨和混音。

Wind 在 --alveolar-t 和 --release-bridge 基础上启用 --t-burst-balance。对后接元音的 /t/，当 RMS 差超过 7.5 dB 时，爆破起始最多降低 2 dB，后续气流最多增强 1.5 dB。辅音时长从 40 增至 44 毫秒时，补偿从零逐渐增强到全量。请重新生成缓存。前瞻和状态格式不变。闭塞、释放的最后 2 毫秒、元音和恢复状态完全一致。「と」整个释放段降低了 0.41 dB。使用手工 IPA，尚未试听。
