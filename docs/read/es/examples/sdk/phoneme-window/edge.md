# render_score_region · frame_moves · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/edge.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/edge.md) [![Español](../../../../../images/nav/lang-es.svg)](edge.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/edge.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/edge.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Host](../../../../../../examples/sdk/phoneme-window/xsampa_host.py) · [gap_plan](gaps.md) · [Test](../../../../../../examples/sdk/phoneme-window/check_region_boundary.py) · [Frames](frame-boundaries.md) · [Ticks](boundaries.md) · [RegionCache](cache.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · 48 kHz mono s16le · extended · ja / en / es

```powershell
$env:PYTHONPATH = "sdk/python/src;examples/sdk/offline-singing"
python -B -X utf8 examples/sdk/phoneme-window/check_region_boundary.py build/boundary-demo
```

`render_score_region(..., boundaries=None, frame_moves=None, tolerance_frames=0) → (region, audit)`

```text
song tick       2760    2784     2796      2880
absolute frame  102000  103200   103500    105600  106080     114000
tempo           60      120
before       ɑ | s                        | i
after        ɑ                  | s       | i
harmony      ɑ                            | tail  | zero padding
```

## en

Use a fresh folder. Pass either song ticks or absolute frame moves bound to the original bytes. Inspect with the same edits and pitch_plan=True for event_plan=True. Default tolerance is zero. At tolerance 1, 103501 maps to 103500 with error −1. Equal PCM permits reuse but a different edit requires a new review. Partial lead and reused harmony matched independent full PCM and checkpoints. The 14000-frame preview includes 7920 silent harmony frames. Six invalid requests rejected. A manual /i/ → /e/ test retained the original candidate and added a Spanish alternative. The language policy had to allow /e/. No listening, general language, DAW or realtime tests.

## ja

新規フォルダーを使います。原本のバイト列に紐づけた曲中ティック指定か絶対フレーム指定の一方を渡します。event_plan=True の確認には同じ編集と pitch_plan=True を使います。許容誤差は既定で0です。1を指定すると103501は103500に丸められ、誤差は−1です。同じ音声を再利用できても指定が変われば再確認します。主旋律の差分合成と再利用したコーラスは独立した全体合成のPCM・再開状態に一致しました。試聴区間14000フレームのうちコーラス末尾7920フレームは無音です。不正な指定6件を拒否しました。手動で /i/ を /e/ に変える試験では元の候補を残してスペイン語の候補を追加し、言語別の対応表で /e/ を許可した場合に合成できました。試聴評価、言語全般、市販DAW、リアルタイムは未検証です。

## es

Use una carpeta nueva. Envíe ticks de canción o fotogramas absolutos vinculados a los bytes originales. Para event_plan=True revise con la misma edición y pitch_plan=True. La tolerancia inicial es cero. Con 1, 103501 pasa a 103500 con error −1. Una edición distinta exige otra revisión aunque se reutilice el PCM. Voz parcial y coro reutilizado coincidieron con el PCM y los estados completos. De 14000 muestras, el coro termina con 7920 ceros. Se rechazaron seis solicitudes. El ensayo manual de /i/ a /e/ conservó la opción original y añadió una alternativa en español que requiere permitir /e/. Sin escucha, cobertura lingüística general, DAW ni tiempo real.

## zh

使用新目录。传入与原始字节绑定的歌曲 tick 或绝对帧编辑，二选一。event_plan=True 时用相同编辑和 pitch_plan=True 审核。默认容差为零，设为 1 时 103501 映射到 103500，误差 −1。音频可复用，但编辑变化需重新审核。主声部差分合成与复用的和声均与独立完整合成的 PCM 和恢复状态一致。试听共 14000 帧，和声末尾补零 7920 帧。拒绝六个无效请求。手动将 /i/ 改为 /e/ 时保留原候选并加入西班牙语候选，语言策略须允许 /e/。未测听感、一般语言覆盖、商业 DAW 或实时处理。
