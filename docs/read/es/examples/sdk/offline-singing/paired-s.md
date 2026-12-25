# offline-singing/0.2 · paired_mix.py

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/paired-s.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/paired-s.md) [![Español](../../../../../images/nav/lang-es.svg)](paired-s.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/paired-s.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/paired-s.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Score and host](../../../../../../examples/sdk/offline-singing/paired_s.py) · [Mixer](../../../../../../examples/sdk/offline-singing/paired_mix.py) · [Checks](../../../../../../examples/sdk/offline-singing/check_paired_s.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/paired_s.py" duet
python -B -X utf8 "$d/paired_mix.py" duet
python -B -X utf8 "$d/check_paired_s.py" duet
~~~

~~~text
Windows x64 · CPython 3.12.14 · Python SDK 1.1.27 · 48 kHz mono s16
duet/paired.ostf    PPQ 960    100 → 80 BPM at frame 100800
/s/ absolute frames        lead             lower           overlap (ms)
1                    39600–43200       37800–42120             52.5
2                    68400–72000       69840–73440             45
3                    97200–100800      97200–100800            75
4                   132300–136800     136800–141300             0
5                   168300–172800     166500–170100            37.5
duet/paired/{lead}-{lower}/mix.wav + placement.json   28800 + 162480 frames
before.wav / after.wav   RMS 2048 ± 0.1
4–10 kHz vs stronger stem at mix gain      +1.867…+3.351 → −0.085…+1.474 dB
50 Hz to <2 kHz change                     −0.209…−0.150 dB
~~~

## ja

[子音の強さに追従する補正](local-deess.md#ja)

[声部別の終端を保つミックス](staggered-si.md#ja)の後で、両声部のIPA /s/ が重なる部分だけを処理します。17タップの対称フィルターで高域を取り出し、単独声部より強まったときに緩やかに抑えます。12 ms以下、弱い音、打ち消し合う音は対象外です。元の声部と重なり外のPCMは保持します。試聴版のみファイル全体の実効値を揃えます。

4配役×4区間の中央と前後5 msで20 msずつ計48窓を測定しました。比較基準は両声部をそれぞれ2で割ったときの強い方です。下声の音程編集では100800から再合成し、主旋律を再利用。全合成と一致しました。2シンガーは同じ摩擦音生成方式を使います。配置JSONは参照例専用です。聴感、言語別の明瞭度、実機DAW、リアルタイム動作は未検証です。

## en

[Level-dependent sibilant control](local-deess.md#en)

After the [independent-end mix](staggered-si.md#en), process only shared IPA /s/ intervals. A symmetric 17-tap filter isolates a high-frequency residual. Ease it when the sum exceeds the stronger individual component. Skip weak, cancelling and ≤12 ms pairs. Stems and PCM outside the intersections stay intact before whole-file RMS matching for audition.

Measure 20 ms at the midpoint and ±5 ms for four overlaps in four casts, 48 windows total. Compare against the louder band of the two stems at half gain each. Backing pitch edits resumed at 100800 with lead reuse and matched full renders. Both singers share a friction generator design. Placement JSON is example-only. Listening, language intelligibility, actual DAWs and real time remain untested.

## es

[Control de sibilancia según el nivel](local-deess.md#es)

Después de la [mezcla con finales independientes](staggered-si.md#es), se procesan solo los intervalos comunes de /s/ IPA. Un filtro simétrico de 17 coeficientes separa los agudos y los reduce si la suma supera al componente individual más fuerte. Se omiten pares débiles, con cancelación o de hasta 12 ms. Se conservan las pistas y el PCM exterior antes de igualar el RMS global para la escucha.

Se midieron 48 ventanas de 20 ms en el centro y a ±5 ms de cuatro solapamientos en cuatro repartos. La referencia es la banda más fuerte con cada pista a media ganancia. La segunda voz se reanudó en 100800 reutilizando la principal y coincidió con la síntesis completa. Ambas voces comparten el diseño de fricción. El JSON de posición solo sirve para el ejemplo. Sin evaluar escucha, inteligibilidad por idioma, DAW real ni tiempo real.

## zh

[随音量变化的齿音控制](local-deess.md#zh)

在[独立终点混音](staggered-si.md#zh)后仅处理两声部IPA /s/ 重叠区间。用17抽头对称滤波器分离高频，叠加后超过较强单独分量时平滑衰减。跳过微弱、相消及不超过12毫秒的重叠。保留原声部及重叠区外PCM，仅试听版按整个文件匹配RMS。

四种分配各四个重叠区间，在中心和前后5毫秒各取20毫秒，共48窗。以各声部增益减半后较强的频带为基准。修改低声部音高后从100800帧恢复，复用主旋律，与完整合成一致。两位歌手使用同一种摩擦声生成方式。位置JSON仅供示例。尚未验证听感、各语言清晰度、真实DAW和实时运行。
