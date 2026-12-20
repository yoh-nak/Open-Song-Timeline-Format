# OSTF 6.0.0 · offline-singing/0.2 · JA + ES

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/blind-phrase.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/blind-phrase.md) [![Español](../../../../../images/nav/lang-es.svg)](blind-phrase.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/blind-phrase.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/blind-phrase.md)

[Español](#es)


[短い母音の出だし / Short vowel attacks / Ataques breves / 短元音起音](brief-entry.md)

[歌声のブラインド試聴 / Blind listening / Escucha a ciegas / 歌声盲听](blind-turn.md)

[ピッチカーブへの連結 / Curve arrival / Llegada a una curva / 连接音高曲线](carry-arrival.md)

[高音からの下行 / Falling sustains / Descenso sostenido / 高音下行](falling-carry.md)

[E5の倍音 / Harmonics at E5 / Armónicos en E5 / E5 的谐波](carry-focus.md)

[C5への上行 / Rise to C5 / Ascenso a C5 / 上行至 C5](deep-carry.md)

[高い長母音 / Upper sustains / Vocales agudas sostenidas / 高音延音](upper-carry.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host](../../../../../../examples/sdk/offline-singing/blind_phrase.py) · [Checks](../../../../../../examples/sdk/offline-singing/check_blind_phrase.py) · [Vowels](blind-vowels.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_blind_phrase.py ana-demo
```

```text
ana-demo/
  listen/        01.wav … 04.wav · responses.json
  key.json       order · profiles · seed · SHA-256
  ana.ostf       score · 120 → 100 → 80 BPM
  measurements.json
48 kHz · mono · PCM16
0              4.36     4.86              9.22 s
|       A        | 0.5 s |         B         |
```

<a id="ja"></a>
## 日本語

新規フォルダーを指定します。試聴者には listen だけを渡します。各組で最初を A、次を B として、聞こえた歌詞を heardA/B に、自然さを naturalnessA/B に 1（とても不自然）から 5（とても自然）で記録します。preference は A、B、tie（同程度）のいずれか、notes は自由記述です。未回答は null のままにします。ファイル名と wavSha256 は変えません。回答を保存してから key.json と照合します。

主旋律2種類、下声、二声の4組です。各組で全長の RMS を揃え、変更後が先の組と後の組を2組ずつランダムに配置します。測定値と試聴評価は別です。人による回答はまだありません。

<a id="en"></a>
## English

Use a fresh folder. Give listeners only listen. For the first (A) and second (B) clips, enter the words heard in heardA/B and rate naturalnessA/B from 1 (very unnatural) to 5 (very natural). Use A, B or tie for preference. Leave missing answers null. Keep file and wavSha256 unchanged. Save responses before consulting key.json.

Two leads, one lower voice and a duet form four whole-clip RMS-matched pairs. Order is randomized with the revision first twice. No listener ratings have been collected.

<a id="es"></a>
## Español

Use una carpeta nueva. Entregue solo listen. Anote lo que oye primero (A) y después (B) en heardA/B y puntúe naturalnessA/B de 1 (muy artificial) a 5 (muy natural). Use A, B o tie para preference. Deje null si no responde. Conserve file y wavSha256. Guarde las respuestas antes de consultar key.json.

Dos voces principales, una voz grave y un dúo forman cuatro pares con RMS global igualado. El orden es aleatorio y la revisión suena primero dos veces. No hay valoraciones de oyentes.

<a id="zh"></a>
## 简体中文

指定新目录。仅将 listen 交给听者。按播放顺序将 A、B 两段听到的歌词填入 heardA/B，在 naturalnessA/B 中按 1（非常不自然）至 5（非常自然）评分。preference 填 A、B 或 tie。未回答项保留 null。请保留 file 和 wavSha256。保存回答后再核对 key.json。

两种主唱、一个低声部和一个二重唱共四组，每组按全段 RMS 匹配。随机排列，其中两组先播放修改版。尚未收集听者评分。

## 測定 / Measurements / Mediciones / 测量

```text
ana.ostf · ああ、ひゅうとそらへとびたい。Toca para Ana
frame     24000    30000    42000     143520    187800    232800  233280
          | a  →   a | ɯ → ɯ | …      | /t/ …  a | a …    | tail  |
base      continuous.py · connected Wind settings without the options below
revised   --settle-entry --linked-palatal --t-burst-balance
          --carry-vowel × 2 · --low-carry (lower) · --reattack --reentry-slide
```

| base → revised | ああ · Δ | ひゅう · Δ | para Ana · Δ | para Ana · dB |
|---|---:|---:|---:|---:|
| extended | 1.55 → 0.91 | 4.10 → 1.24 | 1.19 → 0.66 | 0.61 → 7.82 |
| compact | 2.05 → 0.98 | 3.09 → 1.31 | 1.41 → 0.71 | 0.01 → 8.20 |
| compact-wide | 5.17 → 1.55 | 2.67 → 0.87 | 1.69 → 0.71 | 0.32 → 7.89 |

- **JA**　Δ は境界の前 60 ms から後 30 ms まで、周期から推定した音程の 10 ms ごとの最大変化（半音）です。右端は境界の 30～20 ms 前に対する直後 10 ms の RMS の低下量です。日本語の2か所は伸ばし、スペイン語の語境界は発音し直します。手入力 IPA を使い、compact だけ /ɯ/ 2件を許可済みの /u/ に置き換えます。複数の変更をまとめた比較で、個々の効果は分離できません。
- **EN**　Δ is the largest period-estimated pitch step in semitones per 10 ms from −60 to +30 ms. The last column is RMS loss from −30…−20 to 0…10 ms. Two Japanese sustains and a Spanish word reattack use manual IPA. Only compact substitutes two approved /ɯ/ → /u/ events. This combined comparison cannot isolate individual effects.
- **ES**　Δ es el mayor salto estimado por período en semitonos cada 10 ms entre −60 y +30 ms. La última columna indica la caída RMS de −30…−20 a 0…10 ms. Hay dos vocales sostenidas en japonés y un nuevo ataque entre palabras en español. IPA manual. Solo compact sustituye dos /ɯ/ por /u/ autorizadas. La comparación conjunta no aísla cada efecto.
- **ZH**　Δ 为从边界前 60 到后 30 毫秒按周期估算的每 10 毫秒最大音高变化，单位为半音。末列为 0…10 毫秒相对 −30…−20 毫秒的 RMS 降幅。日语两处延音，西班牙语词界重新起音。手工 IPA，仅 compact 按授权将两处 /ɯ/ 替换为 /u/。综合比较无法区分各项改动的独立效果。
