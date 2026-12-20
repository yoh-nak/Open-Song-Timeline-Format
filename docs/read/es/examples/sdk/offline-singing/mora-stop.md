# Offline singing 0.2 · --glottal --mora-nasal --velar-g --mora-stop

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/mora-stop.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/mora-stop.md) [![Español](../../../../../images/nav/lang-es.svg)](mora-stop.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/mora-stop.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/mora-stop.md)

[Español](#es)


[「ばだが」の反復 / Voiced stops / Oclusivas sonoras / 浊塞音](voiced-stop-clock.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_mora_stop.py) · [ɴ](mora-nasal.md) · [ɡ](velar-g.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

「おんがくを」の「ん→が」を聴き比べます。共通のスコアで「ん」は ɴ、「く」は両歌手が扱える k u を指定しました。主旋律は歌手ごとに全体の実効値をそろえ、下声は同じ音声を使いました。

--mora-stop は --mora-nasal と ɡ・d・b のいずれかの有効化が必要です。鼻音の減衰を閉鎖の冒頭まで残し、先行する有声破裂音の中で音程を移します。片側にピッチカーブがある場合は自動移行を加えません。再開用の状態に1バイトを追加し、従来の状態と区別します。

下図の音程は短い区間で声帯音源の位相から求めました。音量は実際の主旋律のPCMで、境界前後の5 msの実効値と境界を挟む2サンプルの差を測っています。両歌手で同じ値でした。d・b は音源の音程のみ検証しました。聴感上の自然さは未評価です。

<a id="en"></a>
## English

Compare ん → が in おんがくを. The shared score specifies ɴ and uses k u for く in both inventories. Lead RMS is matched within each pair. The lower voice stays fixed.

--mora-stop requires --mora-nasal and at least one of ɡ, d or b enabled. Nasal damping persists into closure. Pitch moves during the pre-note voiced stop unless either note has a pitch curve. The distinct checkpoint format adds one byte.

The figure uses source phase from a short probe for pitch. Actual lead PCM gives the adjacent 5 ms RMS levels and the absolute difference between the two samples straddling the boundary. Both singers gave the same values. Only source pitch was tested for d and b. Naturalness remains unrated.

<a id="es"></a>
## Español

Compare ん → が en おんがくを. La partitura usa ɴ y k u para く en ambas voces. Se igualó el nivel eficaz global de cada par de voces principales. La voz inferior se conserva.

--mora-stop requiere --mora-nasal y al menos uno de los sonidos ɡ, d o b. La atenuación nasal se mantiene al inicio del cierre. El tono cambia durante la oclusiva anticipada salvo si alguna nota tiene curva de tono. El formato de reanudación añade un byte.

El gráfico mide el tono mediante la fase de la fuente en una prueba corta. En el PCM de la voz principal se midieron los niveles eficaces de 5 ms a ambos lados del límite y la diferencia absoluta entre las dos muestras contiguas. Ambas voces dieron los mismos valores. Para d y b solo se comprobó el tono de la fuente. Falta evaluar la naturalidad.

<a id="zh"></a>
## 简体中文

请对比「おんがくを」中的「ん→が」。两位歌手使用相同文件，「ん」标为 ɴ，「く」采用双方都支持的 k u。每组主旋律的整体有效值已匹配，低声部保持不变。

--mora-stop 需要 --mora-nasal，并至少启用 ɡ、d、b 之一。鼻音的衰减延续至闭塞初期。音高在提前发出的浊塞音内过渡。任一音符已有音高曲线时不自动滑音。新的断点格式增加一个字节。

图中音高取自短片段的声源相位。实际主旋律 PCM 用于测量边界两侧各 5 ms 的有效值以及边界相邻两采样的绝对差。两位歌手结果相同。d 和 b 仅验证声源音高。自然度尚未听评。

```text
music.ostf · 48 kHz · 120 → 60 BPM
ɴ [60000,102000) → ɡ [102000,108000) → a [108000,150000)
                     0 ms     +45 ms     +90 ms    +125 ms
step       369.99 → 392.00    392.00     392.00     392.00 Hz
mora-stop  369.99 → 369.99    380.84     392.00     392.00 Hz

s16le RMS   −5…0 ms    0…5 ms    |PCM[102000] − PCM[101999]|
step           7780      9409        8155
mora-stop      7780      8065         521

extended-step.wav → extended.wav    extended/mix.wav
compact-step.wav  → compact.wav     compact/mix.wav
```

```sh
PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_mora_stop.py music-output
```

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_mora_stop.py music-output
```
