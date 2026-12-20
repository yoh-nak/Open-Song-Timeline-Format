# OSTF 6.0.0 · offline-singing/0.2 · --tap-smooth

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/tap-level.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/tap-level.md) [![Español](../../../../../images/nav/lang-es.svg)](tap-level.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/tap-level.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/tap-level.md)

[Español](#es)


[弾き音の開放 / Tap release / Apertura de la vibrante simple / 闪音释放](tap-release.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[check_tap_level.py](../../../../../../examples/sdk/offline-singing/check_tap_level.py) · [continuous.py](../../../../../../examples/sdk/offline-singing/continuous.py) · [Blue sky](blue-sky.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_tap_level.py tap-demo
```

```text
sky.ostf → 48 kHz                         /ɾ/           /o/
ひ → ろ       107520 ├──── 32 ms ────┤ 109056 ├─ 28 ms ─┤ 110400
そ → ら       184200 ├──── 47 ms ────┤ 186456 ├─ 28 ms ─┤ 187800 /a/
```

| Δ dB (A → B) | ひ → ろ | そ → ら | max · /a i u o/ × 45, 60, 75 ms |
|---|---:|---:|---:|
| extended | 5.46 → 3.11 | 0.69 → 0.69 | 6.20 → 3.47 |
| compact-wide | 0.08 → 0.08 | 0.20 → 0.20 | 2.57 → 2.09 |

<a id="ja"></a>
## 日本語

新規フォルダー tap-demo に出力します。lead-ab.wav は主旋律全体の RMS を揃え、旧版、0.5 秒の無音、新版の順に収録します。duet/mix.wav は新版の二声です。「ひろげて」の「ひ」だけが突出しないか、「ろ」の輪郭が残るかを聴き比べてください。

図の中央が舌の接触開始です。接触前の最初の 8 ms に対する最大 RMS 上昇を 1 ms 刻みで測りました。新版 tapsmooth3 は接触直前の最大 32 ms 内で 1.5 dB を超える上昇を最大 4 dB 抑えます。旧版のキャッシュは再生成してください。下声全体と接触以降の音は一致しました。自然さは未試聴です。

<a id="en"></a>
## English

Use a new tap-demo directory. In lead-ab.wav the whole leads are RMS matched, A then 0.5 s silence then B. Listen for a prominent ひ and a clear ろ. duet/mix.wav contains both voices in B.

The middle marker shows tongue contact. The table gives peak RMS rise relative to the first pre-contact window (8 ms windows, 1 ms hops). Rebuild old caches. Within the last 32 ms before contact, tapsmooth3 attenuates rises above 1.5 dB by up to 4 dB. The lower voice and samples from contact onward matched. Listening is pending.

<a id="es"></a>
## Español

Use una carpeta tap-demo nueva. En lead-ab.wav se iguala el RMS de la melodía completa. Tras A hay 0,5 s de silencio y luego B. Escuche si sobresale ひ y si se distingue ろ. duet/mix.wav contiene las dos voces de B.

La marca central indica el contacto de la lengua. Se mide el aumento máximo de RMS frente a la primera ventana previa al contacto (8 ms cada 1 ms). Regenere la caché anterior. En los últimos 32 ms antes del contacto, tapsmooth3 atenúa hasta 4 dB los aumentos superiores a 1,5 dB. Coincidieron la voz grave y las muestras desde el contacto. Falta la evaluación auditiva.

<a id="zh"></a>
## 简体中文

请使用新目录 tap-demo。lead-ab.wav 按整段主旋律匹配 RMS，依次为旧版、0.5 秒静音和新版。请听辨 ひ 是否突出、ろ 是否清楚。duet/mix.wav 为新版二声部混音。

图中间的标记表示舌尖接触开始。表中为接触前相对于首个窗口的最大 RMS 增幅，窗口长 8 毫秒，步长 1 毫秒。请重新生成旧缓存。tapsmooth3 只在接触前最后 32 毫秒内对超过 1.5 dB 的增幅进行衰减，最多衰减 4 dB。低声部及接触开始后的采样一致。尚未进行听感评估。
